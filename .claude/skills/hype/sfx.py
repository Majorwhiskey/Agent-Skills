# Copyright (c) SSS Defence Technologies Private Limited, Jigani, Bengaluru, India.
# All rights reserved.
#
# This file is the property of SSS Defence Technologies Private Limited.
# Possession or use of it, in whole or in part, is strictly forbidden without a
# written licence from SSS Defence Technologies Private Limited.
"""Sound effects track generated from the storyboard: a tick per typed character, a whoosh
into every picture shot, sub hits where HITS says. Writes out/sfx.wav. Nothing downloaded."""
import sys, wave, importlib
import numpy as np

sb = importlib.import_module(sys.argv[1] if len(sys.argv) > 1 else "storyboard")
HITS = getattr(sb, "HITS", [3.2, 29.1])          # big sub booms (music drops)
WHOOSH = getattr(sb, "WHOOSH", [28.6, 36.2])      # extra whooshes (into flashes)
sr = 48000; N = int(sb.TOTAL * sr); y = np.zeros(N); rng = np.random.default_rng(3)


def add(t, s):
    i = int(t * sr); j = min(N, i + len(s))
    if i < N: y[max(0, i):j] += s[max(0, -i):j - i]


def tick():
    n = int(0.012 * sr); return rng.normal(0, 1, n) * np.exp(-np.arange(n) / (0.0025 * sr)) * 0.18


def boom(dur=1.6, f0=55):
    t = np.arange(int(dur * sr)) / sr; f = f0 * np.exp(-t * 1.5) + 30
    return np.sin(2 * np.pi * np.cumsum(f) / sr) * np.exp(-t * 2.2) * 0.9


def whoosh(dur=0.5):
    n = int(dur * sr); x = np.convolve(rng.normal(0, 1, n), np.ones(40) / 40, "same")
    return x * np.hanning(n) * 0.5


for t0, t1, k, a in sb.S:
    if k == "type":
        n = len("\n".join(a["lines"]))
        for c in range(n): add(t0 + (c + 1) / n * 0.7 * (t1 - t0), tick())
    if k in ("still", "word", "vid", "sky", "card") and t1 - t0 > 0.5: add(t0 - 0.05, whoosh(0.25) * 0.5)
for t, path, gain in getattr(sb, "AUDIO", []):
    import subprocess
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(sr), "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    add(t, np.frombuffer(raw, np.int16).astype(float) / 32768 * gain)
for t in HITS: add(t, boom())
for t in WHOOSH: add(t, whoosh(0.5))
# Narration goes to its own track (out/narr.wav) so make.sh can duck the music under it.
v = np.zeros(N)
for t, path, gain in getattr(sb, "NARRATION", []):
    import subprocess
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(sr), "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    z = np.frombuffer(raw, np.int16).astype(float) / 32768 * gain
    i = int(t * sr); j = min(N, i + len(z)); v[i:j] += z[:j - i]
w = wave.open(sb.HY + "out/narr.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
w.writeframes((np.clip(v, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
y = np.clip(y, -1, 1)
w = wave.open(sb.HY + "out/sfx.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
w.writeframes((y * 32767).astype(np.int16).tobytes()); w.close()
print("wrote out/sfx.wav")
