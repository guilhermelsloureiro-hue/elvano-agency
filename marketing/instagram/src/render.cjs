// Renderiza os HTMLs de ../build/html em PNG dentro de ../saida
const { chromium } = require('playwright');
const path = require('path');
const D = path.resolve(__dirname, '../build/html');
const OUT = path.resolve(__dirname, '../saida');
require('fs').mkdirSync(OUT, { recursive: true });
const list = require(D + '/list.json');
(async () => {
  const b = await chromium.launch();
  for (const n of list) {
    const tall = n.startsWith('destaque') || n.startsWith('anuncio');
    const p = await b.newPage({ viewport: { width: 1080, height: tall ? 1920 : 1350 } });
    await p.goto('file://' + D + '/' + n + '.html', { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(300);
    await p.screenshot({ path: OUT + '/' + n + '.png' });
    await p.close();
  }
  await b.close();
  console.log('png ok', list.length);
})();
