# Copyright (c) SSS Defence Technologies Private Limited, Jigani, Bengaluru, India.
# All rights reserved.
#
# This file is the property of SSS Defence Technologies Private Limited.
# Possession or use of it, in whole or in part, is strictly forbidden without a
# written licence from SSS Defence Technologies Private Limited.
"""Video helpers for the footage agent.

  python3 tools/clip.py cut  IN.mp4 START DUR OUT.mp4 [WxH]  -> H.264, 1920x1080 by default (fill + centre crop), 30 fps, no audio
  python3 tools/clip.py look IN.mp4 SHEET.jpg [N]       -> N frames spread over the video, timestamps on each
  python3 tools/clip.py sheet DIR SHEET.jpg             -> every .jpg/.png/.mp4 in DIR on one sheet, names on each"""
import glob, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw


def dur(path):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                                capture_output=True, text=True).stdout.strip() or 0)


def grab(path, t, out):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", path, "-frames:v", "1", "-vf", "scale=400:-2", out])


def board(items, out, cols=5):
    """items: [(image path, label)] -> one sheet, 400 px cells."""
    rows = -(-len(items) // cols)
    s = Image.new("RGB", (cols * 400, rows * 240)); d = ImageDraw.Draw(s)
    for n, (p, lab) in enumerate(items):
        try:
            im = Image.open(p).convert("RGB"); im.thumbnail((400, 230))
            s.paste(im, ((n % cols) * 400, (n // cols) * 240))
        except OSError:
            pass
        d.text(((n % cols) * 400 + 5, (n // cols) * 240 + 4), lab, fill=(255, 255, 0))
    s.save(out, quality=85); print(out)


def main():
    a = sys.argv[1:]
    if a[0] == "cut":
        src, start, d, out = a[1], float(a[2]), float(a[3]), a[4]
        w, h = (a[5] if len(a) > 5 else "1920x1080").split("x")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(start), "-t", str(d), "-i", src, "-an", "-vf",
                        f"scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},fps=30",
                        "-c:v", "libx264", "-crf", "18", "-preset", "medium", out], check=True)
        print(out, f"{dur(out):.2f} s")
    elif a[0] == "look":
        n = int(a[3]) if len(a) > 3 else 10; D = dur(a[1]); tmp = tempfile.mkdtemp()
        items = []
        for k in range(n):
            t = D * (k + 0.5) / n; p = f"{tmp}/{k}.jpg"; grab(a[1], t, p); items.append((p, f"{t:.1f} s"))
        board(items, a[2])
    elif a[0] == "sheet":
        tmp = tempfile.mkdtemp(); items = []
        for f in sorted(glob.glob(os.path.join(a[1], "*"))):
            if f.lower().endswith((".jpg", ".jpeg", ".png")):
                items.append((f, os.path.basename(f)))
            elif f.lower().endswith((".mp4", ".mov", ".webm")):
                p = f"{tmp}/{os.path.basename(f)}.jpg"; grab(f, min(2.0, dur(f) / 2), p)
                items.append((p, f"{os.path.basename(f)} {dur(f):.1f}s"))
        board(items, a[2])
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
