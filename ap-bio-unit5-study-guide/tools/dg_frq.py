import sys; sys.path.insert(0, ".")
from svglib import *
OUT = "../img/dg/"
# blank graph grid for students
s = SVG(520, 360, "#fff")
for i in range(0, 21):
    x = 40 + i * 23; s.add(line(x, 20, x, 320, "#c8d3d8" if i % 5 else "#9fb0b8", 0.7))
for j in range(0, 14):
    y = 20 + j * 23; s.add(line(40, y, 500, y, "#c8d3d8" if j % 5 else "#9fb0b8", 0.7))
s.save(OUT + "grid.svg")

# FRQ cell: metaphase I, 2n = 6 with alleles
s = SVG(420, 300, "#fff")
s.add(cell(210, 150, 150, 120))
s.add(line(210, 40, 210, 260, "#0b5d6b", 1, dash="4 3"))
data = [(-80, 70, MOM, DAD, "A", "a"), (0, 56, DAD2, MOM2, "b", "B"), (78, 46, "#e6a23c", "#7cb342", "D", "d")]
for dy, L, c1, c2, a1, a2 in data:
    y = 150 + dy * 0.9
    s.add(chromosome(210 - 12, y + (0 if dy else 0), L, c1, ang=90, w=9, alleles=[(0.75, a1)], lab_side=-1, lab_size=13))
for dy, L, c1, c2, a1, a2 in data:
    pass
s.items = s.items[:-0] if False else s.items
# lay out pairs side by side across a vertical plate: homologs face opposite poles
s = SVG(420, 300, "#fff")
s.add(cell(210, 150, 150, 125))
s.add(line(210, 30, 210, 270, "#0b5d6b", 1, dash="4 3"))
s.add(centrosome(70, 150)); s.add(centrosome(350, 150))
rows = [(80, 70, MOM, DAD, "A", "a"), (150, 54, DAD2, MOM2, "b", "B"), (215, 40, "#e6a23c", "#7cb342", "D", "d")]
for y, L, c1, c2, a1, a2 in rows:
    s.add(spindle(70, 150, [(196, y)])); s.add(spindle(350, 150, [(224, y)]))
    s.add(chromosome(200, y, L, c1, w=9, alleles=[(0.78, a1)], lab_side=-1, lab_size=13))
    s.add(chromosome(220, y, L, c2, w=9, alleles=[(0.78, a2)], lab_side=1, lab_size=13))
s.add(text(210, 292, "Figure 1. A dividing cell from an organism with 2n = 6", 11, 700, "#333"))
s.save(OUT + "frq_l1_cell.svg")
print("ok")

# FRQ L2 pedigree (autosomal dominant with unaffected child of two affected parents)
A = "#2d3a42"
def sq(x, y, f="#fff", r=12): return f'<rect x="{x-r}" y="{y-r}" width="{2*r}" height="{2*r}" fill="{f}" stroke="{INK}" stroke-width="1.6"/>'
def ci(x, y, f="#fff", r=12): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{INK}" stroke-width="1.6"/>'
def ped(s, people, lines, gens, ys):
    for (x, y, sx, aff, lab) in people:
        s.add(sq(x, y, A if aff else "#fff") if sx == "m" else ci(x, y, A if aff else "#fff"))
        s.add(text(x, y + 28, lab, 10, 700, "#555"))
    for l in lines: s.add(line(*l, INK, 1.6))
    for g, y in zip(gens, ys): s.add(text(14, y + 5, g, 13, 900, "#888", "start"))
s = SVG(560, 300, "#fff")
P = [(180, 50, "m", True, "I-1"), (260, 50, "f", True, "I-2"),
     (90, 140, "f", False, "II-1"), (170, 140, "m", True, "II-2"), (250, 140, "f", False, "II-3"), (330, 140, "m", True, "II-4"), (410, 140, "f", False, "II-5"),
     (130, 230, "m", True, "III-1"), (210, 230, "f", False, "III-2"), (370, 230, "m", False, "III-3"), (450, 230, "f", True, "III-4")]
Lx = [(192, 50, 248, 50), (220, 50, 220, 95), (170, 95, 330, 95), (170, 95, 170, 128), (250, 95, 250, 128), (330, 95, 330, 128),
      (102, 140, 158, 140), (130, 140, 130, 185), (130, 185, 210, 185), (130, 185, 130, 218), (210, 185, 210, 218),
      (342, 140, 398, 140), (370, 140, 370, 185), (370, 185, 450, 185), (370, 185, 370, 218), (450, 185, 450, 218)]
ped(s, P, Lx, ["I", "II", "III"], [50, 140, 230])
s.add(text(280, 290, "Figure 1. Inheritance of a rare trait in a family (shaded = affected)", 11, 700, "#333"))
s.save(OUT + "frq_l2_pedigree.svg")
print("ok2")

# FRQ L3 pedigree (X-linked recessive)
s = SVG(560, 300, "#fff")
P = [(200, 50, "m", True, "I-1"), (280, 50, "f", False, "I-2"),
     (70, 140, "m", False, "II-1"), (150, 140, "f", False, "II-2"), (240, 140, "m", False, "II-3"), (330, 140, "f", False, "II-4"), (410, 140, "m", False, "II-5"),
     (70, 230, "m", True, "III-1"), (130, 230, "f", False, "III-2"), (190, 230, "m", False, "III-3"),
     (340, 230, "m", True, "III-4"), (400, 230, "f", False, "III-5"), (460, 230, "m", False, "III-6")]
Lx = [(212, 50, 268, 50), (240, 50, 240, 95), (150, 95, 330, 95), (150, 95, 150, 128), (240, 95, 240, 128), (330, 95, 330, 128),
      (82, 140, 138, 140), (110, 140, 110, 185), (70, 185, 190, 185), (70, 185, 70, 218), (130, 185, 130, 218), (190, 185, 190, 218),
      (342, 140, 398, 140), (370, 140, 370, 185), (340, 185, 460, 185), (340, 185, 340, 218), (400, 185, 400, 218), (460, 185, 460, 218)]
ped(s, P, Lx, ["I", "II", "III"], [50, 140, 230])
s.add(text(280, 290, "Figure 1. Inheritance of a rare trait in a family (shaded = affected)", 11, 700, "#333"))
s.save(OUT + "frq_l3_pedigree.svg")
print("ok3")

# FRQ L4 model: seasonal coat pathway
s = SVG(700, 250, "#fff")
steps = [("Short autumn", "day length"), ("Pineal gland:", "melatonin ↑"), ("Receptor on", "pituitary cells"), ("Prolactin", "secretion ↓"), ("Pigment genes in", "follicle: OFF")]
for i, (a, b) in enumerate(steps):
    x = 20 + i * 136
    s.add(box(x, 60, 118, 66, "#e3f1f3", "#0b5d6b", 8, 1.6))
    s.add(ctext(x + 59, 88, [a, b], 11.5, 800, INK))
    s.add(text(x + 59, 50, f"Step {i+1}", 10, 800, "#0b5d6b"))
    if i < 4: s.add(arrow(x + 120, 93, x + 134, 93, 2))
s.add(arrow(632, 128, 632, 168, 2))
s.add(box(470, 170, 220, 46, "#fff6e6", "#c98a2c", 8, 1.6))
s.add(ctext(580, 190, ["New hairs grow in WHITE"], 12, 900, INK))
s.add(text(350, 240, "Figure 1. Simplified model of the seasonal coat-colour change in an arctic mammal", 11, 700, "#333"))
s.save(OUT + "frq_l4_pathway.svg")
print("ok4")

# FRQ L5 model: four gametes from one meiosis (2n = 6)
s = SVG(700, 230, "#fff")
sets = [[("L", MOM), ("M", DAD), ("M", MOM), ("S", MOM)], [("L", MOM), ("M", DAD), ("M", MOM), ("S", MOM)], [("L", DAD), ("S", DAD)], [("L", DAD), ("S", DAD)]]
size = {"L": 54, "M": 40, "S": 26}
for i, chs in enumerate(sets):
    cx = 95 + i * 170
    s.add(cell(cx, 105, 62, 62))
    n = len(chs)
    for k, (z, c) in enumerate(chs):
        s.add(chromosome(cx + (k - (n - 1) / 2) * 22, 105, size[z], c, rep=False, w=9))
    s.add(text(cx, 192, f"Gamete {'ABCD'[i]}", 12, 900))
s.add(text(350, 222, "Figure 1. The four gametes produced by one meiotic division of a cell with 2n = 6 (long, medium and short chromosome pairs)", 10.5, 700, "#333"))
s.save(OUT + "frq_l5_gametes.svg")
print("ok5")
