import sys, math; sys.path.insert(0, ".")
from svglib import *
from dg_env import axes
from dg_frq import ped, sq, ci
OUT = "../img/dg/"
TEAL = "#0b5d6b"; ORA = "#e08a00"; RED = "#c0143c"

def bars(s, fx, fy, data, w, col):
    for x, v in data:
        s.add(f'<rect x="{fx(x)-w/2:.1f}" y="{fy(v):.1f}" width="{w}" height="{fy(0)-fy(v):.1f}" fill="{col}" stroke="#333" stroke-width="1"/>')

# C2 Labrador F2 bar graph
s = SVG(600, 330, "#fff")
fx, fy = axes(s, 100, 260, 420, 210, "F₂ coat colour phenotype", "Number of puppies", (0, 2, 1), (0, 100, 20),
              lambda v: "", lambda v: f"{v:g}")
for x, nm in enumerate(["Black", "Chocolate", "Yellow"]): s.add(text(170 + x * 140, 279, nm, 11.5, 700))
for (x, v, c) in [(0, 92, "#2b2b2b"), (1, 27, "#6b3e1f"), (2, 41, "#e8c15a")]:
    bars(s, lambda t: fx(t) if False else 100 + 70 + t * 140, fy, [(x, v)], 70, c)
    s.add(text(170 + x * 140, fy(v) - 8, str(v), 12, 800))
s.add(text(300, 318, "Figure 1. Coat colour of 160 F₂ puppies from BbEe × BbEe matings", 11, 700, "#333"))
s.save(OUT + "frq_c2_labs.svg")

# C3 bearded dragon sex reversal
s = SVG(620, 340, "#fff")
fx, fy = axes(s, 100, 270, 420, 220, "Incubation temperature (°C)", "ZZ embryos developing as females (%)",
              (26, 38, 2), (0, 100, 20), lambda v: f"{v:g}", lambda v: f"{v:g}")
pts = [(28, 0, 0), (30, 0, 0), (32, 4, 5), (34, 28, 8), (36, 78, 9), (37, 96, 4)]
s.add(f'<polyline points="{" ".join(f"{fx(t):.1f},{fy(p):.1f}" for t, p, e in pts)}" fill="none" stroke="{RED}" stroke-width="2.5"/>')
for t, p, e in pts:
    if e:
        s.add(line(fx(t), fy(p - e), fx(t), fy(p + e), INK, 1.4)); s.add(line(fx(t) - 5, fy(p - e), fx(t) + 5, fy(p - e), INK, 1.4)); s.add(line(fx(t) - 5, fy(p + e), fx(t) + 5, fy(p + e), INK, 1.4))
    s.add(f'<circle cx="{fx(t):.1f}" cy="{fy(p):.1f}" r="5" fill="{RED}"/>')
s.add(text(310, 330, "Figure 1. Sex reversal of genetically male (ZZ) embryos; error bars = ±2SE", 11, 700, "#333"))
s.save(OUT + "frq_c3_dragon.svg")

# C4 CF pedigree
s = SVG(560, 300, "#fff")
A = "#2d3a42"
P = [(150, 50, "m", False, "I-1"), (230, 50, "f", False, "I-2"), (390, 50, "m", False, "I-3"), (470, 50, "f", False, "I-4"),
     (110, 140, "m", True, "II-1"), (190, 140, "f", False, "II-2"), (270, 140, "m", False, "II-3"), (430, 140, "f", False, "II-4"),
     (350, 230, "f", None, "III-1")]
for (x, y, sx, aff, lab) in P:
    if aff is None:
        s.add(f'<polygon points="{x},{y-14} {x+14},{y} {x},{y+14} {x-14},{y}" fill="#fff" stroke="{INK}" stroke-width="1.6"/>'); s.add(text(x, y + 5, "?", 13, 900))
    else:
        s.add(sq(x, y, A if aff else "#fff") if sx == "m" else ci(x, y, A if aff else "#fff"))
    s.add(text(x, y + 30, lab, 10, 700, "#555"))
for l in [(162, 50, 218, 50), (190, 50, 190, 95), (110, 95, 270, 95), (110, 95, 110, 128), (190, 95, 190, 128), (270, 95, 270, 128),
          (402, 50, 458, 50), (430, 50, 430, 128), (282, 140, 418, 140), (350, 140, 350, 216)]:
    s.add(line(*l, INK, 1.6))
for g, y in zip(["I", "II", "III"], [50, 140, 230]): s.add(text(14, y + 5, g, 13, 900, "#888", "start"))
s.add(text(280, 290, "Figure 1. A family with cystic fibrosis (shaded = affected; ◇ = expected child)", 11, 700, "#333"))
s.save(OUT + "frq_c4_cf.svg")

# C6 metaphase I cell with alleles
s = SVG(560, 300, "#fff")
s.add(cell(280, 145, 200, 115))
s.add(centrosome(95, 145)); s.add(centrosome(465, 145))
s.add(line(280, 50, 280, 240, "#9fb0b8", 1, dash="4 4"))
pairs = [(105, 70, "A", "a"), (185, 46, "B", "b")]
tg = []
for (y, L, a1, a2) in pairs:
    s.add(chromosome(280 - L / 2 - 5, y, L, MOM, ang=90, rep=True, w=9, alleles=[(0.3, a1)], lab_side=-1, lab_size=13))
    s.add(chromosome(280 + L / 2 + 5, y, L, DAD, ang=90, rep=True, w=9, alleles=[(0.7, a2)], lab_side=-1, lab_size=13))
    tg += [(280 - L / 2 - 5, y), (280 + L / 2 + 5, y)]
s.add(spindle(95, 145, [t for t in tg if t[0] < 280])); s.add(spindle(465, 145, [t for t in tg if t[0] > 280]))
s.add(text(280, 290, "Figure 1. A dividing cell from an animal with alleles A/a and B/b", 11, 700, "#333"))
s.save(OUT + "frq_c6_cell.svg")

# C7 DNA content histogram
s = SVG(620, 330, "#fff")
fx, fy = axes(s, 100, 260, 440, 210, "DNA content per nucleus (arbitrary units)", "Number of nuclei", (0, 5, 1), (0, 6000, 1000),
              lambda v: f"{v:g}", lambda v: f"{v:,.0f}")
def peak(mu, h, sd):
    return [(x / 20, h * math.exp(-((x / 20 - mu) ** 2) / (2 * sd ** 2))) for x in range(0, 101)]
tot = [(x, a + b + c) for (x, a), (_, b), (_, c) in zip(peak(1, 5200, 0.08), peak(2, 1700, 0.12), peak(4, 800, 0.18))]
s.add(f'<polygon points="{fx(0):.1f},{fy(0):.1f} ' + " ".join(f"{fx(x):.1f},{fy(v):.1f}" for x, v in tot) + f' {fx(5):.1f},{fy(0):.1f}" fill="#cfe8ec" stroke="{TEAL}" stroke-width="2"/>')
for x, lab in [(1, "Peak I"), (2, "Peak II"), (4, "Peak III")]:
    v = dict((round(a, 2), b) for a, b in tot)[x]
    s.add(text(fx(x), fy(v) - 8, lab, 11, 800, RED))
s.add(text(320, 320, "Figure 1. DNA content of 30,000 nuclei from a mouse testis", 11, 700, "#333"))
s.save(OUT + "frq_c7_flow.svg")

# C10 linkage map
s = SVG(620, 140, "#fff")
y = 70
s.add(line(60, y, 580, y, INK, 7))
for name, pos in [("P", 0), ("Q", 12), ("R", 20), ("S", 48)]:
    x = 70 + pos * 10.4
    s.add(line(x, y - 16, x, y + 16, INK, 2.2)); s.add(text(x, y - 24, name, 16, 900, "#7a3d9a", "middle", True))
    s.add(text(x, y + 34, f"{pos} cM", 11, 700))
s.add(text(310, 128, "Figure 1. Linkage map of four genes on one chromosome (map units from gene P)", 11, 700, "#333"))
s.save(OUT + "frq_c10_map.svg")

# C11 corn ear length histograms (P1, P2, F1, F2)
s = SVG(640, 420, "#fff")
rows = [("P₁", 6, 0.7, 60), ("P₂", 17, 0.8, 60), ("F₁", 12, 0.9, 60), ("F₂", 12, 2.4, 60)]
X0 = 90; W = 500
fx = lambda v: X0 + (v - 4) / (22 - 4) * W
for k, (lab, mu, sd, n) in enumerate(rows):
    base = 90 + k * 78
    s.add(text(40, base - 18, lab, 15, 900, TEAL))
    s.add(line(X0, base, X0 + W, base, INK, 1.3))
    for L in range(5, 22):
        f = math.exp(-((L - mu) ** 2) / (2 * sd ** 2)) / (sd * math.sqrt(2 * math.pi))
        h = f * 95
        if h > 0.8:
            s.add(f'<rect x="{fx(L)-12:.1f}" y="{base-h:.1f}" width="24" height="{h:.1f}" fill="#f6c46b" stroke="#8a5a12" stroke-width=".8"/>')
for L in range(5, 22, 2):
    s.add(line(fx(L), 324, fx(L), 329)); s.add(text(fx(L), 344, str(L), 11, 600))
s.add(text(X0 + W / 2, 366, "Ear length (cm)", 12, 800))
s.add(text(330, 400, "Figure 1. Distributions of ear length in two corn varieties (P₁, P₂) and their F₁ and F₂", 11, 700, "#333"))
s.save(OUT + "frq_c11_corn.svg")
print("ok")
