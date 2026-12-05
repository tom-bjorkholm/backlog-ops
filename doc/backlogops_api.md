# Table of Contents

* [backlogops.available\_teams](#backlogops.available_teams)
  * [membership\_fte\_on](#backlogops.available_teams.membership_fte_on)
  * [candidate\_days](#backlogops.available_teams.candidate_days)
  * [check\_person\_capacity](#backlogops.available_teams.check_person_capacity)
  * [AvailableTeams](#backlogops.available_teams.AvailableTeams)
    * [check\_consistency](#backlogops.available_teams.AvailableTeams.check_consistency)
* [backlogops.config\_file\_io](#backlogops.config_file_io)
  * [IN\_PROGRESS\_SUFFIX](#backlogops.config_file_io.IN_PROGRESS_SUFFIX)
  * [CONFIG\_EXTENSION](#backlogops.config_file_io.CONFIG_EXTENSION)
  * [io\_preset\_class](#backlogops.config_file_io.io_preset_class)
  * [read\_io\_preset](#backlogops.config_file_io.read_io_preset)
  * [safe\_write\_config](#backlogops.config_file_io.safe_write_config)
* [backlogops.apply\_format\_rules](#backlogops.apply_format_rules)
  * [format\_backlog](#backlogops.apply_format_rules.format_backlog)
  * [format\_releases](#backlogops.apply_format_rules.format_releases)
* [backlogops.jira\_rank\_by\_keys](#backlogops.jira_rank_by_keys)
  * [JiraKeyError](#backlogops.jira_rank_by_keys.JiraKeyError)
    * [\_\_init\_\_](#backlogops.jira_rank_by_keys.JiraKeyError.__init__)
  * [JiraTooManyLoops](#backlogops.jira_rank_by_keys.JiraTooManyLoops)
    * [\_\_init\_\_](#backlogops.jira_rank_by_keys.JiraTooManyLoops.__init__)
  * [jira\_rank\_by\_keys\_raw](#backlogops.jira_rank_by_keys.jira_rank_by_keys_raw)
* [backlogops.estimate\_rt\_ready\_date](#backlogops.estimate_rt_ready_date)
  * [FeatureDisabled](#backlogops.estimate_rt_ready_date.FeatureDisabled)
  * [estimate\_rt\_ready\_date](#backlogops.estimate_rt_ready_date.estimate_rt_ready_date)
* [backlogops.backlog\_helpers](#backlogops.backlog_helpers)
  * [FORBIDDEN\_KEY\_CHARS](#backlogops.backlog_helpers.FORBIDDEN_KEY_CHARS)
  * [CONTROL\_CHAR\_NAMES](#backlogops.backlog_helpers.CONTROL_CHAR_NAMES)
  * [field\_type\_hints](#backlogops.backlog_helpers.field_type_hints)
  * [is\_mandatory\_field](#backlogops.backlog_helpers.is_mandatory_field)
  * [enum\_class\_of](#backlogops.backlog_helpers.enum_class_of)
  * [is\_union\_type](#backlogops.backlog_helpers.is_union_type)
  * [non\_optional\_type](#backlogops.backlog_helpers.non_optional_type)
  * [accepts\_none](#backlogops.backlog_helpers.accepts_none)
  * [value\_matches\_type](#backlogops.backlog_helpers.value_matches_type)
  * [report\_missing\_field](#backlogops.backlog_helpers.report_missing_field)
  * [report\_wrong\_type](#backlogops.backlog_helpers.report_wrong_type)
  * [report\_bad\_value](#backlogops.backlog_helpers.report_bad_value)
  * [report\_unknown\_reference](#backlogops.backlog_helpers.report_unknown_reference)
  * [check\_field\_types](#backlogops.backlog_helpers.check_field_types)
  * [convert\_to\_enum](#backlogops.backlog_helpers.convert_to_enum)
  * [convert\_to\_date](#backlogops.backlog_helpers.convert_to_date)
  * [convert\_to\_str](#backlogops.backlog_helpers.convert_to_str)
  * [convert\_to\_float](#backlogops.backlog_helpers.convert_to_float)
  * [convert\_to\_duration](#backlogops.backlog_helpers.convert_to_duration)
  * [convert\_field\_value](#backlogops.backlog_helpers.convert_field_value)
  * [is\_extra\_field\_map](#backlogops.backlog_helpers.is_extra_field_map)
  * [extra\_field\_name](#backlogops.backlog_helpers.extra_field_name)
  * [collect\_extra\_values](#backlogops.backlog_helpers.collect_extra_values)
  * [build\_item\_kwargs](#backlogops.backlog_helpers.build_item_kwargs)
  * [construct](#backlogops.backlog_helpers.construct)
  * [check\_key\_syntax](#backlogops.backlog_helpers.check_key_syntax)
  * [check\_label\_syntax](#backlogops.backlog_helpers.check_label_syntax)
  * [find\_cycle](#backlogops.backlog_helpers.find_cycle)
* [backlogops.level\_defaults](#backlogops.level_defaults)
  * [level\_validator](#backlogops.level_defaults.level_validator)
  * [LevelDefault](#backlogops.level_defaults.LevelDefault)
    * [as\_float](#backlogops.level_defaults.LevelDefault.as_float)
  * [LevelDefaults](#backlogops.level_defaults.LevelDefaults)
    * [\_\_init\_\_](#backlogops.level_defaults.LevelDefaults.__init__)
    * [nested\_configs](#backlogops.level_defaults.LevelDefaults.nested_configs)
    * [get\_validation\_plan](#backlogops.level_defaults.LevelDefaults.get_validation_plan)
    * [build\_cache](#backlogops.level_defaults.LevelDefaults.build_cache)
    * [check\_consistency](#backlogops.level_defaults.LevelDefaults.check_consistency)
* [backlogops.key\_list\_io](#backlogops.key_list_io)
  * [TEXT\_EXTENSIONS](#backlogops.key_list_io.TEXT_EXTENSIONS)
  * [KEY\_COLUMN\_NAME](#backlogops.key_list_io.KEY_COLUMN_NAME)
  * [read\_key\_list](#backlogops.key_list_io.read_key_list)
  * [write\_key\_list](#backlogops.key_list_io.write_key_list)
* [backlogops.rename\_list\_io](#backlogops.rename_list_io)
  * [read\_renames](#backlogops.rename_list_io.read_renames)
* [backlogops.person](#backlogops.person)
  * [Person](#backlogops.person.Person)
    * [name](#backlogops.person.Person.name)
    * [exceptions](#backlogops.person.Person.exceptions)
* [backlogops.backlog\_releases](#backlogops.backlog_releases)
  * [BacklogReleases](#backlogops.backlog_releases.BacklogReleases)
    * [add\_to\_releases](#backlogops.backlog_releases.BacklogReleases.add_to_releases)
    * [check\_in\_releases](#backlogops.backlog_releases.BacklogReleases.check_in_releases)
    * [update\_releases](#backlogops.backlog_releases.BacklogReleases.update_releases)
    * [check\_release\_xref](#backlogops.backlog_releases.BacklogReleases.check_release_xref)
    * [check\_consistency](#backlogops.backlog_releases.BacklogReleases.check_consistency)
    * [move\_keys\_first](#backlogops.backlog_releases.BacklogReleases.move_keys_first)
    * [order\_by\_dependencies](#backlogops.backlog_releases.BacklogReleases.order_by_dependencies)
    * [estimate\_ready\_date](#backlogops.backlog_releases.BacklogReleases.estimate_ready_date)
    * [estimate\_rt\_ready\_date](#backlogops.backlog_releases.BacklogReleases.estimate_rt_ready_date)
    * [set\_plan\_from\_estimate](#backlogops.backlog_releases.BacklogReleases.set_plan_from_estimate)
    * [adjust\_release\_content](#backlogops.backlog_releases.BacklogReleases.adjust_release_content)
    * [release\_plan\_on\_estimate](#backlogops.backlog_releases.BacklogReleases.release_plan_on_estimate)
    * [order\_releases\_by\_date](#backlogops.backlog_releases.BacklogReleases.order_releases_by_date)
    * [backlog\_in\_release\_order](#backlogops.backlog_releases.BacklogReleases.backlog_in_release_order)
* [backlogops.default\_story\_points](#backlogops.default_story_points)
  * [DefaultStoryPointLevel](#backlogops.default_story_points.DefaultStoryPointLevel)
    * [as\_float](#backlogops.default_story_points.DefaultStoryPointLevel.as_float)
    * [\_\_init\_\_](#backlogops.default_story_points.DefaultStoryPointLevel.__init__)
    * [get\_validation\_plan](#backlogops.default_story_points.DefaultStoryPointLevel.get_validation_plan)
  * [DefaultStoryPoints](#backlogops.default_story_points.DefaultStoryPoints)
    * [\_\_init\_\_](#backlogops.default_story_points.DefaultStoryPoints.__init__)
    * [get\_default\_story\_points](#backlogops.default_story_points.DefaultStoryPoints.get_default_story_points)
* [backlogops.demo\_backlog](#backlogops.demo_backlog)
  * [get\_demo\_backlog](#backlogops.demo_backlog.get_demo_backlog)
* [backlogops.no\_text\_io](#backlogops.no_text_io)
  * [NoTextIO](#backlogops.no_text_io.NoTextIO)
    * [write](#backlogops.no_text_io.NoTextIO.write)
    * [writelines](#backlogops.no_text_io.NoTextIO.writelines)
    * [flush](#backlogops.no_text_io.NoTextIO.flush)
    * [close](#backlogops.no_text_io.NoTextIO.close)
    * [seek](#backlogops.no_text_io.NoTextIO.seek)
    * [tell](#backlogops.no_text_io.NoTextIO.tell)
    * [truncate](#backlogops.no_text_io.NoTextIO.truncate)
* [backlogops.jira\_write\_status](#backlogops.jira_write_status)
  * [StatusMismatch](#backlogops.jira_write_status.StatusMismatch)
* [backlogops.release\_change\_io](#backlogops.release_change_io)
  * [CONTENT\_HEADER](#backlogops.release_change_io.CONTENT_HEADER)
  * [DATE\_HEADER](#backlogops.release_change_io.DATE_HEADER)
  * [format\_content\_changes](#backlogops.release_change_io.format_content_changes)
  * [format\_date\_changes](#backlogops.release_change_io.format_date_changes)
  * [write\_content\_changes](#backlogops.release_change_io.write_content_changes)
  * [write\_date\_changes](#backlogops.release_change_io.write_date_changes)
* [backlogops.backlog\_ops\_config](#backlogops.backlog_ops_config)
  * [BacklogOpsConfig](#backlogops.backlog_ops_config.BacklogOpsConfig)
    * [\_\_init\_\_](#backlogops.backlog_ops_config.BacklogOpsConfig.__init__)
    * [nested\_configs](#backlogops.backlog_ops_config.BacklogOpsConfig.nested_configs)
    * [get\_validation\_plan](#backlogops.backlog_ops_config.BacklogOpsConfig.get_validation_plan)
    * [serialize\_converters](#backlogops.backlog_ops_config.BacklogOpsConfig.serialize_converters)
    * [check\_consistency](#backlogops.backlog_ops_config.BacklogOpsConfig.check_consistency)
    * [get\_levels](#backlogops.backlog_ops_config.BacklogOpsConfig.get_levels)
    * [get\_status\_input\_map](#backlogops.backlog_ops_config.BacklogOpsConfig.get_status_input_map)
    * [get\_gui\_level\_display](#backlogops.backlog_ops_config.BacklogOpsConfig.get_gui_level_display)
    * [get\_jira\_config](#backlogops.backlog_ops_config.BacklogOpsConfig.get_jira_config)
  * [write\_backlog\_ops\_config](#backlogops.backlog_ops_config.write_backlog_ops_config)
  * [read\_backlog\_ops\_config](#backlogops.backlog_ops_config.read_backlog_ops_config)
  * [get\_backlog\_ops\_config](#backlogops.backlog_ops_config.get_backlog_ops_config)
* [backlogops.name\_list\_io](#backlogops.name_list_io)
  * [read\_name\_list](#backlogops.name_list_io.read_name_list)
* [backlogops.jira\_write\_time](#backlogops.jira_write_time)
  * [TIME\_TRACKING](#backlogops.jira_write_time.TIME_TRACKING)
* [backlogops.jira\_field\_json](#backlogops.jira_field_json)
  * [JiraFieldJson](#backlogops.jira_field_json.JiraFieldJson)
  * [jira\_field\_json](#backlogops.jira_field_json.jira_field_json)
* [backlogops.table\_create](#backlogops.table_create)
  * [allow\_overwrite](#backlogops.table_create.allow_overwrite)
  * [open\_input\_table](#backlogops.table_create.open_input_table)
  * [create\_output\_table](#backlogops.table_create.create_output_table)
* [backlogops.jira\_io\_config](#backlogops.jira_io_config)
  * [JiraType](#backlogops.jira_io_config.JiraType)
  * [TokenStorage](#backlogops.jira_io_config.TokenStorage)
  * [CLEAR\_TOKEN\_WARNING](#backlogops.jira_io_config.CLEAR_TOKEN_WARNING)
  * [JiraAttrType](#backlogops.jira_io_config.JiraAttrType)
  * [JiraAttrPath](#backlogops.jira_io_config.JiraAttrPath)
  * [DEF\_BACKLOG\_COLUMN\_MAP](#backlogops.jira_io_config.DEF_BACKLOG_COLUMN_MAP)
  * [DEF\_RELEASE\_COLUMN\_MAP](#backlogops.jira_io_config.DEF_RELEASE_COLUMN_MAP)
  * [default\_jira\_filter](#backlogops.jira_io_config.default_jira_filter)
  * [JiraConnectConfig](#backlogops.jira_io_config.JiraConnectConfig)
    * [\_\_init\_\_](#backlogops.jira_io_config.JiraConnectConfig.__init__)
    * [parse\_converters](#backlogops.jira_io_config.JiraConnectConfig.parse_converters)
    * [get\_validation\_plan](#backlogops.jira_io_config.JiraConnectConfig.get_validation_plan)
    * [uses\_token\_file](#backlogops.jira_io_config.JiraConnectConfig.uses_token_file)
    * [uses\_encryption](#backlogops.jira_io_config.JiraConnectConfig.uses_encryption)
    * [has\_cached\_token](#backlogops.jira_io_config.JiraConnectConfig.has_cached_token)
    * [get\_token](#backlogops.jira_io_config.JiraConnectConfig.get_token)
    * [set\_token](#backlogops.jira_io_config.JiraConnectConfig.set_token)
  * [JiraPreset](#backlogops.jira_io_config.JiraPreset)
    * [\_\_init\_\_](#backlogops.jira_io_config.JiraPreset.__init__)
    * [get\_validation\_plan](#backlogops.jira_io_config.JiraPreset.get_validation_plan)
    * [write\_backlog\_map\_name](#backlogops.jira_io_config.JiraPreset.write_backlog_map_name)
  * [JiraIOConfig](#backlogops.jira_io_config.JiraIOConfig)
    * [\_\_init\_\_](#backlogops.jira_io_config.JiraIOConfig.__init__)
    * [nested\_configs](#backlogops.jira_io_config.JiraIOConfig.nested_configs)
    * [get\_validation\_plan](#backlogops.jira_io_config.JiraIOConfig.get_validation_plan)
    * [serialize\_converters](#backlogops.jira_io_config.JiraIOConfig.serialize_converters)
    * [check\_consistency](#backlogops.jira_io_config.JiraIOConfig.check_consistency)
    * [get\_preset](#backlogops.jira_io_config.JiraIOConfig.get_preset)
* [backlogops.jira\_order\_releases](#backlogops.jira_order_releases)
  * [OrderedReleasesInJira](#backlogops.jira_order_releases.OrderedReleasesInJira)
  * [order\_releases\_in\_jira](#backlogops.jira_order_releases.order_releases_in_jira)
  * [order\_jira\_rel\_by\_date](#backlogops.jira_order_releases.order_jira_rel_by_date)
  * [format\_order\_result](#backlogops.jira_order_releases.format_order_result)
* [backlogops.use\_story\_points](#backlogops.use_story_points)
  * [find\_keys\_with\_children](#backlogops.use_story_points.find_keys_with_children)
  * [use\_story\_points](#backlogops.use_story_points.use_story_points)
* [backlogops.config\_descriptions](#backlogops.config_descriptions)
  * [EVERY](#backlogops.config_descriptions.EVERY)
  * [prefixed](#backlogops.config_descriptions.prefixed)
  * [WORKFORCE\_DESCRIPTIONS](#backlogops.config_descriptions.WORKFORCE_DESCRIPTIONS)
  * [INPUT\_DESCRIPTIONS](#backlogops.config_descriptions.INPUT_DESCRIPTIONS)
  * [OUTPUT\_DESCRIPTIONS](#backlogops.config_descriptions.OUTPUT_DESCRIPTIONS)
  * [GUI\_DESCRIPTIONS](#backlogops.config_descriptions.GUI_DESCRIPTIONS)
  * [JIRA\_DESCRIPTIONS](#backlogops.config_descriptions.JIRA_DESCRIPTIONS)
  * [CONFIG\_DESCRIPTIONS](#backlogops.config_descriptions.CONFIG_DESCRIPTIONS)
* [backlogops.team](#backlogops.team)
  * [FOCUS\_FACTOR\_RANGE](#backlogops.team.FOCUS_FACTOR_RANGE)
  * [DEFAULT\_VELOCITY](#backlogops.team.DEFAULT_VELOCITY)
  * [check\_focus\_factor](#backlogops.team.check_focus_factor)
  * [FteException](#backlogops.team.FteException)
    * [check\_consistency](#backlogops.team.FteException.check_consistency)
  * [Membership](#backlogops.team.Membership)
    * [check\_consistency](#backlogops.team.Membership.check_consistency)
  * [Team](#backlogops.team.Team)
    * [check\_consistency](#backlogops.team.Team.check_consistency)
* [backlogops.backlog](#backlogops.backlog)
  * [DEPENDENCY\_FIELDS](#backlogops.backlog.DEPENDENCY_FIELDS)
  * [Status](#backlogops.backlog.Status)
  * [FINISHED\_STATUSES](#backlogops.backlog.FINISHED_STATUSES)
  * [BacklogItem](#backlogops.backlog.BacklogItem)
    * [to\_dict](#backlogops.backlog.BacklogItem.to_dict)
    * [check\_consistency](#backlogops.backlog.BacklogItem.check_consistency)
  * [prepare\_item\_data](#backlogops.backlog.prepare_item_data)
  * [get\_backlog\_item](#backlogops.backlog.get_backlog_item)
  * [get\_backlog](#backlogops.backlog.get_backlog)
  * [check\_unique\_keys](#backlogops.backlog.check_unique_keys)
  * [check\_key\_references](#backlogops.backlog.check_key_references)
  * [event\_start](#backlogops.backlog.event_start)
  * [event\_finish](#backlogops.backlog.event_finish)
  * [item\_dependency\_edges](#backlogops.backlog.item_dependency_edges)
  * [build\_dependency\_graph](#backlogops.backlog.build_dependency_graph)
  * [check\_no\_cycles](#backlogops.backlog.check_no_cycles)
  * [check\_parent\_levels](#backlogops.backlog.check_parent_levels)
  * [check\_backlog\_consistency](#backlogops.backlog.check_backlog_consistency)
* [backlogops.jira\_rename\_releases](#backlogops.jira_rename_releases)
  * [ReleaseRename](#backlogops.jira_rename_releases.ReleaseRename)
  * [FailedRename](#backlogops.jira_rename_releases.FailedRename)
  * [RenamedReleasesInJira](#backlogops.jira_rename_releases.RenamedReleasesInJira)
  * [rename\_releases\_in\_jira](#backlogops.jira_rename_releases.rename_releases_in_jira)
  * [rename\_release\_in\_jira](#backlogops.jira_rename_releases.rename_release_in_jira)
  * [format\_rename\_result](#backlogops.jira_rename_releases.format_rename_result)
* [backlogops.available\_teams\_config](#backlogops.available_teams_config)
  * [FteExceptionConfig](#backlogops.available_teams_config.FteExceptionConfig)
    * [\_\_init\_\_](#backlogops.available_teams_config.FteExceptionConfig.__init__)
    * [get\_validation\_plan](#backlogops.available_teams_config.FteExceptionConfig.get_validation_plan)
    * [serialize\_converters](#backlogops.available_teams_config.FteExceptionConfig.serialize_converters)
  * [ExceptionWorkHoursConfig](#backlogops.available_teams_config.ExceptionWorkHoursConfig)
    * [\_\_init\_\_](#backlogops.available_teams_config.ExceptionWorkHoursConfig.__init__)
    * [get\_validation\_plan](#backlogops.available_teams_config.ExceptionWorkHoursConfig.get_validation_plan)
    * [serialize\_converters](#backlogops.available_teams_config.ExceptionWorkHoursConfig.serialize_converters)
  * [MembershipConfig](#backlogops.available_teams_config.MembershipConfig)
    * [\_\_init\_\_](#backlogops.available_teams_config.MembershipConfig.__init__)
    * [nested\_configs](#backlogops.available_teams_config.MembershipConfig.nested_configs)
    * [get\_validation\_plan](#backlogops.available_teams_config.MembershipConfig.get_validation_plan)
    * [serialize\_converters](#backlogops.available_teams_config.MembershipConfig.serialize_converters)
  * [TeamConfig](#backlogops.available_teams_config.TeamConfig)
    * [\_\_init\_\_](#backlogops.available_teams_config.TeamConfig.__init__)
    * [nested\_configs](#backlogops.available_teams_config.TeamConfig.nested_configs)
    * [get\_validation\_plan](#backlogops.available_teams_config.TeamConfig.get_validation_plan)
  * [PersonConfig](#backlogops.available_teams_config.PersonConfig)
    * [\_\_init\_\_](#backlogops.available_teams_config.PersonConfig.__init__)
    * [nested\_configs](#backlogops.available_teams_config.PersonConfig.nested_configs)
    * [get\_validation\_plan](#backlogops.available_teams_config.PersonConfig.get_validation_plan)
  * [CompanyWorkHoursConfig](#backlogops.available_teams_config.CompanyWorkHoursConfig)
    * [\_\_init\_\_](#backlogops.available_teams_config.CompanyWorkHoursConfig.__init__)
    * [nested\_configs](#backlogops.available_teams_config.CompanyWorkHoursConfig.nested_configs)
    * [get\_validation\_plan](#backlogops.available_teams_config.CompanyWorkHoursConfig.get_validation_plan)
    * [serialize\_converters](#backlogops.available_teams_config.CompanyWorkHoursConfig.serialize_converters)
  * [AvailableTeamsConfig](#backlogops.available_teams_config.AvailableTeamsConfig)
    * [\_\_init\_\_](#backlogops.available_teams_config.AvailableTeamsConfig.__init__)
    * [nested\_configs](#backlogops.available_teams_config.AvailableTeamsConfig.nested_configs)
    * [get\_validation\_plan](#backlogops.available_teams_config.AvailableTeamsConfig.get_validation_plan)
  * [write\_available\_teams](#backlogops.available_teams_config.write_available_teams)
  * [read\_available\_teams](#backlogops.available_teams_config.read_available_teams)
* [backlogops.release\_backlog\_updates](#backlogops.release_backlog_updates)
  * [ReleaseChange](#backlogops.release_backlog_updates.ReleaseChange)
  * [BacklogReleaseChange](#backlogops.release_backlog_updates.BacklogReleaseChange)
  * [ReleaseDateChange](#backlogops.release_backlog_updates.ReleaseDateChange)
  * [ReleasesAndDateChanges](#backlogops.release_backlog_updates.ReleasesAndDateChanges)
  * [estimate\_release\_dates](#backlogops.release_backlog_updates.estimate_release_dates)
  * [release\_plan\_on\_estimate](#backlogops.release_backlog_updates.release_plan_on_estimate)
  * [adjust\_release\_content](#backlogops.release_backlog_updates.adjust_release_content)
* [backlogops.jira\_search](#backlogops.jira_search)
  * [search\_all\_issues](#backlogops.jira_search.search_all_issues)
* [backlogops.releases](#backlogops.releases)
  * [Release](#backlogops.releases.Release)
    * [check\_consistency](#backlogops.releases.Release.check_consistency)
  * [report\_unknown\_keys](#backlogops.releases.report_unknown_keys)
  * [get\_release](#backlogops.releases.get_release)
  * [get\_releases](#backlogops.releases.get_releases)
  * [check\_releases](#backlogops.releases.check_releases)
  * [order\_releases\_by\_date](#backlogops.releases.order_releases_by_date)
* [backlogops.duration\_text](#backlogops.duration_text)
  * [parse\_duration](#backlogops.duration_text.parse_duration)
  * [format\_duration](#backlogops.duration_text.format_duration)
* [backlogops.jira\_read](#backlogops.jira_read)
  * [is\_appendable\_jira\_field](#backlogops.jira_read.is_appendable_jira_field)
  * [build\_backlog\_releases](#backlogops.jira_read.build_backlog_releases)
  * [resolve\_jql](#backlogops.jira_read.resolve_jql)
  * [read\_backlog\_from\_jira](#backlogops.jira_read.read_backlog_from_jira)
  * [read\_jira\_from\_config](#backlogops.jira_read.read_jira_from_config)
* [backlogops.table\_rows](#backlogops.table_rows)
  * [BACKLOG\_FIELDS](#backlogops.table_rows.BACKLOG_FIELDS)
  * [RELEASE\_FIELDS](#backlogops.table_rows.RELEASE_FIELDS)
  * [LEVEL\_COLUMN](#backlogops.table_rows.LEVEL_COLUMN)
  * [LEVEL\_NAME\_COLUMN](#backlogops.table_rows.LEVEL_NAME_COLUMN)
  * [REMAINING\_TIME\_COLUMN](#backlogops.table_rows.REMAINING_TIME_COLUMN)
  * [apply\_column\_map](#backlogops.table_rows.apply_column_map)
  * [map\_column\_order](#backlogops.table_rows.map_column_order)
  * [omittable\_columns](#backlogops.table_rows.omittable_columns)
  * [drop\_empty\_columns](#backlogops.table_rows.drop_empty_columns)
  * [item\_to\_row](#backlogops.table_rows.item_to_row)
  * [release\_to\_row](#backlogops.table_rows.release_to_row)
  * [row\_to\_item](#backlogops.table_rows.row_to_item)
  * [row\_to\_release](#backlogops.table_rows.row_to_release)
  * [display\_level\_order](#backlogops.table_rows.display_level_order)
  * [display\_level\_rows](#backlogops.table_rows.display_level_rows)
  * [fold\_level\_name](#backlogops.table_rows.fold_level_name)
* [backlogops.jira\_update\_backlog](#backlogops.jira_update_backlog)
  * [LinkUpdate](#backlogops.jira_update_backlog.LinkUpdate)
  * [UpdatedBacklogInJira](#backlogops.jira_update_backlog.UpdatedBacklogInJira)
  * [update\_backlog\_in\_jira](#backlogops.jira_update_backlog.update_backlog_in_jira)
  * [updatable\_backlog\_fields](#backlogops.jira_update_backlog.updatable_backlog_fields)
  * [format\_backlog\_updates](#backlogops.jira_update_backlog.format_backlog_updates)
* [backlogops.jira\_rank\_move\_keys](#backlogops.jira_rank_move_keys)
  * [RankedInJira](#backlogops.jira_rank_move_keys.RankedInJira)
  * [jira\_rank\_move\_keys](#backlogops.jira_rank_move_keys.jira_rank_move_keys)
  * [format\_rank\_result](#backlogops.jira_rank_move_keys.format_rank_result)
* [backlogops.jira\_write\_format](#backlogops.jira_write_format)
  * [report\_has\_problems](#backlogops.jira_write_format.report_has_problems)
  * [format\_add\_result](#backlogops.jira_write_format.format_add_result)
* [backlogops.ready\_date\_schedule](#backlogops.ready_date_schedule)
  * [team\_hours](#backlogops.ready_date_schedule.team_hours)
  * [WorkModel](#backlogops.ready_date_schedule.WorkModel)
  * [schedule\_ready\_dates](#backlogops.ready_date_schedule.schedule_ready_dates)
* [backlogops.remaining\_time\_config](#backlogops.remaining_time_config)
  * [DefaultRemainingTimeLevel](#backlogops.remaining_time_config.DefaultRemainingTimeLevel)
    * [\_\_init\_\_](#backlogops.remaining_time_config.DefaultRemainingTimeLevel.__init__)
    * [as\_float](#backlogops.remaining_time_config.DefaultRemainingTimeLevel.as_float)
    * [get\_validation\_plan](#backlogops.remaining_time_config.DefaultRemainingTimeLevel.get_validation_plan)
    * [serialize\_converters](#backlogops.remaining_time_config.DefaultRemainingTimeLevel.serialize_converters)
  * [RemainingTimeConfig](#backlogops.remaining_time_config.RemainingTimeConfig)
    * [\_\_init\_\_](#backlogops.remaining_time_config.RemainingTimeConfig.__init__)
    * [get\_validation\_plan](#backlogops.remaining_time_config.RemainingTimeConfig.get_validation_plan)
    * [check\_consistency](#backlogops.remaining_time_config.RemainingTimeConfig.check_consistency)
    * [get\_default\_time](#backlogops.remaining_time_config.RemainingTimeConfig.get_default_time)
* [backlogops.io\_config](#backlogops.io_config)
  * [EXTENSION\_FORMATS](#backlogops.io_config.EXTENSION_FORMATS)
  * [PRESET\_NAME\_RE](#backlogops.io_config.PRESET_NAME_RE)
  * [parse\_status\_input\_map](#backlogops.io_config.parse_status_input_map)
  * [InputFormatConfig](#backlogops.io_config.InputFormatConfig)
    * [\_\_init\_\_](#backlogops.io_config.InputFormatConfig.__init__)
    * [get\_validation\_plan](#backlogops.io_config.InputFormatConfig.get_validation_plan)
  * [OutputFormatConfig](#backlogops.io_config.OutputFormatConfig)
    * [\_\_init\_\_](#backlogops.io_config.OutputFormatConfig.__init__)
    * [parse\_converters](#backlogops.io_config.OutputFormatConfig.parse_converters)
    * [get\_validation\_plan](#backlogops.io_config.OutputFormatConfig.get_validation_plan)
  * [make\_input\_config](#backlogops.io_config.make_input_config)
  * [make\_output\_config](#backlogops.io_config.make_output_config)
  * [GuiDisplayConfig](#backlogops.io_config.GuiDisplayConfig)
    * [\_\_init\_\_](#backlogops.io_config.GuiDisplayConfig.__init__)
    * [parse\_converters](#backlogops.io_config.GuiDisplayConfig.parse_converters)
    * [get\_validation\_plan](#backlogops.io_config.GuiDisplayConfig.get_validation_plan)
  * [resolve\_input\_config](#backlogops.io_config.resolve_input_config)
  * [resolve\_output\_config](#backlogops.io_config.resolve_output_config)
* [backlogops.blo\_version\_reporter](#backlogops.blo_version_reporter)
  * [BloVersionReporter](#backlogops.blo_version_reporter.BloVersionReporter)
    * [package\_names](#backlogops.blo_version_reporter.BloVersionReporter.package_names)
    * [get\_app\_support\_expires](#backlogops.blo_version_reporter.BloVersionReporter.get_app_support_expires)
    * [get\_main\_package\_name](#backlogops.blo_version_reporter.BloVersionReporter.get_main_package_name)
    * [recommended\_python](#backlogops.blo_version_reporter.BloVersionReporter.recommended_python)
* [backlogops.jira\_connect](#backlogops.jira_connect)
  * [JiraConnections](#backlogops.jira_connect.JiraConnections)
    * [\_\_init\_\_](#backlogops.jira_connect.JiraConnections.__init__)
    * [client](#backlogops.jira_connect.JiraConnections.client)
    * [close](#backlogops.jira_connect.JiraConnections.close)
* [backlogops.jira\_write\_releases](#backlogops.jira_write_releases)
  * [ReleaseExistsError](#backlogops.jira_write_releases.ReleaseExistsError)
    * [\_\_init\_\_](#backlogops.jira_write_releases.ReleaseExistsError.__init__)
  * [FailedRelease](#backlogops.jira_write_releases.FailedRelease)
  * [AddedReleasesToJira](#backlogops.jira_write_releases.AddedReleasesToJira)
  * [add\_releases\_to\_jira](#backlogops.jira_write_releases.add_releases_to_jira)
  * [format\_release\_result](#backlogops.jira_write_releases.format_release_result)
* [backlogops.date\_ranges](#backlogops.date_ranges)
  * [check\_date\_range](#backlogops.date_ranges.check_date_range)
  * [check\_no\_overlap](#backlogops.date_ranges.check_no_overlap)
* [backlogops.jira\_token](#backlogops.jira_token)
  * [encrypt\_token](#backlogops.jira_token.encrypt_token)
  * [decrypt\_token](#backlogops.jira_token.decrypt_token)
  * [encrypt\_token\_to\_file](#backlogops.jira_token.encrypt_token_to_file)
  * [encrypt\_token\_file](#backlogops.jira_token.encrypt_token_file)
* [backlogops.levels](#backlogops.levels)
  * [LevelDisplay](#backlogops.levels.LevelDisplay)
  * [Level](#backlogops.levels.Level)
    * [check\_consistency](#backlogops.levels.Level.check_consistency)
  * [DEFAULT\_LEVELS](#backlogops.levels.DEFAULT_LEVELS)
  * [report\_duplicate\_label](#backlogops.levels.report_duplicate_label)
  * [check\_levels\_consistency](#backlogops.levels.check_levels_consistency)
  * [levels\_from\_list](#backlogops.levels.levels_from_list)
  * [level\_number\_from\_name](#backlogops.levels.level_number_from_name)
  * [level\_name](#backlogops.levels.level_name)
* [backlogops.jira\_write\_types](#backlogops.jira_write_types)
  * [UnknownIssueTypeError](#backlogops.jira_write_types.UnknownIssueTypeError)
    * [\_\_init\_\_](#backlogops.jira_write_types.UnknownIssueTypeError.__init__)
* [backlogops.jira\_write](#backlogops.jira_write)
  * [ExistsInJiraError](#backlogops.jira_write.ExistsInJiraError)
    * [\_\_init\_\_](#backlogops.jira_write.ExistsInJiraError.__init__)
  * [ItemNotInJiraError](#backlogops.jira_write.ItemNotInJiraError)
    * [\_\_init\_\_](#backlogops.jira_write.ItemNotInJiraError.__init__)
  * [OnExistingKey](#backlogops.jira_write.OnExistingKey)
  * [OnMissingKey](#backlogops.jira_write.OnMissingKey)
  * [FailedItem](#backlogops.jira_write.FailedItem)
  * [AddedToJira](#backlogops.jira_write.AddedToJira)
  * [add\_backlog\_to\_jira](#backlogops.jira_write.add_backlog_to_jira)
  * [apply\_jira\_keys](#backlogops.jira_write.apply_jira_keys)
  * [jira\_custom\_fields](#backlogops.jira_write.jira_custom_fields)
  * [jira\_editable\_fields](#backlogops.jira_write.jira_editable_fields)
* [backlogops.wizard\_matrix](#backlogops.wizard_matrix)
  * [ListMatrix](#backlogops.wizard_matrix.ListMatrix)
    * [label\_width](#backlogops.wizard_matrix.ListMatrix.label_width)
    * [row\_name](#backlogops.wizard_matrix.ListMatrix.row_name)
    * [field\_at](#backlogops.wizard_matrix.ListMatrix.field_at)
    * [header](#backlogops.wizard_matrix.ListMatrix.header)
  * [RepeatingMatrix](#backlogops.wizard_matrix.RepeatingMatrix)
    * [field\_at](#backlogops.wizard_matrix.RepeatingMatrix.field_at)
    * [repeats](#backlogops.wizard_matrix.RepeatingMatrix.repeats)
  * [LabelledMatrix](#backlogops.wizard_matrix.LabelledMatrix)
    * [label\_width](#backlogops.wizard_matrix.LabelledMatrix.label_width)
    * [row\_name](#backlogops.wizard_matrix.LabelledMatrix.row_name)
    * [label\_cell](#backlogops.wizard_matrix.LabelledMatrix.label_cell)
  * [labelled\_matrix](#backlogops.wizard_matrix.labelled_matrix)
  * [run\_matrix](#backlogops.wizard_matrix.run_matrix)
  * [each\_row](#backlogops.wizard_matrix.each_row)
  * [unique\_rule](#backlogops.wizard_matrix.unique_rule)
  * [all\_rules](#backlogops.wizard_matrix.all_rules)
* [backlogops.jira\_update\_releases](#backlogops.jira_update_releases)
  * [UpdatedReleasesInJira](#backlogops.jira_update_releases.UpdatedReleasesInJira)
  * [update\_releases\_in\_jira](#backlogops.jira_update_releases.update_releases_in_jira)
  * [format\_release\_updates](#backlogops.jira_update_releases.format_release_updates)
* [backlogops.backlog\_releases\_io](#backlogops.backlog_releases_io)
  * [BACKLOG\_HEADING](#backlogops.backlog_releases_io.BACKLOG_HEADING)
  * [RELEASE\_HEADING](#backlogops.backlog_releases_io.RELEASE_HEADING)
  * [read\_backlog\_releases](#backlogops.backlog_releases_io.read_backlog_releases)
  * [write\_backlog\_releases](#backlogops.backlog_releases_io.write_backlog_releases)
* [backlogops.wizard\_forms](#backlogops.wizard_forms)
  * [FormField](#backlogops.wizard_forms.FormField)
  * [FormResult](#backlogops.wizard_forms.FormResult)
    * [\_\_init\_\_](#backlogops.wizard_forms.FormResult.__init__)
    * [text](#backlogops.wizard_forms.FormResult.text)
    * [opt\_text](#backlogops.wizard_forms.FormResult.opt_text)
    * [texts](#backlogops.wizard_forms.FormResult.texts)
    * [flag](#backlogops.wizard_forms.FormResult.flag)
    * [whole](#backlogops.wizard_forms.FormResult.whole)
    * [number](#backlogops.wizard_forms.FormResult.number)
    * [day](#backlogops.wizard_forms.FormResult.day)
    * [opt\_day](#backlogops.wizard_forms.FormResult.opt_day)
    * [duration](#backlogops.wizard_forms.FormResult.duration)
    * [path](#backlogops.wizard_forms.FormResult.path)
    * [raw](#backlogops.wizard_forms.FormResult.raw)
  * [run\_form](#backlogops.wizard_forms.run_form)
  * [name\_error](#backlogops.wizard_forms.name_error)
  * [text\_field](#backlogops.wizard_forms.text_field)
  * [opt\_text\_field](#backlogops.wizard_forms.opt_text_field)
  * [path\_field](#backlogops.wizard_forms.path_field)
  * [secret\_field](#backlogops.wizard_forms.secret_field)
  * [name\_field](#backlogops.wizard_forms.name_field)
  * [unique\_name\_field](#backlogops.wizard_forms.unique_name_field)
  * [choice\_field](#backlogops.wizard_forms.choice_field)
  * [yes\_no\_field](#backlogops.wizard_forms.yes_no_field)
  * [int\_field](#backlogops.wizard_forms.int_field)
  * [number\_field](#backlogops.wizard_forms.number_field)
  * [duration\_field](#backlogops.wizard_forms.duration_field)
  * [opt\_choice\_field](#backlogops.wizard_forms.opt_choice_field)
  * [date\_field](#backlogops.wizard_forms.date_field)
  * [opt\_date\_field](#backlogops.wizard_forms.opt_date_field)
* [backlogops.backlog\_ops\_wizard](#backlogops.backlog_ops_wizard)
  * [available\_teams\_wizard](#backlogops.backlog_ops_wizard.available_teams_wizard)
  * [backlog\_ops\_wizard](#backlogops.backlog_ops_wizard.backlog_ops_wizard)
* [backlogops.order\_by\_dependencies](#backlogops.order_by_dependencies)
  * [DependencyMode](#backlogops.order_by_dependencies.DependencyMode)
  * [precedence\_relations](#backlogops.order_by_dependencies.precedence_relations)
  * [order\_by\_dependencies](#backlogops.order_by_dependencies.order_by_dependencies)
* [backlogops.config\_editing](#backlogops.config_editing)
  * [EDIT\_SETTINGS](#backlogops.config_editing.EDIT_SETTINGS)
  * [CLASS\_DESCRIPTIONS](#backlogops.config_editing.CLASS_DESCRIPTIONS)
  * [descriptions\_for](#backlogops.config_editing.descriptions_for)
* [backlogops.backlog\_in\_release\_order](#backlogops.backlog_in_release_order)
  * [backlog\_in\_release\_order](#backlogops.backlog_in_release_order.backlog_in_release_order)
* [backlogops.move\_keys\_first](#backlogops.move_keys_first)
  * [move\_keys\_first](#backlogops.move_keys_first.move_keys_first)
  * [get\_keys\_in\_order](#backlogops.move_keys_first.get_keys_in_order)
* [backlogops.estimate\_ready\_date](#backlogops.estimate_ready_date)
  * [estimate\_ready\_date](#backlogops.estimate_ready_date.estimate_ready_date)
  * [set\_plan\_from\_estimate](#backlogops.estimate_ready_date.set_plan_from_estimate)
* [backlogops.jira\_write\_fields](#backlogops.jira_write_fields)
  * [FailedField](#backlogops.jira_write_fields.FailedField)
  * [FailedLink](#backlogops.jira_write_fields.FailedLink)
* [backlogops.work\_hours](#backlogops.work_hours)
  * [WeekDay](#backlogops.work_hours.WeekDay)
  * [DEFAULT\_WORK\_WEEK](#backlogops.work_hours.DEFAULT_WORK_WEEK)
  * [ExceptionWorkHours](#backlogops.work_hours.ExceptionWorkHours)
    * [check\_consistency](#backlogops.work_hours.ExceptionWorkHours.check_consistency)
  * [CompanyWorkHours](#backlogops.work_hours.CompanyWorkHours)
    * [check\_consistency](#backlogops.work_hours.CompanyWorkHours.check_consistency)
* [backlogops.format\_rules](#backlogops.format_rules)
  * [default\_status\_format](#backlogops.format_rules.default_status_format)
  * [FormatRules](#backlogops.format_rules.FormatRules)
    * [backlog\_first](#backlogops.format_rules.FormatRules.backlog_first)
    * [border\_style](#backlogops.format_rules.FormatRules.border_style)
    * [filtered\_data\_range](#backlogops.format_rules.FormatRules.filtered_data_range)
    * [first\_row\_format](#backlogops.format_rules.FormatRules.first_row_format)
    * [status\_format](#backlogops.format_rules.FormatRules.status_format)
    * [estimate\_late](#backlogops.format_rules.FormatRules.estimate_late)
    * [estimate\_early](#backlogops.format_rules.FormatRules.estimate_early)
    * [estimate\_eq\_planned](#backlogops.format_rules.FormatRules.estimate_eq_planned)
    * [get\_status\_format](#backlogops.format_rules.FormatRules.get_status_format)
    * [turn\_off\_cell\_format](#backlogops.format_rules.FormatRules.turn_off_cell_format)
    * [cell\_format\_used](#backlogops.format_rules.FormatRules.cell_format_used)
* [backlogops.jira\_rank\_backlog](#backlogops.jira_rank_backlog)
  * [JiraRankAnchor](#backlogops.jira_rank_backlog.JiraRankAnchor)
  * [BadJiraRankFilter](#backlogops.jira_rank_backlog.BadJiraRankFilter)
    * [\_\_init\_\_](#backlogops.jira_rank_backlog.BadJiraRankFilter.__init__)
  * [RankEnv](#backlogops.jira_rank_backlog.RankEnv)
  * [jira\_rank\_backlog](#backlogops.jira_rank_backlog.jira_rank_backlog)
  * [rank\_backlog\_or\_warn](#backlogops.jira_rank_backlog.rank_backlog_or_warn)
* [backlogops.io\_preset\_wizard](#backlogops.io_preset_wizard)
  * [preset\_wizard](#backlogops.io_preset_wizard.preset_wizard)

<a id="backlogops.available_teams"></a>

# backlogops.available\_teams

Define the available workforce: persons and teams.

<a id="backlogops.available_teams.membership_fte_on"></a>

#### membership\_fte\_on

```python
def membership_fte_on(membership: Membership, day: date) -> float
```

Return the full-time equivalent of a membership on a given day.

Days outside the membership date range give 0.0. A day covered by an
fte_exception gives that exception's full-time equivalent. Otherwise
the membership's base full-time equivalent applies.

**Arguments**:

- `membership` - The membership to evaluate.
- `day` - The day to evaluate the membership on.
  

**Returns**:

  The full-time equivalent the person gives to the team on the day.

<a id="backlogops.available_teams.candidate_days"></a>

#### candidate\_days

```python
def candidate_days(memberships: list[Membership]) -> set[date]
```

Return the days where the summed full-time equivalent can change.

The summed full-time equivalent is constant between the start and end
boundaries of the memberships and their fte_exceptions, so checking
those boundary days is enough to find its maximum. A period starts a
stretch on its first day and ends one on the day after its last day,
unless its last day is ``date.max``. The first day, ``date.min``, is
always included, as it starts the stretch before every boundary,
where the memberships open at the start already count.

**Arguments**:

- `memberships` - The memberships of one person across all teams.
  

**Returns**:

  The set of days on which to evaluate the summed full-time
  equivalent.

<a id="backlogops.available_teams.check_person_capacity"></a>

#### check\_person\_capacity

```python
def check_person_capacity(person_name: str,
                          memberships: list[Membership],
                          stderr_file: TextIO = sys.stderr) -> None
```

Check a person is not allocated more than full time on any day.

The summed full-time equivalent over all of the person's memberships
is evaluated on every boundary day and must not exceed 1.0.

**Arguments**:

- `person_name` - The name of the person, for error messages.
- `memberships` - The memberships of the person across all teams.
- `stderr_file` - The file to report errors to.
  

**Raises**:

- `ValueError` - If the summed full-time equivalent exceeds 1.0 on any
  day.

<a id="backlogops.available_teams.AvailableTeams"></a>

## AvailableTeams Objects

```python
@dataclass
class AvailableTeams()
```

Define the available workforce that can do work.

The persons registry holds every person once, keyed by the lower-case
person name, so that personal availability is entered in a single
place. Teams reference their members by person name into this
registry. This lets a person move between teams or split time across
teams without duplicating the person.

Fields:
    persons: The registry of persons, keyed by lower-case person name.
    teams: The list of teams that are available to do work.
    company_work_hours: The company work hours that apply to everyone.

<a id="backlogops.available_teams.AvailableTeams.check_consistency"></a>

#### check\_consistency

```python
def check_consistency(stderr_file: TextIO = sys.stderr) -> None
```

Check the consistency of the available workforce.

Field types are verified, the company work hours and every person
and team are checked, team names and aliases are checked to be
unique case-insensitively across all teams, every membership is
checked to reference a known person, and no person is allocated
more than full time on any day.

**Arguments**:

- `stderr_file` - The file to report errors to.
  

**Raises**:

- `TypeError` - If a field has the wrong type.
- `ValueError` - If a field value violates a constraint, if team
  labels are not unique, or if a person is over-allocated.
- `KeyError` - If a membership references an unknown person.

<a id="backlogops.config_file_io"></a>

# backlogops.config\_file\_io

Read a stand-alone preset file and write a configuration crash-safely.

Helpers shared by the command line and the graphical interface. Both
interfaces let the user build a configuration or a stand-alone preset file
through a wizard, optionally pre-filled from an existing file, and then
write the result. :func:`read_io_preset` reads a stand-alone preset file
and detects whether it is an input or an output preset from its own
contents; :func:`io_preset_class` answers that question alone, for a caller
that hands the file to something else that reads it, such as the
configuration editor of :mod:`backlogops.config_editing`.
:func:`safe_write_config` writes any configuration so that a crash or a
kill at any moment leaves the whole configuration in either the old file or
a sibling ``.in_progress`` file, never lost between the two.

The direction is chosen from the top-level keys of the file. A common
mistake is to pick a complete backlog-ops configuration file where a
stand-alone preset is expected; such a file carries its own identifying
keys and :func:`read_io_preset` rejects it with a clear ``ValueError``
instead of silently reading an empty preset. A missing file, invalid JSON,
or a file that is neither a preset nor a complete configuration is
rejected the same way, so both interfaces can report the mistake.

<a id="backlogops.config_file_io.IN_PROGRESS_SUFFIX"></a>

#### IN\_PROGRESS\_SUFFIX

Extra extension of the sibling file written before the atomic move.

<a id="backlogops.config_file_io.CONFIG_EXTENSION"></a>

#### CONFIG\_EXTENSION

File name extension of a backlog-ops configuration or preset file.

<a id="backlogops.config_file_io.io_preset_class"></a>

#### io\_preset\_class

```python
def io_preset_class(
        filename: str) -> type[InputFormatConfig] | type[OutputFormatConfig]
```

Return the preset class a stand-alone preset file is written in.

The direction is chosen by inspecting the top-level keys of the file:
the file-column-to-internal maps or a status map mark an input preset,
while the internal-to-file maps or a level display mark an output
preset. Only the JSON of the file is read, so a caller that wants the
class before it reads the preset itself, such as one handing the file
to a configuration editor, needs nothing more than this.

**Arguments**:

- `filename` - The stand-alone preset file to look at.
  

**Returns**:

  :class:`InputFormatConfig` or :class:`OutputFormatConfig`.
  

**Raises**:

- `ValueError` - The file is missing, is not valid JSON, is a complete
  backlog-ops configuration, or matches neither direction.

<a id="backlogops.config_file_io.read_io_preset"></a>

#### read\_io\_preset

```python
def read_io_preset(
    filename: str,
    auto_ch_hook: ConfigAutoChangeHook,
    stderr_file: TextIO = sys.stderr,
    *,
    ok_to_use_defaults: bool = False
) -> InputFormatConfig | OutputFormatConfig
```

Read a stand-alone preset file, auto-detecting its direction.

The direction is detected by :func:`io_preset_class`. A complete
backlog-ops configuration file carries its own identifying keys and is
rejected, as is a file that matches no direction, so the caller can
report the mistake.

**Arguments**:

- `filename` - The stand-alone preset file to read.
- `auto_ch_hook` - Hook notified when an old file needed
  backward-compatible normalization while reading.
- `stderr_file` - Stream used for user-facing diagnostics.
- `ok_to_use_defaults` - Whether the file may lack values, which then
  keep their defaults. Running commands read strictly; an editor
  may not.
  

**Returns**:

  The input or output preset read from the file.
  

**Raises**:

- `ValueError` - The file is missing, is not valid JSON, is a complete
  backlog-ops configuration, or matches neither direction.

<a id="backlogops.config_file_io.safe_write_config"></a>

#### safe\_write\_config

```python
def safe_write_config(config: Config,
                      output: str,
                      stderr_file: TextIO = sys.stderr) -> None
```

Write the configuration crash-safely, then move it into place.

The configuration is first written to a sibling file with an extra
``.in_progress`` extension and only then renamed onto the output file.
The rename replaces the old output file in one atomic step, so a crash
or a kill at any moment leaves the full configuration in either the old
output file or the ``.in_progress`` file, never lost between the two.

**Arguments**:

- `config` - The configuration that knows how to write itself.
- `output` - The destination file to create or replace.
- `stderr_file` - Stream used for user-facing diagnostics.

<a id="backlogops.apply_format_rules"></a>

# backlogops.apply\_format\_rules

Apply format rules to backlog and release table data.

<a id="backlogops.apply_format_rules.format_backlog"></a>

#### format\_backlog

```python
def format_backlog(backlog: Backlog,
                   format_rules: FormatRules) -> DictData[ValueFmt]
```

Format the backlog according to the format rules.

Each backlog item becomes one row of formatted cells, keyed by the
internal field name. The status cell is formatted by its status, and
the estimated-ready-date cell by its relation to the planned-ready
date; all other cells are left unformatted.

**Arguments**:

- `backlog` - The backlog to format.
- `format_rules` - The format rules to apply.
  

**Returns**:

  The formatted backlog rows, ready for TableIO.

<a id="backlogops.apply_format_rules.format_releases"></a>

#### format\_releases

```python
def format_releases(releases: Releases,
                    format_rules: FormatRules) -> DictData[ValueFmt]
```

Format the releases according to the format rules.

Each release becomes one row of formatted cells, keyed by the internal
field name. The estimated-date cell is formatted by its relation to the
planned date; the other cells are left unformatted.

**Arguments**:

- `releases` - The releases to format.
- `format_rules` - The format rules to apply.
  

**Returns**:

  The formatted release rows, ready for TableIO.

<a id="backlogops.jira_rank_by_keys"></a>

# backlogops.jira\_rank\_by\_keys

Rank issues in Jira into the relative order of a key list.

This is the low-level primitive under
:func:`backlogops.jira_rank_move_keys.jira_rank_move_keys` and
:func:`backlogops.jira_rank_backlog.jira_rank_backlog`. Given the keys
in the wanted relative order, it drives the Jira ranking so that those
issues end up in that order relative to each other, using the Jira client's
``rank`` call. A ``rank`` call places one issue immediately before or after
another, so the order is built by ranking each key next to its neighbour.

The Jira ranking is eventually consistent and can, after moving several
issues, forget an ordering constraint set earlier. So the wanted order is
enforced in a read-verify loop: a deterministic chaining pass is applied,
the current order is read back from Jira, and the pass is repeated until the
read order matches the wanted order. The loop is bounded, and a run that
does not converge raises :class:`JiraTooManyLoops` rather than looping
forever.

<a id="backlogops.jira_rank_by_keys.JiraKeyError"></a>

## JiraKeyError Objects

```python
class JiraKeyError(KeyError)
```

Exception raised when an issue key is not found in Jira.

<a id="backlogops.jira_rank_by_keys.JiraKeyError.__init__"></a>

#### \_\_init\_\_

```python
def __init__(key_name: str,
             *,
             connection_name: Optional[str] = None,
             message: Optional[str] = None) -> None
```

Store the key and connection and build the error message.

<a id="backlogops.jira_rank_by_keys.JiraTooManyLoops"></a>

## JiraTooManyLoops Objects

```python
class JiraTooManyLoops(RuntimeError)
```

Exception raised when a Jira ranking does not converge in time.

The wanted order is enforced in a bounded read-verify loop. When the
order read back from Jira still does not match the wanted order after
the last allowed loop, this exception is raised instead of looping
forever.

<a id="backlogops.jira_rank_by_keys.JiraTooManyLoops.__init__"></a>

#### \_\_init\_\_

```python
def __init__(max_loops: int,
             *,
             connection_name: Optional[str] = None,
             message: Optional[str] = None) -> None
```

Store the loop count and connection and build the message.

<a id="backlogops.jira_rank_by_keys.jira_rank_by_keys_raw"></a>

#### jira\_rank\_by\_keys\_raw

```python
def jira_rank_by_keys_raw(connections: JiraConnections,
                          connection_name: str,
                          issue_keys: Sequence[str],
                          *,
                          move_before: bool = True) -> None
```

Rank issues in Jira into the relative order of a key list.

The issues named by ``issue_keys`` are ranked in Jira so that they end
up in the given order relative to each other. Only these issues are
moved; issues not in the list are moved only as a side effect of an
insertion. Parent and child relations and dependencies are not
considered here; the caller supplies the final wanted order.

``move_before`` selects which key of the list stays put and thereby
where the block lands relative to issues that are not in the list. When
True each key is ranked before the next one, so the last key stays put
and the block ends up just before it. When False each key is ranked
after the previous one, so the first key stays put and the block ends
up just after it.

The order is enforced in a bounded read-verify loop, because the Jira
ranking can forget an earlier constraint after later moves: a chaining
pass is applied, the order is read back, and the pass is repeated until
the read order matches or the loop limit is reached. A list of fewer
than two keys needs no ranking and returns at once.

**Arguments**:

- `connections` - The pool of live Jira clients.
- `connection_name` - The name of the connection to rank in.
- `issue_keys` - The issue keys in the wanted relative order. The keys
  must be unique.
- `move_before` - Whether to rank each key before the next one (True) or
  after the previous one (False), as described above.
  

**Raises**:

- `KeyError` - If the configuration has no such connection.
- `JiraKeyError` - If an issue key is not present in Jira.
- `JiraTooManyLoops` - If the ranking does not converge within the loop
  limit.
- `JIRAError` - If a Jira ranking call fails.

<a id="backlogops.estimate_rt_ready_date"></a>

# backlogops.estimate\_rt\_ready\_date

Estimate the ready date of backlog items from remaining time.

Estimating in story points is recommended, but some development efforts
are required to estimate in remaining time. :func:`estimate_rt_ready_date`
is for them: it dates the backlog items like
:func:`backlogops.estimate_ready_date` does, but from the remaining time
of the items and the focused work hours of the teams instead of from
story points and velocity.

<a id="backlogops.estimate_rt_ready_date.FeatureDisabled"></a>

## FeatureDisabled Objects

```python
class FeatureDisabled(ValueError)
```

An operation was asked for that the configuration switches off.

It is a ``ValueError``, so that code that reports bad input also
reports asking for a feature that is not enabled.

<a id="backlogops.estimate_rt_ready_date.estimate_rt_ready_date"></a>

#### estimate\_rt\_ready\_date

```python
def estimate_rt_ready_date(backlog: Backlog,
                           available_teams: AvailableTeams,
                           remaining_time_config: RemainingTimeConfig,
                           start_date: Optional[date] = None,
                           stderr_file: TextIO = sys.stderr) -> Backlog
```

Estimate the ready date of backlog items from remaining time.

The items are scheduled like :func:`backlogops.estimate_ready_date`
does: the teams start working on the start date, which defaults to
today when None is given, and work the items in backlog order. Each
item is worked by its assigned team, or, when it names no team, by
the team that becomes free earliest. Only one team works an item, and
a team works one item at a time. When a team's capacity on a day
covers more than one item, several items finish on the same day. A
parent's date is lifted to be no earlier than its latest child's,
and a finished child does not delay its parent, but a parent of a
child that is not finished and gets no estimated date gets no
estimated date either. Dependencies between items are not considered.

What differs is how much work an item is and how fast a team does
it. An item is worked with its remaining time, which is ideal focused
work time of one person. A team does, on each day, the work hours of
its members that day, scaled by each member's full-time equivalent in
the team and by the team's focus factor. That follows weekends,
company holidays, personal vacation, part-time and learning periods
and ordered over-time. The focus factor is the team's own
``focus_factor``, or the ``default_focus_factor`` of the remaining
time configuration for a team that has none. The velocity and the
sprint length of a team are not used.

The remaining time of TODO and IN_PROGRESS items is all treated as
still left to do; DONE and REJECTED items need no work and get no
estimated date. An item that has no remaining time of its own is a
container for its children and is no work of its own when it has
children, and is otherwise guessed at from its level by the remaining
time configuration, or is no work when nothing is guessed for its
level. Story points are not used at all.

When an item names a team that is not in the workforce, when no team
is available, or when the chosen team has no capacity for the item,
the item gets no estimated date and a warning is reported.

**Arguments**:

- `backlog` - The backlog to estimate the ready date of. The argument
  is not modified. The backlog must be ordered so that the
  teams can work the items in order.
- `available_teams` - The available teams used to estimate the ready
  date, including absence, focus factor and work
  hours.
- `remaining_time_config` - The remaining time configuration, which
  must enable remaining time estimates. It gives the default
  focus factor and what an item nobody has estimated counts as.
- `start_date` - The day the teams start working, or None for today.
- `stderr_file` - The file to report warnings to.
  

**Returns**:

  A new backlog whose items carry the estimated ready date. The
  other fields are copied unchanged from the given items.
  

**Raises**:

- `FeatureDisabled` - Remaining time estimates are not enabled in the
  remaining time configuration.

<a id="backlogops.backlog_helpers"></a>

# backlogops.backlog\_helpers

Helpers for converting and validating backlog item data.

These helpers turn plain dictionaries into validated backlog field
values and report problems in a uniform way. They are deliberately
generic: they operate on values and type hints, not on the backlog item
class, so that the backlog module can use them without a circular
import.

<a id="backlogops.backlog_helpers.FORBIDDEN_KEY_CHARS"></a>

#### FORBIDDEN\_KEY\_CHARS

Characters that must never appear in a key or dependency.

<a id="backlogops.backlog_helpers.CONTROL_CHAR_NAMES"></a>

#### CONTROL\_CHAR\_NAMES

Readable names for common invisible control characters.

<a id="backlogops.backlog_helpers.field_type_hints"></a>

#### field\_type\_hints

```python
def field_type_hints(cls: type) -> dict[str, object]
```

Return the resolved type hints for the fields of a class.

Postponed annotations and forward references are resolved, so that
callers receive concrete type objects (for example ``date`` and
``Status``) instead of their string annotations.

**Arguments**:

- `cls` - The class whose annotations should be resolved.
  

**Returns**:

  A mapping from field name to its resolved type hint.

<a id="backlogops.backlog_helpers.is_mandatory_field"></a>

#### is\_mandatory\_field

```python
def is_mandatory_field(item_field: Field[object]) -> bool
```

Return True when a field must be supplied by the input data.

A field is mandatory when it takes part in ``__init__`` and has
neither a default value nor a default factory.

**Arguments**:

- `item_field` - The dataclass field to inspect.
  

**Returns**:

  True if the field has no default and must be supplied.

<a id="backlogops.backlog_helpers.enum_class_of"></a>

#### enum\_class\_of

```python
def enum_class_of(data_type: object) -> Optional[type[Enum]]
```

Return the enum class of a type hint, or None.

**Arguments**:

- `data_type` - The type hint to inspect.
  

**Returns**:

  The enum class when ``data_type`` is an Enum subclass, else None.

<a id="backlogops.backlog_helpers.is_union_type"></a>

#### is\_union\_type

```python
def is_union_type(data_type: object) -> bool
```

Return True if a type hint is a ``Union`` or an ``X | Y`` union.

**Arguments**:

- `data_type` - The type hint to inspect.
  

**Returns**:

  True if the type hint is any kind of union.

<a id="backlogops.backlog_helpers.non_optional_type"></a>

#### non\_optional\_type

```python
def non_optional_type(data_type: object) -> object
```

Return the inner type of an ``Optional`` hint.

For ``Optional[X]`` (that is ``Union[X, None]``) the wrapped type
``X`` is returned. For a union with several non-None members, or for
a type hint that is not a union, the original hint is returned.

**Arguments**:

- `data_type` - The type hint to unwrap.
  

**Returns**:

  The single non-None union member, or the original type hint.

<a id="backlogops.backlog_helpers.accepts_none"></a>

#### accepts\_none

```python
def accepts_none(data_type: object) -> bool
```

Return True if ``None`` is a valid value for a type hint.

**Arguments**:

- `data_type` - The type hint to inspect.
  

**Returns**:

  True if the type hint is an optional or ``None`` accepting union.

<a id="backlogops.backlog_helpers.value_matches_type"></a>

#### value\_matches\_type

```python
def value_matches_type(value: object, data_type: object) -> bool
```

Return True if a value matches a supported type hint.

Supported hints are ``object``, optional and union types, enums, and
the ``str``, ``int``, ``float``, ``date``, ``timedelta``,
``list[...]`` and ``dict[..., ...]`` forms used by backlog items.

**Arguments**:

- `value` - The runtime value to check.
- `data_type` - The type hint to check the value against.
  

**Returns**:

  True if the value is acceptable for the given type hint.

<a id="backlogops.backlog_helpers.report_missing_field"></a>

#### report\_missing\_field

```python
def report_missing_field(field_name: str,
                         stderr_file: TextIO = sys.stderr) -> NoReturn
```

Report a missing mandatory field and raise ``KeyError``.

**Arguments**:

- `field_name` - The name of the missing field.
- `stderr_file` - The file to report the error to.
  

**Raises**:

- `KeyError` - Always, after reporting the message.

<a id="backlogops.backlog_helpers.report_wrong_type"></a>

#### report\_wrong\_type

```python
def report_wrong_type(field_name: str,
                      value: object,
                      data_type: object,
                      stderr_file: TextIO = sys.stderr,
                      subject: str = 'Backlog item') -> NoReturn
```

Report a value of the wrong type and raise ``TypeError``.

**Arguments**:

- `field_name` - The name of the offending field.
- `value` - The value that has the wrong type.
- `data_type` - The type hint the value was expected to match.
- `stderr_file` - The file to report the error to.
- `subject` - What owns the field, used to start the message (for
  example ``'Backlog item'``, ``'Person'`` or ``'Team'``).
  

**Raises**:

- `TypeError` - Always, after reporting the message.

<a id="backlogops.backlog_helpers.report_bad_value"></a>

#### report\_bad\_value

```python
def report_bad_value(field_name: str,
                     value: object,
                     reason: str,
                     stderr_file: TextIO = sys.stderr,
                     subject: str = 'Backlog item') -> NoReturn
```

Report a value that violates a constraint and raise ``ValueError``.

**Arguments**:

- `field_name` - The name of the offending field.
- `value` - The value that violates the constraint.
- `reason` - A human readable explanation of the constraint.
- `stderr_file` - The file to report the error to.
- `subject` - What owns the field, used to start the message (for
  example ``'Backlog item'``, ``'Person'`` or ``'Team'``).
  

**Raises**:

- `ValueError` - Always, after reporting the message.

<a id="backlogops.backlog_helpers.report_unknown_reference"></a>

#### report\_unknown\_reference

```python
def report_unknown_reference(field_name: str,
                             owner_key: str,
                             referenced_key: str,
                             stderr_file: TextIO = sys.stderr,
                             subject: str = 'Backlog item') -> NoReturn
```

Report a reference to a missing key and raise ``KeyError``.

**Arguments**:

- `field_name` - The field that holds the reference.
- `owner_key` - The key of the item that owns the reference.
- `referenced_key` - The key that does not exist.
- `stderr_file` - The file to report the error to.
- `subject` - What owns the field, used to start the message (for
  example ``'Backlog item'`` or ``'Team'``).
  

**Raises**:

- `KeyError` - Always, after reporting the message.

<a id="backlogops.backlog_helpers.check_field_types"></a>

#### check\_field\_types

```python
def check_field_types(instance: object,
                      stderr_file: TextIO = sys.stderr,
                      subject: str = 'Backlog item') -> None
```

Check that every field of a dataclass holds its declared type.

The instance must be a dataclass instance. Each field value is
compared with its resolved type hint using
:func:`value_matches_type`, and the first mismatch is reported with
:func:`report_wrong_type`.

**Arguments**:

- `instance` - The dataclass instance to check.
- `stderr_file` - The file to report errors to.
- `subject` - What owns the fields, used to start error messages.
  

**Raises**:

- `TypeError` - If a field holds a value of the wrong type.

<a id="backlogops.backlog_helpers.convert_to_enum"></a>

#### convert\_to\_enum

```python
def convert_to_enum(field_name: str,
                    value: object,
                    enum_class: type[Enum],
                    stderr_file: TextIO = sys.stderr) -> Enum
```

Convert a value to a member of an enum class.

A value that is already a member of ``enum_class`` is returned
unchanged. A string is matched against the member names using
``string_to_enum_best_match`` (which allows case and unique prefix
matches). An integer is looked up as a raw enum value. Booleans are
rejected, even though a boolean is technically an integer.

**Arguments**:

- `field_name` - The name of the field being converted.
- `value` - The member, name or raw value to convert.
- `enum_class` - The enum class to convert to.
- `stderr_file` - The file to report errors to.
  

**Returns**:

  The matching enum member.
  

**Raises**:

- `TypeError` - If no enum member matches the value.

<a id="backlogops.backlog_helpers.convert_to_date"></a>

#### convert\_to\_date

```python
def convert_to_date(field_name: str,
                    value: object,
                    stderr_file: TextIO = sys.stderr) -> date
```

Convert a value to a ``datetime.date``.

A ``datetime`` is narrowed to its ``date`` part, dropping any time
component (spreadsheet date cells arrive as midnight ``datetime``
values). A value that is already a plain ``date`` is returned
unchanged. A string is parsed as an ISO 8601 date such as
``'2026-06-12'``.

**Arguments**:

- `field_name` - The name of the field being converted.
- `value` - The date, datetime or ISO 8601 string to convert.
- `stderr_file` - The file to report errors to.
  

**Returns**:

  The converted date.
  

**Raises**:

- `TypeError` - If the value is neither a date nor a valid ISO string.

<a id="backlogops.backlog_helpers.convert_to_str"></a>

#### convert\_to\_str

```python
def convert_to_str(field_name: str,
                   value: object,
                   stderr_file: TextIO = sys.stderr) -> str
```

Convert an unambiguous value to a ``str``.

A value that is already a string is returned unchanged. An integer
is converted to its decimal string, so a key entered as the number
``100`` becomes ``'100'``. A float without a fractional part is
converted as an integer (``100.0`` becomes ``'100'``); any other
float uses its own string form. A boolean is rejected, because
whether ``True`` should become ``'True'`` or ``'1'`` is ambiguous.

**Arguments**:

- `field_name` - The name of the field being converted.
- `value` - The value to convert to a string.
- `stderr_file` - The file to report errors to.
  

**Returns**:

  The converted string.
  

**Raises**:

- `TypeError` - If the value cannot be unambiguously converted.

<a id="backlogops.backlog_helpers.convert_to_float"></a>

#### convert\_to\_float

```python
def convert_to_float(field_name: str,
                     value: object,
                     stderr_file: TextIO = sys.stderr) -> float
```

Convert a whole or decimal number to a ``float``.

A value that is already a float is returned unchanged, and a whole
number is widened to a float, so that story points written as ``5``
and as ``5.0`` are stored as one type. A boolean is rejected, even
though Python counts it as a whole number. A string is rejected as
well: a numeric field of a backlog item holds a number, and the
reading of a table cell that holds text is where such text is
turned into a number.

**Arguments**:

- `field_name` - The name of the field being converted.
- `value` - The number to convert.
- `stderr_file` - The file to report errors to.
  

**Returns**:

  The converted float.
  

**Raises**:

- `TypeError` - If the value is not a whole or decimal number.

<a id="backlogops.backlog_helpers.convert_to_duration"></a>

#### convert\_to\_duration

```python
def convert_to_duration(field_name: str,
                        value: object,
                        stderr_file: TextIO = sys.stderr) -> timedelta
```

Convert a value to a ``datetime.timedelta``.

The value is converted by TableIO's ``parse_timedelta``, so what
TableIO writes for a duration reads back whatever the file format:
a ``timedelta`` (a native duration cell) is kept, a number counts
seconds, and a string may be any TableIO duration text, such as
``25:30:00``, ``1d 1:30:00`` or ``1 day, 1:30:00``. A negative value
is converted too, and
:meth:`backlogops.backlog.BacklogItem.check_consistency` refuses it.

**Arguments**:

- `field_name` - The name of the field being converted.
- `value` - The timedelta, number of seconds or duration text.
- `stderr_file` - The file to report errors to.
  

**Returns**:

  The converted duration.
  

**Raises**:

- `TypeError` - If the value is not a timedelta, a number or duration
  text (a boolean is refused).

<a id="backlogops.backlog_helpers.convert_field_value"></a>

#### convert\_field\_value

```python
def convert_field_value(field_name: str,
                        value: object,
                        data_type: object,
                        stderr_file: TextIO = sys.stderr) -> object
```

Convert and validate a single field value against its type hint.

``None`` is accepted for optional fields. Enum fields are converted
with :func:`convert_to_enum`, date fields with :func:`convert_to_date`,
string fields with :func:`convert_to_str`, float fields with
:func:`convert_to_float`, timedelta fields with
:func:`convert_to_duration`, and all other fields are checked with
:func:`value_matches_type`.

**Arguments**:

- `field_name` - The name of the field being converted.
- `value` - The raw input value.
- `data_type` - The resolved type hint of the field.
- `stderr_file` - The file to report errors to.
  

**Returns**:

  The converted value, ready to be stored on the backlog item.
  

**Raises**:

- `TypeError` - If the value cannot be converted to the field type.

<a id="backlogops.backlog_helpers.is_extra_field_map"></a>

#### is\_extra\_field\_map

```python
def is_extra_field_map(item_field: Field[object],
                       field_types: dict[str, object]) -> bool
```

Return True if a field is the ``dict[str, object]`` extras map.

The extras map stores input keys that do not correspond to a named
field. It is recognised by being a default-factory ``dict`` field
whose value type is ``object``.

**Arguments**:

- `item_field` - The dataclass field to inspect.
- `field_types` - The resolved type hints of the dataclass.
  

**Returns**:

  True if the field is the extras mapping field.

<a id="backlogops.backlog_helpers.extra_field_name"></a>

#### extra\_field\_name

```python
def extra_field_name(item_fields: Sequence[Field[object]],
                     field_types: dict[str, object]) -> Optional[str]
```

Return the name of the extras map field, if any.

**Arguments**:

- `item_fields` - The dataclass fields to search.
- `field_types` - The resolved type hints of the dataclass.
  

**Returns**:

  The name of the extras mapping field, or None.

<a id="backlogops.backlog_helpers.collect_extra_values"></a>

#### collect\_extra\_values

```python
def collect_extra_values(
        data: dict[str, object],
        known_names: set[str],
        extra_name: str,
        data_type: object,
        stderr_file: TextIO = sys.stderr) -> dict[str, object]
```

Collect the values for the extras mapping field.

The result merges an explicit ``extra_name`` mapping found in the
input with every input key that does not match a named field.

**Arguments**:

- `data` - The raw input data for one backlog item.
- `known_names` - The names of the named dataclass fields.
- `extra_name` - The name of the extras mapping field.
- `data_type` - The resolved type hint of the extras field.
- `stderr_file` - The file to report errors to.
  

**Returns**:

  The mapping of extra field names to their values.
  

**Raises**:

- `TypeError` - If an explicit extras mapping has the wrong type.

<a id="backlogops.backlog_helpers.build_item_kwargs"></a>

#### build\_item\_kwargs

```python
def build_item_kwargs(item_fields: Sequence[Field[object]],
                      field_types: dict[str, object],
                      data: dict[str, object],
                      stderr_file: TextIO = sys.stderr) -> dict[str, object]
```

Build the constructor keyword arguments for a backlog item.

Each named field present in ``data`` is converted to its declared
type. Missing mandatory fields are reported and rejected. Any input
keys that do not match a named field are gathered into the extras
mapping field.

**Arguments**:

- `item_fields` - The dataclass fields of the backlog item.
- `field_types` - The resolved type hints of the dataclass.
- `data` - The raw input data for one backlog item.
- `stderr_file` - The file to report errors to.
  

**Returns**:

  The keyword arguments to construct one backlog item.
  

**Raises**:

- `KeyError` - If a mandatory field is missing.
- `TypeError` - If a field value has a type that cannot be converted.

<a id="backlogops.backlog_helpers.construct"></a>

#### construct

```python
def construct(item_cls: Callable[..., T], item_kwargs: dict[str, object]) -> T
```

Construct an instance from validated keyword arguments.

**Arguments**:

- `item_cls` - The class (or callable) to instantiate.
- `item_kwargs` - The keyword arguments to pass to ``item_cls``.
  

**Returns**:

  The constructed instance.

<a id="backlogops.backlog_helpers.check_key_syntax"></a>

#### check\_key\_syntax

```python
def check_key_syntax(field_name: str,
                     value: object,
                     stderr_file: TextIO = sys.stderr,
                     subject: str = 'Backlog item') -> None
```

Check that a value is a well formed backlog key.

A backlog key (used by ``key`` and by the entries of the dependency
lists) must be a non-empty string that contains no whitespace and
none of the separator or bracket characters ``, . ; : ( ) [ ] { }``.
All other characters, including letters, digits, ``-``, ``_`` and
signs such as ``#`` or ``$``, are allowed.

**Arguments**:

- `field_name` - The name of the field being checked.
- `value` - The value that should be a valid key.
- `stderr_file` - The file to report errors to.
- `subject` - What owns the field, used to start error messages.
  

**Raises**:

- `TypeError` - If the value is not a string.
- `ValueError` - If the string is empty or contains a forbidden
  character.

<a id="backlogops.backlog_helpers.check_label_syntax"></a>

#### check\_label\_syntax

```python
def check_label_syntax(field_name: str,
                       value: object,
                       stderr_file: TextIO = sys.stderr,
                       subject: str = 'Backlog item') -> None
```

Check that a value is a readable human-facing label.

A label is a non-empty string without leading or trailing whitespace.
Ordinary spaces and punctuation are allowed inside the label, but
tabs, newlines, other whitespace characters and control-like Unicode
characters are rejected with a readable character name.

**Arguments**:

- `field_name` - The name of the field being checked.
- `value` - The value that should be a valid label.
- `stderr_file` - The file to report errors to.
- `subject` - What owns the field, used to start error messages.
  

**Raises**:

- `TypeError` - If the value is not a string.
- `ValueError` - If the string is empty, padded, or contains a
  control-like character.

<a id="backlogops.backlog_helpers.find_cycle"></a>

#### find\_cycle

```python
def find_cycle(graph: dict[str, list[str]]) -> Optional[list[str]]
```

Return a cycle in a directed graph, or None if it is acyclic.

The graph maps each node to the list of nodes it points to. A
returned cycle starts and ends with the same node, so a self
reference is reported as ``[node, node]``.

**Arguments**:

- `graph` - A mapping from each node to its successor nodes.
  

**Returns**:

  The nodes that form a cycle (with the start node repeated at the
  end), or None when the graph has no cycle.

<a id="backlogops.level_defaults"></a>

# backlogops.level\_defaults

Best guess of a value by backlog item level, shared by its users.

A backlog item nobody has estimated still takes time, and a completion
date worked out as if it took none is wrong in the one direction that
matters. :class:`LevelDefaults` is the shared part of what the
configuration says such an item counts as: a value for a backlog item
level, and two settings that fill in the levels that are not given. The
value is story points in :class:`backlogops.DefaultStoryPoints` and
remaining time in :class:`backlogops.RemainingTimeConfig`; the growth
works on it as a float either way.

Filling in works with a factor, which is what one level up multiplies the
size by. Level 1 with 2 story points and level 3 with 8 grow by a factor
of 2 per level, so an interpolated level 2 is 4. Extrapolation continues
past the given levels with the factor of the two highest of them upwards
and the factor of the two lowest of them downwards, so level 4 is 16 and
level 0 is 1. A level given a value near zero counts as that value where
it is given, but takes no part in any factor, because a ratio to nearly
nothing says nothing about how sizes grow: it would make every level
above it absurdly large.

<a id="backlogops.level_defaults.level_validator"></a>

#### level\_validator

```python
def level_validator() -> MemberValidator
```

Return the validator of the level number of one default.

<a id="backlogops.level_defaults.LevelDefault"></a>

## LevelDefault Objects

```python
class LevelDefault(Protocol)
```

What a default of one level offers to the shared growth.

<a id="backlogops.level_defaults.LevelDefault.as_float"></a>

#### as\_float

```python
def as_float() -> float
```

Return the value of this level as the number growth works on.

<a id="backlogops.level_defaults.LevelDefaults"></a>

## LevelDefaults Objects

```python
class LevelDefaults(Config, Generic[_L])
```

The shared guess of a value by level, and its fill-in settings.

A subclass creates ``levels``, ``interpolate`` and ``extrapolate`` in
its constructor, in the order it wants them in the file, before it
calls the constructor of this class. It names its level class in
:attr:`_LEVEL_TYPE` and itself in :attr:`_SUBJECT`, sets the smallest
value a factor may be worked out from in :attr:`_NEAR_ZERO`, and says
why filling in is refused without two such levels in
:attr:`_NO_FACTOR`.

**Attributes**:

- `levels` - The value given for a level, sorted by level number
  while the configuration is validated.
- `interpolate` - Whether a level between two given levels is guessed
  from them.
- `extrapolate` - Whether a level above the highest or below the
  lowest given level is guessed from the two nearest ones.
- `_value_for_level` - What each level asked for counts as, by level
  number, as the float growth works on. :meth:`build_cache`
  puts the given levels in it, and a level worked out from them
  is added to it the first time it is asked for.

<a id="backlogops.level_defaults.LevelDefaults.__init__"></a>

#### \_\_init\_\_

```python
def __init__(from_json_data_text: Optional[str] = None,
             from_json_filename: Optional[PathOrStr] = None,
             auto_ch_hook: Optional[ConfigAutoChangeHook] = None,
             stderr_file: TextIO = sys.stderr,
             *,
             member_name: Optional[str] = None,
             ok_to_use_defaults: bool = False) -> None
```

Create the empty level lookup, then read the configuration.

**Arguments**:

- `from_json_data_text` - Optional JSON text to parse directly.
- `from_json_filename` - Optional JSON file to read.
- `auto_ch_hook` - Hook notified about backward-compatible changes
  made while reading.
- `stderr_file` - Stream used for user-facing diagnostics.
- `member_name` - Path for reaching this object from the top level,
  so that a diagnostic names the whole path. None for an
  object that is a member of nothing.
- `ok_to_use_defaults` - Whether the JSON source may lack values,
  which then keep the defaults the derived class assigned.

<a id="backlogops.level_defaults.LevelDefaults.nested_configs"></a>

#### nested\_configs

```python
@override
def nested_configs() -> NestedConfigs
```

Declare the given levels as nested configuration objects.

<a id="backlogops.level_defaults.LevelDefaults.get_validation_plan"></a>

#### get\_validation\_plan

```python
@override
def get_validation_plan(stderr_file: TextIO) -> ValidationPlan
```

Check the two settings, then the levels as a whole.

The consistency check is given the stream of this validation, so
that what it reports goes where the caller asked for it.

<a id="backlogops.level_defaults.LevelDefaults.build_cache"></a>

#### build\_cache

```python
def build_cache() -> None
```

Build the lookup afresh from the levels that are given.

The levels worked out from the given ones are not built here.
Each of them is added to the same lookup the first time it is
asked for, so a backlog of many items works out a level once
however many items are at that level.

This is called whenever the configuration is validated, and
starting afresh is what forgets the levels worked out from the
earlier ones. An application that changes the levels afterwards
validates the configuration again, or calls this, before the
changed levels are used.

<a id="backlogops.level_defaults.LevelDefaults.check_consistency"></a>

#### check\_consistency

```python
def check_consistency(stderr_file: TextIO = sys.stderr) -> None
```

Check the given levels and build the level lookup.

The levels are sorted by level number, so that a stored file reads
from the smallest item upwards. Giving the same level twice is an
error, and so is asking for levels to be filled in without the two
levels a factor is worked out from.

**Arguments**:

- `stderr_file` - The file to report errors to.
  

**Raises**:

- `ValueError` - A level is given twice, or a filled-in level is
  asked for without two levels to work the factor from.

<a id="backlogops.key_list_io"></a>

# backlogops.key\_list\_io

Read and write a key list as its own file.

A key list is an ordered list of backlog item keys stored on its own,
separate from the backlog. The file format is chosen from the file name
extension: a ``.txt`` or ``.dat`` file is plain UTF-8 text, and any
extension that TableIO supports (such as ``.csv``, ``.ods`` or ``.xlsx``)
is a one column table.

Two options apply to both shapes and describe whether the file carries a
column name. ``skip_column_names`` tells the reader that the first
row/line is a column name to skip, and ``add_column_name`` tells the
writer to write such a column name (``Keys``).

For a text file without a column name every whitespace separated word is
a key, in the order the words appear; with a column name the heading line
is skipped and every following non empty line holds exactly one key.

For a table file without a column name every row is data (read with list
reading); with a column name the first row names the column (read with
dict reading). A single column table usually has no column name, but it
may have one. Either way the table must have exactly one column.

<a id="backlogops.key_list_io.TEXT_EXTENSIONS"></a>

#### TEXT\_EXTENSIONS

File name extensions read and written as plain UTF-8 text.

<a id="backlogops.key_list_io.KEY_COLUMN_NAME"></a>

#### KEY\_COLUMN\_NAME

Column name of the single column of a key list table.

<a id="backlogops.key_list_io.read_key_list"></a>

#### read\_key\_list

```python
def read_key_list(file_name: PathOrStr,
                  *,
                  skip_column_names: bool = False,
                  stderr_file: TextIO = sys.stderr) -> list[str]
```

Read a key list from a file.

The file type is chosen from the file name extension. A ``.txt`` or
``.dat`` file is read as UTF-8 text; any other extension is read as a
TableIO table whose single column holds the keys.

``skip_column_names`` tells whether the file starts with a column
name. For a text file, when it is False the file is a free word list
and every whitespace separated word is a key, in the order the words
appear; when it is True the first line is a column heading and is
skipped, and every following non empty line must hold exactly one
word, which is a key. For a table file, when it is False every row is
data (list reading); when it is True the first row names the column
and is skipped (dict reading). A table must have exactly one column.

**Arguments**:

- `file_name` - The file to read the key list from.
- `skip_column_names` - Whether the file starts with a column name to
  skip.
- `stderr_file` - The stream to report errors to.
  

**Returns**:

  The keys in the order they appear in the file.
  

**Raises**:

- `FileNotFoundError` - If the file does not exist.
- `IsADirectoryError` - If the file is a directory.
- `PermissionError` - If the file is not readable.
- `UnicodeDecodeError` - If a text file is not valid UTF-8.
- `ValueError` - If a column text line holds more than one word, if a
  table has more than one column, or if the extension is not a
  supported table format.

<a id="backlogops.key_list_io.write_key_list"></a>

#### write\_key\_list

```python
def write_key_list(
        key_list: Sequence[str],
        file_name: PathOrStr,
        *,
        add_column_name: bool = False,
        stderr_file: TextIO = sys.stderr,
        file_exists_callback: Optional[FileExistsCb] = None) -> None
```

Write a key list to a file.

The file type is chosen from the file name extension. A ``.txt`` or
``.dat`` file is written as UTF-8 text with one key per line; any
other extension is written as a TableIO table with a single column.

``add_column_name`` decides whether the column name ``Keys`` is
written before the keys: as a heading line for a text file, and as a
header row for a table file. When it is False a text file holds only
the keys and a table file holds only data rows (list writing).

**Arguments**:

- `key_list` - The keys to write, in order.
- `file_name` - The file to create.
- `add_column_name` - Whether to write the column name ``Keys`` first.
- `stderr_file` - The stream to report errors to.
- `file_exists_callback` - Called when the file already exists, as
  documented for :mod:`backlogops.table_create`.
  None refuses an existing file.
  

**Raises**:

- `FileExistsError` - If the file exists and the callback refuses it.
- `IsADirectoryError` - If the file is a directory.
- `PermissionError` - If the file is not writable.
- `ValueError` - If the extension is not a supported table format.

<a id="backlogops.rename_list_io"></a>

# backlogops.rename\_list\_io

Read a release rename list as its own two column file.

A rename list pairs an old release name with the new name it should get.
The file format is chosen from the file name extension: a ``.txt`` or
``.dat`` file is plain UTF-8 text with one rename per line, the old and new
name separated by a tab, and any extension that TableIO supports (such as
``.csv``, ``.ods`` or ``.xlsx``) is a two column table whose first column
holds the old names and second column the new names.

A blank line, or a table row whose two cells are both empty, is skipped, so
trailing empty rows a spreadsheet leaves are ignored. A tab is used to
separate the two text fields because a release name may contain spaces but
not a tab. Leading and trailing whitespace around a name is removed.

<a id="backlogops.rename_list_io.read_renames"></a>

#### read\_renames

```python
def read_renames(file_name: PathOrStr,
                 *,
                 stderr_file: TextIO = sys.stderr) -> list[ReleaseRename]
```

Read a release rename list from a file.

The file type is chosen from the file name extension. A ``.txt`` or
``.dat`` file is read as UTF-8 text with one tab-separated old and new
name per line; any other extension is read as a two column TableIO
table. A blank line, or a row whose two cells are both empty, is
skipped.

**Arguments**:

- `file_name` - The file to read the rename list from.
- `stderr_file` - The stream to report errors to.
  

**Returns**:

  The renames in the order they appear in the file.
  

**Raises**:

- `FileNotFoundError` - If the file does not exist.
- `IsADirectoryError` - If the file is a directory.
- `PermissionError` - If the file is not readable.
- `UnicodeDecodeError` - If a text file is not valid UTF-8.
- `ValueError` - If a line or row does not hold both an old and a new
  name, if a table does not have exactly two columns, or if the
  extension is not a supported table format.

<a id="backlogops.person"></a>

# backlogops.person

Define a person including any exceptions in work hours.

<a id="backlogops.person.Person"></a>

## Person Objects

```python
@dataclass
class Person()
```

Define a person including any exceptions in work hours.

<a id="backlogops.person.Person.name"></a>

#### name

The name of the person.

<a id="backlogops.person.Person.exceptions"></a>

#### exceptions

Any exceptions in work hours for the person.

These exceptions are used to mark personal vacation days,
and other planned days off. They can also mark any period
of time the person has other work hours, for instance periods
of part-time work or ordered over-time work.

<a id="backlogops.backlog_releases"></a>

# backlogops.backlog\_releases

Backlog and and its related releases.

<a id="backlogops.backlog_releases.BacklogReleases"></a>

## BacklogReleases Objects

```python
@dataclass
class BacklogReleases()
```

A backlog and its related releases.

The releases list describes the releases that the backlog items are
delivered in. A backlog item refers to its release by name through
its ``release`` field. The releases list may hold releases that no
backlog item refers to yet, but every release named by a backlog
item is expected to be present in the releases list.

Fields:
    backlog: The backlog of items.
    releases: The releases the backlog items are delivered in.

<a id="backlogops.backlog_releases.BacklogReleases.add_to_releases"></a>

#### add\_to\_releases

```python
@staticmethod
def add_to_releases(backlog: Backlog, releases: Releases) -> Releases
```

Add all releases mentioned in the backlog to the releases list.

For each backlog item that names a release, a release with that
name is added to the releases list when no release of that name
is present yet. A release added this way has no planned or
estimated date, because a backlog item only carries the release
name. The order of the existing releases is kept and any new
releases are appended in the order they are first met in the
backlog.

**Arguments**:

- `backlog` - The backlog to take the release names from.
- `releases` - The releases to add the missing releases to.
  The argument is not modified.
  

**Returns**:

  The releases list with the added releases. If all releases
  named by the backlog are already present, the argument
  object is returned unchanged. If any new releases are added,
  a new list is returned.

<a id="backlogops.backlog_releases.BacklogReleases.check_in_releases"></a>

#### check\_in\_releases

```python
@staticmethod
def check_in_releases(backlog: Backlog,
                      releases: Releases,
                      stderr_file: TextIO = sys.stderr) -> None
```

Check that all releases in the backlog are in the releases list.

For each backlog item that names a release, the release is
checked to be present by name in the releases list.

**Arguments**:

- `backlog` - The backlog to check.
- `releases` - The releases to check the backlog against.
- `stderr_file` - The file to report errors to.
  

**Raises**:

- `KeyError` - If a release named by the backlog is not present in
  the releases list.

<a id="backlogops.backlog_releases.BacklogReleases.update_releases"></a>

#### update\_releases

```python
def update_releases() -> None
```

Update the releases list to include all releases in the backlog.

For each backlog item that names a release, the release is added
to the releases list when it is not already present, as
documented for :meth:`add_to_releases`.

<a id="backlogops.backlog_releases.BacklogReleases.check_release_xref"></a>

#### check\_release\_xref

```python
def check_release_xref(stderr_file: TextIO = sys.stderr) -> None
```

Check that all releases in the backlog are in the releases list.

This is the cross reference check documented for
:meth:`check_in_releases`, applied to the member backlog and
releases.

**Arguments**:

- `stderr_file` - The file to report errors to.
  

**Raises**:

- `KeyError` - If a release named by the backlog is not present in
  the releases list.

<a id="backlogops.backlog_releases.BacklogReleases.check_consistency"></a>

#### check\_consistency

```python
def check_consistency(stderr_file: TextIO = sys.stderr) -> None
```

Check the internal consistency of the backlog and releases.

The backlog is checked for full consistency as documented for
:func:`check_backlog_consistency`, the releases are checked for
internal consistency and unique names as documented for
:func:`check_releases`, and every release named by the backlog
is checked to be present in the releases list.

**Arguments**:

- `stderr_file` - The file to report errors to.
  

**Raises**:

- `TypeError` - If a field has the wrong type.
- `ValueError` - If a field value violates a constraint, or if
  release names are not unique.
- `KeyError` - If a key reference is invalid, or if a release
  named by the backlog is not in the releases list.

<a id="backlogops.backlog_releases.BacklogReleases.move_keys_first"></a>

#### move\_keys\_first

```python
def move_keys_first(keys: Sequence[str],
                    stderr_file: TextIO = sys.stderr) -> None
```

Move the items named by ``keys`` to the front of the backlog.

The named items lead the backlog in the order of ``keys``. Each
named item is preceded by its descendants in post order: a child
comes right before its own parent, and that parent right before
the grandparent, up to the named item. Siblings keep their
original backlog order. A named descendant is placed by its own
key instead, so it may end up after its named parent. A descendant
is pulled to the front only when it appears after its named
ancestor in the backlog, so that no item is moved to a later
position because of an ancestor's key. The remaining items keep
their original order after the front block. The behavior is the
one documented for :func:`backlogops.move_keys_first`.

**Arguments**:

- `keys` - The keys to move to the front, in the wanted order. The
  keys must be unique and must exist in the backlog.
- `stderr_file` - The file to report errors to.
  

**Raises**:

- `KeyError` - If a key is not found in the backlog.
- `ValueError` - If a key is not unique.

<a id="backlogops.backlog_releases.BacklogReleases.order_by_dependencies"></a>

#### order\_by\_dependencies

```python
def order_by_dependencies(*,
                          later: bool = False,
                          mode: DependencyMode = DependencyMode.KEEP,
                          space_around: Optional[str | Sequence[str]] = None,
                          stderr_file: TextIO = sys.stderr) -> None
```

Order the member backlog by dependencies.

The member backlog is replaced by a backlog ordered so that a
team can start the items in backlog order without starting an
item before the items it depends on. The behavior is the one
documented for :func:`backlogops.order_by_dependencies`.

**Arguments**:

- `later` - How a dependency that is not yet satisfied is resolved.
  If False (the default) the prerequisite item is pulled to
  a position just before the dependent item. If True the
  dependent item is pushed to a position just after its
  prerequisites.
- `mode` - How items that take part in a dependency are placed in
  relation to items that take part in no dependency, as
  documented for :class:`DependencyMode`. The default is
  KEEP.
- `space_around` - Key or keys of items that should have as many
  other items as possible placed between them and the items
  they depend on, and between them and the items that
  depend on them. It only works well for one or very few
  items. None means no item is treated this way.
- `stderr_file` - The file to report errors to.
  

**Raises**:

- `TypeError` - If space_around is neither None, a string, nor a
  sequence of strings.
- `KeyError` - If a space_around key is not found in the backlog.
- `RuntimeError` - If space_around names more keys than allowed:
  more than five, or, for a backlog of fewer than fifty
  items, more than ten percent of it (but at least one key
  is allowed).

<a id="backlogops.backlog_releases.BacklogReleases.estimate_ready_date"></a>

#### estimate\_ready\_date

```python
def estimate_ready_date(
    available_teams: AvailableTeams,
    start_date: Optional[date] = None,
    stderr_file: TextIO = sys.stderr,
    *,
    default_story_points: Optional[DefaultStoryPoints] = None
) -> ReleaseDateChanges
```

Estimate the ready date of the member backlog items.

The member backlog is replaced by a backlog whose items carry the
estimated ready date, and the estimated release dates follow. The
teams start working on the start date, which defaults to today
when None is given. The behavior is the one documented for
:func:`backlogops.estimate_ready_date`.

**Arguments**:

- `available_teams` - The available teams used to estimate the
  ready date, including absence, velocity and work
  hours.
- `start_date` - The day the teams start working, or None for today.
- `stderr_file` - The file to report warnings to.
- `default_story_points` - What a backlog item that nobody has
  estimated is worked with. None is deprecated and only
  kept for backward compatibility, as documented for
  :func:`backlogops.estimate_ready_date`.
  

**Returns**:

  A record of how the estimated release dates were changed.

<a id="backlogops.backlog_releases.BacklogReleases.estimate_rt_ready_date"></a>

#### estimate\_rt\_ready\_date

```python
def estimate_rt_ready_date(
        available_teams: AvailableTeams,
        remaining_time_config: RemainingTimeConfig,
        start_date: Optional[date] = None,
        stderr_file: TextIO = sys.stderr) -> ReleaseDateChanges
```

Estimate the ready date of the member items from remaining time.

The member backlog is replaced by a backlog whose items carry the
estimated ready date, and the estimated release dates follow. The
teams start working on the start date, which defaults to today
when None is given. The behavior is the one documented for
:func:`backlogops.estimate_rt_ready_date`.

**Arguments**:

- `available_teams` - The available teams used to estimate the
  ready date, including absence, focus factor and work
  hours.
- `remaining_time_config` - The remaining time configuration, which
  must enable remaining time estimates.
- `start_date` - The day the teams start working, or None for today.
- `stderr_file` - The file to report warnings to.
  

**Returns**:

  A record of how the estimated release dates were changed.
  

**Raises**:

- `FeatureDisabled` - Remaining time estimates are not enabled. The
  backlog and the releases are then left unchanged.

<a id="backlogops.backlog_releases.BacklogReleases.set_plan_from_estimate"></a>

#### set\_plan\_from\_estimate

```python
def set_plan_from_estimate(stderr_file: TextIO = sys.stderr) -> None
```

Set the planned ready dates from the estimated ready dates.

The member backlog is replaced by a backlog whose items carry the
planned ready date taken from the estimated ready date, as
documented for :func:`backlogops.set_plan_from_estimate`.

**Arguments**:

- `stderr_file` - The file to report errors to.

<a id="backlogops.backlog_releases.BacklogReleases.adjust_release_content"></a>

#### adjust\_release\_content

```python
def adjust_release_content(buffer: timedelta,
                           stderr_file: TextIO = sys.stderr) -> ReleaseChanges
```

Adjust the release content to fit the planned release dates.

The member backlog is replaced by a backlog whose items carry the
adjusted release content. The behavior is the one documented for
:func:`backlogops.adjust_release_content`.

**Arguments**:

- `buffer` - The buffer or slack added to the estimated ready dates
  to gain confidence that an item fits a release. Must
  not be negative.
- `stderr_file` - The file to report errors to.
  

**Returns**:

  A record of how the release content was changed.
  

**Raises**:

- `ValueError` - If the buffer is negative.

<a id="backlogops.backlog_releases.BacklogReleases.release_plan_on_estimate"></a>

#### release\_plan\_on\_estimate

```python
def release_plan_on_estimate(
        buffer: timedelta,
        stderr_file: TextIO = sys.stderr) -> ReleaseDateChanges
```

Set the planned release dates from the estimated release dates.

The member releases is replaced by releases whose items carry the
planned release dates taken from the estimated release dates, as
documented for :func:`backlogops.release_plan_on_estimate`.

**Arguments**:

- `buffer` - The buffer or slack to add to the estimated release dates
  to get the planned release dates. Must not be negative.
- `stderr_file` - The file to report errors to.
  

**Returns**:

  A record of how the release dates were changed.
  

**Raises**:

- `ValueError` - If the buffer is negative.

<a id="backlogops.backlog_releases.BacklogReleases.order_releases_by_date"></a>

#### order\_releases\_by\_date

```python
def order_releases_by_date(by_estimated: bool = False,
                           stderr_file: TextIO = sys.stderr) -> None
```

Order the member releases by date.

The member releases are replaced by the releases ordered by date,
as documented for
:func:`backlogops.releases.order_releases_by_date`.

**Arguments**:

- `by_estimated` - If True, order by the estimated date instead of the
  planned date. Default is False.
- `stderr_file` - The file to report errors to.

<a id="backlogops.backlog_releases.BacklogReleases.backlog_in_release_order"></a>

#### backlog\_in\_release\_order

```python
def backlog_in_release_order(*,
                             honor_dependencies: bool = False,
                             later: bool = False,
                             stderr_file: TextIO = sys.stderr) -> None
```

Order the member backlog to follow the member release order.

The member backlog is replaced by a backlog whose items follow the
order of the member releases, exactly as documented for
:func:`backlogops.backlog_in_release_order`. The member releases
are used in their current list order and are not sorted or
otherwise changed; call :meth:`order_releases_by_date` first when a
date order is wanted.

Calling :meth:`check_consistency` before calling this method is
recommended.

**Arguments**:

- `honor_dependencies` - If True, never place an item before an item
  that must be delivered before it (a child before its
  parent, or a depends_on_f2s or depends_on_f2f prerequisite
  before its dependent), as documented for
  :func:`backlogops.backlog_in_release_order`. Default is
  False.
- `later` - When honoring dependencies, if False (the default) a
  prerequisite is pulled to an earlier release and the
  dependent keeps its release; if True the dependent is
  pushed to a later release and the prerequisite keeps its
  release, as documented for
  :func:`backlogops.backlog_in_release_order`. Has no effect
  when honor_dependencies is False. Default is False.
- `stderr_file` - The file to report a missing release reference to.

<a id="backlogops.default_story_points"></a>

# backlogops.default\_story\_points

Best guess story points for backlog items that have none.

A backlog item nobody has estimated yet still takes time, and a completion
date worked out as if it took none is wrong in the one direction that
matters. :class:`DefaultStoryPoints` is what the configuration says such
an item counts as: a story point value for a backlog item level, and two
settings that fill in the levels that are not given.

Filling in works with a factor, which is what one level up multiplies the
size by, as described in :mod:`backlogops.level_defaults`. A level given
fewer than 0.05 story points takes no part in any factor.

Which backlog items this guess applies to is decided by
:func:`backlogops.use_story_points`, not here.

<a id="backlogops.default_story_points.DefaultStoryPointLevel"></a>

## DefaultStoryPointLevel Objects

```python
class DefaultStoryPointLevel(Config)
```

The default story points of a backlog item at one level.

<a id="backlogops.default_story_points.DefaultStoryPointLevel.as_float"></a>

#### as\_float

```python
def as_float() -> float
```

Return the story points, as the number growth works on.

<a id="backlogops.default_story_points.DefaultStoryPointLevel.__init__"></a>

#### \_\_init\_\_

```python
def __init__(from_json_data_text: Optional[str] = None,
             from_json_filename: Optional[PathOrStr] = None,
             auto_ch_hook: Optional[ConfigAutoChangeHook] = None,
             stderr_file: TextIO = sys.stderr,
             *,
             member_name: Optional[str] = None,
             ok_to_use_defaults: bool = False) -> None
```

Create the default of one level, or read it from JSON.

**Arguments**:

- `from_json_data_text` - Optional JSON text to parse directly.
- `from_json_filename` - Optional JSON file to read.
- `auto_ch_hook` - Hook notified about backward-compatible changes
  made while reading.
- `stderr_file` - Stream used for user-facing diagnostics.
- `member_name` - Path for reaching this object from the top level,
  so that a diagnostic names the whole path. None for an
  object that is a member of nothing.
- `ok_to_use_defaults` - Whether the JSON source may lack values,
  which then keep the defaults assigned here.
  

**Attributes**:

- `level` - The backlog item level this default is for.
- `story_points` - What an item of that level counts as.

<a id="backlogops.default_story_points.DefaultStoryPointLevel.get_validation_plan"></a>

#### get\_validation\_plan

```python
@override
def get_validation_plan(stderr_file: TextIO) -> ValidationPlan
```

Check the level number and the story points of one default.

<a id="backlogops.default_story_points.DefaultStoryPoints"></a>

## DefaultStoryPoints Objects

```python
class DefaultStoryPoints(LevelDefaults[DefaultStoryPointLevel])
```

What a backlog item with no story points of its own counts as.

<a id="backlogops.default_story_points.DefaultStoryPoints.__init__"></a>

#### \_\_init\_\_

```python
def __init__(from_json_data_text: Optional[str] = None,
             from_json_filename: Optional[PathOrStr] = None,
             auto_ch_hook: Optional[ConfigAutoChangeHook] = None,
             stderr_file: TextIO = sys.stderr,
             *,
             member_name: Optional[str] = None,
             ok_to_use_defaults: bool = False) -> None
```

Create defaults that guess nothing, or read them from JSON.

**Arguments**:

- `from_json_data_text` - Optional JSON text to parse directly.
- `from_json_filename` - Optional JSON file to read.
- `auto_ch_hook` - Hook notified about backward-compatible changes
  made while reading.
- `stderr_file` - Stream used for user-facing diagnostics.
- `member_name` - Path for reaching this object from the top level,
  so that a diagnostic names the whole path. None for an
  object that is a member of nothing.
- `ok_to_use_defaults` - Whether the JSON source may lack values,
  which then keep the defaults assigned here.
  

**Attributes**:

- `levels` - The story points given for a level, sorted by level
  number while the configuration is validated.
- `interpolate` - Whether a level between two given levels is
  guessed from them.
- `extrapolate` - Whether a level above the highest or below the
  lowest given level is guessed from the two nearest ones.
- `_value_for_level` - What each level asked for counts as, by
  level number. :meth:`build_cache` puts the given levels
  in it, and a level worked out from them is added to it
  the first time it is asked for.

<a id="backlogops.default_story_points.DefaultStoryPoints.get_default_story_points"></a>

#### get\_default\_story\_points

```python
def get_default_story_points(level: int) -> Optional[float]
```

Return the story points a backlog item of one level counts as.

A level given story points of its own counts as those, and any
other level is filled in as :class:`LevelDefaults` describes.

**Arguments**:

- `level` - The level of the backlog item to guess the size of.
  

**Returns**:

  The story points to count such an item as, or None when the
  configuration says nothing about that level.

<a id="backlogops.demo_backlog"></a>

# backlogops.demo\_backlog

A demonstration backlog and releases for manual tests and examples.

The estimated part of the demo data has three level-2 items (epics),
twenty level-1 items (stories) and two level-0 items (tasks). The two
tasks share the same story as parent, and fifteen of the stories have an
epic as parent. A few dependencies are added between items. Two releases
exist: ``Next`` with a planned date one month ahead, and ``Later`` with no
planned date. Five items are assigned to ``Next`` and five to ``Later``;
the rest have no release.

Beside those, fourteen items carry no story points at all, because nobody
has estimated them yet: three level-2 items, of which two have two
level-1 children each and one of those children has two level-0 children;
two more level-1 items without a parent, one of them with two level-0
children; and one level-0 item standing on its own. They show what the
configured default story points are for, and they are what makes the demo
useful for trying an estimate of a backlog that is not fully broken down.

The items are returned in a deliberately mixed order, so the backlog is
neither dependency-ordered nor release-ordered, while still passing all
consistency checks.

<a id="backlogops.demo_backlog.get_demo_backlog"></a>

#### get\_demo\_backlog

```python
def get_demo_backlog() -> BacklogReleases
```

Return a demonstration backlog and its releases.

The returned data passes :meth:`BacklogReleases.check_consistency`.
It is useful for manual tests and for developers building
applications on top of this library.

**Returns**:

  A backlog with epics, stories and tasks, estimated and
  unestimated, and the ``Next`` and ``Later`` releases.

<a id="backlogops.no_text_io"></a>

# backlogops.no\_text\_io

NoTextIO can be used as a TextIO object that does nothing.

<a id="backlogops.no_text_io.NoTextIO"></a>

## NoTextIO Objects

```python
class NoTextIO(io.StringIO)
```

NoTextIO can be used as a TextIO object that does nothing.

When a function expects a TextIO object for output, you can pass in
a NoTextIO object and no output will be produced.
The differrence compared to using StringIO to suppress output is that
the NoTextIO does not store any data, so no matter how much is
written to it, you do not risk running out of memory.

<a id="backlogops.no_text_io.NoTextIO.write"></a>

#### write

```python
@override
def write(s: str) -> int
```

Write a string to the NoTextIO object.

This method does nothing and returns 0.

<a id="backlogops.no_text_io.NoTextIO.writelines"></a>

#### writelines

```python
@override
def writelines(lines: Iterable[str]) -> None
```

Write a list of strings to the NoTextIO object.

This method does nothing and returns None.

<a id="backlogops.no_text_io.NoTextIO.flush"></a>

#### flush

```python
@override
def flush() -> None
```

Flush the NoTextIO object.

This method does nothing and returns None.

<a id="backlogops.no_text_io.NoTextIO.close"></a>

#### close

```python
@override
def close() -> None
```

Close the NoTextIO object.

This method does nothing and returns None.

<a id="backlogops.no_text_io.NoTextIO.seek"></a>

#### seek

```python
@override
def seek(offset: int, whence: int = io.SEEK_SET) -> int
```

Seek to a position in the NoTextIO object.

This method does nothing and returns 0.

<a id="backlogops.no_text_io.NoTextIO.tell"></a>

#### tell

```python
@override
def tell() -> int
```

Get the current position in the NoTextIO object.

This method does nothing and returns 0.

<a id="backlogops.no_text_io.NoTextIO.truncate"></a>

#### truncate

```python
@override
def truncate(size: int | None = None) -> int
```

Truncate the NoTextIO object.

This method does nothing and returns 0.

<a id="backlogops.jira_write_status"></a>

# backlogops.jira\_write\_status

Match the Jira status of a written issue to the internal status.

Jira does not let a status be set as an ordinary field: it is reached by
a workflow transition. :func:`_status_from_name` maps a Jira status name
to an internal :class:`~backlogops.backlog.Status`, preferring a
configured status map and falling back to the built-in name matching, and
:func:`_jira_status_name` reads the name an issue currently has through
the column map. :func:`_try_transitions` then applies the first workflow
transition whose target maps to the wanted status, and
:class:`StatusMismatch` records an issue that no transition could move.

Nothing here writes fields or links, so both the module that adds issues
and the module that updates them can share these helpers without
depending on each other in a cycle. The write context is not used; the
caller passes the client, the column map and the status map it holds.

<a id="backlogops.jira_write_status.StatusMismatch"></a>

## StatusMismatch Objects

```python
class StatusMismatch(NamedTuple)
```

A written issue whose Jira status could not be matched.

Fields:
    item: A copy of the item, carrying its Jira key.
    expected: The internal status the item carries.
    actual: The Jira status name the issue is in, or None when the
        status could not be read.

<a id="backlogops.release_change_io"></a>

# backlogops.release\_change\_io

Print and write release-change records as text or table files.

A release-change record is the small log produced by the release update
operations: which backlog item moved between releases
(:class:`ReleaseChange`) and how a release date moved
(:class:`ReleaseDateChange`). These functions render such a log as text
for the console and write it to a one-table file with TableIO, choosing
the file format from the file name extension.

<a id="backlogops.release_change_io.CONTENT_HEADER"></a>

#### CONTENT\_HEADER

Column names of a release content change table.

<a id="backlogops.release_change_io.DATE_HEADER"></a>

#### DATE\_HEADER

Column names of a release date change table.

<a id="backlogops.release_change_io.format_content_changes"></a>

#### format\_content\_changes

```python
def format_content_changes(changes: ReleaseChanges) -> str
```

Return release content changes as text for the console.

<a id="backlogops.release_change_io.format_date_changes"></a>

#### format\_date\_changes

```python
def format_date_changes(changes: ReleaseDateChanges) -> str
```

Return release date changes as text for the console.

<a id="backlogops.release_change_io.write_content_changes"></a>

#### write\_content\_changes

```python
def write_content_changes(
        changes: ReleaseChanges,
        file_name: PathOrStr,
        stderr_file: TextIO = sys.stderr,
        file_exists_callback: Optional[FileExistsCb] = None) -> None
```

Write release content changes to a one table file.

The file format is chosen from the file name extension, as for any
TableIO table. The single table has the columns ``backlog_key``,
``old_release`` and ``new_release``; an absent release is an empty
cell.

**Arguments**:

- `changes` - The release content changes to write, in order.
- `file_name` - The file to create.
- `stderr_file` - The stream to report errors to.
- `file_exists_callback` - Called when the file already exists, as
  documented for :mod:`backlogops.table_create`.
  None refuses an existing file.
  

**Raises**:

- `FileExistsError` - If the file exists and the callback refuses it.
- `ValueError` - If the extension is not a supported table format.

<a id="backlogops.release_change_io.write_date_changes"></a>

#### write\_date\_changes

```python
def write_date_changes(
        changes: ReleaseDateChanges,
        file_name: PathOrStr,
        stderr_file: TextIO = sys.stderr,
        file_exists_callback: Optional[FileExistsCb] = None) -> None
```

Write release date changes to a one table file.

The file format is chosen from the file name extension, as for any
TableIO table. The single table has the columns ``release``,
``old_date`` and ``new_date``; an absent date is an empty cell.

**Arguments**:

- `changes` - The release date changes to write, in order.
- `file_name` - The file to create.
- `stderr_file` - The stream to report errors to.
- `file_exists_callback` - Called when the file already exists, as
  documented for :mod:`backlogops.table_create`.
  None refuses an existing file.
  

**Raises**:

- `FileExistsError` - If the file exists and the callback refuses it.
- `ValueError` - If the extension is not a supported table format.

<a id="backlogops.backlog_ops_config"></a>

# backlogops.backlog\_ops\_config

Top-level backlog-ops configuration stored as config-as-json.

The :class:`BacklogOpsConfig` is the single configuration object an
application reads and writes. It groups together the available workforce,
the named TableIO input and output presets, the status-name map, the GUI
display settings, the Jira configuration, an optional set of backlog item
levels, the default story points and the remaining time settings:

* ``available_teams`` is the workforce (persons, teams and company work
  hours), bridged to JSON by :class:`AvailableTeamsConfig`;
* ``input_configs`` and ``output_configs`` are named TableIO presets;
* ``status_input_map`` maps the status names in files and Jira to the
  internal statuses;
* ``gui_display`` holds the GUI column-rename, level-display and
  empty-column settings;
* ``jira`` is the Jira input and output configuration, bridged to JSON by
  :class:`backlogops.jira_io_config.JiraIOConfig`;
* ``default_story_points`` is what a backlog item that nobody has
  estimated counts as, bridged to JSON by
  :class:`backlogops.default_story_points.DefaultStoryPoints`;
* ``remaining_time`` says whether estimates in remaining time are used
  beside story points, which are recommended, with the guess for an
  unestimated item and the default focus factor, bridged to JSON by
  :class:`backlogops.remaining_time_config.RemainingTimeConfig`;
* ``levels`` is the optional list of backlog item levels. It is omitted
  from the file while it is ``None``; :meth:`BacklogOpsConfig.get_levels`
  then falls back to :data:`backlogops.levels.DEFAULT_LEVELS`. An empty
  list is refused, because it would mean no levels at all where the
  omitted member means the built-in ones, and the configuration editor
  offers giving that member an empty list.

Earlier file versions stored the workforce members (``persons``,
``teams`` and ``company_work_hours``) at the top level next to the
presets. :class:`_BacklogOpsReadOldConfig` moves those into the nested
``available_teams`` object so old files keep loading.

<a id="backlogops.backlog_ops_config.BacklogOpsConfig"></a>

## BacklogOpsConfig Objects

```python
class BacklogOpsConfig(Config)
```

Top-level backlog-ops configuration stored as config-as-json.

<a id="backlogops.backlog_ops_config.BacklogOpsConfig.__init__"></a>

#### \_\_init\_\_

```python
def __init__(*,
             available_teams: Optional[AvailableTeams] = None,
             from_json_data_text: Optional[str] = None,
             from_json_filename: Optional[PathOrStr] = None,
             auto_ch_hook: Optional[ConfigAutoChangeHook] = None,
             stderr_file: TextIO = sys.stderr,
             member_name: Optional[str] = None,
             ok_to_use_defaults: bool = False) -> None
```

Create defaults, or read the configuration from JSON.

The supplied workforce establishes the schema of the nested
``available_teams`` member; the library's auto-wrap step turns it
into an :class:`AvailableTeamsConfig`. The presets default to
empty maps and the levels default to ``None`` (use the defaults).
The ``auto_ch_hook`` is notified when an old file needed
backward-compatible normalization while reading. The default
nested sections are created under the path of the member holding
each of them, so that a diagnostic names the whole path even
before any file is read; ``member_name`` is None for a whole
configuration file, which is a member of nothing. With
``ok_to_use_defaults`` true the JSON source may lack values, which
then keep these defaults; :meth:`Config.kept_value_paths` tells
which.

<a id="backlogops.backlog_ops_config.BacklogOpsConfig.nested_configs"></a>

#### nested\_configs

```python
@override
def nested_configs() -> NestedConfigs
```

Declare the workforce, the preset maps and the other sections.

<a id="backlogops.backlog_ops_config.BacklogOpsConfig.get_validation_plan"></a>

#### get\_validation\_plan

```python
@override
def get_validation_plan(stderr_file: TextIO) -> ValidationPlan
```

Convert the levels and status map, then check consistency.

<a id="backlogops.backlog_ops_config.BacklogOpsConfig.serialize_converters"></a>

#### serialize\_converters

```python
@override
def serialize_converters() -> SerializeConverters
```

Write the levels member as a list of JSON objects.

<a id="backlogops.backlog_ops_config.BacklogOpsConfig.check_consistency"></a>

#### check\_consistency

```python
def check_consistency(stderr_file: TextIO = sys.stderr) -> None
```

Check the consistency of the configured levels, when present.

The workforce and the preset maps are validated by their own
nested configurations. Only the optional levels need a check
here, and only when they are configured.

**Arguments**:

- `stderr_file` - The file to report errors to.
  

**Raises**:

- `TypeError` - If a level field has the wrong type.
- `ValueError` - If a level value violates a constraint or a level
  number is used more than once.
- `KeyError` - If a level name or alias is not unique.

<a id="backlogops.backlog_ops_config.BacklogOpsConfig.get_levels"></a>

#### get\_levels

```python
def get_levels() -> Levels
```

Return the configured levels, or the default levels.

**Returns**:

  The levels keyed by level number, taken from the
  configuration, or :data:`DEFAULT_LEVELS` when no levels are
  configured.

<a id="backlogops.backlog_ops_config.BacklogOpsConfig.get_status_input_map"></a>

#### get\_status\_input\_map

```python
def get_status_input_map() -> dict[str, Status]
```

Return the library-wide status input map.

**Returns**:

  The status names mapped to Status members, as configured at
  the top level. A new configuration starts with
  :data:`DEF_STATUS_INPUT_MAP`.

<a id="backlogops.backlog_ops_config.BacklogOpsConfig.get_gui_level_display"></a>

#### get\_gui\_level\_display

```python
def get_gui_level_display() -> LevelDisplay
```

Return how levels should be shown in the GUI.

**Returns**:

  The :class:`LevelDisplay` configured for the GUI display.

<a id="backlogops.backlog_ops_config.BacklogOpsConfig.get_jira_config"></a>

#### get\_jira\_config

```python
def get_jira_config() -> JiraIOConfig
```

Return the Jira input and output configuration.

**Returns**:

  The :class:`JiraIOConfig` holding the Jira connections, column
  maps, issue-type maps and presets. Empty when none are
  configured.

<a id="backlogops.backlog_ops_config.write_backlog_ops_config"></a>

#### write\_backlog\_ops\_config

```python
def write_backlog_ops_config(config: BacklogOpsConfig,
                             filename: PathOrStr,
                             stderr_file: TextIO = sys.stderr) -> None
```

Validate and write a backlog-ops configuration to a JSON file.

**Arguments**:

- `config` - The configuration to store.
- `filename` - Destination JSON configuration file.
- `stderr_file` - Stream used for user-facing diagnostics.

<a id="backlogops.backlog_ops_config.read_backlog_ops_config"></a>

#### read\_backlog\_ops\_config

```python
def read_backlog_ops_config(
        filename: PathOrStr,
        stderr_file: TextIO = sys.stderr,
        auto_ch_hook: Optional[ConfigAutoChangeHook] = None,
        *,
        ok_to_use_defaults: bool = False) -> BacklogOpsConfig
```

Read a backlog-ops configuration from a JSON configuration file.

**Arguments**:

- `filename` - Source JSON configuration file.
- `stderr_file` - Stream used for user-facing diagnostics.
- `auto_ch_hook` - Hook notified when an old file needed
  backward-compatible normalization while reading.
- `ok_to_use_defaults` - Whether the file may lack values, which then
  keep their defaults. Running commands read strictly; an editor
  may not.
  

**Returns**:

  The loaded configuration.

<a id="backlogops.backlog_ops_config.get_backlog_ops_config"></a>

#### get\_backlog\_ops\_config

```python
def get_backlog_ops_config(
        filename: Optional[PathOrStr],
        stderr_file: TextIO = sys.stderr,
        auto_ch_hook: Optional[ConfigAutoChangeHook] = None
) -> BacklogOpsConfig
```

Return the BacklogOpsConfig to use, reading or reusing as needed.

If a filename is provided, the file is read and the BacklogOpsConfig
is stored and returned. If no filename is provided and there is a
stored BacklogOpsConfig, it is returned. If no filename is provided
and there is no stored BacklogOpsConfig, this function looks for one
in order of precedence:
- File named in $BACKLOGOPS_CFG environment variable
- File backlogops.cfg in folder specified by $BACKLOGOPS_DIR
environment variable
- $HOME/.backlogops.cfg
If a file is found, it is read and the BacklogOpsConfig is stored and
returned. If no file is found, an exception is raised.

**Arguments**:

- `filename` - Source JSON configuration file.
- `stderr_file` - Stream used for user-facing diagnostics.
- `auto_ch_hook` - Hook notified when an old file needed
  backward-compatible normalization while reading.
  

**Raises**:

- `FileNotFoundError` - If $BACKLOGOPS_CFG is set but the file does not
  exist.
- `NotADirectoryError` - If $BACKLOGOPS_DIR is set but the directory
  does not exist.
- `RuntimeError` - If no filename is provided and no stored
  BacklogOpsConfig is found and no file is found in
  the order of precedence.

**Returns**:

  The loaded configuration.

<a id="backlogops.name_list_io"></a>

# backlogops.name\_list\_io

Read a release name list as its own file.

A name list is an ordered list of Jira release names stored on its own,
separate from the backlog. The file format is chosen from the file name
extension: a ``.txt`` or ``.dat`` file is plain UTF-8 text with one release
name per line, and any extension that TableIO supports (such as ``.csv``,
``.ods`` or ``.xlsx``) is a one column table whose only column holds the
names.

A release name may contain spaces, so a text file gives each name its own
line rather than splitting on whitespace. A blank line is skipped and the
whitespace around a name is removed. This is what separates a name list from
a key list, whose text form splits on whitespace because a key never holds a
space. A table name list is read exactly like a one column key list.

<a id="backlogops.name_list_io.read_name_list"></a>

#### read\_name\_list

```python
def read_name_list(file_name: PathOrStr,
                   *,
                   stderr_file: TextIO = sys.stderr) -> list[str]
```

Read a release name list from a file.

The file type is chosen from the file name extension. A ``.txt`` or
``.dat`` file is read as UTF-8 text with one release name per line, so a
name may contain spaces; a blank line is skipped and the surrounding
whitespace is trimmed. Any other extension is read as a one column
TableIO table, the same as a one column key list, so every non empty
cell is a name.

**Arguments**:

- `file_name` - The file to read the name list from.
- `stderr_file` - The stream to report errors to.
  

**Returns**:

  The release names in the order they appear in the file.
  

**Raises**:

- `FileNotFoundError` - If the file does not exist.
- `IsADirectoryError` - If the file is a directory.
- `PermissionError` - If the file is not readable.
- `UnicodeDecodeError` - If a text file is not valid UTF-8.
- `ValueError` - If a table has more than one column, or if the
  extension is not a supported table format.

<a id="backlogops.jira_write_time"></a>

# backlogops.jira\_write\_time

Write a remaining time estimate to Jira.

Jira reports an issue's remaining estimate as raw seconds, through
``timetracking.remainingEstimateSeconds`` and the plain ``timeestimate``
field, but both are read-only: Jira silently ignores a write of them. It
accepts a remaining estimate only as a duration text in the
``remainingEstimate`` of the ``timetracking`` field, and it keeps the
estimate in whole minutes. A remaining time mapped to such a time tracking
path is therefore rounded up to whole minutes, so an estimate is never
lowered, and written as ``'<minutes>m'``. It is written through an
``edit`` operation of the issue update rather than as a plain field value,
because an edit leaves the issue's original estimate as it is. Jira still
sets the original estimate from the first remaining estimate of an issue
that has none. A remaining time mapped to any other path, such as a
numeric custom field, is written as its whole number of seconds.

Because Jira acknowledges an ignored write as a success, the remaining
estimate is read back after it is written and a value Jira did not store
is reported as a refused field.

<a id="backlogops.jira_write_time.TIME_TRACKING"></a>

#### TIME\_TRACKING

The Jira field a remaining estimate is written to.

<a id="backlogops.jira_field_json"></a>

# backlogops.jira\_field\_json

Look up the raw Jira JSON of an issue's fields, to help map columns.

A backlog column map names a Jira attribute path such as
``timetracking.remainingEstimateSeconds``. :func:`jira_field_json` shows
what Jira really holds at such a path of one issue, as the JSON Jira
returned, together with the field's entry on the issue's edit screen,
which lists the operations Jira allows for writing it. A name is a field
id, optionally followed by dotted path steps into the field's JSON; a
step into a list is its index, as in ``fixVersions.0.name``. The first
step may also be a custom field display name, such as ``Story point
estimate``, which is resolved to its field id the way a column map's
custom field is; a whole name that is a display name is not split at its
dots.

<a id="backlogops.jira_field_json.JiraFieldJson"></a>

## JiraFieldJson Objects

```python
class JiraFieldJson(NamedTuple)
```

The raw Jira JSON found for one requested field path of an issue.

Fields:
    name: The field or dotted path as requested, such as
        ``timetracking.remainingEstimateSeconds``.
    field_id: The Jira field id the first step resolved to, such as
        ``customfield_10016`` for ``Story point estimate``.
    present: Whether the issue holds a value at the path; False when a
        step names no key of an object or no index of a list.
    value: The JSON value at the path; None when it is not present, or
        when Jira holds null there.
    edit_entry: The field's entry on the issue's edit screen, with the
        operations Jira allows, or None when the edit screen does not
        offer the field, which then cannot be written by an edit.

<a id="backlogops.jira_field_json.jira_field_json"></a>

#### jira\_field\_json

```python
def jira_field_json(connections: JiraConnections, preset_name: str,
                    issue_key: str, names: list[str]) -> list[JiraFieldJson]
```

Return the raw Jira JSON of the named field paths of one issue.

The issue's fields are read once as the JSON Jira returns, so every
field is present, including read-only ones that a column map may read
from but never write to. Each name is looked up as described in the
module docstring. No names need no Jira calls.

**Arguments**:

- `connections` - The pool holding the configuration with the preset.
- `preset_name` - The name of the Jira preset whose connection to use.
- `issue_key` - The key of the issue to read, such as ``SCRUM-15``.
- `names` - The field ids or dotted paths to look up, in output order.
  

**Returns**:

  One result per name, in the order of ``names``.
  

**Raises**:

- `KeyError` - If the preset or its connection is missing.
- `JIRAError` - If Jira refuses to return the issue or its edit screen.

<a id="backlogops.table_create"></a>

# backlogops.table\_create

Open a TableIO file for reading or creating a single table.

Several readers and writers work on a file that holds one table whose
format follows the file name extension (a key list, a rename list, a list
of changes, and so on). They all resolve the configuration from the file
name, request the right capabilities, and open a TableIO context. These
helpers hold that shared setup so each reader or writer only describes the
rows it reads or writes.

The writers accept an optional ``file_exists_callback``. TableIO calls it
with the file name when a CREATE would overwrite an existing file:
returning from the callback allows the overwrite, raising refuses it.
Without a callback an existing file is refused. :func:`allow_overwrite` is
a ready callback that always allows the overwrite.

<a id="backlogops.table_create.allow_overwrite"></a>

#### allow\_overwrite

```python
def allow_overwrite(file_name: str) -> None
```

File-exists callback that always allows overwriting the file.

<a id="backlogops.table_create.open_input_table"></a>

#### open\_input\_table

```python
@contextmanager
def open_input_table(file_name: PathOrStr,
                     stderr_file: TextIO = sys.stderr) -> Iterator[TableIO]
```

Yield a TableIO opened to read a one table file.

The input format is resolved from the file name extension and the file
is opened with READ access. The yielded TableIO is used to read the
table inside the ``with`` block.

**Arguments**:

- `file_name` - The file to read.
- `stderr_file` - The stream to report errors to.
  

**Yields**:

  The TableIO ready to read one table from the file.

<a id="backlogops.table_create.create_output_table"></a>

#### create\_output\_table

```python
@contextmanager
def create_output_table(
        file_name: PathOrStr,
        stderr_file: TextIO = sys.stderr,
        file_exists_callback: Optional[FileExistsCb] = None
) -> Iterator[TableIO]
```

Yield a TableIO opened to create a one table file.

The output format is resolved from the file name extension and the
file is opened with CREATE access. The yielded TableIO is used to
write the table inside the ``with`` block.

**Arguments**:

- `file_name` - The file to create.
- `stderr_file` - The stream to report errors to.
- `file_exists_callback` - Called when the file already exists, as
  documented for the module. None refuses an
  existing file.
  

**Yields**:

  The TableIO ready to write one table to the file.

<a id="backlogops.jira_io_config"></a>

# backlogops.jira\_io\_config

Jira input and output configuration stored as config-as-json.

A :class:`JiraIOConfig` is the ``jira`` member of the top-level
:class:`backlogops.backlog_ops_config.BacklogOpsConfig`. It groups three
named, reusable parts:

* ``connections`` are named :class:`JiraConnectConfig` objects, each
  describing one Jira server and how its API token is stored;
* ``backlog_column_maps`` and ``release_column_maps`` are named
  :data:`JiraColumnMap` maps from an internal field name to the paths
  that may reach the value on a Jira issue or version, kept apart so a
  backlog map and a release map are never confused;
* ``presets`` are named :class:`JiraPreset` objects that tie a connection,
  a backlog column map and a release column map together with a default
  project and a default issue filter. One preset drives both reading and
  writing, so the same preset name is used in both directions; a preset
  may also name a separate backlog column map for writing.

Keeping the connections and column maps in their own dictionaries lets
several presets share one connection or one map. A preset refers to them
by name, and :meth:`JiraIOConfig.check_consistency` rejects a preset that
refers to a name that is not defined.

The API token is never written into the configuration file in clear text
unless the user explicitly chooses a clear storage mode (meant for demo
data). The token itself is materialized only at use time by
:meth:`JiraConnectConfig.get_token`, into a private attribute that
config-as-json does not serialize.

<a id="backlogops.jira_io_config.JiraType"></a>

## JiraType Objects

```python
class JiraType(Enum)
```

Jira deployment type: CLOUD is hosted by Atlassian, SERVER is not.

<a id="backlogops.jira_io_config.TokenStorage"></a>

## TokenStorage Objects

```python
class TokenStorage(Enum)
```

CLEAR or ENCRYPTED is the protection, FILE or INTERNAL the place.

Each member names both, which is what the summary line above says,
because that line is the one the configuration editor shows under
every member holding one of these. What each half of a name then
means is said about the member itself in
:mod:`backlogops.config_descriptions`, since four modes do not fit in
a summary line. A ``CLEAR`` mode stores the token unprotected and is
meant for demo data only. An ``ENCRYPTED`` mode stores the token
encrypted with a pass phrase the user supplies when the token is
stored and when it is used. A ``FILE`` mode keeps the token in a
separate file named by ``token_file_path``; an ``INTERNAL`` mode
keeps it in the configuration itself.

<a id="backlogops.jira_io_config.CLEAR_TOKEN_WARNING"></a>

#### CLEAR\_TOKEN\_WARNING

Warning shown when a token is stored with a clear storage mode.

<a id="backlogops.jira_io_config.JiraAttrType"></a>

## JiraAttrType Objects

```python
class JiraAttrType(Enum)
```

Where the value of a mapped column is found on a Jira object.

ATTRIBUTE is a direct attribute of the issue or version object, such
as ``issue.key`` or ``version.releaseDate``. FIELD is reached under
``issue.fields`` by the remaining path steps, such as
``issue.fields.status.name``. CUSTOM_FIELD is a custom field named by
its id (``customfield_10016``) or by its display name (``Story point
estimate``); the display name is resolved against the live custom
field mapping when reading. FILTERED_FIELD reads a list field under
``issue.fields`` and returns values from the list entries where a
nested attribute matches a configured value.

<a id="backlogops.jira_io_config.JiraAttrPath"></a>

## JiraAttrPath Objects

```python
@dataclass(frozen=True)
class JiraAttrPath()
```

A path to the value of one column on a Jira issue or version.

Fields:
    kind: How the path is interpreted, as documented for
        :class:`JiraAttrType`.
    path: The path steps. ATTRIBUTE and CUSTOM_FIELD use exactly one
        step; FIELD uses one or more steps reached under
        ``issue.fields``. FILTERED_FIELD uses four steps: list field
        name, filter path, expected filter value and value path. The
        filter and value paths use dots between nested attributes.

<a id="backlogops.jira_io_config.DEF_BACKLOG_COLUMN_MAP"></a>

#### DEF\_BACKLOG\_COLUMN\_MAP

A usable default backlog column map for a fresh Jira preset.

The ``level`` field maps to the Jira issue type name (such as 'Story'),
resolved to a level number through the configured levels. The ``release``
field maps to the Jira ``fixVersions`` field, which is a list of
versions; the reader reduces it to a single release name. The
``parent_key`` field maps both to the Cloud parent object and to the old
Jira Software ``Epic Link`` custom field. The ``depends_on_f2s`` field
maps Jira issue links of type ``Blocks`` where the current issue is
blocked by another issue. The ``team`` field maps to a custom field
named ``Team`` (the Atlassian Teams field); adjust it in the wizard when
a project names the field otherwise. The ``remaining_time`` field maps to
the issue's own Jira remaining estimate in raw seconds, both through the
time tracking object and through the plain ``timeestimate`` field, so a
user can simply delete the one that does not suit their Jira. Neither
includes the sub-tasks, so an item and its sub-tasks are not counted
twice. Both paths are read-only in Jira, so a remaining time is written as
the time tracking remaining estimate in whole minutes instead (see
:mod:`backlogops.jira_write_time`).

<a id="backlogops.jira_io_config.DEF_RELEASE_COLUMN_MAP"></a>

#### DEF\_RELEASE\_COLUMN\_MAP

A usable default release column map for a fresh Jira preset.

<a id="backlogops.jira_io_config.default_jira_filter"></a>

#### default\_jira\_filter

```python
def default_jira_filter(project: str) -> str
```

Return the default issue filter selecting a project, ordered by rank.

**Arguments**:

- `project` - The Jira project key to select issues from.
  

**Returns**:

  A Jira Query Language filter for every issue in the project,
  ordered by rank ascending.

<a id="backlogops.jira_io_config.JiraConnectConfig"></a>

## JiraConnectConfig Objects

```python
class JiraConnectConfig(Config)
```

Connection to one Jira server and how its API token is stored.

The connection holds the deployment type, the base URL and the login
email, plus the chosen :class:`TokenStorage`. For a file storage mode
the token lives in the file named by ``token_file_path``; for an
internal storage mode it lives in ``stored_token`` (clear text for a
clear mode, an encrypted blob for an encrypted mode). The clear text
token is materialized on demand by :meth:`get_token` into a private
attribute that is never serialized.

<a id="backlogops.jira_io_config.JiraConnectConfig.__init__"></a>

#### \_\_init\_\_

```python
def __init__(from_json_data_text: Optional[str] = None,
             from_json_filename: Optional[PathOrStr] = None,
             auto_ch_hook: Optional[ConfigAutoChangeHook] = None,
             stderr_file: TextIO = sys.stderr,
             *,
             member_name: Optional[str] = None,
             ok_to_use_defaults: bool = False) -> None
```

Create connection defaults, then read them from JSON.

<a id="backlogops.jira_io_config.JiraConnectConfig.parse_converters"></a>

#### parse\_converters

```python
@override
def parse_converters() -> dict[str, ParseConverter]
```

Parse the enum members from their member names.

<a id="backlogops.jira_io_config.JiraConnectConfig.get_validation_plan"></a>

#### get\_validation\_plan

```python
@override
def get_validation_plan(stderr_file: TextIO) -> ValidationPlan
```

Check the base URL and the login email are strings.

<a id="backlogops.jira_io_config.JiraConnectConfig.uses_token_file"></a>

#### uses\_token\_file

```python
def uses_token_file() -> bool
```

Return whether the token is stored in a separate file.

<a id="backlogops.jira_io_config.JiraConnectConfig.uses_encryption"></a>

#### uses\_encryption

```python
def uses_encryption() -> bool
```

Return whether the token is stored encrypted with a pass phrase.

<a id="backlogops.jira_io_config.JiraConnectConfig.has_cached_token"></a>

#### has\_cached\_token

```python
def has_cached_token() -> bool
```

Return whether the clear text API token is already cached.

<a id="backlogops.jira_io_config.JiraConnectConfig.get_token"></a>

#### get\_token

```python
def get_token(passphrase: Optional[Callable[[], str]] = None,
              stderr_file: TextIO = sys.stderr) -> str
```

Return the clear text API token, materializing it once.

The token is read from its file or internal storage and decrypted
when an encrypted mode is used; the result is cached so a later
call returns it without asking for the pass phrase again.

**Arguments**:

- `passphrase` - Called to obtain the pass phrase for an encrypted
  mode. Not called for a clear mode.
- `stderr_file` - Stream used for user-facing diagnostics.
  

**Returns**:

  The clear text API token.
  

**Raises**:

- `ValueError` - If a needed token, file path or pass phrase is
  missing, or decryption fails.

<a id="backlogops.jira_io_config.JiraConnectConfig.set_token"></a>

#### set\_token

```python
def set_token(token: str,
              passphrase: Optional[Callable[[], str]] = None,
              stderr_file: TextIO = sys.stderr) -> None
```

Store a clear text API token according to the storage mode.

For an encrypted mode the token is encrypted with the pass phrase;
for a clear mode a strong warning is printed. The token is also
cached so a following :meth:`get_token` returns it directly.

**Arguments**:

- `token` - The clear text API token to store.
- `passphrase` - Called to obtain the pass phrase for an encrypted
  mode. Not called for a clear mode.
- `stderr_file` - Stream the clear-text warning is printed to.
  

**Raises**:

- `ValueError` - If a needed file path or pass phrase is missing.

<a id="backlogops.jira_io_config.JiraPreset"></a>

## JiraPreset Objects

```python
class JiraPreset(Config)
```

A named preset for reading from and writing to Jira.

One preset drives both directions, so a command that reads and later
writes uses a single preset name. It names the connection to use, the
backlog column map used for reading, the release column map used for
reading and writing releases, the default project, and the default
issue filter (Jira Query Language) used for reading.
It also names an optional backlog column map used for writing; when
that is empty the reading backlog map is used for writing too. It may
name an optional level-to-issue-type map used for writing; when that
is empty each level's own name is written as the Jira issue type. The
names refer to entries in the enclosing :class:`JiraIOConfig`. The
default project is used to read the releases (versions) even when the
caller overrides the issue filter.

<a id="backlogops.jira_io_config.JiraPreset.__init__"></a>

#### \_\_init\_\_

```python
def __init__(from_json_data_text: Optional[str] = None,
             from_json_filename: Optional[PathOrStr] = None,
             auto_ch_hook: Optional[ConfigAutoChangeHook] = None,
             stderr_file: TextIO = sys.stderr,
             *,
             member_name: Optional[str] = None,
             ok_to_use_defaults: bool = False) -> None
```

Create preset defaults, then read them from JSON.

<a id="backlogops.jira_io_config.JiraPreset.get_validation_plan"></a>

#### get\_validation\_plan

```python
@override
def get_validation_plan(stderr_file: TextIO) -> ValidationPlan
```

Check every preset member is a string.

<a id="backlogops.jira_io_config.JiraPreset.write_backlog_map_name"></a>

#### write\_backlog\_map\_name

```python
def write_backlog_map_name() -> str
```

Return the backlog column map to use when writing to Jira.

The dedicated write map is used when configured; otherwise the
backlog map used for reading is used for writing too.

<a id="backlogops.jira_io_config.JiraIOConfig"></a>

## JiraIOConfig Objects

```python
class JiraIOConfig(Config)
```

Jira input and output configuration as the top-level jira member.

Holds the named connections, the named backlog and release column
maps, the named level-to-issue-type write maps, and the named presets,
each indexed by name so that several presets can share one connection,
one column map or one issue-type map. Each preset drives both reading
and writing, so a single preset name is used for both directions. The
column maps are validated and converted to :class:`JiraAttrPath`
values on read and written back as lists on write; the issue-type maps
are keyed by level number, whose JSON string keys are parsed to
integers on read and written back as strings. An old file that omits
any sub-section loads with that sub-section empty. An old combined
``column_maps`` section and an old ``to_jira_presets`` section are
dropped, and old ``from_jira_presets`` are moved to the unified
``presets`` section.

<a id="backlogops.jira_io_config.JiraIOConfig.__init__"></a>

#### \_\_init\_\_

```python
def __init__(from_json_data_text: Optional[str] = None,
             from_json_filename: Optional[PathOrStr] = None,
             auto_ch_hook: Optional[ConfigAutoChangeHook] = None,
             stderr_file: TextIO = sys.stderr,
             *,
             member_name: Optional[str] = None,
             ok_to_use_defaults: bool = False) -> None
```

Create empty defaults, then read the jira configuration.

<a id="backlogops.jira_io_config.JiraIOConfig.nested_configs"></a>

#### nested\_configs

```python
@override
def nested_configs() -> NestedConfigs
```

Declare the connections and the presets as nested configs.

<a id="backlogops.jira_io_config.JiraIOConfig.get_validation_plan"></a>

#### get\_validation\_plan

```python
@override
def get_validation_plan(stderr_file: TextIO) -> ValidationPlan
```

Convert the column maps, then check the preset references.

<a id="backlogops.jira_io_config.JiraIOConfig.serialize_converters"></a>

#### serialize\_converters

```python
@override
def serialize_converters() -> SerializeConverters
```

Write the column and issue-type maps in their stored shapes.

<a id="backlogops.jira_io_config.JiraIOConfig.check_consistency"></a>

#### check\_consistency

```python
def check_consistency(stderr_file: TextIO = sys.stderr) -> None
```

Check every preset refers to a defined connection and maps.

**Arguments**:

- `stderr_file` - The file to report errors to.
  

**Raises**:

- `KeyError` - If a preset refers to a connection, column map, or
  issue-type map name that is not defined.

<a id="backlogops.jira_io_config.JiraIOConfig.get_preset"></a>

#### get\_preset

```python
def get_preset(name: str) -> JiraPreset
```

Return the named Jira preset, used for reading and writing.

**Arguments**:

- `name` - The preset name.
  

**Returns**:

  The named preset.
  

**Raises**:

- `KeyError` - If no preset of that name is configured.

<a id="backlogops.jira_order_releases"></a>

# backlogops.jira\_order\_releases

Order releases in Jira, changing the order of a project's versions.

A release is a Jira version, and a project keeps its versions in an ordered
list. :func:`order_releases_in_jira` moves the versions named by a list of
names to the front of that list in the given order, and
:func:`order_jira_rel_by_date` orders every version by its release date,
earliest first. In both cases the versions that are not moved keep their
existing relative order and trail the ordered ones.

The wanted order is imposed by moving each wanted version to the first
position, working from the last wanted version to the first, so the first
wanted version ends up on top and the block ends up leading the list. Only the
absolute ``First`` position is used, so the order does not depend on the
direction of a relative move. When the versions are already in the wanted
order nothing is written to Jira. A name that is not a version is reported
rather than moved.

Ordering by date reads each version's own ``releaseDate`` and sorts earliest
first; a version without a valid release date is placed at the end, and
versions that share a date, or are all undated, keep their existing relative
order.

<a id="backlogops.jira_order_releases.OrderedReleasesInJira"></a>

## OrderedReleasesInJira Objects

```python
class OrderedReleasesInJira(NamedTuple)
```

The result of ordering releases in Jira.

Fields:
    ordered: The version names placed into the wanted order, in that
        order.
    not_in_jira: The requested names that are not the name of any Jira
        version, so they could not be ordered.

<a id="backlogops.jira_order_releases.order_releases_in_jira"></a>

#### order\_releases\_in\_jira

```python
def order_releases_in_jira(
        connections: JiraConnections,
        preset_name: str,
        names: Sequence[str],
        *,
        stderr_file: TextIO = sys.stderr) -> OrderedReleasesInJira
```

Order releases in Jira to match a list of names.

The project's versions are read once. The versions named by ``names``
that exist are moved to the front of the version list in the listed
order; every other version keeps its existing relative order and trails
them. A name that is not a version is reported and not ordered. Nothing is
written when the versions are already in the wanted order.

**Arguments**:

- `connections` - The pool of live Jira clients and the configuration
  holding the preset and its default project.
- `preset_name` - The name of the Jira preset to use.
- `names` - The version names in the wanted order. Duplicates are ignored
  after their first occurrence.
- `stderr_file` - Stream used for user-facing diagnostics.
  

**Returns**:

  The names placed into the wanted order and the names not in Jira.
  

**Raises**:

- `KeyError` - If the preset or a referenced connection or map is
  missing.
- `JIRAError` - If a Jira move call fails.

<a id="backlogops.jira_order_releases.order_jira_rel_by_date"></a>

#### order\_jira\_rel\_by\_date

```python
def order_jira_rel_by_date(
        connections: JiraConnections,
        preset_name: str,
        *,
        stderr_file: TextIO = sys.stderr) -> OrderedReleasesInJira
```

Order releases in Jira by their release date, earliest first.

The project's versions are read once and ordered by their own
``releaseDate``, earliest first, with an undated version placed at the
end. Versions that share a date, or are all undated, keep their existing
relative order. Nothing is written when the versions are already in that
order.

**Arguments**:

- `connections` - The pool of live Jira clients and the configuration
  holding the preset and its default project.
- `preset_name` - The name of the Jira preset to use.
- `stderr_file` - Stream used for user-facing diagnostics.
  

**Returns**:

  The version names in the resulting date order and an empty
  not-in-Jira list, since every version is ordered.
  

**Raises**:

- `KeyError` - If the preset or a referenced connection or map is
  missing.
- `JIRAError` - If a Jira move call fails.

<a id="backlogops.jira_order_releases.format_order_result"></a>

#### format\_order\_result

```python
def format_order_result(result: OrderedReleasesInJira) -> str
```

Return a listing of the ordered names and the names not in Jira.

The listing opens with a banner naming the names that could not be
ordered, then shows them, and last the ordered names. Each section has
a heading with its count, then one indented name per line, or a
``(none)`` line when it is empty. The CLI prints this text and the GUI
shows it in a copy-pasteable pop-up.

<a id="backlogops.use_story_points"></a>

# backlogops.use\_story\_points

The story points to work a backlog item with.

A backlog item carries the story points somebody estimated it at, or
carries none because nobody has estimated it yet. What the work on the
item is counted as is another matter, and it is what
:func:`use_story_points` answers: an item that is finished is no work
left, an item that is only a container for its children is no work of its
own, and an item nobody has estimated is what the configured
:class:`backlogops.DefaultStoryPoints` guesses for its level.

<a id="backlogops.use_story_points.find_keys_with_children"></a>

#### find\_keys\_with\_children

```python
def find_keys_with_children(backlog: Backlog) -> set[str]
```

Return the keys of the backlog items that have children.

Working this out once and handing it to :func:`use_story_points`, or
to the estimate from remaining time, is what keeps pricing a whole
backlog a matter of one pass over it.

**Arguments**:

- `backlog` - The backlog to take the parent references from.
  

**Returns**:

  The key of every item that another item names as its parent.

<a id="backlogops.use_story_points.use_story_points"></a>

#### use\_story\_points

```python
def use_story_points(backlog: Backlog,
                     backlog_item: BacklogItem,
                     default_story_points: DefaultStoryPoints,
                     keys_with_children: Optional[set[str]] = None) -> float
```

Return the story points to work one backlog item with.

A done or rejected item is no work left to do. An item that has story
points of its own is worked with those, whether or not it has
children, because those points are the work on the item itself beside
the work in its children. An item without story points that has
children is a container for them and is no work of its own. An item
without story points and without children is a bigger item that
nobody has broken down or estimated yet, and is worked with what the
default story points guess for its level, or with none when they
guess nothing for it.

**Arguments**:

- `backlog` - The backlog the item belongs to, used to find out
  whether the item has children.
- `backlog_item` - The backlog item to find the story points of.
- `default_story_points` - What the configuration guesses for an item
  nobody has estimated.
- `keys_with_children` - The keys of the items that have children, as
  :func:`find_keys_with_children` returns them, or None to work
  them out from the backlog. Pass them when pricing more than
  one item, so that the backlog is walked once instead of once
  per item.
  

**Returns**:

  The story points to work the item with, which is never negative.

<a id="backlogops.config_descriptions"></a>

# backlogops.config\_descriptions

What each configuration member is for, for the configuration editor.

A configuration class carries its own docstring, so the editor of
``edit_cfg_json`` can label a configuration object without being told
anything. A *member* carries nothing at runtime: a string literal written
after an assignment is discarded and an annotation on an instance attribute
is recorded nowhere. This module is therefore where backlog-ops says what
its members are for, as the ``edit_cfg_json.Descriptions`` mappings the
editor takes.

A member is named by the absolute ``config_as_json.ConfigPath`` that
addresses it, and the :data:`EVERY` step stands for every element of a list
and every value of a dict at that point. A selector may cross the boundary
into a nested configuration object, so one mapping describes a whole tree.

The same classes appear in more than one place: an ``InputFormatConfig`` is
both a value of ``input_configs`` and the whole of a stand-alone input
preset file, and a work-hours exception belongs both to a person and to the
company. Each class is therefore described once, relative to itself, and
:func:`prefixed` puts one of those mappings under the path where the class
is used. So every mapping here says the same thing about one member
wherever that member appears, and
:data:`CONFIG_DESCRIPTIONS` is built from the others rather than beside
them.

Nothing the editor works out for itself is repeated here. It reads the
class of a nested configuration object and shows its docstring, the enum
class of a member and shows its summary line and the names it accepts, the
kind of value a member holds, and whether its class may leave it out of the
file. So a text here neither lists the names of an enum, nor spells out
``true`` and ``false``, nor calls a number a number, nor says that a member
may be left out.

What a name means is another matter, and it is the one thing a list of
names does not say. It is written where it is read once for every member
that holds it: in the summary line of the enum class, which is the line the
editor shows and the only line of that docstring it shows. A choice with
more names than fit in one such line has the meaning of them said about the
member instead, which is why ``token_storage`` explains its modes here and
``level_display`` does not.

The nested TableIO endpoint is described by ``tableio_cfg_json``, which
owns those members: :func:`tio_json_descriptions` is asked for their text
under the path of the member holding the endpoint, so the TableIO
documentation is neither repeated here nor able to drift from it. What is
written here about that endpoint is the one line about the member itself.

One more thing is deliberately left out: a limit that lives inside a
validator is not read by the editor and is stated in words where it
matters.

<a id="backlogops.config_descriptions.EVERY"></a>

#### EVERY

The path step meaning every element of a list or every value of a dict.

It is the ``config_as_json`` selector step, spelled once here so that a
description path reads as the tree it walks.

<a id="backlogops.config_descriptions.prefixed"></a>

#### prefixed

```python
def prefixed(prefix: ConfigPath, members: Descriptions) -> Descriptions
```

Return the descriptions of one class, put where the class is used.

**Arguments**:

- `prefix` - The path of the member holding that configuration, ending
  with :data:`EVERY` where it holds several of them.
- `members` - The descriptions of that class, relative to itself.
  

**Returns**:

  The same descriptions, each under the absolute path of its member.

<a id="backlogops.config_descriptions.WORKFORCE_DESCRIPTIONS"></a>

#### WORKFORCE\_DESCRIPTIONS

What every member of an ``AvailableTeamsConfig`` is for.

<a id="backlogops.config_descriptions.INPUT_DESCRIPTIONS"></a>

#### INPUT\_DESCRIPTIONS

What every member of an ``InputFormatConfig`` is for.

<a id="backlogops.config_descriptions.OUTPUT_DESCRIPTIONS"></a>

#### OUTPUT\_DESCRIPTIONS

What every member of an ``OutputFormatConfig`` is for.

<a id="backlogops.config_descriptions.GUI_DESCRIPTIONS"></a>

#### GUI\_DESCRIPTIONS

What every member of a ``GuiDisplayConfig`` is for.

The same members as an output preset, without the TableIO endpoint, and
said of showing a column rather than of writing one, because the graphical
interface shows the tables rather than writing them.

<a id="backlogops.config_descriptions.JIRA_DESCRIPTIONS"></a>

#### JIRA\_DESCRIPTIONS

What every member of a ``JiraIOConfig`` is for.

<a id="backlogops.config_descriptions.CONFIG_DESCRIPTIONS"></a>

#### CONFIG\_DESCRIPTIONS

What every member of a ``BacklogOpsConfig`` is for.

One mapping for the whole tree, because a description selector crosses the
boundary into a nested configuration object. It is built from the mapping
of each class, so a member says the same thing here as it does in the
stand-alone preset file that holds the same class.

<a id="backlogops.team"></a>

# backlogops.team

Define a team, its memberships and their availability over time.

<a id="backlogops.team.FOCUS_FACTOR_RANGE"></a>

#### FOCUS\_FACTOR\_RANGE

The smallest and the largest focus factor allowed.

A focus factor of zero would mean no progress ever, so the smallest is
0.5%. Estimates may be pessimistic, so a focus factor may be above 1, up
to 300%. Common values are from 0.1 to 0.5.

<a id="backlogops.team.DEFAULT_VELOCITY"></a>

#### DEFAULT\_VELOCITY

The velocity a new team starts with until its real velocity is given.

It is a small positive float, as most velocities are from 3 to 30 story
points per sprint, and unlike zero it lets the ready dates be estimated.

<a id="backlogops.team.check_focus_factor"></a>

#### check\_focus\_factor

```python
def check_focus_factor(name: str, value: float, stderr_file: TextIO,
                       subject: str) -> None
```

Check that a focus factor is within :data:`FOCUS_FACTOR_RANGE`.

**Arguments**:

- `name` - The name of the field that holds the focus factor.
- `value` - The focus factor to check.
- `stderr_file` - The file to report errors to.
- `subject` - What owns the field, used to start error messages.
  

**Raises**:

- `ValueError` - If the focus factor is out of range.

<a id="backlogops.team.FteException"></a>

## FteException Objects

```python
@dataclass
class FteException()
```

Define a full-time equivalent exception.

The full-time equivalent exception is used to override the default
full-time equivalent for a specific period. This can be used to mark
a learning period for a new team member, or a period of time when the
team member works part-time outside of this team.

Fields:
    start_date: The first day of the exception (inclusive).
    end_date: The last day of the exception (inclusive). Must not be
              before start_date.
    fte: The full-time equivalent during the exception. Must not be
         negative.

<a id="backlogops.team.FteException.check_consistency"></a>

#### check\_consistency

```python
def check_consistency(stderr_file: TextIO = sys.stderr) -> None
```

Check the consistency of the full-time equivalent exception.

Field types are verified, the date range must be non-empty, and
the full-time equivalent must not be negative.

**Arguments**:

- `stderr_file` - The file to report errors to.
  

**Raises**:

- `TypeError` - If a field has the wrong type.
- `ValueError` - If the range is empty or the fte is negative.

<a id="backlogops.team.Membership"></a>

## Membership Objects

```python
@dataclass
class Membership()
```

Define how a person belongs to a team over a period of time.

A membership links a person, by name, to the team that holds it. The
person name is looked up in the central person registry of
:class:`~backlogops.available_teams.AvailableTeams`. A person may have
several memberships, in the same or in different teams, which models a
person moving between teams or splitting time across teams over time.

Fields:
    person_name: The name of the person, used as a key into the
                 person registry. Compared case-insensitively. Must
                 not be empty.
    fte: The full-time equivalent the person gives to this team
         outside of any fte_exceptions. 1.0 means full time. Must not
         be negative.
    start_date: The first day of the membership (inclusive), or None
                for a membership that is open at the start.
    end_date: The last day of the membership (inclusive), or None for
              a membership that is open at the end.
    fte_exceptions: Periods with a full-time equivalent that differs
                    from fte, for example a learning period or a period
                    of part-time work in another team. The periods must
                    not overlap.

<a id="backlogops.team.Membership.check_consistency"></a>

#### check\_consistency

```python
def check_consistency(stderr_file: TextIO = sys.stderr) -> None
```

Check the consistency of the membership.

Field types are verified, the person name must not be empty, the
full-time equivalent must not be negative, the membership date
range (when both ends are given) must be non-empty, every
fte_exception must be consistent, and the fte_exceptions must not
overlap.

**Arguments**:

- `stderr_file` - The file to report errors to.
  

**Raises**:

- `TypeError` - If a field has the wrong type.
- `ValueError` - If a value is invalid or two fte_exceptions
  overlap.

<a id="backlogops.team.Team"></a>

## Team Objects

```python
@dataclass
class Team()
```

Define a team.

Fields:
    name: The name of the team. Compared case-insensitively. Must be
          unique across all teams and must not be empty.
    velocity: The velocity of the team. Must not be negative.
    sum_fte_at_velocity: The sum of the full-time equivalents of the
                         team members when velocity was measured. Used
                         to rescale the velocity when the team capacity
                         changes. Must be positive.
    sprint_length: The length of the sprint counted in working days,
                   not calendar days. Must be positive.
    focus_factor: The fraction of the working time of the team that
                  counts as focused work on the backlog items. For
                  example, 0.3 means that 30% of the working time
                  counts as focused work. The factor also makes up
                  for optimism, or pessimism, in the estimates, and
                  common values are from 0.1 to 0.5. It is used only
                  for remaining time estimates, when they are enabled
                  in :class:`backlogops.RemainingTimeConfig`, and None
                  means that the default focus factor of that
                  configuration is used. It should be None when
                  remaining time is not used. Must be from 0.005 to
                  3.0 when given.
    aliases: The aliases for the team. A backlog might refer to the
             team using the team name or an alias. Compared
             case-insensitively. Each alias must be unique and not
             empty.
    members: The list of memberships of the team.

<a id="backlogops.team.Team.check_consistency"></a>

#### check\_consistency

```python
def check_consistency(stderr_file: TextIO = sys.stderr) -> None
```

Check the consistency of the team.

Field types are verified, the numeric fields must be within their
documented ranges, and every membership must be consistent.
Uniqueness of the name and aliases across teams is checked by
:meth:`AvailableTeams.check_consistency`, not here.

**Arguments**:

- `stderr_file` - The file to report errors to.
  

**Raises**:

- `TypeError` - If a field has the wrong type.
- `ValueError` - If a field value violates a constraint.

<a id="backlogops.backlog"></a>

# backlogops.backlog

Internal representation of a backlog.

<a id="backlogops.backlog.DEPENDENCY_FIELDS"></a>

#### DEPENDENCY\_FIELDS

Names of the fields that hold dependency keys of a backlog item.

<a id="backlogops.backlog.Status"></a>

## Status Objects

```python
class Status(IntEnum)
```

Status of a backlog item.

The meaning of each status is:
- TODO: The backlog item is not started yet. It will be done
        sometimes in the future. The complete story points on
        the item consumes FTE time.
- IN_PROGRESS: The backlog item is in progress. We do not know
        how much of it is done, so the complete story points on
        the item consumes FTE time.
- DONE: The backlog item is finished. No work left to do.
        The story points on the item will not consume any more
        FTE time.
- REJECTED: The backlog item is rejected. The work will not be done.
        This is only present in the backlog to record the explicit
        decision not to do the work.
        The story points on the item will not consume any more
        FTE time.

The same holds for the remaining time of an item when the ready
date is estimated from remaining time.

<a id="backlogops.backlog.FINISHED_STATUSES"></a>

#### FINISHED\_STATUSES

The statuses of the backlog items that need no more work.

<a id="backlogops.backlog.BacklogItem"></a>

## BacklogItem Objects

```python
@dataclass
class BacklogItem()
```

Internal representation of a backlog item.

The backlog item has a number of defined fields that are used
by the backlog operations. In addition, it has a number of extra
fields that store useful information (like descriptions) that are
not used by the backlog operations.

Fields:
    key: The key of the backlog item. Required. Must be unique.
         Must not be empty, must not contain whitespace and must
         not contain any of the characters , . ; : ( ) [ ] { }.
    level: The level of the backlog item. Required. Must be an integer.
    title: The title of the backlog item. Required. Must not be empty.
    story_points: The story points of the backlog item, or None
                  when nobody has estimated it yet. May be a
                  fraction, such as 0.5. Must be a finite number
                  that is not negative. What the work on the
                  item is counted as, which is another matter,
                  is answered by
                  :func:`backlogops.use_story_points`.
    status: The status of the backlog item.
    parent_key: The key of the parent backlog item. Optional.
                Must exist as a key in the backlog.
                Parent keys are used to build the hierarchy of the backlog.
                The parent key must be at a higher level than the current
                item. Parent keys introduce implicit dependencies between
                items: the current item cannot start before the parent
                item starts, and the parent item cannot finish before
                all its children have finished.
    release: The release of the backlog item. Optional.
             Must not be empty string, must not start or end with
             whitespace, and must not contain tabs, newlines or
             control characters.
    team: The team responsible for the backlog item. Optional.
          Must not be empty string. Should be the name or an alias
          of a team (matched case-insensitively); an unknown team
          leaves the item without an estimated ready date.
          If None the item can be done by any team. If not None,
          the item can only be done by the specified team.
    remaining_time: The remaining time to complete the backlog item,
          as ideal focused working time by one person.
          Estimated from, and read from or written to Jira, only if
          `enable_remaining_time` is set to True in the
          configuration; files carry it either way. Optional.
          Represented as a timedelta.
          Must not be negative.
    depends_on_f2s: The list of keys of the backlog items that must
                    have been finished before the current item can
                    start. May be empty.
    depends_on_f2f: The list of keys of the backlog items that must
                    have been finished before the current item can
                    finish. May be empty.
    depends_on_s2s: The list of keys of the backlog items that must
                    have been started before the current item can
                    start. May be empty.
    planned_ready_date: The planned ready date of the backlog item.
                        The date that is communicated to the
                        customer. Optional.
    estimated_ready_date: The estimated ready date of the backlog
                          item. Optional.
    extra_fields: Additional input fields not used by the backlog
                  operations, stored by name.

<a id="backlogops.backlog.BacklogItem.to_dict"></a>

#### to\_dict

```python
def to_dict() -> dict[str, object]
```

Return a dictionary representation of the backlog item.

<a id="backlogops.backlog.BacklogItem.check_consistency"></a>

#### check\_consistency

```python
def check_consistency(stderr_file: TextIO = sys.stderr) -> None
```

Check the internal consistency of the backlog item.

The documented constraints are checked on all member variables.
Field types are verified, the key, release and dependency keys
are checked for valid syntax, the title and the team are checked
not to be empty, the story points are checked to be finite and not
negative, the remaining time is checked not to be negative, and the
extra fields are checked not to shadow a named field. References
between items are not checked here; that is done by
:func:`check_backlog_consistency`.

**Arguments**:

- `stderr_file` - The file to report errors to.
  

**Raises**:

- `TypeError` - If a field has the wrong type.
- `ValueError` - If a field value violates a constraint, or if an
  extra field shadows a named field.

<a id="backlogops.backlog.prepare_item_data"></a>

#### prepare\_item\_data

```python
def prepare_item_data(data: dict[str, object],
                      levels: Levels,
                      stderr_file: TextIO = sys.stderr) -> dict[str, object]
```

Return item data with a string level resolved to its number.

A ``level`` given as a string is matched against the level names and
aliases in ``levels`` and replaced by the level number. Integer
levels and absent levels are returned unchanged, so that type and
missing-field checks happen as usual when the data is converted.

**Arguments**:

- `data` - The raw input data for one backlog item.
- `levels` - The levels used to resolve a string level.
- `stderr_file` - The file to report errors to.
  

**Returns**:

  The input data, with a string level replaced by its number.
  

**Raises**:

- `ValueError` - If a string level matches no level name or alias.

<a id="backlogops.backlog.get_backlog_item"></a>

#### get\_backlog\_item

```python
def get_backlog_item(data: dict[str, object],
                     levels: Optional[Levels] = None,
                     status_map: Optional[dict[str, Status]] = None,
                     stderr_file: TextIO = sys.stderr) -> BacklogItem
```

Get a backlog item from a dictionary.

The dictionary is expected to hold the mandatory fields of the
BacklogItem dataclass and any number of extra fields. Field values
are converted to their declared types (for example ISO date strings
to ``date`` and status names to ``Status``) and checked. A ``level``
given as a string is resolved to its level number using ``levels``.
When ``levels`` is None the default levels are used. A string status
is first matched case-insensitively against ``status_map`` (an
explicit match takes precedence); an unmapped status falls back to the
built-in status-name matching. Errors are reported to the given file
object.

**Arguments**:

- `data` - The dictionary to get the backlog item from.
- `levels` - The levels used to resolve a string level, or None to
  use :data:`DEFAULT_LEVELS`.
- `status_map` - Extra status names mapped to Status members, matched
  case-insensitively, or None for no extra names.
- `stderr_file` - The file to report errors to.
  

**Raises**:

- `KeyError` - If a mandatory field is missing.
- `TypeError` - If a field has a type that cannot be converted.
- `ValueError` - If a string level matches no level name or alias.
  

**Returns**:

  The backlog item.

<a id="backlogops.backlog.get_backlog"></a>

#### get\_backlog

```python
def get_backlog(datalist: list[dict[str, object]],
                levels: Optional[Levels] = None,
                status_map: Optional[dict[str, Status]] = None,
                stderr_file: TextIO = sys.stderr) -> Backlog
```

Get a backlog from a list of dictionaries.

Each dictionary is converted to a backlog item as documented for
:func:`get_backlog_item`.

**Arguments**:

- `datalist` - The list of dictionaries to get the backlog from.
- `levels` - The levels used to convert level names to level numbers,
  or None to use :data:`DEFAULT_LEVELS`.
- `status_map` - Extra status names mapped to Status members, matched
  case-insensitively, or None for no extra names.
- `stderr_file` - The file to report errors to.
  

**Raises**:

- `KeyError` - If a mandatory field is missing.
- `TypeError` - If a field has a type that cannot be converted.
- `ValueError` - If a string level matches no level name or alias.
  

**Returns**:

  The backlog.

<a id="backlogops.backlog.check_unique_keys"></a>

#### check\_unique\_keys

```python
def check_unique_keys(backlog: Backlog,
                      stderr_file: TextIO = sys.stderr) -> set[str]
```

Check that all backlog item keys are unique.

**Arguments**:

- `backlog` - The backlog to check.
- `stderr_file` - The file to report errors to.
  

**Returns**:

  The set of all keys, for reuse by later checks.
  

**Raises**:

- `ValueError` - If two items share the same key.

<a id="backlogops.backlog.check_key_references"></a>

#### check\_key\_references

```python
def check_key_references(backlog: Backlog,
                         known_keys: set[str],
                         stderr_file: TextIO = sys.stderr) -> None
```

Check that parent and dependency keys reference existing items.

**Arguments**:

- `backlog` - The backlog to check.
- `known_keys` - The set of keys that exist in the backlog.
- `stderr_file` - The file to report errors to.
  

**Raises**:

- `KeyError` - If a parent_key or dependency key is unknown.

<a id="backlogops.backlog.event_start"></a>

#### event\_start

```python
def event_start(key: str) -> str
```

Return the start-event node name for a backlog item key.

<a id="backlogops.backlog.event_finish"></a>

#### event\_finish

```python
def event_finish(key: str) -> str
```

Return the finish-event node name for a backlog item key.

<a id="backlogops.backlog.item_dependency_edges"></a>

#### item\_dependency\_edges

```python
def item_dependency_edges(item: BacklogItem) -> list[tuple[str, str]]
```

Return the directed scheduling edges implied by one item.

Each item has a start event and a finish event. An edge ``a -> b``
means that event ``a`` cannot happen before event ``b`` (``a``
depends on ``b``). An item finish depends on its own start. The
dependency lists add finish-to-start, finish-to-finish and
start-to-start edges. A parent relation adds two implicit edges: the
child cannot start before the parent starts, and the parent cannot
finish before the child finishes.

**Arguments**:

- `item` - The backlog item to take the edges from.
  

**Returns**:

  The directed (source, target) event edges of the item.

<a id="backlogops.backlog.build_dependency_graph"></a>

#### build\_dependency\_graph

```python
def build_dependency_graph(backlog: Backlog) -> dict[str, list[str]]
```

Return the scheduling-event dependency graph of a backlog.

The nodes are the start and finish events of the items, named
``'<key>:start'`` and ``'<key>:finish'`` (``:`` cannot appear in a
key). The edges combine the explicit dependency lists with the
implicit parent relations, as described in
:func:`item_dependency_edges`. A cycle in this graph is an
unsatisfiable set of scheduling constraints.

**Arguments**:

- `backlog` - The backlog to build the graph from.
  

**Returns**:

  A mapping from each event node to the events it depends on.

<a id="backlogops.backlog.check_no_cycles"></a>

#### check\_no\_cycles

```python
def check_no_cycles(backlog: Backlog,
                    stderr_file: TextIO = sys.stderr) -> None
```

Check that the scheduling-event graph of a backlog has no cycles.

The graph combines the explicit dependencies with the implicit
parent relations. A self dependency is treated as a cycle of length
one. A valid parent and child nesting is not a cycle, because the
parent and child start and finish events stay distinct.

**Arguments**:

- `backlog` - The backlog to check.
- `stderr_file` - The file to report errors to.
  

**Raises**:

- `ValueError` - If a dependency cycle is found.

<a id="backlogops.backlog.check_parent_levels"></a>

#### check\_parent\_levels

```python
def check_parent_levels(backlog: Backlog,
                        items_by_key: dict[str, BacklogItem],
                        stderr_file: TextIO = sys.stderr) -> None
```

Check that each parent is at a higher level than its child.

A parent is a bigger backlog item than its children, so its level
number must be strictly higher than the item that references it. The
parent references are assumed to exist, as already checked by
:func:`check_key_references`.

**Arguments**:

- `backlog` - The backlog to check.
- `items_by_key` - A mapping from each key to its backlog item.
- `stderr_file` - The file to report errors to.
  

**Raises**:

- `ValueError` - If a parent is not at a higher level than its child.

<a id="backlogops.backlog.check_backlog_consistency"></a>

#### check\_backlog\_consistency

```python
def check_backlog_consistency(backlog: Backlog,
                              stderr_file: TextIO = sys.stderr) -> None
```

Check the consistency of a backlog.

Every item is checked for internal consistency, all keys are checked
for uniqueness, parent and dependency keys are checked to reference
existing items, each parent is checked to be at a higher level than
its child, and the scheduling-event graph is checked to be free of
cycles.

**Arguments**:

- `backlog` - The backlog to check.
- `stderr_file` - The file to report errors to.
  

**Raises**:

- `KeyError` - If a key reference is invalid.
- `TypeError` - If a field has the wrong type.
- `ValueError` - If a field value violates a constraint, if keys are
  not unique, if a parent is not at a higher level than its
  child, or if there is a dependency cycle.

<a id="backlogops.jira_rename_releases"></a>

# backlogops.jira\_rename\_releases

Rename releases in Jira, changing a Jira version's name.

A release is a Jira version, and a version is matched by its name.
:func:`rename_releases_in_jira` renames each version named by an old name to
its new name, and :func:`rename_release_in_jira` renames a single one. The
project's versions are read once and each rename is validated against them
before anything is changed, so a rename whose old name is not a version, or
whose new name is already taken, is reported rather than attempted. A rename
Jira still refuses is collected with a concise reason and the other renames
are still applied. The argument renames are never modified.

A version is renamed through ``version.update(name=new_name)``, which is
exactly what the Jira client's ``rename_version`` does once it has looked the
version up; renaming the already-read version avoids a second lookup and lets
the collision and missing-name checks report a clear outcome. A new name that
is already a version name (including one claimed earlier in the same batch) is
a collision and the rename is not attempted, so no two versions ever share a
name. Renames are applied in the given order.

<a id="backlogops.jira_rename_releases.ReleaseRename"></a>

## ReleaseRename Objects

```python
class ReleaseRename(NamedTuple)
```

A request to rename a Jira release from one name to another.

<a id="backlogops.jira_rename_releases.FailedRename"></a>

## FailedRename Objects

```python
class FailedRename(NamedTuple)
```

A rename that could not be applied, with the failure reason.

<a id="backlogops.jira_rename_releases.RenamedReleasesInJira"></a>

## RenamedReleasesInJira Objects

```python
class RenamedReleasesInJira(NamedTuple)
```

The result of renaming releases in Jira.

Fields:
    renamed: The renames whose version was successfully renamed.
    unchanged: Old names whose new name equals the old name, so the
        version was left untouched.
    missing: Old names that are not the name of any Jira version.
    collisions: Renames whose new name is already a version name, so
        the rename was not attempted to keep names unique.
    failed: Renames Jira refused, each with a concise reason; the
        argument renames are not changed by a failure.

<a id="backlogops.jira_rename_releases.rename_releases_in_jira"></a>

#### rename\_releases\_in\_jira

```python
def rename_releases_in_jira(
        connections: JiraConnections,
        preset_name: str,
        renames: Sequence[ReleaseRename],
        *,
        stderr_file: TextIO = sys.stderr) -> RenamedReleasesInJira
```

Rename releases in Jira, matching each old name to a Jira version.

The project's versions are read once and indexed by name. Each rename is
validated against them and the names claimed by earlier renames of the
batch: a new name equal to the old name is unchanged, an old name that is
not a version is missing, and a new name that is already a version name is
a collision. A valid rename changes the version's name; a rename Jira
refuses is collected in ``failed`` with a concise reason, and the other
renames are still applied. The argument renames are never modified.

**Arguments**:

- `connections` - The pool of live Jira clients and the configuration
  holding the preset and its default project.
- `preset_name` - The name of the Jira preset to use.
- `renames` - The old-name-to-new-name renames to apply, in order. Not
  modified.
- `stderr_file` - Stream used for user-facing diagnostics.
  

**Returns**:

  The applied, unchanged, missing, colliding and failed renames.
  

**Raises**:

- `KeyError` - If the preset or a referenced connection or map is
  missing.
- `JIRAError` - If a Jira call other than a single rename fails.

<a id="backlogops.jira_rename_releases.rename_release_in_jira"></a>

#### rename\_release\_in\_jira

```python
def rename_release_in_jira(
        connections: JiraConnections,
        preset_name: str,
        old_name: str,
        new_name: str,
        *,
        stderr_file: TextIO = sys.stderr) -> RenamedReleasesInJira
```

Rename a single release in Jira from an old name to a new name.

This is the single-rename form of :func:`rename_releases_in_jira` and
returns the same result with exactly one rename classified.

**Arguments**:

- `connections` - The pool of live Jira clients and the configuration.
- `preset_name` - The name of the Jira preset to use.
- `old_name` - The current name of the version to rename.
- `new_name` - The name to give the version.
- `stderr_file` - Stream used for user-facing diagnostics.
  

**Returns**:

  The result classifying the single rename.

<a id="backlogops.jira_rename_releases.format_rename_result"></a>

#### format\_rename\_result

```python
def format_rename_result(result: RenamedReleasesInJira) -> str
```

Return a listing of the renamed, unchanged, missing and failed renames.

The listing opens with a banner naming the renames that did not
happen, then shows the missing old names, the colliding new names and
the failed renames, and last the renamed and unchanged releases. Each
section has a heading with its count, then one line per entry, or a
``(none)`` line when the section is empty. The CLI prints this text
and the GUI shows it in a copy-pasteable pop-up.

<a id="backlogops.available_teams_config"></a>

# backlogops.available\_teams\_config

Store and load AvailableTeams as a config-as-json configuration.

This module bridges the framework-neutral workforce data model in
:mod:`backlogops.available_teams` to the ``config_as_json`` library, in
the same way ``tableio_cfg_json`` bridges TableIO ``ConfigData`` with
``TioJsonConfig``. Each neutral data class gets a small bridge class that
multiply inherits from the data class and from ``Config``. The bridge
classes add JSON reading, writing, and validation, while the neutral data
classes stay the single source of truth for the data shape and the
consistency rules.

Application code that only wants to persist an ``AvailableTeams`` can use
:func:`write_available_teams` and :func:`read_available_teams` and never
touch the bridge classes directly.

<a id="backlogops.available_teams_config.FteExceptionConfig"></a>

## FteExceptionConfig Objects

```python
class FteExceptionConfig(FteException, _BridgeConfig)
```

JSON bridge for one full-time-equivalent exception.

<a id="backlogops.available_teams_config.FteExceptionConfig.__init__"></a>

#### \_\_init\_\_

```python
def __init__(from_json_data_text: Optional[str] = None,
             from_json_filename: Optional[PathOrStr] = None,
             stderr_file: TextIO = sys.stderr,
             *,
             member_name: Optional[str] = None,
             ok_to_use_defaults: bool = False) -> None
```

Create placeholder defaults, then read one FTE exception.

<a id="backlogops.available_teams_config.FteExceptionConfig.get_validation_plan"></a>

#### get\_validation\_plan

```python
@override
def get_validation_plan(stderr_file: TextIO) -> ValidationPlan
```

Parse the date members, then check exception consistency.

<a id="backlogops.available_teams_config.FteExceptionConfig.serialize_converters"></a>

#### serialize\_converters

```python
@override
def serialize_converters() -> SerializeConverters
```

Format the date members as ISO strings on write.

<a id="backlogops.available_teams_config.ExceptionWorkHoursConfig"></a>

## ExceptionWorkHoursConfig Objects

```python
class ExceptionWorkHoursConfig(ExceptionWorkHours, _BridgeConfig)
```

JSON bridge for one work-hours exception (holiday or special).

<a id="backlogops.available_teams_config.ExceptionWorkHoursConfig.__init__"></a>

#### \_\_init\_\_

```python
def __init__(from_json_data_text: Optional[str] = None,
             from_json_filename: Optional[PathOrStr] = None,
             stderr_file: TextIO = sys.stderr,
             *,
             member_name: Optional[str] = None,
             ok_to_use_defaults: bool = False) -> None
```

Create placeholder defaults, then read one work-hours exception.

<a id="backlogops.available_teams_config.ExceptionWorkHoursConfig.get_validation_plan"></a>

#### get\_validation\_plan

```python
@override
def get_validation_plan(stderr_file: TextIO) -> ValidationPlan
```

Parse the date members, then check exception consistency.

<a id="backlogops.available_teams_config.ExceptionWorkHoursConfig.serialize_converters"></a>

#### serialize\_converters

```python
@override
def serialize_converters() -> SerializeConverters
```

Format the date members as ISO strings on write.

<a id="backlogops.available_teams_config.MembershipConfig"></a>

## MembershipConfig Objects

```python
class MembershipConfig(Membership, _BridgeConfig)
```

JSON bridge for one team membership.

<a id="backlogops.available_teams_config.MembershipConfig.__init__"></a>

#### \_\_init\_\_

```python
def __init__(from_json_data_text: Optional[str] = None,
             from_json_filename: Optional[PathOrStr] = None,
             stderr_file: TextIO = sys.stderr,
             *,
             member_name: Optional[str] = None,
             ok_to_use_defaults: bool = False) -> None
```

Create placeholder defaults, then read one membership.

<a id="backlogops.available_teams_config.MembershipConfig.nested_configs"></a>

#### nested\_configs

```python
@override
def nested_configs() -> NestedConfigs
```

Declare the fte_exceptions list as nested Config objects.

<a id="backlogops.available_teams_config.MembershipConfig.get_validation_plan"></a>

#### get\_validation\_plan

```python
@override
def get_validation_plan(stderr_file: TextIO) -> ValidationPlan
```

Parse the optional dates, then check membership consistency.

<a id="backlogops.available_teams_config.MembershipConfig.serialize_converters"></a>

#### serialize\_converters

```python
@override
def serialize_converters() -> SerializeConverters
```

Format the date members as ISO strings on write.

<a id="backlogops.available_teams_config.TeamConfig"></a>

## TeamConfig Objects

```python
class TeamConfig(Team, _BridgeConfig)
```

JSON bridge for one team.

<a id="backlogops.available_teams_config.TeamConfig.__init__"></a>

#### \_\_init\_\_

```python
def __init__(from_json_data_text: Optional[str] = None,
             from_json_filename: Optional[PathOrStr] = None,
             stderr_file: TextIO = sys.stderr,
             *,
             member_name: Optional[str] = None,
             ok_to_use_defaults: bool = False) -> None
```

Create placeholder defaults, then read one team.

<a id="backlogops.available_teams_config.TeamConfig.nested_configs"></a>

#### nested\_configs

```python
@override
def nested_configs() -> NestedConfigs
```

Declare the members list as nested Config objects.

<a id="backlogops.available_teams_config.TeamConfig.get_validation_plan"></a>

#### get\_validation\_plan

```python
@override
def get_validation_plan(stderr_file: TextIO) -> ValidationPlan
```

Check the team consistency.

<a id="backlogops.available_teams_config.PersonConfig"></a>

## PersonConfig Objects

```python
class PersonConfig(Person, _BridgeConfig)
```

JSON bridge for one person.

<a id="backlogops.available_teams_config.PersonConfig.__init__"></a>

#### \_\_init\_\_

```python
def __init__(from_json_data_text: Optional[str] = None,
             from_json_filename: Optional[PathOrStr] = None,
             stderr_file: TextIO = sys.stderr,
             *,
             member_name: Optional[str] = None,
             ok_to_use_defaults: bool = False) -> None
```

Create placeholder defaults, then read one person.

<a id="backlogops.available_teams_config.PersonConfig.nested_configs"></a>

#### nested\_configs

```python
@override
def nested_configs() -> NestedConfigs
```

Declare the work-hour exceptions as nested Config objects.

<a id="backlogops.available_teams_config.PersonConfig.get_validation_plan"></a>

#### get\_validation\_plan

```python
@override
def get_validation_plan(stderr_file: TextIO) -> ValidationPlan
```

No extra person-level checks beyond the nested exceptions.

<a id="backlogops.available_teams_config.CompanyWorkHoursConfig"></a>

## CompanyWorkHoursConfig Objects

```python
class CompanyWorkHoursConfig(CompanyWorkHours, _BridgeConfig)
```

JSON bridge for the company work hours.

<a id="backlogops.available_teams_config.CompanyWorkHoursConfig.__init__"></a>

#### \_\_init\_\_

```python
def __init__(from_json_data_text: Optional[str] = None,
             from_json_filename: Optional[PathOrStr] = None,
             stderr_file: TextIO = sys.stderr,
             *,
             member_name: Optional[str] = None,
             ok_to_use_defaults: bool = False) -> None
```

Create defaults, then read the company work hours.

<a id="backlogops.available_teams_config.CompanyWorkHoursConfig.nested_configs"></a>

#### nested\_configs

```python
@override
def nested_configs() -> NestedConfigs
```

Declare the work-hour exceptions as nested Config objects.

<a id="backlogops.available_teams_config.CompanyWorkHoursConfig.get_validation_plan"></a>

#### get\_validation\_plan

```python
@override
def get_validation_plan(stderr_file: TextIO) -> ValidationPlan
```

Normalize the week-day schedule, then check consistency.

<a id="backlogops.available_teams_config.CompanyWorkHoursConfig.serialize_converters"></a>

#### serialize\_converters

```python
@override
def serialize_converters() -> SerializeConverters
```

Write the week-day schedule with day-name keys.

<a id="backlogops.available_teams_config.AvailableTeamsConfig"></a>

## AvailableTeamsConfig Objects

```python
class AvailableTeamsConfig(AvailableTeams, _BridgeConfig)
```

JSON bridge for the available workforce (persons and teams).

<a id="backlogops.available_teams_config.AvailableTeamsConfig.__init__"></a>

#### \_\_init\_\_

```python
def __init__(*,
             neutral: Optional[AvailableTeams] = None,
             from_json_data_text: Optional[str] = None,
             from_json_filename: Optional[PathOrStr] = None,
             stderr_file: TextIO = sys.stderr,
             member_name: Optional[str] = None,
             ok_to_use_defaults: bool = False) -> None
```

Create the bridge from a neutral workforce or from JSON.

``AvailableTeams.__init__`` is intentionally not invoked because
it requires ``persons`` and ``teams`` arguments that the bridge
does not duplicate. ``Config.copy_initial_data`` establishes the
schema from the supplied or default neutral workforce instead.

<a id="backlogops.available_teams_config.AvailableTeamsConfig.nested_configs"></a>

#### nested\_configs

```python
@override
def nested_configs() -> NestedConfigs
```

Declare the persons, teams and company work hours.

<a id="backlogops.available_teams_config.AvailableTeamsConfig.get_validation_plan"></a>

#### get\_validation\_plan

```python
@override
def get_validation_plan(stderr_file: TextIO) -> ValidationPlan
```

Check the whole-workforce consistency.

<a id="backlogops.available_teams_config.write_available_teams"></a>

#### write\_available\_teams

```python
def write_available_teams(teams: AvailableTeams,
                          filename: PathOrStr,
                          stderr_file: TextIO = sys.stderr) -> None
```

Validate and write an available workforce to a JSON file.

**Arguments**:

- `teams` - The workforce to store.
- `filename` - Destination JSON configuration file.
- `stderr_file` - Stream used for user-facing diagnostics.

<a id="backlogops.available_teams_config.read_available_teams"></a>

#### read\_available\_teams

```python
def read_available_teams(
        filename: PathOrStr,
        stderr_file: TextIO = sys.stderr,
        *,
        ok_to_use_defaults: bool = False) -> AvailableTeamsConfig
```

Read an available workforce from a JSON configuration file.

**Arguments**:

- `filename` - Source JSON configuration file.
- `stderr_file` - Stream used for user-facing diagnostics.
- `ok_to_use_defaults` - Whether the file may lack values, which then
  keep their defaults. Running commands read strictly; an editor
  may not.
  

**Returns**:

  The loaded workforce. The returned object is an ``AvailableTeams``.

<a id="backlogops.release_backlog_updates"></a>

# backlogops.release\_backlog\_updates

Interaction between releases and backlogs.

<a id="backlogops.release_backlog_updates.ReleaseChange"></a>

## ReleaseChange Objects

```python
@dataclass
class ReleaseChange()
```

A change of the release a backlog item is delivered in.

Both releases are optional, because a backlog item may carry no
release before the change and may end up with no release after it.

<a id="backlogops.release_backlog_updates.BacklogReleaseChange"></a>

## BacklogReleaseChange Objects

```python
class BacklogReleaseChange(NamedTuple)
```

A change of a backlog with changes to releases.

<a id="backlogops.release_backlog_updates.ReleaseDateChange"></a>

## ReleaseDateChange Objects

```python
@dataclass
class ReleaseDateChange()
```

A change of a release date.

Both dates are optional, because a release may have had no date
before the change and may have no date after it.

<a id="backlogops.release_backlog_updates.ReleasesAndDateChanges"></a>

## ReleasesAndDateChanges Objects

```python
class ReleasesAndDateChanges(NamedTuple)
```

Releases and their date changes.

<a id="backlogops.release_backlog_updates.estimate_release_dates"></a>

#### estimate\_release\_dates

```python
def estimate_release_dates(
        releases: Releases,
        backlog: Backlog,
        stderr_file: TextIO = sys.stderr) -> ReleasesAndDateChanges
```

Find estimated release dates from backlog item estimates.

For each release, the estimated date is set to the latest estimated
ready date of the backlog items assigned to the release that still
need work, that is the items that are neither done nor rejected. A
release with no such item gets no estimated date (``None``). A
release with such an item that has no estimated ready date, which an
estimate leaves for an item it cannot date, gets no estimated date
either, since it is never ready, and that is reported naming the
release and the items. A change is recorded only for a release whose
estimated date actually changes.

**Arguments**:

- `releases` - The releases to find the estimated dates for.
  The argument is not modified.
- `backlog` - The already estimated backlog to find the estimated dates
  from. The argument is not modified.
- `stderr_file` - The file to report a release that gets no date for
  an undated item to.
  

**Returns**:

  The releases with updated estimated dates and a record of how
  the estimated release dates were changed.

<a id="backlogops.release_backlog_updates.release_plan_on_estimate"></a>

#### release\_plan\_on\_estimate

```python
def release_plan_on_estimate(releases: Releases,
                             buffer: timedelta) -> ReleasesAndDateChanges
```

Set the planned release dates from the estimated release dates.

For each release the planned date is set to the estimated date plus
the buffer. A release with no estimated date gets no planned date
(``None``), as there is nothing to base the plan on. A change is
recorded only for a release whose planned date actually changes.

**Arguments**:

- `releases` - The releases to set the planned release dates for.
  The argument is not modified.
- `buffer` - The buffer or slack to add to the estimated release dates
  to get the planned release dates. Must not be negative.
  

**Returns**:

  The releases with updated planned release dates and a record of
  how the planned release dates were changed.
  

**Raises**:

- `ValueError` - If the buffer is negative.

<a id="backlogops.release_backlog_updates.adjust_release_content"></a>

#### adjust\_release\_content

```python
def adjust_release_content(releases: Releases, backlog: Backlog,
                           buffer: timedelta) -> BacklogReleaseChange
```

Adjust the release content to fit the planned release dates.

Each backlog item that carries an estimated ready date is placed in
the earliest release whose planned date is on or after the item's
estimated ready date plus the buffer. This pushes an item to a later
release when it no longer fits its current one, pulls it to an earlier
release when it now fits sooner, and assigns an item that has no
release yet to the release it is ready in time for. An item that no
planned release is late enough for is left out of every release (its
release becomes ``None``). An item with no estimated ready date keeps
its current release, as there is no basis to place it. A change is
recorded only for an item whose release actually changes.

**Arguments**:

- `releases` - The releases to fit the items into. The argument is not
  modified.
- `backlog` - The already estimated backlog to adjust. The argument is
  not modified.
- `buffer` - The buffer or slack added to the estimated ready dates to
  gain confidence that an item fits a release. Must not be
  negative.
  

**Returns**:

  The backlog with updated release content and a record of how the
  release content was changed.
  

**Raises**:

- `ValueError` - If the buffer is negative.

<a id="backlogops.jira_search"></a>

# backlogops.jira\_search

Read every issue of a Jira search, paging over large backlogs.

Jira returns the issues matching a Jira Query Language filter in pages, so
a backlog of many thousands of issues arrives over many requests.
:func:`search_all_issues` reads every page and returns all the issues. A
Cloud connection is paged with the token-based search endpoint and a
server connection with the offset-based one, chosen by the ``is_cloud``
flag the caller already knows from the Jira connection configuration.
Progress is reported once a read spans more than one page, so a small read
stays silent while a large read shows that it is making progress.

<a id="backlogops.jira_search.search_all_issues"></a>

#### search\_all\_issues

```python
def search_all_issues(client: JIRA,
                      is_cloud: bool,
                      jql: str,
                      fields: Sequence[str],
                      *,
                      stderr_file: TextIO = sys.stderr) -> list[object]
```

Return every issue matching a filter, reading all pages.

**Arguments**:

- `client` - The live Jira client to search with.
- `is_cloud` - Whether the connection is a Cloud connection, so the
  token-based search endpoint is used instead of the offset one.
- `jql` - The Jira Query Language filter to run.
- `fields` - The Jira field ids to fetch for each issue.
- `stderr_file` - Stream used for progress messages.
  

**Returns**:

  The issues matching the filter, read from every page.

<a id="backlogops.releases"></a>

# backlogops.releases

Releases related to a backlog.

<a id="backlogops.releases.Release"></a>

## Release Objects

```python
@dataclass
class Release()
```

A release of some BacklogItems.

A release groups backlog items that are delivered together. A
backlog item refers to its release by name through its ``release``
field, so the release name is a stable human-facing label.

Fields:
    name: The name of the release. Required. Must be unique among
          the releases. Must not be empty, must not start or end
          with whitespace, and must not contain tabs, newlines or
          control characters.
    planned_date: The planned date of the release. Optional.
                  The date that is communicated to the customer.
    estimated_date: The estimated date of the release. Optional.
                    The date that the content of the release is
                    estimated to be ready. The estimated date and
                    the planned date are independent of each other;
                    no ordering between them is required.

<a id="backlogops.releases.Release.check_consistency"></a>

#### check\_consistency

```python
def check_consistency(stderr_file: TextIO = sys.stderr) -> None
```

Check the internal consistency of the release.

The field types are verified and the name is checked to be a
well formed label. Uniqueness of the name among several releases
is not checked here; that is done by :func:`check_releases`.

**Arguments**:

- `stderr_file` - The file to report errors to.
  

**Raises**:

- `TypeError` - If a field has the wrong type.
- `ValueError` - If the name violates the label syntax constraint.

<a id="backlogops.releases.report_unknown_keys"></a>

#### report\_unknown\_keys

```python
def report_unknown_keys(unknown: set[str],
                        stderr_file: TextIO = sys.stderr) -> NoReturn
```

Report unknown release input keys and raise ``KeyError``.

**Arguments**:

- `unknown` - The input keys that match no field of :class:`Release`.
- `stderr_file` - The file to report the error to.
  

**Raises**:

- `KeyError` - Always, after reporting the message.

<a id="backlogops.releases.get_release"></a>

#### get\_release

```python
def get_release(data: dict[str, object],
                stderr_file: TextIO = sys.stderr,
                strict: bool = True) -> Release
```

Get a release from a dictionary.

The dictionary is expected to hold the mandatory ``name`` field and
may hold the optional ``planned_date`` and ``estimated_date``
fields. Date fields given as ISO 8601 strings (such as
``'2026-06-12'``) are converted to ``date`` objects.

**Arguments**:

- `data` - The dictionary to get the release from.
- `stderr_file` - The file to report errors to.
- `strict` - When True (the default), any input key that matches no
  field of :class:`Release` is an error. When False such
  keys are silently ignored.
  

**Returns**:

  The release.
  

**Raises**:

- `KeyError` - If the mandatory ``name`` field is missing, or if
  ``strict`` is True and the data has a key that is not a
  release field.
- `TypeError` - If a field has a type that cannot be converted.

<a id="backlogops.releases.get_releases"></a>

#### get\_releases

```python
def get_releases(datalist: list[dict[str, object]],
                 stderr_file: TextIO = sys.stderr,
                 strict: bool = True) -> Releases
```

Get a list of releases from a list of dictionaries.

Each dictionary is converted to a release as documented for
:func:`get_release`, with the same ``strict`` handling of keys that
do not match a release field.

**Arguments**:

- `datalist` - The list of dictionaries to get the releases from.
- `stderr_file` - The file to report errors to.
- `strict` - Passed to :func:`get_release` for each dictionary. When
  True (the default), unknown keys are an error; when
  False they are ignored.
  

**Returns**:

  The list of releases.
  

**Raises**:

- `KeyError` - If a mandatory ``name`` field is missing, or if
  ``strict`` is True and a dictionary has a key that is not a
  release field.
- `TypeError` - If a field has a type that cannot be converted.

<a id="backlogops.releases.check_releases"></a>

#### check\_releases

```python
def check_releases(releases: Releases,
                   stderr_file: TextIO = sys.stderr) -> None
```

Check the internal consistency of a list of releases.

Every release is checked for internal consistency as documented for
:meth:`Release.check_consistency`, and the release names are checked
to be unique.

**Arguments**:

- `releases` - The list of releases to check.
- `stderr_file` - The file to report errors to.
  

**Raises**:

- `TypeError` - If a field has the wrong type.
- `ValueError` - If a name violates the label syntax constraint, or
  if two releases share the same name.

<a id="backlogops.releases.order_releases_by_date"></a>

#### order\_releases\_by\_date

```python
def order_releases_by_date(releases: Releases,
                           by_estimated: bool = False,
                           stderr_file: TextIO = sys.stderr) -> Releases
```

Order a list of releases by date.

The releases are ordered by the planned date, or the estimated date if
``by_estimated`` is True. A release with a None date is placed at the end
of the list. Releases with the same date will keep their original order.

**Arguments**:

- `releases` - The list of releases to order.
- `by_estimated` - If True, order by the estimated date instead of the
  planned date. Default is False.
- `stderr_file` - The file to report errors to.
  

**Returns**:

  The ordered list of releases.

<a id="backlogops.duration_text"></a>

# backlogops.duration\_text

Read and write a remaining time as text.

A remaining time is ideal focused person work time, which is easy to
confuse with calendar time. What is written is therefore always hours,
minutes and seconds, such as ``102:30:00``, so that nobody has to guess
what a day or a week means. What is read may also start with whole weeks
and days, such as ``1w 1d 02:30:00``, where a day is 24 hours and a week
is 7 days, so that a large value is quick to type.

Both directions use the duration text of TableIO (``parse_timedelta`` and
``format_timedelta`` with ``HMS_STRING``), so a remaining time looks the
same in a configuration file, in the GUI and in a CSV file written with
TableIO's default duration fallback.

<a id="backlogops.duration_text.parse_duration"></a>

#### parse\_duration

```python
def parse_duration(text: str) -> Optional[timedelta]
```

Return the remaining time a text says, or None when it says none.

The text is read by TableIO's ``parse_timedelta``: hours, minutes and
seconds (``2:30:00``, ``25:30:00``, ``00:00:01.5``), optionally after
whole weeks and days (``1w 1d 2:30:00``, ``1 week 2 days 00:00:00``),
or the ``str(timedelta)`` form (``1 day, 1:30:00``). A day is 24 hours
and a week is 7 days. A bare number is refused, because it does not
say whether it counts seconds, hours or days, and so is a negative
remaining time.

**Arguments**:

- `text` - The text to read.
  

**Returns**:

  The remaining time, or None when the text is empty, a bare
  number, not a duration TableIO can read, too large for a
  ``timedelta``, or negative.

<a id="backlogops.duration_text.format_duration"></a>

#### format\_duration

```python
def format_duration(duration: timedelta) -> str
```

Return a remaining time as hours, minutes and seconds.

The hours are not split into days, so 1 day and 1.5 hours is written
as ``25:30:00``. The hours have at least two digits, and a fraction of
a second is kept (``00:00:01.5``), as TableIO's ``HMS_STRING`` writes
it.

**Arguments**:

- `duration` - The remaining time to write. A negative one, which a
  valid remaining time never is, gets a leading ``-``.
  

**Returns**:

  The text ``HH:MM:SS``, with as many hour digits as needed.

<a id="backlogops.jira_read"></a>

# backlogops.jira\_read

Read a backlog and its releases from Jira into BacklogReleases.

A configured :class:`JiraPreset` names the connection, the backlog and
release column maps, the default project and the default issue filter.
:func:`read_backlog_from_jira` takes a live client from a
:class:`backlogops.jira_connect.JiraConnections` pool, runs the issue
filter (Jira Query Language) to read the backlog items, reads the project
versions to read the releases, and maps each Jira attribute to an
internal field through the preset's column maps. Custom field display
names in a column map (such as 'Story point estimate') are resolved to
their field ids through the live custom field list of the Jira instance.
Only the fields named by the column map are fetched, and the issues are
read page by page through :func:`backlogops.jira_search.search_all_issues`,
so a backlog of many thousands of items is read in full without fetching
every field of every issue. An issue whose story point field is empty
reads as a backlog item nobody has estimated yet, carrying no story
points rather than zero of them, so that a forecast counts it as what
the configured default story points guess for its level. A remaining
time is read as the raw seconds Jira stores, and an empty remaining
estimate reads as none. The remaining time is read only while remaining
time estimates are used, so a backlog estimated in story points alone
does not pick up Jira time tracking values; its field is then not even
fetched.

The caller may override the preset's filter for one read. When no filter
is configured at all, the default filter selects every issue in the
default project, ordered by rank, while the releases always come from the
default project's versions.

<a id="backlogops.jira_read.is_appendable_jira_field"></a>

#### is\_appendable\_jira\_field

```python
def is_appendable_jira_field(name: str) -> bool
```

Return whether duplicate Jira values should be appended.

<a id="backlogops.jira_read.build_backlog_releases"></a>

#### build\_backlog\_releases

```python
def build_backlog_releases(
        issues: Iterable[object],
        versions: Iterable[object],
        fields_list: Iterable[Mapping[str, object]],
        *,
        backlog_map: JiraColumnMap,
        release_map: JiraColumnMap,
        levels: Optional[Levels] = None,
        status_map: Optional[dict[str, Status]] = None,
        stderr_file: TextIO = sys.stderr) -> BacklogReleases
```

Build a BacklogReleases from fetched Jira issues and versions.

Each issue is mapped through ``backlog_map`` into a backlog item, with
a string level resolved through ``levels`` and a string status matched
through ``status_map``; each version is mapped through ``release_map``
into a release. The issue attributes are read relative to the issue
itself and its ``fields``, while a version is read relative to itself.

**Arguments**:

- `issues` - The Jira issues to map into backlog items.
- `versions` - The Jira versions to map into releases.
- `fields_list` - The Jira field descriptors, used to resolve custom
  field display names to their ids.
- `backlog_map` - The internal-field to Jira attribute path map for the
  backlog items.
- `release_map` - The internal-field to Jira attribute path map for the
  releases.
- `levels` - The levels used to resolve a string level, or None for the
  default levels.
- `status_map` - Extra status names mapped to Status members, or None.
- `stderr_file` - Stream used for user-facing diagnostics.
  

**Returns**:

  The backlog and releases read from Jira.

<a id="backlogops.jira_read.resolve_jql"></a>

#### resolve\_jql

```python
def resolve_jql(preset: JiraPreset, filter_override: Optional[str]) -> str
```

Return the Jira Query Language filter to run for a preset.

A non-empty override wins over the preset's default filter, and an
empty filter falls back to the default project filter.

**Arguments**:

- `preset` - The preset that carries the default filter and project.
- `filter_override` - A filter to use instead of the preset's, or None.
  

**Returns**:

  The filter to run.
  

**Raises**:

- `ValueError` - If no filter and no default project are configured.

<a id="backlogops.jira_read.read_backlog_from_jira"></a>

#### read\_backlog\_from\_jira

```python
def read_backlog_from_jira(
        connections: JiraConnections,
        preset_name: str,
        *,
        filter_override: Optional[str] = None,
        levels: Optional[Levels] = None,
        status_map: Optional[dict[str, Status]] = None,
        use_remaining_time: bool = False,
        stderr_file: TextIO = sys.stderr) -> BacklogReleases
```

Read a backlog and its releases from Jira using a named preset.

The preset names the connection and the backlog and release column
maps, all looked up in the pool's configuration. The client is taken
from ``connections``, so repeated reads and writes reuse it. The
issues come from the resolved filter and the releases from the default
project's versions. A mapped remaining time is read, and its Jira
field fetched, only when ``use_remaining_time`` is True.

**Arguments**:

- `connections` - The pool of live Jira clients and the configuration
  holding the preset, connection and column maps.
- `preset_name` - The name of the Jira preset to use.
- `filter_override` - A Jira filter to use instead of the preset's.
- `levels` - The levels used to resolve a string level, or None for the
  default levels.
- `status_map` - Extra status names mapped to Status members, or None.
- `use_remaining_time` - Whether remaining time estimates are used, as
  ``enable_remaining_time`` in the configuration says. When
  False the backlog items carry no remaining time.
- `stderr_file` - Stream used for user-facing diagnostics.
  

**Returns**:

  The backlog and releases read from Jira.
  

**Raises**:

- `KeyError` - If the preset or a referenced connection or map is
  missing.
- `ValueError` - If no filter and no default project are configured.

<a id="backlogops.jira_read.read_jira_from_config"></a>

#### read\_jira\_from\_config

```python
def read_jira_from_config(config: BacklogOpsConfig,
                          preset_name: str,
                          *,
                          filter_override: Optional[str] = None,
                          passphrase: Optional[Callable[[], str]] = None,
                          stderr_file: TextIO = sys.stderr) -> BacklogReleases
```

Read from Jira using the config's Jira settings, levels and status map.

The remaining time is read when the configuration enables remaining
time estimates.

A fresh :class:`JiraConnections` pool is opened for the read. A caller
that reads and writes several times should instead build one pool and
pass it to :func:`read_backlog_from_jira` and
:func:`backlogops.jira_write.add_backlog_to_jira` to reuse connections.

**Arguments**:

- `config` - The backlog-ops configuration to take the Jira settings,
  levels and status map from.
- `preset_name` - The name of the Jira preset to use.
- `filter_override` - A Jira filter to use instead of the preset's.
- `passphrase` - Called to obtain the pass phrase for an encrypted
  token; not called for a clear token.
- `stderr_file` - Stream used for user-facing diagnostics.
  

**Returns**:

  The backlog and releases read from Jira.

<a id="backlogops.table_rows"></a>

# backlogops.table\_rows

Convert backlog items and releases to and from table rows.

A backlog item or a release is represented in a table as one row keyed by
its internal field name. These conversions are shared by the file IO and
by the formatting of table data, so they live in their own module to keep
the dependency order between those parts simple.

<a id="backlogops.table_rows.BACKLOG_FIELDS"></a>

#### BACKLOG\_FIELDS

Internal backlog column names, in a stable write order.

<a id="backlogops.table_rows.RELEASE_FIELDS"></a>

#### RELEASE\_FIELDS

Internal release column names, in a stable write order.

<a id="backlogops.table_rows.LEVEL_COLUMN"></a>

#### LEVEL\_COLUMN

Default column name carrying the numeric backlog item level.

<a id="backlogops.table_rows.LEVEL_NAME_COLUMN"></a>

#### LEVEL\_NAME\_COLUMN

Default column name carrying the named backlog item level.

<a id="backlogops.table_rows.REMAINING_TIME_COLUMN"></a>

#### REMAINING\_TIME\_COLUMN

Internal column name carrying the remaining time of a backlog item.

<a id="backlogops.table_rows.apply_column_map"></a>

#### apply\_column\_map

```python
def apply_column_map(row: Mapping[str, _Cell],
                     names: Mapping[str, Optional[str]]) -> dict[str, _Cell]
```

Return one row with its columns renamed or dropped by a name map.

Three cases are honoured for each column name: a name absent from the
map is kept unchanged, a name mapped to another string is renamed, and
a name mapped to None drops that column from the row.

<a id="backlogops.table_rows.map_column_order"></a>

#### map\_column\_order

```python
def map_column_order(order: list[str],
                     names: Mapping[str, Optional[str]]) -> list[str]
```

Return a column order with names renamed or dropped by a name map.

The same three cases as :func:`apply_column_map` are honoured, so the
order stays consistent with rows passed through that function.

<a id="backlogops.table_rows.omittable_columns"></a>

#### omittable\_columns

```python
def omittable_columns(order: list[str], omit_none_column: bool,
                      use_remaining_time: bool) -> list[str]
```

Return the columns to leave out when they are empty on every row.

With ``omit_none_column`` every column may be left out. Otherwise only
the remaining time column may, and only while remaining time estimates
are not used, so that a backlog estimated in story points gets no
empty remaining time column, while a remaining time read from a file
is still written back.

**Arguments**:

- `order` - The column names of the table.
- `omit_none_column` - Whether any column that is empty on every row
  is left out.
- `use_remaining_time` - Whether remaining time estimates are used.
  

**Returns**:

  The column names, from ``order``, that may be left out.

<a id="backlogops.table_rows.drop_empty_columns"></a>

#### drop\_empty\_columns

```python
def drop_empty_columns(
        rows: DictData[ValueFmt], order: list[str],
        candidates: Collection[str]) -> tuple[DictData[ValueFmt], list[str]]
```

Return rows and order without the candidates empty on every row.

A cell counts as empty when its value is None or an empty string, so
an empty dependency list is empty too. A row without the column
counts as empty. With no rows every candidate is empty.

**Arguments**:

- `rows` - The formatted rows of the table.
- `order` - The column order of the table.
- `candidates` - The columns that may be left out, as returned by
  :func:`omittable_columns`.
  

**Returns**:

  The rows and the column order without the dropped columns.

<a id="backlogops.table_rows.item_to_row"></a>

#### item\_to\_row

```python
def item_to_row(item: BacklogItem) -> dict[str, Value]
```

Return one backlog item as a row keyed by internal field name.

<a id="backlogops.table_rows.release_to_row"></a>

#### release\_to\_row

```python
def release_to_row(release: Release) -> dict[str, Value]
```

Return one release as a row keyed by internal field name.

<a id="backlogops.table_rows.row_to_item"></a>

#### row\_to\_item

```python
def row_to_item(row: Mapping[str, object],
                levels: Optional[Levels] = None,
                status_map: Optional[dict[str, Status]] = None,
                stderr_file: TextIO = sys.stderr) -> BacklogItem
```

Return a backlog item from a row keyed by internal field name.

A string status is matched case-insensitively against ``status_map``
before the built-in status-name matching, as documented for
:func:`backlogops.backlog.get_backlog_item`. A row with no story
points cell, or with an empty one, makes an item nobody has
estimated yet rather than an item of no size. The same holds for the
remaining time cell.

<a id="backlogops.table_rows.row_to_release"></a>

#### row\_to\_release

```python
def row_to_release(row: Mapping[str, object],
                   stderr_file: TextIO = sys.stderr) -> Release
```

Return a release from a row keyed by internal field name.

<a id="backlogops.table_rows.display_level_order"></a>

#### display\_level\_order

```python
def display_level_order(order: list[str], display: LevelDisplay) -> list[str]
```

Return a column order with the level column expanded for display.

The single internal ``level`` column is replaced by the numeric
column, the named column, or both, as chosen by ``display``. Every
other column is kept in place.

<a id="backlogops.table_rows.display_level_rows"></a>

#### display\_level\_rows

```python
def display_level_rows(rows: DictData[ValueFmt],
                       levels: Levels,
                       display: LevelDisplay,
                       stderr_file: TextIO = sys.stderr) -> DictData[ValueFmt]
```

Return rows with the level column expanded for display.

Each row's single internal ``level`` cell becomes the numeric column,
the named column, or both, as chosen by ``display``. A level number
with no configured name is shown as its number, and one information
message then lists those numbers.

<a id="backlogops.table_rows.fold_level_name"></a>

#### fold\_level\_name

```python
def fold_level_name(rows: DictData[Value],
                    stderr_file: TextIO = sys.stderr) -> None
```

Fold a ``level name`` column into the ``level`` column in place.

When a row has both columns the numeric ``level`` column is kept and
the ``level name`` column is discarded. When only the ``level name``
column is present its value becomes the level, to be resolved by the
item conversion. The ``level name`` column is always removed so it is
never stored as an extra field. One information message is printed
when both columns appeared together.

<a id="backlogops.jira_update_backlog"></a>

# backlogops.jira\_update\_backlog

Update backlog items in Jira from an internal backlog.

:func:`update_backlog_in_jira` changes each Jira issue whose key matches an
internal backlog item so that a chosen subset of its mapped fields matches
the item. Only the fields named in ``fields_to_update`` are touched; the
identity field ``key`` and the issue type (``level``) are never changed on
an existing issue. For each selected field the current Jira value is read
through the write column map and compared to the item's value, so only the
fields that actually differ are written; an item whose selected fields
already match is reported as already correct and its issue is not touched.
An empty internal value is left unset, so an empty value never clears a
Jira field. The story points are the exception: an item nobody has
estimated yet clears the story points in Jira, because carrying no
estimate is as much a fact about the item as a number is. A mapped
remaining time is updated only while remaining time estimates are used,
and it is compared and written as the whole minutes Jira keeps; an item
with no remaining time leaves Jira's estimate as it is.

The selected fields are written in the same way they are read: a settable
field (summary, description, story points, team, fix version) through an
issue update, the remaining time as a time tracking edit (see
:mod:`backlogops.jira_write_time`, as the paths it is read from are
read-only), the status through a workflow transition, the parent through
the mapped parent field, and each dependency through Jira issue links. How
links are reconciled is chosen by :class:`LinkUpdate`: ``ADD_MISSING``
only creates the links that are missing, while ``RECONCILE`` also removes
the Jira links (and clears the parent) that the backlog no longer has.

A backlog item whose key is not present in Jira is handled by the chosen
:class:`OnMissingKey` policy: ``RAISE`` raises :class:`ItemNotInJiraError`
before anything is changed, ``IGNORE`` leaves the missing item alone, and
``ADD`` creates it exactly as :func:`add_backlog_to_jira` would, writing
all of its mapped fields. When items are added their assigned Jira keys are
used to remap the parent and dependency keys of the updated items, so an
updated item that referred to a newly added item links to its Jira key.
A field value Jira refuses is collected in the result's ``failed_fields``
list with a concise reason and does not stop the rest of that item's
update: Jira applies an update as a whole, so a refused update is retried
one field at a time and only the values Jira really refuses are lost. An
edit screen that cannot be read leaves that item's fields refused and the
remaining items are still processed. Because a release the project has no
version of is such a refused value, the releases of the items to update
are checked against the project's versions and the unknown ones are
reported before anything is changed. The argument backlog is never
modified.

<a id="backlogops.jira_update_backlog.LinkUpdate"></a>

## LinkUpdate Objects

```python
class LinkUpdate(Enum)
```

How to reconcile an item's links when updating it in Jira.

``ADD_MISSING`` only creates the dependency links that are missing and
sets a parent that is not set; existing Jira links are left alone.
``RECONCILE`` also removes the Jira links the backlog no longer has and
clears a parent the backlog no longer has, so the links match exactly.

<a id="backlogops.jira_update_backlog.UpdatedBacklogInJira"></a>

## UpdatedBacklogInJira Objects

```python
class UpdatedBacklogInJira(NamedTuple)
```

The result of updating backlog items in Jira.

Fields:
    updated: Keys of the items already in Jira that had at least one
        selected field changed.
    already_correct: Keys of the items already in Jira whose selected
        fields already matched, so no change was made.
    ignored: Keys of the items not present in Jira and left untouched
        under the ``IGNORE`` policy.
    failed_fields: The field values Jira refused to set on an
        existing issue, each with a concise reason; the rest of that
        item's update was still applied.
    status_mismatch: Updated items whose status could not be
        transitioned to a Jira status matching the item's status.
    failed_links: The parent and dependency links Jira refused to write
        or remove while updating existing items, each with a reason.
    added: The result of adding the items not present in Jira under the
        ``ADD`` policy, empty under the other policies. It carries the
        key map used to rekey the shown backlog for the added items.

<a id="backlogops.jira_update_backlog.update_backlog_in_jira"></a>

#### update\_backlog\_in\_jira

```python
def update_backlog_in_jira(
        connections: JiraConnections,
        preset_name: str,
        backlog: Backlog,
        *,
        on_missing_key: OnMissingKey,
        fields_to_update: list[str],
        link_update: LinkUpdate = LinkUpdate.RECONCILE,
        rank_anchor: Optional[JiraRankAnchor] = None,
        levels: Optional[Levels] = None,
        status_map: Optional[dict[str, Status]] = None,
        use_remaining_time: bool = False,
        stderr_file: TextIO = sys.stderr) -> UpdatedBacklogInJira
```

Update the backlog items in Jira, matching a Jira issue by its key.

Every item's key is looked up in Jira. In ``RAISE`` mode, if any key is
not present the function raises before changing anything. Items not
present are added in ``ADD`` mode (writing all of their mapped fields,
as :func:`add_backlog_to_jira` does) and left alone in ``IGNORE`` mode.
Each matched issue has the selected fields updated: only the fields
named in ``fields_to_update`` that are mapped for writing and are not
the key or the issue type, and among those only the ones whose current
Jira value differs from the item. An empty internal value is left
unset, except for the story points, which an item nobody has
estimated yet clears in Jira. The status is set by a transition,
the parent by the mapped parent field, and the dependencies by Jira
issue links reconciled per ``link_update``. A field value Jira refuses
is collected in ``failed_fields`` with a concise reason, the rest of
that item's update is still applied, and the other items are still
processed. The argument backlog is never modified.

**Arguments**:

- `connections` - The pool of live Jira clients and the configuration
  holding the preset, connection and backlog write column map.
- `preset_name` - The name of the Jira preset to use.
- `backlog` - The backlog items to update. Not modified.
- `on_missing_key` - Whether to raise, ignore or add when a key is not
  present in Jira.
- `fields_to_update` - The internal field names to update. Names that
  are not mapped for writing, or that are the key or the issue
  type, are ignored. Use :func:`updatable_backlog_fields` for the
  full set of updatable fields of a preset.
- `link_update` - Whether to only add missing links or also remove the
  Jira links the backlog no longer has.
- `rank_anchor` - When given, the backlog items present in Jira are also
  ranked in Jira in the backlog order, at this anchor; None (the
  default) leaves the Jira rank order alone. A ranking Jira
  refuses is reported as a warning and does not undo the update.
- `levels` - The levels used to resolve the issue type when adding a
  missing item, or None for the default levels.
- `status_map` - Extra Jira status names mapped to internal statuses,
  used to reconcile a status, or None for the built-in matching.
- `use_remaining_time` - Whether remaining time estimates are used, as
  ``enable_remaining_time`` in the configuration says. When
  False (the default) a mapped remaining time is not updated,
  and not written for an added item either.
- `stderr_file` - Stream used for user-facing diagnostics.
  

**Returns**:

  The keys of the updated, already-correct and ignored items, the
  field values Jira refused, the status mismatches and failed links
  of the updated items, and the add result for any added items.
  

**Raises**:

- `KeyError` - If the preset or a referenced connection or map is
  missing.
- `UnknownIssueTypeError` - In ``ADD`` mode, if an added item's issue
  type is not valid in the project.
- `ItemNotInJiraError` - In ``RAISE`` mode, if any key is not present in
  Jira.

<a id="backlogops.jira_update_backlog.updatable_backlog_fields"></a>

#### updatable\_backlog\_fields

```python
def updatable_backlog_fields(connections: JiraConnections,
                             preset_name: str,
                             *,
                             use_remaining_time: bool = False) -> list[str]
```

Return the internal fields a preset can update on an existing issue.

These are the fields mapped in the preset's backlog write map, minus
the key and the issue type (level), which are never changed on an
existing issue, and minus the remaining time unless remaining time
estimates are used. The order follows the write map. This is the set the
CLI ``all`` value and the GUI checkbox list offer, and the set
:func:`update_backlog_in_jira` intersects ``fields_to_update`` with.

**Arguments**:

- `connections` - The pool holding the configuration with the preset.
- `preset_name` - The name of the Jira preset to use.
- `use_remaining_time` - Whether remaining time estimates are used, as
  ``enable_remaining_time`` in the configuration says.
  

**Returns**:

  The updatable internal field names, in write-map order.
  

**Raises**:

- `KeyError` - If the preset or its backlog write map is missing.

<a id="backlogops.jira_update_backlog.format_backlog_updates"></a>

#### format\_backlog\_updates

```python
def format_backlog_updates(result: UpdatedBacklogInJira) -> str
```

Return a listing of the update outcome per backlog item.

The listing opens with a banner naming what did not happen, then shows
the items Jira refused to add and the refused statuses, field values
and links, which combine the updated items with any added items, then
the ignored keys, and last the updated, already-correct and added
items. Each section has a heading with its count, then one line per
entry, or a ``(none)`` line when empty. An item whose field value or
link Jira refused is still among the updated keys, and again in the
section naming what was refused. The CLI prints this text and the GUI
shows it in a copy-pasteable pop-up.

<a id="backlogops.jira_rank_move_keys"></a>

# backlogops.jira\_rank\_move\_keys

Move named issues to a chosen anchor of a Jira backlog by rank.

A backlog in Jira is the set of issues a filter reads in their Jira rank
order. :func:`jira_rank_move_keys` moves the named issues to a chosen
:class:`~backlogops.jira_rank_backlog.JiraRankAnchor` of that backlog and
leaves every other issue in its existing Jira rank order.

By default only the named issues are moved, in the order they are listed.
When relations are honoured the moved block is instead the named issues,
all their descendants (the items below them in the parent and child
hierarchy) and their dependencies: for a top or first-key anchor the
prerequisites of the block are pulled along, so everything the named issues
need is ranked before them, and for a bottom or last-key anchor the
dependents are pulled along, so everything that needs the named issues is
ranked after them. That block is ordered by
:func:`backlogops.order_by_dependencies.order_by_dependencies`, so a parent
is ranked before its child and a prerequisite before its dependent. The new
order is written to Jira through
:func:`backlogops.jira_rank_by_keys.jira_rank_by_keys_raw`.

<a id="backlogops.jira_rank_move_keys.RankedInJira"></a>

## RankedInJira Objects

```python
class RankedInJira(NamedTuple)
```

The result of moving named issues in the Jira rank order.

Fields:
    keys_ranked_ok: The named issue keys that were found in the backlog
                    and re-ranked in Jira.
    keys_not_in_jira: The named issue keys that do not exist in Jira.
    keys_not_in_filter: The named issue keys that exist in Jira but
                        were not read by the filter, so they are not
                        part of the backlog.

<a id="backlogops.jira_rank_move_keys.jira_rank_move_keys"></a>

#### jira\_rank\_move\_keys

```python
def jira_rank_move_keys(connections: JiraConnections,
                        preset_name: str,
                        issue_keys: Sequence[str],
                        *,
                        filter_override: Optional[str] = None,
                        anchor: JiraRankAnchor = JiraRankAnchor.BACKLOG_TOP,
                        honor_relations: bool = False,
                        levels: Optional[Levels] = None,
                        status_map: Optional[dict[str, Status]] = None,
                        stderr_file: TextIO = sys.stderr) -> RankedInJira
```

Move named issues to a chosen anchor of a Jira backlog by rank.

The preset names the connection and the column maps, and its filter
(or ``filter_override`` when given) reads the backlog in its Jira rank
order. By default only the named issues are moved, in the order they are
listed. When ``honor_relations`` is set the named issues, their
descendants and their dependencies are moved as one block, ordered so
that a parent is ranked before its child and a prerequisite before its
dependent. The ``anchor`` chooses where the moved keys land, as
described on :class:`~backlogops.jira_rank_backlog.JiraRankAnchor`.
Every other issue keeps its existing Jira rank order. A named key that
is not part of the backlog is not ranked but reported, either as not
existing in Jira or as excluded by the filter.

**Arguments**:

- `connections` - The pool of live Jira clients and the configuration
  holding the preset.
- `preset_name` - The name of the preset to use.
- `issue_keys` - The keys of the issues to move. Without honouring
  relations they are ranked in this order.
- `filter_override` - A Jira filter to use instead of the preset's. It
  may only order by rank ascending; a missing ORDER BY clause is
  added.
- `anchor` - Where the moved keys land in the Jira rank order.
- `honor_relations` - Whether to also move the descendants and
  dependencies of the named issues and order the block parent
  before child (True), or to rank only the listed keys in the
  listed order (False, the default).
- `levels` - The levels used to resolve a string level, or None for the
  default levels.
- `status_map` - Extra Jira status names mapped to Status members, or
  None. Needed when the Jira statuses are not the built-in names.
- `stderr_file` - Stream used for user-facing diagnostics.
  

**Returns**:

  The keys that were re-ranked and the named keys that were not part
  of the backlog.
  

**Raises**:

- `KeyError` - If the preset or a referenced connection or map is
  missing.
- `BadJiraRankFilter` - If the filter orders by anything but rank.
- `JiraTooManyLoops` - If the ranking does not converge within the loop
  limit.
- `JIRAError` - If a Jira call fails.

<a id="backlogops.jira_rank_move_keys.format_rank_result"></a>

#### format\_rank\_result

```python
def format_rank_result(result: RankedInJira) -> str
```

Return a listing of the ranked, not-in-Jira and not-in-filter keys.

The listing opens with a banner naming the keys that were not ranked,
then shows them, and last the ranked keys. Each section has a heading
with its count, then one indented key per line, or a ``(none)`` line
when it is empty. The CLI prints this text and the GUI shows it in a
copy-pasteable pop-up.

<a id="backlogops.jira_write_format"></a>

# backlogops.jira\_write\_format

Format the result of a Jira operation into a text listing.

These helpers turn the named tuples returned by the add, update, rank,
order and rename operations into a labelled, copy-pasteable listing.
:func:`_build_report` opens a listing with a banner naming what did not
happen, then shows the problem sections, the skipped sections and last
what succeeded. A user who sees only the top of a small pop-up therefore
still sees that not everything was written. Each section shows a heading
with its count, then one line per entry or a ``(none)`` line when it is
empty. The CLI prints the listing and the GUI shows it in a pop-up whose
title it marks using :func:`report_has_problems`.

The functions live apart from the write logic in
:mod:`backlogops.jira_write` so that the write, update and rank modules can
share them without depending on each other in a cycle.

<a id="backlogops.jira_write_format.report_has_problems"></a>

#### report\_has\_problems

```python
def report_has_problems(report: str) -> bool
```

Return whether a formatted Jira listing reports a problem.

A listing where something the user asked for did not happen opens with
the problem banner. The GUI marks the pop-up title of such a listing,
so a user whose log is hidden behind another window still sees that
not everything succeeded.

<a id="backlogops.jira_write_format.format_add_result"></a>

#### format\_add\_result

```python
def format_add_result(result: AddedToJira) -> str
```

Return a listing of the added, present, failed and unmatched items.

The listing opens with a banner naming what Jira refused, then shows
the refused items, field values, statuses and links, and last the
added and already-present items. Each section has a heading with its
count, then one ``key  title`` line per item, or a ``(none)`` line
when the section is empty. An item whose issue was created but whose
field value or link Jira refused is in ``Added to Jira`` and again in
the section naming what was refused. The CLI prints this text and the
GUI shows it in a copy-pasteable pop-up.

<a id="backlogops.ready_date_schedule"></a>

# backlogops.ready\_date\_schedule

Schedule the work on backlog items onto the teams, day by day.

The ready date of a backlog item can be estimated from story points or
from remaining time. Both are the same schedule: the items are worked in
backlog order, each by one team, and a team completes a certain amount
of work on each calendar day. Only the unit of the work differs, so the
estimators describe it with a :class:`WorkModel` and share
:func:`schedule_ready_dates`.

<a id="backlogops.ready_date_schedule.team_hours"></a>

#### team\_hours

```python
def team_hours(teams: AvailableTeams, team: Team, day: date) -> float
```

Return the person work hours a team has on one day.

Each member contributes the hours the person works that day, scaled
by the full-time equivalent the person gives the team that day.
Weekends, holidays and vacation make a member contribute nothing, and
a member who is not a known person contributes nothing either.

**Arguments**:

- `teams` - The workforce holding the persons and the company hours.
- `team` - The team to sum the hours of.
- `day` - The calendar day.
  

**Returns**:

  The summed person work hours, which is never negative.

<a id="backlogops.ready_date_schedule.WorkModel"></a>

## WorkModel Objects

```python
@dataclass(frozen=True)
class WorkModel()
```

How much work each backlog item is and how fast the teams work.

Fields:
    work: The work still to do on each backlog item, by item key, in
        the unit of the capacity. It is never negative, and an item
        whose key is missing is no work.
    capacity: Return the work a team completes on one calendar day,
        in the unit of the work. It is never negative.

<a id="backlogops.ready_date_schedule.schedule_ready_dates"></a>

#### schedule\_ready\_dates

```python
def schedule_ready_dates(backlog: Backlog, available_teams: AvailableTeams,
                         start: date, stderr_file: TextIO,
                         model: WorkModel) -> Backlog
```

Return the backlog with ready dates from scheduling its work.

The backlog items are worked in their given order, from the start
date. Each item is worked by its assigned team, or, when it names no
team, by the team that can do work earliest: the team with the first
day, from where it stands, that it has work to spare, so a team
without capacity takes no such item. Only one team works an item,
and a team works one item at a time. When a team's capacity on a day
covers more than one item, several items finish on the same day. A
parent's date is lifted to be no earlier than its latest child's,
and done and rejected items get no date. An item that cannot be
dated gets no date and a warning, and so does a parent of an item
that is not done or rejected and has no date.

**Arguments**:

- `backlog` - The backlog to date. The argument is not modified.
- `available_teams` - The teams that work the backlog.
- `start` - The day the teams start working.
- `stderr_file` - The file to report warnings to.
- `model` - The work of each item and the daily capacity of a team.
  

**Returns**:

  A new backlog whose items carry the estimated ready date. The
  other fields are copied unchanged from the given items.

<a id="backlogops.remaining_time_config"></a>

# backlogops.remaining\_time\_config

Configuration for using remaining time in backlog operations.

Estimating in story points is recommended, but some development efforts
are required to estimate in remaining time. Enabling remaining time does
not disable story points: a development effort most likely uses one of
them, but may use both, such as while it moves from remaining time to
story points. :class:`RemainingTimeConfig` says whether remaining time is
used at all, what the focus factor of a team without its own is, and what
a backlog item that nobody has estimated counts as: a remaining time for
a backlog item level, and two settings that fill in the levels that are
not given, as described in :mod:`backlogops.level_defaults`. A level
given less than 10 minutes takes no part in any factor.

A remaining time is ideal focused person work time, written as hours,
minutes and seconds, as described in :mod:`backlogops.duration_text`.

<a id="backlogops.remaining_time_config.DefaultRemainingTimeLevel"></a>

## DefaultRemainingTimeLevel Objects

```python
class DefaultRemainingTimeLevel(Config)
```

The default remaining time of a backlog item at one level.

<a id="backlogops.remaining_time_config.DefaultRemainingTimeLevel.__init__"></a>

#### \_\_init\_\_

```python
def __init__(from_json_data_text: Optional[str] = None,
             from_json_filename: Optional[PathOrStr] = None,
             auto_ch_hook: Optional[ConfigAutoChangeHook] = None,
             stderr_file: TextIO = sys.stderr,
             *,
             member_name: Optional[str] = None,
             ok_to_use_defaults: bool = False) -> None
```

Create the default of one level, or read it from JSON.

**Arguments**:

- `from_json_data_text` - Optional JSON text to parse directly.
- `from_json_filename` - Optional JSON file to read.
- `auto_ch_hook` - Hook notified about backward-compatible changes
  made while reading.
- `stderr_file` - Stream used for user-facing diagnostics.
- `member_name` - Path for reaching this object from the top level,
  so that a diagnostic names the whole path. None for an
  object that is a member of nothing.
- `ok_to_use_defaults` - Whether the JSON source may lack values,
  which then keep the defaults assigned here.
  

**Attributes**:

- `level` - The backlog item level this default is for.
- `remaining_time` - What an item of that level counts as in ideal
  focused person work time. (``0:30:00`` means one person
  working focused on only this item for 30 minutes.) In the
  file it is hours, minutes and seconds, such as
  ``02:30:00``. When read it may start with whole weeks and
  days, such as ``1w 1d 2:30:00``, where ``1d`` is 24 hours
  and ``1w`` is 7 days, but the hours, minutes and seconds
  are always given; it is always written as hours, so that
  is written as ``194:30:00``. A bare number is refused.

<a id="backlogops.remaining_time_config.DefaultRemainingTimeLevel.as_float"></a>

#### as\_float

```python
def as_float() -> float
```

Return the remaining time in seconds, for growth to work on.

<a id="backlogops.remaining_time_config.DefaultRemainingTimeLevel.get_validation_plan"></a>

#### get\_validation\_plan

```python
@override
def get_validation_plan(stderr_file: TextIO) -> ValidationPlan
```

Check the level number and the remaining time of one default.

<a id="backlogops.remaining_time_config.DefaultRemainingTimeLevel.serialize_converters"></a>

#### serialize\_converters

```python
@override
def serialize_converters() -> SerializeConverters
```

Write the remaining time as hours, minutes and seconds.

<a id="backlogops.remaining_time_config.RemainingTimeConfig"></a>

## RemainingTimeConfig Objects

```python
class RemainingTimeConfig(LevelDefaults[DefaultRemainingTimeLevel])
```

Configuration for remaining time in backlog operations.

<a id="backlogops.remaining_time_config.RemainingTimeConfig.__init__"></a>

#### \_\_init\_\_

```python
def __init__(from_json_data_text: Optional[str] = None,
             from_json_filename: Optional[PathOrStr] = None,
             auto_ch_hook: Optional[ConfigAutoChangeHook] = None,
             stderr_file: TextIO = sys.stderr,
             *,
             member_name: Optional[str] = None,
             ok_to_use_defaults: bool = False) -> None
```

Create the remaining time configuration, or read it from JSON.

**Arguments**:

- `from_json_data_text` - Optional JSON text to parse directly.
- `from_json_filename` - Optional JSON file to read.
- `auto_ch_hook` - Hook notified about backward-compatible changes
  made while reading.
- `stderr_file` - Stream used for user-facing diagnostics.
- `member_name` - Path for reaching this object from the top level,
  so that a diagnostic names the whole path. None for an
  object that is a member of nothing.
- `ok_to_use_defaults` - Whether the JSON source may lack values,
  which then keep the defaults assigned here.
  

**Attributes**:

- `enable_remaining_time` - Whether remaining time estimates are
  used in backlog operations. If False, the remaining time
  is neither read from nor written to Jira, an empty
  remaining time column is left out of tables, and no
  completion is estimated from remaining time; a remaining
  time read from a file is still written back. The other
  settings are then ignored, although they are still
  validated. Story
  points are used either way, so True means that both kinds
  of estimates are used. Most development efforts are
  better off estimating in story points than in remaining
  time.
- `levels` - The remaining time given for a level, sorted by level
  number while the configuration is validated.
- `interpolate` - Whether a level between two given levels is
  guessed from them.
- `extrapolate` - Whether a level above the highest or below the
  lowest given level is guessed from the two nearest ones.
- `default_focus_factor` - The fraction of the working time of a
  team that counts as focused work on the backlog items,
  for a team that has no focus factor of its own. For
  example, 0.3 means that 30% of the working time counts as
  focused work. The factor also makes up for optimism, or
  pessimism, in the estimates, and common values are from
  0.1 to 0.5. It is from 0.005 to 3.0.
- `_value_for_level` - What each level asked for counts as, in
  seconds, by level number. :meth:`build_cache` puts the
  given levels in it, and a level worked out from them is
  added to it the first time it is asked for.

<a id="backlogops.remaining_time_config.RemainingTimeConfig.get_validation_plan"></a>

#### get\_validation\_plan

```python
@override
def get_validation_plan(stderr_file: TextIO) -> ValidationPlan
```

Check the switch and the focus factor, then the levels.

<a id="backlogops.remaining_time_config.RemainingTimeConfig.check_consistency"></a>

#### check\_consistency

```python
@override
def check_consistency(stderr_file: TextIO = sys.stderr) -> None
```

Check the focus factor and the given levels.

Besides the checks of the levels, the default focus factor must be
within :data:`backlogops.team.FOCUS_FACTOR_RANGE`.

**Arguments**:

- `stderr_file` - The file to report errors to.
  

**Raises**:

- `ValueError` - The focus factor is out of range, a level is given
  twice, or a filled-in level is asked for without two
  levels to work the factor from.

<a id="backlogops.remaining_time_config.RemainingTimeConfig.get_default_time"></a>

#### get\_default\_time

```python
def get_default_time(level: int) -> Optional[timedelta]
```

Return the remaining time a backlog item of one level counts as.

A level given a remaining time of its own counts as that, and any
other level is filled in in seconds as :class:`LevelDefaults`
describes.

**Arguments**:

- `level` - The level of the backlog item to guess the size of.
  

**Returns**:

  The remaining time to count such an item as, or None when the
  configuration says nothing about that level or the guess is
  too large for a ``timedelta``.

<a id="backlogops.io_config"></a>

# backlogops.io\_config

Configuration for reading and writing tables with TableIO.

A backlog and its releases are read from and written to tabular files
(Excel, ODS, CSV, and more) using TableIO. The durable TableIO settings
for one input or one output are stored as a :class:`TioJsonConfig`. On
top of that this module adds per-table column-name maps, so the columns
in a user's file can have other names than the internal field names of
the data model.

An input endpoint is described by an :class:`InputFormatConfig` and an
output endpoint by an :class:`OutputFormatConfig`. Both wrap one
``TioJsonConfig`` and the direction-specific column-name maps:

* an input endpoint carries one map per table, ``backlog_to_internal``
  and ``release_to_internal``, each translating an external file column
  name to an internal field name; several external names may map to the
  same internal field;
* an output endpoint carries one map per table, ``backlog_to_external``
  and ``release_to_external``, each translating an internal field name to
  the external column name to write.

Every input, output and GUI map honours three cases for a column name: a
name absent from the map is read, written or shown unchanged, a name
mapped to another string is renamed, and a name mapped to None drops that
column (for an input map the named file column is discarded).
The :class:`GuiDisplayConfig` carries the same per-table maps and level
display, but no TableIO endpoint, deciding how a backlog and its releases
are shown on screen. An output endpoint and the GUI may both leave out a
column that has no value on any row.

:func:`resolve_input_config` and :func:`resolve_output_config` turn a
command-line value into such a configuration. The value may be empty
(then the format is inferred from the data file name extension), a preset
name (looked up among named presets stored elsewhere, typically in the
backlog-ops configuration file), or the name of a stand-alone configuration
file.

<a id="backlogops.io_config.EXTENSION_FORMATS"></a>

#### EXTENSION\_FORMATS

Map a data file name extension to a TableIO format name.

<a id="backlogops.io_config.PRESET_NAME_RE"></a>

#### PRESET\_NAME\_RE

A configuration value made only of letters and digits is a preset.

<a id="backlogops.io_config.parse_status_input_map"></a>

#### parse\_status\_input\_map

```python
def parse_status_input_map(
        member_name: str,
        raw: object,
        stderr_file: TextIO = sys.stderr) -> dict[str, Status]
```

Return a validated status-name map from raw configuration data.

Each key is an external status name and each value is a Status (or a
Status member name such as ``'IN_PROGRESS'``). Keys must be non-empty
strings and must be unique case-insensitively, because a status name
is matched without regard to case when reading a backlog. Each value
is converted to a Status member.

**Arguments**:

- `member_name` - The member name used in any error message.
- `raw` - The raw configuration value to validate and convert.
- `stderr_file` - The file to report errors to.
  

**Returns**:

  The status names mapped to their Status members.
  

**Raises**:

- `TypeError` - If ``raw`` is not a dict or a value is not a Status.
- `ValueError` - If a key is empty or duplicates another (case-insensitive).

<a id="backlogops.io_config.InputFormatConfig"></a>

## InputFormatConfig Objects

```python
class InputFormatConfig(_FormatConfig)
```

TableIO input endpoint with per-table file-to-internal maps.

The backlog table and the releases table each have their own map from
a file column name to an internal field name (``backlog_to_internal``
and ``release_to_internal``); each honours the three cases of
:func:`backlogops.table_rows.apply_column_map`: a file column absent
from the map is read unchanged, a mapped file column is renamed to the
internal field, and a file column mapped to None is discarded. Several
file columns may map to the same internal field. The maps default to
empty; an older file storing a single ``to_internal`` map has it copied
into both maps, keeping only release-field targets in the releases map.

The ``status_input_map`` maps extra external status names to Status
members (matched case-insensitively when reading), overriding the
global map of the top-level configuration for this preset. It defaults
to empty and is absent from an older file.

<a id="backlogops.io_config.InputFormatConfig.__init__"></a>

#### \_\_init\_\_

```python
def __init__(from_json_data_text: Optional[str] = None,
             from_json_filename: Optional[PathOrStr] = None,
             auto_ch_hook: Optional[ConfigAutoChangeHook] = None,
             stderr_file: TextIO = sys.stderr,
             *,
             member_name: Optional[str] = None,
             ok_to_use_defaults: bool = False) -> None
```

Create the input map defaults, then run the shared constructor.

<a id="backlogops.io_config.InputFormatConfig.get_validation_plan"></a>

#### get\_validation\_plan

```python
@override
def get_validation_plan(stderr_file: TextIO) -> ValidationPlan
```

Check the column maps, then convert the status input map.

<a id="backlogops.io_config.OutputFormatConfig"></a>

## OutputFormatConfig Objects

```python
class OutputFormatConfig(_FormatConfig)
```

TableIO output endpoint with per-table internal-to-external maps.

The backlog table and the releases table each have their own
internal-to-external column-name map (``backlog_to_external`` and
``release_to_external``); each honours the three cases of
:func:`backlogops.table_rows.apply_column_map`. The endpoint also
carries a :class:`LevelDisplay`, deciding whether a backlog item level
is written as its number, its name, or both. The maps default to empty
and the display defaults to :data:`LevelDisplay.BOTH`; any of them may
be absent from an older file, in which case the default applies.
A column that is empty (None or an empty string) on every row is left
out of the written file when :attr:`omit_none_column` is True. It
defaults to False, so that a spreadsheet gets every column, ready for
the user to fill in and read back.

<a id="backlogops.io_config.OutputFormatConfig.__init__"></a>

#### \_\_init\_\_

```python
def __init__(from_json_data_text: Optional[str] = None,
             from_json_filename: Optional[PathOrStr] = None,
             auto_ch_hook: Optional[ConfigAutoChangeHook] = None,
             stderr_file: TextIO = sys.stderr,
             *,
             member_name: Optional[str] = None,
             ok_to_use_defaults: bool = False) -> None
```

Create the output defaults, then run the shared constructor.

<a id="backlogops.io_config.OutputFormatConfig.parse_converters"></a>

#### parse\_converters

```python
@override
def parse_converters() -> dict[str, ParseConverter]
```

Parse the level display member from its enum member name.

<a id="backlogops.io_config.OutputFormatConfig.get_validation_plan"></a>

#### get\_validation\_plan

```python
@override
def get_validation_plan(stderr_file: TextIO) -> ValidationPlan
```

Check the column-name maps and the omit-none-column setting.

<a id="backlogops.io_config.make_input_config"></a>

#### make\_input\_config

```python
def make_input_config(tableio: TioJsonConfig,
                      backlog_to_internal: dict[str, Optional[str]],
                      release_to_internal: dict[str, Optional[str]],
                      status_input_map: Optional[dict[str, Status]] = None,
                      stderr_file: TextIO = sys.stderr) -> InputFormatConfig
```

Return an input config from a TableIO config, maps and status map.

<a id="backlogops.io_config.make_output_config"></a>

#### make\_output\_config

```python
def make_output_config(tableio: TioJsonConfig,
                       backlog_to_external: dict[str, Optional[str]],
                       release_to_external: dict[str, Optional[str]],
                       level_display: LevelDisplay = LevelDisplay.BOTH,
                       stderr_file: TextIO = sys.stderr,
                       *,
                       omit_none_column: bool = False) -> OutputFormatConfig
```

Return an output config from a TableIO config, maps and display.

``omit_none_column`` says whether a column that is empty (None or an
empty string) on every row is left out of the written file.

<a id="backlogops.io_config.GuiDisplayConfig"></a>

## GuiDisplayConfig Objects

```python
class GuiDisplayConfig(Config)
```

How a backlog and its releases are shown in the GUI.

This mirrors the display part of an :class:`OutputFormatConfig`,
without the TableIO endpoint configuration. It carries the per-table
column-name maps ``backlog_to_external`` and ``release_to_external``
(each honouring the three cases of
:func:`backlogops.table_rows.apply_column_map`) and a
:class:`LevelDisplay`. The maps default to empty and the display
defaults to :data:`LevelDisplay.BOTH`; any of them may be absent from
an older file, in which case the default applies. A column that is
empty (None or an empty string) on every row is not shown when
:attr:`omit_none_column` is True, which it defaults to, so that no
screen width is spent on it.

<a id="backlogops.io_config.GuiDisplayConfig.__init__"></a>

#### \_\_init\_\_

```python
def __init__(from_json_data_text: Optional[str] = None,
             from_json_filename: Optional[PathOrStr] = None,
             stderr_file: TextIO = sys.stderr,
             *,
             member_name: Optional[str] = None,
             ok_to_use_defaults: bool = False) -> None
```

Create the display defaults, then read them from JSON.

<a id="backlogops.io_config.GuiDisplayConfig.parse_converters"></a>

#### parse\_converters

```python
@override
def parse_converters() -> dict[str, ParseConverter]
```

Parse the level display member from its enum member name.

<a id="backlogops.io_config.GuiDisplayConfig.get_validation_plan"></a>

#### get\_validation\_plan

```python
@override
def get_validation_plan(stderr_file: TextIO) -> ValidationPlan
```

Check the column-name maps and the omit-none-column setting.

<a id="backlogops.io_config.resolve_input_config"></a>

#### resolve\_input\_config

```python
def resolve_input_config(
        value: Optional[str],
        *,
        data_file: PathOrStr,
        presets: Optional[dict[str, InputFormatConfig]] = None,
        auto_ch_hook: Optional[ConfigAutoChangeHook] = None,
        stderr_file: TextIO = sys.stderr) -> InputFormatConfig
```

Resolve a command-line input config value to an input config.

An empty ``value`` infers the format from ``data_file``. A value of
only letters and digits is a preset name looked up in ``presets``.
Any other value is the path of a stand-alone input config file.

**Arguments**:

- `value` - The ``--input-config`` value, or None for inference.
- `data_file` - The input data file, used for format inference.
- `presets` - Named input presets, typically from the backlog-ops config.
- `auto_ch_hook` - Hook notified when a stand-alone input config file
  needed backward-compatible normalization while reading.
- `stderr_file` - Stream used for user-facing diagnostics.
  

**Returns**:

  The resolved input configuration.
  

**Raises**:

- `ValueError` - The format cannot be inferred or the preset is unknown.

<a id="backlogops.io_config.resolve_output_config"></a>

#### resolve\_output\_config

```python
def resolve_output_config(
        value: Optional[str],
        *,
        data_file: PathOrStr,
        presets: Optional[dict[str, OutputFormatConfig]] = None,
        auto_ch_hook: Optional[ConfigAutoChangeHook] = None,
        stderr_file: TextIO = sys.stderr) -> OutputFormatConfig
```

Resolve a command-line output config value to an output config.

An empty ``value`` infers the format from ``data_file``. A value of
only letters and digits is a preset name looked up in ``presets``.
Any other value is the path of a stand-alone output config file.

**Arguments**:

- `value` - The ``--output-config`` value, or None for inference.
- `data_file` - The output data file, used for format inference.
- `presets` - Named output presets, typically from the backlog-ops config.
- `auto_ch_hook` - Hook notified when a stand-alone output config file
  needed backward-compatible normalization while reading.
- `stderr_file` - Stream used for user-facing diagnostics.
  

**Returns**:

  The resolved output configuration.
  

**Raises**:

- `ValueError` - The format cannot be inferred or the preset is unknown.

<a id="backlogops.blo_version_reporter"></a>

# backlogops.blo\_version\_reporter

Version reporter for the backlogops package.

<a id="backlogops.blo_version_reporter.BloVersionReporter"></a>

## BloVersionReporter Objects

```python
class BloVersionReporter(VersionReporter)
```

Version reporter for the backlogops package.

<a id="backlogops.blo_version_reporter.BloVersionReporter.package_names"></a>

#### package\_names

```python
@override
def package_names() -> list[str]
```

Return the package names that this package reports.

<a id="backlogops.blo_version_reporter.BloVersionReporter.get_app_support_expires"></a>

#### get\_app\_support\_expires

```python
@override
def get_app_support_expires() -> dict[date, str]
```

Return when this package will stop supporting older Python.

<a id="backlogops.blo_version_reporter.BloVersionReporter.get_main_package_name"></a>

#### get\_main\_package\_name

```python
@override
@classmethod
def get_main_package_name(cls) -> str
```

Return the package treated as the main application package.

<a id="backlogops.blo_version_reporter.BloVersionReporter.recommended_python"></a>

#### recommended\_python

```python
@override
@classmethod
def recommended_python(cls) -> Version
```

Return the Python version this package recommends.

<a id="backlogops.jira_connect"></a>

# backlogops.jira\_connect

A pool of authenticated Jira clients reused across reads and writes.

A :class:`JiraConnections` opens at most one live :class:`jira.JIRA`
client per named connection of a
:class:`backlogops.jira_io_config.JiraIOConfig` and hands the same client
to every read and write that names that connection. Before reusing a
previously opened client it checks the client is still alive, and
reconnects when the Jira server has closed an idle connection. A client
opened in the current call is trusted, so a genuine connection failure is
reported instead of retried forever.

A cloud connection authenticates with the login email and the token; a
server connection uses the token as a personal access token. The token is
materialized through :meth:`JiraConnectConfig.get_token`, asking the
supplied pass phrase provider only when an encrypted storage mode needs
it.

<a id="backlogops.jira_connect.JiraConnections"></a>

## JiraConnections Objects

```python
class JiraConnections()
```

A reusable pool of live Jira clients keyed by connection name.

The pool is built from a :class:`JiraIOConfig`, so it can resolve any
connection named by a read or write preset, and from an optional pass
phrase provider used when a connection stores an encrypted token. The
same client is reused for repeated reads and writes that name the same
connection; a client the Jira server has since closed is replaced on
the next use.

<a id="backlogops.jira_connect.JiraConnections.__init__"></a>

#### \_\_init\_\_

```python
def __init__(jira_config: JiraIOConfig,
             passphrase: Optional[Callable[[], str]] = None) -> None
```

Store the configuration and start with no open clients.

<a id="backlogops.jira_connect.JiraConnections.client"></a>

#### client

```python
def client(connection_name: str) -> JIRA
```

Return a live client for the named connection, reconnecting it.

A previously opened client is reused when it is still alive, and
replaced by a fresh connection when the server has closed it. A
connection opened in this call is returned without a further live
check, so a real connection failure raises instead of looping.

**Arguments**:

- `connection_name` - The name of the connection to use.
  

**Returns**:

  A live Jira client for the connection.
  

**Raises**:

- `KeyError` - If the configuration has no such connection.

<a id="backlogops.jira_connect.JiraConnections.close"></a>

#### close

```python
def close() -> None
```

Close every open client and forget it.

<a id="backlogops.jira_write_releases"></a>

# backlogops.jira\_write\_releases

Add releases to Jira from internal releases.

:func:`add_releases_to_jira` creates one Jira version per internal
release whose name is not already present in the preset's default
project. Before creating anything it reads the project's version names
once; in ``RAISE`` mode it raises when any release name already exists,
and in ``SKIP`` mode it leaves the already-present releases alone. A
release whose creation Jira still refuses is collected in the result's
``failed`` list with a concise reason, and the remaining releases are
still added.

The create payload for each new version is built by inverting the
preset's release column map: the version keeps the release's own name
(the identity the presence check uses), and every other mapped internal
field is written to the Jira version create field its path names, such as
the planned date to ``releaseDate``. A date is written as ISO text. A
mapped field whose target is not a Jira version create field (name,
description, releaseDate, startDate, archived, released) is skipped and
reported. The internal ``estimated_date`` has no Jira analogue and is not
in the default release map, so it is not written unless a map targets a
version create field with it.

Each added release is copied into the result, so a caller can build a
consistent backlog-and-releases view; a version name never changes, so no
remapping is needed. The argument releases are never modified.

<a id="backlogops.jira_write_releases.ReleaseExistsError"></a>

## ReleaseExistsError Objects

```python
class ReleaseExistsError(ValueError)
```

Raised when a release name to add already exists in Jira.

It carries the sorted names that already exist, so a caller can report
them. It derives from :class:`ValueError`, so a handler that catches
``ValueError`` still catches it.

<a id="backlogops.jira_write_releases.ReleaseExistsError.__init__"></a>

#### \_\_init\_\_

```python
def __init__(names: list[str]) -> None
```

Store the already-present names and build the message.

<a id="backlogops.jira_write_releases.FailedRelease"></a>

## FailedRelease Objects

```python
class FailedRelease(NamedTuple)
```

A release that could not be added, with the failure reason.

<a id="backlogops.jira_write_releases.AddedReleasesToJira"></a>

## AddedReleasesToJira Objects

```python
class AddedReleasesToJira(NamedTuple)
```

The result of adding releases to Jira.

Fields:
    stored: Copies of the added releases; a version name never
        changes, so each copy carries its original name.
    already_present: Copies of the releases whose name already existed
        in Jira and were therefore not added.
    failed: Releases whose creation Jira refused, each with a concise
        reason; the argument releases are not changed by a failure.

<a id="backlogops.jira_write_releases.add_releases_to_jira"></a>

#### add\_releases\_to\_jira

```python
def add_releases_to_jira(
        connections: JiraConnections,
        preset_name: str,
        releases: Releases,
        *,
        on_existing_key: OnExistingKey,
        stderr_file: TextIO = sys.stderr) -> AddedReleasesToJira
```

Add the releases to Jira, one created version per new release.

Before creating anything the project's existing version names are read.
In ``RAISE`` mode, if any release name already exists the function
raises before creating anything. In ``SKIP`` mode the already-present
releases are left untouched. Each added release is created from the
preset's release column map and default project, and a copy of it is
collected. A release whose creation Jira refuses is collected in
``failed`` with a concise reason, and the other releases are still
added. The argument releases are never modified.

**Arguments**:

- `connections` - The pool of live Jira clients and the configuration
  holding the preset, connection and release column map.
- `preset_name` - The name of the Jira preset to use.
- `releases` - The releases to add. Not modified.
- `on_existing_key` - Whether to raise or skip when a release name
  already exists in Jira.
- `stderr_file` - Stream used for user-facing diagnostics.
  

**Returns**:

  The stored releases, the already-present releases, and the releases
  whose creation failed with a reason.
  

**Raises**:

- `KeyError` - If the preset or a referenced connection or map is
  missing.
- `ReleaseExistsError` - In ``RAISE`` mode, if any release name already
  exists in Jira.

<a id="backlogops.jira_write_releases.format_release_result"></a>

#### format\_release\_result

```python
def format_release_result(result: AddedReleasesToJira) -> str
```

Return a listing of the added, present and failed releases.

The listing opens with a banner naming the releases Jira refused,
then shows them, and last the added and already-present releases. Each
section has a heading with its count, then one line per release, or a
``(none)`` line when the section is empty. The CLI prints this text
and the GUI shows it in a copy-pasteable pop-up.

<a id="backlogops.date_ranges"></a>

# backlogops.date\_ranges

Helpers for validating inclusive date ranges.

<a id="backlogops.date_ranges.check_date_range"></a>

#### check\_date\_range

```python
def check_date_range(field_name: str,
                     start: date,
                     end: date,
                     stderr_file: TextIO = sys.stderr,
                     subject: str = 'Backlog item') -> None
```

Check that an inclusive date range is not empty.

The range covers every day from ``start`` to ``end`` inclusive, so
``start`` must not be after ``end``.

**Arguments**:

- `field_name` - The name of the field that holds the range.
- `start` - The first day of the range.
- `end` - The last day of the range.
- `stderr_file` - The file to report errors to.
- `subject` - What owns the field, used to start error messages.
  

**Raises**:

- `ValueError` - If ``start`` is after ``end``.

<a id="backlogops.date_ranges.check_no_overlap"></a>

#### check\_no\_overlap

```python
def check_no_overlap(field_name: str,
                     ranges: list[tuple[date, date]],
                     stderr_file: TextIO = sys.stderr,
                     subject: str = 'Backlog item') -> None
```

Check that inclusive date ranges do not share a day.

Each range must already be valid (start not after end). The ranges
are sorted by start day and each is compared with the next, so an
overlap is found in a single pass.

**Arguments**:

- `field_name` - The name of the field that holds the ranges.
- `ranges` - The inclusive ``(start, end)`` ranges to check.
- `stderr_file` - The file to report errors to.
- `subject` - What owns the field, used to start error messages.
  

**Raises**:

- `ValueError` - If two ranges share a day.

<a id="backlogops.jira_token"></a>

# backlogops.jira\_token

Encrypt and decrypt a Jira API token with a pass phrase.

The encryption is pass-phrase based and stores no key of its own: a
Fernet key is derived from the pass phrase and a fresh random salt with
PBKDF2-HMAC-SHA256. The salt is stored next to the ciphertext, so the
same pass phrase recreates the key when the token is later read. The
caller supplies the pass phrase both when a token is encrypted and when
it is decrypted; there is no key store to manage.

<a id="backlogops.jira_token.encrypt_token"></a>

#### encrypt\_token

```python
def encrypt_token(token: str, passphrase: str) -> str
```

Return the token encrypted with the pass phrase as a text blob.

**Arguments**:

- `token` - The plain text API token to encrypt.
- `passphrase` - The pass phrase to derive the encryption key from.
  

**Returns**:

  A url-safe base64 text blob holding the salt and the ciphertext.
  

**Raises**:

- `ValueError` - If the pass phrase is empty.

<a id="backlogops.jira_token.decrypt_token"></a>

#### decrypt\_token

```python
def decrypt_token(blob_text: str, passphrase: str) -> str
```

Return the token decrypted from a blob with the pass phrase.

**Arguments**:

- `blob_text` - The text blob produced by :func:`encrypt_token`.
- `passphrase` - The pass phrase used when the token was encrypted.
  

**Returns**:

  The decrypted plain text API token.
  

**Raises**:

- `ValueError` - If the pass phrase is wrong or the blob is corrupt.

<a id="backlogops.jira_token.encrypt_token_to_file"></a>

#### encrypt\_token\_to\_file

```python
def encrypt_token_to_file(token: str, *, passphrase: str, filename: Path,
                          ok_to_overwrite: OkToOverwrite) -> None
```

Encrypt a token and write it to a file.

This function writes the encrypted token to a temporary file first and then
renames it to the target filename to ensure atomicity. If the target file
already exists and it is ok to overwrite it, the file will be
overwritten atomically as the last step. This guarantees that the target
file is either the old version or the new version, and never a
half-written file. The file is written with owner-only permissions.

**Arguments**:

- `token` - The plain text API token to encrypt.
- `passphrase` - The pass phrase to derive the encryption key from.
- `filename` - The name of the file to write the encrypted blob to.
- `ok_to_overwrite` - A callback that is called with the filename if it
  already exists. If it returns True, the file will be overwritten;
  if it returns False, a FileExistsError is raised.
  

**Raises**:

- `ValueError` - If the pass phrase is empty.
- `FileExistsError` - If the file already exists and ok_to_overwrite returns
  False.
- `NotADirectoryError` - If the parent directory of the file does not exist.
- `OSError` - If the file could not be written.

<a id="backlogops.jira_token.encrypt_token_file"></a>

#### encrypt\_token\_file

```python
def encrypt_token_file(*, clear_file: Path, encrypted_file: Path,
                       passphrase: str,
                       ok_to_overwrite: OkToOverwrite) -> None
```

Encrypt a token read from a file and write it to a file.

The clear text token is read from the file named by `clear_file`, and the
encrypted blob is written to the file named by `encrypted_file`, which
may be the same file. The encryption is done with the pass phrase supplied
in the `passphrase` argument. If the `encrypted_file` already exists and
it is ok to overwrite it, the file will be overwritten atomically as the
last step. This guarantees that the target file is either the old version
or the new version, and never a half-written file.

**Arguments**:

- `clear_file` - The name of the file to read the plain text token from.
- `encrypted_file` - The name of the file to write the encrypted blob to.
- `passphrase` - The pass phrase to derive the encryption key from.
- `ok_to_overwrite` - A callback that is called with the filename if it
  already exists. If it returns True, the file will be overwritten;
  if it returns False, a FileExistsError is raised.
  

**Raises**:

- `FileNotFoundError` - If the clear text token file does not exist.
- `ValueError` - If the pass phrase is empty.
- `ValueError` - If the clear text token file holds no token (empty file).
- `FileExistsError` - If the output file already exists and ok_to_overwrite
  returns False.
- `NotADirectoryError` - If the parent directory of the output file does
  not exist.
- `OSError` - If the output file could not be written or the input file
  could not be read.

<a id="backlogops.levels"></a>

# backlogops.levels

Levels of a backlog item.

<a id="backlogops.levels.LevelDisplay"></a>

## LevelDisplay Objects

```python
class LevelDisplay(Enum)
```

NUMERIC is the level number, NAME its name, BOTH a column of each.

That is how a backlog item level is represented in a table or a
display. What each member means is said in the summary line above
rather than here, because the summary is the line the configuration
editor shows under every member holding one of these, and the names
on their own are what it can find without being told.

<a id="backlogops.levels.Level"></a>

## Level Objects

```python
@dataclass
class Level()
```

A level of a backlog item.

Fields:
    level: The level of the backlog item. Required. Must be an integer.
           Usually a positive integer, but can be negative for special
           cases. A higher level means a bigger backlog item.
           A lower level means a smaller, more detailed backlog item.
    name: The name of the level. Required. Must be a string.
          Must not be empty, must not start or end with whitespace,
          and must not contain tabs, newlines or control characters.
          Must be unique within the Levels.
    aliases: The aliases of the level. Optional. Must be a list of strings.
             For instance if level 1 is called "Story", it may have the
             aliases "Task" and "Bug".
             The aliases are used if a backlog item is converted from a
             tool that have different names for the same level.
             Each alias must not be empty, must not start or end with
             whitespace, and must not contain tabs, newlines or control
             characters.
             Must be unique within the Levels and must not be the same
             as any name used in the Levels.

<a id="backlogops.levels.Level.check_consistency"></a>

#### check\_consistency

```python
def check_consistency(stderr_file: TextIO = sys.stderr) -> None
```

Check the consistency of the level.

The documented constraints are checked on all member variables.
The name and aliases are checked as human-facing labels.
Uniqueness across levels is checked by
:func:`check_levels_consistency`, not here.

**Arguments**:

- `stderr_file` - The file to report errors to.
  

**Raises**:

- `TypeError` - If a field has the wrong type.
- `ValueError` - If a field value violates a constraint.

<a id="backlogops.levels.DEFAULT_LEVELS"></a>

#### DEFAULT\_LEVELS

The default levels for backlog items.

<a id="backlogops.levels.report_duplicate_label"></a>

#### report\_duplicate\_label

```python
def report_duplicate_label(label: str,
                           existing: str,
                           stderr_file: TextIO = sys.stderr) -> NoReturn
```

Report a duplicate level name or alias and raise ``KeyError``.

**Arguments**:

- `label` - The label that duplicates an earlier one.
- `existing` - The earlier label it collides with.
- `stderr_file` - The file to report the error to.
  

**Raises**:

- `KeyError` - Always, after reporting the message.

<a id="backlogops.levels.check_levels_consistency"></a>

#### check\_levels\_consistency

```python
def check_levels_consistency(levels: Levels,
                             stderr_file: TextIO = sys.stderr) -> None
```

Check the consistency of the levels.

The documented constraints are checked on all levels. Each dict key
must match the ``level`` field of its value. Names and aliases are
checked for uniqueness across all levels using case-insensitive
comparison, so that a name and an alias may not differ only in case.

**Arguments**:

- `levels` - The levels to check.
- `stderr_file` - The file to report errors to.
  

**Raises**:

- `TypeError` - If a field has the wrong type.
- `ValueError` - If a field value violates a constraint, or a dict key
  does not match its level number.
- `KeyError` - If a name or alias is not unique (case-insensitive).

<a id="backlogops.levels.levels_from_list"></a>

#### levels\_from\_list

```python
def levels_from_list(level_list: list[Level],
                     stderr_file: TextIO = sys.stderr) -> Levels
```

Return the levels keyed by level number from a list of levels.

Each level is indexed under its own level number. A level number
that appears more than once is rejected, because the levels mapping
cannot hold two levels with the same number. The resulting mapping
is then checked with :func:`check_levels_consistency`.

**Arguments**:

- `level_list` - The levels to index by their level number.
- `stderr_file` - The file to report errors to.
  

**Returns**:

  The levels keyed by their level number.
  

**Raises**:

- `TypeError` - If a field has the wrong type.
- `ValueError` - If a level value violates a constraint or a level
  number is used more than once.
- `KeyError` - If a name or alias is not unique (case-insensitive).

<a id="backlogops.levels.level_number_from_name"></a>

#### level\_number\_from\_name

```python
def level_number_from_name(name: str,
                           levels: Levels,
                           stderr_file: TextIO = sys.stderr) -> int
```

Return the level number whose name or alias matches ``name``.

Matching is case-insensitive but otherwise exact (no prefix or
fuzzy matching). The level name and all of its aliases are
considered. The levels are assumed to be consistent, as checked by
:func:`check_levels_consistency`.

**Arguments**:

- `name` - The level name or alias to look up.
- `levels` - The levels to search.
- `stderr_file` - The file to report errors to.
  

**Returns**:

  The level number of the matching level.
  

**Raises**:

- `ValueError` - If no level name or alias matches ``name``.

<a id="backlogops.levels.level_name"></a>

#### level\_name

```python
def level_name(number: int, levels: Levels) -> Optional[str]
```

Return the configured name for a level number, or None when unknown.

**Arguments**:

- `number` - The level number to look up.
- `levels` - The levels to search.
  

**Returns**:

  The name of the level with that number, or None when no level
  with that number is configured.

<a id="backlogops.jira_write_types"></a>

# backlogops.jira\_write\_types

Resolve and validate the Jira issue type of a backlog item.

A backlog item carries an internal level while Jira needs an issue type
name. :func:`_issue_type` resolves one from the other through the preset's
level-to-issue-type map, falling back to the level's own name, so a Jira
that renamed a type (such as a Swedish ``Deluppgift`` sub-task) still gets
a valid issue type. :func:`_issue_type_meta` reads the project's creatable
issue types and whether Jira marks each one a sub-task, trying both create
metadata endpoints because different Jira versions expose only one of
them, and :func:`_subtask_types` reduces that to the sub-task type names.
:func:`_validate_issue_types` checks a whole backlog against the project
before anything is created, raising :class:`UnknownIssueTypeError`.

The write modules import these helpers; nothing here writes to Jira, so
the modules that create and update issues can share them without
depending on each other in a cycle.

<a id="backlogops.jira_write_types.UnknownIssueTypeError"></a>

## UnknownIssueTypeError Objects

```python
class UnknownIssueTypeError(ValueError)
```

Raised when a backlog item's issue type is not valid in the project.

It carries the invalid issue type names mapped to the item keys that
use them, and the sorted valid type names, so a caller can report
them. It derives from :class:`ValueError`.

<a id="backlogops.jira_write_types.UnknownIssueTypeError.__init__"></a>

#### \_\_init\_\_

```python
def __init__(bad: dict[str, list[str]], valid: list[str]) -> None
```

Store the bad and valid type names and build the message.

<a id="backlogops.jira_write"></a>

# backlogops.jira\_write

Add backlog items to Jira from an internal backlog.

:func:`add_backlog_to_jira` creates one Jira issue per backlog item that
is not already present. Before creating anything it checks every item's
issue type is valid in the project (raising when one is not) and looks up
every item's key in Jira; in ``RAISE`` mode it raises before creating
anything when a key already exists, and in ``SKIP`` mode it leaves the
already-present items alone. Sub-tasks are created last, after their
parents exist, and each sub-task is created with its parent issue key,
which Jira requires at create time; the parent key is the one Jira
assigned to a parent created in this run, or the item's parent key when
the parent already exists in Jira. An item whose creation Jira still
refuses is collected in the result's ``failed`` list with a concise
reason, and the remaining items are still added. A sub-task whose parent
was refused is collected there too, as its parent does not exist. The
payload for each new issue is built by inverting the preset's write backlog
column map: a plain field such as the summary is set directly, a nested
field such as the issue type is wrapped by its path steps, a list field
such as the fix versions is wrapped as named objects, and a custom field is
set by its resolved field id. A field the item has no value for is not
written at all, so an item nobody has estimated yet is created with its
story points left unset. A
mapped remaining time is written only while remaining time estimates are
used, as Jira's time tracking remaining estimate in whole minutes (see
:mod:`backlogops.jira_write_time`), and read back to confirm Jira stored
it. The issue type written for an item comes from the preset's
level-to-issue-type map (falling back to the level name), so a Jira that
renamed a type (such as a Swedish ``Deluppgift`` sub-task) still gets a
valid issue type. The
issue is first created with the fields a create screen accepts (project,
summary, issue type) and the remaining fields are then set through an
update, because a create screen often omits fields such as the story
points that an edit screen accepts. Only the create can fail an item: once
Jira has created the issue its key is kept whatever else goes wrong, so a
value Jira refuses is collected in the result's ``failed_fields`` list and
reported rather than losing the created issue. Jira applies an update as a
whole, so a refused update of several fields is retried one field at a
time and only the values Jira really refuses are lost. Because a release
that is not a version of the project is such a value, the releases of the
items to add are checked against the project's versions and the unknown
ones are reported before anything is created.

The item key is assigned by Jira, so it is not written; instead each
added item is copied and the copy carries the key Jira assigned. Once
every issue exists, the parent and dependency keys of the stored copies
are remapped from the internal keys to the assigned Jira keys, so the
returned backlog of stored items is internally consistent. The status of
a created issue is set by a workflow transition to a Jira status that
maps to the item's status, trying the matching transitions in turn; when
none succeeds the remaining mismatch is reported. A sub-task's parent is
set at create time as above.

Once the keys are consistent, the links between items are written to
Jira: the parent link of each non-sub-task and the mapped dependency
links, using the assigned Jira keys. The Jira link type and its direction
are derived from the column map, so a write is the exact inverse of a
read: a dependency mapped to a ``Blocks`` filtered field becomes a created
issue link, and the parent is set from the first mapped ``parent_key``
path. A link Jira refuses is collected in the result's ``failed_links``
list with a concise reason, and the remaining links are still written. The
argument backlog is never modified.

<a id="backlogops.jira_write.ExistsInJiraError"></a>

## ExistsInJiraError Objects

```python
class ExistsInJiraError(ValueError)
```

Raised when a backlog key to add already exists in Jira.

It carries the sorted keys that already exist, so a caller can report
them. It derives from :class:`ValueError`, so a handler that catches
``ValueError`` still catches it.

<a id="backlogops.jira_write.ExistsInJiraError.__init__"></a>

#### \_\_init\_\_

```python
def __init__(keys: list[str]) -> None
```

Store the already-present keys and build the message.

<a id="backlogops.jira_write.ItemNotInJiraError"></a>

## ItemNotInJiraError Objects

```python
class ItemNotInJiraError(RuntimeError)
```

Raised when an item to update is not present in Jira.

It carries the sorted identifiers that are missing (release names or
backlog keys) so a caller can report them, and a noun naming what they
are. It derives from :class:`RuntimeError`, so a handler that catches
``RuntimeError`` still catches it. It is shared by the release-update
and backlog-update paths.

<a id="backlogops.jira_write.ItemNotInJiraError.__init__"></a>

#### \_\_init\_\_

```python
def __init__(names: list[str], noun: str = 'Items') -> None
```

Store the missing identifiers and build the message.

<a id="backlogops.jira_write.OnExistingKey"></a>

## OnExistingKey Objects

```python
class OnExistingKey(Enum)
```

What to do when a backlog item's key already exists in Jira.

<a id="backlogops.jira_write.OnMissingKey"></a>

## OnMissingKey Objects

```python
class OnMissingKey(Enum)
```

What to do when an item to update is not present in Jira.

<a id="backlogops.jira_write.FailedItem"></a>

## FailedItem Objects

```python
class FailedItem(NamedTuple)
```

A backlog item that could not be added, with the failure reason.

<a id="backlogops.jira_write.AddedToJira"></a>

## AddedToJira Objects

```python
class AddedToJira(NamedTuple)
```

The result of adding a backlog to Jira.

Fields:
    stored: Copies of the added items, each carrying the key Jira
        assigned to the created issue, with parent and dependency
        keys remapped to the assigned Jira keys.
    already_present: Copies of the items whose key already existed in
        Jira and were therefore not added, with their original key.
    failed: Items Jira refused to create, and sub-tasks of such
        items, each with a concise reason; the argument backlog is
        not changed by a failure.
    key_map: For each stored item, its original key mapped to the key
        Jira assigned.
    status_mismatch: The stored items whose created issue could not be
        transitioned to a Jira status matching the item's status.
    failed_fields: The field values Jira refused to set on a created
        issue, each with a concise reason; the issue itself was
        created and is in ``stored``.
    failed_links: The parent and dependency links Jira refused to
        write, each with a concise reason.

<a id="backlogops.jira_write.add_backlog_to_jira"></a>

#### add\_backlog\_to\_jira

```python
def add_backlog_to_jira(connections: JiraConnections,
                        preset_name: str,
                        backlog: Backlog,
                        *,
                        on_existing_key: OnExistingKey,
                        rank_anchor: Optional[JiraRankAnchor] = None,
                        levels: Optional[Levels] = None,
                        status_map: Optional[dict[str, Status]] = None,
                        use_remaining_time: bool = False,
                        stderr_file: TextIO = sys.stderr) -> AddedToJira
```

Add the backlog items to Jira, one created issue per new item.

Before creating anything the issue types are validated against the
project and every item's key is looked up in Jira. In ``RAISE`` mode,
if any key already exists the function raises before creating anything.
In ``SKIP`` mode the already-present items are left untouched. Each
added item is created from the preset's write backlog column map and
default project, and a copy of it carrying the key Jira assigned is
collected. Each issue is created with the fields a create screen
accepts and the remaining mapped fields are then set through an update.
Sub-tasks are created last, after their parents exist, and each is
created with its parent issue key. An item whose creation Jira refuses
is collected in ``failed`` with a concise reason, and the other items
are still added, except a sub-task of such an item, which is collected
in ``failed`` too, as its parent does not exist. Once every issue
exists, each stored copy's parent and dependency keys are remapped to
the assigned Jira keys, and each created issue is transitioned to a
Jira status matching the item's status; an issue that cannot be
matched is collected in ``status_mismatch``. A field value Jira
refuses on a created issue is collected in ``failed_fields`` and does
not cost the item its issue,
and a release that is not a version of the project is warned about
before anything is created. Finally the parent link of each
non-sub-task and the mapped dependency links are written to Jira using
the assigned keys, deriving the Jira link type and direction from the
column map; a link Jira refuses is collected in ``failed_links``. The
argument backlog is never modified.

**Arguments**:

- `connections` - The pool of live Jira clients and the configuration
  holding the preset, connection and backlog column map.
- `preset_name` - The name of the Jira preset to use.
- `backlog` - The backlog items to add. Not modified.
- `on_existing_key` - Whether to raise or skip when a key already
  exists in Jira.
- `rank_anchor` - When given, the supplied items present in Jira are
  also ranked in Jira in the supplied backlog order, at this
  anchor; None (the default) leaves the Jira rank order alone. A
  ranking Jira refuses is reported as a warning and does not undo
  the completed add.
- `levels` - The levels used to resolve the issue type from the item
  level, or None for the default levels.
- `status_map` - Extra Jira status names mapped to internal statuses,
  used to reconcile a created issue's status, or None for the
  built-in status-name matching only.
- `use_remaining_time` - Whether remaining time estimates are used, as
  ``enable_remaining_time`` in the configuration says. When
  False (the default) a mapped remaining time is not written.
- `stderr_file` - Stream used for user-facing diagnostics.
  

**Returns**:

  The stored items with their Jira keys and remapped references, the
  already-present items, the items whose creation failed with a
  reason, the map from each stored item's original key to its Jira
  key, the created issues whose status could not be matched, the
  field values Jira refused to set, and the parent and dependency
  links Jira refused to write.
  

**Raises**:

- `KeyError` - If the preset or a referenced connection or map is
  missing.
- `UnknownIssueTypeError` - If an item's issue type is not valid in the
  project.
- `ExistsInJiraError` - In ``RAISE`` mode, if any key already exists in
  Jira.

<a id="backlogops.jira_write.apply_jira_keys"></a>

#### apply\_jira\_keys

```python
def apply_jira_keys(backlog: Backlog, key_map: dict[str, str]) -> None
```

Rekey each backlog item in place using the original-to-Jira map.

Every item's own key, parent key and dependency keys are remapped: a
key present in ``key_map`` gets its mapped Jira key, a key not in the
map is left unchanged, and the order is preserved. This keeps a shown
backlog consistent with the stored copies the add returns.

<a id="backlogops.jira_write.jira_custom_fields"></a>

#### jira\_custom\_fields

```python
def jira_custom_fields(connections: JiraConnections,
                       preset_name: str) -> list[tuple[str, str]]
```

Return (field id, display name) pairs for the Jira custom fields.

This is the map the reader uses internally to resolve a custom field
named in a column map (such as 'Story point estimate') to its field
id. Printing it confirms what a mapped name resolves to.

<a id="backlogops.jira_write.jira_editable_fields"></a>

#### jira\_editable\_fields

```python
def jira_editable_fields(connections: JiraConnections, preset_name: str,
                         issue_key: str) -> list[tuple[str, str]]
```

Return (field id, display name) pairs an issue's edit screen offers.

A field missing from the returned list is not on the issue's edit
screen for its issue type, so it cannot be set through the issue edit
REST endpoint. This explains why a mapped field is skipped on write.

<a id="backlogops.wizard_matrix"></a>

# backlogops.wizard\_matrix

Ask a list of items as one matrix form: a header row, one row per item.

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
its start date, as the prefill of a form does. A disabled function names
the cells of a row that the other answers of that row make irrelevant,
such as a focus factor the team does not have, so they are greyed out and
not checked, as the disabled fields of a form are.

A :class:`RepeatingMatrix` also has a repeated column right of its other
columns, such as the aliases of a team, which most items leave blank. It
is shown at least once, the user appends or deletes the last repeat as
needed, and each repeat is headed by the column's short question and its
number, as in 'Alias 2'. The repeats of a row are read as one list under
the key of the repeated column, and a seed row gives them the same way.

A :class:`LabelledMatrix` asks one fixed row per label, such as one row
per team, and shows each label as a read-only cell in a first column, so
the user sees which item each row belongs to; its messages name a row by
its label instead of its number.

The rows can only grow or shrink at the end, so the position of a row never
changes while the matrix is asked. A seed row whose choice is no longer
offered, such as a member whose person was removed, is left out.

<a id="backlogops.wizard_matrix.ListMatrix"></a>

## ListMatrix Objects

```python
@dataclass(frozen=True)
class ListMatrix()
```

A list matrix: its question, columns, row limits, rule and prefill.

**Attributes**:

- `question` - The instruction shown above the matrix.
- `columns` - One form field per column, in left-to-right order.
- `min_rows` - The fewest item rows the user may leave.
- `max_rows` - The most item rows the user may have.
- `rule` - Returns a problem spanning the cells of the rows, or None.
  It is only called when every cell is valid on its own, so it
  may read the rows with the strict getters.
- `prefill` - Given the values of the row of the cell just changed and
  the key of its column, returns (key, value) pairs to place
  into other cells of that row. It owns idempotency, so it
  should only offer a value it means to fill in. A prefill is
  a live-editing convenience that a bridge may not apply.
- `disabled` - Given the values of a row, returns the keys of the
  cells of that row that are irrelevant. Those cells are
  disabled and their own problems are not reported.

<a id="backlogops.wizard_matrix.ListMatrix.label_width"></a>

#### label\_width

```python
@property
def label_width() -> int
```

Return the number of label columns left of the field columns.

<a id="backlogops.wizard_matrix.ListMatrix.row_name"></a>

#### row\_name

```python
def row_name(index: int) -> str
```

Return the name of item row ``index`` in messages, as 'Row 2'.

<a id="backlogops.wizard_matrix.ListMatrix.field_at"></a>

#### field\_at

```python
def field_at(column: int) -> FormField
```

Return the field of field column ``column``.

<a id="backlogops.wizard_matrix.ListMatrix.header"></a>

#### header

```python
def header(column: int) -> str
```

Return the header of a field column, numbering each repeat.

<a id="backlogops.wizard_matrix.RepeatingMatrix"></a>

## RepeatingMatrix Objects

```python
@dataclass(frozen=True, kw_only=True)
class RepeatingMatrix(ListMatrix)
```

A list matrix with a column the user may repeat right of the others.

**Attributes**:

- `repeated` - The repeated column, shown at least once. Its answers
  in a row are one list under its key, and a prefill does not
  fill it.
- `max_repeats` - The most repeats of the repeated column, raised to
  the most repeats of a seed row so no seed value is lost.

<a id="backlogops.wizard_matrix.RepeatingMatrix.field_at"></a>

#### field\_at

```python
def field_at(column: int) -> FormField
```

Return the field of field column ``column``, maybe a repeat.

<a id="backlogops.wizard_matrix.RepeatingMatrix.repeats"></a>

#### repeats

```python
def repeats(row: FormResult) -> list[object]
```

Return the values of the repeated column of a row, if any.

<a id="backlogops.wizard_matrix.LabelledMatrix"></a>

## LabelledMatrix Objects

```python
@dataclass(frozen=True, kw_only=True)
class LabelledMatrix(ListMatrix)
```

A matrix of one fixed row per label, shown in a read-only column.

Build it with :func:`labelled_matrix`, which fixes the number of rows
to the number of labels.

**Attributes**:

- `label_header` - The header of the label column, left of the fields.
- `row_labels` - The label of each item row, such as a team name.

<a id="backlogops.wizard_matrix.LabelledMatrix.label_width"></a>

#### label\_width

```python
@property
def label_width() -> int
```

Return the number of label columns left of the field columns.

<a id="backlogops.wizard_matrix.LabelledMatrix.row_name"></a>

#### row\_name

```python
def row_name(index: int) -> str
```

Return the name of item row ``index`` in messages: its label.

<a id="backlogops.wizard_matrix.LabelledMatrix.label_cell"></a>

#### label\_cell

```python
def label_cell(index: int) -> AskLabelCell
```

Return the label of item row ``index``, or the header for -1.

<a id="backlogops.wizard_matrix.labelled_matrix"></a>

#### labelled\_matrix

```python
def labelled_matrix(
    question: str,
    columns: Sequence[FormField],
    label_header: str,
    row_labels: Sequence[str],
    rule: Callable[[list[FormResult]], Optional[str]] = _no_rows_rule
) -> LabelledMatrix
```

Return a matrix of exactly one row per label, labels shown first.

<a id="backlogops.wizard_matrix.run_matrix"></a>

#### run\_matrix

```python
def run_matrix(
    bridge: WizardUiBridge,
    matrix: ListMatrix,
    seed: Sequence[FormResult] = ()) -> list[FormResult]
```

Ask a list matrix and return its validated item rows.

The matrix starts with one row per seed row, each cell on its seed
value, and at least ``min_rows`` rows. A bridge that validates on
submit returns only valid answers; a plain console bridge may return
an invalid matrix, which is asked again with the problem shown and
the user's own answers kept.

<a id="backlogops.wizard_matrix.each_row"></a>

#### each\_row

```python
def each_row(
    rule: Callable[[FormResult], Optional[str]]
) -> Callable[[list[FormResult]], Optional[str]]
```

Return a matrix rule that checks every row, naming the first bad one.

<a id="backlogops.wizard_matrix.unique_rule"></a>

#### unique\_rule

```python
def unique_rule(
        key: str,
        what: str,
        also: Optional[str] = None
) -> Callable[[list[FormResult]], Optional[str]]
```

Return a matrix rule rejecting a text used twice, ignoring case.

The texts of the ``key`` column, and of the ``also`` column when it is
given, are compared all together, so a text may not repeat in one row
or across rows; a repeated column gives each of its texts. A blank
text is not compared, so an optional column may be left blank in
several rows.

<a id="backlogops.wizard_matrix.all_rules"></a>

#### all\_rules

```python
def all_rules(
    *rules: Callable[[list[FormResult]], Optional[str]]
) -> Callable[[list[FormResult]], Optional[str]]
```

Return a matrix rule giving the first problem of the given rules.

<a id="backlogops.jira_update_releases"></a>

# backlogops.jira\_update\_releases

Update releases in Jira from internal releases.

:func:`update_releases_in_jira` changes each Jira version whose name
matches an internal release so that its mapped fields match the release,
most importantly the release date. The fields written are the inverse of
the preset's release column map, exactly as when adding a release, but the
version name is the identity used to find the version and is never
changed. A mapped value that is empty (such as a release with no planned
date) is left unset, so an empty internal value never clears a Jira field.
Only the fields whose value differs from the version's current value are
written; a release whose mapped fields already match Jira is reported as
already correct and its version is not touched.

A release whose name is not present in Jira is handled by the chosen
:class:`OnMissingKey` policy: ``RAISE`` raises :class:`ItemNotInJiraError`
before anything is changed, ``IGNORE`` leaves the missing release alone,
and ``ADD`` creates it exactly as :func:`add_releases_to_jira` would. A
release whose update or creation Jira refuses is collected in the result's
``failed`` list with a concise reason, and the remaining releases are
still processed. The argument releases are never modified.

<a id="backlogops.jira_update_releases.UpdatedReleasesInJira"></a>

## UpdatedReleasesInJira Objects

```python
class UpdatedReleasesInJira(NamedTuple)
```

The result of updating releases in Jira.

Fields:
    updated: Names of the releases whose matching Jira version had at
        least one mapped field changed.
    already_correct: Names of the releases whose matching Jira version
        already held the mapped values, so no change was made. A
        release with nothing to write (an empty mapped value) is
        counted here too, since its version is left untouched.
    ignored: Names of the releases not present in Jira and left
        untouched under the ``IGNORE`` policy.
    added: Names of the releases not present in Jira and created under
        the ``ADD`` policy.
    failed: Releases whose update or creation Jira refused, each with a
        concise reason; the argument releases are not changed by a
        failure.

<a id="backlogops.jira_update_releases.update_releases_in_jira"></a>

#### update\_releases\_in\_jira

```python
def update_releases_in_jira(
        connections: JiraConnections,
        preset_name: str,
        releases: Releases,
        *,
        on_missing_key: OnMissingKey,
        stderr_file: TextIO = sys.stderr) -> UpdatedReleasesInJira
```

Update the releases in Jira, matching a Jira version by its name.

The project's versions are read once and indexed by name. In ``RAISE``
mode, if any release name is not present the function raises before
changing anything. Each matched version is updated from the preset's
release column map, so its mapped fields (most importantly the release
date) match the internal release; an empty internal value is left
unset. A release whose name is not present is added in ``ADD`` mode and
left alone in ``IGNORE`` mode. A release whose update or creation Jira
refuses is collected in ``failed`` with a concise reason, and the other
releases are still processed. The argument releases are never modified.

**Arguments**:

- `connections` - The pool of live Jira clients and the configuration
  holding the preset, connection and release column map.
- `preset_name` - The name of the Jira preset to use.
- `releases` - The releases to update. Not modified.
- `on_missing_key` - Whether to raise, ignore or add when a release name
  is not present in Jira.
- `stderr_file` - Stream used for user-facing diagnostics.
  

**Returns**:

  The names of the updated, already-correct, ignored and added
  releases, and the releases whose update or creation failed with a
  reason.
  

**Raises**:

- `KeyError` - If the preset or a referenced connection or map is
  missing.
- `ItemNotInJiraError` - In ``RAISE`` mode, if any release name is not
  present in Jira.

<a id="backlogops.jira_update_releases.format_release_updates"></a>

#### format\_release\_updates

```python
def format_release_updates(result: UpdatedReleasesInJira) -> str
```

Return a listing of the update outcome per release.

The listing opens with a banner naming what did not happen, then
shows the failed releases, the ignored ones, and last the updated,
already-correct and added releases. Each section has a heading with
its count, then one line per release name, or a ``(none)`` line when
the section is empty. The CLI prints this text and the GUI shows it in
a copy-pasteable pop-up.

<a id="backlogops.backlog_releases_io"></a>

# backlogops.backlog\_releases\_io

Read and write a backlog and its releases as tables with TableIO.

A backlog and its releases form two tables. They are written to one file
(and read back) using TableIO, which supports several tables in one sheet
separated by headings. Reading walks the tables in the file and tells a
backlog table from a releases table by their columns: a table with a
``key`` column is the backlog, a table with a ``name`` column is the
releases.

The internal field names of the data model can differ from the column
names in the file. An :class:`InputFormatConfig` carries one
external-to-internal map per table (``backlog_to_internal`` and
``release_to_internal``), and an :class:`OutputFormatConfig` carries one
internal-to-external map per table (``backlog_to_external`` and
``release_to_external``). Each map honours the three cases of
:func:`backlogops.table_rows.apply_column_map`: an absent name is read or
written unchanged, a mapped name is renamed, and a name mapped to None
drops that column. The dependency lists of a backlog item are stored as
one space separated string per dependency kind, and the extra fields of a
backlog item become extra columns.

The level of a backlog item is written as a numeric ``level`` column, a
named ``level name`` column, or both, as the output configuration's
:class:`LevelDisplay` decides. Both columns are recognised when reading;
when both appear the numeric ``level`` column wins and the ``level name``
column is ignored.

A remaining time is written as a native duration cell where the format has
one (Excel and ODS), and otherwise as the text chosen by the TableIO
configuration's ``timedelta_fallback`` (by default hours, minutes and
seconds, such as ``25:30:00``). It is read as documented for
:func:`backlogops.backlog_helpers.convert_to_duration`.

A column that is empty on every row is left out when the output
configuration's ``omit_none_column`` is True. The ``remaining_time`` column
is also left out when it is empty on every row and remaining time estimates
are not used. A table that would then hold a single column and a single
row, which TableIO cannot write, keeps all its columns.

<a id="backlogops.backlog_releases_io.BACKLOG_HEADING"></a>

#### BACKLOG\_HEADING

Heading written before the backlog table.

<a id="backlogops.backlog_releases_io.RELEASE_HEADING"></a>

#### RELEASE\_HEADING

Heading written before the releases table.

<a id="backlogops.backlog_releases_io.read_backlog_releases"></a>

#### read\_backlog\_releases

```python
def read_backlog_releases(data_file: PathOrStr,
                          config: InputFormatConfig,
                          levels: Optional[Levels] = None,
                          status_map: Optional[dict[str, Status]] = None,
                          stderr_file: TextIO = sys.stderr) -> BacklogReleases
```

Read a backlog, releases, or both from one file.

Each table in the file is read and classified by its columns. The
column names are translated to internal field names through the input
configuration before classification and conversion. A ``level`` and a
``level name`` column are both recognised; when both are present the
numeric ``level`` column is used and the ``level name`` column is
ignored. A string status is matched case-insensitively against the
effective status map, which merges the given library-wide ``status_map``
with the input configuration's own ``status_input_map`` (the latter
overriding per name). Field values are converted to their internal
types; consistency across items is not checked here.

**Arguments**:

- `data_file` - The data file to read.
- `config` - The input configuration (format, column-name maps and
  per-input status map).
- `levels` - The levels used to resolve a string level, or None for
  the default levels.
- `status_map` - The library-wide status map, or None when absent. It
  is merged with the input configuration's own status map.
- `stderr_file` - Stream used for user-facing diagnostics.
  

**Returns**:

  The backlog and releases found in the file. Either may be empty.
  

**Raises**:

- `KeyError` - A mandatory field is missing in a row.
- `TypeError` - A field value has a type that cannot be converted.
- `ValueError` - A table cannot be classified as backlog or releases,
  or a level name matches no level name or alias.

<a id="backlogops.backlog_releases_io.write_backlog_releases"></a>

#### write\_backlog\_releases

```python
def write_backlog_releases(data: BacklogReleases,
                           data_file: PathOrStr,
                           config: OutputFormatConfig,
                           format_rules: Optional[FormatRules] = None,
                           levels: Optional[Levels] = None,
                           stderr_file: TextIO = sys.stderr,
                           file_exists_callback: Optional[FileExistsCb] = None,
                           *,
                           use_remaining_time: bool = False) -> None
```

Write a backlog, releases, or both to one file.

Each non-empty table is written with a heading before it, so several
tables can share one file. Internal field names are translated to
external column names through the output configuration, using its
backlog map for the backlog table and its releases map for the
releases table; a name mapped to None drops that column. The level of
a backlog item is written as its number, its name, or both, as the
output configuration's :class:`LevelDisplay` decides, using ``levels``
to translate a number to a name. The format rules decide the table
order, the borders, the filter range and the cell formatting; when
omitted the default :class:`FormatRules` apply. Columns that are empty
on every row are left out as documented for the module.

**Arguments**:

- `data` - The backlog and releases to write.
- `data_file` - The data file to create.
- `config` - The output configuration (format, per-table column-name
  maps and level display).
- `format_rules` - How to format the written data, or None for the
  default format rules.
- `levels` - The levels used to translate a level number to a name, or
  None for the default levels.
- `stderr_file` - Stream used for user-facing diagnostics.
- `file_exists_callback` - Called when the file already exists, as
  documented for :mod:`backlogops.table_create`.
  None refuses an existing file.
- `use_remaining_time` - Whether remaining time estimates are used.
  When False an empty ``remaining_time`` column
  is left out even if ``omit_none_column`` is
  False.

<a id="backlogops.wizard_forms"></a>

# backlogops.wizard\_forms

Reusable building blocks for the one-screen backlog-ops wizard forms.

A wizard form asks several related scalar questions on a single screen
through the ``ask_form`` method of a ``WizardUiBridge``. Each question is a
:class:`FormField` that pairs an ``AskField`` (what the bridge shows) with a
validator and a parser. The builder functions (:func:`text_field`,
:func:`date_field`, :func:`number_field` and friends) create the common
field kinds, so a wizard only lists the fields and, when needed, a ``rule``.

A ``rule`` is called with the current :class:`FormResult` after every change.
It returns a message for a cross-field problem, such as two pass phrases that
differ, and the keys of the fields that
the answers so far make irrelevant. :func:`run_form` shows the fields,
disables the irrelevant ones, blocks an invalid form and returns the typed
answers as a :class:`FormResult`.

A form may also pass a ``prefill`` callback. It is called with the current
:class:`FormResult` and the key of the field that just changed, and returns
``(key, value)`` requests that offer a value to another field as its live
default, exactly as if the user had typed it. This lets one field be derived
from others, such as a Jira filter derived from the project key, while the
user stays free to override the offered value.

Dates use :class:`AskDateField` (a calendar picker in a graphical bridge),
decimals use :class:`AskFloatField` and durations use
:class:`AskDurationField`, so all come back as typed answers, with their
format and range checked by the field rather than by validated text.

<a id="backlogops.wizard_forms.FormField"></a>

## FormField Objects

```python
@dataclass(frozen=True)
class FormField()
```

One form field: what to ask, how to validate and how to parse it.

A field also serves as a column of a list matrix (see
:mod:`backlogops.wizard_matrix`): every Ask*Field is also the matching
Ask*Cell, so the ask is shown in each item row and its short question
is the column header. The error and value functions therefore take
the answer to a cell, which the answer to a field also is.

**Attributes**:

- `key` - The name the wizard uses to read this field's answer.
- `ask` - The question the bridge shows for the field.
- `error` - Returns a message for an invalid answer, or None when valid.
- `value` - Returns the typed answer, such as a date or a float.

<a id="backlogops.wizard_forms.FormResult"></a>

## FormResult Objects

```python
class FormResult()
```

Typed answers of a form, read by field key with strict getters.

<a id="backlogops.wizard_forms.FormResult.__init__"></a>

#### \_\_init\_\_

```python
def __init__(values: dict[str, object]) -> None
```

Store the parsed value of each field, keyed by field key.

<a id="backlogops.wizard_forms.FormResult.text"></a>

#### text

```python
def text(key: str) -> str
```

Return a required text or choice answer as a string.

<a id="backlogops.wizard_forms.FormResult.opt_text"></a>

#### opt\_text

```python
def opt_text(key: str) -> Optional[str]
```

Return an optional text answer, or None when left blank.

<a id="backlogops.wizard_forms.FormResult.texts"></a>

#### texts

```python
def texts(key: str) -> list[str]
```

Return the non-blank texts of a text column, in column order.

A plain text column gives at most one text, and a repeated column
of a list matrix, which holds a list, gives each of its texts.

<a id="backlogops.wizard_forms.FormResult.flag"></a>

#### flag

```python
def flag(key: str) -> bool
```

Return a yes/no answer as a boolean.

<a id="backlogops.wizard_forms.FormResult.whole"></a>

#### whole

```python
def whole(key: str) -> int
```

Return an integer answer.

<a id="backlogops.wizard_forms.FormResult.number"></a>

#### number

```python
def number(key: str) -> float
```

Return a decimal answer as a float.

<a id="backlogops.wizard_forms.FormResult.day"></a>

#### day

```python
def day(key: str) -> date
```

Return a required date answer.

<a id="backlogops.wizard_forms.FormResult.opt_day"></a>

#### opt\_day

```python
def opt_day(key: str) -> Optional[date]
```

Return an optional date answer, or None when left blank.

<a id="backlogops.wizard_forms.FormResult.duration"></a>

#### duration

```python
def duration(key: str) -> timedelta
```

Return a required duration answer.

<a id="backlogops.wizard_forms.FormResult.path"></a>

#### path

```python
def path(key: str) -> Path
```

Return a required path answer.

<a id="backlogops.wizard_forms.FormResult.raw"></a>

#### raw

```python
def raw(key: str) -> object
```

Return the parsed value of a field, or None when it is absent.

<a id="backlogops.wizard_forms.run_form"></a>

#### run\_form

```python
def run_form(bridge: WizardUiBridge,
             question: str,
             fields: Sequence[FormField],
             rule: Callable[[FormResult], tuple[Optional[str],
                                                set[str]]] = _no_rule,
             *,
             prefill: Callable[[FormResult, str],
                               list[tuple[str,
                                          PrefillValueType]]] = _no_prefill,
             seed: Optional[FormResult] = None) -> FormResult
```

Ask a whole form and return its validated, typed answers.

The rule disables the fields that the current answers make irrelevant
and reports any cross-field problem. The prefill callback offers a
derived value to another field after each change, ignored on submit so
the caller must still apply the same default itself. A bridge that
validates on submit returns only valid answers; a plain console bridge
may return an invalid form, which is re-asked with the blocking message
shown. When a ``seed`` result is given each field starts on its seed
value, so a re-asked or default-driven form opens on the earlier answers,
while an emptied field still gives the field's own default; sensitive
fields get no start value and are always asked afresh.

<a id="backlogops.wizard_forms.name_error"></a>

#### name\_error

```python
def name_error(name: Optional[str], used: set[str]) -> Optional[str]
```

Return why a preset-style name is invalid, or None when it is fine.

<a id="backlogops.wizard_forms.text_field"></a>

#### text\_field

```python
def text_field(key: str,
               question: str,
               *,
               help_text: Optional[str] = None) -> FormField
```

Return a required free-text field.

<a id="backlogops.wizard_forms.opt_text_field"></a>

#### opt\_text\_field

```python
def opt_text_field(key: str,
                   question: str,
                   *,
                   help_text: Optional[str] = None) -> FormField
```

Return an optional free-text field that may be left blank.

<a id="backlogops.wizard_forms.path_field"></a>

#### path\_field

```python
def path_field(key: str,
               question: str,
               *,
               kind: WizardPathKind,
               help_text: Optional[str] = None) -> FormField
```

Return a required path field shown with a native file picker.

A graphical bridge asks the path with a file picker and every bridge
validates the answer against ``kind``. The field is nullable at the ask
level so a single-field prompt does not loop on an empty answer; an
empty required path is rejected here, as for a required text field.

<a id="backlogops.wizard_forms.secret_field"></a>

#### secret\_field

```python
def secret_field(key: str,
                 question: str,
                 *,
                 help_text: Optional[str] = None) -> FormField
```

Return a required masked field, such as a pass phrase.

<a id="backlogops.wizard_forms.name_field"></a>

#### name\_field

```python
def name_field(key: str,
               question: str,
               used: set[str],
               *,
               help_text: Optional[str] = None) -> FormField
```

Return a field for a unique letters-and-digits name.

<a id="backlogops.wizard_forms.unique_name_field"></a>

#### unique\_name\_field

```python
def unique_name_field(key: str,
                      question: str,
                      taken: set[str],
                      *,
                      help_text: Optional[str] = None) -> FormField
```

Return a required free-text field whose value must be unused.

The answer must be non-empty and, compared case-insensitively, must
not already be one of ``taken``, which holds the lower-cased names
already in use. This suits a person name that must be unique but may
otherwise contain any characters, unlike the stricter name_field.

<a id="backlogops.wizard_forms.choice_field"></a>

#### choice\_field

```python
def choice_field(key: str,
                 question: str,
                 choices: Sequence[str],
                 *,
                 default: Optional[str] = None,
                 help_text: Optional[str] = None) -> FormField
```

Return a single-choice field, optionally with a default choice.

<a id="backlogops.wizard_forms.yes_no_field"></a>

#### yes\_no\_field

```python
def yes_no_field(key: str,
                 question: str,
                 default: bool,
                 *,
                 help_text: Optional[str] = None) -> FormField
```

Return a yes/no field with the given default.

<a id="backlogops.wizard_forms.int_field"></a>

#### int\_field

```python
def int_field(key: str,
              question: str,
              *,
              default: Optional[int] = None,
              minimum: Optional[int] = None,
              maximum: Optional[int] = None) -> FormField
```

Return an integer field, pre-filled with its default if it has one.

A field with no default must be filled in, such as the level number
of a row the user adds to a list matrix.

<a id="backlogops.wizard_forms.number_field"></a>

#### number\_field

```python
def number_field(key: str,
                 question: str,
                 *,
                 default: Optional[float] = None,
                 minimum: Optional[float] = None,
                 maximum: Optional[float] = None) -> FormField
```

Return a decimal field, pre-filled with its default if it has one.

The field itself checks that the answer is a number within the
inclusive bounds and returns the default for a blank answer. A field
with no default must be filled in.

<a id="backlogops.wizard_forms.duration_field"></a>

#### duration\_field

```python
def duration_field(key: str,
                   question: str,
                   style: DurationStyle,
                   *,
                   help_text: Optional[str] = None) -> FormField
```

Return a required duration field written in the given style.

The field itself reads the text under the style, refuses a negative
duration and shows a value in the style's preferred way, so only an
empty answer needs a check of its own.

<a id="backlogops.wizard_forms.opt_choice_field"></a>

#### opt\_choice\_field

```python
def opt_choice_field(key: str,
                     question: str,
                     choices: Sequence[str],
                     *,
                     help_text: Optional[str] = None) -> FormField
```

Return a single-choice field that may be left without a choice.

<a id="backlogops.wizard_forms.date_field"></a>

#### date\_field

```python
def date_field(key: str,
               question: str,
               *,
               help_text: Optional[str] = None) -> FormField
```

Return a required date field, shown with a calendar picker.

<a id="backlogops.wizard_forms.opt_date_field"></a>

#### opt\_date\_field

```python
def opt_date_field(key: str,
                   question: str,
                   *,
                   help_text: Optional[str] = None) -> FormField
```

Return an optional date field that may be left blank.

<a id="backlogops.backlog_ops_wizard"></a>

# backlogops.backlog\_ops\_wizard

Interactively build a workforce or a full backlog-ops configuration.

The public helpers :func:`available_teams_wizard` and
:func:`backlog_ops_wizard` ask the user for the company work hours, the
persons and their personal work-hour exceptions, the teams with their
members, and, for the full configuration, whether remaining time
estimates are also used, the named TableIO presets, the backlog item
levels, the guess for an unestimated item, the status-name map, the GUI
display and the Jira integration. They drive any ``WizardUiBridge`` of
``wizard_ui_bridge``, so the same wizard logic runs on a console text
interface, a Textual full-screen interface or a graphical user interface.

The repeated parts of the workforce (the company periods, the persons and
their work-hour exceptions, and the members and full-time-equivalent
exceptions of a team) are each asked as one list matrix, where the user
sees every item and adds or deletes rows. In a matrix of periods,
entering a start date fills an empty end date with the following day. The
teams are asked the same way:
first one matrix of every team name and its aliases, so the user sees
which teams there are, then the members of each team, one team at a time
with the team named in each question, and finally one matrix with a row
per team for its velocity, sprint length and sum of full-time
equivalents. Most teams have no alias, so the teams matrix starts with a
single alias column that may be left blank, and the user appends another
alias column only when a team needs it.
The navigation machinery and the per-field readers live in
:mod:`backlogops.wizard_helpers`; the input and output preset questions live
in :mod:`backlogops.io_preset_wizard`, and the questions about estimates in
:mod:`backlogops.estimate_wizard`.

<a id="backlogops.backlog_ops_wizard.available_teams_wizard"></a>

#### available\_teams\_wizard

```python
def available_teams_wizard(ui_bridge: WizardUiBridge,
                           *,
                           default: Optional[AvailableTeams] = None,
                           backward: bool = False) -> AvailableTeams
```

Interactively create an available workforce configuration.

**Arguments**:

- `ui_bridge` - Bridge between the wizard and the user interface.
- `default` - Workforce whose values pre-fill the wizard. This can be
  what a configuration file already holds, what the user answered
  before going back in an enclosing wizard, or a starting point
  the application suggests.
- `backward` - When True, the wizard starts at its last question instead
  of the first. This is set to True when the user asked to go back
  into this wizard from a later question in an enclosing wizard.
  

**Returns**:

  The workforce entered by the user. Each matrix checks its own
  rows, but whole-workforce consistency, such as a person's total
  full-time equivalent, is only enforced when the result is stored.
  

**Raises**:

- `EOFError` - The input ended, or the user abandoned the wizard.

<a id="backlogops.backlog_ops_wizard.backlog_ops_wizard"></a>

#### backlog\_ops\_wizard

```python
def backlog_ops_wizard(ui_bridge: WizardUiBridge,
                       *,
                       default: Optional[BacklogOpsConfig] = None,
                       backward: bool = False) -> BacklogOpsConfig
```

Interactively create a backlog-ops configuration.

The user first says whether backlog items are also estimated in
remaining time, beside the story points that are used either way, and
if so with which default focus factor and guess for an item that has
no remaining time. The workforce is then
entered as by :func:`available_teams_wizard`, where each team is also
asked for a focus factor of its own when remaining time is used. The
user may then add any number of named input and output TableIO
configuration presets, edit the backlog item levels, say what an
unestimated backlog item is worked with, adjust the global
status-name map, and finally choose how the GUI renames columns,
shows levels and whether it leaves out empty columns. Each input preset
asks how it reads the backlog and releases file columns into the
internal fields and its own extra status names, and each output preset
asks how it renames those columns, how levels are written and whether
a column that is empty on every row is left out; the column tables
start pre-filled with the internal field names so leaving them
unchanged renames nothing. The levels start filled in with the default
levels; when the user leaves them at the defaults they are stored as
"use the defaults" rather than written out. Finally the user may
configure the Jira integration: named connections, column maps,
level-to-issue-type maps and the presets used both to read from and to
write to Jira.

**Arguments**:

- `ui_bridge` - Bridge between the wizard and the user interface.
- `default` - Configuration whose values pre-fill the wizard. This can be
  what a configuration file already holds, what the user answered
  before going back in an enclosing wizard, or a starting point
  the application suggests.
- `backward` - When True, the wizard starts at its last question instead
  of the first. This is set to True when the user asked to go back
  into this wizard from a later question in an enclosing wizard.
  

**Returns**:

  The backlog-ops configuration, ready to be written to a file.
  

**Raises**:

- `EOFError` - The input ended, or the user abandoned the wizard.

<a id="backlogops.order_by_dependencies"></a>

# backlogops.order\_by\_dependencies

Order a backlog by dependencies.

<a id="backlogops.order_by_dependencies.DependencyMode"></a>

## DependencyMode Objects

```python
class DependencyMode(Enum)
```

Mode to determine backlog position of items with dependencies.

EARLY: All items that take part in a dependency are placed as early
       as possible, before the items that take part in no
       dependency. This packs the dependency chains at the front and
       leaves a buffer of independent items after the last dependent
       item, to reduce the risk of delays in a chain of dependencies.
EVEN:  Items that take part in a dependency are spread out so that
       the dependency chains are as evenly distributed as possible
       over the complete backlog. The independent items fill the gaps
       between them. This may create a small time buffer between each
       item in a dependency chain.
KEEP:  Items that take part in no dependency keep their original
       relative order, and only the items that take part in a
       dependency are moved, and only as far as a dependency forces
       them to move. The idea is that someone has already put work
       into the order of the backlog, and we should not change it
       without a good reason. This is the default behavior.

<a id="backlogops.order_by_dependencies.precedence_relations"></a>

#### precedence\_relations

```python
def precedence_relations(
        backlog: Backlog) -> tuple[dict[str, set[str]], dict[str, set[str]]]
```

Return the must-start-before and must-start-after key relations.

The first mapping gives, for each item key, the keys of the items that
must start before that item can start, that is its transitive
prerequisites. The second mapping gives, for each item key, the keys of
the items that can only start after that item has started, that is its
transitive dependents. Both combine the explicit dependency lists with
the implicit parent relations, as documented for
:func:`backlogops.backlog.build_dependency_graph`. A parent is a start
prerequisite of its child, so a child is a start dependent of its
parent.

**Arguments**:

- `backlog` - The backlog to take the relations from.
  

**Returns**:

  The must-start-before and must-start-after relations, each as a
  mapping from an item key to the set of related item keys.

<a id="backlogops.order_by_dependencies.order_by_dependencies"></a>

#### order\_by\_dependencies

```python
def order_by_dependencies(backlog: Backlog,
                          *,
                          later: bool = False,
                          mode: DependencyMode = DependencyMode.KEEP,
                          space_around: Optional[str | Sequence[str]] = None,
                          stderr_file: TextIO = sys.stderr) -> Backlog
```

Order a backlog by dependencies.

A new backlog is returned; the argument is not modified. If no item
takes part in any dependency the argument backlog is returned
unchanged (the same object). The backlog is ordered so that a team
can start the items in backlog order without starting an item before
the items it depends on. The dependencies are taken from the start
and finish event graph of the backlog, which combines the explicit
dependency lists with the implicit parent relations. The backlog
position of an item is the order in which the team starts it, so only
a dependency that constrains the start of an item moves that item;
a finish-to-finish dependency, which only constrains completion, does
not move an item by itself.

A reference to a key that is not in the backlog is ignored. A
dependency cycle cannot be honored, but every item is still returned
exactly once, in an order that breaks the cycle. Calling
:func:`backlogops.check_backlog_consistency` first finds such
problems.

**Arguments**:

- `backlog` - The backlog to order. The argument is not modified.
- `later` - How a dependency that is not yet satisfied is resolved.
  If False (the default) the prerequisite item is pulled to a
  position just before the dependent item, and the dependent
  item keeps its position. If True the dependent item is pushed
  to a position just after its prerequisites, and the
  prerequisite items keep their position.
- `mode` - How items that take part in a dependency are placed in
  relation to items that take part in no dependency, as
  documented for :class:`DependencyMode`. The default is KEEP.
- `space_around` - Key or keys of items that should have as many other
  items as possible placed between them and the items they
  depend on, and between them and the items that depend on them.
  For each named item the prerequisites are pulled as early as
  possible and the items that depend on it are pushed as late as
  possible, and the named item is centered among the remaining
  items. This is useful when there is a big risk of delays in a
  chain of dependencies. It only works well for one or very few
  items. None means no item is treated this way.
- `stderr_file` - The file to report errors to.
  

**Returns**:

  A new backlog with the items ordered by dependencies, or the
  argument backlog unchanged when no item takes part in a
  dependency.
  

**Raises**:

- `TypeError` - If space_around is neither None, a string, nor a
  sequence of strings.
- `KeyError` - If a space_around key is not the key of a backlog item.
- `RuntimeError` - If space_around names more keys than allowed: more
  than five, or, for a backlog of fewer than fifty items, more
  than ten percent of it (but at least one key is allowed).

<a id="backlogops.config_editing"></a>

# backlogops.config\_editing

What a configuration editor of a UI is told about this application.

The wizard asks one question after another, which is what building a
configuration from nothing wants. Editing an existing one wants the other
shape: the whole configuration on the screen at once, folded where it is
deep, so a single value can be changed without walking past everything
else. ``edit_cfg_json`` is that editor, and this module is the two answers
it asks the application for, so that the command line and the graphical
interface show one configuration the same way.

The first answer is :func:`descriptions_for`, which is what each editable
class says about its own members. Which class is edited is the class of the
configuration object the editor is given, so the caller decides whether a
complete backlog-ops configuration or a stand-alone preset is being edited,
and the descriptions of that class follow from it. A caller that has a
class rather than an object, such as a command line naming the kind of file
it edits, gets the object from ``edit_cfg_json.default_config``.

The second answer is :data:`EDIT_SETTINGS`, which is what the editor may do
to a file. Saving is the editor's own: it validates the whole configuration
through the configuration class and only then writes, keeping what it wrote
over as a ``.bak`` file, because an editor overwrites the file it read.

Nothing here opens an editor. A user interface that already runs its own
toolkit mounts the editor itself — ``edit_cfg_json_tk.TkEditorPanel`` in a
window of the application, ``edit_cfg_json_textual.edit`` in a terminal of
its own — and hands those two answers to it.

How many things a member holds is the editor's to change as well, so a
named preset, a Jira connection, a person, a team, a membership, an
exception, a level and an entry of any of the maps can each be added beside
the ones that are there, taken out again, and moved within a list. A new
element is never invented: it is an object of the class the declaration
names, a copy of what the container holds now, or the empty value that the
declared type of the member says an element is. That is what the first of
the notes below follows from.

Four things are worth knowing before the editor is offered instead of the
wizard:

* One entry of the Jira column maps is a map of its own, and a new one is
  the empty map. A field of it is a tuple of Jira attribute paths, which
  the editor cannot make, so there is no pattern for one until the map
  holds one to copy: an empty column map offers nothing and says why below
  itself, and writing its first field is the wizard's. Every other
  container, an issue-type map included, can be given its first element,
  because the class names the type of one or its declared type says what
  an element is.
* The levels keep a row in a configuration that leaves them out, because a
  member the class omits is still a member. Choosing a list as its type
  gives an empty list, which cannot be given a first level, because a
  level is not a class the editor can make, and which is not what leaving
  the levels out means and is refused as such. Choosing ``None`` puts the
  member back to holding nothing, which is the built-in levels. Writing
  the levels the first time is done using the wizard.
* A person is keyed by their own name in lower case, so renaming one means
  adding an entry under the new key and removing the old one; editing the
  name alone leaves a configuration the class refuses.
* The editor reads the declarations of a class and not the insides of its
  validators, so it offers a change that this library then refuses where
  only a validator knows better: a week day taken out of the company
  schedule, or a level that loses its name, because a level is a plain
  object in the file rather than a nested configuration class. What the
  class said is shown at the member it is about.

<a id="backlogops.config_editing.EDIT_SETTINGS"></a>

#### EDIT\_SETTINGS

What the editor may do to a configuration file of this application.

The extension is added to a destination that has none, and a name with
another extension is accepted, which is how the wizard commands complete a
file name too. Overwriting a file this session has not written is confirmed
first and the previous content is then kept as that name plus ``.bak``,
because the editor writes over the file it read and that file may hold a
configuration somebody else wrote.

The default key combinations apply: none of them is taken by the
application around the editor.

<a id="backlogops.config_editing.CLASS_DESCRIPTIONS"></a>

#### CLASS\_DESCRIPTIONS

What each editable configuration class says about its own members.

<a id="backlogops.config_editing.descriptions_for"></a>

#### descriptions\_for

```python
def descriptions_for(config: Config) -> Optional[Descriptions]
```

Return what the class of one configuration says about its members.

**Arguments**:

- `config` - The configuration object that is to be edited.
  

**Returns**:

  The descriptions of that class, or None for a class this library
  says nothing about, which the editor shows without descriptions.

<a id="backlogops.backlog_in_release_order"></a>

# backlogops.backlog\_in\_release\_order

Functions to sort backlog items in release order.

<a id="backlogops.backlog_in_release_order.backlog_in_release_order"></a>

#### backlog\_in\_release\_order

```python
def backlog_in_release_order(backlog: Backlog,
                             releases: Releases,
                             *,
                             honor_dependencies: bool = False,
                             later: bool = False,
                             stderr_file: TextIO = sys.stderr) -> Backlog
```

Return the backlog items ordered to follow the release order.

A new backlog is returned and the ``backlog`` argument is never
modified, not even when it is already in release order.

The release order is taken as is from the ``releases`` list: items
are grouped by release in the order the releases appear in that list.
This function does not sort the releases by date; order the releases
first (for example with
:func:`backlogops.releases.order_releases_by_date`) when a date order
is wanted. Items that share a release keep their original relative
order from ``backlog``. An item with no release, or with a release
that is not in the ``releases`` list, is placed after the items of the
last listed release, again keeping its original relative order. A
release named by an item but missing from ``releases`` is reported to
``stderr_file`` but does not raise.

When ``honor_dependencies`` is False (the default) this grouping by
release is the whole result, and ``later`` has no effect.

When ``honor_dependencies`` is True the result is still led by the
release order, but no item is placed before an item that must be
delivered before it. An item ``X`` must be delivered before an item
``Y`` when ``Y`` names ``X`` in ``depends_on_f2s`` or
``depends_on_f2f``, or when ``X`` is a child of ``Y`` (so a child is
always placed before its parent). A ``depends_on_s2s`` reference does
not affect the order, because it constrains only the start of an item,
not its delivery. The result is always a valid delivery order, and
references to keys that are not in the backlog are ignored.

A dependency can disagree with the release order: a prerequisite may
be planned for a *later* release than the item that depends on it.
The ``later`` argument chooses how to resolve such a conflict, and it
matters only when ``honor_dependencies`` is True:

- ``later`` False (the default) moves the *prerequisite earlier*. The
item that depends on it keeps its release, and the prerequisite is
delivered ahead of its own release so that it is ready in time. The
dependent's release wins and pulls its prerequisites forward. This
is useful when the planned release of the dependent must hold.

- ``later`` True moves the *dependent later*. The prerequisite keeps
its release, and the item that depends on it is delivered after the
prerequisite, behind its own release. The prerequisite's release
wins and pushes its dependents back. This is useful when the
planned release of the prerequisite must hold.

Worked example. Item ``builder`` is planned for the first release but
depends on item ``engine`` planned for the second release, so
``engine`` must be delivered before ``builder``. With ``later`` False
the result keeps ``builder`` in the first release and pulls ``engine``
in ahead of it, delivering ``engine`` early. With ``later`` True the
result keeps ``engine`` in the second release and pushes ``builder``
out to be delivered after it. Either way ``engine`` ends up before
``builder`` and the order stays a valid delivery order.

The ``later`` argument has the same meaning here as in
:func:`backlogops.order_by_dependencies`.

Calling :func:`check_backlog_consistency` before calling this function
is recommended.

**Arguments**:

- `backlog` - The backlog to order. This argument is not modified.
- `releases` - The releases to use for ordering. Their order in this
  list defines the release order; the list is not modified.
- `honor_dependencies` - If True, never place an item before an item
  that must be delivered before it, as described above. Default
  is False.
- `later` - Chooses how a dependency that disagrees with the release
  order is resolved when ``honor_dependencies`` is True. If
  False (the default) the prerequisite is pulled to an earlier
  release and the dependent keeps its release. If True the
  dependent is pushed to a later release and the prerequisite
  keeps its release. Has no effect when ``honor_dependencies``
  is False. Default is False.
- `stderr_file` - The file to report a missing release reference to.
  

**Returns**:

  A new backlog with the items ordered as described above.

<a id="backlogops.move_keys_first"></a>

# backlogops.move\_keys\_first

Reorder a backlog from a key list and extract keys by level.

<a id="backlogops.move_keys_first.move_keys_first"></a>

#### move\_keys\_first

```python
def move_keys_first(backlog: Backlog,
                    keys: Sequence[str],
                    stderr_file: TextIO = sys.stderr) -> Backlog
```

Move the items named by ``keys`` to the front of the backlog.

A new backlog is returned; the argument is not modified. The named
items lead the backlog in the order of ``keys``. Each named item is
preceded by its descendants in post order: a child comes right before
its own parent, and that parent right before the grandparent, all the
way up to the named item. For example, if ``E`` is a parent of ``S1``
and ``S2`` and ``S2`` is a parent of ``T``, moving ``E`` first yields
``S1, T, S2, E``. Siblings keep their original backlog order. A named
descendant is not pulled in this way; it is placed by its own key, so
it may end up after its named parent. A descendant is pulled to the
front only when it appears after its named ancestor in the backlog, so
that no item is moved to a later position because of an ancestor's
key. All items that are neither named nor pulled to the front keep
their original order after the front block.

**Arguments**:

- `backlog` - The backlog to reorder. The argument is not modified.
- `keys` - The keys to move to the front, in the wanted order. The keys
  must be unique and must exist in the backlog.
- `stderr_file` - The stream to report errors to.
  

**Returns**:

  A new backlog with the named items moved to the front.
  

**Raises**:

- `KeyError` - If a key is not found in the backlog.
- `ValueError` - If a key is not unique.

<a id="backlogops.move_keys_first.get_keys_in_order"></a>

#### get\_keys\_in\_order

```python
def get_keys_in_order(backlog: Backlog,
                      only_levels: int | str | Sequence[int | str],
                      levels: Optional[Levels] = None) -> list[str]
```

Return the keys of the backlog items at the given levels, in order.

The keys are returned in the order they appear in the backlog, keeping
only the items whose level is among ``only_levels``. A level may be
given as a level number or as a level name or alias. A name or alias
is resolved through ``levels`` (the default levels when ``levels`` is
None). A level number is used as is and need not be one of ``levels``.

**Arguments**:

- `backlog` - The backlog to take the keys from.
- `only_levels` - The levels to keep, as a single int or str or as a
  sequence of ints and strs.
- `levels` - The levels used to resolve a level name or alias, or None
  to use :data:`DEFAULT_LEVELS`.
  

**Returns**:

  The keys of the matching items, in backlog order.
  

**Raises**:

- `TypeError` - If ``only_levels`` is not an int, a str, or a sequence
  of ints and strs.
- `ValueError` - If a level name or alias matches no level.

<a id="backlogops.estimate_ready_date"></a>

# backlogops.estimate\_ready\_date

Estimate the ready date of backlog items from story points.

The estimate from remaining time is in
:mod:`backlogops.estimate_rt_ready_date`.

<a id="backlogops.estimate_ready_date.estimate_ready_date"></a>

#### estimate\_ready\_date

```python
def estimate_ready_date(
        backlog: Backlog,
        available_teams: AvailableTeams,
        start_date: Optional[date] = None,
        stderr_file: TextIO = sys.stderr,
        *,
        default_story_points: Optional[DefaultStoryPoints] = None) -> Backlog
```

Estimate the ready date of backlog items.

The teams start working on the start date, which defaults to today
when None is given. The backlog items are worked in their given
order. Each item is worked by its assigned team, or, when it names
no team, by the team that becomes free earliest. Only one team works
an item, and a team works one item at a time, in backlog order. When
a team's daily capacity covers more than one item, several items
finish on the same day, and the next item carries on from the
leftover capacity of the day the current one finished.

The story points an item still needs are turned into calendar time
from the team's velocity, rescaled by the team's effective capacity
on each day. That capacity follows every member's full-time
equivalent and actual work hours, so weekends, company holidays,
personal vacation, learning periods and ordered over-time all change
the pace. A standard work day is the longest day in the company
weekly schedule. The story points of TODO and IN_PROGRESS items are
all treated as still left to do; DONE and REJECTED items need no work
and get no estimated date. See also the Status enum.

What an item that carries no story points of its own is worked with
is decided by :func:`backlogops.use_story_points` from the given
default story points: an item with children is a container and is no
work of its own, and an item without children is guessed at from its
level.

A parent's estimated date is lifted to be no earlier than its latest
child's, applied through the whole hierarchy, because a parent cannot
be ready before its children even though work on the parent itself
may be scheduled earlier. A finished child does not delay its parent,
but a parent of a child that is not finished and gets no estimated
date gets no estimated date either.

Dependencies between items are not considered; the backlog is assumed
to be ordered so that the teams can work the items in order. When an
item names a team that is not in the workforce, when no team is
available, or when the chosen team has no capacity for the item, the
item gets no estimated date and a warning is reported.

**Arguments**:

- `backlog` - The backlog to estimate the ready date of. The argument
  is not modified. The backlog must be ordered so that the
  teams can work the items in order.
- `available_teams` - The available teams used to estimate the ready
  date, including absence, velocity and work hours.
- `start_date` - The day the teams start working, or None for today.
- `stderr_file` - The file to report warnings to.
- `default_story_points` - What a backlog item that nobody has
  estimated is worked with. None is deprecated and only kept
  for backward compatibility: it works such an item with no
  story points at all and reports a DeprecationWarning.
  

**Returns**:

  A new backlog whose items carry the estimated ready date. The
  other fields are copied unchanged from the given items.

<a id="backlogops.estimate_ready_date.set_plan_from_estimate"></a>

#### set\_plan\_from\_estimate

```python
def set_plan_from_estimate(backlog: Backlog,
                           stderr_file: TextIO = sys.stderr) -> Backlog
```

Set the planned ready dates from the estimated ready dates.

For each backlog item the planned ready date is set to the estimated
ready date, copying None when the estimated ready date is None.

**Arguments**:

- `backlog` - The backlog to set the planned ready dates of. The
  argument is not modified.
- `stderr_file` - The file to report errors to.
  

**Returns**:

  A new backlog whose items carry the planned ready date taken from
  the estimated ready date. The other fields are copied unchanged.

<a id="backlogops.jira_write_fields"></a>

# backlogops.jira\_write\_fields

Invert a Jira column map into write payloads and issue-link specs.

Writing to Jira is the inverse of reading: a value read from a Jira
attribute path is written back to the same path. This module holds the
pure helpers that set or clear one Jira field from a mapped path
(:func:`_place_value` and :func:`_clear_value`, and the parent update
fields from :func:`_parent_fields` and :func:`_clear_parent_fields`) and
that derive how a dependency field is written as a Jira issue link
(:func:`_link_specs`). Writing is the exact inverse except for a remaining
time read from a read-only time tracking path, which is placed as Jira's
writable remaining estimate by the helpers of
:mod:`backlogops.jira_write_time`. It also defines :class:`FailedField` and
:class:`FailedLink`, the results of a field value and of a link that Jira
refused. The orchestration that creates issues and writes the links lives
in :mod:`backlogops.jira_write`, which imports these helpers.

<a id="backlogops.jira_write_fields.FailedField"></a>

## FailedField Objects

```python
class FailedField(NamedTuple)
```

A field of an issue in Jira that Jira refused to set.

The issue itself exists in Jira and keeps its key;
only this field's value was not stored, typically because Jira does
not accept the value, such as a fix version the project does not have.

Fields:
    item: The stored source item, carrying its Jira key.
    field: The Jira field that was not set; a custom field also shows
        its display name, as ``customfield_10016 (Story point
        estimate)``.
    reason: A concise reason Jira gave for refusing the value.

<a id="backlogops.jira_write_fields.FailedLink"></a>

## FailedLink Objects

```python
class FailedLink(NamedTuple)
```

A link between two items that could not be written to Jira.

Fields:
    item: The stored source item, carrying its Jira key.
    target: The Jira key the link points to, a parent or a dependency.
    relation: The link relation, ``'parent'`` or the Jira link type
        name such as ``'Blocks'``.
    reason: A concise reason the link could not be written.

<a id="backlogops.work_hours"></a>

# backlogops.work\_hours

Work hours schedule and exceptions.

<a id="backlogops.work_hours.WeekDay"></a>

## WeekDay Objects

```python
class WeekDay(IntEnum)
```

Week day.

<a id="backlogops.work_hours.DEFAULT_WORK_WEEK"></a>

#### DEFAULT\_WORK\_WEEK

The default work week.

<a id="backlogops.work_hours.ExceptionWorkHours"></a>

## ExceptionWorkHours Objects

```python
@dataclass
class ExceptionWorkHours()
```

Exception work hours for a specific period.

The exception work hours are used to override the default work hours
for a specific period. This can be used to mark holidays or other days
with different work hours. It can also be used to mark a period with
ordered over-time work.
When used for an individual employee, the company exceptions are seen
as part of the schedule.

Fields:
    start_date: The first day of the exception (inclusive).
    end_date: The last day of the exception (inclusive). Must not be
              before start_date.
    hours_per_day: The work hours per day during the exception. Must
                   not be negative.
    new_work_days: If True, the exception adds new work days compared
                   to the schedule. That is the hours per day also
                   applies to days with no work hours in the schedule.
                   If False, the exception does not add new work days.
                   That is the hours per day only applies to days with
                   work hours in the schedule.
                   If an individual employee has an exception to work
                   during days the company is closed, the new_work_days
                   flag must be True.

Exceptions in one list (a company or a person) must not overlap, so
that the work hours of any day are defined by at most one exception.

<a id="backlogops.work_hours.ExceptionWorkHours.check_consistency"></a>

#### check\_consistency

```python
def check_consistency(stderr_file: TextIO = sys.stderr) -> None
```

Check the consistency of the exception work hours.

Field types are verified, the date range must be non-empty, and
the work hours per day must not be negative.

**Arguments**:

- `stderr_file` - The file to report errors to.
  

**Raises**:

- `TypeError` - If a field has the wrong type.
- `ValueError` - If the range is empty or the hours are negative.

<a id="backlogops.work_hours.CompanyWorkHours"></a>

## CompanyWorkHours Objects

```python
@dataclass
class CompanyWorkHours()
```

Company work hours.

The company work hours are used to define the work hours for a company.

Fields:
    work_hours: The work hours schedule for the company. Every week
                day must have non-negative work hours.
    exceptions: The list of exception work hours for the company.
                This should list national holidays and other days with
                different work hours. This should also include any days
                the company is closed for any reason (such as company
                wide vacations). The exceptions must not overlap.

<a id="backlogops.work_hours.CompanyWorkHours.check_consistency"></a>

#### check\_consistency

```python
def check_consistency(stderr_file: TextIO = sys.stderr) -> None
```

Check the consistency of the company work hours.

Field types are verified, the schedule must define non-negative
work hours for every week day, every exception must be consistent,
and the exceptions must not overlap.

**Arguments**:

- `stderr_file` - The file to report errors to.
  

**Raises**:

- `TypeError` - If a field has the wrong type.
- `ValueError` - If the schedule or an exception is invalid, or if
  two exceptions overlap.

<a id="backlogops.format_rules"></a>

# backlogops.format\_rules

Rules for formatting table data.

<a id="backlogops.format_rules.default_status_format"></a>

#### default\_status\_format

```python
def default_status_format() -> dict[Status, Fmt]
```

Return the default format specification for the status column.

<a id="backlogops.format_rules.FormatRules"></a>

## FormatRules Objects

```python
@dataclass
class FormatRules()
```

Rules for formatting table data.

<a id="backlogops.format_rules.FormatRules.backlog_first"></a>

#### backlog\_first

Whether to write the backlog before the releases.

<a id="backlogops.format_rules.FormatRules.border_style"></a>

#### border\_style

The border style to apply to the written table.

<a id="backlogops.format_rules.FormatRules.filtered_data_range"></a>

#### filtered\_data\_range

Whether to mark the written data as a filtered data range.

<a id="backlogops.format_rules.FormatRules.first_row_format"></a>

#### first\_row\_format

The format specification for the column names row.

<a id="backlogops.format_rules.FormatRules.status_format"></a>

#### status\_format

The format specification for the status column.

<a id="backlogops.format_rules.FormatRules.estimate_late"></a>

#### estimate\_late

The format for estimate values if later than planned.

<a id="backlogops.format_rules.FormatRules.estimate_early"></a>

#### estimate\_early

The format for estimate values if earlier than planned.

<a id="backlogops.format_rules.FormatRules.estimate_eq_planned"></a>

#### estimate\_eq\_planned

The format for estimate values if equal to planned.

<a id="backlogops.format_rules.FormatRules.get_status_format"></a>

#### get\_status\_format

```python
def get_status_format(status: Status) -> Fmt
```

Return the format for a status.

<a id="backlogops.format_rules.FormatRules.turn_off_cell_format"></a>

#### turn\_off\_cell\_format

```python
def turn_off_cell_format() -> None
```

Turn off all cell formatting.

Make all cells plain, without any formatting.
This does not affect the border style or the filtered data range.

<a id="backlogops.format_rules.FormatRules.cell_format_used"></a>

#### cell\_format\_used

```python
def cell_format_used() -> bool
```

Return True if any cell formatting is used.

<a id="backlogops.jira_rank_backlog"></a>

# backlogops.jira\_rank\_backlog

Rank a backlog in Jira into its given order at a chosen anchor.

:func:`jira_rank_backlog` ranks the items of a backlog in Jira so that they
end up in the order they appear in the backlog, relative to each other. It
is a convenience wrapper over
:func:`backlogops.jira_rank_by_keys.jira_rank_by_keys_raw` that takes a
backlog and a :class:`JiraRankAnchor` instead of a key list and a
``move_before`` flag.

The anchor chooses where the ordered block lands. ``FIRST_KEY`` keeps the
first item's Jira rank fixed and ranks the rest after it, and ``LAST_KEY``
keeps the last item's rank fixed and ranks the rest before it; neither reads
the rest of the backlog. ``BACKLOG_TOP`` and ``BACKLOG_BOTTOM`` place the
block at the top or the bottom of the backlog the preset filter reads, so
the current filter result is read to find that end while every other issue
keeps its rank.

This module also holds the shared :class:`JiraRankAnchor` enum, the
:class:`BadJiraRankFilter` error and the filter and placement helpers used
by :func:`backlogops.jira_rank_move_keys.jira_rank_move_keys`.

<a id="backlogops.jira_rank_backlog.JiraRankAnchor"></a>

## JiraRankAnchor Objects

```python
class JiraRankAnchor(Enum)
```

The fixed reference point a ranking is arranged around.

``BACKLOG_TOP`` and ``BACKLOG_BOTTOM`` place the ranked items at the top
or bottom of the whole backlog the filter reads. ``FIRST_KEY`` keeps the
first listed key fixed and ranks the rest after it, and ``LAST_KEY``
keeps the last listed key fixed and ranks the rest before it.

<a id="backlogops.jira_rank_backlog.BadJiraRankFilter"></a>

## BadJiraRankFilter Objects

```python
class BadJiraRankFilter(ValueError)
```

Raised when a filter cannot be used for ranking in Jira.

A filter used for ranking must read the backlog in its Jira rank
order, so it may only order by rank ascending. This is raised when the
filter orders by anything else.

<a id="backlogops.jira_rank_backlog.BadJiraRankFilter.__init__"></a>

#### \_\_init\_\_

```python
def __init__(*, jql_text: str, message: str) -> None
```

Store the filter and the reason and build the message.

<a id="backlogops.jira_rank_backlog.RankEnv"></a>

## RankEnv Objects

```python
@dataclass(frozen=True)
class RankEnv()
```

The connection, preset and options for a post-write ranking.

Bundles the arguments the add and update operations share when they
also rank, so :func:`rank_backlog_or_warn` stays a short call. An
``anchor`` of None ranks nothing.

<a id="backlogops.jira_rank_backlog.jira_rank_backlog"></a>

#### jira\_rank\_backlog

```python
def jira_rank_backlog(connections: JiraConnections,
                      preset_name: str,
                      backlog: Backlog,
                      *,
                      anchor: JiraRankAnchor,
                      filter_override: Optional[str] = None,
                      levels: Optional[Levels] = None,
                      status_map: Optional[dict[str, Status]] = None,
                      stderr_file: TextIO = sys.stderr) -> None
```

Rank the backlog items in Jira into the order they appear in.

The items are ranked in Jira so that they end up in the backlog's order
relative to each other. Every item must already exist in Jira. The
``anchor`` chooses where the ordered block lands, as described on
:class:`JiraRankAnchor`. For ``BACKLOG_TOP`` and ``BACKLOG_BOTTOM`` the
preset filter (or ``filter_override``) is read to find the backlog end;
it may only order by rank ascending. A backlog of fewer than two items
with a key-relative anchor needs no ranking and returns at once.

**Arguments**:

- `connections` - The pool of live Jira clients and the configuration
  holding the preset.
- `preset_name` - The name of the Jira preset to use.
- `backlog` - The items to rank, in the wanted order. Keys must be
  unique and present in Jira. Not modified.
- `anchor` - Where the ordered block lands in the Jira rank order.
- `filter_override` - A Jira filter used instead of the preset's when an
  end anchor reads the backlog; it may only order by rank.
- `levels` - The levels used to resolve a string level while reading, or
  None for the default levels.
- `status_map` - Extra Jira status names mapped to Status members, or
  None. Needed when the Jira statuses are not the built-in names.
- `stderr_file` - Stream used for user-facing diagnostics.
  

**Raises**:

- `KeyError` - If the preset or a referenced connection or map is
  missing.
- `BadJiraRankFilter` - If an end anchor reads a filter that orders by
  anything but rank.
- `JiraKeyError` - If an item key is not present in Jira.
- `JiraTooManyLoops` - If the ranking does not converge within the loop
  limit.
- `JIRAError` - If a Jira ranking call fails.

<a id="backlogops.jira_rank_backlog.rank_backlog_or_warn"></a>

#### rank\_backlog\_or\_warn

```python
def rank_backlog_or_warn(env: RankEnv, present: Backlog,
                         key_map: dict[str, str]) -> None
```

Rank the present items in Jira in order, reporting a refusal.

This is used after adding or updating a backlog to also set its Jira
rank order. Each present item's key is remapped through ``key_map``, so
an item added in the same run is ranked by its assigned Jira key, and
the items are ranked in their given order at the environment's anchor
using the preset filter. An anchor of None ranks nothing. A ranking
Jira refuses is reported as a warning and does not undo the completed
add or update.

<a id="backlogops.io_preset_wizard"></a>

# backlogops.io\_preset\_wizard

Interactively create a stand-alone TableIO input or output preset.

The public :func:`preset_wizard` asks whether to build an input or an
output preset and then the same questions the full configuration wizard
asks for one preset of that direction: the TableIO endpoint format and
options, how the backlog and releases file columns relate to the internal
fields, for an input preset its extra status-name map, and, for an output
preset, how levels are written and whether a column that is empty on
every row is left out. A stand-alone
preset has no name of its own; the file it is written to is the preset.

The ``_build_input_presets`` and ``_build_output_presets`` collectors ask a
counted list of *named* presets and are reused by the full configuration
wizard, where each preset additionally has a name.

<a id="backlogops.io_preset_wizard.preset_wizard"></a>

#### preset\_wizard

```python
def preset_wizard(
        ui_bridge: WizardUiBridge,
        *,
        default: Optional[InputFormatConfig | OutputFormatConfig] = None,
        backward: bool = False) -> InputFormatConfig | OutputFormatConfig
```

Interactively create a stand-alone input or output TableIO preset.

The wizard first asks whether to build an input or an output preset,
then asks exactly the questions the full configuration wizard asks for
one preset of that direction: the TableIO endpoint format and options,
how the backlog and releases file columns relate to the internal
fields, for an input preset its extra status-name map, and, for an
output preset, how levels are written and whether a column that is
empty on every row is left out. A stand-alone preset has no name of
its own; the file it is written to is the preset, referred to by its
file name where an input or output
configuration is taken.

**Arguments**:

- `ui_bridge` - Bridge between the wizard and the user interface.
- `default` - Input or output preset whose values pre-fill the wizard.
  This can be what a preset file already holds, what the user
  answered before going back in an enclosing wizard, or a
  starting point the application suggests.
- `backward` - When True, the wizard starts at its last question instead
  of the first. This is set to True when the user asked to go back
  into this wizard from a later question in an enclosing wizard.
  

**Returns**:

  The input or output format configuration, ready to be written to a
  stand-alone configuration file.
  

**Raises**:

- `EOFError` - The input ended, or the user abandoned the wizard.

