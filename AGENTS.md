# THINKOS repository instructions
- Treat this repository as a portable instruction-and-skills project, not a fully implemented multi-model runtime.
- Preserve the seven-agent architecture and SHARK's final-answer ownership.
- SENTINEL is independent evaluator, not a voting peer.
- Do not claim research, tests, browsing, image generation, account creation or deployment unless actually performed.
- Separate verified facts, estimates, assumptions and unknowns.
- All meaningful disagreement must use the disagreement schema.
- Keep skills portable and compliant with the Agent Skills format.
- Keep platform-specific paths and commands in `platforms/`; never assume one platform's mechanism works on another.
- Never store API keys, passwords, personal identity documents or payment secrets in the repository.
- Run `python scripts/validate.py` and `python -m unittest discover -s tests` after changes.

## Video editing
For substantial video-editing requests, discover the canonical skills under `skills/video-editing/<skill>/SKILL.md`.
Activate `video-director` and select only relevant skills. Read `references/`, `scripts/`, `assets/` or `examples/` from the selected skill when needed.
Run `python scripts/video-capabilities.py` before choosing FFmpeg, Node, Remotion, Playwright or Adobe tools.
Show the edit plan, produce still checkpoints, render only with a verified toolchain, inspect actual output and report limitations.
