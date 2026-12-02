#! /usr/local/bin/python3
"""Add backlog items to Jira from an internal backlog.

:func:`add_backlog_to_jira` creates one Jira issue per backlog item that
is not already present. Before creating anything it checks every item's
issue type is valid in the project (raising when one is not) and looks up
every item's key in Jira; in ``RAISE`` mode it raises before creating
anything when a key already exists, and in ``SKIP`` mode it leaves the
already-present items alone. Sub-tasks are created last, after their
parents exist, and each sub-task is created with its parent issue key,
which Jira requires at create time; the parent key is the one Jira
assigned to a parent created in this run, or the item's parent key when
the parent already exists in Jira. An item whose creation Jira still
refuses is collected in the result's ``failed`` list with a concise
reason, and the remaining items are still added. A sub-task whose parent
was refused is collected there too, as its parent does not exist. The
payload for each new issue is built by inverting the preset's write backlog
column map: a plain field such as the summary is set directly, a nested
field such as the issue type is wrapped by its path steps, a list field
such as the fix versions is wrapped as named objects, and a custom field is
set by its resolved field id. A field the item has no value for is not
written at all, so an item nobody has estimated yet is created with its
story points left unset. A
mapped remaining time is written only while remaining time estimates are
used, as Jira's time tracking remaining estimate in whole minutes (see
:mod:`backlogops.jira_write_time`), and read back to confirm Jira stored
it. The issue type written for an item comes from the preset's
level-to-issue-type map (falling back to the level name), so a Jira that
renamed a type (such as a Swedish ``Deluppgift`` sub-task) still gets a
valid issue type. The
issue is first created with the fields a create screen accepts (project,
summary, issue type) and the remaining fields are then set through an
update, because a create screen often omits fields such as the story
points that an edit screen accepts. Only the create can fail an item: once
Jira has created the issue its key is kept whatever else goes wrong, so a
value Jira refuses is collected in the result's ``failed_fields`` list and
reported rather than losing the created issue. Jira applies an update as a
whole, so a refused update of several fields is retried one field at a
time and only the values Jira really refuses are lost. Because a release
that is not a version of the project is such a value, the releases of the
items to add are checked against the project's versions and the unknown
ones are reported before anything is created.

The item key is assigned by Jira, so it is not written; instead each
added item is copied and the copy carries the key Jira assigned. Once
every issue exists, the parent and dependency keys of the stored copies
are remapped from the internal keys to the assigned Jira keys, so the
returned backlog of stored items is internally consistent. The status of
a created issue is set by a workflow transition to a Jira status that
maps to the item's status, trying the matching transitions in turn; when
none succeeds the remaining mismatch is reported. A sub-task's parent is
set at create time as above.

Once the keys are consistent, the links between items are written to
Jira: the parent link of each non-sub-task and the mapped dependency
links, using the assigned Jira keys. The Jira link type and its direction
are derived from the column map, so a write is the exact inverse of a
read: a dependency mapped to a ``Blocks`` filtered field becomes a created
issue link, and the parent is set from the first mapped ``parent_key``
path. A link Jira refuses is collected in the result's ``failed_links``
list with a concise reason, and the remaining links are still written. The
argument backlog is never modified.
"""

# Copyright (c) 2026, Tom Björkholm
# MIT License

import copy
import sys
from dataclasses import dataclass
from enum import Enum, auto
from functools import partial
from typing import Callable, NamedTuple, Optional, TextIO
from jira import JIRA, Issue, JIRAError
from backlogops.backlog import Backlog, BacklogItem, DEPENDENCY_FIELDS, Status
from backlogops.jira_connect import JiraConnections
from backlogops.jira_io_config import JiraColumnMap, JiraIssueTypeMap
from backlogops.jira_rank_backlog import (
    JiraRankAnchor, RankEnv, rank_backlog_or_warn)
from backlogops.jira_read import _backlog_map, _custom_ids
from backlogops.jira_write_fields import FailedField, FailedLink, _LinkSpec, \
    _link_specs, _parent_fields, _place_value
from backlogops.jira_write_status import StatusMismatch, _jira_status_name, \
    _maps_to, _report_status_mismatch, _try_transitions
from backlogops.jira_write_types import _TypeInfo, _issue_type, \
    _issue_type_meta, _subtask_types, _validate_issue_types
from backlogops.jira_write_time import (
    _jira_value, _split_edits, _unstored_time)
from backlogops.levels import DEFAULT_LEVELS, Levels

_SKIP_WRITE_FIELDS = frozenset({'key', 'status', 'parent_key'}) | \
    frozenset(DEPENDENCY_FIELDS)
"""Internal fields not set from the column map when creating an issue.

The key is assigned by Jira, the status needs a workflow transition, and
the parent and dependency links are updated in a later batch. A sub-task's
parent is the exception: it is set at create time by a dedicated path,
because Jira requires it, not from the column map.
"""

_CREATE_FIELD_NAMES = frozenset({'project', 'summary', 'issuetype', 'parent'})
"""Jira fields set while creating an issue; the rest are set by an update.

A Jira create screen often omits fields such as the story points, the
team or the fix versions, so those are set through an update once the
issue exists, where the edit screen usually accepts them. The ``parent``
of a sub-task is set here because Jira requires it at create time.
"""


class ExistsInJiraError(ValueError):
    """Raised when a backlog key to add already exists in Jira.

    It carries the sorted keys that already exist, so a caller can report
    them. It derives from :class:`ValueError`, so a handler that catches
    ``ValueError`` still catches it.
    """

    def __init__(self, keys: list[str]) -> None:
        """Store the already-present keys and build the message."""
        self.keys = keys
        super().__init__(
            'Backlog keys already exist in Jira: ' + ', '.join(keys) + '.')


class ItemNotInJiraError(RuntimeError):
    """Raised when an item to update is not present in Jira.

    It carries the sorted identifiers that are missing (release names or
    backlog keys) so a caller can report them, and a noun naming what they
    are. It derives from :class:`RuntimeError`, so a handler that catches
    ``RuntimeError`` still catches it. It is shared by the release-update
    and backlog-update paths.
    """

    def __init__(self, names: list[str], noun: str = 'Items') -> None:
        """Store the missing identifiers and build the message."""
        self.names = names
        super().__init__(f'{noun} not present in Jira: '
                         + ', '.join(names) + '.')


class OnExistingKey(Enum):
    """What to do when a backlog item's key already exists in Jira."""

    RAISE = auto()
    SKIP = auto()


class OnMissingKey(Enum):
    """What to do when an item to update is not present in Jira."""

    RAISE = auto()
    IGNORE = auto()
    ADD = auto()


class FailedItem(NamedTuple):
    """A backlog item that could not be added, with the failure reason."""

    item: BacklogItem
    reason: str


class AddedToJira(NamedTuple):
    """The result of adding a backlog to Jira.

    Fields:
        stored: Copies of the added items, each carrying the key Jira
            assigned to the created issue, with parent and dependency
            keys remapped to the assigned Jira keys.
        already_present: Copies of the items whose key already existed in
            Jira and were therefore not added, with their original key.
        failed: Items Jira refused to create, and sub-tasks of such
            items, each with a concise reason; the argument backlog is
            not changed by a failure.
        key_map: For each stored item, its original key mapped to the key
            Jira assigned.
        status_mismatch: The stored items whose created issue could not be
            transitioned to a Jira status matching the item's status.
        failed_fields: The field values Jira refused to set on a created
            issue, each with a concise reason; the issue itself was
            created and is in ``stored``.
        failed_links: The parent and dependency links Jira refused to
            write, each with a concise reason.
    """

    stored: Backlog
    already_present: Backlog
    failed: list[FailedItem]
    key_map: dict[str, str]
    status_mismatch: list[StatusMismatch]
    failed_fields: list[FailedField]
    failed_links: list[FailedLink]


@dataclass(frozen=True)
class _WriteContext:
    """The resolved Jira target and mapping for creating issues.

    ``custom_ids`` maps a custom field display name to its id and
    ``custom_names`` is its inverse, used to report a skipped custom field
    by name. ``types`` resolves an item's level to its Jira issue type.
    ``status_map`` maps a Jira status name to an internal status when
    reconciling a created issue's status.
    """

    client: JIRA
    column_map: JiraColumnMap
    project: str
    custom_ids: dict[str, str]
    custom_names: dict[str, str]
    types: _TypeInfo
    status_map: Optional[dict[str, Status]]


def _internal_value(name: str, item: BacklogItem, levels: Levels,
                    issue_type_map: JiraIssueTypeMap) -> object:
    """Return the value to write for one internal field, or None."""
    if name == 'level':
        return _issue_type(item.level, issue_type_map, levels)
    try:
        return item[name]
    except KeyError:
        return None


def _create_fields(ctx: _WriteContext, item: BacklogItem) -> dict[str, object]:
    """Build the Jira create-issue fields for one backlog item.

    An empty internal value is not written, because a new issue has no
    value to clear: an item nobody has estimated yet is created with its
    story points left unset, as an item with no team or release is. A
    remaining time is written in the form
    :func:`backlogops.jira_write_time._jira_value` gives it.
    """
    fields: dict[str, object] = {'project': {'key': ctx.project}}
    for name, attrs in ctx.column_map.items():
        if name in _SKIP_WRITE_FIELDS or not attrs:
            continue
        value = _jira_value(attrs[0], _internal_value(
            name, item, ctx.types.levels, ctx.types.issue_type_map))
        if value not in (None, ''):
            _place_value(fields, attrs[0], value, ctx.custom_ids)
    return fields


def _issue_exists(client: JIRA, key: str) -> bool:
    """Return whether an issue with this key exists in Jira."""
    try:
        client.issue(key)
        return True
    except JIRAError:
        return False


def _existing_keys(client: JIRA, backlog: Backlog) -> set[str]:
    """Return the backlog item keys that already exist in Jira."""
    return {item.key for item in backlog if _issue_exists(client, item.key)}


def _raise_existing(existing: set[str], stderr_file: TextIO) -> None:
    """Report and raise for backlog keys that already exist in Jira."""
    error = ExistsInJiraError(sorted(existing))
    print(str(error), file=stderr_file)
    raise error


def _issue_key(issue: object) -> str:
    """Return the key Jira assigned to a created issue."""
    key = getattr(issue, 'key', None)
    assert isinstance(key, str)
    return key


def _stored_copy(item: BacklogItem, new_key: str) -> BacklogItem:
    """Return a deep copy of the item carrying its new Jira key."""
    copied = copy.deepcopy(item)
    copied.key = new_key
    return copied


def _editable_field_ids(client: JIRA, issue_key: str) -> set[str]:
    """Return the field ids the issue's edit screen accepts."""
    meta = client.editmeta(issue_key)
    fields = meta.get('fields', {})
    return {str(name) for name in fields}


def _is_subtask(item: BacklogItem, ctx: _WriteContext) -> bool:
    """Return whether the item is created as a Jira sub-task.

    The create metadata decides it when the sub-task type names are known;
    otherwise the lowest configured level is treated as the sub-task
    level, matching the default levels where level 0 is the sub-task.
    """
    types = ctx.types
    if types.subtask_types is None:
        return bool(types.levels) and item.level == min(types.levels)
    name = _issue_type(item.level, types.issue_type_map, types.levels)
    return name is not None and name in types.subtask_types


def _subtask_parent(item: BacklogItem, ctx: _WriteContext,
                    key_map: dict[str, str]) -> Optional[str]:
    """Return the Jira parent key to set for a sub-task, or None.

    A sub-task's parent must exist in Jira before it is created, so the
    parent's Jira key is taken from the keys assigned in this run, falling
    back to the item's parent key when the parent already exists in Jira.
    A non-sub-task, or a sub-task without a parent, gets None.
    """
    if not _is_subtask(item, ctx) or item.parent_key is None:
        return None
    return key_map.get(item.parent_key, item.parent_key)


def _subtasks_last(ctx: _WriteContext, backlog: Backlog) -> Backlog:
    """Return the backlog reordered with sub-tasks after non-sub-tasks.

    A sub-task's parent must already exist in Jira, so every non-sub-task
    is created first; the original order within each group is kept.
    """
    non_sub: Backlog = []
    sub: Backlog = []
    for item in backlog:
        (sub if _is_subtask(item, ctx) else non_sub).append(item)
    return non_sub + sub


class _Created(NamedTuple):
    """A created Jira issue and the outcome of setting its other fields.

    ``skipped`` are the mapped field ids the issue's edit screen does not
    offer and ``refused`` pairs each field id Jira refused to set with its
    reason. Both are reported by the caller, and neither costs the item
    the key Jira assigned: the issue exists once it is created.
    """

    key: str
    issue: Issue
    skipped: list[str]
    refused: list[tuple[str, str]]


def _refusal(issue: Issue, fields: dict[str, object]) -> Optional[str]:
    """Return Jira's reason for refusing this update, or None on success.

    A time tracking estimate is sent as an edit operation and every other
    field as a plain field value, in one update.
    """
    plain, edits = _split_edits(fields)
    try:
        issue.update(fields=plain, update=edits)
    except JIRAError as error:
        return _jira_reason(error)
    return None


def _all_refused(fields: dict[str, object],
                 reason: str) -> list[tuple[str, str]]:
    """Return every field name paired with one shared refusal reason."""
    return [(name, reason) for name in sorted(fields)]


def _set_one_by_one(issue: Issue,
                    fields: dict[str, object]) -> list[tuple[str, str]]:
    """Set each field on its own, returning the refused ones with reasons."""
    refused: list[tuple[str, str]] = []
    for name, value in fields.items():
        reason = _refusal(issue, {name: value})
        if reason is not None:
            refused.append((name, reason))
    return refused


def _set_fields(issue: Issue,
                fields: dict[str, object]) -> list[tuple[str, str]]:
    """Set the fields on the issue, returning the refused ones with reasons.

    Jira applies an edit as a whole, so a single unusable value, such as a
    fix version the project does not have, would also cost the item its
    story points. A refused update of more than one field is therefore
    retried one field at a time, so only the values Jira really refuses
    are lost. A single field has nothing to salvage and is not retried.
    """
    if not fields:
        return []
    reason = _refusal(issue, fields)
    if reason is None:
        return []
    if len(fields) == 1:
        return _all_refused(fields, reason)
    return _set_one_by_one(issue, fields)


class _FieldWrite(NamedTuple):
    """The outcome of setting the fields an issue's edit screen offers.

    ``skipped`` are the field ids the edit screen does not offer and
    ``refused`` pairs each field id Jira refused to set with its reason.
    ``needed`` says whether the item counts as changed; it is False only
    when the edit screen offers none of the fields, so nothing was ever
    going to be written.
    """

    skipped: list[str]
    refused: list[tuple[str, str]]
    needed: bool


def _set_edit_fields(client: JIRA, issue: Issue, key: str,
                     payload: dict[str, object]) -> _FieldWrite:
    """Set the payload fields the issue's edit screen offers.

    Nothing here raises: the issue exists in Jira, so a refusal is
    reported rather than allowed to cost the caller the issue or the rest
    of the run. An edit screen that cannot be read leaves every field
    refused, and a refused update is retried one field at a time by
    :func:`_set_fields`. A written remaining estimate is read back, and
    one Jira did not store is refused too, because Jira acknowledges an
    ignored write as a success. It is shared by the create and the update
    paths.
    """
    try:
        editable = _editable_field_ids(client, key)
    except JIRAError as error:
        return _FieldWrite([], _all_refused(payload, _jira_reason(error)),
                           True)
    allowed = {name: value for name, value in payload.items()
               if name in editable}
    refused = _set_fields(issue, allowed)
    refused += _unstored_time(client, key, allowed, refused)
    return _FieldWrite(sorted(set(payload) - editable), refused, bool(allowed))


def _create_issue(ctx: _WriteContext, item: BacklogItem,
                  parent_key: Optional[str]) -> _Created:
    """Create the issue and set the fields its edit screen offers.

    The issue is created with the create-screen fields, which is the only
    step that can fail the item: after it Jira has assigned a key, and
    that key must be kept whatever else fails. The remaining mapped fields
    are then set through an update, limited to the fields the issue's edit
    screen offers. Mapped fields the edit screen does not offer (such as
    story points on an issue type without them) are returned as skipped
    and fields Jira refuses are returned with their reason, so the caller
    can report both. A sub-task's ``parent_key`` is set at create time,
    which Jira requires. The created issue object is returned too, so its
    status can be reconciled.
    """
    fields = _create_fields(ctx, item)
    if parent_key is not None:
        fields['parent'] = {'key': parent_key}
    create = {name: value for name, value in fields.items()
              if name in _CREATE_FIELD_NAMES}
    update = {name: value for name, value in fields.items()
              if name not in _CREATE_FIELD_NAMES}
    issue = ctx.client.create_issue(fields=create)
    key = _issue_key(issue)
    if not update:
        return _Created(key, issue, [], [])
    written = _set_edit_fields(ctx.client, issue, key, update)
    return _Created(key, issue, written.skipped, written.refused)


def _skipped_names(skipped: list[str], custom_names: dict[str, str]) -> str:
    """Return the skipped field ids, each with its display name if custom."""
    return ', '.join(f'{field_id} ({custom_names[field_id]})'
                     if field_id in custom_names else field_id
                     for field_id in skipped)


def _report_skipped(orig_key: str, new_key: str, skipped: list[str],
                    custom_names: dict[str, str], stderr_file: TextIO) -> None:
    """Report mapped fields the issue's edit screen did not offer.

    A custom field also shows its display name, so a bare field id such as
    ``customfield_10016`` is reported as ``customfield_10016 (Story point
    estimate)``. A plain field, which has no separate display name, is
    reported by its field name alone.
    """
    names = _skipped_names(skipped, custom_names)
    print(f'WARNING: {new_key} (added from {orig_key}) has no edit-screen '
          f'field for {names}; those values were not set.', file=stderr_file)


def _jira_reason(error: JIRAError) -> str:
    """Return a concise reason from a Jira error, not the full dump."""
    status = getattr(error, 'status_code', None)
    text = getattr(error, 'text', None) or 'Jira rejected the request'
    return f'HTTP {status}: {text}' if status else str(text)


def _remap_refs(item: BacklogItem, key_map: dict[str, str]) -> None:
    """Remap the item's parent and dependency keys via the key map.

    A key present in ``key_map`` is replaced by its assigned Jira key; a
    key not in the map is left unchanged, because it already refers to an
    issue in Jira or to an item outside this write.
    """
    if item.parent_key is not None:
        item.parent_key = key_map.get(item.parent_key, item.parent_key)
    for dep_field in DEPENDENCY_FIELDS:
        deps = getattr(item, dep_field)
        setattr(item, dep_field, [key_map.get(dep, dep) for dep in deps])


def _reconcile_status(ctx: _WriteContext, item: BacklogItem, issue: object,
                      stderr_file: TextIO) -> Optional[StatusMismatch]:
    """Match the created issue's status to the item, or report a mismatch.

    When the created issue's status already maps to the item's status
    nothing is done. Otherwise a workflow transition to a matching status
    is attempted; if none succeeds the mismatch is reported and returned.
    """
    name = _jira_status_name(ctx.column_map, ctx.custom_ids, issue)
    if _maps_to(name, item.status, ctx.status_map):
        return None
    if _try_transitions(ctx.client, item.status, issue, ctx.status_map):
        return None
    bad = StatusMismatch(item, item.status, name)
    _report_status_mismatch(bad, stderr_file)
    return bad


@dataclass
class _Refused:
    """What Jira refused while a backlog was added, collected as it came.

    ``items`` are the items whose creation Jira refused, ``status`` the
    created issues whose status could not be matched, ``fields`` the field
    values Jira refused to set on a created issue, and ``links`` the links
    it refused to write. They become the like-named lists of
    :class:`AddedToJira`.
    """

    items: list[FailedItem]
    status: list[StatusMismatch]
    fields: list[FailedField]
    links: list[FailedLink]


@dataclass
class _Added:
    """Mutable accumulator of the add-to-Jira results being built.

    ``issues`` keeps each created issue by its assigned Jira key, so a
    parent link can be set through the already-created issue, and
    ``refused`` collects everything Jira refused along the way.
    """

    stored: Backlog
    already: Backlog
    key_map: dict[str, str]
    issues: dict[str, Issue]
    refused: _Refused


def _report_failed_link(failed: FailedLink, stderr_file: TextIO) -> None:
    """Warn that one link between two Jira issues could not be written."""
    print(f'WARNING: could not link {failed.item.key} ({failed.relation}) '
          f'to {failed.target}: {failed.reason}.', file=stderr_file)


def _try_link(links: list[FailedLink], template: FailedLink,
              stderr_file: TextIO, write: Callable[[], object]) -> None:
    """Run one link write, recording a Jira refusal against the template.

    The template is a :class:`FailedLink` for the attempted link whose
    reason is filled in from the error, so a refusal is both collected in
    ``links`` and reported while the other links are still attempted. It is
    shared by the add-backlog and update-backlog paths.
    """
    try:
        write()
    except JIRAError as error:
        failed = template._replace(reason=_jira_reason(error))
        links.append(failed)
        _report_failed_link(failed, stderr_file)


def _write_dep_links(ctx: _WriteContext, item: BacklogItem, spec: _LinkSpec,
                     acc: _Added, stderr_file: TextIO) -> None:
    """Create the Jira issue links for one dependency field of an item.

    Each dependency key is linked to the item under the spec's link type.
    A Jira link is created from its inward issue to its outward issue, so
    when the dependency is the inward issue (a ``Blocks`` dependency read
    from ``inwardIssue.key`` means the dependency blocks the item) the link
    is created from the dependency to the item, and the item ends up blocked
    by the dependency. This is the exact inverse of the read, so reading the
    link back yields the same dependency. Each key is the assigned Jira key
    produced by the earlier remap.
    """
    for dep in getattr(item, spec.field):
        inward, outward = ((dep, item.key) if spec.dep_is_inward
                           else (item.key, dep))
        template = FailedLink(item, dep, spec.link_type, '')
        _try_link(acc.refused.links, template, stderr_file,
                  partial(ctx.client.create_issue_link, spec.link_type, inward,
                          outward))


def _write_parent_link(ctx: _WriteContext, item: BacklogItem, parent_key: str,
                       acc: _Added, stderr_file: TextIO) -> None:
    """Set a non-sub-task item's parent link from the column map.

    The parent field is taken from the first mapped ``parent_key`` path and
    set through an update on the already-created issue, using the parent's
    assigned Jira key.
    """
    fields = _parent_fields(ctx.column_map, ctx.custom_ids, parent_key)
    if not fields:
        return
    template = FailedLink(item, parent_key, 'parent', '')
    _try_link(acc.refused.links, template, stderr_file,
              lambda: acc.issues[item.key].update(fields=fields))


def _write_item_links(ctx: _WriteContext, item: BacklogItem,
                      specs: list[_LinkSpec], acc: _Added,
                      stderr_file: TextIO) -> None:
    """Write the parent and dependency links of one stored item.

    A non-sub-task item's parent is linked to its parent's Jira key; a
    sub-task already had its parent set at create time. Each mapped
    dependency field is written as its Jira issue links. Every stored item
    already carries its assigned Jira keys from the earlier remap.
    """
    if item.parent_key is not None and not _is_subtask(item, ctx):
        _write_parent_link(ctx, item, item.parent_key, acc, stderr_file)
    for spec in specs:
        _write_dep_links(ctx, item, spec, acc, stderr_file)


def _record_refused_fields(collected: list[FailedField], item: BacklogItem,
                           refused: list[tuple[str, str]],
                           custom_names: dict[str, str],
                           stderr_file: TextIO) -> None:
    """Collect and report the field values Jira refused on one issue.

    The issue keeps its key and the rest of its write still runs, so only
    these values are lost. Each is collected in ``collected`` and warned
    about, naming a custom field by its display name as a skipped field is
    named. It is shared by the add-backlog and update-backlog paths.
    """
    for field_id, reason in refused:
        failed = FailedField(item, _skipped_names([field_id], custom_names),
                             reason)
        collected.append(failed)
        print(f'WARNING: {item.key} field {failed.field} was not set: '
              f'{reason}.', file=stderr_file)


def _parent_refusal(parent: Optional[str], acc: _Added) -> Optional[str]:
    """Return why a sub-task is not created, when its parent was refused.

    The parent of a sub-task is created earlier in the same run, so a
    parent whose creation Jira refused does not exist, and a sub-task
    under it would only be refused for a parent Jira cannot find.
    """
    if parent is not None and \
            any(fail.item.key == parent for fail in acc.refused.items):
        return f'its parent {parent!r} was not created in Jira'
    return None


def _add_item(ctx: _WriteContext, item: BacklogItem, existing: set[str],
              acc: _Added, stderr_file: TextIO) -> None:
    """Create one not-yet-present item and record it in the accumulator.

    An already-present item is copied into ``already``. A refused create,
    and a sub-task whose parent's create was refused, is recorded in
    ``failed``. A created item is copied with its Jira key,
    recorded in ``stored``, ``key_map`` and ``issues``, and its status is
    reconciled. Only a refused create fails the item: once Jira has
    created the issue the key is kept, and the fields its edit screen does
    not offer or Jira refuses are reported instead.
    """
    if item.key in existing:
        acc.already.append(copy.deepcopy(item))
        return
    parent = _subtask_parent(item, ctx, acc.key_map)
    reason = _parent_refusal(parent, acc)
    if reason is not None:
        acc.refused.items.append(FailedItem(copy.deepcopy(item), reason))
        return
    try:
        created = _create_issue(ctx, item, parent)
    except JIRAError as error:
        failed = FailedItem(copy.deepcopy(item), _jira_reason(error))
        acc.refused.items.append(failed)
        return
    if created.skipped:
        _report_skipped(item.key, created.key, created.skipped,
                        ctx.custom_names, stderr_file)
    stored_item = _stored_copy(item, created.key)
    acc.stored.append(stored_item)
    acc.key_map[item.key] = created.key
    acc.issues[created.key] = created.issue
    _record_refused_fields(acc.refused.fields, stored_item, created.refused,
                           ctx.custom_names, stderr_file)
    bad = _reconcile_status(ctx, stored_item, created.issue, stderr_file)
    if bad is not None:
        acc.refused.status.append(bad)


def _write_new_items(ctx: _WriteContext, backlog: Backlog, existing: set[str],
                     stderr_file: TextIO) -> AddedToJira:
    """Create the not-yet-present items, reporting the ones that fail.

    Sub-tasks are created last, after their parents exist, and each is
    created with its parent key. Once every issue exists, each stored
    copy's parent and dependency keys are remapped to the assigned Jira
    keys, so the returned backlog of stored items is internally consistent.
    The parent and dependency links are then written to Jira using those
    keys; a link Jira refuses is collected in ``failed_links``.
    """
    acc = _Added([], [], {}, {}, _Refused([], [], [], []))
    for item in _subtasks_last(ctx, backlog):
        _add_item(ctx, item, existing, acc, stderr_file)
    for stored_item in acc.stored:
        _remap_refs(stored_item, acc.key_map)
    specs = _link_specs(ctx.column_map)
    for stored_item in acc.stored:
        _write_item_links(ctx, stored_item, specs, acc, stderr_file)
    bad = acc.refused
    return AddedToJira(acc.stored, acc.already, bad.items, acc.key_map,
                       bad.status, bad.fields, bad.links)


def _project_versions(ctx: _WriteContext) -> Optional[set[str]]:
    """Return the Jira project's version names, or None when unreadable."""
    try:
        return {str(version.name)
                for version in ctx.client.project_versions(ctx.project)}
    except JIRAError:
        return None


def _warn_unknown_releases(ctx: _WriteContext, backlog: Backlog,
                           stderr_file: TextIO) -> None:
    """Warn for item releases that are not versions of the Jira project.

    Jira refuses a fix version its project does not have, which would
    otherwise only show up as a refused field on every released item.
    Releases are added to Jira by a separate operation, so this only
    reports them and the write goes ahead. Nothing is reported when the
    release is not a mapped field or the versions cannot be read.
    """
    if not ctx.column_map.get('release'):
        return
    known = _project_versions(ctx)
    if known is None:
        return
    unknown = sorted({item.release for item in backlog
                      if item.release and item.release not in known})
    if unknown:
        print(f'WARNING: not a version of Jira project {ctx.project}: '
              f'{", ".join(unknown)}; add those releases to Jira first, or '
              'Jira refuses the release of the items in them.',
              file=stderr_file)


# pylint: disable-next=too-many-arguments
def add_backlog_to_jira(connections: JiraConnections, preset_name: str,
                        backlog: Backlog, *, on_existing_key: OnExistingKey,
                        rank_anchor: Optional[JiraRankAnchor] = None,
                        levels: Optional[Levels] = None,
                        status_map: Optional[dict[str, Status]] = None,
                        use_remaining_time: bool = False,
                        stderr_file: TextIO = sys.stderr) -> AddedToJira:
    """Add the backlog items to Jira, one created issue per new item.

    Before creating anything the issue types are validated against the
    project and every item's key is looked up in Jira. In ``RAISE`` mode,
    if any key already exists the function raises before creating anything.
    In ``SKIP`` mode the already-present items are left untouched. Each
    added item is created from the preset's write backlog column map and
    default project, and a copy of it carrying the key Jira assigned is
    collected. Each issue is created with the fields a create screen
    accepts and the remaining mapped fields are then set through an update.
    Sub-tasks are created last, after their parents exist, and each is
    created with its parent issue key. An item whose creation Jira refuses
    is collected in ``failed`` with a concise reason, and the other items
    are still added, except a sub-task of such an item, which is collected
    in ``failed`` too, as its parent does not exist. Once every issue
    exists, each stored copy's parent and dependency keys are remapped to
    the assigned Jira keys, and each created issue is transitioned to a
    Jira status matching the item's status; an issue that cannot be
    matched is collected in ``status_mismatch``. A field value Jira
    refuses on a created issue is collected in ``failed_fields`` and does
    not cost the item its issue,
    and a release that is not a version of the project is warned about
    before anything is created. Finally the parent link of each
    non-sub-task and the mapped dependency links are written to Jira using
    the assigned keys, deriving the Jira link type and direction from the
    column map; a link Jira refuses is collected in ``failed_links``. The
    argument backlog is never modified.

    Args:
        connections: The pool of live Jira clients and the configuration
            holding the preset, connection and backlog column map.
        preset_name: The name of the Jira preset to use.
        backlog: The backlog items to add. Not modified.
        on_existing_key: Whether to raise or skip when a key already
            exists in Jira.
        rank_anchor: When given, the supplied items present in Jira are
            also ranked in Jira in the supplied backlog order, at this
            anchor; None (the default) leaves the Jira rank order alone. A
            ranking Jira refuses is reported as a warning and does not undo
            the completed add.
        levels: The levels used to resolve the issue type from the item
            level, or None for the default levels.
        status_map: Extra Jira status names mapped to internal statuses,
            used to reconcile a created issue's status, or None for the
            built-in status-name matching only.
        use_remaining_time: Whether remaining time estimates are used, as
            ``enable_remaining_time`` in the configuration says. When
            False (the default) a mapped remaining time is not written.
        stderr_file: Stream used for user-facing diagnostics.

    Returns:
        The stored items with their Jira keys and remapped references, the
        already-present items, the items whose creation failed with a
        reason, the map from each stored item's original key to its Jira
        key, the created issues whose status could not be matched, the
        field values Jira refused to set, and the parent and dependency
        links Jira refused to write.

    Raises:
        KeyError: If the preset or a referenced connection or map is
            missing.
        UnknownIssueTypeError: If an item's issue type is not valid in the
            project.
        ExistsInJiraError: In ``RAISE`` mode, if any key already exists in
            Jira.
    """
    ctx, valid_types = _build_ctx(connections, preset_name, levels, status_map,
                                  use_remaining_time)
    _validate_issue_types(valid_types, backlog, ctx.types.levels,
                          ctx.types.issue_type_map)
    existing = _existing_keys(ctx.client, backlog)
    if on_existing_key is OnExistingKey.RAISE and existing:
        _raise_existing(existing, stderr_file)
    _warn_unknown_releases(ctx, [item for item in backlog
                                 if item.key not in existing], stderr_file)
    result = _write_new_items(ctx, backlog, existing, stderr_file)
    if rank_anchor is not None:
        env = RankEnv(connections, preset_name, rank_anchor, levels,
                      status_map, stderr_file)
        rank_backlog_or_warn(env, _present_after_add(result, backlog),
                             result.key_map)
    return result


def _present_after_add(result: AddedToJira, backlog: Backlog) -> Backlog:
    """Return the supplied items that reached Jira, in supplied order."""
    failed = {fail.item.key for fail in result.failed}
    return [item for item in backlog if item.key not in failed]


def _build_ctx(connections: JiraConnections, preset_name: str,
               levels: Optional[Levels],
               status_map: Optional[dict[str, Status]],
               use_remaining_time: bool) -> tuple[_WriteContext, set[str]]:
    """Return the write context and the project's valid issue-type names.

    The preset names the connection, the backlog write map, the default
    project and an optional level-to-issue-type map, all looked up in the
    pool's configuration. The write map leaves out the remaining time
    unless remaining time estimates are used, exactly as reading does. The
    valid issue-type names come from the project's create metadata and are
    used to validate the items before anything is created.
    """
    jira_config = connections.jira_config
    preset = jira_config.get_preset(preset_name)
    client = connections.client(preset.connection_name)
    column_map = _backlog_map(jira_config.backlog_column_maps[
        preset.write_backlog_map_name()], use_remaining_time)
    issue_type_map: JiraIssueTypeMap = jira_config.issue_type_maps.get(
        preset.issue_type_map_name, {})
    type_meta = _issue_type_meta(client, preset.def_project)
    custom_ids = _custom_ids(client.fields())
    custom_names = {field_id: name for name, field_id in custom_ids.items()}
    types = _TypeInfo(DEFAULT_LEVELS if levels is None else levels,
                      issue_type_map, _subtask_types(type_meta))
    ctx = _WriteContext(client=client, column_map=column_map,
                        project=preset.def_project, custom_ids=custom_ids,
                        custom_names=custom_names, types=types,
                        status_map=status_map)
    return ctx, set(type_meta)


def apply_jira_keys(backlog: Backlog, key_map: dict[str, str]) -> None:
    """Rekey each backlog item in place using the original-to-Jira map.

    Every item's own key, parent key and dependency keys are remapped: a
    key present in ``key_map`` gets its mapped Jira key, a key not in the
    map is left unchanged, and the order is preserved. This keeps a shown
    backlog consistent with the stored copies the add returns.
    """
    for item in backlog:
        item.key = key_map.get(item.key, item.key)
        _remap_refs(item, key_map)


def jira_custom_fields(connections: JiraConnections,
                       preset_name: str) -> list[tuple[str, str]]:
    """Return (field id, display name) pairs for the Jira custom fields.

    This is the map the reader uses internally to resolve a custom field
    named in a column map (such as 'Story point estimate') to its field
    id. Printing it confirms what a mapped name resolves to.
    """
    preset = connections.jira_config.get_preset(preset_name)
    client = connections.client(preset.connection_name)
    ids = _custom_ids(client.fields())
    return sorted((field_id, name) for name, field_id in ids.items())


def jira_editable_fields(connections: JiraConnections, preset_name: str,
                         issue_key: str) -> list[tuple[str, str]]:
    """Return (field id, display name) pairs an issue's edit screen offers.

    A field missing from the returned list is not on the issue's edit
    screen for its issue type, so it cannot be set through the issue edit
    REST endpoint. This explains why a mapped field is skipped on write.
    """
    preset = connections.jira_config.get_preset(preset_name)
    client = connections.client(preset.connection_name)
    meta = client.editmeta(issue_key)
    fields = meta.get('fields', {})
    return sorted((str(field_id), str(info.get('name', '')))
                  for field_id, info in fields.items())
