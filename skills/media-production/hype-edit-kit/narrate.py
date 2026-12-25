# Copyright (c) SSS Defence Technologies Private Limited, Jigani, Bengaluru, India.
# All rights reserved.
#
# This file is the property of SSS Defence Technologies Private Limited.
# Possession or use of it, in whole or in part, is strictly forbidden without a
# written licence from SSS Defence Technologies Private Limited.
"""Speak narration lines with Sarvam TTS (Indian English; default speaker girish_en_documentary, a deep
documentary voice) or Kokoro (offline, natural; default am_fenrir, a gravelly trailer voice).

usage: python3 narrate.py story_b/narration.txt story_b/vo [--engine auto|sarvam|kokoro] [--speaker ...]
  --engine auto (default) uses Sarvam when ~/.config/sarvam/key exists, else Kokoro (tools/setup_kokoro.sh).
  narration.txt: one line per take, "NN | text". Writes vo/NN.wav (48 kHz) and prints each
  take's spoken length so the storyboard can place it. Existing takes are kept unless --redo NN.
The API key is read from ~/.config/sarvam/key and never printed."""
import argparse, base64, json, os, subprocess, sys, urllib.error, urllib.request
import numpy as np

URL = "https://api.sarvam.ai/text-to-speech"


def speak(key, text, a):
    body = {"text": text, "language_code": "en-IN", "model": a.model, "speaker": a.speaker,
            "pace": a.pace, "speech_sample_rate": 48000}
    req = urllib.request.Request(URL, data=json.dumps(body).encode(), method="POST",
                                 headers={"api-subscription-key": key, "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return base64.b64decode(json.load(r)["audios"][0])
    except urllib.error.HTTPError as e:
        sys.exit(f"HTTP {e.code} for {text!r}: {e.read().decode(errors='replace')[:300]}")


def spoken_len(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", "48000", "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    x = np.abs(np.frombuffer(raw, np.int16).astype(float)) / 32768
    on = np.where(x > 10 ** (-40 / 20))[0]
    return (on[0] / 48000, on[-1] / 48000) if len(on) else (0, 0)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("script"); ap.add_argument("out")
    ap.add_argument("--engine", default="auto", choices=["auto", "sarvam", "kokoro"])
    ap.add_argument("--speaker")
    ap.add_argument("--model", default="bulbul:v4-flash")
    ap.add_argument("--pace", type=float, default=1.0)
    ap.add_argument("--redo", nargs="*", default=[])
    a = ap.parse_args()
    keyfile = os.path.expanduser("~/.config/sarvam/key")
    if a.engine == "kokoro" or (a.engine == "auto" and not os.path.exists(keyfile)):
        py = os.path.expanduser("~/.cache/hype/kokoro/.venv/bin/python")
        if not os.path.exists(py):
            sys.exit("Kokoro is not set up: run tools/setup_kokoro.sh (or put a Sarvam key in ~/.config/sarvam/key)")
        tool = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tools", "kokoro_tts.py")
        subprocess.run([py, "-I", tool, a.script, a.out, "--speaker", a.speaker or "am_fenrir",
                        "--pace", str(a.pace), "--redo", *a.redo], check=True, stdout=subprocess.DEVNULL)
        a.redo = []
        key = None
    else:
        key = open(keyfile).read().strip()
        a.speaker = a.speaker or "girish_en_documentary"
    os.makedirs(a.out, exist_ok=True)
    for line in open(a.script):
        if "|" not in line or line.lstrip().startswith("#"):
            continue
        nn, text = [s.strip() for s in line.split("|", 1)]
        path = f"{a.out}/{nn}.wav"
        if not os.path.exists(path) or nn in a.redo:
            open(path, "wb").write(speak(key, text, a))
        t0, t1 = spoken_len(path)
        print(f"{nn}  {t1 - t0:5.2f} s spoken (starts {t0:.2f} s into the file)  {text}")


if __name__ == "__main__":
    main()
