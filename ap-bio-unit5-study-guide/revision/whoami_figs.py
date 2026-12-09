"""Grayscale A–E callout figures for the Unit 5 Who Am I? worksheet. Writes img/wq_5_*.svg."""
import math, os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "img")
INK, DARK, MID, LIGHT, PALE = "#222", "#555", "#8a8a8a", "#c4c4c4", "#f3f3f3"
FONT = "font-family:Inter,Arial,sans-serif"


def svg(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<rect width="{w}" height="{h}" fill="#fff"/>{body}</svg>')


def callout(x, y, cx, cy, L, r=19):
    """Leader line from target (x,y) to a circled letter at (cx,cy)."""
    d = math.hypot(cx - x, cy - y) or 1
    ex, ey = cx - (cx - x) * r / d, cy - (cy - y) * r / d
    return (f'<line x1="{x}" y1="{y}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{INK}" stroke-width="2.4"/>'
            f'<circle cx="{x}" cy="{y}" r="3.2" fill="{INK}"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="2.6"/>'
            f'<text x="{cx}" y="{cy + 8}" text-anchor="middle" style="{FONT};font-size:23px;font-weight:800" fill="{INK}">{L}</text>')


def text(x, y, s, size=15, weight=600, anchor="middle", fill=INK, italic=False):
    st = f"{FONT};font-size:{size}px;font-weight:{weight}" + (";font-style:italic" if italic else "")
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" style="{st}" fill="{fill}">{s}</text>'


def dup_chrom(x, y, h, fill, w=13, gap=4):
    """Duplicated chromosome, vertical: two sister chromatids joined at a centromere at (x, y)."""
    out = ""
    for dx in (-(w / 2 + gap / 2), (w / 2 + gap / 2)):
        out += (f'<rect x="{x + dx - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" rx="{w / 2}" '
                f'fill="{fill}" stroke="{INK}" stroke-width="1.6"/>')
    out += f'<circle cx="{x}" cy="{y}" r="6.5" fill="{INK}"/>'
    return out


# ---------------- 5.1 Metaphase I ----------------
def fig51():
    W, H = 900, 470
    b = f'<ellipse cx="450" cy="235" rx="400" ry="185" fill="{PALE}" stroke="{INK}" stroke-width="2.4"/>'
    for cx in (95, 805):  # centrosomes
        b += f'<rect x="{cx - 9}" y="223" width="18" height="24" rx="3" fill="{DARK}"/><circle cx="{cx}" cy="235" r="20" fill="none" stroke="{MID}" stroke-width="1.5" stroke-dasharray="3 3"/>'
    b += f'<line x1="450" y1="62" x2="450" y2="408" stroke="{INK}" stroke-width="2" stroke-dasharray="8 6"/>'
    tet = [(150, 92), (320, 64)]
    for (y, h) in tet:  # spindle fibres to each homolog's centromere
        b += f'<line x1="95" y1="235" x2="420" y2="{y}" stroke="{MID}" stroke-width="2"/>'
        b += f'<line x1="805" y1="235" x2="480" y2="{y}" stroke="{MID}" stroke-width="2"/>'
    for yy in (120, 350):  # polar fibres
        b += f'<path d="M95,235 Q250,{yy} 430,{yy + (12 if yy > 235 else -12)}" fill="none" stroke="{LIGHT}" stroke-width="1.6"/>'
        b += f'<path d="M805,235 Q650,{yy} 470,{yy + (12 if yy > 235 else -12)}" fill="none" stroke="{LIGHT}" stroke-width="1.6"/>'
    for (y, h) in tet:
        b += dup_chrom(428, y, h, DARK) + dup_chrom(472, y, h, LIGHT)
    b += f'<rect x="392" y="276" width="116" height="88" rx="14" fill="none" stroke="{INK}" stroke-width="1.8" stroke-dasharray="5 4"/>'
    b += callout(419, 118, 300, 30, "A")
    b += callout(472, 150, 610, 30, "B")
    b += callout(508, 330, 640, 445, "C")
    b += callout(258, 205, 215, 445, "D")
    b += callout(450, 395, 450, 448, "E")
    return svg(W, H, b)


# ---------------- 5.2 Crossing over ----------------
def bar(x1, x2, y, col, sw=15):
    return f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round"/>'


def fig52():
    W, H = 900, 460
    b = text(450, 28, "Prophase I", 16, 700)
    # dark homolog: chromatids at y=70 and y=94 ; light homolog at y=126 and y=150
    b += bar(150, 760, 70, DARK)
    b += f'<path d="M150,94 L520,94 L560,126 L760,126" fill="none" stroke="{DARK}" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/>'
    b += f'<path d="M150,126 L520,126 L560,94 L760,94" fill="none" stroke="{LIGHT}" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/>'
    b += bar(150, 760, 150, LIGHT)
    for y in (82, 138):
        b += f'<circle cx="300" cy="{y}" r="8" fill="{INK}"/>'
    for y in (70, 94, 126, 150):  # gene locus band
        b += f'<rect x="676" y="{y - 8}" width="8" height="16" fill="#fff" stroke="{INK}" stroke-width="1"/>'
    b += f'<path d="M455,190 L455,232" stroke="{INK}" stroke-width="3" marker-end="url(#ah)"/>'
    b += '<defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#222"/></marker></defs>'
    b += text(455, 260, "After meiosis: four chromatids in four gametes", 16, 700)
    ys = [295, 330, 365, 400]
    b += bar(150, 760, ys[0], DARK)
    b += bar(150, 540, ys[1], DARK) + bar(540, 760, ys[1], LIGHT, 15)
    b += bar(150, 540, ys[2], LIGHT) + bar(540, 760, ys[2], DARK, 15)
    b += bar(150, 760, ys[3], LIGHT)
    for y in ys:
        b += f'<circle cx="300" cy="{y}" r="7" fill="{INK}"/><rect x="676" y="{y - 8}" width="8" height="16" fill="#fff" stroke="{INK}" stroke-width="1"/>'
    b += callout(540, 110, 600, 222, "A")
    b += callout(700, ys[1], 830, 300, "B")
    b += callout(230, ys[0], 80, 300, "C")
    b += callout(680, 70, 800, 30, "D")
    b += callout(200, 150, 90, 205, "E")
    return svg(W, H, b)


# ---------------- 5.3 Punnett square ----------------
def fig53():
    W, H = 900, 450
    b = text(450, 40, "Pp  ×  Pp", 26, 800)
    x0, y0, s = 330, 120, 120
    heads = ["P", "p"]
    for i, g in enumerate(heads):  # column headers (top) and row headers (left)
        b += f'<rect x="{x0 + i * s}" y="{y0 - 60}" width="{s}" height="52" fill="{LIGHT}" stroke="{INK}" stroke-width="2"/>'
        b += text(x0 + i * s + s / 2, y0 - 25, g, 26, 800)
        b += f'<rect x="{x0 - 72}" y="{y0 + i * s}" width="64" height="{s}" fill="{LIGHT}" stroke="{INK}" stroke-width="2"/>'
        b += text(x0 - 40, y0 + i * s + s / 2 + 9, g, 26, 800)
    cells = [["PP", "Pp"], ["Pp", "pp"]]
    fills = [[DARK, DARK], [DARK, "#fff"]]
    for r in range(2):
        for c in range(2):
            f = fills[r][c]
            b += f'<rect x="{x0 + c * s}" y="{y0 + r * s}" width="{s}" height="{s}" fill="{PALE}" stroke="{INK}" stroke-width="2"/>'
            b += f'<circle cx="{x0 + c * s + s / 2}" cy="{y0 + r * s + 40}" r="17" fill="{f}" stroke="{INK}" stroke-width="1.6"/>'
            b += text(x0 + c * s + s / 2, y0 + r * s + 95, cells[r][c], 24, 800)
    b += f'<circle cx="{x0 + 2 * s + 70}" cy="{y0 + 40}" r="13" fill="{DARK}" stroke="{INK}"/>' + text(x0 + 2 * s + 92, y0 + 46, "purple flower", 15, 600, "start")
    b += f'<circle cx="{x0 + 2 * s + 70}" cy="{y0 + 80}" r="13" fill="#fff" stroke="{INK}"/>' + text(x0 + 2 * s + 92, y0 + 86, "white flower", 15, 600, "start")
    b += callout(x0 + 12, y0 - 34, 200, 50, "A")
    b += callout(x0 + 30, y0 + 95, 170, 260, "B")
    b += callout(x0 + s + 90, y0 + 95, 700, 240, "C")
    b += callout(x0 + s + 90, y0 + s + 95, 700, 400, "D")
    b += callout(510, 32, 640, 40, "E")
    return svg(W, H, b)


# ---------------- 5.4 Linkage map and sex chromosomes ----------------
def fig54():
    W, H = 900, 440
    b = text(260, 40, "Genetic map of one chromosome", 16, 700)
    b += f'<rect x="60" y="150" width="420" height="30" rx="15" fill="{LIGHT}" stroke="{INK}" stroke-width="2"/>'
    genes = [("y", 90), ("w", 175), ("m", 330), ("f", 450)]
    for g, x in genes:
        b += f'<rect x="{x - 5}" y="150" width="10" height="30" fill="{DARK}"/>' + text(x, 140, g, 20, 800, italic=True)
    b += text(90, 212, "0", 14, 600) + text(175, 212, "17", 14, 600) + text(330, 212, "36", 14, 600) + text(450, 212, "57", 14, 600)
    b += f'<path d="M90,96 L90,86 L175,86 L175,96" fill="none" stroke="{INK}" stroke-width="2"/>'
        # right panel: X and Y
    b += text(720, 40, "Human sex chromosomes", 16, 700)
    b += f'<rect x="640" y="70" width="40" height="300" rx="18" fill="{LIGHT}" stroke="{INK}" stroke-width="2"/>'
    b += f'<rect x="770" y="70" width="34" height="120" rx="15" fill="{DARK}" stroke="{INK}" stroke-width="2"/>'
    b += f'<circle cx="660" cy="180" r="9" fill="{INK}"/><circle cx="787" cy="115" r="8" fill="#fff" stroke="{INK}"/>'
    b += f'<rect x="640" y="285" width="40" height="16" fill="{INK}"/>'
    b += text(660, 395, "X", 18, 800) + text(787, 215, "Y", 18, 800)
    b += callout(132, 86, 132, 340, "A") if False else callout(132, 86, 240, 70, "A")
    b += callout(250, 180, 250, 320, "B")
    b += callout(642, 120, 560, 110, "C")
    b += callout(804, 160, 860, 250, "D")
    b += callout(680, 293, 790, 340, "E")
    return svg(W, H, b)


# ---------------- 5.5 TSD graph and reaction norms ----------------
def axes(x0, y0, w, h, xl, yl):
    b = f'<line x1="{x0}" y1="{y0}" x2="{x0 + w}" y2="{y0}" stroke="{INK}" stroke-width="2.2"/>'
    b += f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0 - h}" stroke="{INK}" stroke-width="2.2"/>'
    b += text(x0 + w / 2, y0 + 44, xl, 15, 700)
    b += f'<text transform="translate({x0 - 46},{y0 - h / 2}) rotate(-90)" text-anchor="middle" style="{FONT};font-size:15px;font-weight:700" fill="{INK}">{yl}</text>'
    return b


def fig55():
    W, H = 930, 440
    x0, y0, w, h = 90, 340, 320, 260
    b = text(250, 40, "Sex ratio of turtle hatchlings", 16, 700)
    b += axes(x0, y0, w, h, "Incubation temperature (°C)", "Hatchlings that are female (%)")
    for i, t in enumerate([25, 27, 29, 31, 33]):
        X = x0 + 20 + i * 70
        b += f'<line x1="{X}" y1="{y0}" x2="{X}" y2="{y0 + 6}" stroke="{INK}" stroke-width="2"/>' + text(X, y0 + 22, str(t), 13, 600)
    for v in (0, 50, 100):
        Y = y0 - v * h / 100 * 0.92
        b += f'<line x1="{x0 - 6}" y1="{Y}" x2="{x0}" y2="{Y}" stroke="{INK}" stroke-width="2"/>' + text(x0 - 10, Y + 5, str(v), 13, 600, "end")
    pts = []
    for k in range(0, 101):
        X = x0 + 20 + k * 2.8
        T = 25 + (X - x0 - 20) / 35
        f = 100 / (1 + math.exp(-2.2 * (T - 29)))
        pts.append(f"{X:.1f},{y0 - f * h / 100 * 0.92:.1f}")
    b += f'<polyline points="{" ".join(pts)}" fill="none" stroke="{INK}" stroke-width="3"/>'
    xp, yp = x0 + 20 + 4 * 35, y0 - 50 * h / 100 * 0.92
    b += f'<line x1="{x0}" y1="{yp}" x2="{xp}" y2="{yp}" stroke="{MID}" stroke-width="1.6" stroke-dasharray="5 4"/>'
    b += f'<line x1="{xp}" y1="{yp}" x2="{xp}" y2="{y0}" stroke="{MID}" stroke-width="1.6" stroke-dasharray="5 4"/>'
    b += f'<circle cx="{xp}" cy="{yp}" r="6" fill="#fff" stroke="{INK}" stroke-width="2.4"/>'
    # right: reaction norms
    x1 = 560
    b += text(700, 40, "Two genotypes (clones) in three environments", 16, 700)
    b += axes(x1, y0, 280, h, "Environment (e.g., soil nitrogen)", "Plant height (cm)")
    ex = [x1 + 40, x1 + 140, x1 + 240]
    for X, lab in zip(ex, ["Low", "Medium", "High"]):
        b += text(X, y0 + 22, lab, 13, 600)
    g1 = [y0 - 70, y0 - 140, y0 - 215]
    g2 = [y0 - 105, y0 - 120, y0 - 135]
    b += f'<polyline points="{" ".join(f"{a},{c}" for a, c in zip(ex, g1))}" fill="none" stroke="{INK}" stroke-width="3"/>'
    b += f'<polyline points="{" ".join(f"{a},{c}" for a, c in zip(ex, g2))}" fill="none" stroke="{DARK}" stroke-width="3" stroke-dasharray="9 6"/>'
    for a, c in zip(ex, g1):
        b += f'<circle cx="{a}" cy="{c}" r="6" fill="{INK}"/>'
    for a, c in zip(ex, g2):
        b += f'<rect x="{a - 6}" y="{c - 6}" width="12" height="12" fill="#fff" stroke="{INK}" stroke-width="2"/>'
    b += text(ex[2] + 14, g1[2] + 4, "Genotype 1", 13, 700, "start") + text(ex[2] + 14, g2[2] - 12, "Genotype 2", 13, 700, "start")
    b += f'<path d="M{ex[0] - 18},{g1[0]} L{ex[0] - 26},{g1[0]} L{ex[0] - 26},{g1[2]} L{ex[2] - 0},{g1[2]}" fill="none" stroke="none"/>'
    b += f'<line x1="{ex[2] + 2}" y1="{g1[0]}" x2="{ex[2] + 2}" y2="{g1[2] + 8}" stroke="{MID}" stroke-width="2" stroke-dasharray="4 3"/>'
    b += f'<line x1="{ex[0]}" y1="{g1[0]}" x2="{ex[2] + 2}" y2="{g1[0]}" stroke="{MID}" stroke-width="1.4" stroke-dasharray="4 3"/>'
    b += callout(xp, yp, 190, 130, "A")
    b += callout(x0 + 300, y0, 450, 395, "B")
    b += callout(x0, y0 - h + 5, 40, 62, "C")
    b += callout((ex[1] + ex[2]) / 2, (g1[1] + g1[2]) / 2, 690, 95, "D")
    b += callout(ex[2] + 2, y0 - 100, 885, 300, "E")
    return svg(W, H, b)


# ---------------- 5.6 Karyotype ----------------
def fig56():
    W, H = 900, 530
    b = text(450, 30, "Karyotype prepared from a metaphase cell (G-banded)", 16, 700)
    lens = [118, 112, 96, 92, 88, 82, 76, 70, 66, 64, 64, 62, 52, 50, 48, 44, 40, 38, 32, 32, 24, 26]
    rows = [range(0, 7), range(7, 14), range(14, 22)]
    base_y = [190, 330, 460]
    sx = [70, 70, 55]
    step = [118, 118, 88]
    pos = {}
    for r, idxs in enumerate(rows):
        for j, i in enumerate(idxs):
            n = i + 1
            cx = sx[r] + j * step[r]
            L = lens[i] * 0.95
            copies = 3 if n == 21 else 2
            for c in range(copies):
                x = cx + c * 17
                b += f'<rect x="{x}" y="{base_y[r] - L}" width="12" height="{L}" rx="6" fill="{LIGHT}" stroke="{INK}" stroke-width="1.4"/>'
                for k in range(1, 4):
                    yy = base_y[r] - L * k / 4.2
                    b += f'<rect x="{x}" y="{yy}" width="12" height="{max(3, L / 16)}" fill="{DARK}"/>'
            b += text(cx + (8 if copies == 2 else 17), base_y[r] + 18, str(n), 13, 700)
            pos[n] = (cx, base_y[r], L)
    # sex chromosomes
    xs = sx[2] + 8 * step[2] - 10; Y0 = 460
    b += f'<rect x="{xs}" y="{460 - 80}" width="12" height="80" rx="6" fill="{LIGHT}" stroke="{INK}" stroke-width="1.4"/>'
    b += f'<rect x="{xs}" y="{460 - 50}" width="12" height="6" fill="{DARK}"/><rect x="{xs}" y="{460 - 25}" width="12" height="5" fill="{DARK}"/>'
    b += f'<rect x="{xs + 17}" y="{460 - 30}" width="12" height="30" rx="6" fill="{LIGHT}" stroke="{INK}" stroke-width="1.4"/>'
    b += f'<rect x="{xs + 17}" y="{460 - 18}" width="12" height="5" fill="{DARK}"/>'
    b += text(xs + 6, 478, "X", 13, 800) + text(xs + 23, 478, "Y", 13, 800)
    c1x, c1y, c1L = pos[1]
    b += f'<rect x="{c1x - 6}" y="{c1y - c1L - 6}" width="41" height="{c1L + 12}" rx="6" fill="none" stroke="{INK}" stroke-width="1.6" stroke-dasharray="4 3"/>'
    c21x, c21y, c21L = pos[21]
    b += f'<rect x="{c21x - 5}" y="{c21y - c21L - 6}" width="56" height="{c21L + 12}" rx="6" fill="none" stroke="{INK}" stroke-width="1.6" stroke-dasharray="4 3"/>'
    b += callout(c1x + 35, c1y - 90, 30, 60, "A") if False else callout(c1x - 6, c1y - 60, 30, 110, "A")
    b += callout(c21x + 25, c21y + 4, c21x + 25, 508, "B")
    b += callout(xs, 460 - 70, xs - 30, 330, "C") if False else callout(xs + 6, 460 - 80, xs - 40, 395, "C")
    b += callout(c1x + 6, c1y - c1L * 2 / 4.2, 150, 56, "D")
    b += callout(xs + 29, 460 - 20, 880, 410, "E")
    return svg(W, H, b)


FIGS = {"wq_5_1": fig51, "wq_5_2": fig52, "wq_5_3": fig53, "wq_5_4": fig54, "wq_5_5": fig55, "wq_5_6": fig56}
if __name__ == "__main__":
    for k, f in FIGS.items():
        open(os.path.join(OUT, k + ".svg"), "w").write(f())
    print("written", list(FIGS))
