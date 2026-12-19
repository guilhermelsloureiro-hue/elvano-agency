"""Identidade visual da ELVANO no Instagram.

Tudo que é visual e compartilhado mora aqui: cores, fontes, cabeçalho, rodapé,
ícones e o mockup de computador + celular. Posts e Reels importam daqui, então
uma mudança de marca feita neste arquivo vale para tudo.
"""
import base64
import os

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..'))          # marketing/instagram
REPO = os.path.abspath(os.path.join(RAIZ, '..', '..'))     # elvano-agency
BUILD = os.path.join(RAIZ, 'build')

# ---------------------------------------------------------------- cores
COR = {
    'fundo': '#141311',
    'cartao': 'rgba(32,28,24,.85)',
    'texto': '#F7F5F2',
    'texto2': '#DDD4CB',
    'apagado': '#C7BEB5',
    'dourado': '#E3C8B2',
    'dourado2': '#F4E2D2',
    'erro': '#E36A5C',
}
WHATSAPP = '(11) 91202-2007'
SITE = 'elvano-agency.com.br'
CIDADES = ['Jandira', 'Barueri', 'Itapevi', 'Carapicuíba', 'Cotia', 'Osasco']

FONTES = ('<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500'
          '&family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet">')

CSS = '''*{box-sizing:border-box;margin:0;padding:0}
body{width:%(w)dpx;height:%(h)dpx;overflow:hidden;font-family:Manrope,sans-serif;color:#F7F5F2;
background:radial-gradient(1200px 800px at 85%% -10%%,rgba(227,200,178,.16),transparent 60%%),radial-gradient(900px 700px at -10%% 110%%,rgba(168,135,105,.14),transparent 60%%),#141311;position:relative}
.wrap{position:absolute;inset:0;padding:84px 84px 0;display:flex;flex-direction:column}
.top{display:flex;justify-content:space-between;align-items:center;font-size:24px;letter-spacing:.32em;text-transform:uppercase;color:#E3C8B2;font-weight:600}
.logo{font-family:"Cormorant Garamond",serif;font-size:40px;letter-spacing:.04em;color:#F7F5F2;text-transform:none;font-weight:600}
.logo span{font-family:Manrope;font-size:20px;letter-spacing:.36em;color:#C7BEB5;margin-left:12px;font-weight:500}
.eyebrow{font-size:24px;letter-spacing:.26em;text-transform:uppercase;color:#E3C8B2;font-weight:700;display:flex;align-items:center;gap:18px}
.eyebrow:before{content:"";width:56px;height:2px;background:linear-gradient(90deg,transparent,#E3C8B2)}
h1{font-family:"Cormorant Garamond",serif;font-weight:500;line-height:1.04;letter-spacing:-.01em;color:#F7F5F2}
h1 i,.ouro{color:#E3C8B2}
.sub{color:#DDD4CB;line-height:1.45}
.pill{display:inline-flex;align-items:center;gap:14px;background:linear-gradient(90deg,#E3C8B2,#F4E2D2);color:#141311;font-weight:700;border-radius:999px}
.foot{position:absolute;left:84px;right:84px;bottom:60px;display:flex;justify-content:space-between;font-size:22px;color:#C7BEB5;border-top:1px solid rgba(227,200,178,.2);padding-top:26px}
.card{background:rgba(32,28,24,.85);border:1.5px solid rgba(227,200,178,.25);border-radius:32px}
.num{font-family:"Cormorant Garamond",serif;color:#E3C8B2}
'''


def pagina(w, h, corpo, css_extra=''):
    return (f'<!doctype html><html><head><meta charset="utf-8">{FONTES}'
            f'<style>{CSS % {"w": w, "h": h}}{css_extra}</style></head><body>{corpo}</body></html>')


def topo(etiqueta):
    return f'<div class="top"><div class="logo">ELVANO<span>AGENCY</span></div><div>{etiqueta}</div></div>'


def rodape(esq=SITE, dir=f'WhatsApp {WHATSAPP}'):
    return f'<div class="foot"><span>{esq}</span><span>{dir}</span></div>'


# ---------------------------------------------------------------- ícones (traço, padrão Lucide)
ICONES = {
    'msg': '<path d="M7.9 20A9 9 0 1 0 4 16.1L2 22Z"/>',
    'layers': '<path d="m12.83 2.18a2 2 0 0 0-1.66 0L2.6 6.08a1 1 0 0 0 0 1.83l8.58 3.91a2 2 0 0 0 1.66 0l8.58-3.9a1 1 0 0 0 0-1.83Z"/><path d="m22 17.65-9.17 4.16a2 2 0 0 1-1.66 0L2 17.65"/><path d="m22 12.65-9.17 4.16a2 2 0 0 1-1.66 0L2 12.65"/>',
    'eye': '<path d="M2.062 12.348a1 1 0 0 1 0-.696 10.75 10.75 0 0 1 19.876 0 1 1 0 0 1 0 .696 10.75 10.75 0 0 1-19.876 0"/><circle cx="12" cy="12" r="3"/>',
    'user': '<path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>',
    'phone': '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/>',
    'check': '<path d="M20 6 9 17l-5-5"/>',
    'x': '<path d="M18 6 6 18"/><path d="m6 6 12 12"/>',
    'search': '<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>',
    'pin': '<path d="M20 10c0 4.993-5.539 10.193-7.399 11.799a1 1 0 0 1-1.202 0C9.539 20.193 4 14.993 4 10a8 8 0 0 1 16 0"/><circle cx="12" cy="10" r="3"/>',
    'clock': '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
    'star': '<path d="M11.525 2.295a.53.53 0 0 1 .95 0l2.31 4.679a2.123 2.123 0 0 0 1.595 1.16l5.166.756a.53.53 0 0 1 .294.904l-3.736 3.638a2.123 2.123 0 0 0-.611 1.878l.882 5.14a.53.53 0 0 1-.771.56l-4.618-2.428a2.122 2.122 0 0 0-1.973 0L6.396 21.01a.53.53 0 0 1-.77-.56l.881-5.139a2.122 2.122 0 0 0-.611-1.879L2.16 9.795a.53.53 0 0 1 .294-.906l5.165-.755a2.122 2.122 0 0 0 1.597-1.16z"/>',
    'image': '<rect width="18" height="18" x="3" y="3" rx="2"/><circle cx="9" cy="9" r="2"/><path d="m21 15-3.086-3.086a2 2 0 0 0-2.828 0L6 21"/>',
    'smartphone': '<rect width="14" height="20" x="5" y="2" rx="2"/><path d="M12 18h.01"/>',
    'sparkle': '<path d="M9.937 15.5A2 2 0 0 0 8.5 14.063l-6.135-1.582a.5.5 0 0 1 0-.962L8.5 9.936A2 2 0 0 0 9.937 8.5l1.582-6.135a.5.5 0 0 1 .963 0L14.063 8.5A2 2 0 0 0 15.5 9.937l6.135 1.581a.5.5 0 0 1 0 .964L15.5 14.063a2 2 0 0 0-1.437 1.437l-1.582 6.135a.5.5 0 0 1-.963 0z"/>',
    'gift': '<rect x="3" y="8" width="18" height="4" rx="1"/><path d="M12 8v13"/><path d="M19 12v7a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2v-7"/><path d="M7.5 8a2.5 2.5 0 0 1 0-5A4.8 8 0 0 1 12 8a4.8 8 0 0 1 4.5-5 2.5 2.5 0 0 1 0 5"/>',
    'calendar': '<path d="M8 2v4"/><path d="M16 2v4"/><rect width="18" height="18" x="3" y="4" rx="2"/><path d="M3 10h18"/>',
    'store': '<path d="m2 7 4.41-4.41A2 2 0 0 1 7.83 2h8.34a2 2 0 0 1 1.42.59L22 7"/><path d="M4 12v8a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-8"/><path d="M2 7h20"/><path d="M22 7v3a2 2 0 0 1-2 2a2.7 2.7 0 0 1-1.59-.63.7.7 0 0 0-.82 0A2.7 2.7 0 0 1 16 12a2.7 2.7 0 0 1-1.59-.63.7.7 0 0 0-.82 0A2.7 2.7 0 0 1 12 12a2.7 2.7 0 0 1-1.59-.63.7.7 0 0 0-.82 0A2.7 2.7 0 0 1 8 12a2.7 2.7 0 0 1-1.59-.63.7.7 0 0 0-.82 0A2.7 2.7 0 0 1 4 12a2 2 0 0 1-2-2V7"/>',
}


def icone(nome, tam=40, cor='#E3C8B2'):
    return (f'<svg width="{tam}" height="{tam}" viewBox="0 0 24 24" fill="none" stroke="{cor}" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round">{ICONES[nome]}</svg>')


# ---------------------------------------------------------------- imagens
def _b64(caminho, mime):
    with open(caminho, 'rb') as f:
        return f'data:{mime};base64,' + base64.b64encode(f.read()).decode()


def foto_guilherme():
    return _b64(os.path.join(REPO, 'src/assets/images/guilherme_lousada_2026.jpg'), 'image/jpeg')


SEGMENTOS = {
    'pizzaria': 'Pizzaria',
    'unhas': 'Estúdio de unhas',
    'odontologia': 'Clínica odontológica',
    'empresa': 'Empresa de serviços',
}


def print_site(segmento, tela):
    """tela: 'desktop' ou 'mobile'. Gerado por marca/capas.cjs."""
    caminho = os.path.join(BUILD, f'capa-{segmento}-{tela}.png')
    if not os.path.exists(caminho):
        raise SystemExit(f'Falta {caminho}. Rode antes: node marca/capas.cjs')
    return _b64(caminho, 'image/png')


def aparelhos(segmento, larg_pc=790, larg_cel=230):
    """Computador + celular mostrando um dos sites de exemplo."""
    pc, cel = print_site(segmento, 'desktop'), print_site(segmento, 'mobile')
    return f'''<div style="position:relative;width:{larg_pc + larg_cel // 2}px;margin:0 auto">
<div style="width:{larg_pc}px;border-radius:18px;overflow:hidden;box-shadow:0 40px 90px rgba(0,0,0,.55);border:1px solid rgba(255,255,255,.08);background:#EFECE8">
<div style="display:flex;align-items:center;gap:9px;padding:12px 18px"><i style="width:13px;height:13px;border-radius:50%;background:#E36A5C"></i><i style="width:13px;height:13px;border-radius:50%;background:#E9B949"></i><i style="width:13px;height:13px;border-radius:50%;background:#62B565"></i>
<span style="margin-left:12px;flex:1;background:rgba(255,255,255,.85);border-radius:8px;padding:5px 14px;font-size:16px;color:#8A857E;font-family:monospace">{SITE}/exemplos/{segmento}</span></div>
<img src="{pc}" style="width:100%;display:block"></div>
<div style="position:absolute;right:0;bottom:-46px;width:{larg_cel}px;border-radius:36px;border:9px solid #0D0C0B;background:#0D0C0B;box-shadow:0 30px 70px rgba(0,0,0,.6);overflow:hidden"><img src="{cel}" style="width:100%;display:block;border-radius:27px"></div>
</div>'''
