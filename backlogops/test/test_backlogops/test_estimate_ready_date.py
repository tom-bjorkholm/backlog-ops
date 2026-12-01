#! /usr/local/bin/python3
"""Tests for estimating the ready date of backlog items."""

# Copyright (c) 2026, Tom Björkholm
# MIT License

import io
from dataclasses import replace
from datetime import date
from typing import Optional
import pytest
from backlogops import (
    AvailableTeams, BacklogItem, CompanyWorkHours, DefaultStoryPoints,
    ExceptionWorkHours, Membership, Person, Status, Team,
    estimate_ready_date, set_plan_from_estimate)
from backlogops.no_text_io import NoTextIO
from .estimate_helpers import MON, member, person, workforce
from .shared_test_data import def_points

NO = NoTextIO()
NO_GUESS = DefaultStoryPoints(stderr_file=NO)
"""Defaults that guess nothing, which most of these tests estimate with."""


def team(name: str, members: list[Membership], sum_fte: float = 1.0,
         aliases: Optional[list[str]] = None) -> Team:
    """Build a team whose velocity is ten points over a ten-day sprint.

    The velocity is the whole team's output. With one full-time member
    at the summed FTE the velocity was measured at, the team completes
    one story point each working day.
    """
    return Team(name=name, velocity=10.0, sum_fte_at_velocity=sum_fte,
                sprint_length=10, aliases=aliases or [], members=members)


def one_team(company: Optional[CompanyWorkHours] = None,
             fte: float = 1.0) -> AvailableTeams:
    """Build a workforce of one full-time team member named Ann."""
    ann = person('Ann')
    return workforce([team('T', [member('Ann', fte)])], [ann], company)


def item(key: str, sp: Optional[float] = 1.0, status: Status = Status.TODO,
         assigned: Optional[str] = None,
         parent: Optional[str] = None) -> BacklogItem:
    """Build a backlog item with the fields the tests vary."""
    return BacklogItem(key=key, level=1, title=key, story_points=sp,
                       status=status, team=assigned, parent_key=parent)


def big(key: str, sp: Optional[float] = None) -> BacklogItem:
    """Build a level two backlog item, by default an unestimated one."""
    return BacklogItem(key=key, level=2, title=key, story_points=sp,
                       status=Status.TODO)


def run(backlog: list[BacklogItem], force: AvailableTeams,
        start: Optional[date] = MON,
        points: DefaultStoryPoints = NO_GUESS) -> dict[str, Optional[date]]:
    """Estimate the backlog and return a key to ready-date mapping."""
    result = estimate_ready_date(backlog, force, start, NO,
                                 default_story_points=points)
    return {i.key: i.estimated_ready_date for i in result}


def test_sequence_dates() -> None:
    """One team works three items back to back at one point a day."""
    backlog = [item('a', 3), item('b', 5), item('c', 6)]
    assert run(backlog, one_team()) == {'a': date(2026, 6, 17),
                                        'b': date(2026, 6, 24),
                                        'c': date(2026, 7, 2)}


def test_in_progress() -> None:
    """An in-progress item is dated from its full story points."""
    todo = run([item('a', 3, Status.TODO)], one_team())
    doing = run([item('a', 3, Status.IN_PROGRESS)], one_team())
    assert doing == todo == {'a': date(2026, 6, 17)}


def test_done_rejected_none() -> None:
    """Done and rejected items get no estimated date."""
    backlog = [item('d', 3, Status.DONE), item('r', 3, Status.REJECTED)]
    assert run(backlog, one_team()) == {'d': None, 'r': None}


def test_zero_points() -> None:
    """A zero-point item is ready at once and frees the team at once."""
    backlog = [item('z', 0), item('a', 3)]
    assert run(backlog, one_team()) == {'z': MON, 'a': date(2026, 6, 17)}


def test_input_unchanged() -> None:
    """Estimating does not modify the given backlog items."""
    backlog = [item('a', 3)]
    estimate_ready_date(backlog, one_team(), MON, NO,
                        default_story_points=NO_GUESS)
    assert backlog[0].estimated_ready_date is None


def test_default_today() -> None:
    """A None start date estimates from today, like passing today."""
    by_none = run([item('a', 1)], one_team(), None)
    by_today = run([item('a', 1)], one_team(), date.today())
    assert by_none == by_today


def test_vacation_delays() -> None:
    """A member's vacation pushes the ready date later."""
    off = ExceptionWorkHours(start_date=MON, end_date=date(2026, 6, 16),
                             hours_per_day=0.0)
    ann = person('Ann', [off])
    force = workforce([team('T', [member('Ann')])], [ann])
    assert run([item('a', 3)], force) == {'a': date(2026, 6, 19)}


def test_holiday_delays() -> None:
    """A company holiday in the middle pushes the ready date later."""
    holiday = ExceptionWorkHours(start_date=date(2026, 6, 17),
                                 end_date=date(2026, 6, 17), hours_per_day=0.0)
    company = CompanyWorkHours(exceptions=[holiday])
    assert run([item('a', 3)], one_team(company)) == {'a': date(2026, 6, 18)}


def test_part_time_slower() -> None:
    """A half-time member needs twice the calendar time."""
    assert run([item('a', 3)], one_team(fte=0.5)) == {'a': date(2026, 6, 22)}


def fast_team(persons: list[Person]) -> AvailableTeams:
    """Build a workforce of one team doing ten story points a day."""
    members = [member(p.name) for p in persons]
    quick = Team(name='F', velocity=10.0, sum_fte_at_velocity=1.0,
                 sprint_length=1, members=members)
    return workforce([quick], persons)


def test_many_per_day() -> None:
    """A team with spare daily capacity finishes items the same day."""
    force = fast_team([person('Ann')])
    backlog = [item('a', 1), item('b', 1), item('c', 1)]
    assert run(backlog, force) == {'a': MON, 'b': MON, 'c': MON}


def test_carryover() -> None:
    """Leftover capacity of a finishing day is used by the next item."""
    force = fast_team([person('Ann')])
    backlog = [item('a', 7), item('b', 7)]
    assert run(backlog, force) == {'a': MON, 'b': date(2026, 6, 16)}


def test_velocity_rescale() -> None:
    """Velocity measured at a higher summed FTE scales the pace down."""
    ann = person('Ann')
    force = workforce([team('T', [member('Ann')], sum_fte=2.0)], [ann])
    assert run([item('a', 3)], force) == {'a': date(2026, 6, 22)}


def test_two_teams() -> None:
    """Unassigned items go to whichever team is free earliest."""
    ann, bob = person('Ann'), person('Bob')
    force = workforce([team('T1', [member('Ann')]),
                       team('T2', [member('Bob')])], [ann, bob])
    backlog = [item('a', 3), item('b', 3), item('c', 3)]
    assert run(backlog, force) == {'a': date(2026, 6, 17),
                                   'b': date(2026, 6, 17),
                                   'c': date(2026, 6, 22)}


def test_assigned_team() -> None:
    """An assigned team works its items even while another is idle."""
    ann, bob = person('Ann'), person('Bob')
    force = workforce([team('T1', [member('Ann')]),
                       team('T2', [member('Bob')])], [ann, bob])
    backlog = [item('a', 3, assigned='T2'), item('b', 3, assigned='T2')]
    assert run(backlog, force) == {'a': date(2026, 6, 17),
                                   'b': date(2026, 6, 22)}


def test_alias_resolved() -> None:
    """An item may name its team by an alias, case-insensitively."""
    ann = person('Ann')
    force = workforce([team('T', [member('Ann')], aliases=['Alpha'])], [ann])
    assert run([item('a', 3, assigned='alpha')], force) == \
        {'a': date(2026, 6, 17)}


def test_unknown_team_none() -> None:
    """An item naming an unknown team gets no date and a warning."""
    out = io.StringIO()
    backlog = [item('a', 3, assigned='Ghost')]
    result = estimate_ready_date(backlog, one_team(), MON, out,
                                 default_story_points=NO_GUESS)
    assert result[0].estimated_ready_date is None
    assert 'Ghost' in out.getvalue()


def test_no_teams_none() -> None:
    """With no teams available an item gets no date and a warning."""
    out = io.StringIO()
    empty = AvailableTeams(persons={}, teams=[])
    result = estimate_ready_date([item('a', 3)], empty, MON, out,
                                 default_story_points=NO_GUESS)
    assert result[0].estimated_ready_date is None
    assert 'a' in out.getvalue()


def test_no_capacity_none() -> None:
    """A team with no members never finishes, so the item has no date."""
    out = io.StringIO()
    force = workforce([team('T', [])], [])
    result = estimate_ready_date([item('a', 3)], force, MON, out,
                                 default_story_points=NO_GUESS)
    assert result[0].estimated_ready_date is None


def test_parent_rollup() -> None:
    """A parent is dated no earlier than its latest child, recursively."""
    backlog = [item('g', 1), item('p', 1, parent='g'),
               item('c', 10, parent='p')]
    dates = run(backlog, one_team())
    assert dates['c'] == date(2026, 6, 30)
    assert dates['p'] == dates['c']
    assert dates['g'] == dates['c']


@pytest.mark.parametrize('status', [Status.DONE, Status.REJECTED])
def test_done_child_no_delay(status: Status) -> None:
    """A finished child does not delay its parent's date."""
    backlog = [item('p', 1), item('c', 10, status, parent='p')]
    assert run(backlog, one_team()) == {'p': MON, 'c': None}


@pytest.mark.parametrize('backlog, expected', [
    ([item('g', 1), item('p', 1, parent='g'),
      item('c', 3, assigned='Ghost', parent='p')],
     {'g': None, 'p': None, 'c': None}),
    ([item('p', 1), item('a', 1, parent='p'),
      item('b', 3, assigned='Ghost', parent='p')],
     {'p': None, 'a': date(2026, 6, 16), 'b': None}),
    ([item('p', 1, assigned='Ghost'), item('c', 3, parent='p')],
     {'p': None, 'c': date(2026, 6, 17)}),
    ([item('p', 1), item('d', 1, Status.DONE, parent='p'),
      item('c', 3, Status.REJECTED, assigned='Ghost', parent='p')],
     {'p': MON, 'd': None, 'c': None})])
def test_undated_rollup(backlog: list[BacklogItem],
                        expected: dict[str, Optional[date]]) -> None:
    """An undated open item leaves its ancestors undated.

    A parent is never ready before its children, so an open child that
    cannot be dated, here for naming an unknown team, leaves every
    ancestor without a date even when a sibling is dated. A parent that
    cannot be dated itself is not dated from its child. A finished child
    never counts, even when it names an unknown team.
    """
    assert run(backlog, one_team()) == expected


def test_undated_parent_warns() -> None:
    """A parent left undated by its child is reported, naming the child.

    The grandparent is reported too, naming the parent, while the child
    is reported for its own reason.
    """
    out = io.StringIO()
    backlog = [item('g', 1), item('p', 1, parent='g'),
               item('c', 3, assigned='Ghost', parent='p')]
    estimate_ready_date(backlog, one_team(), MON, out,
                        default_story_points=NO_GUESS)
    lines = out.getvalue().splitlines()
    assert lines == [
        "Cannot estimate 'c': team 'Ghost' is not in the workforce",
        "Cannot estimate 'g': its child 'p' has no estimated date",
        "Cannot estimate 'p': its child 'c' has no estimated date"]


def _late_team(start: date) -> Team:
    """Build a team of Bo, who joins it on the given day."""
    return team('Late', [Membership('Bo', start_date=start)])


@pytest.mark.parametrize('first, expected', [
    (team('Empty', []), {'a': date(2026, 6, 17), 'b': date(2026, 6, 22)}),
    (_late_team(date(2026, 9, 1)),
     {'a': date(2026, 6, 17), 'b': date(2026, 6, 22)}),
    (_late_team(date(2026, 6, 16)),
     {'a': date(2026, 6, 17), 'b': date(2026, 6, 18)})])
def test_earliest_capacity(first: Team,
                           expected: dict[str, Optional[date]]) -> None:
    """An unassigned item goes to the team that can work earliest.

    A team listed first that has no capacity, or gets it only when the
    other team has long been free, takes no item. A team that gets
    capacity before the other team is free again takes the next item.
    """
    force = workforce([first, team('T', [member('Ann')])],
                      [person('Ann'), person('Bo')])
    assert run([item('a', 3), item('b', 3)], force) == expected


def test_capacity_ends() -> None:
    """A team whose member leaves takes items only while it can work.

    Both teams do ten story points a day, and a tie goes to the team
    listed first. Ann leaves team T after Tuesday, so from then on every
    unassigned item goes to team U.
    """
    leaving = Membership('Ann', end_date=date(2026, 6, 16))
    t_team = Team(name='T', velocity=10.0, sum_fte_at_velocity=1.0,
                  sprint_length=1, members=[leaving])
    u_team = replace(t_team, name='U', members=[member('Bo')])
    force = workforce([t_team, u_team], [person('Ann'), person('Bo')])
    backlog = [item(key, 10) for key in 'abcde']
    tue, wed = date(2026, 6, 16), date(2026, 6, 17)
    assert run(backlog, force) == {'a': MON, 'b': MON, 'c': tue, 'd': tue,
                                   'e': wed}


def test_done_parent_open() -> None:
    """A done parent gets no date, while its open child is dated."""
    backlog = [item('p', 1, Status.DONE), item('c', 3, parent='p')]
    assert run(backlog, one_team()) == {'p': None, 'c': date(2026, 6, 17)}


def test_set_plan_copies() -> None:
    """Setting the plan copies the estimated date, including None."""
    backlog = [item('a', 3), item('d', 3, Status.DONE)]
    estimated = estimate_ready_date(backlog, one_team(), MON, NO,
                                    default_story_points=NO_GUESS)
    planned = set_plan_from_estimate(estimated, NO)
    assert planned[0].planned_ready_date == date(2026, 6, 17)
    assert planned[1].planned_ready_date is None


def test_set_plan_unchanged() -> None:
    """Setting the plan does not modify the given backlog items."""
    estimated = estimate_ready_date([item('a', 3)], one_team(), MON, NO,
                                    default_story_points=NO_GUESS)
    set_plan_from_estimate(estimated, NO)
    assert estimated[0].planned_ready_date is None


def test_zero_standard_hours() -> None:
    """A company with an empty work week completes no work."""
    company = CompanyWorkHours(work_hours={})
    result = estimate_ready_date([item('a', 3)], one_team(company), MON, NO,
                                 default_story_points=NO_GUESS)
    assert result[0].estimated_ready_date is None


def test_zero_fte_member() -> None:
    """A member giving zero full-time equivalent contributes nothing."""
    ann, bob = person('Ann'), person('Bob')
    force = workforce([team('T', [member('Ann', 1.0), member('Bob', 0.0)])],
                      [ann, bob])
    assert run([item('a', 3)], force) == {'a': date(2026, 6, 17)}


def test_unknown_person() -> None:
    """A membership for an unregistered person is skipped."""
    ann = person('Ann')
    force = workforce([team('T', [member('Ann'), member('Ghost')])], [ann])
    assert run([item('a', 3)], force) == {'a': date(2026, 6, 17)}


def test_weekend_exc() -> None:
    """An exception over a closed weekend day keeps the day closed."""
    off = ExceptionWorkHours(start_date=date(2026, 6, 20),
                             end_date=date(2026, 6, 21), hours_per_day=0.0)
    ann = person('Ann', [off])
    force = workforce([team('T', [member('Ann')])], [ann])
    assert run([item('a', 6)], force) == {'a': date(2026, 6, 22)}


def test_zero_sprint_length() -> None:
    """A team with a non-positive sprint length completes no points."""
    ann = person('Ann')
    bad = Team(name='T', velocity=10.0, sum_fte_at_velocity=1.0,
               sprint_length=0, members=[member('Ann')])
    force = workforce([bad], [ann])
    result = estimate_ready_date([item('a', 3)], force, MON, NO,
                                 default_story_points=NO_GUESS)
    assert result[0].estimated_ready_date is None


def test_parent_cycle() -> None:
    """A parent cycle is handled without infinite recursion."""
    backlog = [item('p', 1, parent='c'), item('c', 1, parent='p')]
    result = estimate_ready_date(backlog, one_team(), MON, NO,
                                 default_story_points=NO_GUESS)
    assert all(i.estimated_ready_date is not None for i in result)


@pytest.mark.parametrize('status', [Status.DONE, Status.REJECTED])
def test_terminal_frees_team(status: Status) -> None:
    """A done or rejected item before another leaves the team free."""
    backlog = [item('t', 3, status), item('a', 3)]
    assert run(backlog, one_team())['a'] == date(2026, 6, 17)


def test_guessed_item_worked() -> None:
    """An item with no story points is worked with the level guess."""
    backlog = [big('a')]
    points = def_points({2: 3.0})
    assert run(backlog, one_team(), points=points) == {'a': date(2026, 6, 17)}


def test_guessed_level_filled() -> None:
    """A level between the given ones is guessed from the growth."""
    backlog = [big('a')]
    points = def_points({1: 2.0, 3: 8.0}, fill=True)
    assert run(backlog, one_team(), points=points) == {'a': date(2026, 6, 18)}


def test_no_guess_is_free() -> None:
    """An unestimated item is no work when nothing guesses for it."""
    backlog = [item('a', None), item('b', 3.0)]
    assert run(backlog, one_team()) == {'a': MON, 'b': date(2026, 6, 17)}


def test_container_no_guess() -> None:
    """An unestimated item with children is a container and no work."""
    backlog = [big('p'), item('c', 3.0, parent='p')]
    points = def_points({1: 5.0, 2: 5.0})
    dates = run(backlog, one_team(), points=points)
    assert dates == {'p': date(2026, 6, 17), 'c': date(2026, 6, 17)}


def test_half_point_item() -> None:
    """Two half-point items are both finished on the first day."""
    backlog = [item('a', 0.5), item('b', 0.5)]
    assert run(backlog, one_team()) == {'a': MON, 'b': MON}


def test_no_defaults_warn() -> None:
    """Estimating without the defaults is deprecated but still works."""
    with pytest.warns(DeprecationWarning, match='default_story_points'):
        result = estimate_ready_date([item('a', None), item('b', 3.0)],
                                     one_team(), MON, NO)
    assert result[0].estimated_ready_date == MON
    assert result[1].estimated_ready_date == date(2026, 6, 17)
