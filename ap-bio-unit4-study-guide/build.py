"""Build the AP Biology Unit 4 study guide PDF.

Usage: python3 build.py
- Sources: src/NN-*.html (assembled in name order) + src/style.css
- Figure slots: <slot id="A07" title="..." labels="a; b; c" size="half|tall"></slot>
  If img/fig/A07*.png|jpg|jpeg|webp exists, the image is placed; otherwise a placeholder
  box listing the required labels is printed.
- Output: output/AP-Biology-Unit-4-Study-Guide.pdf (two passes so the contents page has page numbers)
"""
import base64, html, json, os, re, subprocess
from pathlib import Path
import pdfplumber

ROOT = Path(__file__).resolve().parent
SRC, OUT, BUILD, FIG = ROOT / "src", ROOT / "output", ROOT / ".build", ROOT / "img" / "fig"
AUTHOR = os.environ.get("GUIDE_AUTHOR", "DAVID SREERAMA")

RENDER_JS = r"""
const { chromium } = require(process.env.PW_PATH || 'playwright');
(async () => {
  const [src, out] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + src, { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);
  await page.pdf({ path: out, preferCSSPageSize: true, printBackground: true });
  await browser.close();
})();
"""

def render(h: Path, pdf: Path):
    js = BUILD / "render.js"; js.write_text(RENDER_JS)
    subprocess.run(["node", str(js), str(h), str(pdf)], check=True)

def slot(m):
    attrs = dict(re.findall(r'(\w+)="([^"]*)"', m.group(1)))
    sid, title = attrs["id"], attrs.get("title", "")
    found = sorted(p for p in FIG.glob(sid + "*") if p.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp")) if FIG.exists() else []
    cap = attrs.get("caption", title)
    if found:
        return (f'<figure class="slotfig"><img src="{found[0].as_uri()}" alt="{title}">'
                f'<figcaption>{cap}'
                + (f' <span class="credit">{attrs["credit"]}</span>' if attrs.get("credit") else "") + '</figcaption></figure>')
    labels = "; ".join(l.strip() for l in attrs.get("labels", "").split(";") if l.strip())
    return (f'<figure><div class="slot-ph {attrs.get("size","")}"><div class="id">IMAGE SLOT {sid}</div>'
            f'<div class="tt">{title}</div><div class="lb"><b>Labels:</b> {labels}</div>'
            f'<div class="note">Insert image file img/fig/{sid}_*.png and rebuild. Labels are added at typesetting.</div></div>'
            f'<figcaption><b>{title}.</b> {cap if cap != title else ""}</figcaption></figure>')

def assemble(toc):
    parts = sorted(p for p in SRC.glob("*.html") if p.name[0].isdigit())
    body = "\n".join(p.read_text() for p in parts)
    body = re.sub(r"<slot\s([^>]*)></slot>", slot, body)
    body = body.replace("{{AUTHOR}}", html.escape(AUTHOR))
    for attr in ("src", "href"):
        body = body.replace(f'{attr}="img/', f'{attr}="{(ROOT/"img").as_uri()}/')
    body = body.replace('url("img/', f'url("{(ROOT/"img").as_uri()}/')
    if toc:
        body = re.sub(r'data-toc="([^"]+)"><', lambda m: f'data-toc="{m.group(1)}">{toc.get(html.unescape(m.group(1)), "")}<', body)
    css = (SRC / "style.css").read_text()
    return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>AP Biology Unit 4 Study Guide</title><style>{css}</style></head><body>{body}</body></html>'

def find_pages(pdf_path, keys):
    """Match keys against large heading text only (font size >= 17pt), whitespace-insensitive."""
    squash = lambda t: re.sub(r"\s+", "", t)
    with pdfplumber.open(pdf_path) as pdf:
        texts = [squash("".join(c["text"] for c in pg.chars if c["size"] >= 17)) for pg in pdf.pages]
    found, start = {}, 2
    for key in keys:
        k = squash(key)
        for i in range(start, len(texts)):
            if k in texts[i]:
                found[key] = i + 1; start = i; break
    return found

def main():
    BUILD.mkdir(exist_ok=True); OUT.mkdir(exist_ok=True)
    front = (SRC / "00-front.html").read_text()
    keys = [html.unescape(k) for k in re.findall(r'data-toc="([^"]+)"', front)]
    (BUILD / "p1.html").write_text(assemble(None)); render(BUILD / "p1.html", BUILD / "p1.pdf")
    toc = find_pages(BUILD / "p1.pdf", keys)
    missing = [k for k in keys if k not in toc]
    if missing: print("WARNING: TOC entries not found:", missing)
    (BUILD / "final.html").write_text(assemble(toc))
    out = OUT / "AP-Biology-Unit-4-Study-Guide.pdf"
    render(BUILD / "final.html", out)
    with pdfplumber.open(out) as p: n = len(p.pages)
    print("TOC:", json.dumps(toc)); print("Pages:", n, "->", out)
    # KDP paperback interior: page 1 becomes a title page inside the margins (the full-bleed cover
    # would be flagged in a no-bleed interior). Same page count, so the contents numbers stay correct.
    final = (BUILD / "final.html").read_text()
    i = final.index('<section class="cover'); j = final.index("</section>", i) + len("</section>")
    title = ('<section class="title-page"><div class="band"><div class="kicker">AP&reg; Biology &middot; Comprehensive Study Guide</div>'
             '<div class="big">Unit 4</div><div class="sub">Cell Communication<br>and Cell Cycle</div></div>'
             '<div class="feat"><div>Topics 4.1&ndash;4.7, aligned to the AP Biology CED</div><div>Labeled diagrams &amp; real micrographs</div>'
             '<div>8 mind maps &amp; 18 comparisons</div><div>175 Who Am I? vocabulary clues</div><div>75 AP-style MCQs &amp; 15 FRQs</div>'
             '<div>Full answer explanations &amp; scoring guides</div></div>'
             f'<div><div class="author">{html.escape(AUTHOR)}</div><div class="sans small" style="color:#666">2026&ndash;2027 Edition. '
             'AP&reg; is a registered trademark of the College Board, which is not affiliated with this book.</div></div></section>')
    (BUILD / "kdp.html").write_text(final[:i] + title + final[j:])
    kdp = OUT / "AP-Biology-Unit-4-KDP-Paperback-Interior.pdf"
    render(BUILD / "kdp.html", kdp)
    with pdfplumber.open(kdp) as p: k = len(p.pages)
    assert k == n, f"KDP interior has {k} pages, expected {n}"
    print("KDP interior:", k, "pages ->", kdp)

if __name__ == "__main__":
    main()
