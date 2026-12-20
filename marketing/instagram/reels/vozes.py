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


def mixar(video, clipes, saida):
    filtros, rot = [], []
    for k, (mp3, a, b, quando) in enumerate(clipes):
        ms = int(quando * 1000)
        filtros.append(f'[{k + 1}:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,'
                       f'afade=t=in:d=0.02,afade=t=out:st={max(0, b - a - 0.04):.3f}:d=0.04,'
                       f'aresample=44100,adelay={ms}|{ms}[f{k}]')
        rot.append(f'[f{k}]')
    filtros.append(''.join(rot) + f'amix=inputs={len(rot)}:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,'
                   'aresample=44100,apad[a]')
    entradas = ['-i', video]
    for mp3, *_ in clipes:
        entradas += ['-i', mp3]
    subprocess.run(['ffmpeg', '-y', '-v', 'error', *entradas, '-filter_complex', ';'.join(filtros),
                    '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-ac', '2',
                    '-shortest', '-movflags', '+faststart', saida], check=True)
