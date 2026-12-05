#! /usr/local/bin/python3
"""Wizard questions about how backlog items are estimated.

A backlog item nobody has estimated can be given a best guess by level,
in story points and, where remaining time estimates are also used, in
remaining time. Both guesses are asked the same way: one form says
whether to guess at all and whether to fill in the levels between and
beyond the ones given, and one list matrix then gives a value to each
level, a level per row. :func:`_read_guess` asks that matrix for either
kind, told how by a :class:`_GuessKind`.

Remaining time also needs a focus factor: the configuration has a
default one, and each team may have one of its own, which is asked only
when remaining time is enabled.
"""

# Copyright (c) 2026, Tom Björkholm
# MIT License

from dataclasses import dataclass
from datetime import timedelta
from functools import partial
from typing import Callable, Optional, TextIO
from config_as_json import Config
from wizard_ui_bridge import DurationFormat, DurationStyle, WizardUiBridge
from backlogops.default_story_points import DefaultStoryPointLevel, \
    DefaultStoryPoints
from backlogops.remaining_time_config import DefaultRemainingTimeLevel, \
    RemainingTimeConfig
from backlogops.team import FOCUS_FACTOR_RANGE
from backlogops.no_text_io import NoTextIO
from backlogops.wizard_forms import FormField, FormResult, \
    duration_field, int_field, number_field, yes_no_field
from backlogops.wizard_helpers import _MAX_LEVELS
from backlogops.wizard_matrix import ListMatrix, run_matrix
from backlogops.wizard_navigator import _Navigator


@dataclass(frozen=True)
class _GuessKind[V, D: Config]:
    """How one kind of guess by level is asked as a list matrix.

    Attributes:
        instruction: The text shown above the matrix.
        column: The value column beside the level column, keyed 'value'.
        rows: Returns the level and value cell of each level of a guess.
        value: Returns the value of a matrix row whose cells are valid.
        build: Returns the guess of the given levels and values, with the
            interpolate and extrapolate settings.
    """

    instruction: str
    column: FormField
    rows: Callable[[D], list[tuple[int, object]]]
    value: Callable[[FormResult], V]
    build: Callable[[list[tuple[int, V]], bool, bool], D]


def _guess_from[V, D: Config](kind: _GuessKind[V, D], interpolate: bool,
                              extrapolate: bool, rows: list[FormResult]) -> D:
    """Return the guess of the matrix rows, whose cells are all valid."""
    pairs = [(row.whole('level'), kind.value(row)) for row in rows]
    return kind.build(pairs, interpolate, extrapolate)


def _guess_rule[V, D: Config](kind: _GuessKind[V, D], interpolate: bool,
                              extrapolate: bool,
                              rows: list[FormResult]) -> Optional[str]:
    """Return why the guess of the matrix rows is refused, or None.

    The rule runs after every change, so the error report of the check
    is discarded; its message is shown in the matrix instead.
    """
    guess = _guess_from(kind, interpolate, extrapolate, rows)
    return _guess_problem(guess, NoTextIO())


def _guess_problem(guess: Config, error_file: TextIO) -> Optional[str]:
    """Return a re-ask reason when the guess is refused, else None.

    Validating the built configuration is what checks it, so the wizard
    refuses exactly what a stored file refuses, and the same call sorts
    the levels and builds the lookup of the returned object.
    """
    try:
        guess.validate(error_file)
    except (TypeError, ValueError, KeyError) as problem:
        return str(problem.args[0]) if problem.args else str(problem)
    return None


def _read_guess[V, D: Config](ui: WizardUiBridge, kind: _GuessKind[V, D],
                              interpolate: bool, extrapolate: bool,
                              seed: Optional[D] = None) -> D:
    """Ask a guess by level as one list matrix, a level per row.

    Two rows are asked for when a level between or beyond the given ones
    is to be guessed, because a growth factor is worked out from two
    levels. Each cell is checked as it is entered, and the whole matrix
    by validating the configuration it builds. The returned guess is
    validated too, which the rule has already accepted, since validating
    also sorts its levels and builds its lookup.
    """
    least = 2 if interpolate or extrapolate else 1
    matrix = ListMatrix(kind.instruction, [int_field('level', 'Level'),
                                           kind.column],
                        least, _MAX_LEVELS,
                        partial(_guess_rule, kind, interpolate, extrapolate))
    given = kind.rows(seed) if seed is not None else []
    rows = run_matrix(ui, matrix, [FormResult({'level': level, 'value': value})
                                   for level, value in given])
    guess = _guess_from(kind, interpolate, extrapolate, rows)
    guess.validate(ui.error_file())
    return guess


def _points_rows(points: DefaultStoryPoints) -> list[tuple[int, object]]:
    """Return the level and story points of each given level."""
    return [(level.level, level.story_points) for level in points.levels]


def _points_value(row: FormResult) -> float:
    """Return the story points of a matrix row."""
    return row.number('value')


def _points_level(number: int, points: float) -> DefaultStoryPointLevel:
    """Return the default story points of one level."""
    level = DefaultStoryPointLevel()
    level.level = number
    level.story_points = points
    return level


def _points_guess(pairs: list[tuple[int, float]], interpolate: bool,
                  extrapolate: bool) -> DefaultStoryPoints:
    """Return the default story points of the given levels and settings."""
    points = DefaultStoryPoints()
    points.interpolate = interpolate
    points.extrapolate = extrapolate
    points.levels = [_points_level(number, size) for number, size in pairs]
    return points


_POINTS_KIND = _GuessKind(
    instruction='Story points to work a backlog item of each level with, '
                'while the item has no story points of its own and has no '
                'children (a level you leave out is guessed from these '
                'when you asked for that):',
    column=number_field('value', 'Story points', minimum=0.0),
    rows=_points_rows, value=_points_value, build=_points_guess)
"""How the default story points matrix is asked."""


def _read_def_points(ui: WizardUiBridge, interpolate: bool, extrapolate: bool,
                     seed: Optional[DefaultStoryPoints] = None
                     ) -> DefaultStoryPoints:
    """Ask the default story points as one list matrix, a level per row."""
    return _read_guess(ui, _POINTS_KIND, interpolate, extrapolate, seed)


_WORK_FORMATS = frozenset({DurationFormat.CLOCK, DurationFormat.HOURS})
"""Hours:minutes:seconds and hours with 'h', which no one reads as days."""

_TIME_STYLE = DurationStyle(accepted=_WORK_FORMATS,
                            preferred=DurationFormat.CLOCK,
                            rewritten=_WORK_FORMATS)
"""How a remaining time is typed and shown in the wizard.

A remaining time is focused work time, so days and weeks, which are
easily read as calendar time, are refused, and so is a bare number, which
does not say its unit. A value is shown as hours:minutes:seconds, as it
is written in a configuration file, and a graphical or textual bridge
rewrites what the user typed into that form when the cell is left.
"""

_TIME_HELP = (
    'Focused work time of one person, as hours:minutes:seconds, such as '
    '26:30:00, or as hours, such as 2.5 h. Days and weeks are not '
    'accepted, so that the time is not mistaken for calendar time.')
"""Help text of a remaining time cell."""


def _time_value(row: FormResult) -> timedelta:
    """Return the remaining time of a matrix row."""
    return row.duration('value')


def _time_rows(config: RemainingTimeConfig) -> list[tuple[int, object]]:
    """Return the level and remaining time of each given level."""
    return [(level.level, level.remaining_time) for level in config.levels]


def _time_level(number: int, time: timedelta) -> DefaultRemainingTimeLevel:
    """Return the default remaining time of one level."""
    level = DefaultRemainingTimeLevel()
    level.level = number
    level.remaining_time = time
    return level


def _time_guess(focus: float, pairs: list[tuple[int, timedelta]],
                interpolate: bool, extrapolate: bool) -> RemainingTimeConfig:
    """Return remaining time enabled with a focus factor and a guess."""
    config = RemainingTimeConfig()
    config.enable_remaining_time = True
    config.default_focus_factor = focus
    config.interpolate = interpolate
    config.extrapolate = extrapolate
    config.levels = [_time_level(number, time) for number, time in pairs]
    return config


def _time_kind(focus: float) -> _GuessKind[timedelta, RemainingTimeConfig]:
    """Return how the default remaining time matrix is asked.

    The remaining time is a duration cell of the bridge in the style
    :data:`_TIME_STYLE`, which reads, checks and shows the value itself.
    """
    column = duration_field('value', 'Remaining time', _TIME_STYLE,
                            help_text=_TIME_HELP)
    return _GuessKind(
        instruction='Remaining time (focused work of one person, as '
                    'hours:minutes:seconds such as 26:30:00 or as hours '
                    'such as 2.5 h) to work a backlog item of each level '
                    'with, while the item has no remaining time of its own '
                    'and has no children (a level you leave out is guessed '
                    'from these when you asked for that):',
        column=column, rows=_time_rows, value=_time_value,
        build=partial(_time_guess, focus))


def _guess_fields(unit: str) -> list[FormField]:
    """Return the fields asking whether and how to guess a size."""
    return [
        yes_no_field('guess', 'Guess the size of backlog items that have no '
                     f'{unit}?', False),
        yes_no_field('interpolate', 'Also guess a level between the levels '
                     'you give?', True),
        yes_no_field('extrapolate', 'Also guess a level above the highest '
                     'or below the lowest level you give?', True)]


def _guess_disabled(values: FormResult) -> set[str]:
    """Return the filling-in questions, when nothing is guessed at all."""
    return set() if values.flag('guess') else {'interpolate', 'extrapolate'}


def _guess_seed(guess: bool, interpolate: bool,
                extrapolate: bool) -> dict[str, object]:
    """Return the values of the guess fields of a stored guess."""
    return {'guess': guess, 'interpolate': interpolate,
            'extrapolate': extrapolate}


_DEF_POINTS_QUESTION = (
    'A backlog item that nobody has estimated is worked with no story '
    'points at all unless you give a best guess for its level here. An '
    'item that has story points of its own, and an item that is only a '
    'container for its children, takes nothing from that guess.')
"""Instruction shown above the default story points form."""


def _def_points_rule(values: FormResult) -> tuple[Optional[str], set[str]]:
    """Disable the filling-in questions when nothing is guessed at all."""
    return None, _guess_disabled(values)


def _build_def_points(nav: _Navigator, default: Optional[DefaultStoryPoints]
                      ) -> DefaultStoryPoints:
    """Ask what an unestimated backlog item is worked with.

    Whether to guess at all, and whether to fill in the levels between
    and beyond the ones given, are asked on one form; the levels
    themselves are then one list matrix, which is only asked for when
    there is a guess to make.
    """
    seed = None if default is None else FormResult(_guess_seed(
        bool(default.levels), default.interpolate, default.extrapolate))
    values = nav.ask_form(_DEF_POINTS_QUESTION, _guess_fields('story points'),
                          _def_points_rule, seed=seed)
    if not values.flag('guess'):
        return DefaultStoryPoints()
    interpolate = values.flag('interpolate')
    extrapolate = values.flag('extrapolate')
    return nav.ask_guess(lambda ui, sd: _read_def_points(
        ui, interpolate, extrapolate, sd), DefaultStoryPoints, seed=default)


_FOCUS_HELP = (
    'The focus factor is the fraction of the working time that counts as '
    'focused work on the backlog items. It makes up for meetings, other '
    'work and optimism or pessimism in the estimates. Common values are '
    'from 0.1 to 0.5.')
"""What a focus factor is, shown with a question that asks one."""


def _focus_field(default: float) -> FormField:
    """Return the field asking a focus factor within the allowed range."""
    lowest, highest = FOCUS_FACTOR_RANGE
    return number_field('focus', f'Focus factor ({lowest} to {highest})',
                        default=default, minimum=lowest, maximum=highest)


_REMAINING_QUESTION = (
    'Estimating in story points is recommended. Enable remaining time '
    'estimates only when the backlog items must be estimated in remaining '
    'time, which is ideal focused work time of one person. Story points '
    'stay in use either way, so both kinds of estimates may be used, such '
    'as while moving from remaining time to story points. ' + _FOCUS_HELP)
"""Instruction shown above the remaining time form."""


def _remaining_fields() -> list[FormField]:
    """Return the fields of the remaining time form."""
    return [yes_no_field('enable', 'Also estimate in remaining time?', False),
            _focus_field(0.3)] + _guess_fields('remaining time')


def _remaining_rule(values: FormResult) -> tuple[Optional[str], set[str]]:
    """Disable the rest when remaining time is not used at all."""
    if not values.flag('enable'):
        return None, {'focus', 'guess', 'interpolate', 'extrapolate'}
    return None, _guess_disabled(values)


def _remaining_seed(default: Optional[RemainingTimeConfig]
                    ) -> Optional[FormResult]:
    """Return the form values of a stored remaining time configuration."""
    if default is None:
        return None
    return FormResult({'enable': default.enable_remaining_time,
                       'focus': default.default_focus_factor,
                       **_guess_seed(bool(default.levels), default.interpolate,
                                     default.extrapolate)})


def _build_remaining(nav: _Navigator, default: Optional[RemainingTimeConfig]
                     ) -> RemainingTimeConfig:
    """Ask whether remaining time is used, and how it is guessed.

    Whether to use remaining time, the default focus factor, whether to
    guess at all, and whether to fill in the levels between and beyond
    the ones given, are asked on one form. When remaining time is not
    used, nothing more is asked. The levels are then one list matrix,
    which is only asked for when there is a guess to make.
    """
    values = nav.ask_form(_REMAINING_QUESTION, _remaining_fields(),
                          _remaining_rule, seed=_remaining_seed(default))
    if not values.flag('enable'):
        return RemainingTimeConfig()
    kind = _time_kind(values.number('focus'))
    if not values.flag('guess'):
        return kind.build([], False, False)
    interpolate = values.flag('interpolate')
    extrapolate = values.flag('extrapolate')
    return nav.ask_guess(lambda ui, sd: _read_guess(ui, kind, interpolate,
                                                    extrapolate, sd),
                         RemainingTimeConfig, seed=default)


def _team_focus_fields(default: float) -> list[FormField]:
    """Return the columns asking whether and which own focus factor."""
    return [yes_no_field('own_focus', 'Own focus factor', False,
                         help_text='Whether the team has a focus factor of '
                         'its own instead of the default one.'),
            _focus_field(default)]


def _team_focus_off(values: FormResult) -> set[str]:
    """Return the focus factor key when the team has none of its own.

    The focus factor cell of such a team row is then disabled. A row that
    does not ask for a focus factor has no answer to the question, which
    counts as having none of its own.
    """
    return set() if values.raw('own_focus') is True else {'focus'}


def _team_focus_seed(focus_factor: Optional[float]) -> dict[str, object]:
    """Return the values of the focus fields of a stored team."""
    return {'own_focus': focus_factor is not None, 'focus': focus_factor}


def _team_focus(values: FormResult) -> Optional[float]:
    """Return the own focus factor a teams matrix row gives, or None."""
    return values.number('focus') if values.flag('own_focus') else None
