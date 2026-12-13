#!/usr/bin/env python3
"""Validator for THINKOS skill metadata and repository structure."""
from pathlib import Path
import json
import re
import sys
ROOT = Path(__file__).resolve().parents[1]
errors, count = [], 0

skill_paths = sorted((ROOT / "skills").glob("**/SKILL.md"))
for path in skill_paths:
    count += 1
    text = path.read_text(encoding="utf-8")
    if path.parent.name in {
        "code-review", "debugger", "database-designer", "deploy-checklist",
        "security-audit", "fact-check", "ui-ux-design", "content-studio",
        "brand-builder", "market-research", "money-planner", "launch-planner",
        "devils-advocate", "task-manager", "prompt-engineer",
    } and len(text.splitlines()) >= 60:
        errors.append(f"{path}: Think OS module exceeds 59 lines")
    if path.parent.name in {"content-studio", "prd-planner"} and len(text.splitlines()) >= 60:
        errors.append(f"{path}: Think OS module exceeds 59 lines")
    if not text.startswith("---\n"):
        errors.append(f"{path}: missing YAML frontmatter")
        continue
    parts = text.split("---", 2)
    if len(parts) < 3:
        errors.append(f"{path}: malformed frontmatter")
        continue
    fm = parts[1]
    name = re.search(r"(?m)^name:\s*([a-z0-9-]+)\s*$", fm)
    desc = re.search(r"(?m)^description:\s*(.+)$", fm)
    if not name: errors.append(f"{path}: invalid/missing name")
    elif name.group(1) != path.parent.name: errors.append(f"{path}: name must match folder")
    if not desc: errors.append(f"{path}: missing description")
    elif len(desc.group(1)) > 1024: errors.append(f"{path}: description too long")
    if not (path.parent / "README.md").exists(): errors.append(f"{path.parent}: missing folder README.md")
    if len(text.splitlines()) > 500: errors.append(f"{path}: SKILL.md exceeds 500 lines; split references")
    if re.search(r"^## Instructions\s*\n(?=^##|\Z)", text, re.MULTILINE):
        errors.append(f"{path}: empty Instructions heading")

catalog_path = ROOT / "skills" / "catalog.json"
try:
    catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
except (FileNotFoundError, json.JSONDecodeError) as exc:
    catalog = []
    errors.append(f"{catalog_path}: invalid or missing JSON ({exc})")
else:
    catalog_names = [item.get("name") for item in catalog if isinstance(item, dict)]
    disk_names = [path.parent.name for path in skill_paths]
    duplicates = sorted({name for name in catalog_names if catalog_names.count(name) > 1})
    if duplicates:
        errors.append(f"{catalog_path}: duplicate skill names: {', '.join(duplicates)}")
    if set(catalog_names) != set(disk_names):
        errors.append(f"{catalog_path}: catalog names do not match skill folders")
    for item in catalog:
        if not isinstance(item, dict):
            errors.append(f"{catalog_path}: catalog entry must be an object")
            continue
        for key in ("name", "description", "path"):
            if not item.get(key):
                errors.append(f"{catalog_path}: catalog entry missing {key}")
        if item.get("path") and not (ROOT / item["path"]).is_file():
            errors.append(f"{catalog_path}: missing catalog target {item['path']}")

for schema_path in sorted((ROOT / "schemas").glob("*.json")):
    try:
        json.loads(schema_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        errors.append(f"{schema_path}: invalid JSON ({exc})")

example_path = ROOT / "examples" / "disagreement-example.json"
if example_path.exists():
    try:
        json.loads(example_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        errors.append(f"{example_path}: invalid JSON ({exc})")

for agent in ["shark","architect","creator","strategist","challenger","guardian","sentinel","income-architect"]:
    agent_dir = ROOT / "agents" / agent
    prompt_name = "AGENT.md" if agent == "income-architect" else "PROMPT.md"
    prompt_path = agent_dir / prompt_name
    yaml_path = agent_dir / "agent.yaml"
    if not prompt_path.exists():
        errors.append(f"missing agent prompt: {agent}")
    if not (agent_dir / "README.md").exists():
        errors.append(f"missing agent README: {agent}")
    if not yaml_path.exists():
        errors.append(f"missing agent metadata: {agent}")
        continue
    yaml_text = yaml_path.read_text(encoding="utf-8")
    metadata = {}
    for line in yaml_text.splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            metadata[key.strip()] = value.strip()
    for key in ("id", "name", "version", "role", "prompt"):
        if not metadata.get(key):
            errors.append(f"{yaml_path}: missing {key}")
    if metadata.get("id") != agent:
        errors.append(f"{yaml_path}: id must match folder")
    if metadata.get("prompt") and not (agent_dir / metadata["prompt"]).is_file():
        errors.append(f"{yaml_path}: missing prompt target {metadata['prompt']}")

print(f"Validated {count} skills, 8 agent prompts, catalog, schemas and examples.")
if errors:
    print("\n".join("ERROR: " + e for e in errors))
    sys.exit(1)
print("Validation passed.")
