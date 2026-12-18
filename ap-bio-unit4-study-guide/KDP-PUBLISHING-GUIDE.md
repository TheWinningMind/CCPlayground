# Publishing on Amazon KDP: AP Biology Unit 4 Study Guide

## Files (in `output/`)

| File | Upload as |
|---|---|
| `AP-Biology-Unit-4-Study-Guide.pdf` | **Paperback manuscript** (interior). 169 pages, 8.5 × 11 in, full colour, fonts embedded. |
| `AP-Biology-Unit-4-Cover-Wrap.pdf` | **Paperback cover** ("Upload a cover you already have"). Back + spine + front, 0.125 in bleed, spine 0.397 in for 169 pages on premium colour paper. |
| `AP-Biology-Unit-4-Study-Guide-Kindle.epub` | **Kindle eBook manuscript**. Reflowable EPUB 3, 33 chapters with a clickable contents menu, 7.0 MB. Validated with EPUBCheck: 0 errors, 0 warnings. |
| `AP-Biology-Unit-4-Study-Guide-Kindle-Cover.jpg` | **Kindle eBook cover**. 1979 × 2560 px RGB JPEG. |

## Paperback settings
- Ink and paper: **Premium colour, white paper** (the spine width depends on this).
- Trim size: **8.5 × 11 in**. Interior bleed: **No bleed**. Cover finish: matte or glossy.
- The interior's page 1 is the full-page front cover; KDP accepts this, or remove page 1 before uploading if you prefer the book to open on the "How to Use This Guide" page.

## Kindle settings
- Upload the EPUB as the manuscript and the JPG as the cover. Check every chapter in **Kindle Previewer** before publishing.
- Delivery cost on the 70% royalty plan is about US$0.15 per MB, so roughly US$1.05 per sale for this 7.0 MB file.
- In the eBook, write-in lines become "__________"; graphing questions say "on graph paper"; mind maps, task-sheet grids and diagrams are images readers can zoom.

## Rebuilding after any change
```bash
python3 build.py                 # interior PDF
python3 tools/cover_wrap.py      # paperback cover (re-run if the page count changes)
node tools/build_docx.js         # Word version
python3 tools/build_epub.py      # Kindle EPUB + cover JPG
```
