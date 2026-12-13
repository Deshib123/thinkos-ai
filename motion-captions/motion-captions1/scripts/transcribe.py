#!/usr/bin/env python3
"""Word timestamps: python transcribe.py talk.mp4 > words.json   (pip install faster-whisper)"""
import json, sys
from faster_whisper import WhisperModel
segments, _ = WhisperModel("small", compute_type="int8").transcribe(sys.argv[1], word_timestamps=True)
print(json.dumps([{"t": w.word.strip(), "at": round(w.start, 2), "end": round(w.end, 2)}
                  for s in segments for w in s.words], ensure_ascii=False, indent=1))
