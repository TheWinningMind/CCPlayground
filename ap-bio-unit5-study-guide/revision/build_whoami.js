// Builds the Unit 5 "Who Am I?" identity worksheet (all question sets, then the full answer key).
const fs = require('fs');
const path = require('path');
const {
  ImageRun, Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, WidthType, ShadingType, AlignmentType,
  BorderStyle, HeadingLevel, Header, Footer, PageNumber, PageBreak, TabStopType, TableLayoutType, VerticalAlign,
  PositionalTab, PositionalTabAlignment, PositionalTabRelativeTo, PositionalTabLeader,
} = require('docx');

const T = JSON.parse(fs.readFileSync(path.join(__dirname, 'whoami.json'), 'utf8'));
const OUT = path.join(__dirname, 'out');
const NAME = 'DAVID_SREERAMA_AP_Biology_Unit5_Who_Am_I_Identity_Questions_and_Answers.docx';

const FONT = 'Arial', TEAL = '0B5E6B', DARK = '1D2B33', AMBER = 'C77700', GREEN = '1F7A4D';
const W = 10080;
const COLORS = ['0B6E7F', '3949AB', 'B23A48', 'C77700', '2E7D32', '6A1B9A'];

function runs(text, base = {}) {
  text = String(text);
  const out = [];
  const re = /(\*\*(.+?)\*\*|\*(.+?)\*|\^(.+?)\^|~(.+?)~)/g;
  let last = 0, m;
  while ((m = re.exec(text))) {
    if (m.index > last) out.push(new TextRun({ text: text.slice(last, m.index), font: FONT, ...base }));
    if (m[2] !== undefined) out.push(...runs(m[2], { ...base, bold: true }));
    else if (m[3] !== undefined) out.push(new TextRun({ text: m[3], font: FONT, ...base, italics: true }));
    else if (m[4] !== undefined) out.push(new TextRun({ text: m[4], font: FONT, ...base, superScript: true }));
    else if (m[5] !== undefined) out.push(new TextRun({ text: m[5], font: FONT, ...base, subScript: true }));
    last = re.lastIndex;
  }
  if (last < text.length) out.push(new TextRun({ text: text.slice(last), font: FONT, ...base }));
  return out;
}
const P = (text, opts = {}, base = {}) => new Paragraph({ children: runs(text, base), ...opts });
const pad = n => String(n).padStart(2, '0');

function bar(text, sub, fill) {
  const shade = { type: ShadingType.CLEAR, fill, color: 'auto' };
  return [
    new Paragraph({ shading: shade, spacing: { before: 0, after: 0 },
      children: [new TextRun({ text: '  ' + text, font: FONT, size: 34, bold: true, color: 'FFFFFF' })] }),
    new Paragraph({ shading: shade, spacing: { before: 0, after: 160 },
      children: [new TextRun({ text: '  ' + sub, font: FONT, size: 19, color: 'F0F4F5' })] }),
  ];
}
function h1(text, color = TEAL) {
  return new Paragraph({ heading: HeadingLevel.HEADING_1, keepNext: true,
    border: { bottom: { style: BorderStyle.SINGLE, size: 10, color, space: 3 } }, children: runs(text, { color }) });
}
function partHead(text, color) {
  return new Paragraph({ keepNext: true, spacing: { before: 200, after: 100 },
    shading: { type: ShadingType.CLEAR, fill: 'EEF4F5', color: 'auto' },
    border: { left: { style: BorderStyle.SINGLE, size: 24, color, space: 6 } },
    children: runs(text, { bold: true, size: 20, color }) });
}
const answerLine = () => new Paragraph({ spacing: { before: 60, after: 160 }, indent: { left: 460 },
  tabStops: [{ type: TabStopType.RIGHT, position: W, leader: 'underscore' }],
  children: [new TextRun({ text: 'Answer: ', font: FONT, size: 20, bold: true, color: '5A6A72' }),
    new TextRun({ text: '\t', font: FONT, size: 20 })] });

function clue(n, text) {
  return new Paragraph({ keepNext: true, keepLines: true, spacing: { before: 60, after: 0, line: 276, lineRule: 'auto' },
    indent: { left: 460, hanging: 460 },
    children: [new TextRun({ text: pad(n) + '.\t', font: FONT, size: 21, bold: true, color: TEAL }), ...runs(text, { size: 21 })],
    tabStops: [{ type: TabStopType.LEFT, position: 460 }] });
}

function cell(children, width, fill) {
  return new TableCell({ width: { size: width, type: WidthType.DXA },
    shading: fill ? { type: ShadingType.CLEAR, fill, color: 'auto' } : undefined,
    margins: { top: 60, bottom: 60, left: 110, right: 110 }, verticalAlign: VerticalAlign.CENTER,
    children: Array.isArray(children) ? children : [children] });
}
const borders = c => ({ top: { style: BorderStyle.SINGLE, size: 4, color: c }, bottom: { style: BorderStyle.SINGLE, size: 4, color: c },
  left: { style: BorderStyle.SINGLE, size: 4, color: c }, right: { style: BorderStyle.SINGLE, size: 4, color: c },
  insideHorizontal: { style: BorderStyle.SINGLE, size: 4, color: c }, insideVertical: { style: BorderStyle.SINGLE, size: 4, color: c } });

function overviewTable() {
  const widths = [1300, 4380, 1500, 1450, 1450];
  const head = new TableRow({ tableHeader: true, children: ['Topic', 'Title', 'Clues', 'Score', 'To review']
    .map((h, i) => cell(P(h, { spacing: { after: 0 } }, { bold: true, color: 'FFFFFF', size: 19 }), widths[i], TEAL)) });
  const rows = T.map((t, i) => new TableRow({ children: [
    cell(P(t.num, { spacing: { after: 0 } }, { bold: true, size: 19, color: COLORS[i] }), widths[0], 'F6FAFA'),
    cell(P(t.title, { spacing: { after: 0 } }, { size: 19 }), widths[1], 'FFFFFF'),
    cell(P('01–30', { spacing: { after: 0 } }, { size: 19 }), widths[2], 'FFFFFF'),
    cell(P('____ / 30', { spacing: { after: 0 } }, { size: 19 }), widths[3], 'FFFFFF'),
    cell(P('', { spacing: { after: 0 } }), widths[4], 'FFFFFF')] }));
  rows.push(new TableRow({ children: [
    cell(P('Total', { spacing: { after: 0 } }, { bold: true, size: 19 }), widths[0], 'EEF4F5'),
    cell(P('Unit 5: Heredity', { spacing: { after: 0 } }, { bold: true, size: 19 }), widths[1], 'EEF4F5'),
    cell(P('180', { spacing: { after: 0 } }, { bold: true, size: 19 }), widths[2], 'EEF4F5'),
    cell(P('____ / 180', { spacing: { after: 0 } }, { bold: true, size: 19 }), widths[3], 'EEF4F5'),
    cell(P('', { spacing: { after: 0 } }), widths[4], 'EEF4F5')] }));
  return new Table({ width: { size: W, type: WidthType.DXA }, columnWidths: widths, layout: TableLayoutType.FIXED, borders: borders('B7C7CC'), rows: [head, ...rows] });
}

const children = [];
// ---- cover / directions ----
children.push(...bar('Who Am I?  Unit 5 Heredity Identity Challenge', 'AP Biology  •  Topics 5.1–5.6  •  180 first-person identity clues, including figure-based clues, with a full answer key', TEAL));
children.push(P('**SCIENTIFIC VOCABULARY & CONCEPT REINFORCEMENT**', { spacing: { before: 120 } }, { size: 22, color: TEAL }));
children.push(P('Student: _________________________________    Class: ____________    Date: __________________', { spacing: { before: 160, after: 160 } }, { size: 21 }));
children.push(h1('Directions'));
children.push(P('Each clue is written in the first person by a biological term, structure, process, person or number. Read the clue and write the **precise scientific term** on the answer line. Use correct notation (for example, superscripts in genotypes such as X^a^Y, and ratios such as 3 : 1).', {}, { size: 21 }));
children.push(P('Each topic has **30 clues** in four parts. **Part A**: foundational vocabulary. **Part B**: structure–function and process clues. **Part C**: application and scenario clues, some needing a short calculation. **Part D**: visual identification. Examine the figure; the letters A–E mark locations, not answers.', {}, { size: 21 }));
children.push(P('Score 1 point for each accurate term. Equivalent scientific terms are acceptable; related but different terms are not (for example, “sister chromatid” is not accepted for “homologous chromosome”). The **answer key**, with a short explanation for every answer, follows all six question sets.', {}, { size: 21 }));
children.push(h1('Score Tracker'));
children.push(overviewTable());
children.push(P('**Tip:** Attempt each set without notes first. Then use the answer key and list any missed terms under “To review”. Repeat those clues a few days later to strengthen recall.', { spacing: { before: 200 } }, { size: 20, color: '33454D' }));
children.push(P('Original supplementary retrieval practice aligned to the AP Biology Course and Exam Description, Unit 5: Heredity. Not official College Board material; no endorsement is implied.', { spacing: { before: 200 } }, { size: 17, italics: true, color: '6A7A82' }));

// ---- question sets ----
T.forEach((t, ti) => {
  const col = COLORS[ti];
  children.push(new Paragraph({ children: [new PageBreak()] }));
  children.push(...bar(`TOPIC ${t.num}  |  ${t.title}`, `Who Am I?  •  30 identity clues  •  ${t.focus}`, col));
  children.push(P('Name: ______________________________        Score: ____ / 30        Terms to review: ________', { spacing: { after: 80 } }, { size: 19, color: '33454D' }));
  let n = 1;
  for (const [title, items] of t.parts) {
    children.push(partHead(title, col));
    if (title.startsWith('PART D')) {
      const png = path.join(__dirname, 'img', t.fig.img + '.png');
      const buf = fs.readFileSync(png);
      const w = buf.readUInt32BE(16), h = buf.readUInt32BE(20);
      const tw = 640, th = Math.round(h * tw / w);
      children.push(new Paragraph({ alignment: AlignmentType.CENTER, keepNext: true, spacing: { before: 80, after: 40, line: 240, lineRule: 'auto' },
        children: [new ImageRun({ type: 'png', data: buf, transformation: { width: tw, height: th },
          altText: { title: t.fig.img, description: t.fig.caption, name: t.fig.img } })] }));
      children.push(P(t.fig.caption, { alignment: AlignmentType.CENTER, spacing: { after: 120 } }, { italics: true, size: 17, color: '4A5A62' }));
    }
    for (const [q] of items) { children.push(clue(n++, q)); children.push(answerLine()); }
  }
});

// ---- answer key ----
children.push(new Paragraph({ children: [new PageBreak()] }));
children.push(...bar('ANSWER KEY  •  Who Am I?  Unit 5 Heredity', 'Required term in bold, followed by a concise explanation. Accept unambiguous, scientifically equivalent terms.', GREEN));
T.forEach((t, ti) => {
  const col = COLORS[ti];
  children.push(new Paragraph({ keepNext: true, spacing: { before: ti ? 260 : 80, after: 100 },
    shading: { type: ShadingType.CLEAR, fill: col, color: 'auto' },
    children: [new TextRun({ text: `  TOPIC ${t.num}  |  ${t.title}  •  30 answers`, font: FONT, size: 22, bold: true, color: 'FFFFFF' })] }));
  let n = 1;
  for (const [title, items] of t.parts) {
    children.push(new Paragraph({ keepNext: true, spacing: { before: 100, after: 40 }, children: runs(title, { bold: true, size: 18, color: col }) }));
    for (const [, a, e] of items) {
      children.push(new Paragraph({ keepLines: true, spacing: { before: 0, after: 70, line: 264, lineRule: 'auto' },
        indent: { left: 460, hanging: 460 }, tabStops: [{ type: TabStopType.LEFT, position: 460 }],
        children: [new TextRun({ text: pad(n++) + '.\t', font: FONT, size: 19, bold: true, color: col }),
          ...runs(a, { size: 19, bold: true }), new TextRun({ text: '  —  ', font: FONT, size: 19, color: '7A8A92' }),
          ...runs(e, { size: 19, color: '33454D' })] }));
    }
  }
});

const doc = new Document({
  creator: 'DAVID SREERAMA', title: 'AP Biology Unit 5 Who Am I? Identity Challenge',
  styles: {
    default: { document: { run: { font: FONT, size: 21, color: DARK }, paragraph: { spacing: { after: 100, line: 276, lineRule: 'auto' } } } },
    paragraphStyles: [{ id: 'Heading1', name: 'Heading 1', basedOn: 'Normal', next: 'Normal', quickFormat: true,
      run: { font: FONT, size: 28, bold: true, color: TEAL }, paragraph: { spacing: { before: 240, after: 120 }, keepNext: true, outlineLevel: 0 } }],
  },
  sections: [{
    properties: { page: { size: { width: 12240, height: 15840 }, margin: { top: 1000, bottom: 900, left: 1080, right: 1080, header: 500, footer: 450 } } },
    headers: { default: new Header({ children: [new Paragraph({ tabStops: [{ type: TabStopType.RIGHT, position: W }],
      border: { bottom: { style: BorderStyle.SINGLE, size: 6, color: 'B7C7CC', space: 4 } },
      children: [new TextRun({ text: 'DAVID SREERAMA  •  AP BIOLOGY UNIT 5: HEREDITY', font: FONT, size: 16, bold: true, color: TEAL }),
        new TextRun({ text: '\tWho Am I? Identity Challenge', font: FONT, size: 16, color: '5A6A72' })] })] }) },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER,
      children: [new TextRun({ text: 'Page ', font: FONT, size: 16, color: '7A8A92' }),
        new TextRun({ children: [PageNumber.CURRENT], font: FONT, size: 16, color: '7A8A92' })] })] }) },
    children,
  }],
});

Packer.toBuffer(doc).then(buf => { fs.writeFileSync(path.join(OUT, NAME), buf); console.log(NAME, (buf.length / 1024).toFixed(0) + ' KB'); });
