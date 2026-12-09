import sys, math; sys.path.insert(0, ".")
from svglib import *
OUT = "../img/dg/"
TEAL = "#0b5d6b"; PUR = "#7a3d9a"; ORA = "#e08a00"; RED = "#c0143c"

# ---------- D24 nondisjunction ----------
s = SVG(760, 470, "#fff")
def rc(cx, cy, col):  # replicated
    return chromosome(cx, cy, 40, col, rep=True, w=7, gap=1)
def uc(cx, cy, col):
    return chromosome(cx, cy, 40, col, rep=False, w=7)
def gam(cx, cy, items, lab, colr):
    s.add(cell(cx, cy, 34, 34))
    n = len(items)
    for k, col in enumerate(items):
        s.add(uc(cx + (k - (n - 1) / 2) * 14, cy, col))
    s.add(text(cx, cy + 52, lab, 13, 900, colr))
for col, (X, title) in enumerate([(190, "A. Nondisjunction in MEIOSIS I"), (570, "B. Nondisjunction in MEIOSIS II")]):
    s.add(text(X, 22, title, 14, 900, TEAL))
    s.add(cell(X, 80, 46, 40)); s.add(rc(X - 12, 80, MOM)); s.add(rc(X + 12, 80, DAD))
    s.add(text(X + 60, 70, "Parent cell", 10.5, 700, "#555", "start")); s.add(text(X + 60, 84, "(one homologous", 10.5, 700, "#555", "start")); s.add(text(X + 60, 98, "pair shown)", 10.5, 700, "#555", "start"))
    s.add(arrow(X - 30, 122, X - 80, 150, 1.8)); s.add(arrow(X + 30, 122, X + 80, 150, 1.8))
    L, R = X - 95, X + 95
    s.add(cell(L, 190, 38, 36)); s.add(cell(R, 190, 38, 36))
    if col == 0:
        s.add(rc(L - 10, 190, MOM)); s.add(rc(L + 10, 190, DAD))
        s.add(text(X, 186, "homologs fail", 10.5, 800, RED)); s.add(text(X, 200, "to separate", 10.5, 800, RED))
    else:
        s.add(rc(L, 190, MOM)); s.add(rc(R, 190, DAD))
    for C in (L, R):
        s.add(arrow(C - 14, 230, C - 40, 262, 1.6)); s.add(arrow(C + 14, 230, C + 40, 262, 1.6))
    xs = [L - 48, L + 48, R - 48, R + 48]
    if col == 0:
        gs = [([MOM, DAD], "n + 1", RED), ([MOM, DAD], "n + 1", RED), ([], "n − 1", PUR), ([], "n − 1", PUR)]
    else:
        gs = [([MOM, MOM], "n + 1", RED), ([], "n − 1", PUR), ([DAD], "n", TEAL), ([DAD], "n", TEAL)]
        s.add(text(X, 186, "← sister chromatids", 10.5, 800, RED)); s.add(text(X, 200, "fail to separate", 10.5, 800, RED))
    for x, (items, lab, c) in zip(xs, gs):
        gam(x, 310, items, lab, c)
    s.add(text(X, 390, "Gametes", 11, 800, "#555"))
s.add(line(380, 40, 380, 395, "#ccd5d9", 1.5, dash="5 4"))
for y, t in ((140, "MEIOSIS I"), (250, "MEIOSIS II")):
    s.add(box(338, y - 13, 84, 20, "#fff", "#ccd5d9", 4)); s.add(text(380, y + 2, t, 10.5, 900, INK))
s.add(box(40, 408, 680, 52, "#f2ecf9", "#c9b4e0", 8))
s.add(text(380, 429, "Fertilization by a normal gamete (n):   n + 1  →  2n + 1 = TRISOMY (e.g. trisomy 21)", 12, 800, RED))
s.add(text(380, 449, "n − 1  →  2n − 1 = MONOSOMY (e.g. Turner syndrome, 45,X)", 12, 800, PUR))
s.save(OUT + "d24_nondisjunction.svg")

# ---------- D25 structural changes ----------
s = SVG(800, 290, "#fff")
segcol = {"A": "#e57373", "B": "#f6b26b", "C": "#ffd966", "D": "#93c47d", "E": "#6fa8dc", "F": "#8e7cc3",
          "M": "#b7b7b7", "N": "#d5a6bd", "O": "#a2c4c9", "P": "#c9daf8"}
def bar(x, y, letters, hl=()):
    w = 30
    for i, L in enumerate(letters):
        if L == "|":
            s.add(f'<ellipse cx="{x + i*w + w/2}" cy="{y}" rx="7" ry="13" fill="{INK}"/>'); continue
        s.add(f'<rect x="{x + i*w}" y="{y-12}" width="{w}" height="24" fill="{segcol[L]}" stroke="{RED if i in hl else "#555"}" stroke-width="{2.5 if i in hl else 1}"/>')
        s.add(text(x + i * w + w / 2, y + 5, L, 13, 900))
    return x + len(letters) * w
rows = [("Deletion", "AB|CDEF", "AB|CEF", "D lost", ()),
        ("Duplication", "AB|CDEF", "AB|CDDEF", "D repeated", (4, 5)),
        ("Inversion", "AB|CDEF", "AB|CEDF", "DE reversed", (4, 5)),
        ("Translocation", "AB|CDEF", "AB|CDOP", "EF moved to a", (5, 6))]
for k, (name, a, b, note, hl) in enumerate(rows):
    y = 40 + k * 66
    s.add(text(20, y + 5, name, 13, 900, TEAL, "start"))
    e = bar(140, y, a); s.add(arrow(e + 12, y, e + 52, y, 2))
    e2 = bar(e + 66, y, b, hl)
    s.add(text(e2 + 12, y + 5, note, 10.5, 700, "#555", "start"))
s.add(text(632, 254, "non-homologous chromosome;", 10.5, 700, "#555", "start")); s.add(text(632, 268, "its OP segment moved here", 10.5, 700, "#555", "start"))
s.save(OUT + "d25_structural.svg")

# ---------- D26 sickle-cell: gene to phenotype ----------
s = SVG(760, 260, "#fff")
cols = [("DNA (template)", "Normal:  C T C", "Sickle:  C A C"), ("mRNA codon", "G A G", "G U G"),
        ("Amino acid 6 of β-globin", "Glutamic acid (Glu)", "Valine (Val)"), ("Hemoglobin", "stays soluble", "polymerizes into fibres when O₂ is low"),
        ("Red blood cell", "round, flexible", "sickled, rigid")]
s.add(text(20, 74, "Hb A", 14, 900, DAD, "start")); s.add(text(20, 174, "Hb S", 14, 900, RED, "start"))
for i, (h, a, b) in enumerate(cols):
    x = 70 + i * 138
    s.add(text(x + 62, 26, h, 11, 900, TEAL))
    s.add(box(x, 44, 124, 52, "#e2ecfa", "#9db8e0", 8)); s.add(box(x, 144, 124, 64, "#fdeceb", "#e8a7a3", 8))
    s.add(ctext(x + 62, 74, [a], 10.8, 800, INK))
    if len(b) > 22:
        s.add(ctext(x + 62, 166, ["polymerizes into", "fibres at low O₂"], 10.8, 800, INK))
    else:
        s.add(ctext(x + 62, 180, [b], 10.8, 800, INK))
    if i < 4:
        s.add(arrow(x + 125, 70, x + 137, 70, 1.6)); s.add(arrow(x + 125, 176, x + 137, 176, 1.6))
s.add(f'<circle cx="657" cy="70" r="0"/>')
s.add(text(380, 232, "One base-pair substitution (T→A in the template strand) → one amino acid change →", 11, 700, "#555")); s.add(text(380, 249, "many effects (pleiotropy): anemia, pain, organ damage, and malaria resistance in heterozygotes", 11, 700, "#555"))
s.save(OUT + "d26_sickle.svg")

# ---------- D27 maternal age ----------
s = SVG(700, 330, "#fff")
X0, Y0, W, H = 90, 270, 520, 220
ages = [20, 25, 30, 35, 40, 45]; inc = [0.7, 0.8, 1.1, 2.9, 10, 33]
fx = lambda a: X0 + (a - 18) / (48 - 18) * W
fy = lambda v: Y0 - v / 35 * H
for v in range(0, 36, 5):
    s.add(line(X0, fy(v), X0 + W, fy(v), "#e3e8ea", 1)); s.add(text(X0 - 8, fy(v) + 4, str(v), 11, 600, INK, "end"))
for a in range(20, 50, 5):
    s.add(line(fx(a), Y0, fx(a), Y0 + 5)); s.add(text(fx(a), Y0 + 19, str(a), 11, 600))
s.add(line(X0, Y0, X0 + W, Y0, INK, 1.6)); s.add(line(X0, Y0, X0, Y0 - H, INK, 1.6))
s.add(f'<polyline points="{" ".join(f"{fx(a):.1f},{fy(v):.1f}" for a, v in zip(ages, inc))}" fill="none" stroke="{RED}" stroke-width="3"/>')
for a, v in zip(ages, inc):
    s.add(f'<circle cx="{fx(a):.1f}" cy="{fy(v):.1f}" r="5" fill="{RED}"/>')
    s.add(text(fx(a) + (0 if a < 45 else -14), fy(v) - 10, f"{v:g}", 10.5, 800, RED, "middle" if a < 45 else "end"))
s.add(text(X0 + W / 2, Y0 + 42, "Maternal age at delivery (years)", 12, 800))
s.add(f'<text transform="translate(40 {Y0 - H/2}) rotate(-90)" font-size="12" font-weight="800" text-anchor="middle">Down syndrome births per 1,000</text>')
s.save(OUT + "d27_maternal_age.svg")
print("ok")
