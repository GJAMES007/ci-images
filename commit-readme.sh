#!/bin/sh

set -ex

git diff --exit-code
if [ $? -eq 0 ]; then
    echo "README.md versions are up-to-date"
    exit 0
 else
    echo "There are uncommitted changes!"
    exit 1
fi
