"""Generate Sub-unit C figures (SVG) and the labelled onion root-tip micrograph field."""
import math
from pathlib import Path
from PIL import Image
ROOT = Path(__file__).resolve().parent.parent
SVG = ROOT / "img" / "svg"; MIC = ROOT / "img" / "micro"
F = 'font-family="Inter, Arial, sans-serif"'

def arc(cx, cy, r1, r2, a0, a1, fill):
    def p(r, a): return cx + r * math.cos(math.radians(a - 90)), cy + r * math.sin(math.radians(a - 90))
    large = 1 if a1 - a0 > 180 else 0
    x1, y1 = p(r2, a0); x2, y2 = p(r2, a1); x3, y3 = p(r1, a1); x4, y4 = p(r1, a0)
    return (f'<path d="M{x1:.1f},{y1:.1f} A{r2},{r2} 0 {large},1 {x2:.1f},{y2:.1f} L{x3:.1f},{y3:.1f} '
            f'A{r1},{r1} 0 {large},0 {x4:.1f},{y4:.1f} Z" fill="{fill}" stroke="#fff" stroke-width="3"/>')

def polar(cx, cy, r, a): return cx + r * math.cos(math.radians(a - 90)), cy + r * math.sin(math.radians(a - 90))

# ---------- Cell-cycle wheel ----------
cx, cy = 390, 240
s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 780 480" {F}>'
segs = [("G₁", 0, 150, "#7cc28a", "Cell growth; organelles duplicate; normal functions"),
        ("S", 150, 255, "#5b8fd6", "DNA synthesis (replication)"),
        ("G₂", 255, 318, "#f0c24b", "Growth; proteins for mitosis made; centrosomes duplicated"),
        ("Mitosis", 318, 350, "#d9534f", ""), ("Cytokinesis", 350, 360, "#e88a3a", "")]
for name, a0, a1, col, _ in segs:
    s += arc(cx, cy, 110, 175, a0, a1, col)
for name, a0, a1, col, _ in segs[:3]:
    x, y = polar(cx, cy, 142, (a0 + a1) / 2)
    s += f'<text x="{x:.0f}" y="{y+8:.0f}" font-size="26" font-weight="800" fill="#fff" text-anchor="middle">{name}</text>'
x, y = polar(cx, cy, 142, 328); s += f'<text x="{x:.0f}" y="{y+5:.0f}" font-size="15" font-weight="800" fill="#fff" text-anchor="middle">M</text>'
# inner labels
s += f'<circle cx="{cx}" cy="{cy}" r="104" fill="#f4f8f9"/>'
s += f'<text x="{cx}" y="{cy-30}" font-size="20" font-weight="800" fill="#0b5c6b" text-anchor="middle">INTERPHASE</text>'
s += f'<text x="{cx}" y="{cy-8}" font-size="12.5" fill="#333" text-anchor="middle">G₁ + S + G₂</text>'
s += f'<text x="{cx}" y="{cy+10}" font-size="12.5" fill="#333" text-anchor="middle">about 90% of the cycle</text>'
s += f'<text x="{cx}" y="{cy+40}" font-size="15" font-weight="800" fill="#b3261e" text-anchor="middle">MITOTIC (M) PHASE</text>'
s += f'<text x="{cx}" y="{cy+58}" font-size="12.5" fill="#333" text-anchor="middle">mitosis + cytokinesis</text>'
# outer annotations
def note(a, r, text, anchor, dy=0):
    x, y = polar(cx, cy, r, a)
    return f'<text x="{x:.0f}" y="{y+dy:.0f}" font-size="12" fill="#222" text-anchor="{anchor}">{text}</text>'
s += note(75, 186, "G₁: cell growth, normal metabolism,", "start", -6) + note(75, 186, "organelles duplicate", "start", 9)
s += note(205, 186, "S: DNA replication;", "end", -6) + note(205, 186, "each chromosome → 2 sister chromatids", "end", 9)
s += note(287, 186, "G₂: growth; proteins and", "end", -6) + note(287, 186, "centrosomes ready for division", "end", 9)
# checkpoints
for a, lab in [(150, "G₁ checkpoint"), (318, "G₂ checkpoint"), (337, "M checkpoint")]:
    x, y = polar(cx, cy, 175, a); x2, y2 = polar(cx, cy, 110, a)
    s += f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#111" stroke-width="3"/>'
    xo, yo = polar(cx, cy, 200, a)
    s += f'<rect x="{xo-9:.1f}" y="{yo-9:.1f}" width="18" height="18" rx="3" fill="#b3261e" transform="rotate(45 {xo:.1f} {yo:.1f})"/>'
s += f'<text x="{polar(cx,cy,214,150)[0]-6:.0f}" y="{polar(cx,cy,214,150)[1]+16:.0f}" font-size="12.5" font-weight="800" fill="#b3261e" text-anchor="middle">G₁ checkpoint</text>'
s += f'<text x="{polar(cx,cy,214,318)[0]-18:.0f}" y="{polar(cx,cy,214,318)[1]-4:.0f}" font-size="12.5" font-weight="800" fill="#b3261e" text-anchor="end">G₂ checkpoint</text>'
s += f'<text x="{polar(cx,cy,214,337)[0]+4:.0f}" y="{polar(cx,cy,214,337)[1]-14:.0f}" font-size="12.5" font-weight="800" fill="#b3261e" text-anchor="middle">M checkpoint</text>'
# G0 exit
gx, gy = polar(cx, cy, 175, 120)
s += f'<path d="M{gx:.0f},{gy:.0f} q60,10 85,55" stroke="#555" stroke-width="2.2" fill="none" marker-end="url(#a)"/>'
s += f'<defs><marker id="a" markerWidth="9" markerHeight="9" refX="7" refY="4.5" orient="auto"><path d="M0,0 L9,4.5 L0,9 z" fill="#555"/></marker></defs>'
s += f'<circle cx="{gx+95:.0f}" cy="{gy+82:.0f}" r="30" fill="#ddd" stroke="#888"/><text x="{gx+95:.0f}" y="{gy+88:.0f}" font-size="18" font-weight="800" text-anchor="middle" fill="#444">G₀</text>'
s += f'<text x="{gx+95:.0f}" y="{gy+128:.0f}" font-size="11.5" text-anchor="middle" fill="#444">Nondividing state</text>'
s += f'<text x="{gx+95:.0f}" y="{gy+142:.0f}" font-size="11.5" text-anchor="middle" fill="#444">(e.g., most neurons)</text>'
# direction arrow
s += f'<path d="M{polar(cx,cy,190,20)[0]:.0f},{polar(cx,cy,190,20)[1]:.0f} A190,190 0 0,1 {polar(cx,cy,190,48)[0]:.0f},{polar(cx,cy,190,48)[1]:.0f}" stroke="#0b5c6b" stroke-width="3" fill="none" marker-end="url(#a)"/>'
s += '</svg>'
(SVG / "cell_cycle_wheel.svg").write_text(s)

# ---------- DNA content per cell graph ----------
s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 300" {F}>'
X0, X1, Y0 = 80, 600, 240
s += f'<line x1="{X0}" y1="{Y0}" x2="{X1}" y2="{Y0}" stroke="#222" stroke-width="1.6"/><line x1="{X0}" y1="40" x2="{X0}" y2="{Y0}" stroke="#222" stroke-width="1.6"/>'
y1, y2 = 170, 80
s += f'<text x="{X0-8}" y="{y1+4}" font-size="12" text-anchor="end">1x</text><text x="{X0-8}" y="{y2+4}" font-size="12" text-anchor="end">2x</text>'
s += f'<line x1="{X0}" y1="{y1}" x2="{X1}" y2="{y1}" stroke="#ccd" stroke-dasharray="4 4"/><line x1="{X0}" y1="{y2}" x2="{X1}" y2="{y2}" stroke="#ccd" stroke-dasharray="4 4"/>'
bounds = [(80, 200, "G₁", "#e7f4ea"), (200, 300, "S", "#e3edfa"), (300, 370, "G₂", "#fdf4d8"), (370, 450, "M", "#fbe3e1"), (450, 600, "G₁", "#e7f4ea")]
for a, b, n, c in bounds:
    s += f'<rect x="{a}" y="40" width="{b-a}" height="{Y0-40}" fill="{c}" opacity="0.8"/><text x="{(a+b)/2}" y="{Y0+20}" font-size="14" font-weight="800" text-anchor="middle">{n}</text>'
s += f'<polyline points="80,{y1} 200,{y1} 300,{y2} 440,{y2} 448,{y1} 600,{y1}" fill="none" stroke="#0b5c6b" stroke-width="4"/>'
s += f'<text x="250" y="{y2-30}" font-size="11.5" text-anchor="middle">DNA replicated</text><text x="448" y="62" font-size="11.5" text-anchor="middle">Cytokinesis: DNA</text><text x="448" y="75" font-size="11.5" text-anchor="middle">divided between 2 cells</text>'
s += f'<text x="340" y="{Y0+44}" font-size="13" font-weight="700" text-anchor="middle">Time (one cell cycle)</text>'
s += f'<text transform="translate(28,140) rotate(-90)" font-size="13" font-weight="700" text-anchor="middle">DNA content per cell</text>'
s += '</svg>'
(SVG / "dna_content.svg").write_text(s)

# ---------- Cyclin / MPF graph ----------
s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 345" {F}>'
X0, Y0 = 70, 250
s += f'<line x1="{X0}" y1="{Y0}" x2="650" y2="{Y0}" stroke="#222" stroke-width="1.6"/><line x1="{X0}" y1="30" x2="{X0}" y2="{Y0}" stroke="#222" stroke-width="1.6"/>'
phases = [(70, 160, "G₁"), (160, 230, "S"), (230, 290, "G₂"), (290, 330, "M"), (330, 420, "G₁"), (420, 490, "S"), (490, 550, "G₂"), (550, 590, "M"), (590, 650, "G₁")]
for a, b, n in phases:
    col = "#fbe3e1" if n == "M" else "#f4f8f9"
    s += f'<rect x="{a}" y="30" width="{b-a}" height="{Y0-30}" fill="{col}" stroke="#e3e8ea"/><text x="{(a+b)/2}" y="{Y0+18}" font-size="13" font-weight="800" text-anchor="middle">{n}</text>'
# cyclin: rises gradually from G1 through G2, drops sharply in M
cyc = "M70,225 C120,222 150,205 200,175 C240,150 270,110 300,80 L318,80 C324,150 328,215 336,226 C380,224 410,210 460,175 C500,150 530,110 560,80 L578,80 C584,150 588,215 596,226 L650,224"
s += f'<path d="{cyc}" fill="none" stroke="#d9661a" stroke-width="3.5"/>'
mpf = "M70,240 L270,238 C285,236 292,200 304,60 C310,40 316,60 322,200 C326,236 330,240 340,240 L530,238 C545,236 552,200 564,60 C570,40 576,60 582,200 C586,236 590,240 600,240 L650,240"
s += f'<path d="{mpf}" fill="none" stroke="#6a3d9a" stroke-width="3.5" stroke-dasharray="9 4"/>'
s += f'<text x="360" y="{Y0+40}" font-size="13" font-weight="700" text-anchor="middle">Time</text>'
s += f'<text transform="translate(26,140) rotate(-90)" font-size="13" font-weight="700" text-anchor="middle">Relative concentration / activity</text>'
s += '<line x1="440" y1="330" x2="470" y2="330" stroke="#d9661a" stroke-width="3.5"/><text x="476" y="334" font-size="12">Cyclin concentration</text>'
s += '<line x1="190" y1="330" x2="220" y2="330" stroke="#6a3d9a" stroke-width="3.5" stroke-dasharray="9 4"/><text x="226" y="334" font-size="12">MPF (cyclin–Cdk) activity</text>'
s += '<text x="78" y="48" font-size="11.5" fill="#333">Cdk concentration stays</text><text x="78" y="62" font-size="11.5" fill="#333">constant throughout</text>'
s += '<text x="336" y="54" font-size="11.5" fill="#6a3d9a" font-weight="700">MPF peak →</text><text x="336" y="68" font-size="11.5" fill="#6a3d9a" font-weight="700">cell enters mitosis</text>'
s += '<text x="342" y="150" font-size="11.5" fill="#d9661a" font-weight="700">cyclin degraded</text><text x="342" y="164" font-size="11.5" fill="#d9661a" font-weight="700">in anaphase</text>'
s += '</svg>'
(SVG / "cyclin_mpf.svg").write_text(s)

# ---------- Chromosome structure ----------
def rod(x1, y1, x2, y2, c, w=13): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 250" {F}><defs><marker id="b" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#0b5c6b"/></marker></defs>'
C = "#5b3ea6"
s += rod(90, 50, 90, 190, C) + f'<rect x="83" y="108" width="14" height="10" fill="#2b1d5e"/>'
s += '<text x="90" y="222" font-size="12.5" font-weight="700" text-anchor="middle">Unreplicated chromosome</text><text x="90" y="238" font-size="11" text-anchor="middle">(one DNA molecule; G₁)</text>'
s += '<line x1="140" y1="120" x2="215" y2="120" stroke="#0b5c6b" stroke-width="3" marker-end="url(#b)"/><text x="178" y="108" font-size="11.5" text-anchor="middle" font-weight="700">S phase:</text><text x="178" y="140" font-size="11" text-anchor="middle">DNA replication</text>'
# replicated
s += rod(300, 50, 312, 113, C) + rod(312, 113, 300, 190, C) + rod(340, 50, 328, 113, C) + rod(328, 113, 340, 190, C)
s += '<ellipse cx="320" cy="113" rx="13" ry="7" fill="#2b1d5e"/>'
s += '<rect x="294" y="106" width="7" height="14" rx="2" fill="#f1c40f" stroke="#555"/><rect x="339" y="106" width="7" height="14" rx="2" fill="#f1c40f" stroke="#555"/>'
for yy in (70, 150, 175):
    xo = 6 if yy < 113 else 4
    s += f'<ellipse cx="320" cy="{yy}" rx="22" ry="4" fill="none" stroke="#2e8b57" stroke-width="2"/>'
def lab(t, tx, ty, px, py, anc="start"):
    return f'<line x1="{tx-4 if anc=="end" else tx+len(t)*6.2+4}" y1="{ty-4}" x2="{px}" y2="{py}" stroke="#444" stroke-width="1"/><circle cx="{px}" cy="{py}" r="2" fill="#222"/><text x="{tx}" y="{ty}" font-size="12" font-weight="600" text-anchor="{anc}">{t}</text>'
s += lab("Sister chromatids", 360, 40, 340, 60) + lab("Centromere", 380, 100, 330, 113) + lab("Kinetochore", 380, 130, 346, 116)
s += lab("Cohesins", 380, 168, 342, 175)
s += '<path d="M300,200 Q320,215 340,200" fill="none" stroke="#333"/><text x="320" y="230" font-size="12.5" font-weight="700" text-anchor="middle">One duplicated chromosome</text><text x="320" y="245" font-size="11" text-anchor="middle">(two DNA molecules; G₂ and early M)</text>'
s += '<line x1="470" y1="120" x2="535" y2="120" stroke="#0b5c6b" stroke-width="3" marker-end="url(#b)"/><text x="502" y="108" font-size="11.5" text-anchor="middle" font-weight="700">Anaphase:</text><text x="502" y="140" font-size="11" text-anchor="middle">cohesins cut</text>'
s += rod(570, 50, 576, 190, C) + rod(630, 50, 624, 190, C) + '<rect x="567" y="108" width="12" height="10" fill="#2b1d5e"/><rect x="621" y="108" width="12" height="10" fill="#2b1d5e"/>'
s += '<text x="600" y="222" font-size="12.5" font-weight="700" text-anchor="middle">Two chromosomes</text><text x="600" y="238" font-size="11" text-anchor="middle">(one to each daughter cell)</text>'
s += '</svg>'
(SVG / "chromosome_structure.svg").write_text(s)

# ---------- Feedback graphs ----------
s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 250" {F}>'
for ox, title in ((40, "Negative feedback"), (380, "Positive feedback")):
    s += f'<line x1="{ox+40}" y1="200" x2="{ox+290}" y2="200" stroke="#222" stroke-width="1.5"/><line x1="{ox+40}" y1="30" x2="{ox+40}" y2="200" stroke="#222" stroke-width="1.5"/>'
    s += f'<text x="{ox+165}" y="22" font-size="14" font-weight="800" text-anchor="middle" fill="#0b5c6b">{title}</text>'
    s += f'<text x="{ox+165}" y="222" font-size="12" text-anchor="middle" font-weight="700">Time</text>'
    s += f'<text transform="translate({ox+26},115) rotate(-90)" font-size="12" text-anchor="middle" font-weight="700">Variable</text>'
s += '<line x1="80" y1="115" x2="330" y2="115" stroke="#2e7d32" stroke-dasharray="6 4" stroke-width="1.6"/><text x="326" y="108" font-size="11" text-anchor="end" fill="#2e7d32" font-weight="700">set point</text>'
s += '<path d="M80,115 L110,115 C120,115 125,55 140,55 C160,55 165,150 185,150 C205,150 210,95 225,95 C240,95 245,128 260,128 C275,128 282,110 295,112 L330,115" fill="none" stroke="#1f5fa8" stroke-width="3"/>'
s += '<text x="140" y="46" font-size="11" text-anchor="middle">disturbance</text><text x="236" y="175" font-size="11" text-anchor="middle">returns toward set point</text>'
s += '<line x1="420" y1="170" x2="670" y2="170" stroke="#2e7d32" stroke-dasharray="6 4" stroke-width="1.6"/><text x="666" y="186" font-size="11" text-anchor="end" fill="#2e7d32" font-weight="700">starting level</text>'
s += '<path d="M420,170 L470,170 C520,168 560,150 590,110 C610,80 620,55 630,40 L650,40" fill="none" stroke="#d9661a" stroke-width="3"/>'
s += '<text x="428" y="96" font-size="11">change is amplified,</text><text x="428" y="110" font-size="11">moving away from set point</text><text x="640" y="56" font-size="11" text-anchor="end">endpoint (e.g., birth)</text>'
s += '</svg>'
(SVG / "feedback_graphs.svg").write_text(s)

# ---------- Labelled micrograph field ----------
im = Image.open(ROOT / "hires" / "r13.jpg").convert("RGB")
im = im.resize((1800, int(1800 * im.height / im.width)), Image.LANCZOS)
im.save(MIC / "field_r13.jpg", quality=88)
print("done")
