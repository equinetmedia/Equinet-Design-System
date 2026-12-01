#!/usr/bin/env bash
# Make the repo's skills visible to Claude Code as project skills.
#
#   tools/install-skills.sh          # symlink .claude/skills/<name> -> skills/<name>
#   tools/install-skills.sh --copy   # copy instead (Windows, or a filesystem without symlinks)
#
# skills/ is the one canonical copy and is what gets committed. .claude/skills/ is a local view of it and is
# git-ignored, so the two can never drift in the repo. Re-run after pulling if you used --copy.
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p .claude/skills
for dir in skills/*/; do
  name="$(basename "$dir")"
  [ -f "$dir/SKILL.md" ] || continue
  target=".claude/skills/$name"
  rm -rf "$target"
  if [ "${1:-}" = "--copy" ]; then
    cp -R "$dir" "$target"
  else
    ln -s "../../skills/$name" "$target"
  fi
  echo "installed $name -> $target"
done
