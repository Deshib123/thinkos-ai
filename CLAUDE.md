Read [AGENTS.md](AGENTS.md) for repository-wide instructions. Use relevant portable skills from `skills/`; Claude Code project skills belong in `.claude/skills/` when installed. Do not assume a prompt-only setup provides independent multi-agent execution.

## Video editing discovery
For video requests, inspect `skills/video-editing/video-director/SKILL.md`, then activate only relevant canonical skills under `skills/video-editing/<skill>/`.
Detect rendering tools with `python scripts/video-capabilities.py`. Do not claim a render or visual inspection occurred unless tools confirm and output was reviewed.
