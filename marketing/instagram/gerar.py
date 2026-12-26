#!/usr/bin/env python3
"""Gera o conteúdo de um calendário: uma pasta por dia, pronta para publicar.

Uso (de dentro de marketing/instagram):
  python3 gerar.py calendario/2026-12-21_a_2027-01-03.json            # tudo
  python3 gerar.py calendario/... --so posts                           # só posts
  python3 gerar.py calendario/... --so reels                           # só Reels
  python3 gerar.py calendario/... --dia 2026-12-23                     # um dia

Saída: semanas/<nome do calendário>/<data>-<dia>-<tipo>/ com as imagens ou o vídeo e LEGENDA.txt,
mais um ROTEIRO.md com a lista do período.
"""
import argparse
import datetime as dt
import json
import os
import subprocess
import sys
import time
import urllib.request

RAIZ = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, RAIZ)
from posts.modelos import MODELOS as MODELOS_POST  # noqa: E402
from reels import vozes  # noqa: E402

DIAS = ['segunda', 'terca', 'quarta', 'quinta', 'sexta', 'sabado', 'domingo']
DIAS_TXT = ['Segunda', 'Terça', 'Quarta', 'Quinta', 'Sexta', 'Sábado', 'Domingo']
PORTA = 4190


def garantir_capas():
    if not os.path.exists(os.path.join(RAIZ, 'build', 'capa-pizzaria-desktop.png')):
        subprocess.run(['node', os.path.join(RAIZ, 'marca', 'capas.cjs')], check=True)


def subir_servidor():
    link = os.path.join(RAIZ, 'exemplos')
    if not os.path.exists(link):
        os.symlink(os.path.join('..', '..', 'public', 'exemplos'), link)
    try:
        urllib.request.urlopen(f'http://127.0.0.1:{PORTA}/reels/modelos/base.css', timeout=2)
        return None
    except Exception:
        pass
    proc = subprocess.Popen([sys.executable, '-m', 'http.server', str(PORTA), '--bind', '127.0.0.1'],
                            cwd=RAIZ, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1.2)
    return proc


def legenda_completa(item, cal):
    vistos, tags = set(), []
    for t in ' '.join([item.get('hashtags', ''), cal.get('hashtags_base', '')]).split():
        if t not in vistos:
            vistos.add(t)
            tags.append(t)
    tags = ' '.join(tags)
    return item['legenda'] + (('\n\n' + tags) if tags and item.get('hashtags', None) != '' else '')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('calendario')
    ap.add_argument('--so', choices=['posts', 'reels'])
    ap.add_argument('--dia')
    a = ap.parse_args()

    cal = json.load(open(a.calendario, encoding='utf-8'))
    nome = os.path.splitext(os.path.basename(a.calendario))[0]
    destino = os.path.join(RAIZ, 'semanas', nome)
    os.makedirs(destino, exist_ok=True)
    garantir_capas()
    servidor = None
    roteiro = [f'# Roteiro de publicações: {cal["periodo"]}', '', cal.get('regra', ''), '',
               '| Data | Dia | Tipo | Pasta |', '|---|---|---|---|']
    try:
        for item in cal['itens']:
            d = dt.date.fromisoformat(item['data'])
            pasta_nome = f'{item["data"]}-{DIAS[d.weekday()]}-{item["tipo"]}'
            pasta = os.path.join(destino, pasta_nome)
            roteiro.append(f'| {d.strftime("%d/%m")} | {DIAS_TXT[d.weekday()]} | '
                           f'{"Reels" if item["tipo"] == "reel" else "Post"} ({item["modelo"]}) | `{pasta_nome}` |')
            if a.dia and a.dia != item['data']:
                continue
            if a.so == 'posts' and item['tipo'] != 'post':
                continue
            if a.so == 'reels' and item['tipo'] != 'reel':
                continue
            os.makedirs(pasta, exist_ok=True)
            with open(os.path.join(pasta, 'LEGENDA.txt'), 'w', encoding='utf-8') as f:
                f.write(legenda_completa(item, cal) + '\n')

            if item['tipo'] == 'post':
                paginas = MODELOS_POST[item['modelo']](item['dados'])
                htmls = []
                for i, html in enumerate(paginas, 1):
                    nome_arq = f'{i:02d}.html' if len(paginas) > 1 else 'post.html'
                    caminho = os.path.join(RAIZ, 'build', 'posts', pasta_nome, nome_arq)
                    os.makedirs(os.path.dirname(caminho), exist_ok=True)
                    open(caminho, 'w', encoding='utf-8').write(html)
                    htmls.append(caminho)
                subprocess.run(['node', os.path.join(RAIZ, 'posts', 'render.cjs'), *htmls], check=True)
                for h in htmls:
                    os.replace(h.replace('.html', '.png'), os.path.join(pasta, os.path.basename(h).replace('.html', '.png')))
                print('post ok', pasta_nome, len(htmls), 'imagem(ns)')
            elif item['modelo'] == 'video_pronto':  # vídeo montado fora (ex.: animação com IA): não regravar
                print('reels pronto, mantido', pasta_nome)
            else:
                if servidor is None:
                    servidor = subir_servidor() or 'externo'
                dados = os.path.join(RAIZ, 'build', f'{item["id"]}.json')
                vozes_dir = os.path.join(RAIZ, 'reels', 'vozes', item['id'])
                conteudo, clipes = item['dados'], None
                if os.path.isdir(vozes_dir) and 'narracao' in item['dados']:  # Reels sem rosto narrado
                    conteudo, clipes = vozes.narrar(item['modelo'], item['dados'], vozes_dir)
                elif os.path.isdir(vozes_dir):  # história com vozes: o vídeo segue o áudio
                    conteudo, clipes = vozes.montar(item['dados'], vozes_dir)
                json.dump(conteudo, open(dados, 'w', encoding='utf-8'), ensure_ascii=False)
                saida = os.path.join(pasta, 'reels.mp4')
                mudo = os.path.join(RAIZ, 'build', f'{item["id"]}-mudo.mp4') if clipes else saida
                subprocess.run(['node', os.path.join(RAIZ, 'reels', 'gravar.cjs'), item['modelo'], dados, mudo],
                               check=True)
                if clipes:
                    mus = item['dados'].get('musica')
                    vozes.mixar(mudo, clipes, saida, os.path.join(RAIZ, mus) if mus else None)
                    if os.path.exists(mudo.replace('.mp4', '-capa.jpg')):
                        os.replace(mudo.replace('.mp4', '-capa.jpg'), saida.replace('.mp4', '-capa.jpg'))
                    print('vozes ok', pasta_nome, len(clipes), 'falas')
    finally:
        if servidor not in (None, 'externo'):
            servidor.terminate()
    roteiro += ['', 'Em cada pasta: as imagens (carrossel na ordem 01, 02, 03...) ou o vídeo `reels.mp4` com a capa,',
                'e o arquivo `LEGENDA.txt` com o texto para copiar.']
    open(os.path.join(destino, 'ROTEIRO.md'), 'w', encoding='utf-8').write('\n'.join(roteiro) + '\n')
    print('pronto:', destino)


if __name__ == '__main__':
    main()
