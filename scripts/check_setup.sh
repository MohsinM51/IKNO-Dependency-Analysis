#!/usr/bin/env bash
# Checks that this laptop is ready to run IKNO:  bash scripts/check_setup.sh
# Every line should say OK. Fix each FAIL, then run it again.

set -u
cd "$(dirname "$0")/.." || exit 1 # run from the repo root, wherever it's called from

SYFT_VERSION="1.57.2" # keep in sync with the README
GRYPE_VERSION="0.122.1"
PYTHON=".venv/bin/python"

failures=0

# check "<label>" <command...>  runs the command quietly and prints OK or FAIL
check() {
  local label=$1
  shift
  if "$@" >/dev/null 2>&1; then
    echo "OK    $label"
  else
    echo "FAIL  $label"
    failures=$((failures + 1))
  fi
}

# Prints the version number from `syft version` or `grype version`
tool_version() {
  "$1" version 2>/dev/null | awk '/^Version:/ { print $2 }'
}

check "Python 3.12 venv in .venv" "$PYTHON" -c 'import sys; assert sys.version_info[:2] == (3, 12)'
check "Python libraries installed" "$PYTHON" -c 'import neo4j, dotenv'
check "Syft $SYFT_VERSION" test "$(tool_version syft)" = "$SYFT_VERSION"
check "Grype $GRYPE_VERSION" test "$(tool_version grype)" = "$GRYPE_VERSION"
check "Docker is running" docker info
check ".env exists" test -f .env
check "Neo4j accepts the login in .env" "$PYTHON" -c '
from graph.db import connect
with connect() as driver:
    driver.verify_connectivity()'

if ((failures > 0)); then
  echo "$failures check(s) failed."
  exit 1
fi
echo "All checks passed."
