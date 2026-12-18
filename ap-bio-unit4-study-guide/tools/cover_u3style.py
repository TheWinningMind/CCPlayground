"""Unit 4 cover in the layout of the Unit 3 cover, in a contrasting plum-and-coral palette.
Right-hand image panel (sharp corners) holds the colorized, upright mitotic-spindle drawing
(img/cover/spindle_color.jpg). Writes the cover into src/00-front.html.
Run: python3 tools/cover_u3style.py
"""
from pathlib import Path

FRONT = Path(__file__).resolve().parent.parent / "src" / "00-front.html"

HTML = '''<section class="cover cover5"><style>
.cover5 { background: radial-gradient(ellipse at 20% 15%, #2e1b4d 0%, #1c1233 55%, #140c26 100%); color: #fff; position: relative; }
.c5-kick { position: absolute; left: 0.5in; top: 0.38in; font: 800 20pt Inter; letter-spacing: 0.14em; color: #ff8a5c; }
.c5-unit { position: absolute; left: 0.45in; top: 0.72in; font: 900 92pt/1 Inter; letter-spacing: -0.02em; color: #fff; }
.c5-title { position: absolute; left: 0.5in; top: 2.12in; font: 800 31pt/1.05 Inter; color: #fff; letter-spacing: -0.01em; }
.c5-desc { position: absolute; left: 0.5in; top: 2.7in; width: 7.4in; font: 500 15pt/1.35 Inter; color: #eee6ff; }
.c5-desc b { color: #ffb08f; font-weight: 700; }
.c5-panel { position: absolute; left: 3.6in; top: 3.5in; right: 0; bottom: 0; border-top: 3.5pt solid #ff8a5c; border-left: 3.5pt solid #ff8a5c; overflow: hidden; background: #fff6ec; }
.c5-panel img { width: 100%; height: 100%; object-fit: contain; object-position: 50% 50%; display: block; }
.c5-dot { position: absolute; width: 12pt; height: 12pt; border-radius: 50%; background: #ff8a5c; }
.c5-left { position: absolute; left: 0.5in; top: 3.62in; width: 2.85in; }
.c5-les { margin-bottom: 0.14in; }
.c5-les .m { font: 800 11pt Inter; letter-spacing: 0.1em; color: #ff8a5c; }
.c5-les .m span { color: #c9b8ec; font-weight: 600; margin-left: 6pt; }
.c5-les .t { font: 800 15.5pt/1.18 Inter; color: #fff; margin-top: 2pt; }
.c5-pills { margin-top: 0.32in; width: 2.95in; }
.c5-pill { background: #2c1f4a; border-left: 4pt solid #ff8a5c; padding: 6pt 10pt; margin-bottom: 7pt; font: 700 14.5pt/1.2 Inter; color: #fff; }
.c5-auth { position: absolute; left: 0.5in; bottom: 0.92in; width: 2.95in; }
.c5-name { font: 900 26pt/1.02 Inter; letter-spacing: 0.04em; color: #fff; }
.c5-rule { width: 1.1in; height: 3pt; background: #ff8a5c; margin: 10pt 0 8pt; }
.c5-ed { font: 700 13pt Inter; color: #ffd2bf; }
.c5-tm { position: absolute; left: 0.5in; bottom: 0.38in; width: 2.95in; font: 500 8pt/1.35 Inter; color: #a99cc4; }
</style>
<div class="c5-kick">AP<sup style="font-size:60%">&reg;</sup> BIOLOGY</div>
<div class="c5-unit">Unit 4</div>
<div class="c5-title">Cell Communication &amp; Cell Cycle</div>
<div class="c5-desc"><b>The Comprehensive Study Guide:</b> lessons, diagrams, practice questions, mind maps and full answer explanations</div>
<div class="c5-panel"><img src="img/cover/spindle_color.jpg" alt=""></div>
<div class="c5-dot" style="left:6.05in; top:calc(3.5in - 7pt)"></div>
<div class="c5-dot" style="left:calc(3.6in - 6pt); top:5.3in"></div>
<div class="c5-left">
  <div class="c5-les"><div class="m">LESSON 1<span>TOPICS 4.1&ndash;4.3</span></div><div class="t">Cell Communication &amp; Signal Transduction</div></div>
  <div class="c5-les"><div class="m">LESSON 2<span>TOPIC 4.4</span></div><div class="t">Changes in Signal Transduction Pathways</div></div>
  <div class="c5-les"><div class="m">LESSON 3<span>TOPICS 4.5&ndash;4.7</span></div><div class="t">Feedback, Cell Cycle &amp; Its Regulation</div></div>
  <div class="c5-pills">
    <div class="c5-pill">All 7 topics + 8 mind maps</div>
    <div class="c5-pill">75 MCQs + 15 FRQs</div>
    <div class="c5-pill">175 vocabulary clues</div>
    <div class="c5-pill">Answers &amp; scoring guides</div>
  </div>
</div>
<div class="c5-auth"><div class="c5-name">{{AUTHOR}}</div><div class="c5-rule"></div><div class="c5-ed">2026&ndash;2027 Edition</div></div>
<div class="c5-tm">AP<sup>&reg;</sup> is a registered trademark of the College Board, which is not affiliated with this book.</div>
</section>'''

if __name__ == "__main__":
    h = FRONT.read_text()
    i = h.index('<section class="cover'); j = h.index("</section>", i) + len("</section>")
    FRONT.write_text(h[:i] + HTML + h[j:])
    print("cover written")
