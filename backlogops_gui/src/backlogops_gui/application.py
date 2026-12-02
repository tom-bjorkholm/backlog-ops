#! /usr/local/bin/python3
"""Tkinter application for backlog operations.

The application opens a main window whose menu reads a backlog from a file
or from Jira, loads or replaces the active configuration from a file, runs
the backlog-ops configuration wizard, edits a configuration or a stand-alone
preset file in the folding editor of
:mod:`backlogops_gui.config_edit`, creates a stand-alone input or output
preset file, migrates a stand-alone preset file to the current format,
writes the running configuration to a file, and creates a demonstration
backlog. The configuration wizard and the preset wizard first ask whether
to start empty or be pre-filled from an existing file, so the user can
edit an existing configuration instead of entering everything again. Each
backlog opens in its own window, whose information region records where the
data came from and when, marks the window when the backlog has been
modified, and offers a "Read again" button that re-reads the same source.
On macOS the menu bar sits at the top of the display rather than in
the window, so the main window body shows a short description, the current
configuration status, and a log of the most recent diagnostic messages, to
make clear that the application is running. The backlog-ops configuration
is taken from the file given with ``-c`` or from the configured locations;
when no configuration is found a startup dialog offers to run the wizard,
load a configuration file, or exit. Cancelling the wizard or a dialog
returns to that choice, so the application ends only when the user exits.
The Jira menu actions of a backlog window are delegated to the collaborator
objects grouped in :mod:`backlogops_gui.jira_actions`.
"""

# PYTHON_ARGCOMPLETE_OK
# Copyright (c) 2026, Tom Björkholm
# MIT License

import argparse
import threading
import tkinter as tk
from io import StringIO
from pathlib import Path
from tkinter import messagebox, ttk
from typing import Callable, Optional, TextIO, TypeVar
import argcomplete
from config_as_json import Config, migrate_cfg
from config_as_json.file_extension import fix_file_extension
from wizard_tk_bridge import WizardUiBridgeTk
from backlogops import (
    AvailableTeams, BacklogOpsConfig, BacklogReleases, CONFIG_EXTENSION,
    DefaultStoryPoints,
    GuiDisplayConfig, InputFormatConfig, Levels, OutputFormatConfig,
    RemainingTimeConfig, Status, get_demo_backlog, get_backlog_ops_config,
    backlog_ops_wizard,
    preset_wizard, read_backlog_ops_config, read_io_preset, safe_write_config,
    encrypt_token_file, encrypt_token_to_file)
from backlogops_gui.backlog_io import read_backlog
from backlogops_gui.backlog_window import (
    BacklogWindow, BacklogSource, JiraHandlers, current_time)
from backlogops_gui.blog_version_reporter import BloGuiVersionReporter
from backlogops_gui.choice_dialogs import (
    ConfigChoice, PresetKind, SourceChoice, ask_no_config_choice,
    ask_preset_kind, ask_source_choice)
from backlogops_gui.config_edit import edit_config, edit_preset_file
from backlogops_gui.file_choosers import (
    choose_config_file, choose_existing_config, choose_existing_preset,
    choose_input_file, choose_migrated_preset, choose_preset_to_migrate)
from backlogops_gui.format_dialogs import ask_read_options
from backlogops_gui.token_dialog import ask_encrypt_token, EncryptTokenRequest
from backlogops_gui.jira_actions import JiraActions
from backlogops_gui.log_buffer import LogBuffer
from backlogops_gui._migrate_warn import GuiMigrateWarnHook, \
    GuiPresetMigrateWarnHook
from backlogops_gui.python_version import check_python_version
from backlogops_gui.tcltk_version import check_tcltk_version, \
    check_tk_for_os

APP_TITLE = 'Backlog operations GUI'
WRAP_LENGTH = 520
LOG_REFRESH_MS = 800
HEADING_FONT = ('TkDefaultFont', 14, 'bold')
INSTRUCTIONS = (
    'Use the menus to read a backlog from a file or from Jira, load a '
    'configuration file, run the configuration wizard, edit a configuration '
    'or a preset file, create a stand-alone input or output preset file, '
    'migrate a preset file to the current format, write the current '
    'configuration to a file, or create a demonstration backlog. Each '
    'backlog opens in its own window. On macOS the menu bar is at the top '
    'of the display.')
DESCRIPTION = 'Graphical user interface for backlog operations'
CONFIG_ERRORS = (FileNotFoundError, NotADirectoryError, RuntimeError,
                 ValueError, TypeError, KeyError, OSError)
IO_ERRORS = (ValueError, TypeError, KeyError, OSError)
VERSION_ERRORS = (OSError, RuntimeError, ValueError)
PRESET_CLASSES: dict[PresetKind, type[Config]] = {
    PresetKind.INPUT: InputFormatConfig,
    PresetKind.OUTPUT: OutputFormatConfig}
_WizardConfig = TypeVar('_WizardConfig', bound=Config)
_CONFIG_SOURCE_TITLE = 'Configuration wizard'
_CONFIG_SOURCE_TEXT = (
    'Start the configuration wizard from scratch, or base it on an '
    'existing configuration file so you edit its values instead of '
    'entering everything again?')
_PRESET_SOURCE_TITLE = 'IO preset'
_PRESET_SOURCE_TEXT = (
    'Start the preset wizard from scratch, or base it on an existing '
    'preset file so you edit its values instead of entering everything '
    'again?')


def _read_config_prefill(path: str, captured: TextIO) -> BacklogOpsConfig:
    """Read an existing configuration to pre-fill the wizard."""
    return read_backlog_ops_config(path, captured,
                                   auto_ch_hook=GuiMigrateWarnHook())


def _read_preset_prefill(path: str, captured: TextIO
                         ) -> InputFormatConfig | OutputFormatConfig:
    """Read an existing preset, auto-detecting direction, to pre-fill."""
    return read_io_preset(path, GuiPresetMigrateWarnHook(), captured)


def initial_config(config_arg: Optional[str], sink: Optional[TextIO] = None
                   ) -> tuple[Optional[BacklogOpsConfig], Optional[str]]:
    """Return the startup configuration and an optional error message.

    The configuration is looked up as documented for
    :func:`backlogops.get_backlog_ops_config`. A failure is mapped to a
    None configuration and the error text, so the caller can decide
    whether to show the error and offer the no-configuration choices.
    Diagnostics are captured, so a loader that reports a missing file and
    then calls ``sys.exit`` becomes an error message instead of ending
    the program.

    Args:
        config_arg: The file from ``-c``, or None to search the defaults.
        sink: Stream for diagnostics, or None to discard them.

    Returns:
        The loaded configuration and None, or None and the error text.
    """
    captured = StringIO()
    try:
        config = get_backlog_ops_config(config_arg, captured,
                                        auto_ch_hook=GuiMigrateWarnHook())
    except CONFIG_ERRORS as error:
        return None, _config_failure(captured, str(error))
    except SystemExit:
        message = 'Could not load the configuration.'
        return None, _config_failure(captured, message)
    if sink is not None:
        sink.write(captured.getvalue())
    return config, None


def _config_failure(captured: StringIO, fallback: str) -> str:
    """Return the captured diagnostics, or the fallback when there are none."""
    text = captured.getvalue().strip()
    return text if text else fallback


# pylint: disable-next=too-many-public-methods
class BacklogApp:
    """The backlog operations application and its menu actions."""

    def __init__(self, root: tk.Tk,
                 config: Optional[BacklogOpsConfig] = None) -> None:
        """Store the window, config, log and the action collaborators."""
        self.root = root
        self.config = config
        self.log = LogBuffer()
        self.config_source: Optional[str] = None
        self.log_view: Optional[tk.Text] = None
        self._status: Optional[tk.StringVar] = None
        self.jira = JiraActions(self)

    def adopt_config(self, config: BacklogOpsConfig, source: str) -> None:
        """Make one configuration the active one and say where it came from.

        Every way a configuration becomes the active one goes through here —
        loading a file, the wizard, and the editor — so the status line
        cannot end up saying one thing while another is in use.

        Args:
            config: The configuration to use from now on.
            source: Where it came from, as a file name or a short phrase.
        """
        self.config = config
        self.config_source = source
        self._update_status()

    def in_presets(self) -> Optional[dict[str, InputFormatConfig]]:
        """Return the input presets of the current configuration."""
        return self.config.input_configs if self.config else None

    def out_presets(self) -> Optional[dict[str, OutputFormatConfig]]:
        """Return the output presets of the current configuration."""
        return self.config.output_configs if self.config else None

    def available_teams(self) -> Optional[AvailableTeams]:
        """Return the loaded workforce, or None when absent."""
        return self.config.available_teams if self.config else None

    def levels(self) -> Optional[Levels]:
        """Return the configured backlog item levels, or None when absent."""
        return self.config.get_levels() if self.config else None

    def def_points(self) -> Optional[DefaultStoryPoints]:
        """Return what an unestimated item is worked with, or None."""
        return self.config.default_story_points if self.config else None

    def rt_config(self) -> Optional[RemainingTimeConfig]:
        """Return the remaining time configuration, or None when absent."""
        return self.config.remaining_time if self.config else None

    def status_map(self) -> Optional[dict[str, Status]]:
        """Return the library-wide status input map, or None when absent."""
        return self.config.get_status_input_map() if self.config else None

    def gui_display(self) -> GuiDisplayConfig:
        """Return the GUI display configuration (levels, omission, maps)."""
        if self.config is None:
            return GuiDisplayConfig()
        return self.config.gui_display

    def show_error(self, title: str, message: str) -> None:
        """Show an error message to the user."""
        messagebox.showerror(title, message, parent=self.root)

    def show_info(self, title: str, message: str) -> None:
        """Show an informational message to the user."""
        messagebox.showinfo(title, message, parent=self.root)

    def start(self, config_arg: Optional[str]) -> bool:
        """Load the startup configuration, offering choices if needed.

        A configuration named with ``-c`` that cannot be read is reported
        before the no-configuration dialog is shown. When no configuration
        is loaded the user may run the wizard, load a file, or exit, and
        the application is ready only once a configuration is in place.

        Args:
            config_arg: The file from ``-c``, or None to search defaults.

        Returns:
            Whether the application is ready to enter its main loop.
        """
        config, error = initial_config(config_arg, self.log)
        if config is not None:
            self.adopt_config(config, config_arg if config_arg is not None
                              else 'the default location')
            return True
        if config_arg is not None and error is not None:
            self.show_error('Configuration error', error)
        return self._resolve_missing_config()

    def _resolve_missing_config(self) -> bool:
        """Offer to create, load, or exit until a configuration is ready.

        The no-configuration dialog is shown repeatedly: running the
        wizard or loading a file makes the application ready, while
        cancelling either one returns to the dialog. Only the exit choice,
        or closing the dialog, ends the application.
        """
        while True:
            choice = ask_no_config_choice(self.root)
            if choice is ConfigChoice.WIZARD and self._adopt_startup_wizard():
                return True
            if choice is ConfigChoice.LOAD and self._adopt_loaded_config():
                return True
            if choice is ConfigChoice.EXIT:
                return False

    def _adopt_startup_wizard(self) -> bool:
        """Run the startup wizard, adopting a configuration it produces."""
        config = self.run_wizard()
        if config is None:
            return False
        self.adopt_config(config, 'the wizard')
        return True

    def _adopt_loaded_config(self) -> bool:
        """Load a chosen configuration file, adopting it on success."""
        path = choose_existing_config(self.root)
        if path is None:
            return False
        config, error = initial_config(path, self.log)
        if config is None:
            self.show_error('Configuration error',
                            error or 'Could not load the configuration.')
            return False
        self.adopt_config(config, path)
        return True

    def _run_bridge_wizard(self, wizard: Callable[..., _WizardConfig],
                           error_title: str,
                           default: Optional[_WizardConfig] = None
                           ) -> Optional[_WizardConfig]:
        """Run a wizard over a fresh Tk bridge, returning its config or None.

        The wizard is pre-filled from ``default`` when one is given. An
        abandoned wizard ends in ``EOFError`` and yields None; any other
        wizard failure is reported under ``error_title`` and also yields
        None. The bridge window is always closed afterwards.
        """
        bridge = WizardUiBridgeTk(self.root, log=self.log)
        try:
            return wizard(bridge, default=default)
        except EOFError:
            return None
        except IO_ERRORS as error:
            self.show_error(error_title, str(error))
            return None
        finally:
            bridge.close()

    def run_wizard(self, default: Optional[BacklogOpsConfig] = None
                   ) -> Optional[BacklogOpsConfig]:
        """Run the config wizard and return its configuration, or None."""
        return self._run_bridge_wizard(backlog_ops_wizard, 'Wizard error',
                                       default)

    def _prefill_default(self, title: str, text: str,
                         chooser: Callable[[tk.Misc], Optional[str]],
                         reader: Callable[[str, TextIO], _WizardConfig]
                         ) -> tuple[bool, Optional[_WizardConfig]]:
        """Ask whether to base a wizard on a file and read it if so.

        Returns a ``(proceed, default)`` pair. ``proceed`` is False when
        the user cancels the source dialog or the file chooser, or the
        chosen file cannot be read, and the caller then does nothing.
        ``default`` is the configuration read from the chosen file, or
        None to start the wizard empty.
        """
        choice = ask_source_choice(self.root, title, text)
        if choice is SourceChoice.CANCEL:
            return False, None
        if choice is SourceChoice.SCRATCH:
            return True, None
        path = chooser(self.root)
        if path is None:
            return False, None
        return self._read_prefill(path, reader)

    def _read_prefill(self, path: str,
                      reader: Callable[[str, TextIO], _WizardConfig]
                      ) -> tuple[bool, Optional[_WizardConfig]]:
        """Read a pre-fill file, reporting a failure and yielding no default.

        The reader can raise the IO errors, or ``SystemExit`` from the
        configuration factory when the file is missing or is not a preset.
        """
        captured = StringIO()
        try:
            return True, reader(path, captured)
        except SystemExit:
            return self._prefill_failed(captured, f'Could not read {path}.')
        except IO_ERRORS as error:
            return self._prefill_failed(captured, str(error))

    def _prefill_failed(self, captured: StringIO,
                        fallback: str) -> tuple[bool, None]:
        """Log captured diagnostics and report a pre-fill read failure."""
        self.log.write(captured.getvalue())
        self.show_error('Could not read file',
                        _config_failure(captured, fallback))
        return False, None

    def _load_config_file(self) -> None:
        """Load a chosen configuration file and make it the active config.

        Opens a file chooser; if the user cancels nothing changes. On a
        successful load the in-RAM configuration is replaced, the status
        line is updated, and a confirmation dialog is shown. On failure
        the current configuration is kept and an error is reported.
        """
        path = choose_existing_config(self.root)
        if path is None:
            return
        config, error = initial_config(path, self.log)
        if config is None:
            self.show_error('Configuration error',
                            error or 'Could not load the configuration.')
            return
        self.adopt_config(config, path)
        self.show_info('Configuration loaded',
                       f'Loaded configuration from {path}.')

    def run_config_wizard(self) -> None:
        """Ask the source, run the wizard, and activate a new config.

        The wizard may start from scratch or be pre-filled from an
        existing configuration file the user chooses. Its result becomes
        the active configuration; writing it to a file stays with the
        ``Write configuration…`` action.
        """
        proceed, default = self._prefill_default(_CONFIG_SOURCE_TITLE,
                                                 _CONFIG_SOURCE_TEXT,
                                                 choose_existing_config,
                                                 _read_config_prefill)
        if not proceed:
            return
        config = self.run_wizard(default)
        if config is not None:
            self.adopt_config(config, 'the wizard')
            self.show_info('Wizard', 'The new configuration is now active.')

    def run_config_editor(self) -> None:
        """Edit the configuration in use, or one in a file, in the editor."""
        edit_config(self)

    def run_preset_editor(self) -> None:
        """Edit a stand-alone input or output preset file in the editor."""
        edit_preset_file(self)

    def create_preset_file(self) -> None:
        """Ask the source, run the IO preset wizard, and write the preset.

        The wizard may start from scratch or be pre-filled from an
        existing preset file the user chooses; its direction is detected
        from the file.
        """
        proceed, default = self._prefill_default(_PRESET_SOURCE_TITLE,
                                                 _PRESET_SOURCE_TEXT,
                                                 choose_existing_preset,
                                                 _read_preset_prefill)
        if not proceed:
            return
        config = self._run_bridge_wizard(preset_wizard, 'Preset wizard error',
                                         default)
        if config is not None:
            self._write_to_chosen(config, 'Could not write preset',
                                  'Wrote preset')

    def migrate_preset_file(self) -> None:
        """Migrate a stand-alone IO preset file to the current format.

        The user picks an existing preset file, says whether it is an
        input or output preset, and picks a destination. The destination
        receives the ``.cfg`` extension when missing and must not already
        exist. Cancelling any step does nothing; the outcome is reported.
        """
        in_path = choose_preset_to_migrate(self.root)
        if in_path is None:
            return
        kind = ask_preset_kind(self.root)
        if kind is None:
            return
        out_path = choose_migrated_preset(self.root)
        if out_path is None:
            return
        out_path = fix_file_extension(out_path, CONFIG_EXTENSION)
        self._migrate_preset(in_path, out_path, kind)

    def _migrate_preset(self, in_path: str, out_path: str,
                        kind: PresetKind) -> None:
        """Migrate one preset file and report success or failure.

        ``migrate_cfg`` raises ``SystemExit`` when the input is missing or
        the output already exists, and the configuration classes raise the
        ``IO_ERRORS`` when the file cannot be read or written. Either way
        the captured diagnostics are logged and shown to the user.
        """
        captured = StringIO()
        try:
            migrate_cfg(in_path, out_path, PRESET_CLASSES[kind], captured)
        except SystemExit:
            self._migrate_failed(captured, f'Could not migrate {in_path}.')
            return
        except IO_ERRORS as error:
            self._migrate_failed(captured, str(error))
            return
        self.show_info('Migrated preset', f'Wrote {out_path}')

    def _migrate_failed(self, captured: StringIO, fallback: str) -> None:
        """Log captured diagnostics and report a preset migration failure."""
        self.log.write(captured.getvalue())
        self.show_error('Could not migrate preset',
                        _config_failure(captured, fallback))

    def write_config(self) -> None:
        """Write the running configuration to a chosen file."""
        if self.config is None:
            self.show_error('No configuration',
                            'There is no configuration to write.')
            return
        self._write_to_chosen(self.config, 'Could not write configuration',
                              'Wrote configuration')

    def _write_to_chosen(self, config: Config, fail_title: str,
                         ok_title: str) -> None:
        """Write a configuration to a user-chosen file and report the outcome.

        The chosen filename receives the ``.cfg`` extension when missing. A
        cancelled chooser writes nothing, and overwriting an existing file
        is confirmed first. The write is crash-safe: the configuration is
        put in a ``.in_progress`` sibling and only then moved onto the
        output file, so a crash loses neither the old file nor the new one.
        A write failure is reported under ``fail_title`` and a success
        under ``ok_title``.
        """
        path = choose_config_file(self.root)
        if path is None:
            return
        path = fix_file_extension(path, CONFIG_EXTENSION)
        if not self._confirm_overwrite(path):
            return
        try:
            safe_write_config(config, path, self.log)
        except IO_ERRORS as error:
            self.show_error(fail_title, str(error))
            return
        self.show_info(ok_title, f'Wrote {path}')

    def _confirm_overwrite(self, path: str) -> bool:
        """Confirm overwriting an existing file; a new file needs no asking."""
        if not Path(path).exists():
            return True
        return self._ok_to_overwrite(Path(path))

    def _ok_to_overwrite(self, path: Path) -> bool:
        """Ask whether to overwrite a file, as the token writer requires."""
        return messagebox.askyesno('Overwrite file?',
                                   f'{path} already exists. Overwrite it?',
                                   parent=self.root)

    def encrypt_token(self) -> None:
        """Encrypt a Jira API token to a file chosen in a dialog.

        The dialog gathers a typed token or a clear text token file, the
        encrypted file to write, and the pass phrase entered twice. An
        existing output file is only overwritten after confirmation, and
        any failure is reported.
        """
        request = ask_encrypt_token(self.root)
        if request is None:
            return
        if self._run_encrypt(request):
            self.show_info('Token encrypted', f'Wrote {request.out_file}')

    def _run_encrypt(self, request: EncryptTokenRequest) -> bool:
        """Encrypt the requested token, reporting any failure."""
        try:
            self._do_encrypt(request)
        except IO_ERRORS as error:
            self.show_error('Could not encrypt token', str(error))
            return False
        return True

    def _do_encrypt(self, request: EncryptTokenRequest) -> None:
        """Dispatch to the token or the file encryption library function."""
        if request.token is not None:
            encrypt_token_to_file(request.token, passphrase=request.passphrase,
                                  filename=request.out_file,
                                  ok_to_overwrite=self._ok_to_overwrite)
            return
        assert request.clear_file is not None
        encrypt_token_file(clear_file=request.clear_file,
                           encrypted_file=request.out_file,
                           passphrase=request.passphrase,
                           ok_to_overwrite=self._ok_to_overwrite)

    def read_backlog_file(self) -> None:
        """Read a backlog from a chosen file into a new window."""
        path = choose_input_file(self.root)
        if path is None:
            return
        presets = self.in_presets()
        options = ask_read_options(self.root,
                                   sorted(presets) if presets else None)
        if options is None:
            return
        value = options.config_value
        try:
            data = read_backlog(path, value, presets, self.log,
                                levels=self.levels(),
                                status_map=self.status_map())
        except IO_ERRORS as error:
            self.show_error('Could not read file', str(error))
            return
        source = self._file_source(path, value, presets)
        self.open_backlog(data, path, source=source,
                          reload=self._file_reload(path, value))

    @staticmethod
    def _file_source(path: str, value: Optional[str],
                     presets: Optional[dict[str, InputFormatConfig]]
                     ) -> BacklogSource:
        """Describe a file backlog source, naming a preset when used."""
        preset = value if value and presets and value in presets else None
        return BacklogSource(kind='file', read_time=current_time(),
                             file_name=path, preset_name=preset)

    def _file_reload(self, path: str, value: Optional[str]) -> Callable[
            [Callable[[BacklogReleases, Optional[str]], None]], None]:
        """Return a reload re-reading the same file with the current config."""
        def reload(apply: Callable[[BacklogReleases, Optional[str]], None]
                   ) -> None:
            """Re-read the file, reporting a failure and applying success."""
            try:
                data = read_backlog(path, value, self.in_presets(), self.log,
                                    levels=self.levels(),
                                    status_map=self.status_map())
            except IO_ERRORS as error:
                self.show_error('Could not read file', str(error))
                return
            apply(data, None)
        return reload

    def new_demo_backlog(self) -> None:
        """Open a demonstration backlog in a new window."""
        source = BacklogSource(kind='demo', read_time=current_time())
        self.open_backlog(get_demo_backlog(), 'Demo backlog', source=source)

    def open_backlog(self, data: BacklogReleases, title: str,
                     warning: Optional[str] = None, *,
                     source: Optional[BacklogSource] = None,
                     reload: Optional[Callable[
                         [Callable[[BacklogReleases, Optional[str]], None]],
                         None]] = None) -> None:
        """Open one backlog and its releases in a new window."""
        handlers = JiraHandlers(
            add_backlog=self.jira.writer.backlog_action(),
            add_releases=self.jira.writer.releases_action(),
            update_releases=self.jira.updater.releases_action(),
            update_backlog=self.jira.updater.backlog_action(),
            rank=self.jira.ranker.rank_action(),
            order_releases=self.jira.orderer.order_action(),
            rename_releases=self.jira.renamer.rename_action())
        BacklogWindow(self.root, data, title, self.out_presets,
                      self.available_teams, self.log, self.levels,
                      self.gui_display, warning, handlers,
                      def_points=self.def_points, rt_config=self.rt_config,
                      source=source, reload=reload)

    def report_versions(self) -> None:
        """Report version information into the log on a worker thread.

        The report queries PyPI for newer releases, which can take several
        seconds, so it runs on a daemon thread that only writes to the log
        buffer. The periodic refresh then shows the result in the window.
        """
        self.log.write('Collecting version information…\n')
        thread = threading.Thread(target=self._write_version_report,
                                  daemon=True)
        thread.start()

    def _write_version_report(self) -> None:
        """Write the version report to the log buffer.

        This runs on a worker thread and must not touch any widgets. A
        failure, such as missing network access, is written to the log
        rather than raised on the worker thread where it would be lost.
        """
        try:
            BloGuiVersionReporter().print(out_file=self.log)
        except VERSION_ERRORS as error:
            self.log.write(f'Could not report versions: {error}\n')

    def build_menu(self) -> None:
        """Build the menu bar of the main window."""
        menubar = tk.Menu(self.root, tearoff=False)
        self._add_file_menu(menubar)
        self._add_config_menu(menubar)
        self._add_help_menu(menubar)
        self.root.config(menu=menubar)

    def _add_file_menu(self, menubar: tk.Menu) -> None:
        """Add the file menu with the backlog and exit actions."""
        menu = tk.Menu(menubar, tearoff=False)
        read_command = self.read_backlog_file
        menu.add_command(label='Read backlog from file…', command=read_command)
        menu.add_command(label='Read backlog from Jira…',
                         command=self.jira.reader.read_backlog)
        menu.add_command(label='New demo backlog',
                         command=self.new_demo_backlog)
        menu.add_separator()
        menu.add_command(label='Exit', command=self.root.destroy)
        menubar.add_cascade(label='File', menu=menu)

    def _add_config_menu(self, menubar: tk.Menu) -> None:
        """Add the configuration menu with the wizard and write actions."""
        menu = tk.Menu(menubar, tearoff=False)
        menu.add_command(label='Load configuration file…',
                         command=self._load_config_file)
        menu.add_separator()
        menu.add_command(label='Run configuration wizard…',
                         command=self.run_config_wizard)
        menu.add_command(label='Edit configuration…',
                         command=self.run_config_editor)
        menu.add_command(label='Create IO preset file…',
                         command=self.create_preset_file)
        menu.add_command(label='Edit IO preset file…',
                         command=self.run_preset_editor)
        menu.add_command(label='Migrate IO preset file…',
                         command=self.migrate_preset_file)
        menu.add_command(label='Write configuration…',
                         command=self.write_config)
        menu.add_separator()
        menu.add_command(label='Encrypt Jira API token file…',
                         command=self.encrypt_token)
        menubar.add_cascade(label='Configuration', menu=menu)

    def _add_help_menu(self, menubar: tk.Menu) -> None:
        """Add the help menu with the version report action."""
        menu = tk.Menu(menubar, tearoff=False)
        menu.add_command(label='Report version information',
                         command=self.report_versions)
        menubar.add_cascade(label='Help', menu=menu)

    def build_body(self) -> None:
        """Build the main window body and start the log refresh."""
        tk.Label(self.root, text=APP_TITLE,
                 font=HEADING_FONT).pack(anchor='w', padx=12, pady=(12, 4))
        tk.Label(self.root, text=INSTRUCTIONS, wraplength=WRAP_LENGTH,
                 justify='left').pack(anchor='w', padx=12)
        self._add_warning(check_tcltk_version(self.root))
        self._add_warning(check_tk_for_os(self.root))
        self._add_warning(check_python_version())
        self._status = tk.StringVar(self.root, self._status_text())
        tk.Label(self.root, textvariable=self._status).pack(anchor='w',
                                                            padx=12, pady=4)
        self._build_log_view()
        self._schedule_refresh()

    def _add_warning(self, warning: Optional[str]) -> None:
        """Show a red warning label in the main window, when present."""
        if warning is None:
            return
        tk.Label(self.root, text=warning, fg='red', justify='left',
                 wraplength=WRAP_LENGTH).pack(anchor='w', padx=12, pady=4)

    def _build_log_view(self) -> None:
        """Build the read-only log view in the main window."""
        frame = tk.LabelFrame(self.root, text='Log (most recent messages)')
        frame.pack(fill='both', expand=True, padx=12, pady=8)
        text = tk.Text(frame, height=12, wrap='word', state='disabled',
                       exportselection=False)
        scroll = ttk.Scrollbar(frame, orient='vertical', command=text.yview)
        text.configure(yscrollcommand=scroll.set)
        text.bind('<<Copy>>', self._copy_log)
        text.bind('<Command-c>', self._copy_log)
        text.bind('<Control-c>', self._copy_log)
        scroll.pack(side='right', fill='y')
        text.pack(side='left', fill='both', expand=True)
        self.log_view = text

    def _status_text(self) -> str:
        """Return the configuration status line for the main window."""
        if self.config is None:
            return 'No configuration loaded.'
        return f'Configuration loaded from {self.config_source}.'

    def _update_status(self) -> None:
        """Refresh the configuration status line, when it is shown."""
        if self._status is not None:
            self._status.set(self._status_text())

    def refresh_log(self) -> None:
        """Copy the latest log lines into the read-only log view."""
        if self.log_view is None:
            return
        selection = self._log_selection()
        self.log_view.configure(state='normal')
        self.log_view.delete('1.0', 'end')
        self.log_view.insert('end', self.log.text())
        if selection is not None:
            self.log_view.tag_add('sel', *selection)
        self.log_view.see('end')
        self.log_view.configure(state='disabled')

    def _log_selection(self) -> Optional[tuple[str, str]]:
        """Return the selected log range, or None when nothing is selected."""
        assert self.log_view is not None
        try:
            return (self.log_view.index('sel.first'),
                    self.log_view.index('sel.last'))
        except tk.TclError:
            return None

    def _copy_log(self, _event: object) -> str:
        """Copy the selected log text to the clipboard."""
        if self.log_view is None:
            return 'break'
        try:
            text = self.log_view.get('sel.first', 'sel.last')
        except tk.TclError:
            return 'break'
        self.root.clipboard_clear()
        self.root.clipboard_append(text)
        return 'break'

    def _schedule_refresh(self) -> None:
        """Refresh the log view and schedule the next refresh."""
        try:
            self.refresh_log()
            self.root.after(LOG_REFRESH_MS, self._schedule_refresh)
        except tk.TclError:
            pass


def _build_parser() -> argparse.ArgumentParser:
    """Build the command line parser for the GUI launcher."""
    parser = argparse.ArgumentParser(description=DESCRIPTION)
    parser.add_argument('-c', '--config', dest='config',
                        help='Backlog-ops configuration file to start with. '
                        'Without -c the file is found from $BACKLOGOPS_CFG, '
                        'else backlogops.cfg in $BACKLOGOPS_DIR, else '
                        '$HOME/.backlogops.cfg.')
    return parser


def main(args: Optional[list[str]] = None) -> None:
    """Start the backlog operations GUI.

    Args:
        args: Optional replacement for ``sys.argv[1:]``, mainly for tests.
    """
    parser = _build_parser()
    argcomplete.autocomplete(parser)
    parsed = parser.parse_args(args)
    root = tk.Tk()
    app = BacklogApp(root)
    if not app.start(parsed.config):
        root.destroy()
        return
    root.title(APP_TITLE)
    app.build_menu()
    app.build_body()
    root.mainloop()
