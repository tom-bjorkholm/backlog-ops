# backlogops

There are 3 related packages for backlog operations:

- **[backlogops](https://pypi.org/project/backlogops/)** a collection of library
  functions to manipulate backlogs

- **[backlogops-cli](https://pypi.org/project/backlogops-cli/)** command line
  interface to use the functions in the library. This is just a thin wrapper
  around the library functions. It serves a dual purpose as both an example of
  how to use the library and as a tool for the user to use the library.

- **[backlogops-gui](https://pypi.org/project/backlogops-gui/)** graphical user
  interface to use the functions in the library. It is based on TkInter. The
  ambition is to keep it as a thin wrapper around the library.

## Project status

The three packages share a version number and are released together.

The library is not meant to ever be "finished": using it for real planning keeps
surfacing new ideas. Some of those will be added to backlogops itself, and
others will fit better in separate packages built on top of backlogops.

## Available functionality

The following functionality is available in all 3 packages:

- Reading backlog and releases from file types that TableIO supports reading
  from (Currently CSV, Excel, and ODS).

- Writing backlog and releases to file types that TableIO supports writing to
  (Currently CSV, Excel, ODS and 9 other file formats).

- File format is detected from the file extension, but may be overridden.

- Adjust release content to fit the planned release dates.

- Create a demonstration backlog and releases (for exploring the features).

- Estimate ready date for the backlog items based on available teams, team
  velocity, vacation dates, periods with half time work, etc.

- Alternatively, where remaining time estimates are required, estimate ready
  dates from the remaining time of the backlog items and the focus factor of the
  teams (story points are recommended).

- Configure what a backlog item that nobody has estimated counts as, per backlog
  item level, so that an unestimated item does not make the estimated dates too
  optimistic.

- Extract backlog keys at given backlog item levels.

- Reorder the backlog so that the dependencies are satisfied.

- Reorder the backlog so that items identified by keys in a list come first. If
  the key is at a higher level it will bring all items it is a parent of in
  front of it (recursively).

- Reorder the backlog in release order, optionally taking dependencies into
  account.

- Set planned release dates from the estimated release dates.

- Calculate the release dates from the backlog items estimated ready dates, with
  a configurable buffer time.

- Validate the backlog and releases for consistency.

- Convert a backlog and releases between table file formats.

- Order the releases by their planned or estimated date.

- Rename columns when reading a file and when writing a file.

- Leave out columns that are empty on every row, when writing a file and when
  showing the backlog in the GUI.

- Map custom status names in input files to backlog item statuses.

- Choose how backlog item levels are written: by number, by name, or both, and
  configure custom level names.

- Create stand-alone input or output preset configuration files.

- Migrate an older configuration or preset file to the current file format.

- A wizard to create a backlog-ops configuration file with the workforce, named
  input and output presets, level names, status name mapping, the guess for
  unestimated items, whether remaining time estimates are also used, how the
  graphical user interface shows the data, and the Jira integration.

- An editor showing a whole configuration file or a stand-alone preset file at
  once, folded where it is deep, to change a single value without stepping
  through the wizard.

- Encrypt the Jira API token to a pass-phrase-protected file, so that no
  configuration file holds the token in clear text.

- Read a backlog and releases from Jira into a backlog and release table.

- Write a backlog to Jira, creating a new Jira issue for each backlog item.

- Update a backlog that is already in Jira, changing only the chosen columns.

- Add the releases to Jira as Jira versions.

- Update the releases in Jira, setting their dates to the planned release dates.

- Order the releases in Jira by date, by a name list, or by the input order.

- Rename releases in Jira, changing the Jira version names.

- Move backlog items to a chosen anchor in the Jira rank order, following a key
  list.

- Report what a Jira operation did not do. Every Jira result opens with what
  Jira refused or what was skipped, so a value that was not written is visible
  without reading the whole listing.

- Show the custom fields of Jira, the fields an issue's edit screen accepts, and
  the raw JSON Jira holds for a field of an issue, to find the correct Jira
  field mapping (library and CLI only).

## The operating model

The operating model that most of the functionality is designed for is that the
teams work off a single backlog in the order of the backlog. The backlog items
are ordered by priority and dependencies to allow the teams to work in the
backlog order. Each backlog item and each release may have a planned ready date,
that records what has been communicated to the customer. Each backlog item and
each release may have an estimated ready date, that is calculated from the
current backlog state, the team velocity (or, for remaining time estimates, the
focus factor), and what we know about the availability of the team members.

## The backlog item fields

Each backlog item has the following fields that are used by the algorithms in
the library:

- `key` The key of the backlog item. Required. Must be unique. Must not be
  empty, must not contain whitespace and must not contain any of the characters
  , . ; : ( ) \[ \] \{ \}.

- `level` The level of the backlog item. Required. Must be an integer. In an
  input file it may also be given as a level name.

- `title` The title of the backlog item. Required. Must not be empty.

- `story_points` The story points of the backlog item. Optional. An item with no
  story points is one that nobody has estimated yet, and what such an item is
  worked with when a completion date is estimated is configured. May be a
  fraction, such as 0.5.

- `status` The status of the backlog item. Required.

- `parent_key` The key of the parent backlog item. Optional. Must exist as a key
  in the backlog. Parent keys are used to build the hierarchy of the backlog.
  The parent key must be at a higher level than the current item. Parent keys
  introduce implicit dependencies between items: the current item cannot start
  before the parent item starts, and the parent item cannot finish before all
  its children have finished.

- `release` The release of the backlog item. Optional. Must not be empty string,
  must not start or end with whitespace, and must not contain tabs, newlines or
  control characters.

- `team` The team responsible for the backlog item. Optional. Must not be empty
  string. Must be a valid team name. If None the item can be done by any team.
  If not None, the item can only be done by the specified team.

- `remaining_time` The remaining time of the backlog item, as ideal focused work
  time of one person. Optional. Only used by the alternative remaining time
  estimates; story points are recommended. Must not be negative.

- `depends_on_f2s` The list of keys of the backlog items that must have been
  finished before the current item can start. May be empty.

- `depends_on_f2f` The list of keys of the backlog items that must have been
  finished before the current item can finish. May be empty.

- `depends_on_s2s` The list of keys of the backlog items that must have been
  started before the current item can start. May be empty.

- `planned_ready_date` The planned ready date of the backlog item. The date that
  is communicated to the customer. Optional.

- `estimated_ready_date` The estimated ready date of the backlog item. Optional.

Additionally each backlog item can have any number of other fields.

## Installing backlogops

### On macOS and Linux

To install backlogops on macOS and Linux, run the following command:

````sh
pip3 install --upgrade backlogops
````

### On Microsoft Windows

To install backlogops on Microsoft Windows, run the following command:

````sh
pip install --upgrade backlogops
````

## Using backlogops documentation

For a better understanding of how to use the library, CLI or GUI, see the user
documentation:
[Using backlogops](https://github.com/tom-bjorkholm/backlog-ops/blob/master/doc/using_backlogops/README.md)

## API documentation

For more detailed code documentation, see the API documentation:

- [Library public API](https://github.com/tom-bjorkholm/backlog-ops/blob/master/doc/backlogops_api.md)

- [Library protected API](https://github.com/tom-bjorkholm/backlog-ops/blob/master/doc/backlogops_protected_api.md)

- [Public CLI code documentation](https://github.com/tom-bjorkholm/backlog-ops/blob/master/doc/backlogops_cli.md)

- [Protected CLI code documentation](https://github.com/tom-bjorkholm/backlog-ops/blob/master/doc/backlogops_protected_cli.md)

- [Public GUI code documentation](https://github.com/tom-bjorkholm/backlog-ops/blob/master/doc/backlogops_gui.md)

- [Protected GUI code documentation](https://github.com/tom-bjorkholm/backlog-ops/blob/master/doc/backlogops_protected_gui.md)

## Library main entry points

All names an application programmer is most likely to need are
re-exported from the top-level `backlogops` package, so they can be
imported directly, for example:

````python
from backlogops import (
    read_backlog_releases, order_by_dependencies, estimate_ready_date,
    get_demo_backlog)
````

### Core data model

- `Backlog`, `BacklogItem`, `Status`: the backlog and its items.

- `Releases`, `Release`: the planned releases.

- `BacklogReleases`: a backlog together with its releases.

- `AvailableTeams`, `Team`, `Person`, `Membership`: the workforce that
  the date estimation uses.

### Reading and writing

- `read_backlog_releases`, `write_backlog_releases`: read and write a
  backlog and its releases from and to a table file, including the
  remaining time of each item, and leaving out columns that are empty
  on every row when the output preset asks for it.

- `read_available_teams`, `write_available_teams`: read and write the
  available-teams workforce on its own.

- `read_backlog_ops_config`, `write_backlog_ops_config`,
  `get_backlog_ops_config`: read, write, and look up the top-level
  `BacklogOpsConfig` (workforce, named input and output presets, the
  status-name map, the guess for unestimated items, whether remaining
  time estimates are also used, the GUI display settings, the Jira
  configuration, and the optional backlog item levels).

- `read_key_list`, `write_key_list`: read and write a list of keys.

- `get_demo_backlog`: create a demonstration backlog and releases.

### Editing a configuration

- `CONFIG_DESCRIPTIONS`, `INPUT_DESCRIPTIONS`, `OUTPUT_DESCRIPTIONS`:
  what each configuration member is for, shown below it in the editor.
  A member has no docstring at runtime, so this is what the editor is
  told; `descriptions_for` picks the mapping of one configuration class.
  The nested TableIO endpoint is described by `tableio-cfg-json`, which
  is asked for that text rather than having it repeated here.

- `EDIT_SETTINGS`: what the editor may do to a configuration file of this
  application, including keeping what it writes over as a `.bak` file.

### Operations

- `order_by_dependencies`: reorder the backlog so that dependencies are
  satisfied.

- `move_keys_first`: reorder so that listed keys (and their children)
  come first.

- `backlog_in_release_order`: reorder the backlog to follow the release
  order, optionally honouring dependencies.

- `estimate_ready_date`, `set_plan_from_estimate`: estimate ready dates
  and set planned dates from the estimate.

- `estimate_rt_ready_date`, `FeatureDisabled`: estimate ready dates from
  remaining time and the focus factor of the teams instead of from story
  points, refused with `FeatureDisabled` unless remaining time estimates
  are enabled.

- `DefaultStoryPoints`, `use_story_points`: what a backlog item that
  nobody has estimated counts as, and the story points to work any one
  item with. The estimate uses them, so an unestimated item does not
  count as free.

- `RemainingTimeConfig`, `parse_duration`, `format_duration`: whether
  remaining time estimates are also used beside story points (story
  points are recommended), with the focus factor and the guess for
  unestimated items, and a remaining time read from and written as text.

- `estimate_release_dates`, `release_plan_on_estimate`,
  `adjust_release_content`: estimate and plan release dates, and adjust
  release content to fit the planned dates.

- `check_backlog_consistency`: validate the backlog and releases for
  consistency.

### Jira

- `read_backlog_from_jira`: read a backlog and its releases from Jira.

- `add_backlog_to_jira`, `update_backlog_in_jira`: create Jira issues
  for the backlog items, or update selected fields of existing issues.

- `add_releases_to_jira`, `update_releases_in_jira`: create Jira
  versions for the releases, or update their dates.

- `order_releases_in_jira`, `rename_releases_in_jira`: order and rename
  the Jira versions.

- `jira_rank_backlog`, `jira_rank_move_keys`: rank backlog items in the
  Jira rank order.

- `JiraIOConfig`, `JiraPreset`: the Jira connection and preset
  configuration.

- `format_add_result`, `format_backlog_updates`, `format_release_result`,
  `format_release_updates`, `format_rank_result`, `format_order_result`,
  `format_rename_result`: turn the result of a Jira operation into a
  listing that opens with what Jira refused or what was skipped.
  `report_has_problems` answers whether such a listing reports something
  that did not happen, which is what marks it in a user interface.

For the full set of public names see the API documentation linked above.

## Test summary

- Test result: 3194 passed, 1 deselected in 140s (0:02:20)
- No flake8 warnings.
- No mypy errors found.
- No pylint warnings.
- No python layout warnings.
- Built version(s): 1.7
- Build and test using Python 3.12.10
