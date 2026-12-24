# Copyright (c) SSS Defence Technologies Private Limited, Jigani, Bengaluru, India.
# All rights reserved.
#
# This file is the property of SSS Defence Technologies Private Limited.
# Possession or use of it, in whole or in part, is strictly forbidden without a
# written licence from SSS Defence Technologies Private Limited.
"""Read and check a project's story.json (format: engine/STORY_FORMAT.md).

load(project_dir) -> dict with absolute paths, every shot's t0/t1 filled in and montages expanded.
problems(spec) -> list of strings; empty means the story can be rendered."""
import json, os
from PIL import Image, ImageDraw

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"
TINT = [[4, 18, 24], [190, 236, 232]]
VIVID = [[[40, 0, 0], [255, 90, 60]], [[20, 10, 0], [255, 205, 110]], [[0, 25, 30], [110, 255, 230]],
         [[25, 0, 45], [200, 150, 255]], [[0, 25, 0], [170, 255, 100]], [[5, 15, 120], [230, 240, 255]]]
KINDS = {"shot", "split", "black", "type", "giant", "caption", "reveal", "end", "montage"}


def resolve(p, proj):
    """A path in story.json is looked up in the project first, then in the kit."""
    if p is None or os.path.isabs(p):
        return p
    for base in (proj, KIT):
        if os.path.exists(os.path.join(base, p)):
            return os.path.join(base, p)
    return os.path.join(proj, p)


def _src(s, proj):
    if isinstance(s, dict) and "video" in s:
        return {"video": resolve(s["video"], proj), "ss": float(s.get("ss", 0)), "crop": s.get("crop", "null")}
    return resolve(s, proj)


def load(proj):
    proj = os.path.abspath(proj) + "/"
    sp = json.load(open(proj + "story.json"))
    sp["dir"] = proj
    sp.setdefault("size", [1920, 1080])
    sp.setdefault("tint", TINT); sp.setdefault("vivid", VIVID); sp.setdefault("grain", 9)
    m = sp.get("music")
    if m:
        m["file"] = resolve(m["file"], proj); m.setdefault("start", 0.0); m.setdefault("gain", 0.9)
    for key in ("audio", "narration"):
        for a in sp.get(key, []):
            a["file"] = resolve(a["file"], proj); a.setdefault("gain", 1.0)
    shots, t, vk = [], 0.0, 0
    for s in sp["shots"]:
        s = dict(s)
        if s.get("kind") == "montage":
            t = float(s.get("t0", t))
            for k, item in enumerate(s["srcs"]):
                o = dict(item) if isinstance(item, dict) and "src" in item else {"src": item}
                o.setdefault("grade", "vivid"); o["vivid_i"] = vk; vk += 1
                o.setdefault("ch", 5 if k % 3 == 0 else 0)
                o.update(kind="shot", t0=t, t1=t + float(s["step"]))
                shots.append(o); t = o["t1"]
            continue
        s["t0"] = float(s.get("t0", t))
        s["t1"] = float(s["t1"]) if "t1" in s else s["t0"] + float(s["dur"])
        if s.get("grade") == "vivid":
            s["vivid_i"] = vk; vk += 1
        shots.append(s); t = s["t1"]
    for s in shots:
        for k in ("src", "a", "b"):
            if k in s:
                s[k] = _src(s[k], proj)
        if "logos" in s:
            s["logos"] = [resolve(p, proj) for p in s["logos"]]
    sp["shots"] = shots
    sp.setdefault("total", shots[-1]["t1"] if shots else 0)
    return sp


def _files(sp):
    out = [a["file"] for k in ("audio", "narration") for a in sp.get(k, [])]
    if sp.get("music"):
        out.append(sp["music"]["file"])
    for s in sp["shots"]:
        for k in ("src", "a", "b"):
            v = s.get(k)
            if v:
                out.append(v["video"] if isinstance(v, dict) else v)
        out += s.get("logos", [])
    return out


def problems(sp):
    from fx import font
    P, prev = [], 0.0
    W, H = sp["size"]
    if W % 2 or H % 2 or not (360 <= W <= 3840 and 360 <= H <= 3840):
        P.append(f"size {W}x{H}: use even numbers between 360 and 3840, e.g. [1920,1080], [1080,1920], [1080,1080]")
    for i, s in enumerate(sp["shots"]):
        tag = f"shot {i} ({s.get('kind')}, {s['t0']:.2f}-{s['t1']:.2f} s)"
        if s.get("kind") not in KINDS:
            P.append(f"{tag}: unknown kind")
        if abs(s["t0"] - prev) > 1e-3:
            P.append(f"{tag}: starts at {s['t0']:.3f}, previous shot ended at {prev:.3f} (gap or overlap)")
        if s["t1"] <= s["t0"]:
            P.append(f"{tag}: ends before it starts")
        prev = s["t1"]
        if s.get("kind") in ("shot", "caption") and not s.get("src"):
            P.append(f"{tag}: needs src")
        if s.get("kind") == "split" and not (s.get("a") and s.get("b")):
            P.append(f"{tag}: needs a and b")
        if s.get("kind") in ("giant", "reveal") and not s.get("word"):
            P.append(f"{tag}: needs word")
        d = ImageDraw.Draw(Image.new("L", (8, 8)))
        size = s.get("word_size", 34)
        for ln in s.get("lines", []) if s.get("kind") == "type" else []:
            if d.textlength(ln, font=font(s.get("size", 52))) > 0.9 * W:
                P.append(f"{tag}: typed line '{ln}' is wider than the frame; split it or lower size")
        for w in s.get("words", []):
            if len(w) != 4:
                P.append(f"{tag}: a words entry must be [text, x, y, appear_at]"); continue
            half = d.textlength(w[0], font=font(size)) / 2
            if w[1] * W - half < 20 or w[1] * W + half > W - 20 or not 0.03 < w[2] < 0.97:
                P.append(f"{tag}: word '{w[0]}' runs off the frame at x={w[1]}, y={w[2]}")
    if abs(prev - sp["total"]) > 1e-3:
        P.append(f"shots end at {prev:.3f} s but total is {sp['total']:.3f} s")
    for f in _files(sp):
        if not os.path.exists(f):
            P.append(f"missing file: {f}")
    for a in sp.get("narration", []) + sp.get("audio", []):
        if a["t"] < 0 or a["t"] > sp["total"]:
            P.append(f"sound at {a['t']} s is outside the video: {a['file']}")
    return P
