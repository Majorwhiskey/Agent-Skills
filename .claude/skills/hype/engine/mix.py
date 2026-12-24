# Copyright (c) SSS Defence Technologies Private Limited, Jigani, Bengaluru, India.
# All rights reserved.
#
# This file is the property of SSS Defence Technologies Private Limited.
# Possession or use of it, in whole or in part, is strictly forbidden without a
# written licence from SSS Defence Technologies Private Limited.
"""Sound for a project: generated effects (a tick per typed character, a whoosh into every shot of
0.5 s or more, sub booms at "hits", extra whooshes at "whoosh"), the "audio" clips, the "narration"
on its own track, and the music ducked about 9 dB under the narration. Muxes onto out/video_only.mp4.

  python3 engine/mix.py projects/x [name]   -> projects/x/out/<name>_1080p.mp4"""
import os, subprocess, sys, wave
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import spec as SP

SR = 48000
rng = np.random.default_rng(3)


def load_wav(path, gain):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(float) / 32768 * gain


def place(y, t, s):
    i = int(t * SR); j = min(len(y), i + len(s))
    if 0 <= i < len(y):
        y[i:j] += s[:j - i]


def tick():
    n = int(0.012 * SR); return rng.normal(0, 1, n) * np.exp(-np.arange(n) / (0.0025 * SR)) * 0.18


def boom(dur=1.6, f0=55):
    t = np.arange(int(dur * SR)) / SR; f = f0 * np.exp(-t * 1.5) + 30
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.2) * 0.9


def whoosh(dur=0.5):
    n = int(dur * SR); x = np.convolve(rng.normal(0, 1, n), np.ones(40) / 40, "same")
    return x * np.hanning(n) * 0.5


def write(path, y):
    w = wave.open(path, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()


def main():
    sp = SP.load(sys.argv[1]); name = sys.argv[2] if len(sys.argv) > 2 else os.path.basename(sp["dir"].rstrip("/"))
    out = sp["dir"] + "out/"; T = sp["total"]; N = int(T * SR)
    fxs, narr = np.zeros(N), np.zeros(N)
    for s in sp["shots"]:
        if s["kind"] == "type":
            n = len("\n".join(s["lines"]))
            for c in range(n):
                place(fxs, s["t0"] + (c + 1) / n * 0.7 * (s["t1"] - s["t0"]), tick())
        elif s["kind"] in ("shot", "caption", "giant", "split") and s["t1"] - s["t0"] >= 0.5 and s.get("whoosh", True):
            place(fxs, max(0, s["t0"] - 0.05), whoosh(0.25) * 0.5)
    for a in sp.get("audio", []):
        place(fxs, a["t"], load_wav(a["file"], a["gain"]))
    for t in sp.get("hits", []):
        place(fxs, t, boom())
    for t in sp.get("whoosh", []):
        place(fxs, t, whoosh(0.5))
    for a in sp.get("narration", []):
        place(narr, a["t"], load_wav(a["file"], a["gain"]))
    write(out + "sfx.wav", fxs); write(out + "narr.wav", narr)
    m = sp.get("music"); fade = max(0, T - 2.5); final = f"{out}{name}_1080p.mp4"
    if m:
        ins = ["-i", out + "video_only.mp4", "-i", m["file"], "-i", out + "sfx.wav", "-i", out + "narr.wav"]
        graph = (f"[1:a]atrim={m['start']}:{m['start'] + T},asetpts=PTS-STARTPTS,aresample=48000,volume={m['gain']},"
                 f"afade=t=out:st={fade}:d=2.5[m0];[3:a]aresample=48000,asplit=2[v1][v2];"
                 f"[m0][v1]sidechaincompress=threshold=0.02:ratio=6:attack=40:release=400[m];"
                 f"[2:a]aresample=48000,volume=0.8[s];[m][s][v2]amix=inputs=3:normalize=0,alimiter=limit=0.95[a]")
    else:
        ins = ["-i", out + "video_only.mp4", "-i", out + "sfx.wav", "-i", out + "narr.wav"]
        graph = "[1:a][2:a]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]"
    subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", graph, "-map", "0:v", "-map", "[a]",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-shortest", final], check=True)
    print(final)


if __name__ == "__main__":
    main()
