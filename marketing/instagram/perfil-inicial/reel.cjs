// Grava o Reels quadro a quadro. Precisa de um servidor local servindo esta pasta com o link "exemplos".
const { chromium } = require('playwright');
const path = require('path');
const FR = path.resolve(__dirname, '../build/frames');
require('fs').mkdirSync(FR, { recursive: true });
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('http://127.0.0.1:4180/reel.html', { waitUntil: 'networkidle' });
  await p.evaluate(async () => {
    await document.fonts.ready;
    for (let i = 0; i < 4; i++) {
      const f = document.getElementById('f' + i); const d = f.contentDocument;
      d.querySelectorAll('.demo,.wa-float').forEach(e => e.remove());
      d.documentElement.style.scrollBehavior = 'auto';
      d.querySelectorAll('img').forEach(im => im.loading = 'eager');
      for (let y = 0; y < 3000; y += 300) { f.contentWindow.scrollTo(0, y); await new Promise(r => setTimeout(r, 60)); }
      f.contentWindow.scrollTo(0, 0); await d.fonts.ready;
    }
    await Promise.all([...document.querySelectorAll('iframe')].flatMap(f => [...f.contentDocument.images].map(im => im.complete ? 1 : new Promise(r => { im.onload = im.onerror = r; }))));
  });
  await p.waitForTimeout(800);
  const N = Math.round((await p.evaluate(() => window.END)) * 30);
  for (let i = 0; i < N; i++) {
    await p.evaluate(t => window.setT(t), i / 30);
    await p.screenshot({ path: `${FR}/f${String(i).padStart(4, '0')}.jpg`, type: 'jpeg', quality: 90 });
  }
  await b.close(); console.log('frames', N);
})();
