# Copyright (c) SSS Defence Technologies Private Limited, Jigani, Bengaluru, India.
# All rights reserved.
#
# This file is the property of SSS Defence Technologies Private Limited.
# Possession or use of it, in whole or in part, is strictly forbidden without a
# written licence from SSS Defence Technologies Private Limited.
"""Frame helpers for the hype edit kit: text, tints, grain, glow, clip readers.
Frame size comes from HYPE_SIZE ("1920x1080" default; the engine sets it from story.json's "size")."""
import os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = (int(v) for v in os.environ.get("HYPE_SIZE", "1920x1080").split("x"))
FPS = 30
FD = os.path.dirname(os.path.abspath(__file__)) + "/fonts/"
SF = {"Light": "Light", "Regular": "Regular", "Medium": "Medium", "Bold": "Bold", "Black": "Heavy"}
MONT = {"Light": "Light", "Regular": "Regular", "Medium": "Medium", "Bold": "Bold", "Black": "Black"}
FAMILY = "sfmono"   # set from story.json "font": "sfmono" (default) or "montserrat" (clean sans, OFL)
_fc = {}


def font_path(weight="Regular"):
    if FAMILY == "montserrat":
        return f"{FD}montserrat/Montserrat-{MONT[weight]}.ttf"
    return f"{FD}SFMono-{SF[weight]}.otf"


def font(size, weight="Regular"):
    """SF Mono (company font) or Montserrat from fonts/; falls back to Noto Sans Mono if it is missing."""
    k = (FAMILY, size, weight)
    if k not in _fc:
        try:
            _fc[k] = ImageFont.truetype(font_path(weight), size)
        except OSError:
            _fc[k] = ImageFont.truetype(f"/usr/share/fonts/truetype/noto/NotoSansMono-{weight}.ttf", size)
    return _fc[k]


def black():
    return np.zeros((H, W, 3), np.float32)


def glow_dot(img, x, y, r=7, halo=260, strength=1.0):
    yy, xx = np.ogrid[:H, :W]
    d2 = (xx - x) ** 2 + (yy - y) ** 2
    g = np.exp(-d2 / (2 * halo ** 2)) * 0.10 + np.exp(-d2 / (2 * (r * 3) ** 2)) * 0.6
    core = np.clip((r - np.sqrt(d2)) / 2 + 0.5, 0, 1)
    v = np.clip(g + core, 0, 1) * strength
    return np.maximum(img, v[..., None] * 255)


def text_layer(lines, size=46, weight="Regular", fill=(235, 235, 235), y0=None, gap=1.35, x=None):
    """Return (rgba ndarray, last-char end x, y of last line centre)."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = font(size, weight)
    hgt = int(size * gap)
    y = y0 if y0 is not None else H // 2 - hgt * len(lines) // 2
    ex, ey = W // 2, y
    for ln in lines:
        w = d.textlength(ln, font=f)
        lx = (W - w) / 2 if x is None else x
        d.text((lx, y), ln, font=f, fill=fill + (255,))
        ex, ey = lx + w, y + size * 0.6
        y += hgt
    return np.asarray(im, np.float32), ex, ey


def over(base, rgba, alpha=1.0):
    a = rgba[..., 3:4] / 255.0 * alpha
    return base * (1 - a) + rgba[..., :3] * a


def duotone(gray, dark, light):
    g = (gray / 255.0)[..., None]
    return np.array(dark, np.float32) * (1 - g) + np.array(light, np.float32) * g


def to_gray(rgb):
    return rgb[..., 0] * 0.299 + rgb[..., 1] * 0.587 + rgb[..., 2] * 0.114


def cover(img_pil, zoom=1.0, cx=0.5, cy=0.5):
    """Scale an image to cover 1920x1080 at a zoom, centred on (cx, cy)."""
    iw, ih = img_pil.size
    s = max(W / iw, H / ih) * zoom
    nw, nh = int(iw * s), int(ih * s)
    im = img_pil.resize((nw, nh), Image.BICUBIC)
    x0 = int(np.clip(cx * nw - W / 2, 0, nw - W))
    y0 = int(np.clip(cy * nh - H / 2, 0, nh - H))
    return np.asarray(im.crop((x0, y0, x0 + W, y0 + H)).convert("RGB"), np.float32)


def grain(img, amt=10, rng=np.random.default_rng(7)):
    n = rng.normal(0, amt, (H // 2, W // 2)).astype(np.float32)
    n = np.repeat(np.repeat(n, 2, 0), 2, 1)
    return img + n[..., None]


_vig = None


def vignette(img, k=0.55):
    global _vig
    if _vig is None:
        yy, xx = np.mgrid[:H, :W]
        r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
        _vig = np.clip(1 - k * r ** 2, 0.15, 1).astype(np.float32)[..., None]
    return img * _vig


def chroma(img, px):
    if px <= 0:
        return img
    out = img.copy()
    out[..., 0] = np.roll(img[..., 0], px, 1)
    out[..., 2] = np.roll(img[..., 2], -px, 1)
    return out


_band = None


def caption(img, year, words, y=H - 120, size=34):
    global _band
    if _band is None:
        r = np.clip((np.arange(H) - (H - 300)) / 300.0, 0, 1)
        _band = (1 - 0.75 * r ** 1.5).astype(np.float32)[:, None, None]
    img = img * _band
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    fy, fw = font(size, "Regular"), font(size, "Bold")
    a = d.textlength(year + "  ", font=fy)
    b = d.textlength(words, font=fw)
    x = (W - a - b) / 2
    d.text((x + 2, y + 2), year, font=fy, fill=(0, 0, 0, 160))
    d.text((x + a + 2, y + 2), words, font=fw, fill=(0, 0, 0, 160))
    d.text((x, y), year, font=fy, fill=(200, 200, 200, 255))
    d.text((x + a, y), words, font=fw, fill=(250, 250, 250, 255))
    return over(img, np.asarray(im, np.float32))


def giant(img, word, fill, size=360, y=None, blur_shadow=True):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = font(size, "Black")
    w = d.textlength(word, font=f)
    yy = (H - size) / 2 - size * 0.15 if y is None else y
    d.text(((W - w) / 2, yy), word, font=f, fill=fill + (255,))
    arr = np.asarray(im, np.float32)
    if blur_shadow:
        sh = np.asarray(im.filter(ImageFilter.GaussianBlur(30)), np.float32)
        img = over(img, np.dstack([np.zeros_like(sh[..., :3]) + fill, sh[..., 3:] * 0.6]))
    return over(img, arr)


class Clip:
    """Sequential RGB frames of a video, cropped to 16:9 and scaled to 1920x1080."""

    def __init__(self, path, ss, crop):
        vf = f"{crop},scale={W}:{H}:flags=lanczos,fps={FPS}"
        self.p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(ss), "-i", path, "-vf", vf,
                                   "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        self.last = None

    def next(self):
        b = self.p.stdout.read(W * H * 3)
        if len(b) == W * H * 3:
            self.last = np.frombuffer(b, np.uint8).reshape(H, W, 3).astype(np.float32)
        return self.last

    def close(self):
        self.p.kill()
