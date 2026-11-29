#!/bin/bash

# Fail unless GIMP (gimp-console, or the one that $GIMP names) is of a supported
# series. Any patch release of a series matches. The runner is ubuntu-latest, so
# this is what notices when Ubuntu moves on to a GIMP that was never tested:
#
#   3.0   Debian 13, aljazmc/gimp-debian
#   3.2   Ubuntu 26.04, ubuntu-latest, and Alpine 3.24, aljazmc/gimp-alpine
#
# After trying a new version, add it here.

SERIES=(3.0 3.2)

# "GNU Image Manipulation Program version 3.2.2"; LC_ALL, as it is translated
version=$(LC_ALL=C "${GIMP:-gimp-console}" --version 2> /dev/null |
    sed -nE 's/.* version ([0-9.]+).*/\1/p')
if [ -z "$version" ]; then
    echo "::error::${GIMP:-gimp-console} --version printed no version"
    exit 1
fi

for series in "${SERIES[@]}"; do
    if [[ "$version" == "$series" || "$version" == "$series".* ]]; then
        echo "GIMP $version (supported: ${SERIES[*]})" |
            tee -a "${GITHUB_STEP_SUMMARY:-/dev/null}"
        exit 0
    fi
done
echo "::error::GIMP $version is not of a supported series: ${SERIES[*]}"
exit 1
