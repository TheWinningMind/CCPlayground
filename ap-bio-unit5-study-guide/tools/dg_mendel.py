import sys; sys.path.insert(0, ".")
from svglib import *
OUT = "../img/dg/"
TEAL = "#0b5d6b"; PUR = "#7a3d9a"; PURP = "#8e44ad"

def flower(cx, cy, col, r=14):
    out = []
    for a in (0, 72, 144, 216, 288):
        x, y = rot(cx, cy - r * 0.9, cx, cy, a)
        out.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r*0.62:.1f}" ry="{r*0.85:.1f}" fill="{col}" stroke="#555" stroke-width=".7" transform="rotate({a} {x:.1f} {y:.1f})"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{r*0.32}" fill="#f4d03f" stroke="#8a6d00" stroke-width=".6"/>')
    return "".join(out)
PF = "#8e44ad"; WF = "#ffffff"

# ---------- D8: gene vs alleles, individual vs population ----------
s = SVG(780, 330, "#fff")
s.add(box(6, 6, 300, 318, "#f4fafb", "#bfe0e5", 8))
s.add(text(156, 30, "ONE INDIVIDUAL (diploid)", 12.5, 900, TEAL))
s.add(chromosome(110, 150, 170, MOM, rep=False, w=13, cen=0.3, alleles=[(0.65, "A")], lab_side=-1, lab_size=15))
s.add(chromosome(200, 150, 170, DAD, rep=False, w=13, cen=0.3, alleles=[(0.65, "a")], lab_side=1, lab_size=15))
s.add(text(110, 250, "from mother", 10.5, 700, MOM)); s.add(text(200, 250, "from father", 10.5, 700, DAD))
s.add(leader(232, 112, 210, 174, "Gene locus", 10.5, "start"))
s.add(ctext(156, 280, ["Two alleles per gene, one on each", "homologous chromosome: genotype Aa"], 10.5, 700, INK))
s.add(box(318, 6, 456, 318, "#f7f2fb", "#dccbea", 8))
s.add(text(546, 30, "A POPULATION (gene pool)", 12.5, 900, PUR))
s.add(ctext(546, 50, ["This gene has FOUR alleles in the population:  C, c", "ch", ", c", "h", ", c"], 10, 600, "#333"))
inds = [("C", "c"), ("C", "C"), ("cch", "ch"), ("ch", "c"), ("C", "ch"), ("cch", "c"), ("c", "c"), ("C", "cch")]
cols = {"C": "#5d4037", "cch": "#9e9e9e", "ch": "#e0b080", "c": "#ffffff"}
lab = {"C": "C", "cch": "c<tspan baseline-shift='super' font-size='8'>ch</tspan>", "ch": "c<tspan baseline-shift='super' font-size='8'>h</tspan>", "c": "c"}
for i, (a, b) in enumerate(inds):
    x = 360 + (i % 4) * 105; y = 110 + (i // 4) * 110
    s.add(f'<circle cx="{x+20}" cy="{y}" r="36" fill="#fff" stroke="#c9b3e0" stroke-width="1.4"/>')
    for j, al in enumerate((a, b)):
        cx = x + 8 + j * 24
        s.add(f'<rect x="{cx-6}" y="{y-26}" width="12" height="44" rx="6" fill="{cols[al]}" stroke="#444" stroke-width=".9"/>')
        s.add(f'<text x="{cx}" y="{y+32}" font-size="11.5" font-weight="800" font-style="italic" text-anchor="middle" fill="{INK}">{lab[al]}</text>')
s.add(ctext(546, 292, ["Each individual still carries only TWO alleles;", "the variety of alleles is spread across the population."], 10.5, 700, PUR))
s.save(OUT + "d8_alleles_population.svg")

# fix the label line in D8 (rewrite with proper superscripts)
txt = open(OUT + "d8_alleles_population.svg").read()
txt = txt.replace('>This gene has FOUR alleles in the population:  C, c</text>',
    '>Rabbit coat-colour gene: FOUR alleles exist in the population</text>')
import re
txt = re.sub(r'<text[^>]*>ch</text><text[^>]*>, c</text><text[^>]*>h</text><text[^>]*>, c</text>',
    '<text x="546" y="65" font-size="10.5" font-weight="800" fill="#1d2b33" text-anchor="middle" font-style="italic">C (full colour) &gt; c<tspan baseline-shift="super" font-size="8">ch</tspan> (chinchilla) &gt; c<tspan baseline-shift="super" font-size="8">h</tspan> (Himalayan) &gt; c (albino)</text>', txt)
open(OUT + "d8_alleles_population.svg", "w").write(txt)

# ---------- D9: one allele from each parent ----------
s = SVG(760, 300, "#fff")
def parentpair(cx, y, c1, c2, a1, a2, title, col):
    s.add(text(cx, y - 70, title, 12, 900, col))
    s.add(chromosome(cx - 18, y, 100, c1, rep=False, w=11, cen=0.3, alleles=[(0.65, a1)], lab_side=-1, lab_size=14))
    s.add(chromosome(cx + 18, y, 100, c2, rep=False, w=11, cen=0.3, alleles=[(0.65, a2)], lab_side=1, lab_size=14))
parentpair(130, 105, MOM, MOM2, "A", "a", "Mother (Aa)", MOM)
parentpair(630, 105, DAD, DAD2, "A", "a", "Father (Aa)", DAD)
for (cx, c, a, col) in ((80, MOM, "A", MOM), (180, MOM2, "a", MOM), (580, DAD, "A", DAD), (680, DAD2, "a", DAD)):
    s.add(f'<circle cx="{cx}" cy="215" r="27" fill="#fff6e6" stroke="#c98a2c" stroke-width="1.5"/>')
    s.add(chromosome(cx, 215, 40, c, rep=False, w=8, cen=0.3, alleles=[(0.65, a)], lab_side=1, lab_size=12))
s.add(arrow(120, 165, 90, 186, 1.6)); s.add(arrow(140, 165, 170, 186, 1.6)); s.add(arrow(620, 165, 590, 186, 1.6)); s.add(arrow(640, 165, 670, 186, 1.6))
s.add(text(130, 262, "Eggs: ½ A, ½ a", 11, 800, MOM)); s.add(text(630, 262, "Sperm: ½ A, ½ a", 11, 800, DAD))
s.add(text(130, 280, "(meiosis separates the alleles)", 9.5, 600, "#555")); s.add(text(630, 280, "(meiosis separates the alleles)", 9.5, 600, "#555"))
s.add(arrow(215, 215, 330, 160, 2)); s.add(arrow(545, 215, 430, 160, 2))
s.add(text(380, 92, "FERTILIZATION", 11.5, 900, TEAL))
s.add(f'<circle cx="380" cy="160" r="44" fill="#fff" stroke="{TEAL}" stroke-width="2.2"/>')
s.add(chromosome(366, 160, 64, MOM2, rep=False, w=9, cen=0.3, alleles=[(0.65, "a")], lab_side=-1, lab_size=13))
s.add(chromosome(394, 160, 64, DAD, rep=False, w=9, cen=0.3, alleles=[(0.65, "A")], lab_side=1, lab_size=13))
s.add(text(380, 222, "Offspring: one allele from EACH parent", 11, 800, TEAL)); s.add(text(380, 238, "(this child happens to be Aa)", 10, 600, "#555"))
s.save(OUT + "d9_one_from_each_parent.svg")

# ---------- D10: Mendel's monohybrid experiment ----------
s = SVG(760, 330, "#fff")
s.add(text(20, 40, "P", 22, 900, TEAL, "start")); s.add(text(20, 58, "generation", 9, 600, "#555", "start"))
s.add(text(20, 160, "F1", 22, 900, TEAL, "start")); s.add(text(20, 178, "generation", 9, 600, "#555", "start"))
s.add(text(20, 270, "F2", 22, 900, TEAL, "start")); s.add(text(20, 288, "generation", 9, 600, "#555", "start"))
s.add(flower(250, 45, PF, 18)); s.add(text(250, 86, "Purple (PP)", 11, 800)); s.add(text(250, 100, "true-breeding", 9.5, 500, "#555"))
s.add(text(380, 52, "×", 26, 800)); s.add(text(380, 70, "cross-pollinate", 9, 600, "#555"))
s.add(flower(510, 45, WF, 18)); s.add(text(510, 86, "White (pp)", 11, 800)); s.add(text(510, 100, "true-breeding", 9.5, 500, "#555"))
s.add(arrow(380, 108, 380, 132, 2))
for i in range(5): s.add(flower(300 + i * 25, 158, PF, 10))
s.add(text(380, 192, "100% purple (Pp): white trait 'disappears'", 11, 800, PUR))
s.add(arrow(380, 200, 380, 222, 2)); s.add(text(392, 216, "self-pollinate F1 (Pp × Pp)", 9.5, 600, "#555", "start"))
for i in range(12): s.add(flower(170 + i * 37, 255, PF if i % 4 != 3 else WF, 12))
s.add(text(380, 292, "705 purple : 224 white  ≈  3 : 1", 13, 900, TEAL))
s.add(text(380, 312, "White reappears: the recessive allele was hidden, not lost.", 10.5, 700, PUR))
s.save(OUT + "d10_mendel_monohybrid.svg")

# ---------- D11: segregation & meiosis ----------
s = SVG(760, 250, "#fff")
s.add(text(380, 20, "Law of Segregation: the two alleles of a gene separate into different gametes (anaphase I)", 12, 800, TEAL))
s.add(cell(100, 130, 60, 70, True))
s.add(chromosome(86, 130, 90, MOM, w=9, alleles=[(0.68, "P")], lab_side=-1, lab_size=13)); s.add(chromosome(114, 130, 90, DAD, w=9, alleles=[(0.68, "p")], lab_side=1, lab_size=13))
s.add(text(100, 220, "Pp parent cell", 11, 800)); s.add(text(100, 234, "(replicated)", 9.5, 600, "#555"))
s.add(arrow(175, 130, 225, 130, 2)); s.add(text(200, 118, "Meiosis I", 9.5, 700, "#555"))
for y, c, a in ((80, MOM, "P"), (180, DAD, "p")):
    s.add(cell(270, y, 34, 42)); s.add(chromosome(270, y, 52, c, w=7, alleles=[(0.68, a)], lab_side=1, lab_size=12))
s.add(arrow(312, 80, 372, 62, 1.8)); s.add(arrow(312, 80, 372, 102, 1.8)); s.add(arrow(312, 180, 372, 160, 1.8)); s.add(arrow(312, 180, 372, 200, 1.8))
s.add(text(342, 132, "Meiosis II", 9.5, 700, "#555"))
for y, c, a in ((55, MOM, "P"), (105, MOM, "P"), (155, DAD, "p"), (205, DAD, "p")):
    s.add(f'<circle cx="400" cy="{y}" r="20" fill="#fff6e6" stroke="#c98a2c" stroke-width="1.4"/>')
    s.add(chromosome(396, y, 28, c, rep=False, w=6, alleles=[(0.68, a)], lab_side=1, lab_size=11))
s.add(box(450, 60, 300, 140, "#e3f1f3", "#bfe0e5", 8))
s.add(ctext(600, 88, ["Gametes: ½ carry P, ½ carry p", "", "Each gamete gets ONE allele per gene.", "Fertilization pairs one allele from", "each parent → offspring have two."], 11, 700, TEAL))
s.save(OUT + "d11_segregation.svg")

# ---------- D12: pedigree symbols & pedigrees ----------
def sq(x, y, fill="#fff", r=12, half=False, dot=False):
    o = f'<rect x="{x-r}" y="{y-r}" width="{2*r}" height="{2*r}" fill="{fill}" stroke="{INK}" stroke-width="1.6"/>'
    if half: o += f'<rect x="{x-r}" y="{y-r}" width="{r}" height="{2*r}" fill="{INK}"/>'
    if dot: o += f'<circle cx="{x}" cy="{y}" r="3.5" fill="{INK}"/>'
    return o
def ci(x, y, fill="#fff", r=12, half=False, dot=False):
    o = f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="1.6"/>'
    if half: o += f'<path d="M{x},{y-r} A{r},{r} 0 0,0 {x},{y+r} Z" fill="{INK}"/>'
    if dot: o += f'<circle cx="{x}" cy="{y}" r="3.5" fill="{INK}"/>'
    return o
A = "#2d3a42"
s = SVG(760, 140, "#fff")
items = [(sq(20, 40), 30, "Unaffected male"), (ci(20, 40), 30, "Unaffected female"), (sq(20, 40, A), 30, "Affected male"), (ci(20, 40, A), 30, "Affected female"),
         (sq(20, 40, half=True), 30, "Carrier (heterozygote)*"), (sq(14, 40, r=10) + line(24, 40, 44, 40, INK, 1.6) + ci(54, 40, r=10), 64, "Mating"),
         (line(30, 22, 30, 32, INK, 1.6) + line(12, 32, 48, 32, INK, 1.6) + line(12, 32, 12, 42, INK, 1.6) + line(48, 32, 48, 42, INK, 1.6) + sq(12, 52, r=9) + ci(48, 52, r=9), 60, "Offspring (sibship line)"),
         (text(22, 45, "I, II", 13, 900), 40, "Generation numbers")]
for i, (shape, wd, lab) in enumerate(items):
    x = (i % 4) * 190; y = (i // 4) * 62
    s.add(f'<g transform="translate({x+4},{y-8})">{shape}</g>')
    s.add(text(x + wd + 16, y + 36, lab, 10.5, 600, INK, "start"))
s.add(text(380, 132, "*Carrier symbols are optional: many AP pedigrees leave carriers unmarked.", 9.5, 600, "#666"))
s.save(OUT + "d12_pedigree_symbols.svg")

def family(s, ox, oy, data):
    """data: list of (gen, x, sex, status, label)  + lines provided separately"""
    pass

# Autosomal recessive pedigree
s = SVG(760, 320, "#fff")
def ped_ar(ox, title, people, lines, gens, sub):
    s.add(text(ox + 175, 18, title, 12.5, 900, TEAL))
    for (x, y, sx, st, lab) in people:
        X, Y = ox + x, y
        f = A if st == "a" else "#fff"
        s.add(sq(X, Y, f, 12) if sx == "m" else ci(X, Y, f, 12))
        if lab: s.add(text(X, Y + 28, lab, 9.5, 700, "#555"))
    for (x1, y1, x2, y2) in lines: s.add(line(ox + x1, y1, ox + x2, y2, INK, 1.6))
    for i, g in enumerate(gens): s.add(text(ox + 6, 60 + i * 90 + 5, g, 12, 900, "#888", "start"))
    s.add(ctext(ox + 175, 290, sub, 10, 700, PUR))
peopleAR = [(110, 60, "m", "u", "1"), (190, 60, "f", "u", "2"),
            (70, 150, "f", "u", "1"), (150, 150, "m", "a", "2"), (230, 150, "f", "u", "3"), (290, 150, "m", "u", "4"),
            (230, 230, "m", "u", "1"), (290, 230, "f", "a", "2")]
linesAR = [(122, 60, 178, 60), (150, 60, 150, 105), (70, 105, 230, 105), (70, 105, 70, 138), (150, 105, 150, 138), (230, 105, 230, 138),
           (242, 150, 278, 150), (260, 150, 260, 195), (230, 195, 290, 195), (230, 195, 230, 218), (290, 195, 290, 218)]
ped_ar(0, "A: Autosomal RECESSIVE", peopleAR, linesAR, ["I", "II", "III"], ["Two unaffected parents have an affected child", "→ both parents must be carriers (Aa)"])
peopleAD = [(110, 60, "m", "a", "1"), (190, 60, "f", "u", "2"),
            (70, 150, "f", "a", "1"), (150, 150, "m", "u", "2"), (230, 150, "f", "a", "3"), (290, 150, "m", "u", "4"),
            (230, 230, "m", "a", "1"), (290, 230, "f", "u", "2")]
ped_ar(400, "B: Autosomal DOMINANT", peopleAD, linesAR, ["I", "II", "III"], ["Every affected child has an affected parent;", "trait appears in every generation"])
s.add(line(380, 30, 380, 280, "#ccc", 1, dash="4 4"))
s.save(OUT + "d13_pedigrees.svg")
print("ok")
