#! /usr/local/bin/python3
"""Tests for the list matrix toolkit of the wizards.

The end-to-end tests drive :func:`run_matrix` through the scripted console
bridge, which asks each cell in turn and offers a menu to append or delete
the last row, and through the :class:`MatrixScript` bridge, which returns
whole matrices, so the whole-matrix re-ask path runs. The focused tests
check the request a matrix is asked with, its live validator, its
disabled cells, the labelled matrix of a fixed row per label, the
repeating matrix of a repeated column and the common rules.
"""

# Copyright (c) 2026, Tom Björkholm
# MIT License

from dataclasses import replace
from datetime import date
import io
from typing import Optional
import pytest
from wizard_ui_bridge import AskLabelCell, CellPosition, MatrixDimension, \
    MatrixRequest, PartMatrixValidationRes, PrefillValueType, \
    WizardUiBridgeConsole
from wizard_ui_bridge.form_helpers import answer_of, initial_answer
from wizard_ui_bridge.matrix_helpers import cell_at
from backlogops.wizard_forms import FormResult, choice_field, date_field, \
    number_field, opt_text_field, text_field, yes_no_field
from backlogops.wizard_matrix import ListMatrix, RepeatingMatrix, \
    all_rules, each_row, labelled_matrix, run_matrix, unique_rule
from .wizard_test_helpers import APPEND, APPEND_COLUMN, DONE, MatrixScript, \
    bridge, cell_start


def _late(row: FormResult) -> Optional[str]:
    """Reject a row whose date is after the end of 2026."""
    return 'Too late.' if row.day('day') > date(2026, 12, 31) else None


def _matrix(max_rows: int = 3) -> ListMatrix:
    """Return a matrix of a unique name and a date per row."""
    columns = [text_field('name', 'Name'), date_field('day', 'Day')]
    rule = all_rules(unique_rule('name', 'name'), each_row(_late))
    return ListMatrix('Names and days:', columns, 0, max_rows, rule)


def _rows(*pairs: tuple[str, date]) -> list[FormResult]:
    """Return matrix rows of the given names and days."""
    return [FormResult({'name': name, 'day': day}) for name, day in pairs]


def _request(matrix: ListMatrix,
             seed: Optional[list[FormResult]] = None) -> MatrixRequest:
    """Return the request a matrix with no minimum rows is first asked with.

    The matrix is answered with no rows, which such a matrix accepts.
    """
    scripted = MatrixScript([[]])
    run_matrix(scripted, matrix, seed or [])
    return scripted.requests[0]


def test_console_rows() -> None:
    """Test a console appends rows to an empty matrix and accepts it."""
    answers = [APPEND, 'Ada', '2026-01-02', APPEND, 'Bo', '2026-03-04'] + DONE
    rows = run_matrix(bridge(answers), _matrix())
    assert [(row.text('name'), row.day('day')) for row in rows] == [
        ('Ada', date(2026, 1, 2)), ('Bo', date(2026, 3, 4))]


def test_console_seeded() -> None:
    """Test a console keeps seeded cells on blank answers."""
    seed = _rows(('Ada', date(2026, 1, 2)))
    rows = run_matrix(bridge(['', '2026-05-06'] + DONE), _matrix(), seed)
    assert [(row.text('name'), row.day('day')) for row in rows] == [
        ('Ada', date(2026, 5, 6))]


def test_dimensions() -> None:
    """Test the header row counts in the dimensions, the columns are fixed.

    The matrix starts with one row per seed row, at least the minimum
    and at most the maximum number of rows.
    """
    seed = _rows(('A', date(2026, 1, 1)), ('B', date(2026, 1, 1)),
                 ('C', date(2026, 1, 1)))
    dimensions = _request(_matrix(2), seed).dimensions
    assert dimensions.min == MatrixDimension(1, 2)
    assert dimensions.max == MatrixDimension(3, 2)
    assert dimensions.default == MatrixDimension(3, 2)


def test_header_labels() -> None:
    """Test the header row holds a bold label per column header."""
    request = _request(_matrix())
    labels = [cell_at(request.ask_cells, CellPosition(0, column))
              for column in range(2)]
    assert all(isinstance(label, AskLabelCell) and label.bold
               for label in labels)
    assert [label.text for label in labels
            if isinstance(label, AskLabelCell)] == ['Name', 'Day']


def test_seed_start_values() -> None:
    """Test a seeded row starts on its values, an added row empty."""
    request = _request(_matrix(), _rows(('Ada', date(2026, 1, 2))))
    assert cell_start(request, 1, 0) == 'Ada'
    assert cell_start(request, 2, 0) is None


def test_unfit_seed_dropped() -> None:
    """Test a seed row whose choice is no longer offered is left out."""
    columns = [choice_field('who', 'Who', ['Ada', 'Bo'])]
    matrix = ListMatrix('Q', columns, 0, 5)
    seed = [FormResult({'who': 'Cy'}), FormResult({'who': 'Bo'})]
    request = _request(matrix, seed)
    assert request.dimensions.default == MatrixDimension(2, 1)
    assert cell_start(request, 1, 0) == 'Bo'


def test_cell_namer() -> None:
    """Test a cell is named by its item row number and column header."""
    namer = _request(_matrix()).cell_namer
    assert namer is not None
    assert namer([], CellPosition(2, 1)) == 'Row 2, Day'


@pytest.mark.parametrize('first, reason', [
    ([['Ada', None]], 'Row 1, Day: Please enter a date.'),
    ([['Ada', date(2026, 1, 1)], ['ADA', date(2026, 1, 2)]],
     "The name 'ADA' is used more than once."),
    ([['Ada', date(2027, 1, 1)]], 'Row 1: Too late.')])
def test_reask(first: list[list[Optional[PrefillValueType]]],
               reason: str) -> None:
    """Test an invalid matrix is asked again with its problem shown.

    The re-asked matrix starts on the answers given, so no work is lost.
    """
    scripted = MatrixScript([[list(row) for row in first],
                             [['Ada', date(2026, 6, 1)]]])
    rows = run_matrix(scripted, _matrix())
    assert [row.text('name') for row in rows] == ['Ada']
    assert scripted.reasons == [None, reason]
    assert cell_start(scripted.requests[1], 1, 0) == first[0][0]


def _check(matrix: ListMatrix, answers: list[list[Optional[PrefillValueType]]],
           changed: Optional[CellPosition]) -> PartMatrixValidationRes:
    """Return the live validator's result for the given item rows."""
    request = _request(matrix, _rows(*[('x', date(2026, 1, 1))] * 3))
    validator = request.partial_validator
    assert validator is not None
    grid = [[None, None]] + [
        [answer_of(cell_at(request.ask_cells, CellPosition(row, column)),
                   value) for column, value in enumerate(values)]
        for row, values in enumerate(answers, start=1)]
    return validator(grid, changed)


def _validate(answers: list[list[Optional[PrefillValueType]]],
              changed: Optional[CellPosition]) -> tuple[bool, str]:
    """Return the validity and message of the given item rows."""
    result = _check(_matrix(), answers, changed)
    return result.is_valid, result.message


def test_validator_valid() -> None:
    """Test a valid matrix is reported valid with no message."""
    assert _validate([['Ada', date(2026, 1, 1)]], None) == (True, '')


@pytest.mark.parametrize('changed, message', [
    (None, 'Row 1, Name: Please enter a value.'),
    (CellPosition(2, 1), 'Row 2, Day: Please enter a date.')])
def test_validator_changed(changed: Optional[CellPosition],
                           message: str) -> None:
    """Test the changed cell's own problem is shown before the first one."""
    answers: list[list[Optional[PrefillValueType]]] = [
        [None, date(2026, 1, 1)], ['Bo', None]]
    assert _validate(answers, changed) == (False, message)


def test_rule_after_cells() -> None:
    """Test the rule is not called while a cell is invalid.

    The rule reads the date with a strict getter, which would fail on the
    empty date, so only the cell's own problem is reported.
    """
    valid, message = _validate([['Ada', None], ['Ada', None]], None)
    assert not valid
    assert message == 'Row 1, Day: Please enter a date.'


def _day_of(row: FormResult,
            changed: str) -> list[tuple[str, PrefillValueType]]:
    """Offer a day for an empty day cell when the name changes."""
    if changed != 'name' or row.raw('day') is not None:
        return []
    return [('day', date(2026, 7, 1))]


@pytest.mark.parametrize('changed, prefills', [
    (CellPosition(2, 0), ((CellPosition(2, 1), date(2026, 7, 1)),)),
    (CellPosition(1, 0), ()),
    (CellPosition(2, 1), ()),
    (CellPosition(0, 0), ()),
    (None, ())])
def test_prefill_row(changed: Optional[CellPosition],
                     prefills: tuple[tuple[CellPosition, date], ...]) -> None:
    """Test a prefill fills a cell in the row of the changed cell only.

    Row 1 already has its day, so only row 2 is offered one, and no
    change, or a change of the header row, offers no prefill.
    """
    matrix = replace(_matrix(), prefill=_day_of)
    answers: list[list[Optional[PrefillValueType]]] = [
        ['Ada', date(2026, 1, 1)], ['Bo', None]]
    assert _check(matrix, answers, changed).prefill_values == prefills


def test_initial_valid() -> None:
    """Test the starting answers of seeded cells pass the validator."""
    request = _request(_matrix(), _rows(('Ada', date(2026, 1, 1))))
    validator = request.partial_validator
    assert validator is not None
    row = [initial_answer(cell_at(request.ask_cells, CellPosition(1, col)))
           for col in range(2)]
    assert validator([[None, None], row], None).is_valid


@pytest.mark.parametrize('names, problem', [
    (['a', 'b'], None),
    (['a', None, None], None),
    (['a', 'B', 'A'], "The thing 'A' is used more than once.")])
def test_unique_rule(names: list[Optional[str]],
                     problem: Optional[str]) -> None:
    """Test a text used twice is rejected ignoring case, blanks are not."""
    rows = [FormResult({'n': name}) for name in names]
    assert unique_rule('n', 'thing')(rows) == problem


@pytest.mark.parametrize('tags, problem', [
    ([['b', None], ['d']], None),
    ([['b', 'B'], []], "The thing 'B' is used more than once."),
    ([['c'], [None]], "The thing 'c' is used more than once."),
    ([[None], ['a']], "The thing 'a' is used more than once.")])
def test_unique_also(tags: list[list[Optional[str]]],
                     problem: Optional[str]) -> None:
    """Test the texts of two columns, one repeated, are compared together.

    A text may not repeat in its own row or across rows, ignoring case.
    """
    rows = [FormResult({'n': name, 't': texts})
            for name, texts in zip(['a', 'c'], tags)]
    assert unique_rule('n', 'thing', 't')(rows) == problem


def test_each_row_numbers() -> None:
    """Test a row rule's problem names the first rejected row."""
    rows = _rows(('a', date(2026, 1, 1)), ('b', date(2027, 1, 1)),
                 ('c', date(2028, 1, 1)))
    assert each_row(_late)(rows) == 'Row 2: Too late.'
    assert each_row(_late)(rows[:1]) is None


def test_all_rules_first() -> None:
    """Test the first rule with a problem gives the combined problem."""
    rows = _rows(('a', date(2027, 1, 1)), ('a', date(2026, 1, 1)))
    assert _matrix().rule(rows) == "The name 'a' is used more than once."
    assert all_rules()(rows) is None


def _labelled() -> ListMatrix:
    """Return a matrix of a required number per team, A and B."""
    return labelled_matrix('Numbers:', [number_field('n', 'N')], 'Team',
                           ['A', 'B'])


def test_labelled_request() -> None:
    """Test a labelled matrix has a fixed row per label, labels first.

    The label column has a bold header and a plain label per row, a cell
    is named by its row's label, and only the number cells are read.
    """
    scripted = MatrixScript([[[None, 1.0], [None, 2.0]]])
    rows = run_matrix(scripted, _labelled())
    assert [row.number('n') for row in rows] == [1.0, 2.0]
    request = scripted.requests[0]
    dimensions = request.dimensions
    assert dimensions.min == dimensions.max == dimensions.default == \
        MatrixDimension(3, 2)
    cells = [cell_at(request.ask_cells, CellPosition(row, 0))
             for row in range(3)]
    assert [(cell.text, cell.bold) for cell in cells
            if isinstance(cell, AskLabelCell)] == [
        ('Team', True), ('A', False), ('B', False)]
    assert request.cell_namer is not None
    assert request.cell_namer([], CellPosition(2, 1)) == 'B, N'


def test_labelled_console() -> None:
    """Test a console asks a labelled matrix with no resize menu.

    The seed starts row A on its value, which a blank answer keeps. Row B
    is left empty, so the matrix is asked again with the problem naming
    the row by its label.
    """
    stdout = io.StringIO()
    stdin = io.StringIO('\n'.join(['', '', '', '2']) + '\n')
    console = WizardUiBridgeConsole(stdout, stdin, io.StringIO())
    rows = run_matrix(console, _labelled(), [FormResult({'n': 1.0})])
    assert [row.number('n') for row in rows] == [1.0, 2.0]
    assert 'B, N: Please enter a value.' in stdout.getvalue()


def _off_unless_on(row: FormResult) -> set[str]:
    """Disable the number of a row whose yes/no cell is not yes."""
    return set() if row.raw('on') is True else {'n'}


def _switched() -> ListMatrix:
    """Return a matrix of a yes/no and a required number it switches on."""
    columns = [yes_no_field('on', 'On', False), number_field('n', 'N')]
    return ListMatrix('Q', columns, 0, 3, disabled=_off_unless_on)


@pytest.mark.parametrize('answers, valid, disabled', [
    ([[False, None], [True, 2.0]], True, (CellPosition(1, 1),)),
    ([[True, None]], False, ())])
def test_disabled_cells(answers: list[list[Optional[PrefillValueType]]],
                        valid: bool,
                        disabled: tuple[CellPosition, ...]) -> None:
    """Test a disabled cell is reported and its own problem is not.

    An empty number of a row switched off is irrelevant, while an empty
    number of a row switched on must be filled in.
    """
    result = _check(_switched(), answers, None)
    assert result.is_valid is valid
    assert result.disable_cells == disabled


def test_disabled_console() -> None:
    """Test a console skips a disabled cell and accepts its empty value."""
    rows = run_matrix(bridge([APPEND, 'n', APPEND, 'y', '3'] + DONE),
                      _switched())
    assert [(row.flag('on'), row.raw('n')) for row in rows] == [
        (False, None), (True, 3.0)]


def _repeating() -> RepeatingMatrix:
    """Return a matrix of a name and at most two optional tags per row."""
    return RepeatingMatrix('Q', [text_field('name', 'Name')], 0, 5,
                           repeated=opt_text_field('tag', 'Tag'),
                           max_repeats=2)


def _tagged(*tags: list[Optional[str]]) -> list[FormResult]:
    """Return rows named by number, each with the given tags."""
    return [FormResult({'name': str(number), 'tag': row_tags})
            for number, row_tags in enumerate(tags, start=1)]


@pytest.mark.parametrize('seed, columns', [
    ([], (2, 3, 2)),
    (_tagged(['a'], [None, 'b']), (2, 3, 3)),
    (_tagged(['a', 'b', 'c']), (2, 4, 4))])
def test_repeat_widths(seed: list[FormResult],
                       columns: tuple[int, int, int]) -> None:
    """Test the repeated column is shown once, or as often as a seed row.

    The most repeats are raised to those of a seed row, so no seed value
    is lost. The columns are the fewest, most and starting ones.
    """
    dimensions = _request(_repeating(), seed).dimensions
    assert (dimensions.min.columns, dimensions.max.columns,
            dimensions.default.columns) == columns


def test_repeat_cells() -> None:
    """Test each repeat is numbered in its header and in its cell name.

    A seed row with fewer repeats than the matrix starts its other
    repeats empty.
    """
    request = _request(_repeating(), _tagged(['a', 'b'], ['c']))
    headers = [cell_at(request.ask_cells, CellPosition(0, column))
               for column in range(3)]
    assert [label.text for label in headers
            if isinstance(label, AskLabelCell)] == ['Name', 'Tag 1', 'Tag 2']
    assert [cell_start(request, 2, column) for column in range(3)] == \
        ['2', 'c', None]
    assert request.cell_namer is not None
    assert request.cell_namer([], CellPosition(2, 2)) == 'Row 2, Tag 2'


def test_repeat_console() -> None:
    """Test a console appends a repeat, read as one list per row."""
    answers = [APPEND, 'A', 'x', APPEND, 'B', '', APPEND_COLUMN, '', 'y']
    rows = run_matrix(bridge(answers + DONE), _repeating())
    assert [row.raw('tag') for row in rows] == [['x', None], [None, 'y']]
    assert [row.texts('tag') for row in rows] == [['x'], ['y']]
