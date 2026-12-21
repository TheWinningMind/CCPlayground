"""Build the AP Biology Unit 5 (Heredity) study guide PDF.

Usage: python3 build.py   ->  output/AP-Biology-Unit-5-Heredity-Study-Guide.pdf
Needs Node Playwright with Chromium, and pdfplumber.
"""
import html, json, os, re, subprocess
from pathlib import Path
import pdfplumber

ROOT = Path(__file__).resolve().parent
SRC, OUT, BUILD = ROOT / "src", ROOT / "output", ROOT / ".build"
AUTHOR = os.environ.get("GUIDE_AUTHOR", "DAVID SREERAMA")
PDF_NAME = "AP-Biology-Unit-5-Heredity-Study-Guide.pdf"

RENDER_JS = r"""
const { chromium } = require(process.env.PW_PATH || 'playwright');
(async () => {
  const [src, out] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + src, { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  await page.pdf({ path: out, preferCSSPageSize: true, printBackground: true });
  await browser.close();
})();
"""

def render(src: Path, out: Path) -> None:
    js = BUILD / "render.js"
    js.write_text(RENDER_JS)
    subprocess.run(["node", str(js), str(src), str(out)], check=True)

CREDITS = json.loads((ROOT / "img" / "credits.json").read_text())

def credit_line(key):
    d = CREDITS[key]
    mod = f" {d['mod']}." if d.get("mod") else ""
    return (f"Image: {html.escape(d['author'])}, \u201c{html.escape(d['title'])}\u201d, via Wikimedia Commons. "
            f"License: {html.escape(d['license'])}.{mod}")

def credits_html(used):
    rows = []
    for fig, key in used:
        d = CREDITS[key]
        url = "https://commons.wikimedia.org/wiki/File:" + d["title"].replace(" ", "_")
        rows.append(f"<tr><td>{fig}</td><td>{html.escape(d['title'])}{(' &mdash; ' + html.escape(d['mod'])) if d.get('mod') else ''}</td><td>{html.escape(d['author'])}</td>"
                    f"<td>{html.escape(d['license'])}</td><td class='url'>{html.escape(url)}</td></tr>")
    return "".join(rows)

def resolve_images(body):
    used = []
    def fig_of(pos):
        m = list(re.finditer(r"<b>(Figure [0-9.]+)", body[:pos + 4000][pos:]))
        return m[0].group(1) if m else ""
    for m in re.finditer(r"\{\{(?:CREDIT|USE):([a-z0-9_]+)\}\}", body):
        cap = body[:m.start()].rfind("<b>Figure ")
        fig = re.match(r"<b>(Figure [0-9A-Za-z.]+)", body[cap:]).group(1) if cap >= 0 else ""
        used.append((fig, m.group(1)))
    body = re.sub(r"\{\{CREDIT:([a-z0-9_]+)\}\}", lambda m: credit_line(m.group(1)), body)
    body = re.sub(r"\{\{USE:([a-z0-9_]+)\}\}", "", body)
    def img(m):
        k = m.group(1)
        if k.startswith("dg/") or k.startswith("ph/"):
            return f"file://{ROOT}/img/{k}"
        f = ROOT / "img" / "raw" / (k + ".jpg")
        if not f.exists(): f = f.with_suffix(".png")
        return f"file://{f}"
    body = re.sub(r"\{\{IMG:([^}]+)\}\}", img, body)
    seen, uniq = set(), []
    for u in used:
        if u[1] not in seen: seen.add(u[1]); uniq.append(u)
    return body, uniq

ALLELE = re.compile(r"[A-Za-z](?:\{[^}]*\})?")

def al_html(a):
    m = re.match(r"([A-Za-z])(?:\{([^}]*)\})?", a)
    base, sup = m.group(1), m.group(2)
    return f"<i>{base}</i>" + (f"<sup>{sup}</sup>" if sup else "")

def al_key(a):
    m = re.match(r"([A-Za-z])(?:\{([^}]*)\})?", a)
    base, sup = m.group(1), m.group(2) or ""
    return (base.islower(), base.upper(), sup.islower() if sup else False, sup)

def punnett(spec):
    """{{PUN:top=AB,Ab;left=ab;mode=dom;big=1;tl=label;ll=label;cap=caption}}"""
    o = dict(kv.split("=", 1) for kv in re.split(r";(?=[a-z]+=)", spec) if kv)
    top = o["top"].split(","); left = o["left"].split(",")
    mode = o.get("mode", "dom")
    tl = o.get("tl", "&#9792; gametes"); ll = o.get("ll", "&#9794; gametes")
    def geno(g1, g2):
        a1, a2 = ALLELE.findall(g1), ALLELE.findall(g2)
        out = []
        for x, y in zip(a1, a2):
            out.append(sorted([x, y], key=al_key))
        return out
    phmap = dict(kv.split(":") for kv in o["ph"].split("/")) if o.get("ph") else None
    seen = []
    def cls(gt):
        key = "".join(a.replace("{", "").replace("}", "") for pair in gt for a in pair)
        if phmap is not None: return phmap.get(key, "")
        if mode == "none": return ""
        if mode == "geno":
            if key not in seen: seen.append(key)
            return f"c{min(seen.index(key), 4) + 1}"
        if mode == "id":
            n = sum(1 for pair in gt for a in pair if a[0].isupper())
            return f"c{min(n, 4) + 1}"
        dom = [any(a[0].isupper() for a in pair) for pair in gt]
        idx = sum((0 if d else 1) * (2 ** (len(dom) - 1 - i)) for i, d in enumerate(dom))
        return f"c{idx + 1}"
    rows = [f"<tr><th class='corner'>{o.get('corner', '')}</th>" + "".join(f"<th class='mg'>{''.join(al_html(a) for a in ALLELE.findall(t))}</th>" for t in top) + "</tr>"]
    for l in left:
        cells = []
        for t in top:
            gt = geno(t, l)
            txt = "".join(al_html(a) for pair in gt for a in pair)
            cells.append(f"<td class='{cls(gt)}'>{txt}</td>")
        rows.append(f"<tr><th class='pg'>{''.join(al_html(a) for a in ALLELE.findall(l))}</th>" + "".join(cells) + "</tr>")
    big = " big" if o.get("big") else ""
    cap = f"<div class='pun-cap'>{o['cap']}</div>" if o.get("cap") else ""
    return f"<div class='avoid'><table class='pun{big}'>" + "".join(rows) + "</table>" + cap + "</div>"

def assemble(toc):
    parts = sorted(p for p in SRC.glob("*.html") if p.name[0].isdigit())
    if os.environ.get("PARTS"):  # quick preview: PARTS="15,92" renders only those files
        parts = [p for p in parts if p.name.split("-")[0] in os.environ["PARTS"].split(",")]
    body = "\n".join(p.read_text() for p in parts)
    body = body.replace("{{AUTHOR}}", html.escape(AUTHOR))
    body = re.sub(r"\{\{PUN:([^}]*(?:\}[^}]*)*?)\}\}", lambda m: punnett(m.group(1)), body)
    body, used = resolve_images(body)
    body = body.replace("{{CREDITS}}", credits_html(used))
    body = body.replace('src="img/', f'src="file://{ROOT}/img/')
    if toc:
        body = re.sub(r'data-toc="([^"]+)"><', lambda m: f'data-toc="{m.group(1)}">{toc.get(html.unescape(m.group(1)), "")}<', body)
    css = (SRC / "style.css").read_text()
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<title>AP Biology Unit 5: Heredity - Study Guide</title><style>{css}</style></head><body>{body}</body></html>"""

def find_pages(pdf_path, keys):
    with pdfplumber.open(pdf_path) as pdf:
        texts = []
        for pg in pdf.pages:  # close each page so pdfplumber does not keep every parsed page in memory
            texts.append((pg.extract_text() or "").replace("\ue092", ":")); pg.close()
    found = {}
    start = next((i for i, t in enumerate(texts) if "This guide covers" in t), 3)
    for key in keys:
        pat = r"(^|\n)\s*(\d+\.\s*)?" + r"[\s\S]{0,160}?".join(map(re.escape, key.split()))
        for i in range(start, len(texts)):
            if re.search(pat, texts[i]):
                found[key] = i + 1; start = i; break
    return found

def main():
    subprocess.run(["python3", str(ROOT / "tools" / "gen_practice.py")], check=True)
    subprocess.run(["python3", str(ROOT / "tools" / "gen_review.py")], check=True)
    if os.environ.get("PARTS"):
        BUILD.mkdir(exist_ok=True); p = BUILD / "preview.html"; p.write_text(assemble(None))
        render(p, OUT / "preview.pdf"); print("preview written"); return
    BUILD.mkdir(exist_ok=True); OUT.mkdir(exist_ok=True)
    keys = [html.unescape(k) for k in re.findall(r'data-toc="([^"]+)"', (SRC / "00-front.html").read_text())]
    p1 = BUILD / "pass1.html"; p1.write_text(assemble(None)); render(p1, BUILD / "pass1.pdf")
    extra_keys = [k for k in keys if k.startswith("Part ")]
    toc = find_pages(BUILD / "pass1.pdf", [k for k in keys if k not in extra_keys])
    if extra_keys:  # Parts II-IV of the complete book come after the guide; see book/layout.py
        import sys; sys.path.insert(0, str(ROOT / "book"))
        from layout import layout
        from pypdf import PdfReader
        toc.update(layout(len(PdfReader(str(BUILD / "pass1.pdf")).pages))[1])
    missing = [k for k in keys if k not in toc]
    if missing:
        print("WARNING: TOC entries not found:", missing)
    final = BUILD / "final.html"; final.write_text(assemble(toc))
    pdf = OUT / PDF_NAME; render(final, pdf)
    from pypdf import PdfReader
    print("Pages:", len(PdfReader(str(pdf)).pages))
    print("TOC:", json.dumps(toc))
    (BUILD / "toc.json").write_text(json.dumps(toc))

if __name__ == "__main__":
    main()
