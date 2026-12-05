#! /usr/local/bin/python3
"""Tests for the reusable one-screen wizard form toolkit.

The end-to-end tests drive :func:`run_form` through a scripted console
bridge, which asks each enabled field in turn and re-asks the whole form
when a value fails validation. The focused tests check the individual
builders, the strict :class:`FormResult` getters and the name validator.
"""

# Copyright (c) 2026, Tom Björkholm
# MIT License

import io
from datetime import date, timedelta
from pathlib import Path
from typing import Optional
import pytest
from wizard_ui_bridge import AnswerDateField, AnswerField, \
    AnswerFloatField, AnswerIntField, AnswerPathField, AnswerTextField, \
    AskChoiceField, AskDateField, AskDurationField, AskFloatField, \
    AskIntField, AskPathField, AskTextField, AskYesNoField, DurationFormat, \
    DurationStyle, PrefillValueType, WizardPathKind, WizardUiBridgeConsole
from wizard_ui_bridge.form_helpers import answer_of
import backlogops.wizard_forms as wf
from backlogops.wizard_forms import FormField, FormResult, _no_rule, \
    _seed_field, _validate


def _console(answers: list[str]) -> WizardUiBridgeConsole:
    """Return a console bridge scripted with the given answers."""
    text = '\n'.join(answers) + '\n'
    return WizardUiBridgeConsole(io.StringIO(), io.StringIO(text),
                                 io.StringIO())


def _demo_fields() -> list[FormField]:
    """Return a mixed demo form with a gated optional text field."""
    return [wf.yes_no_field('gate', 'Add an extra value?', False),
            wf.text_field('extra', 'Extra value'),
            wf.number_field('amount', 'Amount', default=1.0, minimum=0.0,
                            maximum=10.0),
            wf.date_field('when', 'When'),
            wf.choice_field('kind', 'Kind', ['a', 'b'], default='a')]


def _demo_rule(values: FormResult) -> tuple[Optional[str], set[str]]:
    """Disable the extra value when the gate is off; block amount two."""
    disabled = set() if values.flag('gate') else {'extra'}
    if values.number('amount') == 2.0:
        return 'Amount two is not allowed.', disabled
    return None, disabled


def _run_demo(answers: list[str]) -> FormResult:
    """Run the demo form with scripted console answers."""
    return wf.run_form(_console(answers), 'Demo form', _demo_fields(),
                       _demo_rule)


def _path_form(answers: list[str],
               seed: Optional[FormResult] = None) -> FormResult:
    """Run a one-field required path form with scripted answers."""
    fields = [wf.path_field('p', 'File', kind=WizardPathKind.FILE)]
    return wf.run_form(_console(answers), 'Path form', fields, seed=seed)


def _text_answer(field: FormField, value: Optional[str]) -> AnswerTextField:
    """Wrap a raw string as a text answer for the field's own check."""
    ask = field.ask
    assert isinstance(ask, AskTextField)
    return AnswerTextField(ask, value)


def _path_answer(field: FormField, value: Optional[Path]) -> AnswerPathField:
    """Wrap a raw Path as a path answer for the field's own check."""
    ask = field.ask
    assert isinstance(ask, AskPathField)
    return AnswerPathField(ask, value)


def _float_answer(field: FormField, value: float) -> AnswerFloatField:
    """Wrap a raw float as a float answer for the field's own check."""
    ask = field.ask
    assert isinstance(ask, AskFloatField)
    return AnswerFloatField(ask, value)


def _date_answer(field: FormField, value: Optional[date]) -> AnswerDateField:
    """Wrap a raw date as a date answer for the field's own check."""
    ask = field.ask
    assert isinstance(ask, AskDateField)
    return AnswerDateField(ask, value)


@pytest.mark.parametrize('value, texts', [
    (None, []),
    ('', []),
    ('x', ['x']),
    (['x', None, '', 'y'], ['x', 'y'])])
def test_texts(value: Optional[str | list[Optional[str]]],
               texts: list[str]) -> None:
    """Test the non-blank texts of a plain or a repeated text column."""
    assert FormResult({'k': value}).texts('k') == texts


def test_demo_valid() -> None:
    """Test a fully valid form parses each field to its typed value."""
    result = _run_demo(['yes', 'hello', '5', '2026-01-02', 'b'])
    assert result.flag('gate') is True
    assert result.text('extra') == 'hello'
    assert result.number('amount') == 5.0
    assert result.day('when') == date(2026, 1, 2)
    assert result.text('kind') == 'b'


def test_demo_disabled_skip() -> None:
    """Test a disabled field is not asked and keeps its blank value."""
    result = _run_demo(['no', '5', '2026-01-02', 'a'])
    assert result.flag('gate') is False
    assert result.opt_text('extra') is None
    assert result.number('amount') == 5.0


def test_demo_number_reask() -> None:
    """Test an out-of-range amount is re-asked by the float field itself."""
    result = _run_demo(['no', '20', '5', '2026-01-02', 'a'])
    assert result.number('amount') == 5.0


def test_demo_date_reask() -> None:
    """Test a malformed date is re-asked by the date field itself."""
    result = _run_demo(['no', '5', 'not-a-date', '2026-01-02', 'a'])
    assert result.day('when') == date(2026, 1, 2)


def test_demo_rule_blocks() -> None:
    """Test a cross-field rule blocks and re-asks with its message."""
    result = _run_demo(['no', '2', '2026-01-02', 'a',
                        'no', '5', '2026-01-02', 'a'])
    assert result.number('amount') == 5.0


def test_demo_default_amount() -> None:
    """Test a blank amount takes the pre-filled default."""
    result = _run_demo(['no', '', '2026-01-02', 'a'])
    assert result.number('amount') == 1.0


def test_field_error_labelled() -> None:
    """Test a per-field error is prefixed with the field's label."""
    field = wf.text_field('extra', 'Extra value')
    result = _validate([field], _no_rule, [_text_answer(field, '')], 0)
    assert result.message == 'Extra value: Please enter a value.'


def test_form_result_getters() -> None:
    """Test every strict getter returns its stored typed value."""
    result = FormResult({'t': 'hi', 'n': 2.5, 'i': 3, 'b': True,
                         'd': date(2026, 1, 2), 'o': None,
                         'dt': timedelta(hours=2)})
    assert result.text('t') == 'hi'
    assert result.number('n') == 2.5
    assert result.whole('i') == 3
    assert result.flag('b') is True
    assert result.day('d') == date(2026, 1, 2)
    assert result.duration('dt') == timedelta(hours=2)
    assert result.opt_text('o') is None
    assert result.opt_day('o') is None


@pytest.mark.parametrize('name, used, ok', [
    ('good1', set(), True), ('with space', set(), False),
    ('', set(), False), (None, set(), False), ('dup', {'dup'}, False)])
def test_name_error(name: Optional[str], used: set[str], ok: bool) -> None:
    """Test only a letters-and-digits name that is unused is accepted."""
    assert (wf.name_error(name, used) is None) is ok


def test_secret_field_masked() -> None:
    """Test a secret field is masked and refuses a default value."""
    ask = wf.secret_field('p', 'Pass phrase').ask
    assert isinstance(ask, AskTextField)
    assert ask.sensitive is True
    assert ask.default is None


def test_choice_field_built() -> None:
    """Test a choice field carries its choices and default."""
    ask = wf.choice_field('k', 'Kind', ['a', 'b'], default='b').ask
    assert isinstance(ask, AskChoiceField)
    assert list(ask.choices) == ['a', 'b']
    assert ask.default == 'b'


def test_int_field_bounds() -> None:
    """Test an integer field carries its default and inclusive bounds."""
    ask = wf.int_field('i', 'Count', default=10, minimum=1).ask
    assert isinstance(ask, AskIntField)
    assert (ask.default, ask.min_value, ask.max_value) == (10, 1, None)


@pytest.mark.parametrize('name, taken, ok', [
    ('Ada', set(), True), ('', set(), False), (None, set(), False),
    ('ada', {'ada'}, False), ('Bo', {'ada'}, True)])
def test_unique_name_field(name: Optional[str], taken: set[str],
                           ok: bool) -> None:
    """Test a unique-name field rejects an empty or already-used name."""
    field = wf.unique_name_field('n', 'Name', taken)
    assert (field.error(_text_answer(field, name)) is None) is ok


@pytest.mark.parametrize('minimum, maximum, seed, expected', [
    (0, 2, 5, 2), (0, 2, 1, 1), (3, 9, 1, 3), (3, 9, 5, 5)])
def test_int_seed_clamped(minimum: int, maximum: int, seed: int,
                          expected: int) -> None:
    """Test a seeded integer start value is clamped into the bounds.

    A blank answer keeps the seeded start value, so the kept value shows
    the clamped seed even when the seed is out of range.
    """
    field = wf.int_field('i', 'Count', default=minimum, minimum=minimum,
                         maximum=maximum)
    result = wf.run_form(_console(['']), 'Form', [field],
                         seed=FormResult({'i': seed}))
    assert result.whole('i') == expected


def test_number_field_built() -> None:
    """Test a decimal field carries its default and inclusive bounds."""
    ask = wf.number_field('x', 'Q', default=2.5, minimum=0.0, maximum=10.0).ask
    assert isinstance(ask, AskFloatField)
    assert (ask.default, ask.min_value, ask.max_value) == (2.5, 0.0, 10.0)


def test_date_field_built() -> None:
    """Test a date field is a nullable date question with no text hint."""
    ask = wf.date_field('d', 'When').ask
    assert isinstance(ask, AskDateField)
    assert ask.short_question == 'When'
    assert ask.nullable is True


@pytest.mark.parametrize('value, ok', [('hi', True), ('', False),
                                       (None, False)])
def test_text_field_required(value: Optional[str], ok: bool) -> None:
    """Test a required text field rejects an empty answer."""
    field = wf.text_field('t', 'Text')
    assert (field.error(_text_answer(field, value)) is None) is ok


def test_validate_no_value() -> None:
    """Test the validator tolerates a not-yet-valid float or integer answer.

    A graphical or textual bridge runs the validator on every change, so a
    float or integer field may still hold no valid value (empty or out of
    range). Building the whole-form result for the rule must not crash.
    """
    number = wf.number_field('x', 'Q', default=0.0, minimum=0.0, maximum=24.0)
    whole = wf.int_field('n', 'N', default=0, minimum=0)
    num_ask, int_ask = number.ask, whole.ask
    assert isinstance(num_ask, AskFloatField)
    assert isinstance(int_ask, AskIntField)
    answers: list[AnswerField] = [AnswerFloatField(num_ask, None),
                                  AnswerIntField(int_ask, None)]
    assert _validate([number, whole], _no_rule, answers, 0).is_valid


def _echo_prefill(values: FormResult,
                  changed: str) -> list[tuple[str, PrefillValueType]]:
    """Offer field b the value of field a whenever a changes."""
    text = values.opt_text('a')
    return [('b', f'seen-{text}')] if changed == 'a' and text else []


def test_validate_prefill() -> None:
    """Test the validator maps a prefill's field key to its row index."""
    a, b = wf.text_field('a', 'A'), wf.opt_text_field('b', 'B')
    answers: list[AnswerField] = [_text_answer(a, 'x'), _text_answer(b, None)]
    result = _validate([a, b], _no_rule, answers, 0, _echo_prefill)
    assert result.prefill_values == ((1, 'seen-x'),)


def test_run_form_prefill() -> None:
    """Test a prefill offers a later field's console default.

    When field a changes the prefill offers a value for field b, which the
    console shows as b's default, so a blank answer keeps the offered value.
    """
    a, b = wf.text_field('a', 'A'), wf.opt_text_field('b', 'B')
    result = wf.run_form(_console(['hello', '']), 'Form', [a, b],
                         prefill=_echo_prefill)
    assert result.text('a') == 'hello'
    assert result.opt_text('b') == 'seen-hello'


def test_number_field_value() -> None:
    """Test a decimal field returns the float its answer holds.

    The float field checks its own range, so the field's own error is
    never set and the range is enforced by the bridge instead.
    """
    field = wf.number_field('x', 'Q', default=0.0, minimum=0.0, maximum=10.0)
    assert field.error(_float_answer(field, 5.0)) is None
    assert field.value(_float_answer(field, 5.0)) == 5.0


@pytest.mark.parametrize('value, ok', [(date(2026, 1, 2), True),
                                       (None, False)])
def test_date_field_error(value: Optional[date], ok: bool) -> None:
    """Test a required date field rejects a missing date."""
    field = wf.date_field('d', 'When')
    assert (field.error(_date_answer(field, value)) is None) is ok


@pytest.mark.parametrize('value', [date(2026, 1, 2), None])
def test_opt_date_field(value: Optional[date]) -> None:
    """Test an optional date field accepts any value and returns it."""
    field = wf.opt_date_field('d', 'When')
    assert field.error(_date_answer(field, value)) is None
    assert field.value(_date_answer(field, value)) == value


def test_path_field_built() -> None:
    """Test a path field carries its kind and is nullable when asked."""
    ask = wf.path_field('p', 'File', kind=WizardPathKind.FILE).ask
    assert isinstance(ask, AskPathField)
    assert ask.path_options.kind is WizardPathKind.FILE
    assert ask.path_options.nullable is True


@pytest.mark.parametrize('value, ok', [(Path('/tmp/x'), True), (None, False)])
def test_path_field_required(value: Optional[Path], ok: bool) -> None:
    """Test a required path field rejects a missing path."""
    field = wf.path_field('p', 'File', kind=WizardPathKind.FILE)
    assert (field.error(_path_answer(field, value)) is None) is ok


def test_path_field_value() -> None:
    """Test a path field returns the Path its answer holds."""
    field = wf.path_field('p', 'File', kind=WizardPathKind.FILE)
    assert field.value(_path_answer(field, Path('/tmp/x'))) == Path('/tmp/x')


def test_form_result_path() -> None:
    """Test the strict path getter returns its stored Path."""
    assert FormResult({'p': Path('/tmp/x')}).path('p') == Path('/tmp/x')


def test_path_form_reask() -> None:
    """Test a blank path re-asks the whole form until a path is given."""
    assert _path_form(['', '/tmp/tok.txt']).path('p') == Path('/tmp/tok.txt')


def test_path_form_seed() -> None:
    """Test a seeded path pre-fills so a blank answer keeps it."""
    result = _path_form([''], seed=FormResult({'p': '/tmp/seed.txt'}))
    assert result.path('p') == Path('/tmp/seed.txt')


def test_seed_none_keeps() -> None:
    """Test a field with no seed value is left unchanged."""
    field = wf.text_field('t', 'Text')
    assert _seed_field(field, None) is field


@pytest.mark.parametrize('field, value', [
    (wf.yes_no_field('g', 'Gate?', False), True),
    (wf.int_field('i', 'Count', default=1, maximum=9), 5),
    (wf.number_field('n', 'Rate', default=1.0), 2.5),
    (wf.date_field('d', 'Day'), date(2026, 7, 24)),
    (wf.duration_field('t', 'Time', DurationStyle()), timedelta(hours=3)),
    (wf.choice_field('c', 'Pick', ['a', 'b'], default='a'), 'b'),
    (wf.opt_text_field('t', 'Text'), 'seed')])
def test_seed_start_value(field: FormField, value: object) -> None:
    """Test a seed becomes the start value and keeps the field default."""
    ask = _seed_field(field, value).ask
    assert isinstance(ask, (AskYesNoField, AskIntField, AskFloatField,
                            AskDateField, AskDurationField, AskChoiceField,
                            AskTextField))
    assert isinstance(field.ask, type(ask))
    assert (ask.start_value, ask.default) == (value, field.ask.default)


@pytest.mark.parametrize('value, start', [(30, 30.0), (True, None)])
def test_float_seed_whole(value: object, start: Optional[float]) -> None:
    """Test a float field starts on a whole number, not on a yes/no value.

    A configuration file may hold a velocity written as 30, which is read
    as an integer, and the field must still start on it.
    """
    ask = _seed_field(wf.number_field('n', 'Rate', default=0.0), value).ask
    assert isinstance(ask, AskFloatField)
    assert ask.start_value == start
    assert isinstance(ask.start_value, (float, type(None)))


def test_seed_path_start() -> None:
    """Test a path seed becomes the start value and keeps no default."""
    field = wf.path_field('p', 'File', kind=WizardPathKind.FILE)
    ask = _seed_field(field, '/tmp/seed.txt').ask
    assert isinstance(ask, AskPathField)
    options = ask.path_options
    assert (options.start_value, options.default) == \
        (Path('/tmp/seed.txt'), None)


def test_seed_text_empties() -> None:
    """Test an emptied seeded optional text gives None, not the seed."""
    fields = [wf.opt_text_field('t', 'Text')]
    result = wf.run_form(_console([':e']), 'Form', fields,
                         seed=FormResult({'t': 'seed'}))
    assert result.raw('t') is None


def test_int_seed_no_min() -> None:
    """Test a seeded integer over the max is clamped with no minimum set."""
    field = wf.int_field('i', 'Count', default=0, maximum=2)
    result = wf.run_form(_console(['']), 'Form', [field],
                         seed=FormResult({'i': 5}))
    assert result.whole('i') == 2


@pytest.mark.parametrize('field, value, ok', [
    (wf.int_field('i', 'Level'), 3, True),
    (wf.int_field('i', 'Level'), None, False),
    (wf.number_field('n', 'Points'), 2.0, True),
    (wf.number_field('n', 'Points'), None, False)])
def test_no_default_required(field: FormField,
                             value: Optional[PrefillValueType],
                             ok: bool) -> None:
    """Test an integer or decimal field without a default must be filled.

    The field is nullable, so an empty answer reaches the field's own
    check, which rejects it.
    """
    assert isinstance(field.ask, (AskIntField, AskFloatField))
    assert field.ask.nullable is True
    assert field.ask.default is None
    assert (field.error(answer_of(field.ask, value)) is None) is ok


def test_default_not_nullable() -> None:
    """Test an integer field with a default is not nullable."""
    ask = wf.int_field('i', 'Count', default=1).ask
    assert isinstance(ask, AskIntField)
    assert ask.nullable is False


def test_duration_field_built() -> None:
    """Test a duration field is a nullable duration cell in its style."""
    style = DurationStyle(accepted=frozenset({DurationFormat.CLOCK}),
                          preferred=DurationFormat.CLOCK)
    ask = wf.duration_field('t', 'Time', style, help_text='Help').ask
    assert isinstance(ask, AskDurationField)
    assert (ask.short_question, ask.help_text) == ('Time', 'Help')
    assert (ask.nullable, ask.default) == (True, None)
    assert ask.duration_style is style


@pytest.mark.parametrize('value, ok', [(timedelta(hours=2), True),
                                       (None, False)])
def test_duration_field_value(value: Optional[timedelta], ok: bool) -> None:
    """Test a duration field must be filled and returns its duration."""
    field = wf.duration_field('t', 'Time', DurationStyle())
    answer = answer_of(field.ask, value)
    assert (field.error(answer) is None) is ok
    assert field.value(answer) == value


@pytest.mark.parametrize('value', ['a', None])
def test_opt_choice_field(value: Optional[str]) -> None:
    """Test an optional choice field may be left without a choice."""
    field = wf.opt_choice_field('c', 'Pick', ['a', 'b'])
    assert isinstance(field.ask, AskChoiceField)
    assert field.ask.nullable is True
    answer = answer_of(field.ask, value)
    assert field.error(answer) is None
    assert field.value(answer) == value
