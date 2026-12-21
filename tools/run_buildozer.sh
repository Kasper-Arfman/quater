#!/usr/bin/env bash
# Run Buildozer in GitHub Actions, and show the actual error if it fails. Buildozer ends
# its output with a long list of environment variables, which buries the cause.
#
# Usage: bash tools/run_buildozer.sh android debug
set -uo pipefail

log="${RUNNER_TEMP:-/tmp}/buildozer.log"
${BUILDOZER:-buildozer} "$@" 2>&1 | tee "$log" && exit 0

plain=$(sed -E 's/\x1b\[[0-9;?]*[a-zA-Z]//g' "$log" | grep -vE '^(# |\s*$)' | cut -c1-300)
summary=$(
  echo "Last compiler or linker errors:"
  grep -E '(^|[^a-z_])(fatal )?error: ' <<< "$plain" | tail -n 10
  echo
  echo "Last output:"
  tail -n 40 <<< "$plain"
)
summary=${summary//'%'/'%25'}
summary=${summary//$'\r'/}
echo "::error title=Buildozer failed::${summary//$'\n'/'%0A'}"
exit 1
