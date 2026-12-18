"""Shared helpers for the Unit 4 practice-exam booklet: question data model, letter balancing,
HTML rendering of Section I / Section II / answer keys, and small SVG generators (graphs, pathway models).
"""
import html, math, random

# ---------------------------------------------------------------- data model
SKILLS = {1: "Concept Explanation", 2: "Visual Representations", 3: "Questions & Methods",
          4: "Representing & Describing Data", 5: "Statistical Tests & Data Analysis", 6: "Argumentation"}

def S(html_):
    """A stimulus shared by the questions that follow it (until the next S or a standalone Q)."""
    return {"kind": "stim", "html": html_}

def Q(stem, right, wrong, why, topic, skill, fixed=None, solo=False):
    """right: correct choice text. wrong: three distractors. fixed: if given, the full choice list in
    display order and the correct letter, e.g. (["110","1,000",...], "B") for ordered numeric options.
    solo=True ends the current stimulus set before this question."""
    return {"kind": "q", "stem": stem, "right": right, "wrong": wrong, "why": why, "topic": topic,
            "skill": skill, "fixed": fixed, "solo": solo}

def assign_letters(items, seed):
    """Place each correct answer so the 60 keys are balanced (15 A, 15 B, 15 C, 15 D)."""
    qs = [it for it in items if it["kind"] == "q"]
    fixed_letters = [q["fixed"][1] for q in qs if q["fixed"]]
    pool = []
    for L in "ABCD":
        pool += [L] * (len(qs) // 4 + (1 if "ABCD".index(L) < len(qs) % 4 else 0))
    for L in fixed_letters:
        pool.remove(L)
    rng = random.Random(seed); rng.shuffle(pool)
    for q in qs:
        if q["fixed"]:
            q["choices"], q["ans"] = q["fixed"]
        else:
            L = pool.pop(); i = "ABCD".index(L)
            ch = list(q["wrong"]); ch.insert(i, q["right"])
            q["choices"], q["ans"] = ch, L
    return qs

# ---------------------------------------------------------------- HTML
def section1(exam_no, items, title_note):
    qs = [it for it in items if it["kind"] == "q"]
    out = [f'<section class="qsec exam-s1"><div class="qhead"><div class="k">Practice Exam {exam_no} &middot; {title_note}</div>'
           f'<div class="t">Exam {exam_no} Section I: Multiple Choice</div>'
           '<div class="d">60 questions &middot; 90 minutes &middot; Choose the ONE best answer. A four-function, scientific or graphing calculator is allowed.</div></div>',
           '<div class="quiz">']
    n = 0; in_set = False
    for k, it in enumerate(items):
        if it["kind"] == "stim":
            # count how many questions follow until the next stim or solo question
            m = 0
            for nx in items[k + 1:]:
                if nx["kind"] == "stim" or (nx["kind"] == "q" and nx["solo"] and m > 0):
                    break
                m += 1
            first, last = n + 1, n + m
            lead = f"Questions {first}&ndash;{last} refer to the following information." if m > 1 else f"Question {first} refers to the following information."
            out.append(f'<div class="stim"><div class="sh">{lead}</div>{it["html"]}</div>')
            continue
        n += 1
        ch = "".join(f"<li>{c}</li>" for c in it["choices"])
        out.append(f'<div class="q"><div class="stem">{it["stem"]}</div><ol class="ch">{ch}</ol></div>')
    out.append('</div><p class="center sans small" style="margin-top:0.2in"><b>END OF SECTION I</b></p></section>')
    assert n == 60, f"exam {exam_no} has {n} questions"
    return "\n".join(out)

def section2(exam_no, frqs, title_note):
    out = [f'<section class="qsec exam-s2"><div class="qhead"><div class="k">Practice Exam {exam_no} &middot; {title_note}</div>'
           f'<div class="t">Exam {exam_no} Section II: Free Response</div>'
           '<div class="d">6 questions &middot; 90 minutes (includes a 10-minute reading period) &middot; Questions 1 and 2 are long (about 25 minutes each); '
           'Questions 3&ndash;6 are short (about 10 minutes each). Answer in complete sentences.</div></div>']
    for i, f in enumerate(frqs, 1):
        parts = "".join(f"<li>{p}{'<div class=\"grid-paper\"></div>' if g else ''}<div class=\"lns\">{'<div></div>' * (3 if s else 6)}</div></li>"
                        for p, s, g in f["parts"])
        out.append(f'<div class="frq"><span class="fh">Question {i}</span><span class="ftype">{f["type"]} &middot; {f["points"]} points</span>'
                   f'{f["stem"]}<ol class="parts">{parts}</ol></div>')
    out.append('<p class="center sans small"><b>END OF EXAM</b></p></section>')
    return "\n".join(out)

def keys(exam_no, qs, frqs):
    bar = "".join(f"<span>{i} {q['ans']}</span>" for i, q in enumerate(qs, 1))
    exps = "".join(
        f'<div class="a"><b class="k">{i}.</b> <span class="key">{q["ans"]}</span> '
        f'<span class="tag">{q["topic"]} &middot; {SKILLS[q["skill"]]}</span> {q["why"]}</div>' for i, q in enumerate(qs, 1))
    # topic tally for self-diagnosis
    topics = sorted({q["topic"] for q in qs})
    rows = "".join(f'<tr><td>Topic {t}</td><td>{", ".join(str(i) for i, q in enumerate(qs, 1) if q["topic"] == t)}</td>'
                   f'<td>____ / {sum(1 for q in qs if q["topic"] == t)}</td></tr>' for t in topics)
    frq = []
    for i, f in enumerate(frqs, 1):
        lis = "".join(f"<li>{r}</li>" for r in f["rubric"])
        frq.append(f'<h3>Question {i} ({f["points"]} points)</h3><ol class="rubric">{lis}</ol>')
    return (f'<section class="topic ans"><div class="eyebrow">Answers &amp; Scoring Guidelines</div><h1>Answers: Practice Exam {exam_no}</h1>'
            f'<div class="keybar">{bar}</div>'
            f'<h3>Diagnose your weak topics</h3><table class="plain"><thead><tr><th>Topic</th><th>Questions</th><th>Your score</th></tr></thead><tbody>{rows}</tbody></table>'
            f'<h2>Section I: Explanations</h2>{exps}<h2>Section II: Scoring Guidelines</h2>{"".join(frq)}</section>')

def answer_sheet(exam_no):
    cells = "".join(f'<div class="bs-r"><b>{i}</b>' + "".join(f'<span>{L}</span>' for L in "ABCD") + "</div>" for i in range(1, 61))
    return (f'<section class="topic"><div class="eyebrow">Practice Exam {exam_no}</div><h1>Exam {exam_no} Answer Sheet</h1>'
            '<p>Shade one bubble for each question. Time Section I: 90 minutes.</p>'
            f'<div class="bubble-sheet">{cells}</div>'
            '<p class="small">Name ______________________________ &nbsp;&nbsp; Date ______________ &nbsp;&nbsp; Score ______ / 60</p></section>')

# ---------------------------------------------------------------- SVG: graphs
def graph(series, xlab, ylab, xt, yt, kind="line", w=560, h=320, legend=True, ylog=False):
    """series: list of dict(name, pts=[(x,y,err)], color, dash). xt/yt: list of tick values (numbers or labels for bars)."""
    L, R, T, Bm = 70, (150 if legend else 25), 20, 55
    pw, ph = w - L - R, h - T - Bm
    y0, y1 = yt[0], yt[-1]
    Y = lambda v: T + ph - (v - y0) / (y1 - y0) * ph
    s = [f'<svg viewBox="0 0 {w} {h}" width="{w}" xmlns="http://www.w3.org/2000/svg" font-family="Inter">']
    for v in yt:
        s.append(f'<line x1="{L}" y1="{Y(v):.1f}" x2="{L + pw}" y2="{Y(v):.1f}" stroke="#dde3e6" stroke-width="0.8"/>'
                 f'<text x="{L - 6}" y="{Y(v) + 4:.1f}" font-size="11" text-anchor="end">{v:g}</text>')
    s.append(f'<line x1="{L}" y1="{T + ph}" x2="{L + pw}" y2="{T + ph}" stroke="#222" stroke-width="1.5"/><line x1="{L}" y1="{T}" x2="{L}" y2="{T + ph}" stroke="#222" stroke-width="1.5"/>')
    if kind == "line":
        x0, x1 = xt[0], xt[-1]
        X = lambda v: L + (v - x0) / (x1 - x0) * pw
        for v in xt:
            s.append(f'<text x="{X(v):.1f}" y="{T + ph + 16}" font-size="11" text-anchor="middle">{v:g}</text>')
        for k, se in enumerate(series):
            pts = " ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y, *_ in se["pts"])
            s.append(f'<polyline points="{pts}" fill="none" stroke="{se["color"]}" stroke-width="2.4" stroke-dasharray="{se.get("dash", "")}"/>')
            for x, y, *e in se["pts"]:
                if e and e[0]:
                    s.append(f'<line x1="{X(x):.1f}" y1="{Y(y - e[0]):.1f}" x2="{X(x):.1f}" y2="{Y(y + e[0]):.1f}" stroke="{se["color"]}" stroke-width="1.2"/>'
                             f'<line x1="{X(x) - 4:.1f}" y1="{Y(y - e[0]):.1f}" x2="{X(x) + 4:.1f}" y2="{Y(y - e[0]):.1f}" stroke="{se["color"]}"/>'
                             f'<line x1="{X(x) - 4:.1f}" y1="{Y(y + e[0]):.1f}" x2="{X(x) + 4:.1f}" y2="{Y(y + e[0]):.1f}" stroke="{se["color"]}"/>')
                mk = ["circle", "rect", "tri", "dia"][k % 4]
                cx, cy = X(x), Y(y)
                if mk == "circle":
                    s.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="3.6" fill="{se["color"]}"/>')
                elif mk == "rect":
                    s.append(f'<rect x="{cx - 3.5:.1f}" y="{cy - 3.5:.1f}" width="7" height="7" fill="{se["color"]}"/>')
                elif mk == "tri":
                    s.append(f'<path d="M{cx:.1f},{cy - 4.5:.1f} L{cx + 4.5:.1f},{cy + 3.5:.1f} L{cx - 4.5:.1f},{cy + 3.5:.1f}Z" fill="{se["color"]}"/>')
                else:
                    s.append(f'<path d="M{cx:.1f},{cy - 5:.1f} L{cx + 5:.1f},{cy:.1f} L{cx:.1f},{cy + 5:.1f} L{cx - 5:.1f},{cy:.1f}Z" fill="{se["color"]}"/>')
    else:  # grouped bars; xt = category labels
        ng, ns = len(xt), len(series)
        gw = pw / ng; bw = gw * 0.7 / ns
        for g, lab in enumerate(xt):
            s.append(f'<text x="{L + gw * (g + 0.5):.1f}" y="{T + ph + 16}" font-size="10.5" text-anchor="middle">{lab}</text>')
            for k, se in enumerate(series):
                x, y, *e = se["pts"][g]
                bx = L + gw * g + gw * 0.15 + k * bw
                s.append(f'<rect x="{bx:.1f}" y="{Y(y):.1f}" width="{bw - 2:.1f}" height="{T + ph - Y(y):.1f}" fill="{se["color"]}" opacity="0.85"/>')
                if e and e[0]:
                    cx = bx + (bw - 2) / 2
                    s.append(f'<line x1="{cx:.1f}" y1="{Y(y - e[0]):.1f}" x2="{cx:.1f}" y2="{Y(y + e[0]):.1f}" stroke="#222" stroke-width="1.2"/>'
                             f'<line x1="{cx - 4:.1f}" y1="{Y(y + e[0]):.1f}" x2="{cx + 4:.1f}" y2="{Y(y + e[0]):.1f}" stroke="#222"/>'
                             f'<line x1="{cx - 4:.1f}" y1="{Y(y - e[0]):.1f}" x2="{cx + 4:.1f}" y2="{Y(y - e[0]):.1f}" stroke="#222"/>')
    s.append(f'<text x="{L + pw / 2:.1f}" y="{h - 12}" font-size="12" font-weight="700" text-anchor="middle">{xlab}</text>')
    s.append(f'<text transform="translate(16,{T + ph / 2:.1f}) rotate(-90)" font-size="12" font-weight="700" text-anchor="middle">{ylab}</text>')
    if legend and (len(series) > 1 or kind == "bar"):
        for k, se in enumerate(series):
            ly = T + 16 + k * 20
            s.append(f'<line x1="{L + pw + 14}" y1="{ly}" x2="{L + pw + 38}" y2="{ly}" stroke="{se["color"]}" stroke-width="{8 if kind == "bar" else 2.4}" stroke-dasharray="{se.get("dash", "")}"/>'
                     f'<text x="{L + pw + 44}" y="{ly + 4}" font-size="11">{se["name"]}</text>')
    s.append("</svg>")
    return "".join(s)

def fig(svg, cap):
    return f'<figure class="avoid">{svg}<figcaption>{cap}</figcaption></figure>'

def table(head, rows, cap=None):
    th = "".join(f"<th>{h}</th>" for h in head)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    c = f'<p class="tcap">{cap}</p>' if cap else ""
    return f'<table class="data"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>{c}'

# ---------------------------------------------------------------- SVG: pathway models
COLORS = {"lig": "#e07a1f", "rec": "#5b8fd6", "g": "#57a05a", "enz": "#8a5cc2", "sm": "#c9a227", "k": "#d9661a", "tf": "#b3261e", "x": "#6b7c85"}

def pathway(rows, membrane=True, w=640, note=None):
    """rows: list of rows; each row alternates nodes and connectors.
    node = (label, colorkey), label lines split by '|'; connector '->' activates, '-|' inhibits, '=>' converts.
    With membrane=True, row 0 is outside the cell and a membrane band separates it from row 1."""
    bh, gy, top = 42, 40, 22
    H = top + len(rows) * (bh + gy) - gy + 24
    s = [f'<svg viewBox="0 0 {w} {H}" width="{w}" xmlns="http://www.w3.org/2000/svg" font-family="Inter">',
         '<defs><marker id="pa" markerWidth="9" markerHeight="9" refX="8" refY="4.5" orient="auto"><path d="M0,0 L9,4.5 L0,9z" fill="#333"/></marker></defs>']
    if membrane and len(rows) > 1:
        my = top + bh + gy / 2 - 7
        s.append(f'<rect x="0" y="{my:.1f}" width="{w}" height="14" fill="#f3e2b8"/>'
                 f'<text x="{w - 6}" y="{my + 11:.1f}" font-size="9.5" text-anchor="end" fill="#7a5b00">plasma membrane</text>'
                 f'<text x="6" y="12" font-size="9.5" fill="#666">OUTSIDE THE CELL</text>'
                 f'<text x="6" y="{my + 28:.1f}" font-size="9.5" fill="#666">CYTOPLASM</text>')
    last = None
    for r, row in enumerate(rows):
        nodes = [x for x in row if isinstance(x, tuple)]
        cons = [x for x in row if isinstance(x, str)]
        n = len(nodes)
        bw = min(132, (w - 40 - (n - 1) * 36) / n)
        y = top + r * (bh + gy)
        x = 20 if r == 0 else 20
        first = None
        for i, (lab, ck) in enumerate(nodes):
            if first is None:
                first = (x, y)
            s.append(f'<rect x="{x:.1f}" y="{y}" width="{bw:.1f}" height="{bh}" rx="8" fill="{COLORS[ck]}"/>')
            lines = lab.split("|")
            for j, t in enumerate(lines):
                s.append(f'<text x="{x + bw / 2:.1f}" y="{y + bh / 2 + 4 - (len(lines) - 1) * 6.5 + j * 13:.1f}" font-size="11" font-weight="700" fill="#fff" text-anchor="middle">{t}</text>')
            if i < n - 1:
                c = cons[i]; x1, x2 = x + bw + 3, x + bw + 33; cy = y + bh / 2
                if c == "-|":
                    s.append(f'<line x1="{x1:.1f}" y1="{cy}" x2="{x2 - 3:.1f}" y2="{cy}" stroke="#b3261e" stroke-width="2.4"/>'
                             f'<line x1="{x2 - 3:.1f}" y1="{cy - 9}" x2="{x2 - 3:.1f}" y2="{cy + 9}" stroke="#b3261e" stroke-width="3"/>')
                else:
                    dash = ' stroke-dasharray="4 3"' if c == "=>" else ""
                    s.append(f'<line x1="{x1:.1f}" y1="{cy}" x2="{x2:.1f}" y2="{cy}" stroke="#333" stroke-width="2"{dash} marker-end="url(#pa)"/>')
            last_box = (x, y)
            x += bw + 36
        if last is not None:
            lx, ly, lbw = last
            fx, fy = first
            midy = ly + bh + gy / 2 + (9 if (membrane and r == 1) else 0)
            s.append(f'<path d="M{lx + lbw / 2:.1f},{ly + bh} L{lx + lbw / 2:.1f},{midy:.1f} L{fx + bw / 2:.1f},{midy:.1f} L{fx + bw / 2:.1f},{fy - 2}" '
                     f'fill="none" stroke="#333" stroke-width="2" marker-end="url(#pa)"/>')
        last = (last_box[0], last_box[1], bw)
    if note:
        s.append(f'<text x="{w - 6}" y="{H - 6}" font-size="10" text-anchor="end" fill="#555">{note}</text>')
    s.append("</svg>")
    return "".join(s)
