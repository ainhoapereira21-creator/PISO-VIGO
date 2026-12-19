const { chromium } = require('playwright');
(async () => {
  const [html, pdf, png] = process.argv.slice(2);
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + process.cwd() + '/' + html); await p.waitForTimeout(900);
  if (pdf !== '-') await p.pdf({ path: pdf, width: '12.5157in', height: '9.25in', printBackground: true, pageRanges: '1' });
  await p.setViewportSize({ width: 1202, height: 888 }); await p.screenshot({ path: png });
  await b.close();
})();
