#!/usr/bin/env python3
"""Report local video-editing tool availability without claiming execution."""
from __future__ import annotations

import importlib.util
import json
import shutil
import sys
from pathlib import Path


def present(command: str) -> dict:
    path = shutil.which(command)
    return {"present": path is not None, "path": path}


def font_dirs() -> list[str]:
    candidates = [
        Path.home() / ".fonts",
        Path.home() / "AppData" / "Local" / "Microsoft" / "WindowsFonts",
        Path("/usr/share/fonts"),
        Path("/Library/Fonts"),
    ]
    return [str(path) for path in candidates if path.exists()]


def remotion_status() -> dict:
    root = Path.cwd()
    package = root / "package.json"
    modules = root / "node_modules" / "remotion"
    return {
        "present": package.exists() or modules.exists(),
        "package_json": package.exists(),
        "local_module": modules.exists(),
    }


def main() -> int:
    report = {
        "ffmpeg": present("ffmpeg"),
        "ffprobe": present("ffprobe"),
        "node": present("node"),
        "npm": present("npm"),
        "python": present("python"),
        "python3": present("python3"),
        "playwright": importlib.util.find_spec("playwright") is not None,
        "faster_whisper": importlib.util.find_spec("faster_whisper") is not None,
        "rembg": importlib.util.find_spec("rembg") is not None,
        "remotion": remotion_status(),
        "fonts": font_dirs(),
        "nvidia_smi": present("nvidia-smi"),
        "after_effects": present("afterfx") or present("AfterFX.exe"),
    }
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
