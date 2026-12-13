#!/usr/bin/env python3
"""Person cut-outs for text-behind-head: python matte.py talk.mp4 mattes/   (pip install "rembg[cpu]")"""
import pathlib, subprocess, sys, tempfile
from rembg import new_session, remove
src, out = sys.argv[1], pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
with tempfile.TemporaryDirectory() as td:
    subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-vf",
        "fps=30,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920", f"{td}/%05d.png"], check=True)
    sess = new_session("u2net_human_seg")
    for f in sorted(pathlib.Path(td).glob("*.png")):
        (out / f.name).write_bytes(remove(f.read_bytes(), session=sess))
