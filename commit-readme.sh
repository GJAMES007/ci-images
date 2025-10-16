#!/bin/sh

set +e
set -x

git diff --exit-code
EXIT_CODE=$?

set -e

if [ $EXIT_CODE -eq 0 ]; then
    echo "README.md versions are up-to-date"
    exit 0
fi


echo "There are uncommitted changes!"
git config --global user.email "$GITLAB_USER_EMAIL"
git config --global user.name "$GITLAB_USER_NAME"
git add README.md
git commit -m"Updated README.md file from $JOB_NAME CI job"

git diff --exit-code
