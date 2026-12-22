"""Amazon KDP print files for the complete Unit 5 book.

Reads output/AP-Biology-Unit-5-Heredity-Complete-Study-Guide.pdf (run book/build_book.py first) and writes:
  output/kdp/AP-Biology-Unit-5-Heredity-KDP-Interior.pdf
      8.625 x 11.25 in pages (8.5 x 11 trim + 0.125 in bleed on top, bottom and outside edge).
      Page 1 is a half-title page, so book page N stays interior page N: recto/verso, the outer-corner
      page stamps and the odd-page Part dividers all still line up. The two printed covers are left out.
      Content is scaled to 95% inside the trim so all text clears KDP's 0.375 in outside margin and its
      0.625 in gutter. Landscape mind-map pages are turned to portrait. Pages whose
      background runs to the edge (the Part dividers) have that colour carried into the bleed.
  output/kdp/AP-Biology-Unit-5-Heredity-KDP-Cover-<paper>.pdf
      Full-wrap paperback cover (back + spine + front, 0.125 in bleed), one per colour paper type,
      because spine width depends on the paper.
  output/kdp/AP-Biology-Unit-5-Heredity-Kindle-Cover.jpg   (1978 x 2560 px)
"""
import html, io, subprocess, sys
from pathlib import Path
from pypdf import PdfReader, PdfWriter, PageObject, Transformation
from reportlab.pdfgen import canvas
from PIL import Image

BOOK = Path(__file__).resolve().parent
sys.path.insert(0, str(BOOK))
import build_book as bb  # noqa: E402
from build_book import STAMP_FONT  # noqa: E402
import cover  # noqa: E402

ROOT = BOOK.parent
OUT = ROOT / "output"; KDP = OUT / "kdp"
SRC = OUT / "AP-Biology-Unit-5-Heredity-Complete-Study-Guide.pdf"
PT = 72
TRIM_W, TRIM_H, BLEED = 8.5, 11.0, 0.125
SCALE = 0.95
# KDP spine thickness per page (inches) for each colour paper option.
PAPERS = {"Standard-Color": 0.002252, "Premium-Color": 0.002347}

def edge_colours(pdf, first, last):
    """Colour of each page's edge if all four corners share one non-white colour, else None."""
    tmp = bb.BUILD / "edge"; tmp.mkdir(exist_ok=True)
    for f in tmp.glob("*.png"): f.unlink()
    subprocess.run(["pdftoppm", "-r", "12", "-png", "-f", str(first), "-l", str(last), str(pdf), str(tmp / "p")],
                   check=True, stderr=subprocess.DEVNULL)
    res = {}
    for f in sorted(tmp.glob("p-*.png")):
        n = int(f.stem.split("-")[1]); im = Image.open(f).convert("RGB"); w, h = im.size
        cs = {im.getpixel(p) for p in ((1, 1), (w - 2, 1), (1, h - 2), (w - 2, h - 2))}
        c = cs.pop() if len(cs) == 1 else None
        res[n] = c if c and sum(c) < 700 else None
    return res

def bg_page(w, h, rgb):
    buf = io.BytesIO(); c = canvas.Canvas(buf, pagesize=(w, h), initialFontName=STAMP_FONT)
    if rgb:
        c.setFillColorRGB(*(v / 255 for v in rgb)); c.rect(0, 0, w, h, stroke=0, fill=1)
    c.showPage(); c.save(); buf.seek(0)
    return PdfReader(buf).pages[0]

def place(src, i, rgb):
    """Put a source page on interior page i (1-based) with bleed on the outside edge."""
    W, H = (TRIM_W + BLEED) * PT, (TRIM_H + 2 * BLEED) * PT
    page = PageObject.create_blank_page(width=W, height=H)
    page.merge_page(bg_page(W, H, rgb))
    tx0 = 0 if i % 2 else BLEED * PT                 # recto: spine on the left, bleed on the right
    ty0 = BLEED * PT
    src.transfer_rotation_to_content()
    sw, sh = float(src.mediabox.width), float(src.mediabox.height)
    t = Transformation().translate(-float(src.mediabox.left), -float(src.mediabox.bottom))
    landscape = sw > sh
    if landscape:                                     # turn 90 degrees anticlockwise
        t = t.rotate(90).translate(sh, 0); sw, sh = sh, sw
    s = SCALE * min(TRIM_W * PT / sw, TRIM_H * PT / sh)
    ox = tx0 + (TRIM_W * PT - sw * s) / 2; oy = ty0 + (TRIM_H * PT - sh * s) / 2
    if landscape:   # mind-map margins are narrow (and off-centre once turned): move them away from the
        ox += (0.16 if i % 2 else -0.10) * PT   # spine so text clears the 0.625 in gutter and 0.375 in outside
    page.merge_transformed_page(src, t.scale(s).translate(ox, oy))
    return page

def half_title(author):
    body = f"""<section class="pg" style="padding:2.4in .9in 0;text-align:center;color:#16202a">
<div style="font:800 13pt Inter;letter-spacing:.3em;color:#c98a14">AP&reg; BIOLOGY</div>
<div style="font:900 54pt/1 Inter;margin-top:.25in;color:#0d2b33">Unit 5</div>
<div style="font:800 34pt/1.1 Inter;margin-top:.08in;color:#0d2b33">Heredity</div>
<div style="width:.8in;height:3pt;background:#f2b33d;margin:.35in auto"></div>
<div style="font:600 14pt/1.4 Inter;color:#3c4a55">The Complete Study Guide</div>
<div style="font:800 14pt Inter;letter-spacing:.14em;margin-top:2.6in;color:#0d2b33">{author}</div>
</section>"""
    return bb.render(cover.page(body), "kdp_halftitle").pages[0]

def wrap_cover(st, author, spine):
    W = 2 * TRIM_W + spine + 2 * BLEED; H = TRIM_H + 2 * BLEED
    fx = BLEED + TRIM_W + spine
    css = f"""@page {{ size:{W}in {H}in; margin:0; }}
.wrap {{ position:relative; width:{W}in; height:{H}in; background:var(--bg); overflow:hidden; }}
.wrap > .pg {{ position:absolute; top:{BLEED}in; break-after:auto; }}
.wrap > .back {{ left:{BLEED}in; }}
.wrap > .front {{ left:{fx}in; overflow:visible; }}
.wrap > .bleed-r {{ position:absolute; left:{fx + TRIM_W}in; top:0; width:{BLEED}in; height:{H}in; background:var(--bg); }}
.spine {{ position:absolute; left:{BLEED + TRIM_W}in; top:0; width:{spine}in; height:{H}in; background:#0a232a;
  display:flex; flex-direction:column; align-items:center; justify-content:space-between; padding:{BLEED + .45}in 0 {BLEED + .45}in; }}
.spine .v {{ writing-mode:vertical-rl; white-space:nowrap; }}
.spine .t {{ font:900 17pt Inter; letter-spacing:.04em; color:#fff; }}
.spine .t span {{ color:var(--accent); }}
.spine .a {{ font:800 11pt Inter; letter-spacing:.16em; color:var(--soft); }}
.spine .n {{ font:900 22pt/1 Inter; color:var(--bg); background:var(--accent); width:{spine - .16:.3f}in; height:{spine - .16:.3f}in;
  border-radius:50%; display:flex; align-items:center; justify-content:center; }}"""
    body = f"""<div class="wrap"><style>{css}</style>
{cover.back(st, author, kdp=True)}
<div class="spine"><div class="n">5</div><div class="v t">AP<sup style="font-size:9pt">&reg;</sup> BIOLOGY &nbsp;<span>UNIT 5: HEREDITY</span></div><div class="v a">{author}</div></div>
{cover.front(author, st)}<div class="bleed-r"></div></div>"""
    return cover.page(body)

def normalize(path, width_in=None):
    """Rewrite a PDF with Ghostscript so KDP's processor accepts it.

    The pypdf merge leaves a PDF 1.3 header on pages that use transparency, carries the source pages' link
    annotations along, and Chromium rounds page sizes to whole points. Ghostscript rewrites the file as a
    clean PDF 1.6 with no annotations and all text converted to vector outlines (Chromium embeds the
    Inter OpenType-CFF fonts as Type 3 fonts, which KDP fails to process); the cover's width is then set to the exact
    KDP value (the difference is a sliver of bleed that is trimmed off)."""
    tmp = path.with_suffix(".gs.pdf")
    subprocess.run(["gs", "-q", "-dNOPAUSE", "-dBATCH", "-dSAFER", "-sDEVICE=pdfwrite", "-dCompatibilityLevel=1.6",
                    "-dPDFSETTINGS=/prepress", "-dPreserveAnnots=false", "-dNoOutputFonts",
                    "-dAutoRotatePages=/None", "-dColorImageResolution=300", "-dGrayImageResolution=300",
                    f"-sOutputFile={tmp}", str(path)], check=True)
    if width_in:
        r = PdfReader(str(tmp)); w = PdfWriter(); w.append(r)
        for pg in w.pages:
            from pypdf.generic import NameObject
            for box in ("/MediaBox", "/CropBox", "/TrimBox", "/BleedBox", "/ArtBox"):
                if box in pg:
                    b = [float(x) for x in pg[box]]
                    pg[NameObject(box)] = pypdf_array([b[0], b[1], b[0] + width_in * 72, b[3]])
        w.pdf_header = "%PDF-1.6"
        with open(tmp, "wb") as f: w.write(f)
    tmp.replace(path)


def pypdf_array(vals):
    from pypdf.generic import ArrayObject, FloatObject
    return ArrayObject([FloatObject(round(v, 3)) for v in vals])


def main():
    KDP.mkdir(parents=True, exist_ok=True)
    author = html.escape(bb.AUTHOR)
    book = PdfReader(str(SRC)); n = len(book.pages)
    cols = edge_colours(SRC, 2, n - 1)
    w = PdfWriter()
    w.add_page(place(half_title(author), 1, None))
    for bp in range(2, n):                                  # book pages 2 .. n-1 (covers excluded)
        w.add_page(place(book.pages[bp - 1], bp, cols.get(bp)))
    if len(w.pages) % 2:
        w.add_page(place(bb.render(cover.page(cover.notes()), "kdp_notes").pages[0], len(w.pages) + 1, None))
    w.add_metadata({"/Title": "AP Biology Unit 5: Heredity - The Complete Study Guide", "/Author": bb.AUTHOR})
    for pg in w.pages: pg.compress_content_streams()   # merged page contents come out uncompressed
    interior = KDP / "AP-Biology-Unit-5-Heredity-KDP-Interior.pdf"
    with open(interior, "wb") as f: w.write(f)
    normalize(interior)
    pages = len(w.pages)
    print(f"Interior: {pages} pages -> {interior}")

    st = bb.stats()
    for paper, per in PAPERS.items():
        spine = round(pages * per, 4)
        pdf = bb.render(wrap_cover(st, author, spine), f"kdp_cover_{paper}")
        out = KDP / f"AP-Biology-Unit-5-Heredity-KDP-Cover-{paper}.pdf"
        with open(out, "wb") as f:
            cw = PdfWriter(); cw.add_page(pdf.pages[0]); cw.write(f)
        normalize(out, 2 * TRIM_W + spine + 2 * BLEED)
        print(f"Cover ({paper}): spine {spine:.3f} in, {2 * TRIM_W + spine + 2 * BLEED:.3f} x {TRIM_H + 2 * BLEED} in -> {out}")

    subprocess.run(["pdftoppm", "-f", "1", "-l", "1", "-scale-to-y", "2560", "-scale-to-x", "-1", "-jpeg",
                    "-jpegopt", "quality=92", str(SRC), str(KDP / "kc")], check=True, stderr=subprocess.DEVNULL)
    kc = next(KDP.glob("kc*.jpg")); kc.rename(KDP / "AP-Biology-Unit-5-Heredity-Kindle-Cover.jpg")
    print("Kindle cover:", Image.open(KDP / "AP-Biology-Unit-5-Heredity-Kindle-Cover.jpg").size)

if __name__ == "__main__":
    main()
