"""Build the Unit 4 cover in the design of the Unit 2 cover and write it into src/00-front.html.

Dark navy-purple page with soft glowing dots; outlined AP BIOLOGY pill; large gradient UNIT 4;
a circular frame (tick marks, curved text, labeled callouts, scale bar) around the dividing-cell
artwork from tools/cover_art.py; two inset circles; a round badge; the author between gold rules;
three feature pills. Page coordinates: 100 units per inch on an 8.5 x 11 in page.
Run: python3 tools/cover_art.py && python3 tools/cover_page.py
"""
import math, random
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FRONT = ROOT / "src" / "00-front.html"

# Artwork placement (cover_art.svg is 1000 x 820 units)
ART_W = 520                       # page units (5.2 in)
SC = ART_W / 1000
ART_X, RING_C, RING_R = 425 - ART_W / 2, (425, 640), 282
ART_Y = RING_C[1] - 820 * SC / 2

def art(x, y):
    return ART_X + x * SC, ART_Y + y * SC

def ring():
    cx, cy = RING_C
    s = [f'<circle cx="{cx}" cy="{cy}" r="{RING_R}" fill="url(#ringfill)" stroke="url(#ringstroke)" stroke-width="3"/>',
         f'<circle cx="{cx}" cy="{cy}" r="{RING_R + 14}" fill="none" stroke="#7a8cff" stroke-opacity="0.35" stroke-width="1.2"/>']
    for k in range(120):
        a = 2 * math.pi * k / 120
        L = 9 if k % 10 == 0 else 5
        x1, y1 = cx + (RING_R + 14) * math.cos(a), cy + (RING_R + 14) * math.sin(a)
        x2, y2 = cx + (RING_R + 14 + L) * math.cos(a), cy + (RING_R + 14 + L) * math.sin(a)
        s.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#9fb0ff" stroke-opacity="0.55" stroke-width="1"/>')
    r = RING_R + 32
    s.append(f'<path id="arcTop" d="M{cx - r * math.cos(math.radians(40)):.1f},{cy - r * math.sin(math.radians(40)):.1f} '
             f'A{r},{r} 0 0,1 {cx + r * math.cos(math.radians(40)):.1f},{cy - r * math.sin(math.radians(40)):.1f}" fill="none"/>')
    s.append('<text class="arc"><textPath href="#arcTop" startOffset="50%" text-anchor="middle">ANIMAL CELL &#183; DIVIDING (ANAPHASE)</textPath></text>')
    return "".join(s)

def inset(cx, cy, r, inner, label, top=True, color="#c77dff"):
    a0, a1 = (205, 335) if top else (155, 25)
    rr = r + 16 if top else r + 27
    p0 = (cx + rr * math.cos(math.radians(a0)), cy + rr * math.sin(math.radians(a0)))
    p1 = (cx + rr * math.cos(math.radians(a1)), cy + rr * math.sin(math.radians(a1)))
    sweep = 1 if top else 0   # bottom label runs left to right under the circle
    pid = f"arc{cx}{cy}"
    return (f'<circle cx="{cx}" cy="{cy}" r="{r + 6}" fill="#1a1440" stroke="{color}" stroke-width="3"/>'
            f'<clipPath id="clip{pid}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>'
            f'<g clip-path="url(#clip{pid})">{inner}</g>'
            f'<path id="{pid}" d="M{p0[0]:.1f},{p0[1]:.1f} A{rr},{rr} 0 0,{sweep} {p1[0]:.1f},{p1[1]:.1f}" fill="none"/>'
            f'<text class="arc small" fill="{color}"><textPath href="#{pid}" startOffset="50%" text-anchor="middle">{label}</textPath></text>')

def signaling_inset(cx, cy, r):
    """Close-up of a membrane receptor binding a signal molecule, with a relay protein inside."""
    s = f'<rect x="{cx - r}" y="{cy - r}" width="{2 * r}" height="{2 * r}" fill="url(#insetbg)"/>'
    my = cy + 8
    # membrane bilayer
    for row, yy in enumerate((my - 9, my + 9)):
        for i in range(-12, 13):
            x = cx + i * 8
            s += f'<circle cx="{x}" cy="{yy}" r="4" fill="#ffb3c7"/>'
            tail = 1 if row == 0 else -1
            s += f'<line x1="{x}" y1="{yy + tail * 3}" x2="{x}" y2="{my}" stroke="#f08aa8" stroke-width="1.2"/>'
    # receptor (blue, spanning the membrane) and ligand (gold)
    s += f'<rect x="{cx - 13}" y="{my - 30}" width="26" height="62" rx="11" fill="url(#rec)" filter="url(#gl)"/>'
    s += f'<path d="M{cx - 8},{my - 30} L{cx - 20},{my - 48} M{cx + 8},{my - 30} L{cx + 20},{my - 48}" stroke="url(#rec)" stroke-width="10" stroke-linecap="round"/>'
    s += f'<circle cx="{cx}" cy="{my - 44}" r="11" fill="url(#lig)" filter="url(#gl)"/>'
    for (dx, dy) in ((-48, -50), (40, -60), (58, -32)):
        s += f'<circle cx="{cx + dx}" cy="{my + dy}" r="7" fill="url(#lig)"/>'
    # relay protein inside, with a phosphate
    s += f'<ellipse cx="{cx + 26}" cy="{my + 48}" rx="20" ry="14" fill="#7ee0a3" filter="url(#gl)"/>'
    s += f'<circle cx="{cx + 42}" cy="{my + 38}" r="5" fill="#ff6b6b"/>'
    s += f'<path d="M{cx + 6},{my + 34} q6,10 14,8" stroke="#ffffff" stroke-width="2" fill="none"/>'
    return s

def callout(text, sub, lx, ly, px, py, side):
    anchor = "end" if side == "L" else "start"
    ex = lx + (8 if side == "L" else -8)
    return (f'<polyline points="{ex},{ly - 4} {px:.1f},{py:.1f}" fill="none" stroke="#ffffff" stroke-opacity="0.85" stroke-width="1.4"/>'
            f'<circle cx="{px:.1f}" cy="{py:.1f}" r="5.5" fill="#ffd35c" stroke="#1a1440" stroke-width="1.6"/>'
            f'<text x="{lx}" y="{ly}" class="co" text-anchor="{anchor}">{text}</text>'
            f'<text x="{lx}" y="{ly + 13}" class="cos" text-anchor="{anchor}">{sub}</text>')

def bokeh():
    random.seed(4)
    s = ""
    for _ in range(26):
        x, y, r = random.uniform(0, 850), random.uniform(0, 1100), random.uniform(6, 30)
        col = random.choice(["#4fd1ff", "#a77bff", "#ff7ad9", "#5ee0c0"])
        s += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="{col}" opacity="{random.uniform(0.08, 0.22):.2f}" filter="url(#blur)"/>'
    return s

def svg():
    defs = '''<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="0.35" y2="1"><stop offset="0" stop-color="#2a1c6e"/><stop offset="0.5" stop-color="#1b1652"/><stop offset="1" stop-color="#101538"/></linearGradient>
  <radialGradient id="glow" cx="50%" cy="58%" r="55%"><stop offset="0" stop-color="#6b3fc6" stop-opacity="0.55"/><stop offset="1" stop-color="#6b3fc6" stop-opacity="0"/></radialGradient>
  <radialGradient id="ringfill" cx="50%" cy="45%" r="60%"><stop offset="0" stop-color="#2f2678" stop-opacity="0.85"/><stop offset="1" stop-color="#18134a" stop-opacity="0.9"/></radialGradient>
  <linearGradient id="ringstroke" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5ab8ff"/><stop offset="1" stop-color="#b27bff"/></linearGradient>
  <linearGradient id="unit" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe066"/><stop offset="1" stop-color="#ff8a3d"/></linearGradient>
  <radialGradient id="insetbg" cx="50%" cy="40%" r="70%"><stop offset="0" stop-color="#3b2f86"/><stop offset="1" stop-color="#1a1440"/></radialGradient>
  <radialGradient id="lig" cx="35%" cy="30%" r="70%"><stop offset="0" stop-color="#fff2b3"/><stop offset="0.6" stop-color="#ffc23d"/><stop offset="1" stop-color="#e08a12"/></radialGradient>
  <linearGradient id="rec" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7fb6ff"/><stop offset="0.5" stop-color="#4b7fe8"/><stop offset="1" stop-color="#2c55b8"/></linearGradient>
  <filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6"/></filter>
  <filter id="gl" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur in="SourceAlpha" stdDeviation="2" result="b"/>
    <feSpecularLighting in="b" surfaceScale="3" specularConstant="0.8" specularExponent="20" lighting-color="#fff" result="s"><fePointLight x="-100" y="-200" z="300"/></feSpecularLighting>
    <feComposite in="s" in2="SourceAlpha" operator="in" result="s2"/><feComposite in="SourceGraphic" in2="s2" operator="arithmetic" k1="0" k2="1" k3="0.5" k4="0"/></filter>
  <filter id="shadow" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="0" dy="4" stdDeviation="5" flood-color="#000" flood-opacity="0.35"/></filter>
</defs>'''
    p = []
    p.append(f'<rect width="850" height="1100" fill="url(#bg)"/><rect width="850" height="1100" fill="url(#glow)"/>{bokeh()}')
    # title block
    p.append('<rect x="337" y="38" width="176" height="36" rx="18" fill="none" stroke="#f2b84b" stroke-width="2.4"/>'
             '<text x="425" y="63" class="pill" text-anchor="middle">AP<tspan font-size="11" dy="-7">&#174;</tspan><tspan dy="7"> BIOLOGY</tspan></text>')
    p.append('<text x="425" y="192" class="unit" text-anchor="middle" filter="url(#shadow)">UNIT 4</text>')
    p.append('<text x="425" y="252" class="ttl" text-anchor="middle">Cell Communication and Cell Cycle</text>')
    p.append('<text x="425" y="286" class="sub" text-anchor="middle"><tspan font-weight="800">The Comprehensive Study Guide:</tspan> lessons, diagrams, mind maps, practice</text>'
             '<text x="425" y="306" class="sub" text-anchor="middle">questions, and full answer explanations</text>')
    # badge
    p.append('<g filter="url(#shadow)"><circle cx="105" cy="390" r="52" fill="#ffc93c" stroke="#ffe9a6" stroke-width="2" stroke-dasharray="3 3"/></g>'
             '<text x="105" y="374" class="bdg" text-anchor="middle">ALIGNED TO</text><text x="105" y="400" class="bdgb" text-anchor="middle">AP</text>'
             '<text x="105" y="419" class="bdg" text-anchor="middle">CED</text>')
    # main ring + art
    p.append(ring())
    p.append(f'<image href="img/cover/cover_art.svg" x="{ART_X:.1f}" y="{ART_Y:.1f}" width="{ART_W}" height="{820 * SC:.1f}"/>')
    # callouts (points in artwork coordinates)
    co = [("Receptor", "signal reception", 118, 560, art(120, 329), "L"),
          ("Centrosome", "spindle pole", 118, 655, art(200, 430), "L"),
          ("Chromosomes", "pulled to the poles", 118, 760, art(345, 470), "L"),
          ("Spindle", "microtubules", 735, 610, art(640, 420), "R"),
          ("Mitochondrion", "ATP power", 735, 700, art(720, 610), "R"),
          ("Signal molecule", "ligand", 735, 790, art(960, 680), "R")]
    for t, sub, lx, ly, (px, py), side in co:
        p.append(callout(t, sub, lx, ly, px, py, side))
    # scale bar
    p.append('<line x1="575" y1="930" x2="655" y2="930" stroke="#ffffff" stroke-width="3"/><text x="615" y="948" class="cos" text-anchor="middle">10 &#181;m</text>')
    # insets
    p.append(inset(700, 430, 76, signaling_inset(700, 430, 76), "CELL SIGNALING", True, "#c77dff"))
    mic = ('<image href="img/micro/5_anaphase.jpg" x="{x}" y="{y}" width="{w}" height="{w}" preserveAspectRatio="xMidYMid slice"/>')
    p.append(inset(130, 920, 82, mic.format(x=48, y=838, w=164), "ONION ROOT TIP", False, "#7ee0a3"))
    # author with gold rules
    p.append('<line x1="190" y1="995" x2="240" y2="995" stroke="#f2b84b" stroke-width="2.4"/><line x1="610" y1="995" x2="660" y2="995" stroke="#f2b84b" stroke-width="2.4"/>'
             '<text x="425" y="1004" class="auth" text-anchor="middle">{{AUTHOR}}</text>')
    # feature pills
    pills = [("All 7 topics + 8 mind maps", "#ffc93c", 28, 232), ("75 MCQs + 175 vocabulary clues", "#c77dff", 278, 280), ("15 FRQs with scoring guides", "#4fd1ff", 576, 246)]
    for t, col, x, w in pills:
        p.append(f'<rect x="{x}" y="1032" width="{w}" height="38" rx="8" fill="#2a2468" stroke="#4a4396" stroke-width="1"/>'
                 f'<rect x="{x + 8}" y="1040" width="4" height="22" rx="2" fill="{col}"/>'
                 f'<text x="{x + 20}" y="1056" class="pt">{t}</text>')
    return f'<svg class="cv3" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 850 1100">{defs}{"".join(p)}</svg>'

STYLE = '''<style>
@font-face { font-family: "Fredoka"; font-weight: 600; src: url("img/fonts/fredoka-latin-600-normal.woff2") format("woff2"); }
@font-face { font-family: "Fredoka"; font-weight: 700; src: url("img/fonts/fredoka-latin-700-normal.woff2") format("woff2"); }
.cover3 { background: #101538; }
.cv3 { width: 8.5in; height: 11in; display: block; }
.cv3 .pill { font: 700 17px Fredoka, Inter, sans-serif; fill: #f2b84b; letter-spacing: 1.5px; }
.cv3 .unit { font: 700 124px Fredoka, Inter, sans-serif; fill: url(#unit); letter-spacing: 2px; }
.cv3 .ttl { font: 700 38px Fredoka, Inter, sans-serif; fill: #ffffff; }
.cv3 .sub { font: 500 14.5px Inter, sans-serif; fill: #e7e3ff; }
.cv3 .bdg { font: 800 11px Inter, sans-serif; fill: #2a1c6e; letter-spacing: 1px; }
.cv3 .bdgb { font: 700 27px Fredoka, Inter, sans-serif; fill: #2a1c6e; }
.cv3 .arc { font: 700 12px Inter, sans-serif; fill: #9fb0ff; letter-spacing: 3.5px; }
.cv3 .arc.small { font-size: 11px; letter-spacing: 3px; }
.cv3 .co { font: 700 14px Inter, sans-serif; fill: #ffffff; }
.cv3 .cos { font: 500 10.5px Inter, sans-serif; fill: #c9c3ff; }
.cv3 .auth { font: 700 25px Fredoka, Inter, sans-serif; fill: #ffffff; letter-spacing: 5px; }
.cv3 .pt { font: 600 13px Inter, sans-serif; fill: #ffffff; }
</style>'''

if __name__ == "__main__":
    h = FRONT.read_text()
    i = h.index('<section class="cover'); j = h.index("</section>", i) + len("</section>")
    h = h[:i] + f'<section class="cover cover3">{STYLE}{svg()}</section>' + h[j:]
    FRONT.write_text(h)
    print("cover written")
