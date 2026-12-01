#! /usr/local/bin/python3
"""Tests for the daily team work hours that the ready date schedule uses.

The company schedule, with its exceptions, is each person's baseline,
and a personal exception overrides that baseline. An exception only
opens a day that the baseline keeps closed when its new_work_days flag is
set. These tests combine the two layers of exceptions on a day that the
company schedule keeps open and on one that it keeps closed.
"""

# Copyright (c) 2026, Tom Björkholm
# MIT License

from datetime import date
from typing import Optional
import pytest
from backlogops import (
    CompanyWorkHours, ExceptionWorkHours, FteException, Membership, Team)
from backlogops.ready_date_schedule import team_hours
from .estimate_helpers import MON, person, workforce

SAT = date(2026, 6, 20)
"""A Saturday, which the default company schedule keeps closed."""


def _exc(day: date, hours: float, new_days: bool) -> ExceptionWorkHours:
    """Return a one-day work-hours exception."""
    return ExceptionWorkHours(start_date=day, end_date=day,
                              hours_per_day=hours, new_work_days=new_days)


def _hours(day: date, company: Optional[ExceptionWorkHours],
           own: Optional[ExceptionWorkHours],
           member: Optional[Membership] = None) -> float:
    """Return the hours a team of Ann has on a day.

    Args:
        day: The day to sum the hours of.
        company: The company exception, or None for none.
        own: Ann's own exception, or None for none.
        member: Ann's membership, or None for a full-time one.
    """
    hours = CompanyWorkHours(exceptions=[] if company is None else [company])
    ann = person('Ann', [] if own is None else [own])
    team = Team(name='T', velocity=1.0, sum_fte_at_velocity=1.0,
                sprint_length=1, members=[member or Membership('Ann')])
    return team_hours(workforce([team], [ann], hours), team, day)


@pytest.mark.parametrize('day, company, own, expected', [
    (MON, None, None, 8.0),
    (SAT, None, None, 0.0),
    (MON, _exc(MON, 4.0, False), None, 4.0),
    (MON, _exc(MON, 0.0, False), None, 0.0),
    (SAT, _exc(SAT, 6.0, False), None, 0.0),
    (SAT, _exc(SAT, 6.0, True), None, 6.0),
    (MON, None, _exc(MON, 10.0, False), 10.0),
    (MON, None, _exc(MON, 0.0, False), 0.0),
    (SAT, None, _exc(SAT, 6.0, False), 0.0),
    (SAT, None, _exc(SAT, 6.0, True), 6.0),
    (MON, _exc(MON, 0.0, False), _exc(MON, 8.0, False), 0.0),
    (MON, _exc(MON, 0.0, False), _exc(MON, 8.0, True), 8.0),
    (MON, _exc(MON, 4.0, False), _exc(MON, 0.0, False), 0.0),
    (MON, _exc(MON, 4.0, False), _exc(MON, 10.0, False), 10.0),
    (SAT, _exc(SAT, 6.0, True), _exc(SAT, 3.0, False), 3.0),
    (SAT, _exc(SAT, 6.0, False), _exc(SAT, 3.0, False), 0.0),
    (SAT, _exc(SAT, 0.0, True), _exc(SAT, 3.0, False), 0.0)])
def test_exception_layers(day: date, company: Optional[ExceptionWorkHours],
                          own: Optional[ExceptionWorkHours],
                          expected: float) -> None:
    """Test a personal exception applies on top of the company hours.

    A company exception that opens a closed day is the baseline of the
    personal one, so a personal exception without new_work_days may then
    change the hours. A personal exception on a day the company keeps
    closed needs new_work_days to work it.
    """
    assert _hours(day, company, own) == expected


@pytest.mark.parametrize('member, expected', [
    (Membership('Ann', 0.5), 4.0),
    (Membership('ANN'), 8.0),
    (Membership('Ann', start_date=MON), 8.0),
    (Membership('Ann', end_date=MON), 8.0),
    (Membership('Ann', start_date=date(2026, 6, 16)), 0.0),
    (Membership('Ann', end_date=date(2026, 6, 14)), 0.0),
    (Membership('Ann', 0.5, fte_exceptions=[
        FteException(MON, MON, 0.25)]), 2.0),
    (Membership('Ann', fte_exceptions=[FteException(MON, MON, 0.0)]), 0.0)])
def test_member_share(member: Membership, expected: float) -> None:
    """Test a member's hours follow the share given to the team that day.

    The person is found ignoring case, and the membership counts on its
    first and last day.
    """
    assert _hours(MON, None, None, member) == expected


def test_share_and_overtime() -> None:
    """Test a part-time share scales a personal over-time day."""
    member = Membership('Ann', 0.5)
    assert _hours(MON, None, _exc(MON, 10.0, False), member) == 5.0


def test_second_exception() -> None:
    """Test a later exception of a person applies on its own days."""
    ann = person('Ann', [_exc(date(2026, 6, 1), 0.0, False),
                         _exc(MON, 4.0, False)])
    team = Team(name='T', velocity=1.0, sum_fte_at_velocity=1.0,
                sprint_length=1, members=[Membership('Ann')])
    assert team_hours(workforce([team], [ann]), team, MON) == 4.0
