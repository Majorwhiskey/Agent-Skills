# Copyright (c) SSS Defence Technologies Private Limited, Jigani, Bengaluru, India.
# All rights reserved.
#
# This file is the property of SSS Defence Technologies Private Limited.
# Possession or use of it, in whole or in part, is strictly forbidden without a
# written licence from SSS Defence Technologies Private Limited.
import json, time, re, urllib.request, urllib.parse
UA = {"User-Agent": "promo-asset-fetch/0.1 (research; generic client)"}
# Edit this list to the Commons file names you picked with search_commons.py.
files = ["French acoustic aircraft locator WW1 1915.jpg", "US Army acoustic aircraft locator 1925.jpg",
         "1932 sound locator.jpg", "Large Air Sound Detector Type 90.jpg", "Wartuba.jpg",
         "Acoustic aircraft detection horns.jpeg", "Denge Sound Mirror.jpg",
         "PEO Soldier Enhanced Combat Helmet profile.jpg", "T3 sound locator.jpg"]
out = open("assets/CREDITS.txt", "a")
for i, f in enumerate(files):
    time.sleep(5)
    p = {"action":"query","format":"json","titles":"File:"+f,"prop":"imageinfo","iiprop":"url|extmetadata","iiurlwidth":2400}
    r = json.load(urllib.request.urlopen(urllib.request.Request("https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode(p), headers=UA), timeout=30))
    ii = list(r["query"]["pages"].values())[0]["imageinfo"][0]; m = ii["extmetadata"]
    url = ii.get("thumburl") or ii["url"]
    time.sleep(3)
    data = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read()
    name = f"assets/{i:02d}.jpg"; open(name, "wb").write(data)
    art = re.sub("<[^>]+>", "", m.get("Artist",{}).get("value","?")).strip()
    out.write(f"{name}: {f} | {m.get('LicenseShortName',{}).get('value','?')} | {art} | {ii['descriptionurl']}\n")
    print(name, len(data), f)
out.close()
