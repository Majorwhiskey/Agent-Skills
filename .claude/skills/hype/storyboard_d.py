# Copyright (c) SSS Defence Technologies Private Limited, Jigani, Bengaluru, India.
# All rights reserved.
#
# This file is the property of SSS Defence Technologies Private Limited.
# Possession or use of it, in whole or in part, is strictly forbidden without a
# written licence from SSS Defence Technologies Private Limited.
"""STORY D (2026-12-24): story C plus the radio-astronomy lineage (user: the algorithm was inspired by
radio astronomy; add black holes, gravitational waves). Teal build with natural-colour space shots, a cut every
half beat after the drop. Music: Space Fighter Loop (K. MacLeod, CC BY 4.0), from 0 s: its quiet intro is the
build and its entry at 20.2 s is the drop."""
import glob, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import fx
from fx import W, H, FPS

HY = os.path.dirname(os.path.abspath(__file__)) + "/"
TOTAL = 39.6
MUSIC_START = 0.0
MUSIC_GAIN = 0.9
LOGO = HY + "logos/"
AS = lambda n: HY + f"assets/{n:02d}.jpg"
AA = lambda n: HY + f"assets_a/a{n:02d}.jpg"
AC = lambda name: HY + "assets_c/" + name + ".jpg"
AD = lambda n: HY + f"assets_d/d{n:02d}.jpg"
VD = lambda n: ("vid", HY + f"footage_d/v{n:02d}.mp4", 0.3, "null")
DJI = lambda n: HY + f"footage/d{n}.mp4"
SKYV = HY + "footage/skymap_replay.mp4"
SKYCROP = "crop=1064:1064:674:8,pad=1892:1064:414:0"
SOLDIER, SKY = "crop=1080:608:0:860", "crop=1080:608:0:250"
TEALG = ((4, 18, 24), (190, 236, 232))
VIVID = [((40, 0, 0), (255, 90, 60)), ((20, 10, 0), (255, 205, 110)), ((0, 25, 30), (110, 255, 230)),
         ((25, 0, 45), (200, 150, 255)), ((0, 25, 0), (170, 255, 100)), ((5, 15, 120), (230, 240, 255))]

S = []
def add(t0, t1, kind, **a): S.append((t0, t1, kind, a))

# Build (0-20.2 s, the track's quiet intro): story C's words, then the lineage, natural colour for space.
add(0.0, 1.5, "shot", src=("vid", DJI(9), 4.2, "crop=1080:608:0:0"), port=True, words=[("Something", .30, .46, .15)])
add(1.5, 3.0, "shot", src=AA(1), words=[("above.", .70, .62, .1)])
add(3.0, 4.5, "split", a=AA(3), b=AA(9), words=[("You can\u2019t", .25, .5, .1), ("see it.", .75, .5, .45)])
add(4.5, 6.0, "shot", src=AS(6), zoom=1.3, cx=.62, cy=.42, words=[("It has", .22, .30, .1), ("a sound.", .74, .70, .5)])
add(6.0, 7.5, "shot", src=VD(6), natural=True, words=[("Astronomers", .26, .22, .1)])
add(7.5, 8.3, "shot", src=AD(2), words=[("listen", .72, .40, .05)])
add(8.3, 9.0, "shot", src=VD(1), natural=True, words=[("with arrays.", .5, .86, .05)])
add(9.0, 10.6, "shot", src=VD(3), natural=True, port=True, words=[("Two black holes.", .5, .14, .1)])
add(10.6, 11.4, "shot", src=VD(4), natural=True, words=[("One chirp.", .5, .86, .05)])
add(11.4, 12.2, "shot", src=AD(3), words=[("LIGO \u00b7 2015", .24, .82, .05)])
add(12.2, 13.2, "shot", src=VD(2), natural=True, words=[("Same idea.", .5, .86, .1)])
add(13.2, 14.6, "shot", src=AC("own_mics"), natural=True, words=[("Smaller sky.", .74, .16, .1)])
add(14.6, 16.4, "shot", src=("sky", 44.5), words=[("A sound", .18, .40, .1), ("becomes", .80, .40, .35), ("a bearing.", .5, .86, .62)])
add(16.4, 18.2, "shot", src=("vid", DJI(17), 1.0, SOLDIER), port=True,
    words=[("\u201celeven,", .30, .50, .2), ("two.\u201d", .70, .50, .55)])
add(18.2, 20.2, "black", words=[("We call it", .5, .5, .1)])
# Drop at 20.2: a cut every half beat (0.3135 s), a new colour each time; space shots keep their colour.
HB = 0.3135
P = lambda src, **o: (src, o)
pool = [P(VD(5), nat=1), P(AC("n04")), P(AC("own_d20_4p0"), cy=.55), P(AD(1)), P(VD(7), nat=1), P(AC("m01")),
        P(AC("own_app3"), zoom=1.4), P(AD(4)), P(VD(9), nat=1), P(AS(0)), P(AC("own_d9_5p5"), cy=.56), P(AC("n09")),
        P(VD(10), nat=1), P(AD(5)), P(AC("m08")), P(VD(8), nat=1)]
pool2 = [P(AC("m05")), P(AC("n05")), P(AC("own_d12_7p5"), cy=.56), P(AS(5)), P(AC("own_spectrogram")), P(AC("m12")),
         P(AC("n02")), P(AS(8)), P(AC("n07")), P(AC("m02"))]
t = 20.2
for k, (src, o) in enumerate(pool):
    o = dict(o); nat = o.pop("nat", 0)
    add(t, t + HB, "shot", src=src, natural=bool(nat), tone=VIVID[k % len(VIVID)], ch=5 if k % 3 == 0 else 0, **o); t += HB
add(t, t + 10 * HB, "reveal", src=AS(7), word="LIMEN"); t += 10 * HB
for k, (src, o) in enumerate(pool2):
    add(t, t + HB, "shot", src=src, tone=VIVID[(k + 3) % len(VIVID)], neg=k % 4 == 1, **o); t += HB
add(t, 35.6, "shot", src=("sky", 51.0), natural=True,
    words=[("ten microphones", .14, .12, .05), ("up to 100 m", .86, .12, .25), ("\u201celeven, two\u201d", .86, .9, .45)])
add(35.6, TOTAL, "end")

AUDIO = [(0.0, HY + "sounds_a/drone_hum.wav", 0.5), (6.0, HY + "sounds_d/radio_hiss.wav", 0.45),
         (10.2, HY + "sounds_d/gw_chirp.wav", 0.9), (16.6, HY + "sounds_a/voice_eleven_two_radio.wav", 1.0)]
HITS = [20.2]
WHOOSH = [19.8, 35.3]

_clips = {}
def frame_of(sid, src, u, zoom=1.0, cx=.5, cy=.5):
    if isinstance(src, str):
        return fx.cover(Image.open(src).convert("RGB"), zoom=zoom * (1.04 + 0.06 * u), cx=cx, cy=cy)
    if sid not in _clips:
        _clips.clear()
        _clips[sid] = fx.Clip(SKYV, src[1], SKYCROP) if src[0] == "sky" else fx.Clip(src[1], src[2], src[3])
    return _clips[sid].next()


def porthole(img):
    yy, xx = np.ogrid[:H, :W]
    r = np.sqrt((xx - W / 2) ** 2 + (yy - H / 2) ** 2)
    return img * np.clip((H * 0.47 - r) / 18, 0, 1)[..., None]


def words(img, ws, u, size=34):
    for text, x, y, at in ws:
        if u >= at:
            l, _, _ = fx.text_layer([text], size=size, y0=int(y * H - size / 2), x=None)
            shift = np.roll(l, int((x - 0.5) * W), axis=1)
            img = fx.over(img, shift, alpha=min(1, (u - at) * 8))
    return img


def grade(rgb, a):
    g = fx.to_gray(rgb)
    if a.get("neg"):
        g = 255 - g
    if a.get("natural"):
        return rgb
    return fx.duotone(np.clip((g - 128) * 1.15 + 128, 0, 255), *a.get("tone", TEALG))


FLICKER = sorted(glob.glob(HY + "fonts/flicker/*")) + [HY + f"fonts/SFMono-{w}.otf" for w in ("Light", "Bold")]
_ff = {}


def font_flicker(ti, u, a):
    """LIMEN in a new typeface every 3 frames, the background alternating; it settles on SF Mono Heavy."""
    k = ti // 3
    settle = u > 0.72
    path = HY + "fonts/SFMono-Heavy.otf" if settle else FLICKER[(k * 7) % len(FLICKER)]
    style = 0 if settle else k % 4
    g = 255 - fx.to_gray(fx.cover(Image.open(a["src"]).convert("RGB"), 1.0 + .05 * u, cy=.4))
    bg = [fx.duotone(g, (30, 30, 30), (235, 235, 235)), fx.black(), np.zeros((H, W, 3), np.float32) + 240,
          fx.duotone(g, *VIVID[k % len(VIVID)])][style]
    ink = (15, 15, 15) if style in (0, 2) else (245, 245, 245)
    size = 300 if settle else [260, 340, 300, 380][k % 4]
    if (path, size) not in _ff:
        _ff[(path, size)] = ImageFont.truetype(path, size)
    f = _ff[(path, size)]
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = d.textbbox((0, 0), a["word"], font=f)
    d.text(((W - (x1 - x0)) / 2 - x0, (H - (y1 - y0)) / 2 - y0), a["word"], font=f, fill=ink + (255,))
    return fx.over(bg, np.asarray(im, np.float32))


def render(ti):
    tt = ti / FPS
    sid = next(i for i, s in enumerate(S) if s[0] <= tt < s[1]) if tt < TOTAL else len(S) - 1
    t0, t1, kind, a = S[sid]
    u = (tt - t0) / (t1 - t0)
    if kind == "shot":
        out = grade(frame_of(sid, a["src"], u, a.get("zoom", 1), a.get("cx", .5), a.get("cy", .5)), a)
        if a.get("port"):
            out = porthole(out)
        out = fx.chroma(out, a.get("ch", 3 if u < 0.12 else 0))
    elif kind == "split":
        l = grade(fx.cover(Image.open(a["a"]).convert("RGB"), 1.1 + .05 * u), {})
        r = grade(fx.cover(Image.open(a["b"]).convert("RGB"), 1.1 + .05 * u), {"tone": ((30, 14, 0), (255, 200, 140))})
        out = np.concatenate([l[:, W // 4:W // 4 + W // 2], r[:, W // 4:W // 4 + W // 2]], axis=1)
    elif kind == "black":
        out = fx.black()
    elif kind == "reveal":
        out = font_flicker(ti, u, a)
    elif kind == "end":
        out = fx.black()
        a1 = Image.open(LOGO + "SSSDefence_White_logo.png").convert("RGBA"); a1.thumbnail((820, 260))
        a2 = Image.open(LOGO + "VARAHA White-logo.png").convert("RGBA"); a2.thumbnail((560, 200))
        can = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        can.paste(a1, ((W - a1.width) // 2, 280), a1); can.paste(a2, ((W - a2.width) // 2, 600), a2)
        fade = min(1, u * 4) * min(1, (1 - u) * 5)
        out = fx.over(out, np.asarray(can, np.float32), alpha=fade)
        l, _, _ = fx.text_layer(["LIMEN \u00b7 part of VARAHA"], size=30, fill=(170, 170, 170), y0=880)
        out = fx.over(out, l, alpha=fade)
    if "words" in a:
        out = words(out, a["words"], u)
    out = fx.vignette(out) if kind != "end" else out
    return np.clip(fx.grain(out, 9), 0, 255).astype(np.uint8)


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

# Short deep voice lines (story_d/vo: story C's takes 01-07 + 11-13, pitched down), on the words they match.
VO_AT = {"01": 0.25, "02": 1.55, "03": 3.05, "04": 4.55, "11": 6.05, "12": 9.05, "13": 12.25, "05": 14.65,
         "06": 18.45, "07": 20.2 + 16 * 0.3135 + 0.72 * 10 * 0.3135}
NARRATION = [(t, HY + f"story_d/vo/{k}.wav", 1.15) for k, t in VO_AT.items()]
