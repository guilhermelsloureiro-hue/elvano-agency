"""Modelos de posts de feed (1080x1350).

Cada função recebe os campos do calendário e devolve uma lista de páginas HTML:
uma para post simples, várias para carrossel. Quem cuida dos posts mexe só aqui.

Modelos:
  unico        frase de impacto com chamada (opcional: aparelhos com um site)
  carrossel    capa + slides numerados + slide final com chamada
  modelo_site  computador + celular mostrando um site de exemplo
  data         data comemorativa (Natal, Ano Novo...)
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from marca.marca import pagina, topo, rodape, icone, aparelhos, SEGMENTOS, SITE, WHATSAPP  # noqa: E402

W, H = 1080, 1350


def _cta(texto='Peça a sua prévia', tam=30):
    return f'<span class="pill" style="font-size:{tam}px;padding:24px 40px">{icone("msg", tam + 2, "#141311")} {texto}</span>'


def unico(p):
    """p: etiqueta, eyebrow, titulo, sub, cta (opcional), segmento (opcional)."""
    extra = ''
    if p.get('segmento'):
        extra = f'<div style="position:absolute;left:84px;bottom:150px;transform:scale(.74);transform-origin:left bottom">{aparelhos(p["segmento"], 820, 240)}</div>'
    cta = f'<div style="margin-top:48px">{_cta(p["cta"])}</div>' if p.get('cta') else ''
    tam = p.get('tam_titulo', 92)
    corpo = f'''<div class="wrap">{topo(p.get("etiqueta", ""))}
<div style="flex:1;display:flex;flex-direction:column;justify-content:center;padding-bottom:170px"><div class="eyebrow">{p["eyebrow"]}</div>
<h1 style="font-size:{tam}px;margin-top:32px">{p["titulo"]}</h1>
<p class="sub" style="font-size:36px;margin-top:36px;max-width:880px">{p.get("sub", "")}</p>{cta}</div>{extra}
</div>{rodape()}'''
    return [pagina(W, H, corpo)]


def carrossel(p):
    """p: etiqueta, capa{eyebrow,titulo,sub}, slides[{titulo,texto,icone?}], final{titulo,sub,cta}."""
    total = len(p['slides']) + 2
    paginas = []
    c = p['capa']
    paginas.append(pagina(W, H, f'''<div class="wrap">{topo(p.get("etiqueta", "Carrossel"))}
<div style="flex:1;display:flex;flex-direction:column;justify-content:center;padding-bottom:170px"><div class="eyebrow">{c["eyebrow"]}</div>
<h1 style="font-size:112px;margin-top:36px">{c["titulo"]}</h1>
<p class="sub" style="font-size:38px;margin-top:40px;max-width:860px">{c.get("sub", "")}</p></div>
<div style="position:absolute;left:84px;bottom:150px;display:flex;align-items:center;gap:18px;font-size:28px;color:#E3C8B2;font-weight:700">Arraste para o lado <span style="font-size:40px">→</span></div>
</div>{rodape(dir=f"1 / {total}")}'''))
    for i, s in enumerate(p['slides'], 1):
        ic = f'<div style="margin-bottom:40px">{icone(s["icone"], 110)}</div>' if s.get('icone') else ''
        paginas.append(pagina(W, H, f'''<div class="wrap">{topo(p.get("etiqueta", "Carrossel"))}
<div style="flex:1;display:flex;flex-direction:column;justify-content:center;padding-bottom:170px"><span class="num" style="font-size:180px;line-height:.8">{i:02d}</span>
<div style="margin-top:60px">{ic}<h1 style="font-size:88px">{s["titulo"]}</h1>
<p class="sub" style="font-size:40px;margin-top:36px;max-width:900px">{s["texto"]}</p></div></div>
</div>{rodape(dir=f"{i + 1} / {total}")}'''))
    f = p['final']
    paginas.append(pagina(W, H, f'''<div class="wrap">{topo(p.get("etiqueta", "Carrossel"))}
<div style="flex:1;display:flex;flex-direction:column;justify-content:center;padding-bottom:170px"><div class="eyebrow">{f.get("eyebrow", "Prévia sem custo")}</div>
<h1 style="font-size:104px;margin-top:36px">{f["titulo"]}</h1>
<p class="sub" style="font-size:38px;margin-top:40px;max-width:860px">{f.get("sub", "")}</p>
<div style="margin-top:56px">{_cta(f.get("cta", "Peça a sua prévia"), 34)}</div>
<p style="margin-top:40px;font-size:30px;color:#C7BEB5">WhatsApp {WHATSAPP} · link na bio</p></div>
</div>{rodape(dir=f"{total} / {total}")}'''))
    return paginas


def modelo_site(p):
    """p: segmento, titulo, sub."""
    seg = p['segmento']
    corpo = f'''<div class="wrap">{topo("Modelo de site")}
<div style="margin-top:64px" class="eyebrow">{SEGMENTOS[seg]}</div>
<h1 style="font-size:70px;margin-top:22px">{p["titulo"]}</h1>
<p class="sub" style="font-size:28px;margin-top:18px">{p.get("sub", "")}</p>
<div style="margin-top:60px">{aparelhos(seg)}</div>
</div>{rodape()}'''
    return [pagina(W, H, corpo)]


def data(p):
    """p: eyebrow, titulo, sub, icone."""
    corpo = f'''<div class="wrap">{topo(p.get("etiqueta", ""))}
<div style="flex:1;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;padding-bottom:170px">
<div style="width:200px;height:200px;border-radius:50%;border:2px solid rgba(227,200,178,.5);display:flex;align-items:center;justify-content:center;background:rgba(32,28,24,.7)">{icone(p.get("icone", "sparkle"), 96)}</div>
<div style="margin-top:60px;justify-content:center" class="eyebrow">{p["eyebrow"]}</div>
<h1 style="font-size:140px;margin-top:30px">{p["titulo"]}</h1>
<p class="sub" style="font-size:38px;margin-top:40px;max-width:820px">{p.get("sub", "")}</p></div>
</div>{rodape()}'''
    return [pagina(W, H, corpo)]


MODELOS = {'unico': unico, 'carrossel': carrossel, 'modelo_site': modelo_site, 'data': data}
