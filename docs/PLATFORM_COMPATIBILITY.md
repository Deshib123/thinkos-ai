# Platform compatibility
The canonical content is stored in standard skill folders. The same `SKILL.md` may be reusable, but discovery paths, invocation, tool permissions, memory and file access vary.

| Platform | Typical project integration | Notes |
|---|---|---|
| Claude Code | `.claude/skills/` plus `CLAUDE.md` | Skills and project instructions |
| Codex | `.agents/skills/` plus `AGENTS.md` | Skills are loaded by compatible Codex surfaces |
| Gemini CLI | `.gemini/skills/` or supported `.agents/skills/` plus `GEMINI.md` | Check CLI version/docs |
| Cursor | `.agents/skills/` or `.cursor/skills/` plus `.cursor/rules/` | Rules and skills are distinct |
| GitHub Copilot | `.github/skills/` plus `.github/copilot-instructions.md` | Support varies by Copilot surface |
| ChatGPT | Custom GPT/project instructions or supported skill upload surface | A GitHub URL is not automatically active in every chat |
| Other agents | Their documented skill/rules/plugin mechanism | Add an adapter only after verifying docs |

Do not state "works in every AI" as an absolute. Use capability detection and platform-specific setup. Re-check official documentation before publishing releases because product paths and features change.
