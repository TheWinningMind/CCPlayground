"""Build the Unit 4 cover in a premium test-prep style and write it into src/00-front.html.

Navy page with a glowing DNA helix and molecular network; gold banner; huge condensed
AP BIOLOGY title; gold UNIT 4; feature list with gold icons; a gold seal; a microscope-view
circle with the fluorescence spindle; the dividing-cell artwork; author strip with tagline.
Page coordinates: 100 units per inch on an 8.5 x 11 in page.
Run: python3 tools/cover_art.py && python3 tools/cover_testprep.py
(The Unit 2-style cover is still available: run python3 tools/cover_page.py instead.)
"""
import math, random
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FRONT = ROOT / "src" / "00-front.html"
GOLD, GOLD2 = "#f5c542", "#e0a11b"

def helix(x0, y0, x1, y1, turns=3.2, amp=46, n=260):
    """Glowing double helix along the line (x0,y0)->(x1,y1)."""
    dx, dy = x1 - x0, y1 - y0
    L = math.hypot(dx, dy); ux, uy = dx / L, dy / L; px, py = -uy, ux
    a, b, rungs = [], [], []
    for i in range(n + 1):
        t = i / n; ph = 2 * math.pi * turns * t
        cx, cy = x0 + dx * t, y0 + dy * t
        p1 = (cx + px * amp * math.sin(ph), cy + py * amp * math.sin(ph))
        p2 = (cx - px * amp * math.sin(ph), cy - py * amp * math.sin(ph))
        a.append(f"{p1[0]:.1f},{p1[1]:.1f}"); b.append(f"{p2[0]:.1f},{p2[1]:.1f}")
        if i % 9 == 0:
            op = 0.25 + 0.35 * abs(math.cos(ph))
            rungs.append(f'<line x1="{p1[0]:.1f}" y1="{p1[1]:.1f}" x2="{p2[0]:.1f}" y2="{p2[1]:.1f}" stroke="#7cc7ff" stroke-width="2" opacity="{op:.2f}"/>')
    s = "".join(rungs)
    for pts in (a, b):
        s += f'<polyline points="{" ".join(pts)}" fill="none" stroke="#5ab8ff" stroke-width="3.2" opacity="0.75" filter="url(#glow)"/>'
    return f'<g opacity="0.8">{s}</g>'

def network():
    random.seed(7)
    pts = [(random.uniform(420, 850), random.uniform(80, 520)) for _ in range(34)]
    s = ""
    for i, p in enumerate(pts):
        for q in pts[i + 1:]:
            d = math.hypot(p[0] - q[0], p[1] - q[1])
            if d < 95:
                s += f'<line x1="{p[0]:.0f}" y1="{p[1]:.0f}" x2="{q[0]:.0f}" y2="{q[1]:.0f}" stroke="#3d7bd6" stroke-width="1" opacity="{0.35 - d / 400:.2f}"/>'
        s += f'<circle cx="{p[0]:.0f}" cy="{p[1]:.0f}" r="2.6" fill="#7cc7ff" opacity="0.6"/>'
    return s

def icon(kind, x, y):
    """Gold outline icon in a 46x46 rounded square at (x, y)."""
    g = f'<rect x="{x}" y="{y}" width="46" height="46" rx="9" fill="#0f1d40" stroke="{GOLD}" stroke-width="2.2"/>'
    c = x + 23; m = y + 23
    st = f'stroke="{GOLD}" stroke-width="2.2" fill="none" stroke-linecap="round" stroke-linejoin="round"'
    if kind == "book":
        g += f'<path d="M{c - 13},{m - 11} h10 a4,4 0 0 1 3,2 v20 a4,4 0 0 0 -3,-2 h-10 z M{c + 13},{m - 11} h-10 a4,4 0 0 0 -3,2 v20 a4,4 0 0 1 3,-2 h10 z" {st}/>'
    elif kind == "check":
        g += f'<rect x="{c - 11}" y="{m - 13}" width="22" height="27" rx="3" {st}/><path d="M{c - 6},{m - 4} l3,3 5,-6 M{c - 6},{m + 6} h12" {st}/>'
    elif kind == "map":
        g += f'<circle cx="{c}" cy="{m}" r="5" {st}/>' + "".join(
            f'<line x1="{c + 5 * math.cos(a):.1f}" y1="{m + 5 * math.sin(a):.1f}" x2="{c + 13 * math.cos(a):.1f}" y2="{m + 13 * math.sin(a):.1f}" {st}/><circle cx="{c + 15 * math.cos(a):.1f}" cy="{m + 15 * math.sin(a):.1f}" r="2.5" fill="{GOLD}"/>'
            for a in [math.radians(k) for k in (30, 150, 270, 90)])
    elif kind == "shield":
        g += f'<path d="M{c},{m - 14} l12,5 v7 c0,8 -6,13 -12,16 c-6,-3 -12,-8 -12,-16 v-7 z" {st}/><path d="M{c - 5},{m} l4,4 7,-8" {st}/>'
    return g

def feature(kind, x, y, line1, line2):
    return (icon(kind, x, y) + f'<line x1="{x + 58}" y1="{y + 54}" x2="{x + 330}" y2="{y + 54}" stroke="#2d4a85" stroke-width="1"/>'
            f'<text x="{x + 60}" y="{y + 20}" class="f1">{line1}</text><text x="{x + 60}" y="{y + 41}" class="f2">{line2}</text>')

def svg():
    defs = f'''<defs>
  <radialGradient id="bgr" cx="70%" cy="40%" r="85%"><stop offset="0" stop-color="#14306b"/><stop offset="0.55" stop-color="#0b1a3d"/><stop offset="1" stop-color="#050c20"/></radialGradient>
  <linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe27a"/><stop offset="0.5" stop-color="{GOLD}"/><stop offset="1" stop-color="{GOLD2}"/></linearGradient>
  <linearGradient id="goldh" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{GOLD2}"/><stop offset="0.5" stop-color="#ffe27a"/><stop offset="1" stop-color="{GOLD2}"/></linearGradient>
  <linearGradient id="white" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#dfe7f5"/></linearGradient>
  <radialGradient id="scope" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#0d2a52"/><stop offset="1" stop-color="#030812"/></radialGradient>
  <linearGradient id="ring" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffe27a"/><stop offset="0.5" stop-color="#5ab8ff"/><stop offset="1" stop-color="{GOLD2}"/></linearGradient>
  <filter id="glow" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
  <filter id="softglow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="18"/></filter>
  <filter id="cyan"><feColorMatrix type="matrix" values="0.25 0 0 0 0  0.85 0 0 0 0.02  1.05 0 0 0 0.06  0 0 0 1 0"/></filter>
  <filter id="drop" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="6" stdDeviation="8" flood-color="#000" flood-opacity="0.55"/></filter>
  <clipPath id="scopeclip"><circle cx="640" cy="625" r="156"/></clipPath>
</defs>'''
    p = [f'<rect width="850" height="1100" fill="url(#bgr)"/>', network(), helix(560, -20, 860, 560)]
    # top banner
    p.append(f'<rect x="28" y="22" width="794" height="46" rx="6" fill="url(#goldh)"/>'
             '<text x="425" y="54" class="ban" text-anchor="middle">75 AP-STYLE MCQs &#8226; 15 FRQs &#8226; 175 VOCABULARY CLUES</text>')
    # title
    p.append('<text x="36" y="214" class="ap" filter="url(#drop)">AP</text>'
             f'<line x1="190" y1="128" x2="812" y2="128" stroke="{GOLD}" stroke-width="3"/>'
             '<text x="194" y="174" class="kick">COMPREHENSIVE STUDY GUIDE</text>')
    p.append('<text x="34" y="436" class="bio" textLength="776" lengthAdjust="spacingAndGlyphs" filter="url(#drop)">BIOLOGY</text>')
    p.append('<text x="38" y="530" class="unit">UNIT 4</text>')
    p.append('<text x="40" y="585" class="sub">CELL COMMUNICATION</text><text x="40" y="635" class="sub">&amp; CELL CYCLE</text>')
    # description
    desc = ["Advanced Placement Biology guide to Topics 4.1&#8211;4.7:",
            "signaling pathways, feedback, mitosis and cell-cycle",
            "control, with labeled diagrams, real micrographs,",
            "mind maps, and full answer explanations."]
    for i, t in enumerate(desc):
        p.append(f'<text x="40" y="{672 + i * 20}" class="desc">{t}</text>')
    # features
    feats = [("book", "Topics 4.1&#8211;4.7", "Complete illustrated lessons"),
             ("check", "75 MCQs + 15 FRQs", "AP exam style, with scoring guides"),
             ("map", "8 Mind Maps + 18 Comparisons", "Plus 175 Who Am I? clues"),
             ("shield", "Full Answer Explanations", "Every question, every point")]
    for i, (k, a, b) in enumerate(feats):
        p.append(feature(k, 40, 762 + i * 60, a, b))
    # microscope-view circle with the fluorescence spindle
    p.append('<circle cx="640" cy="625" r="196" fill="#2b74d6" opacity="0.28" filter="url(#softglow)"/>')
    p.append('<circle cx="640" cy="625" r="167" fill="none" stroke="url(#ring)" stroke-width="7"/>'
             '<circle cx="640" cy="625" r="157" fill="#000000"/>')
    p.append('<g clip-path="url(#scopeclip)"><image href="img/cover/spindle_feathered.png" x="452" y="552" width="376" height="133" '
             'preserveAspectRatio="xMidYMid meet"/></g>')
    p.append('<circle cx="640" cy="625" r="157" fill="none" stroke="#ffffff" stroke-opacity="0.15" stroke-width="1"/>'
             '<line x1="640" y1="470" x2="640" y2="780" stroke="#ffffff" stroke-opacity="0.08"/><line x1="485" y1="625" x2="795" y2="625" stroke="#ffffff" stroke-opacity="0.08"/>')
    # dividing-cell artwork in front, overlapping the lower edge of the scope
    p.append('<image href="img/cover/cover_art.svg" x="470" y="745" width="330" height="271" filter="url(#drop)"/>')
    # seal
    p.append(f'<g filter="url(#drop)"><circle cx="752" cy="452" r="74" fill="url(#gold)"/>'
             f'<circle cx="752" cy="452" r="64" fill="none" stroke="#7a4b00" stroke-width="1.6" stroke-dasharray="4 3"/></g>'
             '<text x="752" y="436" class="seal1" text-anchor="middle">169</text>'
             '<text x="752" y="462" class="seal2" text-anchor="middle">PAGES</text>'
             '<text x="752" y="482" class="seal3" text-anchor="middle">FULL COLOR</text>'
             '<text x="752" y="503" class="seal3" text-anchor="middle">&#9733; &#9733; &#9733;</text>')
    # author strip
    p.append('<rect x="0" y="1010" width="850" height="90" fill="#050b1d" opacity="0.85"/>'
             f'<line x1="0" y1="1010" x2="850" y2="1010" stroke="{GOLD}" stroke-width="2"/>')
    p.append(f'<g transform="translate(206 1030)"><circle cx="18" cy="18" r="17" fill="none" stroke="{GOLD}" stroke-width="2.2"/>'
             f'<path d="M18,4 v28 M8,10 q10,8 20,0 M8,26 q10,-8 20,0" stroke="{GOLD}" stroke-width="2" fill="none"/></g>')
    p.append('<text x="250" y="1060" class="auth">{{AUTHOR}}</text>'
             '<text x="425" y="1086" class="tag" text-anchor="middle">LEARN &#9733; PRACTICE &#9733; REVIEW &#9733; SUCCEED</text>')
    return f'<svg class="cv4" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 850 1100">{defs}{"".join(p)}</svg>'

STYLE = '''<style>
@font-face { font-family: "Oswald"; font-weight: 500; src: url("img/fonts/oswald-latin-500-normal.woff2") format("woff2"); }
@font-face { font-family: "Oswald"; font-weight: 600; src: url("img/fonts/oswald-latin-600-normal.woff2") format("woff2"); }
@font-face { font-family: "Oswald"; font-weight: 700; src: url("img/fonts/oswald-latin-700-normal.woff2") format("woff2"); }
.cover4 { background: #050c20; }
.cv4 { width: 8.5in; height: 11in; display: block; }
.cv4 .ban { font: 700 21px Oswald, Inter, sans-serif; fill: #0b1a3d; letter-spacing: 1px; }
.cv4 .ap { font: 700 150px/1 Oswald, Inter, sans-serif; fill: url(#white); }
.cv4 .kick { font: 600 20px Oswald, Inter, sans-serif; fill: #9ec9ff; letter-spacing: 5px; }
.cv4 .bio { font: 700 236px/1 Oswald, Inter, sans-serif; fill: url(#white); }
.cv4 .unit { font: 700 106px/1 Oswald, Inter, sans-serif; fill: url(#gold); letter-spacing: 2px; }
.cv4 .sub { font: 600 46px/1 Oswald, Inter, sans-serif; fill: #ffffff; letter-spacing: 1px; }
.cv4 .desc { font: 500 14.2px Inter, sans-serif; fill: #d6e2f5; }
.cv4 .f1 { font: 700 16.5px Inter, sans-serif; fill: #ffffff; }
.cv4 .f2 { font: 500 13px Inter, sans-serif; fill: #b9c8e6; }
.cv4 .seal1 { font: 700 44px/1 Oswald, Inter, sans-serif; fill: #0b1a3d; }
.cv4 .seal2 { font: 700 20px Oswald, Inter, sans-serif; fill: #0b1a3d; letter-spacing: 2px; }
.cv4 .seal3 { font: 700 12px Inter, sans-serif; fill: #0b1a3d; letter-spacing: 1.5px; }
.cv4 .auth { font: 700 30px Oswald, Inter, sans-serif; fill: #ffffff; letter-spacing: 7px; }
.cv4 .tag { font: 600 12px Inter, sans-serif; fill: #f5c542; letter-spacing: 4px; }
</style>'''

if __name__ == "__main__":
    h = FRONT.read_text()
    i = h.index('<section class="cover'); j = h.index("</section>", i) + len("</section>")
    h = h[:i] + f'<section class="cover cover4">{STYLE}{svg()}</section>' + h[j:]
    FRONT.write_text(h)
    print("cover written")
