"""Generate labelled schematic drawings of mitosis (animal cell, 2n = 4) as SVG files."""
import math, random
from pathlib import Path
OUT = Path(__file__).resolve().parent.parent / "img" / "svg"
OUT.mkdir(parents=True, exist_ok=True)
MAT, PAT = "#c0392b", "#2e6fd0"
CX, CY, R = 180, 110, 80

def head(extra=""):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 226" font-family="Inter, Arial, sans-serif">'
            '<defs><radialGradient id="cyt" cx="45%" cy="40%" r="65%"><stop offset="0" stop-color="#fff4ea"/><stop offset="1" stop-color="#f6dcc6"/></radialGradient>'
            '<radialGradient id="nuc" cx="45%" cy="40%" r="65%"><stop offset="0" stop-color="#f3efff"/><stop offset="1" stop-color="#d9d0f3"/></radialGradient></defs>' + extra)

def cell(cx=CX, cy=CY, rx=R, ry=R):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="url(#cyt)" stroke="#a0603a" stroke-width="2.2"/>'

def rod(x, y, ang, L, col, w=5.2):
    a = math.radians(ang); dx, dy = math.cos(a) * L / 2, math.sin(a) * L / 2
    return f'<line x1="{x-dx:.1f}" y1="{y-dy:.1f}" x2="{x+dx:.1f}" y2="{y+dy:.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'

def xchrom(x, y, ang, L, col, kin=False):
    """Replicated chromosome: two sister chromatids joined at a centromere."""
    a = math.radians(ang + 90); ox, oy = math.cos(a) * 3.2, math.sin(a) * 3.2
    s = rod(x + ox, y + oy, ang, L, col) + rod(x - ox, y - oy, ang, L, col)
    s += f'<circle cx="{x}" cy="{y}" r="2.6" fill="#222"/>'
    if kin:
        s += f'<circle cx="{x+ox*2.1:.1f}" cy="{y+oy*2.1:.1f}" r="1.8" fill="#f1c40f" stroke="#555" stroke-width="0.5"/><circle cx="{x-ox*2.1:.1f}" cy="{y-oy*2.1:.1f}" r="1.8" fill="#f1c40f" stroke="#555" stroke-width="0.5"/>'
    return s

def vchrom(x, y, L, col, direction):
    """Anaphase daughter chromosome: V shape, centromere leading toward the pole."""
    d = direction
    return (f'<path d="M{x+d*0},{y} L{x-d*L*0.8:.1f},{y-L*0.45:.1f} M{x},{y} L{x-d*L*0.8:.1f},{y+L*0.45:.1f}" stroke="{col}" stroke-width="5" fill="none" stroke-linecap="round"/>'
            f'<circle cx="{x}" cy="{y}" r="2.4" fill="#222"/>')

def centrosome(x, y, rays=False, rr=18):
    s = ""
    if rays:
        for k in range(14):
            a = 2 * math.pi * k / 14
            s += f'<line x1="{x}" y1="{y}" x2="{x+math.cos(a)*rr:.1f}" y2="{y+math.sin(a)*rr:.1f}" stroke="#2e8b57" stroke-width="1" opacity="0.8"/>'
    s += f'<circle cx="{x}" cy="{y}" r="6.5" fill="#cfe9d6" stroke="#2e8b57" stroke-width="0.8"/>'
    s += f'<rect x="{x-4}" y="{y-1.5}" width="8" height="3" fill="#1d6b3c"/><rect x="{x-1.5}" y="{y-4}" width="3" height="8" fill="#1d6b3c"/>'
    return s

def label(text, tx, ty, px, py, anchor="start"):
    w = len(text) * 6.75
    sx = tx + w + 3 if anchor == "start" else tx - w - 3
    return (f'<line x1="{sx:.1f}" y1="{ty-3.5}" x2="{px}" y2="{py}" stroke="#444" stroke-width="0.8"/>'
            f'<circle cx="{px}" cy="{py}" r="1.5" fill="#222"/>'
            f'<text x="{tx}" y="{ty}" font-size="12" font-weight="600" fill="#111" text-anchor="{anchor}">{text}</text>')

def sub(text, tx, ty, anchor="start"):
    return f'<text x="{tx}" y="{ty}" font-size="10.5" fill="#444" text-anchor="{anchor}">{text}</text>'

def spindle(px, targets, col="#2e8b57", w=1.1):
    return "".join(f'<line x1="{px[0]}" y1="{px[1]}" x2="{t[0]}" y2="{t[1]}" stroke="{col}" stroke-width="{w}"/>' for t in targets)

def chromatin(cx, cy, r, seed=3):
    random.seed(seed); s = ""
    for col in (MAT, PAT) * 5:
        pts = []; x, y = cx + random.uniform(-r/2, r/2), cy + random.uniform(-r/2, r/2)
        for _ in range(16):
            x += random.uniform(-7, 7); y += random.uniform(-7, 7)
            if math.hypot(x - cx, y - cy) > r - 6: x, y = cx + (x-cx)*0.6, cy + (y-cy)*0.6
            pts.append(f"{x:.1f},{y:.1f}")
        s += f'<polyline points="{" ".join(pts)}" fill="none" stroke="{col}" stroke-width="1" opacity="0.75" stroke-linejoin="round"/>'
    return s

files = {}
# 1 Interphase (G2)
s = head() + cell() + f'<circle cx="{CX+6}" cy="{CY+6}" r="40" fill="url(#nuc)" stroke="#6b4fb3" stroke-width="2"/>'
s += chromatin(CX+6, CY+6, 40) + f'<circle cx="{CX+16}" cy="{CY-4}" r="9" fill="#4a2f86"/>'
s += centrosome(CX-48, CY-52) + centrosome(CX-34, CY-60)
s += label("Centrosomes (2)", 8, 34, CX-46, CY-55) + label("Nucleolus", 356, 34, CX+20, CY-8, "end")
s += label("Chromatin", 356, 214, CX+20, CY+26, "end") + label("Nuclear envelope", 8, 214, CX-28, CY+30)
s += label("Plasma membrane", 356, 14, CX+58, CY-55, "end")
files["mitosis_1_interphase"] = s + "</svg>"

# 2 Prophase
s = head() + cell() + f'<circle cx="{CX}" cy="{CY}" r="42" fill="url(#nuc)" stroke="#6b4fb3" stroke-width="2"/>'
for (x, y, a, L, c) in [(CX-14, CY-12, 30, 26, MAT), (CX+12, CY-16, -40, 26, PAT), (CX-10, CY+16, 70, 15, PAT), (CX+16, CY+14, 10, 15, MAT)]:
    s += xchrom(x, y, a, L, c)
s += spindle((CX-58, CY-42), [(CX-30, CY-70), (CX-40, CY-62)], "#2e8b57") + spindle((CX-20, CY-70), [(CX-40, CY-62), (CX-30, CY-70)])
s += centrosome(CX-58, CY-42, True, 16) + centrosome(CX-14, CY-68, True, 16)
s += label("Centrosome + aster", 8, 14, CX-60, CY-47) + label("Early mitotic spindle", 356, 14, CX-26, CY-62, "end")
s += label("Condensed chromosome", 356, 206, CX+18, CY+14, "end") + sub("(two sister chromatids)", 356, 220, "end")
s += label("Centromere", 8, 206, CX-10, CY+16) + label("Nuclear envelope", 8, 222, CX-40, CY+12)
files["mitosis_2_prophase"] = s + "</svg>"

# 3 Prometaphase
s = head() + cell()
for a0 in (20, 80, 150, 210, 270, 330):
    a = math.radians(a0); s += f'<path d="M{CX+44*math.cos(a):.1f},{CY+44*math.sin(a):.1f} A44,44 0 0,1 {CX+44*math.cos(a+0.55):.1f},{CY+44*math.sin(a+0.55):.1f}" stroke="#6b4fb3" stroke-width="2" fill="none"/>'
L, Rp = (CX-70, CY), (CX+70, CY)
chs = [(CX-14, CY-22, 60, 26, MAT), (CX+16, CY-8, 100, 26, PAT), (CX-8, CY+22, 80, 15, PAT), (CX+22, CY+24, 70, 15, MAT)]
s += spindle(L, [(x-4, y) for x, y, *_ in chs]) + spindle(Rp, [(x+4, y) for x, y, *_ in chs])
s += spindle(L, [(CX+20, CY-50), (CX+24, CY+50)], "#7fbf96", 0.8) + spindle(Rp, [(CX-20, CY-50), (CX-24, CY+50)], "#7fbf96", 0.8)
for x, y, a, Lc, c in chs: s += xchrom(x, y, a, Lc, c, True)
s += centrosome(*L, True) + centrosome(*Rp, True)
s += label("Fragments of nuclear envelope", 8, 14, CX-30, CY-31) + label("Kinetochore", 356, 14, CX+22, CY-10, "end")
s += label("Kinetochore microtubule", 356, 214, CX+40, CY+12, "end") + label("Nonkinetochore microtubule", 8, 214, CX-40, CY+30)
s += label("Spindle pole", 8, 30, L[0], L[1]-4)
files["mitosis_3_prometaphase"] = s + "</svg>"

# 4 Metaphase
s = head() + cell() + f'<line x1="{CX}" y1="{CY-72}" x2="{CX}" y2="{CY+72}" stroke="#999" stroke-width="1.2" stroke-dasharray="4 3"/>'
L, Rp = (CX-70, CY), (CX+70, CY)
ys = [CY-42, CY-15, CY+10, CY+34]
chs = [(CX, ys[0], 90, 24, MAT), (CX, ys[1], 90, 24, PAT), (CX, ys[2], 90, 15, PAT), (CX, ys[3], 90, 15, MAT)]
s += spindle(L, [(CX-4, y) for y in ys]) + spindle(Rp, [(CX+4, y) for y in ys])
s += spindle(L, [(CX+22, CY-60), (CX+24, CY+62)], "#7fbf96", 0.8) + spindle(Rp, [(CX-22, CY-60), (CX-24, CY+62)], "#7fbf96", 0.8)
for x, y, a, Lc, c in chs: s += xchrom(x, y, a, Lc, c, True)
s += centrosome(*L, True) + centrosome(*Rp, True)
s += label("Metaphase plate", 356, 14, CX+2, CY-70, "end") + label("Centrosome at spindle pole", 8, 14, L[0], L[1]-6)
s += label("Spindle", 356, 214, CX+40, CY+20, "end") + label("Sister chromatids", 8, 214, CX-4, CY+34)
files["mitosis_4_metaphase"] = s + "</svg>"

# 5 Anaphase
s = head() + cell(CX, CY, 92, 72)
L, Rp = (CX-82, CY), (CX+82, CY)
ys = [CY-30, CY-10, CY+10, CY+30]; cols = [MAT, PAT, PAT, MAT]; lens = [24, 24, 15, 15]
for y, c, Lc in zip(ys, cols, lens):
    s += spindle(L, [(CX-36, y)]) + spindle(Rp, [(CX+36, y)])
s += f'<line x1="{L[0]+10}" y1="{CY-4}" x2="{Rp[0]-10}" y2="{CY-4}" stroke="#7fbf96" stroke-width="0.9"/><line x1="{L[0]+10}" y1="{CY+4}" x2="{Rp[0]-10}" y2="{CY+4}" stroke="#7fbf96" stroke-width="0.9"/>'
for y, c, Lc in zip(ys, cols, lens):
    s += vchrom(CX-36, y, Lc, c, -1) + vchrom(CX+36, y, Lc, c, 1)
s += centrosome(*L, True) + centrosome(*Rp, True)
s += label("Daughter chromosomes", 8, 14, CX-31, CY-27) + sub("(separated sister chromatids)", 8, 28)
s += label("Nonkinetochore microtubules", 356, 214, CX+10, CY+4, "end") + label("Cell elongates", 356, 14, CX+60, CY-58, "end")
s += label("Centromere leads", 8, 214, CX-36, CY+30)
files["mitosis_5_anaphase"] = s + "</svg>"

# 6 Telophase + cytokinesis
path = (f'M{CX},{CY-34} C{CX-20},{CY-80} {CX-128},{CY-80} {CX-128},{CY} C{CX-128},{CY+80} {CX-20},{CY+80} {CX},{CY+34} '
        f'C{CX+20},{CY+80} {CX+128},{CY+80} {CX+128},{CY} C{CX+128},{CY-80} {CX+20},{CY-80} {CX},{CY-34} Z')
s = head() + f'<path d="{path}" fill="url(#cyt)" stroke="#a0603a" stroke-width="2.2"/>'
for nx in (CX-62, CX+62):
    s += f'<circle cx="{nx}" cy="{CY}" r="28" fill="url(#nuc)" stroke="#6b4fb3" stroke-width="2"/>' + chromatin(nx, CY, 28, 7 if nx < CX else 11)
    s += f'<circle cx="{nx+8}" cy="{CY-8}" r="5" fill="#4a2f86"/>'
s += f'<path d="M{CX-8},{CY-40} q8,6 16,0 M{CX-8},{CY+40} q8,-6 16,0" stroke="#e67e22" stroke-width="3" fill="none"/>'
s += centrosome(CX-104, CY-30) + centrosome(CX+104, CY-30)
s += label("Cleavage furrow", 356, 14, CX+4, CY-38, "end") + label("Contractile ring (actin)", 356, 214, CX+5, CY+40, "end")
s += label("Nuclear envelope re-forming", 8, 14, CX-80, CY-20) + label("Nucleolus re-forming", 8, 214, CX-54, CY-6)
files["mitosis_6_telophase"] = s + "</svg>"

for k, v in files.items():
    (OUT / f"{k}.svg").write_text(v)
print("wrote", len(files))
