#!/bin/sh
'''exec' uv run --quiet "$0" "$@"
' '''

# The above exec is weird because Alpine's /usr/bin/env doesn't support the -S option, and the code
# above is the most portable way to implement running this in uv.  We want this script to be
# runnable on macOS, Ubuntu, and Alpine, even though we use the latter in GitLab's CI.

# /// script
# requires-python = ">= 3.13"
# dependencies = [
#   "packaging",
# ]
# ///

"""Get the active Python versions from the repo's git tags.

One downside is that we can't get the version of the main branch before the
first alpha release of the in-development version.  There are no tags until
the first alpha.
"""

import json
import urllib.request

from datetime import date
from enum import Enum
from operator import itemgetter
from packaging import version as pkg_version


# All active versions, including pre-release versions for which at least one tag exists.  Before the
# first tag, enable the git build recipe in get-pythons.sh.  Also check the test_pythons.py script.
SERIES = ['3.10', '3.11', '3.12', '3.13', '3.14', '3.15']

# For testing.
#SERIES = ['3.14']


class Auto(Enum):
    def _generate_next_value_(name, start, count, last_values):
        return name


def get_tags_from_github():
    with urllib.request.urlopen(
            'https://api.github.com/repos/python/cpython/git/refs/tags'
    ) as response:
        val = response.read()
    res = json.loads(val)
    return res


def get_version_from_tags(tags):
    versions = []
    for item in tags:
        if item.get('ref').startswith('refs/tags/v'):
            versions.append(
                pkg_version.parse(item.get('ref').replace('refs/tags/v', ''))
                )
    return versions


def get_latest_version(all_versions):
    # Mapping from series to latest.
    latest = {}
    for version in all_versions:
        series = f'{version.major}.{version.minor}'
        if series in latest:
            if latest.get(series) < version:
                latest[series] = version
        else:
            latest[series] = version
    return {key: value for key, value in latest.items() if key in SERIES}


def get_version_eols():
    with urllib.request.urlopen(
        'https://endoflife.date/api/python.json'
    ) as response:
        val = response.read()
    res = json.loads(val)
    # all we care about is the MAJOR.MINOR->EOL date mapping
    return {
        release['cycle']: date.fromisoformat(release['eol'])
        for release in res
    }


def main():
    gh_response = get_tags_from_github()
    all_versions = get_version_from_tags(gh_response)
    latest_versions = get_latest_version(all_versions)
    version_eols = get_version_eols()

    today = date.today()

    with open('versions.txt', 'w') as fd:
        # Build latest to oldest, primarily for better testing of the new free-threading builds.
        for key, value in sorted(latest_versions.items(), key=itemgetter(1), reverse=True):
            if not value.is_prerelease:
                if (eol := version_eols.get(key)) is None:
                    print(f'No EOL data for {key}... assume active')
                elif today > eol:
                    continue
            print(f'{key} Series: {value}')
            if value.is_prerelease:
                # pre-releases are under directory which skips the pre-release
                # markers, so print the directory path.
                print(f'{value} {value.major}.{value.minor}.{value.micro}',
                      file=fd)
            else:
                print(value, file=fd)


if __name__ == '__main__':
    main()
