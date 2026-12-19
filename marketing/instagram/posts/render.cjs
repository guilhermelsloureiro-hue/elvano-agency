// Transforma páginas HTML de posts em PNG 1080x1350.
// Uso: node posts/render.cjs <arquivo1.html> [arquivo2.html ...]   (o PNG sai ao lado, mesmo nome)
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const arq of process.argv.slice(2)) {
    const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
    await p.goto('file://' + arq, { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(300);
    await p.screenshot({ path: arq.replace(/\.html$/, '.png') });
    await p.close();
  }
  await b.close();
})();
