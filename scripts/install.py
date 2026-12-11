#!/usr/bin/env python3
"""Copy THINKOS portable skills into a supported agent's project skill directory."""
from pathlib import Path
import argparse, shutil, sys

ROOT = Path(__file__).resolve().parents[1]
TARGETS = {
    "codex": ".agents/skills",
    "claude-code": ".claude/skills",
    "gemini-cli": ".gemini/skills",
    "cursor": ".agents/skills",
    "copilot": ".github/skills",
}
def main():
    p = argparse.ArgumentParser()
    p.add_argument("--platform", choices=[*TARGETS, "all"], required=True)
    p.add_argument("--scope", choices=["project"], default="project",
                   help="Initial release supports project-local installation only.")
    p.add_argument("--destination", type=Path, default=Path.cwd())
    p.add_argument("--dry-run", action="store_true")
    p.add_argument("--force", action="store_true", help="Replace existing THINKOS skill folders.")
    a = p.parse_args()
    platforms = list(TARGETS) if a.platform == "all" else [a.platform]
    skills = ROOT / "skills"
    if not skills.is_dir():
        sys.exit("ERROR: skills catalog not found.")
    for platform in platforms:
        dest = a.destination.resolve() / TARGETS[platform]
        for skill_dir in sorted(x for x in skills.iterdir() if x.is_dir()):
            target = dest / skill_dir.name
            print(f"{'PLAN' if a.dry_run else 'INSTALL'} {skill_dir} -> {target}")
            if a.dry_run:
                continue
            dest.mkdir(parents=True, exist_ok=True)
            if target.exists():
                if not a.force:
                    print(f"SKIP existing: {target} (use --force to replace)")
                    continue
                shutil.rmtree(target)
            shutil.copytree(skill_dir, target)
    print("Done. Check the target agent's own skill list or documentation to confirm discovery.")
if __name__ == "__main__":
    main()
