#!/usr/bin/env python3
"""Detecta frase repetida (dita duas vezes) na narração de um vídeo ou áudio.

Por que existe: no EP 015 (10/12/2026) uma frase saiu duplicada por volta do 0:38. Isso
acontece quando um trecho da narração é regerado e trocado e a emenda fica com um pedaço
que já estava no trecho vizinho, quando um trecho entra duas vezes na montagem, ou quando
o TTS repete uma frase sozinho.

Como funciona (sem internet e sem transcrição): o áudio vira uma sequência de impressões
da voz (MFCC c1-c12, 50 por segundo). Cada janela de 1,6 s de fala é procurada nos 25 s
seguintes com DTW de subsequência, que aceita a 2a vez dita em outro ritmo (outra geração
do TTS). Cópia exata dá custo ~0; a mesma frase em outra geração do ElevenLabs deu 0,245
(EP 015); frases diferentes na voz Brian ficaram acima de 0,34 em 20 min de narração.
REPETIDA = custo < 0,29 com a 2a vez colada na 1a (até 1,5 s depois), ou custo < 0,15 em
qualquer ponto. O resto abaixo de 0,33 vira VERIFICAR. Só conta se os dois lados soarem
como fala (sílabas), para não pegar música em loop.

Uso:
    python3 detectar-frases-repetidas.py video-final.mp4 [narracao.wav ...]
    python3 detectar-frases-repetidas.py --recortes verificacao/repeticoes video-final.mp4
Opções: --limiar (0.29) reprova se colada; até --aviso (0.33) só avisa; --janela (1.6 s);
--max-atraso (25 s); --recortes PASTA salva um .wav de cada suspeita para ouvir.

Saída: LIMPO, VERIFICAR (aviso) ou REPETIDA por arquivo, com o tempo da 1a e da 2a vez.
Código de saída: 0 = limpo ou só aviso, 1 = repetição, 2 = erro ao ler.
Conserto: tirar a 2a ocorrência (ou regerar o trecho no ElevenLabs), com fade curto de
10-20 ms nas emendas, remontar e rodar de novo até LIMPO. Repetição de propósito no
roteiro (bordão, anáfora) aparece como VERIFICAR: confira no roteiro.
"""
import argparse, os, subprocess, sys
import numpy as np

SR, HOP, WIN = 16000, 320, 512
FPS = SR / HOP


def ler(p):
    r = subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", p, "-vn", "-map", "0:a:0",
                        "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True)
    if r.returncode != 0:
        if b"matches no streams" in r.stderr:
            raise RuntimeError("arquivo sem faixa de áudio")
        raise RuntimeError(r.stderr.decode(errors="replace").strip() or "ffmpeg falhou")
    a = np.frombuffer(r.stdout, dtype="float32")
    if a.size < 3 * SR:
        raise RuntimeError("áudio curto demais")
    return a


def mel_fb(n_mel=40, fmin=100, fmax=4500):
    hz2m = lambda f: 2595 * np.log10(1 + f / 700)
    m2hz = lambda m: 700 * (10 ** (m / 2595) - 1)
    pts = m2hz(np.linspace(hz2m(fmin), hz2m(fmax), n_mel + 2))
    b = np.floor((WIN + 1) * pts / SR).astype(int)
    fb = np.zeros((n_mel, WIN // 2 + 1), dtype="float32")
    for i in range(n_mel):
        if b[i + 1] > b[i]: fb[i, b[i]:b[i + 1]] = (np.arange(b[i], b[i + 1]) - b[i]) / (b[i + 1] - b[i])
        if b[i + 2] > b[i + 1]: fb[i, b[i + 1]:b[i + 2]] = (b[i + 2] - np.arange(b[i + 1], b[i + 2])) / (b[i + 2] - b[i + 1])
    return fb


def features(a):
    n = 1 + (len(a) - WIN) // HOP
    fb, k = mel_fb(), np.arange(40)
    dct = np.cos(np.pi / 40 * (k[None, :] + 0.5) * np.arange(1, 13)[:, None]).astype("float32")
    jan = np.hanning(WIN).astype("float32")
    c = np.empty((n, 12), dtype="float32"); en = np.empty(n, dtype="float32")
    lo, hi = int(300 / SR * WIN), int(3400 / SR * WIN)
    for s in range(0, n, 20000):  # em blocos para não estourar memória em vídeo longo
        e = min(n, s + 20000)
        idx = np.arange(WIN)[None, :] + HOP * np.arange(s, e)[:, None]
        pw = np.abs(np.fft.rfft(a[idx] * jan, axis=1)) ** 2
        en[s:e] = 10 * np.log10(pw[:, lo:hi].sum(1) + 1e-10)
        c[s:e] = np.log(pw @ fb.T + 1e-8) @ dct.T
    c = (c - c.mean(0)) / (c.std(0) + 1e-6)
    c /= np.linalg.norm(c, axis=1, keepdims=True) + 1e-8
    return c, en


def custo_subseq(Q, R):
    """DTW de subsequência: melhor lugar de R onde Q aparece (passos 1:1, 1:2, 1:0)."""
    D = 1 - Q @ R.T
    C = D[0].copy()
    for i in range(1, len(Q)):
        b = C.copy()
        b[1:] = np.minimum(b[1:], C[:-1]); b[2:] = np.minimum(b[2:], C[:-2])
        C = b + D[i]
    j = int(np.argmin(C))
    return C[j] / len(Q), j


def parece_fala(a, t0, dur):
    """Trocas por segundo entre som vozeado e não vozeado (sílabas). Fala >= 4; música sustenta notas."""
    W, lo, hi = 640, int(SR / 350), int(SR / 75)
    v = []
    for i in range(int(t0 * SR), int((t0 + dur) * SR) - W, HOP):
        x = a[i:i + W] - a[i:i + W].mean(); e = (x * x).sum()
        if e < 1e-5: v.append(0); continue
        cc = np.correlate(x, x, "full")[W - 1:] / e
        v.append(int(cc[lo:hi].max() > 0.6))
    return np.abs(np.diff(v)).sum() / (len(v) / FPS) if len(v) > 10 else 0.0


def procurar(a, janela, max_atraso, aviso):
    c, en = features(a)
    fala = en > np.percentile(en, 95) - 28
    L, passo = int(janela * FPS), int(0.4 * FPS)
    hits = []
    for s in range(0, len(c) - L, passo):
        if fala[s:s + L].mean() < 0.5:
            continue
        r0, r1 = s + L + int(0.3 * FPS), min(len(c), s + L + int(max_atraso * FPS))
        if r1 - r0 < L:
            continue
        custo, j = custo_subseq(c[s:s + L], c[r0:r1])
        if custo < aviso:
            fim2 = (r0 + j + 1) / FPS
            hits.append([s / FPS, (s + L) / FPS, fim2 - janela, fim2, custo])
    # junta janelas vizinhas da mesma repetição
    ev = []
    for h in hits:
        if ev and h[0] <= ev[-1][1] + 0.1 and abs((h[2] - h[0]) - (ev[-1][2] - ev[-1][0])) < 1.0:
            e = ev[-1]; e[1] = h[1]; e[3] = max(e[3], h[3]); e[4] = min(e[4], h[4]); e[5] += 1
        else:
            ev.append(h + [1])
    out = []
    for t0, t1, u0, u1, custo, n in ev:
        if min(parece_fala(a, t0, t1 - t0), parece_fala(a, u0, u1 - u0)) < 4:
            continue
        out.append((t0, t1, u0, u1, custo, n))
    return out


def mmss(t):
    return f"{int(t // 60)}:{t % 60:05.2f}"


def main():
    ap = argparse.ArgumentParser(description="Detecta frase repetida na narração (áudio ou vídeo).")
    ap.add_argument("arquivos", nargs="+", help="vídeo final (mp4) ou áudio da narração")
    ap.add_argument("--limiar", type=float, default=0.29, help="custo abaixo disso = REPETIDA (padrão 0.29)")
    ap.add_argument("--aviso", type=float, default=0.33, help="custo abaixo disso = VERIFICAR (padrão 0.33)")
    ap.add_argument("--janela", type=float, default=1.6)
    ap.add_argument("--max-atraso", type=float, default=25.0)
    ap.add_argument("--recortes", help="pasta para salvar o áudio de cada suspeita")
    a = ap.parse_args()
    codigo = 0
    for p in a.arquivos:
        try:
            audio = ler(p)
        except (RuntimeError, FileNotFoundError) as e:
            print(f"ERRO       {p}  {e}"); codigo = max(codigo, 2); continue
        ev = procurar(audio, a.janela, a.max_atraso, a.aviso)
        grave = lambda e: e[4] < 0.15 or (e[4] < a.limiar and e[2] - e[1] < 1.5)
        rep = [e for e in ev if grave(e)]
        status = "REPETIDA" if rep else ("VERIFICAR" if ev else "LIMPO")
        if rep: codigo = max(codigo, 1)
        print(f"{status:<10} {p}" + (f"  ({len(ev)} suspeita(s))" if ev else ""))
        for i, (t0, t1, u0, u1, custo, n) in enumerate(ev, 1):
            tipo = "REPETIDA " if grave((t0, t1, u0, u1, custo, n)) else "verificar"
            print(f"           {tipo} {mmss(t0)}-{mmss(t1)} se repete em {mmss(u0)}-{mmss(u1)}  (custo {custo:.3f})")
            if a.recortes:
                os.makedirs(a.recortes, exist_ok=True)
                base = os.path.splitext(os.path.basename(p))[0]
                subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-ss", f"{max(0, t0 - 1):.2f}",
                                "-to", f"{u1 + 1:.2f}", "-i", p, "-vn", "-ac", "1",
                                os.path.join(a.recortes, f"{base}-repeticao{i}-{int(t0)}s.wav")])
    sys.exit(codigo)


if __name__ == "__main__":
    main()
