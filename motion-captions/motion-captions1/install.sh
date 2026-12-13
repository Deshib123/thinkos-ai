#!/usr/bin/env bash
# Usage: ./install.sh /path/to/project
set -euo pipefail
SRC="$(cd "$(dirname "$0")" && pwd)"; P="${1:?give your project folder}"
for d in .claude/skills .agents/skills .cline/skills .windsurf/skills; do
  mkdir -p "$P/$d"; cp -R "$SRC" "$P/$d/"
done
mkdir -p "$P/.claude/agents"; cp "$SRC/agents/caption-motion-agent.md" "$P/.claude/agents/"
# fallback for tools that only read AGENTS.md
grep -qs "motion-captions" "$P/AGENTS.md" || printf '\n## Video captions\nFor animated captions or motion graphics, read and follow `.agents/skills/motion-captions/SKILL.md`.\n' >> "$P/AGENTS.md"
echo "Installed into $P"
