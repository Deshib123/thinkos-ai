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


if __name__ == "__main__":
    unittest.main()
