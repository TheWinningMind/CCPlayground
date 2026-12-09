import sys; sys.path.insert(0, ".")
from svglib import *
OUT = "../img/dg/"

# ---------- D1: chromosome anatomy ----------
s = SVG(770, 300, "#fff")
s.add(text(130, 22, "BEFORE DNA REPLICATION (G1)", 12, 800, "#0b5d6b"))
s.add(chromosome(105, 140, 150, MOM, rep=False, cen=0.4, w=11, alleles=[(0.72, "A")], lab_side=-1, lab_size=13))
s.add(chromosome(160, 140, 150, DAD, rep=False, cen=0.4, w=11, alleles=[(0.72, "a")], lab_side=1, lab_size=13))
s.add(text(105, 232, "maternal", 11, 700, MOM)); s.add(text(160, 232, "paternal", 11, 700, DAD))
s.add(leader(40, 52, 101, 90, "", 11))
s.add(ctext(14, 42, ["Homologous", "chromosomes"], 11, 700, INK, "start"))
s.add(line(40, 52, 155, 90, "#333", .9)); s.add('<circle cx="155" cy="90" r="2" fill="#333"/>')
s.add(leader(232, 125, 166, 120, "Centromere", 11))
s.add(leader(232, 175, 175, 168, "Gene locus (allele a)", 11))
s.add(ctext(130, 258, ["Same genes, same order, same size;", "may carry different alleles"], 10.5, 500, "#445"))
s.add(arrow(345, 140, 405, 140, 3, "#0b5d6b"))
s.add(ctext(375, 118, ["S phase:", "DNA replicated"], 10.5, 700, "#0b5d6b"))
s.add(text(560, 22, "AFTER DNA REPLICATION", 12, 800, "#0b5d6b"))
s.add(chromosome(510, 140, 150, MOM, rep=True, cen=0.4, w=11, gap=1.5, alleles=[(0.72, "A")], lab_side=-1, lab_size=13))
s.add(chromosome(585, 140, 150, DAD, rep=True, cen=0.4, w=11, gap=1.5, alleles=[(0.72, "a")], lab_side=1, lab_size=13))
s.add(leader(440, 60, 504, 85, "Sister", 11)); s.add(text(437, 74, "chromatids", 11, 700, INK, "end"))
s.add(line(440, 60, 516, 85, "#333", .9)); s.add('<circle cx="516" cy="85" r="2" fill="#333"/>')
s.add(leader(680, 60, 579, 84, "", 11)); s.add(line(680, 60, 591, 84, "#333", .9)); s.add('<circle cx="591" cy="84" r="2" fill="#333"/>')
s.add(ctext(683, 56, ["Sister", "chromatids"], 11, 700, INK, "start"))
s.add(leader(640, 125, 591, 120, "Centromere", 11))
s.add(line(548, 205, 516, 195, "#333", .9)); s.add(line(548, 205, 579, 195, "#333", .9))
s.add(ctext(548, 222, ["Non-sister chromatids", "(one from each homolog)"], 10.5, 700, INK))
s.add(text(510, 262, "1 replicated chromosome", 10, 600, MOM)); s.add(text(510, 275, "= 2 chromatids", 10, 600, MOM))
s.add(text(630, 262, "homologous pair", 10, 600, DAD)); s.add(text(630, 275, "= 4 chromatids", 10, 600, DAD))
s.save(OUT + "d1_chromosome_anatomy.svg")

# ---------- D2: stages of meiosis ----------
LL, LS, W = 58, 32, 8
mL = (None, [(0.74, 1, DAD)]); pL = ([(0.74, 1, MOM)], None)  # long pair after crossing over
MARK = [0]
def mark(s): MARK[0] = len(s.items)
def panel(s, x, y, w, h, title, sub):
    s.items.insert(MARK[0], box(x + 3, y + 3, w - 6, h - 6, "#fff", "#c9d1d6", 6, 1))
    s.add(text(x + w / 2, y + h - 30, title, 11.5, 800, "#0b5d6b"))
    s.add(ctext(x + w / 2, y + h - 16, sub, 9, 500, "#445"))
s = SVG(760, 520, "#fff")
s.add(text(10, 18, "MEIOSIS I — homologous chromosomes separate (2n → n)", 13, 800, "#0b5d6b", "start"))
PW, PH, Y = 152, 230, 26
# Interphase
mark(s)
x = 0; cx, cy = x + PW / 2, Y + 92
s.add(cell(cx, cy, 64, 68, True))
s.add(chromosome(cx - 24, cy - 14, LL, MOM, ang=-15, w=W)); s.add(chromosome(cx + 20, cy - 10, LL, DAD, ang=20, w=W))
s.add(chromosome(cx - 18, cy + 36, LS, DAD2, ang=60, w=W)); s.add(chromosome(cx + 22, cy + 38, LS, MOM2, ang=-50, w=W))
s.add(text(cx, Y + 181, "2n = 4", 9.5, 700, "#555"))
panel(s, x, Y, PW, PH, "Interphase", ["DNA replicated in S phase;", "each chromosome = 2 chromatids"])
# Prophase I
mark(s)
x = PW; cx, cy = x + PW / 2, Y + 92
s.add(cell(cx, cy, 64, 72, False))
s.add(f'<ellipse cx="{cx}" cy="{cy}" rx="46" ry="52" fill="none" stroke="#a88b5b" stroke-width="1.2" stroke-dasharray="2 6"/>')
s.add(chromosome(cx - 18, cy - 12, LL, MOM, w=W, segs=mL)); s.add(chromosome(cx - 0.5, cy - 12, LL, DAD, w=W, segs=pL))
s.add(chromosome(cx + 24, cy + 34, LS, DAD2, ang=-30, w=W)); s.add(chromosome(cx + 33, cy + 22, LS, MOM2, ang=-30, w=W))
s.add(f'<circle cx="{cx-9.5}" cy="{cy-12+LL*0.24}" r="7" fill="none" stroke="#e08a00" stroke-width="1.8"/>')
s.add(leader(x + 14, Y + 22, cx - 13, cy + 1, "Chiasma", 9.5, "start"))
s.add(leader(x + PW - 12, Y + 22, cx + 3, cy - 32, "Tetrad", 9.5, "end"))
s.add(centrosome(cx - 50, cy + 48)); s.add(centrosome(cx + 52, cy - 44))
panel(s, x, Y, PW, PH, "Prophase I", ["Synapsis: homologs pair as", "tetrads; crossing over"])
# Metaphase I
mark(s)
x = 2 * PW; cx, cy = x + PW / 2, Y + 92
s.add(cell(cx, cy, 64, 72))
s.add(line(cx, cy - 66, cx, cy + 66, "#0b5d6b", 1, dash="3 3"))
pts = [(cx - 10, cy - 30), (cx - 10, cy + 30), (cx + 10, cy - 30), (cx + 10, cy + 30)]
s.add(spindle(cx - 58, cy, [(cx - 14, cy - 30), (cx - 14, cy + 30), (cx - 30, cy - 55), (cx - 30, cy + 55)]))
s.add(spindle(cx + 58, cy, [(cx + 14, cy - 30), (cx + 14, cy + 30), (cx + 30, cy - 55), (cx + 30, cy + 55)]))
s.add(chromosome(cx - 9, cy - 30, LL, MOM, w=W, segs=mL)); s.add(chromosome(cx + 9, cy - 30, LL, DAD, w=W, segs=pL))
s.add(chromosome(cx - 9, cy + 34, LS, DAD2, w=W)); s.add(chromosome(cx + 9, cy + 34, LS, MOM2, w=W))
s.add(centrosome(cx - 58, cy)); s.add(centrosome(cx + 58, cy))
s.add(text(cx, Y + 14, "metaphase plate", 8.5, 600, "#0b5d6b"))
panel(s, x, Y, PW, PH, "Metaphase I", ["PAIRS of homologs line up;", "orientation is random"])
# Anaphase I
mark(s)
x = 3 * PW; cx, cy = x + PW / 2, Y + 92
s.add(cell(cx, cy, 68, 70))
s.add(spindle(cx - 60, cy, [(cx - 32, cy - 24), (cx - 32, cy + 30)])); s.add(spindle(cx + 60, cy, [(cx + 32, cy - 24), (cx + 32, cy + 30)]))
s.add(chromosome(cx - 32, cy - 26, LL, MOM, w=W, segs=mL)); s.add(chromosome(cx - 32, cy + 32, LS, DAD2, w=W))
s.add(chromosome(cx + 32, cy - 26, LL, DAD, w=W, segs=pL)); s.add(chromosome(cx + 32, cy + 32, LS, MOM2, w=W))
s.add(arrow(cx - 8, cy, cx - 20, cy, 1.6)); s.add(arrow(cx + 8, cy, cx + 20, cy, 1.6))
s.add(centrosome(cx - 60, cy)); s.add(centrosome(cx + 60, cy))
panel(s, x, Y, PW, PH, "Anaphase I", ["Homologs separate; sister", "chromatids stay together"])
# Telophase I
mark(s)
x = 4 * PW; cx, cy = x + PW / 2, Y + 92
for sx, (a, b) in ((-34, ((MOM, mL), (DAD2, (None, None)))), (34, ((DAD, pL), (MOM2, (None, None))))):
    s.add(cell(cx + sx, cy, 32, 58))
    s.add(chromosome(cx + sx, cy - 20, LL, a[0], w=W, segs=a[1])); s.add(chromosome(cx + sx, cy + 30, LS, b[0], w=W, segs=b[1]))
s.add(text(cx, Y + 14, "n = 2 (each cell)", 9.5, 700, "#555"))
panel(s, x, Y, PW, PH, "Telophase I", ["+ cytokinesis: 2 haploid", "cells; chromatids still paired"])

# ---------- Meiosis II ----------
Y2 = 280
s.add(text(10, Y2 - 8, "MEIOSIS II — sister chromatids separate (n → n; like mitosis)", 13, 800, "#7a3d9a", "start"))
PW2 = 190
def two_cells(s, cx, cy, draw):
    for i, sx in enumerate((-46, 46)):
        draw(s, cx + sx, cy, i)
left = [(MOM, mL), (DAD2, (None, None))]; right = [(DAD, pL), (MOM2, (None, None))]
# Prophase II
mark(s)
x = 0; cx, cy = x + PW2 / 2, Y2 + 88
def pro2(s, X, cy, i):
    c = left if i == 0 else right
    s.add(cell(X, cy, 40, 58)); s.add(centrosome(X, cy - 50)); s.add(centrosome(X, cy + 50))
    s.add(chromosome(X - 10, cy - 8, LL, c[0][0], ang=-20, w=W, segs=c[0][1])); s.add(chromosome(X + 14, cy + 20, LS, c[1][0], ang=30, w=W))
two_cells(s, cx, cy, pro2); panel(s, x, Y2, PW2, 232, "Prophase II", ["New spindle forms in", "each haploid cell"])
# Metaphase II
mark(s)
x = PW2; cx, cy = x + PW2 / 2, Y2 + 88
def met2(s, X, cy, i):
    c = left if i == 0 else right
    s.add(cell(X, cy, 40, 60)); s.add(line(X - 34, cy, X + 34, cy, "#7a3d9a", 1, dash="3 3"))
    s.add(spindle(X, cy - 54, [(X - 18, cy - 4), (X + 18, cy - 4)])); s.add(spindle(X, cy + 54, [(X - 18, cy + 4), (X + 18, cy + 4)]))
    s.add(chromosome(X - 18, cy, LL, c[0][0], ang=90, w=W, segs=c[0][1])); s.add(chromosome(X + 18, cy, LS, c[1][0], ang=90, w=W))
    s.add(centrosome(X, cy - 54)); s.add(centrosome(X, cy + 54))
two_cells(s, cx, cy, met2); panel(s, x, Y2, PW2, 232, "Metaphase II", ["Chromosomes line up", "SINGLE FILE"])
# Anaphase II
mark(s)
x = 2 * PW2; cx, cy = x + PW2 / 2, Y2 + 88
def ana2(s, X, cy, i):
    c = left if i == 0 else right
    s.add(cell(X, cy, 40, 64))
    for k, dy in enumerate((-22, 22)):
        sg = c[0][1][k]
        s.add(chromosome(X - 14, cy + dy, LL * 0.8, c[0][0], ang=90, rep=False, w=W, segs=(sg, None)))
        s.add(chromosome(X + 20, cy + dy, LS * 0.8, c[1][0], ang=90, rep=False, w=W))
    s.add(arrow(X + 34, cy - 4, X + 34, cy - 16, 1.3)); s.add(arrow(X + 34, cy + 4, X + 34, cy + 16, 1.3))
two_cells(s, cx, cy, ana2); panel(s, x, Y2, PW2, 232, "Anaphase II", ["Sister chromatids separate", "→ now individual chromosomes"])
# Telophase II
mark(s)
x = 3 * PW2; cx, cy = x + PW2 / 2, Y2 + 88
k = 0
for c in (left, right):
    for j in range(2):
        X = x + 26 + k * 46; k += 1
        s.add(cell(X, cy, 20, 30))
        sg = c[0][1][j]
        s.add(chromosome(X - 5, cy - 6, LL * 0.62, c[0][0], rep=False, w=6.5, segs=(sg, None)))
        s.add(chromosome(X + 7, cy + 10, LS * 0.62, c[1][0], rep=False, w=6.5))
s.add(text(cx, cy + 48, "4 genetically different", 9.5, 700, "#7a3d9a")); s.add(text(cx, cy + 60, "haploid cells (n = 2)", 9.5, 700, "#7a3d9a"))
panel(s, x, Y2, PW2, 232, "Telophase II", ["+ cytokinesis → gametes", "(after maturation)"])
s.save(OUT + "d2_meiosis_stages.svg")
print("ok")
