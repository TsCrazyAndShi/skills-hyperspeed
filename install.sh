#!/bin/sh
# Copies every skill in skills/ into the personal skill folders agents read:
# ~/.claude/skills (Claude Code) and ~/.agents/skills (Codex, Gemini CLI, Copilot CLI and others).
set -e
cd "$(dirname "$0")/skills"
for dest in "$HOME/.claude/skills" "$HOME/.agents/skills"; do
  mkdir -p "$dest"
  for s in */; do
    s=${s%/}
    [ -d "$s" ] || continue
    rm -rf "$dest/$s"
    cp -R "$s" "$dest/$s"
    echo "installed $s to $dest"
  done
done
