import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
INSTALLER = ROOT / "scripts" / "install-video-skills.py"


class VideoSkillCompatibilityTests(unittest.TestCase):
    def run_installer(self, destination, *args):
        command = [sys.executable, str(INSTALLER), "--destination", str(destination), *args]
        return subprocess.run(command, cwd=ROOT, capture_output=True, text=True)

    def test_canonical_video_skill_structure(self):
        source = ROOT / "skills" / "video-editing"
        folders = sorted(
            path.parent for path in source.glob("*/SKILL.md")
        )
        self.assertGreaterEqual(len(folders), 11)
        for folder in folders:
            text = (folder / "SKILL.md").read_text(encoding="utf-8")
            self.assertTrue(text.startswith("---\n"))
            self.assertIn("name:", text)
            self.assertIn("description:", text)
            self.assertTrue((folder / "README.md").is_file())

    def test_catalog_includes_canonical_video_skills(self):
        catalog = json.loads((ROOT / "skills" / "catalog.json").read_text(encoding="utf-8"))
        names = {item["name"] for item in catalog}
        skill_dirs = {
            path.parent.name
            for path in (ROOT / "skills" / "video-editing").glob("*/SKILL.md")
        }
        self.assertTrue(skill_dirs.issubset(names))

    def test_platform_paths_are_documented(self):
        for relative in (
            ".github/skills",
            ".cursor/skills",
            ".claude/skills",
            ".agents/skills",
            ".gemini/skills",
            ".agent/skills",
        ):
            self.assertIn(relative, INSTALLER.read_text(encoding="utf-8"))
        doc = (ROOT / "docs" / "VIDEO_SKILL_PLATFORM_COMPATIBILITY.md").read_text(encoding="utf-8")
        self.assertIn("GitHub Copilot", doc)
        self.assertIn("OpenAI Codex", doc)
        self.assertIn("Tested", doc)

    def test_dry_run_creates_no_skill_destination(self):
        with tempfile.TemporaryDirectory() as td:
            destination = Path(td)
            result = self.run_installer(
                destination, "--agent", "cursor", "--scope", "project",
                "--skills", "video-director", "--dry-run",
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertFalse((destination / ".cursor" / "skills" / "video-director").exists())

    def test_existing_skill_is_preserved_by_default(self):
        with tempfile.TemporaryDirectory() as td:
            destination = Path(td)
            target = destination / ".cursor" / "skills" / "video-director"
            target.mkdir(parents=True)
            marker = target / "USER_CONTENT.txt"
            marker.write_text("keep", encoding="utf-8")
            result = self.run_installer(
                destination, "--agent", "cursor", "--scope", "project",
                "--skills", "video-director",
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(marker.read_text(encoding="utf-8"), "keep")
            report = json.loads((destination / "video-skills-install-report.json").read_text(encoding="utf-8"))
            actions = [operation["action"] for operation in report["operations"]]
            self.assertIn("conflict-preserved", actions)

    def test_force_overwrites_existing_skill_only_when_explicit(self):
        with tempfile.TemporaryDirectory() as td:
            destination = Path(td)
            target = destination / ".claude" / "skills" / "scene-analysis"
            target.mkdir(parents=True)
            marker = target / "OLD.txt"
            marker.write_text("old", encoding="utf-8")
            result = self.run_installer(
                destination, "--agent", "claude-code", "--scope", "project",
                "--skills", "scene-analysis", "--force",
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertFalse((target / "OLD.txt").exists())
            self.assertTrue((target / "SKILL.md").is_file())

    def test_global_scope_is_rejected_until_verified(self):
        with tempfile.TemporaryDirectory() as td:
            result = self.run_installer(
                Path(td), "--agent", "cursor", "--scope", "global",
            )
            self.assertEqual(result.returncode, 2)
            self.assertIn("disabled", result.stdout)

    def test_capability_report_runs(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "video-capabilities.py")],
            cwd=ROOT, capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        report = json.loads(result.stdout)
        for key in ("ffmpeg", "ffprobe", "node", "python", "remotion", "fonts"):
            self.assertIn(key, report)


if __name__ == "__main__":
    unittest.main()
