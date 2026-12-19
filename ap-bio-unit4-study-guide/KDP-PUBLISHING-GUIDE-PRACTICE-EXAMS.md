# KDP Publishing Details: AP Biology Unit 4 Practice Exams (paperback and Kindle eBook)

Everything needed to set up the practice-exam booklet as a **paperback** and a **Kindle eBook** on Amazon KDP, in the order KDP asks for it. Copy the text in the grey boxes into the matching fields.

> Figures marked **(check)** come from KDP's published rules as I know them. KDP changes prices and limits from time to time, so confirm them on KDP before you publish.

---

## 1. Files to upload (all in `output/`)

| KDP step | File |
|---|---|
| Manuscript | `AP-Biology-Unit-4-Practice-Exams-KDP-Paperback-Interior.pdf` (102 pages, 8.5 × 11 in, full colour, fonts embedded, no bleed; page 1 is a title page) |
| Cover (Standard Color paper) | `AP-Biology-Unit-4-Practice-Exams-Cover-Wrap-Standard-Color.pdf` (spine 0.230 in) |
| Cover (only if you choose Premium Color) | `AP-Biology-Unit-4-Practice-Exams-Cover-Wrap-Premium-Color.pdf` (spine 0.239 in) |
| Kindle eBook manuscript | `AP-Biology-Unit-4-Practice-Exams-Kindle.epub` (EPUB 3, 19 chapters, 1.1 MB; EPUBCheck: 0 errors, 0 warnings) |
| Kindle eBook cover | `AP-Biology-Unit-4-Practice-Exams-Kindle-Cover.jpg` (1978 × 2560 px RGB JPEG) |

Do **not** upload `AP-Biology-Unit-4-Practice-Exams.pdf` to KDP. Its page 1 is the edge-to-edge cover, which KDP flags in a no-bleed interior. That file and the `.docx` are for sharing and for printing yourself.

If you ever change the exams, rebuild in this order so the page count and spine stay in step: `python3 exams/build_exams.py`, then `BOOK=exams PAPER=standard python3 tools/cover_wrap.py` and `BOOK=exams PAPER=premium python3 tools/cover_wrap.py`, then `BOOK=exams python3 tools/build_epub.py`.

---

## 2. Language
**English**

## 3. Book title
```
AP Biology Unit 4: Cell Communication and Cell Cycle
```

## 4. Subtitle
```
3 Full-Length Practice Exams with 180 AP-Style MCQs, 18 FRQs, Scoring Guidelines, and Full Answer Explanations
```
(About 110 characters; title and subtitle together are well under KDP's 200-character limit (check).)

## 5. Series
- **Series name:** the same series name as your other AP Biology books.
- **Series number:** leave blank, or use the next free number. The study guide is Unit 4 in the series, so do not reuse its number for this booklet.

## 6. Edition number
`1`

## 7. Author / contributors
- **Primary author:** First name `David`, Last name `Sreerama` (identical to your other books).
- **Contributors:** none.

## 8. Description (paste into KDP's description editor)
```
Walk into your Unit 4 test, or the AP Biology Exam, having already taken it three times.

This companion to the AP Biology Unit 4 Study Guide gives you three complete practice exams on Cell Communication and Cell Cycle (Topics 4.1–4.7), each built like the real AP Biology Exam:

• Section I: 60 multiple-choice questions, most in sets built on graphs, data tables and pathway models
• Section II: 6 free-response questions in the real exam order, including a graphing question, a scientific investigation, conceptual analysis, model analysis and data analysis

The exams rise in difficulty:
• Exam 1 (Standard): build confidence with exam-style questions
• Exam 2 (Challenging): more data, more experiments, more models
• Exam 3 (Advanced): unfamiliar contexts at exam-day difficulty

Every question is original. Inside you will also find:
• An answer sheet for each exam
• An Equations and Formulas page with chi-square critical values
• Every multiple-choice answer explained and labelled with its topic and science skill
• Point-by-point scoring guidelines with model answers for all 18 FRQs
• A topic table for each exam to pinpoint what to revise
• A score-conversion table and progress tracker

Written by an experienced AP Biology teacher, for students preparing for unit tests and the AP Biology Exam, and for teachers looking for ready-to-use assessments.

AP® is a registered trademark of the College Board, which is not affiliated with, and does not endorse, this book.
```

## 9. Publishing rights
**I own the copyright and I hold the necessary publishing rights.**

## 10. Primary audience
- Sexually explicit content: **No**
- Reading age: **14** to **18** (optional)

## 11. Primary marketplace
**Amazon.com**

## 12. Categories (up to 3) (check names in KDP's category picker)
1. Nonfiction › Study Aids › AP Tests (Advanced Placement)
2. Nonfiction › Science › Life Sciences › Biology
3. Young Adult Nonfiction › Science & Nature › Biology

## 13. Keywords (7 boxes, up to 50 characters each)
```
ap biology practice exam
ap bio unit 4 practice test
cell communication and cell cycle
ap biology frq practice with scoring
ap biology multiple choice questions
signal transduction cell cycle questions
ap biology exam prep 2027
```

## 14. Low-content book / Large print
Both **No**.

## 15. AI-generated content (KDP asks this; answer honestly)
- **Text:** AI-generated (questions, explanations and scoring guidelines), with your review and editing. Choose the option that matches how much you reviewed and edited.
- **Images:** the graphs and pathway diagrams were drawn with code; the cover art is the same AI-assisted illustration used on the study guide.
- **Translations:** No.
- **Tools used:** Claude (Anthropic), plus any others you used.

This disclosure is not shown to readers; KDP uses it internally.

## 16. Print ISBN
Use a **free KDP ISBN** or your own. This booklet needs its own ISBN, different from the study guide's.

## 17. Publication date
Leave blank.

## 18. Print options

| Setting | Choose |
|---|---|
| Ink and paper type | **Standard Color, white paper** (matches the study guide) |
| Trim size | **8.5 × 11 in (21.59 × 27.94 cm)** |
| Bleed settings | **No Bleed** |
| Paperback cover finish | **Matte** (same as the study guide) |
| Reading direction | Left to right |

## 19. Manuscript and cover
- Manuscript: upload `AP-Biology-Unit-4-Practice-Exams-KDP-Paperback-Interior.pdf`.
- Cover: **"Upload a cover you already have (print-ready PDF only)"** → `AP-Biology-Unit-4-Practice-Exams-Cover-Wrap-Standard-Color.pdf`.
- **Barcode:** the white box at the lower right of the back cover is reserved for it. Leave "Apply barcode" on.
- At 102 pages the spine is wide enough for spine text (KDP allows it from about 80 pages (check)).
- Run **Launch Previewer** and page through every page.

Checks already done: nothing on any of the 102 pages comes within 0.25 in of the edge, and the inside margin (0.75 in) is above KDP's minimum for 25–150 pages (0.375 in (check)).

## 20. Rights, pricing and royalty
- **Territories:** All territories.
- **Royalty:** 60% of list price minus printing cost (Amazon marketplaces) (check).
- **Printing cost:** shown by KDP after you upload the interior. Use KDP's figure.
- **Suggested list price: US $19.99** (reasonable range $17.99–$22.99). It is shorter than the study guide, so pricing it below the guide makes buying both an easy decision.
- Check that your royalty per copy (list price × 0.60 − printing cost) is worth it at the price you choose.
- **Expanded Distribution:** optional.

## 21. KINDLE EBOOK: details
- Repeat steps 2–15 with the same title, subtitle, author, description, categories and keywords.
- **Manuscript:** upload `AP-Biology-Unit-4-Practice-Exams-Kindle.epub`.
- **Cover:** "Upload a cover you already have" → `AP-Biology-Unit-4-Practice-Exams-Kindle-Cover.jpg`.
- **ISBN:** not needed (Amazon assigns an ASIN).
- **DRM:** your choice; it cannot be changed after publishing.
- **Kindle Previewer:** check a question set with a graph, an FRQ and an answer key on phone, tablet and e-reader views.

**How the eBook differs from print**
- There is no bubble sheet: the Answer Sheet chapter tells readers to number a sheet of paper from 1 to 60.
- The ruled answer lines are removed, and the graphing questions say "Draw your graph on graph paper."
- Graphs and pathway diagrams are images; tables stay as real text, so they resize on any screen.

## 22. KINDLE EBOOK: pricing and enrolment
- **Royalty plan:** **70%** (allowed for list prices US $2.99–$9.99 (check)).
- **Delivery cost:** about US $0.15 per MB (check) → about **US $0.17 per sale** for this 1.1 MB file.
- **Suggested list price: US $7.99** (royalty ≈ (7.99 − 0.17) × 0.70 ≈ US $5.47 per sale). This stays below the study guide's eBook at $9.99.
- **KDP Select:** optional (Kindle Unlimited reads and promotions, but the eBook must be exclusive to Amazon for 90-day terms).

## 23. After publishing
- Link the paperback and Kindle editions (KDP usually does this automatically when title and author match exactly).
- Mention the booklet in the study guide's A+ Content or author page, and vice versa: the back cover of this booklet already shows the Unit 4 Study Guide as its companion.
