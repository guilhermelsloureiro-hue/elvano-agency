#!/usr/bin/env python3
"""Stories do dia (1080x1920, JPG), a partir do campo "stories" de cada item do calendário.

Uso (de dentro de marketing/instagram):
  python3 stories.py calendario/2026-12-21_a_2027-01-03.json             # todos os dias
  python3 stories.py calendario/... --dia 2026-12-21                      # um dia

Saída: na pasta do dia (semanas/<calendário>/<data>-<dia>-<tipo>/), story-1.jpg, story-2.jpg... e STORIES.txt.
Rode depois do gerar.py: o story "novo" usa a capa do post ou do Reels do dia.

Modelos (campo "modelo" de cada story):
  novo      avisa o post do dia, com a capa dele        campos: titulo
  pergunta  pergunta com opções; a resposta chega no direct   campos: pergunta, opcoes[], rodape?
  dica      dica rápida                                 campos: titulo, texto, icone?
  cta       chamada para responder com uma palavra       campos: titulo, texto, palavra
  passos    3 passos numerados                          campos: titulo, passos[3]
Sem enquete nem link: o Instagram não deixa publicar figurinhas pela API, então a interação é por resposta no direct.
"""
import argparse
import base64
import datetime as dt
import json
import os
import subprocess
import sys

RAIZ = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, RAIZ)
from marca.marca import pagina, topo, icone, WHATSAPP, SITE  # noqa: E402

W, H = 1080, 1920
DIAS = ['segunda', 'terca', 'quarta', 'quinta', 'sexta', 'sabado', 'domingo']
TIPO_TXT = {'reel': 'Reels novo', 'post': 'Post novo'}

CSS = '''.wrap{padding:150px 84px 0}
.meio{flex:1;display:flex;flex-direction:column;justify-content:center;padding-bottom:300px}
.rod{position:absolute;left:84px;right:84px;bottom:230px;font-size:26px;color:#C7BEB5;display:flex;justify-content:space-between;
border-top:1px solid rgba(227,200,178,.2);padding-top:26px}
.op{border:2px solid rgba(227,200,178,.45);border-radius:28px;padding:34px 40px;font-size:44px;font-weight:700;margin-top:26px;
background:rgba(32,28,24,.7)}
.resp{margin-top:56px;font-size:32px;color:#E3C8B2;display:flex;align-items:center;gap:16px;font-weight:600}
.capa{width:fit-content;border-radius:36px;overflow:hidden;border:2px solid rgba(227,200,178,.35);box-shadow:0 40px 90px rgba(0,0,0,.55);
margin:56px auto 0}
.capa img{height:760px;width:auto;display:block}
.passo{display:flex;gap:34px;align-items:flex-start;margin-top:52px}
.passo .num{font-size:110px;line-height:.8;min-width:90px}
.passo p{font-size:44px;line-height:1.3;color:#F7F5F2;padding-top:6px}
'''


def _rod():
    return f'<div class="rod"><span>{SITE}</span><span>WhatsApp {WHATSAPP}</span></div>'


def _img64(caminho):
    mime = 'image/png' if caminho.endswith('.png') else 'image/jpeg'
    return f'data:{mime};base64,' + base64.b64encode(open(caminho, 'rb').read()).decode()


def capa_do_dia(pasta):
    for nome in ['reels-capa.jpg', 'post.png', '01.png', 'post.jpg', '01.jpg']:
        if os.path.exists(os.path.join(pasta, nome)):
            return os.path.join(pasta, nome)
    return None


def novo(s, item, pasta):
    capa = capa_do_dia(pasta)
    img = f'<div class="capa"><img src="{_img64(capa)}"></div>' if capa else ''
    corpo = f'''<div class="wrap">{topo(TIPO_TXT[item["tipo"]])}
<div class="meio" style="padding-bottom:330px"><div class="eyebrow">{TIPO_TXT[item["tipo"]]} no perfil</div>
<h1 style="font-size:84px;margin-top:28px">{s["titulo"]}</h1>{img}
<div class="resp" style="justify-content:center">Toque em @elvano.agency para ver</div></div>
</div>{_rod()}'''
    return pagina(W, H, corpo, CSS)


def pergunta(s, item, pasta):
    ops = ''.join(f'<div class="op">{o}</div>' for o in s['opcoes'])
    corpo = f'''<div class="wrap">{topo("Pergunta rápida")}
<div class="meio"><div class="eyebrow">Pergunta rápida</div>
<h1 style="font-size:100px;margin-top:32px;margin-bottom:40px">{s["pergunta"]}</h1>{ops}
<div class="resp">{icone("msg", 38)} {s.get("rodape", "Responda este story. Eu leio todas as respostas.")}</div></div>
</div>{_rod()}'''
    return pagina(W, H, corpo, CSS)


def dica(s, item, pasta):
    ic = f'<div style="margin-bottom:44px">{icone(s["icone"], 120)}</div>' if s.get('icone') else ''
    corpo = f'''<div class="wrap">{topo("Dica rápida")}
<div class="meio">{ic}<div class="eyebrow">Dica rápida</div>
<h1 style="font-size:96px;margin-top:32px">{s["titulo"]}</h1>
<p class="sub" style="font-size:44px;margin-top:44px">{s["texto"]}</p></div>
</div>{_rod()}'''
    return pagina(W, H, corpo, CSS)


def cta(s, item, pasta):
    corpo = f'''<div class="wrap">{topo(s.get("topo", "Prévia sem custo"))}
<div class="meio"><div class="eyebrow">{s.get("eyebrow", "Prévia sem custo")}</div>
<h1 style="font-size:104px;margin-top:32px">{s["titulo"]}</h1>
<p class="sub" style="font-size:44px;margin-top:44px">{s["texto"]}</p>
<div style="margin-top:64px"><span class="pill" style="font-size:40px;padding:30px 50px">{icone("msg", 42, "#141311")} Responda {s["palavra"]}</span></div></div>
</div>{_rod()}'''
    return pagina(W, H, corpo, CSS)


def passos(s, item, pasta):
    ps = ''.join(f'<div class="passo"><span class="num">{i}</span><p>{p}</p></div>' for i, p in enumerate(s['passos'], 1))
    corpo = f'''<div class="wrap">{topo(s.get("etiqueta", "Como funciona"))}
<div class="meio"><div class="eyebrow">{s.get("etiqueta", "Como funciona")}</div>
<h1 style="font-size:96px;margin-top:32px;margin-bottom:20px">{s["titulo"]}</h1>{ps}</div>
</div>{_rod()}'''
    return pagina(W, H, corpo, CSS)


MODELOS = {'novo': novo, 'pergunta': pergunta, 'dica': dica, 'cta': cta, 'passos': passos}


def resumo(s):
    if s['modelo'] == 'novo':
        return f'Aviso do post do dia: "{s["titulo"]}" (com a capa)'
    if s['modelo'] == 'pergunta':
        return f'Pergunta: "{s["pergunta"]}" ({" / ".join(s["opcoes"])}), resposta no direct'
    if s['modelo'] == 'cta':
        return f'Chamada: "{s["titulo"]}" (Responda {s["palavra"]})'
    if s['modelo'] == 'passos':
        return f'Passos: "{s["titulo"]}"'
    return f'Dica: "{s["titulo"]}"'


def limpar(t):
    return t.replace('<i>', '').replace('</i>', '').replace('<br>', ' ')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('calendario')
    ap.add_argument('--dia')
    a = ap.parse_args()
    cal = json.load(open(a.calendario, encoding='utf-8'))
    nome = os.path.splitext(os.path.basename(a.calendario))[0]
    htmls = []
    for item in cal['itens']:
        if a.dia and a.dia != item['data']:
            continue
        d = dt.date.fromisoformat(item['data'])
        pasta = os.path.join(RAIZ, 'semanas', nome, f'{item["data"]}-{DIAS[d.weekday()]}-{item["tipo"]}')
        os.makedirs(pasta, exist_ok=True)
        linhas = []
        for i, s in enumerate(item.get('stories', []), 1):
            html = MODELOS[s['modelo']](s, item, pasta)
            caminho = os.path.join(RAIZ, 'build', 'stories', f'{item["data"]}-{i}.html')
            os.makedirs(os.path.dirname(caminho), exist_ok=True)
            open(caminho, 'w', encoding='utf-8').write(html)
            htmls.append((caminho, os.path.join(pasta, f'story-{i}.jpg')))
            linhas.append(f'{i}. {limpar(resumo(s))}')
        if linhas:
            open(os.path.join(pasta, 'STORIES.txt'), 'w', encoding='utf-8').write(
                'Stories do dia (publicar depois do post, na ordem):\n' + '\n'.join(linhas) + '\n')
    if not htmls:
        return
    subprocess.run(['node', os.path.join(RAIZ, 'posts', 'render.cjs'), *[h for h, _ in htmls]], check=True,
                   env={**os.environ, 'TAMANHO': f'{W}x{H}'})
    for h, destino in htmls:
        png = h.replace('.html', '.png')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', png, '-q:v', '2', destino], check=True)
        os.remove(png)
    print('stories ok:', len(htmls))


if __name__ == '__main__':
    main()
