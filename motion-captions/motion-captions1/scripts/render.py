#!/usr/bin/env python3
"""scene.json -> MP4.  python render.py scene.json -o out.mp4 [--video talk.mp4] [--matte dir] [--still 1.5]"""
import argparse, json, pathlib, subprocess, tempfile
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
ap = argparse.ArgumentParser()
ap.add_argument("scene"); ap.add_argument("-o", "--out", default="out.mp4")
ap.add_argument("--video"); ap.add_argument("--matte"); ap.add_argument("--still", type=float)
a = ap.parse_args()
base = pathlib.Path(a.scene).resolve().parent
S = json.loads(pathlib.Path(a.scene).read_text())
fps = S.get("fps", 30)
for c in S.get("cutaways", []):
    for it in c.get("items", []):
        if it.get("src"): it["src"] = (base / it["src"]).resolve().as_uri()

def run(*cmd): subprocess.run([str(c) for c in cmd], check=True)

with tempfile.TemporaryDirectory() as td:
    td = pathlib.Path(td)
    plates = []
    if a.video:
        run("ffmpeg", "-v", "error", "-i", a.video, "-vf",
            f"fps={fps},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920", "-q:v", "2", td / "p%05d.jpg")
        plates = sorted(td.glob("p*.jpg"))
    mattes = sorted(pathlib.Path(a.matte).resolve().glob("*.png")) if a.matte else []
    total = len(plates) or round(S["duration"] * fps)
    frames = [round(a.still * fps)] if a.still is not None else range(total)
    # page lives in a file:// URL so it can load local frames
    with sync_playwright() as p:
        br = p.chromium.launch(args=["--allow-file-access-from-files"])
        pg = br.new_page(viewport={"width": 1080, "height": 1920})
        pg.goto((ROOT / "engine/engine.html").as_uri())
        pg.evaluate("s => setup(s)", S)
        pg.evaluate("""async () => { await document.fonts.load('800 80px Inter');
            await document.fonts.load("80px 'CB'");
            await document.fonts.load("80px 'IS'"); await document.fonts.load("900 80px 'MB'"); await document.fonts.ready }""")
        for i in frames:
            plate = plates[min(i, len(plates) - 1)].as_uri() if plates else None
            matte = mattes[min(i, len(mattes) - 1)].as_uri() if mattes else None
            pg.evaluate("a => seek(...a)", [i / fps, plate, matte])
            if a.still is not None:
                pg.screenshot(path=a.out); br.close(); raise SystemExit(f"still -> {a.out}")
            pg.screenshot(path=str(td / f"f{i:05d}.jpg"), type="jpeg", quality=93)
        br.close()
    cmd = ["ffmpeg", "-y", "-v", "error", "-framerate", fps, "-i", td / "f%05d.jpg"]
    if a.video: cmd += ["-i", a.video, "-map", "0:v", "-map", "1:a?", "-c:a", "aac", "-shortest"]
    run(*cmd, "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", a.out)
print("done ->", a.out)
