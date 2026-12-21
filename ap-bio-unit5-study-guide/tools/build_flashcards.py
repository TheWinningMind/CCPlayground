"""Build the companion print-and-cut flash-card deck (US Letter, duplex, flip on long edge).
Cards come from review/lesson*.py (CARDS). 8 cards per sheet: fronts on odd pages, backs on even pages
with the columns mirrored so each back lands behind its front."""
import importlib.util, html, os, subprocess
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "output" / "AP-Biology-Unit-5-Heredity-Flash-Cards.pdf"
AUTHOR = os.environ.get("GUIDE_AUTHOR", "DAVID SREERAMA")
COL = {1: ("#0b5d6b", "#e3f1f3"), 2: ("#1d5fa8", "#e8f0fb"), 3: ("#6a3d9a", "#f2ecf9"), 4: ("#2e7d32", "#eaf5ea"), 5: ("#b3261e", "#fdeceb")}

def load(p):
    spec = importlib.util.spec_from_file_location(p.stem, p); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

CSS = """
@page { size: 8.5in 11in; margin: 0; }
* { box-sizing: border-box; } html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { margin:0; font-family: Inter, sans-serif; color:#16202a; }
.sheet { width:8.5in; height:11in; padding:.6in .5in; display:grid; grid-template-columns:3.75in 3.75in; grid-template-rows:repeat(4, 2.45in); break-after:page; position:relative; }
.sheet .tag { position:absolute; top:.22in; left:.5in; right:.5in; display:flex; justify-content:space-between; font:700 7.5pt Inter; letter-spacing:.12em; text-transform:uppercase; color:#8a979e; }
.card { border:.8pt dashed #b9c3c8; position:relative; overflow:hidden; display:flex; flex-direction:column; }
.front .band { height:.36in; display:flex; align-items:center; justify-content:space-between; padding:0 .14in; color:#fff; font:800 8pt Inter; letter-spacing:.14em; text-transform:uppercase; }
.front .band b { font:900 10pt Inter; letter-spacing:0; }
.front .q { flex:1; display:flex; align-items:center; justify-content:center; text-align:center; padding:.1in .25in .2in; font:800 15pt/1.25 Inter; }
.front .hint { position:absolute; bottom:.08in; right:.14in; font:600 6.5pt Inter; color:#9aa6ad; letter-spacing:.1em; text-transform:uppercase; }
.back { border-left-width:.8pt; }
.back .a { flex:1; display:flex; align-items:center; justify-content:center; text-align:center; padding:.22in .28in .3in; font:500 11.5pt/1.38 "Bitstream Charter", Charter, Georgia, serif; }
.back .foot { position:absolute; bottom:.08in; left:.14in; right:.14in; display:flex; justify-content:space-between; font:700 6.5pt Inter; letter-spacing:.1em; text-transform:uppercase; }
.back .edge { position:absolute; left:0; top:0; bottom:0; width:.07in; }
sup, sub { font-size:70%; line-height:0; }
.cover { width:8.5in; height:11in; padding:.7in; break-after:page; display:flex; flex-direction:column; gap:.18in; }
.cover .band { background:linear-gradient(135deg,#0b5d6b,#12808f 60%,#1aa1a8); color:#fff; border-radius:10pt; padding:.4in; }
.cover .k { font:700 10pt Inter; letter-spacing:.3em; text-transform:uppercase; opacity:.85; }
.cover h1 { font:900 40pt/1.02 Inter; margin:.12in 0 .06in; } .cover .s { font:600 15pt Inter; opacity:.95; }
.cover h3 { font:800 11pt Inter; text-transform:uppercase; letter-spacing:.1em; color:#0b5d6b; margin:.06in 0 .02in; border-bottom:1.2pt solid #bfe0e5; padding-bottom:3pt; }
.cover p, .cover li { font:400 10.8pt/1.45 "Bitstream Charter", Georgia, serif; margin:0 0 4pt; }
.cover ol { margin:0; padding-left:.25in; }
.legend { display:grid; grid-template-columns:1fr 1fr; gap:6pt 14pt; }
.legend div { display:flex; align-items:center; gap:8pt; font:700 10pt Inter; }
.legend span { width:.3in; height:.18in; border-radius:3pt; display:inline-block; }
.leitner { display:grid; grid-template-columns:repeat(3,1fr); gap:8pt; }
.leitner div { border:1.4pt solid #0b5d6b; border-radius:6pt; padding:7pt 9pt; font:500 9.5pt/1.35 Inter; }
.leitner b { display:block; font:900 10pt Inter; color:#0b5d6b; }
.author { margin-top:auto; font:800 12pt Inter; letter-spacing:.06em; color:#0b5d6b; }
"""

def main():
    mods = [load(p) for p in sorted((ROOT / "review").glob("lesson*.py"))]
    total = sum(len(m.CARDS) for m in mods)
    legend = "".join(f'<div><span style="background:{COL[m.LESSON][0]}"></span>Lesson {m.LESSON} &bull; {m.TITLE} ({len(m.CARDS)})</div>' for m in mods)
    pages = [f"""<section class="cover"><div class="band"><div class="k">AP&reg; Biology &bull; Unit 5 Companion</div><h1>Heredity<br>Flash Cards</h1>
<div class="s">{total} print-and-cut cards for Topics 5.1&ndash;5.6</div></div>
<h3>Colour code</h3><div class="legend">{legend}</div>
<h3>How to print</h3><ol><li>Print the {2 * ((total + 7) // 8)} card pages that follow this page <b>double-sided</b>, <b>flip on long edge</b>, at <b>100% / actual size</b> (no &ldquo;fit to page&rdquo;).</li>
<li>Card stock (110 lb / 200 gsm) gives the most durable cards.</li><li>Cut along the dashed lines. Each answer is printed directly behind its question.</li></ol>
<h3>How to study: the Leitner box</h3><div class="leitner"><div><b>Box 1: every day</b>New cards and any card you got wrong.</div><div><b>Box 2: every 3 days</b>Cards you answered correctly once.</div><div><b>Box 3: weekly</b>Cards you answered correctly twice. Wrong? Back to Box 1.</div></div>
<p>Say the answer <b>aloud</b> before you flip: retrieving it, rather than rereading it, is what builds memory. Shuffle across lessons in the final week, because the AP Exam mixes topics.</p>
<div class="author">{html.escape(AUTHOR)}</div></section>"""]
    k = 0
    for m in mods:
        dark, light = COL[m.LESSON]
        cards = m.CARDS
        for s in range(0, len(cards), 8):
            chunk = cards[s:s + 8]
            fr, bk = [], [""] * 8
            for i, (q, a) in enumerate(chunk):
                n = s + i + 1
                fr.append(f'<div class="card front" style="background:{light}"><div class="band" style="background:{dark}"><span>Lesson {m.LESSON} &bull; Topics {m.TOPICS}</span><b>#{n:02d}</b></div><div class="q"><div>{q}</div></div><div class="hint">answer on back</div></div>')
                r, c = divmod(i, 2)
                bk[r * 2 + (1 - c)] = (f'<div class="card back"><div class="edge" style="background:{dark}"></div><div class="a"><div>{a}</div></div>'
                                       f'<div class="foot" style="color:{dark}"><span>L{m.LESSON} &bull; {m.TITLE}</span><span>#{n:02d}</span></div></div>')
            fr += ['<div class="card"></div>'] * (8 - len(chunk))
            bk = [b or '<div class="card"></div>' for b in bk]
            sheet = s // 8 + 1
            pages.append(f'<section class="sheet"><div class="tag"><span>Lesson {m.LESSON} flash cards &bull; sheet {sheet} &bull; FRONT</span><span>cut on dashed lines</span></div>{"".join(fr)}</section>')
            pages.append(f'<section class="sheet"><div class="tag"><span>cut on dashed lines</span><span>Lesson {m.LESSON} flash cards &bull; sheet {sheet} &bull; BACK</span></div>{"".join(bk)}</section>')
            k += 1
    src = ROOT / ".build" / "flashcards.html"; src.parent.mkdir(exist_ok=True)
    src.write_text(f'<!doctype html><html><head><meta charset="utf-8"><title>AP Biology Unit 5 Flash Cards</title><style>{CSS}</style></head><body>{"".join(pages)}</body></html>')
    js = ROOT / ".build" / "render.js"
    if not js.exists():
        import build  # noqa: writes render.js on first use
    subprocess.run(["node", str(js), str(src), str(OUT)], check=True)
    print("flash cards:", total, "cards,", 1 + 2 * k, "pages ->", OUT)

if __name__ == "__main__":
    main()
