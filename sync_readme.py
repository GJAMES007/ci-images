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

"""Synchronize the README.md with the list of active versions.

Updates Python versions listed in README.md from ``versions.txt`` (output from ``get_versions.py``).
"""

import os

from packaging import version as pkg_version


versions = []

# The GitLab action will leave versions.txt in the current directory.
with open('versions.txt', encoding='utf-8') as fp:
    for line in fp.read().splitlines():
        words = line.split()
        versions.append(words[0])

versions.sort(key=pkg_version.parse, reverse=True)


with (
    open('README.md', encoding='utf-8') as fp_in,
    open('README.md.out', 'w', encoding='utf-8') as fp_out
):
    for line in fp_in:
        fp_out.write(line)
        if line != '<!-- BEGIN VERSIONS -->\n':
            continue

        print(file=fp_out)

        for version in versions:
            version_id = version.replace('.', '')
            print(
                f'* [Python {version}]'
                f'(https://www.python.org/downloads/release/python-{version_id}/)',
                file=fp_out
            )

        print('\n<!-- END VERSIONS -->', file=fp_out)

        for line in fp_in:
            if line == '<!-- END VERSIONS -->\n':
                break


os.rename('README.md.out', 'README.md')
