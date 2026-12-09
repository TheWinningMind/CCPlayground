"""Compose labelled photo plates from downloaded Commons images (img/raw -> img/ph)."""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
R = Path(__file__).resolve().parent.parent / "img"
RAW, PH = R / "raw", R / "ph"
FB = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
FX = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"

def cover(im, w, h, fx=0.5, fy=0.5, zoom=1.0):
    im = im.convert("RGB")
    s = max(w / im.width, h / im.height) * zoom
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = int((im.width - w) * fx); y = int((im.height - h) * fy)
    return im.crop((x, y, x + w, y + h))

def tag(d, x, y, txt, size=26, bg=(11, 61, 72, 225), fg="white", anchor="mm"):
    f = ImageFont.truetype(FB, size)
    l, t, r, b = d.textbbox((x, y), txt, font=f, anchor=anchor)
    d.rounded_rectangle((l - 8, t - 5, r + 8, b + 5), 6, fill=bg)
    d.text((x, y), txt, font=f, fill=fg, anchor=anchor)

def arrow(d, x1, y1, x2, y2, col="white", w=4):
    import math
    d.line((x1, y1, x2, y2), fill=col, width=w)
    a = math.atan2(y2 - y1, x2 - x1)
    for s in (2.6, -2.6):
        d.line((x2, y2, x2 - 18 * math.cos(a + s / 6), y2 - 18 * math.sin(a + s / 6)), fill=col, width=w)

def plate(panels, cols, pw, ph, out, gap=10):
    rows = (len(panels) + cols - 1) // cols
    W = Image.new("RGB", (cols * pw + (cols - 1) * gap, rows * ph + (rows - 1) * gap), "white")
    for i, p in enumerate(panels):
        im = cover(Image.open(RAW / p["src"]), pw, ph, p.get("fx", .5), p.get("fy", .5), p.get("zoom", 1))
        d = ImageDraw.Draw(im, "RGBA")
        fL = ImageFont.truetype(FX, 34)
        d.rounded_rectangle((10, 10, 56, 56), 8, fill=(255, 255, 255, 235))
        d.text((33, 33), p["letter"], font=fL, fill=(11, 93, 107), anchor="mm")
        tag(d, pw // 2, ph - 26, p["title"], 25)
        for (t, x, y) in p.get("labels", []):
            tag(d, x * pw, y * ph, t, 21, bg=(255, 255, 255, 230), fg=(11, 61, 72))
        for a in p.get("arrows", []):
            arrow(d, *[v * (pw if k % 2 == 0 else ph) for k, v in enumerate(a)])
        W.paste(im, ((i % cols) * (pw + gap), (i // cols) * (ph + gap)))
    W.save(PH / out, quality=90)

plate([
    dict(src="m_23.jpg", letter="A", title="Early prophase I: chromosomes condensing"),
    dict(src="m_27.jpg", letter="B", title="Late prophase I: condensed bivalents", zoom=1.25),
    dict(src="meiosis_261_26.jpg", letter="C", title="Metaphase I: pairs at the equator"),
    dict(src="m_36.jpg", letter="D", title="Meiosis I in four neighbouring cells",
         labels=[("Metaphase I", .27, .07), ("Anaphase I", .78, .07), ("Telophase I", .25, .58), ("Metaphase I", .73, .58)]),
    dict(src="m_34.jpg", letter="E", title="Meiosis II",
         labels=[("Metaphase II (2 cells)", .3, .1), ("Telophase II (4 nuclei)", .73, .1)]),
    dict(src="m_29.jpg", letter="F", title="Dyads: pairs of cells after meiosis I"),
], 2, 700, 470, "meiosis_plate.jpg")
print("ok")

def crop(src, box, out, w=None):
    im = Image.open(RAW / src).convert("RGB").crop(box)
    if w: im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im.save(PH / out, quality=90)
crop("snapdragon.png", (219, 56, 339, 179), "snap_red.jpg", 360)
crop("snapdragon.png", (844, 56, 967, 186), "snap_pink.jpg", 360)
crop("snapdragon.png", (461, 56, 585, 179), "snap_white.jpg", 360)
for f in ["roan.jpg", "calico.jpg", "variegated.jpg", "sickle.jpg", "white_fly.jpg", "hydrangea.jpg", "himalayan2.jpg", "fox_summer.jpg", "xxy_karyo.jpg", "barr.jpg", "mirabilis.jpg"]:
    im = Image.open(RAW / f); print(f, im.size)
crop("calico.jpg", (560, 10, 980, 470), "calico_c.jpg", 700)
crop("roan.jpg", (60, 80, 1240, 900), "roan_c.jpg", 900)
crop("variegated.jpg", (300, 60, 1000, 640), "variegated_c.jpg", 800)
crop("white_fly.jpg", (0, 0, 1280, 960), "white_fly_c.jpg", 800)
crop("himalayan2.jpg", (600, 0, 1280, 960), "himalayan_c.jpg", 600)
crop("fox_summer.jpg", (250, 40, 1050, 853), "fox_summer_c.jpg", 700)
crop("fox_winter.jpg", (180, 0, 900, 640), "fox_winter_c.jpg", 700)
crop("hydrangea.jpg", (0, 0, 960, 1004), "hydrangea_c.jpg", 700)

def labelled(src, box, out, labels, w=1000):
    from PIL import ImageDraw, ImageFont
    im = Image.open(RAW / src).convert("RGB").crop(box)
    sc = w / im.width; im = im.resize((w, round(im.height * sc)), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Bold.otf", 22)
    for text, (tx, ty), (lx, ly) in labels:
        tx, ty, lx, ly = [v * sc for v in (tx - box[0], ty - box[1], lx - box[0], ly - box[1])]
        d.line([(lx, ly), (tx, ty)], fill=(20, 20, 20), width=3)
        d.ellipse([tx - 5, ty - 5, tx + 5, ty + 5], fill=(20, 20, 20))
        bb = d.textbbox((lx, ly), text, font=f, anchor="mm")
        d.rounded_rectangle([bb[0] - 8, bb[1] - 6, bb[2] + 8, bb[3] + 6], 6, fill=(255, 255, 255), outline=(20, 20, 20), width=2)
        d.text((lx, ly), text, font=f, fill=(20, 20, 20), anchor="mm")
    im.save(PH / out, quality=90)
labelled("sickle.jpg", (380, 60, 1280, 600), "sickle_lab.jpg",
         [("Sickled red blood cell", (662, 322), (640, 560)),
          ("Normal red blood cell", (470, 272), (520, 110)),
          ("White blood cell (neutrophil)", (1180, 160), (1100, 270)),
          ("Platelet", (533, 456), (450, 560))])
