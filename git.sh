#!/bin/bash

# Stage and commit all loose files in this folder (excluding the nested
# algo-sensei repo) with a commit message carrying the current date/time.
set -e

cd "$(dirname "$0")"

git add -A -- . ':!algo-sensei'

if git diff --cached --quiet; then
  echo "Nothing to commit."
  exit 0
fi

COMMIT_MSG="Merge: $(date '+%Y-%m-%d %H:%M:%S')"
git commit -m "$COMMIT_MSG"
echo "Committed: $COMMIT_MSG"
