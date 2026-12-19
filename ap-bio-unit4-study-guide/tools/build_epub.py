"""Build the Kindle eBook (reflowable EPUB 3) and the Kindle cover JPG for the Unit 4 guide.

Usage: python3 build.py && python3 tools/cover_wrap.py && python3 tools/build_epub.py
- Renders .build/final.html in Chromium, writes counters (question numbers, answer letters, figure
  numbers) into the text, and captures complex layouts (inline SVG, SVG images, mind maps,
  task-sheet grids, mitosis stage rows, step rows) as PNG, because Kindle's CSS support is limited.
- Splits the book into chapters at top-level sections, with an EPUB 3 nav and an NCX.
- Cover: the front panel of output/AP-Biology-Unit-4-Cover-Wrap.pdf, 2560 px tall.
Outputs: output/AP-Biology-Unit-4-Study-Guide-Kindle.epub, output/AP-Biology-Unit-4-Study-Guide-Kindle-Cover.jpg
"""
import html, json, os, re, shutil, subprocess, uuid, zipfile
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import unquote, urlparse

import pypdfium2
from bs4 import BeautifulSoup
from lxml import etree
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT, BUILD = ROOT / "output", ROOT / ".build"
BOOK = os.environ.get("BOOK", "guide")      # guide (study guide) or exams (practice-exam booklet)
EXAMS = BOOK == "exams"
SRC_HTML = BUILD / ("exams/final.html" if EXAMS else "final.html")
WORK = BUILD / ("epub-exams" if EXAMS else "epub")
SHOTS = BUILD / ("epub-exams-shots" if EXAMS else "epub-shots")
AUTHOR = os.environ.get("GUIDE_AUTHOR", "DAVID SREERAMA")
TITLE = "AP Biology Unit 4: Cell Communication and Cell Cycle"
SUBTITLE = "3 Full-Length Practice Exams" if EXAMS else "The Comprehensive Study Guide"
YEAR = "2026"
STEM = "AP-Biology-Unit-4-Practice-Exams" if EXAMS else "AP-Biology-Unit-4-Study-Guide"
EPUB = OUT / f"{STEM}-Kindle.epub"
COVER_JPG = OUT / f"{STEM}-Kindle-Cover.jpg"
WRAP_PDF = OUT / ("AP-Biology-Unit-4-Practice-Exams-Cover-Wrap-Premium-Color.pdf" if EXAMS else "AP-Biology-Unit-4-Cover-Wrap-Premium-Color.pdf")
B, TW, TH = 0.125, 8.5, 11.0

PREP_JS = r"""
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const [src, shots, out, perSection] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 700, height: 1000 }, deviceScaleFactor: 2 });
  await p.goto('file://' + src, { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  const n = await p.evaluate((perSection) => {
    const T = (el) => el.textContent.replace(/\s+/g, ' ').trim();
    // 1. write CSS-generated numbering into the text
    let fig = 0; const secFig = new Map();
    document.querySelectorAll('figure').forEach((f) => {
      const cap = f.querySelector('figcaption'); if (!cap) return;
      const q = f.closest('.qsec');
      let num;
      if (!q) num = ++fig;
      else if (perSection === '1') { num = (secFig.get(q) || 0) + 1; secFig.set(q, num); }
      else num = 1;
      const s = document.createElement('b'); s.textContent = 'Figure ' + num + '. ';
      cap.prepend(s);
    });
    document.querySelectorAll('.quiz').forEach((qz) => {
      let k = 0;
      qz.querySelectorAll(':scope > .q').forEach((q) => {
        const st = q.querySelector('.stem'); const s = document.createElement('b'); s.textContent = (++k) + '. '; st.prepend(s);
        q.querySelectorAll('ol.ch > li').forEach((li, i) => { const x = document.createElement('b'); x.textContent = '(' + 'ABCD'[i] + ') '; li.prepend(x); });
      });
    });
    document.querySelectorAll('ol.parts > li').forEach((li, i, all) => {
      const idx = [...li.parentElement.children].indexOf(li);
      const x = document.createElement('b'); x.textContent = '(' + 'ABCDEFGH'[idx] + ') '; li.prepend(x);
    });
    // 2. mark visuals to capture
    const sel = ['.mmap', '.ts-grid', '.stage', '.hflow', '.c5-panel'];
    const marked = [];
    const mark = (el) => { if (el.closest('[data-shot]')) return; el.setAttribute('data-shot', String(marked.length + 1)); marked.push(el); };
    document.querySelectorAll(sel.join(',')).forEach(mark);
    document.querySelectorAll('svg').forEach((s) => { if (!s.closest('[data-shot]') && !s.closest('.cover')) mark(s); });
    document.querySelectorAll('img').forEach((im) => { if (/\.svg$/i.test(im.getAttribute('src') || '') && !im.closest('[data-shot]') && !im.closest('.cover')) mark(im); });
    document.querySelectorAll('.stim .grid3').forEach(mark);
    return marked.length;
  }, perSection);
  for (let i = 1; i <= n; i++) {
    const loc = p.locator(`[data-shot="${i}"]`);
    await loc.scrollIntoViewIfNeeded();
    await loc.screenshot({ path: `${shots}/s${i}.png` });
  }
  await p.evaluate(() => document.querySelectorAll('[data-shot]').forEach((el) => {
    const img = document.createElement('img'); img.setAttribute('src', 'SHOT:' + el.getAttribute('data-shot'));
    const cap = el.closest('figure') && el.closest('figure').querySelector('figcaption');
    img.setAttribute('alt', cap ? cap.textContent.replace(/\s+/g, ' ').trim().slice(0, 200) : 'Diagram');
    el.replaceWith(img);
  }));
  fs.writeFileSync(out, await p.evaluate(() => document.body.innerHTML));
  await b.close();
})();
"""

CSS = """
body { font-family: serif; line-height: 1.45; margin: 0 0.4em; }
h1 { font-family: sans-serif; font-size: 1.6em; line-height: 1.2; margin: 0.6em 0 0.5em; color: #0b5c6b; }
h2 { font-family: sans-serif; font-size: 1.25em; margin: 1.3em 0 0.4em; border-bottom: 2px solid #0b5c6b; padding-bottom: 0.15em; color: #0b5c6b; page-break-after: avoid; }
h3 { font-family: sans-serif; font-size: 1.08em; margin: 1.1em 0 0.3em; page-break-after: avoid; }
h4 { font-family: sans-serif; font-size: 1em; margin: 0.9em 0 0.3em; color: #0b5c6b; }
p { margin: 0 0 0.6em; text-indent: 0; }
.eyebrow, .k, .lbl { font-family: sans-serif; font-size: 0.8em; letter-spacing: 0.1em; text-transform: uppercase; color: #d9661a; font-weight: bold; margin: 0; }
.tnum { font-family: sans-serif; font-size: 2.4em; font-weight: bold; color: #9fc3cb; line-height: 1; margin-top: 0.4em; }
.ced span { font-family: sans-serif; font-size: 0.75em; background-color: #e3f1f3; color: #0b5c6b; padding: 0 0.3em; margin-right: 0.3em; }
.joke { border: 1px solid #e8d77a; background-color: #fff6c9; padding: 0.5em 0.7em; margin: 0.8em 0; font-family: sans-serif; font-size: 0.85em; }
.joke i { display: block; font-style: normal; font-weight: bold; margin-top: 0.3em; }
.box { border: 1px solid #c9d3d6; padding: 0.5em 0.7em; margin: 1em 0; }
.box.targets { background-color: #e3f1f3; border-left: 5px solid #0b5c6b; }
.box.mis { background-color: #fdecea; border-left: 5px solid #b3261e; }
.box.dyk { background-color: #e8f0fb; border-left: 5px solid #1f5fa8; }
.box.mnem { background-color: #f2ebfa; border: 1px dashed #6a3d9a; }
.box.tip { background-color: #e9f5ea; border-left: 5px solid #2e7d32; }
.box.scope { background-color: #f3f3f3; }
.box.big { background-color: #fdf0e6; border-left: 5px solid #d9661a; }
.box.sci { border: 1px solid #0b5c6b; }
.label { font-family: sans-serif; font-size: 0.8em; font-weight: bold; letter-spacing: 0.08em; text-transform: uppercase; margin: 0 0 0.4em; }
.mn-big { font-family: sans-serif; font-weight: bold; color: #6a3d9a; }
table { border-collapse: collapse; width: 100%; margin: 0.6em 0 1em; font-size: 0.85em; }
th { background-color: #0b5c6b; color: #fff; font-family: sans-serif; text-align: left; padding: 0.3em; }
td { border-bottom: 1px solid #bbb; padding: 0.3em; vertical-align: top; }
figure { margin: 1em 0; text-align: center; }
img { max-width: 100%; height: auto; }
figcaption { font-family: sans-serif; font-size: 0.8em; text-align: left; margin-top: 0.3em; }
.credit { display: block; color: #777; font-size: 0.9em; }
.flow .st { border: 1px solid #0b5c6b; padding: 0.4em 0.6em; margin: 0.2em 0; }
.flow .st b.h { display: block; color: #0b5c6b; font-family: sans-serif; }
.flow .ar { text-align: center; color: #0b5c6b; font-weight: bold; margin: 0.1em 0; }
.subunit .ttl { font-family: sans-serif; font-size: 1.8em; font-weight: bold; color: #0b5c6b; margin: 0.3em 0; }
.subunit .topics { font-family: sans-serif; font-weight: bold; border-left: 4px solid #d9661a; padding-left: 0.6em; margin: 0.6em 0; }
.qhead { background-color: #0b5c6b; color: #fff; padding: 0.6em 0.8em; margin: 0.6em 0; }
.qhead .t { font-family: sans-serif; font-size: 1.4em; font-weight: bold; }
.qhead .k { color: #ffd2bf; }
.q { margin: 0 0 1.1em; }
.q .stem { margin-bottom: 0.3em; }
.q ol.ch, ol.parts { list-style: none; padding-left: 0.6em; }
.q ol.ch li { margin-bottom: 0.2em; }
.stim { border: 1px solid #b9c9cd; background-color: #f8fbfb; padding: 0.5em 0.7em; margin: 0.6em 0 1em; }
.fh { font-family: sans-serif; font-weight: bold; background-color: #d9661a; color: #fff; padding: 0.1em 0.4em; }
.ftype { font-family: sans-serif; font-size: 0.8em; font-weight: bold; color: #d9661a; margin-left: 0.4em; }
.keybar span { font-family: sans-serif; font-weight: bold; margin-right: 0.6em; white-space: nowrap; display: inline-block; }
.stim .sh { font-family: sans-serif; font-weight: bold; color: #0b5c6b; margin-bottom: 0.3em; }
.key { font-family: sans-serif; font-weight: bold; background-color: #d9661a; color: #fff; padding: 0 0.3em; }
.pt { font-family: sans-serif; font-weight: bold; color: #2e7d32; }
.wq { margin: 0 0 0.8em; }
.wq .n { font-family: sans-serif; color: #0b5c6b; }
.cmp-topic { font-family: sans-serif; font-size: 0.75em; background-color: #d9661a; color: #fff; padding: 0 0.3em; }
.cmp-vs { color: #d9661a; font-style: italic; }
.mm-topic { font-family: sans-serif; font-size: 0.8em; color: #d9661a; font-weight: bold; margin-right: 0.4em; }
.mm-title { font-family: sans-serif; font-size: 1.25em; font-weight: bold; color: #0b5c6b; }
.small { font-size: 0.85em; }
.center { text-align: center; }
.title-block { text-align: center; margin-top: 2em; }
.title-block .big { font-family: sans-serif; font-size: 2em; font-weight: bold; color: #0b5c6b; margin: 0.4em 0; }
.tag { font-family: sans-serif; font-size: 0.75em; font-weight: bold; color: #6a3d9a; background-color: #f2ebfa; padding: 0 0.3em; }
.exam-divider { text-align: center; margin-top: 3em; }
.exam-divider .l { font-family: sans-serif; font-size: 0.85em; font-weight: bold; letter-spacing: 0.2em; color: #d9661a; }
.exam-divider .n { font-family: sans-serif; font-size: 3em; font-weight: bold; color: #0b5c6b; margin: 0.2em 0; }
.exam-divider .d { font-family: sans-serif; font-size: 1.2em; font-weight: bold; }
.exam-divider .rules { margin-top: 1.5em; }
.title-block .author { font-family: sans-serif; font-weight: bold; letter-spacing: 0.1em; margin-top: 2em; }
"""

def xhtml(title, body):
    doc = (f'<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE html>\n'
           f'<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="en" xml:lang="en">\n'
           f'<head><meta charset="utf-8"/><title>{html.escape(title)}</title><link rel="stylesheet" type="text/css" href="style.css"/></head>\n'
           f'<body>\n{body}\n</body></html>\n')
    return doc

def prepare():
    shutil.rmtree(SHOTS, ignore_errors=True); SHOTS.mkdir(parents=True)
    js = BUILD / "epub-prep.js"; js.write_text(PREP_JS)
    out = BUILD / "epub-body.html"
    subprocess.run(["node", str(js), str(SRC_HTML), str(SHOTS), str(out), "1" if EXAMS else "0"], check=True)
    return out.read_text()

def clean(soup):
    if EXAMS:
        for li in soup.select("ol.parts > li"):
            if li.select_one(".grid-paper"):
                li.append(" (Draw your graph on graph paper.)")
        for el in soup.select(".bubble-sheet"):
            sec = el.find_parent("section")
            for p_ in sec.find_all("p"):
                p_.decompose()
            el.replace_with(BeautifulSoup('<p>In this Kindle edition, number a sheet of paper from 1 to 60 and write one letter (A, B, C or D) for each question. '
                                          'Time Section I for 90 minutes, then check your answers with the key at the back of the book.</p>', "html.parser"))
        for el in soup.select(".lns"):
            el.decompose()
    for sel in [".toc", ".cover", ".dots", ".lines", ".grid-paper", ".c5-dot", "style", "script", ".title-page"]:
        for el in soup.select(sel):
            el.decompose()
    for el in soup.select(".blank"):
        el.replace_with("__________")
    for el in soup.find_all(True):
        for a in ("style", "data-toc", "data-shot", "width", "height", "viewbox", "xmlns", "preserveaspectratio"):
            if a in el.attrs:
                del el[a]
        if el.name in ("svg", "slot"):
            el.decompose()
    # rewrite print-only instructions
    for el in soup.find_all(string=re.compile(r"Construct an appropriately labeled graph|on the grid")):
        el.replace_with(el.replace("on the grid", "on graph paper"))

def collect_images(soup, img_dir):
    img_dir.mkdir(parents=True, exist_ok=True)
    names, seen = [], {}
    for im in soup.find_all("img"):
        src = im.get("src", "")
        if src.startswith("SHOT:"):
            path = SHOTS / f"s{src[5:]}.png"
        elif src.startswith("file://"):
            path = Path(unquote(urlparse(src).path))
        else:
            im.decompose(); continue
        if not path.exists():
            im.decompose(); continue
        if str(path) not in seen:
            pic = Image.open(path)
            # JPEG keeps the file small (KDP charges delivery per MB); keep PNG only for small line art
            small_line_art = path.suffix.lower() == ".png" and pic.width * pic.height < 250_000
            ext = "png" if small_line_art else "jpg"
            name = f"img{len(seen) + 1:03d}.{ext}"
            if pic.mode in ("RGBA", "LA", "P"):
                bgimg = Image.new("RGB", pic.size, "white"); pic = pic.convert("RGBA"); bgimg.paste(pic, mask=pic.split()[-1]); pic = bgimg
            pic = pic.convert("RGB")
            if pic.width > 1100:
                pic = pic.resize((1100, round(pic.height * 1100 / pic.width)), Image.LANCZOS)
            if ext == "png":
                pic.save(img_dir / name, optimize=True)
            else:
                pic.save(img_dir / name, quality=80, optimize=True, progressive=True)
            seen[str(path)] = name; names.append(name)
        im["src"] = f"images/{seen[str(path)]}"
        if not im.get("alt"):
            im["alt"] = "Illustration"
    return names

def section_title(sec):
    if "subunit" in (sec.get("class") or []):
        lbl, ttl = sec.select_one(".lbl"), sec.select_one(".ttl")
        if lbl and ttl:
            return f"{lbl.get_text(strip=True)}: {ttl.get_text(' ', strip=True)}"
    if "exam-divider" in (sec.get("class") or []):
        n = sec.select_one(".n")
        if n:
            return f"Practice {n.get_text(strip=True)}"
    for sel in ["h1", ".qhead .t", ".ttl", ".mm-head"]:
        el = sec.select_one(sel)
        if el:
            t = el.get_text(" ", strip=True)
            return re.sub(r"\s+", " ", t)
    return ""

def make_cover():
    pdf = pypdfium2.PdfDocument(WRAP_PDF)
    page = pdf[0]; w_in = page.get_width() / 72
    spine = w_in - 2 * B - 2 * TW
    img = page.render(scale=2560 / (TH * 72)).to_pil().convert("RGB")
    px = img.width / w_in
    left = (B + TW + spine) * px
    img.crop((round(left), round(B * px), round(left + TW * px), round((B + TH) * px))).save(COVER_JPG, "JPEG", quality=92)

def build():
    shutil.rmtree(WORK, ignore_errors=True)
    (WORK / "META-INF").mkdir(parents=True); oebps = WORK / "OEBPS"; oebps.mkdir()
    body = prepare().replace("{{AUTHOR}}", html.escape(AUTHOR))
    soup = BeautifulSoup(body, "html.parser")
    clean(soup)
    images = collect_images(soup, oebps / "images")

    chapters = [("title.xhtml", TITLE,
        f'<section class="title-block"><p class="eyebrow">AP&#174; Biology &#183; Unit 4</p><p class="big">Cell Communication and Cell Cycle</p>'
        + (f'<p class="big">{SUBTITLE}</p><p>180 AP-style multiple-choice questions, 18 free-response questions, scoring guidelines and full answer explanations</p>'
           if EXAMS else f'<p>{SUBTITLE}: lessons, diagrams, practice questions, mind maps and full answer explanations</p>')
        + f'<p class="author">{html.escape(AUTHOR)}</p><p class="small">AP&#174; is a registered trademark of the College Board, which is not affiliated with this book.</p>'
        f'<p class="small">Copyright &#169; {YEAR} {html.escape(AUTHOR)}. All rights reserved.</p></section>')]
    n = 0
    for sec in soup.find_all("section", recursive=False):
        if not sec.get_text(strip=True) and not sec.find("img"):
            continue
        title = section_title(sec)
        if "mmpage" in (sec.get("class") or []) and chapters[-1][1] == "Mind Maps":
            f, t, b = chapters[-1]; chapters[-1] = (f, t, b + "\n" + str(sec)); continue
        if not title:
            f, t, b = chapters[-1]; chapters[-1] = (f, t, b + "\n" + str(sec)); continue
        n += 1
        chapters.append((f"ch{n:02d}.xhtml", title, str(sec)))
    for fname, title, b in chapters:
        doc = xhtml(title, b)
        doc = re.sub(r"<(img|br|hr|meta|link|col|wbr)\b([^>]*?)(?<!/)>", r"<\1\2/>", doc)
        doc = doc.replace("&nbsp;", "&#160;")
        etree.fromstring(doc.encode("utf-8"))
        (oebps / fname).write_text(doc)
    (oebps / "style.css").write_text(CSS)

    toc = [c for c in chapters if c[0] != "title.xhtml"]
    nav = (f'<nav epub:type="toc" id="toc"><h1>Contents</h1><ol>'
           + "".join(f'<li><a href="{f}">{html.escape(t)}</a></li>' for f, t, _ in toc) + '</ol></nav>'
           f'<nav epub:type="landmarks" hidden=""><ol><li><a epub:type="cover" href="cover.xhtml">Cover</a></li>'
           f'<li><a epub:type="toc" href="nav.xhtml">Contents</a></li><li><a epub:type="bodymatter" href="{toc[0][0]}">Start</a></li></ol></nav>')
    (oebps / "nav.xhtml").write_text(xhtml("Contents", nav))
    book_id = f"urn:uuid:{uuid.uuid5(uuid.NAMESPACE_URL, ('ap-bio-unit4-practice-exams/' if EXAMS else 'ap-bio-unit4-study-guide/') + AUTHOR)}"
    (oebps / "toc.ncx").write_text(
        f'<?xml version="1.0" encoding="utf-8"?><ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1">'
        f'<head><meta name="dtb:uid" content="{book_id}"/></head><docTitle><text>{html.escape(TITLE)}</text></docTitle><navMap>'
        + "".join(f'<navPoint id="np{i}" playOrder="{i}"><navLabel><text>{html.escape(t)}</text></navLabel><content src="{f}"/></navPoint>'
                  for i, (f, t, _) in enumerate(toc, 1)) + '</navMap></ncx>')

    make_cover()
    (oebps / "images" / "cover.jpg").write_bytes(COVER_JPG.read_bytes())
    (oebps / "cover.xhtml").write_text(xhtml("Cover", '<div class="center"><img src="images/cover.jpg" alt="Cover"/></div>'))
    mt = lambda f: "image/png" if f.endswith(".png") else "image/jpeg"
    manifest = ['<item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>',
                '<item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml"/>',
                '<item id="css" href="style.css" media-type="text/css"/>',
                '<item id="cover-image" href="images/cover.jpg" media-type="image/jpeg" properties="cover-image"/>',
                '<item id="cover" href="cover.xhtml" media-type="application/xhtml+xml"/>']
    manifest += [f'<item id="{f[:-6]}" href="{f}" media-type="application/xhtml+xml"/>' for f, *_ in chapters]
    manifest += [f'<item id="i{im.split(".")[0]}" href="images/{im}" media-type="{mt(im)}"/>' for im in images]
    spine = ['<itemref idref="cover" linear="no"/>', '<itemref idref="title"/>', '<itemref idref="nav"/>']
    spine += [f'<itemref idref="{f[:-6]}"/>' for f, *_ in chapters[1:]]
    modified = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    (oebps / "content.opf").write_text(f'''<?xml version="1.0" encoding="utf-8"?>
<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="bookid" xml:lang="en">
  <metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
    <dc:identifier id="bookid">{book_id}</dc:identifier>
    <dc:title>{html.escape(TITLE + (": " + SUBTITLE if EXAMS else ""))}</dc:title>
    <dc:creator>{html.escape(AUTHOR)}</dc:creator>
    <dc:language>en</dc:language>
    <dc:rights>Copyright {YEAR} {html.escape(AUTHOR)}. All rights reserved.</dc:rights>
    <meta property="dcterms:modified">{modified}</meta>
    <meta name="cover" content="cover-image"/>
  </metadata>
  <manifest>
    {chr(10).join(manifest)}
  </manifest>
  <spine toc="ncx">
    {chr(10).join(spine)}
  </spine>
</package>
''')
    (WORK / "META-INF" / "container.xml").write_text(
        '<?xml version="1.0" encoding="utf-8"?><container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">'
        '<rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/></rootfiles></container>')
    EPUB.unlink(missing_ok=True)
    with zipfile.ZipFile(EPUB, "w") as z:
        z.writestr(zipfile.ZipInfo("mimetype"), "application/epub+zip", compress_type=zipfile.ZIP_STORED)
        for p in sorted(WORK.rglob("*")):
            if p.is_file():
                z.write(p, p.relative_to(WORK).as_posix(), compress_type=zipfile.ZIP_DEFLATED)
    print(f"EPUB: {EPUB} ({len(chapters)} chapters, {len(images)} images, {EPUB.stat().st_size / 1e6:.1f} MB)")

if __name__ == "__main__":
    build()
