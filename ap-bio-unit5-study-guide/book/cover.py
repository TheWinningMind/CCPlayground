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

def dna_render():
    """A shaded, depth-sorted 3D double helix: glossy backbone beads plus colour-coded base pairs
    (A-T amber/coral, G-C cyan/blue), with a soft glow and floating particles."""
    import math, random
    W, H = 400, 760
    (x0, y0), (x1, y1) = (250, 18), (175, 742)
    L = math.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0) / L, (y1 - y0) / L; nx, ny = -uy, ux
    R, turns, N = 112, 2.35, 150
    ph2 = 0.78 * math.pi           # minor/major groove offset between the two strands
    def pt(sv, ph):
        th = 2 * math.pi * turns * sv + ph
        ax, ay = x0 + (x1 - x0) * sv, y0 + (y1 - y0) * sv
        return ax + R * math.cos(th) * nx, ay + R * math.cos(th) * ny, math.sin(th)
    items = []
    for i in range(N + 1):
        sv = i / N
        for k, ph in enumerate((0.0, ph2)):
            x, y, z = pt(sv, ph)
            items.append((z, "bead", (x, y, z, k)))
    pairs = ["AT", "GC", "TA", "CG", "AT", "CG", "GC", "TA"]
    col = {"A": ("#ffd36b", "#e39a12"), "T": ("#ff9b7a", "#e0533a"), "G": ("#7ff0ea", "#1aa6ad"), "C": ("#a9c4ff", "#4f78e0")}
    for j in range(1, 44):
        sv = j / 44
        xa, ya, za = pt(sv, 0.0); xb, yb, zb = pt(sv, ph2)
        items.append(((za + zb) / 2 - 0.05, "rung", (xa, ya, za, xb, yb, zb, pairs[j % len(pairs)])))
    items.sort(key=lambda t: t[0])
    defs = ['<defs>',
            '<radialGradient id="glow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#2fb5c0" stop-opacity=".42"/><stop offset=".55" stop-color="#1a6f80" stop-opacity=".16"/><stop offset="1" stop-color="#0d2b33" stop-opacity="0"/></radialGradient>',
            '<radialGradient id="b0" cx="35%" cy="30%" r="70%"><stop offset="0" stop-color="#ffffff"/><stop offset=".35" stop-color="#d9f2f5"/><stop offset="1" stop-color="#5f9aa6"/></radialGradient>',
            '<radialGradient id="b1" cx="35%" cy="30%" r="70%"><stop offset="0" stop-color="#fff4d6"/><stop offset=".35" stop-color="#f7c75a"/><stop offset="1" stop-color="#b9780f"/></radialGradient>',
            '<filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6"/></filter>']
    for b, (c1, c2) in col.items():
        defs.append(f'<linearGradient id="g{b}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>')
    defs.append('</defs>')
    out = [f'<svg class="dna" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">', "".join(defs)]
    for k in range(3):   # glow along the axis
        sv = (k + 0.5) / 3; cx, cy = x0 + (x1 - x0) * sv, y0 + (y1 - y0) * sv
        out.append(f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="215" ry="250" fill="url(#glow)"/>')
    rnd = random.Random(5)
    for _ in range(55):  # floating particles
        x, y, r = rnd.uniform(10, W - 10), rnd.uniform(10, H - 10), rnd.choice([1.2, 1.6, 2.2, 3])
        out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#{rnd.choice(["b9d3d8", "f2b33d", "7ff0ea"])}" opacity="{rnd.uniform(.25, .7):.2f}"/>')
    for z, kind, d in items:
        f = 0.55 + 0.45 * (z + 1) / 2          # depth cue: far = dimmer and smaller
        if kind == "bead":
            x, y, zz, k = d; r = 9.5 + 4.5 * (zz + 1) / 2
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="url(#b{k})" opacity="{f:.2f}"/>')
        else:
            xa, ya, za, xb, yb, zb, bp = d
            mx, my = (xa + xb) / 2, (ya + yb) / 2; w = 6 + 4 * (z + 1) / 2
            for (sx, sy), b in (((xa, ya), bp[0]), ((xb, yb), bp[1])):
                out.append(f'<line x1="{sx:.1f}" y1="{sy:.1f}" x2="{mx:.1f}" y2="{my:.1f}" stroke="url(#g{b})" stroke-width="{w:.1f}" stroke-linecap="round" opacity="{f:.2f}"/>')
            out.append(f'<line x1="{xa:.1f}" y1="{ya - w * .22:.1f}" x2="{xb:.1f}" y2="{yb - w * .22:.1f}" stroke="#fff" stroke-width="{w * .22:.1f}" stroke-linecap="round" opacity="{.25 * f:.2f}"/>')
    out.append("</svg>")
    return "".join(out)

def seal():
    """Gold starburst stamp: AIM FOR A 5 (the top AP score), five stars, ring text."""
    import math
    pts = []
    for i in range(48):
        r = 100 if i % 2 == 0 else 91
        a = math.pi * 2 * i / 48
        pts.append(f"{110 + r * math.cos(a):.1f},{110 + r * math.sin(a):.1f}")
    star = lambda cx, cy, r: "M" + " L".join(f"{cx + (r if i % 2 == 0 else r * .45) * math.sin(math.pi * i / 5):.1f},{cy - (r if i % 2 == 0 else r * .45) * math.cos(math.pi * i / 5):.1f}" for i in range(10)) + "Z"
    stars = "".join(f'<path d="{star(68 + 21 * i, 157, 8.5)}" fill="#0d2b33"/>' for i in range(5))
    return f"""<svg class="seal" viewBox="0 0 220 220" xmlns="http://www.w3.org/2000/svg">
<defs><radialGradient id="sg" cx="38%" cy="30%" r="75%"><stop offset="0" stop-color="#ffe29a"/><stop offset=".55" stop-color="#f2b33d"/><stop offset="1" stop-color="#c98a14"/></radialGradient>
<path id="ring" d="M110,110 m-71,0 a71,71 0 1,1 142,0 a71,71 0 1,1 -142,0"/></defs>
<polygon points="{' '.join(pts)}" fill="url(#sg)"/>
<circle cx="110" cy="110" r="84" fill="none" stroke="#0d2b33" stroke-width="2"/>
<text font-family="Inter" font-weight="800" font-size="11.5" letter-spacing="2.2" fill="#0d2b33"><textPath href="#ring" startOffset="0">AP&#174; EXAM READY &#8226; COMPLETE EDITION &#8226; UNIT 5 &#8226;</textPath></text>
<text x="110" y="83" text-anchor="middle" font-family="Inter" font-weight="900" font-size="13" letter-spacing="2" fill="#0d2b33">AIM FOR A</text>
<text x="110" y="138" text-anchor="middle" font-family="Inter" font-weight="900" font-size="62" fill="#0d2b33">5</text>
{stars}</svg>"""

def front(author, stats):
    return f"""<section class="pg dark front">
<style>
.front {{ padding:.7in .6in .55in .65in; }}
.front .dna {{ position:absolute; right:-.12in; top:3.05in; width:3.9in; height:7.4in; overflow:visible; }}
.front .seal {{ position:absolute; right:.38in; top:.42in; width:2.15in; transform:rotate(12deg); filter:drop-shadow(0 4pt 6pt rgba(0,0,0,.45)); }}
.kicker {{ font:800 22pt Inter; letter-spacing:.3em; color:var(--accent); }}
.unit {{ font:900 124pt/.88 Inter; letter-spacing:-.035em; margin-top:.12in; }}
.title {{ font:800 56pt/1 Inter; letter-spacing:-.015em; margin-top:.06in; }}
.topics {{ font:800 14pt Inter; color:var(--accent); letter-spacing:.03em; margin-top:.14in; }}
.sub {{ font:600 15.5pt/1.32 Inter; color:var(--soft); margin-top:.12in; width:4.75in; }}
.inside {{ margin-top:.2in; width:4.6in; }}
.inside .h {{ font:800 10.5pt Inter; letter-spacing:.26em; color:var(--accent); margin-bottom:.06in; }}
.inside div.t {{ display:flex; gap:9pt; align-items:baseline; font:600 13pt/1.25 Inter; color:#e8f3f5; padding:3.2pt 0; border-bottom:.6pt solid rgba(185,211,216,.18); }}
.inside div.t b {{ font:900 12pt Inter; color:var(--accent); min-width:.36in; }}
.badges {{ position:absolute; left:.65in; bottom:1.18in; width:4.55in; }}
.badges div {{ font:700 13.5pt/1.25 Inter; padding:.075in 0 .075in .2in; border-left:5pt solid var(--accent); margin-bottom:.075in; background:rgba(255,255,255,.07); }}
.badges b {{ color:var(--accent); font-weight:900; }}
.author {{ position:absolute; left:.65in; bottom:.55in; font:900 22.5pt Inter; letter-spacing:.1em; color:#ffffff; text-shadow:0 0 10pt rgba(255,255,255,.55), 0 0 2pt rgba(255,255,255,.9), 0 1pt 3pt rgba(0,0,0,.5); }}
.author::before {{ content:""; display:block; width:.6in; height:3pt; background:var(--accent); margin-bottom:6pt; }}
.ribbon {{ position:absolute; right:.6in; bottom:.58in; font:900 9.5pt Inter; letter-spacing:.18em; color:var(--bg); background:var(--accent); padding:7pt 12pt; border-radius:2pt; text-align:center; line-height:1.3; }}
</style>
{dna_render()}
{seal()}
<div class="kicker">AP&reg; BIOLOGY</div>
<div class="unit">Unit 5</div>
<div class="title">Heredity</div>
<div class="topics">Topics 5.1&ndash;5.6 &nbsp;&bull;&nbsp; 8&ndash;11% of the AP Exam</div>
<div class="sub">The Complete Study Guide: lessons, diagrams, review toolkits, mind maps, practice questions, flash cards and full answer explanations</div>
<div class="inside"><div class="h">INSIDE THIS BOOK</div>
  <div class="t"><b>5.1</b>Meiosis</div><div class="t"><b>5.2</b>Meiosis and Genetic Diversity</div>
  <div class="t"><b>5.3</b>Mendelian Genetics</div><div class="t"><b>5.4</b>Non-Mendelian Genetics</div>
  <div class="t"><b>5.5</b>Environmental Effects on Phenotype</div><div class="t"><b>5.6</b>Chromosomal Inheritance</div></div>
<div class="badges">
  <div><b>{stats['questions']}+</b> AP-style questions &amp; graded problems</div>
  <div><b>{stats['frq']}</b> FRQs with point-by-point scoring guides</div>
  <div>Mind maps, flowcharts &amp; <b>{stats['misc']}</b> misconceptions</div>
  <div><b>{stats['whoami']}</b> &ldquo;Who Am I?&rdquo; clues + <b>{stats['cards']}</b> flash cards</div>
</div>
<div class="author">{author}</div>
<div class="ribbon">ALIGNED TO THE<br>LATEST AP&reg; CED</div>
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
