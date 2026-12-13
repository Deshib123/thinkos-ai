import re
import subprocess
import unittest
from pathlib import Path, PurePosixPath


ROOT = Path(__file__).resolve().parents[1]
WORKFLOW_DIR = ROOT / ".github" / "workflows"
PRIMARY_WORKFLOW = WORKFLOW_DIR / "skill-checks.yml"
INCOME_WORKFLOW = WORKFLOW_DIR / "income-architect-skill-checks.yml"
PUBLISH_WORKFLOW = WORKFLOW_DIR / "publish-skill-reports.yml"


def primary_skill_roots():
    text = PRIMARY_WORKFLOW.read_text(encoding="utf-8")
    match = re.search(r"(?m)^      paths: \|\n((?:        skills/[^\n]+\n)+)", text)
    if not match:
        raise AssertionError("The primary scan must declare explicit skill roots.")
    return {line.strip() for line in match.group(1).splitlines()}


class SkillWorkflowCoverageTests(unittest.TestCase):
    def test_every_skill_is_covered_once_by_a_bounded_scan(self):
        primary = primary_skill_roots()
        income_text = INCOME_WORKFLOW.read_text(encoding="utf-8")
        match = re.search(r"(?m)^      paths: (skills/[^\s]+)\s*$", income_text)
        self.assertIsNotNone(match, "The Income Architect scan root must be explicit.")
        income = {match.group(1)}

        skill_files = sorted((ROOT / "skills").rglob("SKILL.md"))
        roots_by_skill = {
            skill_file: PurePosixPath(skill_file.relative_to(ROOT).as_posix()).parts[:2]
            for skill_file in skill_files
        }
        roots = {"/".join(parts) for parts in roots_by_skill.values()}

        self.assertFalse(primary & income, "Scan batches must not overlap.")
        self.assertEqual(primary | income, roots, "Every skill root must belong to a scan batch.")
        self.assertLessEqual(sum(root in primary for root in roots_by_skill.values()), 100)
        self.assertLessEqual(sum(root in income for root in roots_by_skill.values()), 100)

    def test_report_publisher_trusts_each_scan_workflow_blob(self):
        publisher = PUBLISH_WORKFLOW.read_text(encoding="utf-8")
        for workflow in (PRIMARY_WORKFLOW, INCOME_WORKFLOW):
            blob = subprocess.check_output(
                ["git", "hash-object", str(workflow)],
                cwd=ROOT,
                text=True,
            ).strip()
            self.assertIn(blob, publisher, f"{workflow.name} must be an approved caller.")
        self.assertIn("Income Architect Skill checks", publisher)


if __name__ == "__main__":
    unittest.main()
