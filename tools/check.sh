#!/bin/bash
# Ported from junwen94/goldilocks-workbench tools/check.sh @ 1abe961 (same holder), with this repository's steps:
# the records lint, the tests of the checks, English only, Markdown links, then the Python steps (plan, PR 2): the
# two locks, ruff, mypy, pytest, the import boundary, the module contract and the process check.
# The single check for this repository (v4-process D22). Calls no model.
# Usage: bash tools/check.sh
# Ends with "check: all passed" and exit 0, or "check: FAILED" and exit 1.

root="$(cd "$(dirname "$0")/.." && pwd)"
fail=0
step() { printf '\n== %s\n' "$1"; }
tmp=$(mktemp -d) || exit 2
trap 'rm -rf "$tmp"' EXIT
log="$tmp/log"
show_log() { sed 's/^/    /' "$log" | head -60; [ "$(wc -l <"$log")" -gt 60 ] && echo "    ... (log cut at 60 lines)"; }
run() {  # run <label> <command...>: prints "<label>: ok", or "<label>: FAILED" and the log
  local label=$1; shift
  if "$@" >"$log" 2>&1; then echo "$label: ok"; return 0; fi
  echo "$label: FAILED"; show_log; fail=1; return 1
}
need() {  # need <command>: fails the check if the command is missing
  command -v "$1" >/dev/null && return 0
  echo "$1: not found; install it (README, \"Working here\")"; fail=1; return 1
}
uvr() { uv --directory "$root" "$@"; }

step "change records (tools/lint-records.sh)"
bash "$root/tools/lint-records.sh" "$root" || fail=1
fx="$root/tools/lint-records-fixtures"
if bash "$root/tools/lint-records.sh" "$fx/good" >/dev/null; then echo "fixture good: passes, as it should"
else echo "fixture good: FAILS, but should pass"; fail=1; fi
for bad in "$fx"/*/; do
  name=$(basename "$bad"); [ "$name" = good ] && continue
  if bash "$root/tools/lint-records.sh" "$bad" >/dev/null; then echo "fixture $name: PASSES, but should fail"; fail=1
  else echo "fixture $name: fails, as it should"; fi
done

step "tests of the checks below (tools/checks/test.sh)"
bash "$root/tools/checks/test.sh" || fail=1

step "English only (tools/checks/english_only.sh)"
bash "$root/tools/checks/english_only.sh" "$root" || fail=1

step "Markdown links (tools/checks/md_links.sh)"
bash "$root/tools/checks/md_links.sh" "$root" || fail=1

step "Python: locks, environment, ruff, mypy, pytest (uv)"
if need uv && run "uv lock --check" uvr lock --check \
    && run "uv lock --check (golden reference)" uv --directory "$root/tools/reference/golden" lock --check \
    && run "uv sync --locked" uvr sync --locked; then
  run "ruff check" uvr run --no-sync ruff check
  run "ruff format --check" uvr run --no-sync ruff format --check
  run "mypy (strict)" uvr run --no-sync mypy
  if uvr run --no-sync pytest -q -m "not live" >"$log" 2>&1; then
    echo "pytest: ok ($(tail -n 1 "$log" | sed -E 's/ in [0-9.]+s.*//'))"
  else echo "pytest: FAILED"; show_log; fail=1; fi

  step "import boundary (tools/checks/import_boundary.py)"
  uvr run --no-sync python tools/checks/import_boundary.py "$root" || fail=1

  step "module contract (lint-imports; AGENTS.md, rule 10)"
  if uvr run --no-sync lint-imports --no-cache >"$log" 2>&1; then
    echo "lint-imports: ok ($(grep -c ' KEPT$' "$log") contracts kept)"
  else echo "lint-imports: FAILED"; show_log; fail=1; fi

  step "processes (tools/checks/no_shell.py)"
  uvr run --no-sync python tools/checks/no_shell.py "$root" || fail=1
fi

if [ "$fail" -eq 0 ]; then printf '\ncheck: all passed\n'; exit 0; fi
printf '\ncheck: FAILED\n'; exit 1
