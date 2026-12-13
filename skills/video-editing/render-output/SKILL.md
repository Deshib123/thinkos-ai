---
name: render-output
description: Render and encode a video using detected tools and report the actual output.
license: Apache-2.0
metadata:
  author: THINKOS
  version: "0.1.0"
---
# Render Output

## Activation
Use after scene or edit decisions are complete.

## Workflow
1. Run capability detection first.
2. Select FFmpeg, Remotion, browser rendering or a host-native editor as available.
3. Confirm output codec, resolution, frame rate and duration.
4. Use a loss-minimizing intermediate only when needed.
5. Render with explicit output path.
6. Run FFprobe and inspect a still or preview.
7. Report exact file, size and limitations.

## Required behavior
Never claim success without a produced file and verified exit status.
