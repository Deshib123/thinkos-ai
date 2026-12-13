---
name: scene-analysis
description: Inspect video footage, timing, composition, lighting, audio and edit opportunities.
license: Apache-2.0
metadata:
  author: THINKOS
  version: "0.1.0"
---
# Scene Analysis

## Activation
Use before a cut, caption, color, motion-graphic or sound-design plan.

## Workflow
1. Read duration and tracks with FFprobe when available.
2. Generate or inspect low-resolution frames/contact sheets.
3. Identify speakers, faces, negative space, exposure, text already in frame and shot continuity.
4. Mark clean, redundant or unusable segments.
5. Identify candidate beats and meaningful visual changes.
6. Return timestamps, visual observations and uncertainty.

## Output
- Source summary
- Shot/scene candidates
- Safe text and graphic regions
- Audio observations
- Risks and missing source information
