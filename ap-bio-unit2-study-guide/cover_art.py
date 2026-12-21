"""Cover art for the Unit 1 cover, in the same visual language as the Unit 5 cover.

water_cluster(): a shaded, depth-sorted 3D ball-and-stick cluster of water molecules arranged
as in ice (each O has four tetrahedral neighbours and exactly two H), with amber dashed hydrogen
bonds, partial-charge labels, a soft glow and floating particles.
seal(): the gold "AIM FOR A 5" starburst (5 is the top AP score).
"""
import math
import random

def _rot(p, rx, ry, rz):
    x, y, z = p
    c, s = math.cos(rx), math.sin(rx); y, z = y * c - z * s, y * s + z * c
    c, s = math.cos(ry), math.sin(ry); x, z = x * c + z * s, -x * s + z * c
    c, s = math.cos(rz), math.sin(rz); x, y = x * c - y * s, x * s + y * c
    return x, y, z

def water_cluster(cls="hero", W=400, H=760, seed=7, atom=1.0):
    k = 1 / math.sqrt(3)
    T = [(k, k, k), (k, -k, -k), (-k, k, -k), (-k, -k, k)]          # tetrahedral bond directions
    # Diamond-lattice oxygens (the ice Ih/Ic network) by breadth-first search from the origin.
    nodes = {(0.0, 0.0, 0.0): 0}; order = [((0.0, 0.0, 0.0), 0)]
    key = lambda p: tuple(round(v, 4) for v in p)
    i = 0
    while i < len(order) and len(order) < 400:
        p, sub = order[i]; i += 1
        sgn = 1 if sub == 0 else -1
        for t in T:
            q = key((p[0] + sgn * t[0], p[1] + sgn * t[1], p[2] + sgn * t[2]))
            if q not in nodes and max(abs(v) for v in q) < 4:
                nodes[q] = 1 - sub; order.append((q, 1 - sub))
    ang = (math.radians(24), math.radians(38), math.radians(8))
    rot = {p: _rot(p, *ang) for p in nodes}
    # keep a tall ellipsoid of molecules
    keep = [p for p in nodes if (rot[p][0] / 1.75) ** 2 + (rot[p][1] / 3.4) ** 2 + (rot[p][2] / 1.6) ** 2 <= 1]
    kept = set(keep)
    rnd = random.Random(seed)
    # Hydrogens (ice rules): each O carries exactly two H, each pointing along one of its four bonds;
    # an O-H...O edge inside the cluster gets one H only.
    hcount = {p: 0 for p in keep}; donors = []      # (O, direction, acceptor or None)
    edges = []
    for p in keep:
        sgn = 1 if nodes[p] == 0 else -1
        for t in T:
            q = key((p[0] + sgn * t[0], p[1] + sgn * t[1], p[2] + sgn * t[2]))
            if q in kept and p < q: edges.append((p, q, tuple(sgn * v for v in t)))
    rnd.shuffle(edges)
    used = set()
    for p, q, d in edges:
        if hcount[p] < 2 and rnd.random() < 0.5 or hcount[q] >= 2 and hcount[p] < 2:
            donors.append((p, d, q)); hcount[p] += 1; used.add((p, d))
        elif hcount[q] < 2:
            donors.append((q, tuple(-v for v in d), p)); hcount[q] += 1; used.add((q, tuple(-v for v in d)))
    for p in keep:                                    # dangling H on the surface
        sgn = 1 if nodes[p] == 0 else -1
        dirs = [tuple(sgn * v for v in t) for t in T]; rnd.shuffle(dirs)
        for d in dirs:
            if hcount[p] >= 2: break
            if (p, d) in used: continue
            q = key((p[0] + d[0], p[1] + d[1], p[2] + d[2]))
            if q in kept: continue
            donors.append((p, d, None)); hcount[p] += 1; used.add((p, d))

    ys = [rot[p][1] for p in keep]; xs = [rot[p][0] for p in keep]
    s = min((H - 90) / (max(ys) - min(ys) + 0.7), (W - 60) / (max(xs) - min(xs) + 0.7))
    cx, cy = W / 2 - s * (max(xs) + min(xs)) / 2, H / 2 - s * (max(ys) + min(ys)) / 2
    D = 9.0
    def proj(p3):
        x, y, z = p3; f = D / (D - z)
        return cx + s * x * f, cy + s * y * f, z, f

    items = []
    for p in keep:
        items.append((rot[p][2], "O", proj(rot[p])))
    for p, d, q in donors:
        h3 = _rot((p[0] + 0.36 * d[0], p[1] + 0.36 * d[1], p[2] + 0.36 * d[2]), *ang)
        o = proj(rot[p]); h = proj(h3)
        items.append((h3[2], "H", h))
        items.append(((rot[p][2] + h3[2]) / 2 - 0.02, "OH", (o, h)))
        if q is not None:
            a3 = _rot((p[0] + 0.78 * d[0], p[1] + 0.78 * d[1], p[2] + 0.78 * d[2]), *ang)
            items.append(((h3[2] + a3[2]) / 2 - 0.03, "HB", (h, proj(a3))))
    items.sort(key=lambda t: t[0])
    zmin, zmax = min(t[0] for t in items), max(t[0] for t in items)
    depth = lambda z: (z - zmin) / (zmax - zmin + 1e-9)

    out = [f'<svg class="{cls}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg"><defs>'
           '<radialGradient id="wglow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#2fb5c0" stop-opacity=".40"/><stop offset=".55" stop-color="#1a6f80" stop-opacity=".15"/><stop offset="1" stop-color="#0d2b33" stop-opacity="0"/></radialGradient>'
           '<radialGradient id="gO" cx="35%" cy="30%" r="70%"><stop offset="0" stop-color="#ffd2c9"/><stop offset=".35" stop-color="#ff5a45"/><stop offset="1" stop-color="#8f1a10"/></radialGradient>'
           '<radialGradient id="gH" cx="35%" cy="30%" r="70%"><stop offset="0" stop-color="#ffffff"/><stop offset=".45" stop-color="#e3f1f4"/><stop offset="1" stop-color="#7f9fa8"/></radialGradient>'
           '</defs>']
    for k2 in range(3):
        out.append(f'<ellipse cx="{W / 2:.0f}" cy="{H * (k2 + .5) / 3:.0f}" rx="{W * .55:.0f}" ry="{H * .3:.0f}" fill="url(#wglow)"/>')
    for _ in range(60):
        x, y, r = rnd.uniform(8, W - 8), rnd.uniform(8, H - 8), rnd.choice([1.2, 1.6, 2.2, 3])
        out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#{rnd.choice(["b9d3d8", "f2b33d", "7ff0ea"])}" opacity="{rnd.uniform(.25, .7):.2f}"/>')
    ro, rh = 0.2 * s * atom, 0.115 * s * atom
    label_done = {"O": False, "H": False}
    for z, kind, d in items:
        t = depth(z); op = 0.5 + 0.5 * t
        if kind == "O":
            x, y, _, f = d
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{ro * f:.1f}" fill="url(#gO)" opacity="{op:.2f}"/>')
        elif kind == "H":
            x, y, _, f = d
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rh * f:.1f}" fill="url(#gH)" opacity="{op:.2f}"/>')
        elif kind == "OH":
            (x1, y1, _, f1), (x2, y2, _, f2) = d
            out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#d9e8ec" stroke-width="{0.075 * s * f1 * atom:.1f}" stroke-linecap="round" opacity="{op:.2f}"/>')
        else:
            (x1, y1, _, f1), (x2, y2, _, f2) = d
            out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#f2b33d" stroke-width="{0.045 * s * f1:.1f}" stroke-dasharray="{0.07 * s:.1f} {0.06 * s:.1f}" stroke-linecap="round" opacity="{0.35 + 0.65 * t:.2f}"/>')
    # partial-charge labels on the front-most O and one of its H
    os_ = [it for it in items if it[1] == "O" and depth(it[0]) > 0.45]   # a near molecule on the left edge
    front_o = min(os_, key=lambda it: it[2][0])[2]
    hs = [it[2] for it in items if it[1] == "H"]
    near_h = min(hs, key=lambda h: (h[0] - front_o[0]) ** 2 + (h[1] - front_o[1]) ** 2)
    def tag(x, y, txt):
        return (f'<text x="{x:.0f}" y="{y:.0f}" font-family="Inter" font-weight="800" font-size="{0.25 * s:.0f}" fill="#f2b33d" '
                f'stroke="#0d2b33" stroke-width="3" paint-order="stroke" text-anchor="middle">{txt}</text>')
    dx, dy = near_h[0] - front_o[0], near_h[1] - front_o[1]; n = math.hypot(dx, dy) or 1
    out.append(tag(front_o[0] - dx / n * ro * 1.9, front_o[1] - dy / n * ro * 1.9 + 0.09 * s, "\u03b4\u2212"))
    out.append(tag(near_h[0] + dx / n * rh * 2.4, near_h[1] + dy / n * rh * 2.4 + 0.09 * s, "\u03b4+"))
    out.append("</svg>")
    return "".join(out)

def seal(cls="seal", ring="AP\u00ae EXAM READY \u2022 COMPLETE EDITION \u2022 UNIT 1 \u2022"):
    pts = []
    for i in range(48):
        r = 100 if i % 2 == 0 else 91
        a = math.pi * 2 * i / 48
        pts.append(f"{110 + r * math.cos(a):.1f},{110 + r * math.sin(a):.1f}")
    star = lambda cx, cy, r: "M" + " L".join(f"{cx + (r if i % 2 == 0 else r * .45) * math.sin(math.pi * i / 5):.1f},{cy - (r if i % 2 == 0 else r * .45) * math.cos(math.pi * i / 5):.1f}" for i in range(10)) + "Z"
    stars = "".join(f'<path d="{star(68 + 21 * i, 157, 8.5)}" fill="#0d2b33"/>' for i in range(5))
    return f"""<svg class="{cls}" viewBox="0 0 220 220" xmlns="http://www.w3.org/2000/svg">
<defs><radialGradient id="sg" cx="38%" cy="30%" r="75%"><stop offset="0" stop-color="#ffe29a"/><stop offset=".55" stop-color="#f2b33d"/><stop offset="1" stop-color="#c98a14"/></radialGradient>
<path id="ring" d="M110,110 m-71,0 a71,71 0 1,1 142,0 a71,71 0 1,1 -142,0"/></defs>
<polygon points="{' '.join(pts)}" fill="url(#sg)"/>
<circle cx="110" cy="110" r="84" fill="none" stroke="#0d2b33" stroke-width="2"/>
<text font-family="Inter" font-weight="800" font-size="11.5" letter-spacing="2.2" fill="#0d2b33"><textPath href="#ring" startOffset="0">{ring}</textPath></text>
<text x="110" y="83" text-anchor="middle" font-family="Inter" font-weight="900" font-size="13" letter-spacing="2" fill="#0d2b33">AIM FOR A</text>
<text x="110" y="138" text-anchor="middle" font-family="Inter" font-weight="900" font-size="62" fill="#0d2b33">5</text>
{stars}</svg>"""

if __name__ == "__main__":   # preview: python3 cover_art.py > /tmp/x.svg
    print(water_cluster())
