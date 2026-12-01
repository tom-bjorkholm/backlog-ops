#! /usr/local/bin/python3
"""Shared helpers and scripted-answer constants for the wizard tests.

The wizard tests drive the console bridge with a scripted list of answers.
These helpers build such a bridge and run the workforce and full-config
wizards, and the constants name the common blocks of blank answers that
keep the pre-filled defaults of the company work-hours form, the level and
status list matrices and the rename tables. A console asks a list matrix
one cell at a time, row by row, then offers a menu where a blank answer is
done, :data:`APPEND` appends a row and :data:`APPEND_COLUMN` appends a
column. :class:`TableScript` is a bridge
that returns queued raw tables so the whole-table re-ask paths can be
exercised.
"""

# Copyright (c) 2026, Tom Björkholm
# MIT License

import io
from typing import Optional, Sequence
from wizard_ui_bridge import AnswerCell, AnswerCells, AskLabelCell, \
    AskPathCell, CellPosition, MatrixRequest, PrefillValueType, TableCell, \
    TableColumn, WizardUiBridgeConsole
from wizard_ui_bridge.form_helpers import answer_of
from wizard_ui_bridge.matrix_helpers import cell_at
from backlogops.available_teams import AvailableTeams
from backlogops.backlog_ops_config import BacklogOpsConfig, \
    DEF_STATUS_INPUT_MAP
from backlogops.backlog_ops_wizard import (
    available_teams_wizard, backlog_ops_wizard, _REMAINING_HEAD,
    _WORKFORCE_HEAD, _INPUT_PRESETS_HEAD, _OUTPUT_PRESETS_HEAD, _LEVELS_HEAD,
    _DEF_POINTS_HEAD, _STATUS_MAP_HEAD, _GUI_DISPLAY_HEAD, _JIRA_HEAD)
from backlogops.levels import DEFAULT_LEVELS

DONE = ['']
"""A blank answer to the menu after a list matrix, which accepts it."""

APPEND = 'Append row'
"""The answer to the menu after a list matrix that appends a row."""

APPEND_COLUMN = 'Append column'
"""The answer to the menu after a list matrix that appends a column."""


def keep_matrix(rows: int, columns: int) -> list[str]:
    """Return blank answers keeping every cell of a list matrix, then done."""
    return [''] * (rows * columns) + DONE


GUI_KEEP = ['', '']
"""Blank answers that keep the default GUI level display (both) and
leave out a column that has no value on any row."""

MAPS_KEEP = ['', '']
"""Blank answers that accept a pre-filled backlog and releases map."""

GUI_MAPS_KEEP = MAPS_KEEP + GUI_KEEP
"""Accept both GUI rename tables, then keep the GUI level display."""

JIRA_SKIP = ['0', '0', '0', '0']
"""Zero Jira connections, backlog and release column maps and issue-type
maps, which skips the presets too."""

LEVELS_KEEP = keep_matrix(len(DEFAULT_LEVELS), 3)
"""Blank answers that accept the pre-filled default levels matrix."""

REMAINING_OFF = ['']
"""A blank answer that does not also estimate in remaining time, which
asks nothing more about remaining time."""

POINTS_SKIP = ['']
"""A blank answer that guesses nothing for an unestimated item."""

STATUS_KEEP = keep_matrix(len(DEF_STATUS_INPUT_MAP), 2)
"""Blank answers that accept the pre-filled default global status map."""

IN_STATUS_KEEP = DONE
"""A blank answer that accepts the empty status map of an input preset."""

SCHED = [''] * 7
"""Blank answers that keep the seven default daily work-hours fields."""

COMPANY = SCHED + DONE
"""The schedule kept, then an empty matrix of company-holiday periods."""

NO_PERSONS = DONE
"""An empty persons matrix accepted as it is."""

NO_TEAMS = DONE
"""An empty teams matrix accepted as it is, which asks nothing more."""

CSV_OPTS = [''] * 8
"""Blank answers for the CSV format encoding and seven option cells."""

CONFIG_HEADS = [
    _REMAINING_HEAD, _WORKFORCE_HEAD, _INPUT_PRESETS_HEAD,
    _OUTPUT_PRESETS_HEAD, _LEVELS_HEAD, _DEF_POINTS_HEAD, _STATUS_MAP_HEAD,
    _GUI_DISPLAY_HEAD, _JIRA_HEAD]
"""The full-config wizard stage headings, in collection order."""


def bridge(answers: list[str]) -> WizardUiBridgeConsole:
    """Return a console bridge scripted with the given answers."""
    stdin = io.StringIO('\n'.join(answers) + '\n')
    return WizardUiBridgeConsole(io.StringIO(), stdin, io.StringIO())


def run_workforce(answers: list[str]) -> AvailableTeams:
    """Run the workforce wizard with scripted answers and return it."""
    return available_teams_wizard(bridge(answers))


def run_config(answers: list[str]) -> tuple[BacklogOpsConfig, str]:
    """Run the config wizard, returning the config and the stdout text."""
    stdout = io.StringIO()
    stdin = io.StringIO('\n'.join(answers) + '\n')
    scripted = WizardUiBridgeConsole(stdout, stdin, io.StringIO())
    return backlog_ops_wizard(scripted), stdout.getvalue()


def config_stdout(answers: list[str]) -> str:
    """Run the config wizard and return what was shown on stdout."""
    stdout = io.StringIO()
    stdin = io.StringIO('\n'.join(answers) + '\n')
    backlog_ops_wizard(WizardUiBridgeConsole(stdout, stdin, io.StringIO()))
    return stdout.getvalue()


def run_teams_out(answers: list[str]) -> tuple[AvailableTeams, str]:
    """Run the workforce wizard, returning the workforce and the stdout."""
    stdout = io.StringIO()
    stdin = io.StringIO('\n'.join(answers) + '\n')
    teams = available_teams_wizard(
        WizardUiBridgeConsole(stdout, stdin, io.StringIO()))
    return teams, stdout.getvalue()


def teams_stdout(answers: list[str]) -> str:
    """Run the workforce wizard and return what was shown on stdout."""
    stdout = io.StringIO()
    stdin = io.StringIO('\n'.join(answers) + '\n')
    available_teams_wizard(WizardUiBridgeConsole(stdout, stdin, io.StringIO()))
    return stdout.getvalue()


class TableScript(WizardUiBridgeConsole):
    """A bridge that returns queued raw tables for each ask_table call.

    It hands the wizard an invalid table first and a valid one next,
    which the real console bridge's per-cell checks never produce, so the
    whole-table re-ask path of the read helpers can be exercised. The
    starting cells and the question of each table are kept for
    inspection. Any other question reads from an empty input and fails
    with EOFError.
    """

    def __init__(self, tables: list[list[list[Optional[str]]]]) -> None:
        """Store the tables to return in order, with empty console I/O."""
        super().__init__(io.StringIO(), io.StringIO(), io.StringIO())
        self._tables = tables
        self._index = 0
        self.seen: list[list[list[TableCell]]] = []
        self.questions: list[str] = []

    def ask_table(self, columns: Sequence[TableColumn],
                  cells: list[list[TableCell]], question: str,
                  **kwargs: object) -> list[list[Optional[str]]]:
        """Return the next queued table, ignoring the prompt details."""
        _ = (columns, kwargs)
        self.seen.append(cells)
        self.questions.append(question)
        table = self._tables[self._index]
        self._index += 1
        return table


class MatrixScript(WizardUiBridgeConsole):
    """A bridge that answers each matrix form with queued item rows.

    Each queued matrix is a list of item rows, each a list of typed cell
    values below the header row. It can hand the wizard an invalid matrix,
    which a validating bridge never returns, so the whole-matrix re-ask
    path can be exercised. The requests and re-ask reasons it was given
    are kept for inspection. Any other question reads from an empty input
    and fails with EOFError.
    """

    def __init__(self, matrices: list[list[list[Optional[PrefillValueType]]]]
                 ) -> None:
        """Store the matrices to return in order, with empty console I/O."""
        super().__init__(io.StringIO(), io.StringIO(), io.StringIO())
        self._matrices = matrices
        self.requests: list[MatrixRequest] = []
        self.reasons: list[Optional[str]] = []

    def ask_matrix_form(self, request: MatrixRequest, *,
                        re_ask_reason: Optional[str] = None) -> AnswerCells:
        """Return the next queued matrix as answers below a header row."""
        self.requests.append(request)
        self.reasons.append(re_ask_reason)
        rows = self._matrices.pop(0)
        header: list[Optional[AnswerCell]] = [None] * len(rows[0]) \
            if rows else []
        return [header] + [_answer_row(request, index, row)
                           for index, row in enumerate(rows, start=1)]


def cell_start(request: MatrixRequest, row: int,
               column: int) -> Optional[PrefillValueType]:
    """Return the start value of the input cell at a matrix position."""
    cell = cell_at(request.ask_cells, CellPosition(row, column))
    assert not isinstance(cell, (AskLabelCell, AskPathCell))
    return cell.start_value


def _answer_row(request: MatrixRequest, row: int,
                values: list[Optional[PrefillValueType]]
                ) -> list[Optional[AnswerCell]]:
    """Return the answers of one matrix row holding the given values.

    A label cell, such as the label of a labelled matrix row, has no
    answer, so its value is ignored.
    """
    cells = [cell_at(request.ask_cells, CellPosition(row, column))
             for column in range(len(values))]
    return [None if isinstance(cell, AskLabelCell) else answer_of(cell, value)
            for cell, value in zip(cells, values)]
