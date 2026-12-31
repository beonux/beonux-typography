#!/usr/bin/env bash
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau and Beonux contributors
# SPDX-License-Identifier: MIT OR Apache-2.0

# Write the files of a release into dist/. It sends nothing anywhere: release.yml does that,
# and only for a signed tag.
#
#   scripts/release.sh NAME source     the source
#   scripts/release.sh NAME site       the built and checked site, for any web server
#   scripts/release.sh NAME sums       the checksums
#   scripts/release.sh NAME notes      prints the text beside the files; behind it the file with what GitHub
#                                      says about the merged changes, or nothing for a trial
#
# The same commit gives the same archives: names, owners and times in them are fixed.
set -euo pipefail

name=$1 part=$2
cd "$(dirname "$0")/.."
version=$(python3 -I scripts/check_versions.py --print)
SOURCE_DATE_EPOCH=$(git log -1 --format=%ct)
export SOURCE_DATE_EPOCH
mkdir -p dist

case $part in
source)
    git archive --format=tar --prefix="$name-$version/" HEAD | gzip -n -9 > "dist/$name-$version.tar.gz"
    ;;
site)
    make --no-print-directory check
    # What Cloudflare is told not to hand out stays here as well.
    tar --exclude-from=<(sed 's|/$||' assets/worker-ignore) --sort=name --owner=0 --group=0 --numeric-owner --mode=u=rwX,go=rX --mtime="@$SOURCE_DATE_EPOCH" \
        --transform "s|^public|$name-$version-site|" -cf - public | gzip -n -9 > "dist/$name-$version-site.tar.gz"
    cp public/sbom.cdx.json "dist/$name-$version.cdx.json"
    ;;
sums)
    (cd dist && rm -f SHA256SUMS && sha256sum -- * > SHA256SUMS && sha256sum --quiet -c SHA256SUMS)
    cat dist/SHA256SUMS
    ;;
notes)
    python3 -I scripts/release_notes.py "$name" "$version" "${@:3}"
    ;;
*)
    echo "release.sh: no part called $part" >&2
    exit 2
    ;;
esac
