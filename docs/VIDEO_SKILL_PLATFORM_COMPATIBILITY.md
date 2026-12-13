# Video Skill Platform Compatibility

Last verified: 2026-12-13.

Folder generation and path mapping are testable. "Tested" below means a coding agent runtime accepted and exercised discovery; no platform receives that status solely from unit tests or generated folders.

| Platform | Supported | Tested | Project installation | Skill discovery | Known limitations |
|---|---:|---:|---|---|---|
| GitHub Copilot | Yes | No | `.github/skills/` | Agent Skills-compatible project discovery plus `.github/copilot-instructions.md` | Native discovery behavior varies by Copilot surface and version. |
| Cursor | Yes | No | `.cursor/skills/` | Agent Skills-compatible folders and `.cursor/rules/thinkos-video-editing.mdc` | Cursor versions may differ in skill discovery support. |
| Claude Code | Yes | No | `.claude/skills/` | Claude project skill discovery plus `CLAUDE.md` | Runtime and marketplace behavior should be confirmed for the installed version. |
| Google Antigravity | Adapter provided | No | `.agents/skills/` | Antigravity-compatible project instructions and `AGENTS.md` | Native skill discovery semantics were not tested in this environment. |
| OpenAI Codex | Yes | No | `.agents/skills/` | Codex-compatible project instructions and `AGENTS.md` | Discovery and tool permissions vary by Codex surface. |
| Gemini CLI | Yes | No | `.gemini/skills/` | Gemini CLI skill discovery plus `GEMINI.md` | CLI version and skill support should be confirmed. |
| OpenCode | Adapter provided | No | `.agent/skills/` | Project instructions and Agent Skills-compatible discovery | Native discovery behavior was not tested. |

## Installer

```bash
python scripts/install-video-skills.py --agent github-copilot --scope project
python scripts/install-video-skills.py --agent cursor --scope project
python scripts/install-video-skills.py --agent claude-code --scope project
python scripts/install-video-skills.py --agent antigravity --scope project
python scripts/install-video-skills.py --agent codex --scope project
python scripts/install-video-skills.py --agent gemini-cli --scope project
python scripts/install-video-skills.py --agent opencode --scope project
python scripts/install-video-skills.py --agent all --dry-run
```

Global installation is currently disabled because no unambiguous global path is verified for every listed adapter. Use project installation and the platform's documented global mechanism manually if needed.

Existing skill folders and instruction blocks are preserved unless `--force` is supplied. The installer always reports conflicts and writes `video-skills-install-report.json`, unless another report path is supplied.
