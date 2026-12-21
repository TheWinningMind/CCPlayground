# Publishing on Amazon KDP: AP Biology Unit 5 (Heredity), The Complete Study Guide

Everything you need to list the paperback, in the order the KDP screens ask for it. Text in the
grey boxes is ready to copy and paste.

---

## 1. Upload files (in `output/kdp/`)

| File | Upload where | What it is |
|---|---|---|
| `AP-Biology-Unit-5-Heredity-KDP-Interior.pdf` | Paperback Content: **Manuscript** | 332 pages, 8.625 x 11.25 in (8.5 x 11 trim **with bleed**), full colour, all fonts embedded |
| `AP-Biology-Unit-5-Heredity-KDP-Cover-Standard-Color.pdf` | Paperback Content: **Cover** ("Upload a cover you already have") if you choose **Standard color** | Full wrap 17.998 x 11.25 in, spine 0.748 in |
| `AP-Biology-Unit-5-Heredity-KDP-Cover-Premium-Color.pdf` | Same, but only if you choose **Premium color** | Full wrap 18.029 x 11.25 in, spine 0.779 in |
| `AP-Biology-Unit-5-Heredity-Kindle.epub` | Kindle eBook: **Manuscript** | Reflowable EPUB 3, 66 chapters, 7.1 MB, validated with EPUBCheck (0 errors, 0 warnings) |
| `AP-Biology-Unit-5-Heredity-Kindle-Cover.jpg` | Kindle eBook: **Cover** | 1979 x 2560 px |

**How the print interior differs from the complete PDF you read on screen:**

- **No covers inside.** The printed covers come from the cover file, so they are not interior pages.
- **Half-title page.** Page 1 is a half-title page, so every book page keeps its number:
  - Part dividers still fall on right-hand pages.
  - The "UNIT 5 • N" stamps sit on the outer corners.
  - Each flash-card front and its back are on the same sheet of paper, so they line up when cut.
- **Scaled to 95% for KDP's margins.** Every page is scaled to 95% so that no text falls inside KDP's 0.375 in outside margin or its 0.625 in gutter. The text looks the same; it is only slightly smaller.
- **Bleed on the dark pages.** The dark Part-divider pages continue into the bleed, so they print edge to edge with no white rim.
- **Mind maps turned.** The six landscape mind maps are turned to portrait. Readers rotate the book to read them, as in most textbooks.

> **Rebuild after any content change:** run `python3 book/build_book.py`, then `python3 book/build_kdp.py`, then `python3 book/build_epub.py`.
> The spine width depends on the page count, so always rebuild the cover after edits.

---

## 2. Paperback details (KDP > Create > Paperback)

**Language:** English

**Book title**
```
AP Biology Unit 5: Heredity
```

**Subtitle**
```
The Complete Study Guide with Lessons, Review Toolkits, Mind Maps, 245+ Practice Questions, 37 FRQs, Flash Cards and Full Answer Explanations
```

**Series** (optional but recommended. It groups your books into one Amazon series page.)
- Series name: `AP Biology Study Guide Series`
- Series number: `5`
- Use the same series name for Units 1 and 2 (numbers 1 and 2).

**Edition number:** `1`

**Author** (must match the cover exactly): First name `David`, Last name `Sreerama`

**Contributors:** leave blank.

**Description** (paste into the description box. The bold text and bullet points use the box's formatting buttons. It is about 2,100 characters; the limit is 4,000.)
```
Understand how traits pass from one generation to the next, and score the points the AP® Exam rewards.

Unit 5, Heredity, explains why you resemble your family yet are genetically unique. It is worth 8–11% of the AP Biology exam, and heredity questions also appear in the free-response section as data sets, pedigrees and crosses to analyse. This complete study guide teaches every idea in Topics 5.1–5.6 clearly, then trains you to apply it on exam-style questions.

INSIDE THIS BOOK

• Five focused lessons: Meiosis and Genetic Diversity (5.1–5.2), Mendelian Genetics (5.3), Non-Mendelian Genetics (5.4), Environmental Effects on Phenotype (5.5) and Chromosomal Inheritance (5.6)
• Labelled diagrams, real micrographs, mnemonics, misconception alerts and AP Exam tips on every topic
• Step-by-step solved monohybrid, dihybrid and test crosses, pedigree analysis and the chi-square test
• Every non-Mendelian pattern explained on its own pages: incomplete dominance, codominance, multiple alleles, sex-linked and linked genes, polygenic and non-nuclear inheritance
• A Review Toolkit after every lesson: one-page cheat sheet, compare-and-contrast tables, visual review and a graded problem set
• 125 AP-style multiple-choice questions, 37 free-response questions and 85 graded problems, from foundation level to AP Exam level, all with full worked solutions and point-by-point scoring guidelines
• Mind maps and flowcharts for every lesson, 58 common misconceptions corrected and 58 "Do You Know?" facts
• A 180-clue "Who Am I?" identity challenge with a complete answer key
• 120 print-and-cut flash cards, colour-coded by lesson

Built strictly to the latest AP Biology Course and Exam Description: everything you need, nothing outside the course.

Ideal for students taking AP Biology, for summer preparation, and for review before unit tests and the AP Exam. Also part of the AP Biology Study Guide Series.

AP® and Advanced Placement® are registered trademarks of the College Board, which is not affiliated with, and does not endorse, this product.
```

**Publishing rights:** "I own the copyright and I hold the necessary publishing rights."

**Primary audience**
- Sexually explicit images or title: **No**
- Reading age: minimum **14**, maximum **18**

**Primary marketplace:** Amazon.com

**Categories** (KDP lets you choose up to three)
1. Books › Teen & Young Adult › Education & Reference › Study Aids
2. Books › Education & Teaching › Studying & Workbooks › Test Preparation
3. Books › Science & Math › Biological Sciences › Genetics

If KDP asks for BISAC subjects, use **STUDY AIDS / Advanced Placement**, then **SCIENCE / Life Sciences / Genetics & Genomics**.

**Keywords** (7 boxes; each is under 50 characters)
```
ap biology unit 5 heredity study guide
ap bio genetics review book
mendelian and non mendelian genetics workbook
meiosis punnett square pedigree practice
ap biology practice questions with answers
ap biology exam prep 2027
high school genetics flash cards and worksheets
```
Don't use other publishers' brand names (for example Princeton Review, Barron's or 5 Steps to a 5) as keywords; KDP's rules forbid it.

**Large-print / low-content:** both **No**.

**Release:** "Release my book for sale now" (or schedule a date).

---

## 3. Paperback content

**ISBN:** "Get a free KDP ISBN". The imprint will read "Independently published". KDP prints the ISBN barcode at the bottom right of the back cover; that area is left empty in the cover file.

**Print options** (must match the uploaded files):

| Setting | Choose |
|---|---|
| Ink and paper | **Standard color interior with white paper** (recommended), or Premium color |
| Trim size | **8.5 x 11 in** |
| Bleed | **Bleed (PDF only)** |
| Paperback cover finish | **Glossy** (makes the dark cover and the DNA vivid; matte also works) |

- **Why colour:** the diagrams use colour codes (pink = maternal, blue = paternal; lesson colours on the flash cards), so a black-and-white interior would lose meaning.
- **Standard or Premium color:** Standard color is much cheaper to print, which lowers the price you have to charge. Premium color gives richer photo reproduction.
- **If you switch paper type, upload the matching cover.** The spine is 0.748 in for Standard color and 0.779 in for Premium color.

**Manuscript:** upload the Interior PDF. **Cover:** upload the matching Cover PDF.

**AI-generated content:** KDP asks whether the text, images or translations are AI-generated. This book's text, questions and diagrams were drafted with AI assistance, so answer **Yes** and describe the extent honestly (for example: "text and illustrations generated with AI, then reviewed and edited"). KDP requires this disclosure and does not show it to customers.

**Launch Previewer:**
- Step through the whole book.
- There should be no margin warnings: all text is at least 0.375 in from the outside edges and at least 0.625 in from the spine.
- Check that the dark Part-divider pages print edge to edge.

---

## 4. Pricing and royalties

- **Royalty:** for Amazon.com, it is **60% of the list price, minus the printing cost**. KDP shows the printing cost for 332 colour pages on the Pricing screen, and the list price must at least cover it.
- **Choosing a price:**
  - Large full-colour AP review books with practice tests usually sell for about **$24.99 to $39.99**.
  - Set your price in that range, then check that the royalty KDP shows is worth it.
  - If the colour printing cost is too high, compare the Standard color and Premium color prices; Standard color is usually much cheaper.
- **Expanded Distribution** (bookstores and libraries): royalty is 40% minus printing, and the list price must be higher to qualify. Optional.
- **Other marketplaces:** let KDP convert from the US price, then round each price to a .99 ending.

---

## 5. Before you press Publish

1. **Order a printed proof:** KDP > your book > "Request printed proofs". Check colour, margins, the rotated mind maps and that flash-card fronts and backs line up.
2. **Check against the CED:** compare Topics 5.1–5.6 with the College Board's current *AP Biology Course and Exam Description*. Ideally have a biology teacher proofread the book.
3. **Image rights:**
   - Third-party photos in the book are under the open licences listed in Image Credits (page 213).
   - The Unit 2 thumbnail on the back cover uses your own cell illustration. Make sure you hold the rights to it.
4. **Trademarks:**
   - "AP" and "Advanced Placement" describe what the book covers, and the disclaimer appears on the copyright notice (page 4) and on the back cover.
   - Don't use the College Board logo, and don't call the questions "official". The copyright notice says they are original.
5. **Copyright year:** the notice says © 2026. If you publish in 2027, change `year=` in `book/cover.py` (`notice()`) and rebuild.

---

## 6. Kindle eBook (KDP > Create > Kindle eBook)

**eBook details:** use the **same title, subtitle, author, series (name and number 5), description, keywords and categories** as the paperback. Amazon then links the two formats on one product page.

- **Manuscript:** upload `AP-Biology-Unit-5-Heredity-Kindle.epub`.
- **Cover:** "Upload a cover you already have" and choose `AP-Biology-Unit-5-Heredity-Kindle-Cover.jpg`.
- **ISBN:** not needed for a Kindle eBook. Leave it blank.
- **DRM:** your choice.
- **AI-generated content:** answer the same way as for the paperback.
- **Kindle Previewer:** after uploading, check a phone and a tablet view. Look at:
  - the Punnett squares;
  - the diagrams (readers can zoom into them);
  - the clickable Contents;
  - the "Go to the answers" links.

**How the eBook differs from the print book**

| In print | In the eBook |
|---|---|
| Write-in lines and blank graph grids | Removed. The text says to answer on separate paper and to draw graphs on graph paper. |
| "Answers at the back of the guide" | Every practice set, problem set and FRQ set ends with a link to its answers. |
| Answer grid on the multiple-choice key | Removed. Each answer is listed with its explanation. |
| Landscape mind maps (Part II) | Each map is shown as a zoomable image followed by the same map in text. |
| "Who Am I?" (Part III) | Clues by topic, with a link to each topic's answer key and back again. |
| Print-and-cut flash cards (Part IV) | 120 numbered cards; tap **Answer** to see the answer and **Back** to return. |
| Can-do checklist boxes | Students check items off in a notebook. |

**Price and royalty:**
- The 70% royalty applies to US list prices from **$2.99 to $9.99**, and KDP subtracts a delivery fee for each megabyte. For this 7.1 MB file the fee is about $1 per sale; KDP shows the exact amount.
- Full-length AP review eBooks often sell for **$7.99 to $9.99**.
- If you price above $9.99, the royalty drops to 35% (and there is no delivery fee).

**KDP Select (optional):** enrolling puts the eBook in Kindle Unlimited, but the eBook must then be sold only on Amazon. The paperback is not affected.
