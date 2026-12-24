#!/bin/bash
# SPDX-License-Identifier: GPL-3.0-or-later
# Build the RPMs into ./rpms (needs rpm-build)
set -euo pipefail
cd "$(dirname "$0")"
top=$(mktemp -d)
trap 'rm -rf "$top"' EXIT
rpmbuild -ba --define "_topdir $top" --define "_sourcedir $PWD" \
    --define "_buildhost localhost" dvd2chd.spec
mkdir -p rpms
cp "$top"/RPMS/noarch/*.rpm "$top"/SRPMS/*.rpm rpms/
ls -l rpms
