#!/usr/bin/env python3
"""Detecta os bips curtos que o ElevenLabs às vezes insere na narração.

Funciona com o áudio solto (mp3, wav) e com o vídeo final (mp4, mov, mkv): o ffmpeg
extrai a faixa de áudio sozinho, sem precisar exportar antes.

Assinatura medida em 09/12/2026 (voz Brian, Eleven v4): um "pente" de harmônicos com f0
alta (~600-700 Hz, harmônicos até ~5 kHz), duração de ~0,06 a 0,2 s. Voz masculina normal
tem f0 entre 80 e 250 Hz. Eventos de 0,04 s a ~700-730 Hz eram voz normal (falso
positivo), por isso só eventos com duração >= 0,055 s contam como bip.

Uso:
    python3 detectar-bips.py narracao.wav [video-final.mp4 ...]
    python3 detectar-bips.py --margem 0.5 video-final.mp4

Saída: uma linha por arquivo com "LIMPO" ou "BIP", e para cada bip o tempo (m:ss.cc),
a duração, a f0 e o trecho a refazer (tempo do bip com a margem dos dois lados).
Código de saída: 0 = tudo limpo, 1 = algum bip, 2 = não deu para ler o áudio.

Conserto: regerar no ElevenLabs só a frase/cena onde o bip caiu, trocar o trecho com
fade curto (10-20 ms) e rodar este script de novo até sair LIMPO.
"""
import argparse
import subprocess
import sys

try:
    import numpy as np
except ImportError:
    print("BLOQUEADO: falta numpy (pip install numpy)")
    sys.exit(2)

SR = 16000
MIN_DUR = 0.055


def ler_audio(caminho):
    r = subprocess.run(
        ["ffmpeg", "-nostdin", "-loglevel", "error", "-i", caminho, "-vn", "-map", "0:a:0",
         "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
        capture_output=True,
    )
    if r.returncode != 0:
        if b"matches no streams" in r.stderr:
            raise RuntimeError("arquivo sem faixa de áudio")
        raise RuntimeError(r.stderr.decode(errors="replace").strip() or "ffmpeg falhou")
    a = np.frombuffer(r.stdout, dtype="float32")
    if a.size == 0:
        raise RuntimeError("arquivo sem faixa de áudio")
    return a


def procurar_bips(a):
    w, h, hits = 640, 160, []
    f = np.fft.rfftfreq(w, 1 / SR)
    banda = (f > 2500) & (f < 5500)
    lo, hi = int(SR / 700), int(SR / 70)
    janela = np.hanning(w)
    for i in range(0, len(a) - w, h):
        x = a[i:i + w]
        x = x - x.mean()
        e = (x ** 2).sum()
        if e < 1e-4:
            continue
        c = np.correlate(x, x, "full")[w - 1:] / e
        k = lo + np.argmax(c[lo:hi])
        f0 = SR / k
        s = np.abs(np.fft.rfft(x * janela)) ** 2
        if f0 > 330 and c[k] > 0.75 and s[banda].sum() / s.sum() > 0.05:
            hits.append((i / SR, f0))
    eventos = []
    for t, f0 in hits:
        if eventos and t - eventos[-1][1] < 0.05:
            eventos[-1][1] = t + 0.04
            eventos[-1][2].append(f0)
        else:
            eventos.append([t, t + 0.04, [f0]])
    return [(s0, s1 - s0, int(np.median(fs))) for s0, s1, fs in eventos if s1 - s0 >= MIN_DUR]


def mmss(t):
    t = max(t, 0.0)
    return f"{int(t // 60)}:{t % 60:05.2f}"


def main():
    ap = argparse.ArgumentParser(description="Detecta bips curtos do ElevenLabs em áudio ou vídeo.")
    ap.add_argument("arquivos", nargs="+", help="mp3/wav da narração ou o vídeo final (mp4)")
    ap.add_argument("--margem", type=float, default=0.3,
                    help="segundos antes/depois do bip no trecho a refazer (padrão 0.3)")
    args = ap.parse_args()

    codigo = 0
    for p in args.arquivos:
        try:
            eventos = procurar_bips(ler_audio(p))
        except (RuntimeError, FileNotFoundError) as e:
            print(f"ERRO   {p}  {e}")
            codigo = max(codigo, 2)
            continue
        if not eventos:
            print(f"LIMPO  {p}")
            continue
        codigo = max(codigo, 1)
        print(f"BIP    {p}  ({len(eventos)} encontrado(s))")
        for t, d, f0 in eventos:
            print(f"       {mmss(t)}  {d:.2f} s  {f0} Hz  -> refazer o trecho "
                  f"{mmss(t - args.margem)}-{mmss(t + d + args.margem)}")
    sys.exit(codigo)


if __name__ == "__main__":
    main()
