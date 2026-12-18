#!/usr/bin/env bash
# Tries a download as a user would: unzip, run AWS's own aws/install into a folder, then the mod's checks
# against the installed command. Usage: build/try.sh <zip>
set -euo pipefail
here=$(cd "$(dirname "$0")/.." && pwd); zip=$(cd "$(dirname "$1")" && pwd)/$(basename "$1")
work=$(mktemp -d); cd "$work"
unzip -q "$zip"

./aws/install -i "$work/aws-cli" -b "$work/bin"
v=$("$work/bin/aws" --version); echo "$v"
grep -q '^aws-cli/2\.44\.3 ' <<< "$v"
AWS_BIN="$work/bin/aws" python3 "$here/config-d/checks/configd.py" configd
AWS_BIN="$work/bin/aws" python3 "$here/config-d/checks/configd.py" stock
echo OK
