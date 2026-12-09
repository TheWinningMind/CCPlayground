import sys; sys.path.insert(0, ".")
from svglib import *
OUT = "../img/dg/"
TEAL = "#0b5d6b"; PUR = "#7a3d9a"

# ---------- D3: mitosis vs meiosis ----------
s = SVG(780, 470, "#fff")
LL, LS, W = 46, 26, 7
def parent(cx, cy):
    s.add(cell(cx, cy, 46, 52, True))
    s.add(chromosome(cx - 18, cy - 10, LL, MOM, w=W)); s.add(chromosome(cx + 2, cy - 10, LL, DAD, w=W))
    s.add(chromosome(cx - 14, cy + 28, LS, MOM2, w=W, ang=70)); s.add(chromosome(cx + 20, cy + 22, LS, DAD2, w=W, ang=-60))
def small(cx, cy, chrs, rx=26, ry=34):
    s.add(cell(cx, cy, rx, ry))
    n = len(chrs); sp = 13
    for i, (col, L, rep) in enumerate(chrs):
        s.add(chromosome(cx - (n - 1) * sp / 2 + i * sp, cy, L, col, rep=rep, w=6))
s.add(box(8, 8, 375, 455, "#f4fafb", "#bfe0e5", 8)); s.add(box(397, 8, 375, 455, "#f7f2fb", "#dccbea", 8))
s.add(text(195, 34, "MITOSIS", 16, 900, TEAL)); s.add(text(585, 34, "MEIOSIS", 16, 900, PUR))
s.add(text(195, 52, "one division • somatic (body) cells", 10, 600, "#445")); s.add(text(585, 52, "two divisions • germ cells → gametes", 10, 600, "#445"))
for cx in (195, 585): parent(cx, 125); s.add(text(cx + 64, 120, "2n = 4", 10, 800, "#555", "start")); s.add(text(cx + 64, 134, "replicated", 9, 500, "#555", "start"))
# mitosis metaphase
cx, cy = 195, 262
s.add(cell(cx, cy, 96, 46)); s.add(line(cx - 90, cy, cx + 90, cy, TEAL, 1, dash="3 3"))
for xo, c, L in ((-62, MOM, LL), (-12, DAD, LL), (30, MOM2, LS), (62, DAD2, LS)):
    s.add(chromosome(cx + xo, cy, L, c, ang=90, w=W))
s.add(centrosome(cx, cy - 40)); s.add(centrosome(cx, cy + 40))
s.add(arrow(195, 182, 195, 214, 2)); s.add(text(205, 202, "metaphase", 9.5, 600, "#333", "start"))
s.add(ctext(195, 318, ["Chromosomes line up SINGLE FILE;", "sister chromatids separate"], 10, 700, TEAL))
s.add(arrow(160, 340, 120, 368, 2)); s.add(arrow(230, 340, 270, 368, 2))
for cx in (110, 280): small(cx, 400, [(MOM, LL * .8, False), (DAD, LL * .8, False), (MOM2, LS * .8, False), (DAD2, LS * .8, False)], 36, 34)
s.add(ctext(195, 450, ["2 cells, 2n, genetically IDENTICAL to parent"], 10.5, 800, TEAL))
# meiosis metaphase I
cx, cy = 585, 262
s.add(cell(cx, cy, 96, 46)); s.add(line(cx - 90, cy, cx + 90, cy, PUR, 1, dash="3 3"))
s.add(chromosome(cx - 30, cy - 9, LL, MOM, ang=90, w=W)); s.add(chromosome(cx - 30, cy + 9, LL, DAD, ang=90, w=W))
s.add(chromosome(cx + 40, cy - 9, LS, DAD2, ang=90, w=W)); s.add(chromosome(cx + 40, cy + 9, LS, MOM2, ang=90, w=W))
s.add(centrosome(cx, cy - 40)); s.add(centrosome(cx, cy + 40))
s.add(arrow(585, 182, 585, 214, 2)); s.add(text(595, 202, "metaphase I", 9.5, 600, "#333", "start"))
s.add(ctext(585, 318, ["HOMOLOGOUS PAIRS line up; homologs", "separate (I), then sister chromatids (II)"], 10, 700, PUR))
for i, (chrs) in enumerate(([(MOM, LL * .7, False), (DAD2, LS * .7, False)], [(MOM, LL * .7, False), (DAD2, LS * .7, False)],
                            [(DAD, LL * .7, False), (MOM2, LS * .7, False)], [(DAD, LL * .7, False), (MOM2, LS * .7, False)])):
    small(450 + i * 90, 400, chrs, 24, 30)
s.add(arrow(585, 340, 585, 362, 2))
s.add(ctext(585, 450, ["4 cells, n, genetically DIFFERENT"], 10.5, 800, PUR))
s.save(OUT + "d3_mitosis_vs_meiosis.svg")

# ---------- D4: human life cycle ----------
s = SVG(640, 330, "#fff")
s.add(f'<rect x="0" y="0" width="640" height="150" fill="#eef4fb"/><rect x="0" y="150" width="640" height="180" fill="#fbeef3"/>')
s.add(text(14, 22, "HAPLOID (n = 23)", 12, 900, DAD, "start")); s.add(text(14, 316, "DIPLOID (2n = 46)", 12, 900, MOM, "start"))
s.add(line(0, 150, 640, 150, "#666", 1.2, dash="6 4"))
s.add('<ellipse cx="215" cy="78" rx="34" ry="34" fill="#ffe7c2" stroke="#c98a2c" stroke-width="2"/>')
s.add(text(215, 75, "Egg", 11, 800)); s.add(text(215, 89, "n = 23", 9.5, 600, "#555"))
s.add('<ellipse cx="315" cy="70" rx="13" ry="9" fill="#d9e6fb" stroke="#2f6fd1" stroke-width="2"/><path d="M328 70 q12 -8 22 0 t22 0 t20 0" fill="none" stroke="#2f6fd1" stroke-width="2"/>')
s.add(text(330, 98, "Sperm (n = 23)", 11, 800))
s.add(arrow(230, 114, 255, 200, 2)); s.add(arrow(318, 108, 280, 200, 2))
s.add(text(130, 190, "FERTILIZATION", 11.5, 900, TEAL)); s.add(text(130, 204, "n + n = 2n", 10, 700, "#555"))
s.add('<circle cx="265" cy="232" r="28" fill="#fff" stroke="#0b5d6b" stroke-width="2.4"/>')
s.add(text(265, 229, "Zygote", 10, 800)); s.add(text(265, 242, "2n = 46", 9, 600, "#555"))
s.add(arrow(296, 234, 448, 234, 2)); s.add(text(372, 225, "MITOSIS", 11, 900, TEAL)); s.add(text(372, 252, "growth & development", 9.5, 600, "#555"))
s.add('<circle cx="500" cy="234" r="48" fill="#fff" stroke="#c2185b" stroke-width="2"/>')
s.add(ctext(500, 224, ["Multicellular", "adult (2n)", "≈ 37 trillion cells"], 9.5, 700))
s.add(f'<path d="M500,186 C500,120 470,72 385,70" fill="none" stroke="{INK}" stroke-width="2" marker-end="url(#ar)"/>')
s.add(ctext(560, 110, ["MEIOSIS", "in ovaries", "and testes"], 10.5, 900, PUR))
s.add(ctext(85, 60, ["Gametes are the ONLY", "haploid human cells;", "meiosis keeps the", "chromosome number", "constant each generation"], 9.5, 600, "#333"))
s.save(OUT + "d4_life_cycle.svg")

# ---------- D5: DNA content graph ----------
s = SVG(640, 300, "#fff")
X0, Y0, XW, YH = 70, 250, 540, 200
s.add(line(X0, Y0, X0 + XW + 10, Y0, INK, 1.6, True)); s.add(line(X0, Y0, X0, Y0 - YH - 15, INK, 1.6, True))
for v in (1, 2, 3, 4):
    y = Y0 - v * 46
    s.add(line(X0 - 5, y, X0, y)); s.add(text(X0 - 9, y + 4, f"{v}x", 10, 600, INK, "end")); s.add(line(X0, y, X0 + XW, y, "#e2e7ea", 0.8))
s.add(f'<text transform="translate(22 150) rotate(-90)" font-size="11" font-weight="700" text-anchor="middle" fill="{INK}">DNA content per cell (relative)</text>')
s.add(text(X0 + XW / 2, Y0 + 40, "Time", 11, 700))
segs = [("G1", 0, 70, 2), ("S", 70, 130, None), ("G2", 130, 180, 4), ("Meiosis I", 180, 330, 4), ("Meiosis II", 330, 480, 2), ("Gametes", 480, 540, 1)]
pts = f"M{X0},{Y0-92} L{X0+70},{Y0-92} L{X0+130},{Y0-184} L{X0+330},{Y0-184} L{X0+330},{Y0-92} L{X0+480},{Y0-92} L{X0+480},{Y0-46} L{X0+540},{Y0-46}"
s.add(f'<path d="{pts}" fill="none" stroke="{TEAL}" stroke-width="3.2"/>')
for name, a, b, _ in segs:
    s.add(text(X0 + (a + b) / 2, Y0 + 16, name, 9.5, 700, "#445"))
    s.add(line(X0 + b, Y0, X0 + b, Y0 + 5, INK, 1))
s.add(ctext(X0 + 60, Y0 - 205, ["Replication", "doubles DNA"], 9.5, 700, TEAL))
s.add(ctext(X0 + 255, Y0 - 160, ["End of meiosis I: homologs", "separate → DNA halves"], 9.5, 700, PUR))
s.add(ctext(X0 + 420, Y0 - 120, ["End of meiosis II: sister", "chromatids separate → halves again"], 9.5, 700, PUR))
s.save(OUT + "d5_dna_content.svg")

# ---------- D6: crossing over ----------
s = SVG(780, 300, "#fff")
L, W = 150, 11
def pair(cx, segsM, segsP, labels=True, gap=1.5, sep=26):
    s.add(chromosome(cx - sep / 2 - 0.5, 140, L, MOM, w=W, gap=gap, cen=0.35, segs=segsM))
    s.add(chromosome(cx + sep / 2 + 0.5, 140, L, DAD, w=W, gap=gap, cen=0.35, segs=segsP))
def al(cx, frac, letters, sep=26, off=12.5):
    xs = [cx - sep / 2 - 0.5 - 6.25, cx - sep / 2 - 0.5 + 6.25, cx + sep / 2 + 0.5 - 6.25, cx + sep / 2 + 0.5 + 6.25]
    y = 140 - L / 2 + frac * L
    for x, t in zip(xs, letters):
        s.add(f'<rect x="{x-5.5}" y="{y-1.6}" width="11" height="3.2" fill="#fff"/>')
    return y
# panel 1: synapsis
cx = 120
pair(cx, (None, None), (None, None), sep=24)
yA = al(cx, 0.15, "AAaa", 24); yB = al(cx, 0.85, "BBbb", 24)
s.add(text(cx - 40, yA + 4, "A", 13, 800, MOM, "middle", True)); s.add(text(cx + 40, yA + 4, "a", 13, 800, DAD, "middle", True))
s.add(text(cx - 40, yB + 4, "B", 13, 800, MOM, "middle", True)); s.add(text(cx + 40, yB + 4, "b", 13, 800, DAD, "middle", True))
s.add(text(cx, 22, "1. Synapsis (prophase I)", 12, 800, TEAL)); s.add(ctext(cx, 245, ["Homologs pair gene-by-gene", "forming a tetrad"], 10, 600, "#445"))
s.add(arrow(195, 140, 245, 140, 2.4))
# panel 2: chiasma - draw crossing inner chromatids
cx = 320
s.add(chromatid(cx - 19, 140, L, MOM, w=W)); s.add(chromatid(cx + 19, 140, L, DAD, w=W))
s.add(f'<path d="M{cx-6.5},{140-L/2+5} L{cx-6.5},{140+L*0.18} C{cx-6.5},{140+L*0.3} {cx+6.5},{140+L*0.3} {cx+6.5},{140+L*0.42}" fill="none" stroke="{MOM}" stroke-width="{W}" stroke-linecap="round"/>')
s.add(f'<path d="M{cx+6.5},{140-L/2+5} L{cx+6.5},{140+L*0.18} C{cx+6.5},{140+L*0.3} {cx-6.5},{140+L*0.3} {cx-6.5},{140+L*0.42}" fill="none" stroke="{DAD}" stroke-width="{W}" stroke-linecap="round"/>')
s.add(f'<ellipse cx="{cx-12.5}" cy="{140-L/2+0.35*L}" rx="6" ry="4.6" fill="{INK}"/><ellipse cx="{cx+12.5}" cy="{140-L/2+0.35*L}" rx="6" ry="4.6" fill="{INK}"/>')
s.add(f'<circle cx="{cx}" cy="{140+L*0.3}" r="13" fill="none" stroke="#e08a00" stroke-width="2"/>')
s.add(leader(cx + 75, 210, cx + 12, 140 + L * 0.3 + 6, "Chiasma", 11, "start"))
s.add(leader(cx - 60, 60, cx - 22, 72, "Non-sister", 10.5)); s.add(text(cx - 63, 74, "chromatids", 10.5, 700, INK, "end"))
s.add(line(cx - 60, 60, cx + 4, 72, "#333", .9))
s.add(text(cx, 22, "2. Crossing over", 12, 800, TEAL)); s.add(ctext(cx, 245, ["Non-sister chromatids break and", "exchange matching segments"], 10, 600, "#445"))
s.add(arrow(400, 140, 450, 140, 2.4))
# panel 3: result
cx = 560
segM = (None, [(0.6, 1, DAD)]); segP = ([(0.6, 1, MOM)], None)
pair(cx, segM, segP, sep=34)
yA = al(cx, 0.15, "xxxx", 34); yB = al(cx, 0.85, "xxxx", 34)
xs = [cx - 17.5 - 6.25, cx - 17.5 + 6.25, cx + 17.5 - 6.25, cx + 17.5 + 6.25]
for x, a, b in zip(xs, "AAaa", "BbBb"):
    pass
labels = [("A", "B", MOM, "Parental"), ("A", "b", MOM, "Recombinant"), ("a", "B", DAD, "Recombinant"), ("a", "b", DAD, "Parental")]
lx = [cx - 75, cx - 25, cx + 25, cx + 75]
for i, (a, b, col, kind) in enumerate(labels):
    s.add(line(lx[i], 228, xs[i], 140 + L / 2 - 2, "#888", .8))
    s.add(text(lx[i], 244, f"{a}{b}", 13, 800, "#e08a00" if kind == "Recombinant" else INK, "middle", True))
s.add(text(cx - 75, 268, "Parental: AB, ab", 10, 800, "#555").replace("268","266")); s.add(text(cx + 75, 268, "Recombinant: Ab, aB", 10, 800, "#e08a00"))
s.add(text(cx - 34, 140 - L / 2 + 0.15 * L + 4, "A", 12, 800, MOM, "middle", True)); s.add(text(cx + 34, 140 - L / 2 + 0.15 * L + 4, "a", 12, 800, DAD, "middle", True))
s.add(text(cx, 22, "3. Recombinant chromatids", 12, 800, TEAL))
s.add(text(cx, 292, "Each gamete gets ONE of these four chromatids", 10, 700, "#445"))
s.add(text(cx - 34, 140 - L / 2 + 0.85 * L + 4, "B", 12, 800, MOM, "middle", True)); s.add(text(cx + 34, 140 - L / 2 + 0.85 * L + 4, "b", 12, 800, DAD, "middle", True))
s.add(leader(cx + 70, 112, cx + 12, 155, "Crossover point", 10, "start"))
s.save(OUT + "d6_crossing_over.svg")

# ---------- D7: independent assortment ----------
s = SVG(780, 400, "#fff")
LL, LS, W = 60, 36, 8
def meta(cx, cy, flip):
    s.add(cell(cx, cy, 58, 66))
    s.add(line(cx, cy - 60, cx, cy + 60, TEAL, 1, dash="3 3"))
    s.add(chromosome(cx - 9, cy - 26, LL, MOM, w=W, alleles=[(0.75, "R")], lab_side=-1, lab_size=12))
    s.add(chromosome(cx + 9, cy - 26, LL, DAD, w=W, alleles=[(0.75, "r")], lab_side=1, lab_size=12))
    a, b = ((MOM2, "Y"), (DAD2, "y")) if not flip else ((DAD2, "y"), (MOM2, "Y"))
    s.add(chromosome(cx - 9, cy + 34, LS, a[0], w=W, alleles=[(0.7, a[1])], lab_side=-1, lab_size=12))
    s.add(chromosome(cx + 9, cy + 34, LS, b[0], w=W, alleles=[(0.7, b[1])], lab_side=1, lab_size=12))
def gamete(cx, cy, chs, lab):
    s.add(f'<circle cx="{cx}" cy="{cy}" r="27" fill="#fff6e6" stroke="#c98a2c" stroke-width="1.6"/>')
    s.add(chromosome(cx - 7, cy - 2, 34, chs[0], rep=False, w=6.5)); s.add(chromosome(cx + 8, cy + 4, 20, chs[1], rep=False, w=6.5))
    s.add(text(cx, cy + 44, lab, 13, 800, INK, "middle", True))
s.add(text(390, 20, "Parent cell genotype RrYy (genes on different, nonhomologous chromosomes)", 12, 800, TEAL))
for i, (cx, flip, name) in enumerate(((195, False, "Arrangement 1"), (585, True, "Arrangement 2"))):
    s.add(text(cx, 46, name + "  (probability ½)", 11.5, 800, PUR))
    meta(cx, 130, flip)
    s.add(arrow(cx - 30, 205, cx - 80, 245, 2)); s.add(arrow(cx + 30, 205, cx + 80, 245, 2))
    if not flip:
        gamete(cx - 95, 285, (MOM, MOM2), "RY"); gamete(cx + 95, 285, (DAD, DAD2), "ry")
    else:
        gamete(cx - 95, 285, (MOM, DAD2), "Ry"); gamete(cx + 95, 285, (DAD, MOM2), "rY")
s.add(text(195, 224, "Meiosis I & II", 9.5, 600, "#555")); s.add(text(585, 224, "Meiosis I & II", 9.5, 600, "#555"))
s.add(box(150, 352, 480, 40, "#e3f1f3", "#bfe0e5", 6))
s.add(text(390, 377, "Gametes: ¼ RY : ¼ ry : ¼ Ry : ¼ rY   (2ⁿ combinations; n = 2 → 4)", 12.5, 800, TEAL))
s.add(line(390, 40, 390, 330, "#ccc", 1, dash="4 4")); s.add(text(390, 200, "OR", 13, 900, "#999"))
s.save(OUT + "d7_independent_assortment.svg")
print("ok")
