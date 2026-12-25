# Copyright (c) SSS Defence Technologies Private Limited, Jigani, Bengaluru, India.
# All rights reserved.
#
# This file is the property of SSS Defence Technologies Private Limited.
# Possession or use of it, in whole or in part, is strictly forbidden without a
# written licence from SSS Defence Technologies Private Limited.
"""Draw a project's frames from its story.json.

  python3 engine/render.py projects/x                      -> projects/x/out/video_only.mp4 (parallel segments)
  python3 engine/render.py projects/x --frames 1.0,6.2,21  -> projects/x/out/frames.jpg (contact sheet)
  python3 engine/render.py projects/x --jobs 3             -> segments rendered side by side (default: cores - 1)"""
import argparse, glob, json, os, subprocess, sys, tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
for _a in sys.argv[1:]:   # the frame size must be known before fx is imported
    if os.path.isfile(os.path.join(_a, "story.json")):
        _sz = json.load(open(os.path.join(_a, "story.json"))).get("size", [1920, 1080])
        os.environ["HYPE_SIZE"] = f"{_sz[0]}x{_sz[1]}"; break
import fx
from fx import W, H, FPS
import spec as SP

FLICKER = sorted(glob.glob(SP.KIT + "fonts/flicker/*")) + [SP.KIT + f"fonts/SFMono-{w}.otf" for w in ("Light", "Bold")]
_img, _ff, _clip = {}, {}, {}


def still(path):
    if path not in _img:
        if len(_img) > 24:
            _img.clear()
        _img[path] = Image.open(path).convert("RGB")
    return _img[path]


def frame_of(i, s, src, tt):
    """A still with a slow push-in, or the video frame at this moment (opened where the shot is entered)."""
    u = (tt - s["t0"]) / (s["t1"] - s["t0"])
    if isinstance(src, str):
        return fx.cover(still(src), zoom=s.get("zoom", 1.0) * (1.04 + 0.06 * u), cx=s.get("cx", .5), cy=s.get("cy", .5))
    if i not in _clip:
        for c in _clip.values():
            c.close()
        _clip.clear()
        _clip[i] = fx.Clip(src["video"], src["ss"] + (tt - s["t0"]), src["crop"])
    return _clip[i].next()


def grade(rgb, s, sp):
    g = s.get("grade", "tint")
    if g == "natural":
        return 255 - rgb if s.get("neg") else rgb
    gray = fx.to_gray(rgb)
    if s.get("neg"):
        gray = 255 - gray
    tone = sp["vivid"][s.get("vivid_i", 0) % len(sp["vivid"])] if g == "vivid" else (g if isinstance(g, list) else sp["tint"])
    return fx.duotone(np.clip((gray - 128) * 1.15 + 128, 0, 255), tuple(tone[0]), tuple(tone[1]))


def porthole(img):
    yy, xx = np.ogrid[:H, :W]
    r = np.sqrt((xx - W / 2) ** 2 + (yy - H / 2) ** 2)
    return img * np.clip((min(W, H) * 0.47 - r) / 18, 0, 1)[..., None]


def words(img, ws, u, size):
    for text, x, y, at in ws:
        if u >= at:
            layer, _, _ = fx.text_layer([text], size=size, y0=int(y * H - size / 2), x=None)
            img = fx.over(img, np.roll(layer, int((x - 0.5) * W), axis=1), alpha=min(1, (u - at) * 8))
    return img


def type_frame(s, u):
    full = "\n".join(s["lines"]); shown = full[:int(min(1, u / 0.7) * len(full))]
    layer, ex, ey = fx.text_layer(shown.split("\n"), size=s.get("size", 52))
    out = fx.glow_dot(fx.black(), ex + 22 if shown else W / 2, ey if shown else H / 2 - 30, r=6)
    out = fx.over(out, layer)
    if s.get("sub"):
        sub, _, _ = fx.text_layer([s["sub"]], size=26, fill=(150, 150, 150), y0=H - 150)
        out = fx.over(out, sub)
    return out


def fit(word, size, path, frac=0.86):
    """Largest size up to `size` at which `word` spans at most `frac` of the frame width."""
    f = ImageFont.truetype(path, size); w = f.getlength(word)
    return size if w <= frac * W else max(12, int(size * frac * W / w))


def reveal(ti, s, u, sp):
    """The word in a new typeface every 3 frames on alternating backgrounds, settling on SF Mono Heavy."""
    k, settle = ti // 3, u > s.get("settle", 0.72)
    path = SP.KIT + "fonts/SFMono-Heavy.otf" if settle else FLICKER[(k * 7) % len(FLICKER)]
    style = 0 if settle else k % 4
    g = 255 - fx.to_gray(fx.cover(still(s["src"]), 1.0 + .05 * u, cy=.4)) if s.get("src") else np.zeros((H, W), np.float32) + 128
    viv = sp["vivid"][k % len(sp["vivid"])]
    bg = [fx.duotone(g, (30, 30, 30), (235, 235, 235)), fx.black(), np.zeros((H, W, 3), np.float32) + 240,
          fx.duotone(g, tuple(viv[0]), tuple(viv[1]))][style]
    ink = (15, 15, 15) if style in (0, 2) else (245, 245, 245)
    size = fit(s["word"], s.get("size", 300) if settle else [260, 340, 300, 380][k % 4], path)
    if (path, size) not in _ff:
        _ff[(path, size)] = ImageFont.truetype(path, size)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = d.textbbox((0, 0), s["word"], font=_ff[(path, size)])
    d.text(((W - (x1 - x0)) / 2 - x0, (H - (y1 - y0)) / 2 - y0), s["word"], font=_ff[(path, size)], fill=ink + (255,))
    return fx.over(bg, np.asarray(im, np.float32))


def end_card(s, u):
    out, can = fx.black(), Image.new("RGBA", (W, H), (0, 0, 0, 0))
    logos = [Image.open(p).convert("RGBA") for p in s.get("logos", [])]
    y = int(H * (0.26 if len(logos) > 1 else 0.35))
    for n, lg in enumerate(logos):
        lg.thumbnail((int(W * 0.43), int(H * 0.24)) if n == 0 else (int(W * 0.29), int(H * 0.185)))
        can.paste(lg, ((W - lg.width) // 2, y), lg); y += lg.height + int(H * 0.11)
    fade = min(1, u * 4) * min(1, (1 - u) * 5)
    out = fx.over(out, np.asarray(can, np.float32), alpha=fade)
    if s.get("tagline"):
        layer, _, _ = fx.text_layer([s["tagline"]], size=30, fill=(170, 170, 170), y0=int(H * 0.815))
        out = fx.over(out, layer, alpha=fade)
    return out


def render(sp, ti):
    fx.FAMILY = sp.get("font", "sfmono")
    tt = min(ti / FPS, sp["total"] - 1e-6)
    i = next(n for n, s in enumerate(sp["shots"]) if s["t0"] <= tt < s["t1"])
    s = sp["shots"][i]; k = s["kind"]
    u = (tt - s["t0"]) / (s["t1"] - s["t0"])
    if k in ("shot", "caption", "giant"):
        out = grade(frame_of(i, s, s["src"], tt), s, sp) if s.get("src") else fx.black()
        if s.get("port"):
            out = porthole(out)
        if k == "caption":
            out = fx.caption(out, s.get("year", ""), s.get("text", ""))
        if k == "giant":
            out = fx.giant(out, s["word"], tuple(s.get("fill", [250, 250, 250])),
                           size=fit(s["word"], s.get("size", 360), fx.font_path("Black")))
        out = fx.chroma(out, s.get("ch", 3 if u < 0.12 else 0))
    elif k == "split":
        l = grade(fx.cover(still(s["a"]), 1.1 + .05 * u), s, sp)
        r = grade(fx.cover(still(s["b"]), 1.1 + .05 * u), {"grade": s.get("grade_b", [[30, 14, 0], [255, 200, 140]])}, sp)
        out = np.concatenate([l[:, W // 4:W // 4 + W // 2], r[:, W // 4:W // 4 + W // 2]], axis=1)
    elif k == "type":
        out = type_frame(s, u)
    elif k == "reveal":
        out = reveal(ti, s, u, sp)
    elif k == "end":
        out = end_card(s, u)
    else:
        out = fx.black()
    if s.get("words"):
        out = words(out, s["words"], u, s.get("word_size", 34))
    if k not in ("end", "type") and s.get("vignette", True):
        out = fx.vignette(out)
    return np.clip(fx.grain(out, sp["grain"]), 0, 255).astype(np.uint8)


def encode(sp, n0, n1, path):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", path],
                         stdin=subprocess.PIPE)
    for ti in range(n0, n1):
        p.stdin.write(render(sp, ti).tobytes())
    p.stdin.close()
    if p.wait():
        sys.exit(f"ffmpeg failed on {path}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project"); ap.add_argument("--frames"); ap.add_argument("--jobs", type=int, default=max(1, (os.cpu_count() or 2) - 1))
    ap.add_argument("--seg", nargs=3, help=argparse.SUPPRESS)
    a = ap.parse_args()
    sp = SP.load(a.project); out = sp["dir"] + "out/"; os.makedirs(out, exist_ok=True)
    if a.seg:
        return encode(sp, int(a.seg[0]), int(a.seg[1]), a.seg[2])
    if a.frames:
        ts = [float(x) for x in a.frames.split(",")]
        cw, chh = (480, 480 * H // W) if W >= H else (270 * W // H, 270)   # cells keep the frame's shape
        cols = min(6 if W >= H else 10, len(ts)); rows = -(-len(ts) // cols)
        sheet = Image.new("RGB", (cols * cw, rows * chh)); d = ImageDraw.Draw(sheet)
        for n, t in enumerate(ts):
            _clip.clear()
            sheet.paste(Image.fromarray(render(sp, int(t * FPS))).resize((cw, chh)), ((n % cols) * cw, (n // cols) * chh))
            d.text(((n % cols) * cw + 6, (n // cols) * chh + 4), f"{t:.2f} s", fill=(255, 255, 0))
        sheet.save(out + "frames.jpg", quality=85); print(out + "frames.jpg"); return
    N = int(round(sp["total"] * FPS)); cuts = [N * j // a.jobs for j in range(a.jobs + 1)]
    tmp = tempfile.mkdtemp(dir=out)
    procs = [subprocess.Popen([sys.executable, __file__, a.project, "--seg", str(cuts[j]), str(cuts[j + 1]), f"{tmp}/s{j}.mp4"],
                              stderr=subprocess.DEVNULL) for j in range(a.jobs)]
    if any(p.wait() for p in procs):
        sys.exit("a render segment failed; run with --jobs 1 to see why")
    open(f"{tmp}/list.txt", "w").write("".join(f"file 's{j}.mp4'\n" for j in range(a.jobs)))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{tmp}/list.txt", "-c", "copy",
                    out + "video_only.mp4"], check=True)
    for f in glob.glob(tmp + "/*"):
        os.remove(f)
    os.rmdir(tmp)
    print(out + "video_only.mp4")


if __name__ == "__main__":
    main()
