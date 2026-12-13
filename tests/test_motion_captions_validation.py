import contextlib
import io
import json
import runpy
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
RENDER_SCRIPT = ROOT / "skills" / "video-editing" / "motion-captions" / "scripts" / "render.py"


class MotionCaptionsValidationTests(unittest.TestCase):
    def test_invalid_fps_values_fail_before_rendering(self):
        playwright = types.ModuleType("playwright")
        playwright.__path__ = []
        sync_api = types.ModuleType("playwright.sync_api")
        sync_api.sync_playwright = lambda: self.fail("Rendering must not start for invalid fps")
        playwright.sync_api = sync_api

        with tempfile.TemporaryDirectory() as temp_dir:
            scene_path = Path(temp_dir) / "scene.json"
            for fps in (True, 0, "30 fps"):
                with self.subTest(fps=fps):
                    scene_path.write_text(json.dumps({"fps": fps}), encoding="utf-8")
                    stderr = io.StringIO()
                    with patch.dict(
                        sys.modules,
                        {"playwright": playwright, "playwright.sync_api": sync_api},
                    ), patch.object(sys, "argv", [str(RENDER_SCRIPT), str(scene_path)]):
                        with contextlib.redirect_stderr(stderr):
                            with self.assertRaises(SystemExit) as raised:
                                runpy.run_path(str(RENDER_SCRIPT), run_name="__main__")
                    self.assertEqual(raised.exception.code, 2)
                    self.assertIn("scene fps must be a positive, finite number", stderr.getvalue())

    def test_offline_render_requires_a_local_script_font(self):
        playwright = types.ModuleType("playwright")
        playwright.__path__ = []
        sync_api = types.ModuleType("playwright.sync_api")
        sync_api.sync_playwright = lambda: self.fail("Rendering must not start without an offline font")
        playwright.sync_api = sync_api

        with tempfile.TemporaryDirectory() as temp_dir:
            scene_path = Path(temp_dir) / "scene.json"
            scene_path.write_text(json.dumps({"duration": 1}), encoding="utf-8")
            stderr = io.StringIO()
            with patch.dict(
                sys.modules,
                {"playwright": playwright, "playwright.sync_api": sync_api},
            ), patch.object(sys, "argv", [str(RENDER_SCRIPT), str(scene_path), "--offline"]):
                with contextlib.redirect_stderr(stderr):
                    with self.assertRaises(SystemExit) as raised:
                        runpy.run_path(str(RENDER_SCRIPT), run_name="__main__")
            self.assertEqual(raised.exception.code, 2)
            self.assertIn("--offline requires --script-font", stderr.getvalue())


if __name__ == "__main__":
    unittest.main()
