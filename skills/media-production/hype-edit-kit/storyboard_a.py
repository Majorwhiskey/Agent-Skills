# Copyright (c) SSS Defence Technologies Private Limited, Jigani, Bengaluru, India.
# All rights reserved.
#
# This file is the property of SSS Defence Technologies Private Limited.
# Possession or use of it, in whole or in part, is strictly forbidden without a
# written licence from SSS Defence Technologies Private Limited.
"""STORY A (2026-12-23): the special-forces operation, from the hype-edit template. Copy this file for a new video and change S.

Every shot is one add(start, end, kind, ...) line; render() draws each kind. Times are in
seconds of the MUSIC, so cut on its beats (beats.py prints them). See README.md."""
import subprocess, sys
import numpy as np
from PIL import Image
import os
import fx
from fx import W, H, FPS

HY = os.path.dirname(os.path.abspath(__file__)) + "/"
SKY = HY + "footage/skymap_replay.mp4"
LOGO = HY + "logos/"
TOTAL = 43.5
img = lambda i: Image.open(i if isinstance(i, str) else f"{HY}assets/{i:02d}.jpg").convert("RGB")
# Words the closing shots use (change per video).
BREAK_TEXT = "listen."
HELMET = 7
HELMET_CAP = ("2026", "LIMEN on the helmet")
TITLE = "LIMEN"
STRIKE = ["listen,", "locate,", "warn."]
CLOSER = "From the helmet. First."
TAGLINE = "LIMEN \u00b7 acoustic drone detection on the helmet"
# Extra sounds mixed by sfx.py: (time s, wav path, gain).
AUDIO = []
dji = lambda n: f"{HY}footage/d{n}.mp4"
CROP_SOLDIER = "crop=1080:608:0:860"
CROP_SKY = "crop=1080:608:0:250"

TEAL, RED, GOLD, GREEN, PURP, BLUE = ((4, 22, 24), (120, 255, 235)), ((30, 0, 0), (255, 70, 60)), \
    ((25, 15, 0), (255, 215, 120)), ((0, 20, 0), (150, 255, 90)), ((20, 0, 35), (190, 140, 255)), ((10, 25, 160), (235, 240, 255))
SEPIA = ((18, 14, 10), (235, 225, 205))

# Story A words.
BREAK_TEXT = "\u201celeven, two\u201d"
HELMET_CAP = ("2026", "ten microphones on the helmet")
STRIKE = ["look up,", "scan,", "guess."]
CLOSER = "Listen."
TAGLINE = "LIMEN \u00b7 part of VARAHA"
SND = HY + "sounds_a/"
A = lambda name: HY + "assets_a/" + name
# Picture slots, filled from assets_a/CREDITS.txt (beat 1 move, 2 treeline, 3 look up, 4 drone, 5 sky).
P = dict(move1="a01.jpg", move2="a04.jpg", move3="a03.jpg", tree1="a05.jpg", tree2="a06.jpg",
         up1="a07.jpg", up2="a02.jpg", drone1="a08.jpg", drone2="a09.jpg", sky="a11.jpg")

# (start, end, kind, args)
S = []
def add(t0, t1, kind, **a): S.append((t0, t1, kind, a))

add(0.0, 3.2, "type", lines=["Special forces move", "before first light."], sub="")
NV = ((0, 14, 0), (150, 255, 120))
ops = [("move1", NV, "0440", "move"), ("move2", NV, "0441", "spread out"), ("tree1", SEPIA, "0443", "eyes on the treeline"),
       ("move3", NV, "0444", "hold"), ("tree2", SEPIA, "0445", "nothing on the ground"), ("up1", TEAL, "0446", "something above")]
t = 3.2
for slot, tone, yr, w in ops:
    add(t, t + 0.79, "still", i=A(P[slot]), yr=yr, w=w, tone=tone); t += 0.79
add(t, 9.52, "word", word="above", src=dji(9), ss=4.2, crop="crop=1080:608:0:0", tone=RED, size=330, yr="0447", w="drone overhead")
add(9.52, 12.7, "type", lines=["The threat is not in the treeline.", "It is above them."], sub="")
for k, (w, kind, tone, extra) in enumerate([
        ("small", "still", TEAL, dict(i=A(P["drone1"]))),
        ("fast", "word", RED, dict(src=dji(20), ss=0.6, crop=CROP_SKY)),
        ("overhead", "still", PURP, dict(i=A(P["drone2"]))),
        ("unseen", "still", GREEN, dict(i=A(P["sky"])))]):
    add(12.7 + 1.58 * k, 12.7 + 1.58 * (k + 1), "bigstill" if kind == "still" else "word", word=w, tone=tone,
        size=360 if len(w) < 7 else 280, **extra)
add(19.0, 22.2, "type", lines=["You can't watch the whole sky.", "You can listen to it."], sub="")
add(22.2, 23.8, "helmet")
add(23.8, 25.6, "title")
add(25.6, 29.1, "break")
hit = [("word", dict(word="hear", src=dji(17), ss=1.0, crop=CROP_SOLDIER, tone=TEAL, size=360, yr="2026", w="ten microphones")),
       ("sky", dict(ss=45.6, yr="2026", w="up to 100 m", tone=RED)),
       ("vid", dict(src=dji(9), ss=0.5, crop=CROP_SOLDIER, tone=RED, yr="2026", w="a bearing every 21 ms")),
       ("sky", dict(ss=46.6, word="locate", tone=RED)),
       ("vid", dict(src=dji(20), ss=2.0, crop=CROP_SOLDIER, tone=GOLD, yr="2026", w="\u201celeven, two\u201d in the ear")),
       ("word", dict(word="speak", src=dji(23), ss=1.0, crop="crop=1080:608:0:1000", tone=GOLD, size=360))]
t = 29.1
for kind, a in hit:
    add(t, t + 0.79, kind, **a); t += 0.79
for n, ss, cr in [(12, 5.0, CROP_SKY), (None, 47.2, None), (9, 2.0, CROP_SOLDIER), (17, 4.0, CROP_SOLDIER),
                  (None, 48.0, None), (20, 6.0, CROP_SOLDIER)]:
    if n is None:
        add(t, t + 0.395, "sky", ss=ss, tone=None, chroma=6)
    else:
        add(t, t + 0.395, "vid", src=dji(n), ss=ss, crop=cr, tone=None, chroma=6)
    t += 0.395
add(t, 36.5, "flash")
add(36.5, 39.5, "strike")
add(39.5, TOTAL, "end")

# Sound: dawn under the opening, drone hum creeping in, the real LIMEN voice in the silent break.
AUDIO = [(0.0, SND + "dawn_ambience.wav", 0.5), (3.0, SND + "footsteps.wav", 0.35), (9.5, SND + "radio_static.wav", 0.35),
         (24.5, SND + "drone_hum.wav", 0.9), (27.2, SND + "voice_eleven_two_radio.wav", 1.0)]
HITS = [3.2, 29.1]
WHOOSH = [28.6, 36.2]


def type_frame(f, a, u):
    full = "\n".join(a["lines"]); n = len(full)
    shown = full[:int(min(1, u / 0.7) * n)]
    layer, ex, ey = fx.text_layer(shown.split("\n"), size=52)
    out = fx.glow_dot(fx.black(), ex + 22 if shown else W / 2, ey if shown else H / 2 - 30, r=6)
    out = fx.over(out, layer)
    if a["sub"]:
        s, _, _ = fx.text_layer([a["sub"]], size=26, fill=(150, 150, 150), y0=H - 150)
        out = fx.over(out, s)
    return out


_clips = {}
def clip(seg_id, src, ss, crop):
    if seg_id not in _clips:
        _clips.clear()
        _clips[seg_id] = fx.Clip(src, ss, crop)
    return _clips[seg_id].next()


def render(ti):
    tt = ti / FPS
    sid = next(i for i, s in enumerate(S) if s[0] <= tt < s[1]) if tt < TOTAL else len(S) - 1
    t0, t1, kind, a = S[sid]
    u = (tt - t0) / (t1 - t0)
    ch = 0
    if kind == "type":
        out = type_frame(ti, a, u)
    elif kind == "still":
        g = fx.to_gray(fx.cover(img(a["i"]), zoom=1.06 + 0.10 * u, cx=0.5, cy=0.45))
        out = fx.caption(fx.duotone(g, *a["tone"]), a["yr"], a["w"]); ch = 3 if u < 0.15 else 0
    elif kind == "bigstill":
        g = fx.to_gray(fx.cover(img(a["i"]), zoom=1.04 + 0.08 * u))
        out = fx.giant(fx.duotone(g, *a["tone"]), a["word"], (250, 250, 250), size=a.get("size", 360))
        ch = 4 if u < 0.2 else 0
    elif kind == "card":
        out = np.zeros((H, W, 3), np.float32) + BLUE[0]
        out = fx.giant(out, a["word"], (235, 240, 255), size=330)
        out = fx.caption(out, a["yr"], a["w"])
    elif kind in ("word", "vid", "sky"):
        if kind == "sky":
            fr = clip(sid, SKY, a["ss"], "crop=1064:1064:674:8,pad=1892:1064:414:0")
        else:
            fr = clip(sid, a["src"], a["ss"], a["crop"])
        g = fx.to_gray(fr) if a.get("tone") else None
        out = fx.duotone(g, *a["tone"]) if g is not None else fr.copy()
        if "word" in a:
            out = fx.giant(out, a["word"], (250, 250, 250), size=a.get("size", 360))
        if "yr" in a:
            out = fx.caption(out, a["yr"], a["w"])
        ch = a.get("chroma", 4 if u < 0.2 else 0)
    elif kind == "helmet":
        hm = img(HELMET); hm.thumbnail((int(900 * (1 + 0.08 * u)), int(860 * (1 + 0.08 * u))))
        g = fx.to_gray(np.asarray(hm, np.float32)); m = np.clip((248 - g) / 20, 0, 1)
        out = np.zeros((H, W, 3), np.float32) + BLUE[0]
        y0, x0 = (H - g.shape[0]) // 2 - 30, (W - g.shape[1]) // 2
        tile = fx.duotone(g * 0.85 + 40, (20, 40, 170), (235, 240, 255))
        out[y0:y0 + g.shape[0], x0:x0 + g.shape[1]] = out[y0:y0 + g.shape[0], x0:x0 + g.shape[1]] * (1 - m[..., None]) + tile * m[..., None]
        out = fx.caption(out, *HELMET_CAP)
    elif kind == "title":
        out = fx.black()
        out = fx.giant(out, TITLE, (245, 245, 245), size=300)
        if (ti // 2) % 7 == 0: out *= 0.6
        ch = 5 if u < 0.25 else 0
    elif kind == "break":
        k = max(0.0, 1 - u * 1.1)
        out = fx.glow_dot(fx.black(), W / 2, H / 2, r=max(2, 8 * k), halo=260 * k + 20, strength=k)
        if 0.15 < u < 0.85:
            l, _, _ = fx.text_layer([BREAK_TEXT], size=40, y0=H // 2 + 60)
            out = fx.over(out, l, alpha=min(1, (u - 0.15) * 5))
        if u > 0.94:
            out = out * 0 + 255 * (u - 0.94) / 0.06
    elif kind == "flash":
        out = fx.black() + 255 * (1 - u)
    elif kind == "strike":
        words = STRIKE
        out = fx.glow_dot(fx.black(), W / 2, H / 2 + 130, r=5)
        if u < 0.62:
            f = fx.font(54, "Regular"); line = " ".join(words)
            layer, ex, ey = fx.text_layer([line], size=54)
            out = fx.over(out, layer)
            x0 = (W - f.getlength(line)) / 2
            for k, w in enumerate(words):
                if u > 0.12 + 0.15 * k:
                    xs = x0 + f.getlength(" ".join(words[:k]) + (" " if k else ""))
                    out[int(ey - 2):int(ey + 2), int(xs):int(xs + f.getlength(w))] = 235
        else:
            l, _, _ = fx.text_layer([CLOSER], size=54)
            out = fx.over(out, l, alpha=min(1, (u - 0.62) * 6))
    else:  # end
        out = fx.black()
        a1 = Image.open(LOGO + "SSSDefence_White_logo.png").convert("RGBA"); a1.thumbnail((900, 300))
        a2 = Image.open(LOGO + "VARAHA White-logo.png").convert("RGBA"); a2.thumbnail((620, 220))
        can = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        can.paste(a1, ((W - a1.width) // 2, 250), a1); can.paste(a2, ((W - a2.width) // 2, 600), a2)
        fade = min(1, u * 4) * min(1, (1 - u) * 5)
        out = fx.over(out, np.asarray(can, np.float32), alpha=fade)
        l, _, _ = fx.text_layer([TAGLINE], size=30,
                                fill=(170, 170, 170), y0=890)
        out = fx.over(out, l, alpha=fade)
    out = fx.chroma(out, ch)
    out = fx.vignette(out) if kind not in ("flash",) else out
    out = fx.grain(out, 9)
    return np.clip(out, 0, 255).astype(np.uint8)


if __name__ == "__main__":
    n0, n1 = (int(float(sys.argv[1]) * FPS), int(float(sys.argv[2]) * FPS)) if len(sys.argv) > 2 else (0, int(TOTAL * FPS))
    out = sys.argv[3] if len(sys.argv) > 3 else HY + "out/video_only.mp4"
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", out],
                         stdin=subprocess.PIPE)
    for i in range(n0, n1):
        p.stdin.write(render(i).tobytes())
    p.stdin.close(); p.wait()
    print("done", out)
