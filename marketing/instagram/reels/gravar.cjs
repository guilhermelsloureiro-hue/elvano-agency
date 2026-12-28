// Grava um Reels quadro a quadro e gera o MP4.
// Uso: node reels/gravar.cjs <modelo> <dados.json> <saida.mp4>
// Precisa de um servidor em http://127.0.0.1:4190 servindo a pasta marketing/instagram
// (o gerar.py sobe esse servidor sozinho).
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const fs = require('fs');
const path = require('path');

const [modelo, dadosArq, saida] = process.argv.slice(2);
const dados = JSON.parse(fs.readFileSync(dadosArq, 'utf8'));
const FPS = +(process.env.FPS || 30);
const frames = path.resolve(__dirname, '../build/frames-' + path.basename(saida, '.mp4'));
fs.rmSync(frames, { recursive: true, force: true });
fs.mkdirSync(frames, { recursive: true });

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.addInitScript(d => { window.DADOS = d; }, dados);
  await p.goto(`http://127.0.0.1:4190/reels/modelos/${modelo}.html`, { waitUntil: 'networkidle' });
  await p.evaluate(async () => {
    await document.fonts.ready;
    for (const f of document.querySelectorAll('iframe')) {
      const d = f.contentDocument;
      d.querySelectorAll('.demo,.wa-float').forEach(e => e.remove());
      d.documentElement.style.scrollBehavior = 'auto';
      d.querySelectorAll('img').forEach(im => { im.loading = 'eager'; });
      for (let y = 0; y < 4000; y += 300) { f.contentWindow.scrollTo(0, y); await new Promise(r => setTimeout(r, 60)); }
      f.contentWindow.scrollTo(0, 0);
      await d.fonts.ready;
      await Promise.all([...d.images].map(im => im.complete ? 1 : new Promise(r => { im.onload = im.onerror = r; })));
    }
    await Promise.all([...document.images].map(im => im.complete ? 1 : new Promise(r => { im.onload = im.onerror = r; })));
  });
  await p.waitForTimeout(800);
  const N = Math.round((await p.evaluate(() => window.END)) * FPS);
  for (let i = 0; i < N; i++) {
    await p.evaluate(t => window.setT(t), i / FPS);
    await p.screenshot({ path: `${frames}/f${String(i).padStart(4, '0')}.jpg`, type: 'jpeg', quality: 90 });
  }
  // capa do Reels: o gancho já escrito
  fs.copyFileSync(`${frames}/f${String(Math.min(N - 1, Math.round(2.5 * FPS))).padStart(4, '0')}.jpg`, saida.replace(/\.mp4$/, '-capa.jpg'));
  await b.close();
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(FPS), '-i', `${frames}/f%04d.jpg`,
    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-preset', 'slow', '-crf', '20', '-movflags', '+faststart', saida]);
  fs.rmSync(frames, { recursive: true, force: true });
  console.log('reel ok', path.basename(saida), (N / FPS).toFixed(1) + 's');
})();
