"""Full wraparound paperback cover (back + spine + front) for Amazon KDP.

Trim 8.5 x 11 in, 0.125 in bleed, premium colour interior: spine = pages x 0.002347 in.
Front = the Unit 3-style front cover (tools/cover_u3style.py).
Back  = book description, the rest of the series (Unit 1, Unit 2, Unit 3, Mind Maps Made Easy),
        About the Author, and a clear area for the KDP barcode.
Output: output/AP-Biology-Unit-4-Cover-Wrap.pdf (+ .png preview)
Run: python3 tools/cover_wrap.py   (after python3 build.py, so the page count is current)
"""
import html, importlib.util, os, re, subprocess
from pathlib import Path
import pdfplumber

ROOT = Path(__file__).resolve().parent.parent
IMG = (ROOT / "img").as_uri()
AUTHOR = os.environ.get("GUIDE_AUTHOR", "DAVID SREERAMA")
spec = importlib.util.spec_from_file_location("front", ROOT / "tools" / "cover_u3style.py")
front = importlib.util.module_from_spec(spec); spec.loader.exec_module(front)

BOOK = os.environ.get("BOOK", "guide")              # guide (study guide) or exams (practice-exam booklet)
EXAMS = BOOK == "exams"
SRC_PDF = "AP-Biology-Unit-4-Practice-Exams.pdf" if EXAMS else "AP-Biology-Unit-4-Study-Guide.pdf"
with pdfplumber.open(ROOT / "output" / SRC_PDF) as p:
    PAGES = len(p.pages)
B, TW, TH = 0.125, 8.5, 11.0
PAPER = os.environ.get("PAPER", "premium")          # KDP colour paper: premium or standard
SPINE = round(PAGES * (0.002347 if PAPER == "premium" else 0.002252), 4)
W, H = 2 * B + 2 * TW + SPINE, 2 * B + TH

# Mind Maps Made Easy cover: put the file at img/series/mindmaps.jpg; until then a marked placeholder is shown.
MM = ROOT / "img" / "series" / "mindmaps.jpg"
# Author bio: put the text (plain paragraphs) in img/series/author_bio.txt; until then a marked placeholder is shown.
BIO = ROOT / "img" / "series" / "author_bio.txt"

def book(img, title, sub):
    if img:
        pic = f'<img src="{img}" alt="">'
    else:
        pic = '<div class="ph">COVER IMAGE<br>NEEDED<br><small>img/series/mindmaps.jpg</small></div>'
    return f'<div class="bk">{pic}<div class="bt">{title}</div><div class="bs">{sub}</div></div>'

def bio():
    if BIO.exists():
        paras = [html.escape(x.strip()) for x in BIO.read_text().split("\n\n") if x.strip()]
        return "".join(f"<p>{x}</p>" for x in paras)
    return '<p class="phtext">[AUTHOR BIO NEEDED: paste the description from your master prompt into img/series/author_bio.txt and rebuild.]</p>'

def front_html():
    if EXAMS:
        import sys; sys.path[:0] = [str(ROOT / "exams"), str(ROOT)]
        import build_exams
        src = build_exams.cover()
    else:
        src = front.HTML
    h = src.replace("{{AUTHOR}}", html.escape(AUTHOR)).replace('src="img/', f'src="{IMG}/')
    # extend the front panel into the right and bottom bleed, keep bottom-anchored text inside the trim
    h = h.replace('<section class="cover cover5">', '<div class="cover5 frontwrap">').replace("</section>", "</div>")
    return h

CSS = f'''
@page {{ size: {W:.4f}in {H:.4f}in; margin: 0; }}
* {{ box-sizing: border-box; }}
html, body {{ margin: 0; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
body {{ width: {W:.4f}in; height: {H:.4f}in; position: relative; overflow: hidden; background: #1c1233; font-family: Inter, sans-serif; }}
.frontwrap {{ position: absolute; left: {B + TW + SPINE:.4f}in; top: 0; width: {TW + B:.4f}in; height: {H:.4f}in; overflow: hidden; }}
.frontwrap .c5-kick, .frontwrap .c5-unit, .frontwrap .c5-title, .frontwrap .c5-desc, .frontwrap .c5-left, .frontwrap .c5-dot {{ transform: translateY({B}in); }}
.frontwrap .c5-panel {{ top: {3.5 + B}in !important; }}
.frontwrap .c5-auth {{ bottom: {0.92 + B}in !important; }}
.frontwrap .c5-tm {{ bottom: {0.38 + B}in !important; }}
.spine {{ position: absolute; left: {B + TW:.4f}in; top: 0; width: {SPINE:.4f}in; height: {H:.4f}in; background: #140c26;
  border-left: 1pt solid #ff8a5c55; border-right: 1pt solid #ff8a5c55; }}
.spine div {{ position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%) rotate(90deg); white-space: nowrap;
  font: 800 {min(13, SPINE * 72 * 0.55):.1f}pt Inter; color: #fff; letter-spacing: 0.08em; }}
.spine b {{ color: #ff8a5c; }}
.back {{ position: absolute; left: 0; top: 0; width: {B + TW:.4f}in; height: {H:.4f}in;
  background: radial-gradient(ellipse at 80% 10%, #2e1b4d 0%, #1c1233 55%, #140c26 100%); color: #fff; }}
.bin {{ position: absolute; left: {B + 0.55:.3f}in; top: {B + 0.5:.3f}in; width: 7.4in; }}
.k {{ font: 800 12pt Inter; letter-spacing: 0.16em; color: #ff8a5c; }}
.hl {{ font: 900 24pt/1.12 Inter; margin: 4pt 0 9pt; }}
.blurb {{ font: 500 12.2pt/1.45 Inter; color: #eee6ff; margin: 0 0 8pt; }}
.ul {{ margin: 0 0 0 0; padding: 0; list-style: none; columns: 2; column-gap: 0.3in; }}
.ul li {{ font: 600 11pt/1.35 Inter; color: #fff; margin: 0 0 5pt; padding-left: 14pt; position: relative; break-inside: avoid; }}
.ul li::before {{ content: ""; position: absolute; left: 0; top: 5pt; width: 7pt; height: 7pt; background: #ff8a5c; border-radius: 1pt; }}
.series {{ margin-top: 0.22in; border-top: 2pt solid #ff8a5c; padding-top: 0.14in; }}
.series .k {{ display: flex; justify-content: space-between; }}
.row {{ display: flex; flex-wrap: wrap; justify-content: center; gap: 0.16in 0.32in; margin-top: 0.16in; }}
.bk {{ width: 1.88in; }}
.bk img, .ph {{ width: 100%; aspect-ratio: 8.5 / 11; object-fit: cover; display: block; border-radius: 3pt; box-shadow: 0 6pt 14pt #0008; }}
.ph {{ border: 2pt dashed #ff8a5c; display: flex; flex-direction: column; justify-content: center; text-align: center; font: 800 10pt/1.4 Inter; color: #ff8a5c; background: #2c1f4a; }}
.ph small {{ font: 500 7pt Inter; color: #c9b8ec; }}
.bt {{ font: 800 10.5pt/1.22 Inter; margin-top: 7pt; }}
.bs {{ font: 500 9.5pt/1.3 Inter; color: #c9b8ec; margin-top: 2pt; }}
.author {{ position: absolute; left: {B + 0.55:.3f}in; bottom: {B + 0.45:.3f}in; width: 4.95in; }}
.author .k {{ margin-bottom: 5pt; }}
.author p {{ font: 500 10pt/1.42 Inter; color: #eee6ff; margin: 0 0 5pt; }}
.author .name {{ font: 900 15pt Inter; letter-spacing: 0.05em; margin-bottom: 4pt; }}
.phtext {{ border: 1.5pt dashed #ff8a5c; padding: 6pt 8pt; color: #ffb08f !important; }}
.exams .bk {{ width: 1.5in; }}
.exams .row {{ gap: 0.12in 0.5in; margin-top: 0.12in; }}
.exams .bt {{ font-size: 9.5pt; margin-top: 5pt; }}
.exams .bs {{ font-size: 8.5pt; }}
.barcode {{ position: absolute; right: {0.4:.3f}in; bottom: {B + 0.4:.3f}in; width: 2.1in; height: 1.3in; background: #fff; border-radius: 3pt; }}
'''

def back_html():
    u = f"{IMG}/series"
    mm = f"{u}/mindmaps.jpg" if MM.exists() else None
    if EXAMS:
        hl = "Walk into the exam having already taken it three times."
        blurb = ("Three full-length practice exams on Unit 4, built like the real AP Biology Exam and rising from standard to advanced. "
                 "180 data-rich multiple-choice questions, 18 free-response questions, every answer explained and every FRQ scored.")
        extra = book(f"{u}/unit4.jpg", "Unit 4: Cell Communication and Cell Cycle", "Study Guide (companion)")
    else:
        hl = "Master how cells talk, decide and divide."
        blurb = "Clear lessons, labeled diagrams, real micrographs and exam-style practice for all seven Unit 4 topics, with every answer explained."
        extra = ""
    return f'''<div class="back{' exams' if EXAMS else ''}"><div class="bin">
  <div class="k">AP&reg; BIOLOGY &middot; UNIT 4</div>
  <div class="hl">{hl}</div>
  <p class="blurb">{blurb}</p>
  <div class="series"><div class="k"><span>COMPLETE YOUR AP BIOLOGY SERIES</span></div>
    <div class="row">
      {book(f"{u}/unit1.jpg", "Unit 1: Chemistry of Life", "Study Guide")}
      {book(f"{u}/unit2.jpg", "Unit 2: Cell Structure and Function", "Study Guide")}
      {book(f"{u}/unit2wb.jpg", "Unit 2: Cell Structure and Function", "Practice Workbook")}
      {book(f"{u}/unit3.jpg", "Unit 3: Cellular Energetics", "Study Guide")}
      {book(mm, "Mind Maps Made Easy", "Units 1&ndash;3")}
      {extra}
    </div></div>
</div>
<div class="author"><div class="k">ABOUT THE AUTHOR</div>{bio()}</div>
<div class="barcode"></div></div>'''

def build():
    fonts = '@font-face { font-family: "Inter"; src: local("Inter"); }'
    doc = (f'<!doctype html><html><head><meta charset="utf-8"><style>{fonts}{CSS}</style></head><body>'
           f'{back_html()}<div class="spine"><div><b>AP BIOLOGY</b> &nbsp;UNIT 4 &middot; {"3 PRACTICE EXAMS" if EXAMS else "CELL COMMUNICATION &amp; CELL CYCLE"} &nbsp; <b>{html.escape(AUTHOR)}</b></div></div>'
           f'{front_html()}</body></html>')
    tag = "Practice-Exams-" if EXAMS else ""
    out = ROOT / ".build" / f"wrap-{BOOK}.html"; out.write_text(doc)
    pdf = ROOT / "output" / f"AP-Biology-Unit-4-{tag}Cover-Wrap-{PAPER.capitalize()}-Color.pdf"
    js = ROOT / ".build" / "wrap.js"
    js.write_text("""const { chromium } = require('playwright');
(async () => { const [src, out, png, w, h] = process.argv.slice(2);
 const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: Math.round(w*96), height: Math.round(h*96) } });
 await p.goto('file://' + src, { waitUntil: 'load' }); await p.evaluate(() => document.fonts.ready);
 await p.pdf({ path: out, preferCSSPageSize: true, printBackground: true });
 await p.screenshot({ path: png }); await b.close(); })();""")
    subprocess.run(["node", str(js), str(out), str(pdf), str(ROOT / "output" / ((("Practice_Exams_" if EXAMS else "") + "Cover_Wrap_Preview.png") if PAPER == "premium" else ".cover_std_preview.png")), f"{W}", f"{H}"], check=True)
    print(f"pages {PAGES}, spine {SPINE} in, sheet {W:.3f} x {H:.3f} in -> {pdf}")

if __name__ == "__main__":
    build()
