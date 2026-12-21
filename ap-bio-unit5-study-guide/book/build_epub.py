"""Kindle eBook (reflowable EPUB 3) of the complete Unit 5 book.

Usage: python3 book/build_epub.py   (run book/build_kdp.py first: it makes the Kindle cover JPG)
Output: output/kdp/AP-Biology-Unit-5-Heredity-Kindle.epub

Part I comes from the same src/*.html as the print guide (same text, Punnett squares and figures).
Parts II-IV are generated from the structured data behind the Word files (revision/content.json,
revision/whoami.json) and the flash cards (review/lessonN.py), so they reflow properly.
Print-only material is adapted:
  - write-in lines and the graph grid are removed ("on graph paper" instead of "on the grid");
  - question numbers and choice letters are written into the text (CSS counters are unreliable on Kindle);
  - each practice set links to its answers, and flash cards link to their answers.
SVG diagrams are rasterised to PNG, because Kindle's support for SVG in reflowable books is unreliable.
"""
import html, json, os, re, shutil, subprocess, sys, uuid, zipfile
from datetime import datetime, timezone
from pathlib import Path
from bs4 import BeautifulSoup, Comment
from PIL import Image

BOOK = Path(__file__).resolve().parent
ROOT = BOOK.parent
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(BOOK))
import build as guide  # noqa: E402  (the print guide's builder: Punnett squares, image resolution)

AUTHOR = guide.AUTHOR
NAME = AUTHOR.title()
YEAR = "2026"
TITLE = "AP Biology Unit 5: Heredity"
SUBTITLE = "The Complete Study Guide"
LANG = "en"
KDP = ROOT / "output" / "kdp"
EPUB = KDP / "AP-Biology-Unit-5-Heredity-Kindle.epub"
COVER_JPG = KDP / "AP-Biology-Unit-5-Heredity-Kindle-Cover.jpg"
WORK = ROOT / ".build" / "epub"
OEBPS = WORK / "OEBPS"; IMGD = OEBPS / "images"
MAXW = 1200   # px: widest image stored in the eBook

REWORDS = [
    ("On the grid, <b>construct</b>", "On graph paper, <b>construct</b>"),
    ("graph on the grid that represents", "graph on graph paper that represents"),
    ("at the back of the guide", "at the end of this book"),
    ("Can-do checklist: tick each one you can do without your notes", "Can-do checklist: check off (in a notebook) each one you can do without your notes"),
]

CSS = """
body { font-family: serif; line-height: 1.45; margin: 0 0.3em; }
h1 { font-family: sans-serif; font-size: 1.55em; line-height: 1.2; margin: 0.4em 0 0.5em; color: #0b5d6b; }
h2 { font-family: sans-serif; font-size: 1.25em; margin: 1.3em 0 0.4em; border-bottom: 2px solid #f2b33d; padding-bottom: 0.15em; page-break-after: avoid; }
h3 { font-family: sans-serif; font-size: 1.08em; margin: 1.1em 0 0.3em; color: #0b5d6b; page-break-after: avoid; }
h4 { font-family: sans-serif; font-size: 1em; margin: 0.9em 0 0.3em; page-break-after: avoid; }
p { margin: 0 0 0.6em; text-indent: 0; }
ul, ol { margin: 0.3em 0 0.8em; padding-left: 1.3em; }
li { margin-bottom: 0.25em; }
sup, sub { font-size: 0.7em; line-height: 0; }
.kick { font-family: sans-serif; font-size: 0.8em; font-weight: bold; letter-spacing: 0.12em; text-transform: uppercase; color: #b9780f; margin: 0; }
.subt { font-family: sans-serif; font-size: 1.05em; color: #444; margin: 0 0 1em; }
.box { border: 1px solid #9ab; border-left: 5px solid #0b5d6b; padding: 0.5em 0.7em; margin: 1em 0; background-color: #f1f7f8; }
.box.misc { border-left-color: #b3261e; background-color: #fdeceb; }
.box.tip { border-left-color: #2e7d32; background-color: #edf7ee; }
.box.dyk { border-left-color: #1d5fa8; background-color: #e8f0fb; }
.box.mnem { border-left-color: #6a3d9a; background-color: #f2ecf9; }
.box.ex { border-left-color: #b9780f; background-color: #fff7e6; }
.box.lo, .box.sum { border-left-color: #0b5d6b; }
.label { font-family: sans-serif; font-size: 0.8em; font-weight: bold; letter-spacing: 0.1em; text-transform: uppercase; margin: 0 0 0.4em; }
.wrong { color: #b3261e; font-weight: bold; }
.right { color: #2e7d32; font-weight: bold; }
table { border-collapse: collapse; width: 100%; margin: 0.6em 0 1em; font-size: 0.85em; }
th { background-color: #0b5d6b; color: #fff; font-family: sans-serif; text-align: left; padding: 0.3em; border: 1px solid #0b5d6b; }
td { border: 1px solid #bbb; padding: 0.3em; vertical-align: top; }
table.pun { width: auto; margin: 0.6em auto; font-size: 1em; }
table.pun td, table.pun th { text-align: center; padding: 0.35em 0.6em; }
table.pun th.corner { background-color: #fff; border: none; }
table.pun .c1 { background-color: #fde2c4; } table.pun .c2 { background-color: #d8ecd5; }
table.pun .c3 { background-color: #d6e4f5; } table.pun .c4 { background-color: #eadcf3; } table.pun .c5 { background-color: #eeeeee; }
.pun-cap { font-family: sans-serif; font-size: 0.8em; text-align: center; margin-bottom: 0.8em; }
figure, .fig { margin: 1em 0; text-align: center; }
img { max-width: 100%; height: auto; }
figcaption, .cap { font-family: sans-serif; font-size: 0.8em; text-align: left; margin-top: 0.3em; }
.credit { font-family: sans-serif; font-size: 0.7em; color: #666; }
.q { margin: 0 0 1.1em; }
.q .stem { margin-bottom: 0.3em; }
div.ch { margin: 0 0 0.15em 1.2em; }
.qn { font-family: sans-serif; font-weight: bold; }
.ansref { font-family: sans-serif; font-size: 0.85em; margin: 0.4em 0 1.2em; }
.frq { margin: 1em 0 1.4em; }
.frq-h { font-family: sans-serif; font-weight: bold; color: #0b5d6b; margin: 0.8em 0 0.4em; }
.frq-h .meta { display: block; font-weight: normal; font-size: 0.8em; color: #555; }
div.part { margin: 0 0 0.5em 1.2em; }
div.pq { margin: 0 0 0.6em; }
.lvl { font-family: sans-serif; font-weight: bold; color: #b9780f; margin: 1.2em 0 0.4em; border-bottom: 1px solid #f2b33d; }
.cs-h, .cmp-t { font-family: sans-serif; font-weight: bold; color: #0b5d6b; margin: 1em 0 0.3em; }
.a { margin-bottom: 0.6em; }
.k { font-family: sans-serif; font-weight: bold; color: #0b5d6b; }
.card { margin: 0 0 0.7em; }
.title-block { text-align: center; margin-top: 2.5em; }
.title-block .big { font-family: sans-serif; font-size: 2.4em; font-weight: bold; line-height: 1.1; margin: 0.3em 0; color: #0d2b33; }
.title-block .sub { font-family: sans-serif; font-size: 1.15em; margin: 0.5em 0 1.5em; }
.title-block .author { font-family: sans-serif; font-weight: bold; letter-spacing: 0.08em; margin-top: 2em; }
.small { font-size: 0.85em; }
.center { text-align: center; }
.joke { border: 1px dashed #c9a400; background-color: #fff8d0; padding: 0.4em 0.6em; margin: 0.8em 0; font-size: 0.9em; }
.joke b { display: block; font-family: sans-serif; font-size: 0.8em; letter-spacing: 0.1em; text-transform: uppercase; color: #8a6d00; }
"""

def md(s):
    """Inline markup of the revision data: **bold**, *italic*, ^sup^, ~sub~ (strings are already HTML-safe)."""
    s = re.sub(r"<(?![a-zA-Z/!])", "&lt;", s)          # a bare "<" in text (e.g. "chi-square < critical")
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"\*(.+?)\*", r"<i>\1</i>", s)
    s = re.sub(r"\^(.+?)\^", r"<sup>\1</sup>", s)
    return re.sub(r"~(.+?)~", r"<sub>\1</sub>", s)

# ---------------------------------------------------------------- images
SHOT_JS = r"""
const { chromium } = require(process.env.PW_PATH || 'playwright');
const fs = require('fs');
(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const browser = await chromium.launch();
  const page = await browser.newPage({ deviceScaleFactor: 2, viewport: { width: 1400, height: 1000 } });
  for (const j of jobs) {
    await page.setContent(`<html><body style="margin:0;background:#fff"><img id="i" src="${j.src}" style="display:block;max-width:${j.w}px"></body></html>`);
    await page.waitForFunction(() => document.getElementById('i').complete);
    await page.evaluate(() => document.fonts.ready);
    await (await page.$('#i')).screenshot({ path: j.out });
  }
  await browser.close();
})();
"""

class Images:
    def __init__(self):
        self.files, self.svg_jobs, self.map = [], [], {}

    def add(self, path):
        """Register a source image (file path); return its eBook href."""
        path = Path(path)
        if path in self.map: return self.map[path]
        stem = re.sub(r"[^A-Za-z0-9_-]", "_", path.stem)
        if path.suffix.lower() == ".svg":
            name = f"{stem}.png"
            self.svg_jobs.append({"src": path.as_uri(), "out": str(IMGD / name), "w": 640})
        else:
            im = Image.open(path)
            has_alpha = im.mode in ("RGBA", "LA", "P") and path.suffix.lower() == ".png"
            if im.width > MAXW: im = im.resize((MAXW, round(im.height * MAXW / im.width)), Image.LANCZOS)
            if has_alpha:
                name = f"{stem}.png"; bg = Image.new("RGB", im.size, "white")
                im = im.convert("RGBA"); bg.paste(im, mask=im.split()[3]); bg.save(IMGD / name, optimize=True)
            else:
                name = f"{stem}.jpg"; im.convert("RGB").save(IMGD / name, quality=85, optimize=True)
        self.files.append(name); self.map[path] = f"images/{name}"
        return self.map[path]

    def render_svgs(self):
        if not self.svg_jobs: return
        jf = ROOT / ".build" / "epub-svg-jobs.json"; jf.write_text(json.dumps(self.svg_jobs))
        js = ROOT / ".build" / "epub-shot.js"; js.write_text(SHOT_JS)
        env = dict(os.environ); env.setdefault("PW_PATH", "playwright")
        subprocess.run(["node", str(js), str(jf)], check=True, env=env)
        for j in self.svg_jobs:   # shrink to a palette PNG: diagrams have few colours
            p = Path(j["out"]); im = Image.open(p).convert("RGB")
            if im.width > MAXW: im = im.resize((MAXW, round(im.height * MAXW / im.width)), Image.LANCZOS)
            im.quantize(colors=256, method=Image.MEDIANCUT, dither=Image.NONE).save(p, optimize=True)
            self.files.append(p.name)

# ---------------------------------------------------------------- Part I: the study guide
def guide_soup(imgs):
    """The print guide's HTML, with one marker comment before each source file."""
    parts = sorted(p for p in guide.SRC.glob("*.html") if p.name[0].isdigit())
    body = "\n".join(f"<!--FILE:{p.stem}-->\n" + p.read_text() for p in parts)
    body = body.replace("{{AUTHOR}}", html.escape(AUTHOR))
    body = re.sub(r"\{\{PUN:([^}]*(?:\}[^}]*)*?)\}\}", lambda m: guide.punnett(m.group(1)), body)
    body, used = guide.resolve_images(body)
    body = body.replace("{{CREDITS}}", guide.credits_html(used))
    body = body.replace('src="img/', f'src="file://{ROOT}/img/')
    for a, b in REWORDS:
        assert a in body, f"reword target missing: {a}"
        body = body.replace(a, b)
    soup = BeautifulSoup(body, "html.parser")
    for im in soup.find_all("img"):
        src = im.get("src", "")
        assert src.startswith("file://"), src
        im["src"] = imgs.add(src[7:])
        if not im.get("alt"):
            cap = im.find_parent("figure"); cap = cap.find("figcaption") if cap else None
            im["alt"] = cap.get_text(" ", strip=True)[:200] if cap else "Diagram"
    return soup

def unnest_blocks(soup):
    """A browser closes a <p> before a block element; html.parser does not. Do the same here."""
    blocks = {"table", "ol", "ul", "div", "figure", "h1", "h2", "h3", "h4", "section"}
    for p in soup.find_all("p"):
        kids = list(p.children)
        i = next((k for k, c in enumerate(kids) if getattr(c, "name", None) in blocks), None)
        if i is None: continue
        anchor = p
        for c in kids[i:]:
            anchor.insert_after(c.extract()); anchor = c
        if not p.get_text(strip=True) and not p.find("img"): p.decompose()

def adapt_guide(soup):
    unnest_blocks(soup)
    for sel in ["section.title-page", "section.toc", ".subtopic-mark", ".lines", ".dots", "img.grid-paper", ".bx", ".ic"]:
        for el in soup.select(sel): el.decompose()
    for t in soup.select(".answers table.data"):            # answer grid: the explanations list every answer
        t.decompose()
    # Multiple choice: number questions and letter the choices.
    for quiz in soup.select(".quiz"):
        for n, q in enumerate(quiz.select(".q"), 1):
            stem = q.select_one(".stem"); num = soup.new_tag("span", attrs={"class": "qn"}); num.string = f"{n}. "
            stem.insert(0, num)
            ol = q.select_one("ol.ch")
            for k, li in enumerate(ol.find_all("li", recursive=False)):
                p = soup.new_tag("div", attrs={"class": "ch"}); b = soup.new_tag("b"); b.string = f"({'ABCD'[k]}) "
                p.append(b)
                for c in list(li.contents): p.append(c.extract())
                ol.insert_before(p)
            ol.decompose()
    # Free response: lettered parts and a two-line heading.
    for ol in soup.select("ol.parts"):
        for k, li in enumerate(ol.find_all("li", recursive=False)):
            p = soup.new_tag("div", attrs={"class": "part"}); b = soup.new_tag("b"); b.string = f"({'abcdefghij'[k]}) "
            p.append(b)
            for c in list(li.contents): p.append(c.extract())
            ol.insert_before(p)
        ol.decompose()
    for h in soup.select(".frq-h"):
        sp = h.find("span")
        if sp: sp["class"] = "meta"
    # Graded problems: "N. question".
    for pr in soup.select(".prob"):
        pn, pq = pr.select_one(".pn"), pr.select_one(".pq")
        p = soup.new_tag("div", attrs={"class": "pq"}); b = soup.new_tag("b"); b.string = f"{pn.get_text(strip=True)}. "; p.append(b)
        for c in list(pq.contents): p.append(c.extract())
        pr.replace_with(p)
    for lv in soup.select(".lvl"):
        lv.name = "p"; lv["class"] = "lvl"
        parts = [x.get_text(" ", strip=True) for x in lv.find_all(["b", "span", "em"])]
        lv.clear(); lv.string = " \u2022 ".join(parts)
    for k in soup.select("b.k"):                              # "1. B" then the explanation
        k.insert_after(" \u2014 ")
    for el in soup.select("[style]"): del el["style"]
    for el in soup.select(".rv-tab"): el.decompose()

def link_answers(soup):
    """Ids on answer headings, and a link after every practice set to its answers."""
    def lesson_of(h):  # "Lesson 3: ..." -> 3
        m = re.match(r"Lesson (\d)", h.get_text(strip=True)); return m and m.group(1)
    for sec, prefix in (("answers", "mcq"), ("rubric:not(.sols)", "frq"), ("sols", "sol")):
        for s in soup.select(f"section.{sec}"):
            for h in s.find_all(["h2", "h3"]):
                n = lesson_of(h)
                if n and not h.get("id"): h["id"] = f"{prefix}-l{n}"
    for s in soup.select("section.rubric"):
        if "Cumulative" in s.h1.get_text(): s.h1["id"] = "frq-cum"
    return soup

# ---------------------------------------------------------------- Parts II-IV
def part2_chapters(imgs):
    c = json.loads((ROOT / "revision" / "content.json").read_text())
    def mindmap(mm):
        out = [f'<figure><img src="{imgs.add(ROOT / "revision" / "img" / (mm["id"] + ".png"))}" alt="Mind map: {html.escape(html.unescape(mm["center"]))}"/>'
               f'<figcaption>Mind map (zoom in to read it). The same map in text form follows.</figcaption></figure>',
               f'<h3>{mm["center"]} <span class="small">({mm["sub"]})</span></h3>']
        for br in ([mm["top"]] if mm.get("top") else []) + mm["branches"] + ([mm["bottom"]] if mm.get("bottom") else []):
            out.append(f'<h4>{md(br["title"])}</h4><ul>' + "".join(f"<li>{md(i)}</li>" for i in br["items"]) + "</ul>")
        return "".join(out)
    def flow(fc):
        return (f'<h3>{md(fc["title"])}</h3><figure><img src="{imgs.add(ROOT / "revision" / "img" / (fc["id"] + ".png"))}" '
                f'alt="Flowchart: {html.escape(re.sub(r"[*^~]", "", fc["title"]))}"/><figcaption>{md(fc["caption"])}</figcaption></figure>'
                + "".join(f"<p class='small'>{md(n)}</p>" for n in fc.get("notes", [])))
    ch = []
    ov = c["overview"]
    ch.append(("p2-overview.xhtml", "Unit 5 Overview Mind Map", "Part II \u2022 Mind Maps, Flowcharts, Misconceptions & Do You Know?",
               f'<p class="kick">Part II</p><h1>Unit 5 Overview: {md(ov["title"].split(": ", 1)[-1])}</h1>'
               f'<p>Visual one-page summaries of every lesson. Read each mind map from the centre outward, trace the flowcharts step by step, '
               f'then test yourself on the misconceptions and &ldquo;Do You Know?&rdquo; facts.</p>' + mindmap(ov["mindmap"]) + flow(ov["flow"])))
    for L in c["lessons"]:
        b = [f'<p class="kick">Lesson {L["num"]} Pack</p><h1>{md(L["title"])}</h1><p class="subt">{md(L["topics"])}</p>',
             '<div class="box lo"><p class="label">Learning objectives</p><ul>' + "".join(f"<li>{md(o)}</li>" for o in L["objectives"]) + "</ul></div>",
             '<h2>Focus Points</h2><ul>' + "".join(f"<li>{md(o)}</li>" for o in L["focus"]) + "</ul>",
             '<h2>Key Vocabulary</h2><p>' + " \u2022 ".join(md(v) for v in L["vocab"]) + "</p>",
             '<h2>Mind Map</h2>' + mindmap(L["mindmap"]), '<h2>Flowcharts</h2>' + "".join(flow(f) for f in L["flowcharts"])]
        for t in L["tables"]:
            b.append(f'<h2>{md(t["title"])}</h2><table><tr>' + "".join(f"<th>{md(h)}</th>" for h in t["head"]) + "</tr>"
                     + "".join("<tr>" + "".join(f"<td>{md(x)}</td>" for x in r) + "</tr>" for r in t["rows"]) + f'</table><p class="cap">{md(t["caption"])}</p>')
        b.append("<h2>Common Misconceptions</h2>")
        for i, m in enumerate(L["misconceptions"], 1):
            b.append(f'<div class="box misc"><p class="label">Misconception {i}</p><p><span class="wrong">Wrong:</span> {md(m[0])}</p>'
                     f'<p><span class="right">Correct:</span> {md(m[1])}</p>' + (f'<p class="small"><b>On the exam:</b> {md(m[2])}</p>' if len(m) > 2 and m[2] else "") + "</div>")
        b.append("<h2>Do You Know?</h2>")
        for i, d in enumerate(L["dyk"], 1):
            b.append(f'<div class="box dyk"><p class="label">Do You Know? {i}</p><p>{md(d[0])}</p>' + (f'<p class="small"><b>Use it:</b> {md(d[1])}</p>' if len(d) > 1 and d[1] else "") + "</div>")
        ch.append((f"p2-lesson{L['num']}.xhtml", f"Lesson {L['num']} Pack: {html.unescape(L['title'])}", None, "".join(b)))
    return ch

def part3_chapters(imgs):
    w = json.loads((ROOT / "revision" / "whoami.json").read_text())
    intro = ("<p>Each clue describes a term, structure, process or person from Unit 5. Read the clue, name the answer, then check it "
             "with the link after each topic. Part D of every topic uses a figure: the callouts A&ndash;E match the last five questions.</p>")
    qs, ans = [], ['<h1 id="top">&ldquo;Who Am I?&rdquo; Answer Key</h1>']
    for t in w:
        tid = t["num"].replace(".", "-")
        q = [f'<h2 id="q{tid}">Topic {t["num"]}: {md(t["title"])}</h2><p class="small"><i>{md(t["focus"])}</i></p>']
        a = [f'<h2 id="a{tid}">Topic {t["num"]}: {md(t["title"])}</h2>']
        n = 0
        for title, items in t["parts"]:
            q.append(f"<h3>{md(title)}</h3>")
            if title.startswith("PART D") and t.get("fig"):
                q.append(f'<figure><img src="{imgs.add(ROOT / "revision" / "img" / (t["fig"]["img"] + ".png"))}" alt="{html.escape(t["fig"]["caption"])}"/>'
                         f'<figcaption>{md(t["fig"]["caption"])}</figcaption></figure>')
            for clue, answer, why in items:
                n += 1
                q.append(f'<p class="q"><span class="qn">{n}.</span> {md(clue)}</p>')
                a.append(f'<p class="a"><span class="k">{n}. {md(answer)}</span><br/>{md(why)}</p>')
        q.append(f'<p class="ansref"><a href="p3-answers.xhtml#a{tid}">Check your answers for Topic {t["num"]}</a></p>')
        a.append(f'<p class="ansref"><a href="p3-whoami.xhtml#q{tid}">Back to the Topic {t["num"]} clues</a></p>')
        qs.append("".join(q)); ans.append("".join(a))
    return [("p3-whoami.xhtml", "\u201cWho Am I?\u201d Identity Challenge", "Part III \u2022 \u201cWho Am I?\u201d Identity Challenge",
             '<p class="kick">Part III</p><h1>&ldquo;Who Am I?&rdquo; Identity Challenge</h1>' + intro + "".join(qs)),
            ("p3-answers.xhtml", "\u201cWho Am I?\u201d Answer Key", None, "".join(ans))]

def part4_chapters():
    sys.path.insert(0, str(ROOT / "review"))
    import importlib
    titles = {1: "Meiosis and Genetic Diversity", 2: "Mendelian Genetics", 3: "Non-Mendelian Genetics",
              4: "Environmental Effects on Phenotype", 5: "Chromosomal Inheritance"}
    q, a = [], ['<h1 id="top">Flash Card Answers</h1>']
    n = 0
    for L in range(1, 6):
        cards = importlib.import_module(f"lesson{L}").CARDS
        q.append(f'<h2 id="fl{L}">Lesson {L}: {titles[L]}</h2>'); a.append(f'<h2>Lesson {L}: {titles[L]}</h2>')
        for front, back in cards:
            n += 1; front, back = md(front), md(back)
            q.append(f'<p class="card"><span class="qn">{n}.</span> {front} &nbsp;<a id="c{n}" href="p4-answers.xhtml#k{n}">Answer</a></p>')
            a.append(f'<p class="a" id="k{n}"><span class="k">{n}. {front}</span><br/>{back} &nbsp;<a href="p4-cards.xhtml#c{n}">Back</a></p>')
    intro = ("<p>120 cards, 24 per lesson. Say the answer out loud before you tap <b>Answer</b>; tap <b>Back</b> to return. "
             "Go through a lesson's cards every day the week before a test, and keep a list of the ones you miss.</p>")
    return [("p4-cards.xhtml", "Flash Cards", "Part IV \u2022 Flash Cards", '<p class="kick">Part IV</p><h1>Flash Cards</h1>' + intro + "".join(q)),
            ("p4-answers.xhtml", "Flash Card Answers", None, "".join(a))]

# ---------------------------------------------------------------- packaging
def xhtml(title, body):
    doc = (f'<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE html>\n<html xmlns="http://www.w3.org/1999/xhtml" '
           f'xmlns:epub="http://www.idpf.org/2007/ops" lang="{LANG}" xml:lang="{LANG}">\n<head><meta charset="utf-8"/>'
           f'<title>{html.escape(title)}</title><link rel="stylesheet" type="text/css" href="style.css"/></head>\n<body>\n{body}\n</body></html>\n')
    # html.parser output -> XHTML: close void elements, named entities -> characters.
    doc = re.sub(r"<(img|br|hr|col|wbr)(\s[^<>]*?)?\s*/?>", lambda m: f"<{m.group(1)}{m.group(2) or ''}/>", doc)
    doc = re.sub(r"&([a-zA-Z][a-zA-Z0-9]*);", lambda m: m.group(0) if m.group(1) in ("amp", "lt", "gt", "quot", "apos")
                 else html.unescape(m.group(0)), doc)
    return doc

GROUP = {"00": None, "10": 1, "15": 1, "19": 1, "20": 2, "25": 2, "29": 2, "30": 3, "35": 3, "39": 3,
         "40": 4, "45": 4, "49": 4, "50": 5, "55": 5, "59": 5, "80": "R", "90": "R", "92": "R", "95": "C"}
LESSON = {1: "Lesson 1 \u2022 Topics 5.1 & 5.2", 2: "Lesson 2 \u2022 Topic 5.3", 3: "Lesson 3 \u2022 Topic 5.4",
          4: "Lesson 4 \u2022 Topic 5.5", 5: "Lesson 5 \u2022 Topic 5.6", "R": "Unit 5 Review"}

def guide_chapters(soup):
    """Split the guide at sections that start a chapter: an h1, a practice set or a non-Mendelian type."""
    chapters, cur_file, credits = [], None, None
    for node in list(soup.contents):
        if isinstance(node, Comment) and node.startswith("FILE:"):
            cur_file = node[5:]; continue
        if getattr(node, "name", None) != "section": continue
        cls = node.get("class") or []
        head = node.find("h1") or node.find("h2")
        title = head.get_text(" ", strip=True) if head else ""
        starts = bool(node.find("h1")) or "practice-head" in cls or "nm-type" in cls
        if cur_file.startswith("95"):
            credits = str(node); continue
        if starts and title:
            g = GROUP[cur_file[:2]]
            chapters.append({"title": title, "group": g, "body": [str(node)], "file": cur_file})
        else:
            chapters[-1]["body"].append(str(node))
    return chapters, credits

def main():
    shutil.rmtree(WORK, ignore_errors=True); IMGD.mkdir(parents=True); (WORK / "META-INF").mkdir()
    imgs = Images()
    soup = guide_soup(imgs); adapt_guide(soup); link_answers(soup)
    # practice sets -> links to their answers
    for s in soup.select("section.practice-head"):
        h = s.find(["h1", "h2"]); t = h.get_text(strip=True) if h else ""
        m = re.match(r"Lesson (\d) Practice: (Multiple Choice|Free Response)", t)
        if m:
            target = ("ans-mcq.xhtml#mcq-l" if m.group(2) == "Multiple Choice" else "ans-frq.xhtml#frq-l") + m.group(1)
            p = soup.new_tag("p", attrs={"class": "ansref"}); a = soup.new_tag("a", href=target)
            a.string = "Go to the answers for this set"; p.append(a); s.append(p)
        elif t.startswith("Unit 5 Cumulative"):
            p = soup.new_tag("p", attrs={"class": "ansref"}); a = soup.new_tag("a", href="ans-frqcum.xhtml#frq-cum")
            a.string = "Go to the scoring guidelines"; p.append(a); s.append(p)
    for s in soup.select("section.rv-item"):
        h = s.find("h1")
        if h and "Graded Problem Set" in h.get_text():
            n = re.match(r"Lesson (\d)", h.get_text()).group(1)
            last = s
            while last.find_next_sibling("section") and "rv-cont" in (last.find_next_sibling("section").get("class") or []):
                last = last.find_next_sibling("section")
            p = soup.new_tag("p", attrs={"class": "ansref"}); a = soup.new_tag("a", href=f"ans-sol.xhtml#sol-l{n}")
            a.string = "Go to the worked solutions for this toolkit"; p.append(a); last.append(p)
    chapters, credits = guide_chapters(soup)

    fixed = {"Answer Key: Multiple Choice": "ans-mcq.xhtml", "Scoring Guidelines: Lesson Free Response": "ans-frq.xhtml",
             "Scoring Guidelines: Cumulative Free Response": "ans-frqcum.xhtml", "Worked Solutions: Review Toolkits": "ans-sol.xhtml"}
    out = []   # (file, nav title, part heading or None, nav group or None, body)
    title_body = (f'<section class="title-block" epub:type="titlepage"><p class="kick">AP&#174; Biology</p>'
                  f'<p class="big">Unit 5<br/>Heredity</p><p class="sub">{SUBTITLE}</p>'
                  f'<p>Lessons &#8226; Review Toolkits &#8226; Mind Maps &#8226; Practice Questions &#8226; &#8220;Who Am I?&#8221; &#8226; Flash Cards</p>'
                  f'<p class="author">{html.escape(AUTHOR)}</p></section>')
    out.append(("title.xhtml", TITLE, None, None, title_body))
    copy_body = (f'<section epub:type="copyright-page"><h1>Copyright &amp; Notices</h1>'
                 f'<p><b>AP&#174; Biology Unit 5: Heredity &#8211; The Complete Study Guide.</b> First edition, Kindle edition.</p>'
                 f'<p>Copyright &#169; {YEAR} {html.escape(NAME)}. All rights reserved. No part of this book may be reproduced, stored or transmitted '
                 f'in any form or by any means without written permission from the author, except brief quotations in reviews.</p>'
                 f'<p>AP&#174; and Advanced Placement&#174; are registered trademarks of the College Board, which is not affiliated with, and does not '
                 f'endorse, this product. All practice questions in this book are original and are not official AP Exam questions.</p>'
                 f'<p>Third-party images are used under the open licences listed in Image Credits at the end of this book.</p>'
                 f'<p class="small">About this eBook: the text reflows to fit your screen. Write answers to free-response questions and problems on '
                 f'separate paper, and draw graphs on graph paper. Zoom in on any diagram to see its details.</p></section>')
    out.append(("copyright.xhtml", "Copyright", None, None, copy_body))
    n, seen_group = 0, set()
    for ch in chapters:
        n += 1
        f = fixed.get(ch["title"], f"ch{n:02d}.xhtml")
        part = None
        if ch["group"] == 1 and "p1" not in seen_group: part = "Part I \u2022 Study Guide"; seen_group.add("p1")
        out.append((f, ch["title"], part, ch["group"], "".join(ch["body"])))
    p2 = part2_chapters(imgs); p3 = part3_chapters(imgs); p4 = part4_chapters()
    for f, t, part, body in p2 + p3 + p4:
        out.append((f, t, part, None, body))
    out.append(("credits.xhtml", "Image Credits", None, None, credits))
    imgs.render_svgs()

    # every internal link must hit an existing file#id
    ids = {f: set(re.findall(r'\sid="([^"]+)"', b)) for f, _, _, _, b in out}
    for f, _, _, _, b in out:
        for href in re.findall(r'href="([^"#]+\.xhtml)(?:#([^"]+))?"', b):
            assert href[0] in ids, f"{f}: link to missing file {href}"
            assert not href[1] or href[1] in ids[href[0]], f"{f}: link to missing id {href}"

    from lxml import etree
    for f, t, _, _, b in out:
        doc = xhtml(t, b)
        try: etree.fromstring(doc.encode())     # must be well-formed XML
        except etree.XMLSyntaxError as e:
            ln, col = e.position; line = doc.splitlines()[ln - 1]
            raise SystemExit(f"{f}: {e}\n...{line[max(0, col - 150):col + 80]}...")
        (OEBPS / f).write_text(doc)
    (OEBPS / "style.css").write_text(CSS)

    # navigation: Parts > lesson groups > chapters
    nav, ncx, open_part, open_group, play = [], [], False, None, 0
    def close_group():
        nonlocal open_group
        if open_group is not None: nav.append("</ol></li>"); open_group = None
    for f, t, part, group, _ in out:
        if f in ("title.xhtml", "copyright.xhtml"): continue
        if part or f == "credits.xhtml":
            close_group()
            if open_part: nav.append("</ol></li>")
            if f == "credits.xhtml": open_part = False; nav.append(f'<li><a href="{f}">{html.escape(t)}</a></li>'); continue
            nav.append(f'<li><a href="{f}">{html.escape(part)}</a><ol>'); open_part = True
        elif f == "ch01.xhtml" or (group is None and not open_part):
            nav.append(f'<li><a href="{f}">{html.escape(t)}</a></li>'); continue
        if group in LESSON and group != open_group:
            close_group(); nav.append(f'<li><a href="{f}">{html.escape(LESSON[group])}</a><ol>'); open_group = group
        elif group not in LESSON:
            close_group()
        nav.append(f'<li><a href="{f}">{html.escape(t)}</a></li>')
    close_group()
    if open_part: nav.append("</ol></li>")
    toc_files = [o for o in out if o[0] not in ("title.xhtml", "copyright.xhtml")]
    ncx = "".join(f'<navPoint id="np{i}" playOrder="{i}"><navLabel><text>{html.escape(t)}</text></navLabel><content src="{f}"/></navPoint>'
                  for i, (f, t, *_) in enumerate(toc_files, 1))
    first = next(o[0] for o in out if o[1] == "How to Use This Guide")
    navdoc = (f'<nav epub:type="toc" id="toc"><h1>Contents</h1><ol>{"".join(nav)}</ol></nav>'
              f'<nav epub:type="landmarks" hidden=""><h2>Landmarks</h2><ol><li><a epub:type="cover" href="cover.xhtml">Cover</a></li>'
              f'<li><a epub:type="toc" href="nav.xhtml">Contents</a></li><li><a epub:type="bodymatter" href="{first}">Start</a></li></ol></nav>')
    (OEBPS / "nav.xhtml").write_text(xhtml("Contents", navdoc))
    etree.fromstring((OEBPS / "nav.xhtml").read_bytes())
    book_id = f"urn:uuid:{uuid.uuid5(uuid.NAMESPACE_URL, 'ap-bio-unit5-heredity/' + AUTHOR)}"
    (OEBPS / "toc.ncx").write_text(f'<?xml version="1.0" encoding="utf-8"?><ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1">'
                                   f'<head><meta name="dtb:uid" content="{book_id}"/></head><docTitle><text>{html.escape(TITLE)}</text></docTitle>'
                                   f'<navMap>{ncx}</navMap></ncx>')
    shutil.copy(COVER_JPG, IMGD / "cover.jpg")
    (OEBPS / "cover.xhtml").write_text(xhtml("Cover", '<div class="center"><img src="images/cover.jpg" alt="Cover"/></div>'))

    mt = {".png": "image/png", ".jpg": "image/jpeg"}
    manifest = ['<item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>',
                '<item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml"/>',
                '<item id="css" href="style.css" media-type="text/css"/>',
                '<item id="cover-image" href="images/cover.jpg" media-type="image/jpeg" properties="cover-image"/>',
                '<item id="cover" href="cover.xhtml" media-type="application/xhtml+xml"/>']
    manifest += [f'<item id="x-{f[:-6]}" href="{f}" media-type="application/xhtml+xml"/>' for f, *_ in out]
    manifest += [f'<item id="i-{re.sub(r"[^A-Za-z0-9_-]", "_", i)}" href="images/{i}" media-type="{mt[Path(i).suffix]}"/>' for i in sorted(set(imgs.files))]
    spine = ['<itemref idref="cover" linear="no"/>', '<itemref idref="x-title"/>', '<itemref idref="x-copyright"/>', '<itemref idref="nav"/>']
    spine += [f'<itemref idref="x-{f[:-6]}"/>' for f, *_ in out if f not in ("title.xhtml", "copyright.xhtml")]
    modified = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    (OEBPS / "content.opf").write_text(f"""<?xml version="1.0" encoding="utf-8"?>
<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="bookid" xml:lang="{LANG}">
  <metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
    <dc:identifier id="bookid">{book_id}</dc:identifier>
    <dc:title>{html.escape(TITLE)}</dc:title>
    <dc:creator>{html.escape(NAME)}</dc:creator>
    <dc:language>{LANG}</dc:language>
    <dc:rights>Copyright {YEAR} {html.escape(NAME)}. All rights reserved.</dc:rights>
    <meta property="dcterms:modified">{modified}</meta>
    <meta name="cover" content="cover-image"/>
  </metadata>
  <manifest>
    {(chr(10) + '    ').join(manifest)}
  </manifest>
  <spine toc="ncx">
    {(chr(10) + '    ').join(spine)}
  </spine>
</package>
""")
    (WORK / "META-INF" / "container.xml").write_text(
        '<?xml version="1.0" encoding="utf-8"?><container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">'
        '<rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/></rootfiles></container>')
    EPUB.unlink(missing_ok=True)
    with zipfile.ZipFile(EPUB, "w") as z:
        z.writestr(zipfile.ZipInfo("mimetype"), "application/epub+zip", compress_type=zipfile.ZIP_STORED)
        for p in sorted(WORK.rglob("*")):
            if p.is_file(): z.write(p, p.relative_to(WORK).as_posix(), compress_type=zipfile.ZIP_DEFLATED)
    print(f"EPUB: {EPUB} ({len(out)} chapters, {len(set(imgs.files))} images, {EPUB.stat().st_size / 1e6:.1f} MB)")

if __name__ == "__main__":
    main()
