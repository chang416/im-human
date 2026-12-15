#!/usr/bin/env bash
# Build im-human.zip in the layout claude.ai expects: a top-level im-human/ folder.
# Usage: bash scripts/package.sh [output-dir]
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
out="${1:-dist}"
mkdir -p "$out"
out="$(cd "$out" && pwd)"
stage="$(mktemp -d)"
trap 'rm -rf "$stage"' EXIT
mkdir -p "$stage/im-human"
cp -R "$root/SKILL.md" "$root/LICENSE" "$root/references" "$root/prompts" "$root/scripts" "$root/agents" "$stage/im-human/"
rm -f "$stage/im-human/scripts/package.sh"
find "$stage" -name "__pycache__" -type d -prune -exec rm -rf {} +
rm -rf "$stage/im-human/references/_archive"
rm -f "$out/im-human.zip"
(cd "$stage" && zip -qr "$out/im-human.zip" im-human)
echo "wrote $out/im-human.zip"
