#!/usr/bin/env python3
"""Gera o HTML dos posts, destaques e anúncio do Instagram da ELVANO.

Ordem: node capas.cjs  ->  python3 gen_posts.py  ->  node render.cjs
Saída final (PNG) em ../saida/
"""
import base64
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
BUILD = os.path.join(HERE, '..', 'build')
OUT = os.path.join(BUILD, 'html')
os.makedirs(OUT, exist_ok=True)
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))


def b64(path, mime):
    return f'data:{mime};base64,' + base64.b64encode(open(path, 'rb').read()).decode()


photo = b64(os.path.join(REPO, 'src/assets/images/guilherme_lousada_2026.jpg'), 'image/jpeg')
SHOT = {k: (b64(f'{BUILD}/capa-{k}-desktop.png', 'image/png'), b64(f'{BUILD}/capa-{k}-mobile.png', 'image/png'))
        for k in ['pizzaria', 'unhas', 'odontologia', 'empresa']}

FONTS = '<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet">'
BASE = '''*{box-sizing:border-box;margin:0;padding:0}
body{width:%(w)dpx;height:%(h)dpx;overflow:hidden;font-family:Manrope,sans-serif;color:#F7F5F2;
background:radial-gradient(1200px 800px at 85%% -10%%,rgba(227,200,178,.16),transparent 60%%),radial-gradient(900px 700px at -10%% 110%%,rgba(168,135,105,.14),transparent 60%%),#141311;position:relative}
.wrap{position:absolute;inset:0;padding:84px 84px 0;display:flex;flex-direction:column}
.top{display:flex;justify-content:space-between;align-items:center;font-size:24px;letter-spacing:.32em;text-transform:uppercase;color:#E3C8B2;font-weight:600}
.logo{font-family:"Cormorant Garamond",serif;font-size:40px;letter-spacing:.04em;color:#F7F5F2;text-transform:none;font-weight:600}
.logo span{font-family:Manrope;font-size:20px;letter-spacing:.36em;color:#C7BEB5;margin-left:12px;font-weight:500}
.eyebrow{font-size:24px;letter-spacing:.26em;text-transform:uppercase;color:#E3C8B2;font-weight:700;display:flex;align-items:center;gap:18px}
.eyebrow:before{content:"";width:56px;height:2px;background:linear-gradient(90deg,transparent,#E3C8B2)}
h1{font-family:"Cormorant Garamond",serif;font-weight:500;line-height:1.04;letter-spacing:-.01em;color:#F7F5F2}
.sub{color:#DDD4CB;line-height:1.45}
.pill{display:inline-flex;align-items:center;gap:14px;background:linear-gradient(90deg,#E3C8B2,#F4E2D2);color:#141311;font-weight:700;border-radius:999px}
.foot{position:absolute;left:84px;right:84px;bottom:60px;display:flex;justify-content:space-between;font-size:22px;color:#C7BEB5;border-top:1px solid rgba(227,200,178,.2);padding-top:26px}
.card{background:rgba(32,28,24,.85);border:1.5px solid rgba(227,200,178,.25);border-radius:32px}
'''
GOLD = 'style="color:#E3C8B2"'


def page(w, h, body):
    return f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>{BASE % {"w": w, "h": h}}</style></head><body>{body}</body></html>'


TOP = '<div class="top"><div class="logo">ELVANO<span>AGENCY</span></div><div>%s</div></div>'
FOOT = '<div class="foot"><span>elvano-agency.com.br</span><span>WhatsApp (11) 91202-2007</span></div>'

ICON = {
    'msg': '<path d="M7.9 20A9 9 0 1 0 4 16.1L2 22Z"/>',
    'layers': '<path d="m12.83 2.18a2 2 0 0 0-1.66 0L2.6 6.08a1 1 0 0 0 0 1.83l8.58 3.91a2 2 0 0 0 1.66 0l8.58-3.9a1 1 0 0 0 0-1.83Z"/><path d="m22 17.65-9.17 4.16a2 2 0 0 1-1.66 0L2 17.65"/><path d="m22 12.65-9.17 4.16a2 2 0 0 1-1.66 0L2 12.65"/>',
    'eye': '<path d="M2.062 12.348a1 1 0 0 1 0-.696 10.75 10.75 0 0 1 19.876 0 1 1 0 0 1 0 .696 10.75 10.75 0 0 1-19.876 0"/><circle cx="12" cy="12" r="3"/>',
    'user': '<path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>',
    'phone': '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/>',
    'check': '<path d="M20 6 9 17l-5-5"/>',
    'search': '<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>',
}


def ic(n, sz=40, col='#E3C8B2'):
    return f'<svg width="{sz}" height="{sz}" viewBox="0 0 24 24" fill="none" stroke="{col}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICON[n]}</svg>'


def device(k, dw=790, pw=230):
    d, m = SHOT[k]
    return f'''<div style="position:relative;width:{dw + pw // 2}px;margin:0 auto">
<div style="width:{dw}px;border-radius:18px;overflow:hidden;box-shadow:0 40px 90px rgba(0,0,0,.55);border:1px solid rgba(255,255,255,.08);background:#EFECE8">
<div style="display:flex;align-items:center;gap:9px;padding:12px 18px"><i style="width:13px;height:13px;border-radius:50%;background:#E36A5C"></i><i style="width:13px;height:13px;border-radius:50%;background:#E9B949"></i><i style="width:13px;height:13px;border-radius:50%;background:#62B565"></i>
<span style="margin-left:12px;flex:1;background:rgba(255,255,255,.85);border-radius:8px;padding:5px 14px;font-size:16px;color:#8A857E;font-family:monospace">elvano-agency.com.br/exemplos/{k}</span></div>
<img src="{d}" style="width:100%;display:block"></div>
<div style="position:absolute;right:0;bottom:-46px;width:{pw}px;border-radius:36px;border:9px solid #0D0C0B;background:#0D0C0B;box-shadow:0 30px 70px rgba(0,0,0,.6);overflow:hidden"><img src="{m}" style="width:100%;display:block;border-radius:27px"></div>
</div>'''


NICHE = {'pizzaria': 'Pizzaria', 'unhas': 'Estúdio de unhas', 'odontologia': 'Clínica odontológica', 'empresa': 'Empresa de serviços'}
W, H = 1080, 1350
files = {}


def shotpost(key, fname, line, sub):
    files[fname] = page(W, H, f'''<div class="wrap">{TOP % 'Modelo de site'}
<div style="margin-top:64px" class="eyebrow">{NICHE[key]}</div>
<h1 style="font-size:70px;margin-top:22px">{line}</h1>
<p class="sub" style="font-size:28px;margin-top:18px">{sub}</p>
<div style="margin-top:60px">{device(key)}</div>
</div>{FOOT}''')


# 1 Chamada principal
files['post01-chamada'] = page(W, H, f'''<div class="wrap">{TOP % 'Prévia sem custo'}
<div style="margin-top:96px" class="eyebrow">Sites para negócios locais</div>
<h1 style="font-size:96px;margin-top:34px">Veja como o site do seu negócio pode ficar, <i {GOLD}>antes de contratar.</i></h1>
<p class="sub" style="font-size:34px;margin-top:36px;max-width:860px">Eu monto a prévia da sua página inicial e te mando no WhatsApp. Você só decide depois de ver.</p>
<div style="margin-top:44px"><span class="pill" style="font-size:30px;padding:24px 40px">{ic('msg', 32, '#141311')} Peça a sua prévia</span></div>
<div style="position:absolute;left:84px;bottom:140px;transform:scale(.78);transform-origin:left bottom">{device('unhas', 820, 240)}</div>
</div>{FOOT}''')

# 2 Como funciona
steps = [('Você me conta sobre o negócio', 'Pelo WhatsApp: o que você faz, onde atende e o que quer destacar.'),
         ('Eu monto a prévia da página inicial', 'Com as cores, os serviços e o jeito do seu negócio.'),
         ('Se gostar, ajustamos e colocamos no ar', 'Escopo e prazo combinados por escrito antes de começar.')]
st = ''.join(f'''<div class="card" style="display:flex;gap:34px;align-items:flex-start;padding:34px 40px;margin-top:22px">
<div style="width:84px;height:84px;border-radius:22px;border:1.5px solid rgba(227,200,178,.35);display:flex;align-items:center;justify-content:center;font-family:'Cormorant Garamond';font-size:48px;color:#E3C8B2;flex-shrink:0">{i}</div>
<div><div style="font-family:'Cormorant Garamond';font-size:46px;line-height:1.1">{t}</div><div class="sub" style="font-size:28px;margin-top:12px">{d}</div></div></div>'''
             for i, (t, d) in enumerate(steps, 1))
files['post02-como-funciona'] = page(W, H, f'''<div class="wrap">{TOP % 'Como funciona'}
<div style="margin-top:64px" class="eyebrow">Prévia em 3 passos</div>
<h1 style="font-size:76px;margin-top:24px;margin-bottom:10px">Do WhatsApp à página no ar</h1>{st}
<div style="margin-top:30px;font-size:28px;color:#E3C8B2">✦ A prévia não tem custo e não obriga a contratar.</div>
</div>{FOOT}''')

shotpost('odontologia', 'post03-site-dentista', f'Clínica com agendamento <i {GOLD}>a um toque</i>', 'Tratamentos, equipe, convênios e localização em uma página.')
shotpost('pizzaria', 'post04-site-pizzaria', f'Pizzaria com cardápio e <i {GOLD}>pedido no WhatsApp</i>', 'Cardápio com preços, delivery, horários e mapa.')
shotpost('empresa', 'post05-site-empresa', f'Site institucional que <i {GOLD}>passa confiança</i>', 'Soluções, segmentos atendidos e contato comercial.')

# 6 Google
items = ['Endereço, horário e como chegar', 'Os serviços que você oferece', 'Botão para chamar no WhatsApp', 'Fotos do espaço e do trabalho']
li = ''.join(f'<div style="display:flex;gap:24px;align-items:center;font-size:36px;margin-top:30px">{ic("check", 44)}<span>{t}</span></div>' for t in items)
files['post06-google'] = page(W, H, f'''<div class="wrap">{TOP % 'Dica'}
<div style="margin-top:90px" class="eyebrow">Presença no Google</div>
<h1 style="font-size:88px;margin-top:30px">Quando alguém procura o seu serviço no Google, <i {GOLD}>o que encontra?</i></h1>
<div class="card" style="margin-top:56px;padding:46px 54px">
<div class="sub" style="font-size:30px">Uma página simples já resolve o básico:</div>{li}</div>
<div style="margin-top:40px;font-size:30px;color:#E3C8B2">Quer ver como ficaria a sua? Me chama no WhatsApp.</div>
</div>{FOOT}''')

# 7 Quem sou
chips = ''.join(f'<span style="border:1.5px solid rgba(227,200,178,.35);border-radius:999px;padding:14px 28px;font-size:26px;color:#DDD4CB">{c}</span>'
                for c in ['Jandira', 'Barueri', 'Itapevi', 'Carapicuíba', 'Cotia', 'Osasco'])
files['post07-quem-sou'] = page(W, H, f'''<div class="wrap">{TOP % 'Quem faz'}
<div style="margin-top:80px;display:flex;gap:56px;align-items:center">
<img src="{photo}" style="width:330px;height:330px;border-radius:40px;object-fit:cover;border:3px solid #E3C8B2">
<div><div class="eyebrow">Prazer,</div><h1 style="font-size:96px;margin-top:18px">Guilherme Lousada</h1><div class="sub" style="font-size:28px;margin-top:12px">Fundador da ELVANO</div></div></div>
<p style="font-family:'Cormorant Garamond';font-size:52px;line-height:1.22;margin-top:70px">“Faço sites para negócios da região oeste de São Paulo. O atendimento é direto comigo, do primeiro WhatsApp até a página no ar.”</p>
<div style="margin-top:56px;display:flex;flex-wrap:wrap;gap:16px">{chips}</div>
</div>{FOOT}''')

shotpost('unhas', 'post08-site-unhas', f'Estúdio de unhas com <i {GOLD}>agenda fácil</i>', 'Serviços com valores, galeria e agendamento rápido.')

# 9 negocio.site
files['post09-negocio-site'] = page(W, H, f'''<div class="wrap">{TOP % 'Atenção'}
<div style="margin-top:90px" class="eyebrow">Seu link ainda funciona?</div>
<h1 style="font-size:92px;margin-top:30px">O site grátis do Google <i {GOLD}>saiu do ar.</i></h1>
<p class="sub" style="font-size:34px;margin-top:40px">Em 2024 o Google desativou os sites criados pelo Perfil da Empresa, os endereços terminados em <b style="color:#F7F5F2">.negocio.site</b> e <b style="color:#F7F5F2">.business.site</b>.</p>
<div class="card" style="margin-top:50px;padding:40px 48px;display:flex;gap:30px;align-items:center">
<div style="font-family:monospace;font-size:28px;color:#E36A5C;background:#0D0C0B;border-radius:14px;padding:18px 26px;flex-shrink:0">⚠ página indisponível</div>
<div class="sub" style="font-size:28px">Se o seu Instagram ou Google ainda aponta para esse link, o cliente encontra erro.</div></div>
<div style="margin-top:44px;font-size:30px;color:#E3C8B2">Me chama que eu te mostro como ficaria um site próprio.</div>
</div>{FOOT}''')

# Destaques (1080x1920)
for n, (icn, lab) in enumerate([('eye', 'previas'), ('layers', 'como-funciona'), ('search', 'exemplos'), ('user', 'sobre'), ('phone', 'contato')], 1):
    files[f'destaque{n}-{lab}'] = page(1080, 1920, f'''<div style="position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:560px;height:560px;border-radius:50%;border:3px solid rgba(227,200,178,.55);display:flex;align-items:center;justify-content:center;background:rgba(32,28,24,.7)">{ic(icn, 240)}</div>''')

# Anúncio stories (1080x1920)
files['anuncio-story'] = page(1080, 1920, f'''<div class="wrap" style="padding-top:150px">{TOP % 'Região Oeste de SP'}
<div style="margin-top:110px" class="eyebrow">Para negócios locais</div>
<h1 style="font-size:104px;margin-top:34px">Quer ver como o site do seu negócio <i {GOLD}>pode ficar?</i></h1>
<p class="sub" style="font-size:38px;margin-top:40px">Eu monto a prévia da página inicial e te mando no WhatsApp, sem custo.</p>
<div style="margin-top:80px;transform:scale(.96);transform-origin:left top">{device('pizzaria', 860, 250)}</div>
<div style="position:absolute;left:84px;right:84px;bottom:230px;text-align:center"><span class="pill" style="font-size:38px;padding:30px 54px">{ic('msg', 40, '#141311')} Toque e peça a sua prévia</span></div>
</div><div class="foot" style="bottom:120px"><span>elvano-agency.com.br</span><span>Jandira · Barueri · Cotia</span></div>''')

for k, v in files.items():
    with open(f'{OUT}/{k}.html', 'w', encoding='utf-8') as f:
        f.write(v)
json.dump(list(files), open(f'{OUT}/list.json', 'w'))
print(len(files), 'html')
