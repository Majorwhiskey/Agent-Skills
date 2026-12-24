# Copyright (c) SSS Defence Technologies Private Limited, Jigani, Bengaluru, India.
# All rights reserved.
#
# This file is the property of SSS Defence Technologies Private Limited.
# Possession or use of it, in whole or in part, is strictly forbidden without a
# written licence from SSS Defence Technologies Private Limited.
import json, sys, urllib.request, urllib.parse
UA = {"User-Agent": "promo-asset-search/0.1 (research; generic client)"}
def q(term, n=8, ns=6):
    p = {"action":"query","format":"json","generator":"search","gsrsearch":term,"gsrnamespace":ns,"gsrlimit":n,
         "prop":"imageinfo","iiprop":"url|size|extmetadata|mime","iiurlwidth":1920}
    r = json.load(urllib.request.urlopen(urllib.request.Request("https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode(p), headers=UA), timeout=30))
    for pg in (r.get("query",{}).get("pages",{}) or {}).values():
        ii = pg["imageinfo"][0]; m = ii.get("extmetadata",{})
        lic = m.get("LicenseShortName",{}).get("value","?")
        print(f"{lic[:18]:18s} {ii['width']}x{ii['height']} {ii['mime'][:10]:10s} {pg['title'][:80]}")
import time
for t in sys.argv[1:]:
    time.sleep(6)
    print("##", t); q(t)
