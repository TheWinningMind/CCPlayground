// Build an editable Word (.docx) version of the study guide from .build/final.html.
// Text, lists, tables, boxes and questions become native Word content; diagrams,
// graphs and micrographs are inserted as high-resolution images.
// Usage: node tools/build_docx.js   (run python3 build.py first)
const path = require("path");
const fs = require("fs");
const { chromium } = require(process.env.PW_PATH || "playwright");
const D = require("docx");

const ROOT = path.resolve(__dirname, "..");
const HTML = process.env.DOCX_HTML || path.join(ROOT, ".build", "final.html");
const SHOTS = process.env.DOCX_SHOTS || path.join(ROOT, ".build", "shots");
const OUT = process.env.DOCX_OUT || path.join(ROOT, "output", "AP-Biology-Unit-4-Study-Guide.docx");
const HEADER = process.env.DOCX_HEADER || "AP® Biology • Unit 4: Cell Communication and Cell Cycle";
const TITLE = process.env.DOCX_TITLE || "AP Biology Unit 4 Study Guide";
fs.mkdirSync(SHOTS, { recursive: true });

// ------------------------------------------------------------------ extract
const EXTRACT = () => {
  let shot = 0;
  const T = (el) => (el.textContent || "").replace(/­/g, "").replace(/\s+/g, " ");
  const has = (el, c) => el.classList && el.classList.contains(c);
  const mark = (el) => { el.setAttribute("data-shot", String(++shot)); const r = el.getBoundingClientRect(); return { k: "img", shot, w: r.width, h: r.height }; };
  const imgBlock = (el) => {
    const src = el.getAttribute("src") || "";
    const r = el.getBoundingClientRect();
    if (/\.(jpe?g|png|webp)$/i.test(src)) return { k: "img", path: decodeURIComponent(src.replace("file://", "")), w: r.width, h: r.height };
    return mark(el);
  };

  function inl(node, f = {}) {
    const out = [];
    for (const n of node.childNodes) {
      if (n.nodeType === 3) { const t = n.textContent.replace(/­/g, "").replace(/\s+/g, " "); if (t) out.push({ t, ...f }); continue; }
      if (n.nodeType !== 1) continue;
      const tag = n.tagName.toLowerCase();
      if (tag === "br") { out.push({ br: true }); continue; }
      if (["div", "ol", "ul", "table", "figure", "svg", "img"].includes(tag)) continue;
      const g = { ...f };
      if (tag === "b" || tag === "strong") g.b = true;
      if (tag === "i" || tag === "em") g.i = true;
      if (tag === "u") g.u = true;
      if (tag === "sub") g.sub = true;
      if (tag === "sup") g.sup = true;
      if (has(n, "v") || has(n, "vocab-term")) g.c = "0B5C6B";
      if (has(n, "key")) { out.push({ t: " " + T(n).trim() + " ", b: true, c: "FFFFFF", sh: "D9661A" }); out.push({ t: " " }); continue; }
      if (has(n, "credit")) { out.push({ br: true }); g.small = true; g.c = "777777"; }
      if (has(n, "blank")) { out.push({ t: "  ______________________________" }); continue; }
      out.push(...inl(n, g));
    }
    return out;
  }
  const trim = (runs) => {
    while (runs.length && runs[0].t !== undefined && !runs[0].t.trim()) runs.shift();
    if (runs.length && runs[0].t) runs[0].t = runs[0].t.replace(/^\s+/, "");
    if (runs.length) { const l = runs[runs.length - 1]; if (l.t) l.t = l.t.replace(/\s+$/, ""); }
    return runs;
  };
  const P = (el, extra = {}) => ({ k: "p", runs: trim(inl(el)), ...extra });

  function table(el) {
    const rows = [];
    for (const tr of el.querySelectorAll("tr")) {
      const cells = [];
      for (const c of tr.children) {
        const blocks = [];
        const imgs = c.querySelectorAll(":scope > img");
        imgs.forEach((im) => blocks.push(imgBlock(im)));
        const runs = trim(inl(c));
        if (runs.length) blocks.push({ k: "p", runs });
        c.querySelectorAll(":scope > ul, :scope > ol").forEach((l) => blocks.push(list(l)));
        cells.push({ blocks, th: c.tagName === "TH", span: c.colSpan || 1, rspan: c.rowSpan || 1 });
      }
      rows.push(cells);
    }
    const cls = has(el, "data") ? "data" : has(el, "plain") ? "plain" : has(el, "mito") ? "mito" : "normal";
    return { k: "table", rows, cls };
  }
  function list(el) {
    return { k: "list", ordered: el.tagName === "OL", items: [...el.children].map((li) => {
      const sub = [...li.querySelectorAll(":scope > ul, :scope > ol")].map(list);
      return { runs: trim(inl(li)), sub };
    }) };
  }

  let figN = 0;
  function figure(el, inQ) {
    const out = [];
    const ph = el.querySelector(".slot-ph");
    if (ph) {
      out.push({ k: "slot", id: T(ph.querySelector(".id")).trim(), title: T(ph.querySelector(".tt")).trim(),
        labels: T(ph.querySelector(".lb")).replace(/^\s*Labels:\s*/, "").trim(), note: T(ph.querySelector(".note")).trim() });
    } else {
      for (const c of el.children) {
        if (c.tagName === "FIGCAPTION") continue;
        if (c.tagName === "IMG") out.push(imgBlock(c));
        else out.push(mark(c));
      }
    }
    const cap = el.querySelector("figcaption");
    if (cap) { const n = inQ ? 1 : ++figN; out.push({ k: "cap", runs: [{ t: `Figure ${n}.  `, b: true, c: "0B5C6B" }, ...trim(inl(cap))] }); }
    return out;
  }

  function walk(el, ctx = {}) {
    const out = [];
    for (const n of el.children) out.push(...blk(n, ctx));
    return out;
  }
  function blk(n, ctx) {
    const tag = n.tagName.toLowerCase();
    const c = (x) => has(n, x);
    if (tag === "section") {
      if (c("cover")) return [{ ...mark(n), k: "cover" }];
      if (c("toc")) return [{ k: "toc" }];
      if (c("subunit")) return [{ k: "subunit", lbl: T(n.querySelector(".lbl")).trim(), ttl: T(n.querySelector(".ttl")).trim(),
        topics: n.querySelector(".topics").innerHTML.split(/<br\s*\/?>/).map((s) => s.replace(/<[^>]+>/g, "").replace(/&amp;/g, "&").trim()),
        contents: trim(inl(n.querySelector(".contents"))) }];
      const inQ = c("qsec");
      return [{ k: "break" }, ...walk(n, { inQ })];
    }
    if (/^h[1-4]$/.test(tag)) return [{ k: "p", style: tag, runs: trim(inl(n)) }];
    if (tag === "p") {
      if (c("mn-big")) return [P(n, { style: "mn" })];
      if (c("tcap")) return [P(n, { style: "tcap" })];
      if (c("center")) return [P(n, { style: "tcap" })];
      return [P(n, c("small") ? { small: true } : {})];
    }
    if (tag === "ul" || tag === "ol") {
      if (c("parts")) return parts(n);
      if (c("ts-q")) return [...n.children].flatMap((li, i) => [{ k: "p", style: "part", runs: [{ t: (i + 1) + ".  ", b: true, c: "0B5C6B" }, ...trim(inl(li))] }, { k: "lines", n: 2 }]);
      if (c("rubric")) return [...n.children].map((li) => ({ k: "p", runs: trim(inl(li)), indent: true }));
      return [list(n)];
    }
    if (tag === "table") return [table(n)];
    if (tag === "figure") return figure(n, ctx.inQ);
    if (tag === "img") return [imgBlock(n)];
    if (tag === "svg") return [mark(n)];
    if (tag !== "div") return [];
    if (c("joke")) {
      const i = n.querySelector("i");
      const lead = [...n.childNodes].filter((x) => x.nodeType === 3).map((x) => x.textContent).join(" ").trim();
      return [{ k: "box", kind: "joke", label: "☺ BIO-LAUGH", blocks: [{ k: "p", runs: [{ t: lead }] }, { k: "p", runs: [{ t: T(i).trim(), b: true }] }] }];
    }
    if (c("mmap") || c("ts-grid")) return [mark(n)];
    if (c("mm-head")) return [{ k: "p", style: "h2", runs: [{ t: [...n.children].map((x) => T(x).trim()).join("  \u00b7  ") }] }];
    if (c("tnum")) return [{ k: "p", style: "tnum", runs: [{ t: T(n).trim() }] }];
    if (c("eyebrow")) return [{ k: "p", style: "eyebrow", runs: [{ t: T(n).trim().toUpperCase() }] }];
    if (c("ced")) return [{ k: "p", style: "ced", runs: [{ t: [...n.children].map((s) => T(s).trim()).join("   •   ") }] }];
    if (c("qhead")) return [{ k: "box", kind: "qhead", label: T(n.querySelector(".k")).trim(), blocks: [
      { k: "p", style: "qt", runs: [{ t: T(n.querySelector(".t")).trim() }] }, { k: "p", runs: [{ t: T(n.querySelector(".d")).trim() }] }] }];
    if (c("box")) {
      const kind = ["targets", "mis", "dyk", "mnem", "tip", "scope", "big", "sci"].find(c) || "plain";
      const lab = n.querySelector(":scope > .label");
      const kids = [...n.children].filter((x) => x !== lab);
      const blocks = []; kids.forEach((k) => blocks.push(...blk(k, ctx)));
      return [{ k: "box", kind, label: lab ? T(lab).trim() : "", blocks }];
    }
    if (c("flow")) {
      const out = [];
      for (const s of n.children) {
        if (has(s, "ar")) out.push({ k: "p", style: "arrow", runs: trim(inl(s)) });
        else if (has(s, "st")) {
          const h = s.querySelector("b.h");
          const clone = s.cloneNode(true); const hh = clone.querySelector("b.h"); if (hh) hh.remove();
          const col = ["o", "p", "g", "r"].find((x) => has(s, x)) || "t";
          out.push({ k: "box", kind: "st-" + col, label: h ? T(h).trim() : "", blocks: [{ k: "p", runs: trim(inl(clone)) }] });
        }
      }
      return out;
    }
    if (c("hflow")) {
      const cells = [...n.children].map((s) => {
        if (has(s, "ar")) return { arrow: true };
        const h = s.querySelector("b.h"); const clone = s.cloneNode(true); const hh = clone.querySelector("b.h"); if (hh) hh.remove();
        return { head: h ? T(h).trim() : "", runs: trim(inl(clone)) };
      });
      return [{ k: "hflow", cells }];
    }
    if (c("grid2") || c("grid3")) {
      const cols = [...n.children].map((x) => blk(x, ctx));
      return [{ k: "grid", cols, per: c("grid3") ? 3 : 2 }];
    }
    if (c("stage")) {
      const mic = [...n.querySelectorAll(".smic img")].map(imgBlock);
      const sch = [...n.querySelectorAll(".ssch img")].map(imgBlock);
      return [{ k: "stage", name: T(n.querySelector(".sname")).trim(), mic, sch, runs: trim(inl(n.querySelector(".stxt"))) }];
    }
    if (c("stim")) {
      const blocks = [];
      for (const k of n.children) {
        if (has(k, "sh")) blocks.push({ k: "p", runs: [{ t: T(k).trim(), b: true, c: "0B5C6B" }] });
        else if (has(k, "grid3")) blocks.push(mark(k));
        else blocks.push(...blk(k, ctx));
      }
      return [{ k: "box", kind: "stim", label: "", blocks }];
    }
    if (c("quiz") || c("cols") || c("ans")) return walk(n, ctx);
    if (c("q")) {
      ctx.q = (ctx.q || 0) + 1;
      const stem = n.querySelector(".stem");
      const out = [{ k: "p", style: "qstem", runs: [{ t: ctx.q + ".  ", b: true, c: "0B5C6B" }, ...trim(inl(stem))] }];
      n.querySelectorAll("ol.ch > li").forEach((li, i) => out.push({ k: "p", style: "choice", runs: [{ t: "(" + "ABCD"[i] + ")  ", b: true }, ...trim(inl(li))] }));
      return out;
    }
    if (c("frq")) {
      const out = [{ k: "p", style: "frqh", runs: [{ t: T(n.querySelector(".fh")).trim() + "   ", b: true, c: "D9661A" }, { t: T(n.querySelector(".ftype")).trim(), b: true, c: "D9661A", small: true }] }];
      for (const k of n.children) { if (has(k, "fh") || has(k, "ftype")) continue; out.push(...blk(k, { inQ: true })); }
      return out;
    }
    if (c("keybar")) return [{ k: "p", style: "keybar", runs: [{ t: [...n.children].map((s) => T(s).trim()).join("    "), b: true }] }];
    if (c("a")) return [P(n, { style: "ans" })];
    if (c("lines")) return [{ k: "lines", n: c("s") ? 2 : 4 }];
    if (c("grid-paper") || c("bubble-sheet")) return [mark(n)];
    if (c("lns")) return [{ k: "lines", n: n.children.length > 3 ? 4 : 2 }];
    return walk(n, ctx);
  }
  function parts(ol) {
    const out = [];
    [...ol.children].forEach((li, i) => {
      out.push({ k: "p", style: "part", runs: [{ t: "(" + "ABCDEFGH"[i] + ")  ", b: true, c: "D9661A" }, ...trim(inl(li))] });
      for (const k of li.children) {
        if (has(k, "lines")) out.push({ k: "lines", n: has(k, "s") ? 2 : 4 });
        if (has(k, "grid-paper")) out.push(mark(k));
        if (has(k, "lns")) out.push({ k: "lines", n: k.children.length > 3 ? 4 : 2 });
      }
    });
    return out;
  }
  // Stop titles' first page break from producing a blank first page.
  return walk(document.body);
};

// ------------------------------------------------------------------ render
const W = 10080; // text width in DXA (7 in)
const FONT = "Calibri", HFONT = "Calibri";
const COLORS = { targets: ["E3F1F3", "0B5C6B"], mis: ["FDECEA", "B3261E"], dyk: ["E8F0FB", "1F5FA8"], mnem: ["F2EBFA", "6A3D9A"],
  tip: ["E9F5EA", "2E7D32"], scope: ["F3F3F3", "666666"], big: ["FDF0E6", "D9661A"], sci: ["FFFFFF", "0B5C6B"], plain: ["FAFCFC", "999999"],
  joke: ["FFF6C9", "9A7D00"], qhead: ["0B5C6B", "FFFFFF"], stim: ["F8FBFB", "9AB0B5"], slot: ["EEF5F7", "9FB7BD"],
  "st-t": ["FFFFFF", "0B5C6B"], "st-o": ["FFFFFF", "D9661A"], "st-p": ["FFFFFF", "6A3D9A"], "st-g": ["FFFFFF", "2E7D32"], "st-r": ["FFFFFF", "B3261E"] };
const LABELS = { mis: "✖ ", dyk: "★ ", mnem: "✎ ", tip: "⚑ ", sci: "⚗ " };

let listInst = 0;
const imgCache = {};
function runs(rs, base = {}) {
  return (rs || []).map((r) => r.br ? new D.TextRun({ break: 1 }) : new D.TextRun({
    text: r.t, bold: r.b || base.bold, italics: r.i || base.italics, underline: r.u ? {} : undefined,
    subScript: r.sub, superScript: r.sup, color: r.c || base.color, font: base.font,
    size: r.small ? 18 : base.size, shading: r.sh ? { type: D.ShadingType.CLEAR, fill: r.sh, color: "auto" } : undefined }));
}
function image(b, maxW) {
  const file = b.path || path.join(SHOTS, `s${b.shot}.png`);
  if (!fs.existsSync(file)) return new D.Paragraph({ children: [new D.TextRun("[missing image]")] });
  let w = b.w, h = b.h;
  const maxPx = (maxW / 1440) * 96 - 4;
  if (w > maxPx) { h = h * maxPx / w; w = maxPx; }
  const maxH = 860; // about 9 in: keeps tall figures on one page
  if (h > maxH) { w = w * maxH / h; h = maxH; }
  const ext = path.extname(file).slice(1).toLowerCase().replace("jpeg", "jpg");
  return new D.Paragraph({ alignment: D.AlignmentType.CENTER, spacing: { before: 60, after: 60, line: 240, lineRule: D.LineRuleType.AUTO }, keepNext: true,
    children: [new D.ImageRun({ type: ext === "jpg" ? "jpg" : "png", data: fs.readFileSync(file), transformation: { width: Math.round(w), height: Math.round(h) } })] });
}
const border = (c, sz = 4) => ({ style: D.BorderStyle.SINGLE, size: sz, color: c });
const NOB = { style: D.BorderStyle.NONE, size: 0, color: "FFFFFF" };

function box(b, width) {
  const [fill, col] = COLORS[b.kind] || COLORS.plain;
  const inner = width - 240;
  const kids = [];
  if (b.label) {
    const isSt = b.kind.startsWith("st-");
    kids.push(new D.Paragraph({ spacing: { after: 60 }, keepNext: true, children: [new D.TextRun({
      text: (LABELS[b.kind] || "") + (isSt ? b.label : b.label.toUpperCase()), bold: true, color: b.kind === "qhead" ? "FFFFFF" : col,
      size: isSt ? 21 : 18, characterSpacing: isSt ? 0 : 20 })] }));
  }
  kids.push(...render(b.blocks, inner, b.kind === "qhead" ? { color: "FFFFFF" } : {}));
  if (!kids.length) kids.push(new D.Paragraph(""));
  const left = ["targets", "mis", "dyk", "tip", "big"].includes(b.kind) ? border(col, 24) : border(col, b.kind.startsWith("st-") ? 10 : 6);
  const dashed = b.kind === "mnem" || b.kind === "slot";
  const bd = dashed ? { style: D.BorderStyle.DASHED, size: 8, color: col } : border(col, b.kind.startsWith("st-") ? 10 : 6);
  return [new D.Table({ width: { size: width, type: D.WidthType.DXA }, columnWidths: [width],
    rows: [new D.TableRow({ cantSplit: b.kind !== "qhead" && (b.kind === "stim" || b.blocks.length < 12), children: [new D.TableCell({
      width: { size: width, type: D.WidthType.DXA }, shading: { type: D.ShadingType.CLEAR, fill, color: "auto" },
      margins: { top: 100, bottom: 100, left: 140, right: 140 },
      borders: { top: bd, bottom: bd, right: bd, left: dashed ? bd : left }, children: kids })] })] }),
    new D.Paragraph({ spacing: { after: 0, line: 100, lineRule: D.LineRuleType.EXACT }, children: [] })];
}

function table(b, width) {
  const ncols = Math.max(...b.rows.map((r) => r.reduce((a, c) => a + c.span, 0)));
  let widths;
  if (b.cls === "data") widths = Array(ncols).fill(Math.floor(width / ncols));
  else if (ncols === 2) widths = [Math.round(width * 0.28), width - Math.round(width * 0.28)];
  else { const first = Math.round(width * 0.2); const rest = Math.floor((width - first) / (ncols - 1)); widths = [first, ...Array(ncols - 1).fill(rest)]; }
  widths[widths.length - 1] = width - widths.slice(0, -1).reduce((a, x) => a + x, 0);
  const rows = b.rows.map((r, ri) => {
    let ci = 0;
    return new D.TableRow({ tableHeader: r.every((c) => c.th), cantSplit: true, children: r.map((c) => {
      const w = widths.slice(ci, ci + c.span).reduce((a, x) => a + x, 0); ci += c.span;
      const header = c.th;
      const kids = render(c.blocks, w - 160, { size: b.cls === "data" ? 19 : 19, bold: header || (b.cls === "normal" && ci === c.span && !header) ? true : undefined,
        color: header ? "FFFFFF" : undefined, align: b.cls === "data" ? D.AlignmentType.CENTER : undefined, cell: true });
      return new D.TableCell({ width: { size: w, type: D.WidthType.DXA }, columnSpan: c.span > 1 ? c.span : undefined, rowSpan: c.rspan > 1 ? c.rspan : undefined,
        shading: { type: D.ShadingType.CLEAR, fill: header ? "0B5C6B" : (ri % 2 === 0 ? "F3F8F9" : "FFFFFF"), color: "auto" },
        margins: { top: 50, bottom: 50, left: 80, right: 80 },
        borders: { top: border("C9D3D6"), bottom: border("C9D3D6"), left: border("C9D3D6"), right: border("C9D3D6") },
        children: kids.length ? kids : [new D.Paragraph("")] });
    }) });
  });
  return [new D.Table({ width: { size: width, type: D.WidthType.DXA }, columnWidths: widths, rows }), new D.Paragraph({ spacing: { after: 100 }, children: [] })];
}

function hflow(b, width) {
  const n = b.cells.length, nArrow = b.cells.filter((c) => c.arrow).length;
  const aw = 280, sw = Math.floor((width - nArrow * aw) / (n - nArrow));
  const widths = b.cells.map((c) => (c.arrow ? aw : sw));
  widths[n - 1] = width - widths.slice(0, -1).reduce((a, x) => a + x, 0);
  return [new D.Table({ width: { size: width, type: D.WidthType.DXA }, columnWidths: widths, rows: [new D.TableRow({ cantSplit: true, children: b.cells.map((c, i) =>
    new D.TableCell({ width: { size: widths[i], type: D.WidthType.DXA }, verticalAlign: D.VerticalAlign.CENTER,
      margins: { top: 60, bottom: 60, left: 60, right: 60 },
      borders: c.arrow ? { top: NOB, bottom: NOB, left: NOB, right: NOB } : { top: border("0B5C6B", 8), bottom: border("0B5C6B", 8), left: border("0B5C6B", 8), right: border("0B5C6B", 8) },
      children: c.arrow ? [new D.Paragraph({ alignment: D.AlignmentType.CENTER, children: [new D.TextRun({ text: "→", bold: true, color: "D9661A", size: 28 })] })]
        : [new D.Paragraph({ children: [new D.TextRun({ text: c.head, bold: true, color: "0B5C6B", size: 18 })] }), new D.Paragraph({ children: runs(c.runs, { size: 18 }) })] })) })] }),
    new D.Paragraph({ spacing: { after: 100 }, children: [] })];
}

function grid(b, width) {
  const n = Math.min(b.per || 2, b.cols.length), gap = 120;
  const cw = Math.floor((width - gap * (n - 1)) / n);
  const widths = []; for (let i = 0; i < n; i++) { widths.push(cw); if (i < n - 1) widths.push(gap); }
  widths[widths.length - 1] = width - widths.slice(0, -1).reduce((a, x) => a + x, 0);
  const none = { top: NOB, bottom: NOB, left: NOB, right: NOB };
  const rows = [];
  for (let r = 0; r < b.cols.length; r += n) {
    const cells = [];
    for (let i = 0; i < n; i++) {
      const col = b.cols[r + i] || [];
      const k = render(col, widths[i * 2]);
      cells.push(new D.TableCell({ width: { size: widths[i * 2], type: D.WidthType.DXA }, borders: none, margins: { top: 0, bottom: 0, left: 0, right: 0 }, children: k.length ? k : [new D.Paragraph("")] }));
      if (i < n - 1) cells.push(new D.TableCell({ width: { size: gap, type: D.WidthType.DXA }, borders: none, children: [new D.Paragraph("")] }));
    }
    rows.push(new D.TableRow({ cantSplit: true, children: cells }));
  }
  return [new D.Table({ width: { size: width, type: D.WidthType.DXA }, columnWidths: widths, borders: D.TableBorders.NONE, rows }),
    new D.Paragraph({ spacing: { after: 60 }, children: [] })];
}

function stage(b, width) {
  const widths = [2100, 4700, width - 6800];
  const cell = (w, kids, fill) => new D.TableCell({ width: { size: w, type: D.WidthType.DXA }, verticalAlign: D.VerticalAlign.CENTER,
    margins: { top: 60, bottom: 60, left: 80, right: 80 }, shading: fill ? { type: D.ShadingType.CLEAR, fill, color: "auto" } : undefined,
    borders: { top: border("C9D3D6"), bottom: border("C9D3D6"), left: border("C9D3D6"), right: border("C9D3D6") }, children: kids });
  return [new D.Table({ width: { size: width, type: D.WidthType.DXA }, columnWidths: widths, rows: [
    new D.TableRow({ cantSplit: true, tableHeader: false, children: [new D.TableCell({ columnSpan: 3, width: { size: width, type: D.WidthType.DXA },
      shading: { type: D.ShadingType.CLEAR, fill: "0B5C6B", color: "auto" }, margins: { top: 40, bottom: 40, left: 120, right: 80 },
      children: [new D.Paragraph({ keepNext: true, children: [new D.TextRun({ text: b.name, bold: true, color: "FFFFFF", size: 22 })] })] })] }),
    new D.TableRow({ cantSplit: true, children: [
      cell(widths[0], [...b.mic.map((m) => image(m, widths[0] - 160)), new D.Paragraph({ alignment: D.AlignmentType.CENTER, children: [new D.TextRun({ text: "Light micrograph", size: 15, color: "777777" })] })]),
      cell(widths[1], b.sch.map((m) => image(m, widths[1] - 160))),
      cell(widths[2], [new D.Paragraph({ children: runs(b.runs, { size: 19 }) })])] })] }),
    new D.Paragraph({ spacing: { after: 100 }, children: [] })];
}

function lines(n) {
  const out = [];
  for (let i = 0; i < n; i++) out.push(new D.Paragraph({ spacing: { before: 200, after: 0 }, border: { bottom: border("A9B8BC", 4) }, children: [] }));
  out.push(new D.Paragraph({ spacing: { after: 120 }, children: [] }));
  return out;
}

function list(b, width, level = 0) {
  const ref = b.ordered ? "num" : "bul";
  const inst = ++listInst;
  const out = [];
  for (const it of b.items) {
    out.push(new D.Paragraph({ numbering: { reference: ref, level, instance: b.ordered ? inst : undefined }, spacing: { after: 50 }, children: runs(it.runs) }));
    for (const s of it.sub) out.push(...list(s, width, level + 1));
  }
  return out;
}

function render(blocks, width, base = {}) {
  const out = [];
  for (const b of blocks) {
    switch (b.k) {
      case "p": {
        const st = b.style;
        const HEAD = { h1: D.HeadingLevel.HEADING_1, h2: D.HeadingLevel.HEADING_2, h3: D.HeadingLevel.HEADING_3, h4: D.HeadingLevel.HEADING_4 };
        if (HEAD[st]) { out.push(new D.Paragraph({ heading: HEAD[st], children: runs(b.runs, { color: undefined }) })); break; }
        const o = { children: [], spacing: { after: 90 } };
        let r = { ...base };
        if (st === "tnum") { r = { size: 60, bold: true, color: "C5DDE2" }; o.spacing = { after: 0 }; }
        if (st === "eyebrow") { r = { size: 17, bold: true, color: "D9661A" }; o.spacing = { after: 40 }; }
        if (st === "ced") { r = { size: 17, bold: true, color: "0B5C6B" }; }
        if (st === "mn") r = { size: 26, bold: true, color: "6A3D9A" };
        if (st === "tcap") { r = { size: 18, bold: true, color: "12303A" }; o.alignment = D.AlignmentType.CENTER; }
        if (st === "arrow") { r = { size: 20, bold: true, color: "0B5C6B" }; o.alignment = D.AlignmentType.CENTER; o.spacing = { before: 20, after: 20 }; o.keepNext = true; }
        if (st === "qt") r = { size: 34, bold: true, color: "FFFFFF" };
        if (st === "qstem") { o.spacing = { before: 160, after: 60 }; o.keepNext = true; o.indent = { left: 400, hanging: 400 }; }
        if (st === "choice") { o.indent = { left: 860, hanging: 460 }; o.spacing = { after: 30 }; o.keepNext = true; }
        if (st === "part") { o.indent = { left: 460, hanging: 460 }; o.spacing = { before: 100, after: 40 }; }
        if (st === "frqh") { o.spacing = { before: 240, after: 80 }; o.keepNext = true; }
        if (st === "keybar") { r = { size: 20, bold: true, color: "0B5C6B" }; }
        if (st === "ans") o.spacing = { after: 100 };
        if (b.small) r.size = 19;
        if (base.align) o.alignment = base.align;
        if (b.indent) o.indent = { left: 300 };
        o.children = runs(b.runs, r);
        out.push(new D.Paragraph(o));
        break;
      }
      case "list": out.push(...list(b, width)); break;
      case "table": out.push(...table(b, width)); break;
      case "box": out.push(...box(b, width)); break;
      case "slot": out.push(...box({ kind: "slot", label: "", blocks: [
        { k: "p", runs: [{ t: b.id, b: true, c: "8FA7AD" }] }, { k: "p", runs: [{ t: b.title, b: true, c: "0B5C6B" }] },
        { k: "p", runs: [{ t: "Labels: ", b: true, c: "D9661A" }, { t: b.labels }] }, { k: "p", runs: [{ t: b.note, i: true, c: "7A9196", small: true }] }] }, width)); break;
      case "img": out.push(image(b, width)); break;
      case "cap": out.push(new D.Paragraph({ spacing: { after: 160 }, children: runs(b.runs, { size: 18 }) })); break;
      case "hflow": out.push(...hflow(b, width)); break;
      case "grid": out.push(...grid(b, width)); break;
      case "stage": out.push(...stage(b, width)); break;
      case "lines": out.push(...lines(b.n)); break;
      case "break": out.push(new D.Paragraph({ children: [new D.PageBreak()] })); break;
      case "title": out.push(...titlePage()); break;
      case "toc": out.push(new D.Paragraph({ children: [new D.PageBreak()] }), new D.Paragraph({ heading: D.HeadingLevel.HEADING_1, children: [new D.TextRun("Contents")] }),
        new D.TableOfContents("Contents", { hyperlink: true, headingStyleRange: "1-1" }),
        new D.Paragraph({ children: [new D.TextRun({ text: "If page numbers are missing, right-click the contents and choose Update Field.", italics: true, size: 16, color: "888888" })] })); break;
      case "subunit": out.push(new D.Paragraph({ children: [new D.PageBreak()] }),
        new D.Paragraph({ spacing: { before: 2400 }, children: [new D.TextRun({ text: b.lbl.toUpperCase(), bold: true, size: 26, color: "D9661A", characterSpacing: 60 })] }),
        new D.Paragraph({ spacing: { after: 300 }, children: [new D.TextRun({ text: b.ttl, bold: true, size: 72, color: "0B5C6B", font: HFONT })] }),
        ...b.topics.map((t) => new D.Paragraph({ border: { left: border("D9661A", 30) }, indent: { left: 200 }, children: [new D.TextRun({ text: t, bold: true, size: 28, color: "333333" })] })),
        new D.Paragraph({ spacing: { before: 400 }, children: runs(b.contents, { size: 22, color: "444444" }) })); break;
    }
  }
  return out;
}

function titlePage() {
  const feat = ["Topics 4.1–4.7, aligned to the AP Biology CED", "Learning objectives & essential knowledge", "Labeled diagrams & flowcharts",
    "Real light micrographs of mitosis", "Misconception alerts & Do You Know? facts", "Mnemonics & a joke for every topic",
    "75 AP-style multiple-choice questions", "15 AP-style free-response questions", "Full answer explanations & scoring guides", "Graphing & data-analysis practice"];
  return [
    new D.Paragraph({ shading: { type: D.ShadingType.CLEAR, fill: "0B5C6B", color: "auto" }, spacing: { before: 600 }, children: [new D.TextRun({ text: "AP® BIOLOGY · COMPREHENSIVE STUDY GUIDE", bold: true, color: "FFFFFF", size: 22, characterSpacing: 40 })] }),
    new D.Paragraph({ shading: { type: D.ShadingType.CLEAR, fill: "0B5C6B", color: "auto" }, children: [new D.TextRun({ text: "Unit 4", bold: true, color: "FFFFFF", size: 110 })] }),
    new D.Paragraph({ shading: { type: D.ShadingType.CLEAR, fill: "0B5C6B", color: "auto" }, spacing: { after: 600 }, children: [new D.TextRun({ text: "Cell Communication and Cell Cycle", bold: true, color: "FFFFFF", size: 44 })] }),
    ...feat.map((f) => new D.Paragraph({ spacing: { after: 60 }, children: [new D.TextRun({ text: "✔  ", color: "D9661A", bold: true }), new D.TextRun({ text: f, size: 24 })] })),
    new D.Paragraph({ spacing: { before: 1600 }, children: [new D.TextRun({ text: process.env.GUIDE_AUTHOR || "DAVID SREERAMA", bold: true, size: 28, color: "0B5C6B" })] }),
    new D.Paragraph({ children: [new D.TextRun({ text: "AP® is a trademark registered by the College Board, which is not affiliated with, and does not endorse, this guide.", size: 16, color: "777777" })] }),
  ];
}

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 672, height: 1000 }, deviceScaleFactor: 2.5 });
  await page.goto("file://" + HTML, { waitUntil: "load" });
  await page.evaluate(() => document.fonts.ready);
  await page.addStyleTag({ content: ".slot-ph{min-height:0}" });
  const blocks = await page.evaluate(EXTRACT);
  const n = await page.evaluate(() => document.querySelectorAll("[data-shot]").length);
  for (let i = 1; i <= n; i++) {
    const loc = page.locator(`[data-shot="${i}"]`);
    await loc.scrollIntoViewIfNeeded();
    await loc.screenshot({ path: path.join(SHOTS, `s${i}.png`), omitBackground: false });
  }
  await browser.close();
  // The extracted section list starts with a page break before the first topic; drop the one right after the title page content.
  const coverBlock = blocks.find((b) => b.k === "cover");
  const rest = blocks.filter((b) => b.k !== "cover");
  // the cover is its own section, so the page break that opens the next page is not needed
  if (coverBlock && rest.length && rest[0].k === "break") rest.shift();
  const body = render(rest, W);

  const H = (size, before, after) => ({ run: { font: HFONT, size, bold: true, color: "0B5C6B" }, paragraph: { spacing: { before, after }, keepNext: true, keepLines: true } });
  const doc = new D.Document({
    creator: process.env.GUIDE_AUTHOR || "DAVID SREERAMA", title: TITLE,
    features: { updateFields: true },
    styles: {
      default: { document: { run: { font: FONT, size: 22 }, paragraph: { spacing: { line: 264, lineRule: D.LineRuleType.AUTO } } } },
      paragraphStyles: [
        { id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true, ...H(44, 120, 160) },
        { id: "Heading2", name: "Heading 2", basedOn: "Normal", next: "Normal", quickFormat: true,
          run: { font: HFONT, size: 30, bold: true, color: "0B5C6B" }, paragraph: { spacing: { before: 300, after: 120 }, keepNext: true, border: { bottom: border("0B5C6B", 12) } } },
        { id: "Heading3", name: "Heading 3", basedOn: "Normal", next: "Normal", quickFormat: true, run: { font: HFONT, size: 25, bold: true, color: "12303A" }, paragraph: { spacing: { before: 220, after: 80 }, keepNext: true } },
        { id: "Heading4", name: "Heading 4", basedOn: "Normal", next: "Normal", quickFormat: true, run: { font: HFONT, size: 22, bold: true, color: "0B5C6B" }, paragraph: { spacing: { before: 160, after: 60 }, keepNext: true } },
      ],
    },
    numbering: { config: [
      { reference: "bul", levels: [0, 1, 2].map((l) => ({ level: l, format: D.LevelFormat.BULLET, text: ["•", "–", "◦"][l], alignment: D.AlignmentType.LEFT, style: { paragraph: { indent: { left: 360 * (l + 1), hanging: 260 } } } })) },
      { reference: "num", levels: [0, 1].map((l) => ({ level: l, format: l ? D.LevelFormat.LOWER_ROMAN : D.LevelFormat.DECIMAL, text: `%${l + 1}.`, alignment: D.AlignmentType.LEFT, style: { paragraph: { indent: { left: 360 * (l + 1), hanging: 300 } } } })) },
    ] },
    sections: [...(coverBlock ? [{
      properties: { page: { size: { width: 12240, height: 15840 }, margin: { top: 0, bottom: 0, left: 0, right: 0, header: 0, footer: 0 } } },
      children: [new D.Paragraph({ spacing: { before: 0, after: 0, line: 240, lineRule: D.LineRuleType.AUTO }, children: [new D.ImageRun({
        type: "png", data: fs.readFileSync(path.join(SHOTS, `s${coverBlock.shot}.png`)), transformation: { width: 816, height: 1054 } })] })],
    }] : []), {
      properties: { page: { size: { width: 12240, height: 15840 }, margin: { top: 1080, bottom: 1080, left: 1080, right: 1080 } } },
      headers: { default: new D.Header({ children: [new D.Paragraph({ children: [new D.TextRun({ text: HEADER, size: 16, bold: true, color: "0B5C6B" })] })] }) },
      footers: { default: new D.Footer({ children: [new D.Paragraph({ alignment: D.AlignmentType.CENTER, children: [new D.TextRun({ children: [D.PageNumber.CURRENT], bold: true, size: 18, color: "0B5C6B" })] })] }) },
      children: body,
    }],
  });
  fs.writeFileSync(OUT, await D.Packer.toBuffer(doc));
  console.log("wrote", OUT, "images:", n);
})();
