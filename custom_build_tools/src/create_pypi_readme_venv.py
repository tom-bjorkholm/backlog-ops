#! /usr/bin/env python3
"""Create package README_pypi.md files using mformat from the venv."""

# Copyright (c) 2025 - 2026 Tom Björkholm
# MIT License
#

from enum import IntEnum, auto
from pathlib import Path
import sys
from typing import NamedTuple, TypedDict

from mformat.factory import OptArgsDict, create_mf
from mformat.mformat import MultiFormat
from backlogops_cli import list as cli_list


class ReadmeType(IntEnum):
    """Type of README file."""

    BACKLOGOPS_API = auto()
    BACKLOGOPS_CLI = auto()
    BACKLOGOPS_GUI = auto()


class Paths(NamedTuple):
    """Paths to the destination README_pypi.md file and version files."""

    readme: Path
    setup: Path
    pyproject: Path


class PathsForPackages(TypedDict):
    """Paths for all packages."""

    backlogops_api: Paths
    backlogops_cli: Paths
    backlogops_gui: Paths


TITLES: dict[ReadmeType, str] = {
    ReadmeType.BACKLOGOPS_API: 'backlogops',
    ReadmeType.BACKLOGOPS_CLI: 'backlogops-cli',
    ReadmeType.BACKLOGOPS_GUI: 'backlogops-gui'
}

P1 = 'There are 3 related packages for backlog operations:'
B1 = [
    ('backlogops', 'https://pypi.org/project/backlogops/',
     'a collection of library functions to manipulate backlogs'),
    ('backlogops-cli', 'https://pypi.org/project/backlogops-cli/',
     'command line interface to use the functions in the '
     'library. This is just a thin wrapper around the library functions. '
     'It serves a dual purpose as both an example of how to use the '
     'library and as a tool for the user to use the library.'),
    ('backlogops-gui', 'https://pypi.org/project/backlogops-gui/',
     'graphical user interface to use the functions in '
     'the library. It is based on TkInter. The ambition is to keep it '
     'as a thin wrapper around the library.')
]
PSTATUS1 = 'The three packages share a version number and are released ' \
    'together.'
PSTATUS2 = 'The library is not meant to ever be "finished": using it for ' \
    'real planning keeps surfacing new ideas. Some of those will be added ' \
    'to backlogops itself, and others will fit better in separate ' \
    'packages built on top of backlogops.'
P2 = 'The following functionality is available in all 3 packages:'
B2 = [
    'Reading backlog and releases from file types that TableIO supports '
    'reading from (Currently CSV, Excel, and ODS).',
    'Writing backlog and releases to file types that TableIO supports '
    'writing to (Currently CSV, Excel, ODS and 9 other file formats).',
    'File format is detected from the file extension, but may be overridden.',
    'Adjust release content to fit the planned release dates.',
    'Create a demonstration backlog and releases '
    '(for exploring the features).',
    'Estimate ready date for the backlog items based on available teams, '
    'team velocity, vacation dates, periods with half time work, etc.',
    'Alternatively, where remaining time estimates are required, estimate '
    'ready dates from the remaining time of the backlog items and the '
    'focus factor of the teams (story points are recommended).',
    'Configure what a backlog item that nobody has estimated counts as, '
    'per backlog item level, so that an unestimated item does not make '
    'the estimated dates too optimistic.',
    'Extract backlog keys at given backlog item levels.',
    'Reorder the backlog so that the dependencies are satisfied.',
    'Reorder the backlog so that items identified by keys in a list '
    'come first. If the key is at a higher level it will bring all '
    'items it is a parent of in front of it (recursively).',
    'Reorder the backlog in release order, optionally taking dependencies '
    'into account.',
    'Set planned release dates from the estimated release dates.',
    'Calculate the release dates from the backlog items estimated '
    'ready dates, with a configurable buffer time.',
    'Validate the backlog and releases for consistency.',
    'Convert a backlog and releases between table file formats.',
    'Order the releases by their planned or estimated date.',
    'Rename columns when reading a file and when writing a file.',
    'Leave out columns that are empty on every row, when writing a file '
    'and when showing the backlog in the GUI.',
    'Map custom status names in input files to backlog item statuses.',
    'Choose how backlog item levels are written: by number, by name, or '
    'both, and configure custom level names.',
    'Create stand-alone input or output preset configuration files.',
    'Migrate an older configuration or preset file to the current file '
    'format.',
    'A wizard to create a backlog-ops configuration file with the '
    'workforce, named input and output presets, level names, status '
    'name mapping, the guess for unestimated items, whether remaining '
    'time estimates are also used, how the graphical user interface shows '
    'the data, and the Jira integration.',
    'An editor showing a whole configuration file or a stand-alone '
    'preset file at once, folded where it is deep, to change a single '
    'value without stepping through the wizard.',
    'Encrypt the Jira API token to a pass-phrase-protected file, so '
    'that no configuration file holds the token in clear text.',
    'Read a backlog and releases from Jira into a backlog and release '
    'table.',
    'Write a backlog to Jira, creating a new Jira issue for each '
    'backlog item.',
    'Update a backlog that is already in Jira, changing only the '
    'chosen columns.',
    'Add the releases to Jira as Jira versions.',
    'Update the releases in Jira, setting their dates to the planned '
    'release dates.',
    'Order the releases in Jira by date, by a name list, or by the '
    'input order.',
    'Rename releases in Jira, changing the Jira version names.',
    'Move backlog items to a chosen anchor in the Jira rank order, '
    'following a key list.',
    'Report what a Jira operation did not do. Every Jira result opens '
    'with what Jira refused or what was skipped, so a value that was '
    'not written is visible without reading the whole listing.',
    "Show the custom fields of Jira, the fields an issue's edit screen "
    'accepts, and the raw JSON Jira holds for a field of an issue, to '
    'find the correct Jira field mapping (library and CLI only).'
]
P3 = 'The operating model that most of the functionality is designed for ' \
     'is that the teams work off a single backlog in the order of the ' \
     'backlog. The backlog items are ordered by priority and dependencies ' \
     'to allow the teams to work in the backlog order. ' \
     'Each backlog item and each release may have a planned ready date, ' \
     'that records what has been communicated to the customer. ' \
     'Each backlog item and each release may have an estimated ready date, ' \
     'that is calculated from the current backlog state, the team velocity ' \
     '(or, for remaining time estimates, the focus factor), ' \
     'and what we know about the availability of the team members.'
P4 = 'Each backlog item has the following fields that are used by the ' \
     'algorithms in the library:'
B4 = {'key': 'The key of the backlog item. Required. Must be unique. '
      'Must not be empty, must not contain whitespace and must '
      'not contain any of the characters , . ; : ( ) [ ] { }.',
      'level': 'The level of the backlog item. Required. Must be an '
      'integer. In an input file it may also be given as a level name.',
      'title': 'The title of the backlog item. Required. Must not be '
      'empty.',
      'story_points': 'The story points of the backlog item. Optional. '
      'An item with no story points is one that nobody has estimated yet, '
      'and what such an item is worked with when a completion date is '
      'estimated is configured. May be a fraction, such as 0.5.',
      'status': 'The status of the backlog item. Required.',
      'parent_key': 'The key of the parent backlog item. Optional. '
      'Must exist as a key in the backlog. '
      'Parent keys are used to build the hierarchy of the backlog. '
      'The parent key must be at a higher level than the current '
      'item. Parent keys introduce implicit dependencies between '
      'items: the current item cannot start before the parent '
      'item starts, and the parent item cannot finish before all '
      'its children have finished.',
      'release': 'The release of the backlog item. Optional. '
      'Must not be empty string, must not start or end with '
      'whitespace, and must not contain tabs, newlines or control '
      'characters.',
      'team': 'The team responsible for the backlog item. Optional. '
      'Must not be empty string. Must be a valid team name. '
      'If None the item can be done by any team. If not None, '
      'the item can only be done by the specified team.',
      'remaining_time': 'The remaining time of the backlog item, as ideal '
      'focused work time of one person. Optional. Only used by the '
      'alternative remaining time estimates; story points are '
      'recommended. Must not be negative.',
      'depends_on_f2s': 'The list of keys of the backlog items that must '
      'have been finished before the current item can start. May be empty.',
      'depends_on_f2f': 'The list of keys of the backlog items that must '
      'have been finished before the current item can finish. May be empty.',
      'depends_on_s2s': 'The list of keys of the backlog items that must '
      'have been started before the current item can start. May be empty.',
      'planned_ready_date': 'The planned ready date of the backlog item. '
      'The date that is communicated to the customer. Optional.',
      'estimated_ready_date': 'The estimated ready date of the backlog item. '
      'Optional.'}
P5 = 'Additionally each backlog item can have any number of other fields.'


def get_paths() -> PathsForPackages:
    """Return the paths for all packages."""
    project_root = Path(__file__).resolve().parents[2]
    backlogops_api_dir = project_root / 'backlogops'
    backlogops_cli_dir = project_root / 'backlogops_cli'
    backlogops_gui_dir = project_root / 'backlogops_gui'
    api_paths = Paths(readme=backlogops_api_dir / 'README_pypi.md',
                      setup=backlogops_api_dir / 'setup.py',
                      pyproject=backlogops_api_dir / 'pyproject.toml')
    cli_paths = Paths(readme=backlogops_cli_dir / 'README_pypi.md',
                      setup=backlogops_cli_dir / 'setup.py',
                      pyproject=backlogops_cli_dir / 'pyproject.toml')
    gui_paths = Paths(readme=backlogops_gui_dir / 'README_pypi.md',
                      setup=backlogops_gui_dir / 'setup.py',
                      pyproject=backlogops_gui_dir / 'pyproject.toml')
    return {
        'backlogops_api': api_paths,
        'backlogops_cli': cli_paths,
        'backlogops_gui': gui_paths
    }


def file_exists_callback(file_name: str) -> None:
    """Allow the file to be overwritten."""
    _ = file_name


def _write_installing(mft: MultiFormat, readme_type: ReadmeType) -> None:
    """Write the installing section."""
    mft.new_heading(level=2, text=f'Installing {TITLES[readme_type]}')
    mft.new_heading(level=3, text='On macOS and Linux')
    mft.new_paragraph(text=f'To install {TITLES[readme_type]}')
    mft.add_text(text='on macOS and Linux, run the following command:')
    mft.write_code_block(text=f'pip3 install --upgrade {TITLES[readme_type]}',
                         programming_language='sh')
    mft.new_heading(level=3, text='On Microsoft Windows')
    mft.new_paragraph(text=f'To install {TITLES[readme_type]}')
    mft.add_text(text='on Microsoft Windows, run the following command:')
    mft.write_code_block(text=f'pip install --upgrade {TITLES[readme_type]}',
                         programming_language='sh')


DOCS_ROOT = 'https://github.com/tom-bjorkholm/backlog-ops/blob/master/doc/'
UL1 = DOCS_ROOT + 'backlogops_api.md'
UL2 = DOCS_ROOT + 'backlogops_protected_api.md'
UC1 = DOCS_ROOT + 'backlogops_cli.md'
UC2 = DOCS_ROOT + 'backlogops_protected_cli.md'
UG1 = DOCS_ROOT + 'backlogops_gui.md'
UG2 = DOCS_ROOT + 'backlogops_protected_gui.md'
UB1 = DOCS_ROOT + 'using_backlogops/README.md'


def _write_api_docs(mft: MultiFormat) -> None:
    """Write the API docs section."""
    mft.new_heading(level=2, text='Using backlogops documentation')
    mft.new_paragraph(text='For a better understanding of how to use the '
                      'library, CLI or GUI, see the user documentation:')
    mft.add_url(url=UB1, text='Using backlogops')
    mft.new_heading(level=2, text='API documentation')
    mft.new_paragraph(text='For more detailed code documentation, '
                      'see the API documentation:')
    mft.new_bullet_item('')
    mft.add_url(url=UL1, text='Library public API')
    mft.new_bullet_item('')
    mft.add_url(url=UL2, text='Library protected API')
    mft.new_bullet_item('')
    mft.add_url(url=UC1, text='Public CLI code documentation')
    mft.new_bullet_item('')
    mft.add_url(url=UC2, text='Protected CLI code documentation')
    mft.new_bullet_item('')
    mft.add_url(url=UG1, text='Public GUI code documentation')
    mft.new_bullet_item('')
    mft.add_url(url=UG2, text='Protected GUI code documentation')


def _read_include(readme_path: Path) -> str:
    """Return include_pypi.md content from the README's folder."""
    include_path = readme_path.parent / 'include_pypi.md'
    return include_path.read_text(encoding='utf-8').strip()


def _list_command_output() -> str:
    """Return the backlogops_cli.list command listing as text."""
    return cli_list.format_listing(cli_list.command_modules())


def _format_code_block(text: str) -> str:
    """Format text as a markdown fenced code block (mformat style)."""
    return f'````text\n{text}\n````\n'


def _append_extra(readme_type: ReadmeType, readme_path: Path) -> None:
    """Append include content, optional list output and Test summary."""
    with open(readme_path, 'a', encoding='utf-8') as file:
        file.write(f'\n{_read_include(readme_path)}\n')
        if readme_type == ReadmeType.BACKLOGOPS_CLI:
            file.write(f'\n{_format_code_block(_list_command_output())}')
        file.write('\n## Test summary\n')


def create_pypi_readme(readme_type: ReadmeType, path: Path) -> None:
    """Create the README_pypi.md file."""
    args: OptArgsDict = {'file_exists_callback': file_exists_callback}
    with create_mf(format_name='md', file_name=str(path), args=args) as mft:
        mft.new_heading(level=1, text=f'{TITLES[readme_type]}')
        mft.new_paragraph(text=P1)
        for b1_item in B1:
            mft.new_bullet_item(text='')
            mft.add_url(url=b1_item[1], text=b1_item[0], bold=True)
            mft.add_text(text=b1_item[2])
        mft.new_heading(level=2, text='Project status')
        mft.new_paragraph(text=PSTATUS1)
        mft.new_paragraph(text=PSTATUS2)
        mft.new_heading(level=2, text='Available functionality')
        mft.new_paragraph(text=P2)
        for b2_item in B2:
            mft.new_bullet_item(text=b2_item)
        mft.new_heading(level=2, text='The operating model')
        mft.new_paragraph(text=P3)
        mft.new_heading(level=2, text='The backlog item fields')
        mft.new_paragraph(text=P4)
        for key, value in B4.items():
            mft.new_bullet_item(text='')
            mft.add_code_in_text(text=key)
            mft.add_text(text=value)
        mft.new_paragraph(text=P5)
        _write_installing(mft, readme_type)
        _write_api_docs(mft)
    _append_extra(readme_type, path)
    print(f'Created {str(path)} file for {readme_type.name}', file=sys.stderr)


def get_version_in_file(path: Path) -> str:
    """Get the version from the pyproject.toml or setup.py file."""
    with open(path, 'r', encoding='utf-8') as file:
        for line in file:
            lline = line.strip()
            if lline.startswith('version =') or lline.startswith('version='):
                word2 = lline.split('=')[1]
                return word2.strip(' \t\n\r"\',')
    return ''


def check_version(paths: PathsForPackages) -> None:
    """Check that the version information is consistent between the files."""
    versions: list[str] = []
    for key, path in paths.items():
        assert key in ['backlogops_api', 'backlogops_cli', 'backlogops_gui']
        assert isinstance(path, Paths)
        versions.append(get_version_in_file(path.pyproject))
    if len(versions) != 3:
        print(f'Expected 3 versions, got {len(versions)}', file=sys.stderr)
        sys.exit(1)
    for version in versions[1:]:
        if version != versions[0]:
            print(f'Versions are not consistent: {versions[0]} and {version}',
                  file=sys.stderr)
            sys.exit(1)


def create_pypi_readmes() -> None:
    """Create the README_pypi.md files for all packages."""
    pkg_paths: PathsForPackages = get_paths()
    check_version(pkg_paths)
    create_pypi_readme(ReadmeType.BACKLOGOPS_API,
                       pkg_paths['backlogops_api'].readme)
    create_pypi_readme(ReadmeType.BACKLOGOPS_CLI,
                       pkg_paths['backlogops_cli'].readme)
    create_pypi_readme(ReadmeType.BACKLOGOPS_GUI,
                       pkg_paths['backlogops_gui'].readme)


if __name__ == '__main__':
    create_pypi_readmes()
