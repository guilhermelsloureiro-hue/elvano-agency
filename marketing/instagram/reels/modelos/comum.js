// Funções comuns dos Reels. Cada modelo define window.setT(t) e window.END (segundos).
// Os dados vêm de window.DADOS, injetado pelo gravar.cjs a partir do calendário.
window.U = {
  clamp: (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)),
  ease: x => (x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2),
  // opacidade que entra em a e sai em b
  fade(t, a, b, d = .35) { return this.clamp(Math.min((t - a) / d, (b - t) / d)); },
  // escreve um título com palavras que entram uma a uma; *palavra* fica dourada e em itálico
  palavras(el, texto) {
    // *trecho com várias palavras* fica dourado e em itálico
    const ws = texto.split(' ');
    let ouro = false;
    el.innerHTML = ws.map((w, i) => {
      let txt = w;
      const abre = txt.startsWith('*'); if (abre) { ouro = true; txt = txt.slice(1); }
      const fecha = txt.endsWith('*'); if (fecha) txt = txt.slice(0, -1);
      const html = ouro ? `<i>${txt}</i>` : txt;
      if (fecha) ouro = false;
      return `<span class="w" data-i="${i}">${html}</span> `;
    }).join('');
    return ws.length;
  },
  animaPalavras(el, t, inicio, passo = .17) {
    el.querySelectorAll('.w').forEach(s => {
      const i = +s.dataset.i;
      const k = this.clamp((t - inicio - i * passo) / .35);
      s.style.opacity = k;
      s.style.transform = `translateY(${(1 - this.ease(k)) * 30}px)`;
    });
  },
  sobe(el, t, inicio, dist = 40, dur = .6) {
    const k = this.clamp((t - inicio) / dur);
    el.style.transform = `translateY(${(1 - this.ease(k)) * dist}px)`;
  },
};
window.CTA_HTML = (d) => `<div class="eyebrow">${d.cta_eyebrow || 'Prévia sem custo'}</div>
<h1>${d.cta_titulo || 'Eu monto a prévia do <i>seu site</i> e te mando no WhatsApp.'}</h1>
<p>${d.cta_sub || 'Você só decide depois de ver.'}</p>
<div class="pill" style="margin-top:70px"><svg width="46" height="46" viewBox="0 0 24 24" fill="none" stroke="#141311" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M7.9 20A9 9 0 1 0 4 16.1L2 22Z"/></svg>${d.cta_botao || 'Peça a sua prévia'}</div>`;
