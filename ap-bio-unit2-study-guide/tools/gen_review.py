"""Generate Part 4 (review toolkit) and the Who Am I answer key from the author's Word files.

Writes src/41-similarities.html, src/42-atlas.html, src/43-who-am-i.html, src/59-who-am-i-answers.html.
(The two-page Unit 2 review sheet, src/40-review-sheet.html, is hand-written.)
"""
import re
import subprocess
from pathlib import Path

from bs4 import BeautifulSoup

import extract as X

ROOT = Path(__file__).resolve().parent.parent
REPO = ROOT.parent
SRC = ROOT / "src"
W = X.WORK
TOPICS = {1: "Cell Structure and Function", 2: "Cell Size", 3: "Plasma Membrane", 4: "Membrane Permeability", 5: "Membrane Transport",
          6: "Facilitated Diffusion", 7: "Tonicity and Osmoregulation", 8: "Mechanisms of Transport", 9: "Cell Compartmentalization",
          10: "Origins of Cell Compartmentalization"}


def body(spec, name, start=None, set_id="rev"):
    soup = X.to_html(spec, name)
    out, on = [], start is None
    for kind, el in X.blocks(soup):
        t = X.txt(el) if kind != "img" else ""
        if not on:
            if start and re.search(start, t):
                on = True
            else:
                continue
        if kind not in ("img", "table") and (not t or X.JUNK.search(t)):
            continue
        frag = X.clean(el, set_id)
        if kind in ("table", "img"):
            out.append(str(frag))
        elif kind == "h":
            lvl = el.name if el.name in ("h1", "h2", "h3") else "h3"
            out.append(f"<{lvl}>{X.inner_html(frag)}</{lvl}>")
        else:
            out.append(f"<p>{X.inner_html(frag)}</p>")
    return out


def similarities():
    parts = body("DAVID_SREERAMA_AP_Biology_Unit_2_Similarities_and_Differences.docx", "simdiff", start=r"^How to use this chapter", set_id="sim")
    html = "\n".join(parts)
    html = re.sub(r"<h1>", "<h2>", html).replace("</h1>", "</h2>")
    return ('<section class="section-start review"><div class="eyebrow">Part 4 &middot; Review Toolkit</div>'
            '<h1>Similarities and Differences: 101 Comparisons</h1>' + html + "</section>")


def atlas():
    return ('<section class="section-start review"><div class="eyebrow">Part 4 &middot; Review Toolkit</div><h1>Membrane Transport Visual Atlas</h1>'
            '<p>Six ways substances cross the plasma membrane (Topics 2.5&ndash;2.8). In each panel the extracellular space is above the membrane and the cytoplasm below; '
            'arrows show net movement. Use the atlas to check that you can name the route, the energy source and the direction for each mechanism.</p>'
            '<figure class="atlas"><img src="assets/fig/atlas1.jpg" alt="Membrane transport visual atlas, page 1"></figure>'
            '<figure class="atlas pb"><img src="assets/fig/atlas2.jpg" alt="Membrane transport visual atlas, page 2"></figure></section>')


def who_am_i():
    out = ['<section class="section-start review"><div class="eyebrow">Part 4 &middot; Review Toolkit</div><h1>Who Am I? 250 Identity Clues</h1>'
           '<p>Each clue describes a structure, molecule, process or value in the first person. Write the most precise term. Questions 21&ndash;25 in each topic refer to a labeled figure; '
           'the letters mark locations, not answers. Answers with short explanations are at the end of Part 5. Aim for at least 22 of 25 per topic before you move on.</p>']
    for i in range(1, 11):
        parts = body(f"DAVID_SREERAMA_AP_Biology_Unit2_Topic_2_{i}_Identity_Worksheet.docx", f"wai{i}", start=r"^PART A", set_id="wai")
        items = []
        for p in parts:
            t = BeautifulSoup(p, "html.parser").get_text(" ", strip=True)
            if re.match(r"^Answer:", t) or re.search(r"correction log|END OF TOPIC|record three terms|^\d\.\s*$", t, re.I):
                continue
            if re.match(r"^\d\.\s*_*$", t):
                continue
            m = re.match(r"^<p>\s*<strong>(\d{2})\.</strong>\s*(.*)</p>$", p, re.S)
            if m:
                clue = re.sub(r"\s*<strong>\s*(What|Which)[^<]*\?\s*</strong>\s*$", "", m.group(2)).strip()
                items.append(f'<div class="wq"><span class="n">{int(m.group(1))}.</span> {clue}<span class="blank"></span></div>')
            elif p.startswith("<h"):
                items.append(re.sub(r"<(/?)h\d>", r"<\1h4>", p))
            else:
                items.append(p)
        out.append(f'<div class="wai-sec{" pb" if i > 1 else ""}"><h2>Topic 2.{i}: {TOPICS[i]}</h2>' + "\n".join(items) + "</div>")
    out.append("</section>")
    return "\n".join(out)


def who_am_i_answers():
    parts = body("DAVID_SREERAMA_AP_Biology_Unit2_All_250_Identity_Answers_and_Explanations.docx", "waia", start=r"^TOPIC 2\.1\b", set_id="wai")
    html = "\n".join(parts)
    html = re.sub(r"<h1>", "<h2>", html).replace("</h1>", "</h2>")
    return ('<section class="section-start answers"><div class="eyebrow">Answers</div><h1>Answers: Who Am I?</h1><div class="cols wai-ans">' + html + "</div></section>")


def tidy(html):
    """Collapse the nested paragraphs that list items with inner <p> produce."""
    html = re.sub(r"<p>\s*<p>", "<p>", html)
    html = re.sub(r"</p>\s*</p>", "</p>", html)
    html = re.sub(r"<p>\s*(<blockquote>)", r"\1", html)
    return re.sub(r"(</blockquote>)\s*</p>", r"\1", html)


def main():
    X.WORK.mkdir(parents=True, exist_ok=True)
    (SRC / "41-similarities.html").write_text(tidy(similarities()))
    (SRC / "42-atlas.html").write_text(tidy(atlas()))
    (SRC / "43-who-am-i.html").write_text(tidy(who_am_i()))
    (SRC / "59-who-am-i-answers.html").write_text(tidy(who_am_i_answers()))
    n = (SRC / "43-who-am-i.html").read_text().count('class="wq"')
    print(f"review chapters written: {n} Who Am I clues")


if __name__ == "__main__":
    main()
