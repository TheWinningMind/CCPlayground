"""Download Wikimedia Commons files (scaled) with their author/license metadata.
Usage: python3 fetch_commons.py key=File:Title.jpg ...   -> img/raw/<key>.jpg and img/raw/meta.json"""
import json, re, sys, time, urllib.parse, urllib.request
from pathlib import Path
RAW = Path(__file__).resolve().parent.parent / "img" / "raw"
UA = {"User-Agent": "APBioStudyGuideBot/1.0 (https://commons.wikimedia.org/wiki/Commons:Reusing_content_outside_Wikimedia; offline educational build) python-urllib"}
def get(url):
    for i in range(6):
        try:
            time.sleep(1.5)
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read()
        except Exception as e:
            print("retry", e); time.sleep(30 * (i + 1))
    raise SystemExit("failed " + url)
meta_p = RAW / "meta.json"
meta = json.loads(meta_p.read_text()) if meta_p.exists() else {}
pairs = [a.split("=", 1) for a in sys.argv[1:]]
pairs = [(k, t) for k, t in pairs if k not in meta]
info = {}
for i in range(0, len(pairs), 20):
    chunk = pairs[i:i + 20]
    q = urllib.parse.urlencode(dict(action="query", titles="|".join(t for _, t in chunk), prop="imageinfo",
                                    iiprop="url|extmetadata|size", iiurlwidth=1600, format="json"))
    r = json.loads(get("https://commons.wikimedia.org/w/api.php?" + q))
    norm = {n["from"]: n["to"] for n in r["query"].get("normalized", [])}
    for p in r["query"]["pages"].values():
        info[p["title"]] = p
    for k, t in chunk:
        info.setdefault(t, info.get(norm.get(t, t)))
for key, title in pairs:
    page = info.get(title)
    if not page or "imageinfo" not in page: print("MISSING", title); continue
    ii = page["imageinfo"][0]; m = ii["extmetadata"]
    clean = lambda k: re.sub(r"\s+", " ", re.sub("<[^>]+>", "", m.get(k, {}).get("value", ""))).strip()
    url = ii.get("thumburl") or ii["url"]
    ext = ".png" if url.lower().endswith(".png") else ".jpg"
    (RAW / (key + ext)).write_bytes(get(url))
    meta[key] = dict(title=title, file=key + ext, author=clean("Artist"), license=clean("LicenseShortName"),
                     license_url=clean("LicenseUrl"), credit=clean("Credit"), desc=clean("ImageDescription")[:300],
                     page="https://commons.wikimedia.org/wiki/" + urllib.parse.quote(title.replace(" ", "_")))
    meta_p.write_text(json.dumps(meta, indent=1, ensure_ascii=False))
    print("ok", key, meta[key]["license"], "|", meta[key]["author"][:60])
