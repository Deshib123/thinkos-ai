---
name: motion-captions
description: Create Devin Jatho-style animated captions and motion graphics for vertical talking-head videos (Reels, Shorts, TikTok). Use whenever the user asks for animated captions, kinetic typography, word-by-word subtitles, text behind the speaker, motion-graphic cutaways, or "make my video look like this reel".
---
# Motion Captions

You direct the edit by creating a scene configuration; `scripts/render.py` renders it deterministically. Scene files are generated per project, not bundled. For the schema and worked examples, see `references/scene-schema.md` and `examples/`.
Paths below are relative to this skill folder.

Detect Python, FFmpeg, Playwright and optional tooling before setup. Setup is host-dependent:
`python -m pip install playwright` and `python -m playwright install chromium`, plus FFmpeg.

## Tool scope
The scripts require shell access to Python, FFmpeg and Playwright; the optional matte step also needs `rembg`.
They read user-selected media, scene files and optional font files, and write requested frames, mattes and renders. Host permissions govern access; this skill does not grant or enforce them.

## Workflow
1. **Inspect** the video: `ffprobe`, then a contact sheet (`ffmpeg -i in.mp4 -vf "fps=2,scale=270:-1,tile=6x5" sheet%d.jpg`) and look at it: face position, free space, lighting. If captions are already burned in, ask for the clean source.
2. **Transcribe**: `python scripts/transcribe.py in.mp4 > words.json`. Fix names and numbers. Never invent words. For Nepali or Hindi speech, have the user check the text, and change the fonts to ones with Devanagari glyphs.
3. **Plan** beats from the transcript (read `references/style-analysis.md`). Pick ONE preset: `red-burn` or `lime-glow`.
4. **Write scene.json** (schema in `references/scene-schema.md`, copy from `examples/`).
5. Only if text must sit behind the head: `python scripts/matte.py in.mp4 mattes/`.
6. **Check stills** at every beat: `python scripts/render.py scene.json --video in.mp4 --still 2.4 -o s.png`. Look at them. Fix text over eyes or mouth, clipped words, weak contrast.
7. **Render**: `python scripts/render.py scene.json --video in.mp4 [--matte mattes] -o out.mp4`. For offline renders, add `--offline --script-font FONT_PATH` with a licensed local Caveat Brush font file; font binaries are intentionally not bundled.

## Direction rules
- 1 to 4 words per caption, at most 3 lines. Each word appears at its spoken timestamp.
- One hero word per caption (the number, pain or promise). Everything else stays small and white.
- One accent color per video.
- Change something visual every 1.5 to 3 s: punch zoom, cutaway, blur transition, HUD or new layout.
- Cutaways replace footage for 1.5 to 2.5 s, only for concrete nouns. At most about 30% of runtime.
- Text behind head: at most once or twice, with a very large hero word.
- Keep text inside x 70-1010 and y 220-1600 (platform UI covers the rest).
- Use logos and images the user supplies or has rights to (`items[].src`).
