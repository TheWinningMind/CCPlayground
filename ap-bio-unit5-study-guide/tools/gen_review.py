"""Generate the per-lesson Review Toolkit pages and their worked solutions from review/lessonN.py.

Each review/lessonN.py defines:
  LESSON (int), TOPICS (str), TITLE (str)
  CAN      list of "I can ..." statements (self-check on the toolkit opener)
  CHEAT    list of (heading, html) cards: the one-page cheat sheet
  COMPARE  list of dict(title, cols=[A, B(, C)], rows=[(feature, a, b(, c))], same=[similarities], note=optional)
  VISUAL   list of dict(title, img, width, intro, qs=[html], ans=[html], lines=int)
  LEVELS   list of (level name, blurb, [dict(q=html, sol=html, lines=int)])
  CARDS    list of (front, back) for the companion flash-card deck
Writes src/N5-review-lessonN.html (between the lesson and its practice set) and src/92-solutions.html.
"""
import importlib.util
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
R, SRC = ROOT / "review", ROOT / "src"
ITEMS = ["Cheat Sheet", "Compare &amp; Contrast", "Visual Review", "Graded Problem Set"]

def load(p):
    spec = importlib.util.spec_from_file_location(p.stem, p); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

def head(n, k, title, sub):
    return (f'<div class="rv-head"><div class="rv-tab"><span>Lesson {n}</span><b>{k}</b><span>of 4</span></div>'
            f'<div class="rv-ttl"><div class="rv-kick">Lesson {n} Review Toolkit &bull; {ITEMS[k-1]}</div><h1>{title}</h1><div class="rv-sub">{sub}</div></div></div>')

def opener(m):
    n = m.LESSON
    menu = "".join(f'<div class="rv-menu-i"><b>{i}</b><div><div class="t">{t}</div><div class="d">{d}</div></div></div>' for i, (t, d) in enumerate([
        ("Cheat Sheet", "Every must-know fact, rule and number for the lesson on one page. Read it the night before a test."),
        ("Compare &amp; Contrast", "Side-by-side tables of the ideas that AP questions most often try to confuse, with what they share."),
        ("Visual Review", "Unlabelled diagrams, pedigrees and graphs. Identify, label and interpret them the way the exam asks."),
        ("Graded Problem Set", "Problems that climb from Level 1 (Foundation) through Level 2 (Application) to Level 3 (AP Exam). Worked solutions are at the back of the guide."),
    ], 1))
    can = "".join(f'<li><span class="bx"></span>{c}</li>' for c in m.CAN)
    return (f'<section class="rv-open"><div class="subtopic-mark" data-title="Review Toolkit &bull; L{n}"></div>'
            f'<div class="rv-cover"><div class="k">Topics {m.TOPICS}</div><h1>Lesson {n} Review Toolkit</h1><div class="s">{m.TITLE}</div></div>'
            f'<h3 class="rv-h3">What is in this toolkit</h3><div class="rv-menu">{menu}</div>'
            f'<h3 class="rv-h3">Can-do checklist: tick each one you can do without your notes</h3><ul class="rv-can">{can}</ul>'
            f'<div class="box tip"><div class="label"><span class="ic">&#10003;</span>How to use the toolkit</div>'
            f'<p>Work in order. Read the Cheat Sheet, then cover each Compare &amp; Contrast table and try to rebuild it from memory. Do the Visual Review without looking back at the lesson. Finish with the Graded Problem Set, then go on to the 25 multiple-choice and 5 free-response questions. Any box you could not tick above tells you which pages of the lesson to reread. The companion flash-card deck has {len(m.CARDS)} cards for this lesson.</p></div>'
            f'</section>')

def cheat(m):
    cards = "".join(f'<div class="cs-card"><div class="cs-h">{h}</div>{b}</div>' for h, b in m.CHEAT)
    return (f'<section class="rv-item cheat-page">{head(m.LESSON, 1, f"Lesson {m.LESSON} Cheat Sheet", m.TITLE)}'
            f'<div class="cheat">{cards}</div></section>')

def compare(m):
    out = [f'<section class="rv-item">{head(m.LESSON, 2, f"Lesson {m.LESSON} Compare &amp; Contrast", "Differences row by row, then what the two ideas share")}']
    for i, c in enumerate(m.COMPARE, 1):
        cols = c["cols"]; w = {2: ("24%", "38%"), 3: ("19%", "27%")}[len(cols)]
        th = f'<th style="width:{w[0]}">Feature</th>' + "".join(f'<th style="width:{w[1]}">{x}</th>' for x in cols)
        rows = "".join("<tr>" + "".join(f"<td>{x}</td>" for x in r) + "</tr>" for r in c["rows"])
        same = "".join(f"<li>{s}</li>" for s in c["same"])
        note = f'<div class="cmp-note"><b>Exam trap:</b> {c["note"]}</div>' if c.get("note") else ""
        out.append(f'<div class="cmp"><div class="cmp-t"><span>{m.LESSON}.{i}</span>{c["title"]}</div>'
                   f'<table class="t cmpt"><thead><tr>{th}</tr></thead><tbody>{rows}</tbody></table>'
                   f'<div class="cmp-same"><b>Similarities</b><ul>{same}</ul></div>{note}</div>')
    out.append("</section>"); return "".join(out)

def visual(m):
    out = [f'<section class="rv-item">{head(m.LESSON, 3, f"Lesson {m.LESSON} Visual Review", "Identify, label and interpret: no notes")}']
    for i, v in enumerate(m.VISUAL, 1):
        qs = "".join(f"<li>{q}<div class='lines'>{'<div></div>' * v.get('lines', 1)}</div></li>" for q in v["qs"])
        img = v.get("html") or f'<img src="{{{{IMG:dg/{v["img"]}}}}}" style="width:{v.get("width", "100%")}">'
        brk = " pb" if v.get("newpage") else ""
        out.append(f'<div class="vis{brk}"><div class="cmp-t"><span>V{i}</span>{v["title"]}</div><p class="vis-intro">{v["intro"]}</p>'
                   f'<figure>{img}</figure><ol class="vis-q">{qs}</ol></div>')
    out.append("</section>"); return "".join(out)

def problems(m):
    out = []; k = 0
    for li, (lev, blurb, probs) in enumerate(m.LEVELS):
        sub = "From the basics to AP Exam level &bull; worked solutions at the back of the guide"
        top = head(m.LESSON, 4, f"Lesson {m.LESSON} Graded Problem Set", sub) if li == 0 else ""
        ps = []
        for p in probs:
            k += 1
            ps.append(f'<div class="prob"><div class="pn">{k}</div><div class="pq">{p["q"]}'
                      + (f"<div class='lines'>{'<div></div>' * p.get('lines', 2)}</div>" if p.get("lines", 2) else "") + '</div></div>')
        out.append(f'<section class="rv-item{" rv-cont" if li else ""}">{top}<div class="lvl lvl{li+1}"><b>Level {li+1}</b><span>{lev}</span><em>{blurb}</em></div>{"".join(ps)}</section>')
    return "".join(out)

def solutions(mods):
    out = ['<section class="practice-head rubric sols"><div class="subtopic-mark" data-title="Worked Solutions"></div><h1>Worked Solutions: Review Toolkits</h1>'
           '<p class="small">Solutions show the reasoning an AP reader wants to see: the setup, the biology behind each step, and the final answer.</p>']
    for m in mods:
        n = m.LESSON
        cls = ' class="sol-new"' if n > mods[0].LESSON else ''
        out.append(f'<h2{cls}>Lesson {n}: {m.TITLE}</h2><h3>Visual Review</h3>')
        for i, v in enumerate(m.VISUAL, 1):
            out.append(f'<div class="r-h">V{i}. {v["title"]}</div><ol class="sol-l">' + "".join(f"<li>{a}</li>" for a in v["ans"]) + "</ol>")
        out.append("<h3>Graded Problem Set</h3>")
        k = 0
        for li, (lev, blurb, probs) in enumerate(m.LEVELS):
            out.append(f'<div class="sol-lvl">Level {li+1}: {lev}</div>')
            for p in probs:
                k += 1
                out.append(f'<div class="sol"><b class="k">{k}.</b><div>{p["sol"]}</div></div>')
    out.append("</section>")
    return "".join(out)

def main():
    mods = [load(p) for p in sorted(R.glob("lesson*.py"))]
    for m in mods:
        n = m.LESSON
        assert len(m.CHEAT) and len(m.COMPARE) and len(m.VISUAL) and len(m.LEVELS) == 3, n
        for v in m.VISUAL: assert len(v["qs"]) == len(v["ans"]), (n, v["title"])
        (SRC / f"{n}5-review-lesson{n}.html").write_text(opener(m) + cheat(m) + compare(m) + visual(m) + problems(m))
        print(f"Lesson {n}: {len(m.COMPARE)} tables, {len(m.VISUAL)} visuals, {sum(len(l[2]) for l in m.LEVELS)} problems, {len(m.CARDS)} cards")
    (SRC / "92-solutions.html").write_text(solutions(mods))

if __name__ == "__main__":
    main()
