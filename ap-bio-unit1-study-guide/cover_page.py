"""Full-wrap paperback cover for Unit 1, matching the Unit 5 cover design.

Back (with KDP's barcode area kept clear), spine and front are laid out on one bleed canvas.
Each panel is an 8.5 x 11 in trim box, positioned 0.125 in inside the bleed, so all measurements
match the Unit 5 cover. The front's hero art runs into the right-hand bleed.
"""
import base64
import html
from pathlib import Path

from cover_art import seal, water_cluster

ASSETS = Path(__file__).resolve().parent / "assets"

AUTHOR_BIO = ("{name} writes and compiles the <b>AP&reg; Biology Study Guide</b> series, a unit-by-unit set of "
              "complete study guides built strictly to the latest AP&reg; Course and Exam Description. Each book pairs "
              "clear, exam-focused explanations with labelled diagrams, mind maps and hundreds of AP-style questions "
              "with full answer explanations, so students learn each idea and then practise it the way the AP Exam asks.")

def _img(name):
    p = ASSETS / name
    return "data:image/jpeg;base64," + base64.b64encode(p.read_bytes()).decode() if p.exists() else ""

CSS = """
@page { size: {W}in {H}in; margin: 0; }
:root { --bg:#0d2b33; --accent:#f2b33d; --soft:#b9d3d8; }
* { box-sizing:border-box; margin:0; }
html, body { width:{W}in; height:{H}in; background:var(--bg); -webkit-print-color-adjust:exact; print-color-adjust:exact; }
body { position:relative; overflow:hidden; font-family:Inter, sans-serif; color:#fff; }
.trim { position:absolute; top:{B}in; width:8.5in; height:11in; }
.spine { position:absolute; top:0; height:{H}in; left:{SL}in; width:{S}in; background:#0a232a; }

/* front */
.front { left:{FL}in; padding:.7in .6in .55in .65in; overflow:visible; }
.front .hero { position:absolute; right:-.32in; top:2.85in; width:4.25in; height:8.05in; overflow:visible; }
.front .seal { position:absolute; right:.38in; top:.42in; width:2.15in; transform:rotate(12deg); filter:drop-shadow(0 4pt 6pt rgba(0,0,0,.45)); }
.kicker { font:800 22pt Inter; letter-spacing:.3em; color:var(--accent); }
.unit { font:900 124pt/.88 Inter; letter-spacing:-.035em; margin-top:.12in; }
.title { font:800 50pt/1 Inter; letter-spacing:-.015em; margin-top:.08in; }
.topics { font:800 14pt Inter; color:var(--accent); letter-spacing:.03em; margin-top:.14in; }
.sub { font:600 15pt/1.3 Inter; color:var(--soft); margin-top:.1in; width:4.75in; }
.inside { margin-top:.16in; width:4.55in; }
.inside .h { font:800 10.5pt Inter; letter-spacing:.26em; color:var(--accent); margin-bottom:.05in; }
.inside .t { display:flex; gap:9pt; align-items:baseline; font:600 12pt/1.22 Inter; color:#e8f3f5; padding:2.6pt 0; border-bottom:.6pt solid rgba(185,211,216,.18); }
.inside .t b { font:900 11.5pt Inter; color:var(--accent); min-width:.34in; }
.badges { position:absolute; left:.65in; bottom:1.18in; width:4.55in; }
.badges div { font:700 13.5pt/1.25 Inter; padding:.075in 0 .075in .2in; border-left:5pt solid var(--accent); margin-bottom:.075in; background:rgba(255,255,255,.07); }
.badges b { color:var(--accent); font-weight:900; }
.author { position:absolute; left:.65in; bottom:.55in; font:900 22.5pt Inter; letter-spacing:.1em; color:#fff; text-shadow:0 0 10pt rgba(255,255,255,.55), 0 0 2pt rgba(255,255,255,.9), 0 1pt 3pt rgba(0,0,0,.5); }
.author::before { content:""; display:block; width:.6in; height:3pt; background:var(--accent); margin-bottom:6pt; }
.ribbon { position:absolute; right:.6in; bottom:.58in; font:900 9.5pt Inter; letter-spacing:.18em; color:var(--bg); background:var(--accent); padding:7pt 12pt; border-radius:2pt; text-align:center; line-height:1.3; }

/* back */
.back { left:{B}in; padding:.6in .6in .5in .65in; overflow:hidden; }
.back .hero-b { position:absolute; right:-.3in; top:-.2in; width:2.6in; height:4.9in; overflow:visible; opacity:.95; }
.back .seal { position:absolute; right:.5in; top:4.05in; width:1.45in; transform:rotate(-10deg); filter:drop-shadow(0 4pt 6pt rgba(0,0,0,.45)); }
.back .kick { font:800 13pt Inter; letter-spacing:.3em; color:var(--accent); }
.back h2 { font:900 27pt/1.08 Inter; letter-spacing:-.01em; margin-top:.1in; width:5.6in; }
.back h2 span { color:var(--accent); }
.back .lead { font:500 12pt/1.42 Inter; color:#e3eef0; margin-top:.13in; width:5.55in; }
.back .inside-h { font:800 10.5pt Inter; letter-spacing:.26em; color:var(--accent); margin:.22in 0 .08in; }
.back .feat div { font:600 12.2pt/1.3 Inter; padding:.07in 0 .07in .16in; border-left:5pt solid var(--accent); margin-bottom:.065in; background:rgba(255,255,255,.07); width:5.6in; }
.back .feat b { color:var(--accent); font-weight:900; }
.back .low { display:flex; gap:.22in; margin-top:.34in; align-items:stretch; }
.back .path { position:absolute; left:.65in; bottom:1.05in; width:5.15in; }
.back .path .h { font:800 10.5pt Inter; letter-spacing:.26em; color:var(--accent); margin-bottom:.08in; }
.back .path .r { display:flex; align-items:center; gap:.06in; }
.back .path .s { flex:1; text-align:center; border:1.2pt solid var(--accent); border-radius:14pt; padding:5pt 0; font:800 10pt Inter; letter-spacing:.08em; }
.back .path .s small { display:block; font:500 8pt Inter; letter-spacing:0; color:var(--soft); margin-top:1pt; }
.back .path .ar { color:var(--accent); font:900 11pt Inter; }
.back .series { flex:0 0 3.55in; }
.back .series-h { font:800 10.5pt Inter; letter-spacing:.26em; color:var(--accent); margin-bottom:.1in; }
.back .series .row { display:flex; gap:.13in; align-items:flex-start; }
.back .bk { text-align:center; font:700 8.6pt/1.25 Inter; color:var(--soft); }
.back .bk .c { width:1.12in; height:1.46in; border-radius:2pt; overflow:hidden; box-shadow:0 5pt 10pt rgba(0,0,0,.55), 0 0 0 .6pt rgba(255,255,255,.25); margin-bottom:5pt; }
.back .bk .c img { width:100%; height:100%; object-fit:cover; display:block; }
.back .bk.here .c { box-shadow:0 5pt 10pt rgba(0,0,0,.55), 0 0 0 2pt var(--accent); }
.back .bk.here { color:var(--accent); }
.back .u2 { background:#fcecf7 url({U2}) center 105%/100% no-repeat; padding:.08in .07in; text-align:left; color:#3a1640; }
.back .u2 .a { font:900 4.3pt Inter; letter-spacing:.2em; color:#9b2c8f; }
.back .u2 .n { font:900 15pt/1 Inter; margin-top:2pt; }
.back .u2 .t { font:800 6.2pt/1.1 Inter; margin-top:1pt; width:.8in; }
.back .author-box { flex:1; background:rgba(255,255,255,.07); border-left:5pt solid var(--accent); padding:.13in .16in; }
.back .author-box .top { display:flex; align-items:center; gap:.12in; margin-bottom:.08in; }
.back .mono { width:.58in; height:.58in; border-radius:50%; background:radial-gradient(circle at 35% 30%, #ffe29a, #f2b33d 55%, #c98a14); color:var(--bg); font:900 17pt/.58in Inter; text-align:center; flex:none; }
.back .author-box .lbl { font:800 8.5pt Inter; letter-spacing:.24em; color:var(--accent); }
.back .author-box .nm { font:900 15pt Inter; letter-spacing:.08em; color:#fff; text-shadow:0 0 6pt rgba(255,255,255,.35); }
.back .author-box p { font:500 9.4pt/1.4 Inter; color:#e3eef0; }
.back .author-box p b { color:#fff; }
.back .fine { position:absolute; left:.65in; bottom:.45in; width:4.4in; font:400 7.4pt/1.4 Inter; color:var(--soft); }
/* KDP prints the barcode at the bottom right of the back cover (2 x 1.2 in, 0.25 in from the trim): kept empty. */
"""

def page(pages, spine, author, bleed=0.125, trim_w=8.5, trim_h=11.0):
    W = 2 * trim_w + spine + 2 * bleed; H = trim_h + 2 * bleed
    css = (CSS.replace("{W}", f"{W:.4f}").replace("{H}", f"{H:.4f}").replace("{B}", f"{bleed}")
              .replace("{SL}", f"{bleed + trim_w:.4f}").replace("{S}", f"{spine:.4f}")
              .replace("{FL}", f"{bleed + trim_w + spine:.4f}").replace("{U2}", _img("unit2_cell.jpg")))
    a = html.escape(author); initials = "".join(w[0] for w in author.split()[:2])
    front = f"""<section class="trim front">
{water_cluster("hero", atom=1.22)}
{seal()}
<div class="kicker">AP&reg; BIOLOGY</div>
<div class="unit">Unit 1</div>
<div class="title">Chemistry<br>of Life</div>
<div class="topics">Topics 1.1&ndash;1.6 &nbsp;&bull;&nbsp; 8&ndash;11% of the AP Exam</div>
<div class="sub">The Comprehensive Study Guide: lessons, diagrams, mind maps, practice questions and full answer explanations</div>
<div class="inside"><div class="h">INSIDE THIS BOOK</div>
  <div class="t"><b>1.1</b>Structure of Water and Hydrogen Bonding</div><div class="t"><b>1.2</b>Elements of Life</div>
  <div class="t"><b>1.3</b>Introduction to Biological Macromolecules</div><div class="t"><b>1.4</b>Properties of Biological Macromolecules</div>
  <div class="t"><b>1.5</b>Structure &amp; Function of Macromolecules</div><div class="t"><b>1.6</b>Nucleic Acids</div></div>
<div class="badges">
  <div><b>58</b> AP-style MCQs with full explanations</div>
  <div><b>3</b> FRQs with point-by-point scoring guides</div>
  <div><b>4</b> one-page mind maps + annotated diagrams</div>
  <div><b>175</b> &ldquo;Who Am I?&rdquo; vocabulary clues</div>
</div>
<div class="author">{a}</div>
<div class="ribbon">ALIGNED TO THE<br>LATEST AP&reg; CED</div>
</section>"""
    back = f"""<section class="trim back">
{water_cluster("hero-b", seed=11)}
{seal()}
<div class="kick">AP&reg; BIOLOGY &nbsp;&bull;&nbsp; UNIT 1</div>
<h2>Master the chemistry that the rest of AP&reg; Biology is <span>built on</span>.</h2>
<div class="lead">Why does water&rsquo;s polarity make life possible? How do cells build and break down macromolecules, and why does a molecule&rsquo;s structure decide its function? This book teaches each idea clearly, then trains you to apply it on exam-style questions.</div>
<div class="inside-h">WHAT YOU GET</div>
<div class="feat">
  <div>Focused lessons on all six topics, 1.1&ndash;1.6</div>
  <div>Annotated diagrams you can learn to draw from memory</div>
  <div>Misconception alerts and AP Exam tips on every topic</div>
  <div><b>58</b> MCQs and <b>3</b> FRQs, all fully explained</div>
  <div><b>4</b> mind maps, <b>175</b> clues, glossary, score tracker</div>
</div>
<div class="low">
  <div class="series"><div class="series-h">ALSO IN THIS SERIES</div><div class="row">
    <div class="bk here"><div class="c"><img src="{_img("unit1_front.jpg")}"></div>Unit 1 &bull; THIS BOOK<br>Chemistry of Life</div>
    <div class="bk"><div class="c u2"><div class="a">AP&reg; BIOLOGY</div><div class="n">Unit 2</div><div class="t">Cell Structure and Function</div></div>Unit 2<br>Cell Structure &amp; Function</div>
    <div class="bk"><div class="c"><img src="{_img("unit5_cover.jpg")}"></div>Unit 5<br>Heredity</div>
  </div></div>
  <div class="author-box"><div class="top"><div class="mono">{initials}</div><div><div class="lbl">ABOUT THE AUTHOR</div><div class="nm">{a}</div></div></div>
    <p>{AUTHOR_BIO.format(name="<b>" + html.escape(author.title()) + "</b>")}</p></div>
</div>
<div class="path"><div class="h">HOW TO STUDY WITH THIS BOOK</div><div class="r">
  <div class="s">LEARN<small>the lessons</small></div><span class="ar">&rarr;</span>
  <div class="s">REVIEW<small>mind maps</small></div><span class="ar">&rarr;</span>
  <div class="s">PRACTISE<small>MCQs &amp; FRQs</small></div><span class="ar">&rarr;</span>
  <div class="s">CHECK<small>the answers</small></div></div></div>
<div class="fine">AP&reg; and Advanced Placement&reg; are registered trademarks of the College Board, which is not affiliated with, and does not endorse, this product.</div>
</section>"""
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Cover</title><style>{css}</style></head>
<body>{back}<div class="spine"></div>{front}</body></html>"""
