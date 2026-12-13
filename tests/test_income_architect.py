import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class IncomeArchitectTests(unittest.TestCase):
    def test_income_agent_contract_exists(self):
        agent = ROOT / "agents" / "income-architect"
        for name in ("agent.yaml", "AGENT.md", "README.md", "CAPABILITIES.md",
                     "WORKFLOW.md", "SKILL_ROUTING.md", "OUTPUT_CONTRACT.md", "EXAMPLES.md"):
            self.assertTrue((agent / name).is_file(), name)

    def test_income_skills_are_complete_and_unique(self):
        dirs = sorted(p.parent for p in (ROOT / "skills" / "income-architect").glob("*/SKILL.md"))
        names = [p.name for p in dirs]
        self.assertEqual(len(names), len(set(names)))
        self.assertGreaterEqual(len(names), 30)
        for folder in dirs:
            self.assertTrue((folder / "README.md").is_file())
            text = (folder / "SKILL.md").read_text(encoding="utf-8")
            self.assertIn("name:", text)
            self.assertIn("## When to use", text)

    def test_catalog_contains_income_skills(self):
        catalog = json.loads((ROOT / "skills" / "catalog.json").read_text(encoding="utf-8"))
        names = {item["name"] for item in catalog}
        skill_dirs = {
            p.parent.name
            for p in (ROOT / "skills" / "income-architect").glob("*/SKILL.md")
        }
        self.assertTrue(skill_dirs.issubset(names))

    def test_platform_packages_complete(self):
        chatgpt = ROOT / "platforms" / "chatgpt" / "income-architect"
        gemini = ROOT / "platforms" / "gemini" / "income-architect"
        for package in (chatgpt, gemini):
            for name in ("README.md", "AGENT_INSTRUCTIONS.md", "SKILL_ROUTER.md",
                         "SKILL_INDEX.md", "OUTPUT_CONTRACT.md", "EXAMPLES.md", "skills"):
                self.assertTrue((package / name).exists(), f"{package}: {name}")
        self.assertTrue((chatgpt / "MASTER_INSTRUCTIONS.md").is_file())
        self.assertTrue((gemini / "GEMINI_MASTER_INSTRUCTIONS.md").is_file())

    def test_safety_rules_present(self):
        text = (ROOT / "agents" / "income-architect" / "AGENT.md").read_text(encoding="utf-8")
        for required in ("age eligibility", "Never guarantee income",
                         "Never advise", "evidence"):
            self.assertIn(required, text)

    def test_ai_knowledge_catalog_has_seventy_ideas(self):
        catalog = (ROOT / "knowledge" / "income-architect" / "ai-business-ideas"
                   / "AI_BUSINESS_IDEAS_CATALOG.md").read_text(encoding="utf-8")
        original = range(1, 51)
        additional = range(51, 71)
        for number in (*original, *additional):
            self.assertRegex(catalog, rf"(?m)^{number}\.\s+\S")
        self.assertIn("## Additional AI Business Opportunities", catalog)

    def test_twenty_five_ai_skills_exist_and_cataloged(self):
        prefixes = (
            "ai-business-", "ai-micro-saas-", "ai-automation-", "ai-workflow-design",
            "ai-content-", "ai-education-", "ai-training-", "ai-workshop-", "ai-data-",
            "ai-service-", "ai-recurring-",
        )
        new_dirs = []
        for folder in (ROOT / "skills" / "income-architect").iterdir():
            if folder.is_dir() and folder.name.startswith(prefixes):
                new_dirs.append(folder)
        names = {folder.name for folder in new_dirs}
        self.assertEqual(len(names), 25)

        catalog = json.loads((ROOT / "skills" / "catalog.json").read_text(encoding="utf-8"))
        catalog_names = {item["name"] for item in catalog}
        self.assertTrue(names.issubset(catalog_names))

        required_sections = ("## Activation conditions", "## Agent ownership",
                             "## Required inputs", "## Execution workflow",
                             "## Safety and privacy rules", "## Completion checklist")
        for folder in new_dirs:
            text = (folder / "SKILL.md").read_text(encoding="utf-8")
            for heading in required_sections:
                self.assertIn(heading, text, f"{folder.name}: {heading}")

    def test_ai_platform_packages_exist(self):
        for platform in ("chatgpt", "gemini"):
            package = ROOT / "platforms" / platform / "income-architect" / "ai-business-ideas"
            for name in ("README.md", "AI_BUSINESS_IDEA_INDEX.md",
                         "SKILL_SELECTION.md", "OUTPUT_TEMPLATE.md"):
                self.assertTrue((package / name).is_file(), f"{platform}: {name}")


if __name__ == "__main__":
    unittest.main()
