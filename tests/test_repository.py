import json
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class RepositoryTests(unittest.TestCase):
    def test_seven_agents_exist(self):
        self.assertEqual(
            {p.name for p in (ROOT / "agents").iterdir() if p.is_dir()},
            {"shark", "architect", "creator", "strategist", "challenger", "guardian", "sentinel"},
        )

    def test_skill_catalog_not_empty(self):
        self.assertGreaterEqual(len(list((ROOT / "skills").glob("*/SKILL.md"))), 15)

    def test_disagreement_schema_exists(self):
        self.assertTrue((ROOT / "schemas/disagreement.schema.json").exists())

    def test_skill_catalog_matches_folders(self):
        catalog = json.loads((ROOT / "skills/catalog.json").read_text(encoding="utf-8"))
        catalog_names = [item["name"] for item in catalog]
        disk_names = [path.parent.name for path in (ROOT / "skills").glob("*/SKILL.md")]
        self.assertCountEqual(catalog_names, disk_names)
        self.assertEqual(len(catalog_names), len(set(catalog_names)))
        for item in catalog:
            self.assertTrue((ROOT / item["path"]).is_file())

    def test_skill_frontmatter_and_layout(self):
        for path in (ROOT / "skills").glob("*/SKILL.md"):
            text = path.read_text(encoding="utf-8")
            self.assertTrue(text.startswith("---\n"), path)
            parts = text.split("---", 2)
            self.assertGreaterEqual(len(parts), 3, path)
            name = re.search(r"(?m)^name:\s*([a-z0-9-]+)\s*$", parts[1])
            self.assertIsNotNone(name, path)
            self.assertEqual(name.group(1), path.parent.name, path)
            self.assertTrue((path.parent / "README.md").is_file(), path)
            self.assertIsNone(
                re.search(r"^## Instructions\s*\n(?=^##|\Z)", text, re.MULTILINE),
                path,
            )

    def test_json_files_are_valid(self):
        paths = list((ROOT / "schemas").glob("*.json")) + list((ROOT / "examples").glob("*.json"))
        for path in paths:
            with self.subTest(path=path):
                json.loads(path.read_text(encoding="utf-8"))

    def test_agent_metadata_matches_prompts(self):
        agents = {"shark", "architect", "creator", "strategist", "challenger", "guardian", "sentinel"}
        self.assertEqual({p.name for p in (ROOT / "agents").iterdir() if p.is_dir()}, agents)
        for agent in agents:
            agent_dir = ROOT / "agents" / agent
            self.assertTrue((agent_dir / "PROMPT.md").is_file())
            self.assertTrue((agent_dir / "README.md").is_file())
            yaml_text = (agent_dir / "agent.yaml").read_text(encoding="utf-8")
            self.assertRegex(yaml_text, r"(?m)^id:\s*" + re.escape(agent) + r"\s*$")
            self.assertRegex(yaml_text, r"(?m)^prompt:\s*PROMPT\.md\s*$")

    def test_think_os_modules_and_routing(self):
        modules = {
            "code-review": "ARCHITECT",
            "debugger": "ARCHITECT",
            "database-designer": "ARCHITECT",
            "deploy-checklist": "GUARDIAN",
            "security-audit": "GUARDIAN",
            "fact-check": "GUARDIAN",
            "ui-ux-design": "CREATOR",
            "content-studio": "CREATOR",
            "brand-builder": "CREATOR",
            "market-research": "STRATEGIST",
            "money-planner": "STRATEGIST",
            "launch-planner": "STRATEGIST",
            "devils-advocate": "CHALLENGER",
            "task-manager": "SHARK",
            "prompt-engineer": "SHARK",
            "prd-planner": "SHARK",
        }
        for module, agent in modules.items():
            with self.subTest(module=module):
                path = ROOT / "skills" / module / "SKILL.md"
                self.assertTrue(path.is_file())
                text = path.read_text(encoding="utf-8")
                self.assertLess(len(text.splitlines()), 60)
                for section in ("When to use", "Inputs needed", "Steps", "Output format", "Quality checks"):
                    self.assertIn(f"## {section}", text)

        think_os = (ROOT / "skills/think-os/SKILL.md").read_text(encoding="utf-8")
        for module in modules:
            self.assertIn(f"`{module}`", think_os)
        self.assertIn("/quick", think_os)
        self.assertIn("/deep", think_os)
        self.assertIn("/debate", think_os)

    def test_think_os_five_sample_routes(self):
        routes = {
            "Review this pull request diff": ("code-review", "ARCHITECT"),
            "My login request crashes in production": ("debugger", "ARCHITECT"),
            "Audit the authorization on this system I own": ("security-audit", "GUARDIAN"),
            "Create a launch budget and break-even plan": ("money-planner", "STRATEGIST"),
            "Improve this agent prompt": ("prompt-engineer", "SHARK"),
        }
        skill_text = (ROOT / "skills/think-os/SKILL.md").read_text(encoding="utf-8")
        for request, (module, agent) in routes.items():
            with self.subTest(request=request):
                route_row = next(
                    (line for line in skill_text.splitlines()
                     if f"`{module}`" in line and f"| {agent} |" in line),
                    None,
                )
                self.assertIsNotNone(route_row, request)

    def test_content_studio_modes_and_prd_gate(self):
        content = (ROOT / "skills/content-studio/SKILL.md").read_text(encoding="utf-8")
        self.assertIn("Developer Education mode", content)
        self.assertIn("Workforce Infrastructure mode", content)
        self.assertIn("hiring-pipeline", content)
        self.assertLess(len(content.splitlines()), 60)

        prd = (ROOT / "skills/prd-planner/SKILL.md").read_text(encoding="utf-8")
        think_os = (ROOT / "skills/think-os/SKILL.md").read_text(encoding="utf-8")
        self.assertLess(len(prd.splitlines()), 60)
        for required in (
            "Problem", "Scope", "User flows", "Design direction",
            "Security", "Business model", "Milestones", "Success metrics",
            "open questions",
        ):
            self.assertIn(required.lower(), prd.lower())
        self.assertIn("explicit approval", think_os.lower())
        self.assertIn("small fixes", think_os.lower())


if __name__ == "__main__":
    unittest.main()
