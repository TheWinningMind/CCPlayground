"""Extract the Unit 2 question banks from the author's Word files into data/*.json.

Each source set (latest audited versions only) is converted with pandoc, then parsed with
format-tolerant rules: question starts "N." (in bold, a heading or a single-cell table),
choices "(A)" / "A." / "**A.**", shared stimuli between questions, and answer keys in any of the
six layouts the source files use. Every set is validated: questions numbered 1..N with four
choices each, and one key letter (agreeing with the quick-answer grid, when there is one) per question.

FRQs and scoring guides are kept as cleaned HTML because their layouts (tables, graphs, parts)
vary too much to restructure safely.

Usage: python3 tools/extract.py   (needs pandoc)
"""
import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

from bs4 import BeautifulSoup, NavigableString, Tag

ROOT = Path(__file__).resolve().parent.parent
REPO = ROOT.parent
DATA = ROOT / "data"
IMG = ROOT / "assets" / "img"
WORK = ROOT / ".build" / "extract"
Z = WORK / "zip"

# id, title, topic label, MCQ questions, MCQ answers, FRQ questions, FRQ scoring
SETS = [
    ("t21", "Topic 2.1 Cell Structure and Function", "2.1", "Topic_2_1_MCQs_Questions_Audited.docx", "Topic_2_1_MCQs_Answers_Explanations_Audited.docx",
     "Topic_2_1_FRQs_Questions_Audited.docx", "Topic_2_1_FRQs_Answers_Scoring_Audited.docx"),
    ("t26", "Topic 2.6 Facilitated Diffusion", "2.6", "zip:07_Topic_2_6_Facilitated_Diffusion/02_MCQs_Questions.docx", "zip:07_Topic_2_6_Facilitated_Diffusion/03_MCQs_Answers.docx",
     "zip:07_Topic_2_6_Facilitated_Diffusion/04_FRQs_Questions.docx", "zip:07_Topic_2_6_Facilitated_Diffusion/05_FRQs_Scoring.docx"),
    ("t27", "Topic 2.7 Tonicity and Osmoregulation", "2.7", "zip:08_Topic_2_7_Tonicity_and_Osmoregulation/02_MCQs_Questions.docx", "zip:08_Topic_2_7_Tonicity_and_Osmoregulation/03_MCQs_Answers.docx",
     "zip:08_Topic_2_7_Tonicity_and_Osmoregulation/04_FRQs_Questions.docx", "zip:08_Topic_2_7_Tonicity_and_Osmoregulation/05_FRQs_Scoring.docx"),
    ("t28", "Topic 2.8 Mechanisms of Transport", "2.8", "zip:09_Topic_2_8_Mechanisms_of_Transport/02_MCQs_Questions.docx", "zip:09_Topic_2_8_Mechanisms_of_Transport/03_MCQs_Answers_Explanations.docx",
     "zip:09_Topic_2_8_Mechanisms_of_Transport/04_FRQs_Questions.docx", "zip:09_Topic_2_8_Mechanisms_of_Transport/05_FRQs_Scoring_Explanations.docx"),
    ("t29", "Topic 2.9 Cell Compartmentalization", "2.9", "02_MCQs_Questions.docx", "03_MCQs_Answers_Explanations.docx",
     "04_FRQs_Questions.docx", "05_FRQs_Scoring_Explanations.docx"),
    ("t210", "Topics 2.9 and 2.10 Compartmentalization and Its Origins", "2.9–2.10", "02_MCQs_Questions_35.docx", "03_MCQs_Answers_Explanations_35.docx",
     "04_FRQs_Questions_5.docx", "05_FRQs_Scoring_Explanations_5.docx"),
    ("u30", "Unit 2 Practice Set A", "Unit 2", "Original_AP_Biology_Unit_2_30_MCQs_Student.docx", "Original_AP_Biology_Unit_2_30_MCQs_Answer_Key.docx", None, None),
    ("u21", "Unit 2 Practice Set B", "2.3–2.8", "AP_Biology_Unit_2_21_Original_MCQs_Student.docx", "AP_Biology_Unit_2_21_Original_MCQs_Answer_Key.docx", None, None),
    ("u34", "Unit 2 Practice Set C", "Unit 2", "Unit2_New_34_MCQs_Question_Paper.docx", "Unit2_New_34_MCQs_Answer_Key.docx", None, None),
    ("u12", "Unit 2 Free-Response Practice", "Unit 2", None, None, "Unit2_New_12_FRQs_Question_Paper.docx", "Unit2_New_12_FRQs_Answer_Key.docx"),
    ("uof", "Unit 2 Free-Response: Cell Structure and Function", "Unit 2", None, None, "AP_Biology_Unit_2_Original_FRQs_Question_Paper.docx", "AP_Biology_Unit_2_Original_FRQs_Answer_Key.docx"),
    ("cum", "Cumulative Quantitative and Visual Challenges", "2.1–2.10", None, None, "Questions.docx", "Answers_Explanations.docx"),
]

JUNK = re.compile(r"DAVID SREERAMA|unofficial|Not produced|not affiliated|not an official|Not official|endorsed|trademark|Teacher/editor|"
                  r"Educator / Author|^Name:|QUESTION BOOKLET|STUDENT (QUESTION PAPER|BOOKLET|EDITION)|Student Edition|"
                  r"^\s*(PART|SECTION) [IVX0-9]+\s*\||Skill focus|^Skill:|Cognitive demand|^\s*Page \d|END OF|independent(ly)? (written|authored)|"
                  r"Independent exam preparation|All (items|scenarios|experimental)[^.]*(original|hypothetical)|Curriculum mapping:|"
                  r"^\s*\**Correct option:?\**|^Precise alignment|^Curriculum basis|written or drawn specifically", re.I)


def docx_path(spec):
    if spec.startswith("zip:"):
        return Z / spec[4:]
    return REPO / spec


def to_html(spec, name):
    out = WORK / f"{name}.html"
    media = WORK / "media" / name
    subprocess.run(["pandoc", str(docx_path(spec)), "-t", "html5", "--wrap=none", f"--extract-media={media}", "-o", str(out)], check=True)
    return BeautifulSoup(out.read_text(), "html.parser")


def save_img(src, set_id):
    """Copy an extracted image into assets/img/<set>/ (content-addressed) and return its book path."""
    p = Path(src)
    h = hashlib.sha1(p.read_bytes()).hexdigest()[:10]
    dest = IMG / set_id / f"{h}{p.suffix.lower()}"
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(p, dest)
    return f"assets/img/{set_id}/{dest.name}"


def clean(node, set_id):
    """Strip Word styling noise from a fragment and rehome its images."""
    if not isinstance(node, Tag):
        return node
    for t in node.find_all("colgroup"):
        t.decompose()
    for t in [node] + node.find_all(True):
        if t.name == "img":
            if not t["src"].startswith("assets/"):
                t["src"] = save_img(t["src"], set_id)
            for a in ("style", "width", "height"):
                t.attrs.pop(a, None)
        else:
            for a in ("style", "class", "id", "width", "height"):
                t.attrs.pop(a, None)
    for t in node.find_all("span"):
        t.unwrap()
    return node


def own_cells(t):
    return [c for c in t.find_all(["td", "th"]) if c.find_parent("table") is t]


def is_single_cell_table(t):
    return len(own_cells(t)) == 1


def blocks(soup):
    """Flatten the document into a list of block fragments (HTML strings + text)."""
    out = []

    def add(el):
        if isinstance(el, NavigableString):
            if el.strip():
                out.append(("p", str(el)))
            return
        if el.name == "table":
            if is_single_cell_table(el):
                for c in own_cells(el)[0].children:
                    add(c)
            else:
                out.append(("table", el))
            return
        if el.name in ("blockquote", "div", "section", "ul", "ol") and el.name not in ("ul", "ol"):
            for c in el.children:
                add(c)
            return
        if el.name in ("ul", "ol"):
            # Lists in question files are usually choices; keep each item as its own block.
            for li in el.find_all("li", recursive=False):
                add_line(li)
            return
        if el.name in ("p", "h1", "h2", "h3", "h4", "h5", "h6", "li"):
            add_line(el)
            return
        if el.name == "figure" or el.name == "img":
            out.append(("img", el))
            return
        if el.name == "hr":
            return
        out.append(("p", el))

    def add_line(el):
        # Split a paragraph on <br> into separate lines (choices are often one paragraph).
        if el.find("br"):
            parts, cur = [], []
            for c in list(el.children):
                if isinstance(c, Tag) and c.name == "br":
                    parts.append(cur); cur = []
                else:
                    cur.append(c)
            parts.append(cur)
            for p in parts:
                frag = BeautifulSoup("<p></p>", "html.parser").p
                for c in p:
                    frag.append(c.extract() if hasattr(c, "extract") else c)
                if frag.get_text().strip() or frag.find("img"):
                    out.append(("h" if el.name.startswith("h") else "p", frag))
            return
        if el.find("img") and not el.get_text().strip():
            out.append(("img", el))
            return
        out.append(("h" if re.match(r"h\d", el.name) else "p", el))

    for c in soup.children:
        add(c)
    return out


def txt(el):
    if isinstance(el, str):
        return BeautifulSoup(el, "html.parser").get_text(" ", strip=True)
    return el.get_text(" ", strip=True)


Q_RE = re.compile(r"^\s*(?:Question\s+)?0?(\d{1,2})\s*[.)]\s*(.+)$", re.S)
C_RE = re.compile(r"^\s*\(?([A-D])[.)]\s*(.+)$", re.S)


def inner_html(el):
    if isinstance(el, str):
        return el
    return "".join(str(c) for c in el.children)


def strip_lead(html, pattern):
    """Remove a leading label like '12.' or '(B)' from an HTML fragment, including surrounding bold tags."""
    s = re.sub(r"^\s*(<(strong|b|em)>\s*)*" + pattern + r"\s*(</(strong|b|em)>\s*)*", "", html, count=1, flags=re.S)
    # A whole-stem bold (e.g. "**2. Which ...**") leaves an unbalanced closing tag: drop bold wrappers.
    s = re.sub(r"^\s*(.*?)\s*$", r"\1", s, flags=re.S)
    soup = BeautifulSoup(s, "html.parser")
    return str(soup).strip()


def unbold_full(html):
    soup = BeautifulSoup(html, "html.parser")
    kids = [k for k in soup.contents if not (isinstance(k, NavigableString) and not k.strip())]
    if len(kids) == 1 and isinstance(kids[0], Tag) and kids[0].name in ("strong", "b"):
        kids[0].unwrap()
    return str(soup).strip()


def parse_mcq(soup, set_id):
    bl = blocks(soup)
    items, cur, pending, started = [], None, [], False
    expect = 1
    for kind, el in bl:
        t = txt(el)
        if kind != "img" and kind != "table" and (not t or JUNK.search(t)):
            continue
        if kind in ("p", "h"):
            m = Q_RE.match(t)
            if m and int(m.group(1)) == expect and not C_RE.match(t):
                if cur:
                    items.append(cur)
                stem = strip_lead(inner_html(el), r"(Question\s+)?0?\d{1,2}\s*[.)]")
                cur = dict(n=expect, intro=pending, stem=[unbold_full(stem)], ch=[])
                pending, started = [], True
                expect += 1
                continue
            c = C_RE.match(t)
            if c and cur is not None and len(cur["ch"]) < 4 and "ABCD"[len(cur["ch"])] == c.group(1):
                cur["ch"].append(unbold_full(strip_lead(inner_html(el), r"\(?[A-D][.)]")))
                continue
        frag = clean(el, set_id) if isinstance(el, Tag) else el
        html = str(frag) if kind in ("table", "img") else (
            f"<h4>{inner_html(frag)}</h4>" if kind == "h" else f"<p>{inner_html(frag)}</p>")
        if cur is not None and len(cur["ch"]) == 0:
            cur["stem"].append(html)            # tables / figures inside a stem
        elif cur is not None and len(cur["ch"]) == 4:
            pending.append(html)                # shared stimulus for the next question(s)
        elif cur is None:
            # Before question 1 keep only a stimulus set (heading that names a set/passage and what follows it).
            if kind == "h" and re.search(r"set|stimulus|passage|figure|data", t, re.I):
                pending = [html]
            elif pending:
                pending.append(html)
    if cur:
        items.append(cur)
    for q in items:
        q["stem"] = "".join(s if s.startswith("<") else f"<p>{s}</p>" for s in [q["stem"][0]] ) + "".join(q["stem"][1:])
        q["intro"] = "".join(q["intro"])
        q["stem"] = re.sub(r"^<p>(.*)</p>$", r"\1", q["stem"], flags=re.S) if q["stem"].count("<p>") == 1 and q["stem"].startswith("<p>") else q["stem"]
    return items


A_RE = re.compile(r"^\s*(?:Question\s*|Q\s*)?0?(\d{1,2})\s*(?:[.|:—–-]\s*)?(?:Correct answer\s*:?\s*|Answer\s*:?\s*|Key\s*:?\s*)?\(?([A-D])\)?(?=\s|$|[.|:—–-])(.*)$", re.S)


def parse_key(soup, set_id, n_items, items):
    bl = blocks(soup)
    grid, expl, cur = {}, {}, None
    for kind, el in bl:
        if kind == "table":
            rows = el.find_all("tr")
            for r in rows:
                cells = [c.get_text(" ", strip=True) for c in r.find_all(["td", "th"])]
                for c in cells:
                    for m in re.finditer(r"(?<!\d)0?(\d{1,2})\s*\.?\s*([A-D])(?![a-z])", c):
                        if re.fullmatch(r"\s*0?\d{1,2}\s*\.?\s*[A-D]\s*", c) or re.fullmatch(r"(\s*0?\d{1,2}[A-D]\s*)+", c):
                            grid.setdefault(int(m.group(1)), m.group(2))
                if len(cells) >= 2 and re.fullmatch(r"0?\d{1,2}", cells[0]) and re.fullmatch(r"[A-D]", cells[1]):
                    grid.setdefault(int(cells[0]), cells[1])
                    if len(cells) >= 4 and re.fullmatch(r"0?\d{1,2}", cells[3] if len(cells) > 3 else "") is None:
                        pass
                    if len(cells) >= 6 and re.fullmatch(r"0?\d{1,2}", cells[3]) and re.fullmatch(r"[A-D]", cells[4]):
                        grid.setdefault(int(cells[3]), cells[4])
            if cur is not None:
                expl[cur].append(str(clean(el, set_id)))
            continue
        t = txt(el)
        if not t:
            continue
        m = A_RE.match(t)
        if m and kind in ("p", "h") and 1 <= int(m.group(1)) <= n_items and int(m.group(1)) not in expl:
            n, k, rest = int(m.group(1)), m.group(2), m.group(3).strip()
            cur = n
            expl[n] = []
            grid.setdefault(f"x{n}", k)
            rest = re.sub(r"^[\s.|:—–-]+", "", rest)
            # Drop topic labels ("| Protein trafficking", "| 2.1.A.1") and a restated correct option.
            choice = items[n - 1]["ch"]["ABCD".index(k)] if n - 1 < len(items) else ""
            ct = BeautifulSoup(choice, "html.parser").get_text(" ", strip=True)
            if rest and not m.group(3).strip().startswith("|") and not re.fullmatch(r"[\d.A-Z |–-]*(LOTS|HOTS)?[\d.A-Z |–-]*", rest) \
                    and not (ct and rest.rstrip(". ").lower().startswith(ct.rstrip(". ").lower()[:40])):
                html = inner_html(el)
                html = re.sub(r"^.*?(—|–|-)\s*(</(strong|b)>)?\s*", "", html, count=1, flags=re.S) if re.search(r"[—–]", t[:12]) else html
                expl[n].append(f"<p>{html}</p>")
            continue
        if cur is None:
            continue
        if JUNK.search(t) or (kind == "h" and not re.search(r"why|explan|misconception|distractor", t, re.I)):
            if kind == "h":
                cur = None
            continue
        if kind == "img":
            expl[cur].append(str(clean(el, set_id)))
        else:
            expl[cur].append(f"<p>{inner_html(clean(el, set_id))}</p>")
    return grid, expl


def check_items(set_id, items):
    errs = []
    for i, q in enumerate(items, 1):
        if q["n"] != i:
            errs.append(f"{set_id}: numbering {q['n']} at position {i}")
        if len(q["ch"]) != 4:
            errs.append(f"{set_id} Q{q['n']}: {len(q['ch'])} choices")
    return errs


FRQ_DROP_BEFORE = re.compile(r"^(FRQ|Question|Long|Short|Free[- ]Response)?\s*\d|^(FRQ|Question|Problem|Challenge)\b", re.I)


def frq_html(soup, set_id):
    """Cleaned body: drop the title block and boilerplate, keep everything from the first question/heading on."""
    bl = blocks(soup)
    out, started = [], False
    for kind, el in bl:
        t = txt(el) if kind != "img" else ""
        if kind != "img" and kind != "table" and (not t or JUNK.search(t)):
            continue
        if not started:
            if kind in ("h", "p") and re.match(r"^(#\s*)?(FRQ|Question|Problem|Challenge|Long|Short)\s*\d|^(FRQ|Q)\s*\d|^\d+\.\s|^\d+\s*[|:]", t, re.I) or kind == "h" \
                    or kind == "h" and re.search(r"FRQ|question|problem|challenge|scoring", t, re.I) and not re.search(r"booklet|guide$", t, re.I):
                started = True
            else:
                continue
        frag = clean(el, set_id) if isinstance(el, Tag) else el
        if kind in ("table", "img"):
            out.append(str(frag))
        elif kind == "h":
            out.append(f"<h3>{inner_html(frag)}</h3>")
        else:
            out.append(f"<p>{inner_html(frag)}</p>")
    return "\n".join(out)


def main():
    if not shutil.which("pandoc"):
        sys.exit("pandoc is required")
    WORK.mkdir(parents=True, exist_ok=True)
    DATA.mkdir(exist_ok=True)
    if IMG.exists():
        shutil.rmtree(IMG)
    subprocess.run(["unzip", "-qo", str(REPO / "08_Topic_2_7_Tonicity_and_Osmoregulation.zip"), "-d", str(Z)], check=True)
    errors, summary = [], []
    for sid, title, topic, mq, ma, fq, fa in SETS:
        rec = dict(id=sid, title=title, topic=topic, mcq=[], frq="", scoring="")
        if mq:
            items = parse_mcq(to_html(mq, sid + "q"), sid)
            errors += check_items(sid, items)
            grid, expl = parse_key(to_html(ma, sid + "a"), sid, len(items), items)
            for q in items:
                n = q["n"]
                k1, k2 = grid.get(n), grid.get(f"x{n}")
                if k1 and k2 and k1 != k2:
                    errors.append(f"{sid} Q{n}: grid {k1} vs explanation {k2}")
                q["key"] = k2 or k1
                q["why"] = "".join(expl.get(n, []))
                if not q["key"]:
                    errors.append(f"{sid} Q{n}: no key")
                if not q["why"]:
                    errors.append(f"{sid} Q{n}: no explanation")
            rec["mcq"] = items
        if fq:
            rec["frq"] = frq_html(to_html(fq, sid + "fq"), sid)
            rec["scoring"] = frq_html(to_html(fa, sid + "fa"), sid)
        (DATA / f"{sid}.json").write_text(json.dumps(rec, indent=1, ensure_ascii=False))
        keys = "".join(q.get("key") or "?" for q in rec["mcq"])
        summary.append(f"{sid:5} {len(rec['mcq']):3} MCQs  FRQ {len(rec['frq']):6} chars  scoring {len(rec['scoring']):6} chars  keys {keys}")
    print("\n".join(summary))
    if errors:
        print(f"\n{len(errors)} problems:")
        print("\n".join(errors[:80]))


if __name__ == "__main__":
    main()
