#! /usr/local/bin/python3
"""Interactively build a workforce or a full backlog-ops configuration.

The public helpers :func:`available_teams_wizard` and
:func:`backlog_ops_wizard` ask the user for the company work hours, the
persons and their personal work-hour exceptions, the teams with their
members, and, for the full configuration, whether remaining time
estimates are also used, the named TableIO presets, the backlog item
levels, the guess for an unestimated item, the status-name map, the GUI
display and the Jira integration. They drive any ``WizardUiBridge`` of
``wizard_ui_bridge``, so the same wizard logic runs on a console text
interface, a Textual full-screen interface or a graphical user interface.

The repeated parts of the workforce (the company periods, the persons and
their work-hour exceptions, and the members, full-time-equivalent
exceptions and aliases of a team) are each asked as one list matrix, where
the user sees every item and adds or deletes rows. Entering a start date
fills an empty end date with the following day. The teams themselves are
asked by first requesting a count and then collecting exactly that many
teams, so there are no open-ended "add another?" prompts.
The navigation machinery and the per-field readers live in
:mod:`backlogops.wizard_helpers`; the input and output preset questions live
in :mod:`backlogops.io_preset_wizard`, and the questions about estimates in
:mod:`backlogops.estimate_wizard`.
"""

# Copyright (c) 2026, Tom Björkholm
# MIT License

from datetime import date, timedelta
from functools import partial
from typing import Optional
from wizard_ui_bridge import PrefillValueType, WizardAbort, WizardUiBridge
from backlogops.available_teams import AvailableTeams
from backlogops.backlog_ops_config import BacklogOpsConfig, \
    DEF_STATUS_INPUT_MAP
from backlogops.io_config import GuiDisplayConfig
from backlogops.levels import DEFAULT_LEVELS, Level
from backlogops.person import Person
from backlogops.team import FteException, Membership, Team
from backlogops.work_hours import CompanyWorkHours, DEFAULT_WORK_WEEK, \
    ExceptionWorkHours, ScheduleWorkHours, WeekDay
from backlogops.wizard_helpers import _BACKLOG_TABLE, _RELEASE_TABLE
from backlogops.wizard_navigator import _Navigator, _ask_display
from backlogops.wizard_forms import FormField, FormResult, choice_field, \
    date_field, int_field, number_field, opt_date_field, text_field, \
    yes_no_field
from backlogops.wizard_matrix import ListMatrix, all_rules, each_row, \
    unique_rule
from backlogops.io_preset_wizard import _build_input_presets, \
    _build_output_presets
from backlogops.jira_wizard import _build_jira_config
from backlogops.estimate_wizard import _build_def_points, _build_remaining, \
    _team_focus, _team_focus_fields, _team_focus_rule, _team_focus_seed


_GUI_COLUMN_HEADER = 'Shown column (blank hides it)'
"""Header of the renamed-column column in a GUI rename table."""


_GLOBAL_STATUS_QUESTION = 'Global extra status name mapping (all inputs):'
"""Wizard prompt for the library-wide status-name map."""


_REMAINING_HEAD = 'Configure the remaining time estimates.'
"""Stage heading shown while collecting the remaining time settings."""


_WORKFORCE_HEAD = 'Configure the available workforce.'
"""Stage heading shown while collecting the workforce."""


_INPUT_PRESETS_HEAD = 'Configure the named input configurations.'
"""Stage heading shown while collecting the input presets."""


_OUTPUT_PRESETS_HEAD = 'Configure the named output configurations.'
"""Stage heading shown while collecting the output presets."""


_LEVELS_HEAD = 'Configure the backlog item levels.'
"""Stage heading shown while collecting the backlog item levels."""


_DEF_POINTS_HEAD = 'Configure the default story points.'
"""Stage heading shown while collecting the default story points."""


_STATUS_MAP_HEAD = 'Configure the global status name mapping.'
"""Stage heading shown while collecting the global status map."""


_GUI_DISPLAY_HEAD = 'Configure the GUI display.'
"""Stage heading shown while collecting the GUI display."""


_JIRA_HEAD = 'Configure the Jira integration.'
"""Stage heading shown while collecting the Jira configuration."""


def available_teams_wizard(ui_bridge: WizardUiBridge, *,
                           default: Optional[AvailableTeams] = None,
                           backward: bool = False) -> AvailableTeams:
    """Interactively create an available workforce configuration.

    Args:
        ui_bridge: Bridge between the wizard and the user interface.
        default: Workforce whose values pre-fill the wizard. This can be
            what a configuration file already holds, what the user answered
            before going back in an enclosing wizard, or a starting point
            the application suggests.
        backward: When True, the wizard starts at its last question instead
            of the first. This is set to True when the user asked to go back
            into this wizard from a later question in an enclosing wizard.

    Returns:
        The workforce entered by the user. Field values are individually
        valid, but whole-workforce consistency is only enforced when the
        result is stored.

    Raises:
        EOFError: The input ended, or the user abandoned the wizard.
    """
    navigator = _Navigator(ui_bridge)
    try:
        return navigator.run(_collect_teams, default, backward)
    except WizardAbort as abort:
        raise EOFError('Configuration abandoned by the user.') from abort


def backlog_ops_wizard(ui_bridge: WizardUiBridge, *,
                       default: Optional[BacklogOpsConfig] = None,
                       backward: bool = False) -> BacklogOpsConfig:
    """Interactively create a backlog-ops configuration.

    The user first says whether backlog items are also estimated in
    remaining time, beside the story points that are used either way, and
    if so with which default focus factor and guess for an item that has
    no remaining time. The workforce is then
    entered as by :func:`available_teams_wizard`, where each team is also
    asked for a focus factor of its own when remaining time is used. The
    user may then add any number of named input and output TableIO
    configuration presets, edit the backlog item levels, say what an
    unestimated backlog item is worked with, adjust the global
    status-name map, and finally choose how the GUI renames columns,
    shows levels and whether it leaves out empty columns. Each input preset
    asks how it reads the backlog and releases file columns into the
    internal fields, and each output preset asks how it renames those
    columns, how levels are written and whether a column that is empty on
    every row is left out; the column tables start pre-filled
    with the internal field names so leaving them unchanged renames
    nothing. The levels start filled in with the default levels; when the
    user leaves them at the defaults they are stored as "use the defaults"
    rather than written out. Finally the user may configure the Jira
    integration: named connections, column maps and from-Jira read presets.

    Args:
        ui_bridge: Bridge between the wizard and the user interface.
        default: Configuration whose values pre-fill the wizard. This can be
            what a configuration file already holds, what the user answered
            before going back in an enclosing wizard, or a starting point
            the application suggests.
        backward: When True, the wizard starts at its last question instead
            of the first. This is set to True when the user asked to go back
            into this wizard from a later question in an enclosing wizard.

    Returns:
        The backlog-ops configuration, ready to be written to a file.

    Raises:
        EOFError: The input ended, or the user abandoned the wizard.
    """
    navigator = _Navigator(ui_bridge)
    try:
        return navigator.run(_collect_config, default, backward)
    except WizardAbort as abort:
        raise EOFError('Configuration abandoned by the user.') from abort


def _collect_teams(nav: _Navigator, default: Optional[AvailableTeams], *,
                   focus: Optional[float] = None) -> AvailableTeams:
    """Ask for the company, the persons and the teams of a workforce.

    ``focus`` is the default focus factor when each team is to be asked
    for a focus factor of its own, and None when it is not asked. A team
    that is not asked keeps the focus factor it had.
    """
    nav.show(_WORKFORCE_HEAD)
    company = _build_company(nav, default)
    persons = nav.level(lambda: _build_persons(nav, default))
    names = [person.name for person in persons.values()]
    teams = nav.level(lambda: _build_teams(nav, names, default, focus))
    return AvailableTeams(persons=persons, teams=teams,
                          company_work_hours=company)


def _collect_config(nav: _Navigator,
                    default: Optional[BacklogOpsConfig]) -> BacklogOpsConfig:
    """Ask remaining time, workforce, presets, levels, guess and display.

    Remaining time is asked first, because a team is asked for a focus
    factor of its own only when remaining time is used.
    """
    nav.show(_REMAINING_HEAD)
    remaining = _build_remaining(nav, default.remaining_time if default
                                 else None)
    focus = remaining.default_focus_factor \
        if remaining.enable_remaining_time else None
    teams = _collect_teams(nav, default.available_teams if default else None,
                           focus=focus)
    config = BacklogOpsConfig(available_teams=teams)
    config.remaining_time = remaining
    nav.show(_INPUT_PRESETS_HEAD)
    config.input_configs = nav.level(lambda: _build_input_presets(
        nav, default.input_configs if default else None))
    nav.show(_OUTPUT_PRESETS_HEAD)
    config.output_configs = nav.level(lambda: _build_output_presets(
        nav, default.output_configs if default else None))
    nav.show(_LEVELS_HEAD)
    config.levels = _levels_or_none(nav.ask_levels(
        seed=default.levels if default else None))
    nav.show(_DEF_POINTS_HEAD)
    config.default_story_points = _build_def_points(
        nav, default.default_story_points if default else None)
    nav.show(_STATUS_MAP_HEAD)
    config.status_input_map = nav.ask_status_map(
        _GLOBAL_STATUS_QUESTION, DEF_STATUS_INPUT_MAP,
        seed=default.status_input_map if default else None)
    nav.show(_GUI_DISPLAY_HEAD)
    config.gui_display = _build_gui_display(
        nav, default.gui_display if default else None)
    nav.show(_JIRA_HEAD)
    config.jira = _build_jira_config(nav, config.get_levels(),
                                     default.jira if default else None)
    return config


def _build_gui_display(nav: _Navigator, default: Optional[GuiDisplayConfig]
                       ) -> GuiDisplayConfig:
    """Ask the GUI renaming, level display and omission, and return it."""
    gui_display = GuiDisplayConfig()
    gui_display.backlog_to_external = nav.level(
        lambda: nav.ask_renames(_BACKLOG_TABLE, _GUI_COLUMN_HEADER,
                                seed=default.backlog_to_external
                                if default else None))
    gui_display.release_to_external = nav.level(
        lambda: nav.ask_renames(_RELEASE_TABLE, _GUI_COLUMN_HEADER,
                                seed=default.release_to_external
                                if default else None))
    gui_display.level_display, gui_display.omit_none_column = _ask_display(
        nav, 'shown', default, True)
    return gui_display


def _levels_or_none(levels: list[Level]) -> Optional[list[Level]]:
    """Return the levels, or None when they match the default levels."""
    if {level.level: level for level in levels} == DEFAULT_LEVELS:
        return None
    return levels


_COMPANY_QUESTION = 'Configure the company work hours for each week day.'
"""Instruction shown above the company weekly work-hours form."""


_PERIODS_QUESTION = (
    'Holiday, closure and special-work periods of the company, one period '
    'per row (leave the matrix empty when there are none):')
"""Instruction shown above the company periods matrix."""


_PERSONS_QUESTION = (
    'The persons of the workforce, one person per row. Tick the box of a '
    'person who has vacations or other work-hour exceptions; those are '
    'asked next, one person at a time.')
"""Instruction shown above the persons matrix."""


_MEMBERS_QUESTION = (
    'The members of the team, one member per row, with the share of full '
    'time each works in this team and, if limited, the membership dates:')
"""Instruction shown above the team members matrix."""


_FTE_QUESTION = (
    'Periods when a member works another share of full time in this team, '
    'one period per row (leave the matrix empty when there are none):')
"""Instruction shown above the team full-time-equivalent exceptions."""


_ALIASES_QUESTION = (
    'Other names of the team, one alias per row (leave the matrix empty '
    'when there are none):')
"""Instruction shown above the team aliases matrix."""


_MAX_PERIODS = 60
"""Upper bound on the number of rows of a matrix of periods."""


_MAX_PERSONS = 999
"""Upper bound on the number of persons in the persons matrix."""


_MAX_ALIASES = 30
"""Upper bound on the number of aliases of one team."""


def _build_company(nav: _Navigator,
                   default: Optional[AvailableTeams]) -> CompanyWorkHours:
    """Ask the company weekly schedule on a form, then its periods matrix."""
    company = default.company_work_hours if default else None
    values = nav.ask_form(_COMPANY_QUESTION, _schedule_fields(),
                          seed=_company_seed(company))
    periods = nav.ask_matrix(_periods_matrix(_PERIODS_QUESTION, 0),
                             seed=_period_rows(company.exceptions
                                               if company else []))
    return CompanyWorkHours(work_hours=_schedule_from(values),
                            exceptions=[_period_from(row) for row in periods])


def _schedule_fields() -> list[FormField]:
    """Return one work-hours field per week day, Monday first.

    A day has between zero and twenty-four work hours, so the float field
    enforces that inclusive range.
    """
    return [number_field(day.name.lower(), day.name.capitalize(),
                         default=DEFAULT_WORK_WEEK[day], minimum=0.0,
                         maximum=24.0)
            for day in WeekDay]


def _company_seed(company: Optional[CompanyWorkHours]) -> Optional[FormResult]:
    """Return the company weekly work-hours form values, if stored."""
    if company is None:
        return None
    return FormResult({
        day.name.lower(): company.work_hours.get(day, DEFAULT_WORK_WEEK[day])
        for day in WeekDay})


def _schedule_from(values: FormResult) -> ScheduleWorkHours:
    """Return the weekly schedule read from the company form."""
    return {day: values.number(day.name.lower()) for day in WeekDay}


def _periods_matrix(question: str, min_rows: int) -> ListMatrix:
    """Return the matrix of work-hour exception periods, one per row."""
    return ListMatrix(question, _exception_fields(), min_rows, _MAX_PERIODS,
                      each_row(_period_rule), _end_after_start)


def _exception_fields() -> list[FormField]:
    """Return the columns of a work-hour exception period."""
    return [
        date_field('start', 'Start date'),
        date_field('end', 'End date'),
        number_field('hours', 'Work hours per day', default=0.0, minimum=0.0),
        yes_no_field('new_days', 'Adds work on free days', False,
                     help_text='Whether the period adds work on days that '
                     'are normally free.')]


def _period_rows(periods: list[ExceptionWorkHours]) -> list[FormResult]:
    """Return the matrix rows of stored work-hour exception periods."""
    return [FormResult({'start': period.start_date, 'end': period.end_date,
                        'hours': period.hours_per_day,
                        'new_days': period.new_work_days})
            for period in periods]


def _period_rule(values: FormResult) -> Optional[str]:
    """Reject an end date that falls before its start date."""
    start = values.opt_day('start')
    end = values.opt_day('end')
    if start is not None and end is not None and end < start:
        return 'The end date must not be before the start date.'
    return None


def _end_after_start(values: FormResult,
                     changed: str) -> list[tuple[str, PrefillValueType]]:
    """Offer the day after a new start date as an empty end date.

    The date picker of the end date then opens in the month of the start
    date. An end date already given is kept, and no day follows date.max.
    """
    start = values.raw('start')
    if changed != 'start' or values.raw('end') is not None \
            or not isinstance(start, date) or start == date.max:
        return []
    return [('end', start + timedelta(days=1))]


def _period_from(values: FormResult) -> ExceptionWorkHours:
    """Return one exception period from a row of a periods matrix."""
    return ExceptionWorkHours(start_date=values.day('start'),
                              end_date=values.day('end'),
                              hours_per_day=values.number('hours'),
                              new_work_days=values.flag('new_days'))


def _build_persons(nav: _Navigator,
                   default: Optional[AvailableTeams]) -> dict[str, Person]:
    """Ask the persons on a matrix, then the exceptions of each ticked one.

    The stored exceptions of a person pre-fill that person's exceptions
    matrix, found by the person's name.
    """
    people = list(default.persons.values()) if default else []
    rows = nav.ask_matrix(_persons_matrix(),
                          seed=[_person_row(person) for person in people])
    stored = {person.name.lower(): person.exceptions for person in people}
    persons = nav.counted(len(rows), rows, partial(_ask_person, nav, stored))
    return {person.name.lower(): person for person in persons}


def _persons_matrix() -> ListMatrix:
    """Return the matrix of person names and their exception ticks."""
    columns = [text_field('name', 'Person name'),
               yes_no_field('has_exc', 'Has exceptions', False,
                            help_text='Whether the person has vacations or '
                            'other periods with other work hours.')]
    return ListMatrix(_PERSONS_QUESTION, columns, 0, _MAX_PERSONS,
                      unique_rule('name', 'person name'))


def _person_row(person: Person) -> FormResult:
    """Return the persons matrix row of a stored person."""
    return FormResult({'name': person.name,
                       'has_exc': bool(person.exceptions)})


def _ask_person(nav: _Navigator, stored: dict[str, list[ExceptionWorkHours]],
                row: Optional[FormResult]) -> Person:
    """Return the person of one matrix row, asking its exceptions if ticked.

    Every person row is its own counted item, also when it is not ticked,
    so the exceptions remembered for a row stay with that row when another
    person is unticked. A ticked person has at least one exception.
    """
    assert row is not None
    name = row.text('name')
    if not row.flag('has_exc'):
        return Person(name=name, exceptions=[])
    question = (f'Vacations and other work-hour exceptions of {name}, one '
                'period per row:')
    periods = nav.ask_matrix(_periods_matrix(question, 1),
                             seed=_period_rows(stored.get(name.lower(), [])))
    return Person(name=name, exceptions=[_period_from(r) for r in periods])


def _build_teams(nav: _Navigator, person_names: list[str],
                 default: Optional[AvailableTeams],
                 focus: Optional[float]) -> list[Team]:
    """Ask for a counted list of teams and their memberships."""
    teams = default.teams if default else []
    count = nav.ask_count('Number of teams', seed=len(teams))
    return [nav.level(partial(_ask_team, nav, person_names,
                              teams[k] if k < len(teams) else None,
                              focus=focus))
            for k in range(count)]


def _team_fields(focus: Optional[float]) -> list[FormField]:
    """Return the fields of the team form.

    The team name, the velocity and the sprint length are asked together,
    followed by whether the team has a focus factor of its own and which,
    when ``focus`` is the default focus factor rather than None. The
    members, the full-time-equivalent sum and the aliases are asked after
    the form.
    """
    return [
        text_field('name', 'Team name'),
        number_field('velocity', 'Team velocity', default=0.0, minimum=0.0),
        int_field('sprint', 'Sprint length in working days', default=10,
                  minimum=1)] + \
        ([] if focus is None else _team_focus_fields(focus))


def _team_seed(team: Optional[Team]) -> Optional[FormResult]:
    """Return the team form values from a team."""
    if team is None:
        return None
    return FormResult({'name': team.name, 'velocity': team.velocity,
                       'sprint': team.sprint_length,
                       **_team_focus_seed(team.focus_factor)})


def _ask_team(nav: _Navigator, person_names: list[str],
              seed: Optional[Team] = None, *,
              focus: Optional[float] = None) -> Team:
    """Ask one team: its form, members, sum-FTE and aliases.

    The name, velocity and sprint length are one form, with the own focus
    factor when ``focus`` is the default one rather than None. The members
    and their full-time-equivalent exceptions follow in a sub-level of
    their own, so the questions after them keep their place when there is
    no person to choose. Then the full-time-equivalent sum (which defaults
    to the sum of the members' full-time equivalents) and the aliases are
    asked. A team not asked for a focus factor keeps the one it had.
    """
    values = nav.ask_form('Configure the team.', _team_fields(focus),
                          _team_focus_rule, seed=_team_seed(seed))
    members = nav.level(partial(_build_members, nav, person_names,
                                seed.members if seed else []))
    sum_fte = _ask_sum_fte(nav, values.number('velocity'), members,
                           seed.sum_fte_at_velocity if seed else None)
    aliases = _build_aliases(nav, seed.aliases if seed else [])
    kept = seed.focus_factor if seed else None
    return Team(name=values.text('name'), velocity=values.number('velocity'),
                sum_fte_at_velocity=sum_fte,
                sprint_length=values.whole('sprint'),
                focus_factor=kept if focus is None else _team_focus(values),
                aliases=aliases, members=members)


def _ask_sum_fte(nav: _Navigator, velocity: float, members: list[Membership],
                 seed: Optional[float]) -> float:
    """Ask the sum of full-time equivalents that matches the velocity.

    It defaults to the sum of the members' full-time equivalents, rounded
    to hide floating-point noise, and starts on the stored sum when there
    is one. Its question names the velocity. The sum must be positive, so
    a team without members must be given one.
    """
    default = round(sum(member.fte for member in members), 6)
    question = ('Sum of full-time equivalents in this team for the velocity '
                f'of {velocity:g}')
    values = nav.ask_form('Configure the team full-time-equivalent sum.',
                          [number_field('sum_fte', question, default=default)],
                          _sum_fte_rule, seed=FormResult({'sum_fte': seed}))
    return values.number('sum_fte')


def _sum_fte_rule(values: FormResult) -> tuple[Optional[str], set[str]]:
    """Reject a sum of full-time equivalents that is not positive."""
    total = values.raw('sum_fte')
    if isinstance(total, float) and total <= 0.0:
        return 'The sum of full-time equivalents must be positive.', set()
    return None, set()


def _build_aliases(nav: _Navigator, seq: list[str]) -> list[str]:
    """Ask the team aliases on a matrix, pre-filled from the seed aliases."""
    matrix = ListMatrix(_ALIASES_QUESTION, [text_field('alias', 'Team alias')],
                        0, _MAX_ALIASES, unique_rule('alias', 'alias'))
    rows = nav.ask_matrix(matrix,
                          seed=[FormResult({'alias': alias}) for alias in seq])
    return [row.text('alias') for row in rows]


def _build_members(nav: _Navigator, person_names: list[str],
                   seq: list[Membership]) -> list[Membership]:
    """Ask the team members on a matrix, then their FTE exceptions.

    Nothing is asked when there is no person to choose, and the
    full-time-equivalent exceptions are not asked when the team has no
    members. A person joins a team at most once.
    """
    if not person_names:
        return []
    rows = nav.ask_matrix(_members_matrix(person_names),
                          seed=[_member_row(member) for member in seq])
    if not rows:
        return []
    names = [row.text('person') for row in rows]
    exceptions = _build_fte_exceptions(nav, names, seq)
    return [_membership_from(row, exceptions) for row in rows]


def _members_matrix(person_names: list[str]) -> ListMatrix:
    """Return the matrix of team members, at most one row per person."""
    columns = [
        choice_field('person', 'Person', person_names),
        _fte_field(),
        opt_date_field('start', 'Start date',
                       help_text='First day in the team, blank if always.'),
        opt_date_field('end', 'End date',
                       help_text='Last day in the team, blank if always.')]
    rule = all_rules(unique_rule('person', 'person'), each_row(_period_rule))
    return ListMatrix(_MEMBERS_QUESTION, columns, 0, len(person_names), rule)


def _fte_field() -> FormField:
    """Return the full-time-equivalent column of a member or exception."""
    return number_field('fte', 'Full-time equivalent', default=1.0,
                        minimum=0.0, maximum=1.0)


def _member_row(member: Membership) -> FormResult:
    """Return the members matrix row of a stored membership."""
    return FormResult({'person': member.person_name, 'fte': member.fte,
                       'start': member.start_date, 'end': member.end_date})


def _membership_from(row: FormResult,
                     exceptions: dict[str, list[FteException]]) -> Membership:
    """Return the membership of one members matrix row."""
    person = row.text('person')
    return Membership(person_name=person, fte=row.number('fte'),
                      start_date=row.opt_day('start'),
                      end_date=row.opt_day('end'),
                      fte_exceptions=exceptions.get(person, []))


def _build_fte_exceptions(nav: _Navigator, names: list[str],
                          seq: list[Membership]
                          ) -> dict[str, list[FteException]]:
    """Ask the FTE exceptions of all members on one matrix, by member.

    The rows of a member keep their order, so each membership gets its
    exceptions in the order they were entered.
    """
    seed = [_fte_row(member.person_name, exc)
            for member in seq for exc in member.fte_exceptions]
    rows = nav.ask_matrix(_fte_matrix(names), seed=seed)
    grouped: dict[str, list[FteException]] = {}
    for row in rows:
        grouped.setdefault(row.text('member'), []).append(_fte_from(row))
    return grouped


def _fte_matrix(names: list[str]) -> ListMatrix:
    """Return the matrix of full-time-equivalent exceptions of a team."""
    columns = [
        choice_field('member', 'Member', names),
        date_field('start', 'Start date'),
        date_field('end', 'End date'),
        _fte_field()]
    return ListMatrix(_FTE_QUESTION, columns, 0, _MAX_PERIODS,
                      each_row(_period_rule), _end_after_start)


def _fte_row(person: str, exc: FteException) -> FormResult:
    """Return the FTE exceptions matrix row of a stored exception."""
    return FormResult({'member': person, 'start': exc.start_date,
                       'end': exc.end_date, 'fte': exc.fte})


def _fte_from(row: FormResult) -> FteException:
    """Return the FTE exception of one FTE exceptions matrix row."""
    return FteException(start_date=row.day('start'), end_date=row.day('end'),
                        fte=row.number('fte'))
