// Gera prints (computador e celular) dos 4 sites de exemplo, sem a faixa de demonstração.
const { chromium } = require('playwright');
const path = require('path');
const ROOT = path.resolve(__dirname, '../../../public/exemplos');
const OUT = path.resolve(__dirname, '../build');
require('fs').mkdirSync(OUT, { recursive: true });
(async () => {
  const b = await chromium.launch();
  for (const s of ['pizzaria', 'unhas', 'odontologia', 'empresa']) {
    for (const [n, vp] of [['desktop', { width: 1366, height: 800 }], ['mobile', { width: 390, height: 780 }]]) {
      const p = await b.newPage({ viewport: vp, deviceScaleFactor: n === 'mobile' ? 2 : 1.25 });
      await p.goto('file://' + ROOT + '/' + s + '/index.html', { waitUntil: 'networkidle' });
      await p.evaluate(async () => { await document.fonts.ready; document.querySelectorAll('.demo,.wa-float').forEach(e => e.remove()); });
      await p.waitForTimeout(400);
      await p.screenshot({ path: `${OUT}/capa-${s}-${n}.png` });
      await p.close();
    }
  }
  await b.close();
  console.log('capas ok');
})();
