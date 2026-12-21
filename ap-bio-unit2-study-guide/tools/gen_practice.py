"""Generate the practice, answer and scoring chapters from data/*.json (made by tools/extract.py).

Writes src/20-topic-practice.html, src/30-unit-practice.html, src/50-answers.html.
Sets whose source keys repeat a fixed A-B-C-D cycle get their choices reshuffled (seeded, so the
book is reproducible); letter references inside their explanations are remapped to match.
"""
import json
import random
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA, SRC = ROOT / "data", ROOT / "src"

TOPIC_SETS = ["t21", "t26", "t27", "t28", "t29", "t210"]
UNIT_SETS = ["u30", "u21", "u34"]
FRQ_SETS = ["u12", "uof", "cum"]
SHUFFLE = {"t26", "t27", "t210", "u30", "u34"}          # cyclic source keys
LETTERS = "ABCD"

LETTER_REF = re.compile(r"(\(([A-D])\))|(\b([A-D])(?=\s*[:)]))|((?<=[Oo]ption )[A-D]\b)|((?<=[Oo]ptions )[A-D]\b)|((?<=[Cc]hoice )[A-D]\b)"
                        r"|((?<= and )[A-D]\b)|((?<= or )[A-D]\b)|((?<=, )[A-D]\b(?=,| and| or))|(\b[A-D](?= and [A-D]\b))|(\b[A-D](?= or [A-D]\b))"
                        r"|(\b[A-D](?= (is|are|would|does|confuses|reverses|ignores|incorrectly|assumes|states|describes|claims|overlooks|misreads|treats|predicts|uses)\b))")


def numeric(c):
    t = re.sub(r"<[^>]+>", "", c).strip()
    m = re.match(r"^[−–-]?\d[\d,.]*\s*(%|[a-zA-Zµμ/⁻¹]+)?\.?$", t)
    return float(re.sub(r"[^\d.]", "", t.replace("−", "-"))) if m and re.search(r"\d", t) else None


def remap_letters(html, mp):
    """Rewrite letter references in the text (not inside tags) using mapping old->new."""
    parts = re.split(r"(<[^>]+>)", html)
    for i, p in enumerate(parts):
        if p.startswith("<"):
            continue
        parts[i] = LETTER_REF.sub(lambda m: re.sub(r"[A-D]", lambda x: mp[x.group(0)], m.group(0)), p)
    return "".join(parts)


def reshuffle(set_id, items):
    rnd = random.Random("unit2-" + set_id)
    targets = [i % 4 for i in range(len(items))]      # balanced key positions
    rnd.shuffle(targets)
    for q, target in zip(items, targets):
        ch = q["ch"]
        texts = " ".join(re.sub(r"<[^>]+>", "", c) for c in ch)
        if re.search(r"\b(both|neither|all|none) of the above\b|\b[A-D] and [A-D]\b", texts, re.I):
            continue
        # Explanations that cite letters may mean choices or labels in the stimulus: leave those as written.
        if LETTER_REF.search(re.sub(r"<[^>]+>", "", q["why"])) or re.search(r"\b[A-D][–-][A-D]\b", q["why"]):
            continue
        nums = [numeric(c) for c in ch]
        order = list(range(4))
        if all(v is not None for v in nums):
            order.sort(key=lambda i: nums[i])
        else:
            k = LETTERS.index(q["key"])
            rest = [i for i in order if i != k]
            rnd.shuffle(rest)
            order = rest[:target] + [k] + rest[target:]
        mp = {LETTERS[old]: LETTERS[new] for new, old in enumerate(order)}
        q["ch"] = [ch[i] for i in order]
        q["key"] = mp[q["key"]]
        q["why"] = remap_letters(q["why"], mp)
    return items


def load(set_id):
    d = json.loads((DATA / f"{set_id}.json").read_text())
    if set_id in SHUFFLE:
        reshuffle(set_id, d["mcq"])
    return d


def write_lines(html):
    """Underscore answer lines -> ruled writing space (print)."""
    html = re.sub(r"(<p>\s*_{10,}\s*</p>\s*)+", lambda m: '<div class="write"></div>' * min(6, m.group(0).count("<p>")), html)
    return re.sub(r"_{12,}", "", html)


def mcq_block(d, label):
    out = [f'<div class="quiz">']
    for q in d["mcq"]:
        if q["intro"]:
            out.append(f'<div class="set-intro">{q["intro"]}</div>')
        ch = "".join(f"<li>{c}</li>" for c in q["ch"])
        L = max(len(re.sub(r"<[^>]+>|&[a-z#0-9]+;", "x", c)) for c in q["ch"])
        cls = "ch g4" if L <= 14 else ("ch g2" if L <= 40 else "ch")
        out.append(f'<div class="q" data-n="{q["n"]}."><div class="stem">{q["stem"]}</div><ol class="{cls}">{ch}</ol></div>')
    out.append("</div>")
    return "\n".join(out)


TOPIC_TITLES = {
    "t21": ("2.1", "Cell Structure and Function", "70 multiple-choice questions (35 foundational, 35 application and data) and 7 free-response questions"),
    "t26": ("2.6", "Facilitated Diffusion", "35 multiple-choice questions, including four five-question stimulus sets, and 5 free-response questions"),
    "t27": ("2.7", "Tonicity and Osmoregulation", "60 multiple-choice questions (20 foundational, 40 higher-order) and 8 free-response questions"),
    "t28": ("2.8", "Mechanisms of Transport", "30 multiple-choice questions, including stimulus sets, and free-response questions"),
    "t29": ("2.9", "Cell Compartmentalization", "35 multiple-choice questions in stimulus sets and 4 free-response questions"),
    "t210": ("2.9&ndash;2.10", "Compartmentalization and Its Origins", "35 multiple-choice questions and 5 free-response questions linking Topics 2.9 and 2.10"),
}

UNIT_TITLES = {
    "u30": ("Practice Set A", "30 questions across all of Unit 2", "45&ndash;50 minutes"),
    "u21": ("Practice Set B", "21 questions on Topics 2.3&ndash;2.8: membranes and transport", "30&ndash;35 minutes"),
    "u34": ("Practice Set C", "34 questions across all of Unit 2", "50&ndash;55 minutes"),
}

FRQ_TITLES = {
    "u12": ("Unit 2 Free-Response Practice", "Twelve AP-style free-response questions on the whole unit. Answer in complete sentences, show calculations with units, and label any graph you draw."),
    "uof": ("Free-Response Set: Cell Structure and Function", "Original free-response questions on organelles, cell size and transport."),
    "cum": ("Cumulative Quantitative and Visual Challenges", "Six multi-part problems that combine calculations, graphs and models from Topics 2.1&ndash;2.10."),
}


def topic_practice():
    out = ['<section class="opener part-open"><div class="eyebrow">Part 2</div><h1>Topic Practice</h1>'
           '<p>Each set below targets one topic (or, for the last set, Topics 2.9 and 2.10 together). Work a set after you finish the matching lesson. '
           'Questions that share a passage, table or figure are grouped as a <strong>stimulus set</strong>: read the stimulus once, then answer each question on its own. '
           'Answers with full explanations and the free-response scoring guidelines are in <strong>Part 5</strong>.</p></section>']
    for sid in TOPIC_SETS:
        d = load(sid)
        num, name, what = TOPIC_TITLES[sid]
        out.append(f'<section class="section-start practice"><div class="eyebrow">Topic Practice &middot; {num}</div>'
                   f'<h1 data-toc-h="Topic {num} Practice">Topic {num} Practice: {name}</h1><p class="small">{what}. Choose the one best answer for each multiple-choice question.</p>'
                   f'<h2>Multiple-Choice Questions</h2>{mcq_block(d, sid)}')
        if d["frq"]:
            out.append(f'<h2 class="pb">Free-Response Questions</h2><div class="frq-src">{write_lines(d["frq"])}</div>')
        out.append("</section>")
    return "\n".join(out)


def unit_practice():
    out = ['<section class="opener part-open"><div class="eyebrow">Part 3</div><h1>Unit 2 Practice</h1>'
           '<p>These sets mix questions from every topic in the unit, as the AP Exam does. Time yourself with the suggested limits, mark your answers, '
           'then check them in <strong>Part 5</strong> and record your scores in the tracker at the end of the book.</p></section>']
    for sid in UNIT_SETS:
        d = load(sid)
        name, what, time = UNIT_TITLES[sid]
        out.append(f'<section class="section-start practice"><div class="eyebrow">Unit Practice</div><h1>{name}</h1>'
                   f'<p class="small"><strong>{what}.</strong> Suggested time: {time}. Choose the one best answer for each question.</p>{mcq_block(d, sid)}</section>')
    for sid in FRQ_SETS:
        d = load(sid)
        name, what = FRQ_TITLES[sid]
        out.append(f'<section class="section-start practice"><div class="eyebrow">Unit Practice</div><h1>{name}</h1><p class="small">{what}</p>'
                   f'<div class="frq-src">{write_lines(d["frq"])}</div></section>')
    return "\n".join(out)


def key_grid(d):
    cells = "".join(f'<span><b>{q["n"]}</b> {q["key"]}</span>' for q in d["mcq"])
    return f'<div class="keygrid">{cells}</div>'


def answers():
    out = ['<section class="opener part-open answers"><div class="eyebrow">Part 5</div><h1>Answers and Scoring Guidelines</h1>'
           '<p>Each set starts with a quick key, followed by an explanation for every question. For free-response questions, award a point only when the '
           'response meets the stated criterion; scientifically equivalent wording earns the point.</p></section>']
    for sid in TOPIC_SETS + UNIT_SETS:
        d = load(sid)
        if sid in TOPIC_TITLES:
            num, name, _ = TOPIC_TITLES[sid]
            title = f"Topic {num} Practice: {name}"
        else:
            title = UNIT_TITLES[sid][0]
        out.append(f'<section class="section-start answers"><div class="eyebrow">Answers</div><h1 data-toc-h="Answers: {title}">Answers: {title}</h1>{key_grid(d)}')
        for q in d["mcq"]:
            out.append(f'<div class="a"><b class="k">{q["n"]}. ({q["key"]})</b> {q["why"]}</div>')
        if d.get("scoring"):
            out.append(f'<h2>Free-Response Scoring Guidelines</h2><div class="frq-src scoring">{d["scoring"]}</div>')
        out.append("</section>")
    for sid in FRQ_SETS:
        d = load(sid)
        out.append(f'<section class="section-start answers"><div class="eyebrow">Scoring Guidelines</div><h1>Scoring: {FRQ_TITLES[sid][0]}</h1>'
                   f'<div class="frq-src scoring">{d["scoring"]}</div></section>')
    return "\n".join(out)


def main():
    (SRC / "20-topic-practice.html").write_text(topic_practice())
    (SRC / "30-unit-practice.html").write_text(unit_practice())
    (SRC / "50-answers.html").write_text(answers())
    n = sum(len(load(s)["mcq"]) for s in TOPIC_SETS + UNIT_SETS)
    print(f"practice chapters written: {n} MCQs")


if __name__ == "__main__":
    main()
