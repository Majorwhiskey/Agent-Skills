# Copyright (c) SSS Defence Technologies Private Limited, Jigani, Bengaluru, India.
# All rights reserved.
#
# This file is the property of SSS Defence Technologies Private Limited.
# Possession or use of it, in whole or in part, is strictly forbidden without a
# written licence from SSS Defence Technologies Private Limited.
"""Turn product cut-outs (transparent PNGs, e.g. studio renders from the brand's website) into hero cards
that read on screen: the object lifted and rim-lit on a graded background (steel / molten / hot / black),
optionally with a giant word baked BEHIND the object.

  python3 tools/product_card.py projects/<slug> jobs.json      -> projects/<slug>/assets/cards/<name>.jpg
  jobs.json: [{"name": "viper_giant", "src": "assets/official/viper_1.png", "bg": "molten",
               "word": "VIPER", "fill": [250,244,236], "wy": 0.34, "scale": 0.95, "cy": 0.64, "sub": ".308"}]
  bg: steel | molten | hot (object as a dark shape on white-hot) | black | paper (catalogue plate: flat paper,
  soft floor shadow, object in its own tones). cy/dx move the object, scale sizes it.
  Spec-sheet overlays (any bg, SF Mono, colour "accent"): "tag": "01/13" top-left; "label": "P72 AR  7.62x39"
  at "label_xy" [x,y] with a thin leader line from "leader_from" [x,y] (fractions of the frame);
  "brackets": true draws corner brackets around the object; "paper"/"ink" override those two colours.
"""
import sys, os, json
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"
FONT = KIT + "fonts/montserrat/Montserrat-Black.ttf"
MONO = KIT + "fonts/SFMono-Medium.otf"
P = (sys.argv[1].rstrip("/") + "/") if len(sys.argv) > 2 else "./"
W, H = 1920, 1080
OUT = P + "assets/cards/"
yy, xx = np.mgrid[:H, :W].astype(np.float32)

def radial(cx, cy, c_in, c_out, rad=0.75):
    r = np.sqrt(((xx - cx * W) / (W * rad)) ** 2 + ((yy - cy * H) / (H * rad * 1.2)) ** 2)
    t = np.clip(r, 0, 1)[..., None] ** 1.3
    return np.array(c_in, np.float32) * (1 - t) + np.array(c_out, np.float32) * t

def make(name, src, bg="steel", word=None, fill=(255, 140, 40), wsize=420, wy=0.36,
         scale=1.0, cy=None, dx=0, sub=None, tag=None, label=None, label_xy=(0.70, 0.22),
         leader_from=None, brackets=False, accent=(226, 32, 40), paper=(238, 234, 226), ink=(14, 14, 16)):
    im = Image.open(P + src).convert("RGBA")
    a0 = np.asarray(im)[..., 3] > 0
    ys, xs = np.where(a0); gcy = (ys.min() + ys.max()) / 2; gcx = (xs.min() + xs.max()) / 2
    if scale != 1.0:
        im = im.resize((int(W * scale), int(H * scale)), Image.LANCZOS)
    can = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    tcy = (cy if cy is not None else gcy / H) * H
    ox = int(W / 2 + dx * W - gcx * scale); oy = int(tcy - gcy * scale)
    can.paste(im, (ox, oy), im)
    g = np.asarray(can, np.float32); al = g[..., 3:] / 255.0; rgb = g[..., :3]
    L = rgb @ np.array([.299, .587, .114], np.float32)
    m = al[..., 0] > 0.5
    lo, hi = np.percentile(L[m], [2, 98.5])
    Ls = np.clip((L - lo) / (hi - lo), 0, 1) ** 0.75
    # background
    if bg == "steel":
        B = radial(0.5, 0.48, (34, 40, 50), (2, 3, 5)); gun = Ls[..., None] * np.array([215, 226, 240]) + 14
        rimc, glowc = np.array([200, 220, 245]), np.array([60, 72, 90])
    elif bg == "molten":
        B = radial(0.5, 0.5, (90, 26, 2), (4, 1, 0)); gun = Ls[..., None] * np.array([235, 232, 228]) + 12
        rimc, glowc = np.array([255, 150, 50]), np.array([170, 60, 8])
    elif bg == "hot":
        B = radial(0.5, 0.5, (255, 240, 220), (150, 50, 6), rad=0.9); gun = Ls[..., None] * np.array([70, 62, 58]) + 6
        rimc, glowc = np.array([0, 0, 0]), np.array([0, 0, 0])
    elif bg == "paper":
        B = np.zeros((H, W, 3), np.float32) + np.array(paper, np.float32)
        gun = (Ls[..., None] * 0.85 + 0.05) * np.array([235, 235, 238])
        rimc, glowc = np.zeros(3), np.zeros(3)
    else:  # black
        B = np.zeros((H, W, 3), np.float32); gun = Ls[..., None] * np.array([230, 230, 232]) + 12
        rimc, glowc = np.array([230, 230, 240]), np.array([40, 40, 46])
    A = Image.fromarray((al[..., 0] * 255).astype(np.uint8))
    glow = np.asarray(A.filter(ImageFilter.GaussianBlur(45)), np.float32)[..., None] / 255
    B = B + glow * glowc * 1.4
    if bg == "paper":
        sh = np.asarray(A.filter(ImageFilter.GaussianBlur(28)), np.float32)[..., None] / 255
        sh = np.roll(sh, 26, axis=0)
        B = B * (1 - sh * 0.35)
    if word:
        t = Image.new("L", (W, H), 0); d = ImageDraw.Draw(t)
        s = wsize
        while ImageFont.truetype(FONT, s).getlength(word) > 0.9 * W: s -= 10
        f = ImageFont.truetype(FONT, s); x0, y0, x1, y1 = d.textbbox((0, 0), word, font=f)
        d.text(((W - (x1 - x0)) / 2 - x0, wy * H - (y1 - y0) / 2 - y0), word, font=f, fill=255)
        ta = np.asarray(t, np.float32)[..., None] / 255
        B = B * (1 - ta) + np.array(fill, np.float32) * ta
    er = np.asarray(A.filter(ImageFilter.MinFilter(7)), np.float32)[..., None] / 255
    edge = np.clip(al - er, 0, 1)
    edge = np.asarray(Image.fromarray((edge[..., 0] * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2)), np.float32)[..., None] / 255
    out = B * (1 - al) + gun * al
    if bg not in ("hot", "paper"):
        out = out + edge * rimc * 0.55
    if sub:
        t = Image.new("L", (W, H), 0); d = ImageDraw.Draw(t)
        f = ImageFont.truetype(FONT.replace("Black", "Bold"), 38); w = d.textlength(sub, font=f)
        d.text(((W - w) / 2, int(H * 0.86)), sub, font=f, fill=255)
        ta = np.asarray(t, np.float32)[..., None] / 255
        out = out * (1 - ta) + 245 * ta
    img = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(img)
    acc = tuple(int(c) for c in accent)
    txt = tuple(ink) if bg in ("paper", "hot") else (236, 236, 236)
    if brackets:
        x0, x1 = xs.min() * scale + ox, xs.max() * scale + ox; y0, y1 = ys.min() * scale + oy, ys.max() * scale + oy
        pad, L_ = 36, 60
        x0, y0, x1, y1 = x0 - pad, y0 - pad, x1 + pad, y1 + pad
        for (cx, cy_, sx, sy) in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
            d.line([(cx, cy_), (cx + sx * L_, cy_)], fill=acc, width=4); d.line([(cx, cy_), (cx, cy_ + sy * L_)], fill=acc, width=4)
    if tag:
        d.text((int(W * 0.05), int(H * 0.07)), tag, font=ImageFont.truetype(MONO, 40), fill=acc)
    if label:
        f = ImageFont.truetype(MONO, 38); lx, ly = label_xy[0] * W, label_xy[1] * H
        if leader_from:
            fx_, fy_ = leader_from[0] * W, leader_from[1] * H
            d.line([(fx_, fy_), (lx - 14, ly + 22)], fill=acc, width=3); d.ellipse([fx_ - 7, fy_ - 7, fx_ + 7, fy_ + 7], fill=acc)
        d.text((lx, ly), label, font=f, fill=txt)
    img.save(OUT + name + ".jpg", quality=93)
    print(name)

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for job in json.load(open(sys.argv[2])):
        make(**job)
