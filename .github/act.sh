#!/bin/bash
#
# Run CI on localhost with act. The jobs that need GIMP run in
# aljazmc/gimp-alpine, the others in aljazmc/actions-alpine (see .actrc). If a
# job fails, all jobs run again in the -debian images, as act itself can't fall
# back. A run that only passes there says so. GitHub runs the same workflow on
# ubuntu-26.04, the jobs that need GIMP in aljazmc/gimp-debian.
#
# The images are pinned by tag and digest, here and in .actrc: raise them by
# hand, to a tag and digest on Docker Hub.
#
# Arguments go to act, e.g. .github/act.sh -j test-python

cd "$(dirname "$0")/.." || exit 1

ACTIONS_ALPINE=aljazmc/actions-alpine:3.24.4-20261130@sha256:dd7cbd2653f18a0cadc32138218ab3c6c84b1cb152ef6892e4f690d28bbba24b
ACTIONS_DEBIAN=aljazmc/actions-debian:13.8-20261130@sha256:36baeabb09810cd38130966c32c70a68b5c9de875d93a24db38bbf57cd44f650
GIMP_ALPINE=aljazmc/gimp-alpine:3.2.4-20261130@sha256:aa7faf5ccd8862bb37cd779cdb5da4df4fd6d1697a2501b45e4f61a7111d444f
GIMP_DEBIAN=aljazmc/gimp-debian:3.0.4-20261130@sha256:50b15a5f5db63284da42728dd223eabc342ee075981ae03754a2544ef2621b25

# run <alpine|debian> [argument...]
run() {

    local system=$1
    shift
    if [ "$system" = alpine ]; then
        gh act -P "ubuntu-26.04=$ACTIONS_ALPINE" -P "gimp=$GIMP_ALPINE" "$@"
    else
        gh act -P "ubuntu-26.04=$ACTIONS_DEBIAN" -P "gimp=$GIMP_DEBIAN" "$@"
    fi

}

run alpine "$@"
code=$?
# done, or stopped with Ctrl+C
if [ "$code" -eq 0 ] || [ "$code" -gt 128 ]; then
    exit "$code"
fi

echo "FAILED in the Alpine images (exit code $code), trying the Debian ones" >&2
run debian "$@"
code=$?
if [ "$code" -eq 0 ]; then
    echo "PASSED in the Debian images, but FAILED in the Alpine ones" >&2
else
    echo "FAILED in the Alpine and the Debian images" >&2
fi
exit "$code"
