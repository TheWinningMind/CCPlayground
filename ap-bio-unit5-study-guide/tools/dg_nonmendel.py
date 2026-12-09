import sys, math; sys.path.insert(0, ".")
from svglib import *
from dg_mendel import flower, sq, ci
OUT = "../img/dg/"
TEAL = "#0b5d6b"; PUR = "#7a3d9a"
RED, PINK, WHITE = "#c0143c", "#f48fb1", "#ffffff"
def sup(base, s): return f'{base}<tspan baseline-shift="super" font-size="70%">{s}</tspan>'

# ---------- D14 incomplete dominance ----------
s = SVG(760, 300, "#fff")
s.add(text(20, 40, "P", 22, 900, TEAL, "start")); s.add(text(20, 150, "F1", 22, 900, TEAL, "start")); s.add(text(20, 255, "F2", 22, 900, TEAL, "start"))
s.add(flower(250, 40, RED, 18)); s.add(f'<text x="250" y="84" font-size="11.5" font-weight="800" text-anchor="middle">Red {sup("C","R")}{sup("C","R")}</text>')
s.add(text(380, 46, "×", 26, 800))
s.add(flower(510, 40, WHITE, 18)); s.add(f'<text x="510" y="84" font-size="11.5" font-weight="800" text-anchor="middle">White {sup("C","W")}{sup("C","W")}</text>')
s.add(arrow(380, 92, 380, 118, 2))
for i in range(5): s.add(flower(320 + i * 30, 145, PINK, 11))
s.add(f'<text x="380" y="180" font-size="12" font-weight="800" text-anchor="middle" fill="{PUR}">100% PINK {sup("C","R")}{sup("C","W")}: an intermediate phenotype</text>')
s.add(arrow(380, 188, 380, 212, 2)); s.add(text(392, 206, "F1 × F1", 10, 600, "#555", "start"))
cols = [RED, PINK, PINK, WHITE]
for i, c in enumerate(cols): s.add(flower(260 + i * 80, 240, c, 14))
s.add(text(380, 282, "1 red : 2 pink : 1 white   (phenotype ratio = genotype ratio)", 13, 900, TEAL))
s.save(OUT + "d14_incomplete.svg")

# ---------- D16 ABO red blood cells ----------
s = SVG(760, 240, "#fff")
types = [("Type A", "IᴬIᴬ or Iᴬi", "A"), ("Type B", "IᴮIᴮ or Iᴮi", "B"), ("Type AB", "IᴬIᴮ", "AB"), ("Type O", "ii", "")]
for k, (name, g, ant) in enumerate(types):
    cx = 95 + k * 190; cy = 95
    s.add(f'<circle cx="{cx}" cy="{cy}" r="52" fill="#e57373" stroke="#9a2a2a" stroke-width="2"/><circle cx="{cx}" cy="{cy}" r="26" fill="#ef9a9a"/>')
    n = 12
    for j in range(n):
        a = 2 * math.pi * j / n; x = cx + 58 * math.cos(a); y = cy + 58 * math.sin(a)
        kind = "A" if ant == "A" else "B" if ant == "B" else ("A" if j % 2 == 0 else "B") if ant == "AB" else None
        if kind == "A":
            s.add(f'<polygon points="{x},{y-7} {x-6},{y+5} {x+6},{y+5}" fill="#1565c0" transform="rotate({math.degrees(a)+90} {x} {y})"/>')
        elif kind == "B":
            s.add(f'<rect x="{x-5}" y="{y-5}" width="10" height="10" fill="#2e7d32" transform="rotate({math.degrees(a)+45} {x} {y})"/>')
    s.add(text(cx, 182, name, 13, 900, INK)); s.add(text(cx, 200, g, 11, 700, "#555"))
s.add(f'<polygon points="250,226 244,234 256,234" fill="#1565c0"/>'); s.add(text(262, 233, "A antigen", 10, 700, "#1565c0", "start"))
s.add(f'<rect x="400" y="225" width="9" height="9" fill="#2e7d32"/>'); s.add(text(414, 233, "B antigen", 10, 700, "#2e7d32", "start"))
s.save(OUT + "d16_abo.svg")

# ---------- D17 X and Y chromosomes ----------
s = SVG(760, 260, "#fff")
def xchrom(cx, cy, col, allele, L=150):
    s.add(chromosome(cx, cy, L, col, rep=False, w=16, cen=0.42, alleles=[(0.2, allele)], lab_side=1, lab_size=15))
def ychrom(cx, cy, col, L=70):
    s.add(chromosome(cx, cy - 40, L, col, rep=False, w=16, cen=0.3))
s.add(text(150, 22, "FEMALE (XX): two alleles", 13, 900, MOM))
xchrom(115, 120, MOM, "R"); xchrom(185, 120, MOM2, "r")
s.add(f'<text x="150" y="222" font-size="13" font-weight="800" text-anchor="middle">{sup("X","R")}{sup("X","r")} = carrier (normal)</text>')
s.add(text(520, 22, "MALE (XY): one allele (hemizygous)", 13, 900, DAD))
xchrom(485, 120, DAD, "r"); ychrom(560, 120, DAD2)
s.add(text(560, 135, "Y", 18, 900, DAD)); s.add(text(460, 205, "X", 18, 900, DAD))
s.add(f'<text x="520" y="222" font-size="13" font-weight="800" text-anchor="middle">{sup("X","r")}Y = affected</text>')
s.add(leader(390, 60, 477, 75, "Gene locus on X only", 11, "end"))
s.add(ctext(660, 120, ["No matching locus", "on the Y, so the", "single X allele is", "always expressed"], 10.5, 700, "#555"))
s.save(OUT + "d17_xy.svg")

# ---------- D18 linkage & mapping ----------
s = SVG(760, 350, "#fff")
s.add(text(380, 20, "Linked genes travel together unless crossing over separates them", 13, 900, TEAL))
L = 140
s.add(chromosome(90, 120, L, MOM, rep=False, w=12, cen=0.5, alleles=[(0.15, "A"), (0.85, "B")], lab_side=-1, lab_size=14))
s.add(chromosome(135, 120, L, DAD, rep=False, w=12, cen=0.5, alleles=[(0.15, "a"), (0.85, "b")], lab_side=1, lab_size=14))
s.add(text(112, 210, "Parent AaBb", 11, 800)); s.add(text(112, 225, "(AB / ab)", 10, 600, "#555"))
s.add(arrow(175, 120, 235, 120, 2)); s.add(text(205, 108, "meiosis", 9.5, 700, "#555"))
gam = [("A", "B", MOM, None, "Parental", 0), ("a", "b", DAD, None, "Parental", 1), ("A", "b", MOM, DAD, "Recombinant", 2), ("a", "B", DAD, MOM, "Recombinant", 3)]
for (x1, x2, c, c2, kind, i) in gam:
    cx = 270 + i * 68
    s.add(f'<circle cx="{cx}" cy="120" r="28" fill="#fff6e6" stroke="#c98a2c" stroke-width="1.4"/>')
    segs = [(0.55, 1, c2)] if c2 else None
    s.add(chromosome(cx - 4, 120, 44, c, rep=False, w=7, cen=0.5, segs=(segs, None), alleles=[(0.15, x1), (0.85, x2)], lab_side=1, lab_size=11))
    s.add(text(cx, 166, kind, 8.6, 800, "#e08a00" if kind == "Recombinant" else "#555"))
s.add(text(304, 184, "many", 10, 700, "#555")); s.add(text(440, 184, "few (crossing over)", 10, 700, "#e08a00"))
s.add(box(530, 70, 222, 110, "#e3f1f3", "#bfe0e5", 8))
s.add(ctext(641, 92, ["Recombination frequency", "= recombinants ÷ total × 100%", "", "1% RF = 1 map unit (cM)"], 11, 800, TEAL))
# map
y = 292
s.add(line(80, y, 680, y, INK, 6))
for name, x in (("A", 120), ("C", 300), ("B", 600)):
    s.add(line(x, y - 14, x, y + 14, INK, 2)); s.add(text(x, y - 20, name, 15, 900, PUR, "middle", True))
s.add(line(120, y + 28, 300, y + 28, "#555", 1)); s.add(text(210, y + 44, "9 map units", 11, 700))
s.add(line(300, y + 28, 600, y + 28, "#555", 1)); s.add(text(450, y + 44, "15 map units", 11, 700))
s.add(text(80, y - 30, "Linkage map:", 11, 800, INK, "start"))
s.save(OUT + "d18_linkage.svg")

# ---------- D19 polygenic histogram ----------
s = SVG(700, 320, "#fff")
X0, Y0 = 70, 260
counts = [1, 6, 15, 20, 15, 6, 1]
shades = ["#fdf2e9", "#f0d5b8", "#dcae84", "#c18a5b", "#9c6436", "#71431e", "#4a2a10"]
s.add(line(X0, Y0, X0 + 580, Y0, INK, 1.5)); s.add(line(X0, Y0, X0, 30, INK, 1.5))
for v in range(0, 25, 5):
    yy = Y0 - v * 10; s.add(line(X0 - 5, yy, X0, yy)); s.add(text(X0 - 9, yy + 4, str(v), 10, 600, INK, "end"))
for i, c in enumerate(counts):
    x = X0 + 20 + i * 80
    s.add(f'<rect x="{x}" y="{Y0 - c*10}" width="60" height="{c*10}" fill="{shades[i]}" stroke="#5d4037" stroke-width="1"/>')
    s.add(text(x + 30, Y0 - c * 10 - 6, f"{c}/64", 10.5, 800))
    s.add(text(x + 30, Y0 + 16, str(i), 11, 800))
pts = " ".join(f"{X0 + 50 + i*80/4:.1f},{Y0 - 200*math.exp(-((i/4-3)**2)/(2*1.22**2)):.1f}" for i in range(0, 25))
s.add(f'<polyline points="{pts}" fill="none" stroke="{TEAL}" stroke-width="2.5" stroke-dasharray="6 3"/>')
s.add(text(X0 + 290, Y0 + 36, "Number of dominant (pigment-adding) alleles in genotype (AaBbCc × AaBbCc)", 11, 700))
s.add(f'<text transform="translate(22 150) rotate(-90)" font-size="11" font-weight="700" text-anchor="middle">Offspring (out of 64)</text>')
s.save(OUT + "d19_polygenic.svg")

# ---------- D20 mitochondrial inheritance ----------
s = SVG(760, 250, "#fff")
s.add('<circle cx="110" cy="110" r="70" fill="#ffe7c2" stroke="#c98a2c" stroke-width="2"/>')
import random; random.seed(3)
for i in range(26):
    a = random.random() * 6.28; r = 20 + random.random() * 40
    x = 110 + r * math.cos(a); y = 110 + r * math.sin(a)
    s.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="7" ry="3.5" fill="#e67e22" stroke="#9c4a00" stroke-width=".6" transform="rotate({random.randint(0,180)} {x:.0f} {y:.0f})"/>')
s.add('<circle cx="110" cy="110" r="16" fill="#f3d9a4" stroke="#a88b5b"/>')
s.add(text(110, 200, "Egg: ~100,000+ mitochondria", 11, 800)); s.add(text(110, 215, "passed to the zygote", 10, 600, "#555"))
s.add('<ellipse cx="290" cy="110" rx="16" ry="11" fill="#d9e6fb" stroke="#2f6fd1" stroke-width="2"/><rect x="306" y="104" width="16" height="12" rx="3" fill="#e67e22"/><path d="M322 110 q14 -9 26 0 t26 0 t24 0" fill="none" stroke="#2f6fd1" stroke-width="2"/>')
s.add(text(310, 200, "Sperm: ~100 mitochondria in", 11, 800)); s.add(text(310, 215, "the midpiece, destroyed after entry", 10, 600, "#555"))
s.add(leader(360, 70, 314, 105, "midpiece mitochondria", 10, "start"))
# maternal pedigree
A = "#2d3a42"
P = [(500, 50, "m", False), (580, 50, "f", True), (460, 140, "f", True), (540, 140, "m", True), (620, 140, "m", True), (700, 140, "f", False), (430, 225, "m", True), (490, 225, "f", True), (660, 225, "m", False), (720, 225, "f", False)]
for x, y, sx, aff in P: s.add(sq(x, y, A if aff else "#fff", 11) if sx == "m" else ci(x, y, A if aff else "#fff", 11))
for l in [(511, 50, 569, 50), (540, 50, 540, 95), (460, 95, 620, 95), (460, 95, 460, 129), (540, 95, 540, 129), (620, 95, 620, 129),
          (631, 140, 689, 140), (660, 140, 660, 185), (660, 185, 720, 185), (660, 185, 660, 214), (720, 185, 720, 214)]:
    s.add(line(*l, INK, 1.5))
s.add(line(400, 140, 449, 140, INK, 1.5)); s.add(sq(400, 140, "#fff", 11))
s.add(line(425, 140, 425, 185, INK, 1.5)); s.add(line(430, 185, 490, 185, INK, 1.5)); s.add(line(425, 185, 490, 185, INK, 1.5)); s.add(line(430, 185, 430, 214, INK, 1.5)); s.add(line(490, 185, 490, 214, INK, 1.5))
s.add(text(560, 18, "Maternal inheritance pedigree", 11.5, 900, TEAL))
s.save(OUT + "d20_mito.svg")
print("ok")
