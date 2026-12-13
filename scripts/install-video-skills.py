#!/usr/bin/env python3
"""Install portable THINKOS video-editing skills into supported coding agents."""
from __future__ import annotations

import argparse
import json
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "skills" / "video-editing"

AGENTS = {
    "github-copilot": {
        "project": ".github/skills",
        "instruction": ".github/copilot-instructions.md",
        "detectors": ("copilot", "code"),
    },
    "cursor": {
        "project": ".cursor/skills",
        "instruction": ".cursor/rules/thinkos-video-editing.mdc",
        "detectors": ("cursor",),
    },
    "claude-code": {
        "project": ".claude/skills",
        "instruction": "CLAUDE.md",
        "detectors": ("claude",),
    },
    "antigravity": {
        "project": ".agents/skills",
        "instruction": "AGENTS.md",
        "detectors": ("antigravity",),
    },
    "codex": {
        "project": ".agents/skills",
        "instruction": "AGENTS.md",
        "detectors": ("codex",),
    },
    "gemini-cli": {
        "project": ".gemini/skills",
        "instruction": "GEMINI.md",
        "detectors": ("gemini",),
    },
    "opencode": {
        "project": ".agent/skills",
        "instruction": "AGENTS.md",
        "detectors": ("opencode",),
    },
}

MARKER = "<!-- THINKOS-VIDEO-EDITING-SKILLS -->"


def instruction_text(agent: str) -> str:
    return f"""# THINKOS video-editing skills

When a request involves video editing, animated captions, kinetic typography,
motion graphics, cinematic color or synchronized sound, activate the
`video-director` skill from the canonical `skills/video-editing/` library.

Discovery:
- Select only relevant folders under `skills/video-editing/<skill>/`.
- Read each selected `SKILL.md`; use `references/`, `scripts/`, `assets/` and `examples/` only when needed.
- This package is portable: do not require a Claude, Cursor, Copilot or provider-specific subagent.

Runtime:
- Detect FFmpeg, FFprobe, Node.js, npm, Python, Playwright, Remotion, fonts, GPU tools and optional Adobe tooling.
- Run scripts with the host's available interpreter.
- Ask or report missing required tools; offer a compatible alternative.
- Never claim a render, inspection or test succeeded unless the host verified it.

Workflow:
1. Inspect source and output requirements.
2. Plan beats and route relevant skills.
3. Produce still checkpoints before full rendering.
4. Render with the detected toolchain.
5. Inspect actual output and produce a quality report.

Current adapter: {agent}. Canonical source: `skills/video-editing/`.
"""


def detect_agents(destination: Path) -> list[str]:
    found = []
    for name, config in AGENTS.items():
        if any(shutil.which(command) for command in config["detectors"]):
            found.append(name)
            continue
        instruction = destination / config["instruction"]
        project_dir = destination / config["project"]
        if instruction.exists() or project_dir.exists():
            found.append(name)
    return found


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--agent", action="append", default=[],
                        help="Agent: github-copilot, cursor, claude-code, antigravity, codex, gemini-cli, opencode, all, or detect")
    parser.add_argument("--scope", choices=("project", "global"), default="project")
    parser.add_argument("--destination", type=Path, default=Path.cwd())
    parser.add_argument("--skills", default="all",
                        help="Comma-separated skill names or all")
    parser.add_argument("--skill", action="append", default=[],
                        help="Repeat for an individual skill")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--force", action="store_true",
                        help="Replace existing skill folders and instruction entries")
    parser.add_argument("--report", type=Path)
    return parser.parse_args()


def selected_skill_dirs(args: argparse.Namespace) -> list[Path]:
    available = sorted(path for path in SOURCE.iterdir() if path.is_dir() and (path / "SKILL.md").is_file())
    names = set(args.skill)
    if args.skills != "all":
        names.update(name.strip() for name in args.skills.split(",") if name.strip())
    if names:
        selected = [path for path in available if path.name in names]
        unknown = sorted(names - {path.name for path in available})
        if unknown:
            raise ValueError("Unknown video skill(s): " + ", ".join(unknown))
        return selected
    return available


def update_instruction(path: Path, agent: str, dry_run: bool, force: bool) -> dict:
    text = instruction_text(agent)
    block = f"{MARKER}\n{text}\n{MARKER}\n"
    if not path.exists():
        if not dry_run:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(block, encoding="utf-8")
        return {"path": str(path), "action": "create", "changed": not dry_run}
    existing = path.read_text(encoding="utf-8")
    if MARKER in existing:
        if force:
            before = existing[:existing.index(MARKER)]
            after = existing.rfind(MARKER)
            if after < len(existing):
                trailing = existing[after + len(MARKER):]
                combined = before + block + trailing
            else:
                combined = before + block
            if combined != existing:
                if not dry_run:
                    path.write_text(combined, encoding="utf-8")
                return {"path": str(path), "action": "replace", "changed": not dry_run}
        return {"path": str(path), "action": "preserve", "changed": False}
    if not dry_run:
        path.write_text(existing.rstrip() + "\n\n" + block, encoding="utf-8")
    return {"path": str(path), "action": "append", "changed": not dry_run}


def main() -> int:
    args = parse_args()
    destination = args.destination.resolve()
    if args.scope == "global":
        print("ERROR: Global installation is disabled: no global skill path is verified for every adapter.")
        print("Use --scope project and follow the platform documentation for an explicitly supported global location.")
        return 2

    try:
        selected = selected_skill_dirs(args)
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    if not args.agent:
        print("ERROR: select --agent or use --agent detect.", file=sys.stderr)
        return 2

    requested = []
    if "detect" in args.agent:
        requested.extend(detect_agents(destination))
    for name in args.agent:
        if name in ("all", "detect"):
            continue
        if name not in AGENTS:
            print(f"ERROR: unsupported agent: {name}", file=sys.stderr)
            return 2
        requested.append(name)
    if "all" in args.agent:
        requested = list(AGENTS)
    requested = list(dict.fromkeys(requested))
    if not requested:
        print("ERROR: no coding agents detected. Use an explicit --agent value.")
        print("Manual instructions: copy skills/video-editing/<skill>/ into the platform's documented skills directory.")
        return 2

    report = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "scope": args.scope,
        "destination": str(destination),
        "dry_run": args.dry_run,
        "force": args.force,
        "detected": detect_agents(destination),
        "requested": requested,
        "skills": [path.name for path in selected],
        "operations": [],
    }

    for agent in requested:
        config = AGENTS[agent]
        skill_root = destination / config["project"]
        for skill_dir in selected:
            target = skill_root / skill_dir.name
            exists = target.exists()
            if exists and not args.force:
                action = "conflict-preserved"
            elif exists and args.force:
                action = "replace"
                if not args.dry_run:
                    shutil.rmtree(target)
                    shutil.copytree(skill_dir, target)
            else:
                action = "install"
                if not args.dry_run:
                    target.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copytree(skill_dir, target)
            report["operations"].append({
                "agent": agent,
                "kind": "skill",
                "source": str(skill_dir),
                "target": str(target),
                "action": action,
            })
        report["operations"].append({
            "agent": agent,
            "kind": "instruction",
            **update_instruction(destination / config["instruction"], agent, args.dry_run, args.force),
        })

    report_path = args.report.resolve() if args.report else destination / "video-skills-install-report.json"
    if not args.dry_run:
        report_path.parent.mkdir(parents=True, exist_ok=True)
        report_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))
    print(f"REPORT {'PLAN' if args.dry_run else 'WROTE'} {report_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
