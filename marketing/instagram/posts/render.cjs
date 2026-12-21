// Transforma páginas HTML de posts em PNG 1080x1350.
// Uso: node posts/render.cjs <arquivo1.html> [arquivo2.html ...]   (o PNG sai ao lado, mesmo nome)
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const arq of process.argv.slice(2)) {
    const [w, h] = (process.env.TAMANHO || '1080x1350').split('x').map(Number);  // stories: 1080x1920
    const p = await b.newPage({ viewport: { width: w, height: h } });
    await p.goto('file://' + arq, { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(300);
    await p.screenshot({ path: arq.replace(/\.html$/, '.png') });
    await p.close();
  }
  await b.close();
})();
