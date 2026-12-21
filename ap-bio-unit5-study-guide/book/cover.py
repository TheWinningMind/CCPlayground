"""HTML for the complete-book front cover, back cover, part dividers and notes pages.
Visual language matches the Unit 1 cover: deep teal-navy ground, amber accent, Inter type,
flat geometric line-art motif with amber and grey-blue nodes, accent-barred feature badges."""

BASE_CSS = """
@page { size: 8.5in 11in; margin: 0; }
:root { --bg:#0d2b33; --bg2:#123c46; --accent:#f2b33d; --ink:#ffffff; --soft:#b9d3d8; --line:#2c6170; }
* { box-sizing:border-box; margin:0; }
html { -webkit-print-color-adjust:exact; print-color-adjust:exact; }
body { font-family:Inter, sans-serif; }
.pg { width:8.5in; height:11in; position:relative; overflow:hidden; break-after:page; }
.dark { background:var(--bg); color:var(--ink); }
"""

def helix_motif(cls="motif", scale=1.0):
    """Flat line-art DNA double helix descending into a replicated chromosome (X) with gene bands."""
    import math
    pts1, pts2, rungs, nodes = [], [], [], []
    x0, y0, L, amp, turns = 300, 40, 330, 92, 2.0
    for i in range(0, 121):
        t = i / 120
        y = y0 + t * L
        ph = t * turns * 2 * math.pi
        pts1.append((x0 + amp * math.sin(ph), y)); pts2.append((x0 - amp * math.sin(ph), y))
    for k in range(1, 16):
        t = k / 16; y = y0 + t * L; ph = t * turns * 2 * math.pi
        a, b = x0 + amp * math.sin(ph), x0 - amp * math.sin(ph)
        rungs.append((a, y, b, y))
    path = lambda P: "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in P)
    s = [f'<svg class="{cls}" viewBox="0 0 600 640" xmlns="http://www.w3.org/2000/svg">']
    s.append('<g stroke="#f2b33d" stroke-width="5" stroke-dasharray="10 9" opacity=".9">' + "".join(
        f'<line x1="{a:.1f}" y1="{y:.1f}" x2="{b:.1f}" y2="{y2:.1f}"/>' for a, y, b, y2 in rungs if abs(a - b) > 24) + "</g>")
    s.append(f'<g fill="none" stroke="#2c6170" stroke-width="8" stroke-linecap="round"><path d="{path(pts1)}"/><path d="{path(pts2)}"/></g>')
    # replicated chromosome (two sister chromatids joined at the centromere), outlined like the hexagons
    cx, cy = 300, 520
    s.append('<g fill="none" stroke="#2c6170" stroke-width="8" stroke-linecap="round">'
             f'<line x1="{cx-70}" y1="{cy-90}" x2="{cx+70}" y2="{cy+90}"/><line x1="{cx+70}" y1="{cy-90}" x2="{cx-70}" y2="{cy+90}"/></g>')
    s.append('<g stroke="#f2b33d" stroke-width="8" stroke-linecap="round">'
             f'<line x1="{cx-52}" y1="{cy-67}" x2="{cx-36}" y2="{cy-46}"/><line x1="{cx+52}" y1="{cy-67}" x2="{cx+36}" y2="{cy-46}"/></g>')
    s.append('<g stroke="#b9d3d8" stroke-width="8" stroke-linecap="round">'
             f'<line x1="{cx-48}" y1="{cy+61}" x2="{cx-32}" y2="{cy+40}"/><line x1="{cx+48}" y1="{cy+61}" x2="{cx+32}" y2="{cy+40}"/></g>')
    s.append(f'<g stroke="#f2b33d" stroke-width="5" stroke-dasharray="10 10"><line x1="300" y1="{y0+L+6}" x2="300" y2="{cy-28}"/></g>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="26" fill="#f2b33d"/>')
    # nodes on the helix backbone, as on the Unit 1 hexagon motif
    for t, side, r, col in [(0.0, 1, 16, "#b9d3d8"), (0.125, 1, 20, "#f2b33d"), (0.375, -1, 14, "#b9d3d8"), (0.625, 1, 14, "#b9d3d8"), (0.875, -1, 20, "#f2b33d")]:
        y = y0 + t * L; ph = t * turns * 2 * math.pi
        x = x0 + side * amp * math.sin(ph) if t else x0
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{col}"/>')
    s.append("</svg>")
    return "".join(s)

def front(author, stats):
    return f"""<section class="pg dark front">
<style>
.front {{ padding:.85in .6in .6in .65in; }}
.front .motif {{ position:absolute; right:-.45in; top:4.3in; width:5.15in; }}
.kicker {{ font:800 15pt Inter; letter-spacing:.32em; color:var(--accent); }}
.unit {{ font:900 108pt/.9 Inter; letter-spacing:-.03em; margin-top:.15in; }}
.title {{ font:800 46pt/1.02 Inter; letter-spacing:-.01em; margin-top:.1in; }}
.topics {{ font:700 12.5pt Inter; color:var(--accent); letter-spacing:.04em; margin-top:.12in; }}
.sub {{ font:600 16pt/1.32 Inter; color:var(--soft); margin-top:.2in; max-width:5.3in; }}
.badges {{ position:absolute; left:.65in; bottom:1.3in; width:4.45in; }}
.badges div {{ font:700 11.5pt/1.25 Inter; padding:.085in 0 .085in .2in; border-left:4pt solid var(--accent); margin-bottom:.09in; background:rgba(255,255,255,.06); }}
.badges b {{ color:var(--accent); font-weight:800; }}
.author {{ position:absolute; left:.65in; bottom:.6in; font:700 13pt Inter; letter-spacing:.08em; color:var(--soft); }}
.edition {{ position:absolute; right:.6in; bottom:.6in; font:800 9pt Inter; letter-spacing:.22em; color:var(--bg); background:var(--accent); padding:5pt 10pt; border-radius:2pt; }}
</style>
{helix_motif()}
<div class="kicker">AP&reg; BIOLOGY</div>
<div class="unit">Unit 5</div>
<div class="title">Heredity</div>
<div class="topics">Topics 5.1&ndash;5.6 &nbsp;&bull;&nbsp; 8&ndash;11% of the AP Exam</div>
<div class="sub">The Complete Study Guide: lessons, diagrams, review toolkits, mind maps, practice questions, flash cards, and full answer explanations</div>
<div class="badges">
  <div>All 6 topics in 5 lessons + 5 review toolkits</div>
  <div><b>{stats['questions']}+</b> AP-style questions and graded problems</div>
  <div>Mind maps, flowcharts &amp; {stats['misc']} misconceptions</div>
  <div><b>{stats['whoami']}</b> &ldquo;Who Am I?&rdquo; clues + <b>{stats['cards']}</b> flash cards</div>
  <div>Free-response practice with scoring guides</div>
</div>
<div class="author">{author}</div>
<div class="edition">COMPLETE EDITION</div>
</section>"""

def back(stats):
    return f"""<section class="pg dark back">
<style>
.back {{ padding:.8in .7in .6in .7in; }}
.back h2 {{ font:800 23pt/1.15 Inter; margin-bottom:.2in; max-width:6.6in; }}
.back h2 span {{ color:var(--accent); }}
.back p {{ font:400 11.5pt/1.5 Inter; color:#e3eef0; margin-bottom:.14in; max-width:6.9in; }}
.back ul {{ list-style:none; padding:0; margin:.06in 0 .18in; }}
.back li {{ font:600 11pt/1.4 Inter; padding-left:.26in; position:relative; margin-bottom:.075in; }}
.back li::before {{ content:""; position:absolute; left:0; top:.06in; width:.1in; height:.1in; background:var(--accent); }}
.parts {{ display:grid; grid-template-columns:1fr 1fr; gap:.12in; margin:.1in 0 .22in; }}
.parts div {{ border-left:4pt solid var(--accent); background:rgba(255,255,255,.06); padding:.08in .14in; font:500 10pt/1.35 Inter; color:#e3eef0; }}
.parts b {{ display:block; font:800 9pt Inter; letter-spacing:.18em; color:var(--accent); margin-bottom:2pt; }}
.back .fine {{ position:absolute; left:.7in; bottom:.6in; width:4.6in; font:400 7.5pt/1.4 Inter; color:var(--soft); }}
.back .motif-sm {{ position:absolute; right:.45in; bottom:.4in; width:2.1in; opacity:.85; }}
</style>
<h2>Understand how traits pass from one generation to the next, and <span>score the points</span> the AP Exam rewards.</h2>
<p>Unit 5 explains why you resemble your family yet are genetically unique. It covers how meiosis shuffles chromosomes, how Mendel's laws predict the results of crosses, why many traits break those rules, how the environment shapes phenotype, and what happens when chromosomes are inherited incorrectly. This book teaches each idea clearly, then trains you to apply it on exam-style questions.</p>
<ul>
  <li>Five lessons covering Topics 5.1&ndash;5.6, with labelled diagrams, real micrographs, mnemonics and misconception alerts</li>
  <li>Solved monohybrid, dihybrid and test crosses, pedigree analysis and the chi-square test, step by step</li>
  <li>A Review Toolkit after every lesson: one-page cheat sheet, compare-and-contrast tables, visual review and a graded problem set</li>
  <li>{stats['mcq']} multiple-choice questions, {stats['frq']} free-response questions and {stats['problems']} graded problems, all with full solutions and scoring guidelines</li>
  <li>Mind maps, flowcharts, {stats['misc']} misconceptions and {stats['dyk']} &ldquo;Do You Know?&rdquo; facts; {stats['whoami']} &ldquo;Who Am I?&rdquo; clues; {stats['cards']} print-and-cut flash cards</li>
</ul>
<div class="parts">
  <div><b>PART I</b>Study Guide: lessons, review toolkits, practice and answers</div>
  <div><b>PART II</b>Mind Maps, Flowcharts, Misconceptions &amp; Do You Know?</div>
  <div><b>PART III</b>&ldquo;Who Am I?&rdquo; Identity Challenge with answer key</div>
  <div><b>PART IV</b>Flash Cards: duplex, colour-coded by lesson</div>
</div>
<p>Ideal for students taking AP Biology, for summer preparation, and for review before unit tests and the AP Exam.</p>
{helix_motif("motif-sm")}
<div class="fine">AP&reg; and Advanced Placement&reg; are registered trademarks of the College Board, which is not affiliated with, and does not endorse, this product. Images credited in the Image Credits section are used under their stated open licences.</div>
</section>"""

def divider(num, title, blurb, items, start_note):
    lis = "".join(f"<li>{i}</li>" for i in items)
    return f"""<section class="pg dark divider">
<style>
.divider {{ padding:1.1in .75in .7in; }}
.divider .pn {{ font:800 14pt Inter; letter-spacing:.32em; color:var(--accent); }}
.divider .big {{ font:900 150pt/.85 Inter; letter-spacing:-.04em; color:var(--line); margin:.12in 0 .1in -.06in; }}
.divider h1 {{ font:800 36pt/1.08 Inter; max-width:6.6in; }}
.divider .bl {{ font:500 13pt/1.45 Inter; color:var(--soft); margin-top:.2in; max-width:6.3in; }}
.divider ul {{ list-style:none; padding:0; margin-top:.35in; max-width:6.6in; }}
.divider li {{ font:600 11.5pt/1.35 Inter; padding:.08in 0 .08in .2in; border-left:4pt solid var(--accent); background:rgba(255,255,255,.06); margin-bottom:.08in; }}
.divider .note {{ position:absolute; left:.75in; bottom:.65in; font:700 10pt Inter; letter-spacing:.08em; color:var(--soft); }}
.divider .motif-sm {{ position:absolute; right:.5in; bottom:.45in; width:1.7in; opacity:.6; }}
</style>
<div class="pn">PART {["", "I", "II", "III", "IV"][num]}</div><div class="big">0{num}</div>
<h1>{title}</h1><div class="bl">{blurb}</div><ul>{lis}</ul>
<div class="note">{start_note}</div>{helix_motif("motif-sm")}
</section>"""

def notes():
    lines = "".join('<div style="border-bottom:.6pt solid #c9d1d6;height:.34in"></div>' for _ in range(24))
    return f"""<section class="pg" style="padding:.85in .75in"><div style="font:800 13pt Inter;letter-spacing:.24em;color:#0b5d6b;border-bottom:2pt solid #f2b33d;padding-bottom:6pt;margin-bottom:.1in">NOTES</div>{lines}</section>"""

def page(body):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{BASE_CSS}</style></head><body>{body}</body></html>'
