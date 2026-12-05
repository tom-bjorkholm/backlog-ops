# 1. Configuration files

[Contents](README.md) | Next: [The backlog and a demo](02_backlog_basics.md) →

---

Configuration is what turns backlogops from a set of file converters into a
tool that knows *your* teams, *your* column names and *your* Jira. This
chapter explains every kind of configuration, shows a complete example, and
walks through the single most confusing part for new Jira users: **finding
the correct field mapping**.

## The three ways a command gets its settings

1. **No configuration at all.** Commands that only move a backlog between
   files (`convert`, `order_by_deps`, and so on) work with built-in
   defaults: the file format is guessed from the file-name extension and no
   column renaming happens. This is enough for quick jobs.
2. **A backlog-ops configuration file** (usually named `backlogops.cfg`).
   This is the main configuration object. It holds the workforce, the named
   file presets, the levels, the guess for unestimated items, the status
   mapping and the whole Jira setup.
   Any command reaches it with `-c file.cfg`, or by discovery (see below).
3. **Stand-alone preset files.** A single input or output preset saved in
   its own file, handed to a command wherever an input or output format is
   expected (`-I file` / `-O file`). Useful when you want one reusable
   format description without a full configuration.

### How the configuration file is discovered

When you do not pass `-c` (CLI) or a start-up file (GUI `-c`), the file is
searched for in this order — identical for CLI and GUI:

1. `$BACKLOGOPS_CFG` — a full path to the file;
2. `backlogops.cfg` inside `$BACKLOGOPS_DIR`;
3. `.backlogops.cfg` in your home directory.

The library function behind reading and locating it is
[`get_backlog_ops_config`](../backlogops_api.md#backlogops.backlog_ops_config.get_backlog_ops_config);
reading a named file is
[`read_backlog_ops_config`](../backlogops_api.md#backlogops.backlog_ops_config.read_backlog_ops_config)
and writing one is
[`write_backlog_ops_config`](../backlogops_api.md#backlogops.backlog_ops_config.write_backlog_ops_config).

## What is inside the backlog-ops configuration file

The file is JSON. You will normally create it with the wizard rather than by
hand, but knowing the shape helps you read and tweak it. The top-level keys
are:

| Key | Purpose |
| --- | --- |
| `available_teams` | The workforce: persons, teams, and the company calendar. Used by date estimation. |
| `levels` | Your backlog levels and their names/aliases (optional; defaults apply when omitted). |
| `default_story_points` | What an item nobody has estimated counts as when dates are estimated. |
| `remaining_time` | Whether remaining time estimates are also used, beside story points (off by default; story points are recommended). |
| `status_input_map` | Maps the status words in *your* files/Jira to the four internal statuses. |
| `input_configs` | Named input presets (file format + column renaming when reading). |
| `output_configs` | Named output presets (file format + column renaming when writing). |
| `gui_display` | How columns and levels are shown on screen in the GUI. |
| `jira` | Jira connections, column maps and presets (see [Jira](#jira-configuration)). |

### The workforce (`available_teams`)

This is what date estimation needs. A team has a **velocity** measured
against a reference workforce size (`sum_fte_at_velocity`) and a
`sprint_length` **counted in working days, not calendar days**; each
member is a person with a full-time-equivalent (`fte`).
Persons and members can carry **exceptions** — vacations, parental leave, a
month at half time — and the company calendar carries holidays.

```json
"available_teams": {
    "company_work_hours": {
        "work_hours": {"MONDAY": 8.0, "TUESDAY": 8.0, "WEDNESDAY": 8.0,
                       "THURSDAY": 8.0, "FRIDAY": 8.0,
                       "SATURDAY": 0.0, "SUNDAY": 0.0},
        "exceptions": [
            {"start_date": "2026-12-24", "end_date": "2026-12-26",
             "hours_per_day": 0.0, "new_work_days": false}
        ]
    },
    "persons": {
        "ada": {"name": "Ada",
                "exceptions": [
                    {"start_date": "2026-07-01", "end_date": "2026-07-20",
                     "hours_per_day": 0.0, "new_work_days": false}]},
        "bo": {"name": "Bo", "exceptions": []}
    },
    "teams": [
        {"name": "Phoenix", "velocity": 30.0, "sum_fte_at_velocity": 2.0,
         "sprint_length": 10, "aliases": [],
         "members": [
             {"person_name": "Ada", "fte": 1.0, "start_date": "2026-01-01",
              "fte_exceptions": [
                  {"start_date": "2026-02-01", "end_date": "2026-02-28",
                   "fte": 0.5}]},
             {"person_name": "Bo", "fte": 0.5, "fte_exceptions": []}]}
    ]
}
```

Read this as: *Team Phoenix delivers 30 story points per two-week sprint of
10 working days (Monday–Friday) when it has 2 full-time people. Ada is full
time from January (but half time in February for training) and takes July
1–20 off; Bo is half time.* The sprint length is counted in **working days**,
not calendar days. From this plus the backlog, estimation can compute when
each item will be ready.

A team may also have a `focus_factor` of its own, which is used only for
[remaining time estimates](#remaining-time-estimates). It is left out of the
file while the team uses the default focus factor, which is what a team
that does not estimate in remaining time should do.

### Levels

Backlog items live at integer **levels** (higher number = broader). If you
omit `levels`, the built-in defaults apply; an empty list is refused, because
no levels at all is not what omitting the member means. Configure them to
give levels your own names and aliases (an alias lets an input file say `Bug`
where you mean level 1):

```json
"levels": [
    {"level": 0, "name": "Sub-Task", "aliases": []},
    {"level": 1, "name": "Story", "aliases": ["Bug"]},
    {"level": 2, "name": "Epic", "aliases": []}
]
```

### Default story points

An item with an empty `story_points` is one nobody has estimated yet. Unless
you say otherwise it costs nothing, which makes every date that follows it
too optimistic. `default_story_points` is the best guess to use instead:

```json
"default_story_points": {
    "extrapolate": true,
    "interpolate": true,
    "levels": [{"level": 1, "story_points": 2},
               {"level": 3, "story_points": 8}]
}
```

Two levels are given here, and the two settings fill in the rest by the
growth between the levels you gave. Level 1 with 2 points and level 3 with 8
grow by a factor of 2 per level, so `interpolate` makes level 2 a guess of 4,
and `extrapolate` continues past both ends: level 4 is 16 and level 0 is 1.
The upward factor comes from the two highest levels you gave and the downward
factor from the two lowest, so you never need to list every level. Turning
both settings off uses only the levels you list and leaves every other level
costing nothing. Either setting needs two levels of at least 0.05 story
points, because a factor is worked out from two of them.

The guess is used only where nothing better is known:

* an item with its own story points is worked with those, whether or not it
  has children (its own points are the work on the item itself, beside the
  work in its children);
* an item without story points that **has children** is a container for them
  and costs nothing of its own;
* an item without story points and without children is a bigger item nobody
  has broken down yet, and is worked with the guess for its level;
* a done or rejected item is no work left, whatever it carries.

A level may be given zero story points, which says an unestimated item of
that level costs nothing. Such a zero — and anything under 0.05 — counts as
what it says where you give it, but takes no part in the growth used to fill
in the other levels: dividing by nearly nothing would make every level above
it absurdly large.

### Remaining time estimates

We recommend estimating in story points. Estimating in remaining time has a
number of shortcomings:

- A relative estimate is easier to get right than an absolute one. Teams
  estimating in time usually spend too long estimating, and still often
  forget parts of the work to be done.
- People confuse effective hours and calendar hours. Hearing that 48 hours
  of work are left, many think of 2 days rather than one week and one day
  (in a work week of 5 days of 8 hours).
- Time goes to meetings, company e-mail and so on, which has to be
  accounted for with a **focus factor**.
- The focus factor also makes up for optimism in the estimates, so a focus
  factor of 0.3 is common. People tend to read that as the team working on
  something else 70% of the time, which leads to stressful arguments.

Some development efforts are still required to estimate in remaining time,
and `remaining_time` is for them. Enabling it does not disable story points:
a development effort most likely uses one of the two, but it may use both,
which can be useful while it moves from remaining time estimates to story
points.

```json
"remaining_time": {
    "enable_remaining_time": true,
    "levels": [{"level": 1, "remaining_time": "2:00:00"},
               {"level": 3, "remaining_time": "24:00:00"}],
    "interpolate": true,
    "extrapolate": true,
    "default_focus_factor": 0.3
}
```

* `enable_remaining_time` switches remaining time estimates on, beside the
  story points that are used either way. It is `false` by default, and then
  the rest of the section is not used (it is still checked when the file is
  read).
* A remaining time is **ideal focused work time of one person**: `0:30:00`
  means one person working focused on only that item for 30 minutes. It is
  always written as hours, minutes and seconds, such as `02:30:00` or
  `194:30:00`, as showing only hours keeps a remaining time from being
  mistaken for calendar time. What is accepted when it is read depends on
  where it comes from:
  * **In the configuration file**, whole weeks and days may come before
    the hours, minutes and seconds, such as `1w 1d 2:30:00`, where `1d` is
    24 hours and `1w` is 7 days. The hours, minutes and seconds are always
    given (`1d` alone is refused, `1d 0:00:00` is fine).
  * **In the configuration wizard**, a remaining time is typed either as
    hours, minutes and seconds, such as `26:30:00`, or as hours with `h`,
    such as `2.5 h`. Days and weeks are refused, as they are easily
    mistaken for calendar time. In the GUI and the full-screen Textual
    interface, what you typed is rewritten as hours, minutes and seconds
    when you leave the cell, so `2.5 h` becomes `02:30:00`.

  In both places a bare number such as `90` is refused, as it does not say
  whether it means seconds, hours or days, and so is a negative time.
* `levels`, `interpolate` and `extrapolate` are the guess for an item nobody
  has estimated, and work just as for the [default story
  points](#default-story-points). A level given less than 10 minutes (about
  the time it takes to open an item and find out what to do) counts as what
  it says, but takes no part in the growth used to fill in the other levels.
* `default_focus_factor` is the fraction of the working time of a team that
  counts as focused work on the backlog items, for a team without a
  `focus_factor` of its own. Common values are from 0.1 to 0.5. It must be
  from 0.005 to 3.0 (0.5% to 300%): zero would mean no progress ever, and a
  value above 1 makes up for estimates that are too pessimistic.

A backlog item keeps its remaining time in the `remaining_time` column
([chapter 2](02_backlog_basics.md#a-backlog-item)), which is read from and
written to files and shown in the GUI. While `enable_remaining_time` is
`false` that column is written and shown only when some item has a
remaining time, so a backlog estimated in story points gets no empty
column. A remaining time is also read from and written to Jira (see
[column maps](#column-maps-how-a-field-reaches-a-jira-value)), but only
while `enable_remaining_time` is `true`. Ready dates can then also be
estimated from remaining time, see [estimate ready dates from remaining
time](05_estimating.md#estimate-ready-dates-from-remaining-time).

### Status mapping

Internally there are four statuses: `TODO`, `IN_PROGRESS`, `DONE`,
`REJECTED`. Your files and Jira use many more words. `status_input_map` maps
each incoming word to one of the four. A sensible default map is created for
you (`Backlog`, `To Do` → `TODO`; `In Progress`, `In Review`, `Testing`,
`Blocked`, `On Hold`, `Implementing` → `IN_PROGRESS`; `Closed` → `DONE`;
`Rejected` → `REJECTED`), and you extend it with whatever words your
workflow uses.

### Input and output presets

A **preset** is a named bundle of "how to read this kind of file" or "how to
write this kind of file". It records the file format and the **column-name
map**. Column maps follow one simple rule in every direction:

- a column **not** in the map is read/written/shown **unchanged**;
- a column mapped to another name is **renamed**;
- a column mapped to `null` is **dropped** (an input drops the file column;
  an output does not write it).

An **input** preset maps external file column names to internal field names;
an **output** preset maps internal field names to the external column names
to write.

```json
"input_configs": {
    "fromExcel": {
        "tableio": {"format_name": "Excel"},
        "backlog_to_internal": {"Issue key": "key", "Summary": "title",
                                "Points": "story_points"},
        "release_to_internal": {"Version": "name"},
        "status_input_map": {}
    }
},
"output_configs": {
    "customerReport": {
        "tableio": {"format_name": "Excel"},
        "level_display": "BOTH",
        "omit_none_column": false,
        "backlog_to_external": {"key": "Issue key", "title": "Summary",
                                "estimated_ready_date": "Forecast"},
        "release_to_external": {"name": "Release",
                                "planned_date": "Committed date"}
    }
}
```

`level_display` controls how the level is written: `NUMERIC` (number only),
`NAME` (name only), or `BOTH` (number and name in separate columns). You use
these preset names on the command line, for example
`-I fromExcel` when reading or `-O customerReport` when writing. A preset
name may hold only letters and digits; any other `-I` or `-O` value is taken
as the path of a stand-alone preset file.

`omit_none_column` says whether a column that has no value on any row is
left out. It is `false` by default for an output preset, so that a
spreadsheet gets every column, ready for you to fill in and read back in
under the right column name. The `gui_display` section has the same
setting, which is `true` by default there, so that no screen width is spent
on an empty column (such as the story points of a backlog estimated in
remaining time). An empty string counts as no value, so an empty dependency
column is left out too. It applies to both the backlog and the releases
table. One exception: a written releases table that would be left with only
its `name` column and a single release keeps all its columns, because such
a one-cell table cannot be written.

## Jira configuration

The `jira` section is the largest, because talking to Jira needs four
things kept separately so they can be mixed and matched:

- **connections** — one per Jira server, with its URL, your login e-mail and
  how the API token is stored;
- **column maps** — `backlog_column_maps` and `release_column_maps`, each
  mapping an internal field to the path(s) that reach its value on a Jira
  issue or version. Backlog maps and release maps are kept apart so they can
  never be confused;
- **issue-type maps** — `issue_type_maps`, each mapping a level number to
  the Jira issue type to create for it when writing (such as
  `{"0": "Deluppgift"}`); a level without an entry is written as its level
  name. Reading always resolves an issue type through the level names and
  aliases;
- **presets** — a named tie-together of one connection, one backlog map and
  one release map, plus a default project and a default filter. **One preset
  drives both reading and writing**, so you use the same preset name in both
  directions. A preset may also name a separate backlog column map for
  writing (`backlog_write_map_name`; empty means the reading map is used)
  and an issue-type map (`issue_type_map_name`; empty means level names).

```json
"jira": {
    "connections": {
        "cloud": {
            "jira_type": "CLOUD",
            "base_url": "https://your-org.atlassian.net",
            "login_email": "you@example.com",
            "token_storage": "ENCRYPTED_FILE",
            "token_file_path": ".backlogops_jira_token"
        }
    },
    "backlog_column_maps": {"defaultBacklog": { "...": "see below" }},
    "release_column_maps": {"defaultRelease": {
        "name": ["ATTRIBUTE", "name"],
        "planned_date": ["ATTRIBUTE", "releaseDate"]}},
    "presets": {
        "scrum": {
            "connection_name": "cloud",
            "backlog_column_map_name": "defaultBacklog",
            "release_column_map_name": "defaultRelease",
            "backlog_write_map_name": "",
            "issue_type_map_name": "",
            "def_project": "SCRUM",
            "def_filter": "project = SCRUM ORDER BY rank"}
    }
}
```

### Connection type and token storage

A **cloud** connection authenticates with your login e-mail plus an API
token; a **server** connection uses the token as a personal access token.
The token is never written to the file in clear text unless you explicitly
choose a clear mode. The `token_storage` modes are:

| Mode | Meaning |
| --- | --- |
| `ENCRYPTED_FILE` | Token encrypted with a pass phrase, in a separate file. Recommended. |
| `ENCRYPTED_INTERNAL` | Token encrypted with a pass phrase, inside the config file. |
| `CLEAR_FILE` | Token in clear text in a separate file. Demo use only. |
| `CLEAR_INTERNAL` | Token in clear text inside the config file. Demo use only. |

The configuration wizard asks for a whole connection on one screen: its
name, deployment type, URL, login e-mail, token storage and the token
details. The screen only shows the token fields that the chosen storage
mode needs — the token file path for a file mode, the API token for an
internal mode. For `ENCRYPTED_INTERNAL` it also asks for the pass phrase
that encrypts the token, entered **twice and hidden while you type** so the
two entries can be confirmed to match before the token is stored. The API
token itself is only captured by the wizard for an internal mode; for a
file mode you place the token file yourself.

With an encrypted mode you are asked for the pass phrase again on the
terminal (CLI) or in a dialog (GUI) only when a command actually needs to
reach Jira. The clear modes print a warning, because anyone who reads the
file reads your token.

### Creating the encrypted token file

The recommended `ENCRYPTED_FILE` mode keeps the token in a separate file,
encrypted with a pass phrase. The wizard records *where* that file lives
(`token_file_path`) and that the mode is `ENCRYPTED_FILE`, but it does not
create the file for you — you make it once, yourself, from your Jira API
token and a pass phrase of your choosing. (The internal modes are
different: there the wizard captures the token and stores it inside the
configuration file, so nothing extra is needed. The clear-file mode simply
needs a plain-text file holding the token.)

Encrypting is a one-off setup step, done with a dedicated command:

- **CLI:** `python3 -m backlogops_cli.encrypt_token_file -o TOKEN_FILE`.
  It asks for the pass phrase twice (hidden, and confirmed to match) and
  then for the clear-text token on one line. Add `-i CLEAR_FILE` to read
  the token from a clear-text file instead of typing it. Point `-o` at the
  same path you gave as `token_file_path`.

  ```sh
  # Type the token in, encrypt it to the configured file:
  python3 -m backlogops_cli.encrypt_token_file -o .backlogops_jira_token

  # Encrypt a token you already have in a clear-text file:
  python3 -m backlogops_cli.encrypt_token_file -i clear_token.txt \
      -o .backlogops_jira_token
  ```

- **GUI:** *Configuration → Encrypt Jira API token file…* opens a dialog
  that takes the token (paste it in, or point at a clear-text token file),
  the encrypted file to write, and the pass phrase entered twice. When both
  a typed token and a file are given, the typed token wins.

- **Library:**
  [`encrypt_token_to_file`](../backlogops_api.md#backlogops.jira_token.encrypt_token_to_file)
  for a token you hold in memory, and
  [`encrypt_token_file`](../backlogops_api.md#backlogops.jira_token.encrypt_token_file)
  for one already in a clear-text file.

Whichever front end you use, the encrypted file is written **crash-safely**
(through a `.in_progress` sibling and an atomic move) and with owner-only
permissions, and overwriting an existing file is confirmed first. Use the
**same pass phrase** you will later type when a command reaches Jira — there
is no key stored anywhere, so a forgotten pass phrase means re-creating the
file from the token again. If your token currently sits in a clear-text
file, you can encrypt it in place by naming that same file as both input and
output, which replaces the clear text with the encrypted token.

### Column maps: how a field reaches a Jira value

Each internal field maps to one or more **attribute paths**. A path starts
with a *kind* and then the steps to follow. The kinds are:

| Kind | Where it looks |
| --- | --- |
| `ATTRIBUTE` | A plain attribute of the issue/version object (e.g. `key`, `name`). |
| `FIELD` | A field inside the issue's `fields` (e.g. `summary`, `status.name`). |
| `CUSTOM_FIELD` | A custom field, by display name (e.g. `Story point estimate`) or by id (e.g. `customfield_10016`). |
| `FILTERED_FIELD` | A list field filtered by a sub-value (e.g. issue links of type `Blocks`). |

When more than one path is listed for a field, every path is read. A path
that yields no value is skipped, so the later paths are fallbacks, and paths
that agree give that one value. If they yield *different* values a warning
is shown and the first one wins — except for an extra field such as the
description, where the values are joined. Writing uses only the first path.
This is why the default `parent_key` maps to both the modern `parent` object
**and** the old `Epic Link` custom field. The usable default backlog map
looks like this:

```json
"defaultBacklog": {
    "key":            ["ATTRIBUTE", "key"],
    "level":          ["FIELD", "issuetype", "name"],
    "title":          ["FIELD", "summary"],
    "status":         ["FIELD", "status", "name"],
    "parent_key":     [["FIELD", "parent", "key"],
                       ["CUSTOM_FIELD", "Epic Link"]],
    "release":        ["FIELD", "fixVersions"],
    "team":           ["CUSTOM_FIELD", "Team"],
    "story_points":   ["CUSTOM_FIELD", "Story point estimate"],
    "remaining_time": [["FIELD", "timetracking",
                        "remainingEstimateSeconds"],
                       ["FIELD", "timeestimate"]],
    "depends_on_f2s": ["FILTERED_FIELD", "issuelinks", "type.name",
                       "Blocks", "inwardIssue.key"],
    "description":    ["FIELD", "description"]
}
```

Note that `level` maps to the Jira **issue type name** (`Story`, `Epic`, …),
which is resolved to a level number through your `levels`. So your level
names/aliases should match your Jira issue type names. When writing, an
issue-type map can name a different Jira issue type for a level.

The `remaining_time` field maps to the Jira *Remaining Estimate*, in the raw
seconds Jira stores. The default offers two paths to the same value, through
the time tracking object and through the plain `timeestimate` field; they
agree whenever both are there, so keep both or delete the one that does not
suit your Jira. Both hold the issue's own estimate without its sub-tasks, so
an item and its sub-tasks are not counted twice. An issue with no remaining
estimate reads as an item with no remaining time, while an estimate of zero
reads as no work left. The remaining time is read and written only while
[remaining time estimates](#remaining-time-estimates) are enabled. A column
map from an older configuration has no `remaining_time`; add it with the
wizard or the editor.

Writing the remaining time works differently from reading it, because Jira
treats both raw-seconds paths as read-only: a write of them is accepted and
silently ignored. When the first `remaining_time` path is one of these time
tracking paths, the estimate is instead written as Jira's *Remaining
Estimate* text in whole minutes, such as `62m`:

* A remaining time that is not a whole number of minutes is **rounded up**,
  so writing never lowers an estimate: `1:01:01` is written as `62m`. Zero is
  written as `0m`, meaning no work left.
* The estimate is written as an *edit* of the time tracking, which leaves
  the issue's original estimate as it is. Jira itself sets the original
  estimate from the first remaining estimate of an issue that has none.
* After writing, the remaining estimate is read back from Jira. An estimate
  Jira did not store is reported under *Fields not set* as `timetracking`,
  instead of passing as written.
* The issue's edit screen must offer *Time tracking* (it does when time
  tracking is enabled in Jira); otherwise the estimate is skipped with a
  warning, like any field the edit screen does not offer.

A `remaining_time` mapped to any other path, such as a numeric custom field,
is written there as the whole number of seconds, rounded up.

### Finding the correct field mapping in your Jira

The custom-field names above (`Story point estimate`, `Team`, `Epic Link`)
are Jira defaults, but **every Jira instance is different** — story points in
particular hide behind different custom fields in different sites. The
`jira_fields` command exists precisely to remove the guesswork. It prints the
custom fields your reader can see, and — with `--issue` — the fields an
individual issue's edit screen will actually accept. With `--issue`, each
`--field NAME` (repeatable) also prints the raw JSON Jira holds for that
issue at a field or a dotted path, and the field's edit screen entry with the
operations Jira allows (such as `set` and `edit`). The name is a field id, a
custom field display name, or a dotted path into the field's JSON; a step
into a list is its index, as in `fixVersions.0.name`.

```sh
# List the custom-field ids and their display names for a preset.
python3 -m backlogops_cli.jira_fields -c my.cfg -p scrum

# Also show which fields SCRUM-15's edit screen allows to be set.
python3 -m backlogops_cli.jira_fields -c my.cfg -p scrum --issue SCRUM-15

# Also show the JSON of SCRUM-15's time tracking, and one path within it.
python3 -m backlogops_cli.jira_fields -c my.cfg -p scrum --issue SCRUM-15 \
    --field timetracking --field timetracking.remainingEstimateSeconds
```

Use it three ways:

- **To pick the right name.** Find the row whose display name is the field
  you want (say `Story point estimate` → `customfield_10016`) and use that
  display name, or the id itself, in a `CUSTOM_FIELD` path. A display name
  reads better; an id still works if the field is renamed in Jira.
- **To explain why a write is refused.** If updating a field silently does
  nothing, run with `--issue`: a field that is missing from that issue type's
  edit screen simply cannot be set through the Jira edit endpoint, no matter
  how it is mapped. The output tells you which is which.
- **To check a path.** Run with `--field` and the path a column map reads
  from, such as `timetracking.remainingEstimateSeconds`: the output shows
  whether the issue holds a value there and what it looks like, and whether
  the edit screen offers the field for writing.

Behind these listings are
[`jira_custom_fields`](../backlogops_api.md#backlogops.jira_write.jira_custom_fields),
[`jira_editable_fields`](../backlogops_api.md#backlogops.jira_write.jira_editable_fields)
and, for `--field`,
[`jira_field_json`](../backlogops_api.md#backlogops.jira_field_json.jira_field_json).

## Creating and maintaining configuration

You rarely write these files by hand. Four tools build and maintain them: two
wizards that walk you through the questions in order, an editor that shows
the whole configuration at once, and a migration for an older file.

### The configuration wizard

Builds a complete backlog-ops file interactively: whether remaining time
estimates are also used, the workforce, the company calendar, named presets, levels,
the guess for unestimated items, the status map, how the GUI shows the data,
and the Jira connections, column maps, issue-type maps and presets.
Related questions are
grouped onto single forms — the company's weekly work hours, and each Jira
connection and preset — so in the GUI or textual interface you see them
together and can fill them in any order before moving on. Dates are entered through a calendar
picker in the GUI. When you enter the start date of a period whose end date
is required and still empty, the end date is filled in with the following
day, so its calendar opens near the start date; a membership's end date is
left empty, since empty means the membership has no end. On the Jira preset
form, once you set the project key the
default filter (the whole project in rank order) is offered in the filter
field, so you can accept it or type your own; once you type your own it is
left untouched.

Each list of similar items is asked as one matrix, a row per item, where you
see every item at once and add or delete rows instead of first saying how
many there are:

- the company's holiday, closure and special-work periods;
- the persons, each with a box to tick when the person has vacations or other
  work-hour exceptions — the exceptions of each ticked person then follow in
  a matrix of their own;
- the teams, a row per team name followed by its aliases, so you see every
  team before entering the details of any of them;
- a team's members, with the full-time equivalent each works in the team and,
  if limited, the membership dates — at most one row per person;
- the periods when a team's members work another full-time equivalent, all
  members of the team in one matrix with a column naming the member;
- the backlog item levels, the guesses by level for unestimated items and the
  status maps (where a choice offers the internal statuses).

The named input and output presets, and the Jira connections, column maps,
issue-type maps and presets, are still asked one item at a time, after a
question asking how many there are.

Rows are only added or deleted at the end of a matrix. To remove an item in
the middle, type the items after it over it and delete the last row; in a
status map you can instead blank out the file status name, since a row
without one is ignored. On a plain console, where the input may be
redirected, a matrix is asked one cell at a time, row by row, followed by a
menu to append a row, delete the last row or finish. The teams matrix may
also grow in width (see below), so its menu also offers to append or delete
the last alias column, and when it starts with more than one row a menu
after the first row lets you set the number of alias columns before the
other rows are asked.

The teams are asked in three steps. First the teams matrix gives every team
name and its **aliases**, the other names a backlog may use for the team.
Most teams have no alias, so the matrix starts with a single *Alias 1*
column that you may leave blank; when a team needs more aliases, append
another alias column (*Alias 2*, *Alias 3*, … up to ten, or more when the
configuration already holds more). An appended column is added for every
team, and a blank alias cell is simply left out, so one team can have two
aliases while the others have none. A team name or alias may not be used
twice, ignoring case — neither within a team nor across teams. Then each
team is asked in turn, in the order of the rows: its members and its
members' full-time-equivalent periods, each question naming the team. Last
comes one matrix with a fixed row per team, the team name shown read-only in
the first column, where you give each team's **velocity**, **sprint length**
in working days and **sum of full-time equivalents** at that velocity —
together they read as *Phoenix delivers 30 story points per 10-day sprint
with 4.5 full-time equivalents*. The velocity of a new team starts at 4.2, a
small positive placeholder (most teams have a velocity from 3 to 30,
depending on how they estimate) that you replace with the team's measured
velocity. The sum of a new team starts as the sum of its members' full-time
equivalents. Both the velocity and the sum must be positive, since a team
with a zero velocity would never finish a backlog item. A matrix with a
fixed row per team has no menu on a plain console; each cell is asked
named by its team, such as *Phoenix, Velocity*.

The default story points are asked as one form — whether to guess at all, and
whether to fill in the levels between and beyond the ones you give — followed
by a matrix of a level and its story points per row, which is skipped when
you guess nothing.

The first form asks whether to also estimate in remaining time; story
points stay in use either way. When you say no, nothing more is asked about
remaining time. When you say yes, the same form asks the default focus
factor and whether and how to guess, followed by a matrix of a level and its
remaining time per row; the teams matrix then also asks, in two columns,
whether each team has a focus factor of its own and which. The focus factor
cell starts on the default focus factor and is greyed out (and not asked on a
plain console) while the team has none of its own. How levels are shown and whether an empty column
is left out are asked together on one form, both for an output preset and
for the GUI display. Each column renaming or reading table, and each Jira
column map, starts its instruction by naming its table — backlog or
releases — since the two are otherwise alike; of the renaming and reading
tables, only the backlog ones take added rows for extra fields.

- **CLI:** `python3 -m backlogops_cli.config_wizard -o my.cfg` — `-o`, the
  file to write, is required; add `-i old.cfg` to start from an existing
  file (see [Starting from an existing
  file](#starting-from-an-existing-file)), and `--no-textual` to use the
  plain console questions instead of the full-screen Textual interface.
- **GUI:** *Configuration → Run configuration wizard…* The GUI first asks
  whether to start the wizard empty or base it on an existing configuration
  file you pick (see [Starting from an existing
  file](#starting-from-an-existing-file)); its result becomes the active
  configuration. On the very first start-up, when no configuration file
  exists yet, the GUI shows a *No configuration* dialog offering to run the
  configuration wizard, load an existing configuration file, or exit.
- **Library:**
  [`backlog_ops_wizard`](../backlogops_api.md#backlogops.backlog_ops_wizard.backlog_ops_wizard).

To save the configuration you have loaded in the GUI, use *Configuration →
Write configuration…*
([`write_backlog_ops_config`](../backlogops_api.md#backlogops.backlog_ops_config.write_backlog_ops_config)).
Writing a file that already exists asks you to confirm the overwrite first,
and the file is written crash-safely (see [Starting from an existing
file](#starting-from-an-existing-file)).

### The preset wizard

Builds one stand-alone input or output preset file (format plus column maps,
and level display and whether to leave out an empty column for an output
preset). Use its file name wherever an input
(`-I`) or output (`-O`) format is expected.

- **CLI:** `python3 -m backlogops_cli.preset_wizard -o my_preset.cfg` —
  `-o` is required; add `-i old.cfg` to start from an existing preset; the
  wizard detects on its own whether that file is an input or an output
  preset (see [Starting from an existing
  file](#starting-from-an-existing-file)).
- **GUI:** *Configuration → Create IO preset file…* The GUI first asks
  whether to start the wizard empty or base it on an existing preset file
  you pick (see [Starting from an existing
  file](#starting-from-an-existing-file)); the direction (input or output)
  is detected from that file. You are then asked where to write the result.
- **Library:**
  [`preset_wizard`](../backlogops_api.md#backlogops.io_preset_wizard.preset_wizard).

### Starting from an existing file

Both wizards can start from a file you already have, so you edit its values
instead of answering every question from an empty start. (For a small change
to a configuration you already have, [the configuration
editor](#the-configuration-editor) is usually the quicker way.) Pass the
existing file with `-i`:

- `python3 -m backlogops_cli.config_wizard -i current.cfg -o current.cfg`
- `python3 -m backlogops_cli.preset_wizard -i in.cfg -o in.cfg`

The file's contents become the starting answers for every question, so
stepping through the wizard and accepting each answer keeps them unchanged,
and you stop only to edit what actually changed. This is exactly what you
want for the common small edits: a team that has learned to estimate better
and now has a higher velocity, a new team member, or next year's company
holidays. For a preset file the wizard even detects on its own whether the
file is an input or an output preset (the column maps and the level display
give it away), and still lets you switch direction if you meant the other.

Point `-i` and `-o` at the **same file** to edit it in place. Because that
replaces the file, you are asked to confirm first (add `-f` to skip the
question). The new configuration is then written safely: it goes first to a
sibling file with an extra `.in_progress` extension and is only then moved
onto the output file in a single, atomic step. So even if the program is
killed or the machine crashes at the worst possible moment, the complete
configuration is always available — in either the original file or the
`.in_progress` file — and is never lost half-written. A leftover
`.in_progress` file, should you ever find one, holds a complete
configuration from an interrupted run that you can rename by hand.

The `-o` file gets the `.cfg` extension added when you leave it off; the
`-i` file is taken as named, with `.cfg` assumed only when the name as
given is not found.

In the **GUI** the same idea is offered up front. *Run configuration
wizard…* and *Create IO preset file…* each begin with a small dialog asking
whether to *start from scratch*, *base it on an existing file…*, or
*cancel*. Choosing to base it on a file opens a file picker, and that
file's contents become the starting answers — so, as with `-i`, you step
through and change only what actually differs. The configuration wizard
then makes its result the active configuration (save it with *Write
configuration…*), while the preset wizard asks where to write the preset.
Whenever the GUI writes over a file that already exists — a preset, or the
configuration through *Write configuration…* — it first asks you to confirm
the overwrite, and then writes crash-safely through the same
`.in_progress` sibling and atomic move, so an interrupted write never loses
either the old file or the new one.

### The configuration editor

A wizard walks you through the questions in order, which is what building a
configuration from nothing wants. Changing one value in a configuration you
already have wants the other shape, and that is the editor: the whole
configuration on one screen, folded where it is deep, with each member's own
line saying what it is for. You change the one value and save.

- **CLI:** `python3 -m backlogops_cli.config_edit -i current.cfg` — add
  `-o other.cfg` to write somewhere else and leave the edited file alone, and
  `-k input` or `-k output` for a stand-alone preset file (`-k config` is the
  default). This is the full-screen terminal editor, so it needs a terminal;
  use the wizard where the input is redirected.
- **GUI:** *Configuration → Edit configuration…* asks whether to edit the
  configuration the application is using or one in a file you pick, and
  *Configuration → Edit IO preset file…* opens a stand-alone preset file,
  whose direction is detected from the file itself. What the editor saves
  becomes the configuration in use.
- **Library:** open the editor of your own user interface with
  [`descriptions_for`](../backlogops_api.md#backlogops.config_editing.descriptions_for)
  and
  [`EDIT_SETTINGS`](../backlogops_api.md#backlogops.config_editing.EDIT_SETTINGS),
  which are the two things `edit-cfg-json` asks the application for.
- **Script or build job:** `python3 -m edit_cfg_json.dump --module backlogops
  --class BacklogOpsConfig --descriptions CONFIG_DESCRIPTIONS --policy strict
  -i current.cfg` prints what backlog-ops makes of a configuration file, with
  no editor and with neither a display nor a terminal, and exits non-zero for
  a file backlog-ops would refuse. Without `--policy strict` it reads a file
  that lacks values the way the editor does, below. Name `InputFormatConfig`
  with `INPUT_DESCRIPTIONS`, or `OutputFormatConfig` with
  `OUTPUT_DESCRIPTIONS`, for a stand-alone preset file.

The editor validates before it writes, exactly as the wizard does, and
refuses to write values the library would not read back: what is wrong is
then shown below the member it is about, and the file on disk is untouched.
Saving writes the file that was read, unless you asked for another one. That
overwrites a configuration somebody wrote, so the editor asks you to confirm
it and then keeps what was there beside it, under the same name plus `.bak`.
Both happen once per destination per session: from the second save onwards it
is your own first save that is being overwritten, and asking about that, or
keeping it, would only push your original configuration further away.

How many of something the configuration holds is editable too. A named input,
output or Jira preset, a Jira connection, a person, a team, a membership, a
work-hour exception, a level, and an entry of any of the maps — the status
map, the column maps of a preset and of the GUI display, the Jira column maps
and the issue-type maps — can each be added beside the ones that are there,
taken out again, and, in a list, moved up or down. A new one is never
invented: it is a new one of the kind that belongs there, a copy of one
the container already holds, or, failing both, an empty one of the kind the
container takes — so a new status name starts out reading as a status this
library knows, and you edit it from there. Adding an entry to a map asks you
what to call it first.

A member that is allowed to hold nothing — a Jira token file path, a stored
token, a team's focus factor, the levels — is not a field you empty by
typing. `None` is one of the types in the pull-down of its type: choose it
to take the value away, and choose the other type to give a member that
holds nothing a value again. Holding nothing and holding empty text are
different things, and the editor keeps them apart because the file does.

Finding one member in a long configuration is `Ctrl+F`, then `F3` for the
next match: the search looks in the member paths and in the values, and opens
whatever was folded to show you what it found. `F2` folds everything away and
opens it again, and `F1` shows or hides the line under each member saying
what it is for. Folding an object also asks that object whether it is valid
on its own, which is the quick local check; **Validate** (`Ctrl+R`) checks
the whole configuration.

Under the name of the configuration the editor sometimes says what reading
the file did. For a backlog-ops file that means one of two things:

- The file was written by an earlier version, so what you see is the
  migrated configuration, and each member the load moved or supplied is
  marked.
- The file lacks values, for example because it was written or trimmed by
  hand. Each value it leaves out, however deep in the configuration, is
  filled in from its default and marked. A default is only a starting
  point, so look at each marked value before you save.

Read it, because what is on the screen is what a save writes — saving such a
file writes it complete and in the current format. A file that is wrong in
any other way — a key this configuration does not have, a value of the wrong
shape, a value the library refuses — is not opened at all: the command or the
GUI says why the file could not be opened, and you correct it in a text
editor first. That includes a default the library refuses where it is filled
in, such as the default name of a person whose `name` is missing, which does
not match the key the person is stored under.

Only the editor fills in what a file lacks. Every other command, and the GUI
when it loads a configuration to work with, refuses a file that lacks a
value, so open such a file in the editor and save it once first.

Editing is not a complete replacement for the wizard, and four things are
worth knowing before you reach for it:

- **The first field of a Jira column map comes from the wizard.** A new
  backlog or release column map can be added here, even where the
  configuration holds none, but it starts out empty, and one field of it is a
  list of Jira attribute paths that the editor cannot make on its own. An
  empty column map therefore offers no **Add** and says why below itself
  (`F1` shows it). Write its first field with the wizard; once the map holds
  one, the editor adds more by copying it. Every other container, the
  issue-type maps, the status map and the other column maps included, can be
  given its first entry here.
- **The levels want their first level from the wizard.** A configuration that
  leaves `levels` out uses the built-in ones, and that member still has a
  line, with `None` as its type. Choosing `list[Level]` there gives an empty
  list, which offers no **Add**, because a level is not something the editor
  can make on its own, and which is refused when you validate, because no
  levels at all is not the same as leaving the levels out. Choose `None`
  again to go back to the built-in levels, and write the levels the first
  time with the wizard; the editor changes them freely afterwards.
- **Renaming a person takes two steps.** A person is stored under their own
  name in lower case, and that key is not editable. Changing only the name
  leaves a configuration the library refuses, and it says so. Add the person
  under the new name and remove the old entry.
- **A few changes the editor offers are refused when you validate.** The
  editor reads what the configuration classes declare and not what is inside
  their validators, so it lets you take a week day out of the company work
  hours, or the name off a level. Validate then says what is wrong and where,
  and nothing invalid is ever written.

**The editor has an end user's guide of its own.** It is `edit-cfg-json`, and
that guide describes every control and every message in detail:
[end_users_guide.md](https://github.com/tom-bjorkholm/edit-cfg-json/blob/master/doc/end_users_guide.md).
Read the part that matches the way you opened it:

| Part of that guide | What it is for you |
| --- | --- |
| Part 1 — the editor in a window | The GUI: *Edit configuration…* and *Edit IO preset file…* |
| Part 2 — the editor in the terminal | `python3 -m backlogops_cli.config_edit` |
| Part 3 — the settings of the editor itself | Nothing. Skip it. |

Part 1 and Part 2 each tell the whole story for one of the two editors, so
read the one you have and skip the other. Part 3 is about an application that
lets you decide how the editor behaves; backlog-ops decides all of that
itself and hands none of it on, so no settings file of the editor is read and
nothing that part describes can be changed here.

That guide asks you to check two things with the application that opened the
editor, and here they are:

- **The key combinations are the editor's own defaults.** backlog-ops takes
  none of them for itself, so every key table in that guide is right as
  printed.
- **The file it speaks of in general terms** is a backlog-ops configuration
  file, `.cfg`. A save that writes over a file keeps what was there as that
  name plus `.bak`, one such file at a time, and asks you first.

### Migrating an older file

When the file format evolves, older files still load, and this rewrites one
in the current format to a new file (it refuses to overwrite an existing
one). `--kind` selects what the input is: `config` (the backlog-ops file),
`input` or `output` (a stand-alone preset).

- **CLI:** `python3 -m backlogops_cli.migrate_cfg -i old.cfg -o new.cfg -k config`
- **GUI:** *Configuration → Migrate IO preset file…* (for preset files)

When the GUI has read an old configuration file format, its internal
representation of the configuration has already been migrated to the new
format. Thus, when you save it using *Configuration → Write configuration…*
it will be saved as migrated.

[The editor](#the-configuration-editor) migrates as well, and says so: an old
file opened there is shown in the current format, with a line under the name
of the configuration saying that reading it changed it, and a save writes what
is shown. This command is what you use when you want the migration and nothing
else, and when you want the old file left where it is.

---

[Contents](README.md) | Next: [The backlog and a demo](02_backlog_basics.md) →
