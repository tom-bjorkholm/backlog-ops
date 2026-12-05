#! /usr/bin/env python3
"""Pytest configuration for backlogops_gui tests."""

# Copyright (c) 2026 Tom Björkholm
# MIT License

import tkinter
import gc
from typing import Iterator
import pytest
from wizard_tk_bridge.old_tk_pytest import register_old_tk, skip_on_old_tk
from edit_cfg_json_tk import old_tk_pytest as editor_old_tk


def tk_description() -> str:
    """Describe the Tk that the tests run on, or say there is no display.

    The exact Tk version and the windowing system are only known once
    Tk has opened a display, so without one only its major and minor
    version are told.
    """
    try:
        root = tkinter.Tk()
    except tkinter.TclError:
        return f'Tk {tkinter.TkVersion} (no display)'
    root.withdraw()
    patch_level = root.getvar('tk_patchLevel')
    system = root.call('tk', 'windowingsystem')
    root.destroy()
    return f'Tk {patch_level}, windowing system {system}'


def pytest_report_header() -> str:
    """Tell which Tcl/Tk the tests run on, to help explain Tk failures."""
    tcl_level = tkinter.Tcl().call('info', 'patchlevel')
    return f'tcl/tk: Tcl {tcl_level}, {tk_description()}'


def pytest_configure(config: pytest.Config) -> None:
    """Register custom pytest markers for backlogops_gui tests.

    Besides focus_sensitive this registers hangs_on_old_tk, for a test
    known to hang on a Tk too old for the operating system (Tk older than
    9.0.5 on macOS 27 and later).
    """
    config.addinivalue_line(
        'markers',
        'focus_sensitive: test requires a focused window and unlocked '
        'display; run manually under controlled conditions')
    register_old_tk(config)


def pytest_runtest_setup(item: pytest.Item) -> None:
    """Skip a hangs_on_old_tk test when Tk is too old for the system.

    The first call also warns about a too old Tk on stderr only, so that
    no wizard bridge, configuration editor or application built by a test
    blocks the run with the warning pop-up. wizard-tk-bridge and
    edit-cfg-json-tk each warn once per process on a flag of their own,
    so the warning of each is given here.
    """
    skip_on_old_tk(item)
    editor_old_tk.skip_on_old_tk(item)


@pytest.fixture(autouse=True, scope='module')
def collect_tk_garbage() -> Iterator[None]:
    """Free what the tests leave in reference cycles, on the main thread.

    A Tk variable held in a reference cycle, such as the status line of
    an application whose widgets call back into it, is freed only by the
    cyclic garbage collector, which runs in whichever thread happens to
    allocate. Freed in another thread, such as a stream pump thread of
    GitPython in a later test, the finalizer of the variable calls Tcl
    from the wrong thread and fails with "main thread is not in main
    loop". Collecting after each test module frees it here, in the
    thread that created it. The GUI tests start no threads of their own,
    so once per module is enough, and it costs far less than once per
    test.
    """
    yield
    gc.collect()
