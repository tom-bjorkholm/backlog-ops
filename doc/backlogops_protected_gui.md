# Table of Contents

* [backlogops\_gui.jira\_rename](#backlogops_gui.jira_rename)
  * [JiraRenamer](#backlogops_gui.jira_rename.JiraRenamer)
    * [rename\_action](#backlogops_gui.jira_rename.JiraRenamer.rename_action)
    * [\_rename](#backlogops_gui.jira_rename.JiraRenamer._rename)
    * [\_rename\_worker](#backlogops_gui.jira_rename.JiraRenamer._rename_worker)
* [backlogops\_gui.jira\_update](#backlogops_gui.jira_update)
  * [JiraUpdater](#backlogops_gui.jira_update.JiraUpdater)
    * [releases\_action](#backlogops_gui.jira_update.JiraUpdater.releases_action)
    * [backlog\_action](#backlogops_gui.jira_update.JiraUpdater.backlog_action)
    * [\_update\_releases](#backlogops_gui.jira_update.JiraUpdater._update_releases)
    * [\_releases\_worker](#backlogops_gui.jira_update.JiraUpdater._releases_worker)
    * [\_preset\_fields](#backlogops_gui.jira_update.JiraUpdater._preset_fields)
    * [\_update\_backlog](#backlogops_gui.jira_update.JiraUpdater._update_backlog)
    * [\_backlog\_worker](#backlogops_gui.jira_update.JiraUpdater._backlog_worker)
* [backlogops\_gui.backlog\_dialogs](#backlogops_gui.backlog_dialogs)
  * [DepOptions](#backlogops_gui.backlog_dialogs.DepOptions)
  * [ReleaseOrderOptions](#backlogops_gui.backlog_dialogs.ReleaseOrderOptions)
  * [StartChoice](#backlogops_gui.backlog_dialogs.StartChoice)
  * [KeysDialog](#backlogops_gui.backlog_dialogs.KeysDialog)
    * [\_\_init\_\_](#backlogops_gui.backlog_dialogs.KeysDialog.__init__)
    * [\_build\_text](#backlogops_gui.backlog_dialogs.KeysDialog._build_text)
    * [\_load](#backlogops_gui.backlog_dialogs.KeysDialog._load)
    * [\_confirm](#backlogops_gui.backlog_dialogs.KeysDialog._confirm)
  * [DepOptionsDialog](#backlogops_gui.backlog_dialogs.DepOptionsDialog)
    * [\_\_init\_\_](#backlogops_gui.backlog_dialogs.DepOptionsDialog.__init__)
    * [\_build](#backlogops_gui.backlog_dialogs.DepOptionsDialog._build)
    * [\_build\_mode](#backlogops_gui.backlog_dialogs.DepOptionsDialog._build_mode)
    * [\_build\_space](#backlogops_gui.backlog_dialogs.DepOptionsDialog._build_space)
    * [\_confirm](#backlogops_gui.backlog_dialogs.DepOptionsDialog._confirm)
  * [StartDateDialog](#backlogops_gui.backlog_dialogs.StartDateDialog)
    * [\_\_init\_\_](#backlogops_gui.backlog_dialogs.StartDateDialog.__init__)
    * [\_build](#backlogops_gui.backlog_dialogs.StartDateDialog._build)
    * [\_confirm](#backlogops_gui.backlog_dialogs.StartDateDialog._confirm)
  * [LevelsDialog](#backlogops_gui.backlog_dialogs.LevelsDialog)
    * [\_\_init\_\_](#backlogops_gui.backlog_dialogs.LevelsDialog.__init__)
    * [\_build](#backlogops_gui.backlog_dialogs.LevelsDialog._build)
    * [\_confirm](#backlogops_gui.backlog_dialogs.LevelsDialog._confirm)
  * [DateOrderDialog](#backlogops_gui.backlog_dialogs.DateOrderDialog)
    * [\_\_init\_\_](#backlogops_gui.backlog_dialogs.DateOrderDialog.__init__)
    * [\_build](#backlogops_gui.backlog_dialogs.DateOrderDialog._build)
    * [\_confirm](#backlogops_gui.backlog_dialogs.DateOrderDialog._confirm)
  * [ReleaseOrderDialog](#backlogops_gui.backlog_dialogs.ReleaseOrderDialog)
    * [\_\_init\_\_](#backlogops_gui.backlog_dialogs.ReleaseOrderDialog.__init__)
    * [\_build](#backlogops_gui.backlog_dialogs.ReleaseOrderDialog._build)
    * [\_confirm](#backlogops_gui.backlog_dialogs.ReleaseOrderDialog._confirm)
  * [BufferDialog](#backlogops_gui.backlog_dialogs.BufferDialog)
    * [\_\_init\_\_](#backlogops_gui.backlog_dialogs.BufferDialog.__init__)
    * [\_build](#backlogops_gui.backlog_dialogs.BufferDialog._build)
    * [\_confirm](#backlogops_gui.backlog_dialogs.BufferDialog._confirm)
  * [ask\_keys](#backlogops_gui.backlog_dialogs.ask_keys)
  * [ask\_dep\_options](#backlogops_gui.backlog_dialogs.ask_dep_options)
  * [ask\_start\_date](#backlogops_gui.backlog_dialogs.ask_start_date)
  * [ask\_levels](#backlogops_gui.backlog_dialogs.ask_levels)
  * [ask\_date\_order](#backlogops_gui.backlog_dialogs.ask_date_order)
  * [ask\_release\_order](#backlogops_gui.backlog_dialogs.ask_release_order)
  * [ask\_buffer\_days](#backlogops_gui.backlog_dialogs.ask_buffer_days)
* [backlogops\_gui.report\_windows](#backlogops_gui.report_windows)
  * [\_add\_scrollbars](#backlogops_gui.report_windows._add_scrollbars)
  * [\_scrolled\_text](#backlogops_gui.report_windows._scrolled_text)
  * [show\_change\_list](#backlogops_gui.report_windows.show_change_list)
  * [show\_text\_report](#backlogops_gui.report_windows.show_text_report)
* [backlogops\_gui.token\_dialog](#backlogops_gui.token_dialog)
  * [EncryptTokenRequest](#backlogops_gui.token_dialog.EncryptTokenRequest)
  * [EncryptTokenDialog](#backlogops_gui.token_dialog.EncryptTokenDialog)
    * [\_\_init\_\_](#backlogops_gui.token_dialog.EncryptTokenDialog.__init__)
    * [\_build](#backlogops_gui.token_dialog.EncryptTokenDialog._build)
    * [\_add\_line](#backlogops_gui.token_dialog.EncryptTokenDialog._add_line)
    * [\_add\_file\_row](#backlogops_gui.token_dialog.EncryptTokenDialog._add_file_row)
    * [\_browse\_clear](#backlogops_gui.token_dialog.EncryptTokenDialog._browse_clear)
    * [\_browse\_out](#backlogops_gui.token_dialog.EncryptTokenDialog._browse_out)
    * [\_confirm](#backlogops_gui.token_dialog.EncryptTokenDialog._confirm)
    * [\_problem](#backlogops_gui.token_dialog.EncryptTokenDialog._problem)
    * [\_make\_request](#backlogops_gui.token_dialog.EncryptTokenDialog._make_request)
  * [ask\_encrypt\_token](#backlogops_gui.token_dialog.ask_encrypt_token)
* [backlogops\_gui.choice\_dialogs](#backlogops_gui.choice_dialogs)
  * [ConfigChoice](#backlogops_gui.choice_dialogs.ConfigChoice)
  * [PresetKind](#backlogops_gui.choice_dialogs.PresetKind)
  * [SourceChoice](#backlogops_gui.choice_dialogs.SourceChoice)
  * [EditTargetChoice](#backlogops_gui.choice_dialogs.EditTargetChoice)
  * [ButtonChoiceDialog](#backlogops_gui.choice_dialogs.ButtonChoiceDialog)
    * [\_\_init\_\_](#backlogops_gui.choice_dialogs.ButtonChoiceDialog.__init__)
    * [\_build](#backlogops_gui.choice_dialogs.ButtonChoiceDialog._build)
    * [\_add\_button](#backlogops_gui.choice_dialogs.ButtonChoiceDialog._add_button)
    * [\_show](#backlogops_gui.choice_dialogs.ButtonChoiceDialog._show)
    * [\_choose](#backlogops_gui.choice_dialogs.ButtonChoiceDialog._choose)
  * [ask\_no\_config\_choice](#backlogops_gui.choice_dialogs.ask_no_config_choice)
  * [ask\_preset\_kind](#backlogops_gui.choice_dialogs.ask_preset_kind)
  * [ask\_source\_choice](#backlogops_gui.choice_dialogs.ask_source_choice)
  * [ask\_edit\_target](#backlogops_gui.choice_dialogs.ask_edit_target)
* [backlogops\_gui.format\_dialogs](#backlogops_gui.format_dialogs)
  * [format\_value](#backlogops_gui.format_dialogs.format_value)
  * [ReadOptions](#backlogops_gui.format_dialogs.ReadOptions)
  * [WriteOptions](#backlogops_gui.format_dialogs.WriteOptions)
  * [FormatDialog](#backlogops_gui.format_dialogs.FormatDialog)
    * [\_\_init\_\_](#backlogops_gui.format_dialogs.FormatDialog.__init__)
    * [\_build](#backlogops_gui.format_dialogs.FormatDialog._build)
    * [\_add\_radio](#backlogops_gui.format_dialogs.FormatDialog._add_radio)
    * [\_add\_preset\_row](#backlogops_gui.format_dialogs.FormatDialog._add_preset_row)
    * [\_add\_file\_row](#backlogops_gui.format_dialogs.FormatDialog._add_file_row)
    * [\_browse](#backlogops_gui.format_dialogs.FormatDialog._browse)
    * [\_confirm](#backlogops_gui.format_dialogs.FormatDialog._confirm)
    * [\_selected\_value](#backlogops_gui.format_dialogs.FormatDialog._selected_value)
  * [ask\_read\_options](#backlogops_gui.format_dialogs.ask_read_options)
  * [ask\_write\_options](#backlogops_gui.format_dialogs.ask_write_options)
* [backlogops\_gui.jira\_dialogs](#backlogops_gui.jira_dialogs)
  * [MISSING\_MODE\_TEXT](#backlogops_gui.jira_dialogs.MISSING_MODE_TEXT)
  * [LINK\_MODE\_TEXT](#backlogops_gui.jira_dialogs.LINK_MODE_TEXT)
  * [RANK\_ANCHOR\_TEXT](#backlogops_gui.jira_dialogs.RANK_ANCHOR_TEXT)
  * [ORDER\_MODE\_TEXT](#backlogops_gui.jira_dialogs.ORDER_MODE_TEXT)
  * [\_anchor\_radios](#backlogops_gui.jira_dialogs._anchor_radios)
  * [JiraPresetOptions](#backlogops_gui.jira_dialogs.JiraPresetOptions)
  * [JiraReadOptions](#backlogops_gui.jira_dialogs.JiraReadOptions)
  * [JiraWriteOptions](#backlogops_gui.jira_dialogs.JiraWriteOptions)
  * [JiraReleaseWriteOptions](#backlogops_gui.jira_dialogs.JiraReleaseWriteOptions)
  * [JiraReleaseUpdateOptions](#backlogops_gui.jira_dialogs.JiraReleaseUpdateOptions)
  * [JiraBacklogUpdateOptions](#backlogops_gui.jira_dialogs.JiraBacklogUpdateOptions)
  * [JiraRankOptions](#backlogops_gui.jira_dialogs.JiraRankOptions)
  * [JiraRenameOptions](#backlogops_gui.jira_dialogs.JiraRenameOptions)
  * [JiraOrderOptions](#backlogops_gui.jira_dialogs.JiraOrderOptions)
  * [JiraReadDialog](#backlogops_gui.jira_dialogs.JiraReadDialog)
    * [\_\_init\_\_](#backlogops_gui.jira_dialogs.JiraReadDialog.__init__)
    * [\_build](#backlogops_gui.jira_dialogs.JiraReadDialog._build)
    * [\_preset\_changed](#backlogops_gui.jira_dialogs.JiraReadDialog._preset_changed)
    * [\_confirm](#backlogops_gui.jira_dialogs.JiraReadDialog._confirm)
  * [ask\_jira\_read\_options](#backlogops_gui.jira_dialogs.ask_jira_read_options)
  * [JiraWriteDialog](#backlogops_gui.jira_dialogs.JiraWriteDialog)
    * [\_\_init\_\_](#backlogops_gui.jira_dialogs.JiraWriteDialog.__init__)
    * [\_build](#backlogops_gui.jira_dialogs.JiraWriteDialog._build)
    * [\_confirm](#backlogops_gui.jira_dialogs.JiraWriteDialog._confirm)
  * [ask\_jira\_write\_options](#backlogops_gui.jira_dialogs.ask_jira_write_options)
  * [JiraReleaseWriteDialog](#backlogops_gui.jira_dialogs.JiraReleaseWriteDialog)
    * [\_\_init\_\_](#backlogops_gui.jira_dialogs.JiraReleaseWriteDialog.__init__)
    * [\_build](#backlogops_gui.jira_dialogs.JiraReleaseWriteDialog._build)
    * [\_confirm](#backlogops_gui.jira_dialogs.JiraReleaseWriteDialog._confirm)
  * [ask\_release\_write](#backlogops_gui.jira_dialogs.ask_release_write)
  * [JiraReleaseUpdateDialog](#backlogops_gui.jira_dialogs.JiraReleaseUpdateDialog)
    * [\_\_init\_\_](#backlogops_gui.jira_dialogs.JiraReleaseUpdateDialog.__init__)
    * [\_build](#backlogops_gui.jira_dialogs.JiraReleaseUpdateDialog._build)
    * [\_build\_preset](#backlogops_gui.jira_dialogs.JiraReleaseUpdateDialog._build_preset)
    * [\_build\_mode](#backlogops_gui.jira_dialogs.JiraReleaseUpdateDialog._build_mode)
    * [\_build\_releases](#backlogops_gui.jira_dialogs.JiraReleaseUpdateDialog._build_releases)
    * [\_confirm](#backlogops_gui.jira_dialogs.JiraReleaseUpdateDialog._confirm)
  * [ask\_release\_update](#backlogops_gui.jira_dialogs.ask_release_update)
  * [JiraBacklogUpdateDialog](#backlogops_gui.jira_dialogs.JiraBacklogUpdateDialog)
    * [\_\_init\_\_](#backlogops_gui.jira_dialogs.JiraBacklogUpdateDialog.__init__)
    * [\_build](#backlogops_gui.jira_dialogs.JiraBacklogUpdateDialog._build)
    * [\_build\_rank](#backlogops_gui.jira_dialogs.JiraBacklogUpdateDialog._build_rank)
    * [\_build\_preset](#backlogops_gui.jira_dialogs.JiraBacklogUpdateDialog._build_preset)
    * [\_build\_mode](#backlogops_gui.jira_dialogs.JiraBacklogUpdateDialog._build_mode)
    * [\_build\_links](#backlogops_gui.jira_dialogs.JiraBacklogUpdateDialog._build_links)
    * [\_build\_fields](#backlogops_gui.jira_dialogs.JiraBacklogUpdateDialog._build_fields)
    * [\_preset\_changed](#backlogops_gui.jira_dialogs.JiraBacklogUpdateDialog._preset_changed)
    * [\_confirm](#backlogops_gui.jira_dialogs.JiraBacklogUpdateDialog._confirm)
  * [ask\_backlog\_update](#backlogops_gui.jira_dialogs.ask_backlog_update)
  * [JiraRankDialog](#backlogops_gui.jira_dialogs.JiraRankDialog)
    * [\_\_init\_\_](#backlogops_gui.jira_dialogs.JiraRankDialog.__init__)
    * [\_build](#backlogops_gui.jira_dialogs.JiraRankDialog._build)
    * [\_build\_preset](#backlogops_gui.jira_dialogs.JiraRankDialog._build_preset)
    * [\_build\_filter](#backlogops_gui.jira_dialogs.JiraRankDialog._build_filter)
    * [\_build\_anchor](#backlogops_gui.jira_dialogs.JiraRankDialog._build_anchor)
    * [\_build\_keys](#backlogops_gui.jira_dialogs.JiraRankDialog._build_keys)
    * [\_preset\_changed](#backlogops_gui.jira_dialogs.JiraRankDialog._preset_changed)
    * [\_load](#backlogops_gui.jira_dialogs.JiraRankDialog._load)
    * [\_confirm](#backlogops_gui.jira_dialogs.JiraRankDialog._confirm)
  * [ask\_jira\_rank](#backlogops_gui.jira_dialogs.ask_jira_rank)
  * [JiraRenameDialog](#backlogops_gui.jira_dialogs.JiraRenameDialog)
    * [\_\_init\_\_](#backlogops_gui.jira_dialogs.JiraRenameDialog.__init__)
    * [\_build](#backlogops_gui.jira_dialogs.JiraRenameDialog._build)
    * [\_add\_rename\_row](#backlogops_gui.jira_dialogs.JiraRenameDialog._add_rename_row)
    * [\_renames](#backlogops_gui.jira_dialogs.JiraRenameDialog._renames)
    * [\_confirm](#backlogops_gui.jira_dialogs.JiraRenameDialog._confirm)
  * [ask\_jira\_rename](#backlogops_gui.jira_dialogs.ask_jira_rename)
  * [JiraOrderDialog](#backlogops_gui.jira_dialogs.JiraOrderDialog)
    * [\_\_init\_\_](#backlogops_gui.jira_dialogs.JiraOrderDialog.__init__)
    * [\_build](#backlogops_gui.jira_dialogs.JiraOrderDialog._build)
    * [\_build\_names](#backlogops_gui.jira_dialogs.JiraOrderDialog._build_names)
    * [\_names](#backlogops_gui.jira_dialogs.JiraOrderDialog._names)
    * [\_confirm](#backlogops_gui.jira_dialogs.JiraOrderDialog._confirm)
  * [ask\_jira\_order](#backlogops_gui.jira_dialogs.ask_jira_order)
  * [PassphraseDialog](#backlogops_gui.jira_dialogs.PassphraseDialog)
    * [\_\_init\_\_](#backlogops_gui.jira_dialogs.PassphraseDialog.__init__)
    * [\_build](#backlogops_gui.jira_dialogs.PassphraseDialog._build)
    * [\_confirm](#backlogops_gui.jira_dialogs.PassphraseDialog._confirm)
  * [ask\_jira\_passphrase](#backlogops_gui.jira_dialogs.ask_jira_passphrase)
* [backlogops\_gui.jira\_base](#backlogops_gui.jira_base)
  * [JiraAction](#backlogops_gui.jira_base.JiraAction)
    * [\_\_init\_\_](#backlogops_gui.jira_base.JiraAction.__init__)
    * [\_config](#backlogops_gui.jira_base.JiraAction._config)
    * [\_available](#backlogops_gui.jira_base.JiraAction._available)
    * [\_presets](#backlogops_gui.jira_base.JiraAction._presets)
    * [\_preset\_filters](#backlogops_gui.jira_base.JiraAction._preset_filters)
    * [\_connections](#backlogops_gui.jira_base.JiraAction._connections)
    * [\_jira\_connection](#backlogops_gui.jira_base.JiraAction._jira_connection)
    * [\_prepare\_jira\_token](#backlogops_gui.jira_base.JiraAction._prepare_jira_token)
    * [\_start](#backlogops_gui.jira_base.JiraAction._start)
    * [\_dispatch](#backlogops_gui.jira_base.JiraAction._dispatch)
    * [\_after](#backlogops_gui.jira_base.JiraAction._after)
    * [\_fail](#backlogops_gui.jira_base.JiraAction._fail)
    * [\_finish](#backlogops_gui.jira_base.JiraAction._finish)
* [backlogops\_gui.\_migrate\_warn](#backlogops_gui._migrate_warn)
  * [GuiMigrateWarnHook](#backlogops_gui._migrate_warn.GuiMigrateWarnHook)
    * [migrate\_instructions](#backlogops_gui._migrate_warn.GuiMigrateWarnHook.migrate_instructions)
  * [GuiPresetMigrateWarnHook](#backlogops_gui._migrate_warn.GuiPresetMigrateWarnHook)
    * [migrate\_instructions](#backlogops_gui._migrate_warn.GuiPresetMigrateWarnHook.migrate_instructions)
* [backlogops\_gui.application](#backlogops_gui.application)
  * [\_read\_config\_prefill](#backlogops_gui.application._read_config_prefill)
  * [\_read\_preset\_prefill](#backlogops_gui.application._read_preset_prefill)
  * [initial\_config](#backlogops_gui.application.initial_config)
  * [\_config\_failure](#backlogops_gui.application._config_failure)
  * [BacklogApp](#backlogops_gui.application.BacklogApp)
    * [\_\_init\_\_](#backlogops_gui.application.BacklogApp.__init__)
    * [adopt\_config](#backlogops_gui.application.BacklogApp.adopt_config)
    * [in\_presets](#backlogops_gui.application.BacklogApp.in_presets)
    * [out\_presets](#backlogops_gui.application.BacklogApp.out_presets)
    * [available\_teams](#backlogops_gui.application.BacklogApp.available_teams)
    * [levels](#backlogops_gui.application.BacklogApp.levels)
    * [def\_points](#backlogops_gui.application.BacklogApp.def_points)
    * [rt\_config](#backlogops_gui.application.BacklogApp.rt_config)
    * [status\_map](#backlogops_gui.application.BacklogApp.status_map)
    * [gui\_display](#backlogops_gui.application.BacklogApp.gui_display)
    * [show\_error](#backlogops_gui.application.BacklogApp.show_error)
    * [show\_info](#backlogops_gui.application.BacklogApp.show_info)
    * [start](#backlogops_gui.application.BacklogApp.start)
    * [\_resolve\_missing\_config](#backlogops_gui.application.BacklogApp._resolve_missing_config)
    * [\_adopt\_startup\_wizard](#backlogops_gui.application.BacklogApp._adopt_startup_wizard)
    * [\_adopt\_loaded\_config](#backlogops_gui.application.BacklogApp._adopt_loaded_config)
    * [\_run\_bridge\_wizard](#backlogops_gui.application.BacklogApp._run_bridge_wizard)
    * [run\_wizard](#backlogops_gui.application.BacklogApp.run_wizard)
    * [\_prefill\_default](#backlogops_gui.application.BacklogApp._prefill_default)
    * [\_read\_prefill](#backlogops_gui.application.BacklogApp._read_prefill)
    * [\_prefill\_failed](#backlogops_gui.application.BacklogApp._prefill_failed)
    * [\_load\_config\_file](#backlogops_gui.application.BacklogApp._load_config_file)
    * [run\_config\_wizard](#backlogops_gui.application.BacklogApp.run_config_wizard)
    * [run\_config\_editor](#backlogops_gui.application.BacklogApp.run_config_editor)
    * [run\_preset\_editor](#backlogops_gui.application.BacklogApp.run_preset_editor)
    * [create\_preset\_file](#backlogops_gui.application.BacklogApp.create_preset_file)
    * [migrate\_preset\_file](#backlogops_gui.application.BacklogApp.migrate_preset_file)
    * [\_migrate\_preset](#backlogops_gui.application.BacklogApp._migrate_preset)
    * [\_migrate\_failed](#backlogops_gui.application.BacklogApp._migrate_failed)
    * [write\_config](#backlogops_gui.application.BacklogApp.write_config)
    * [\_write\_to\_chosen](#backlogops_gui.application.BacklogApp._write_to_chosen)
    * [\_confirm\_overwrite](#backlogops_gui.application.BacklogApp._confirm_overwrite)
    * [\_ok\_to\_overwrite](#backlogops_gui.application.BacklogApp._ok_to_overwrite)
    * [encrypt\_token](#backlogops_gui.application.BacklogApp.encrypt_token)
    * [\_run\_encrypt](#backlogops_gui.application.BacklogApp._run_encrypt)
    * [\_do\_encrypt](#backlogops_gui.application.BacklogApp._do_encrypt)
    * [read\_backlog\_file](#backlogops_gui.application.BacklogApp.read_backlog_file)
    * [\_file\_source](#backlogops_gui.application.BacklogApp._file_source)
    * [\_file\_reload](#backlogops_gui.application.BacklogApp._file_reload)
    * [new\_demo\_backlog](#backlogops_gui.application.BacklogApp.new_demo_backlog)
    * [open\_backlog](#backlogops_gui.application.BacklogApp.open_backlog)
    * [report\_versions](#backlogops_gui.application.BacklogApp.report_versions)
    * [\_write\_version\_report](#backlogops_gui.application.BacklogApp._write_version_report)
    * [build\_menu](#backlogops_gui.application.BacklogApp.build_menu)
    * [\_add\_file\_menu](#backlogops_gui.application.BacklogApp._add_file_menu)
    * [\_add\_config\_menu](#backlogops_gui.application.BacklogApp._add_config_menu)
    * [\_add\_help\_menu](#backlogops_gui.application.BacklogApp._add_help_menu)
    * [build\_body](#backlogops_gui.application.BacklogApp.build_body)
    * [\_add\_warning](#backlogops_gui.application.BacklogApp._add_warning)
    * [\_build\_log\_view](#backlogops_gui.application.BacklogApp._build_log_view)
    * [\_status\_text](#backlogops_gui.application.BacklogApp._status_text)
    * [\_update\_status](#backlogops_gui.application.BacklogApp._update_status)
    * [refresh\_log](#backlogops_gui.application.BacklogApp.refresh_log)
    * [\_log\_selection](#backlogops_gui.application.BacklogApp._log_selection)
    * [\_copy\_log](#backlogops_gui.application.BacklogApp._copy_log)
    * [\_schedule\_refresh](#backlogops_gui.application.BacklogApp._schedule_refresh)
  * [\_build\_parser](#backlogops_gui.application._build_parser)
  * [main](#backlogops_gui.application.main)
* [backlogops\_gui.jira\_rank](#backlogops_gui.jira_rank)
  * [JiraRanker](#backlogops_gui.jira_rank.JiraRanker)
    * [rank\_action](#backlogops_gui.jira_rank.JiraRanker.rank_action)
    * [\_rank](#backlogops_gui.jira_rank.JiraRanker._rank)
    * [\_rank\_worker](#backlogops_gui.jira_rank.JiraRanker._rank_worker)
* [backlogops\_gui.tcltk\_version](#backlogops_gui.tcltk_version)
  * [\_parse\_tcltk\_version](#backlogops_gui.tcltk_version._parse_tcltk_version)
  * [\_old\_version\_warning](#backlogops_gui.tcltk_version._old_version_warning)
  * [\_bad\_version\_warning](#backlogops_gui.tcltk_version._bad_version_warning)
  * [warning\_for\_version](#backlogops_gui.tcltk_version.warning_for_version)
  * [check\_tcltk\_version](#backlogops_gui.tcltk_version.check_tcltk_version)
  * [check\_tk\_for\_os](#backlogops_gui.tcltk_version.check_tk_for_os)
* [backlogops\_gui.jira\_read](#backlogops_gui.jira_read)
  * [JiraReader](#backlogops_gui.jira_read.JiraReader)
    * [read\_backlog](#backlogops_gui.jira_read.JiraReader.read_backlog)
    * [\_read](#backlogops_gui.jira_read.JiraReader._read)
    * [\_worker](#backlogops_gui.jira_read.JiraReader._worker)
    * [\_open\_new](#backlogops_gui.jira_read.JiraReader._open_new)
    * [\_reload](#backlogops_gui.jira_read.JiraReader._reload)
    * [\_consistency\_warning](#backlogops_gui.jira_read.JiraReader._consistency_warning)
* [backlogops\_gui.backlog\_actions](#backlogops_gui.backlog_actions)
  * [save\_backlog](#backlogops_gui.backlog_actions.save_backlog)
  * [\_apply\_change](#backlogops_gui.backlog_actions._apply_change)
  * [order\_by\_keys](#backlogops_gui.backlog_actions.order_by_keys)
  * [order\_by\_deps](#backlogops_gui.backlog_actions.order_by_deps)
  * [\_release\_order\_message](#backlogops_gui.backlog_actions._release_order_message)
  * [order\_by\_release](#backlogops_gui.backlog_actions.order_by_release)
  * [save\_changes](#backlogops_gui.backlog_actions.save_changes)
  * [show\_changes](#backlogops_gui.backlog_actions.show_changes)
  * [\_date\_report](#backlogops_gui.backlog_actions._date_report)
  * [\_content\_report](#backlogops_gui.backlog_actions._content_report)
  * [\_run\_change](#backlogops_gui.backlog_actions._run_change)
  * [\_estimate\_from](#backlogops_gui.backlog_actions._estimate_from)
  * [estimate\_date](#backlogops_gui.backlog_actions.estimate_date)
  * [estimate\_rt\_date](#backlogops_gui.backlog_actions.estimate_rt_date)
  * [set\_plan](#backlogops_gui.backlog_actions.set_plan)
  * [adjust\_content](#backlogops_gui.backlog_actions.adjust_content)
  * [plan\_dates](#backlogops_gui.backlog_actions.plan_dates)
  * [order\_dates](#backlogops_gui.backlog_actions.order_dates)
  * [extract\_keys](#backlogops_gui.backlog_actions.extract_keys)
  * [apply\_add\_result](#backlogops_gui.backlog_actions.apply_add_result)
  * [apply\_update\_result](#backlogops_gui.backlog_actions.apply_update_result)
* [backlogops\_gui.key\_list\_box](#backlogops_gui.key_list_box)
  * [build\_key\_box](#backlogops_gui.key_list_box.build_key_box)
  * [load\_keys\_into](#backlogops_gui.key_list_box.load_keys_into)
* [backlogops\_gui.backlog\_window](#backlogops_gui.backlog_window)
  * [PROBLEM\_MARK](#backlogops_gui.backlog_window.PROBLEM_MARK)
  * [current\_time](#backlogops_gui.backlog_window.current_time)
  * [BacklogSource](#backlogops_gui.backlog_window.BacklogSource)
  * [JiraHandlers](#backlogops_gui.backlog_window.JiraHandlers)
  * [BacklogWindow](#backlogops_gui.backlog_window.BacklogWindow)
    * [\_\_init\_\_](#backlogops_gui.backlog_window.BacklogWindow.__init__)
    * [\_rt\_enabled](#backlogops_gui.backlog_window.BacklogWindow._rt_enabled)
    * [\_report\_error](#backlogops_gui.backlog_window.BacklogWindow._report_error)
    * [\_report\_info](#backlogops_gui.backlog_window.BacklogWindow._report_info)
    * [\_build\_tables](#backlogops_gui.backlog_window.BacklogWindow._build_tables)
    * [\_refresh\_tables](#backlogops_gui.backlog_window.BacklogWindow._refresh_tables)
    * [\_changed\_refresh](#backlogops_gui.backlog_window.BacklogWindow._changed_refresh)
    * [\_render\_warning](#backlogops_gui.backlog_window.BacklogWindow._render_warning)
    * [\_add\_info](#backlogops_gui.backlog_window.BacklogWindow._add_info)
    * [\_time\_text](#backlogops_gui.backlog_window.BacklogWindow._time_text)
    * [\_detail\_text](#backlogops_gui.backlog_window.BacklogWindow._detail_text)
    * [\_file\_detail](#backlogops_gui.backlog_window.BacklogWindow._file_detail)
    * [\_mark\_text](#backlogops_gui.backlog_window.BacklogWindow._mark_text)
    * [\_set\_modified](#backlogops_gui.backlog_window.BacklogWindow._set_modified)
    * [\_read\_again](#backlogops_gui.backlog_window.BacklogWindow._read_again)
    * [\_confirm\_discard](#backlogops_gui.backlog_window.BacklogWindow._confirm_discard)
    * [\_apply\_reloaded](#backlogops_gui.backlog_window.BacklogWindow._apply_reloaded)
    * [\_rebuild\_body](#backlogops_gui.backlog_window.BacklogWindow._rebuild_body)
    * [\_add\_menu](#backlogops_gui.backlog_window.BacklogWindow._add_menu)
    * [\_add\_actions](#backlogops_gui.backlog_window.BacklogWindow._add_actions)
    * [\_add\_jira\_actions](#backlogops_gui.backlog_window.BacklogWindow._add_jira_actions)
    * [\_add\_table](#backlogops_gui.backlog_window.BacklogWindow._add_table)
    * [\_scroll\_tree](#backlogops_gui.backlog_window.BacklogWindow._scroll_tree)
    * [\_make\_tree](#backlogops_gui.backlog_window.BacklogWindow._make_tree)
    * [\_save](#backlogops_gui.backlog_window.BacklogWindow._save)
    * [\_saved\_to\_source](#backlogops_gui.backlog_window.BacklogWindow._saved_to_source)
    * [\_order\_by\_keys](#backlogops_gui.backlog_window.BacklogWindow._order_by_keys)
    * [\_order\_by\_deps](#backlogops_gui.backlog_window.BacklogWindow._order_by_deps)
    * [\_order\_by\_release](#backlogops_gui.backlog_window.BacklogWindow._order_by_release)
    * [\_estimate\_date](#backlogops_gui.backlog_window.BacklogWindow._estimate_date)
    * [\_estimate\_rt\_date](#backlogops_gui.backlog_window.BacklogWindow._estimate_rt_date)
    * [\_set\_plan](#backlogops_gui.backlog_window.BacklogWindow._set_plan)
    * [\_adjust\_content](#backlogops_gui.backlog_window.BacklogWindow._adjust_content)
    * [\_plan\_dates](#backlogops_gui.backlog_window.BacklogWindow._plan_dates)
    * [\_order\_dates](#backlogops_gui.backlog_window.BacklogWindow._order_dates)
    * [\_extract\_keys](#backlogops_gui.backlog_window.BacklogWindow._extract_keys)
    * [\_jira\_add](#backlogops_gui.backlog_window.BacklogWindow._jira_add)
    * [\_on\_jira\_added](#backlogops_gui.backlog_window.BacklogWindow._on_jira_added)
    * [\_show\_add\_report](#backlogops_gui.backlog_window.BacklogWindow._show_add_report)
    * [\_show\_jira\_report](#backlogops_gui.backlog_window.BacklogWindow._show_jira_report)
    * [\_releases\_add](#backlogops_gui.backlog_window.BacklogWindow._releases_add)
    * [\_on\_releases\_added](#backlogops_gui.backlog_window.BacklogWindow._on_releases_added)
    * [\_releases\_update](#backlogops_gui.backlog_window.BacklogWindow._releases_update)
    * [\_on\_releases\_updated](#backlogops_gui.backlog_window.BacklogWindow._on_releases_updated)
    * [\_backlog\_update](#backlogops_gui.backlog_window.BacklogWindow._backlog_update)
    * [\_on\_backlog\_updated](#backlogops_gui.backlog_window.BacklogWindow._on_backlog_updated)
    * [\_show\_update\_report](#backlogops_gui.backlog_window.BacklogWindow._show_update_report)
    * [\_rank\_jira](#backlogops_gui.backlog_window.BacklogWindow._rank_jira)
    * [\_on\_ranked](#backlogops_gui.backlog_window.BacklogWindow._on_ranked)
    * [\_releases\_order](#backlogops_gui.backlog_window.BacklogWindow._releases_order)
    * [\_on\_releases\_ordered](#backlogops_gui.backlog_window.BacklogWindow._on_releases_ordered)
    * [\_releases\_rename](#backlogops_gui.backlog_window.BacklogWindow._releases_rename)
    * [\_on\_releases\_renamed](#backlogops_gui.backlog_window.BacklogWindow._on_releases_renamed)
* [backlogops\_gui.blog\_version\_reporter](#backlogops_gui.blog_version_reporter)
  * [BloGuiVersionReporter](#backlogops_gui.blog_version_reporter.BloGuiVersionReporter)
    * [package\_names](#backlogops_gui.blog_version_reporter.BloGuiVersionReporter.package_names)
    * [get\_main\_package\_name](#backlogops_gui.blog_version_reporter.BloGuiVersionReporter.get_main_package_name)
* [backlogops\_gui.modal\_dialog](#backlogops_gui.modal_dialog)
  * [ModalDialog](#backlogops_gui.modal_dialog.ModalDialog)
    * [\_\_init\_\_](#backlogops_gui.modal_dialog.ModalDialog.__init__)
    * [\_show](#backlogops_gui.modal_dialog.ModalDialog._show)
    * [\_add\_buttons](#backlogops_gui.modal_dialog.ModalDialog._add_buttons)
    * [\_confirm](#backlogops_gui.modal_dialog.ModalDialog._confirm)
    * [\_cancel](#backlogops_gui.modal_dialog.ModalDialog._cancel)
* [backlogops\_gui.jira\_order](#backlogops_gui.jira_order)
  * [JiraOrderer](#backlogops_gui.jira_order.JiraOrderer)
    * [order\_action](#backlogops_gui.jira_order.JiraOrderer.order_action)
    * [\_order](#backlogops_gui.jira_order.JiraOrderer._order)
    * [\_wanted\_names](#backlogops_gui.jira_order.JiraOrderer._wanted_names)
    * [\_order\_worker](#backlogops_gui.jira_order.JiraOrderer._order_worker)
* [backlogops\_gui.python\_version](#backlogops_gui.python_version)
  * [check\_python\_version](#backlogops_gui.python_version.check_python_version)
* [backlogops\_gui.log\_buffer](#backlogops_gui.log_buffer)
  * [LogBuffer](#backlogops_gui.log_buffer.LogBuffer)
    * [\_\_init\_\_](#backlogops_gui.log_buffer.LogBuffer.__init__)
    * [write](#backlogops_gui.log_buffer.LogBuffer.write)
    * [text](#backlogops_gui.log_buffer.LogBuffer.text)
* [backlogops\_gui.jira\_write](#backlogops_gui.jira_write)
  * [JiraWriter](#backlogops_gui.jira_write.JiraWriter)
    * [backlog\_action](#backlogops_gui.jira_write.JiraWriter.backlog_action)
    * [releases\_action](#backlogops_gui.jira_write.JiraWriter.releases_action)
    * [\_ask\_backlog](#backlogops_gui.jira_write.JiraWriter._ask_backlog)
    * [\_ask\_releases](#backlogops_gui.jira_write.JiraWriter._ask_releases)
    * [\_add\_backlog](#backlogops_gui.jira_write.JiraWriter._add_backlog)
    * [\_backlog\_worker](#backlogops_gui.jira_write.JiraWriter._backlog_worker)
    * [\_add\_releases](#backlogops_gui.jira_write.JiraWriter._add_releases)
    * [\_releases\_worker](#backlogops_gui.jira_write.JiraWriter._releases_worker)
* [backlogops\_gui.backlog\_io](#backlogops_gui.backlog_io)
  * [\_sink](#backlogops_gui.backlog_io._sink)
  * [read\_backlog](#backlogops_gui.backlog_io.read_backlog)
  * [write\_backlog](#backlogops_gui.backlog_io.write_backlog)
* [backlogops\_gui.table\_view](#backlogops_gui.table_view)
  * [\_columns](#backlogops_gui.table_view._columns)
  * [\_cell\_text](#backlogops_gui.table_view._cell_text)
  * [\_table](#backlogops_gui.table_view._table)
  * [\_without\_empty](#backlogops_gui.table_view._without_empty)
  * [backlog\_table](#backlogops_gui.table_view.backlog_table)
  * [release\_table](#backlogops_gui.table_view.release_table)
  * [\_tag\_name](#backlogops_gui.table_view._tag_name)
  * [\_tag\_font](#backlogops_gui.table_view._tag_font)
  * [\_ensure\_tag](#backlogops_gui.table_view._ensure_tag)
  * [\_format\_cell](#backlogops_gui.table_view._format_cell)
  * [supports\_cell\_tags](#backlogops_gui.table_view.supports_cell_tags)
  * [\_row\_format](#backlogops_gui.table_view._row_format)
  * [\_color\_cells](#backlogops_gui.table_view._color_cells)
  * [\_insert\_row](#backlogops_gui.table_view._insert_row)
  * [make\_table](#backlogops_gui.table_view.make_table)
* [backlogops\_gui.jira\_actions](#backlogops_gui.jira_actions)
  * [JiraActions](#backlogops_gui.jira_actions.JiraActions)
    * [\_\_init\_\_](#backlogops_gui.jira_actions.JiraActions.__init__)
* [backlogops\_gui.config\_edit](#backlogops_gui.config_edit)
  * [EDIT\_ERRORS](#backlogops_gui.config_edit.EDIT_ERRORS)
  * [EditorWindow](#backlogops_gui.config_edit.EditorWindow)
  * [editor\_window](#backlogops_gui.config_edit.editor_window)
  * [edit\_in\_window](#backlogops_gui.config_edit.edit_in_window)
  * [open\_editor\_window](#backlogops_gui.config_edit.open_editor_window)
  * [edit\_config](#backlogops_gui.config_edit.edit_config)
  * [edit\_preset\_file](#backlogops_gui.config_edit.edit_preset_file)
  * [\_edit\_in\_use](#backlogops_gui.config_edit._edit_in_use)
  * [\_edit\_config\_file](#backlogops_gui.config_edit._edit_config_file)
  * [\_config\_title](#backlogops_gui.config_edit._config_title)
  * [\_loaded\_file](#backlogops_gui.config_edit._loaded_file)
  * [\_report\_failure](#backlogops_gui.config_edit._report_failure)
  * [\_adopt\_saved](#backlogops_gui.config_edit._adopt_saved)
  * [\_report\_saved](#backlogops_gui.config_edit._report_saved)
* [backlogops\_gui.file\_choosers](#backlogops_gui.file_choosers)
  * [choose\_input\_file](#backlogops_gui.file_choosers.choose_input_file)
  * [choose\_output\_file](#backlogops_gui.file_choosers.choose_output_file)
  * [choose\_config\_file](#backlogops_gui.file_choosers.choose_config_file)
  * [choose\_existing\_config](#backlogops_gui.file_choosers.choose_existing_config)
  * [choose\_existing\_preset](#backlogops_gui.file_choosers.choose_existing_preset)
  * [choose\_config\_to\_edit](#backlogops_gui.file_choosers.choose_config_to_edit)
  * [choose\_preset\_to\_edit](#backlogops_gui.file_choosers.choose_preset_to_edit)
  * [choose\_preset\_to\_migrate](#backlogops_gui.file_choosers.choose_preset_to_migrate)
  * [choose\_migrated\_preset](#backlogops_gui.file_choosers.choose_migrated_preset)
  * [choose\_key\_list\_output](#backlogops_gui.file_choosers.choose_key_list_output)
  * [choose\_changes\_output](#backlogops_gui.file_choosers.choose_changes_output)

<a id="backlogops_gui.jira_rename"></a>

# backlogops\_gui.jira\_rename

Rename the shown releases in Jira.

The renamer offers a handler that asks for a preset and a new name per shown
release, then renames the matching Jira versions on a worker thread and hands
the result back to the GUI thread. It is available only when a configuration
with Jira presets is loaded. The shown release names are the old names; a
blank entry keeps a release unchanged.

<a id="backlogops_gui.jira_rename.JiraRenamer"></a>

## JiraRenamer Objects

```python
class JiraRenamer(JiraAction)
```

Renames the shown releases in Jira.

<a id="backlogops_gui.jira_rename.JiraRenamer.rename_action"></a>

#### rename\_action

```python
def rename_action() -> Optional[Callable[
    [BacklogReleases, Callable[[RenamedReleasesInJira], None]], None]]
```

Return the rename-releases handler, or None when unavailable.

<a id="backlogops_gui.jira_rename.JiraRenamer._rename"></a>

#### \_rename

```python
def _rename(data: BacklogReleases, on_done: Callable[[RenamedReleasesInJira],
                                                     None]) -> None
```

Ask for a preset and new names, then rename in Jira.

<a id="backlogops_gui.jira_rename.JiraRenamer._rename_worker"></a>

#### \_rename\_worker

```python
def _rename_worker(options: JiraRenameOptions,
                   on_done: Callable[[RenamedReleasesInJira], None]) -> None
```

Rename the releases on a worker and schedule the GUI update.

<a id="backlogops_gui.jira_update"></a>

# backlogops\_gui.jira\_update

Update the shown releases and backlog in Jira.

The updater offers a handler for updating the shown releases and a handler
for updating the shown backlog, each available only when a configuration
with Jira presets is loaded. A handler asks for a preset and the update
options, then updates on a worker thread and hands the result back to the
GUI thread. The backlog-update dialog offers the columns each preset can
update, taken from the library.

<a id="backlogops_gui.jira_update.JiraUpdater"></a>

## JiraUpdater Objects

```python
class JiraUpdater(JiraAction)
```

Updates the shown releases and backlog in Jira.

<a id="backlogops_gui.jira_update.JiraUpdater.releases_action"></a>

#### releases\_action

```python
def releases_action() -> Optional[Callable[
    [BacklogReleases, Callable[[UpdatedReleasesInJira], None]], None]]
```

Return the update-releases handler, or None when unavailable.

<a id="backlogops_gui.jira_update.JiraUpdater.backlog_action"></a>

#### backlog\_action

```python
def backlog_action() -> Optional[Callable[
    [BacklogReleases, Callable[[UpdatedBacklogInJira], None]], None]]
```

Return the update-backlog handler, or None when unavailable.

<a id="backlogops_gui.jira_update.JiraUpdater._update_releases"></a>

#### \_update\_releases

```python
def _update_releases(data: BacklogReleases,
                     on_done: Callable[[UpdatedReleasesInJira], None]) -> None
```

Ask for a preset, mode and releases, then update them in Jira.

<a id="backlogops_gui.jira_update.JiraUpdater._releases_worker"></a>

#### \_releases\_worker

```python
def _releases_worker(options: JiraReleaseUpdateOptions, data: BacklogReleases,
                     on_done: Callable[[UpdatedReleasesInJira], None]) -> None
```

Update the releases on a worker and schedule the GUI update.

<a id="backlogops_gui.jira_update.JiraUpdater._preset_fields"></a>

#### \_preset\_fields

```python
def _preset_fields() -> dict[str, list[str]]
```

Return each preset name mapped to its updatable backlog fields.

<a id="backlogops_gui.jira_update.JiraUpdater._update_backlog"></a>

#### \_update\_backlog

```python
def _update_backlog(data: BacklogReleases,
                    on_done: Callable[[UpdatedBacklogInJira], None]) -> None
```

Ask for a preset, fields and mode, then update the backlog.

<a id="backlogops_gui.jira_update.JiraUpdater._backlog_worker"></a>

#### \_backlog\_worker

```python
def _backlog_worker(options: JiraBacklogUpdateOptions, data: BacklogReleases,
                    on_done: Callable[[UpdatedBacklogInJira], None]) -> None
```

Update the backlog on a worker and schedule the GUI update.

<a id="backlogops_gui.backlog_dialogs"></a>

# backlogops\_gui.backlog\_dialogs

Modal dialogs collecting options for the backlog operations.

These dialogs gather the options for the actions offered by a backlog
window: the leading keys for a reordering, the order-by-dependencies
options, the start date for a ready-date estimate, the levels to extract
keys at, the buffer in calendar days, and the two release-ordering
choices. Each dialog stores its result and the matching ``ask_`` wrapper
returns it, or None when the dialog is cancelled.

<a id="backlogops_gui.backlog_dialogs.DepOptions"></a>

## DepOptions Objects

```python
@dataclass
class DepOptions()
```

The options selected for ordering a backlog by dependencies.

<a id="backlogops_gui.backlog_dialogs.ReleaseOrderOptions"></a>

## ReleaseOrderOptions Objects

```python
@dataclass
class ReleaseOrderOptions()
```

The options selected for ordering a backlog by release order.

<a id="backlogops_gui.backlog_dialogs.StartChoice"></a>

## StartChoice Objects

```python
@dataclass
class StartChoice()
```

The start date selected for estimating ready dates.

<a id="backlogops_gui.backlog_dialogs.KeysDialog"></a>

## KeysDialog Objects

```python
class KeysDialog(ModalDialog)
```

Modal dialog collecting the leading keys for a reordering.

<a id="backlogops_gui.backlog_dialogs.KeysDialog.__init__"></a>

#### \_\_init\_\_

```python
def __init__(parent: tk.Misc, sink: TextIO) -> None
```

Build, show and wait for the key entry dialog.

<a id="backlogops_gui.backlog_dialogs.KeysDialog._build_text"></a>

#### \_build\_text

```python
def _build_text() -> tk.Text
```

Add the entry label, text box and the load-from-file button.

<a id="backlogops_gui.backlog_dialogs.KeysDialog._load"></a>

#### \_load

```python
def _load() -> None
```

Read a key list file into the text box, reporting failures.

<a id="backlogops_gui.backlog_dialogs.KeysDialog._confirm"></a>

#### \_confirm

```python
def _confirm() -> None
```

Split the text on whitespace and close the dialog.

<a id="backlogops_gui.backlog_dialogs.DepOptionsDialog"></a>

## DepOptionsDialog Objects

```python
class DepOptionsDialog(ModalDialog)
```

Modal dialog collecting the order-by-dependencies options.

<a id="backlogops_gui.backlog_dialogs.DepOptionsDialog.__init__"></a>

#### \_\_init\_\_

```python
def __init__(parent: tk.Misc) -> None
```

Build, show and wait for the dependency options dialog.

<a id="backlogops_gui.backlog_dialogs.DepOptionsDialog._build"></a>

#### \_build

```python
def _build() -> None
```

Add the later check box, the mode chooser and the key entry.

<a id="backlogops_gui.backlog_dialogs.DepOptionsDialog._build_mode"></a>

#### \_build\_mode

```python
def _build_mode() -> None
```

Add the placement-mode label and chooser.

<a id="backlogops_gui.backlog_dialogs.DepOptionsDialog._build_space"></a>

#### \_build\_space

```python
def _build_space() -> None
```

Add the space-around label and key entry.

<a id="backlogops_gui.backlog_dialogs.DepOptionsDialog._confirm"></a>

#### \_confirm

```python
def _confirm() -> None
```

Store the selected options and close the dialog.

<a id="backlogops_gui.backlog_dialogs.StartDateDialog"></a>

## StartDateDialog Objects

```python
class StartDateDialog(ModalDialog)
```

Modal dialog collecting the start date for the estimate.

<a id="backlogops_gui.backlog_dialogs.StartDateDialog.__init__"></a>

#### \_\_init\_\_

```python
def __init__(parent: tk.Misc) -> None
```

Build, show and wait for the start date dialog.

<a id="backlogops_gui.backlog_dialogs.StartDateDialog._build"></a>

#### \_build

```python
def _build() -> None
```

Add the start date label and entry.

<a id="backlogops_gui.backlog_dialogs.StartDateDialog._confirm"></a>

#### \_confirm

```python
def _confirm() -> None
```

Parse the date, keeping the dialog open on a bad value.

<a id="backlogops_gui.backlog_dialogs.LevelsDialog"></a>

## LevelsDialog Objects

```python
class LevelsDialog(ModalDialog)
```

Modal dialog selecting the levels to extract keys at.

<a id="backlogops_gui.backlog_dialogs.LevelsDialog.__init__"></a>

#### \_\_init\_\_

```python
def __init__(parent: tk.Misc) -> None
```

Build, show and wait for the level selection dialog.

<a id="backlogops_gui.backlog_dialogs.LevelsDialog._build"></a>

#### \_build

```python
def _build() -> dict[int, tk.BooleanVar]
```

Add a check box for each default level and return its variables.

<a id="backlogops_gui.backlog_dialogs.LevelsDialog._confirm"></a>

#### \_confirm

```python
def _confirm() -> None
```

Store the chosen levels, requiring at least one selection.

<a id="backlogops_gui.backlog_dialogs.DateOrderDialog"></a>

## DateOrderDialog Objects

```python
class DateOrderDialog(ModalDialog)
```

Modal dialog choosing planned or estimated date for ordering.

<a id="backlogops_gui.backlog_dialogs.DateOrderDialog.__init__"></a>

#### \_\_init\_\_

```python
def __init__(parent: tk.Misc) -> None
```

Build, show and wait for the date order dialog.

<a id="backlogops_gui.backlog_dialogs.DateOrderDialog._build"></a>

#### \_build

```python
def _build() -> None
```

Add the estimated-date check box, off for the planned date.

<a id="backlogops_gui.backlog_dialogs.DateOrderDialog._confirm"></a>

#### \_confirm

```python
def _confirm() -> None
```

Store the chosen date kind and close the dialog.

<a id="backlogops_gui.backlog_dialogs.ReleaseOrderDialog"></a>

## ReleaseOrderDialog Objects

```python
class ReleaseOrderDialog(ModalDialog)
```

Modal dialog choosing options for ordering by release order.

<a id="backlogops_gui.backlog_dialogs.ReleaseOrderDialog.__init__"></a>

#### \_\_init\_\_

```python
def __init__(parent: tk.Misc) -> None
```

Build, show and wait for the release-order dialog.

<a id="backlogops_gui.backlog_dialogs.ReleaseOrderDialog._build"></a>

#### \_build

```python
def _build() -> None
```

Add the honor-dependencies and direction check boxes.

<a id="backlogops_gui.backlog_dialogs.ReleaseOrderDialog._confirm"></a>

#### \_confirm

```python
def _confirm() -> None
```

Store the chosen release-order options and close.

<a id="backlogops_gui.backlog_dialogs.BufferDialog"></a>

## BufferDialog Objects

```python
class BufferDialog(ModalDialog)
```

Modal dialog collecting the buffer in calendar days.

<a id="backlogops_gui.backlog_dialogs.BufferDialog.__init__"></a>

#### \_\_init\_\_

```python
def __init__(parent: tk.Misc) -> None
```

Build, show and wait for the buffer days dialog.

<a id="backlogops_gui.backlog_dialogs.BufferDialog._build"></a>

#### \_build

```python
def _build() -> None
```

Add the buffer label and entry prefilled with the default.

<a id="backlogops_gui.backlog_dialogs.BufferDialog._confirm"></a>

#### \_confirm

```python
def _confirm() -> None
```

Parse the buffer, keeping the dialog open on a bad value.

<a id="backlogops_gui.backlog_dialogs.ask_keys"></a>

#### ask\_keys

```python
def ask_keys(parent: tk.Misc, sink: TextIO) -> Optional[list[str]]
```

Ask for the leading keys, or None when the dialog is cancelled.

<a id="backlogops_gui.backlog_dialogs.ask_dep_options"></a>

#### ask\_dep\_options

```python
def ask_dep_options(parent: tk.Misc) -> Optional[DepOptions]
```

Ask for the dependency options, or None when cancelled.

<a id="backlogops_gui.backlog_dialogs.ask_start_date"></a>

#### ask\_start\_date

```python
def ask_start_date(parent: tk.Misc) -> Optional[StartChoice]
```

Ask for the start date, or None when the dialog is cancelled.

<a id="backlogops_gui.backlog_dialogs.ask_levels"></a>

#### ask\_levels

```python
def ask_levels(parent: tk.Misc) -> Optional[list[int]]
```

Ask for the levels to extract, or None when cancelled.

<a id="backlogops_gui.backlog_dialogs.ask_date_order"></a>

#### ask\_date\_order

```python
def ask_date_order(parent: tk.Misc) -> Optional[bool]
```

Ask whether to order by estimated date, or None when cancelled.

<a id="backlogops_gui.backlog_dialogs.ask_release_order"></a>

#### ask\_release\_order

```python
def ask_release_order(parent: tk.Misc) -> Optional[ReleaseOrderOptions]
```

Ask for the release-order options, or None when cancelled.

<a id="backlogops_gui.backlog_dialogs.ask_buffer_days"></a>

#### ask\_buffer\_days

```python
def ask_buffer_days(parent: tk.Misc) -> Optional[int]
```

Ask for the buffer in days, or None when the dialog is cancelled.

<a id="backlogops_gui.report_windows"></a>

# backlogops\_gui.report\_windows

Read-only text pop-ups for change listings and text reports.

A change listing is shown with a Save-to-file and a Dismiss button, so the
user can keep a record of what an action changed. A text report is shown
read-only but copy-pasteable, with only a Dismiss button. Both show their
text in a non-wrapping box with a vertical and a horizontal scrollbar, so
the user sees that the text continues past the visible part of the window.
Both return the created window so a caller or a test can drive or close it.

<a id="backlogops_gui.report_windows._add_scrollbars"></a>

#### \_add\_scrollbars

```python
def _add_scrollbars(frame: tk.Frame, box: tk.Text) -> None
```

Add the vertical and horizontal scrollbars driving the text box.

<a id="backlogops_gui.report_windows._scrolled_text"></a>

#### \_scrolled\_text

```python
def _scrolled_text(parent: tk.Misc, text: str, width: int,
                   height: int) -> None
```

Pack a read-only scrollable box showing the text in the parent.

The text is shown in a disabled box, which still lets the user select
and copy it. The box does not wrap, so a line longer than the window
is reached with the horizontal scrollbar.

<a id="backlogops_gui.report_windows.show_change_list"></a>

#### show\_change\_list

```python
def show_change_list(parent: tk.Misc, title: str, text: str,
                     on_save: Callable[[], None]) -> tk.Toplevel
```

Show a change listing with Save-to-file and Dismiss buttons.

The listing is shown read-only in a scrollable box. The Save button
calls ``on_save`` and the Dismiss button closes the window. The created
window is returned so a caller (or a test) can drive or close it.

<a id="backlogops_gui.report_windows.show_text_report"></a>

#### show\_text\_report

```python
def show_text_report(parent: tk.Misc, title: str, text: str) -> tk.Toplevel
```

Show read-only, copy-pasteable text with a Dismiss button.

The report is shown in a scrollable box tall enough to show a listing
with a few entries per section without scrolling. The created window
is returned so a caller or a test can drive or close it.

<a id="backlogops_gui.token_dialog"></a>

# backlogops\_gui.token\_dialog

Modal dialog collecting what is needed to encrypt a Jira token file.

The dialog gathers the clear text Jira API token, either typed directly or
read from a clear text file, the encrypted file to write, and a pass phrase
entered twice so the two entries can be confirmed to match. The typed token
wins when both a token and a clear text file are given. The token field is
shown in the clear so a pasted token can be checked, while the two pass
phrase fields are masked. The gathered values are returned as an
:class:`EncryptTokenRequest`, or None when the user cancels; performing the
encryption is left to the caller.

<a id="backlogops_gui.token_dialog.EncryptTokenRequest"></a>

## EncryptTokenRequest Objects

```python
@dataclass
class EncryptTokenRequest()
```

The token source, output file and pass phrase to encrypt with.

Exactly one of ``token`` and ``clear_file`` is set: ``token`` holds a
token typed into the dialog, ``clear_file`` a clear text token file to
read the token from instead.

<a id="backlogops_gui.token_dialog.EncryptTokenDialog"></a>

## EncryptTokenDialog Objects

```python
class EncryptTokenDialog(ModalDialog)
```

Modal dialog collecting the token, output file and pass phrase.

<a id="backlogops_gui.token_dialog.EncryptTokenDialog.__init__"></a>

#### \_\_init\_\_

```python
def __init__(parent: tk.Misc) -> None
```

Build, show and wait for the encrypt-token dialog.

<a id="backlogops_gui.token_dialog.EncryptTokenDialog._build"></a>

#### \_build

```python
def _build() -> None
```

Add the token, file, output and pass phrase inputs.

<a id="backlogops_gui.token_dialog.EncryptTokenDialog._add_line"></a>

#### \_add\_line

```python
def _add_line(label: str, var: tk.StringVar, *, secret: bool = False) -> None
```

Add a label and a single-line entry, masked when ``secret``.

<a id="backlogops_gui.token_dialog.EncryptTokenDialog._add_file_row"></a>

#### \_add\_file\_row

```python
def _add_file_row(label: str, var: tk.StringVar,
                  browse: Callable[[], None]) -> None
```

Add a label, a path entry and a Browse button for a file path.

<a id="backlogops_gui.token_dialog.EncryptTokenDialog._browse_clear"></a>

#### \_browse\_clear

```python
def _browse_clear() -> None
```

Fill the clear text file field from an open-file dialog.

<a id="backlogops_gui.token_dialog.EncryptTokenDialog._browse_out"></a>

#### \_browse\_out

```python
def _browse_out() -> None
```

Fill the encrypted file field from a save-file dialog.

<a id="backlogops_gui.token_dialog.EncryptTokenDialog._confirm"></a>

#### \_confirm

```python
def _confirm() -> None
```

Validate the inputs and store the request, or report a problem.

<a id="backlogops_gui.token_dialog.EncryptTokenDialog._problem"></a>

#### \_problem

```python
def _problem() -> Optional[tuple[str, str]]
```

Return a (title, message) for the first invalid input, or None.

<a id="backlogops_gui.token_dialog.EncryptTokenDialog._make_request"></a>

#### \_make\_request

```python
def _make_request() -> EncryptTokenRequest
```

Build the request from the validated inputs; typed token wins.

<a id="backlogops_gui.token_dialog.ask_encrypt_token"></a>

#### ask\_encrypt\_token

```python
def ask_encrypt_token(parent: tk.Misc) -> Optional[EncryptTokenRequest]
```

Ask for the token, output file and pass phrase; None if cancelled.

<a id="backlogops_gui.choice_dialogs"></a>

# backlogops\_gui.choice\_dialogs

Modal button-choice dialogs shown outside a backlog window.

These dialogs present a short explanation and a column of buttons, each
selecting one enumerated value, with no OK or Cancel. The no-configuration
dialog offers to run the wizard, load a file, or exit at startup. The
preset-kind dialog asks whether a stand-alone preset file is an input or
an output preset before it is migrated. The source dialog asks whether to
start a wizard from scratch, base it on an existing file, or cancel. The
edit-target dialog asks whether the configuration editor opens the
configuration the application is using or one in a file. All four are built
from the same :class:`ButtonChoiceDialog`.

<a id="backlogops_gui.choice_dialogs.ConfigChoice"></a>

## ConfigChoice Objects

```python
class ConfigChoice(Enum)
```

The action chosen in the no-configuration startup dialog.

<a id="backlogops_gui.choice_dialogs.PresetKind"></a>

## PresetKind Objects

```python
class PresetKind(Enum)
```

Whether a stand-alone preset file is an input or output preset.

<a id="backlogops_gui.choice_dialogs.SourceChoice"></a>

## SourceChoice Objects

```python
class SourceChoice(Enum)
```

Whether a wizard starts empty, from a file, or is cancelled.

<a id="backlogops_gui.choice_dialogs.EditTargetChoice"></a>

## EditTargetChoice Objects

```python
class EditTargetChoice(Enum)
```

Whether the editor opens the configuration in use or one in a file.

<a id="backlogops_gui.choice_dialogs.ButtonChoiceDialog"></a>

## ButtonChoiceDialog Objects

```python
class ButtonChoiceDialog(Generic[_Choice])
```

Modal dialog presenting a column of single-choice buttons.

Each option is one button that records its value and closes the
dialog. Closing the window without pressing a button keeps the given
default value, so a caller can tell a real choice from a dismissal.

<a id="backlogops_gui.choice_dialogs.ButtonChoiceDialog.__init__"></a>

#### \_\_init\_\_

```python
def __init__(parent: tk.Misc, title: str, text: str,
             options: Sequence[tuple[str, _Choice]], default: _Choice) -> None
```

Build, show and wait for the button-choice dialog.

<a id="backlogops_gui.choice_dialogs.ButtonChoiceDialog._build"></a>

#### \_build

```python
def _build(text: str, options: Sequence[tuple[str, _Choice]]) -> None
```

Add the explanation and one button per option.

<a id="backlogops_gui.choice_dialogs.ButtonChoiceDialog._add_button"></a>

#### \_add\_button

```python
def _add_button(text: str, value: _Choice) -> None
```

Add one button that selects the given value.

<a id="backlogops_gui.choice_dialogs.ButtonChoiceDialog._show"></a>

#### \_show

```python
def _show() -> None
```

Grab the focus and wait for the dialog to close.

<a id="backlogops_gui.choice_dialogs.ButtonChoiceDialog._choose"></a>

#### \_choose

```python
def _choose(value: _Choice) -> None
```

Record the chosen value and close the dialog.

<a id="backlogops_gui.choice_dialogs.ask_no_config_choice"></a>

#### ask\_no\_config\_choice

```python
def ask_no_config_choice(parent: tk.Misc) -> ConfigChoice
```

Ask whether to run the wizard, load a file, or exit.

<a id="backlogops_gui.choice_dialogs.ask_preset_kind"></a>

#### ask\_preset\_kind

```python
def ask_preset_kind(parent: tk.Misc) -> Optional[PresetKind]
```

Ask whether a preset file is an input or output preset.

Returns the chosen kind, or None when the dialog is closed without a
choice.

<a id="backlogops_gui.choice_dialogs.ask_source_choice"></a>

#### ask\_source\_choice

```python
def ask_source_choice(parent: tk.Misc, title: str, text: str) -> SourceChoice
```

Ask whether to start from scratch, base on a file, or cancel.

<a id="backlogops_gui.choice_dialogs.ask_edit_target"></a>

#### ask\_edit\_target

```python
def ask_edit_target(parent: tk.Misc) -> EditTargetChoice
```

Ask whether to edit the configuration in use or one in a file.

<a id="backlogops_gui.format_dialogs"></a>

# backlogops\_gui.format\_dialogs

File-format option dialogs for reading and writing backlog files.

The format options mirror the command line: the format is either inferred
from the file name, taken from a named preset stored in the backlog-ops
configuration, or read from a stand-alone configuration file. Writing also
offers to put the releases before the backlog. The chosen format is
returned as a single value understood by the resolver in
:mod:`backlogops_gui.backlog_io`.

<a id="backlogops_gui.format_dialogs.format_value"></a>

#### format\_value

```python
def format_value(mode: int, preset: str, path: str) -> Optional[str]
```

Return the resolver value for a selected mode and inputs.

A preset or file mode with an empty input falls back to inference, so
an unfinished selection behaves like inferring from the file name.

<a id="backlogops_gui.format_dialogs.ReadOptions"></a>

## ReadOptions Objects

```python
@dataclass
class ReadOptions()
```

The format selection entered for reading a file.

<a id="backlogops_gui.format_dialogs.WriteOptions"></a>

## WriteOptions Objects

```python
@dataclass
class WriteOptions()
```

The format selection and ordering entered for writing a file.

<a id="backlogops_gui.format_dialogs.FormatDialog"></a>

## FormatDialog Objects

```python
class FormatDialog(ModalDialog)
```

Modal dialog collecting the format selection for one file.

<a id="backlogops_gui.format_dialogs.FormatDialog.__init__"></a>

#### \_\_init\_\_

```python
def __init__(parent: tk.Misc, presets: Sequence[str],
             with_releases_first: bool) -> None
```

Build, show and wait for the modal format dialog.

<a id="backlogops_gui.format_dialogs.FormatDialog._build"></a>

#### \_build

```python
def _build(with_releases_first: bool) -> None
```

Create the radio buttons, inputs and action buttons.

<a id="backlogops_gui.format_dialogs.FormatDialog._add_radio"></a>

#### \_add\_radio

```python
def _add_radio(text: str, mode: int) -> None
```

Add one mode radio button.

<a id="backlogops_gui.format_dialogs.FormatDialog._add_preset_row"></a>

#### \_add\_preset\_row

```python
def _add_preset_row() -> None
```

Add the preset radio button and its choices, when available.

<a id="backlogops_gui.format_dialogs.FormatDialog._add_file_row"></a>

#### \_add\_file\_row

```python
def _add_file_row() -> None
```

Add the configuration-file radio button, entry and browse.

<a id="backlogops_gui.format_dialogs.FormatDialog._browse"></a>

#### \_browse

```python
def _browse() -> None
```

Pick a configuration file and select the file mode.

<a id="backlogops_gui.format_dialogs.FormatDialog._confirm"></a>

#### \_confirm

```python
def _confirm() -> None
```

Store the selected format value and close the dialog.

<a id="backlogops_gui.format_dialogs.FormatDialog._selected_value"></a>

#### \_selected\_value

```python
def _selected_value() -> Optional[str]
```

Return the format value for the selected mode.

<a id="backlogops_gui.format_dialogs.ask_read_options"></a>

#### ask\_read\_options

```python
def ask_read_options(
        parent: tk.Misc,
        presets: Optional[Sequence[str]]) -> Optional[ReadOptions]
```

Ask how to read a file, or None when the dialog is cancelled.

<a id="backlogops_gui.format_dialogs.ask_write_options"></a>

#### ask\_write\_options

```python
def ask_write_options(
        parent: tk.Misc,
        presets: Optional[Sequence[str]]) -> Optional[WriteOptions]
```

Ask how to write a file, or None when the dialog is cancelled.

<a id="backlogops_gui.jira_dialogs"></a>

# backlogops\_gui.jira\_dialogs

Modal dialogs collecting the options for the Jira operations.

Reading from Jira picks a Jira preset and an editable issue filter. Adding
to Jira picks a preset, whether to skip items whose key already exists,
and optionally a rank anchor. Adding releases picks a preset and whether
to skip releases whose name already exists. Updating releases
picks a preset, what to do with a missing release name, and which releases
to update.
Updating the backlog picks a preset, what to do with a missing item key,
which columns to update, how parent and dependency links are reconciled,
and optionally a rank anchor. Ranking items picks a preset, filter, keys,
an anchor and whether to honour relations. Renaming releases picks a
preset and a new name per release. Ordering releases picks a preset and
an order source: release date, window order or typed names. A separate
dialog collects the masked pass phrase for an encrypted Jira API token.

<a id="backlogops_gui.jira_dialogs.MISSING_MODE_TEXT"></a>

#### MISSING\_MODE\_TEXT

Label for each missing-name or missing-key mode of the update dialogs.

<a id="backlogops_gui.jira_dialogs.LINK_MODE_TEXT"></a>

#### LINK\_MODE\_TEXT

Label shown for each link-update mode in the backlog-update dialog.

The keys mirror the CLI ``--links`` values; ``reconcile`` maps to
:class:`LinkUpdate.RECONCILE` and ``add`` to :class:`LinkUpdate.ADD_MISSING`.

<a id="backlogops_gui.jira_dialogs.RANK_ANCHOR_TEXT"></a>

#### RANK\_ANCHOR\_TEXT

Label shown for each anchor in the rank dialogs.

<a id="backlogops_gui.jira_dialogs.ORDER_MODE_TEXT"></a>

#### ORDER\_MODE\_TEXT

Label shown for each order source in the release-order dialog.

<a id="backlogops_gui.jira_dialogs._anchor_radios"></a>

#### \_anchor\_radios

```python
def _anchor_radios(win: tk.Misc, var: tk.StringVar) -> None
```

Add the four rank-anchor radios bound to ``var`` to ``win``.

<a id="backlogops_gui.jira_dialogs.JiraPresetOptions"></a>

## JiraPresetOptions Objects

```python
@dataclass
class JiraPresetOptions()
```

Base for the Jira option dataclasses that name a Jira preset.

<a id="backlogops_gui.jira_dialogs.JiraReadOptions"></a>

## JiraReadOptions Objects

```python
@dataclass
class JiraReadOptions(JiraPresetOptions)
```

The Jira preset and issue filter selected for reading from Jira.

<a id="backlogops_gui.jira_dialogs.JiraWriteOptions"></a>

## JiraWriteOptions Objects

```python
@dataclass
class JiraWriteOptions(JiraPresetOptions)
```

The Jira preset, existing-key choice and rank anchor to add.

<a id="backlogops_gui.jira_dialogs.JiraReleaseWriteOptions"></a>

## JiraReleaseWriteOptions Objects

```python
@dataclass
class JiraReleaseWriteOptions(JiraPresetOptions)
```

The Jira preset and existing-name choice for adding releases.

<a id="backlogops_gui.jira_dialogs.JiraReleaseUpdateOptions"></a>

## JiraReleaseUpdateOptions Objects

```python
@dataclass
class JiraReleaseUpdateOptions(JiraPresetOptions)
```

The preset, missing-name mode and selected names for updating.

<a id="backlogops_gui.jira_dialogs.JiraBacklogUpdateOptions"></a>

## JiraBacklogUpdateOptions Objects

```python
@dataclass
class JiraBacklogUpdateOptions(JiraPresetOptions)
```

The preset, missing-key mode, fields, links and rank for updating.

<a id="backlogops_gui.jira_dialogs.JiraRankOptions"></a>

## JiraRankOptions Objects

```python
@dataclass
class JiraRankOptions(JiraPresetOptions)
```

The preset, filter, keys, anchor and relations chosen for ranking.

<a id="backlogops_gui.jira_dialogs.JiraRenameOptions"></a>

## JiraRenameOptions Objects

```python
@dataclass
class JiraRenameOptions(JiraPresetOptions)
```

The preset and old-to-new renames chosen for renaming releases.

<a id="backlogops_gui.jira_dialogs.JiraOrderOptions"></a>

## JiraOrderOptions Objects

```python
@dataclass
class JiraOrderOptions(JiraPresetOptions)
```

The preset, order source and typed names chosen for ordering.

``mode`` is one of the keys of :data:`ORDER_MODE_TEXT`; ``names`` holds
the names entered by the user and is only used for the ``names`` mode.

<a id="backlogops_gui.jira_dialogs.JiraReadDialog"></a>

## JiraReadDialog Objects

```python
class JiraReadDialog(ModalDialog)
```

Modal dialog collecting the Jira preset and issue filter.

<a id="backlogops_gui.jira_dialogs.JiraReadDialog.__init__"></a>

#### \_\_init\_\_

```python
def __init__(parent: tk.Misc, preset_filters: Mapping[str, str]) -> None
```

Build, show and wait for the Jira read dialog.

<a id="backlogops_gui.jira_dialogs.JiraReadDialog._build"></a>

#### \_build

```python
def _build(names: Sequence[str]) -> None
```

Add the preset chooser and editable filter field.

<a id="backlogops_gui.jira_dialogs.JiraReadDialog._preset_changed"></a>

#### \_preset\_changed

```python
def _preset_changed(_event: object) -> None
```

Show the selected preset's default issue filter.

<a id="backlogops_gui.jira_dialogs.JiraReadDialog._confirm"></a>

#### \_confirm

```python
def _confirm() -> None
```

Store the selected preset and filter, requiring a preset.

<a id="backlogops_gui.jira_dialogs.ask_jira_read_options"></a>

#### ask\_jira\_read\_options

```python
def ask_jira_read_options(
        parent: tk.Misc,
        preset_filters: Mapping[str, str]) -> Optional[JiraReadOptions]
```

Ask which Jira preset and filter to read, or None when cancelled.

<a id="backlogops_gui.jira_dialogs.JiraWriteDialog"></a>

## JiraWriteDialog Objects

```python
class JiraWriteDialog(ModalDialog)
```

Modal dialog for the Jira preset, skip choice and rank anchor.

<a id="backlogops_gui.jira_dialogs.JiraWriteDialog.__init__"></a>

#### \_\_init\_\_

```python
def __init__(parent: tk.Misc, presets: Sequence[str]) -> None
```

Build, show and wait for the Jira write dialog.

<a id="backlogops_gui.jira_dialogs.JiraWriteDialog._build"></a>

#### \_build

```python
def _build(names: Sequence[str]) -> None
```

Add the preset chooser, skip checkbox and rank controls.

<a id="backlogops_gui.jira_dialogs.JiraWriteDialog._confirm"></a>

#### \_confirm

```python
def _confirm() -> None
```

Store the preset, skip and rank choices, requiring a preset.

<a id="backlogops_gui.jira_dialogs.ask_jira_write_options"></a>

#### ask\_jira\_write\_options

```python
def ask_jira_write_options(
        parent: tk.Misc, presets: Sequence[str]) -> Optional[JiraWriteOptions]
```

Ask the preset, skip choice and rank anchor; None if cancelled.

<a id="backlogops_gui.jira_dialogs.JiraReleaseWriteDialog"></a>

## JiraReleaseWriteDialog Objects

```python
class JiraReleaseWriteDialog(ModalDialog)
```

Modal dialog for the release preset and skip choice.

<a id="backlogops_gui.jira_dialogs.JiraReleaseWriteDialog.__init__"></a>

#### \_\_init\_\_

```python
def __init__(parent: tk.Misc, presets: Sequence[str]) -> None
```

Build, show and wait for the add-releases dialog.

<a id="backlogops_gui.jira_dialogs.JiraReleaseWriteDialog._build"></a>

#### \_build

```python
def _build(names: Sequence[str]) -> None
```

Add the preset chooser and the skip-existing checkbox.

<a id="backlogops_gui.jira_dialogs.JiraReleaseWriteDialog._confirm"></a>

#### \_confirm

```python
def _confirm() -> None
```

Store the preset and skip choice, requiring a preset.

<a id="backlogops_gui.jira_dialogs.ask_release_write"></a>

#### ask\_release\_write

```python
def ask_release_write(
        parent: tk.Misc,
        presets: Sequence[str]) -> Optional[JiraReleaseWriteOptions]
```

Ask which release preset and skip choice, None if cancelled.

<a id="backlogops_gui.jira_dialogs.JiraReleaseUpdateDialog"></a>

## JiraReleaseUpdateDialog Objects

```python
class JiraReleaseUpdateDialog(ModalDialog)
```

Modal dialog for the release-update preset, mode and selection.

<a id="backlogops_gui.jira_dialogs.JiraReleaseUpdateDialog.__init__"></a>

#### \_\_init\_\_

```python
def __init__(parent: tk.Misc, presets: Sequence[str],
             release_names: Sequence[str]) -> None
```

Build, show and wait for the release-update dialog.

<a id="backlogops_gui.jira_dialogs.JiraReleaseUpdateDialog._build"></a>

#### \_build

```python
def _build(names: Sequence[str], release_names: Sequence[str]) -> None
```

Add the preset chooser, the mode radios and the release picks.

<a id="backlogops_gui.jira_dialogs.JiraReleaseUpdateDialog._build_preset"></a>

#### \_build\_preset

```python
def _build_preset(names: Sequence[str]) -> None
```

Add the Jira preset label and read-only chooser.

<a id="backlogops_gui.jira_dialogs.JiraReleaseUpdateDialog._build_mode"></a>

#### \_build\_mode

```python
def _build_mode() -> None
```

Add the radios choosing what to do with a missing release.

<a id="backlogops_gui.jira_dialogs.JiraReleaseUpdateDialog._build_releases"></a>

#### \_build\_releases

```python
def _build_releases(release_names: Sequence[str]) -> None
```

Add a checkbox per release, all selected by default.

<a id="backlogops_gui.jira_dialogs.JiraReleaseUpdateDialog._confirm"></a>

#### \_confirm

```python
def _confirm() -> None
```

Store the preset, mode and picks, requiring a preset.

<a id="backlogops_gui.jira_dialogs.ask_release_update"></a>

#### ask\_release\_update

```python
def ask_release_update(
        parent: tk.Misc, presets: Sequence[str],
        release_names: Sequence[str]) -> Optional[JiraReleaseUpdateOptions]
```

Ask the preset, missing-name mode and releases, None when cancelled.

<a id="backlogops_gui.jira_dialogs.JiraBacklogUpdateDialog"></a>

## JiraBacklogUpdateDialog Objects

```python
class JiraBacklogUpdateDialog(ModalDialog)
```

Modal dialog for the backlog-update preset, mode, fields and links.

The field checkboxes depend on the selected preset, so they are rebuilt
whenever the preset changes. ``preset_fields`` maps each preset name to
the internal fields it can update.

<a id="backlogops_gui.jira_dialogs.JiraBacklogUpdateDialog.__init__"></a>

#### \_\_init\_\_

```python
def __init__(parent: tk.Misc, preset_fields: Mapping[str,
                                                     Sequence[str]]) -> None
```

Build, show and wait for the backlog-update dialog.

<a id="backlogops_gui.jira_dialogs.JiraBacklogUpdateDialog._build"></a>

#### \_build

```python
def _build(names: Sequence[str]) -> None
```

Add the preset, mode radios, links box, rank controls and fields.

<a id="backlogops_gui.jira_dialogs.JiraBacklogUpdateDialog._build_rank"></a>

#### \_build\_rank

```python
def _build_rank() -> None
```

Add the opt-in rank checkbox and the anchor radios.

<a id="backlogops_gui.jira_dialogs.JiraBacklogUpdateDialog._build_preset"></a>

#### \_build\_preset

```python
def _build_preset(names: Sequence[str]) -> None
```

Add the Jira preset label and read-only chooser.

<a id="backlogops_gui.jira_dialogs.JiraBacklogUpdateDialog._build_mode"></a>

#### \_build\_mode

```python
def _build_mode() -> None
```

Add the radios choosing what to do with a missing key.

<a id="backlogops_gui.jira_dialogs.JiraBacklogUpdateDialog._build_links"></a>

#### \_build\_links

```python
def _build_links() -> None
```

Add the radios choosing how parent and dependency links update.

<a id="backlogops_gui.jira_dialogs.JiraBacklogUpdateDialog._build_fields"></a>

#### \_build\_fields

```python
def _build_fields() -> None
```

Rebuild the field checkboxes for the selected preset.

<a id="backlogops_gui.jira_dialogs.JiraBacklogUpdateDialog._preset_changed"></a>

#### \_preset\_changed

```python
def _preset_changed(_event: object) -> None
```

Rebuild the field checkboxes for the newly selected preset.

<a id="backlogops_gui.jira_dialogs.JiraBacklogUpdateDialog._confirm"></a>

#### \_confirm

```python
def _confirm() -> None
```

Store the preset, mode, fields and link policy, requiring both.

<a id="backlogops_gui.jira_dialogs.ask_backlog_update"></a>

#### ask\_backlog\_update

```python
def ask_backlog_update(
    parent: tk.Misc, preset_fields: Mapping[str, Sequence[str]]
) -> Optional[JiraBacklogUpdateOptions]
```

Ask preset, mode, fields, links and rank; None when cancelled.

<a id="backlogops_gui.jira_dialogs.JiraRankDialog"></a>

## JiraRankDialog Objects

```python
class JiraRankDialog(ModalDialog)
```

Modal dialog for the preset, filter, keys, anchor and relations.

<a id="backlogops_gui.jira_dialogs.JiraRankDialog.__init__"></a>

#### \_\_init\_\_

```python
def __init__(parent: tk.Misc, preset_filters: Mapping[str, str],
             sink: TextIO) -> None
```

Build, show and wait for the rank-items dialog.

<a id="backlogops_gui.jira_dialogs.JiraRankDialog._build"></a>

#### \_build

```python
def _build(names: Sequence[str]) -> tk.Text
```

Add the preset, filter, anchor controls and the key entry box.

<a id="backlogops_gui.jira_dialogs.JiraRankDialog._build_preset"></a>

#### \_build\_preset

```python
def _build_preset(names: Sequence[str]) -> None
```

Add the Jira preset label and read-only chooser.

<a id="backlogops_gui.jira_dialogs.JiraRankDialog._build_filter"></a>

#### \_build\_filter

```python
def _build_filter() -> None
```

Add the editable issue filter, prefilled from the preset.

<a id="backlogops_gui.jira_dialogs.JiraRankDialog._build_anchor"></a>

#### \_build\_anchor

```python
def _build_anchor() -> None
```

Add the anchor radios and the honour-relations checkbox.

<a id="backlogops_gui.jira_dialogs.JiraRankDialog._build_keys"></a>

#### \_build\_keys

```python
def _build_keys() -> tk.Text
```

Add the key entry label, text box and load-from-file button.

<a id="backlogops_gui.jira_dialogs.JiraRankDialog._preset_changed"></a>

#### \_preset\_changed

```python
def _preset_changed(_event: object) -> None
```

Show the selected preset's default issue filter.

<a id="backlogops_gui.jira_dialogs.JiraRankDialog._load"></a>

#### \_load

```python
def _load() -> None
```

Read a key list file into the text box, reporting failures.

<a id="backlogops_gui.jira_dialogs.JiraRankDialog._confirm"></a>

#### \_confirm

```python
def _confirm() -> None
```

Store the preset, filter, keys and anchor, needing preset+keys.

<a id="backlogops_gui.jira_dialogs.ask_jira_rank"></a>

#### ask\_jira\_rank

```python
def ask_jira_rank(parent: tk.Misc, preset_filters: Mapping[str, str],
                  sink: TextIO) -> Optional[JiraRankOptions]
```

Ask the preset, filter, keys, anchor and relations; None if cancel.

<a id="backlogops_gui.jira_dialogs.JiraRenameDialog"></a>

## JiraRenameDialog Objects

```python
class JiraRenameDialog(ModalDialog)
```

Modal dialog for the rename preset and a new name per release.

<a id="backlogops_gui.jira_dialogs.JiraRenameDialog.__init__"></a>

#### \_\_init\_\_

```python
def __init__(parent: tk.Misc, presets: Sequence[str],
             release_names: Sequence[str]) -> None
```

Build, show and wait for the rename-releases dialog.

<a id="backlogops_gui.jira_dialogs.JiraRenameDialog._build"></a>

#### \_build

```python
def _build(names: Sequence[str], release_names: Sequence[str]) -> None
```

Add the preset chooser and a new-name entry per release.

<a id="backlogops_gui.jira_dialogs.JiraRenameDialog._add_rename_row"></a>

#### \_add\_rename\_row

```python
def _add_rename_row(name: str) -> None
```

Add one labelled new-name entry for the release ``name``.

<a id="backlogops_gui.jira_dialogs.JiraRenameDialog._renames"></a>

#### \_renames

```python
def _renames() -> list[ReleaseRename]
```

Return a rename for each entry that changes the release name.

<a id="backlogops_gui.jira_dialogs.JiraRenameDialog._confirm"></a>

#### \_confirm

```python
def _confirm() -> None
```

Store the preset and renames, requiring a preset and a rename.

<a id="backlogops_gui.jira_dialogs.ask_jira_rename"></a>

#### ask\_jira\_rename

```python
def ask_jira_rename(
        parent: tk.Misc, presets: Sequence[str],
        release_names: Sequence[str]) -> Optional[JiraRenameOptions]
```

Ask the preset and renames, or None when cancelled.

<a id="backlogops_gui.jira_dialogs.JiraOrderDialog"></a>

## JiraOrderDialog Objects

```python
class JiraOrderDialog(ModalDialog)
```

Modal dialog for the order preset, order source and typed names.

<a id="backlogops_gui.jira_dialogs.JiraOrderDialog.__init__"></a>

#### \_\_init\_\_

```python
def __init__(parent: tk.Misc, presets: Sequence[str]) -> None
```

Build, show and wait for the order-releases dialog.

<a id="backlogops_gui.jira_dialogs.JiraOrderDialog._build"></a>

#### \_build

```python
def _build(names: Sequence[str]) -> tk.Text
```

Add the preset chooser, the order-source radios and name box.

<a id="backlogops_gui.jira_dialogs.JiraOrderDialog._build_names"></a>

#### \_build\_names

```python
def _build_names() -> tk.Text
```

Add the name entry box used by the by-names order source.

<a id="backlogops_gui.jira_dialogs.JiraOrderDialog._names"></a>

#### \_names

```python
def _names() -> list[str]
```

Return the entered names, one per non-blank line.

<a id="backlogops_gui.jira_dialogs.JiraOrderDialog._confirm"></a>

#### \_confirm

```python
def _confirm() -> None
```

Store the preset, order source and names, requiring a preset.

<a id="backlogops_gui.jira_dialogs.ask_jira_order"></a>

#### ask\_jira\_order

```python
def ask_jira_order(parent: tk.Misc,
                   presets: Sequence[str]) -> Optional[JiraOrderOptions]
```

Ask the preset, order source and names, or None when cancelled.

<a id="backlogops_gui.jira_dialogs.PassphraseDialog"></a>

## PassphraseDialog Objects

```python
class PassphraseDialog(ModalDialog)
```

Modal dialog collecting a masked pass phrase.

<a id="backlogops_gui.jira_dialogs.PassphraseDialog.__init__"></a>

#### \_\_init\_\_

```python
def __init__(parent: tk.Misc) -> None
```

Build, show and wait for the pass phrase dialog.

<a id="backlogops_gui.jira_dialogs.PassphraseDialog._build"></a>

#### \_build

```python
def _build() -> None
```

Add the masked pass phrase entry.

<a id="backlogops_gui.jira_dialogs.PassphraseDialog._confirm"></a>

#### \_confirm

```python
def _confirm() -> None
```

Store the entered pass phrase and close the dialog.

<a id="backlogops_gui.jira_dialogs.ask_jira_passphrase"></a>

#### ask\_jira\_passphrase

```python
def ask_jira_passphrase(parent: tk.Misc) -> Optional[str]
```

Ask for the Jira token pass phrase, or None when cancelled.

<a id="backlogops_gui.jira_base"></a>

# backlogops\_gui.jira\_base

Shared behavior for the Jira operations of the application.

All the Jira operations resolve a Jira connection and materialize an
encrypted API token before starting, run their network call on a worker
thread, and hand success or failure back to the GUI thread.
:class:`JiraAction` holds a reference to the running
:class:`~backlogops_gui.application.BacklogApp` and provides those shared
steps, so each concrete Jira collaborator only implements the call, the
success reporting and, where needed, the dialog that gathers its options.

<a id="backlogops_gui.jira_base.JiraAction"></a>

## JiraAction Objects

```python
class JiraAction()
```

Base for the Jira menu actions, sharing the app and worker steps.

<a id="backlogops_gui.jira_base.JiraAction.__init__"></a>

#### \_\_init\_\_

```python
def __init__(app: 'BacklogApp') -> None
```

Store the application whose window, log and config are used.

<a id="backlogops_gui.jira_base.JiraAction._config"></a>

#### \_config

```python
def _config() -> BacklogOpsConfig
```

Return the active configuration, which the caller ensured is set.

<a id="backlogops_gui.jira_base.JiraAction._available"></a>

#### \_available

```python
def _available() -> bool
```

Return whether a configuration with Jira presets is loaded.

<a id="backlogops_gui.jira_base.JiraAction._presets"></a>

#### \_presets

```python
def _presets() -> list[str]
```

Return the Jira preset names of the configuration, sorted.

<a id="backlogops_gui.jira_base.JiraAction._preset_filters"></a>

#### \_preset\_filters

```python
def _preset_filters() -> dict[str, str]
```

Return Jira preset names mapped to their default filters.

<a id="backlogops_gui.jira_base.JiraAction._connections"></a>

#### \_connections

```python
def _connections() -> JiraConnections
```

Return the Jira connections of the configuration.

<a id="backlogops_gui.jira_base.JiraAction._jira_connection"></a>

#### \_jira\_connection

```python
def _jira_connection(preset_name: str) -> JiraConnectConfig
```

Return the Jira connection used by the named preset.

<a id="backlogops_gui.jira_base.JiraAction._prepare_jira_token"></a>

#### \_prepare\_jira\_token

```python
def _prepare_jira_token(preset_name: str) -> bool
```

Materialize an encrypted Jira token before the worker starts.

<a id="backlogops_gui.jira_base.JiraAction._start"></a>

#### \_start

```python
def _start(preset_name: str, verb: str, worker: Callable[[], None]) -> None
```

Prepare the token, log the start, and run the worker on a thread.

``verb`` is spliced into the "<verb> using preset '<name>'..." start
message logged before the worker thread runs. Nothing runs when the
token could not be materialized.

<a id="backlogops_gui.jira_base.JiraAction._dispatch"></a>

#### \_dispatch

```python
def _dispatch(title: str, preset_name: str, call: Callable[[], _R],
              done: Callable[[_R], None]) -> None
```

Run the Jira call and hand its result to the GUI thread.

A call raising one of the known Jira errors is reported under
``title`` for ``preset_name``; otherwise the result is passed to
``done``. Both run on the GUI thread if the main window still exists.

<a id="backlogops_gui.jira_base.JiraAction._after"></a>

#### \_after

```python
def _after(callback: Callable[[], None]) -> None
```

Schedule a GUI-thread callback if the main window still exists.

<a id="backlogops_gui.jira_base.JiraAction._fail"></a>

#### \_fail

```python
def _fail(title: str, preset_name: str, message: str) -> None
```

Log and report a failed Jira operation for one preset.

<a id="backlogops_gui.jira_base.JiraAction._finish"></a>

#### \_finish

```python
def _finish(on_done: Callable[[_R], None], result: _R, summary: str) -> None
```

Hand the result to the window and log a completion summary.

<a id="backlogops_gui._migrate_warn"></a>

# backlogops\_gui.\_migrate\_warn

Backward-compatibility warning hooks for the graphical interface.

When the application reads a file that needed backward-compatible
normalization (Reading an Old Configuration File), one of these hooks
prints the standard migration warning followed by menu-specific
instructions. ``GuiMigrateWarnHook`` is used when the old file is the
running backlog-ops configuration and points at the ``Write
configuration…`` menu action. ``GuiPresetMigrateWarnHook`` is used when
the old file is a stand-alone input or output preset file and points at
the ``Migrate IO preset file…`` menu action, because rewriting the
running configuration would not update that preset file. The warning is
written to the diagnostics stream, which the application shows in its log
view. The leading underscore in the module name marks it as an internal
helper.

<a id="backlogops_gui._migrate_warn.GuiMigrateWarnHook"></a>

## GuiMigrateWarnHook Objects

```python
class GuiMigrateWarnHook(MigrateCfgWarnHook)
```

Tell the user to migrate an old config file from the menu.

<a id="backlogops_gui._migrate_warn.GuiMigrateWarnHook.migrate_instructions"></a>

#### migrate\_instructions

```python
@classmethod
def migrate_instructions(cls) -> str
```

Return the graphical interface migration instructions.

**Returns**:

  Text that points the user at the ``Write configuration…`` menu
  action to rewrite the configuration in the current format.

<a id="backlogops_gui._migrate_warn.GuiPresetMigrateWarnHook"></a>

## GuiPresetMigrateWarnHook Objects

```python
class GuiPresetMigrateWarnHook(MigrateCfgWarnHook)
```

Tell the user to migrate an old preset file from the menu.

<a id="backlogops_gui._migrate_warn.GuiPresetMigrateWarnHook.migrate_instructions"></a>

#### migrate\_instructions

```python
@classmethod
def migrate_instructions(cls) -> str
```

Return the graphical interface preset migration instructions.

**Returns**:

  Text that points the user at the ``Migrate IO preset file…``
  menu action to rewrite the preset file in the current format.

<a id="backlogops_gui.application"></a>

# backlogops\_gui.application

Tkinter application for backlog operations.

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

<a id="backlogops_gui.application._read_config_prefill"></a>

#### \_read\_config\_prefill

```python
def _read_config_prefill(path: str, captured: TextIO) -> BacklogOpsConfig
```

Read an existing configuration to pre-fill the wizard.

<a id="backlogops_gui.application._read_preset_prefill"></a>

#### \_read\_preset\_prefill

```python
def _read_preset_prefill(
        path: str, captured: TextIO) -> InputFormatConfig | OutputFormatConfig
```

Read an existing preset, auto-detecting direction, to pre-fill.

<a id="backlogops_gui.application.initial_config"></a>

#### initial\_config

```python
def initial_config(
    config_arg: Optional[str],
    sink: Optional[TextIO] = None
) -> tuple[Optional[BacklogOpsConfig], Optional[str]]
```

Return the startup configuration and an optional error message.

The configuration is looked up as documented for
:func:`backlogops.get_backlog_ops_config`. A failure is mapped to a
None configuration and the error text, so the caller can decide
whether to show the error and offer the no-configuration choices.
Diagnostics are captured, so a loader that reports a missing file and
then calls ``sys.exit`` becomes an error message instead of ending
the program.

**Arguments**:

- `config_arg` - The file from ``-c``, or None to search the defaults.
- `sink` - Stream for diagnostics, or None to discard them.
  

**Returns**:

  The loaded configuration and None, or None and the error text.

<a id="backlogops_gui.application._config_failure"></a>

#### \_config\_failure

```python
def _config_failure(captured: StringIO, fallback: str) -> str
```

Return the captured diagnostics, or the fallback when there are none.

<a id="backlogops_gui.application.BacklogApp"></a>

## BacklogApp Objects

```python
class BacklogApp()
```

The backlog operations application and its menu actions.

<a id="backlogops_gui.application.BacklogApp.__init__"></a>

#### \_\_init\_\_

```python
def __init__(root: tk.Tk, config: Optional[BacklogOpsConfig] = None) -> None
```

Store the window, config, log and the action collaborators.

<a id="backlogops_gui.application.BacklogApp.adopt_config"></a>

#### adopt\_config

```python
def adopt_config(config: BacklogOpsConfig, source: str) -> None
```

Make one configuration the active one and say where it came from.

Every way a configuration becomes the active one goes through here —
loading a file, the wizard, and the editor — so the status line
cannot end up saying one thing while another is in use.

**Arguments**:

- `config` - The configuration to use from now on.
- `source` - Where it came from, as a file name or a short phrase.

<a id="backlogops_gui.application.BacklogApp.in_presets"></a>

#### in\_presets

```python
def in_presets() -> Optional[dict[str, InputFormatConfig]]
```

Return the input presets of the current configuration.

<a id="backlogops_gui.application.BacklogApp.out_presets"></a>

#### out\_presets

```python
def out_presets() -> Optional[dict[str, OutputFormatConfig]]
```

Return the output presets of the current configuration.

<a id="backlogops_gui.application.BacklogApp.available_teams"></a>

#### available\_teams

```python
def available_teams() -> Optional[AvailableTeams]
```

Return the loaded workforce, or None when absent.

<a id="backlogops_gui.application.BacklogApp.levels"></a>

#### levels

```python
def levels() -> Optional[Levels]
```

Return the configured backlog item levels, or None when absent.

<a id="backlogops_gui.application.BacklogApp.def_points"></a>

#### def\_points

```python
def def_points() -> Optional[DefaultStoryPoints]
```

Return what an unestimated item is worked with, or None.

<a id="backlogops_gui.application.BacklogApp.rt_config"></a>

#### rt\_config

```python
def rt_config() -> Optional[RemainingTimeConfig]
```

Return the remaining time configuration, or None when absent.

<a id="backlogops_gui.application.BacklogApp.status_map"></a>

#### status\_map

```python
def status_map() -> Optional[dict[str, Status]]
```

Return the library-wide status input map, or None when absent.

<a id="backlogops_gui.application.BacklogApp.gui_display"></a>

#### gui\_display

```python
def gui_display() -> GuiDisplayConfig
```

Return the GUI display configuration (levels, omission, maps).

<a id="backlogops_gui.application.BacklogApp.show_error"></a>

#### show\_error

```python
def show_error(title: str, message: str) -> None
```

Show an error message to the user.

<a id="backlogops_gui.application.BacklogApp.show_info"></a>

#### show\_info

```python
def show_info(title: str, message: str) -> None
```

Show an informational message to the user.

<a id="backlogops_gui.application.BacklogApp.start"></a>

#### start

```python
def start(config_arg: Optional[str]) -> bool
```

Load the startup configuration, offering choices if needed.

A configuration named with ``-c`` that cannot be read is reported
before the no-configuration dialog is shown. When no configuration
is loaded the user may run the wizard, load a file, or exit, and
the application is ready only once a configuration is in place.

**Arguments**:

- `config_arg` - The file from ``-c``, or None to search defaults.
  

**Returns**:

  Whether the application is ready to enter its main loop.

<a id="backlogops_gui.application.BacklogApp._resolve_missing_config"></a>

#### \_resolve\_missing\_config

```python
def _resolve_missing_config() -> bool
```

Offer to create, load, or exit until a configuration is ready.

The no-configuration dialog is shown repeatedly: running the
wizard or loading a file makes the application ready, while
cancelling either one returns to the dialog. Only the exit choice,
or closing the dialog, ends the application.

<a id="backlogops_gui.application.BacklogApp._adopt_startup_wizard"></a>

#### \_adopt\_startup\_wizard

```python
def _adopt_startup_wizard() -> bool
```

Run the startup wizard, adopting a configuration it produces.

<a id="backlogops_gui.application.BacklogApp._adopt_loaded_config"></a>

#### \_adopt\_loaded\_config

```python
def _adopt_loaded_config() -> bool
```

Load a chosen configuration file, adopting it on success.

<a id="backlogops_gui.application.BacklogApp._run_bridge_wizard"></a>

#### \_run\_bridge\_wizard

```python
def _run_bridge_wizard(
        wizard: Callable[..., _WizardConfig],
        error_title: str,
        default: Optional[_WizardConfig] = None) -> Optional[_WizardConfig]
```

Run a wizard over a fresh Tk bridge, returning its config or None.

The wizard is pre-filled from ``default`` when one is given. An
abandoned wizard ends in ``EOFError`` and yields None; any other
wizard failure is reported under ``error_title`` and also yields
None. The bridge window is always closed afterwards.

<a id="backlogops_gui.application.BacklogApp.run_wizard"></a>

#### run\_wizard

```python
def run_wizard(
        default: Optional[BacklogOpsConfig] = None
) -> Optional[BacklogOpsConfig]
```

Run the config wizard and return its configuration, or None.

<a id="backlogops_gui.application.BacklogApp._prefill_default"></a>

#### \_prefill\_default

```python
def _prefill_default(
    title: str, text: str, chooser: Callable[[tk.Misc], Optional[str]],
    reader: Callable[[str, TextIO], _WizardConfig]
) -> tuple[bool, Optional[_WizardConfig]]
```

Ask whether to base a wizard on a file and read it if so.

Returns a ``(proceed, default)`` pair. ``proceed`` is False when
the user cancels the source dialog or the file chooser, or the
chosen file cannot be read, and the caller then does nothing.
``default`` is the configuration read from the chosen file, or
None to start the wizard empty.

<a id="backlogops_gui.application.BacklogApp._read_prefill"></a>

#### \_read\_prefill

```python
def _read_prefill(
    path: str, reader: Callable[[str, TextIO], _WizardConfig]
) -> tuple[bool, Optional[_WizardConfig]]
```

Read a pre-fill file, reporting a failure and yielding no default.

The reader can raise the IO errors, or ``SystemExit`` from the
configuration factory when the file is missing or is not a preset.

<a id="backlogops_gui.application.BacklogApp._prefill_failed"></a>

#### \_prefill\_failed

```python
def _prefill_failed(captured: StringIO, fallback: str) -> tuple[bool, None]
```

Log captured diagnostics and report a pre-fill read failure.

<a id="backlogops_gui.application.BacklogApp._load_config_file"></a>

#### \_load\_config\_file

```python
def _load_config_file() -> None
```

Load a chosen configuration file and make it the active config.

Opens a file chooser; if the user cancels nothing changes. On a
successful load the in-RAM configuration is replaced, the status
line is updated, and a confirmation dialog is shown. On failure
the current configuration is kept and an error is reported.

<a id="backlogops_gui.application.BacklogApp.run_config_wizard"></a>

#### run\_config\_wizard

```python
def run_config_wizard() -> None
```

Ask the source, run the wizard, and activate a new config.

The wizard may start from scratch or be pre-filled from an
existing configuration file the user chooses. Its result becomes
the active configuration; writing it to a file stays with the
``Write configuration…`` action.

<a id="backlogops_gui.application.BacklogApp.run_config_editor"></a>

#### run\_config\_editor

```python
def run_config_editor() -> None
```

Edit the configuration in use, or one in a file, in the editor.

<a id="backlogops_gui.application.BacklogApp.run_preset_editor"></a>

#### run\_preset\_editor

```python
def run_preset_editor() -> None
```

Edit a stand-alone input or output preset file in the editor.

<a id="backlogops_gui.application.BacklogApp.create_preset_file"></a>

#### create\_preset\_file

```python
def create_preset_file() -> None
```

Ask the source, run the IO preset wizard, and write the preset.

The wizard may start from scratch or be pre-filled from an
existing preset file the user chooses; its direction is detected
from the file.

<a id="backlogops_gui.application.BacklogApp.migrate_preset_file"></a>

#### migrate\_preset\_file

```python
def migrate_preset_file() -> None
```

Migrate a stand-alone IO preset file to the current format.

The user picks an existing preset file, says whether it is an
input or output preset, and picks a destination. The destination
receives the ``.cfg`` extension when missing and must not already
exist. Cancelling any step does nothing; the outcome is reported.

<a id="backlogops_gui.application.BacklogApp._migrate_preset"></a>

#### \_migrate\_preset

```python
def _migrate_preset(in_path: str, out_path: str, kind: PresetKind) -> None
```

Migrate one preset file and report success or failure.

``migrate_cfg`` raises ``SystemExit`` when the input is missing or
the output already exists, and the configuration classes raise the
``IO_ERRORS`` when the file cannot be read or written. Either way
the captured diagnostics are logged and shown to the user.

<a id="backlogops_gui.application.BacklogApp._migrate_failed"></a>

#### \_migrate\_failed

```python
def _migrate_failed(captured: StringIO, fallback: str) -> None
```

Log captured diagnostics and report a preset migration failure.

<a id="backlogops_gui.application.BacklogApp.write_config"></a>

#### write\_config

```python
def write_config() -> None
```

Write the running configuration to a chosen file.

<a id="backlogops_gui.application.BacklogApp._write_to_chosen"></a>

#### \_write\_to\_chosen

```python
def _write_to_chosen(config: Config, fail_title: str, ok_title: str) -> None
```

Write a configuration to a user-chosen file and report the outcome.

The chosen filename receives the ``.cfg`` extension when missing. A
cancelled chooser writes nothing, and overwriting an existing file
is confirmed first. The write is crash-safe: the configuration is
put in a ``.in_progress`` sibling and only then moved onto the
output file, so a crash loses neither the old file nor the new one.
A write failure is reported under ``fail_title`` and a success
under ``ok_title``.

<a id="backlogops_gui.application.BacklogApp._confirm_overwrite"></a>

#### \_confirm\_overwrite

```python
def _confirm_overwrite(path: str) -> bool
```

Confirm overwriting an existing file; a new file needs no asking.

<a id="backlogops_gui.application.BacklogApp._ok_to_overwrite"></a>

#### \_ok\_to\_overwrite

```python
def _ok_to_overwrite(path: Path) -> bool
```

Ask whether to overwrite a file, as the token writer requires.

<a id="backlogops_gui.application.BacklogApp.encrypt_token"></a>

#### encrypt\_token

```python
def encrypt_token() -> None
```

Encrypt a Jira API token to a file chosen in a dialog.

The dialog gathers a typed token or a clear text token file, the
encrypted file to write, and the pass phrase entered twice. An
existing output file is only overwritten after confirmation, and
any failure is reported.

<a id="backlogops_gui.application.BacklogApp._run_encrypt"></a>

#### \_run\_encrypt

```python
def _run_encrypt(request: EncryptTokenRequest) -> bool
```

Encrypt the requested token, reporting any failure.

<a id="backlogops_gui.application.BacklogApp._do_encrypt"></a>

#### \_do\_encrypt

```python
def _do_encrypt(request: EncryptTokenRequest) -> None
```

Dispatch to the token or the file encryption library function.

<a id="backlogops_gui.application.BacklogApp.read_backlog_file"></a>

#### read\_backlog\_file

```python
def read_backlog_file() -> None
```

Read a backlog from a chosen file into a new window.

<a id="backlogops_gui.application.BacklogApp._file_source"></a>

#### \_file\_source

```python
@staticmethod
def _file_source(
        path: str, value: Optional[str],
        presets: Optional[dict[str, InputFormatConfig]]) -> BacklogSource
```

Describe a file backlog source, naming a preset when used.

<a id="backlogops_gui.application.BacklogApp._file_reload"></a>

#### \_file\_reload

```python
def _file_reload(
    path: str, value: Optional[str]
) -> Callable[[Callable[[BacklogReleases, Optional[str]], None]], None]
```

Return a reload re-reading the same file with the current config.

<a id="backlogops_gui.application.BacklogApp.new_demo_backlog"></a>

#### new\_demo\_backlog

```python
def new_demo_backlog() -> None
```

Open a demonstration backlog in a new window.

<a id="backlogops_gui.application.BacklogApp.open_backlog"></a>

#### open\_backlog

```python
def open_backlog(
    data: BacklogReleases,
    title: str,
    warning: Optional[str] = None,
    *,
    source: Optional[BacklogSource] = None,
    reload: Optional[Callable[
        [Callable[[BacklogReleases, Optional[str]], None]], None]] = None
) -> None
```

Open one backlog and its releases in a new window.

<a id="backlogops_gui.application.BacklogApp.report_versions"></a>

#### report\_versions

```python
def report_versions() -> None
```

Report version information into the log on a worker thread.

The report queries PyPI for newer releases, which can take several
seconds, so it runs on a daemon thread that only writes to the log
buffer. The periodic refresh then shows the result in the window.

<a id="backlogops_gui.application.BacklogApp._write_version_report"></a>

#### \_write\_version\_report

```python
def _write_version_report() -> None
```

Write the version report to the log buffer.

This runs on a worker thread and must not touch any widgets. A
failure, such as missing network access, is written to the log
rather than raised on the worker thread where it would be lost.

<a id="backlogops_gui.application.BacklogApp.build_menu"></a>

#### build\_menu

```python
def build_menu() -> None
```

Build the menu bar of the main window.

<a id="backlogops_gui.application.BacklogApp._add_file_menu"></a>

#### \_add\_file\_menu

```python
def _add_file_menu(menubar: tk.Menu) -> None
```

Add the file menu with the backlog and exit actions.

<a id="backlogops_gui.application.BacklogApp._add_config_menu"></a>

#### \_add\_config\_menu

```python
def _add_config_menu(menubar: tk.Menu) -> None
```

Add the configuration menu with the wizard and write actions.

<a id="backlogops_gui.application.BacklogApp._add_help_menu"></a>

#### \_add\_help\_menu

```python
def _add_help_menu(menubar: tk.Menu) -> None
```

Add the help menu with the version report action.

<a id="backlogops_gui.application.BacklogApp.build_body"></a>

#### build\_body

```python
def build_body() -> None
```

Build the main window body and start the log refresh.

<a id="backlogops_gui.application.BacklogApp._add_warning"></a>

#### \_add\_warning

```python
def _add_warning(warning: Optional[str]) -> None
```

Show a red warning label in the main window, when present.

<a id="backlogops_gui.application.BacklogApp._build_log_view"></a>

#### \_build\_log\_view

```python
def _build_log_view() -> None
```

Build the read-only log view in the main window.

<a id="backlogops_gui.application.BacklogApp._status_text"></a>

#### \_status\_text

```python
def _status_text() -> str
```

Return the configuration status line for the main window.

<a id="backlogops_gui.application.BacklogApp._update_status"></a>

#### \_update\_status

```python
def _update_status() -> None
```

Refresh the configuration status line, when it is shown.

<a id="backlogops_gui.application.BacklogApp.refresh_log"></a>

#### refresh\_log

```python
def refresh_log() -> None
```

Copy the latest log lines into the read-only log view.

<a id="backlogops_gui.application.BacklogApp._log_selection"></a>

#### \_log\_selection

```python
def _log_selection() -> Optional[tuple[str, str]]
```

Return the selected log range, or None when nothing is selected.

<a id="backlogops_gui.application.BacklogApp._copy_log"></a>

#### \_copy\_log

```python
def _copy_log(_event: object) -> str
```

Copy the selected log text to the clipboard.

<a id="backlogops_gui.application.BacklogApp._schedule_refresh"></a>

#### \_schedule\_refresh

```python
def _schedule_refresh() -> None
```

Refresh the log view and schedule the next refresh.

<a id="backlogops_gui.application._build_parser"></a>

#### \_build\_parser

```python
def _build_parser() -> argparse.ArgumentParser
```

Build the command line parser for the GUI launcher.

<a id="backlogops_gui.application.main"></a>

#### main

```python
def main(args: Optional[list[str]] = None) -> None
```

Start the backlog operations GUI.

**Arguments**:

- `args` - Optional replacement for ``sys.argv[1:]``, mainly for tests.

<a id="backlogops_gui.jira_rank"></a>

# backlogops\_gui.jira\_rank

Move issues to a chosen anchor of a Jira backlog by rank.

The ranker offers a handler that asks for a preset, an issue filter, the
keys to move, the anchor to move them to and whether to honour relations,
then ranks them in Jira on a worker thread and hands the result back to the
GUI thread. The anchor is either end of the backlog or the first or last of
the listed keys. It is available only when a configuration with Jira presets
is loaded. The backlog and the current ranking come from Jira through the
preset, not from the shown backlog, so the handler does not need the shown
data.

<a id="backlogops_gui.jira_rank.JiraRanker"></a>

## JiraRanker Objects

```python
class JiraRanker(JiraAction)
```

Moves issues to a chosen anchor of a Jira backlog by rank.

<a id="backlogops_gui.jira_rank.JiraRanker.rank_action"></a>

#### rank\_action

```python
def rank_action(
) -> Optional[Callable[[Callable[[RankedInJira], None]], None]]
```

Return the rank handler, or None when it is unavailable.

<a id="backlogops_gui.jira_rank.JiraRanker._rank"></a>

#### \_rank

```python
def _rank(on_done: Callable[[RankedInJira], None]) -> None
```

Ask for a preset, filter, keys and anchor, then rank in Jira.

<a id="backlogops_gui.jira_rank.JiraRanker._rank_worker"></a>

#### \_rank\_worker

```python
def _rank_worker(options: JiraRankOptions, on_done: Callable[[RankedInJira],
                                                             None]) -> None
```

Rank the items on a worker and schedule the GUI update.

<a id="backlogops_gui.tcltk_version"></a>

# backlogops\_gui.tcltk\_version

Tcl/Tk version checks for the backlog operations GUI.

<a id="backlogops_gui.tcltk_version._parse_tcltk_version"></a>

#### \_parse\_tcltk\_version

```python
def _parse_tcltk_version(version_text: str) -> Optional[tuple[int, int, int]]
```

Return a comparable Tcl/Tk version tuple, or None if malformed.

<a id="backlogops_gui.tcltk_version._old_version_warning"></a>

#### \_old\_version\_warning

```python
def _old_version_warning(version_text: str) -> str
```

Return the warning text for an older Tcl/Tk version.

<a id="backlogops_gui.tcltk_version._bad_version_warning"></a>

#### \_bad\_version\_warning

```python
def _bad_version_warning(version_text: str) -> str
```

Return the warning text for malformed or unreadable version data.

<a id="backlogops_gui.tcltk_version.warning_for_version"></a>

#### warning\_for\_version

```python
def warning_for_version(version_text: str) -> Optional[str]
```

Return a warning for unsupported Tcl/Tk versions, if needed.

<a id="backlogops_gui.tcltk_version.check_tcltk_version"></a>

#### check\_tcltk\_version

```python
def check_tcltk_version(root: tk.Tk) -> Optional[str]
```

Return a warning if the running Tcl/Tk version may be unsuitable.

<a id="backlogops_gui.tcltk_version.check_tk_for_os"></a>

#### check\_tk\_for\_os

```python
def check_tk_for_os(root: tk.Tk) -> Optional[str]
```

Return a warning if Tk is too old for the operating system.

Tk older than 9.0.5 is likely to hang on macOS 27 and later, in menus
and button presses; see wizard_tk_bridge.tk_version. The check writes
the warning to stderr and marks it as given, so a wizard opened later
does not repeat it in a pop-up of its own.

<a id="backlogops_gui.jira_read"></a>

# backlogops\_gui.jira\_read

Read a backlog and its releases from Jira into a new window.

The reader asks for a Jira preset and an issue filter, then reads on a
worker thread and opens the result in a new backlog window on the GUI
thread. Jira data that is not fully consistent still opens, but with a
warning that disables the backlog operations, so the user can inspect and
save it without acting on inconsistent data. The window's "Read again"
button re-reads the same preset and filter and updates the window in place.

<a id="backlogops_gui.jira_read.JiraReader"></a>

## JiraReader Objects

```python
class JiraReader(JiraAction)
```

Reads a backlog from Jira into a new window.

<a id="backlogops_gui.jira_read.JiraReader.read_backlog"></a>

#### read\_backlog

```python
def read_backlog() -> None
```

Read a backlog from Jira into a new window.

<a id="backlogops_gui.jira_read.JiraReader._read"></a>

#### \_read

```python
def _read(
    name: str, issue_filter: str,
    deliver: Callable[[str, str, BacklogReleases, Optional[str]],
                      None]) -> None
```

Read Jira on a worker and hand the result to ``deliver``.

``deliver`` runs on the GUI thread with the preset name, the filter
used, the data and any consistency warning.

<a id="backlogops_gui.jira_read.JiraReader._worker"></a>

#### \_worker

```python
def _worker(
    name: str, issue_filter: str,
    deliver: Callable[[str, str, BacklogReleases, Optional[str]],
                      None]) -> None
```

Run the Jira read and schedule delivery on the GUI thread.

<a id="backlogops_gui.jira_read.JiraReader._open_new"></a>

#### \_open\_new

```python
def _open_new(name: str, issue_filter: str, data: BacklogReleases,
              warning: Optional[str]) -> None
```

Open a new window on the Jira data and report the read.

<a id="backlogops_gui.jira_read.JiraReader._reload"></a>

#### \_reload

```python
def _reload(
    name: str, issue_filter: str
) -> Callable[[Callable[[BacklogReleases, Optional[str]], None]], None]
```

Return a reload that re-reads the same preset and filter.

<a id="backlogops_gui.jira_read.JiraReader._consistency_warning"></a>

#### \_consistency\_warning

```python
def _consistency_warning(data: BacklogReleases) -> Optional[str]
```

Return a warning if the Jira data is not fully consistent.

<a id="backlogops_gui.backlog_actions"></a>

# backlogops\_gui.backlog\_actions

Backlog operations driven from a backlog window.

Each function asks for the options an operation needs, runs the operation
on the backlog data, refreshes the view, and reports the outcome through
``on_error`` and ``on_info`` callbacks. Keeping the operations in module
functions lets them be tested without a display and keeps the window class
focused on its widgets. Saving to a file and the Jira result appliers live
here too, so the same reporting pattern is shared.

<a id="backlogops_gui.backlog_actions.save_backlog"></a>

#### save\_backlog

```python
def save_backlog(parent: tk.Misc,
                 data: BacklogReleases,
                 presets: Optional[dict[str, OutputFormatConfig]],
                 levels: Optional[Levels],
                 sink: TextIO,
                 on_error: Callable[[str, str], None],
                 on_info: Callable[[str, str], None],
                 *,
                 use_remaining_time: bool = False) -> Optional[str]
```

Ask where and how to save a backlog and write it.

**Arguments**:

- `parent` - The window the dialogs are shown over.
- `data` - The backlog and releases to write.
- `presets` - Named output presets, or None when none are configured.
- `levels` - The levels used to write level names, or None for the
  default levels.
- `sink` - Stream that receives low-level write diagnostics.
- `on_error` - Callback used to report a write failure.
- `on_info` - Callback used to report a successful write.
- `use_remaining_time` - Whether remaining time estimates are used, as
  documented for :func:`backlogops.write_backlog_releases`.
  

**Returns**:

  The path written, or None when the save was cancelled or failed.

<a id="backlogops_gui.backlog_actions._apply_change"></a>

#### \_apply\_change

```python
def _apply_change(change: Callable[[], None], refresh: Callable[[], None],
                  on_error: Callable[[str, str],
                                     None], on_info: Callable[[str, str],
                                                              None],
                  fail_title: str, ok_title: str, ok_message: str) -> None
```

Run a backlog change, refresh the view and report the outcome.

A change that raises one of the known data errors is reported through
``on_error`` and leaves the view unchanged. A successful change
refreshes the view and is reported through ``on_info``.

<a id="backlogops_gui.backlog_actions.order_by_keys"></a>

#### order\_by\_keys

```python
def order_by_keys(parent: tk.Misc, data: BacklogReleases, sink: TextIO,
                  refresh: Callable[[], None], on_error: Callable[[str, str],
                                                                  None],
                  on_info: Callable[[str, str], None]) -> None
```

Ask for leading keys and move those items to the front.

<a id="backlogops_gui.backlog_actions.order_by_deps"></a>

#### order\_by\_deps

```python
def order_by_deps(parent: tk.Misc, data: BacklogReleases, sink: TextIO,
                  refresh: Callable[[], None], on_error: Callable[[str, str],
                                                                  None],
                  on_info: Callable[[str, str], None]) -> None
```

Ask for the options and order the backlog by dependencies.

<a id="backlogops_gui.backlog_actions._release_order_message"></a>

#### \_release\_order\_message

```python
def _release_order_message(honor: bool, later: bool) -> str
```

Return the success message describing a release-order action.

<a id="backlogops_gui.backlog_actions.order_by_release"></a>

#### order\_by\_release

```python
def order_by_release(parent: tk.Misc, data: BacklogReleases, sink: TextIO,
                     refresh: Callable[[],
                                       None], on_error: Callable[[str, str],
                                                                 None],
                     on_info: Callable[[str, str], None]) -> None
```

Ask for options and order the backlog by release order.

<a id="backlogops_gui.backlog_actions.save_changes"></a>

#### save\_changes

```python
def save_changes(parent: tk.Misc, write_changes: Optional[Callable[[str],
                                                                   None]],
                 on_error: Callable[[str, str], None],
                 on_info: Callable[[str, str], None]) -> None
```

Ask for a file and write the change list to it.

A ``write_changes`` of None means there are no changes, so nothing is
written and that is reported through ``on_info`` instead.

<a id="backlogops_gui.backlog_actions.show_changes"></a>

#### show\_changes

```python
def show_changes(parent: tk.Misc, title: str, text: str,
                 write_changes: Optional[Callable[[str], None]],
                 on_error: Callable[[str, str],
                                    None], on_info: Callable[[str, str],
                                                             None]) -> None
```

Show the change listing in a pop-up that can save it to a file.

<a id="backlogops_gui.backlog_actions._date_report"></a>

#### \_date\_report

```python
def _date_report(changes: ReleaseDateChanges,
                 sink: TextIO) -> tuple[str, Optional[Callable[[str], None]]]
```

Return the date change listing and a writer, None when empty.

The native save dialog has already confirmed the overwrite, so the
writer allows overwriting an existing file.

<a id="backlogops_gui.backlog_actions._content_report"></a>

#### \_content\_report

```python
def _content_report(
        changes: ReleaseChanges,
        sink: TextIO) -> tuple[str, Optional[Callable[[str], None]]]
```

Return the content change listing and a writer, None when empty.

The native save dialog has already confirmed the overwrite, so the
writer allows overwriting an existing file.

<a id="backlogops_gui.backlog_actions._run_change"></a>

#### \_run\_change

```python
def _run_change(parent: tk.Misc,
                change: Callable[[], tuple[str, Optional[Callable[[str],
                                                                  None]]]],
                refresh: Callable[[], None], on_error: Callable[[str, str],
                                                                None],
                on_info: Callable[[str, str],
                                  None], fail_title: str, title: str) -> None
```

Run a change returning a report, refresh, then show the pop-up.

A change that raises one of the known data errors is reported and
leaves the view unchanged. A successful change refreshes the view and
shows the change listing in a pop-up that can save it to a file.

<a id="backlogops_gui.backlog_actions._estimate_from"></a>

#### \_estimate\_from

```python
def _estimate_from(parent: tk.Misc, teams: Optional[AvailableTeams],
                   estimate: Callable[[AvailableTeams, Optional[date]],
                                      ReleaseDateChanges], sink: TextIO,
                   refresh: Callable[[], None], on_error: Callable[[str, str],
                                                                   None],
                   on_info: Callable[[str, str], None]) -> None
```

Ask for the start date and run one kind of ready date estimate.

The estimate is given the workforce and the start date, and returns
the release date changes that the pop-up then lists.

<a id="backlogops_gui.backlog_actions.estimate_date"></a>

#### estimate\_date

```python
def estimate_date(parent: tk.Misc, data: BacklogReleases,
                  teams: Optional[AvailableTeams],
                  points: Optional[DefaultStoryPoints], sink: TextIO,
                  refresh: Callable[[], None], on_error: Callable[[str, str],
                                                                  None],
                  on_info: Callable[[str, str], None]) -> None
```

Ask for the start date and estimate the ready dates.

An unestimated backlog item is worked with what the configuration
guesses for its level, so the guess of the loaded configuration is
passed on with the workforce.

<a id="backlogops_gui.backlog_actions.estimate_rt_date"></a>

#### estimate\_rt\_date

```python
def estimate_rt_date(parent: tk.Misc, data: BacklogReleases,
                     teams: Optional[AvailableTeams],
                     rt_config: Optional[RemainingTimeConfig], sink: TextIO,
                     refresh: Callable[[],
                                       None], on_error: Callable[[str, str],
                                                                 None],
                     on_info: Callable[[str, str], None]) -> None
```

Ask for the start date and estimate the ready dates from remaining time.

The remaining time configuration gives the default focus factor and
what an unestimated backlog item is worked with. When remaining time
estimates are not enabled the estimate is refused with an error
pop-up that says how to enable them, and the data is left unchanged.

<a id="backlogops_gui.backlog_actions.set_plan"></a>

#### set\_plan

```python
def set_plan(data: BacklogReleases, sink: TextIO, refresh: Callable[[], None],
             on_error: Callable[[str, str], None],
             on_info: Callable[[str, str], None]) -> None
```

Copy the estimated ready dates to the planned ready dates.

<a id="backlogops_gui.backlog_actions.adjust_content"></a>

#### adjust\_content

```python
def adjust_content(parent: tk.Misc, data: BacklogReleases, sink: TextIO,
                   refresh: Callable[[], None], on_error: Callable[[str, str],
                                                                   None],
                   on_info: Callable[[str, str], None]) -> None
```

Ask for a buffer and adjust the release content to the estimate.

<a id="backlogops_gui.backlog_actions.plan_dates"></a>

#### plan\_dates

```python
def plan_dates(parent: tk.Misc, data: BacklogReleases, sink: TextIO,
               refresh: Callable[[], None], on_error: Callable[[str, str],
                                                               None],
               on_info: Callable[[str, str], None]) -> None
```

Ask for a buffer and set planned release dates from the estimate.

<a id="backlogops_gui.backlog_actions.order_dates"></a>

#### order\_dates

```python
def order_dates(parent: tk.Misc, data: BacklogReleases, sink: TextIO,
                refresh: Callable[[], None], on_error: Callable[[str, str],
                                                                None],
                on_info: Callable[[str, str], None]) -> None
```

Ask for the date kind and order the releases by that date.

<a id="backlogops_gui.backlog_actions.extract_keys"></a>

#### extract\_keys

```python
def extract_keys(parent: tk.Misc, data: BacklogReleases, sink: TextIO,
                 on_error: Callable[[str, str], None],
                 on_info: Callable[[str, str], None]) -> None
```

Ask for levels and a file, then write the backlog keys to it.

<a id="backlogops_gui.backlog_actions.apply_add_result"></a>

#### apply\_add\_result

```python
def apply_add_result(data: BacklogReleases, result: AddedToJira,
                     refresh: Callable[[], None],
                     show_report: Callable[[str], None]) -> None
```

Rekey the shown backlog, refresh the view and show the add outcome.

The added items take their new Jira keys (order preserved), the view
is rebuilt, and the listing of what was added, already present or
refused by Jira is shown to the user through ``show_report``.

<a id="backlogops_gui.backlog_actions.apply_update_result"></a>

#### apply\_update\_result

```python
def apply_update_result(data: BacklogReleases, result: UpdatedBacklogInJira,
                        refresh: Callable[[], None],
                        show_report: Callable[[str], None]) -> None
```

Rekey any added items, refresh the view and show the update lists.

Only the items added under the ``ADD`` policy took new Jira keys, so
the shown backlog is rekeyed with the add result's key map, the view is
rebuilt, and the update outcome is shown through ``show_report``.

<a id="backlogops_gui.key_list_box"></a>

# backlogops\_gui.key\_list\_box

Shared key-list text box with a load-from-file button for dialogs.

The order-by-keys dialog and the Jira rank dialog both let the user type
or paste a list of keys and load it from a file. This module holds that
shared widget and the file reading so the two dialogs do not repeat it.

<a id="backlogops_gui.key_list_box.build_key_box"></a>

#### build\_key\_box

```python
def build_key_box(win: tk.Misc,
                  label: str,
                  command: Callable[[], None],
                  *,
                  label_pady: tuple[int, int] = (10, 2)) -> tk.Text
```

Add a key-entry label, text box and load-from-file button.

<a id="backlogops_gui.key_list_box.load_keys_into"></a>

#### load\_keys\_into

```python
def load_keys_into(win: tk.Misc, text: tk.Text, sink: TextIO) -> None
```

Read a key list file into the text box, reporting failures.

<a id="backlogops_gui.backlog_window"></a>

# backlogops\_gui.backlog\_window

A window that shows one backlog and its releases as two tables.

The window shows the backlog and the releases as two read-only tables and
carries two menus with the actions that can be done to the backlog. The
backlog table fills the window, while the releases table, which has only a
few columns, is kept narrow so its columns are not spread out. The
``Backlog`` menu offers reordering, ready-date estimation, release
planning, key extraction, saving to a file and closing the window; the
``Jira`` menu offers the Jira operations. The operations themselves live
in :mod:`backlogops_gui.backlog_actions`, so they can be tested without a
display.

<a id="backlogops_gui.backlog_window.PROBLEM_MARK"></a>

#### PROBLEM\_MARK

Added to a Jira pop-up title when the listing reports a problem.

<a id="backlogops_gui.backlog_window.current_time"></a>

#### current\_time

```python
def current_time() -> datetime
```

Return the current local time, wrapped so tests can control it.

<a id="backlogops_gui.backlog_window.BacklogSource"></a>

## BacklogSource Objects

```python
@dataclass
class BacklogSource()
```

Where a backlog window's data came from and when it was read.

A window's backlog is read from a file, from Jira, or is the built-in
demonstration backlog. ``read_time`` is the time of the most recent
read and is refreshed when the backlog is read again. Fields that do
not apply to the ``kind`` stay None: ``file_name`` and the optional
input ``preset_name`` describe a file source, while ``preset_name``
and ``issue_filter`` describe a Jira source.

<a id="backlogops_gui.backlog_window.JiraHandlers"></a>

## JiraHandlers Objects

```python
@dataclass
class JiraHandlers()
```

The optional Jira menu handlers a backlog window offers.

Each handler runs one Jira operation and calls back with its result, or
is None when that operation is unavailable (no configuration or no Jira
presets), which disables its menu item. Passing the handlers as one
group keeps the window constructor small.

<a id="backlogops_gui.backlog_window.BacklogWindow"></a>

## BacklogWindow Objects

```python
class BacklogWindow()
```

A top-level window showing one backlog and its releases.

<a id="backlogops_gui.backlog_window.BacklogWindow.__init__"></a>

#### \_\_init\_\_

```python
def __init__(
    root: tk.Misc,
    data: BacklogReleases,
    title: str,
    presets: Callable[[], Optional[dict[str, OutputFormatConfig]]],
    teams: Callable[[], Optional[AvailableTeams]],
    sink: TextIO,
    levels: Callable[[], Optional[Levels]] = lambda: None,
    gui_display: Callable[[], GuiDisplayConfig] = GuiDisplayConfig,
    warning: Optional[str] = None,
    jira: Optional[JiraHandlers] = None,
    *,
    def_points: Callable[[], Optional[DefaultStoryPoints]] = lambda: None,
    rt_config: Callable[[], Optional[RemainingTimeConfig]] = lambda: None,
    source: Optional[BacklogSource] = None,
    reload: Optional[Callable[
        [Callable[[BacklogReleases, Optional[str]], None]], None]] = None
) -> None
```

Build the window, its menu, its info region and the two tables.

**Arguments**:

- `root` - The parent window the new window belongs to.
- `data` - The backlog and releases to show.
- `title` - The window title, typically the source file name.
- `presets` - Callable returning the current output presets.
- `teams` - Callable returning the loaded workforce, or None when
  no configuration is loaded.
- `sink` - Stream that receives low-level write diagnostics.
- `levels` - Callable returning the configured levels, or None for
  the default levels.
- `gui_display` - Callable returning the GUI display configuration,
  which decides the level display, whether a column that is
  empty on every row is left out, and the per-table column
  renaming for the tables.
- `warning` - Warning text to show over the tables. When present,
  backlog operations are disabled and only saving remains.
- `jira` - The Jira menu handlers to offer, or None for none. Each
  handler is None when its operation is unavailable, which
  disables its menu item.
- `def_points` - Callable returning what the configuration works an
  unestimated backlog item with, or None for none.
- `rt_config` - Callable returning the remaining time configuration,
  or None for none. Whether it enables remaining time
  estimates decides whether an empty remaining time column
  is kept when empty columns are not left out anyway, and
  whether the ready date can be estimated from remaining
  time.
- `source` - Where the data came from and when it was read. When
  given, an information region is shown at the top of the
  window; when None no information region is shown.
- `reload` - Callback that re-reads the same source and delivers the
  fresh data and any warning to the given apply callback. When
  given, a "Read again" button is offered; None disables it.

<a id="backlogops_gui.backlog_window.BacklogWindow._rt_enabled"></a>

#### \_rt\_enabled

```python
def _rt_enabled() -> bool
```

Return whether remaining time estimates are enabled.

<a id="backlogops_gui.backlog_window.BacklogWindow._report_error"></a>

#### \_report\_error

```python
def _report_error(title: str, message: str) -> None
```

Show an error message over this backlog window.

<a id="backlogops_gui.backlog_window.BacklogWindow._report_info"></a>

#### \_report\_info

```python
def _report_info(title: str, message: str) -> None
```

Show an informational message over this backlog window.

<a id="backlogops_gui.backlog_window.BacklogWindow._build_tables"></a>

#### \_build\_tables

```python
def _build_tables() -> None
```

Build the backlog and releases tables from the current data.

<a id="backlogops_gui.backlog_window.BacklogWindow._refresh_tables"></a>

#### \_refresh\_tables

```python
def _refresh_tables() -> None
```

Rebuild the tables after the backlog data has changed.

<a id="backlogops_gui.backlog_window.BacklogWindow._changed_refresh"></a>

#### \_changed\_refresh

```python
def _changed_refresh() -> None
```

Mark the backlog modified and rebuild the tables.

<a id="backlogops_gui.backlog_window.BacklogWindow._render_warning"></a>

#### \_render\_warning

```python
def _render_warning() -> None
```

Show or clear the highly visible restricted-data warning.

<a id="backlogops_gui.backlog_window.BacklogWindow._add_info"></a>

#### \_add\_info

```python
def _add_info() -> None
```

Add the source information region at the top of the window.

<a id="backlogops_gui.backlog_window.BacklogWindow._time_text"></a>

#### \_time\_text

```python
def _time_text() -> str
```

Return the 'read from … at …' line for the info region.

<a id="backlogops_gui.backlog_window.BacklogWindow._detail_text"></a>

#### \_detail\_text

```python
def _detail_text() -> str
```

Return the file or filter detail line, empty for the demo.

<a id="backlogops_gui.backlog_window.BacklogWindow._file_detail"></a>

#### \_file\_detail

```python
def _file_detail() -> str
```

Return the file-name detail, naming the preset when present.

<a id="backlogops_gui.backlog_window.BacklogWindow._mark_text"></a>

#### \_mark\_text

```python
def _mark_text() -> str
```

Return the modified marker text, empty when unmodified.

<a id="backlogops_gui.backlog_window.BacklogWindow._set_modified"></a>

#### \_set\_modified

```python
def _set_modified(modified: bool) -> None
```

Set the modified flag and update the info-region marker.

<a id="backlogops_gui.backlog_window.BacklogWindow._read_again"></a>

#### \_read\_again

```python
def _read_again() -> None
```

Re-read from the same source, confirming loss of any changes.

<a id="backlogops_gui.backlog_window.BacklogWindow._confirm_discard"></a>

#### \_confirm\_discard

```python
def _confirm_discard() -> bool
```

Ask whether to discard in-window changes before re-reading.

<a id="backlogops_gui.backlog_window.BacklogWindow._apply_reloaded"></a>

#### \_apply\_reloaded

```python
def _apply_reloaded(data: BacklogReleases, warning: Optional[str]) -> None
```

Replace the shown data after a re-read and refresh the window.

<a id="backlogops_gui.backlog_window.BacklogWindow._rebuild_body"></a>

#### \_rebuild\_body

```python
def _rebuild_body(was_restricted: bool) -> None
```

Rebuild the warning, menu and tables after a re-read.

<a id="backlogops_gui.backlog_window.BacklogWindow._add_menu"></a>

#### \_add\_menu

```python
def _add_menu() -> None
```

Add the backlog and Jira menus with the action, save and close.

<a id="backlogops_gui.backlog_window.BacklogWindow._add_actions"></a>

#### \_add\_actions

```python
def _add_actions(menu: tk.Menu) -> None
```

Add the backlog operation items to the menu.

<a id="backlogops_gui.backlog_window.BacklogWindow._add_jira_actions"></a>

#### \_add\_jira\_actions

```python
def _add_jira_actions(menu: tk.Menu) -> None
```

Add the Jira operation items to the menu.

<a id="backlogops_gui.backlog_window.BacklogWindow._add_table"></a>

#### \_add\_table

```python
def _add_table(heading: str, columns: list[str], rows: list[list[ValueFmt]],
               narrow: bool) -> tk.Widget
```

Add one labeled, scrollable table and return its frame.

The narrow table keeps its few columns at a fixed width and does
not take the spare space, so it stays clearly narrower than the
backlog table. A horizontal scrollbar appears only while the
columns are wider than the window.

<a id="backlogops_gui.backlog_window.BacklogWindow._scroll_tree"></a>

#### \_scroll\_tree

```python
@staticmethod
def _scroll_tree(frame: tk.LabelFrame, tree: ttk.Treeview) -> None
```

Grid the tree with a vertical and auto-hiding x-scrollbar.

<a id="backlogops_gui.backlog_window.BacklogWindow._make_tree"></a>

#### \_make\_tree

```python
@staticmethod
def _make_tree(frame: tk.Misc, columns: list[str], rows: list[list[ValueFmt]],
               narrow: bool) -> ttk.Treeview
```

Build the Treeview, keeping a narrow table from stretching.

<a id="backlogops_gui.backlog_window.BacklogWindow._save"></a>

#### \_save

```python
def _save() -> None
```

Save the backlog, clearing the mark when the source is rewritten.

<a id="backlogops_gui.backlog_window.BacklogWindow._saved_to_source"></a>

#### \_saved\_to\_source

```python
def _saved_to_source(path: str) -> bool
```

Return whether a save path is the file the data was read from.

<a id="backlogops_gui.backlog_window.BacklogWindow._order_by_keys"></a>

#### \_order\_by\_keys

```python
def _order_by_keys() -> None
```

Order the backlog by leading keys and refresh the tables.

<a id="backlogops_gui.backlog_window.BacklogWindow._order_by_deps"></a>

#### \_order\_by\_deps

```python
def _order_by_deps() -> None
```

Order the backlog by dependencies and refresh the tables.

<a id="backlogops_gui.backlog_window.BacklogWindow._order_by_release"></a>

#### \_order\_by\_release

```python
def _order_by_release() -> None
```

Order the backlog by release order and refresh the tables.

<a id="backlogops_gui.backlog_window.BacklogWindow._estimate_date"></a>

#### \_estimate\_date

```python
def _estimate_date() -> None
```

Estimate the ready dates and refresh the tables.

<a id="backlogops_gui.backlog_window.BacklogWindow._estimate_rt_date"></a>

#### \_estimate\_rt\_date

```python
def _estimate_rt_date() -> None
```

Estimate the ready dates from remaining time and refresh.

<a id="backlogops_gui.backlog_window.BacklogWindow._set_plan"></a>

#### \_set\_plan

```python
def _set_plan() -> None
```

Copy the estimated dates to the planned dates and refresh.

<a id="backlogops_gui.backlog_window.BacklogWindow._adjust_content"></a>

#### \_adjust\_content

```python
def _adjust_content() -> None
```

Adjust the release content to the estimate and refresh.

<a id="backlogops_gui.backlog_window.BacklogWindow._plan_dates"></a>

#### \_plan\_dates

```python
def _plan_dates() -> None
```

Set planned release dates from the estimate and refresh.

<a id="backlogops_gui.backlog_window.BacklogWindow._order_dates"></a>

#### \_order\_dates

```python
def _order_dates() -> None
```

Order the releases by date and refresh the tables.

<a id="backlogops_gui.backlog_window.BacklogWindow._extract_keys"></a>

#### \_extract\_keys

```python
def _extract_keys() -> None
```

Extract backlog keys at chosen levels to a key list file.

<a id="backlogops_gui.backlog_window.BacklogWindow._jira_add"></a>

#### \_jira\_add

```python
def _jira_add() -> None
```

Add the shown backlog to Jira, adjusting the view on success.

<a id="backlogops_gui.backlog_window.BacklogWindow._on_jira_added"></a>

#### \_on\_jira\_added

```python
def _on_jira_added(result: AddedToJira) -> None
```

Rekey the shown backlog and show the add outcome listing.

<a id="backlogops_gui.backlog_window.BacklogWindow._show_add_report"></a>

#### \_show\_add\_report

```python
def _show_add_report(text: str) -> None
```

Show the add result text in a copy-pasteable pop-up.

<a id="backlogops_gui.backlog_window.BacklogWindow._show_jira_report"></a>

#### \_show\_jira\_report

```python
def _show_jira_report(title: str, text: str) -> None
```

Show a Jira result listing, marking a title with problems.

A listing reporting something that did not happen gets a marked
title, so the user sees that not everything succeeded even when
the pop-up shows only its first lines or the log is hidden behind
another window.

<a id="backlogops_gui.backlog_window.BacklogWindow._releases_add"></a>

#### \_releases\_add

```python
def _releases_add() -> None
```

Add the shown releases to Jira and show the result lists.

<a id="backlogops_gui.backlog_window.BacklogWindow._on_releases_added"></a>

#### \_on\_releases\_added

```python
def _on_releases_added(result: AddedReleasesToJira) -> None
```

Show the added, present and failed release lists.

A release name never changes, so the shown releases already match
what was added and no rebuild of the tables is needed.

<a id="backlogops_gui.backlog_window.BacklogWindow._releases_update"></a>

#### \_releases\_update

```python
def _releases_update() -> None
```

Update the shown releases in Jira and show the result lists.

<a id="backlogops_gui.backlog_window.BacklogWindow._on_releases_updated"></a>

#### \_on\_releases\_updated

```python
def _on_releases_updated(result: UpdatedReleasesInJira) -> None
```

Show the update outcome per release in a pop-up.

The lists are the updated, already-correct, ignored, added and
failed releases. An update changes only the Jira versions, not the
shown releases, so no rebuild of the tables is needed.

<a id="backlogops_gui.backlog_window.BacklogWindow._backlog_update"></a>

#### \_backlog\_update

```python
def _backlog_update() -> None
```

Update the shown backlog in Jira and show the result lists.

<a id="backlogops_gui.backlog_window.BacklogWindow._on_backlog_updated"></a>

#### \_on\_backlog\_updated

```python
def _on_backlog_updated(result: UpdatedBacklogInJira) -> None
```

Rekey any added items, refresh the view and show the outcome.

Only items added under the ``ADD`` policy took new Jira keys, so the
shown backlog is rekeyed for them, the tables are rebuilt, and the
update outcome is shown in a copy-pasteable pop-up.

<a id="backlogops_gui.backlog_window.BacklogWindow._show_update_report"></a>

#### \_show\_update\_report

```python
def _show_update_report(text: str) -> None
```

Show the backlog update result text in a copy-pasteable pop-up.

<a id="backlogops_gui.backlog_window.BacklogWindow._rank_jira"></a>

#### \_rank\_jira

```python
def _rank_jira() -> None
```

Move chosen issues in the Jira rank order and show the result.

<a id="backlogops_gui.backlog_window.BacklogWindow._on_ranked"></a>

#### \_on\_ranked

```python
def _on_ranked(result: RankedInJira) -> None
```

Show the ranked and skipped keys in a copy-pasteable pop-up.

Ranking changes only the Jira rank of issues, not the shown
backlog, so no rebuild of the tables is needed.

<a id="backlogops_gui.backlog_window.BacklogWindow._releases_order"></a>

#### \_releases\_order

```python
def _releases_order() -> None
```

Order the releases in Jira and show the result lists.

<a id="backlogops_gui.backlog_window.BacklogWindow._on_releases_ordered"></a>

#### \_on\_releases\_ordered

```python
def _on_releases_ordered(result: OrderedReleasesInJira) -> None
```

Show the ordered and skipped release names in a pop-up.

Ordering changes only the Jira version order, not the shown
releases, so no rebuild of the tables is needed.

<a id="backlogops_gui.backlog_window.BacklogWindow._releases_rename"></a>

#### \_releases\_rename

```python
def _releases_rename() -> None
```

Rename the shown releases in Jira and show the result lists.

<a id="backlogops_gui.backlog_window.BacklogWindow._on_releases_renamed"></a>

#### \_on\_releases\_renamed

```python
def _on_releases_renamed(result: RenamedReleasesInJira) -> None
```

Show the rename outcome per release in a pop-up.

Renaming changes only the Jira version names, not the shown
releases, so no rebuild of the tables is needed.

<a id="backlogops_gui.blog_version_reporter"></a>

# backlogops\_gui.blog\_version\_reporter

Version reporter for the backlogops_gui package.

<a id="backlogops_gui.blog_version_reporter.BloGuiVersionReporter"></a>

## BloGuiVersionReporter Objects

```python
class BloGuiVersionReporter(BloVersionReporter)
```

Version reporter for the backlogops_gui package.

<a id="backlogops_gui.blog_version_reporter.BloGuiVersionReporter.package_names"></a>

#### package\_names

```python
@override
def package_names() -> list[str]
```

Return the package names that this package reports.

<a id="backlogops_gui.blog_version_reporter.BloGuiVersionReporter.get_main_package_name"></a>

#### get\_main\_package\_name

```python
@override
@classmethod
def get_main_package_name(cls) -> str
```

Return the name of the main package.

<a id="backlogops_gui.modal_dialog"></a>

# backlogops\_gui.modal\_dialog

Base for the small modal option dialogs of the application.

A modal option dialog is a top-level window with an OK and a Cancel
button. :class:`ModalDialog` builds the window and its close handler, adds
the two buttons, focuses the first input and waits for the window to
close. A subclass builds its own inputs and overrides :meth:`_confirm` to
store the entered values before the window closes.

<a id="backlogops_gui.modal_dialog.ModalDialog"></a>

## ModalDialog Objects

```python
class ModalDialog()
```

Base for small modal dialogs with OK and Cancel buttons.

<a id="backlogops_gui.modal_dialog.ModalDialog.__init__"></a>

#### \_\_init\_\_

```python
def __init__(parent: tk.Misc, title: str) -> None
```

Create the modal top-level window and its close handler.

<a id="backlogops_gui.modal_dialog.ModalDialog._show"></a>

#### \_show

```python
def _show() -> None
```

Add buttons, focus the first input and wait for the close.

<a id="backlogops_gui.modal_dialog.ModalDialog._add_buttons"></a>

#### \_add\_buttons

```python
def _add_buttons() -> None
```

Add the confirm and cancel buttons.

<a id="backlogops_gui.modal_dialog.ModalDialog._confirm"></a>

#### \_confirm

```python
def _confirm() -> None
```

Close the dialog; subclasses override to store their values.

<a id="backlogops_gui.modal_dialog.ModalDialog._cancel"></a>

#### \_cancel

```python
def _cancel() -> None
```

Mark the dialog cancelled and close it.

<a id="backlogops_gui.jira_order"></a>

# backlogops\_gui.jira\_order

Order the releases in Jira.

The orderer offers a handler that asks for a preset and an order source, then
reorders the Jira versions on a worker thread and hands the result back to the
GUI thread. It is available only when a configuration with Jira presets is
loaded. The order source is the release date, the order of the releases shown
in the window, or a list of names entered in the dialog.

<a id="backlogops_gui.jira_order.JiraOrderer"></a>

## JiraOrderer Objects

```python
class JiraOrderer(JiraAction)
```

Orders the releases in Jira by date, window order or a name list.

<a id="backlogops_gui.jira_order.JiraOrderer.order_action"></a>

#### order\_action

```python
def order_action() -> Optional[Callable[
    [BacklogReleases, Callable[[OrderedReleasesInJira], None]], None]]
```

Return the order-releases handler, or None when unavailable.

<a id="backlogops_gui.jira_order.JiraOrderer._order"></a>

#### \_order

```python
def _order(data: BacklogReleases, on_done: Callable[[OrderedReleasesInJira],
                                                    None]) -> None
```

Ask for a preset and order source, then order in Jira.

<a id="backlogops_gui.jira_order.JiraOrderer._wanted_names"></a>

#### \_wanted\_names

```python
def _wanted_names(options: JiraOrderOptions,
                  data: BacklogReleases) -> list[str]
```

Return the wanted order of names for a by-name order source.

<a id="backlogops_gui.jira_order.JiraOrderer._order_worker"></a>

#### \_order\_worker

```python
def _order_worker(options: JiraOrderOptions, data: BacklogReleases,
                  on_done: Callable[[OrderedReleasesInJira], None]) -> None
```

Order the releases on a worker and schedule the GUI update.

<a id="backlogops_gui.python_version"></a>

# backlogops\_gui.python\_version

Python version support check for the backlog operations GUI.

<a id="backlogops_gui.python_version.check_python_version"></a>

#### check\_python\_version

```python
def check_python_version(
        reporter: Optional[BloVersionReporter] = None) -> Optional[str]
```

Return a warning when the running Python version is unsupported.

The version reporter writes an explanation and upgrade instructions
only when the running Python version is no longer supported by the
application, and writes nothing otherwise. Its output is captured so
it can be shown in the main window instead of on standard output.

**Arguments**:

- `reporter` - The reporter to query, or None to use the GUI reporter.
  

**Returns**:

  The captured warning text, or None when Python is still supported.

<a id="backlogops_gui.log_buffer"></a>

# backlogops\_gui.log\_buffer

A bounded text sink that keeps the most recent log lines.

The graphical application routes the diagnostics that the library would
write to ``stderr`` into a log buffer instead of discarding them, so the
most recent lines can be shown in the main window. The buffer keeps only a
bounded number of the latest lines, so a long-running session cannot
exhaust memory.

<a id="backlogops_gui.log_buffer.LogBuffer"></a>

## LogBuffer Objects

```python
class LogBuffer(io.StringIO)
```

A text sink keeping only the most recent written lines.

<a id="backlogops_gui.log_buffer.LogBuffer.__init__"></a>

#### \_\_init\_\_

```python
def __init__(max_lines: int = DEFAULT_MAX_LINES) -> None
```

Create an empty buffer keeping at most ``max_lines`` lines.

<a id="backlogops_gui.log_buffer.LogBuffer.write"></a>

#### write

```python
@override
def write(s: str) -> int
```

Append text, keeping only the most recent completed lines.

The text is split on newlines; completed lines join the bounded
store and any text after the last newline is kept as the pending
last line. Nothing is stored in the underlying string buffer, so
memory stays bounded regardless of how much is written.

<a id="backlogops_gui.log_buffer.LogBuffer.text"></a>

#### text

```python
def text() -> str
```

Return the kept lines, including any unfinished last line.

<a id="backlogops_gui.jira_write"></a>

# backlogops\_gui.jira\_write

Add a shown backlog and its releases to Jira.

The writer offers a handler for adding the shown backlog and a handler for
adding the shown releases, each available only when a configuration with
Jira presets is loaded. A handler asks for a Jira preset, whether to
skip items whose key already exists (releases are skipped by name) and,
for the backlog, an optional rank anchor, then adds on a worker thread
and hands the result back to the GUI thread.

<a id="backlogops_gui.jira_write.JiraWriter"></a>

## JiraWriter Objects

```python
class JiraWriter(JiraAction)
```

Adds a shown backlog and its releases to Jira.

<a id="backlogops_gui.jira_write.JiraWriter.backlog_action"></a>

#### backlog\_action

```python
def backlog_action() -> Optional[Callable[
    [BacklogReleases, Callable[[AddedToJira], None]], None]]
```

Return the add-backlog handler, or None when it is unavailable.

<a id="backlogops_gui.jira_write.JiraWriter.releases_action"></a>

#### releases\_action

```python
def releases_action() -> Optional[Callable[
    [BacklogReleases, Callable[[AddedReleasesToJira], None]], None]]
```

Return the add-releases handler, or None when unavailable.

<a id="backlogops_gui.jira_write.JiraWriter._ask_backlog"></a>

#### \_ask\_backlog

```python
def _ask_backlog() -> Optional[JiraWriteOptions]
```

Ask for the preset, skip-existing choice and rank anchor.

<a id="backlogops_gui.jira_write.JiraWriter._ask_releases"></a>

#### \_ask\_releases

```python
def _ask_releases() -> Optional[JiraReleaseWriteOptions]
```

Ask for the release preset and skip-existing choice.

<a id="backlogops_gui.jira_write.JiraWriter._add_backlog"></a>

#### \_add\_backlog

```python
def _add_backlog(data: BacklogReleases, on_done: Callable[[AddedToJira],
                                                          None]) -> None
```

Ask for a preset and add the shown backlog to Jira.

<a id="backlogops_gui.jira_write.JiraWriter._backlog_worker"></a>

#### \_backlog\_worker

```python
def _backlog_worker(options: JiraWriteOptions, data: BacklogReleases,
                    on_done: Callable[[AddedToJira], None]) -> None
```

Add the backlog on a worker and schedule the GUI update.

<a id="backlogops_gui.jira_write.JiraWriter._add_releases"></a>

#### \_add\_releases

```python
def _add_releases(data: BacklogReleases,
                  on_done: Callable[[AddedReleasesToJira], None]) -> None
```

Ask for a preset and add the shown releases to Jira.

<a id="backlogops_gui.jira_write.JiraWriter._releases_worker"></a>

#### \_releases\_worker

```python
def _releases_worker(options: JiraReleaseWriteOptions, data: BacklogReleases,
                     on_done: Callable[[AddedReleasesToJira], None]) -> None
```

Add the releases on a worker and schedule the GUI update.

<a id="backlogops_gui.backlog_io"></a>

# backlogops\_gui.backlog\_io

Read and write a backlog and releases with format options.

These helpers wrap the library read and write functions and resolve the
format the same way the command line does: an empty value infers the
format from the file name, a value of only letters and digits is a preset
name looked up in the presets of the backlog-ops configuration, and any other
value is the path of a stand-alone format configuration file. Diagnostics
go to the given sink, because a graphical application shows them in a log
view rather than on a console.

<a id="backlogops_gui.backlog_io._sink"></a>

#### \_sink

```python
def _sink(sink: Optional[TextIO]) -> TextIO
```

Return the given diagnostics sink, or a discarding one.

<a id="backlogops_gui.backlog_io.read_backlog"></a>

#### read\_backlog

```python
def read_backlog(
        path: str,
        value: Optional[str],
        presets: Optional[dict[str, InputFormatConfig]],
        sink: Optional[TextIO] = None,
        *,
        levels: Optional[Levels] = None,
        status_map: Optional[dict[str, Status]] = None) -> BacklogReleases
```

Read and validate a backlog and releases from one file.

**Arguments**:

- `path` - The data file to read.
- `value` - The format selection, as documented for the module.
- `presets` - Named input presets, or None when none are configured.
- `sink` - Stream for diagnostics, or None to discard them.
- `levels` - The backlog item levels to honour, or None for the
  default levels.
- `status_map` - The library-wide status input map, or None when absent.
  The resolved input configuration's own status map overrides it
  per name.
  

**Returns**:

  The validated backlog and releases read from the file.

<a id="backlogops_gui.backlog_io.write_backlog"></a>

#### write\_backlog

```python
def write_backlog(data: BacklogReleases,
                  path: str,
                  value: Optional[str],
                  presets: Optional[dict[str, OutputFormatConfig]],
                  releases_first: bool,
                  sink: Optional[TextIO] = None,
                  levels: Optional[Levels] = None,
                  *,
                  use_remaining_time: bool = False) -> None
```

Write a backlog and releases to one file.

**Arguments**:

- `data` - The backlog and releases to write.
- `path` - The data file to create.
- `value` - The format selection, as documented for the module.
- `presets` - Named output presets, or None when none are configured.
- `releases_first` - Whether to write the releases before the backlog.
- `sink` - Stream for diagnostics, or None to discard them.
- `levels` - The levels used to write level names, or None for the
  default levels.
- `use_remaining_time` - Whether remaining time estimates are used, as
  documented for :func:`backlogops.write_backlog_releases`.

<a id="backlogops_gui.table_view"></a>

# backlogops\_gui.table\_view

Build tables of a backlog and its releases with cell formatting.

A backlog and its releases are shown as two tables. The table data and the
cell formatting are derived from the same formatting the file writer uses,
so the on-screen colors match a written spreadsheet: the status cell and the
estimated-ready-date cell are highlighted by the format rules, and the other
cells are left plain. The columns are the union of the field names met in the
rows, kept in first-seen order, and every cell is rendered as text so the
table can show any value type; a decimal number loses the trailing zeros
it does not need, so story points read as ``1`` and ``0.5``. A per-table
column-name map can rename a column or drop it from the display, as the GUI
display configuration decides. A column that is empty on every row may be
left out, as :func:`backlogops.omittable_columns` decides.

<a id="backlogops_gui.table_view._columns"></a>

#### \_columns

```python
def _columns(rows: Sequence[dict[str, ValueFmt]]) -> list[str]
```

Return the column names met in the rows, in first-seen order.

<a id="backlogops_gui.table_view._cell_text"></a>

#### \_cell\_text

```python
def _cell_text(value: Value) -> str
```

Return one cell value rendered as display text.

A decimal number is shown without the trailing zeros it does not
need, so half a story point reads as ``0.5`` and a whole one as
``1`` rather than ``1.0``. A whole number is already written
without a decimal point, and a boolean is not a decimal number in
Python, so both keep their own text. A remaining time is shown as
hours, minutes and seconds, as :func:`backlogops.format_duration`
writes it, never split into days.

<a id="backlogops_gui.table_view._table"></a>

#### \_table

```python
def _table(
    rows: Sequence[dict[str,
                        ValueFmt]]) -> tuple[list[str], list[list[ValueFmt]]]
```

Return the columns and column-aligned formatted rows.

Each row becomes one cell per column, in column order, so a cell that a
row does not have becomes a blank, unformatted cell.

<a id="backlogops_gui.table_view._without_empty"></a>

#### \_without\_empty

```python
def _without_empty(rows: Sequence[dict[str, ValueFmt]], omit_none_column: bool,
                   use_remaining_time: bool) -> list[dict[str, ValueFmt]]
```

Return the rows without the columns left out when empty.

<a id="backlogops_gui.table_view.backlog_table"></a>

#### backlog\_table

```python
def backlog_table(
    data: BacklogReleases,
    levels: Optional[Levels] = None,
    display: LevelDisplay = LevelDisplay.BOTH,
    names: Optional[Mapping[str, Optional[str]]] = None,
    sink: Optional[TextIO] = None,
    *,
    omit_none_column: bool = False,
    use_remaining_time: bool = False
) -> tuple[list[str], list[list[ValueFmt]]]
```

Return the columns and formatted rows for the backlog table.

The level of each item is shown as its number, its name, or both, as
``display`` decides, using ``levels`` to translate a number to a name.
Columns empty on every row are then left out as
:func:`backlogops.omittable_columns` decides from ``omit_none_column``
and ``use_remaining_time``. The ``names`` map finally renames or drops
columns, as documented for :func:`backlogops.apply_column_map`.

<a id="backlogops_gui.table_view.release_table"></a>

#### release\_table

```python
def release_table(
        data: BacklogReleases,
        names: Optional[Mapping[str, Optional[str]]] = None,
        *,
        omit_none_column: bool = False
) -> tuple[list[str], list[list[ValueFmt]]]
```

Return the columns and formatted rows for the releases table.

Columns empty on every row are left out when ``omit_none_column`` is
True. The ``names`` map then renames or drops columns, as documented
for :func:`backlogops.apply_column_map`.

<a id="backlogops_gui.table_view._tag_name"></a>

#### \_tag\_name

```python
def _tag_name(fmt: Fmt) -> str
```

Return a stable tag name identifying one cell format.

<a id="backlogops_gui.table_view._tag_font"></a>

#### \_tag\_font

```python
def _tag_font(tree: ttk.Treeview, fmt: Fmt) -> tuple[str, int, str]
```

Return a font descriptor for the bold and italic of a format.

<a id="backlogops_gui.table_view._ensure_tag"></a>

#### \_ensure\_tag

```python
def _ensure_tag(tree: ttk.Treeview, fmt: Fmt) -> str
```

Configure and return the tag for one non-plain cell format.

<a id="backlogops_gui.table_view._format_cell"></a>

#### \_format\_cell

```python
def _format_cell(tree: ttk.Treeview, item: str, column: str, fmt: Fmt) -> None
```

Color one table cell, leaving plain cells untouched.

<a id="backlogops_gui.table_view.supports_cell_tags"></a>

#### supports\_cell\_tags

```python
def supports_cell_tags(tree: ttk.Treeview) -> bool
```

Return whether this Tk build supports per-cell Treeview tags.

Per-cell tags are a Tk 8.7+ feature. On an older Tk the ``tag cell``
subcommand does not exist, so the probe raises and coloring falls back
to whole-row tags, which Tk has supported for far longer.

<a id="backlogops_gui.table_view._row_format"></a>

#### \_row\_format

```python
def _row_format(row: Sequence[ValueFmt]) -> Fmt
```

Return the first non-plain cell format in a row, else plain.

<a id="backlogops_gui.table_view._color_cells"></a>

#### \_color\_cells

```python
def _color_cells(tree: ttk.Treeview, item: str, columns: Sequence[str],
                 row: Sequence[ValueFmt]) -> None
```

Color each formatted cell of an inserted row separately.

<a id="backlogops_gui.table_view._insert_row"></a>

#### \_insert\_row

```python
def _insert_row(tree: ttk.Treeview, columns: Sequence[str],
                row: Sequence[ValueFmt], cell_tags: bool) -> None
```

Insert one row as text and color it per cell or per row.

With per-cell tags every formatted cell keeps its own color. Without
them the whole row takes the format of its first formatted cell, so an
older Tk still highlights the row instead of failing to build the table.

<a id="backlogops_gui.table_view.make_table"></a>

#### make\_table

```python
def make_table(parent: tk.Misc,
               columns: Sequence[str],
               rows: Sequence[Sequence[ValueFmt]],
               width: int = COLUMN_WIDTH,
               stretch: bool = True) -> ttk.Treeview
```

Create a read-only Treeview showing the given columns and rows.

Each cell is colored by the format rules, so a late estimate or a done
or rejected status appears with the same highlight and font as in a
written spreadsheet. On a Tk too old for per-cell tags the whole row is
colored instead, so the table still builds and shows the highlight. When
``stretch`` is True the columns share the table width; when False each
column keeps ``width`` pixels, so a table with few columns stays narrow
instead of spreading across the whole width.

<a id="backlogops_gui.jira_actions"></a>

# backlogops\_gui.jira\_actions

The Jira operation collaborators of the application.

The Jira menu actions of a backlog window are split across focused
collaborators so each stays focused as the Jira support grows.
:class:`JiraActions` groups them behind one attribute of the application,
so the application talks to ``self.jira.reader``, ``self.jira.writer``,
``self.jira.updater``, ``self.jira.ranker``, ``self.jira.renamer`` and
``self.jira.orderer``.

<a id="backlogops_gui.jira_actions.JiraActions"></a>

## JiraActions Objects

```python
class JiraActions()
```

Groups the Jira read, write, update, rank, rename and order actions.

<a id="backlogops_gui.jira_actions.JiraActions.__init__"></a>

#### \_\_init\_\_

```python
def __init__(app: 'BacklogApp') -> None
```

Create the Jira collaborators for the app.

<a id="backlogops_gui.config_edit"></a>

# backlogops\_gui.config\_edit

Edit a configuration in a window of the application.

The two edit actions of the configuration menu live here.
:func:`edit_config` opens the configuration the application is using, or one
in a file the user picks; :func:`edit_preset_file` opens a stand-alone input
or output preset file, whose direction is detected from the file itself.
What can be edited, what a save writes, and what each member is for all
belong to :mod:`backlogops.config_editing`, so the editor of the terminal
interface shows exactly the same configuration.

These are functions taking the application rather than a collaborator
object, because an editing session keeps nothing between two of them: the
session belongs to the window and everything else is the application's.

The editor is mounted in a :class:`tkinter.Toplevel` this module creates,
rather than started through ``edit_cfg_json_tk.edit``. That entry point
creates a ``tkinter.Tk`` and an event loop of its own, which is for an
application that runs neither yet: a second Tcl interpreter shares nothing
with the first, and a nested loop would not end when the editor window
closed, because Tcl runs its loop while any window of the process lives.
``TkEditorPanel`` is what the library offers for an application that already
runs Tk. It is given the window as its ``area``, so that the window stays
this module's — its title names the file being edited, and the editor
destroys only what it built itself. Its ``parent`` is the other way of
saying this, and it is not used here: the library would then own the window
and name it after the configuration class, and the file being edited is
what a user of this application needs to read there.

The window is not made modal. The editor opens dialogs of its own — a file
chooser for Save as…, one asking for the key of a new entry, a question
before it overwrites a file and a question before it drops unsaved changes
— and a grab held by the editor window would keep their clicks and keys
from reaching them.

<a id="backlogops_gui.config_edit.EDIT_ERRORS"></a>

#### EDIT\_ERRORS

Errors raised when a configuration cannot be opened for editing.

<a id="backlogops_gui.config_edit.EditorWindow"></a>

## EditorWindow Objects

```python
class EditorWindow(NamedTuple)
```

One editor window and the panel running the session inside it.

<a id="backlogops_gui.config_edit.editor_window"></a>

#### editor\_window

```python
def editor_window(app: 'BacklogApp',
                  config: Config,
                  title: str,
                  *,
                  in_file: Optional[PathOrStr] = None,
                  out_file: Optional[PathOrStr] = None) -> EditorWindow
```

Create a window of the application with the editor mounted in it.

Every way out of the editor — its Close button, its key, the close
button of the window and the platform close key — goes through the
editor's own close action, so none of them can drop an unsaved change
without asking. Closing takes the editor off this window, and the
window then goes with it.

**Arguments**:

- `app` - The application, whose window this one belongs to.
- `config` - Configuration object of the class to edit, holding the
  values to start from when there is no input file.
- `title` - Title of the window, saying what is being edited.
- `in_file` - Configuration file to read, or None to edit the values
  that ``config`` holds.
- `out_file` - Configuration file a save writes, or None to write the
  input file. With neither, the editor asks the user for one.
  

**Returns**:

  The window and the panel that the editor runs in.
  

**Raises**:

- `ConfigLoadError` - The input file cannot be opened for editing. The
  window is taken away again before this is raised.

<a id="backlogops_gui.config_edit.edit_in_window"></a>

#### edit\_in\_window

```python
def edit_in_window(app: 'BacklogApp',
                   config: Config,
                   title: str,
                   *,
                   in_file: Optional[PathOrStr] = None,
                   out_file: Optional[PathOrStr] = None) -> EditModel
```

Show one configuration in a window of its own until it is closed.

**Arguments**:

  app, config, title, in_file, out_file: As of :func:`editor_window`.
  

**Returns**:

  The model of the session that has just ended, which says what it
  saved.
  

**Raises**:

- `ConfigLoadError` - The input file cannot be opened for editing.

<a id="backlogops_gui.config_edit.open_editor_window"></a>

#### open\_editor\_window

```python
def open_editor_window(
        app: 'BacklogApp',
        config: Config,
        title: str,
        *,
        in_file: Optional[PathOrStr] = None,
        out_file: Optional[PathOrStr] = None) -> Optional[EditModel]
```

Run one editing session in a window, or report why it cannot run.

**Arguments**:

  app, config, title, in_file, out_file: As of :func:`editor_window`.
  

**Returns**:

  The model of the session that ran, or None when the configuration
  could not be opened for editing, which is then reported.

<a id="backlogops_gui.config_edit.edit_config"></a>

#### edit\_config

```python
def edit_config(app: 'BacklogApp') -> None
```

Edit the configuration in use, or one in a file the user picks.

A configuration the editor saved becomes the active configuration,
whichever of the two was edited, because the user has just said that
those are the values they want. Cancelling any step, and closing the
editor without saving, leaves everything as it was.

<a id="backlogops_gui.config_edit.edit_preset_file"></a>

#### edit\_preset\_file

```python
def edit_preset_file(app: 'BacklogApp') -> None
```

Edit a stand-alone input or output preset file.

The direction of the file is detected from its own contents, so the user
picks a preset file and nothing else. What the editor writes is a file
and not a configuration of the application, so nothing is adopted.

<a id="backlogops_gui.config_edit._edit_in_use"></a>

#### \_edit\_in\_use

```python
def _edit_in_use(app: 'BacklogApp') -> Optional[EditModel]
```

Edit the configuration the application uses, in a window.

A save writes the file the configuration was loaded from, when it came
from one; a configuration that came from the wizard has no file yet and
the editor asks for one before it can save.

<a id="backlogops_gui.config_edit._edit_config_file"></a>

#### \_edit\_config\_file

```python
def _edit_config_file(app: 'BacklogApp') -> Optional[EditModel]
```

Edit a configuration file the user picks, in a window.

<a id="backlogops_gui.config_edit._config_title"></a>

#### \_config\_title

```python
def _config_title(name: Optional[str]) -> str
```

Return the window title, naming the file when the session has one.

<a id="backlogops_gui.config_edit._loaded_file"></a>

#### \_loaded\_file

```python
def _loaded_file(app: 'BacklogApp') -> Optional[str]
```

Return the file the active configuration was loaded from, if any.

The source of a configuration is either a file name or a phrase saying
where else it came from, so only a name that is a file now is a
destination that a save may write.

<a id="backlogops_gui.config_edit._report_failure"></a>

#### \_report\_failure

```python
def _report_failure(app: 'BacklogApp', error: Exception) -> None
```

Log and show why a configuration cannot be opened for editing.

<a id="backlogops_gui.config_edit._adopt_saved"></a>

#### \_adopt\_saved

```python
def _adopt_saved(app: 'BacklogApp', model: EditModel) -> None
```

Make what the editor saved the configuration the application uses.

<a id="backlogops_gui.config_edit._report_saved"></a>

#### \_report\_saved

```python
def _report_saved(app: 'BacklogApp', model: EditModel, title: str) -> None
```

Report what the editor wrote, or that it wrote nothing.

<a id="backlogops_gui.file_choosers"></a>

# backlogops\_gui.file\_choosers

Native file choosers for the backlog operations application.

Each helper opens a native open- or save-file dialog for one purpose and
returns the chosen path, or None when the user cancels. Keeping the
choosers in one module lets the tests drive them by patching a single
``filedialog`` reference.

<a id="backlogops_gui.file_choosers.choose_input_file"></a>

#### choose\_input\_file

```python
def choose_input_file(parent: tk.Misc) -> Optional[str]
```

Ask for an existing backlog file, or None when cancelled.

<a id="backlogops_gui.file_choosers.choose_output_file"></a>

#### choose\_output\_file

```python
def choose_output_file(parent: tk.Misc) -> Optional[str]
```

Ask for a backlog file to create, or None when cancelled.

<a id="backlogops_gui.file_choosers.choose_config_file"></a>

#### choose\_config\_file

```python
def choose_config_file(parent: tk.Misc) -> Optional[str]
```

Ask for a configuration file to create, or None when cancelled.

<a id="backlogops_gui.file_choosers.choose_existing_config"></a>

#### choose\_existing\_config

```python
def choose_existing_config(parent: tk.Misc) -> Optional[str]
```

Ask for an existing configuration file, or None when cancelled.

<a id="backlogops_gui.file_choosers.choose_existing_preset"></a>

#### choose\_existing\_preset

```python
def choose_existing_preset(parent: tk.Misc) -> Optional[str]
```

Ask for an existing preset file to base on, or None when cancelled.

<a id="backlogops_gui.file_choosers.choose_config_to_edit"></a>

#### choose\_config\_to\_edit

```python
def choose_config_to_edit(parent: tk.Misc) -> Optional[str]
```

Ask for an existing configuration file to edit, or None to cancel.

<a id="backlogops_gui.file_choosers.choose_preset_to_edit"></a>

#### choose\_preset\_to\_edit

```python
def choose_preset_to_edit(parent: tk.Misc) -> Optional[str]
```

Ask for an existing preset file to edit, or None when cancelled.

<a id="backlogops_gui.file_choosers.choose_preset_to_migrate"></a>

#### choose\_preset\_to\_migrate

```python
def choose_preset_to_migrate(parent: tk.Misc) -> Optional[str]
```

Ask for an existing preset file to migrate, or None when cancelled.

<a id="backlogops_gui.file_choosers.choose_migrated_preset"></a>

#### choose\_migrated\_preset

```python
def choose_migrated_preset(parent: tk.Misc) -> Optional[str]
```

Ask for a migrated preset file to create, or None when cancelled.

<a id="backlogops_gui.file_choosers.choose_key_list_output"></a>

#### choose\_key\_list\_output

```python
def choose_key_list_output(parent: tk.Misc) -> Optional[str]
```

Ask for a key list file to create, or None when cancelled.

<a id="backlogops_gui.file_choosers.choose_changes_output"></a>

#### choose\_changes\_output

```python
def choose_changes_output(parent: tk.Misc) -> Optional[str]
```

Ask for a changes file to create, or None when cancelled.

