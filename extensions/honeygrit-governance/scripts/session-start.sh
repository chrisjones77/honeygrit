#!/bin/sh
set -eu
root=$(git rev-parse --show-toplevel)
cd "$root"
for p in AGENTS.md PROJECT-MAP.md docs/governance/integration.md; do
  if [ ! -f "$p" ] || [ ! -s "$p" ]; then
    printf 'HOLD: missing governance artifact %s\n' "$p" >&2
    exit 1
  fi
done
printf 'workspace=%s\n' "$root"
printf 'revision=%s\n' "$(git rev-parse HEAD)"
printf 'object_format=%s\n' "$(git rev-parse --show-object-format)"
printf 'Structural session check passed; authority not established.\n'
