# Copyright (c) SSS Defence Technologies Private Limited, Jigani, Bengaluru, India.
# All rights reserved.
#
# This file is the property of SSS Defence Technologies Private Limited.
# Possession or use of it, in whole or in part, is strictly forbidden without a
# written licence from SSS Defence Technologies Private Limited.
"""One command per project.

  python3 engine/build.py projects/x --check              story.json problems only (no render)
  python3 engine/build.py projects/x --frames 1,6.2,21    contact sheet of those moments -> out/frames.jpg
  python3 engine/build.py projects/x [--name N]           check, render, mix, loudness report -> out/N_1080p.mp4"""
import argparse, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import spec as SP


def loudness(path, total):
    """Mean level of each second, so a drop, a duck under the voice or a silent gap shows up in numbers."""
    import numpy as np
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vn", "-ac", "1", "-ar", "8000", "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.int16).astype(float) / 32768
    secs = [x[i * 8000:(i + 1) * 8000] for i in range(int(len(x) // 8000))]
    return " ".join(f"{i}s:{10 * np.log10(np.mean(c ** 2) + 1e-10):.0f}" for i, c in enumerate(secs[:int(total) + 1]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project"); ap.add_argument("--check", action="store_true"); ap.add_argument("--frames")
    ap.add_argument("--name"); ap.add_argument("--jobs", type=int)
    a = ap.parse_args()
    sp = SP.load(a.project)
    P = SP.problems(sp)
    print(f"{len(sp['shots'])} shots, {sp['total']:.2f} s, {len(sp.get('narration', []))} voice lines, "
          f"music {os.path.basename(sp['music']['file']) if sp.get('music') else 'none'}")
    for p in P:
        print("PROBLEM:", p)
    if P:
        sys.exit(f"{len(P)} problem(s): fix story.json first")
    print("story.json OK")
    if a.check:
        return
    py = sys.executable
    if a.frames:
        subprocess.run([py, f"{HERE}/render.py", a.project, "--frames", a.frames], check=True); return
    job = ["--jobs", str(a.jobs)] if a.jobs else []
    subprocess.run([py, f"{HERE}/render.py", a.project, *job], check=True)
    name = a.name or os.path.basename(sp["dir"].rstrip("/"))
    subprocess.run([py, f"{HERE}/mix.py", a.project, name], check=True)
    final = f"{sp['dir']}out/{name}_1080p.mp4"
    dur = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", final],
                         capture_output=True, text=True).stdout.strip()
    print(f"{final}  {float(dur):.2f} s  {os.path.getsize(final) / 1e6:.0f} MB")
    print("loudness dB per second:", loudness(final, sp["total"]))


if __name__ == "__main__":
    main()
