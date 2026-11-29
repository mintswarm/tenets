#!/usr/bin/env bash
# Keeps one open issue for validator drift: opens it, or comments on it, when the drift job fails,
# and closes it when the job passes again.
#
#   report-drift.sh failed|passed MASTER_REV
#
# Needs GH_TOKEN with issues: write, GH_REPO, MINTSWARM_REV and RUN_URL.
set -euo pipefail
outcome="$1"
master="$2"
title="Validator drift: the packs fail mintswarm's master"
open="$(gh issue list --state open --search "\"$title\" in:title" --json number,title \
  --jq "map(select(.title == \"$title\")) | .[0].number // empty")"
case "$outcome" in
  failed)
    body="The \`drift\` check failed against mintswarm's \`master\` ($master); the pin is $MINTSWARM_REV. If its *Validate the packs* step failed, mintswarm has changed the format since the pin: adapt the packs, then move \`MINTSWARM_REV\` in \`.github/workflows/validate.yml\` in the same PR. If an earlier step failed, the validator didn't build or install at that commit.

Run: $RUN_URL"
    if [ -n "$open" ]; then
      gh issue comment "$open" --body "Still failing at mintswarm $master: $RUN_URL"
    else
      gh issue create --title "$title" --body "$body"
    fi
    ;;
  passed)
    if [ -n "$open" ]; then
      gh issue close "$open" --comment "The \`drift\` check passes again at mintswarm $master: $RUN_URL"
    fi
    ;;
  *)
    echo "usage: report-drift.sh failed|passed MASTER_REV" >&2
    exit 2
    ;;
esac
