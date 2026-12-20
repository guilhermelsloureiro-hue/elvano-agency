#!/usr/bin/env python3
"""Coloca a narração (ElevenLabs) num Reels de história, frase por cena.

Uso:
  python3 reels/narrar.py <video.mp4> <narracao.mp3> <palavras.json> <durs> <saida.mp4>

- palavras.json: lista [[texto, inicio, fim], ...] com os tempos de cada palavra
  (vem da ElevenLabs). As frases são separadas pelo marcador "..." no texto.
- durs: duração das cenas, separadas por vírgula (ex.: 4.4,2.2,4.4,2.8,4.4,4.2,4.6).
  A frase N começa logo no início da cena N.
"""
import json
import subprocess
import sys

ATRASO = 0.2   # segundos depois do corte da cena
FOLGA = 0.06   # margem antes/depois de cada frase


def frases(palavras):
    grupos, atual = [], []
    for txt, ini, fim in palavras:
        if txt.strip() == "...":
            if atual:
                grupos.append(atual)
            atual = []
            continue
        atual.append((txt, ini, fim))
    if atual:
        grupos.append(atual)
    return [(" ".join(p[0] for p in g), g[0][1], g[-1][2]) for g in grupos]


def main():
    video, audio, arq_pal, durs, saida = sys.argv[1:6]
    durs = [float(x) for x in durs.split(",")]
    fr = frases(json.load(open(arq_pal, encoding="utf-8")))
    if len(fr) != len(durs):
        sys.exit(f"{len(fr)} frases para {len(durs)} cenas: ajuste os marcadores '...'")

    filtros, rotulos, t = [], [], 0.0
    for i, ((txt, ini, fim), d) in enumerate(zip(fr, durs)):
        a, b = max(0, ini - FOLGA), fim + FOLGA
        if (b - a) + ATRASO > d:
            print(f"aviso: cena {i+1} tem {d}s e a frase '{txt}' dura {b-a:.2f}s")
        ms = int((t + ATRASO) * 1000)
        filtros.append(
            f"[1:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,"
            f"afade=t=in:d=0.03,afade=t=out:st={b-a-0.05:.3f}:d=0.05,"
            f"adelay={ms}|{ms}[f{i}]"
        )
        rotulos.append(f"[f{i}]")
        print(f"cena {i+1} @ {t:5.2f}s  ({b-a:.2f}s)  {txt}")
        t += d

    filtros.append(
        "".join(rotulos)
        + f"amix=inputs={len(rotulos)}:normalize=0,"
        + "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=44100,apad[a]"
    )
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-i", video, "-i", audio,
         "-filter_complex", ";".join(filtros),
         "-map", "0:v", "-map", "[a]", "-c:v", "copy",
         "-c:a", "aac", "-b:a", "160k", "-ac", "2", "-shortest",
         "-movflags", "+faststart", saida],
        check=True,
    )
    print("ok:", saida)


if __name__ == "__main__":
    main()
