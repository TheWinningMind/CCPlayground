"""Build the companion booklet: AP Biology Unit 4, Three Full-Length Practice Exams.

Usage: python3 exams/build_exams.py
Content lives in exams/exam1.py, exam2.py, exam3.py (each defines NOTE, ITEMS, FRQS, SEED).
Output: output/AP-Biology-Unit-4-Practice-Exams.pdf (two passes so the contents page has page numbers).
"""
import html, importlib, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path[:0] = [str(HERE), str(ROOT)]
import build, kit  # noqa: E402

BUILD, OUT = ROOT / ".build" / "exams", ROOT / "output"
PDF = OUT / "AP-Biology-Unit-4-Practice-Exams.pdf"
AUTHOR = build.AUTHOR

EXTRA_CSS = r"""
@page { @top-left { content: "AP\00AE  Biology \2022  Unit 4 Practice Exams"; } }
.bubble-sheet { display: grid; grid-template-columns: repeat(4, 1fr); grid-auto-flow: column; grid-template-rows: repeat(15, auto);
  gap: 5pt 0.25in; margin: 0.15in 0 0.2in; font-family: Inter, sans-serif; }
.bs-r { display: flex; align-items: center; gap: 5pt; }
.bs-r b { width: 0.28in; text-align: right; font-size: 10pt; color: var(--teal); }
.bs-r span { width: 17pt; height: 17pt; border: 1.1pt solid #556; border-radius: 50%; display: inline-flex; align-items: center;
  justify-content: center; font-size: 7.5pt; font-weight: 700; color: #667; }
.tag { font: 700 7.6pt Inter; color: #6a3d9a; background: #f2ebfa; border-radius: 3pt; padding: 0 4pt; margin-right: 3pt; white-space: nowrap; }
.stim figure { margin: 0.06in 0; }
.qsec { counter-reset: fig; }
.qsec figure { counter-increment: fig; }
.qsec figcaption::before { content: "Figure " counter(fig) ".  "; }
.lns { margin: 2pt 0 10pt; }
.lns div { height: 0.3in; border-bottom: 0.8pt solid #b7c4c8; }
ol.rubric { list-style: none; padding-left: 0; }
.exam-s2 .frq + .frq { break-before: page; }
.stim p { margin: 0 0 4pt; }
.formula td, .formula th { font-size: 10pt; }
.chi td, .chi th { text-align: center; padding: 2pt 7pt; font-size: 10pt; }
.exam-divider { break-before: page; page: plain; height: 9.4in; display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center; }
.exam-divider .n { font: 900 80pt/1 Inter; color: var(--teal); }
.exam-divider .l { font: 800 13pt Inter; letter-spacing: 0.3em; color: var(--orange); text-transform: uppercase; }
.exam-divider .d { font: 600 14pt/1.5 Inter; color: #333; margin-top: 0.2in; }
.exam-divider .rules { font: 500 11pt/1.6 Inter; color: #444; margin-top: 0.3in; max-width: 5in; }
"""

def cover():
    s = (ROOT / "src" / "00-front.html").read_text()
    c = s[:s.index("</section>") + len("</section>")]
    c = c.replace('<div class="c5-title">Cell Communication &amp; Cell Cycle</div>',
                  '<div class="c5-title">3 Full-Length Practice Exams</div>')
    c = c.replace('<b>The Comprehensive Study Guide:</b> lessons, diagrams, practice questions, mind maps and full answer explanations',
                  '<b>Cell Communication &amp; Cell Cycle:</b> 180 AP-style MCQs, 18 FRQs, scoring guidelines and full answer explanations')
    left_old = c[c.index('<div class="c5-left">'):c.index('<div class="c5-auth">')]
    left_new = ('<div class="c5-left">'
                '<div class="c5-les"><div class="m">EXAM 1<span>STANDARD</span></div><div class="t">Build Confidence with Exam-Style Questions</div></div>'
                '<div class="c5-les"><div class="m">EXAM 2<span>CHALLENGING</span></div><div class="t">Data, Models &amp; Experimental Design</div></div>'
                '<div class="c5-les"><div class="m">EXAM 3<span>ADVANCED</span></div><div class="t">Novel Contexts at Exam-Day Difficulty</div></div>'
                '<div class="c5-pills"><div class="c5-pill">60 MCQs + 6 FRQs per exam</div><div class="c5-pill">Every answer explained</div>'
                '<div class="c5-pill">Rubrics &amp; model answers</div><div class="c5-pill">Score-conversion tables</div></div></div>\n')
    return c.replace(left_old, left_new)

def front(mods):
    toc = []
    for m in mods:
        n = m.N
        toc += [f'<li class="part"><span>Practice Exam {n}: {m.NOTE}</span></li>',
                f'<li class="sub"><span>Exam {n} Answer Sheet</span><span class="dots"></span><span class="pg" data-toc="Exam {n} Answer Sheet"></span></li>',
                f'<li class="sub"><span>Section I: Multiple Choice</span><span class="dots"></span><span class="pg" data-toc="Exam {n} Section I"></span></li>',
                f'<li class="sub"><span>Section II: Free Response</span><span class="dots"></span><span class="pg" data-toc="Exam {n} Section II"></span></li>']
    toc.append('<li class="part"><span>Answers &amp; Scoring</span></li>')
    for m in mods:
        toc.append(f'<li class="sub"><span>Answers: Practice Exam {m.N}</span><span class="dots"></span><span class="pg" data-toc="Answers: Practice Exam {m.N}"></span></li>')
    toc.append('<li class="sub"><span>Scoring Your Exams</span><span class="dots"></span><span class="pg" data-toc="Scoring Your Exams"></span></li>')
    chi = "".join(f"<td>{v}</td>" for v in (3.84, 5.99, 7.81, 9.49, 11.07, 12.59, 14.07, 15.51))
    chi1 = "".join(f"<td>{v}</td>" for v in (6.63, 9.21, 11.34, 13.28, 15.09, 16.81, 18.48, 20.09))
    return f"""
<section style="break-after:page">
  <h1>How to Use These Exams</h1>
  <p>This booklet accompanies the <i>AP Biology Unit 4 Study Guide</i>. It has <b>three complete practice exams</b>, each built like the real AP Biology Exam but written entirely on Unit 4: <b>Cell Communication and Cell Cycle</b> (Topics 4.1&ndash;4.7). Every question is new; none repeats the study guide or released College Board questions.</p>
  <table>
    <thead><tr><th>Exam</th><th>Level</th><th>Best used</th></tr></thead>
    <tbody>
      <tr><td><b>Exam 1</b></td><td>Standard</td><td>Right after you finish studying the unit, to find your weak topics.</td></tr>
      <tr><td><b>Exam 2</b></td><td>Challenging</td><td>After reviewing the topics Exam 1 flagged. More data, more experiments.</td></tr>
      <tr><td><b>Exam 3</b></td><td>Advanced</td><td>A week before the unit test or AP Exam. Unfamiliar contexts that test real reasoning.</td></tr>
    </tbody>
  </table>
  <h3>Each exam has the real AP format</h3>
  <table>
    <thead><tr><th>Section</th><th>Questions</th><th>Time</th></tr></thead>
    <tbody>
      <tr><td>I: Multiple Choice</td><td>60 questions with 4 choices; most are in sets built on a diagram, graph, model or data table.</td><td>90 min</td></tr>
      <tr><td>II: Free Response</td><td>Q1&ndash;2: <b>Interpreting and Evaluating Experimental Results</b> (Q1 includes a graph to draw). Q3: <b>Scientific Investigation</b>. Q4: <b>Conceptual Analysis</b>. Q5: <b>Analyze Model or Visual Representation</b>. Q6: <b>Analyze Data</b>.</td><td>90 min</td></tr>
    </tbody>
  </table>
  <h3>Exam-day rules to practise now</h3>
  <ul>
    <li><b>Time yourself strictly:</b> 90 minutes for Section I, a 10-minute break, then 90 minutes for Section II.</li>
    <li>Use the <b>answer sheet</b> before each exam. There is no penalty for guessing, so answer every question.</li>
    <li>Use only the <b>Equations and Formulas</b> page and a calculator, as on the real exam.</li>
    <li>In Section II, answer in <b>complete sentences</b>, label graph axes with units, and follow the task verb (identify, describe, explain, justify, predict).</li>
    <li>Then <b>mark your own work</b> with the answer key and scoring guidelines, and use the topic table in each key to find what to revise.</li>
  </ul>
</section>

<section class="toc" style="break-after:page">
  <h1>Contents</h1>
  <ol>
    <li class="sub"><span>Equations and Formulas</span><span class="dots"></span><span class="pg" data-toc="Equations and Formulas"></span></li>
    {''.join(toc)}
  </ol>
</section>

<section class="topic">
  <div class="eyebrow">Use with every exam</div><h1>Equations and Formulas</h1>
  <table class="formula">
    <thead><tr><th>Statistic</th><th>Formula</th><th>Key</th></tr></thead>
    <tbody>
      <tr><td>Mean</td><td><i>x&#772;</i> = (1/<i>n</i>) &Sigma; <i>x<sub>i</sub></i></td><td rowspan="3"><i>n</i> = sample size<br><i>x</i> = individual value<br><i>s</i> = sample standard deviation<br>SE<sub><i>x&#772;</i></sub> = standard error of the mean</td></tr>
      <tr><td>Standard deviation</td><td><i>s</i> = &radic;[ &Sigma;(<i>x<sub>i</sub></i> &minus; <i>x&#772;</i>)<sup>2</sup> / (<i>n</i> &minus; 1) ]</td></tr>
      <tr><td>Standard error of the mean</td><td>SE<sub><i>x&#772;</i></sub> = <i>s</i> / &radic;<i>n</i> &nbsp;&nbsp; (95% CI &asymp; <i>x&#772;</i> &plusmn; 2 SE)</td></tr>
      <tr><td>Chi-square</td><td>&chi;<sup>2</sup> = &Sigma; (<i>o</i> &minus; <i>e</i>)<sup>2</sup> / <i>e</i></td><td><i>o</i> = observed, <i>e</i> = expected; degrees of freedom = number of categories &minus; 1</td></tr>
      <tr><td>Rate</td><td>Rate = change in <i>y</i> / change in <i>t</i></td><td>Use the units of both axes</td></tr>
      <tr><td>Percent change</td><td>% change = (final &minus; initial) / initial &times; 100</td><td></td></tr>
      <tr><td>Mitotic index</td><td>Mitotic index = cells in mitosis / total cells counted</td><td>Often written as a percentage</td></tr>
      <tr><td>Time in a phase</td><td>Time in phase &asymp; (fraction of cells in that phase) &times; total cell-cycle time</td><td>Valid for an unsynchronized, steadily dividing population</td></tr>
    </tbody>
  </table>
  <h3>Chi-square critical values</h3>
  <table class="chi">
    <thead><tr><th><i>p</i></th><th colspan="8">Degrees of freedom</th></tr>
      <tr><th></th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th><th>7</th><th>8</th></tr></thead>
    <tbody><tr><td><b>0.05</b></td>{chi}</tr><tr><td><b>0.01</b></td>{chi1}</tr></tbody>
  </table>
  <p class="small">If the calculated &chi;<sup>2</sup> is <b>greater than</b> the critical value, reject the null hypothesis: the difference between observed and expected is unlikely to be due to chance alone.</p>
</section>
"""

def divider(m):
    return (f'<section class="exam-divider"><div class="l">AP&reg; Biology &middot; Unit 4</div><div class="n">Exam {m.N}</div>'
            f'<div class="d">{m.NOTE}</div><div class="rules">Section I: 60 multiple-choice questions, 90 minutes<br>'
            'Section II: 6 free-response questions, 90 minutes<br>Calculator allowed &middot; Equations and Formulas page allowed</div></section>')

def scoring(mods):
    return """
<section class="topic ans"><div class="eyebrow">After each exam</div><h1>Scoring Your Exams</h1>
<p>On the real AP Exam the multiple-choice section and the free-response section are each worth <b>50%</b> of the composite score. Use this to estimate your score:</p>
<table class="formula"><tbody>
<tr><td><b>Section I</b></td><td>Number correct (out of 60) &times; 0.8333 = ______</td></tr>
<tr><td><b>Section II</b></td><td>FRQ points (out of 33: 9 + 8 + 4 + 4 + 4 + 4) &times; 1.5152 = ______</td></tr>
<tr><td><b>Composite</b></td><td>Section I + Section II = ______ (out of 100)</td></tr>
</tbody></table>
<table><thead><tr><th>Composite score</th><th>Estimated AP score</th><th>What it means</th></tr></thead><tbody>
<tr><td>72&ndash;100</td><td><b>5</b></td><td>Extremely well qualified: Unit 4 is a strength.</td></tr>
<tr><td>58&ndash;71</td><td><b>4</b></td><td>Well qualified: revise the topics your key flagged.</td></tr>
<tr><td>44&ndash;57</td><td><b>3</b></td><td>Qualified: rework the explanations for every miss.</td></tr>
<tr><td>30&ndash;43</td><td><b>2</b></td><td>Possibly qualified: reread the study guide notes first.</td></tr>
<tr><td>0&ndash;29</td><td><b>1</b></td><td>Start again with the notes and mind maps.</td></tr>
</tbody></table>
<p class="small"><b>Important:</b> this conversion is <b>unofficial</b>. The College Board sets the cut scores for each year&rsquo;s exam, and a single unit is not the whole course. Use it to track progress from Exam 1 to Exam 3, not as a prediction of your AP score.</p>
<h3>Track your progress</h3>
<table><thead><tr><th>Exam</th><th>MCQ / 60</th><th>FRQ / 33</th><th>Composite</th><th>Estimated score</th><th>Topics to revise</th></tr></thead><tbody>
<tr><td>Exam 1</td><td></td><td></td><td></td><td></td><td style="height:0.45in"></td></tr>
<tr><td>Exam 2</td><td></td><td></td><td></td><td></td><td style="height:0.45in"></td></tr>
<tr><td>Exam 3</td><td></td><td></td><td></td><td></td><td style="height:0.45in"></td></tr>
</tbody></table>
<p class="small" style="margin-top:0.3in">&copy; 2026 {AUTHOR}. All questions in this booklet are original. AP&reg; is a registered trademark of the College Board, which is not affiliated with, and does not endorse, this book.</p>
</section>""".replace("{AUTHOR}", html.escape(AUTHOR))

def load():
    mods = []
    for n in (1, 2, 3):
        if (HERE / f"exam{n}.py").exists():
            m = importlib.import_module(f"exam{n}"); m.N = n
            m.QS = kit.assign_letters(m.ITEMS, m.SEED)
            mods.append(m)
    return mods

def assemble(mods, toc):
    body = [cover(), front(mods)]
    for m in mods:
        body += [divider(m), kit.answer_sheet(m.N), kit.section1(m.N, m.ITEMS, m.NOTE), kit.section2(m.N, m.FRQS, m.NOTE)]
    for m in mods:
        body.append(kit.keys(m.N, m.QS, m.FRQS))
    body.append(scoring(mods))
    b = "\n".join(body).replace("{{AUTHOR}}", html.escape(AUTHOR))
    for attr in ("src", "href"):
        b = b.replace(f'{attr}="img/', f'{attr}="{(ROOT / "img").as_uri()}/')
    b = b.replace('url("img/', f'url("{(ROOT / "img").as_uri()}/')
    if toc:
        b = re.sub(r'data-toc="([^"]+)"><', lambda x: f'data-toc="{x.group(1)}">{toc.get(html.unescape(x.group(1)), "")}<', b)
    css = (ROOT / "src" / "style.css").read_text() + EXTRA_CSS
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>AP Biology Unit 4 Practice Exams</title>'
            f'<style>{css}</style></head><body>{b}</body></html>')

def main():
    BUILD.mkdir(parents=True, exist_ok=True); OUT.mkdir(exist_ok=True)
    build.BUILD = BUILD
    mods = load()
    h1 = assemble(mods, None)
    keys = [html.unescape(k) for k in re.findall(r'data-toc="([^"]+)"', h1)]
    (BUILD / "p1.html").write_text(h1); build.render(BUILD / "p1.html", BUILD / "p1.pdf")
    toc = build.find_pages(BUILD / "p1.pdf", keys)
    missing = [k for k in keys if k not in toc]
    if missing: print("WARNING: TOC entries not found:", missing)
    (BUILD / "final.html").write_text(assemble(mods, toc))
    build.render(BUILD / "final.html", PDF)
    import pdfplumber
    with pdfplumber.open(PDF) as p: n = len(p.pages)
    print("TOC:", json.dumps(toc)); print("Pages:", n, "->", PDF)
    # KDP paperback interior: the full-bleed cover becomes a title page inside the margins (same page count).
    final = (BUILD / "final.html").read_text()
    i = final.index('<section class="cover'); j = final.index("</section>", i) + len("</section>")
    title = ('<section class="title-page"><div class="band"><div class="kicker">AP&reg; Biology &middot; Unit 4</div>'
             '<div class="big">3 Practice Exams</div><div class="sub">Cell Communication<br>and Cell Cycle</div></div>'
             '<div class="feat"><div>3 full-length exams, Topics 4.1&ndash;4.7</div><div>Standard, challenging and advanced levels</div>'
             '<div>180 AP-style multiple-choice questions</div><div>18 free-response questions</div>'
             '<div>Every answer explained</div><div>Scoring guidelines &amp; score conversion</div></div>'
             f'<div><div class="author">{html.escape(AUTHOR)}</div><div class="sans small" style="color:#666">2026&ndash;2027 Edition. '
             'AP&reg; is a registered trademark of the College Board, which is not affiliated with this book.</div></div></section>')
    (BUILD / "kdp.html").write_text(final[:i] + title + final[j:])
    kdp = OUT / "AP-Biology-Unit-4-Practice-Exams-KDP-Paperback-Interior.pdf"
    build.render(BUILD / "kdp.html", kdp)
    with pdfplumber.open(kdp) as p: k = len(p.pages)
    assert k == n, f"KDP interior has {k} pages, expected {n}"
    print("KDP interior:", k, "pages ->", kdp)
    for m in mods:
        c = {L: sum(q["ans"] == L for q in m.QS) for L in "ABCD"}
        print(f"Exam {m.N}: keys {c}, FRQ points {[f['points'] for f in m.FRQS]}")

if __name__ == "__main__":
    main()
