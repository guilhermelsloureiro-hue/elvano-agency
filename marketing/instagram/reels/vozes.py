"""Vozes dos Reels de história (ElevenLabs): monta a linha do tempo pelo áudio e mixa no vídeo.

Cada fala do roteiro (dados.cenas[].linhas, na ordem) tem um áudio em
reels/vozes/<id do item>/NN.mp3 e os tempos das palavras em NN.json
([{"text","start","end","type"}...], como a ElevenLabs devolve).

O vídeo passa a seguir o áudio: cada cena dura o tempo das falas dela,
com respiros curtos entre as falas (sem buracos).
"""
import copy
import json
import os
import re
import subprocess

ABERTURA = 0.35      # antes da primeira fala
ENTRE_FALAS = 0.12   # entre duas falas da mesma cena
ENTRE_CENAS = 0.30   # depois da última fala da cena
FINAL = 2.2          # segura o cartão final depois da última fala


def _bordas(mp3):
    """Silêncio no começo e onde a fala termina (em segundos)."""
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', mp3],
                               capture_output=True, text=True, check=True).stdout)
    log = subprocess.run(['ffmpeg', '-i', mp3, '-af', 'silencedetect=n=-42dB:d=0.04', '-f', 'null', '-'],
                         capture_output=True, text=True).stderr
    ini_s = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', log)]
    fim_s = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', log)]
    lead = fim_s[0] if ini_s and ini_s[0] < 0.01 and fim_s else 0.0
    tail = dur
    if ini_s and (len(fim_s) < len(ini_s) or fim_s[-1] >= dur - 0.02):
        tail = ini_s[-1]
    return max(0.0, lead - 0.03), min(dur, tail + 0.06)


def montar(dados, pasta):
    """Devolve (dados com dur/ini/fim/palavras calculados, lista de clipes para a mixagem)."""
    d = copy.deepcopy(dados)
    clipes, n, t = [], 0, 0.0
    for i, c in enumerate(d['cenas']):
        linhas = c.get('linhas') or []
        ini_cena = t
        if not linhas:
            t += c.get('dur', 2)
            continue
        tl = t + (ABERTURA if i == 0 else 0.1)
        for ln in linhas:
            n += 1
            mp3 = os.path.join(pasta, f'{n:02d}.mp3')
            a, b = _bordas(mp3)
            pal = json.load(open(os.path.join(pasta, f'{n:02d}.json'), encoding='utf-8'))
            ln['ini'], ln['fim'] = round(tl, 3), round(tl + (b - a), 3)
            ln['palavras'] = [[w['text'], round(tl + max(0, w['start'] - a), 3), round(tl + max(0, w['end'] - a), 3)]
                              for w in pal if w.get('type', 'word') == 'word']
            clipes.append((mp3, a, b, tl))
            tl = ln['fim'] + ENTRE_FALAS
        fim = tl - ENTRE_FALAS + (FINAL if c.get('fim') else ENTRE_CENAS)
        c['dur'] = round(fim - ini_cena, 3)
        t = ini_cena + c['dur']
    return d, clipes


def mixar(video, clipes, saida, musica=None, volume=0.16):
    """Põe as falas no vídeo; com `musica`, ela toca baixinho por baixo (em loop) e some no final."""
    filtros, rot = [], []
    for k, (mp3, a, b, quando, *vel) in enumerate(clipes):
        ms = int(quando * 1000)
        tempo = f'atempo={vel[0]},' if vel and vel[0] != 1 else ''
        filtros.append(f'[{k + 1}:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,{tempo}'
                       f'afade=t=in:d=0.02,afade=t=out:st={max(0, (b - a) / (vel[0] if vel else 1) - 0.04):.3f}:d=0.04,'
                       f'aresample=44100,adelay={ms}|{ms}[f{k}]')
        rot.append(f'[f{k}]')
    entradas = ['-i', video]
    for mp3, *_ in clipes:
        entradas += ['-i', mp3]
    if musica:
        dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0',
                                    video], capture_output=True, text=True, check=True).stdout)
        entradas += ['-stream_loop', '-1', '-i', musica]
        filtros.append(f'[{len(clipes) + 1}:a]aresample=44100,atrim=0:{dur:.3f},volume={volume},'
                       f'afade=t=in:d=0.6,afade=t=out:st={max(0, dur - 1.8):.3f}:d=1.8[mus]')
        rot.append('[mus]')
    filtros.append(''.join(rot) + f'amix=inputs={len(rot)}:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,'
                   'aresample=44100,apad[a]')
    subprocess.run(['ffmpeg', '-y', '-v', 'error', *entradas, '-filter_complex', ';'.join(filtros),
                    '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-ac', '2',
                    '-shortest', '-movflags', '+faststart', saida], check=True)


# ---------------------------------------------------------------------------
# Narração dos Reels sem rosto (pov, bastidores, antes_depois)
#
# dados.narracao = [{"parte": "G", "texto": "...", "em": 0.3}, ...], na ordem dos áudios
# (reels/vozes/<id>/01.mp3, 02.mp3...). "em" é quando a fala começa dentro da parte
# (padrão 0.3 s). Cada parte dura o tempo padrão do modelo ou o tempo das falas, o que
# for maior; o modelo recebe esses tempos em dados.tempos.

PARTES = {
    'pov': [('G', 3.6), ('B', 7.0), ('S', 5.2), ('C', 3.8)],
    'bastidores': [('G', 3.4), ('P0', 2.4), ('P1', 2.4), ('P2', 2.4), ('P3', 2.4), ('R', 2.6), ('C', 3.8)],
    'antes_depois': [('G', 3.0), ('A', 3.8), ('B', 4.6), ('C', 3.8)],
    'site': [('G', 3.4), ('S', 9.6), ('C', 3.8)],
}
LISTAS = {'bastidores': {'PS': ['P0', 'P1', 'P2', 'P3']}}  # partes que o modelo recebe como lista
VELOCIDADE = 1.1  # a narração toca um pouco mais rápida, no ritmo de Reels
RESPIRO = 0.35   # depois da última fala da parte
SEGURA_CTA = 1.5  # tela final depois da última fala


def narrar(modelo, dados, pasta):
    d = copy.deepcopy(dados)
    if modelo == 'slides':  # uma parte por página (P0, P1...) + tela final C
        padrao = {'texto': 3.2, 'site': 5.2, 'foto': 3.2}
        partes = [(f'P{i}', padrao.get(p['tipo'], 3.2)) for i, p in enumerate(d['paginas'])] + [('C', 3.8)]
        LISTAS['slides'] = {'PS': [n for n, _ in partes[:-1]]}
    else:
        partes = PARTES[modelo]
    falas = {nome: [] for nome, _ in partes}
    for n, ln in enumerate(d['narracao'], 1):
        mp3 = os.path.join(pasta, f'{n:02d}.mp3')
        a, b = _bordas(mp3)
        falas[ln['parte']].append((mp3, a, b, ln.get('em', 0.3), (b - a) / VELOCIDADE))
    # 1) duração de cada parte
    dur = {}
    for nome, padrao in partes:
        t = 0.0
        for _, a, b, em, ln in falas[nome]:
            t = max(em, t + ENTRE_FALAS if t else em) + ln
        fim = t + (SEGURA_CTA if nome == 'C' else RESPIRO) if falas[nome] else 0
        dur[nome] = round(max(padrao, fim), 3)
    for lista, membros in LISTAS.get(modelo, {}).items():
        dur[lista] = [dur[x] for x in membros]
    # 2) onde cada fala entra no vídeo
    clipes, ini = [], 0.0
    for nome, _ in partes:
        t = 0.0
        for mp3, a, b, em, ln in falas[nome]:
            t = max(em, t + ENTRE_FALAS if t else em)
            clipes.append((mp3, a, b, round(ini + t, 3), VELOCIDADE))
            t += ln
        ini += dur[nome]
    d['tempos'] = dur
    return d, clipes
