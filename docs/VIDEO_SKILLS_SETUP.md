# Video Skills Setup

## Canonical source
The source of truth is [skills/video-editing/](../skills/video-editing/). Individual skills live in `skills/video-editing/<skill>/SKILL.md`.

The existing `motion-captions` toolchain is preserved both at [motion-captions/](../motion-captions/) and in [skills/video-editing/motion-captions/](../skills/video-editing/motion-captions/).

## Install
```bash
python scripts/install-video-skills.py --agent cursor --scope project
python scripts/install-video-skills.py --agent all --dry-run
python scripts/install-video-skills.py --agent codex --skills video-director,motion-captions --scope project
```

Use `--force` only when existing skill content may be replaced explicitly. Existing files are preserved by default.

## Detect tools
```bash
python scripts/video-capabilities.py
```

The report identifies FFmpeg, FFprobe, Node.js, npm, Python, Playwright, Whisper, rembg, Remotion, fonts, GPU tooling and Adobe tooling. Missing tools are not evidence that a task was completed.
