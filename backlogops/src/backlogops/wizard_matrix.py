#! /usr/local/bin/python3
"""Ask a list of items as one matrix form: a header row, one row per item.

A list matrix asks a variable number of similar items, such as the holiday
periods of the company or the members of a team, on a single screen through
the ``ask_matrix_form`` method of a ``WizardUiBridge``. The user sees every
item at once and appends or deletes the last row, instead of first saying
how many items there are.

Each column is a :class:`~backlogops.wizard_forms.FormField`: its short
question is the column header, its ask is the cell shown in every item row,
and its error and value functions check and read the answer to that cell.
Each item row is read back as a :class:`~backlogops.wizard_forms.FormResult`
keyed by column key, so a matrix row is read with the same strict getters
as a form. A rule checks what spans cells, such as an end date before its
start date or a name used twice; :func:`each_row`, :func:`unique_rule` and
:func:`all_rules` build the common rules. A prefill derives defaults for
other cells of a row from the cell just changed, such as an end date from
its start date, as the prefill of a form does.

The rows can only grow or shrink at the end, so the position of a row never
changes while the matrix is asked. A seed row whose choice is no longer
offered, such as a member whose person was removed, is left out.
"""

# Copyright (c) 2026, Tom Björkholm
# MIT License

from dataclasses import dataclass
from functools import partial
from typing import Callable, Optional, Sequence
from wizard_ui_bridge import AnswerCell, AnswerCells, AskCell, \
    AskChoiceField, AskLabelCell, CellPosition, MatrixConsoleQuestion, \
    MatrixDimension, MatrixDimensions, MatrixRequest, \
    PartMatrixValidationRes, PrefillCellValues, PrefillValueType, \
    WizardUiBridge
from backlogops.wizard_forms import FormField, FormResult, _no_prefill, \
    _seed_field, _values_of

_HEADER_ROWS = 1
"""The number of header rows above the item rows."""

_CONSOLE = MatrixConsoleQuestion(use_help_text=False,
                                 show_horizontal_label=False,
                                 show_vertical_label=False, row_order=True,
                                 use_cell_namer=True)
"""Ask a console one item row after the other, naming each cell."""


def _no_rows_rule(_rows: list[FormResult]) -> Optional[str]:
    """Report no problem that spans cells."""
    return None


@dataclass(frozen=True)
class ListMatrix:
    """A list matrix: its question, columns, row limits, rule and prefill.

    Attributes:
        question: The instruction shown above the matrix.
        columns: One form field per column, in left-to-right order.
        min_rows: The fewest item rows the user may leave.
        max_rows: The most item rows the user may have.
        rule: Returns a problem spanning the cells of the rows, or None.
            It is only called when every cell is valid on its own, so it
            may read the rows with the strict getters.
        prefill: Given the values of the row of the cell just changed and
            the key of its column, returns (key, value) pairs to place
            into other cells of that row. It owns idempotency, so it
            should only offer a value it means to fill in. A prefill is
            a live-editing convenience that a bridge may not apply.
    """

    question: str
    columns: Sequence[FormField]
    min_rows: int
    max_rows: int
    rule: Callable[[list[FormResult]], Optional[str]] = _no_rows_rule
    prefill: Callable[[FormResult, str],
                      list[tuple[str, PrefillValueType]]] = _no_prefill


def run_matrix(bridge: WizardUiBridge, matrix: ListMatrix,
               seed: Sequence[FormResult] = ()) -> list[FormResult]:
    """Ask a list matrix and return its validated item rows.

    The matrix starts with one row per seed row, each cell on its seed
    value, and at least ``min_rows`` rows. A bridge that validates on
    submit returns only valid answers; a plain console bridge may return
    an invalid matrix, which is asked again with the problem shown and
    the user's own answers kept.
    """
    rows = [row for row in seed if _fits(matrix.columns, row)]
    reason: Optional[str] = None
    while True:
        answers = bridge.ask_matrix_form(_request(matrix, rows),
                                         re_ask_reason=reason)
        items = _items(answers)
        rows = [FormResult(_values_of(matrix.columns, item))
                for item in items]
        reason = _problem(matrix, items, None)
        if reason is None:
            return rows


def _fits(columns: Sequence[FormField], row: FormResult) -> bool:
    """Return whether every choice of a seed row is still offered."""
    return all(row.raw(field.key) is None
               or row.raw(field.key) in field.ask.choices
               for field in columns if isinstance(field.ask, AskChoiceField))


def _request(matrix: ListMatrix, rows: Sequence[FormResult]) -> MatrixRequest:
    """Return the matrix request that starts on the given rows."""
    width = len(matrix.columns)
    count = min(max(len(rows), matrix.min_rows), matrix.max_rows)
    dimensions = MatrixDimensions(min=_shape(matrix.min_rows, width),
                                  max=_shape(matrix.max_rows, width),
                                  default=_shape(count, width))
    return MatrixRequest(long_question=matrix.question,
                         ask_cells=partial(_cell_at, matrix.columns, rows),
                         dimensions=dimensions, console_question=_CONSOLE,
                         partial_validator=partial(_validate, matrix),
                         cell_namer=partial(_name_cell, matrix.columns))


def _shape(items: int, width: int) -> MatrixDimension:
    """Return the dimensions of a matrix with ``items`` item rows."""
    return MatrixDimension(items + _HEADER_ROWS, width)


def _cell_at(columns: Sequence[FormField], rows: Sequence[FormResult],
             position: CellPosition) -> AskCell:
    """Return the header label, or the item cell on its seed value."""
    field = columns[position.column]
    if position.row < _HEADER_ROWS:
        return AskLabelCell(field.ask.short_question, bold=True)
    index = position.row - _HEADER_ROWS
    if index < len(rows):
        return _seed_field(field, rows[index].raw(field.key)).ask
    return field.ask


def _name_cell(columns: Sequence[FormField], _answers: AnswerCells,
               position: CellPosition) -> str:
    """Name a cell by its item number and column, as in 'Row 2, Name'."""
    number = position.row - _HEADER_ROWS + 1
    return f'Row {number}, {columns[position.column].ask.short_question}'


def _validate(matrix: ListMatrix, answers: AnswerCells,
              changed: Optional[CellPosition]) -> PartMatrixValidationRes:
    """Validate the current answers for the bridge's live feedback."""
    items = _items(answers)
    problem = _problem(matrix, items, changed)
    return PartMatrixValidationRes(problem is None, problem or '',
                                   prefill_values=_prefills(matrix, items,
                                                            changed))


def _prefills(matrix: ListMatrix, items: list[list[AnswerCell]],
              changed: Optional[CellPosition]) -> PrefillCellValues:
    """Translate the prefill's key requests into cells of the changed row.

    Only a change of an item cell offers prefills, so with no changed cell
    there are none.
    """
    if changed is None or changed.row < _HEADER_ROWS:
        return ()
    columns = matrix.columns
    row = FormResult(_values_of(columns, items[changed.row - _HEADER_ROWS]))
    column_of = {field.key: column for column, field in enumerate(columns)}
    offers = matrix.prefill(row, columns[changed.column].key)
    return tuple((CellPosition(changed.row, column_of[key]), value)
                 for key, value in offers)


def _items(answers: AnswerCells) -> list[list[AnswerCell]]:
    """Return the answers of the item rows, below the header."""
    return [[_input(cell) for cell in row] for row in answers[_HEADER_ROWS:]]


def _input(cell: Optional[AnswerCell]) -> AnswerCell:
    """Return the answer of an input cell, which an item row only holds."""
    assert cell is not None
    return cell


def _problem(matrix: ListMatrix, items: list[list[AnswerCell]],
             changed: Optional[CellPosition]) -> Optional[str]:
    """Return the most relevant problem of the matrix, or None when valid.

    The own problem of the changed cell comes first, then that of the
    first invalid cell, and only when every cell is valid the rule.
    """
    errors = _cell_errors(matrix.columns, items)
    if changed is not None and changed in errors:
        return errors[changed]
    if errors:
        return next(iter(errors.values()))
    return matrix.rule([FormResult(_values_of(matrix.columns, item))
                        for item in items])


def _cell_errors(columns: Sequence[FormField],
                 items: list[list[AnswerCell]]) -> dict[CellPosition, str]:
    """Return the named own problem of each invalid cell, in row order."""
    errors: dict[CellPosition, str] = {}
    for index, item in enumerate(items):
        for column, (field, answer) in enumerate(zip(columns, item)):
            error = field.error(answer)
            if error is not None:
                position = CellPosition(index + _HEADER_ROWS, column)
                name = _name_cell(columns, (), position)
                errors[position] = f'{name}: {error}'
    return errors


def each_row(rule: Callable[[FormResult], Optional[str]]
             ) -> Callable[[list[FormResult]], Optional[str]]:
    """Return a matrix rule that checks every row, naming the first bad one."""
    def check(rows: list[FormResult]) -> Optional[str]:
        """Return the problem of the first row the rule rejects."""
        for number, row in enumerate(rows, start=1):
            problem = rule(row)
            if problem is not None:
                return f'Row {number}: {problem}'
        return None
    return check


def unique_rule(key: str, what: str
                ) -> Callable[[list[FormResult]], Optional[str]]:
    """Return a matrix rule rejecting a text in two rows, ignoring case.

    A blank text is not compared, so an optional column may be left blank
    in several rows.
    """
    def check(rows: list[FormResult]) -> Optional[str]:
        """Return a problem naming the first text used twice."""
        seen: set[str] = set()
        for row in rows:
            text = row.opt_text(key)
            if text and text.lower() in seen:
                return f'The {what} {text!r} is used more than once.'
            if text:
                seen.add(text.lower())
        return None
    return check


def all_rules(*rules: Callable[[list[FormResult]], Optional[str]]
              ) -> Callable[[list[FormResult]], Optional[str]]:
    """Return a matrix rule giving the first problem of the given rules."""
    def check(rows: list[FormResult]) -> Optional[str]:
        """Return the first problem any of the rules finds."""
        return next((problem for problem in (rule(rows) for rule in rules)
                     if problem is not None), None)
    return check
