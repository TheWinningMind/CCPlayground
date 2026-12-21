"""Figures for the per-lesson Visual Review pages (rv*.svg).
Numbered markers (1, 2, 3 ... or P, Q, R ...) replace labels so students identify and interpret."""
import sys, math; sys.path.insert(0, ".")
from svglib import *
OUT = "../img/dg/"
TEAL = "#0b5d6b"; PUR = "#7a3d9a"; ORA = "#e08a00"; AFF = "#2d3a42"

def num(x, y, n, r=11, fill=ORA):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="#fff" stroke-width="1.5"/>'
            + text(x, y + r * 0.38, str(n), r * 1.05, 900, "#fff"))

def frange(a, b, st):
    v = a
    while v <= b + 1e-9: yield v; v += st

def axes(s, X0, Y0, W, H, xt, yt, xr, yr, xl=lambda v: f"{v:g}", yl=lambda v: f"{v:g}", grid=True):
    fx = lambda v: X0 + (v - xr[0]) / (xr[1] - xr[0]) * W
    fy = lambda v: Y0 - (v - yr[0]) / (yr[1] - yr[0]) * H
    for v in frange(*yr):
        if grid: s.add(line(X0, fy(v), X0 + W, fy(v), "#e3e8ea", 1))
        s.add(line(X0 - 5, fy(v), X0, fy(v))); s.add(text(X0 - 9, fy(v) + 4, yl(v), 11, 600, INK, "end"))
    if xr[2]:
        for v in frange(*xr):
            s.add(line(fx(v), Y0, fx(v), Y0 + 5)); s.add(text(fx(v), Y0 + 19, xl(v), 11, 600))
    s.add(line(X0, Y0, X0 + W, Y0, INK, 1.6)); s.add(line(X0, Y0, X0, Y0 - H, INK, 1.6))
    s.add(text(X0 + W / 2, Y0 + 40, xt, 12, 800))
    s.add(f'<text transform="translate({X0-46} {Y0-H/2}) rotate(-90)" font-size="12" font-weight="800" text-anchor="middle" fill="{INK}">{yt}</text>')
    return fx, fy

# ---------------- L1-A: six unlabeled meiotic cells (scrambled) ----------------
LL, LS, W = 50, 28, 8
mX = (None, [(0.74, 1, DAD)]); pX = ([(0.74, 1, MOM)], None)
s = SVG(720, 430, "#fff")
PW, PH = 240, 215
def frame(i, n):
    x, y = (i % 3) * PW, (i // 3) * PH
    s.add(box(x + 4, y + 4, PW - 8, PH - 8, "#fbfcfc", "#c9d1d6", 7, 1))
    s.add(num(x + 22, y + 22, n, 12))
    return x + PW / 2, y + PH / 2 + 6
# 1 Metaphase II (one cell of a pair shown: n = 2, replicated, single file)
cx, cy = frame(0, 1)
s.add(cell(cx, cy, 70, 74)); s.add(line(cx, cy - 70, cx, cy + 70, TEAL, 1, dash="3 3"))
s.add(spindle(cx - 62, cy, [(cx - 6, cy - 26), (cx - 6, cy + 28)])); s.add(spindle(cx + 62, cy, [(cx + 6, cy - 26), (cx + 6, cy + 28)]))
s.add(chromosome(cx, cy - 28, LL, MOM, w=W, segs=mX)); s.add(chromosome(cx, cy + 32, LS, DAD2, w=W))
s.add(centrosome(cx - 62, cy)); s.add(centrosome(cx + 62, cy))
# 2 Prophase I (tetrads + chiasma)
cx, cy = frame(1, 2)
s.add(cell(cx, cy, 72, 76)); s.add(f'<ellipse cx="{cx}" cy="{cy}" rx="52" ry="56" fill="none" stroke="#a88b5b" stroke-width="1.2" stroke-dasharray="2 6"/>')
s.add(chromosome(cx - 22, cy - 10, LL, MOM, w=W, segs=mX)); s.add(chromosome(cx - 4.5, cy - 10, LL, DAD, w=W, segs=pX))
s.add(chromosome(cx + 24, cy + 30, LS, DAD2, ang=-30, w=W)); s.add(chromosome(cx + 33, cy + 18, LS, MOM2, ang=-30, w=W))
s.add(f'<circle cx="{cx-13.5}" cy="{cy-10+LL*0.24}" r="7" fill="none" stroke="{ORA}" stroke-width="1.8"/>')
s.add(centrosome(cx - 54, cy + 50)); s.add(centrosome(cx + 56, cy - 48))
# 3 Anaphase II (single chromatids moving apart)
cx, cy = frame(2, 3)
s.add(cell(cx, cy, 76, 70))
s.add(spindle(cx - 66, cy, [(cx - 36, cy - 24), (cx - 36, cy + 26)])); s.add(spindle(cx + 66, cy, [(cx + 36, cy - 24), (cx + 36, cy + 26)]))
s.add(chromosome(cx - 36, cy - 24, LL, MOM, rep=False, w=W)); s.add(chromosome(cx + 36, cy - 24, LL, MOM, rep=False, w=W, segs=([(0.74, 1, DAD)],)))
s.add(chromosome(cx - 36, cy + 26, LS, DAD2, rep=False, w=W)); s.add(chromosome(cx + 36, cy + 26, LS, DAD2, rep=False, w=W))
s.add(arrow(cx - 8, cy, cx - 22, cy, 1.6)); s.add(arrow(cx + 8, cy, cx + 22, cy, 1.6))
s.add(centrosome(cx - 66, cy)); s.add(centrosome(cx + 66, cy))
# 4 Metaphase I (pairs at plate)
cx, cy = frame(3, 4)
s.add(cell(cx, cy, 70, 76)); s.add(line(cx, cy - 72, cx, cy + 72, TEAL, 1, dash="3 3"))
s.add(spindle(cx - 62, cy, [(cx - 15, cy - 28), (cx - 15, cy + 30)])); s.add(spindle(cx + 62, cy, [(cx + 15, cy - 28), (cx + 15, cy + 30)]))
s.add(chromosome(cx - 9, cy - 28, LL, MOM, w=W, segs=mX)); s.add(chromosome(cx + 9, cy - 28, LL, DAD, w=W, segs=pX))
s.add(chromosome(cx - 9, cy + 32, LS, DAD2, w=W)); s.add(chromosome(cx + 9, cy + 32, LS, MOM2, w=W))
s.add(centrosome(cx - 62, cy)); s.add(centrosome(cx + 62, cy))
# 5 Telophase I / cytokinesis (two cells, replicated chromosomes)
cx, cy = frame(4, 5)
s.add(f'<path d="M{cx-4},{cy-62} C{cx-80},{cy-70} {cx-90},{cy+70} {cx-4},{cy+62} C{cx-14},{cy+20} {cx-14},{cy-20} {cx-4},{cy-62} Z" fill="{CELL}" stroke="{CELLS}" stroke-width="2"/>')
s.add(f'<path d="M{cx+4},{cy-62} C{cx+80},{cy-70} {cx+90},{cy+70} {cx+4},{cy+62} C{cx+14},{cy+20} {cx+14},{cy-20} {cx+4},{cy-62} Z" fill="{CELL}" stroke="{CELLS}" stroke-width="2"/>')
s.add(chromosome(cx - 44, cy - 20, LL, MOM, w=W, segs=mX)); s.add(chromosome(cx - 44, cy + 32, LS, DAD2, w=W))
s.add(chromosome(cx + 44, cy - 20, LL, DAD, w=W, segs=pX)); s.add(chromosome(cx + 44, cy + 32, LS, MOM2, w=W))
# 6 Anaphase I (homologs apart, sisters together)
cx, cy = frame(5, 6)
s.add(cell(cx, cy, 76, 72))
s.add(spindle(cx - 66, cy, [(cx - 36, cy - 26), (cx - 36, cy + 32)])); s.add(spindle(cx + 66, cy, [(cx + 36, cy - 26), (cx + 36, cy + 32)]))
s.add(chromosome(cx - 36, cy - 26, LL, MOM, w=W, segs=mX)); s.add(chromosome(cx - 36, cy + 32, LS, DAD2, w=W))
s.add(chromosome(cx + 36, cy - 26, LL, DAD, w=W, segs=pX)); s.add(chromosome(cx + 36, cy + 32, LS, MOM2, w=W))
s.add(arrow(cx - 10, cy, cx - 24, cy, 1.6)); s.add(arrow(cx + 10, cy, cx + 24, cy, 1.6))
s.add(centrosome(cx - 66, cy)); s.add(centrosome(cx + 66, cy))
s.save(OUT + "rv1_stages.svg")

# ---------------- L1-B: DNA content per cell through meiosis ----------------
s = SVG(720, 330, "#fff")
fx, fy = axes(s, 80, 260, 600, 200, "Time (cell cycle → meiosis I → meiosis II)", "DNA per cell (relative units)", (0, 10, 0), (0, 4, 1))
pts = [(0, 2), (2, 2), (3, 4), (5.0, 4), (5.0, 2), (7.4, 2), (7.4, 1), (10, 1)]
s.add(f'<polyline points="{" ".join(f"{fx(a):.1f},{fy(b):.1f}" for a, b in pts)}" fill="none" stroke="{TEAL}" stroke-width="3.2"/>')
for lab, x0, x1 in [("G1", 0, 2), ("S", 2, 3), ("G2 + meiosis I", 3, 5), ("meiosis II", 5, 7.4), ("gametes", 7.4, 10)]:
    s.add(line(fx(x0), 46, fx(x0), 262, "#c9d1d6", 1, dash="4 4"))
    s.add(text((fx(x0) + fx(x1)) / 2, 40, lab, 10.5, 800, "#567"))
for n, (a, b) in zip("PQRST", [(1, 2), (2.5, 3), (4, 4), (6.2, 2), (8.7, 1)]):
    s.add(num(fx(a), fy(b) + (20 if n == "R" else -18), n, 11, PUR))
s.save(OUT + "rv1_dna.svg")

# ---------------- pedigree helper ----------------
def sq(x, y, f="#fff", r=13, dot=False):
    o = f'<rect x="{x-r}" y="{y-r}" width="{2*r}" height="{2*r}" fill="{f}" stroke="{INK}" stroke-width="1.7"/>'
    return o + (f'<circle cx="{x}" cy="{y}" r="3.8" fill="{INK}"/>' if dot else "")
def ci(x, y, f="#fff", r=13, dot=False):
    o = f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{INK}" stroke-width="1.7"/>'
    return o + (f'<circle cx="{x}" cy="{y}" r="3.8" fill="{INK}"/>' if dot else "")
def pedigree(s, people, couples, gens, R=13):
    """people: id -> (x, y, sex, affected, label). couples: [(a, b, [children])]."""
    for a, b, kids in couples:
        xa, ya = people[a][:2]; xb, yb = people[b][:2]
        s.add(line(min(xa, xb) + R, ya, max(xa, xb) - R, yb, INK, 1.7))
        mx = (xa + xb) / 2; cy = people[kids[0]][1] if kids else ya
        if kids:
            mid = (ya + cy) / 2
            s.add(line(mx, ya, mx, mid, INK, 1.7))
            xs = [people[k][0] for k in kids]
            s.add(line(min(xs + [mx]), mid, max(xs + [mx]), mid, INK, 1.7))
            for k in kids: s.add(line(people[k][0], mid, people[k][0], people[k][1] - R, INK, 1.7))
    for k, (x, y, sx, aff, lab) in people.items():
        f = AFF if aff else "#fff"
        s.add(sq(x, y, f, R) if sx == "m" else ci(x, y, f, R))
        s.add(text(x, y + R + 15, lab, 10.5, 800, "#556"))
    for g, y in gens: s.add(text(16, y + 5, g, 14, 900, "#8a979e", "start"))

# ---------------- L2-A: autosomal pedigree ----------------
s = SVG(600, 320, "#fff")
P = {"I1": (250, 50, "m", False, "I-1"), "I2": (350, 50, "f", False, "I-2"),
     "II1": (150, 150, "f", True, "II-1"), "II2": (250, 150, "m", False, "II-2"), "II3": (350, 150, "f", False, "II-3"), "II4": (450, 150, "m", False, "II-4"),
     "III1": (330, 255, "m", False, "III-1"), "III2": (400, 255, "m", True, "III-2"), "III3": (470, 255, "f", False, "III-3")}
pedigree(s, P, [("I1", "I2", ["II1", "II2", "II3"]), ("II3", "II4", ["III1", "III2", "III3"])], [("I", 50), ("II", 150), ("III", 255)])
s.add(text(560, 300, "■ ● = affected", 10, 700, "#556", "end"))
s.save(OUT + "rv2_pedigree.svg")

# ---------------- L3-A: X-linked recessive pedigree ----------------
s = SVG(600, 320, "#fff")
P = {"I1": (200, 50, "m", True, "I-1"), "I2": (300, 50, "f", False, "I-2"),
     "II1": (200, 150, "f", False, "II-1"), "II2": (110, 150, "m", False, "II-2"), "II3": (300, 150, "m", False, "II-3"),
     "II4": (420, 150, "f", False, "II-4"), "II5": (520, 150, "m", True, "II-5"),
     "III1": (160, 255, "m", True, "III-1"), "III2": (250, 255, "f", False, "III-2"), "III3": (340, 255, "m", False, "III-3"),
     "III4": (470, 255, "f", False, "III-4")}
pedigree(s, P, [("I1", "I2", ["II2", "II1"]), ("II1", "II3", ["III1", "III2", "III3"]), ("II4", "II5", ["III4"])],
         [("I", 50), ("II", 150), ("III", 255)])
s.save(OUT + "rv3_pedigree.svg")

# ---------------- L3-B: blank linkage-map ruler ----------------
s = SVG(700, 150, "#fff")
X0, X1, Y = 50, 650, 80
s.add(f'<rect x="{X0}" y="{Y-12}" width="{X1-X0}" height="24" rx="12" fill="#e3f1f3" stroke="{TEAL}" stroke-width="1.6"/>')
for v in range(0, 31):
    x = X0 + v * (X1 - X0) / 30
    big = v % 5 == 0
    s.add(line(x, Y + 12, x, Y + (24 if big else 18), INK, 1.2 if big else .7))
    if big: s.add(text(x, Y + 40, str(v), 11, 700))
s.add(text((X0 + X1) / 2, Y + 62, "Map distance (map units = % recombination)", 11.5, 800))
s.add(line(X0, Y - 14, X0, Y - 34, INK, 1.4)); s.add(text(X0, Y - 40, "gene A", 12, 900, PUR))
s.save(OUT + "rv3_map.svg")

# ---------------- L4-A: reaction norms (three clones at three elevations) ----------------
s = SVG(700, 340, "#fff")
fx, fy = axes(s, 90, 270, 470, 220, "Elevation of the garden plot", "Mean mature plant height (cm)", (0, 2, 1), (0, 60, 10),
              xl=lambda v: ["Low (30 m)", "Mid (1,400 m)", "High (3,050 m)"][int(v)])
data = {"Clone 1": ([52, 38, 12], MOM), "Clone 2": ([44, 20, 30], DAD), "Clone 3": ([30, 30, 28], ORA)}
for name, (vals, col) in data.items():
    s.add(f'<polyline points="{" ".join(f"{fx(i):.1f},{fy(v):.1f}" for i, v in enumerate(vals))}" fill="none" stroke="{col}" stroke-width="3"/>')
    for i, v in enumerate(vals): s.add(f'<circle cx="{fx(i):.1f}" cy="{fy(v):.1f}" r="5.5" fill="{col}" stroke="#fff" stroke-width="1.5"/>')
for i, (name, (vals, col)) in enumerate(data.items()):
    s.add(line(585, 90 + i * 26, 610, 90 + i * 26, col, 3)); s.add(text(618, 94 + i * 26, name, 11.5, 800, col, "start"))
s.add(ctext(640, 180, ["Each clone =", "cuttings of ONE", "plant (identical", "genotype)"], 10, 600, "#556"))
s.save(OUT + "rv4_norms.svg")

# ---------------- L4-B: TSD curves for two reptile species ----------------
s = SVG(700, 340, "#fff")
fx, fy = axes(s, 90, 270, 470, 220, "Egg incubation temperature (°C)", "Hatchlings that are female (%)", (24, 36, 2), (0, 100, 20))
def lg(t, piv, k): return 100 / (1 + math.exp(-k * (t - piv)))
X = [(t / 4, lg(t / 4, 29.0, 2.4)) for t in range(96, 145)]
Yc = [(t / 4, 100 - lg(t / 4, 31.5, 2.0)) for t in range(96, 145)]
s.add(f'<polyline points="{" ".join(f"{fx(t):.1f},{fy(p):.1f}" for t, p in X)}" fill="none" stroke="{MOM}" stroke-width="3"/>')
s.add(f'<polyline points="{" ".join(f"{fx(t):.1f},{fy(p):.1f}" for t, p in Yc)}" fill="none" stroke="{DAD}" stroke-width="3" stroke-dasharray="8 5"/>')
s.add(line(585, 100, 615, 100, MOM, 3)); s.add(text(622, 104, "Species X", 11.5, 800, MOM, "start"))
s.add(line(585, 126, 615, 126, DAD, 3, dash="8 5")); s.add(text(622, 130, "Species Y", 11.5, 800, DAD, "start"))
s.save(OUT + "rv4_tsd.svg")

# ---------------- L5-A: nondisjunction in MI vs MII (gametes numbered) ----------------
s = SVG(740, 400, "#fff")
def cl(cx, cy, r=34): return cell(cx, cy, r, r)
def rchr(cx, cy, col, L=40, rep=True, segs=(None, None)): return chromosome(cx, cy, L, col, w=7, rep=rep, segs=segs)
for side, ox, title in [(0, 0, "Nondisjunction in MEIOSIS I"), (1, 370, "Nondisjunction in MEIOSIS II")]:
    s.add(box(ox + 4, 4, 362, 392, "#fbfcfc", "#c9d1d6", 8, 1))
    s.add(text(ox + 185, 28, title, 13, 900, TEAL))
    c0 = (ox + 185, 90)
    s.add(cl(*c0, 40)); s.add(rchr(c0[0] - 8, c0[1], MOM)); s.add(rchr(c0[0] + 8, c0[1], DAD))
    s.add(text(ox + 290, 94, "one homologous", 10, 600, "#556", "middle")); s.add(text(ox + 290, 107, "pair, replicated", 10, 600, "#556"))
    m1 = [(ox + 105, 190), (ox + 265, 190)]
    for (x, y) in m1: s.add(arrow(c0[0] + (x - c0[0]) * .32, 132, x + (c0[0] - x) * .25, 154, 1.6, "#556"))
    s.add(text(ox + 185, 168, "MI", 11, 900, "#556"))
    if side == 0:
        s.add(cl(*m1[0])); s.add(rchr(m1[0][0] - 8, 190, MOM)); s.add(rchr(m1[0][0] + 8, 190, DAD))
        s.add(cl(*m1[1]))
    else:
        s.add(cl(*m1[0])); s.add(rchr(m1[0][0], 190, MOM)); s.add(cl(*m1[1])); s.add(rchr(m1[1][0], 190, DAD))
    s.add(text(ox + 185, 262, "MII", 11, 900, "#556"))
    gx = [ox + 50, ox + 140, ox + 230, ox + 320]
    for i, x in enumerate(gx):
        src = m1[i // 2]
        s.add(arrow(src[0] + (x - src[0]) * .35, 226, x + (src[0] - x) * .2, 290, 1.4, "#556"))
        s.add(cl(x, 320, 26))
        s.add(num(x + 22, 296, side * 4 + i + 1, 10))
    if side == 0:
        s.add(rchr(gx[0] - 5, 320, MOM, 30, False)); s.add(rchr(gx[0] + 5, 320, DAD, 30, False))
        s.add(rchr(gx[1] - 5, 320, MOM, 30, False)); s.add(rchr(gx[1] + 5, 320, DAD, 30, False))
    else:
        s.add(rchr(gx[0] - 5, 320, MOM, 30, False)); s.add(rchr(gx[0] + 5, 320, MOM, 30, False))
        s.add(rchr(gx[2], 320, DAD, 30, False)); s.add(rchr(gx[3], 320, DAD, 30, False))
    s.add(text(ox + 185, 378, "Gametes: write n + 1, n − 1 or n under each", 10.5, 700, "#556"))
s.save(OUT + "rv5_nondisj.svg")

# ---------------- L5-B: karyotype 47,XXY ----------------
s = SVG(720, 330, "#fff")
s.add(box(4, 4, 712, 322, "#fbfcfc", "#c9d1d6", 8, 1))
sizes = [92, 88, 76, 72, 69, 65, 60, 55, 52, 51, 51, 50, 42, 40, 38, 35, 32, 30, 25, 24, 18, 19]
cen = [.5, .4, .48, .3, .28, .38, .38, .35, .33, .3, .4, .28, .15, .15, .15, .32, .3, .25, .45, .45, .2, .2]
def ch(x, ybase, L, c):
    y = ybase - L
    out = f'<rect x="{x}" y="{y}" width="9" height="{L}" rx="4.5" fill="#c7d3d9" stroke="#4b5a62" stroke-width="1"/>'
    for k in range(1, int(L // 11)): out += f'<rect x="{x}" y="{y + k*11 - 1.5}" width="9" height="3" fill="#7d8c94" opacity=".55"/>'
    yc = y + c * L
    return out + f'<rect x="{x-1}" y="{yc-2}" width="11" height="4" fill="#fbfcfc"/>'
pos = []
row = [range(0, 5), range(5, 12), range(12, 18), range(18, 22)]
ybases = [112, 210, 300, 300]
xstarts = [40, 40, 40, 380]
gap = [128, 92, 56, 62]
for r, idx in enumerate(row):
    for j, k in enumerate(idx):
        x = xstarts[r] + j * gap[r]
        s.add(ch(x, ybases[r], sizes[k], cen[k])); s.add(ch(x + 14, ybases[r], sizes[k], cen[k]))
        s.add(text(x + 11, ybases[r] + 16, str(k + 1), 10.5, 700, "#556"))
x = 380 + 4 * 62 + 10
for i, (L, c) in enumerate([(56, .38), (56, .38), (24, .3)]):
    s.add(ch(x + i * 14, 300, L, c))
s.add(text(x + 16, 316, "sex chromosomes", 10, 700, "#556"))
s.save(OUT + "rv5_karyo.svg")
print("review figures done")
