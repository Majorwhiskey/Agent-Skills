# Copyright (c) SSS Defence Technologies Private Limited, Jigani, Bengaluru, India.
# All rights reserved.
#
# This file is the property of SSS Defence Technologies Private Limited.
# Possession or use of it, in whole or in part, is strictly forbidden without a
# written licence from SSS Defence Technologies Private Limited.
"""Pull the ORIGINAL images of a subject from its official sources (brand website, official X posts),
writing a credit line for every file. Official images are not freely licensed: see SKILL.md for when to use.

  python3 tools/official.py site https://www.brand.com OUTDIR [--pages /products /about ...] [--crawl 40]
      Reads the pages (by default the home page and every same-site link on it, up to --crawl), resolves
      Next.js /_next/image?url=... and srcset to the original files, downloads every image >= 600 px.
  python3 tools/official.py x OUTDIR https://x.com/<handle>/status/<id> [...]
      Photos (original size) and videos of the posts, via the public fxtwitter API (no login).
  LinkedIn and Instagram need a login: ask the user to save images from there into the project.
Writes OUTDIR/CREDITS.txt ("file | (c) <owner> | source URL") and OUTDIR/sheet.jpg (contact sheet)."""
import argparse, io, json, os, re, sys, urllib.parse, urllib.request
from PIL import Image, ImageDraw

UA = {"User-Agent": "Mozilla/5.0"}


def get(url, timeout=60):
    url = urllib.parse.quote(url, safe=":/?&=%#+,;@!~*'()")
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout) as r:
        return r.read()


def image_urls(html, base):
    out = set()
    for m in re.finditer(r'(?:src|data-src|href)="([^"]+)"|srcset="([^"]+)"', html):
        for u in ([m.group(1)] if m.group(1) else [s.split()[0] for s in m.group(2).split(",")]):
            u = u.replace("&amp;", "&")
            if "/_next/image" in u:
                u = urllib.parse.unquote(urllib.parse.parse_qs(urllib.parse.urlparse(u).query).get("url", [""])[0])
            if re.search(r"\.(jpe?g|png|webp)(\?|$)", u, re.I):
                out.add(urllib.parse.urljoin(base, u))
    return out


def save(data, path):
    im = Image.open(io.BytesIO(data))
    if max(im.size) < 600:
        return False
    open(path, "wb").write(data)
    return True


def sheet(outdir):
    fs = sorted(f for f in os.listdir(outdir) if re.search(r"\.(jpe?g|png|webp)$", f, re.I) and f != "sheet.jpg")
    if not fs:
        return
    W, H, cols = 320, 190, 8
    s = Image.new("RGB", (cols * W, ((len(fs) + cols - 1) // cols) * H), (30, 30, 30)); d = ImageDraw.Draw(s)
    for i, f in enumerate(fs):
        im = Image.open(os.path.join(outdir, f)).convert("RGBA"); bg = Image.new("RGBA", im.size, (45, 45, 45, 255))
        bg.alpha_composite(im); bg = bg.convert("RGB"); bg.thumbnail((W, H - 14))
        x, y = (i % cols) * W, (i // cols) * H; s.paste(bg, (x, y)); d.text((x + 3, y + H - 13), f[:44], fill=(255, 255, 0))
    s.save(os.path.join(outdir, "sheet.jpg"), quality=88)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["site", "x"]); ap.add_argument("a"); ap.add_argument("b", nargs="*")
    ap.add_argument("--pages", nargs="*", default=[]); ap.add_argument("--crawl", type=int, default=40)
    ap.add_argument("--owner", default="the brand")
    a = ap.parse_args()
    credits = []
    if a.mode == "site":
        root, outdir = a.a.rstrip("/"), a.b[0]
        os.makedirs(outdir, exist_ok=True)
        home = get(root + "/").decode("utf-8", "replace")
        host = urllib.parse.urlparse(root).netloc
        pages = [root + p for p in a.pages] or [root + "/"] + sorted({
            urllib.parse.urljoin(root + "/", h) for h in re.findall(r'href="(/[^"#?]*)"', home)
            if not re.search(r"\.(css|js|ico|svg|woff2?|png|jpe?g)$", h)})[:a.crawl]
        urls = set()
        for p in pages:
            try:
                urls |= {u for u in image_urls(get(p).decode("utf-8", "replace"), p) if urllib.parse.urlparse(u).netloc == host}
            except Exception as e:
                print("skip", p, e, file=sys.stderr)
        for u in sorted(urls):
            name = re.sub(r"[^A-Za-z0-9._-]+", "_", urllib.parse.urlparse(u).path.strip("/"))[-90:]
            try:
                if save(get(u), os.path.join(outdir, name)):
                    credits.append(f"{name} | (c) {a.owner} | {u}"); print(name)
            except Exception as e:
                print("skip", u, e, file=sys.stderr)
    else:
        outdir = a.a; os.makedirs(outdir, exist_ok=True)
        for post in a.b:
            m = re.search(r"(?:x|twitter)\.com/([^/]+)/status/(\d+)", post)
            if not m:
                continue
            t = json.loads(get(f"https://api.fxtwitter.com/{m.group(1)}/status/{m.group(2)}", 20)).get("tweet") or {}
            media = t.get("media") or {}
            for k, p in enumerate(media.get("photos") or []):
                name = f"x_{m.group(2)}_{k + 1}.jpg"
                if save(get(p["url"].split("?")[0] + "?name=orig"), os.path.join(outdir, name)):
                    credits.append(f"{name} | (c) @{m.group(1)} | {post.split('?')[0]}"); print(name)
            for k, v in enumerate(media.get("videos") or []):
                name = f"x_{m.group(2)}_v{k + 1}.mp4"
                open(os.path.join(outdir, name), "wb").write(get(v["url"], 180))
                credits.append(f"{name} | (c) @{m.group(1)} | {post.split('?')[0]} | {v.get('width')}x{v.get('height')}"); print(name)
    with open(os.path.join(outdir, "CREDITS.txt"), "a") as f:
        f.write("".join(c + "\n" for c in credits))
    sheet(outdir)


if __name__ == "__main__":
    main()
