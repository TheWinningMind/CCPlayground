// Build a Word document listing the images still needed for the Unit 4 guide.
// Usage: node tools/build_needed_docx.js <needed.json> <out.docx>
const fs = require("fs");
const D = require("docx");
const [, , IN, OUT] = process.argv;
const items = JSON.parse(fs.readFileSync(IN, "utf8"));

const TEAL = "0B5C6B", ORANGE = "D9661A", GRAY = "C9D3D6";
const W = 10080; // 7 in text width (0.75 in margins)
const PPI = 300;
const inch = (px) => (px / PPI).toFixed(2);
const b = (c = GRAY) => ({ style: D.BorderStyle.SINGLE, size: 4, color: c });
const borders = { top: b(), bottom: b(), left: b(), right: b() };
const P = (text, o = {}) => new D.Paragraph({ spacing: { after: o.after ?? 100 }, alignment: o.align, keepNext: o.keepNext,
  children: Array.isArray(text) ? text : [new D.TextRun({ text, bold: o.bold, size: o.size, color: o.color, italics: o.italics })] });
const R = (text, o = {}) => new D.TextRun({ text, ...o });

function cell(content, w, o = {}) {
  const kids = Array.isArray(content) ? content : [P(content, { after: 0, bold: o.bold, size: o.size ?? 18, color: o.color })];
  return new D.TableCell({ width: { size: w, type: D.WidthType.DXA }, borders, verticalAlign: D.VerticalAlign.CENTER,
    shading: o.fill ? { type: D.ShadingType.CLEAR, fill: o.fill, color: "auto" } : undefined,
    margins: { top: 50, bottom: 50, left: 90, right: 90 }, children: kids });
}
function table(widths, header, rows) {
  const hdr = new D.TableRow({ tableHeader: true, cantSplit: true, children: header.map((h, i) => cell(h, widths[i], { bold: true, color: "FFFFFF", fill: TEAL })) });
  const body = rows.map((r, ri) => new D.TableRow({ cantSplit: true, children: r.map((c, i) => cell(c, widths[i], { fill: ri % 2 ? "FFFFFF" : "F3F8F9" })) }));
  return new D.Table({ width: { size: W, type: D.WidthType.DXA }, columnWidths: widths, rows: [hdr, ...body] });
}
function kv(rows) {
  const widths = [2300, W - 2300];
  return new D.Table({ width: { size: W, type: D.WidthType.DXA }, columnWidths: widths, rows: rows.map(([k, v]) =>
    new D.TableRow({ cantSplit: true, children: [cell(k, widths[0], { bold: true, fill: "E3F1F3", color: TEAL }), cell(v, widths[1])] })) });
}
const shapeName = { tall: "Tall (full width)", standard: "Standard (full width)", half: "Wide strip (full width)" };
const sizeText = (o) => `${o.w} × ${o.h} px`;
const printText = (o) => `${inch(o.w)} × ${inch(o.h)} in at ${PPI} ppi`;

const children = [];
children.push(new D.Paragraph({ heading: D.HeadingLevel.TITLE, children: [R("AP Biology Unit 4: Images Still Needed")] }));
children.push(P(`${items.length} images are still needed to fill the empty image slots in the Unit 4 study guide. For each one, this document gives the file name to use, the exact size, where it appears in the guide, what to draw, and the labels it must show.`));

children.push(new D.Paragraph({ heading: D.HeadingLevel.HEADING_1, children: [R("Specifications for every image")] }));
children.push(kv([
  ["File format", "PNG (JPG is also accepted)"],
  ["Resolution", "300 pixels per inch (ppi), so the image prints sharply"],
  ["Width", "2118 px (7.06 in) for every image: the full text width of the page, the same as your first set (Figures 1.1–3.9)"],
  ["Height", "Depends on the shape (see the next table and each image's entry)"],
  ["Color", "Grayscale, detailed pencil-style shading, to match your first set. The prompts mention colors only to suggest contrast; use light and dark tones instead."],
  ["Background", "Plain white"],
  ["Labels", "Either draw the listed labels on the image with leader lines (as in your first set), or leave it unlabeled and the labels will be typeset onto it."],
  ["File name", "Use the exact file name given for each image. It must begin with the slot ID (for example A07_), which is how the build places it."],
  ["Where to put files", "Upload to the folder ap-bio-unit4-study-guide/img/fig/ on the GitHub branch claude/gifted-maxwell-6asaq1, or attach them in the chat."],
]));
children.push(P("", { after: 160 }));

children.push(new D.Paragraph({ heading: D.HeadingLevel.HEADING_2, children: [R("Image shapes")] }));
children.push(table([2900, 2300, 2580, 2300], ["Shape", "Size (pixels)", "Print size", "Used for"], [
  ["Wide strip", "2118 × 600 px", "7.06 × 2.00 in", "Simple scenes and side-by-side comparisons"],
  ["Standard", "2118 × 750 px", "7.06 × 2.50 in", "Most single diagrams"],
  ["Tall", "2118 × 1270 px", "7.06 × 4.23 in", "Multi-step sequences and six-panel series"],
]));
children.push(P("", { after: 160 }));

children.push(new D.Paragraph({ heading: D.HeadingLevel.HEADING_2, children: [R("Style prompt (paste at the start of every AI prompt)")] }));
children.push(new D.Table({ width: { size: W, type: D.WidthType.DXA }, columnWidths: [W], rows: [new D.TableRow({ children: [new D.TableCell({
  width: { size: W, type: D.WidthType.DXA }, shading: { type: D.ShadingType.CLEAR, fill: "F2EBFA", color: "auto" },
  borders: { top: b("6A3D9A"), bottom: b("6A3D9A"), left: b("6A3D9A"), right: b("6A3D9A") }, margins: { top: 100, bottom: 100, left: 140, right: 140 },
  children: [P("Style: high-quality biology textbook illustration in grayscale, detailed pencil-style shading with realistic 3D form, soft lighting, accurate cell-biology proportions, plain white background, no color, no text, no letters, no numbers, no labels. Wide landscape format, 2118 × [height] pixels, 300 ppi.", { after: 0, italics: true })] })] })] }));
children.push(P("", { after: 160 }));

children.push(new D.Paragraph({ heading: D.HeadingLevel.HEADING_1, children: [R("Summary of all images")] }));
const sw = [700, 3780, 1500, 1500, 1300, 1300];
children.push(table(sw, ["ID", "File name", "Size (px)", "Print size (in)", "Priority", "Topic"],
  items.map((o) => [o.id, o.file, `${o.w} × ${o.h}`, `${inch(o.w)} × ${inch(o.h)}`, o.priority.replace(/ \(.*\)/, ""), o.topic.replace("Topic ", "")])));
children.push(P("Priority: Essential images are needed for the core concepts; Recommended images strengthen understanding; Optional images add depth. C06, C07 and C09 are lower priority because the guide already has my own color diagrams for them.", { size: 18, italics: true, color: "555555" }));

let group = "";
for (const o of items) {
  const g = { A: "Sub-unit A: Topics 4.1–4.3", B: "Sub-unit B: Topic 4.4", C: "Sub-unit C: Topics 4.5–4.7" }[o.id[0]];
  if (g !== group) { group = g; children.push(new D.Paragraph({ heading: D.HeadingLevel.HEADING_1, pageBreakBefore: true, children: [R(g)] })); }
  children.push(new D.Paragraph({ heading: D.HeadingLevel.HEADING_2, children: [R(`${o.id}  ·  ${o.title}`)] }));
  children.push(kv([
    ["File name", o.file],
    ["Size", `${sizeText(o)}  (${shapeName[o.shape] || o.shape})`],
    ["Print size", printText(o)],
    ["Priority", o.priority],
    ["Placement in guide", `${o.topic}, section: ${o.section}`],
    ["Caption in guide", o.caption || o.title],
  ]));
  children.push(new D.Paragraph({ heading: D.HeadingLevel.HEADING_3, children: [R("What to draw")] }));
  children.push(P(o.prompt));
  children.push(new D.Paragraph({ heading: D.HeadingLevel.HEADING_3, children: [R(`Labels to include (${o.labels.length})`)] }));
  for (const l of o.labels) children.push(new D.Paragraph({ numbering: { reference: "bul", level: 0 }, spacing: { after: 30 }, children: [R(l)] }));
  children.push(P("", { after: 200 }));
}

const H = (id, size, color, before, after) => ({ id, name: id.replace(/(\d)/, " $1"), basedOn: "Normal", next: "Normal", quickFormat: true,
  run: { font: "Arial", size, bold: true, color }, paragraph: { spacing: { before, after }, keepNext: true } });
const doc = new D.Document({
  title: "AP Biology Unit 4: Images Still Needed",
  styles: {
    default: { document: { run: { font: "Arial", size: 21 } } },
    paragraphStyles: [
      { id: "Title", name: "Title", basedOn: "Normal", next: "Normal", run: { font: "Arial", size: 40, bold: true, color: TEAL }, paragraph: { spacing: { before: 0, after: 200 } } },
      H("Heading1", 30, TEAL, 240, 120), H("Heading2", 25, ORANGE, 220, 100), H("Heading3", 21, TEAL, 140, 60),
    ],
  },
  numbering: { config: [{ reference: "bul", levels: [{ level: 0, format: D.LevelFormat.BULLET, text: "\u2022", alignment: D.AlignmentType.LEFT, style: { paragraph: { indent: { left: 360, hanging: 260 } } } }] }] },
  sections: [{
    properties: { page: { size: { width: 12240, height: 15840 }, margin: { top: 1080, bottom: 1080, left: 1080, right: 1080 } } },
    headers: { default: new D.Header({ children: [P([R("AP Biology Unit 4 \u2022 Images Still Needed", { size: 16, bold: true, color: TEAL })], { after: 0 })] }) },
    footers: { default: new D.Footer({ children: [new D.Paragraph({ alignment: D.AlignmentType.CENTER, children: [R("", { children: [D.PageNumber.CURRENT], size: 18, color: TEAL, bold: true })] })] }) },
    children,
  }],
});
D.Packer.toBuffer(doc).then((buf) => { fs.writeFileSync(OUT, buf); console.log("wrote", OUT); });
