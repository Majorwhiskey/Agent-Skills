# Copyright (c) SSS Defence Technologies Private Limited, Jigani, Bengaluru, India.
# All rights reserved.
#
# This file is the property of SSS Defence Technologies Private Limited.
# Possession or use of it, in whole or in part, is strictly forbidden without a
# written licence from SSS Defence Technologies Private Limited.
"""Find and download freely licensed media, writing a credit line for every file.

  python3 tools/media.py search commons "city at night" [--n 10] [--video]
  python3 tools/media.py search nasa "earth from orbit" [--video]
  python3 tools/media.py fetch commons "File:VLA Antennas.jpg" OUTDIR NAME      -> OUTDIR/NAME.jpg (or .mp4/.webm)
  python3 tools/media.py fetch nasa <nasa_id> OUTDIR NAME [--video]
  python3 tools/media.py fetch url <url> OUTDIR NAME --licence "CC BY 4.0" --author "ESO" --source <page url>

Every fetch appends "NAME.ext | title | author | licence | source" to OUTDIR/CREDITS.txt.
Only public domain / CC0 / CC BY / CC BY-SA are accepted from Commons; anything else is refused.
Commons is rate-limited: this waits 6 s per request and 60 s after a 429."""
import argparse, json, os, re, subprocess, sys, time, urllib.error, urllib.parse, urllib.request

UA = {"User-Agent": "hype-edit-kit/1.0 (media research; generic client)"}
FREE = re.compile(r"^\s*(public domain( \(nasa\))?|pd|pd-\S+|cc0( 1\.0)?|cc[- ]by([- ]sa)?([- ]\d\.\d)?( \w+)?)\s*$", re.I)


def get(url, binary=False, tries=4):
    for k in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
                return r.read() if binary else json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 429 and k < tries - 1:
                time.sleep(60); continue
            raise


def commons_api(p):
    time.sleep(6)
    return get("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({"format": "json", "action": "query", **p}))


strip = lambda s: re.sub(r"<[^>]+>", "", s or "").strip()


def search_commons(q, n, video):
    ft = "filetype:video" if video else "filetype:bitmap"
    r = commons_api({"generator": "search", "gsrsearch": f"{ft} {q}", "gsrnamespace": 6, "gsrlimit": n,
                     "prop": "imageinfo", "iiprop": "size|extmetadata|mime"})
    for pg in (r.get("query", {}).get("pages", {}) or {}).values():
        ii = pg["imageinfo"][0]; lic = strip(ii["extmetadata"].get("LicenseShortName", {}).get("value"))
        ok = "ok " if FREE.match(lic) else "NO "
        print(f"{ok}{lic[:16]:16s} {ii['width']}x{ii['height']} {ii.get('duration', '') and str(round(ii['duration'])) + 's'} {pg['title']}")


def search_nasa(q, video):
    r = get("https://images-api.nasa.gov/search?" + urllib.parse.urlencode({"q": q, "media_type": "video" if video else "image"}))
    for it in r["collection"]["items"][:20]:
        d = it["data"][0]
        print(f"ok PD(NASA)  {d['nasa_id']:40s} {d.get('date_created', '')[:10]}  {d['title'][:70]}")


def credit(outdir, fname, title, author, lic, src):
    with open(os.path.join(outdir, "CREDITS.txt"), "a") as f:
        f.write(f"{fname} | {title} | {author} | {lic} | {src}\n")
    print(f"{fname} | {title} | {author} | {lic} | {src}")


def save(data, outdir, name, ext, video):
    os.makedirs(outdir, exist_ok=True)
    raw = os.path.join(outdir, f".{name}.raw{ext}")
    open(raw, "wb").write(data)
    if video:
        os.rename(raw, os.path.join(outdir, name + ext)); return name + ext
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-vf", "scale='min(3000,iw)':-2", "-q:v", "2",
                    os.path.join(outdir, name + ".jpg")], check=True)
    os.remove(raw); return name + ".jpg"


def fetch_commons(title, outdir, name):
    title = title if title.startswith("File:") else "File:" + title
    r = commons_api({"titles": title, "prop": "imageinfo", "iiprop": "url|extmetadata|mime", "iiurlwidth": 2400})
    ii = list(r["query"]["pages"].values())[0]["imageinfo"][0]; m = ii["extmetadata"]
    lic = strip(m.get("LicenseShortName", {}).get("value"))
    if not FREE.match(lic):
        sys.exit(f"refused: licence '{lic}' is not PD/CC0/CC BY/CC BY-SA")
    video = ii["mime"].startswith("video")
    url = ii["url"] if video else ii.get("thumburl", ii["url"])
    time.sleep(3)
    f = save(get(url, binary=True), outdir, name, os.path.splitext(url)[1] or ".jpg", video)
    credit(outdir, f, title[5:], strip(m.get("Artist", {}).get("value"))[:120], lic, ii["descriptionurl"])


def fetch_nasa(nid, outdir, name, video):
    assets = [i["href"] for i in get(f"https://images-api.nasa.gov/asset/{urllib.parse.quote(nid)}")["collection"]["items"]]
    want = [a for a in assets if a.endswith(".mp4")] if video else [a for a in assets if re.search(r"~(large|orig)\.(jpg|png)$", a)]
    if not want:
        sys.exit(f"no {'mp4' if video else 'large/orig image'} asset for {nid}: {assets[:6]}")
    url = sorted(want, key=lambda a: ("~orig" in a, "~large" in a))[-1] if not video else \
        next((a for a in want if "~orig" in a), want[0])
    url = url.replace("http://", "https://").replace(" ", "%20")
    meta = get(f"https://images-api.nasa.gov/search?nasa_id={urllib.parse.quote(nid)}")["collection"]["items"][0]["data"][0]
    f = save(get(url, binary=True), outdir, name, os.path.splitext(url)[1], video)
    credit(outdir, f, meta["title"][:100], meta.get("center", "NASA"), "public domain (NASA)", f"https://images.nasa.gov/details/{nid}")


def fetch_url(url, outdir, name, lic, author, source):
    if not FREE.match(lic):
        sys.exit(f"refused: licence '{lic}' is not PD/CC0/CC BY/CC BY-SA")
    ext = os.path.splitext(urllib.parse.urlparse(url).path)[1].lower() or ".jpg"
    f = save(get(url, binary=True), outdir, name, ext, ext in (".mp4", ".mov", ".webm", ".m4v"))
    credit(outdir, f, os.path.basename(urllib.parse.urlparse(url).path), author, lic, source)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("action", choices=["search", "fetch"]); ap.add_argument("where", choices=["commons", "nasa", "url"])
    ap.add_argument("what"); ap.add_argument("outdir", nargs="?"); ap.add_argument("name", nargs="?")
    ap.add_argument("--n", type=int, default=10); ap.add_argument("--video", action="store_true")
    ap.add_argument("--licence"); ap.add_argument("--author", default=""); ap.add_argument("--source", default="")
    a = ap.parse_args()
    if a.action == "search":
        return search_commons(a.what, a.n, a.video) if a.where == "commons" else search_nasa(a.what, a.video)
    if not (a.outdir and a.name):
        sys.exit("fetch needs OUTDIR and NAME")
    if a.where == "commons":
        fetch_commons(a.what, a.outdir, a.name)
    elif a.where == "nasa":
        fetch_nasa(a.what, a.outdir, a.name, a.video)
    else:
        if not a.licence:
            sys.exit("fetch url needs --licence (and --author, --source)")
        fetch_url(a.what, a.outdir, a.name, a.licence, a.author, a.source or a.what)


if __name__ == "__main__":
    main()
