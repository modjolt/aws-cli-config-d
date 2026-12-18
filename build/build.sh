#!/usr/bin/env bash
# Builds the standalone AWS CLI (AWS's own portable-exe source build) from the 2.44.3 source plus this mod's
# patch, and packs it like AWS's official zip: aws/install, aws/dist. Usage: build/build.sh <zip name>
set -euo pipefail
here=$(cd "$(dirname "$0")/.." && pwd); zip_name=$1; py=${PYTHON:-python3}
sha=169cf6f336aeafda9408003d49c60b9675fe71ed
work=$(mktemp -d)
git init -q "$work/src"
git -C "$work/src" fetch -q --depth 1 https://github.com/aws/aws-cli.git "$sha"
git -C "$work/src" checkout -q FETCH_HEAD
test "$(git -C "$work/src" rev-parse HEAD)" = "$sha"
git -C "$work/src" apply "$here/config-d/patch.diff"
cd "$work/src"
./configure --with-download-deps --with-install-type=portable-exe PYTHON="$py"
make
mkdir -p "$here/dist"
(cd build/exe && zip -qry "$here/dist/$zip_name" aws)
echo "built dist/$zip_name"
