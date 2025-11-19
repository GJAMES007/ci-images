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

# Cancel current pipeline.  We'll eventually restart it.
curl -s --fail --max-time 10 \
     --request POST \
     --header "PRIVATE-TOKEN: $PIPELINE_TOKEN" \
     "$CI_API_V4_URL/projects/$CI_PROJECT_ID/pipelines/$CI_PIPELINE_ID/cancel" \
     | jq

git config --global user.email "$GITLAB_USER_EMAIL"
git config --global user.name "$GITLAB_USER_NAME"
git add README.md
git commit -m "CI job $CI_JOB_NAME: Updated README.md for active versions"

# Now there should be no uncommitted changes.
git diff --exit-code

# Push the changes to the MR branch.  This does not automatically restart the pipeline.
git push \
    "https://gitlab-ci-token:${CI_JOB_TOKEN}@${CI_SERVER_HOST}/${CI_PROJECT_PATH}.git" \
    "HEAD:${CI_COMMIT_REF_NAME}"

# Trigger a new pipeline for the current branch.
curl -sS --fail -X POST \
     --header "PRIVATE-TOKEN: $PIPELINE_TOKEN" \
     "$CI_API_V4_URL/projects/$CI_PROJECT_ID/pipeline" \
     -F "ref=$CI_COMMIT_REF_NAME" \
     | jq -r '.web_url'
