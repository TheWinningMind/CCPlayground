import sys, math; sys.path.insert(0, ".")
from svglib import *
OUT = "../img/dg/"
TEAL = "#0b5d6b"; PUR = "#7a3d9a"; ORA = "#e08a00"

def axes(s, X0, Y0, W, H, xt, yt, xr, yr, xl, yl):
    """xr=(min,max,step) yr=(min,max,step); returns mapping funcs"""
    fx = lambda v: X0 + (v - xr[0]) / (xr[1] - xr[0]) * W
    fy = lambda v: Y0 - (v - yr[0]) / (yr[1] - yr[0]) * H
    for v in frange(*yr):
        s.add(line(X0, fy(v), X0 + W, fy(v), "#e3e8ea", 1))
        s.add(line(X0 - 5, fy(v), X0, fy(v))); s.add(text(X0 - 9, fy(v) + 4, yl(v), 11, 600, INK, "end"))
    for v in frange(*xr):
        s.add(line(fx(v), Y0, fx(v), Y0 + 5)); s.add(text(fx(v), Y0 + 19, xl(v), 11, 600))
    s.add(line(X0, Y0, X0 + W, Y0, INK, 1.6)); s.add(line(X0, Y0, X0, Y0 - H, INK, 1.6))
    s.add(text(X0 + W / 2, Y0 + 40, xt, 12, 800))
    s.add(f'<text transform="translate({X0-48} {Y0-H/2}) rotate(-90)" font-size="12" font-weight="800" text-anchor="middle" fill="{INK}">{yt}</text>')
    return fx, fy

def frange(a, b, st):
    v = a
    while v <= b + 1e-9: yield v; v += st

# ---------- D21 temperature-dependent sex determination ----------
s = SVG(720, 360, "#fff")
fx, fy = axes(s, 90, 290, 440, 240, "Egg incubation temperature (°C)", "Hatchlings that are female (%)",
              (24, 36, 2), (0, 100, 20), lambda v: f"{v:g}", lambda v: f"{v:g}")
def logistic(t, piv, k): return 100 / (1 + math.exp(-k * (t - piv)))
turt = [(t / 4, logistic(t / 4, 29.2, 2.2)) for t in range(96, 145)]
s.add(f'<polyline points="{" ".join(f"{fx(t):.1f},{fy(p):.1f}" for t, p in turt)}" fill="none" stroke="{MOM}" stroke-width="3"/>')
def gator(t):  # female at low and high, male at middle
    return 100 - 100 * math.exp(-((t - 32.8) ** 2) / (2 * 0.9 ** 2))
al = [(t / 4, gator(t / 4)) for t in range(112, 145)]
s.add(f'<polyline points="{" ".join(f"{fx(t):.1f},{fy(p):.1f}" for t, p in al)}" fill="none" stroke="{ORA}" stroke-width="3" stroke-dasharray="8 4"/>')
s.add(line(fx(24), fy(50), fx(36), fy(50), DAD, 2.5, dash="2 4"))
for t, p in [(26, 1), (27.5, 6), (28.5, 26), (29.5, 61), (30.5, 92), (32, 100)]:
    s.add(f'<circle cx="{fx(t):.1f}" cy="{fy(p):.1f}" r="4" fill="{MOM}"/>')
s.add(line(fx(29.2), fy(0), fx(29.2), fy(50), "#888", 1, dash="3 3"))
s.add(text(fx(29.2) + 4, fy(4), "pivotal temperature", 9.5, 700, "#555", "start"))
# legend
lx = 548
s.add(line(lx, 70, lx + 30, 70, MOM, 3)); s.add(text(lx + 36, 74, "Red-eared slider turtle", 10.5, 700, INK, "start"))
s.add(line(lx, 96, lx + 30, 96, ORA, 3, dash="8 4")); s.add(text(lx + 36, 100, "American alligator", 10.5, 700, INK, "start"))
s.add(line(lx, 122, lx + 30, 122, DAD, 2.5, dash="2 4")); s.add(text(lx + 36, 126, "Species with sex", 10.5, 700, INK, "start"))
s.add(text(lx + 36, 140, "chromosomes (XY/ZW)", 10.5, 700, INK, "start"))
s.add(ctext(lx + 70, 190, ["Same genotype,", "different sex,", "depending on", "temperature"], 11, 800, TEAL))
s.save(OUT + "d21_tsd.svg")

# ---------- D22 norms of reaction (Achillea clones) ----------
s = SVG(720, 340, "#fff")
fx, fy = axes(s, 100, 270, 420, 220, "Growing site (altitude)", "Mean plant height (cm)",
              (0, 2, 1), (0, 80, 20), lambda v: ["Low (30 m)", "Mid (1,400 m)", "High (3,050 m)"][int(v)], lambda v: f"{v:g}")
clones = [("Clone 1", [62, 30, 12], TEAL, None), ("Clone 2", [45, 58, 20], MOM, "7 4"), ("Clone 3", [52, 18, 40], ORA, "2 4")]
for name, ys, c, d in clones:
    pts = " ".join(f"{fx(i):.1f},{fy(v):.1f}" for i, v in enumerate(ys))
    s.add(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="3"' + (f' stroke-dasharray="{d}"' if d else "") + "/>")
    for i, v in enumerate(ys): s.add(f'<circle cx="{fx(i):.1f}" cy="{fy(v):.1f}" r="5" fill="{c}"/>')
for k, (name, ys, c, d) in enumerate(clones):
    y = 70 + k * 26
    s.add(line(548, y, 580, y, c, 3, dash=d)); s.add(text(588, y + 4, name, 11, 800, INK, "start"))
s.add(ctext(612, 175, ["Each clone is ONE", "genotype grown as", "cuttings at all", "three sites"], 10.5, 700, "#555"))
s.add(ctext(612, 250, ["Lines cross: no genotype", "is 'tallest' everywhere"], 10.5, 800, TEAL))
s.save(OUT + "d22_reaction_norm.svg")

# ---------- D23 water buttercup ----------
s = SVG(720, 330, "#fff")
s.add(f'<rect x="0" y="150" width="720" height="180" fill="#d7ecf6"/>')
s.add(line(0, 150, 720, 150, "#4a90b8", 2.5))
s.add(text(700, 170, "water surface", 11, 700, "#2b6f93", "end"))
s.add(f'<path d="M300 330 C305 260 295 200 302 150 C306 110 300 80 304 40" fill="none" stroke="#3f7d2c" stroke-width="5"/>')
# aerial broad lobed leaves
def lobed(cx, cy, r, ang):
    pts = []
    for i in range(0, 361, 10):
        a = math.radians(i)
        rr = r * (0.75 + 0.25 * abs(math.cos(2.5 * a)))
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a) * 0.8))
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="#6fbf4a" stroke="#2f6b1e" stroke-width="1.5" transform="rotate({ang} {cx} {cy})"/>'
s.add(line(302, 90, 360, 72, "#3f7d2c", 3)); s.add(lobed(392, 64, 32, -10))
s.add(line(302, 120, 248, 104, "#3f7d2c", 3)); s.add(lobed(218, 98, 30, 10))
s.add(f'<circle cx="304" cy="34" r="10" fill="#fff" stroke="#bbb"/><circle cx="304" cy="34" r="4" fill="#f4c430"/>')
# submerged dissected leaves
def dissected(x0, y0, dirx):
    out = []
    for k in range(7):
        a = math.radians(-40 + k * 13) if dirx > 0 else math.radians(180 + 40 - k * 13)
        x1 = x0 + 70 * math.cos(a); y1 = y0 + 70 * math.sin(a) + 30
        out.append(line(x0, y0, x1, y1, "#3c8a3a", 1.6))
        for j in (0.5, 0.75):
            xm, ym = x0 + (x1 - x0) * j, y0 + (y1 - y0) * j
            out.append(line(xm, ym, xm + 12 * dirx, ym + 10, "#3c8a3a", 1.2))
    return "".join(out)
s.add(dissected(300, 205, 1)); s.add(dissected(302, 265, -1))
s.add(leader(450, 60, 422, 62, "Aerial leaves: broad, lobed", 11.5, "start"))
s.add(text(460, 76, "(reduce water loss, catch light)", 10, 600, "#555", "start"))
s.add(leader(450, 230, 352, 228, "Submerged leaves: thin, finely divided", 11.5, "start"))
s.add(text(460, 246, "(large surface area for gas exchange; resist currents)", 10, 600, "#555", "start"))
s.add(ctext(110, 60, ["ONE plant", "ONE genotype", "TWO leaf phenotypes"], 13, 900, TEAL))
s.save(OUT + "d23_buttercup.svg")
print("ok")
