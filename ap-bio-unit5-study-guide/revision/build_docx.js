// Builds one Word document per lesson plus a unit overview from content.json and img/*.png.
const fs = require('fs');
const path = require('path');
const {
  Document, Packer, Paragraph, TextRun, ImageRun, Table, TableRow, TableCell, WidthType, ShadingType,
  AlignmentType, BorderStyle, HeadingLevel, PageOrientation, Header, Footer, PageNumber, LevelFormat,
  PageBreak, TabStopType, VerticalAlign, TableLayoutType,
} = require('docx');

const C = JSON.parse(fs.readFileSync(path.join(__dirname, 'content.json'), 'utf8'));
const SIZES = JSON.parse(fs.readFileSync(path.join(__dirname, 'img', 'sizes.json'), 'utf8'));
const OUT = path.join(__dirname, 'out', 'AP_Biology_Unit5_MindMaps_Flowcharts');
fs.mkdirSync(OUT, { recursive: true });

const FONT = 'Arial';
const TEAL = '0B5E6B', DARK = '1D2B33', AMBER = 'C77700', RED = 'B23A48', GREEN = '1F7A4D';
const W = 10080; // content width in DXA (US Letter, 0.75" margins)

// ---- inline markup: **bold**, *italic*, ^sup^, ~sub~ ----
function runs(text, base = {}) {
  text = String(text).replace(/&amp;/g, '&');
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

function banner(lessonLabel, title, sub) {
  return [
    new Paragraph({
      shading: { type: ShadingType.CLEAR, fill: TEAL, color: 'auto' },
      spacing: { before: 0, after: 0 }, indent: { left: 0, right: 0 },
      children: [new TextRun({ text: '  ' + lessonLabel, font: FONT, size: 22, bold: true, color: 'CDEBEF' })],
    }),
    new Paragraph({
      shading: { type: ShadingType.CLEAR, fill: TEAL, color: 'auto' },
      spacing: { before: 0, after: 0 },
      children: [new TextRun({ text: '  ' + title, font: FONT, size: 44, bold: true, color: 'FFFFFF' })],
    }),
    new Paragraph({
      shading: { type: ShadingType.CLEAR, fill: TEAL, color: 'auto' },
      spacing: { before: 0, after: 240 },
      children: [new TextRun({ text: '  ' + sub, font: FONT, size: 21, color: 'E3F3F5' })],
    }),
  ];
}

function h1(text, color = TEAL) {
  return new Paragraph({
    heading: HeadingLevel.HEADING_1, keepNext: true,
    border: { bottom: { style: BorderStyle.SINGLE, size: 12, color, space: 4 } },
    children: runs(text, { color }),
  });
}
function h2(text) { return new Paragraph({ heading: HeadingLevel.HEADING_2, keepNext: true, children: runs(text) }); }

function boxPara(text, fill, borderColor, opts = {}) {
  return new Paragraph({
    shading: { type: ShadingType.CLEAR, fill, color: 'auto' },
    border: { left: { style: BorderStyle.SINGLE, size: 24, color: borderColor, space: 8 } },
    indent: { left: 180, right: 120 },
    spacing: { before: 0, after: 0, line: 290, lineRule: 'auto' },
    children: runs(text, opts.base || {}),
    ...(opts.p || {}),
  });
}

function cell(children, width, fill, opts = {}) {
  return new TableCell({
    width: { size: width, type: WidthType.DXA },
    shading: fill ? { type: ShadingType.CLEAR, fill, color: 'auto' } : undefined,
    margins: { top: 70, bottom: 70, left: 110, right: 110 },
    verticalAlign: opts.va || VerticalAlign.TOP,
    children: Array.isArray(children) ? children : [children],
  });
}
const tblBorders = (c = 'B7C7CC') => ({
  top: { style: BorderStyle.SINGLE, size: 4, color: c }, bottom: { style: BorderStyle.SINGLE, size: 4, color: c },
  left: { style: BorderStyle.SINGLE, size: 4, color: c }, right: { style: BorderStyle.SINGLE, size: 4, color: c },
  insideHorizontal: { style: BorderStyle.SINGLE, size: 4, color: c }, insideVertical: { style: BorderStyle.SINGLE, size: 4, color: c },
});

function dataTable(t) {
  const sum = t.widths.reduce((a, b) => a + b, 0);
  const widths = t.widths.map(w => Math.round(w * W / sum));
  widths[widths.length - 1] += W - widths.reduce((a, b) => a + b, 0);
  const head = new TableRow({
    tableHeader: true, cantSplit: true,
    children: t.head.map((h, i) => cell(P(h, { spacing: { after: 0 } }, { bold: true, color: 'FFFFFF', size: 19 }), widths[i], TEAL)),
  });
  const rows = t.rows.map((r, ri) => new TableRow({
    cantSplit: true,
    children: r.map((c, i) => cell(P(c, { spacing: { after: 0 } }, { size: 19, bold: i === 0 }), widths[i], ri % 2 ? 'F2F7F8' : 'FFFFFF')),
  }));
  return [
    h2(t.title),
    new Table({ width: { size: W, type: WidthType.DXA }, columnWidths: widths, layout: TableLayoutType.FIXED, borders: tblBorders(), rows: [head, ...rows] }),
    P(t.caption, { spacing: { before: 60, after: 240 } }, { italics: true, size: 17, color: '4A5A62' }),
  ];
}

function image(id, maxWpx, maxHpx) {
  const [w, h] = SIZES[id];
  const s = Math.min(maxWpx / w, maxHpx / h);
  return new Paragraph({
    alignment: AlignmentType.CENTER, keepNext: true, spacing: { before: 60, after: 60, line: 240, lineRule: 'auto' },
    children: [new ImageRun({ type: 'png', data: fs.readFileSync(path.join(__dirname, 'img', id + '.png')),
      transformation: { width: Math.round(w * s), height: Math.round(h * s) },
      altText: { title: id, description: id, name: id } })],
  });
}

function misconceptionTable(list) {
  const widths = [600, 2900, 3900, 2680];
  const head = new TableRow({
    tableHeader: true, cantSplit: true,
    children: [
      cell(P('#', { alignment: AlignmentType.CENTER, spacing: { after: 0 } }, { bold: true, color: 'FFFFFF', size: 19 }), widths[0], RED),
      cell(P('✗  Misconception', { spacing: { after: 0 } }, { bold: true, color: 'FFFFFF', size: 19 }), widths[1], RED),
      cell(P('✓  Scientifically accurate (AP) concept', { spacing: { after: 0 } }, { bold: true, color: 'FFFFFF', size: 19 }), widths[2], GREEN),
      cell(P('How the AP exam tests it', { spacing: { after: 0 } }, { bold: true, color: 'FFFFFF', size: 19 }), widths[3], TEAL),
    ],
  });
  const rows = list.map(([wrong, right, exam], i) => new TableRow({
    cantSplit: true,
    children: [
      cell(P(String(i + 1), { alignment: AlignmentType.CENTER, spacing: { after: 0 } }, { bold: true, size: 20, color: RED }), widths[0], 'FBEFF1', { va: VerticalAlign.CENTER }),
      cell(P(wrong, { spacing: { after: 0 } }, { size: 19, italics: true }), widths[1], 'FDF5F6'),
      cell(P(right, { spacing: { after: 0 } }, { size: 19 }), widths[2], 'F1F8F3'),
      cell(P(exam, { spacing: { after: 0 } }, { size: 18, color: '33454D' }), widths[3], 'F2F7F8'),
    ],
  }));
  return new Table({ width: { size: W, type: WidthType.DXA }, columnWidths: widths, layout: TableLayoutType.FIXED, borders: tblBorders('D9C2C6'), rows: [head, ...rows] });
}

function dykBlocks(list) {
  const out = [];
  list.forEach(([fact, link], i) => {
    out.push(boxPara(`**Do You Know? #${i + 1}**`, 'FFF4D9', AMBER, { base: { size: 20, color: '8A5200' }, p: { keepNext: true, keepLines: true, spacing: { before: 0, after: 0 } } }));
    out.push(boxPara(fact, 'FFF9EA', AMBER, { base: { size: 20 }, p: { keepNext: true, keepLines: true } }));
    out.push(boxPara(`**AP link:** ${link}`, 'FFF9EA', AMBER, { base: { size: 18, color: '4A5A62', italics: true }, p: { keepLines: true, spacing: { before: 0, after: 200 } } }));
  });
  return out;
}

const styles = {
  default: { document: { run: { font: FONT, size: 21, color: DARK }, paragraph: { spacing: { after: 100, line: 276, lineRule: 'auto' } } } },
  paragraphStyles: [
    { id: 'Heading1', name: 'Heading 1', basedOn: 'Normal', next: 'Normal', quickFormat: true,
      run: { font: FONT, size: 32, bold: true, color: TEAL }, paragraph: { spacing: { before: 280, after: 160 }, keepNext: true, outlineLevel: 0 } },
    { id: 'Heading2', name: 'Heading 2', basedOn: 'Normal', next: 'Normal', quickFormat: true,
      run: { font: FONT, size: 25, bold: true, color: '0A4F5C' }, paragraph: { spacing: { before: 220, after: 100 }, keepNext: true, outlineLevel: 1 } },
  ],
};
const numbering = { config: [{ reference: 'bul', levels: [{ level: 0, format: LevelFormat.BULLET, text: '•', alignment: AlignmentType.LEFT,
  style: { paragraph: { indent: { left: 400, hanging: 260 } } } }] },
  { reference: 'num', levels: [{ level: 0, format: LevelFormat.DECIMAL, text: '%1.', alignment: AlignmentType.LEFT,
  style: { paragraph: { indent: { left: 400, hanging: 300 } } } }] }] };
const bullet = (t, base = {}) => new Paragraph({ numbering: { reference: 'bul', level: 0 }, spacing: { after: 60 }, children: runs(t, base) });
const numbered = (t, base = {}) => new Paragraph({ numbering: { reference: 'num', level: 0 }, spacing: { after: 60 }, children: runs(t, base) });

function headerFooter(label, tab = 10080) {
  return {
    headers: { default: new Header({ children: [new Paragraph({
      tabStops: [{ type: TabStopType.RIGHT, position: tab }],
      border: { bottom: { style: BorderStyle.SINGLE, size: 6, color: 'B7C7CC', space: 4 } },
      children: [new TextRun({ text: 'AP BIOLOGY  ·  UNIT 5: HEREDITY', font: FONT, size: 16, bold: true, color: TEAL }),
                 new TextRun({ text: '\t' + label, font: FONT, size: 16, color: '5A6A72' })] })] }) },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER,
      children: [new TextRun({ text: 'Mind Maps · Flowcharts · Misconceptions · Do You Know?   |   Page ', font: FONT, size: 16, color: '7A8A92' }),
                 new TextRun({ children: [PageNumber.CURRENT], font: FONT, size: 16, color: '7A8A92' })] })] }) },
  };
}
const PORTRAIT = { page: { size: { width: 12240, height: 15840 }, margin: { top: 1000, bottom: 900, left: 1080, right: 1080, header: 500, footer: 450 } } };
const LANDSCAPE = { page: { size: { width: 12240, height: 15840, orientation: PageOrientation.LANDSCAPE }, margin: { top: 900, bottom: 800, left: 720, right: 720, header: 400, footer: 400 } } };

function lessonDoc(L) {
  const label = `Lesson ${L.num}: ${L.title}`;
  const hf = headerFooter(label); const hfL = headerFooter(label, 14400);
  // Section 1: overview
  const s1 = [
    ...banner(`LESSON ${L.num}`, L.title, L.topics),
    h1('Learning Objectives (AP CED)'),
    ...L.objectives.map(o => boxPara(o, 'EEF7F8', TEAL, { base: { size: 21 }, p: { spacing: { before: 0, after: 80 } } })),
    h1('What You Must Know for the Exam'),
    ...L.focus.map(f => bullet(f)),
    h1('Essential Vocabulary'),
    vocabTable(L.vocab),
    h1('Inside This Lesson Pack'),
    numbered('**Mind Map**: the whole topic on one landscape page; read from the centre outward.'),
    numbered(`**Flowcharts** (${L.flowcharts.length}): step-by-step processes and decision paths in AP language.`),
    numbered('**Key Tables**: comparisons and ratios that appear on the exam.'),
    numbered(`**Common Misconceptions** (${L.misconceptions.length}): the error, the correct concept, and how the exam tests it.`),
    numbered(`**Do You Know? Facts** (${L.dyk.length}): surprising facts, each tied back to the AP content.`),
    P('**Study tip:** Cover the right-hand column of the misconceptions table and explain the correct concept aloud before you check. Then redraw each flowchart from memory.', { spacing: { before: 160 } }, { size: 20, color: '33454D' }),
  ];
  // Section 2: mind map (landscape)
  const s2 = [
    new Paragraph({ heading: HeadingLevel.HEADING_1, spacing: { before: 0, after: 80 }, children: runs(`Mind Map: ${L.title}`, { color: TEAL }) }),
    image(L.mindmap.id, 960, 590),
    P('Read the map from the centre outward. Each coloured branch is one big idea; the dark top card links this lesson to the rest of the unit.', { alignment: AlignmentType.CENTER, spacing: { before: 40 } }, { italics: true, size: 17, color: '4A5A62' }),
  ];
  // Section 3: flowcharts, tables, misconceptions, DYK
  const s3 = [h1('Flowcharts')];
  let used = 60; const PAGE = 880;
  L.flowcharts.forEach((f, i) => {
    const [w, h] = SIZES[f.id];
    const dh = Math.min(h * Math.min(672 / w, 800 / h), 800) + 70;
    if (i > 0 && used + dh > PAGE) { s3.push(new Paragraph({ children: [new PageBreak()] })); used = 0; }
    used += dh;
    s3.push(image(f.id, 672, 800));
    s3.push(P(f.caption, { alignment: AlignmentType.CENTER, spacing: { before: 40, after: 280 } }, { italics: true, size: 18, color: '4A5A62' }));
  });
  s3.push(new Paragraph({ children: [new PageBreak()] }));
  s3.push(h1('Key Tables'));
  for (const t of L.tables) s3.push(...dataTable(t));
  s3.push(new Paragraph({ children: [new PageBreak()] }));
  s3.push(h1('Common Misconceptions', RED));
  s3.push(P('Each row pairs a common error with the scientifically accurate concept, written as the AP exam expects, and how the idea is usually tested.', { spacing: { after: 140 } }, { size: 20, color: '33454D' }));
  s3.push(misconceptionTable(L.misconceptions));
  s3.push(new Paragraph({ children: [new PageBreak()] }));
  s3.push(h1('Do You Know? Facts', AMBER));
  s3.push(P('Real-world facts and stories from the history of biology. Each ends with an **AP link** connecting it to the course content.', { spacing: { after: 160 } }, { size: 20, color: '33454D' }));
  s3.push(...dykBlocks(L.dyk));

  return new Document({
    creator: 'AP Biology Unit 5 Study Pack', title: `AP Biology Unit 5 Lesson ${L.num}: ${L.title}`,
    styles, numbering,
    sections: [
      { properties: PORTRAIT, ...hf, children: s1 },
      { properties: LANDSCAPE, ...hfL, children: s2 },
      { properties: PORTRAIT, ...hf, children: s3 },
    ],
  });
}

function vocabTable(words) {
  const cols = 3, widths = [3360, 3360, 3360];
  const rows = [];
  for (let i = 0; i < words.length; i += cols) {
    rows.push(new TableRow({ cantSplit: true, children: widths.map((w, j) => cell(
      P(words[i + j] ? '▪ ' + words[i + j] : '', { spacing: { after: 0 } }, { size: 19 }), w, 'F2F7F8')) }));
  }
  return new Table({ width: { size: W, type: WidthType.DXA }, columnWidths: widths, layout: TableLayoutType.FIXED, borders: tblBorders('D5E3E6'), rows });
}

function overviewDoc(O) {
  const hf = headerFooter('Unit Overview'); const hfL = headerFooter('Unit Overview', 14400);
  const s1 = [
    ...banner('UNIT 5 OVERVIEW', O.title, 'AP Biology Course and Exam Description · Unit 5 Heredity · 8–11% of the exam score'),
    h1('How the Unit Is Organized in This Pack'),
    ...dataTable({ title: 'Lesson Groupings', caption: 'Each lesson has its own Word file in this folder.',
      head: ['Lesson file', 'CED topics', 'Big idea'], widths: [2600, 3600, 3880], rows: [
        ['Lesson 1', '5.1 Meiosis; 5.2 Meiosis and Genetic Diversity', 'How chromosomes pass from one generation to the next and how variation arises'],
        ['Lesson 2', '5.3 Mendelian Genetics', "Predicting inheritance with Mendel's laws, probability and χ^2^"],
        ['Lesson 3', '5.4 Non-Mendelian Genetics', "Explaining deviations from Mendel's ratios"],
        ['Lesson 4', '5.5 Environmental Effects on Phenotype', 'Same genotype, different phenotypes'],
        ['Lesson 5', '5.6 Chromosomal Inheritance', 'Chromosome theory, nondisjunction and human genetic disorders'],
      ] }).slice(1),
    h1('Science Practices Emphasised in Unit 5'),
    bullet('**Concept explanation**: describe and explain meiosis, inheritance patterns and plasticity.'),
    bullet('**Visual representations**: interpret cell diagrams, karyotypes, pedigrees and Punnett squares.'),
    bullet('**Questions and methods**: design crosses and plasticity experiments; identify controls.'),
    bullet('**Representing and describing data**: graph results with appropriate axes and error bars.'),
    bullet('**Statistical tests and data analysis**: probability calculations and **chi-square** hypothesis tests.'),
    bullet('**Argumentation**: justify claims about inheritance patterns using evidence from data.'),
  ];
  const s2 = [
    new Paragraph({ heading: HeadingLevel.HEADING_1, spacing: { before: 0, after: 80 }, children: runs('Unit 5 Mind Map', { color: TEAL }) }),
    image(O.mindmap.id, 960, 590),
  ];
  const s3 = [h1('The Unit Storyline'), image(O.flow.id, 672, 820),
    P(O.flow.caption, { alignment: AlignmentType.CENTER, spacing: { before: 40 } }, { italics: true, size: 18, color: '4A5A62' })];
  return new Document({ creator: 'AP Biology Unit 5 Study Pack', title: O.title, styles, numbering,
    sections: [{ properties: PORTRAIT, ...hf, children: s1 }, { properties: LANDSCAPE, ...hfL, children: s2 }, { properties: PORTRAIT, ...hf, children: s3 }] });
}

(async () => {
  const docs = [['00_' + C.overview.file, overviewDoc(C.overview)]];
  C.lessons.forEach(L => docs.push([`0${L.num}_${L.file}`, lessonDoc(L)]));
  for (const [name, doc] of docs) {
    const buf = await Packer.toBuffer(doc);
    fs.writeFileSync(path.join(OUT, name + '.docx'), buf);
    console.log(name, (buf.length / 1024).toFixed(0) + ' KB');
  }
})();
