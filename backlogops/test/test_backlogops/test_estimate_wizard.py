#! /usr/local/bin/python3
"""Tests for the wizard questions about how backlog items are estimated.

The list matrix readers of a guess by level are fed matrices by the
:class:`MatrixScript` bridge, so their whole-matrix re-ask paths run. The
remaining time section, the focus factor of a team and the display forms
are driven through the full configuration wizard with a scripted console.
"""

# Copyright (c) 2026, Tom Björkholm
# MIT License

import io
from datetime import timedelta
from typing import Optional
import pytest
from wizard_ui_bridge import AskDurationField, MatrixDimension, \
    WizardUiBridgeConsole
from wizard_ui_bridge.duration_style import format_duration, parse_duration
from wizard_ui_bridge.form_helpers import answer_of
from backlogops import BacklogOpsConfig, DefaultStoryPoints, LevelDisplay, \
    RemainingTimeConfig
from backlogops.backlog_ops_wizard import backlog_ops_wizard
from backlogops.estimate_wizard import _POINTS_KIND, _read_def_points, \
    _read_guess, _remaining_rule, _team_focus_off, _time_kind
from backlogops.no_text_io import NoTextIO
from backlogops.wizard_forms import FormResult
from .shared_test_data import def_times
from .wizard_test_helpers import APPEND, COMPANY, CSV_OPTS, DONE, GUI_KEEP, \
    GUI_MAPS_KEEP, JIRA_SKIP, LEVELS_KEEP, MAPS_KEEP, NO_PERSONS, NO_TEAMS, \
    POINTS_SKIP, REMAINING_OFF, STATUS_KEEP, MatrixScript, bridge, \
    cell_start, keep_matrix

AFTER_TEAMS = (['0', '0'] + LEVELS_KEEP + POINTS_SKIP + STATUS_KEEP
               + GUI_MAPS_KEEP + JIRA_SKIP)
"""No presets, then every later stage of the wizard kept at its default."""

NO_WORKFORCE = COMPANY + NO_PERSONS + NO_TEAMS + AFTER_TEAMS
"""A workforce of no persons and no teams, then every later default."""

TEAM_END = DONE + [''] * 3
"""No FTE exceptions, then the team's velocity row kept."""


def one_team(team_row: list[str]) -> list[str]:
    """Return the answers of a workforce of Ada in one team, then defaults.

    Args:
        team_row: The answers of the team's row of the teams matrix: the
            name, and the focus cells when they are asked and enabled. A
            blank alias follows them.

    Returns:
        The answers from the company work hours to the end of the wizard.
    """
    return (COMPANY + [APPEND, 'Ada', ''] + DONE + [APPEND] + team_row + ['']
            + DONE
            + [APPEND, 'ada', '', '', ''] + DONE + TEAM_END + AFTER_TEAMS)


def kept_team(team_row: list[str]) -> list[str]:
    """Return the answers keeping a stored workforce of Ada in one team.

    Args:
        team_row: The answers of the team's row of the teams matrix, as
            for :func:`one_team`.

    Returns:
        The answers from the company work hours to the end of the wizard.
    """
    return (COMPANY + keep_matrix(1, 2) + team_row + [''] + DONE
            + keep_matrix(1, 4) + TEAM_END + AFTER_TEAMS)


def _time_ask() -> AskDurationField:
    """Return the duration cell asking a remaining time."""
    ask = _time_kind(0.3).column.ask
    assert isinstance(ask, AskDurationField)
    return ask


@pytest.mark.parametrize('text, hours', [
    ('1:30:00', 1.5),
    (' 26:30:00 ', 26.5),
    ('2.5 h', 2.5),
    ('24H', 24.0)])
def test_time_style_accepts(text: str, hours: float) -> None:
    """Test a remaining time is typed as a clock or as hours."""
    time, _ = parse_duration(text, _time_ask().duration_style)
    assert time == timedelta(hours=hours)


@pytest.mark.parametrize('text', ['1 d', '1 d 2:00:00', '1 w', '90',
                                  '1:30', '-1:00:00'])
def test_time_style_refuses(text: str) -> None:
    """Test days, weeks, bare numbers and broken clocks are refused.

    Days and weeks are easily read as calendar time, and a bare number
    does not say its unit.
    """
    with pytest.raises(ValueError):
        parse_duration(text, _time_ask().duration_style)


@pytest.mark.parametrize('time, text', [
    (timedelta(hours=26.5), '26:30:00'),
    (timedelta(hours=2), '02:00:00'),
    (timedelta(seconds=1.5), '00:00:01.5')])
def test_time_style_shows(time: timedelta, text: str) -> None:
    """Test a remaining time is shown as hours:minutes:seconds."""
    assert format_duration(time, _time_ask().duration_style) == text


def test_time_style_rewrites() -> None:
    """Test both accepted ways are rewritten into hours:minutes:seconds."""
    style = _time_ask().duration_style
    assert style.rewritten == style.accepted


@pytest.mark.parametrize('time, ok', [(timedelta(hours=2), True),
                                      (None, False)])
def test_time_check(time: Optional[timedelta], ok: bool) -> None:
    """Test a remaining time cell must be filled in."""
    column = _time_kind(0.3).column
    assert (column.error(answer_of(column.ask, time)) is None) is ok


@pytest.mark.parametrize('points, ok', [(2.0, True), (None, False)])
def test_points_check(points: Optional[float], ok: bool) -> None:
    """Test a story points cell must be filled in."""
    column = _POINTS_KIND.column
    assert (column.error(answer_of(column.ask, points)) is None) is ok


def test_def_points_reask() -> None:
    """Test a guess matrix with an empty cell is asked again."""
    scripted = MatrixScript([[[1, None]], [[1, 2.0]]])
    points = _read_def_points(scripted, False, False)
    assert points.get_default_story_points(1) == 2.0
    assert scripted.reasons == [None, 'Row 1, Story points: Please enter a '
                                'value.']


def test_def_points_seeded() -> None:
    """Test a stored guess pre-fills a row per level it gives."""
    scripted = MatrixScript([[[1, 2.0]], [[1, 2.5]]])
    stored = _read_def_points(scripted, False, False)
    _read_def_points(scripted, False, False, stored)
    request = scripted.requests[1]
    assert request.dimensions.default == MatrixDimension(2, 2)
    assert (cell_start(request, 1, 0), cell_start(request, 1, 1)) == (1, 2.0)


def test_def_points_no_seed() -> None:
    """Test a guess that gives no level starts the matrix empty.

    Two empty rows are offered, and required, when a level is to be
    filled in, because a factor is worked out from two levels.
    """
    scripted = MatrixScript([[[1, 2.0], [3, 8.0]]])
    empty = DefaultStoryPoints(stderr_file=NoTextIO())
    _read_def_points(scripted, True, False, empty)
    dimensions = scripted.requests[0].dimensions
    assert dimensions.default == MatrixDimension(3, 2)
    assert dimensions.min == MatrixDimension(3, 2)
    assert cell_start(scripted.requests[0], 1, 1) is None


def test_time_matrix_reask() -> None:
    """Test an incomplete or refused time matrix is asked again.

    The first matrix has an empty time, and the second gives one level
    twice, which validating the configuration refuses.
    """
    scripted = MatrixScript([[[1, None]],
                             [[1, timedelta(hours=1)],
                              [1, timedelta(hours=2)]],
                             [[1, timedelta(hours=1.5)]]])
    config = _read_guess(scripted, _time_kind(0.4), False, False)
    assert config.enable_remaining_time is True
    assert config.default_focus_factor == 0.4
    assert config.get_default_time(1) == timedelta(hours=1, minutes=30)
    reasons = scripted.reasons
    assert len(reasons) == 3
    assert reasons[1] is not None and 'Row 1, Remaining time' in reasons[1]
    assert reasons[2] is not None and 'twice' in reasons[2]


def test_time_seeded() -> None:
    """Test a stored time pre-fills its row with the duration itself."""
    scripted = MatrixScript([[[1, timedelta(hours=1)]]])
    seed = def_times({1: 25.5})
    _read_guess(scripted, _time_kind(0.3), False, False, seed)
    assert cell_start(scripted.requests[0], 1, 1) == timedelta(hours=25.5)


@pytest.mark.parametrize('values, disabled', [
    ({'enable': False, 'guess': True},
     {'focus', 'guess', 'interpolate', 'extrapolate'}),
    ({'enable': True, 'guess': False}, {'interpolate', 'extrapolate'}),
    ({'enable': True, 'guess': True}, set())])
def test_remaining_rule(values: dict[str, object], disabled: set[str]) -> None:
    """Test the remaining time form disables what is not used."""
    assert _remaining_rule(FormResult(values)) == (None, disabled)


@pytest.mark.parametrize('values, disabled', [
    ({}, {'focus'}),
    ({'own_focus': False}, {'focus'}),
    ({'own_focus': True}, set())])
def test_team_focus_off(values: dict[str, object], disabled: set[str]) -> None:
    """Test a team row asks a focus factor only for a team's own."""
    assert _team_focus_off(FormResult(values)) == disabled


def test_remaining_off() -> None:
    """Test not also estimating in remaining time leaves it unused."""
    config = backlog_ops_wizard(bridge(REMAINING_OFF + NO_WORKFORCE))
    remaining = config.remaining_time
    assert remaining.enable_remaining_time is False
    assert not remaining.levels
    assert remaining.default_focus_factor == 0.3


def test_remaining_no_guess() -> None:
    """Test remaining time can be used without a guess by level."""
    answers = ['y', '0.5', ''] + NO_WORKFORCE
    remaining = backlog_ops_wizard(bridge(answers)).remaining_time
    assert remaining.enable_remaining_time is True
    assert remaining.default_focus_factor == 0.5
    assert not remaining.levels
    assert remaining.get_default_time(1) is None


def test_remaining_table() -> None:
    """Test the time matrix stores two levels and fills in between them.

    The two empty rows are filled with level 1 at two hours and level 3
    at 24 hours, typed in hours after a time in days is refused, and both
    filling-in questions are left at yes, so level 2 is guessed at
    between.
    """
    fill = ['y', '', 'y', '', '', '1', '2:00:00', '3', '1 d', '24 h', '']
    remaining = backlog_ops_wizard(bridge(fill + NO_WORKFORCE)).remaining_time
    assert remaining.enable_remaining_time is True
    assert remaining.default_focus_factor == 0.3
    assert [(one.level, one.remaining_time) for one in remaining.levels] \
        == [(1, timedelta(hours=2)), (3, timedelta(hours=24))]
    guess = remaining.get_default_time(2)
    assert guess is not None
    assert guess / timedelta(hours=1) == pytest.approx(48 ** 0.5)


def test_remaining_seeded() -> None:
    """Test stored remaining time pre-fills the form and the matrix."""
    fill = ['y', '0.4', 'y', 'n', 'n', '5', '3:00:00', '']
    first = backlog_ops_wizard(bridge(fill + NO_WORKFORCE))
    kept = [''] * 5 + keep_matrix(1, 2) + NO_WORKFORCE
    again = backlog_ops_wizard(bridge(kept), default=first).remaining_time
    assert again.enable_remaining_time is True
    assert again.default_focus_factor == 0.4
    assert [(one.level, one.remaining_time) for one in again.levels] == \
        [(5, timedelta(hours=3))]


def test_focus_out_of_range() -> None:
    """Test a focus factor out of range is asked again.

    Zero and 3.5 are outside the range from 0.005 to 3.0, which the
    question names, and 2.5 is inside it.
    """
    answers = ['y', '0', '3.5', '2.5', ''] + NO_WORKFORCE
    shown = io.StringIO()
    stdin = io.StringIO('\n'.join(answers) + '\n')
    config = backlog_ops_wizard(WizardUiBridgeConsole(shown, stdin,
                                                      io.StringIO()))
    assert shown.getvalue().count('Focus factor (0.005 to 3.0)') == 3
    assert config.remaining_time.default_focus_factor == 2.5


def test_team_own_focus() -> None:
    """Test a team is asked for, and keeps, a focus factor of its own."""
    team_row = ['T', 'y', '0.6']
    config = backlog_ops_wizard(bridge(['y', '', ''] + one_team(team_row)))
    assert config.available_teams.teams[0].focus_factor == 0.6


def test_team_default_focus() -> None:
    """Test a team without a focus factor of its own stores none.

    The focus factor cell of the team is then disabled, so the console
    does not ask it.
    """
    team_row = ['T', '']
    config = backlog_ops_wizard(bridge(['y', '', ''] + one_team(team_row)))
    assert config.available_teams.teams[0].focus_factor is None


def test_team_focus_not_asked() -> None:
    """Test a team is not asked for a focus factor without remaining time.

    A team that had a focus factor of its own keeps it, because nothing
    was asked about it.
    """
    team_row = ['T', 'y', '0.6']
    first = backlog_ops_wizard(bridge(['y', '', ''] + one_team(team_row)))
    first.remaining_time = RemainingTimeConfig(stderr_file=NoTextIO())
    kept = REMAINING_OFF + kept_team([''])
    again = backlog_ops_wizard(bridge(kept), default=first)
    assert again.remaining_time.enable_remaining_time is False
    assert again.available_teams.teams[0].focus_factor == 0.6


def _output_run(display: list[str]) -> BacklogOpsConfig:
    """Return a configuration of one output preset and the given GUI."""
    answers = (REMAINING_OFF + COMPANY + NO_PERSONS + NO_TEAMS
               + ['0', '1', 'out1', '1']
               + CSV_OPTS + MAPS_KEEP + ['numeric', 'y'] + LEVELS_KEEP
               + POINTS_SKIP + STATUS_KEEP + MAPS_KEEP + display + JIRA_SKIP)
    return backlog_ops_wizard(bridge(answers))


def test_display_omit_asked() -> None:
    """Test the output and GUI display forms store the omit setting.

    The output preset is told to leave out empty columns, and the GUI to
    show them, the opposite of what each of them does by default.
    """
    config = _output_run(['name', 'n'])
    output = config.output_configs['out1']
    assert output.level_display is LevelDisplay.NUMERIC
    assert output.omit_none_column is True
    assert config.gui_display.level_display is LevelDisplay.NAME
    assert config.gui_display.omit_none_column is False


def test_display_omit_default() -> None:
    """Test a kept GUI display form leaves out empty columns."""
    gui = _output_run(GUI_KEEP).gui_display
    assert gui.level_display is LevelDisplay.BOTH
    assert gui.omit_none_column is True
