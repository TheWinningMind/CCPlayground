"""Add typeset labels with leader lines to the unlabeled slot images.

Reads originals from img/src_unlabeled/, writes labeled JPEGs to img/fig/ (same base names).
Label spec: (text, x, y, point_or_None, style)
  x, y  = centre of the label in ORIGINAL image pixel coordinates.
          y < 0 places it in the white band added above the image; y > height in the band below.
  point = (px, py) the structure the leader line points to, or None for a heading.
  style = "" (normal, boxed when inside the image) | "b" (bold heading) | "plain" (no box)
Run: python3 tools/label_figs.py
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
SRC, OUT = ROOT / "img" / "src_unlabeled", ROOT / "img" / "fig"
FONT = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
FONT_B = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
SIZE = 38            # px at 300 ppi, about 9 pt in print
INK, LINE, TEAL = (20, 20, 20), (35, 35, 35), (11, 92, 107)
T1, T2 = -112, -48   # rows in the top band (band height 150)
def B1(h): return h + 48
def B2(h): return h + 112

SPECS = {
 "A02_Cell_Cell_Recognition_Immune_Cells.png": dict(top=150, bottom=150, labels=lambda h: [
    ("T cell", 380, T1, (380, 300), ""),
    ("Antigen-presenting cell (macrophage)", 1450, T1, (1450, 240), ""),
    ("T-cell receptor", 690, T2, (745, 275), ""),
    ("MHC protein", 1010, T2, (925, 278), ""),
    ("Plasma membrane (T cell)", 380, B1(h), (645, 420), ""),
    ("Antigen fragment", 880, B1(h), (835, 318), ""),
    ("Plasma membrane (antigen-presenting cell)", 1300, B2(h), (960, 470), "")]),
 "A03_Paracrine_Signaling.png": dict(top=150, bottom=95, labels=lambda h: [
    ("Secreting cell", 200, T1, (250, 220), ""),
    ("Secretory vesicle", 470, T2, (480, 250), ""),
    ("Receptor", 790, T2, (790, 140), ""),
    ("Target cells", 1000, T1, (980, 120), ""),
    ("Nontarget cell (no receptor)", 1790, T1, (1790, 200), ""),
    ("Local regulator (growth factor)", 640, B1(h), (657, 442), ""),
    ("Extracellular fluid", 1320, B1(h), (1320, 400), "")]),
 "A04_Synaptic_Signaling.png": dict(top=150, bottom=150, labels=lambda h: [
    ("Axon of presynaptic neuron", 300, T1, (300, 300), ""),
    ("Synaptic vesicles", 860, T1, (870, 290), ""),
    ("Synaptic cleft", 1500, T1, (1440, 330), ""),
    ("Mitochondrion", 640, T2, (950, 185), ""),
    ("Neurotransmitter", 1150, T2, (1385, 345), ""),
    ("Postsynaptic cell", 1880, T2, (1900, 300), ""),
    ("Vesicle fusing with membrane (exocytosis)", 1000, B2(h), (1195, 560), ""),
    ("Electrical signal (action potential)", 390, B1(h), (300, 385), ""),
    ("Receptors (ligand-gated ion channels)", 1650, B1(h), (1515, 555), "")]),
 "A07_Three_Stages_of_Cell_Signaling.png": dict(top=0, bottom=150, labels=lambda h: [
    ("EXTRACELLULAR FLUID", 420, 70, None, "b"),
    ("1  RECEPTION", 1880, 150, None, "b"),
    ("Signaling molecule (ligand: epinephrine)", 1560, 50, (1100, 85), ""),
    ("Receptor", 760, 130, (990, 200), ""),
    ("Plasma membrane", 1660, 430, (1660, 285), ""),
    ("CYTOPLASM", 1300, 450, None, "b"),
    ("2  TRANSDUCTION", 640, 640, None, "b"),
    ("Relay molecules (signal transduction pathway)", 1640, 800, (1265, 745), ""),
    ("Glycogen", 300, B1(h), (300, 1150), ""),
    ("Activated enzyme (glycogen phosphorylase)", 1000, B1(h), (1080, 1165), ""),
    ("3  RESPONSE", 1950, B1(h), None, "b"),
    ("Glucose-1-phosphate released", 1650, B2(h), (1700, 1170), "")]),
 "A12_Phosphorylation_Cascade.png": dict(top=0, bottom=95, labels=lambda h: [
    ("Signaling molecule", 450, 40, (860, 45), ""),
    ("Receptor", 1300, 45, (975, 170), ""),
    ("Plasma membrane", 1750, 60, (1750, 190), ""),
    ("Inactive relay molecule", 400, 370, (690, 370), ""),
    ("Activated relay molecule", 1450, 400, (1095, 370), ""),
    ("ATP", 470, 470, (555, 515), ""),
    ("Inactive\nprotein kinase 1", 165, 590, (340, 590), ""),
    ("Inactive\nprotein kinase 2", 165, 790, (335, 790), ""),
    ("Inactive\nprotein kinase 3", 165, 980, (335, 980), ""),
    ("Inactive\nprotein", 165, 1180, (330, 1180), ""),
    ("Active protein kinase 1", 720, 650, (930, 625), ""),
    ("Active protein kinase 2", 720, 845, (925, 830), ""),
    ("Active protein kinase 3", 720, 1035, (925, 1020), ""),
    ("Phosphate (P)", 1170, 640, (1100, 555), ""),
    ("Protein phosphatase", 1620, 480, (1420, 500), ""),
    ("Pi (inorganic phosphate)", 1880, 690, (1765, 590), ""),
    ("Active protein  \u2192  cellular response", 1010, B1(h), (1010, 1235), "")]),
 "A13_cAMP_Second_Messenger.png": dict(top=150, bottom=150, labels=lambda h: [
    ("First messenger (epinephrine)", 300, T1, (110, 60), ""),
    ("GPCR", 230, T2, (230, 180), ""),
    ("Adenylyl cyclase", 800, T1, (800, 150), ""),
    ("Plasma membrane", 1250, T1, (1250, 180), ""),
    ("Protein kinase A (inactive)", 1560, T2, (1500, 330), ""),
    ("G protein", 330, B1(h), (330, 400), ""),
    ("ATP", 560, B1(h), (560, 465), ""),
    ("Active PKA catalytic subunits", 1830, B1(h), (1870, 410), ""),
    ("cAMP (second messenger)", 1000, B2(h), (1000, 560), ""),
    ("Phosphodiesterase", 1540, B2(h), (1540, 640), ""),
    ("AMP", 2030, 520, (1840, 605), "")]),
 "A14_IP3_and_Calcium_Second_Messengers.png": dict(top=150, bottom=150, labels=lambda h: [
    ("Signaling molecule", 215, T1, (215, 95), ""),
    ("Phospholipase C", 860, T1, (860, 280), ""),
    ("Ca\u00b2\u207a (second messenger)", 1600, T1, (1600, 330), ""),
    ("PIP\u2082", 1000, T2, (1035, 230), ""),
    ("DAG", 1290, T2, (1280, 215), ""),
    ("Activated proteins", 1900, T2, (1880, 260), ""),
    ("GPCR", 180, B1(h), (180, 400), ""),
    ("G protein", 420, B1(h), (420, 400), ""),
    ("IP\u2083 (second messenger)", 1100, B1(h), (1100, 370), ""),
    ("Endoplasmic reticulum (ER)", 640, B2(h), (860, 650), ""),
    ("IP\u2083-gated calcium channel", 1460, B2(h), (1460, 540), "")]),
 "A15_Signal_Amplification.png": dict(top=150, bottom=150, labels=lambda h: [
    ("Epinephrine (1 molecule)", 1062, T1, (1062, 35), ""),
    ("G proteins", 1500, T1, (1170, 200), ""),
    ("Receptor (GPCR)", 760, T2, (1040, 125), ""),
    ("Adenylyl cyclase", 1600, T2, (1290, 265), ""),
    ("Glycogen", 400, B1(h), (400, 560), ""),
    ("cAMP (about 10\u2074)", 1350, B1(h), (1460, 330), ""),
    ("Kinase cascade enzymes", 1050, B2(h), (1150, 410), ""),
    ("Glucose-1-phosphate (about 10\u2078)", 1700, B2(h), (1700, 470), "")]),
 "A16_Cytoplasmic_vs_Nuclear_Responses.png": dict(top=150, bottom=150, labels=lambda h: [
    ("CYTOPLASMIC RESPONSE", 400, T1, None, "b"),
    ("NUCLEAR RESPONSE", 1500, T1, None, "b"),
    ("Glycogen", 100, T2, (150, 180), ""),
    ("Active enzyme (glycogen phosphorylase)", 600, T2, (470, 330), ""),
    ("Growth factor", 1180, T2, (1065, 65), ""),
    ("Receptor", 1450, T2, (1110, 150), ""),
    ("Glucose-1-phosphate", 700, B1(h), (720, 550), ""),
    ("Phosphorylation cascade", 1200, B1(h), (1210, 380), ""),
    ("Nucleus", 1750, B1(h), (1750, 650), ""),
    ("mRNA", 1990, B1(h), (1980, 620), ""),
    ("Active transcription factor", 1450, B2(h), (1630, 470), ""),
    ("DNA", 2030, T2, (2050, 470), "")]),
 "B01_Normal_vs_Mutant_Ras.png": dict(top=150, bottom=150, labels=lambda h: [
    ("Growth factor", 150, T1, (100, 70), ""),
    ("Ras\u2013GTP (active)", 780, T1, (700, 280), ""),
    ("Kinase cascade", 1110, T1, (1050, 270), ""),
    ("Normal cell division", 1450, T1, (1440, 260), ""),
    ("Receptor tyrosine kinase", 420, T2, (480, 250), ""),
    ("Ras returns to Ras\u2013GDP (inactive)", 1760, T2, (1960, 280), ""),
    ("No growth factor", 230, B2(h), (230, 560), ""),
    ("Hyperactive mutant Ras (always bound to GTP)", 700, B1(h), (540, 610), ""),
    ("Uncontrolled cell division", 1650, B1(h), (1650, 600), ""),
    ("Kinase cascade stays on", 1300, B2(h), (1130, 595), "")]),
 "B03_Drugs_That_Act_on_Signaling.png": dict(top=150, bottom=150, labels=lambda h: [
    ("\u03b2-blocker (drug)", 640, T2, (500, 85), ""),
    ("Sildenafil", 1180, T2, (1080, 160), ""),
    ("Presynaptic terminal", 1640, T1, (1640, 60), ""),
    ("\u03b2-adrenergic receptor (GPCR)", 320, T1, (330, 400), ""),
    ("PDE5 (breaks down cGMP)", 1000, T1, (960, 300), ""),
    ("Epinephrine-binding site occupied by drug", 450, B1(h), (460, 260), ""),
    ("cGMP stays high", 1050, B1(h), (1180, 380), ""),
    ("Serotonin", 1430, B1(h), (1500, 345), ""),
    ("Serotonin receptors", 1880, B1(h), (1800, 470), ""),
    ("Smooth muscle cell relaxes", 1000, 570, (1000, 500), ""),
    ("Reuptake transporter blocked by SSRI", 1600, B2(h), (1600, 270), "")]),
 "B05_Androgen_Receptor_Mutation.png": dict(top=150, bottom=95, labels=lambda h: [
    ("NORMAL ANDROGEN RECEPTOR", 520, T1, None, "b"),
    ("MUTANT RECEPTOR (altered binding site)", 1520, T1, None, "b"),
    ("Testosterone", 250, T2, (250, 60), ""),
    ("Normal receptor", 640, T2, (520, 140), ""),
    ("Testosterone", 1150, T2, (1140, 60), ""),
    ("Mutant receptor cannot bind", 1620, T2, (1480, 190), ""),
    ("Hormone\u2013receptor complex binds DNA", 560, B1(h), (590, 390), ""),
    ("No gene expression", 1520, B1(h), (1520, 450), "")]),
 "C03_Positive_Feedback_Childbirth.png": dict(top=150, bottom=95, labels=lambda h: [
    ("1. Baby\u2019s head pushes on cervix", 330, T1, (330, 600), ""),
    ("2. Nerve impulses to brain", 1050, T1, (1050, 120), ""),
    ("3. Hypothalamus and posterior pituitary", 1735, T1, (1715, 400), ""),
    ("Stretch receptors", 560, T2, (560, 330), ""),
    ("Uterine smooth muscle", 800, 255, (800, 330), ""),
    ("5. Stronger uterine contractions", 1010, 525, (1210, 460), ""),
    ("4. Oxytocin released into blood", 1300, B1(h), (1300, 640), "")]),
 "C06_Cell_Cycle_Illustrated.png": dict(top=150, bottom=150, labels=lambda h: [
    ("G\u2082: growth; prepares for mitosis", 430, T1, (520, 170), ""),
    ("Mitosis (M)", 910, T1, (920, 120), ""),
    ("Cytokinesis", 1260, T1, (1160, 135), ""),
    ("G\u2082 checkpoint", 620, T2, (765, 60), ""),
    ("M checkpoint", 960, T2, (1043, 58), ""),
    ("G\u2080 (nondividing)", 1830, 380, (1830, 300), ""),
    ("S: DNA replication", 500, B1(h), (530, 420), ""),
    ("G\u2081 checkpoint", 860, B1(h), (840, 500), ""),
    ("G\u2081: cell growth", 1370, B1(h), (1370, 320), "")]),
 "C07_Chromosome_Structure_and_Duplication.png": dict(top=0, bottom=150, labels=lambda h: [
    ("Sister chromatids", 620, 80, (880, 90), ""),
    ("DNA replication\n(S phase)", 640, 200, None, "plain"),
    ("Centromere", 640, 420, (962, 300), ""),
    ("Kinetochore", 1240, 110, (985, 270), ""),
    ("Separation of sister\nchromatids (anaphase)", 1310, 200, None, "plain"),
    ("Cohesins", 1240, 470, (1080, 418), ""),
    ("Unreplicated chromosome\n(one DNA molecule)", 370, h + 75, (370, 560), ""),
    ("Replicated chromosome", 955, B1(h), (955, 560), ""),
    ("Two chromosomes\n(one DNA molecule each)", 1640, h + 75, [(1530, 560), (1750, 560)], "")]),
 "C08_Mitotic_Spindle_at_Metaphase.png": dict(top=150, bottom=150, labels=lambda h: [
    ("Centrosome with centrioles (enlarged)", 380, T1, (215, 170), ""),
    ("Chromosomes on the metaphase plate", 1100, T1, (1060, 95), ""),
    ("Aster", 420, T2, (520, 250), ""),
    ("Kinetochore and kinetochore microtubules (enlarged)", 1600, T2, (1900, 170), ""),
    ("Spindle pole (centrosome)", 580, B1(h), (585, 370), ""),
    ("Metaphase plate", 1060, B1(h), (1062, 520), ""),
    ("Nonkinetochore (polar) microtubules", 1600, B1(h), (1150, 520), ""),
    ("Kinetochore microtubules", 900, B2(h), (850, 300), "")]),
 "C09_Animal_Cell_Mitosis_Six_Panels.png": dict(crop=(0, 380, 2118, 890), top=150, bottom=150, labels=lambda h: [
    ("Interphase (G\u2082)", 190, T1, None, "b"), ("Prophase", 540, T1, None, "b"), ("Prometaphase", 890, T1, None, "b"),
    ("Metaphase", 1245, T1, None, "b"), ("Anaphase", 1595, T1, None, "b"), ("Telophase", 1935, T1, None, "b"),
    ("Centrosomes", 140, T2, (105, 535), ""),
    ("Early spindle", 500, T2, (540, 505), ""),
    ("Nuclear envelope fragments", 930, T2, (905, 530), ""),
    ("Spindle pole", 1330, T2, (1245, 485), ""),
    ("Daughter chromosomes", 1700, T2, (1650, 540), ""),
    ("Nucleolus", 170, B1(h), (160, 675), ""),
    ("Condensed chromosome", 760, B2(h), (500, 640), ""),
    ("Kinetochore microtubules", 860, B1(h), (870, 600), ""),
    ("Metaphase plate", 1360, B1(h), (1390, 630), ""),
    ("Cleavage furrow", 1700, B1(h), (1790, 635), ""),
    ("Nuclear envelope", 330, B2(h), (296, 620), ""),
    ("Nuclear envelope re-forming", 1830, B2(h), (1855, 545), "")]),
 "C10_Plant_Cell_Mitosis_Six_Panels.png": dict(crop=(0, 330, 2118, 930), top=150, bottom=150, labels=lambda h: [
    ("Interphase", 190, T1, None, "b"), ("Prophase", 535, T1, None, "b"), ("Prometaphase", 885, T1, None, "b"),
    ("Metaphase", 1230, T1, None, "b"), ("Anaphase", 1575, T1, None, "b"), ("Telophase", 1920, T1, None, "b"),
    ("Cell wall", 200, T2, (200, 368), ""),
    ("Spindle (no centrioles)", 885, T2, (885, 430), ""),
    ("Daughter chromosomes", 1500, T2, (1560, 490), ""),
    ("Nucleolus", 190, B1(h), (175, 660), ""),
    ("Chromosomes", 530, B1(h), (560, 580), ""),
    ("Nuclear envelope fragments", 760, B2(h), (760, 668), ""),
    ("Metaphase plate", 1300, B1(h), (1340, 625), ""),
    ("Cell plate (forms the new cell wall)", 1760, B2(h), (1880, 635), "")]),
 "C13_MPF_Cyclin_Cdk_Mechanism.png": dict(top=150, bottom=150, labels=lambda h: [
    ("Cdk (constant amount)", 280, T1, (270, 170), ""),
    ("Cyclin accumulates (S and G\u2082)", 800, T1, (690, 70), ""),
    ("MPF (cyclin\u2013Cdk) forms", 1330, T1, (1320, 130), ""),
    ("MPF phosphorylates nuclear-envelope proteins", 1650, T2, (1700, 180), ""),
    ("G\u2081", 617, 300, None, "plain"), ("S", 860, 300, None, "plain"), ("G\u2082", 1100, 300, None, "plain"),
    ("M", 1260, 300, None, "plain"), ("G\u2081", 1400, 300, None, "plain"),
    ("Cdk recycled", 330, B1(h), (330, 480), ""),
    ("Cyclin degraded", 760, B1(h), (780, 500), ""),
    ("Anaphase", 1250, B1(h), (1250, 500), ""),
    ("Nuclear envelope breaks down (mitosis begins)", 1650, B2(h), (1760, 420), "")]),
 "C15_PDGF_Fibroblast_Experiment.png": dict(top=150, bottom=150, labels=lambda h: [
    ("Scalpels and scissors cut tissue", 330, T1, (330, 300), ""),
    ("PDGF binds its receptor (RTK)", 1500, T1, (1500, 180), ""),
    ("Enzymes separate the cells", 700, T2, (790, 420), ""),
    ("Fibroblasts in culture", 1180, T2, (990, 420), ""),
    ("With PDGF: cells divide", 1310, B1(h), (1310, 540), ""),
    ("Without PDGF: cells do not divide", 1750, B2(h), (1730, 500), "")]),
 "C16_Density_Dependent_Inhibition.png": dict(top=0, bottom=150, labels=lambda h: [
    ("NORMAL CELLS", 530, 60, None, "b"),
    ("CANCER CELLS", 1590, 60, None, "b"),
    ("Monolayer: density-dependent inhibition", 530, B1(h), (250, 320), ""),
    ("Cells divide to fill a gap, then stop", 720, 540, (530, 340), ""),
    ("Multiple layers: no density-dependent inhibition", 1590, B1(h), (1600, 250), "")]),
 "C19_Cell_Fusion_Experiments.png": dict(top=150, bottom=150, labels=lambda h: [
    ("S-phase cell", 230, T1, (230, 100), ""),
    ("Fused cell: G\u2081 nucleus starts replicating DNA", 760, T2, (870, 280), ""),
    ("G\u2081 chromatin condenses into single,\nunreplicated chromosomes", 1650, h + 85, (1900, 330), ""),
    ("M-phase cell", 1240, T1, (1240, 90), ""),
    ("G\u2081 cell", 230, B1(h), (230, 500), ""),
    ("G\u2081 cell", 1230, B1(h), (1230, 500), ""),
    ("Fused cell", 1780, T1, (1780, 110), "")]),
 "C20_Oncogenes_and_Tumor_Suppressors.png": dict(top=0, bottom=150, labels=lambda h: [
    ("Uncontrolled cell division", 900, 150, (1050, 300), ""),
    ("Oncogene (e.g., mutant Ras):\nstuck accelerator", 330, h + 75, (330, 450), ""),
    ("Mutated tumor-suppressor gene (e.g., p53):\nfailed brakes", 1700, h + 75, (1760, 420), "")]),
}

def text_size(draw, text, font):
    box = draw.multiline_textbbox((0, 0), text, font=font, spacing=6, align="center")
    return box[2] - box[0], box[3] - box[1]

def render(name, spec):
    im = Image.open(SRC / name).convert("RGB")
    if spec.get("crop"):
        im = im.crop(spec["crop"])
    ox, oy = (spec["crop"][0], spec["crop"][1]) if spec.get("crop") else (0, 0)
    w, h0 = im.size
    top, bottom = spec.get("top", 0), spec.get("bottom", 0)
    canvas = Image.new("RGB", (w, h0 + top + bottom), "white")
    canvas.paste(im, (0, top))
    d = ImageDraw.Draw(canvas)
    f, fb = ImageFont.truetype(FONT, SIZE), ImageFont.truetype(FONT_B, SIZE + 2)
    boxes, warnings = [], []
    # Label rows are computed against the original image height; y < 0 means the top band.
    for text, x, y, pt, style in spec["labels"](h0 + oy):
        font = fb if style == "b" else f
        tw, th = text_size(d, text, font)
        cx = x - ox
        cy = (y if y < 0 else y - oy) + top
        x0, y0 = cx - tw / 2, cy - th / 2
        pad = 10
        bx = (x0 - pad, y0 - pad + 2, x0 + tw + pad, y0 + th + pad + 4)
        if bx[0] < 0 or bx[2] > w:
            warnings.append(f"{text!r} off canvas ({bx[0]:.0f}..{bx[2]:.0f})")
        tb = (x0 - 6, y0, x0 + tw + 6, y0 + th)
        for other_text, ob in boxes:
            if not (tb[2] < ob[0] or tb[0] > ob[2] or tb[3] < ob[1] or tb[1] > ob[3]):
                warnings.append(f"{text!r} overlaps {other_text!r}")
        boxes.append((text, tb))
        for pt in ([] if pt is None else (pt if isinstance(pt, list) else [pt])):
            px, py = pt[0] - ox, pt[1] - oy + top
            # leader starts at the box edge facing the point
            sx = min(max(px, bx[0]), bx[2])
            sy = bx[3] if py > bx[3] else (bx[1] if py < bx[1] else (bx[1] + bx[3]) / 2)
            if bx[1] <= py <= bx[3]:
                sx = bx[2] if px > bx[2] else bx[0]
            d.line([(sx, sy), (px, py)], fill="white", width=7)
            d.line([(sx, sy), (px, py)], fill=LINE, width=3)
            d.ellipse((px - 7, py - 7, px + 7, py + 7), fill=LINE, outline="white", width=2)
        inside = top <= cy <= top + h0
        if inside and style != "plain":
            d.rounded_rectangle(bx, radius=10, fill=(255, 255, 255), outline=(150, 160, 165), width=2)
        d.multiline_text((x0, y0), text, font=font, fill=TEAL if style == "b" else INK, spacing=6, align="center")
    out = OUT / (Path(name).stem + ".jpg")
    canvas.save(out, "JPEG", quality=90, dpi=(300, 300))
    stale = OUT / name
    if stale.exists():
        stale.unlink()
    return canvas.size, warnings

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, spec in SPECS.items():
        size, warns = render(name, spec)
        print(f"{name}: {size}" + ("".join("\n   ! " + x for x in warns)))
