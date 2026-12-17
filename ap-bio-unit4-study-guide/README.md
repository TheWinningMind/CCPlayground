# AP Biology Unit 4 Study Guide: Cell Communication and Cell Cycle

Notes for Topics 4.1–4.7, 75 multiple-choice questions, 15 free-response questions, answer keys and scoring guidelines.

**Finished files:** `output/AP-Biology-Unit-4-Study-Guide.pdf` and `output/AP-Biology-Unit-4-Study-Guide.docx`

## Rebuilding

```bash
python3 tools/label_figs.py      # only if figure labels changed
python3 build.py                 # PDF (also writes .build/final.html)
node tools/build_docx.js         # Word version, built from .build/final.html
```

Requires Python 3 with Pillow and pdfplumber, Node with `playwright` and `docx`, and the Inter and Caladea fonts.

## Folders

| Folder | Contents |
|---|---|
| `src/` | Page sources (HTML) and `style.css`. Files build in name order. |
| `img/fig/` | One image per figure slot (see its README). |
| `img/src_unlabeled/`, `img/src_original/` | Unlabeled originals of contributed drawings. |
| `img/user/` | Contributed images used as extra figures (mind maps, flowcharts). |
| `img/svg/` | Diagrams and graphs drawn for the guide (from `tools/mitosis_svg.py`, `tools/figs_c.py`). |
| `img/micro/`, `hires/`, `raw/` | Onion root-tip micrographs (J. Reischig, Wikimedia Commons, CC BY-SA 3.0) and their crops. |
| `tools/` | Build, labeling and figure-generation scripts. |

`Unit4_Image_List.md` lists every figure slot, the labels each needs, and credited image sources and references.
Image credits for the finished guide are on its "Image Credits and References" page.
