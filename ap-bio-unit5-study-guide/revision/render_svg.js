// Renders img/wq_*.svg to PNG at 3x.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const dir = path.join(__dirname, 'img');
  const b = await chromium.launch();
  const p = await b.newPage({ deviceScaleFactor: 3 });
  for (const f of fs.readdirSync(dir).filter(f => /^wq_.*\.svg$/.test(f))) {
    await p.setContent(`<html><body style="margin:0">${fs.readFileSync(path.join(dir, f), 'utf8')}</body></html>`);
    const el = await p.$('svg');
    await el.screenshot({ path: path.join(dir, f.replace('.svg', '.png')) });
    console.log(f);
  }
  await b.close();
})();
