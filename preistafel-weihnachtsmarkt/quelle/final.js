const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const dir = __dirname, out = process.argv[2];
  const browser = await chromium.launch();
  const dsf = 2484 / 793.7;
  const page = await browser.newPage({ viewport: { width: 794, height: 1123 }, deviceScaleFactor: dsf });
  page.on('pageerror', e => console.log('pageerror:', e.message));
  await page.goto('file://' + path.join(dir, 'preistafel.html'));
  await page.waitForFunction(() => document.body.dataset.ready === '1');
  await page.evaluate(() => document.fonts.ready);
  await page.screenshot({ path: path.join(out, 'raw.png'), clip: { x: 0, y: 0, width: 793.7, height: 1122.6 } });
  await page.pdf({ path: path.join(out, 'Preistafel_Winterzauber_A4.pdf'), width: '210mm', height: '297mm', printBackground: true, preferCSSPageSize: true, margin: { top: 0, right: 0, bottom: 0, left: 0 } });
  await browser.close();
})();
