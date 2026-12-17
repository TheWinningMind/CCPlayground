"""Draw the Unit 4 cover illustration (SVG) in the style of the Unit 2 cover:
a glossy, pastel 3D-style animal cell, here in late anaphase, with receptor proteins and
signal molecules on its membrane. Writes img/cover/cover_art.svg.
If img/cover/cover_art.png exists (for example an AI-generated replacement), the cover uses that instead.
Run: python3 tools/cover_art.py
"""
import math, random
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "img" / "cover" / "cover_art.svg"
W, H = 1000, 820
CX, CY = 500, 430
random.seed(11)

def blob(cx, cy, rx, ry, waves, amp, pinch=0.0, n=220):
    """Closed wavy outline; pinch narrows the waist (cleavage furrow)."""
    pts = []
    for i in range(n):
        t = 2 * math.pi * i / n
        r = 1 + amp * math.sin(waves * t) + 0.012 * math.sin(3 * t + 1)
        x = cx + rx * r * math.cos(t)
        y = cy + ry * r * math.sin(t)
        # pinch near the vertical axis
        k = math.exp(-((x - cx) / (rx * 0.22)) ** 2)
        y = cy + (y - cy) * (1 - pinch * k)
        pts.append(f"{x:.1f},{y:.1f}")
    return "M" + " L".join(pts) + " Z"

def defs():
    return '''<defs>
  <radialGradient id="cyto" cx="45%" cy="38%" r="70%">
    <stop offset="0" stop-color="#fbd3d8"/><stop offset="0.55" stop-color="#f3a9b6"/><stop offset="1" stop-color="#e07f9a"/></radialGradient>
  <linearGradient id="mem" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#f6b8ff"/><stop offset="0.5" stop-color="#c27bea"/><stop offset="1" stop-color="#9b5bd6"/></linearGradient>
  <radialGradient id="chrom" cx="35%" cy="30%" r="80%">
    <stop offset="0" stop-color="#c9a6ff"/><stop offset="0.45" stop-color="#7d4fe0"/><stop offset="1" stop-color="#3f23a6"/></radialGradient>
  <radialGradient id="mito" cx="40%" cy="35%" r="75%">
    <stop offset="0" stop-color="#ffd28a"/><stop offset="0.6" stop-color="#ff9a3c"/><stop offset="1" stop-color="#e2672a"/></radialGradient>
  <radialGradient id="ves" cx="35%" cy="30%" r="70%">
    <stop offset="0" stop-color="#ffffff" stop-opacity="0.95"/><stop offset="0.5" stop-color="#ffd6e4" stop-opacity="0.7"/><stop offset="1" stop-color="#f29ab6" stop-opacity="0.6"/></radialGradient>
  <radialGradient id="cent" cx="40%" cy="35%" r="70%">
    <stop offset="0" stop-color="#d8f6ff"/><stop offset="1" stop-color="#4fb3d9"/></radialGradient>
  <radialGradient id="lig" cx="35%" cy="30%" r="70%">
    <stop offset="0" stop-color="#fff2b3"/><stop offset="0.6" stop-color="#ffc23d"/><stop offset="1" stop-color="#e08a12"/></radialGradient>
  <linearGradient id="rec" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#7fb6ff"/><stop offset="0.5" stop-color="#4b7fe8"/><stop offset="1" stop-color="#2c55b8"/></linearGradient>
  <filter id="soft" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="14"/></filter>
  <filter id="gl" x="-10%" y="-10%" width="120%" height="120%">
    <feGaussianBlur in="SourceAlpha" stdDeviation="3" result="b"/>
    <feSpecularLighting in="b" surfaceScale="4" specularConstant="0.9" specularExponent="22" lighting-color="#ffffff" result="s">
      <fePointLight x="-200" y="-300" z="400"/></feSpecularLighting>
    <feComposite in="s" in2="SourceAlpha" operator="in" result="s2"/>
    <feComposite in="SourceGraphic" in2="s2" operator="arithmetic" k1="0" k2="1" k3="0.55" k4="0"/></filter>
  <filter id="shadow" x="-20%" y="-20%" width="140%" height="160%"><feDropShadow dx="0" dy="16" stdDeviation="16" flood-color="#b06aa0" flood-opacity="0.28"/></filter>
</defs>'''

def chromosome_v(x, y, ang, L, w=17):
    """Glossy V-shaped daughter chromosome, centromere at (x, y), arms trailing behind."""
    a = math.radians(ang)
    s = ""
    for spread in (-0.32, 0.32):
        b = a + spread
        x2, y2 = x + math.cos(b) * L, y + math.sin(b) * L
        mx, my = (x + x2) / 2 + math.sin(b) * 6, (y + y2) / 2 - math.cos(b) * 6
        s += (f'<path d="M{x:.1f},{y:.1f} Q{mx:.1f},{my:.1f} {x2:.1f},{y2:.1f}" stroke="url(#chrom)" stroke-width="{w}" '
              f'stroke-linecap="round" fill="none" filter="url(#gl)"/>')
        for k in range(1, 4):  # banding
            t = k / 4
            bx, by = x + (x2 - x) * t, y + (y2 - y) * t
            s += f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="{w * 0.32:.1f}" fill="#2c1680" opacity="0.18"/>'
    return s + f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{w * 0.55:.1f}" fill="#c9a6ff" filter="url(#gl)"/>'

def mitochondrion(x, y, ang, L=110, Wd=52):
    s = f'<g transform="rotate({ang} {x} {y})" filter="url(#gl)">'
    s += f'<rect x="{x - L / 2}" y="{y - Wd / 2}" width="{L}" height="{Wd}" rx="{Wd / 2}" fill="url(#mito)" stroke="#d65a1e" stroke-width="3"/>'
    path = f"M{x - L / 2 + 14},{y}"
    for i in range(7):
        xx = x - L / 2 + 14 + (L - 28) * (i + 0.5) / 7
        path += f" Q{xx:.1f},{y - Wd * 0.38 * (1 if i % 2 == 0 else -1):.1f} {x - L / 2 + 14 + (L - 28) * (i + 1) / 7:.1f},{y}"
    s += f'<path d="{path}" stroke="#ffe0a0" stroke-width="5" fill="none" stroke-linecap="round"/></g>'
    return s

def receptor(x, y, ang):
    """Y-shaped receptor protein sitting in the membrane, pointing outward along angle ang."""
    a = math.radians(ang)
    ox, oy = math.cos(a), math.sin(a)
    px, py = -oy, ox
    base = (x - ox * 14, y - oy * 14)
    stem = (x + ox * 22, y + oy * 22)
    arm1 = (stem[0] + ox * 26 + px * 18, stem[1] + oy * 26 + py * 18)
    arm2 = (stem[0] + ox * 26 - px * 18, stem[1] + oy * 26 - py * 18)
    s = (f'<path d="M{base[0]:.1f},{base[1]:.1f} L{stem[0]:.1f},{stem[1]:.1f} M{stem[0]:.1f},{stem[1]:.1f} L{arm1[0]:.1f},{arm1[1]:.1f} '
         f'M{stem[0]:.1f},{stem[1]:.1f} L{arm2[0]:.1f},{arm2[1]:.1f}" stroke="url(#rec)" stroke-width="12" stroke-linecap="round" fill="none" filter="url(#gl)"/>')
    lig = (stem[0] + ox * 34, stem[1] + oy * 34)
    return s + f'<circle cx="{lig[0]:.1f}" cy="{lig[1]:.1f}" r="10" fill="url(#lig)" filter="url(#gl)"/>'

def build():
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">', defs()]
    rx, ry = 410, 300
    s.append(f'<ellipse cx="{CX}" cy="{CY + 40}" rx="{rx * 0.95}" ry="{ry * 0.9}" fill="#d98bc0" opacity="0.35" filter="url(#soft)"/>')
    outer = blob(CX, CY, rx, ry, 26, 0.012, pinch=0.20)
    inner = blob(CX, CY, rx - 22, ry - 22, 26, 0.012, pinch=0.22)
    s.append(f'<g filter="url(#shadow)"><path d="{outer}" fill="url(#mem)"/></g>')
    s.append(f'<path d="{inner}" fill="url(#cyto)"/>')
    s.append(f'<path d="{inner}" fill="none" stroke="#ffffff" stroke-opacity="0.45" stroke-width="5"/>')
    # cytoplasm speckles
    for _ in range(170):
        t = random.uniform(0, 2 * math.pi); r = math.sqrt(random.random())
        x, y = CX + (rx - 50) * r * math.cos(t), CY + (ry - 60) * r * math.sin(t)
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{random.uniform(1.2, 3):.1f}" fill="#b4477a" opacity="{random.uniform(0.18, 0.4):.2f}"/>')
    # spindle fibres from the two centrosomes
    poles = [(CX - 300, CY), (CX + 300, CY)]
    for (px, py), d in zip(poles, (1, -1)):
        for k in range(-5, 6):
            ty = CY + k * 34
            s.append(f'<path d="M{px},{py} Q{px + d * 150},{py + k * 22} {CX + d * -10},{ty}" stroke="#ffffff" stroke-opacity="0.55" stroke-width="2.4" fill="none"/>')
        for k in range(16):
            a = 2 * math.pi * k / 16
            s.append(f'<line x1="{px}" y1="{py}" x2="{px + math.cos(a) * 46:.1f}" y2="{py + math.sin(a) * 46:.1f}" stroke="#ffffff" stroke-opacity="0.6" stroke-width="2"/>')
        s.append(f'<circle cx="{px}" cy="{py}" r="18" fill="url(#cent)" filter="url(#gl)"/>')
    # daughter chromosomes moving to the poles
    lens = [70, 70, 48, 48]
    ys = [-78, -26, 26, 78]
    for side, d in ((-1, 1), (1, -1)):
        for L, dy in zip(lens, ys):
            x = CX + side * 150
            ang = 180 if side == 1 else 0   # arms trail toward the cell centre; centromere leads to the pole
            s.append(chromosome_v(x + side * (abs(dy) * 0.25), CY + dy * 0.9, ang, L))
    # mitochondria and vesicles
    for x, y, ang in [(CX - 210, CY - 170, -20), (CX + 220, CY + 175, 15), (CX - 150, CY + 190, 10), (CX + 175, CY - 180, -8)]:
        s.append(mitochondrion(x, y, ang))
    for x, y, r in [(CX - 300, CY - 110, 20), (CX + 330, CY - 70, 16), (CX + 300, CY + 120, 22), (CX - 320, CY + 120, 15), (CX - 40, CY - 220, 14), (CX + 40, CY + 225, 17)]:
        s.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#ves)" stroke="#ffffff" stroke-opacity="0.8" stroke-width="2"/>')
    # receptor proteins on the membrane, each with a bound signal molecule
    for t in (200, 235, 300, 330, 20, 55, 150, 125):
        a = math.radians(t)
        x, y = CX + (rx - 6) * math.cos(a), CY + (ry - 6) * math.sin(a)
        if abs(x - CX) < 90:
            continue
        s.append(receptor(x, y, t))
    # free signal molecules approaching
    for x, y in [(CX - 420, CY - 300), (CX + 430, CY - 290), (CX + 460, CY + 250), (CX - 450, CY + 260), (CX - 380, CY - 345), (CX + 380, CY + 330)]:
        s.append(f'<circle cx="{x}" cy="{y}" r="12" fill="url(#lig)" filter="url(#gl)"/>')
    s.append("</svg>")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(s))

if __name__ == "__main__":
    build(); print("wrote", OUT)
