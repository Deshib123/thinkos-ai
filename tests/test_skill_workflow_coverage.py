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


def income_skill_roots():
    text = PRIMARY_WORKFLOW.read_text(encoding="utf-8")
    match = re.search(
        r"(?ms)^  income-architect-skills:\n.*?^      paths: (skills/[^\s]+)\s*$",
        text,
    )
    if not match:
        raise AssertionError("The Income Architect batch must use the supported primary workflow.")
    return {match.group(1)}


def pull_request_skill_roots():
    text = PRIMARY_WORKFLOW.read_text(encoding="utf-8")
    match = re.search(
        r"(?ms)^  pull-request-skills:\n.*?^      paths: ([^\s]+)\s*$",
        text,
    )
    if not match:
        raise AssertionError("Pull requests must scan changed skills through the primary workflow.")
    return {match.group(1)}


class SkillWorkflowCoverageTests(unittest.TestCase):
    def test_every_skill_is_covered_once_by_a_bounded_scan(self):
        primary = primary_skill_roots()
        income = income_skill_roots()
        pull_request = pull_request_skill_roots()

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
        self.assertEqual(pull_request, {"skills"})
        self.assertTrue(all(root.startswith("skills/") for root in roots))

    def test_income_push_dispatches_through_the_supported_scan_workflow(self):
        income_text = INCOME_WORKFLOW.read_text(encoding="utf-8")
        primary_text = PRIMARY_WORKFLOW.read_text(encoding="utf-8")
        self.assertNotIn("pull_request:", income_text)
        self.assertNotIn("evaluate-skills.yml", income_text)
        self.assertIn("actions: write", income_text)
        self.assertIn("actions/workflows/skill-checks.yml/dispatches", income_text)
        self.assertIn(
            '{"ref":"main","inputs":{"scan-batch":"income-architect"}}',
            income_text,
        )
        self.assertIn(
            "if: ${{ github.event_name == 'push' || (github.event_name == 'workflow_dispatch' && inputs['scan-batch'] != 'income-architect') }}",
            primary_text,
        )
        self.assertIn(
            "if: ${{ github.event_name == 'workflow_dispatch' && inputs['scan-batch'] == 'income-architect' }}",
            primary_text,
        )

    def test_pull_requests_use_one_publisher_compatible_changed_skill_scan(self):
        primary_text = PRIMARY_WORKFLOW.read_text(encoding="utf-8")
        pull_request_job = re.search(
            r"(?ms)^  pull-request-skills:\n(?P<job>.*?)(?=^  [a-z0-9-]+:|\Z)",
            primary_text,
        )
        self.assertIsNotNone(pull_request_job)
        self.assertIn("if: ${{ github.event_name == 'pull_request' }}", pull_request_job.group("job"))
        self.assertIn("paths: skills", pull_request_job.group("job"))
        self.assertIn("scan-mode: auto", pull_request_job.group("job"))

    def test_workflow_dispatch_scans_dispatch_the_report_publisher(self):
        primary_text = PRIMARY_WORKFLOW.read_text(encoding="utf-8")
        publisher_job = re.search(
            r"(?ms)^  publish-dispatched-scan:\n(?P<job>.*?)(?=^  [a-z0-9-]+:|\Z)",
            primary_text,
        )
        self.assertIsNotNone(publisher_job)
        job = publisher_job.group("job")
        self.assertIn("github.event_name == 'workflow_dispatch'", job)
        self.assertIn("actions: write", job)
        self.assertIn("needs:", job)
        self.assertIn("skills", job)
        self.assertIn("income-architect-skills", job)
        self.assertIn("GITHUB_RUN_ID", job)
        self.assertIn("GITHUB_RUN_ATTEMPT", job)
        self.assertIn(
            "actions/workflows/publish-skill-reports.yml/dispatches",
            job,
        )

    def test_report_publisher_trusts_only_the_supported_scan_workflow_blob(self):
        publisher = PUBLISH_WORKFLOW.read_text(encoding="utf-8")
        blob = subprocess.check_output(
            ["git", "hash-object", str(PRIMARY_WORKFLOW)],
            cwd=ROOT,
            text=True,
        ).strip()
        self.assertIn(blob, publisher, "The supported scan workflow must be an approved caller.")
        self.assertIn("- Skill checks", publisher)
        self.assertNotIn("- Income Architect Skill checks", publisher)


if __name__ == "__main__":
    unittest.main()
