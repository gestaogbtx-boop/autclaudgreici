"""Acha, dentro do episódio v4 montado, onde começa e termina cada fala da Dona e do Richard (por correlação com o arquivo da fala)."""
import subprocess
import sys

import numpy as np

EP = r"C:\automation-claude\autclaudgreici\studio\gibilandia\ep04"
FALAS = EP + r"\vozes\aprovadas\falas_v4"
SR = 24000
DONA = [1, 8, 15, 23, 26, 32, 42, 43, 44, 45]
RICHARD = [5, 10, 12, 17, 24, 27, 29, 31]


def le(cam):
    r = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", cam, "-ar", str(SR), "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).copy()


def corr(ep, trecho):
    """Correlação normalizada de 'trecho' em 'ep'. Devolve (posição, valor)."""
    n = len(trecho)
    f = np.fft.rfft
    tam = 1 << (len(ep) + n).bit_length()
    num = np.fft.irfft(f(ep, tam) * np.conj(f(trecho, tam)), tam)[: len(ep) - n + 1]
    e2 = np.concatenate([[0], np.cumsum(ep.astype(np.float64) ** 2)])
    energia = np.sqrt(np.maximum(e2[n:] - e2[:-n], 1e-9)) * np.sqrt(np.sum(trecho.astype(np.float64) ** 2))
    c = num / energia
    i = int(np.argmax(c))
    return i, float(c[i])


def localiza(ep):
    achados = {}
    for n in DONA + RICHARD:
        fala = le(rf"{FALAS}\f{n:02d}.wav")
        ini, vi = corr(ep, fala[: int(0.8 * SR)])
        fim_rel, vf = corr(ep[ini:], fala[-int(0.8 * SR):])
        fim = ini + fim_rel + int(0.8 * SR)
        achados[n] = (ini, fim, vi, vf, len(fala))
    return achados


if __name__ == "__main__":
    ep = le(EP + r"\audio-ep04-aprovacao-v4.wav")
    a = localiza(ep)
    for n, (i, f, vi, vf, tam) in sorted(a.items(), key=lambda kv: kv[1][0]):
        print(f"f{n:02d} {i / SR:7.2f}s -> {f / SR:7.2f}s  dur no ep {(f - i) / SR:5.2f}  fala {tam / SR:5.2f}  corr {vi:.2f}/{vf:.2f}")
