#! /usr/local/bin/python3
"""Tcl/Tk version checks for the backlog operations GUI."""

# Copyright (c) 2026, Tom Björkholm
# MIT License

import tkinter as tk
from typing import Optional
from wizard_tk_bridge.tk_version import MIN_TK_ON_MACOS_27, \
    warn_if_bad_tk_version


MIN_TCLTK_VERSION = (9, 0, 2)
MIN_TCLTK_VERSION_TEXT = '9.0.2'


def _parse_tcltk_version(version_text: str) -> Optional[tuple[int, int, int]]:
    """Return a comparable Tcl/Tk version tuple, or None if malformed."""
    parts = version_text.split('.')
    if len(parts) != 3:
        return None
    version_parts: list[int] = []
    for part in parts:
        if not part.isdecimal():
            return None
        version_parts.append(int(part))
    return (version_parts[0], version_parts[1], version_parts[2])


def _old_version_warning(version_text: str) -> str:
    """Return the warning text for an older Tcl/Tk version."""
    return (
        'This application was developed for Tcl/Tk version '
        f'{MIN_TCLTK_VERSION_TEXT} or newer, but you are running version '
        f'{version_text}. This may affect the functionality.'
    )


def _bad_version_warning(version_text: str) -> str:
    """Return the warning text for malformed or unreadable version data."""
    return (
        'This application was developed for Tcl/Tk version '
        f'{MIN_TCLTK_VERSION_TEXT} or newer, but the running Tcl/Tk version '
        f'value {version_text!r} is malformed or cannot be read. '
        'This may affect the functionality.'
    )


def warning_for_version(version_text: str) -> Optional[str]:
    """Return a warning for unsupported Tcl/Tk versions, if needed."""
    version_tuple = _parse_tcltk_version(version_text)
    if version_tuple is None:
        return _bad_version_warning(version_text)
    if version_tuple < MIN_TCLTK_VERSION:
        return _old_version_warning(version_text)
    return None


def check_tcltk_version(root: tk.Tk) -> Optional[str]:
    """Return a warning if the running Tcl/Tk version may be unsuitable."""
    try:
        version_value = root.tk.call('info', 'patchlevel')
    except (RuntimeError, tk.TclError) as error:
        return _bad_version_warning(str(error))
    return warning_for_version(str(version_value))


def check_tk_for_os(root: tk.Tk) -> Optional[str]:
    """Return a warning if Tk is too old for the operating system.

    Tk older than 9.0.5 is likely to hang on macOS 27 and later, in menus
    and button presses; see wizard_tk_bridge.tk_version. The check writes
    the warning to stderr and marks it as given, so a wizard opened later
    does not repeat it in a pop-up of its own.
    """
    if not warn_if_bad_tk_version(root, pop_up=False):
        return None
    minimum = '.'.join(str(number) for number in MIN_TK_ON_MACOS_27)
    return (f'This application uses Tk {root.getvar("tk_patchLevel")}, '
            'which is likely to hang on this version of macOS. Tk '
            f'{minimum} or newer is needed. Tk comes with Python, so install '
            'a newer Python, for example from python.org, to get a newer Tk.')
