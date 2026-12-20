"""Ep. 4: acha onde começa e termina cada fala dentro do áudio aprovado (audio-ep04-dona_tts_unico.wav).
Não muda o áudio: só mede, para as cenas seguirem a voz. Saída: ep04/tempos-ep04.json"""
import json
import os
import subprocess

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
EP = os.path.join(AQUI, "..", "gibilandia", "ep04")
SR = 24000
DONA = [1, 8, 15, 23, 26, 32, 42, 43, 44, 45]
RICHARD = [5, 10, 12, 17, 24, 27, 29, 31]
FINAL = os.path.join(EP, "audio-ep04-dona_tts_unico.wav")


def le(cam):
    r = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", cam, "-ar", str(SR), "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).copy()


def corr(ep, trecho):
    n = len(trecho)
    f = np.fft.rfft
    tam = 1 << (len(ep) + n).bit_length()
    num = np.fft.irfft(f(ep, tam) * np.conj(f(trecho, tam)), tam)[: len(ep) - n + 1]
    e2 = np.concatenate([[0], np.cumsum(ep.astype(np.float64) ** 2)])
    energia = np.sqrt(np.maximum(e2[n:] - e2[:-n], 1e-9)) * np.sqrt(np.sum(trecho.astype(np.float64) ** 2))
    c = num / energia
    i = int(np.argmax(c))
    return i, float(c[i])


def pasta(n):
    if n in DONA:
        return os.path.join(EP, "vozes", "novas", "dona_tts_unico")
    if n in RICHARD:
        return os.path.join(EP, "vozes", "novas", "richard_v1_debochado")
    return os.path.join(EP, "vozes", "aprovadas", "falas_v4" if n < 23 else "falas_v6")


def main():
    ep = le(FINAL)
    tempos = {}
    for n in range(1, 49):
        fala = le(os.path.join(pasta(n), f"f{n:02d}.wav"))
        on = np.where(np.abs(fala) > 0.02 * np.abs(fala).max())[0]
        fala = fala[on[0]:on[-1]]
        k = min(int(0.6 * SR), len(fala) // 2)
        ini, vi = corr(ep, fala[:k])
        fim_rel, vf = corr(ep[ini:], fala[-k:])
        fim = ini + fim_rel + k
        tempos[n] = (round(ini / SR, 3), round(fim / SR, 3), round(min(vi, vf), 2))
        print(f"f{n:02d} {ini / SR:7.2f} -> {fim / SR:7.2f}  ({(fim - ini) / SR:5.2f} s; arquivo {len(fala) / SR:5.2f} s)  corr {vi:.2f}/{vf:.2f}")
    json.dump(tempos, open(os.path.join(EP, "tempos-ep04.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
