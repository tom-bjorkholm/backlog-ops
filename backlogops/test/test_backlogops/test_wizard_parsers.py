#! /usr/local/bin/python3
"""Tests for the wizard field readers, table parsers and navigator basics.

The focused tests check the single-value readers, the whole-table parsers,
the rules of the levels and status-map matrices, and the navigator's
back-at-start and diagnostics stream. The :class:`TableScript` and
:class:`MatrixScript` bridges feed the read helpers an invalid table or
matrix then a valid one, so their whole-table and whole-matrix re-ask paths
run.
"""

# Copyright (c) 2026, Tom Björkholm
# MIT License

import io
from typing import Optional
import pytest
from wizard_ui_bridge import PrefillValueType, TableCell, WizardBack, \
    WizardUiBridgeConsole
from backlogops import Status
from backlogops.jira_io_config import JiraAttrPath, JiraAttrType
from backlogops.levels import DEFAULT_LEVELS
from backlogops.wizard_navigator import _Navigator
from backlogops.wizard_forms import FormResult
from backlogops.wizard_helpers import (
    _backlog_map_fields, _parse_column_renames, _parse_input_renames,
    _parse_status_map, _read_int, _read_jira_map, _read_text)
from backlogops.wizard_helpers import (
    _BACKLOG_TABLE, _RELEASE_TABLE, _RenameKind, _RenameTable, _levels_rule,
    _parse_level_int, _read_levels, _read_preset_name, _read_renames,
    _read_status_map, _rename_check, _split_aliases, _status_row_rule)
from backlogops.wizard_helpers import (
    _issue_type_cells, _parse_issue_types, _read_issue_type_map)
from .wizard_test_helpers import MatrixScript, TableScript, bridge, \
    cell_start


def test_read_text_default() -> None:
    """Test an empty answer returns the given default."""
    assert _read_text(bridge(['']), 'Q', 'D', False) == 'D'


def test_read_text_empty() -> None:
    """Test an empty answer is accepted when empty is allowed."""
    assert _read_text(bridge(['']), 'Q', None, True) == ''


def test_read_text_reask() -> None:
    """Test an empty required answer is re-asked until non-empty."""
    assert _read_text(bridge(['', 'value']), 'Q', None, False) == 'value'


def test_read_int_reask() -> None:
    """Test a non-integer and a too-small value are both re-asked."""
    assert _read_int(bridge(['x', '0', '5']), 'Q', 10, 1, None) == 5


def test_backlog_map_fields() -> None:
    """Test the backlog rename fields offer level and level name first."""
    fields = _backlog_map_fields()
    assert fields[0] == 'key'
    assert fields[1:3] == ['level', 'level name']
    assert 'extra_fields' not in fields


def test_rename_three_cases() -> None:
    """Test equal keeps, a change renames and a blank drops a column."""
    table: list[list[Optional[str]]] = [['key', 'key'], ['level', 'Size'],
                                        ['title', None]]
    assert _parse_column_renames(table) == {'level': 'Size', 'title': None}


def test_rename_blank_source() -> None:
    """Test a row without an internal field name is ignored."""
    table: list[list[Optional[str]]] = [[None, 'X'], ['key', 'key']]
    assert _parse_column_renames(table) == {}


def test_rename_empty_target() -> None:
    """Test an empty-string output column drops the field."""
    table: list[list[Optional[str]]] = [['key', '']]
    assert _parse_column_renames(table) == {'key': None}


def test_rename_dup_source() -> None:
    """Test a repeated internal field rejects the whole table."""
    table: list[list[Optional[str]]] = [['key', 'A'], ['key', 'B']]
    assert _parse_column_renames(table) is None


def test_rename_dup_target() -> None:
    """Test two columns sharing a name rejects the whole table."""
    table: list[list[Optional[str]]] = [['key', 'X'], ['title', 'X']]
    assert _parse_column_renames(table) is None


def test_in_rename_cases() -> None:
    """Test equal omits, a change maps and a blank field drops a column."""
    table: list[list[Optional[str]]] = [['key', 'key'], ['level', 'Type'],
                                        ['', 'Junk']]
    assert _parse_input_renames(table) == {'Type': 'level', 'Junk': None}


def test_in_rename_extra() -> None:
    """Test an added row reads a file column into an extra field."""
    table: list[list[Optional[str]]] = [['note', 'My Note']]
    assert _parse_input_renames(table) == {'My Note': 'note'}


def test_in_rename_absent() -> None:
    """Test a field with a blank file column is left unmapped."""
    table: list[list[Optional[str]]] = [['key', ''], ['level', 'L']]
    assert _parse_input_renames(table) == {'L': 'level'}


def test_in_rename_shared() -> None:
    """Test several file columns may map to the same internal field."""
    table: list[list[Optional[str]]] = [['level', 'Size'], ['level', 'Type']]
    assert _parse_input_renames(table) == {'Size': 'level', 'Type': 'level'}


def test_in_rename_dup_src() -> None:
    """Test a repeated file column rejects the whole table."""
    table: list[list[Optional[str]]] = [['key', 'X'], ['level', 'X']]
    assert _parse_input_renames(table) is None


def _status_rows(pairs: list[tuple[Optional[str], Optional[str]]]
                 ) -> list[FormResult]:
    """Return status-map matrix rows of file status names and statuses."""
    return [FormResult({'name': name, 'status': status})
            for name, status in pairs]


def test_parse_status_ok() -> None:
    """Test status-map rows map file status names to Status."""
    rows = _status_rows([('Testing', 'IN_PROGRESS'), ('Spike', 'TODO')])
    assert _parse_status_map(rows) == {'Testing': Status.IN_PROGRESS,
                                       'Spike': Status.TODO}


def test_parse_status_blank() -> None:
    """Test a row with a blank file status name is ignored."""
    rows = _status_rows([(None, 'TODO'), (None, None), ('Testing', 'DONE')])
    assert _parse_status_map(rows) == {'Testing': Status.DONE}


def test_parse_status_empty() -> None:
    """Test an empty status matrix yields an empty map."""
    assert _parse_status_map([]) == {}


@pytest.mark.parametrize('name, status, ok', [
    ('n', None, False),
    (None, 'TODO', True),
    ('n', 'TODO', True),
    (None, None, True)])
def test_status_row_rule(name: Optional[str], status: Optional[str],
                         ok: bool) -> None:
    """Test a status row with a file status name needs a status."""
    row = FormResult({'name': name, 'status': status})
    assert (_status_row_rule(row) is None) is ok


def test_back_at_start() -> None:
    """Test a back request before any answer simply restarts the body."""
    nav = _Navigator(bridge([]))
    calls: list[int] = []

    def body(_nav: _Navigator, _default: object) -> str:
        """Raise back once, then return on the replayed run."""
        calls.append(1)
        if len(calls) == 1:
            raise WizardBack()
        return 'done'
    assert nav.run(body) == 'done'
    assert len(calls) == 2


def test_nav_error_file() -> None:
    """Test the navigator exposes the bridge's diagnostics stream."""
    errors = io.StringIO()
    scripted = WizardUiBridgeConsole(io.StringIO(), io.StringIO(), errors)
    assert _Navigator(scripted).error_file() is errors


@pytest.mark.parametrize('table, pos, ok', [
    ([['', 'X']], (0, 1), False),
    ([['key', 'X']], (0, 1), True),
    ([['', 'X']], (0, 0), True)])
def test_rename_check(table: list[list[Optional[str]]], pos: tuple[int, int],
                      ok: bool) -> None:
    """Test an output column with no internal field name is rejected."""
    assert _rename_check(table, pos)[0] is ok


@pytest.mark.parametrize('text, expected', [
    (None, None), ('abc', None), (' 5 ', 5), ('-2', -2)])
def test_parse_level_int(text: Optional[str], expected: Optional[int]) -> None:
    """Test a signed whole number parses, anything else gives None."""
    assert _parse_level_int(text) == expected


@pytest.mark.parametrize('text, expected', [
    (None, []), ('', []), (' a , , b ', ['a', 'b'])])
def test_split_aliases(text: Optional[str], expected: list[str]) -> None:
    """Test aliases split on commas, trimming blanks; None gives empty."""
    assert _split_aliases(text) == expected


def _level_rows(levels: list[tuple[int, str]]) -> list[FormResult]:
    """Return levels matrix rows of level numbers and names."""
    return [FormResult({'level': number, 'name': name, 'aliases': None})
            for number, name in levels]


@pytest.mark.parametrize('levels, problem', [
    ([(1, 'Story'), (2, 'Epic')], None),
    ([(1, 'Story'), (1, 'Epic')], 'more than once'),
    ([(1, 'Story'), (2, 'story')], 'duplicates')])
def test_levels_rule(levels: list[tuple[int, str]],
                     problem: Optional[str]) -> None:
    """Test the levels matrix rejects a repeated number or name."""
    message = _levels_rule(_level_rows(levels))
    if problem is None:
        assert message is None
    else:
        assert message is not None and problem in message


def test_read_preset_dup() -> None:
    """Test a preset name already in use is re-asked until it is free."""
    assert _read_preset_name(bridge(['used', 'fresh']), 'Q', {'used'}) == \
        'fresh'


def test_levels_reask() -> None:
    """Test a levels matrix with an empty level is asked again."""
    scripted = MatrixScript([[[None, 'N', None]], [[1, 'Story', 'S, T']]])
    levels = _read_levels(scripted)
    assert [(level.name, level.aliases) for level in levels] == \
        [('Story', ['S', 'T'])]
    assert scripted.reasons[1] == 'Row 1, Level: Please enter a value.'


def test_levels_default_rows() -> None:
    """Test the levels matrix starts with a row per default level."""
    scripted = MatrixScript([[[1, 'Story', None]]])
    _read_levels(scripted)
    request = scripted.requests[0]
    assert request.dimensions.default.rows == len(DEFAULT_LEVELS) + 1
    first = list(DEFAULT_LEVELS.values())[0].name
    assert cell_start(request, 1, 1) == first


def test_renames_reask() -> None:
    """Test a rename table with a repeated field is re-asked until valid.

    The valid table keeps every field at its own name, so it renames
    nothing and the resulting map is empty.
    """
    scripted = TableScript([[['key', 'X'], ['key', 'Y']], [['key', 'key']]])
    table = _RenameTable('Releases', ['key', 'title'], False)
    assert not _read_renames(scripted, _RenameKind(table, 'External', False))


@pytest.mark.parametrize('table, is_input, start, adds', [
    (_BACKLOG_TABLE, True, 'Backlog table, column reading (', True),
    (_RELEASE_TABLE, True, 'Releases table, column reading (', False),
    (_BACKLOG_TABLE, False, 'Backlog table, column renaming (', True),
    (_RELEASE_TABLE, False, 'Releases table, column renaming (', False)])
def test_rename_names_table(table: _RenameTable, is_input: bool, start: str,
                            adds: bool) -> None:
    """Test a rename table names its table above it.

    Adding a row is only offered where the table accepts extra rows.
    """
    scripted = TableScript([[[field, field] for field in table.fields]])
    _read_renames(scripted, _RenameKind(table, 'Column', is_input))
    question = scripted.questions[0]
    assert question.startswith(start)
    assert ('add a row' in question) == adds


@pytest.mark.parametrize('first, reason', [
    ([['Name', None]], 'Row 1: Choose the internal status'),
    ([['Name', 'DONE'], ['NAME', 'TODO']], "'NAME' is used more than once")])
def test_status_reask(first: list[list[Optional[PrefillValueType]]],
                      reason: str) -> None:
    """Test a status matrix with a missing status or a repeated name.

    The file status names are compared ignoring case.
    """
    scripted = MatrixScript([list(first), [['Name', 'TODO']]])
    assert _read_status_map(scripted, 'Q?') == {'Name': Status.TODO}
    shown = scripted.reasons[1]
    assert shown is not None and reason in shown


def test_status_default_cells() -> None:
    """Test a status map question starts with its default rows."""
    scripted = MatrixScript([[['To Do', 'TODO']]])
    assert _read_status_map(scripted, 'Q?', {'To Do': Status.TODO}) == {
        'To Do': Status.TODO}
    request = scripted.requests[0]
    assert cell_start(request, 1, 0) == 'To Do'
    assert cell_start(request, 1, 1) == 'TODO'


def test_jira_map_reask() -> None:
    """Test an invalid Jira column-map table is re-asked until it parses."""
    scripted = TableScript([[['key', 'ATTRIBUTE', '']],
                            [['key', 'ATTRIBUTE', 'key']]])
    result = _read_jira_map(scripted, 'Release', ['key'], {})
    assert result == {
        'key': (JiraAttrPath(JiraAttrType.ATTRIBUTE, ('key',)),)}
    assert scripted.questions[0].startswith('Release column map, Jira ')
    kind = scripted.seen[1][0][1]
    assert kind.value == 'ATTRIBUTE'
    assert kind.choices is not None and 'FIELD' in kind.choices
    assert kind.nullable


def test_itmap_cells() -> None:
    """Test the issue-type table seeds a row per level, name as default."""
    cells = _issue_type_cells(DEFAULT_LEVELS)
    assert cells[0] == [TableCell(value='0'), TableCell(value='Sub-Task'),
                        TableCell(value='Sub-Task')]
    assert [row[0].value for row in cells] == ['0', '1', '2', '3']


def test_itmap_read() -> None:
    """Test an edited issue type overrides the level name for that level."""
    scripted = TableScript([[['0', 'Sub-Task', 'Deluppgift'],
                             ['1', 'Story', 'Story']]])
    assert _read_issue_type_map(scripted, DEFAULT_LEVELS) == {0: 'Deluppgift'}


@pytest.mark.parametrize('table, expected', [
    ([['0', 'Sub-Task', 'Deluppgift']], {0: 'Deluppgift'}),
    ([['1', 'Story', 'Story']], {}),
    ([['2', 'Epic', '']], {}),
    ([['2', 'Epic', '  Epos  ']], {2: 'Epos'}),
    ([['x', 'Bad', 'Type']], {})])
def test_itmap_parse(table: list[list[Optional[str]]],
                     expected: dict[int, str]) -> None:
    """Test only real overrides are kept and identity rows are dropped."""
    assert _parse_issue_types(table) == expected


def test_output_rename_seeded() -> None:
    """Test a stored output map pre-fills rows and blanks a dropped one.

    A field present in the seed shows its stored target, a dropped field
    shows a blank target, a field absent from the seed keeps its own name,
    and a stored key that is no longer a field is kept as an extra row.
    """
    fields = ['key', 'title', 'note']
    seed: dict[str, Optional[str]] = {'key': 'Key', 'title': None,
                                      'extra': 'Extra'}
    kind = _RenameKind(_RenameTable('Backlog', fields, True), 'External',
                       False)
    scripted = TableScript([[['key', 'key']]])
    _read_renames(scripted, kind, seed)
    assert scripted.seen[0] == [
        [TableCell(value='key'), TableCell(value='Key')],
        [TableCell(value='title'), TableCell(value='')],
        [TableCell(value='note'), TableCell(value='note')],
        [TableCell(value='extra'), TableCell(value='Extra')]]


def test_input_rename_seeded() -> None:
    """Test a stored input map pre-fills rows, incl. shared and dropped.

    Each file column shows against its internal field, a field with no
    stored source keeps its own name, a source for a no-longer field is
    kept as an extra row, and a dropped source shows a blank field.
    """
    fields = ['key', 'title']
    seed: dict[str, Optional[str]] = {'Key col': 'key',
                                      'Extra src': 'gone', 'Junk': None}
    kind = _RenameKind(_RenameTable('Backlog', fields, True), 'File column',
                       True)
    scripted = TableScript([[['key', 'key']]])
    _read_renames(scripted, kind, seed)
    assert scripted.seen[0] == [
        [TableCell(value='key'), TableCell(value='Key col')],
        [TableCell(value='title'), TableCell(value='title')],
        [TableCell(value='gone'), TableCell(value='Extra src')],
        [TableCell(value=''), TableCell(value='Junk')]]
