# backlogops-gui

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

## Installing backlogops-gui

### On macOS and Linux

To install backlogops-gui on macOS and Linux, run the following command:

````sh
pip3 install --upgrade backlogops-gui
````

### On Microsoft Windows

To install backlogops-gui on Microsoft Windows, run the following command:

````sh
pip install --upgrade backlogops-gui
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

## Graphical user interface for backlog manipulation

Most of the functionality in the backlogops backlog operations library
is made available for GUI users in this GUI application.

### Tkinter

The Graphical user interface is based on
[Tkinter](https://docs.python.org/3/library/tkinter.html). Tkinter
is based on [Tcl/Tk](https://en.wikipedia.org/wiki/Tk_(software)).

For full functionality you need Tk version 9.0.2 or newer. On macOS 27
and later you need Tk version 9.0.5 or newer, as an older Tk is likely
to hang there. Tk comes with Python, so install a newer Python to get
a newer Tk.

## First startup

Start the application on Linux or mac with command
````sh
python3 -m backlogops_gui
python3 -m backlogops_gui -c config_file.cfg
````
or on Microsoft Windows with command
````sh
python -m backlogops_gui
python -m backlogops_gui -c config_file.cfg
````

At first startup you do not have any configuration file yet, so the
application shows a *No configuration* dialog offering to run the
configuration wizard, load an existing configuration file, or exit.
Cancelling the wizard or the file chooser returns to that dialog, so
the application starts only once a configuration is in place.

## Main window

The main window has some informative text, but the functionality
is in the menus.

- File

    - Read backlog from file...: Read in a file with a backlog and list
      of releases. A new backlog window will be opened with the read in
      backlog.

    - Read backlog from Jira...: Read a backlog and list of releases from
      Jira. A new backlog window will be opened with the read in backlog.

    - New demo backlog: Create a demo backlog with some backlog items and
      releases. A new backlog window will be opened with the demo backlog.

    - Exit: Close the application.

- Configuration

    - Load configuration file...: Load a configuration file, replacing the
      configuration currently active in the application.

    - Run configuration wizard...: this lets you configure the teams that work on
      the backlog and also other aspects like the dates the company is
      closed for vacation, and preset configuration for the inputs or
      outputs you want to use.

    - Edit configuration...: Show the whole configuration in a folding,
      searchable editor, so you can change one value without stepping
      through the wizard. It asks whether to edit the configuration the
      application is using or one in a file you pick. A preset, a Jira
      connection, a person, a team, a level and an entry of any of the maps
      can be added beside the ones that are there, taken out again, and
      moved within a list. Saving validates the configuration first, keeps
      what it writes over as a `.bak` file, and makes what it wrote the
      configuration in use.

    - Create IO preset file...: Create a stand-alone input or output preset
      configuration file via a wizard.

    - Edit IO preset file...: Show a stand-alone input or output preset file
      in the same folding editor. Whether the file is an input or an output
      preset is detected from the file itself.

    - Migrate IO preset file...: Migrate an older input or output preset
      file to the current file format.

    - Write configuration...: This lets you write the configuration you
      have in application to a file.

    - Encrypt Jira API token file...: Encrypt a Jira API token to a
      pass-phrase-protected file, for use with the ENCRYPTED_FILE token
      storage mode.

- Help

    - Report version information: Show version information for the
      application and its dependencies.

## Backlog window

The backlog window shows 2 read-only tables: one with the backlog and
one with the list of releases. You will want to use the menus.

At the top of the window an information region records where the data
came from and when it was read, marks the window once you change the
backlog, and offers a **Read again** button that re-reads the same
source (the same file, or the same Jira preset and filter) in place. A
re-read with unsaved changes asks for confirmation first.

Each Jira action answers in a copy-pasteable pop-up that leads with what
did not happen: what Jira refused, then what was skipped, and last what
succeeded. When something was refused the pop-up title is marked
*NOT ALL SUCCEEDED*, so it is visible even behind another window.

- Backlog

    - Order by keys...

    - Order by dependencies...

    - Order by release order...

    - Estimate ready date...

    - Estimate ready date from remaining time... (greyed out unless
      remaining time estimates are enabled in the configuration)

    - Set planned date from estimated

    - Adjust release content...

    - Adjust planned release dates...

    - Order releases by date...

    - Extract keys...

    - Save to file...

    - Close

- Jira

    - Add backlog to Jira...

    - Update backlog in Jira...

    - Add releases to Jira...

    - Update releases in Jira...

    - Order releases in Jira...

    - Rename releases in Jira...

    - Rank items in Jira...

## Test summary

- Test result: 3220 passed, 1 deselected in 74s (0:01:14)
- No flake8 warnings.
- No mypy errors found.
- No pylint warnings.
- No python layout warnings.
- Built version(s): 1.8.1
- Build and test using Python 3.15.2
