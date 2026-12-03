#!/bin/bash
#
# Helpers for the tests of project.sh: a sandbox with a copy of project.sh, a
# few fake projects and export scripts, and a stand-in for gimp-console-3.0,
# so a test can run project.sh without painting anything or touching build/
# and xcf/.
#
# Source it from a test: . "$(dirname "$0")/lib.sh"

ROOT=$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)
failures=0
# the stand-in is gimp-console-3.0, whatever GIMP the caller uses
unset GIMP

# Make a sandbox and cd into it. Each fake script in scripts/ holds only its
# own name, so the stand-in GIMP (fake/gimp-console-3.0) can tell which one it
# got on stdin. It writes each call, with PROJECT, PYTHONPATH, its arguments
# and that script, to calls.log, and exits with $GIMP_EXIT (default 0).
sandbox() {

    SANDBOX=$(mktemp -d)
    trap 'rm -rf "$SANDBOX"' EXIT
    cp "$ROOT/project.sh" "$SANDBOX/"
    cd "$SANDBOX" || exit 1

    local project format
    for project in cyberpunk-butterfly00 nature-fern01 steampunk-gear02; do
        mkdir -p "scripts/$project"
        touch "scripts/$project/${project##*-}.py"
    done
    while IFS= read -r format; do
        echo "export$format" > "scripts/export$format.py"
    done < <(formats)
    echo "savexcf" > scripts/savexcf.py

    # what project.sh new runs
    cp "$ROOT/scripts/name_taken.py" "$ROOT/scripts/template.py" scripts/

    # the stand-in for gimp-console-3.0
    cp -r "$ROOT/tests/sh/fake" bin
    chmod +x bin/*
    PATH="$SANDBOX/bin:$PATH"
    : > calls.log

}

# the FORMATS array of project.sh, one per line, without running it
formats() {
    sed -n '/^FORMATS=(/,/^)/p' "$ROOT/project.sh" | sed '1d;$d' | tr -s ' ' '\n' | sed '/^$/d'
}

pass() {
    echo "ok: $1"
}

fail() {
    echo "FAIL: $1" >&2
    failures=$((failures + 1))
}

# check <description> <command...>: passes if the command succeeds
check() {
    local description=$1
    shift
    if "$@"; then
        pass "$description"
    else
        fail "$description"
    fi
}

finish() {
    if [ "$failures" -gt 0 ]; then
        echo "FAILED: $failures" >&2
        exit 1
    fi
    echo "PASS"
}
