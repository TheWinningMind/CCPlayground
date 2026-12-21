"""Single source of truth for the complete book's page layout after the study guide.
Used by build.py (to print Parts II-IV in the guide's Contents) and by build_book.py (to assemble)."""
from pathlib import Path
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parent.parent
DOCPDF = ROOT / ".build" / "docpdf"
FLASH = ROOT / "output" / "AP-Biology-Unit-5-Heredity-Flash-Cards.pdf"
MINDMAPS = [
    ("00_Unit5_Overview_Mind_Map", "Unit 5 Overview Mind Map"),
    ("01_Lesson1_Meiosis_and_Genetic_Diversity_5.1-5.2", "Lesson 1 Pack: Meiosis and Genetic Diversity"),
    ("02_Lesson2_Mendelian_Genetics_5.3", "Lesson 2 Pack: Mendelian Genetics"),
    ("03_Lesson3_Non-Mendelian_Genetics_5.4", "Lesson 3 Pack: Non-Mendelian Genetics"),
    ("04_Lesson4_Environmental_Effects_on_Phenotype_5.5", "Lesson 4 Pack: Environmental Effects on Phenotype"),
    ("05_Lesson5_Chromosomal_Inheritance_5.6", "Lesson 5 Pack: Chromosomal Inheritance"),
]
WHOAMI = "DAVID_SREERAMA_AP_Biology_Unit5_Who_Am_I_Identity_Questions_and_Answers"

def count(p):
    return len(PdfReader(str(p)).pages)

def layout(n_guide):
    """Return (items, toc). items: list of (kind, arg, first_page). toc: contents key -> book page."""
    items, toc, pos = [], {}, n_guide + 1
    def add(kind, arg, pages):
        nonlocal pos
        items.append((kind, arg, pos)); pos += pages
    def recto():
        if pos % 2 == 0: add("notes", None, 1)
    recto(); add("divider", 2, 1); toc["Part II: Mind Maps"] = pos
    for stem, title in MINDMAPS:
        toc[f"Part II: {title}"] = pos; add("pdf", DOCPDF / f"{stem}.pdf", count(DOCPDF / f"{stem}.pdf"))
    recto(); add("divider", 3, 1)
    toc["Part III: Who Am I? Identity Challenge"] = pos; add("pdf", DOCPDF / f"{WHOAMI}.pdf", count(DOCPDF / f"{WHOAMI}.pdf"))
    recto(); add("divider", 4, 1)
    toc["Part IV: Flash Cards"] = pos; add("pdf", FLASH, count(FLASH))
    if pos % 2 == 1: add("notes", None, 1)
    add("back", None, 1)
    return items, toc, pos - 1
