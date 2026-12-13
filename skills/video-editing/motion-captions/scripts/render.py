#!/usr/bin/env python3
"""scene.json -> MP4.  python render.py scene.json -o out.mp4 [--video talk.mp4] [--matte dir] [--still 1.5]"""
import argparse, json, math, pathlib, subprocess, sys, tempfile
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
ap = argparse.ArgumentParser()
ap.add_argument("scene"); ap.add_argument("-o", "--out", default="out.mp4")
ap.add_argument("--video"); ap.add_argument("--matte"); ap.add_argument("--still", type=float)
ap.add_argument("--script-font", type=pathlib.Path, help="Local Caveat Brush font file for offline use")
ap.add_argument("--offline", action="store_true", help="Block HTTP and HTTPS requests in the browser")
a = ap.parse_args()
base = pathlib.Path(a.scene).resolve().parent
S = json.loads(pathlib.Path(a.scene).read_text())
fps = S.get("fps", 30)
valid_fps = (
    not isinstance(fps, bool)
    and isinstance(fps, (int, float))
    and fps > 0
    and (not isinstance(fps, float) or math.isfinite(fps))
)
if not valid_fps:
    ap.error("scene fps must be a positive, finite number")
if a.script_font is not None:
    a.script_font = a.script_font.resolve()
    if not a.script_font.is_file():
        ap.error("script font must be an existing file")
if a.offline and a.script_font is None:
    ap.error("--offline requires --script-font to preserve Caveat Brush")
for c in S.get("cutaways", []):
    for it in c.get("items", []):
        if it.get("src"): it["src"] = (base / it["src"]).resolve().as_uri()

def run(*cmd):
    subprocess.run([str(c) for c in cmd], check=True, shell=False)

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
    blocked_requests = []
    # page lives in a file:// URL so it can load local frames
    with sync_playwright() as p:
        br = p.chromium.launch(args=["--allow-file-access-from-files"])
        pg = br.new_page(viewport={"width": 1080, "height": 1920})
        if a.offline:
            def block_network(route):
                if route.request.url.startswith(("http://", "https://")):
                    blocked_requests.append(route.request.url)
                    route.abort()
                else:
                    route.continue_()
            pg.route("**/*", block_network)
        pg.goto((ROOT / "engine/engine.html").as_uri())
        if a.script_font is not None:
            pg.add_style_tag(content=(
                "@font-face{font-family:'Caveat Brush Local';"
                f"src:url('{a.script_font.as_uri()}') format('truetype');"
                "font-style:normal;font-weight:400}"
            ))
        pg.evaluate("s => setup(s)", S)
        script_font_family = "Caveat Brush Local" if a.script_font is not None else "Caveat Brush"
        script_font_loaded = pg.evaluate("""async family => {
            await document.fonts.load('800 80px Inter');
            const faces = await document.fonts.load('400 80px ' + JSON.stringify(family), 'Business');
            await document.fonts.ready;
            return faces.length;
        }""", script_font_family)
        if a.script_font is not None and not script_font_loaded:
            br.close()
            raise RuntimeError("The supplied Caveat Brush font could not be loaded.")
        if not script_font_loaded:
            print("Caveat Brush is unavailable; browser fallback will be used.", file=sys.stderr)
        for i in frames:
            plate = plates[min(i, len(plates) - 1)].as_uri() if plates else None
            matte = mattes[min(i, len(mattes) - 1)].as_uri() if mattes else None
            pg.evaluate("a => seek(...a)", [i / fps, plate, matte])
            if a.still is not None:
                pg.screenshot(path=a.out); br.close()
                if a.offline:
                    print(f"offline: blocked {len(blocked_requests)} network requests")
                if a.script_font is not None:
                    print("script font loaded: Caveat Brush")
                raise SystemExit(f"still -> {a.out}")
            pg.screenshot(path=str(td / f"f{i:05d}.jpg"), type="jpeg", quality=93)
        br.close()
    if a.offline:
        print(f"offline: blocked {len(blocked_requests)} network requests")
    if a.script_font is not None:
        print("script font loaded: Caveat Brush")
    cmd = ["ffmpeg", "-y", "-v", "error", "-framerate", fps, "-i", td / "f%05d.jpg"]
    if a.video: cmd += ["-i", a.video, "-map", "0:v", "-map", "1:a?", "-c:a", "aac", "-shortest"]
    run(*cmd, "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", a.out)
print("done ->", a.out)
