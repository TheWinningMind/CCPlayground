"""Unlabeled schematic drawings of the 8 stages of meiosis (animal cell, 2n = 4) for the
stage-identification task sheet. Maternal chromosomes red, paternal blue; crossover segments
show the swapped colour. Writes img/svg/meiosis_*.svg.
Run: python3 tools/meiosis_svg.py
"""
import math
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "img" / "svg"
M, P = "#c0392b", "#2e6fd0"
W, H = 360, 226

def head():
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">'
            '<defs><radialGradient id="cy" cx="45%" cy="40%" r="65%"><stop offset="0" stop-color="#fff4ea"/><stop offset="1" stop-color="#f6dcc6"/></radialGradient>'
            '<radialGradient id="nu" cx="45%" cy="40%" r="65%"><stop offset="0" stop-color="#f3efff"/><stop offset="1" stop-color="#d9d0f3"/></radialGradient></defs>')

def cell(cx, cy, rx, ry):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="url(#cy)" stroke="#a0603a" stroke-width="2.2"/>'

def seg(x1, y1, x2, y2, col, w=5):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'

def chromatid(x, y, ang, L, col, tip=None, frac=0.35):
    """One chromatid centred on (x, y); the far end (fraction frac) may carry a crossover colour."""
    a = math.radians(ang); dx, dy = math.cos(a) * L / 2, math.sin(a) * L / 2
    x1, y1, x2, y2 = x - dx, y - dy, x + dx, y + dy
    s = seg(x1, y1, x2, y2, col)
    if tip:
        tx, ty = x2 - (x2 - x1) * frac, y2 - (y2 - y1) * frac
        s += seg(tx, ty, x2, y2, tip)
    return s

def xchrom(x, y, ang, L, col, tips=(None, None)):
    a = math.radians(ang + 90); ox, oy = math.cos(a) * 3.2, math.sin(a) * 3.2
    return (chromatid(x + ox, y + oy, ang, L, col, tips[0]) + chromatid(x - ox, y - oy, ang, L, col, tips[1])
            + f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.5" fill="#222"/>')

def single(x, y, ang, L, col, tip=None):
    return chromatid(x, y, ang, L, col, tip) + f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.2" fill="#222"/>'

def vchrom(x, y, L, col, d, tip=None):
    s = (f'<path d="M{x},{y} L{x - d * L * 0.8:.1f},{y - L * 0.45:.1f} M{x},{y} L{x - d * L * 0.8:.1f},{y + L * 0.45:.1f}" '
         f'stroke="{col}" stroke-width="5" fill="none" stroke-linecap="round"/>')
    if tip:
        s += seg(x - d * L * 0.55, y + L * 0.31, x - d * L * 0.8, y + L * 0.45, tip)
    return s + f'<circle cx="{x}" cy="{y}" r="2.3" fill="#222"/>'

def centro(x, y, rays=True, rr=15):
    s = ""
    if rays:
        for k in range(12):
            a = 2 * math.pi * k / 12
            s += f'<line x1="{x}" y1="{y}" x2="{x + math.cos(a) * rr:.1f}" y2="{y + math.sin(a) * rr:.1f}" stroke="#2e8b57" stroke-width="1" opacity="0.8"/>'
    return s + f'<circle cx="{x}" cy="{y}" r="5.5" fill="#cfe9d6" stroke="#2e8b57" stroke-width="0.8"/><rect x="{x - 3.5}" y="{y - 1.3}" width="7" height="2.6" fill="#1d6b3c"/>'

def spindle(p, targets, col="#2e8b57", w=1.0):
    return "".join(f'<line x1="{p[0]}" y1="{p[1]}" x2="{t[0]}" y2="{t[1]}" stroke="{col}" stroke-width="{w}"/>' for t in targets)

def stages():
    cx, cy = 180, 113
    out = {}
    # 1 Prophase I: homologs paired as tetrads with a chiasma; envelope breaking up
    s = head() + cell(cx, cy, 92, 86)
    for a0 in (10, 75, 140, 205, 270, 330):
        a = math.radians(a0)
        s += f'<path d="M{cx + 52 * math.cos(a):.1f},{cy + 52 * math.sin(a):.1f} A52,52 0 0,1 {cx + 52 * math.cos(a + 0.6):.1f},{cy + 52 * math.sin(a + 0.6):.1f}" stroke="#6b4fb3" stroke-width="2" fill="none"/>'
    s += xchrom(cx - 22, cy - 6, 75, 30, M, (None, P)) + xchrom(cx - 10, cy - 4, 75, 30, P, (M, None))
    s += xchrom(cx + 20, cy + 14, 110, 19, M) + xchrom(cx + 30, cy + 12, 110, 19, P)
    s += centro(cx - 62, cy - 52) + centro(cx + 62, cy + 54)
    out["1_prophase_I"] = s + "</svg>"
    # 2 Metaphase I: homologous pairs straddle the plate
    s = head() + cell(cx, cy, 96, 82)
    L, R = (cx - 82, cy), (cx + 82, cy)
    pairs = [(cy - 30, 30, (None, P), (M, None)), (cy + 22, 19, (None, None), (None, None))]
    for y, Ln, tm, tp in pairs:
        s += spindle(L, [(cx - 10, y)]) + spindle(R, [(cx + 10, y)])
        s += xchrom(cx - 10, y, 90, Ln, M, tm) + xchrom(cx + 10, y, 90, Ln, P, tp)
    s += spindle(L, [(cx + 30, cy - 70), (cx + 30, cy + 70)], "#7fbf96", 0.8) + spindle(R, [(cx - 30, cy - 70), (cx - 30, cy + 70)], "#7fbf96", 0.8)
    s += centro(*L) + centro(*R)
    out["2_metaphase_I"] = s + "</svg>"
    # 3 Anaphase I: homologs (still two chromatids each) move apart
    s = head() + cell(cx, cy, 108, 78)
    L, R = (cx - 98, cy), (cx + 98, cy)
    for y, Ln, tm, tp in [(cy - 24, 30, (None, P), (M, None)), (cy + 22, 19, (None, None), (None, None))]:
        s += spindle(L, [(cx - 50, y)]) + spindle(R, [(cx + 50, y)])
        s += xchrom(cx - 50, y, 90, Ln, M, tm) + xchrom(cx + 50, y, 90, Ln, P, tp)
    s += centro(*L) + centro(*R)
    out["3_anaphase_I"] = s + "</svg>"
    # 4 Telophase I + cytokinesis: two cells, each with one replicated homolog of each pair
    path = (f'M{cx},{cy - 30} C{cx - 20},{cy - 82} {cx - 132},{cy - 82} {cx - 132},{cy} C{cx - 132},{cy + 82} {cx - 20},{cy + 82} {cx},{cy + 30} '
            f'C{cx + 20},{cy + 82} {cx + 132},{cy + 82} {cx + 132},{cy} C{cx + 132},{cy - 82} {cx + 20},{cy - 82} {cx},{cy - 30} Z')
    s = head() + f'<path d="{path}" fill="url(#cy)" stroke="#a0603a" stroke-width="2.2"/>'
    s += f'<circle cx="{cx - 66}" cy="{cy}" r="36" fill="url(#nu)" stroke="#6b4fb3" stroke-width="1.6" stroke-dasharray="5 3"/>'
    s += f'<circle cx="{cx + 66}" cy="{cy}" r="36" fill="url(#nu)" stroke="#6b4fb3" stroke-width="1.6" stroke-dasharray="5 3"/>'
    s += xchrom(cx - 74, cy - 6, 80, 30, M, (None, P)) + xchrom(cx - 54, cy + 8, 100, 19, M)
    s += xchrom(cx + 58, cy - 6, 100, 30, P, (M, None)) + xchrom(cx + 78, cy + 8, 80, 19, P)
    s += centro(cx - 110, cy - 40, False) + centro(cx + 110, cy - 40, False)
    out["4_telophase_I"] = s + "</svg>"
    # Helpers for meiosis II: two haploid cells side by side
    def pair_cells(fn):
        s = head()
        for k, (x0, col, tipc) in enumerate([(92, M, P), (268, P, M)]):
            s += fn(x0, cy, col, tipc, k)
        return s + "</svg>"
    # 5 Prophase II
    def p2(x0, y0, col, tipc, k):
        s = cell(x0, y0, 78, 72)
        s += xchrom(x0 - 10, y0 - 4, 70, 28, col, (None, tipc) if k == 0 else (tipc, None))
        s += xchrom(x0 + 18, y0 + 10, 115, 18, col)
        s += spindle((x0 - 38, y0 - 46), [(x0 + 38, y0 - 46)]) + centro(x0 - 38, y0 - 46) + centro(x0 + 38, y0 - 46)
        return s
    out["5_prophase_II"] = pair_cells(p2)
    # 6 Metaphase II: chromosomes single file on the plate in each cell
    def m2(x0, y0, col, tipc, k):
        s = cell(x0, y0, 66, 82)
        T, B = (x0, y0 - 72), (x0, y0 + 72)
        for xx, Ln, tips in [(x0 - 16, 28, (None, tipc) if k == 0 else (tipc, None)), (x0 + 18, 18, (None, None))]:
            s += spindle(T, [(xx, y0 - 4)]) + spindle(B, [(xx, y0 + 4)])
            s += xchrom(xx, y0, 0, Ln, col, tips)
        return s + centro(*T) + centro(*B)
    out["6_metaphase_II"] = pair_cells(m2)
    # 7 Anaphase II: sister chromatids separate
    def a2(x0, y0, col, tipc, k):
        s = cell(x0, y0, 62, 98)
        T, B = (x0, y0 - 90), (x0, y0 + 90)
        for xx, Ln, tip in [(x0 - 16, 28, tipc), (x0 + 18, 18, None)]:
            s += spindle(T, [(xx, y0 - 40)]) + spindle(B, [(xx, y0 + 40)])
            s += f'<g transform="rotate(90 {xx} {y0 - 40})">{vchrom(xx, y0 - 40, Ln, col, -1, tip if k == 0 else None)}</g>'
            s += f'<g transform="rotate(-90 {xx} {y0 + 40})">{vchrom(xx, y0 + 40, Ln, col, -1, None if k == 0 else tip)}</g>'
        return s + centro(*T) + centro(*B)
    out["7_anaphase_II"] = pair_cells(a2)
    # 8 Telophase II + cytokinesis: four haploid cells, each with one copy of each chromosome
    s = head()
    for (x0, y0), col, tip in [((95, 62), M, P), ((95, 164), M, None), ((265, 62), P, M), ((265, 164), P, None)]:
        s += cell(x0, y0, 70, 46)
        s += f'<ellipse cx="{x0}" cy="{y0}" rx="34" ry="26" fill="url(#nu)" stroke="#6b4fb3" stroke-width="1.6"/>'
        s += single(x0 - 10, y0, 75, 26, col, tip) + single(x0 + 13, y0 + 2, 105, 16, col)
    out["8_telophase_II"] = s + "</svg>"
    return out

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for k, v in stages().items():
        (OUT / f"meiosis_{k}.svg").write_text(v)
    print("ok")
