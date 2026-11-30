#! /usr/local/bin/python3
"""Tests for the interactive workforce collection of the wizard.

These end-to-end tests drive the workforce wizard through a scripted
console bridge: the company work-hours form and its periods matrix, the
persons matrix and the exceptions matrix of each ticked person, and the
teams with their form, members matrix, full-time-equivalent exceptions
matrix, full-time-equivalent sum and aliases matrix. A console asks a
matrix one cell at a time, row by row, then offers a menu where a blank
answer is done and APPEND appends a row.
"""

# Copyright (c) 2026, Tom Björkholm
# MIT License

from datetime import date
import pytest
from backlogops.available_teams import AvailableTeams
from backlogops.backlog_ops_wizard import available_teams_wizard, \
    _company_seed, _end_after_start, _fte_row, _member_row, _period_rows, \
    _person_row
from backlogops.wizard_forms import FormResult
from backlogops.person import Person
from backlogops.team import FteException, Membership, Team
from backlogops.work_hours import CompanyWorkHours, DEFAULT_WORK_WEEK, \
    ExceptionWorkHours, WeekDay
from .wizard_test_helpers import APPEND, COMPANY, DONE, NO_PERSONS, SCHED, \
    bridge, keep_matrix, run_teams_out, run_workforce

_ADA_BO = [APPEND, 'Ada', '', APPEND, 'Bo', ''] + DONE
"""A persons matrix of Ada and Bo, neither with exceptions."""

_ADA = [APPEND, 'Ada', ''] + DONE
"""A persons matrix of Ada alone, without exceptions."""

_TEAM_END = DONE + [''] + DONE
"""No FTE exceptions, the default FTE sum and no aliases."""


def _period(start: date, end: date, hours: float = 0.0,
            new_days: bool = False) -> ExceptionWorkHours:
    """Return a work-hour exception period."""
    return ExceptionWorkHours(start_date=start, end_date=end,
                              hours_per_day=hours, new_work_days=new_days)


def _fte_exc(day: int = 1, fte: float = 0.5) -> FteException:
    """Return a full-time-equivalent exception period in February."""
    return FteException(start_date=date(2026, 2, day),
                        end_date=date(2026, 2, day + 4), fte=fte)


def test_minimal_workforce() -> None:
    """Test an all-default run yields an empty workforce with defaults."""
    teams = run_workforce(SCHED + ['', '', ''])
    assert not teams.persons
    assert not teams.teams
    assert teams.company_work_hours.work_hours == DEFAULT_WORK_WEEK
    assert not teams.company_work_hours.exceptions


@pytest.mark.parametrize('monday, expected', [(['6'], 6.0),
                                              (['26', '8'], 8.0)])
def test_schedule_edit(monday: list[str], expected: float) -> None:
    """Test an edited Monday overrides the default, at most 24 hours.

    A value above 24 is re-asked by the float field in place.
    """
    teams = run_workforce(monday + [''] * 6 + ['', '', ''])
    work_hours = teams.company_work_hours.work_hours
    assert work_hours[WeekDay.MONDAY] == expected
    assert work_hours[WeekDay.TUESDAY] == 8.0


def test_full_workforce() -> None:
    """Test a full run builds the persons, team and memberships.

    The team form gives the name, velocity and sprint length; the members
    matrix follows, and the full-time-equivalent sum defaults to the sum
    of the members' full-time equivalents.
    """
    answers = (COMPANY + _ADA_BO + ['1'] + ['Phoenix', '30', '']
               + [APPEND, '1', '', '', '', APPEND, '2', '0.5', '', '']
               + DONE + _TEAM_END)
    teams = run_workforce(answers)
    assert sorted(teams.persons) == ['ada', 'bo']
    team = teams.teams[0]
    assert (team.name, team.velocity, team.sprint_length) == \
        ('Phoenix', 30.0, 10)
    assert team.sum_fte_at_velocity == 1.5
    assert [(m.person_name, m.fte) for m in team.members] == \
        [('Ada', 1.0), ('Bo', 0.5)]
    assert not team.aliases


def test_choose_by_name() -> None:
    """Test a member can be chosen by typing the person's name."""
    answers = (COMPANY + _ADA + ['1'] + ['T', '', '']
               + [APPEND, 'ada', '', '', ''] + DONE + _TEAM_END)
    teams = run_workforce(answers)
    assert teams.teams[0].members[0].person_name == 'Ada'


def test_duplicate_name() -> None:
    """Test a person name used twice re-asks the persons matrix.

    The names are compared ignoring case, so the second row is renamed
    when the matrix is asked again with the problem shown.
    """
    answers = (COMPANY + [APPEND, 'Ada', '', APPEND, 'ada', ''] + DONE
               + ['', '', 'Bo', ''] + DONE + ['0'])
    teams, out = run_teams_out(answers)
    assert "The person name 'ada' is used more than once." in out
    assert sorted(teams.persons) == ['ada', 'bo']


def test_reask_number() -> None:
    """Test a non-numeric velocity is re-asked by the float field itself.

    There are no persons, so no members are asked, and the sum of
    full-time equivalents then defaults to zero, which is refused, so a
    positive sum is entered.
    """
    answers = (COMPANY + NO_PERSONS + ['1']
               + ['Phoenix', 'abc', '5', ''] + ['', '2'] + DONE)
    teams, out = run_teams_out(answers)
    assert 'must be positive' in out
    team = teams.teams[0]
    assert team.velocity == 5.0
    assert team.sum_fte_at_velocity == 2.0
    assert not team.members


def test_company_holidays() -> None:
    """Test one company holiday period is captured in the periods matrix.

    An unparseable start date is re-asked by the date cell, then a valid
    start and end date, blank hours (which mean zero) and 'no' for adding
    free-day work are accepted.
    """
    answers = (SCHED + [APPEND, 'bad', '2026-01-01', '2026-01-05', '', 'n']
               + DONE + NO_PERSONS + ['0'])
    teams = run_workforce(answers)
    assert teams.company_work_hours.exceptions == [
        _period(date(2026, 1, 1), date(2026, 1, 5))]


def test_company_two_holidays() -> None:
    """Test two company periods are captured, one row each, in order."""
    answers = (SCHED + [APPEND, '2026-01-01', '2026-01-05', '', 'n']
               + [APPEND, '2026-07-01', '2026-07-10', '8', 'y']
               + DONE + NO_PERSONS + ['0'])
    teams = run_workforce(answers)
    assert teams.company_work_hours.exceptions == [
        _period(date(2026, 1, 1), date(2026, 1, 5)),
        _period(date(2026, 7, 1), date(2026, 7, 10), 8.0, True)]


def test_end_follows_start() -> None:
    """Test a blank end date after a new start date keeps the next day.

    The end date is pre-filled with the day after the start date, so the
    date picker opens in the month of the start date.
    """
    answers = (SCHED + [APPEND, '2026-07-31', '', '', 'n'] + DONE
               + NO_PERSONS + ['0'])
    teams = run_workforce(answers)
    assert teams.company_work_hours.exceptions == [
        _period(date(2026, 7, 31), date(2026, 8, 1))]


@pytest.mark.parametrize('values, changed, expected', [
    ({'start': date(2026, 5, 31), 'end': None}, 'start',
     [('end', date(2026, 6, 1))]),
    ({'start': date(2026, 5, 31), 'end': date(2026, 5, 31)}, 'start', []),
    ({'start': date(2026, 5, 31), 'end': None}, 'end', []),
    ({'start': None, 'end': None}, 'start', []),
    ({'start': date.max, 'end': None}, 'start', [])])
def test_end_after_start(values: dict[str, object], changed: str,
                         expected: list[tuple[str, date]]) -> None:
    """Test only a new start date offers a day after it as the end date.

    An end date already given is kept, and no day follows date.max.
    """
    assert _end_after_start(FormResult(values), changed) == expected


def test_period_order() -> None:
    """Test an end date before its start date re-asks the periods matrix.

    The problem names the row, and the re-asked matrix starts on the
    answers given, so only the end date is entered again.
    """
    answers = (SCHED + [APPEND, '2026-01-05', '2026-01-01', '', 'n'] + DONE
               + ['', '2026-01-09', '', ''] + DONE + NO_PERSONS + ['0'])
    teams, out = run_teams_out(answers)
    assert 'Row 1: The end date must not be before the start date.' in out
    assert teams.company_work_hours.exceptions == [
        _period(date(2026, 1, 5), date(2026, 1, 9))]


def test_vacation() -> None:
    """Test a ticked person is asked for exceptions in a matrix of their own.

    The exceptions matrix of a ticked person starts with one row and names
    the person in its question.
    """
    answers = (COMPANY + [APPEND, 'Ada', 'y', APPEND, 'Bo', 'n'] + DONE
               + ['2026-07-01', '2026-07-20', '0', 'n'] + DONE + ['0'])
    teams, out = run_teams_out(answers)
    assert 'work-hour exceptions of Ada' in out
    assert 'work-hour exceptions of Bo' not in out
    assert teams.persons['ada'].exceptions == [
        _period(date(2026, 7, 1), date(2026, 7, 20))]
    assert not teams.persons['bo'].exceptions


def test_untick_keeps_rows() -> None:
    """Test unticking a person keeps the others' exceptions with them.

    Ada and Bo both get an exception. The user then steps back to the
    persons matrix and unticks Ada, so Bo's exceptions matrix is asked
    again, pre-filled with Bo's period, not Ada's.
    """
    answers = (COMPANY + [APPEND, 'Ada', 'y', APPEND, 'Bo', 'y'] + DONE
               + ['2026-07-01', '2026-07-20', '', ''] + DONE
               + ['2026-08-01', '2026-08-20', '', ''] + DONE
               + [':b', ':b', ':b'] + ['', 'n', '', ''] + DONE
               + keep_matrix(1, 4) + ['0'])
    teams = run_workforce(answers)
    assert not teams.persons['ada'].exceptions
    assert teams.persons['bo'].exceptions == [
        _period(date(2026, 8, 1), date(2026, 8, 20))]


def test_team_with_extras() -> None:
    """Test a team with an alias, a dated member and an FTE exception.

    The membership end date before its start date re-asks the members
    matrix, where only the end date is entered again.
    """
    answers = (COMPANY + _ADA + ['1'] + ['T', '', '']
               + [APPEND, 'Ada', '', '2026-07-01', '2026-06-01'] + DONE
               + ['', '', '', '2026-07-10'] + DONE
               + [APPEND, 'Ada', '2026-07-02', '2026-07-05', '0.5'] + DONE
               + [''] + [APPEND, 'Alpha'] + DONE)
    teams, out = run_teams_out(answers)
    assert 'Row 1: The end date must not be before the start date.' in out
    team = teams.teams[0]
    assert team.aliases == ['Alpha']
    assert team.members == [Membership(
        person_name='Ada', fte=1.0, start_date=date(2026, 7, 1),
        end_date=date(2026, 7, 10),
        fte_exceptions=[FteException(start_date=date(2026, 7, 2),
                                     end_date=date(2026, 7, 5), fte=0.5)])]


def test_duplicate_member() -> None:
    """Test a person chosen twice re-asks the members matrix."""
    answers = (COMPANY + _ADA_BO + ['1'] + ['T', '', '']
               + [APPEND, 'Ada', '', '', '', APPEND, 'Ada', '', '', '']
               + DONE + ['', '', '', '', 'Bo', '', '', ''] + DONE
               + _TEAM_END)
    teams, out = run_teams_out(answers)
    assert "The person 'Ada' is used more than once." in out
    names = [member.person_name for member in teams.teams[0].members]
    assert names == ['Ada', 'Bo']


def test_fte_exc_grouped() -> None:
    """Test the team's FTE exceptions are grouped by member, in order."""
    rows = [APPEND, 'Bo', '2026-02-01', '2026-02-05', '0.5',
            APPEND, 'Ada', '2026-03-01', '2026-03-05', '0.2',
            APPEND, 'Bo', '2026-04-01', '2026-04-05', '0']
    answers = (COMPANY + _ADA_BO + ['1'] + ['T', '', '']
               + [APPEND, 'Ada', '', '', '', APPEND, 'Bo', '', '', '']
               + DONE + rows + DONE + [''] + DONE)
    members = run_workforce(answers).teams[0].members
    assert [exc.fte for exc in members[0].fte_exceptions] == [0.2]
    assert [exc.fte for exc in members[1].fte_exceptions] == [0.5, 0.0]
    assert members[1].fte_exceptions[1].start_date == date(2026, 4, 1)


def test_fte_end_follows() -> None:
    """Test an FTE exception's blank end date keeps the day after its start.

    A membership's blank end date stays open, since it means no end.
    """
    answers = (COMPANY + _ADA + ['1'] + ['T', '', '']
               + [APPEND, 'Ada', '', '2026-01-01', ''] + DONE
               + [APPEND, 'Ada', '2026-02-27', '', '0.5'] + DONE
               + [''] + DONE)
    member = run_workforce(answers).teams[0].members[0]
    assert member.end_date is None
    assert member.fte_exceptions == [
        FteException(start_date=date(2026, 2, 27), end_date=date(2026, 2, 28),
                     fte=0.5)]


def _stored_teams() -> AvailableTeams:
    """Return a workforce using every part the wizard asks."""
    ada = Person(name='Ada', exceptions=[
        _period(date(2026, 7, 1), date(2026, 7, 20))])
    member = Membership(person_name='Ada', fte=0.5,
                        start_date=date(2026, 1, 1), end_date=None,
                        fte_exceptions=[_fte_exc()])
    other = Membership(person_name='Bo', fte=1.0, start_date=None,
                       end_date=None, fte_exceptions=[_fte_exc(10, 0.0)])
    team = Team(name='T', velocity=20.0, sum_fte_at_velocity=1.5,
                sprint_length=10, aliases=['Tee'], members=[member, other])
    company = CompanyWorkHours(exceptions=[
        _period(date(2026, 12, 24), date(2026, 12, 26))])
    return AvailableTeams(persons={'ada': ada, 'bo': Person(name='Bo')},
                          teams=[team], company_work_hours=company)


def test_default_kept() -> None:
    """Test keeping every pre-filled answer reproduces the stored workforce.

    Ada's exceptions matrix is pre-filled from her stored exceptions, and
    the team's FTE exceptions matrix holds the exceptions of both members.
    """
    stored = _stored_teams()
    answers = (SCHED + keep_matrix(1, 4) + keep_matrix(2, 2)
               + keep_matrix(1, 4) + [''] + [''] * 3 + keep_matrix(2, 4)
               + keep_matrix(2, 4) + [''] + keep_matrix(1, 1))
    teams = available_teams_wizard(bridge(answers), default=stored)
    assert teams.persons == stored.persons
    assert teams.teams == stored.teams
    assert teams.company_work_hours == stored.company_work_hours


def test_renamed_dropped() -> None:
    """Test a member whose person is renamed is left out of the seed.

    Bo is renamed to Cy, so the stored membership of Bo and its FTE
    exception no longer fit the members and FTE exceptions matrices.
    """
    answers = (SCHED + keep_matrix(1, 4) + ['', '', 'Cy', ''] + DONE
               + keep_matrix(1, 4) + [''] + [''] * 3 + keep_matrix(1, 4)
               + keep_matrix(1, 4) + ['1'] + keep_matrix(1, 1))
    teams = available_teams_wizard(bridge(answers), default=_stored_teams())
    team = teams.teams[0]
    assert [member.person_name for member in team.members] == ['Ada']
    assert team.members[0].fte_exceptions == [_fte_exc()]
    assert team.sum_fte_at_velocity == 1.0


def test_back_navigation() -> None:
    """Test a back request re-asks the previous question, pre-filled.

    After the persons matrix the user steps back from the team count and
    keeps the re-asked, pre-filled persons matrix.
    """
    answers = COMPANY + _ADA + [':b', '', ''] + DONE + ['0']
    teams = run_workforce(answers)
    assert sorted(teams.persons) == ['ada']


def test_cancel_exceptions() -> None:
    """Test cancelling a person's exceptions re-asks the persons matrix.

    The re-asked matrix starts on the earlier answers, so the temporary
    name is replaced and the exceptions box unticked.
    """
    answers = (COMPANY + [APPEND, 'Tmp', 'y'] + DONE + [':c']
               + ['Ada', 'n'] + DONE + ['0'])
    teams = run_workforce(answers)
    assert sorted(teams.persons) == ['ada']
    assert not teams.persons['ada'].exceptions


def test_cancel_members() -> None:
    """Test cancelling the members matrix re-asks the team from its form."""
    answers = (COMPANY + _ADA + ['1'] + ['Tmp', '', ''] + [':c']
               + ['T', '', ''] + [APPEND, 'Ada', '', '', ''] + DONE
               + _TEAM_END)
    teams = run_workforce(answers)
    assert teams.teams[0].name == 'T'
    assert [m.person_name for m in teams.teams[0].members] == ['Ada']


def test_no_outer_level() -> None:
    """Test cancelling at the persons matrix reports no outer level.

    The persons matrix is the first question of its level, so the cancel
    reaches the whole wizard, which has no outer level and asks again.
    """
    teams, out = run_teams_out(SCHED + DONE + [':c'] + NO_PERSONS + ['0'])
    assert not teams.persons
    assert 'no outer level' in out.lower()


def test_abort() -> None:
    """Test an abort request ends the wizard with an end-of-input error."""
    with pytest.raises(EOFError):
        run_workforce([':q'])


def test_period_rows() -> None:
    """Test stored periods become the rows of a periods matrix."""
    rows = _period_rows([_period(date(2026, 1, 1), date(2026, 1, 5), 4.0,
                                 True)])
    assert len(rows) == 1
    assert rows[0].day('start') == date(2026, 1, 1)
    assert rows[0].day('end') == date(2026, 1, 5)
    assert rows[0].number('hours') == 4.0
    assert rows[0].flag('new_days') is True


@pytest.mark.parametrize('exceptions, ticked', [([], False),
                                                ([_period(date(2026, 1, 1),
                                                          date(2026, 1, 2))],
                                                 True)])
def test_person_row(exceptions: list[ExceptionWorkHours],
                    ticked: bool) -> None:
    """Test a stored person is ticked exactly when it has exceptions."""
    row = _person_row(Person(name='Ada', exceptions=exceptions))
    assert row.text('name') == 'Ada'
    assert row.flag('has_exc') is ticked


def test_member_row() -> None:
    """Test a stored membership becomes a members matrix row."""
    row = _member_row(Membership(person_name='Ada', fte=0.5,
                                 start_date=date(2026, 1, 1), end_date=None,
                                 fte_exceptions=[_fte_exc()]))
    assert row.text('person') == 'Ada'
    assert row.number('fte') == 0.5
    assert row.opt_day('start') == date(2026, 1, 1)
    assert row.opt_day('end') is None


def test_fte_row() -> None:
    """Test a stored FTE exception becomes a row naming its member."""
    row = _fte_row('Ada', _fte_exc())
    assert row.text('member') == 'Ada'
    assert row.day('start') == date(2026, 2, 1)
    assert row.day('end') == date(2026, 2, 5)
    assert row.number('fte') == 0.5


def test_company_seed() -> None:
    """Test the company form is seeded with the stored weekly hours only."""
    assert _company_seed(None) is None
    result = _company_seed(CompanyWorkHours(work_hours={WeekDay.MONDAY: 6.0}))
    assert result is not None
    assert result.number('monday') == 6.0
    assert result.number('tuesday') == DEFAULT_WORK_WEEK[WeekDay.TUESDAY]
    assert result.raw('has_periods') is None
