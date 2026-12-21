"""Assemble the complete AP Biology Unit 5 book: one PDF holding every Unit 5 document.

  Front cover (Unit 1 house style)
  Part I    Study guide: contents, lessons, review toolkits, practice, answers, credits (guide pages 2..N)
  Part II   Mind maps, flowcharts, misconceptions and Do You Know? (6 Word documents)
  Part III  "Who Am I?" identity challenge (Word document)
  Part IV   Flash cards (duplex print-and-cut deck)
  Back cover
Part dividers start on right-hand (odd) pages; Notes pages pad where needed. Pages after the guide
get a book page number in the outer corner, and the PDF gets a bookmark outline built from the Contents.

Usage: python3 book/build_book.py [--skip-guide]
"""
import html, io, json, os, re, subprocess, sys
from pathlib import Path
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas

BOOK = Path(__file__).resolve().parent
ROOT = BOOK.parent
sys.path.insert(0, str(BOOK))
from layout import layout, DOCPDF, MINDMAPS, WHOAMI  # noqa: E402
import cover  # noqa: E402

BUILD, OUT = ROOT / ".build", ROOT / "output"
REV = ROOT / "revision" / "out"
AUTHOR = os.environ.get("GUIDE_AUTHOR", "DAVID SREERAMA")
BOOK_PDF = OUT / "AP-Biology-Unit-5-Heredity-Complete-Study-Guide.pdf"

def convert_docx():
    DOCPDF.mkdir(parents=True, exist_ok=True)
    srcs = [REV / "AP_Biology_Unit5_MindMaps_Flowcharts" / f"{s}.docx" for s, _ in MINDMAPS] + [REV / f"{WHOAMI}.docx"]
    todo = [s for s in srcs if not (DOCPDF / (s.stem + ".pdf")).exists() or (DOCPDF / (s.stem + ".pdf")).stat().st_mtime < s.stat().st_mtime]
    if todo:
        subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(DOCPDF), *map(str, todo)],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def stats():
    import importlib.util
    def load(p):
        sp = importlib.util.spec_from_file_location(p.stem, p); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
    q = [load(p) for p in sorted((ROOT / "questions").glob("lesson*.py"))]
    cum = load(ROOT / "questions" / "cumulative.py")
    r = [load(p) for p in sorted((ROOT / "review").glob("lesson*.py"))]
    c = json.loads((ROOT / "revision" / "content.json").read_text())
    w = json.loads((ROOT / "revision" / "whoami.json").read_text())
    st = dict(mcq=sum(len(m.MCQ) for m in q), frq=sum(len(m.FRQ) for m in q) + len(cum.FRQ),
              problems=sum(len(l[2]) for m in r for l in m.LEVELS), cards=sum(len(m.CARDS) for m in r),
              misc=sum(len(l["misconceptions"]) for l in c["lessons"]), dyk=sum(len(l["dyk"]) for l in c["lessons"]),
              whoami=sum(len(p[1]) for t in w for p in t["parts"]))
    st["questions"] = (st["mcq"] + st["frq"] + st["problems"]) // 5 * 5
    return st

DIVIDERS = {
    2: ("Mind Maps, Flowcharts, Misconceptions &amp; Do You Know?",
        "Visual one-page summaries of every lesson. Read each mind map from the centre outward, trace the flowcharts step by step, then test yourself on the misconceptions and Do You Know? facts.",
        [t for _, t in MINDMAPS]),
    3: ("&ldquo;Who Am I?&rdquo; Identity Challenge",
        "180 identity clues across Topics 5.1&ndash;5.6, from foundational vocabulary to structure-function, application and figure-based clues. The answer key follows the question sets.",
        ["Part A: Foundational vocabulary", "Part B: Structure, function and process", "Part C: Application and scenario clues", "Part D: Visual identification (figures A&ndash;E)", "Score tracker and complete answer key"]),
    4: ("Flash Cards",
        "120 cards, 24 per lesson, colour-coded by lesson. Print double-sided, flip on the long edge, at actual size, then cut on the dashed lines: every answer lands behind its question.",
        ["Lesson 1: Meiosis and Genetic Diversity", "Lesson 2: Mendelian Genetics", "Lesson 3: Non-Mendelian Genetics", "Lesson 4: Environmental Effects on Phenotype", "Lesson 5: Chromosomal Inheritance"]),
}

def render(html_text, name):
    src = BUILD / f"{name}.html"; out = BUILD / f"{name}.pdf"
    src.write_text(html_text)
    subprocess.run(["node", str(BUILD / "render.js"), str(src), str(out)], check=True)
    return PdfReader(str(out))

# An embedded TrueType font: KDP rejects PDFs with non-embedded fonts (such as base-14 Helvetica).
from reportlab.pdfbase import pdfmetrics  # noqa: E402
from reportlab.pdfbase.ttfonts import TTFont  # noqa: E402
STAMP_FONT = "DejaVuSans-Bold"
pdfmetrics.registerFont(TTFont(STAMP_FONT, "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))

def stamp(page, num):
    """Book page number in the outer corner (right on odd pages, left on even)."""
    page.transfer_rotation_to_content()
    w, h = float(page.mediabox.width), float(page.mediabox.height)
    buf = io.BytesIO(); c = canvas.Canvas(buf, pagesize=(w, h), initialFontName=STAMP_FONT)
    label = f"UNIT 5  \u2022  {num}"
    c.setFont(STAMP_FONT, 7.5); tw = c.stringWidth(label, STAMP_FONT, 7.5)
    bw, bh, y = tw + 14, 13, 24          # kept inside KDP's 0.375in safe zone
    x = w - 32 - bw if num % 2 else 32
    c.setFillColorRGB(13 / 255, 43 / 255, 51 / 255); c.roundRect(x, y, bw, bh, 3, stroke=0, fill=1)
    c.setFillColorRGB(242 / 255, 179 / 255, 61 / 255); c.drawString(x + 7, y + 3.8, label)
    c.save(); buf.seek(0)
    page.merge_page(PdfReader(buf).pages[0])

def outline_tree(toc):
    """Parts and entries in Contents order, from src/00-front.html."""
    front = (ROOT / "src" / "00-front.html").read_text()
    seg = front[front.index('<section class="toc">'):front.index("</section>", front.index('<section class="toc">'))]
    tree = []
    for m in re.finditer(r'<li class="(part|sub)"><span>(.*?)</span>(?:<span class="dots"></span><span class="pg" data-toc="([^"]+)"></span>)?', seg):
        kind, label, key = m.groups()
        label = re.sub(r"<[^>]+>", "", html.unescape(label))
        if kind == "part": tree.append([label, []])
        elif key and tree: tree[-1][1].append((label, toc.get(html.unescape(key))))
    return tree

def main():
    convert_docx()
    subprocess.run([sys.executable, str(ROOT / "tools" / "build_flashcards.py")], check=True)
    if "--skip-guide" not in sys.argv:
        subprocess.run([sys.executable, str(ROOT / "build.py")], check=True)
    guide = PdfReader(str(OUT / "AP-Biology-Unit-5-Heredity-Study-Guide.pdf"))
    n = len(guide.pages)
    items, toc_extra, total = layout(n)
    st = stats()

    pieces = [cover.front(html.escape(AUTHOR), st)]
    idx = {"front": 0}
    for kind, arg, first in items:
        if kind == "divider":
            t, b, li = DIVIDERS[arg]; idx[("divider", arg)] = len(pieces)
            pieces.append(cover.divider(arg, t, b, li, f"PAGES {first}&ndash;{next((f2 for k2, a2, f2 in items if f2 > first and k2 in ('divider', 'back', 'notes')), total + 1) - 1}"))
        elif kind == "notes":
            idx[("notes", first)] = len(pieces); pieces.append(cover.notes())
        elif kind == "back":
            idx["back"] = len(pieces); pieces.append(cover.back(st, AUTHOR))
    toc = json.loads((BUILD / "toc.json").read_text()); toc.update(toc_extra)
    idx["notice"] = len(pieces); pieces.append(cover.notice(AUTHOR, toc.get("Image Credits", "")))
    extras = render(cover.page("".join(pieces)), "book_extras")

    w = PdfWriter()
    w.add_page(extras.pages[idx["front"]])
    for p in guide.pages[1:]: w.add_page(p)
    for kind, arg, first in items:
        if kind == "divider": w.add_page(extras.pages[idx[("divider", arg)]])
        elif kind == "notes": w.add_page(extras.pages[idx[("notes", first)]]); stamp(w.pages[-1], first)
        elif kind == "back": w.add_page(extras.pages[idx["back"]])
        elif kind == "pdf":
            for i, p in enumerate(PdfReader(str(arg)).pages):
                w.add_page(p); stamp(w.pages[-1], first + i)
    assert len(w.pages) == total, (len(w.pages), total)
    # Copyright block on the last Contents page (book page 4), whose lower half is empty.
    assert "PART IV" in w.pages[3].extract_text().upper(), "page 4 is no longer the last Contents page"
    w.pages[3].merge_page(extras.pages[idx["notice"]])
    w.add_outline_item("Front Cover", 0); w.add_outline_item("Contents", 1)
    part1 = w.add_outline_item("Part I \u2022 Study Guide", (toc.get("How to Use This Guide") or 4) - 1)
    for label, entries in outline_tree(toc):
        top = label.startswith("Part ")
        pg = next((p for _, p in entries if p), None)
        if pg is None: continue
        parent = w.add_outline_item(label, pg - 1, parent=None if top else part1)
        for lab, p in entries:
            if p: w.add_outline_item(lab, p - 1, parent=parent)
    w.add_outline_item("Back Cover", total - 1)
    w.page_mode = "/UseOutlines"
    w.add_metadata({"/Title": "AP Biology Unit 5: Heredity - The Complete Study Guide", "/Author": AUTHOR,
                    "/Subject": "AP Biology Unit 5 Heredity (Topics 5.1-5.6)"})
    with open(BOOK_PDF, "wb") as f: w.write(f)
    print(f"Book: {total} pages -> {BOOK_PDF}")
    print("Layout:", [(k, (a.name if hasattr(a, 'name') else a), p) for k, a, p in items])
    print("Stats:", st)

if __name__ == "__main__":
    main()
