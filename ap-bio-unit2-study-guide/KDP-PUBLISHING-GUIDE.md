# Publishing on Amazon KDP: AP Biology Unit 2 Study Guide

## What's in this folder

| File | Use |
|---|---|
| `output/AP-Biology-Unit-2-Study-Guide-Interior.pdf` | Upload as the **manuscript** (paperback interior). 282 pages, 8.5" x 11", no bleed, fonts embedded, 0.85" inside (gutter) margin. KDP requires at least 0.5" for 151–300 pages. |
| `output/AP-Biology-Unit-2-Study-Guide-Cover.pdf` | Upload as the **cover** ("Upload a cover you already have"). Full wrap with 0.125" bleed. The spine is sized for 282 pages on white paper. |
| `output/AP-Biology-Unit-2-Study-Guide-Kindle.epub` | Upload as the **Kindle eBook manuscript**. Reflowable EPUB 3, validated with EPUBCheck. |
| `output/AP-Biology-Unit-2-Study-Guide-Kindle-Cover.jpg` | Upload as the **Kindle eBook cover**. |
| `src/` | Editable source (HTML/CSS) for every chapter. The ten lessons, review sheet, front matter and score tracker are written by hand. |
| `tools/extract.py`, `tools/gen_practice.py`, `tools/gen_review.py` | Convert your Word question banks into the practice, review and answer chapters (`data/*.json` holds the extracted questions). |
| `cover_page.py`, `cover_art.py`, `assets/` | The cover, in the same design as the Unit 1 and Unit 5 covers: your 3D animal-cell art, the "Aim for a 5" seal, the series row (Unit 2 marked THIS BOOK) and the author box. |
| `build.py` / `build_epub.py` | Rebuild the PDFs (`python3 build.py`, about 7 minutes) and then the eBook (`python3 build_epub.py`). To change the author name: `GUIDE_AUTHOR="Your Name" python3 build.py`. |

> **Before you upload:** the author name is set to **"DAVID SREERAMA"**. The spine width depends on the page count, so **always rebuild the cover after you edit the content**. `build.py` does this automatically.

## What the book contains

| Part | Contents |
|---|---|
| Front matter | Title page, copyright and trademark notice, contents, How to Use This Guide (with a five-week plan), Unit 2 at a Glance |
| Part 1: The Lessons | All ten current CED topics (2.1–2.10), with labeled diagrams, worked SA:V and water-potential calculations, Exam Tips, Misconception Alerts and 58 Check Your Understanding questions |
| Part 2: Topic Practice | 265 MCQs and 33 FRQs for Topics 2.1, 2.6, 2.7, 2.8, 2.9 and 2.9–2.10 |
| Part 3: Unit 2 Practice | Practice Sets A–C (85 MCQs across the whole unit), 14 FRQs and 6 cumulative quantitative challenges |
| Part 4: Review Toolkit | Two-page review sheet, 101 comparisons, membrane transport visual atlas, 250 "Who Am I?" clues |
| Part 5: Answers | Every answer with an explanation, and scoring guidelines for every FRQ; score tracker and learning-target checklist |

The questions come from your latest audited files (Audited and REVISED versions where they existed). Duplicates are removed, and everything is numbered to the current 10-topic CED. All 350 answer keys were checked against the printed choices after shuffling (0 mismatches).

## Paperback setup (KDP > Create > Paperback)

**Print options:**
- Ink and paper: **Black & white interior with white paper.** This matches Unit 1 and keeps the printing cost low for 282 pages. The cell illustrations and question figures print in grayscale; labels and arrows stay readable. If you would rather have color figures, choose **Standard color interior with white paper**. The files work as they are and the spine width does not change, but printing costs roughly twice as much, so the list price must go up.
- Trim size: **8.5 x 11 in**
- Bleed: **No bleed**
- Cover finish: **Glossy** (matches Units 1 and 5)
- ISBN: use KDP's **free ISBN**. The barcode is printed in the empty lower-right area of the back cover.

**Age and grade range:** Grade 9 to Grade 12.

## Listing details (copy and paste)

**Title:** AP Biology Unit 2: Cell Structure and Function

**Subtitle:** The Complete Study Guide with Lessons, 350+ Practice Questions, Free-Response Practice, and Full Answer Explanations

**Series:**
- Series name: `AP Biology Study Guide Series` (the same name as Units 1 and 5)
- Series number: `2`

**Edition number:** `1`

**Author:** First name `David`, Last name `Sreerama` (must match the cover)

**Reading age:** minimum 14, maximum 18

**Description:**

> Know how a cell is built, and how everything gets in and out.
>
> Unit 2, Cell Structure and Function, is where AP Biology moves from molecules to living cells. How does a protein travel from a ribosome to the outside of the cell? Why are cells so small? Which way will water move, and how much energy does it take to pump an ion against its gradient? This guide explains each idea clearly and then gives you hundreds of exam-style questions to practice on.
>
> **Inside you'll find:**
> - Focused lessons on all ten Unit 2 topics: organelles, cell size, the plasma membrane, permeability and cell walls, membrane transport, facilitated diffusion, tonicity and water potential, active transport and cotransport, compartmentalization, and endosymbiosis
> - Labeled diagrams, worked surface-area-to-volume and water-potential calculations, misconception alerts, and exam tips
> - 350+ original multiple-choice questions, including data-based sets, each with a full explanation
> - 45+ free-response questions with point-by-point scoring guidelines, plus cumulative quantitative challenges
> - 101 side-by-side comparisons of easily confused ideas
> - A visual atlas of membrane transport and a two-page unit review sheet
> - 250 "Who Am I?" vocabulary clues with answers and explanations
> - A five-week study plan and a score tracker
>
> Ideal for students taking AP Biology, for summer preparation, and for review before unit tests and the AP Exam.
>
> *AP® is a registered trademark of the College Board, which is not affiliated with, and does not endorse, this product.*

**Keywords (7 slots):**
1. ap biology study guide
2. ap bio unit 2 cell structure function
3. ap biology review book 2026 2027
4. cell membrane transport workbook
5. ap biology practice questions with answers
6. water potential osmosis practice problems
7. high school biology test prep

**Categories (suggested):**
- Books > Teen & Young Adult > Education & Reference > Study Aids
- Books > Education & Teaching > Studying & Workbooks > Test Preparation
- Books > Science & Math > Biological Sciences > Biology > Cell Biology

**Price:** a 282-page black-and-white 8.5" x 11" book costs more to print than Unit 1, so check the printing cost and royalty on KDP's pricing screen. A list price of about **$14.99–$19.99** is typical for a full unit guide of this size.

## Things to know before publishing

1. **AI-generated content disclosure.** KDP asks whether the text, images or translations are AI-generated. The lessons and book layout were drafted with AI assistance, so answer that question honestly. KDP requires the disclosure, and it isn't shown to customers.
2. **Trademark.** The copyright page and back cover include the College Board non-affiliation disclaimer. Do **not** use the College Board logo, and don't call the questions "official."
3. **Check against the current CED.** The book follows the ten topics of the current Unit 2 (Fall 2025 CED). Have a biology teacher proofread it if you can.
4. **Order a proof copy** before you publish, especially to judge how the figures look in grayscale.

## Kindle eBook setup (KDP > Create > Kindle eBook)

Use the **same title, subtitle, author, series (name and number 2), description, keywords and categories** as the paperback.

- **Manuscript:** `AP-Biology-Unit-2-Study-Guide-Kindle.epub`
- **Cover:** `AP-Biology-Unit-2-Study-Guide-Kindle-Cover.jpg`
- **ISBN:** not required. Leave it blank.
- **Preview:** check the figures, tables and clickable contents in KDP's online Kindle Previewer.
- **Price and royalty:** the 70% royalty applies to list prices of **$2.99–$9.99** (US). The eBook is about 5 MB because of its figures, so KDP subtracts a delivery fee (about $0.15 per MB) at the 70% rate. KDP shows your exact royalty on the pricing screen.

**How the eBook differs from the paperback:** text reflows to any screen size, diagrams are images, question numbers and choice letters are written into the text, and each Check Your Understanding set links to its answers. Write-in lines become short blanks, and the Score Tracker asks readers to copy the table into a notebook.
