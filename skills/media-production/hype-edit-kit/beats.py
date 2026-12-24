# Copyright (c) SSS Defence Technologies Private Limited, Jigani, Bengaluru, India.
# All rights reserved.
#
# This file is the property of SSS Defence Technologies Private Limited.
# Possession or use of it, in whole or in part, is strictly forbidden without a
# written licence from SSS Defence Technologies Private Limited.
"""Find where to cut: per-second loudness, strong low hits and the beat period of a music file.
usage: python3 beats.py music/track.mp3"""
import subprocess, sys
import numpy as np

raw = subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-ac", "1", "-ar", "22050", "-f", "s16le", "-"],
                     capture_output=True, check=True).stdout
x = np.frombuffer(raw, np.int16).astype(float) / 32768; sr = 22050; h = 512; n = len(x) // h
e = np.array([np.sqrt((x[i * h:(i + 1) * h] ** 2).mean()) for i in range(n)]); db = 20 * np.log10(e + 1e-9)
print(f"length {len(x) / sr:.2f} s   (a drop of 10+ dB = a break; the hit after it is where the payoff goes)")
for s in range(int(len(x) / sr)):
    a, b = int(s * sr / h), int((s + 1) * sr / h)
    print(f"{s:3d}s {db[a:b].mean():6.1f} dB", end="  |" if s % 6 != 5 else "\n")
X = np.abs(np.array([np.fft.rfft(x[i * h:i * h + 1024] * np.hanning(1024)) for i in range(n - 2)]))
fl = np.maximum(0, np.diff(X[:, :40], axis=0)).sum(1); thr = np.percentile(fl, 97)
on = [i * h / sr for i in range(1, len(fl) - 1) if fl[i] > thr and fl[i] >= fl[i - 1] and fl[i] >= fl[i + 1]]
print("\nstrong low hits (s):", " ".join(f"{t:.2f}" for t in on))
f = fl - fl.mean(); ac = np.correlate(f, f, "full")[len(f) - 1:]; lags = np.arange(len(ac)) * h / sr
m = (lags > 0.3) & (lags < 1.5); beat = lags[m][np.argmax(ac[m])]
print(f"beat {beat:.3f} s  ->  2 beats {2 * beat:.2f} s, bar {4 * beat:.2f} s, 2 bars {8 * beat:.2f} s")
