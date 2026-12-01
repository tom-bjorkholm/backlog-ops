#! /usr/local/bin/python3
"""Tests for release conversion and consistency checks."""

# Copyright (c) 2026, Tom Björkholm
# MIT License

from datetime import date, datetime
from io import StringIO
from typing import Optional

import pytest

from backlogops.releases import Release, check_releases
from backlogops.releases import get_release, get_releases
from backlogops.releases import order_releases_by_date
from backlogops.no_text_io import NoTextIO


def _rel(name: str, planned: Optional[date] = None,
         estimated: Optional[date] = None) -> Release:
    """Return one release with optional planned and estimated dates."""
    return Release(name=name, planned_date=planned, estimated_date=estimated)


def _valid_data() -> dict[str, object]:
    """Return dictionary data for one valid release."""
    return {'name': 'R1', 'planned_date': '2026-06-12',
            'estimated_date': '2026-07-01'}


def test_release_from_dict() -> None:
    """Test creating one release from dictionary data."""
    release = get_release(_valid_data())
    assert release == Release(name='R1', planned_date=date(2026, 6, 12),
                              estimated_date=date(2026, 7, 1))


def test_release_only_name() -> None:
    """Test a release with only the mandatory name has no dates."""
    release = get_release({'name': 'R1'})
    assert release == Release(name='R1')


def test_release_date_obj() -> None:
    """Test existing date objects are accepted unchanged."""
    data: dict[str, object] = {'name': 'R1',
                               'planned_date': date(2026, 6, 12),
                               'estimated_date': date(2026, 7, 1)}
    release = get_release(data)
    assert release.planned_date == date(2026, 6, 12)
    assert release.estimated_date == date(2026, 7, 1)


def test_release_date_from_dt() -> None:
    """Test a spreadsheet datetime is narrowed to a comparable date."""
    data: dict[str, object] = {'name': 'R1',
                               'planned_date': datetime(2026, 6, 12, 9, 30)}
    release = get_release(data)
    assert release.planned_date == date(2026, 6, 12)
    assert not isinstance(release.planned_date, datetime)


def test_release_none_dates() -> None:
    """Test an explicit None is accepted for an optional date field."""
    data: dict[str, object] = {'name': 'R1', 'planned_date': None,
                               'estimated_date': None}
    release = get_release(data)
    assert release.planned_date is None
    assert release.estimated_date is None


def test_extra_strict_err() -> None:
    """Test an unknown key is an error when strict is True (default)."""
    data = _valid_data()
    data['description'] = 'A release description'
    stderr_file = StringIO()
    with pytest.raises(KeyError):
        get_release(data, stderr_file=stderr_file)
    assert 'description' in stderr_file.getvalue()


def test_extra_not_strict() -> None:
    """Test an unknown key is ignored when strict is False."""
    data = _valid_data()
    data['description'] = 'A release description'
    release = get_release(data, strict=False)
    assert release == Release(name='R1', planned_date=date(2026, 6, 12),
                              estimated_date=date(2026, 7, 1))


def test_release_missing_name() -> None:
    """Test a missing mandatory name is reported and rejected."""
    stderr_file = StringIO()
    with pytest.raises(KeyError):
        get_release({'planned_date': '2026-06-12'}, stderr_file=stderr_file)
    assert 'name' in stderr_file.getvalue()


@pytest.mark.parametrize('field_name, value', [
    ('name', True),
    ('planned_date', 'not-a-date'),
    ('planned_date', '2026-13-01'),
    ('estimated_date', 42)])
def test_release_bad_type(field_name: str, value: object) -> None:
    """Test invalid field values are reported and rejected."""
    data = _valid_data()
    data[field_name] = value
    stderr_file = StringIO()
    with pytest.raises(TypeError):
        get_release(data, stderr_file=stderr_file)
    assert field_name in stderr_file.getvalue()


def test_get_releases() -> None:
    """Test creating several releases from a list of dictionaries."""
    releases = get_releases([{'name': 'R1'}, _valid_data()])
    assert [release.name for release in releases] == ['R1', 'R1']
    assert releases[1].planned_date == date(2026, 6, 12)


def test_get_releases_strict() -> None:
    """Test get_releases rejects unknown keys when strict is True."""
    with pytest.raises(KeyError):
        get_releases([{'name': 'R1', 'oops': 1}], NoTextIO())


def test_get_releases_lenient() -> None:
    """Test get_releases ignores unknown keys when strict is False."""
    releases = get_releases([{'name': 'R1', 'oops': 1}], NoTextIO(),
                            strict=False)
    assert releases == [Release(name='R1')]


def test_internal_ok() -> None:
    """Test a fully populated valid release passes the internal check."""
    release = Release(name='R1', planned_date=date(2026, 6, 12),
                      estimated_date=date(2026, 7, 1))
    release.check_consistency(NoTextIO())


def test_internal_only_name() -> None:
    """Test a release with only a name passes the internal check."""
    Release(name='R1').check_consistency(NoTextIO())


@pytest.mark.parametrize('name', [
    'First release',
    'R1.0',
    'MVP (Phase 1)',
    'One, Two: Three [A]'])
def test_internal_name_label(name: str) -> None:
    """Test release names may contain spaces and punctuation."""
    Release(name=name).check_consistency(NoTextIO())


@pytest.mark.parametrize('field_name, value', [
    ('name', 7),
    ('planned_date', '2026-06-12'),
    ('estimated_date', 1)])
def test_internal_type_err(field_name: str, value: object) -> None:
    """Test wrong field types are reported by the internal check."""
    release = Release(name='R1')
    setattr(release, field_name, value)
    with pytest.raises(TypeError):
        release.check_consistency(NoTextIO())


@pytest.mark.parametrize('value', [
    '',
    ' R1',
    'R1 ',
    'R\t1',
    'R\n1',
    'R\x1b1'])
def test_internal_name_err(value: str) -> None:
    """Test an invalid release name is reported as a ValueError."""
    release = Release(name=value)
    with pytest.raises(ValueError):
        release.check_consistency(NoTextIO())


def test_check_releases_ok() -> None:
    """Test a list of uniquely named valid releases passes."""
    releases = [Release(name='R1'), Release(name='R2')]
    check_releases(releases, NoTextIO())


def test_check_releases_empty() -> None:
    """Test an empty list of releases passes the check."""
    check_releases([], NoTextIO())


def test_check_releases_dup() -> None:
    """Test duplicate release names are reported as a ValueError."""
    releases = [Release(name='R1'), Release(name='R1')]
    stderr_file = StringIO()
    with pytest.raises(ValueError):
        check_releases(releases, stderr_file=stderr_file)
    assert 'R1' in stderr_file.getvalue()


def test_check_releases_bad() -> None:
    """Test an internally invalid release is reported by the check."""
    releases = [Release(name=' R1')]
    with pytest.raises(ValueError):
        check_releases(releases, NoTextIO())


def test_order_by_planned() -> None:
    """Test releases are ordered by ascending planned date."""
    releases = [_rel('B', date(2026, 3, 1)), _rel('A', date(2026, 1, 1)),
                _rel('C', date(2026, 2, 1))]
    result = order_releases_by_date(releases, stderr_file=NoTextIO())
    assert [release.name for release in result] == ['A', 'C', 'B']


def test_order_by_estimated() -> None:
    """Test the estimated date is used when by_estimated is True."""
    releases = [_rel('B', date(2026, 1, 1), date(2026, 3, 1)),
                _rel('A', date(2026, 3, 1), date(2026, 1, 1))]
    result = order_releases_by_date(releases, by_estimated=True,
                                    stderr_file=NoTextIO())
    assert [release.name for release in result] == ['A', 'B']


def test_order_planned_none() -> None:
    """Test a release with no planned date is placed at the end."""
    releases = [_rel('A', date(2026, 2, 1)), _rel('B'),
                _rel('C', date(2026, 1, 1))]
    result = order_releases_by_date(releases, stderr_file=NoTextIO())
    assert [release.name for release in result] == ['C', 'A', 'B']


def test_order_est_none() -> None:
    """Test a missing estimated date sends the release to the end."""
    releases = [_rel('A', planned=date(2026, 1, 1)),
                _rel('B', date(2026, 2, 1), date(2026, 1, 1))]
    result = order_releases_by_date(releases, by_estimated=True,
                                    stderr_file=NoTextIO())
    assert [release.name for release in result] == ['B', 'A']


@pytest.mark.parametrize('by_estimated', [False, True])
def test_order_none_last(by_estimated: bool) -> None:
    """Test a missing date goes after even the last representable date.

    Releases without a date keep their original order at the end.
    """
    releases = [_rel('A'), _rel('B', date.max, date.max), _rel('C'),
                _rel('D', date.min, date.min)]
    result = order_releases_by_date(releases, by_estimated, NoTextIO())
    assert [release.name for release in result] == ['D', 'B', 'A', 'C']


def test_order_stable_ties() -> None:
    """Test releases sharing a date keep their original order."""
    day = date(2026, 1, 1)
    releases = [_rel('A', day), _rel('B', day), _rel('C', day)]
    result = order_releases_by_date(releases, stderr_file=NoTextIO())
    assert [release.name for release in result] == ['A', 'B', 'C']


def test_order_all_none() -> None:
    """Test releases without any date keep their original order."""
    releases = [_rel('B'), _rel('A'), _rel('C')]
    result = order_releases_by_date(releases, stderr_file=NoTextIO())
    assert [release.name for release in result] == ['B', 'A', 'C']


def test_order_empty() -> None:
    """Test ordering an empty list returns an empty list."""
    assert order_releases_by_date([], stderr_file=NoTextIO()) == []


def test_order_keeps_input() -> None:
    """Test the input list is not modified in place."""
    releases = [_rel('B', date(2026, 2, 1)), _rel('A', date(2026, 1, 1))]
    order_releases_by_date(releases, stderr_file=NoTextIO())
    assert [release.name for release in releases] == ['B', 'A']
