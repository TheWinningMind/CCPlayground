"""Tiny SVG helpers for drawing chromosomes, cells and labels."""
import math

MOM = "#d6336c"; MOM2 = "#f08cb0"   # maternal: long chr dark pink, short chr light pink
DAD = "#2f6fd1"; DAD2 = "#86b2f0"   # paternal: long chr dark blue, short chr light blue
INK = "#1d2b33"; GREY = "#8a979e"; CELL = "#fdf7ee"; CELLS = "#c9a36b"

class SVG:
    def __init__(self, w, h, bg=None):
        self.w, self.h, self.items, self.defs = w, h, [], []
        if bg: self.items.append(f'<rect width="{w}" height="{h}" fill="{bg}"/>')
    def add(self, s): self.items.append(s); return self
    def save(self, path):
        defs = f"<defs>{''.join(self.defs)}</defs>" if self.defs else ""
        arrow = ('<marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
                 f'<path d="M0,0 L10,5 L0,10 z" fill="{INK}"/></marker>'
                 '<marker id="arg" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
                 '<path d="M0,0 L10,5 L0,10 z" fill="#555"/></marker>')
        open(path, "w").write(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" '
            f'font-family="Inter, sans-serif"><defs>{arrow}{"".join(self.defs)}</defs>{"".join(self.items)}</svg>')

def rot(x, y, cx, cy, a):
    r = math.radians(a); dx, dy = x - cx, y - cy
    return cx + dx * math.cos(r) - dy * math.sin(r), cy + dx * math.sin(r) + dy * math.cos(r)

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;") if "&amp;" not in s and "&lt;" not in s else s

def text(x, y, s, size=12, w=600, fill=INK, anchor="middle", italic=False, extra=""):
    s = esc(s)
    st = ' font-style="italic"' if italic else ""
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}"{st} {extra}>{s}</text>'

def ctext(x, y, lines, size=12, w=600, fill=INK, anchor="middle", lh=1.2):
    out = []
    for i, ln in enumerate(lines):
        out.append(text(x, y + i * size * lh, ln, size, w, fill, anchor))
    return "".join(out)

def line(x1, y1, x2, y2, stroke=INK, sw=1.2, arrow=False, dash=None, marker="ar"):
    a = f' marker-end="url(#{marker})"' if arrow else ""
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{sw}"{a}{d}/>'

def leader(x1, y1, x2, y2, label, size=11, anchor=None, w=700, fill=INK):
    """Leader line from label position (x1,y1) to target (x2,y2) with a dot at the target."""
    if anchor is None: anchor = "end" if x1 < x2 else "start"
    dx = -3 if anchor == "end" else 3
    return (line(x1, y1, x2, y2, "#333", 0.9) + f'<circle cx="{x2:.1f}" cy="{y2:.1f}" r="2" fill="#333"/>'
            + text(x1 + dx, y1 + size * 0.35, label, size, w, fill, anchor))

def chromatid(cx, cy, L, color, ang=0, w=9, segs=None, stroke=None):
    """One chromatid, vertical in local frame, centred at (cx,cy). segs=[(y0frac,y1frac,color)] overlays."""
    sc = stroke or "rgba(0,0,0,.45)"
    g = [f'<g transform="rotate({ang} {cx} {cy})">',
         f'<rect x="{cx-w/2:.1f}" y="{cy-L/2:.1f}" width="{w}" height="{L}" rx="{w/2}" fill="{color}" stroke="{sc}" stroke-width="0.8"/>']
    for (a, b, col) in (segs or []):
        y0, y1 = cy - L / 2 + a * L, cy - L / 2 + b * L
        cid = f"c{abs(hash((cx,cy,a,b,col,ang)))%10**8}"
        g.append(f'<clipPath id="{cid}"><rect x="{cx-w/2:.1f}" y="{cy-L/2:.1f}" width="{w}" height="{L}" rx="{w/2}"/></clipPath>'
                 f'<rect clip-path="url(#{cid})" x="{cx-w/2-1:.1f}" y="{y0:.1f}" width="{w+2}" height="{y1-y0:.1f}" fill="{col}"/>'
                 f'<rect x="{cx-w/2:.1f}" y="{cy-L/2:.1f}" width="{w}" height="{L}" rx="{w/2}" fill="none" stroke="{sc}" stroke-width="0.8"/>')
    g.append("</g>")
    return "".join(g)

def band(cx, cy, L, frac, ang=0, w=9, gap=1, two=True, col="#fff"):
    """A white allele band at fraction frac along a (replicated) chromosome."""
    y = cy - L / 2 + frac * L
    width = (2 * w + gap) if two else w
    x0 = cx - width / 2
    return f'<g transform="rotate({ang} {cx} {cy})"><rect x="{x0:.1f}" y="{y-1.6:.1f}" width="{width:.1f}" height="3.2" fill="{col}" opacity=".95"/></g>'

def chromosome(cx, cy, L, color, ang=0, rep=True, cen=0.5, w=9, gap=1, alleles=(), segs=(None, None), lab_side=1, lab_size=11, lab_col=INK):
    """Replicated (two sister chromatids) or unreplicated chromosome.
    alleles: list of (frac, text[, text2]) bands; text drawn beside the chromosome."""
    out = []
    if rep:
        off = w / 2 + gap / 2
        for i, s in enumerate((-off, off)):
            x, y = rot(cx + s, cy, cx, cy, ang)
            out.append(chromatid(x, y, L, color, ang, w, segs[i]))
        x0, y0 = rot(cx, cy - L / 2 + cen * L, cx, cy, ang)
        out.append(f'<ellipse cx="{x0:.1f}" cy="{y0:.1f}" rx="{w*0.55:.1f}" ry="{w*0.42:.1f}" fill="{INK}" opacity=".85" transform="rotate({ang} {x0:.1f} {y0:.1f})"/>')
    else:
        out.append(chromatid(cx, cy, L, color, ang, w, segs[0]))
        x0, y0 = rot(cx, cy - L / 2 + cen * L, cx, cy, ang)
        out.append(f'<ellipse cx="{x0:.1f}" cy="{y0:.1f}" rx="{w*0.42:.1f}" ry="{w*0.34:.1f}" fill="{INK}" opacity=".8" transform="rotate({ang} {x0:.1f} {y0:.1f})"/>')
    for al in alleles:
        frac, lab = al[0], al[1]
        out.append(band(cx, cy, L, frac, ang, w, gap, rep))
        half = (w + gap / 2) if rep else w / 2
        tx, ty = rot(cx + lab_side * (half + 7), cy - L / 2 + frac * L, cx, cy, ang)
        out.append(text(tx, ty + lab_size * 0.36, lab, lab_size, 800, lab_col, "middle", italic=True))
    return "".join(out)

def cell(cx, cy, rx, ry, nucleus=False, fill=CELL, stroke=CELLS):
    s = f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'
    if nucleus:
        s += f'<ellipse cx="{cx}" cy="{cy}" rx="{rx*0.72}" ry="{ry*0.72}" fill="#f3ead8" stroke="#a88b5b" stroke-width="1.2" stroke-dasharray="4 3"/>'
    return s

def centrosome(x, y):
    return (f'<circle cx="{x}" cy="{y}" r="5" fill="#e9a23b" stroke="#8a5a12" stroke-width="1"/>'
            + "".join(line(x, y, x + 9 * math.cos(math.radians(a)), y + 9 * math.sin(math.radians(a)), "#e9a23b", 0.8) for a in range(0, 360, 45)))

def spindle(px, py, targets, col="#9fb0b8"):
    return "".join(line(px, py, tx, ty, col, 0.8) for tx, ty in targets)

def box(x, y, w, h, fill="#fff", stroke=INK, rx=6, sw=1.2, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>'

def arrow(x1, y1, x2, y2, sw=2, col=INK):
    return line(x1, y1, x2, y2, col, sw, True)
