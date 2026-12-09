"""Download Commons files straight from upload.wikimedia.org (standard thumb sizes)."""
import hashlib, sys, time, urllib.parse, urllib.request
from pathlib import Path
RAW = Path(__file__).resolve().parent.parent / "img" / "raw"
UA = {"User-Agent": "APBioStudyGuideBot/1.0 (offline educational build; https://commons.wikimedia.org/wiki/Commons:Reusing_content_outside_Wikimedia)"}
def url(fn, w):
    fn = fn.replace(" ", "_"); h = hashlib.md5(fn.encode()).hexdigest(); q = urllib.parse.quote(fn)
    if not w: return f"https://upload.wikimedia.org/wikipedia/commons/{h[0]}/{h[:2]}/{q}"
    return f"https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/{w}px-{q}"
for arg in sys.argv[1:]:
    key, fn, w = arg.split("|"); w = int(w)
    ext = ".png" if fn.lower().endswith(".png") else ".jpg"
    out = RAW / (key + ext)
    if out.exists(): continue
    for i in range(5):
        try:
            time.sleep(1)
            out.write_bytes(urllib.request.urlopen(urllib.request.Request(url(fn, w), headers=UA), timeout=60).read())
            print("ok", key); break
        except Exception as e:
            print("retry", key, e); time.sleep(10 * (i + 1))
