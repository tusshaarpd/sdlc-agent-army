#!/usr/bin/env bash
# Copy the agents and the /sdlc command into a project (default) or your user config (--user).
set -euo pipefail
HERE="$(cd "$(dirname "$0")/.." && pwd)"
if [[ "${1:-}" == "--user" ]]; then DEST="$HOME/.claude"; else DEST="${1:-.}/.claude"; fi
mkdir -p "$DEST/agents" "$DEST/commands"
cp "$HERE"/agents/*.md "$DEST/agents/"
cp "$HERE"/commands/*.md "$DEST/commands/"
if [[ "${1:-}" != "--user" ]]; then mkdir -p "${1:-.}/templates" && cp -n "$HERE"/templates/*.md "${1:-.}/templates/" || true; fi
echo "Installed 7 agents and /sdlc into $DEST"
