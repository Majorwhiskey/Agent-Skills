# Copyright (c) SSS Defence Technologies Private Limited, Jigani, Bengaluru, India.
# All rights reserved.
#
# This file is the property of SSS Defence Technologies Private Limited.
# Possession or use of it, in whole or in part, is strictly forbidden without a
# written licence from SSS Defence Technologies Private Limited.
"""Speak narration lines with Kokoro-82M (open weights, Apache 2.0), fully offline. Called by narrate.py
--engine kokoro; run it with the venv made by tools/setup_kokoro.sh (~/.cache/hype/kokoro/.venv/bin/python).

  python tools/kokoro_tts.py narration.txt OUTDIR --speaker am_fenrir --pace 0.95 [--redo 03 07]

Kokoro itself ignores "..." and "—", so each line is spoken phrase by phrase and joined with real silence:
"..." = 0.55 s, "—" = 0.40 s. "," gives a breath, "!" lifts it, "?" turns it up.
Male voices: am_fenrir (gravelly trailer), am_onyx, am_michael, am_adam, bm_george, bm_fable, bm_lewis."""
import argparse, os, re
import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro

HOME = os.path.expanduser("~/.cache/hype/kokoro")
GAP = {"...": 0.55, "…": 0.55, "—": 0.40, " - ": 0.40}


def speak(k, text, voice, pace, lang):
    """Phrases split at "..." / "—", spoken separately, joined with GAP seconds of silence."""
    parts = re.split(r"(\.\.\.|…|—| - )", text)
    out, sr = [], 24000
    for p in parts:
        if p in GAP:
            out.append(np.zeros(int(GAP[p] * sr), np.float32))
        elif p.strip(" ,"):
            a, sr = k.create(p.strip(" ,"), voice=voice, speed=pace, lang=lang)
            out.append(a.astype(np.float32))
    return np.concatenate(out), sr


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("script"); ap.add_argument("out")
    ap.add_argument("--speaker", default="am_fenrir")
    ap.add_argument("--pace", type=float, default=0.95)
    ap.add_argument("--redo", nargs="*", default=[])
    a = ap.parse_args()
    k = Kokoro(f"{HOME}/kokoro-v1.0.onnx", f"{HOME}/voices-v1.0.bin")
    lang = "en-gb" if a.speaker.startswith("b") else "en-us"
    os.makedirs(a.out, exist_ok=True)
    for line in open(a.script):
        if "|" not in line or line.lstrip().startswith("#"):
            continue
        nn, text = [s.strip() for s in line.split("|", 1)]
        path = f"{a.out}/{nn}.wav"
        if not os.path.exists(path) or nn in a.redo:
            audio, sr = speak(k, text, a.speaker, a.pace, lang)
            sf.write(path, audio, sr)
        print(path)


if __name__ == "__main__":
    main()
