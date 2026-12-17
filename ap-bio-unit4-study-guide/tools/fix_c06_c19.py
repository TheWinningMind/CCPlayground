"""Correct two contributed drawings (originals kept in img/src_original/).

C06: move the M-checkpoint sign from the end of cytokinesis to the end of the mitosis
     segment (metaphase-to-anaphase), filling in the background where it stood.
C19: in the M + G1 fused cell, replace the G1 nucleus's X-shaped (replicated) chromosomes
     with single, unreplicated condensed threads (premature chromosome condensation).
Writes corrected images to img/src_unlabeled/, then run tools/label_figs.py.
"""
import math, random, shutil
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
SRC, ORIG = ROOT / "img" / "src_unlabeled", ROOT / "img" / "src_original"
ORIG.mkdir(exist_ok=True)

def original(name):
    o = ORIG / name
    if not o.exists():
        shutil.copy(SRC / name, o)
    return np.array(Image.open(o).convert("L"))

def sign_mask(shape, dx=0, dy=0):
    """Octagonal stop sign (x 1245-1311, y 18-83) plus its pole (x 1268-1287, y 80-124)."""
    m = Image.new("L", (shape[1], shape[0]), 0)
    d = ImageDraw.Draw(m)
    x0, x1, y0, y1, c = 1245, 1311, 18, 83, 19
    oct_pts = [(x0 + c, y0), (x1 - c, y0), (x1, y0 + c), (x1, y1 - c), (x1 - c, y1), (x0 + c, y1), (x0, y1 - c), (x0, y0 + c)]
    d.polygon([(x + dx, y + dy) for x, y in oct_pts], fill=255)
    d.rectangle((1267 + dx, 80 + dy, 1288 + dx, 124 + dy), fill=255)
    return np.array(m)

def fix_c06():
    name = "C06_Cell_Cycle_Illustrated.png"
    a = original(name)
    old = sign_mask(a.shape)
    cv2.rectangle(old, (1252, 83), (1292, 126), 255, -1)   # pole plus its highlight
    sign_pixels = a.copy()
    # 1) erase the sign at the end of cytokinesis
    hole = cv2.dilate(old, np.ones((11, 11), np.uint8))
    a = cv2.inpaint(a, hole, 9, cv2.INPAINT_TELEA)
    # Redraw the erased area as clean shapes at 4x, then downsample (anti-aliased edges):
    # white paper above the ring's top edge, the dark cytokinesis segment, the light G1 segment.
    src = a.copy()
    S = 4
    x0, y0, x1, y1 = 1225, 0, 1345, 140
    W, H = (x1 - x0) * S, (y1 - y0) * S
    edge = lambda x: (73 + (x - 1180) * 0.167) if x < 1302 else (93.4 + (x - 1302) * 0.15)
    seg = lambda y: 1301 - (y - 98) * 0.883
    dark_val = float(np.median(src[105:119, 1248:1265]))
    light_val = float(np.median(src[110:130, 1320:1340]))
    paper = float(np.median(src[5:15, 1330:1400]))
    big = Image.new("L", (W, H), int(paper)); d = ImageDraw.Draw(big)
    P = lambda x, y: ((x - x0) * S, (y - y0) * S)
    d.polygon([P(x0, edge(x0)), P(1302, edge(1302)), P(seg(y1), y1), P(x0, y1)], fill=int(dark_val))
    d.polygon([P(1302, edge(1302)), P(x1, edge(x1)), P(x1, y1), P(seg(y1), y1)], fill=int(light_val))
    d.line([P(x0, edge(x0)), P(1302, edge(1302)), P(x1, edge(x1))], fill=70, width=2 * S)
    d.line([P(seg(edge(1302)), edge(1302)), P(seg(y1), y1)], fill=250, width=3 * S)
    patch = np.array(big.resize((x1 - x0, y1 - y0), Image.LANCZOS)).astype(np.float32)
    rng = np.random.default_rng(7)
    grain = cv2.GaussianBlur(rng.normal(0, 4.5, patch.shape).astype(np.float32), (0, 0), 0.9)
    below = np.array([[1 if (y0 + r) > edge(x0 + c) + 1.5 else 0 for c in range(x1 - x0)] for r in range(y1 - y0)])
    patch = np.clip(patch + grain * below, 0, 255)
    m = (hole[y0:y1, x0:x1] > 0)
    feather = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.5)
    region = a[y0:y1, x0:x1].astype(np.float32)
    a[y0:y1, x0:x1] = (patch * feather + region * (1 - feather)).astype(np.uint8)
    # 2) paste it at the boundary between metaphase and the next stage
    dx, dy = -235, 5
    new = sign_mask(a.shape, dx, dy)
    soft = cv2.GaussianBlur(new, (3, 3), 0).astype(np.float32) / 255
    shifted = np.zeros_like(a)
    ys, xs = np.nonzero(sign_mask(a.shape))
    shifted[ys + dy, xs + dx] = sign_pixels[ys, xs]
    a = (shifted * soft + a * (1 - soft)).astype(np.uint8)
    Image.fromarray(a).save(SRC / name, dpi=(300, 300))

def tube(draw, pts, width, fill, edge, hi):
    draw.line(pts, fill=edge, width=width + 6, joint="curve")
    for p in (pts[0], pts[-1]):
        r = (width + 6) / 2
        draw.ellipse((p[0] - r, p[1] - r, p[0] + r, p[1] + r), fill=edge)
    draw.line(pts, fill=fill, width=width, joint="curve")
    for p in (pts[0], pts[-1]):
        r = width / 2
        draw.ellipse((p[0] - r, p[1] - r, p[0] + r, p[1] + r), fill=fill)
    off = [(x - width * 0.18, y - width * 0.18) for x, y in pts[1:-1]]
    if len(off) > 1:
        draw.line(off, fill=hi, width=max(2, width // 4), joint="curve")

def curve(p0, p1, bend, n=12):
    (x0, y0), (x1, y1) = p0, p1
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    nx, ny = -(y1 - y0), (x1 - x0)
    L = math.hypot(nx, ny) or 1
    cx, cy = mx + nx / L * bend, my + ny / L * bend
    return [((1 - t) ** 2 * x0 + 2 * (1 - t) * t * cx + t ** 2 * x1, (1 - t) ** 2 * y0 + 2 * (1 - t) * t * cy + t ** 2 * y1)
            for t in [i / n for i in range(n + 1)]]

def fix_c19():
    name = "C19_Cell_Fusion_Experiments.png"
    a = original(name)
    box = (1812, 228, 1995, 398)                     # right-hand (G1-derived) chromosome cluster
    roi = a[box[1]:box[3], box[0]:box[2]]
    mask = np.zeros_like(a)
    mask[box[1]:box[3], box[0]:box[2]] = (roi < 175).astype(np.uint8) * 255
    mask = cv2.dilate(mask, np.ones((9, 9), np.uint8))
    a = cv2.inpaint(a, mask, 11, cv2.INPAINT_TELEA)
    # restore fine grain in the inpainted area so it matches the pencil texture
    rng = np.random.default_rng(4)
    grain = cv2.GaussianBlur(rng.normal(0, 6, a.shape).astype(np.float32), (3, 3), 0)
    m = (mask > 0)
    a = np.where(m, np.clip(a.astype(np.float32) + grain, 0, 255), a).astype(np.uint8)
    # single condensed (unreplicated) chromosomes: thin, one chromatid each
    S = 4
    w, h = a.shape[1], a.shape[0]
    layer = Image.new("L", (w * S, h * S), 0)       # alpha
    tone = Image.new("L", (w * S, h * S), 0)
    da, dt = ImageDraw.Draw(layer), ImageDraw.Draw(tone)
    threads = [((1838, 300), (1876, 246), 10), ((1866, 334), (1918, 272), -12), ((1902, 244), (1934, 326), 10),
               ((1952, 262), (1972, 350), -8), ((1846, 372), (1902, 336), 8), ((1918, 346), (1964, 392), -10),
               ((1880, 290), (1888, 372), 12)]
    for p0, p1, bend in threads:
        pts = [(x * S, y * S) for x, y in curve(p0, p1, bend)]
        tube(da, pts, 11 * S, 255, 255, 255)
        tube(dt, pts, 11 * S, 108, 58, 168)
    layer = layer.resize((w, h), Image.LANCZOS)
    tone = tone.resize((w, h), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.6))
    al = np.array(layer).astype(np.float32) / 255
    t = np.array(tone).astype(np.float32)
    # pencil-like grain and lumpy surface, as on the other chromosomes in the drawing
    lumps = cv2.GaussianBlur(rng.normal(0, 22, a.shape).astype(np.float32), (0, 0), 1.6)
    grain2 = rng.normal(0, 9, a.shape).astype(np.float32)
    t = np.clip(t + lumps + grain2, 30, 220)
    a = (t * al + a * (1 - al)).astype(np.uint8)
    Image.fromarray(a).save(SRC / name, dpi=(300, 300))

if __name__ == "__main__":
    fix_c06(); fix_c19(); print("ok")
