"""Generate practice-question pages and the answer key from questions/*.py.

Each questions/lessonN.py defines LESSON (int), TITLE (str), MCQ (list of dict) and FRQ (list of dict).
MCQ: stem, ch (4 choices), a ("A"-"D"), why.   Optional: intro (shared stimulus shown before the question).
FRQ: title, kind, pts, body, parts (list of str), lines (list of int), rubric (list of str, one per part).
"""
import importlib.util, html
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
Q, SRC = ROOT / "questions", ROOT / "src"

def load(p):
    spec = importlib.util.spec_from_file_location(p.stem, p); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

def mcq_html(mcq, start=1):
    out = [f'<div class="quiz" style="counter-reset:q {start-1}">']
    for q in mcq:
        if q.get("intro"): out.append(f'<div class="set-intro">{q["intro"]}</div>')
        import re as _re
        ch = "".join(f"<li>{c}</li>" for c in q["ch"])
        L = max(len(_re.sub(r"<[^>]+>|&[a-z#0-9]+;", "x", c)) for c in q["ch"])
        cls = "ch g4" if L <= 14 else ("ch g2" if L <= 42 else "ch")
        out.append(f'<div class="q"><div class="stem">{q["stem"]}</div><ol class="{cls}">{ch}</ol></div>')
    out.append("</div>"); return "".join(out)

def frq_html(frq, label):
    out = []
    for i, f in enumerate(frq, 1):
        parts = []
        for j, p in enumerate(f["parts"]):
            n = f.get("lines", [4] * len(f["parts"]))[j] if j < len(f.get("lines", [])) else 4
            parts.append(f"<li>{p}<div class='lines'>{'<div></div>' * n}</div></li>")
        out.append(f'<div class="frq"><div class="frq-h">{label}{i}. {f["title"]}<span>{f["kind"]} &bull; {f["pts"]} pts</span></div>'
                   f'{f["body"]}<ol class="parts">{"".join(parts)}</ol></div>')
    return "".join(out)

def main():
    keys, rubrics = [], []
    for p in sorted(Q.glob("lesson*.py")):
        m = load(p); n = m.LESSON
        page = [f'<section class="practice-head"><div class="subtopic-mark" data-title="Lesson {n} Practice"></div>'
                f'<h2>Lesson {n} Practice: Multiple Choice</h2>'
                f'<p class="small"><b>Directions:</b> Each question is followed by four suggested answers. Select the one that is best in each case. Suggested time: 33 minutes for 25 questions. Answers are in the Answer Key at the back of the guide.</p>'
                + mcq_html(m.MCQ) + '</section>']
        page.append(f'<section class="practice-head"><h2>Lesson {n} Practice: Free Response</h2>'
                    f'<p class="small"><b>Directions:</b> Answer each part in complete sentences unless a calculation, graph, or diagram is requested. Scoring guidelines are at the back of the guide.</p>'
                    + frq_html(m.FRQ, f"L{n}-Q") + '</section>')
        (SRC / f"{n}9-practice-lesson{n}.html").write_text("".join(page))
        assert all(len(q["ch"]) == 4 and q["a"] in "ABCD" for q in m.MCQ), p
        keys.append((n, m.TITLE, m.MCQ))
        rubrics.append((n, m.TITLE, m.FRQ))
    cum = load(Q / "cumulative.py") if (Q / "cumulative.py").exists() else None
    if cum:
        (SRC / "80-cumulative.html").write_text(
            '<section class="practice-head"><div class="subtopic-mark" data-title="Unit 5 Review"></div><h1>Unit 5 Cumulative Free-Response Questions</h1>'
            + cum.INTRO + frq_html(cum.FRQ, "Q") + "</section>")
    a = ['<section class="practice-head answers"><div class="subtopic-mark" data-title="Answer Key"></div><h1>Answer Key: Multiple Choice</h1>']
    for n, title, mcq in keys:
        dist = {L: sum(q["a"] == L for q in mcq) for L in "ABCD"}
        a.append(f'<h3>Lesson {n}: {title}</h3>')
        a.append('<table class="t data" style="font-size:9.5pt"><tr>' + "".join(f"<th>{i}</th>" for i in range(1, 14)) + "</tr><tr>"
                 + "".join(f"<td>{q['a']}</td>" for q in mcq[:13]) + "</tr><tr>" + "".join(f"<th>{i}</th>" for i in range(14, 26)) + "<th></th></tr><tr>"
                 + "".join(f"<td>{q['a']}</td>" for q in mcq[13:]) + "<td></td></tr></table>")
        for i, q in enumerate(mcq, 1):
            a.append(f'<p class="a"><b class="k">{i}. {q["a"]}</b>{q["why"]}</p>')
    a.append("</section>")
    a.append('<section class="practice-head rubric"><h1>Scoring Guidelines: Lesson Free Response</h1>'
             '<p class="small">Each <span class="pt">1 pt</span> marks one scoring point. Accept equivalent wording that shows the same biological understanding. Points are awarded only for responses that are correct and specific.</p>')
    for n, title, frq in rubrics:
        a.append(f'<h2>Lesson {n}: {title}</h2>')
        for i, f in enumerate(frq, 1):
            a.append(f'<div class="r-h">L{n}-Q{i}. {f["title"]} ({f["pts"]} points)</div><ol type="a">' + "".join(f"<li>{r}</li>" for r in f["rubric"]) + "</ol>")
    a.append("</section>")
    if cum:
        a.append('<section class="practice-head rubric"><h1>Scoring Guidelines: Cumulative Free Response</h1>')
        for i, f in enumerate(cum.FRQ, 1):
            a.append(f'<div class="r-h">Q{i}. {f["title"]} ({f["pts"]} points)</div><ol type="a">' + "".join(f"<li>{r}</li>" for r in f["rubric"]) + "</ol>")
        a.append("</section>")
    (SRC / "90-answers.html").write_text("".join(a))
    for n, title, mcq in keys:
        print(n, {L: sum(q["a"] == L for q in mcq) for L in "ABCD"}, len(mcq), "MCQ")

if __name__ == "__main__":
    main()
