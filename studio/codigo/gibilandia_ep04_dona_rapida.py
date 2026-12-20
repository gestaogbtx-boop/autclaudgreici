"""Ep. 4: a Dona Gibi um pouco mais rápida, sem mexer no timbre (pedido da dona em 15/12/2026).

Parte do áudio aprovado (audio-ep04-dona_tts_unico.wav) e troca só as falas da Dona: cada uma é refeita da gravação
original (vozes/novas/dona_tts_unico/_sN.wav) com atempo = 1,3 x K (o atempo muda o ritmo e mantém o tom). O resto
do áudio fica igual; o que vem depois só chega mais cedo. Não grava nada novo (não gasta cota).

Uso: python3 gibilandia_ep04_dona_rapida.py [K]   (K = 1.10 por padrão)
Saída: ep04/audio-ep04-dona_rapida.wav/.mp3 e ep04/tempos-ep04-dona_rapida.json (tempos das falas + mapa do tempo antigo)
"""
import json
import os
import subprocess
import sys
import wave

import numpy as np

EP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "gibilandia", "ep04")
SR = 24000
DONA = (1, 8, 15, 23, 26, 32, 42, 43, 44, 45)
K = float(sys.argv[1]) if len(sys.argv) > 1 else 1.10


def le(cam, filtro="anull"):
    r = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", cam, "-af", filtro, "-ar", str(SR), "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).copy()


def aperta_pausas(x, maxs=0.4):
    h = SR // 100
    n = len(x) // h
    r = np.sqrt(np.mean(x[: n * h].reshape(n, h) ** 2, axis=1))
    mudo = r < 0.02 * max(r.max(), 1e-6)
    saida, i, lim = [], 0, int(maxs * 100)
    while i < n:
        if mudo[i]:
            j = i
            while j < n and mudo[j]:
                j += 1
            ok = 0 if (i == 0 or j == n) else min(j - i, lim)  # sem silêncio nas pontas: a fala entra colada no lugar
            saida.append(x[i * h:(i + ok) * h])
            i = j
        else:
            saida.append(x[i * h:(i + 1) * h])
            i += 1
    return np.concatenate(saida)


def alto(q):
    return np.sqrt(np.mean(q[np.abs(q) > 0.02 * np.abs(q).max()] ** 2))


ep = le(os.path.join(EP, "audio-ep04-dona_tts_unico.wav"))
T = {int(k): v for k, v in json.load(open(os.path.join(EP, "tempos-ep04.json"))).items()}
T[18] = [72.24, 73.25, 1.0]
partes, cursor, mapa, corte = [], 0, [], 0.0
for n in DONA:
    ini, fim = int(T[n][0] * SR), int(T[n][1] * SR)
    nova = aperta_pausas(le(os.path.join(EP, "vozes", "novas", "dona_tts_unico", f"_s{n}.wav"), f"atempo={1.3 * K:.4f}"))
    f = int(0.02 * SR)
    nova[:f] *= np.linspace(0, 1, f)
    nova[-f:] *= np.linspace(1, 0, f)
    nova = nova * min(2.5, alto(ep[ini:fim]) / alto(nova))
    partes += [ep[cursor:ini], nova]
    cursor = fim
    mapa.append((T[n][0], T[n][1], len(nova) / SR))
    print(f"fala {n}: {T[n][1] - T[n][0]:.2f} s -> {len(nova) / SR:.2f} s")
partes.append(ep[cursor:])
x = np.concatenate(partes)


def novo_tempo(t):
    d = 0.0
    for a, b, L in mapa:
        if t >= b:
            d += (b - a) - L
        elif t > a:
            return a - d + (t - a) * L / (b - a)
    return t - d


tempos = {n: [round(novo_tempo(v[0]), 3), round(novo_tempo(v[1]), 3), v[2]] for n, v in T.items()}
wav = os.path.join(EP, "audio-ep04-dona_rapida.wav")
with wave.open(wav, "wb") as w:
    w.setnchannels(1)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-b:a", "160k", wav[:-4] + ".mp3"], check=True)
json.dump({"k": K, "total": len(x) / SR, "mapa": mapa, "tempos": tempos}, open(os.path.join(EP, "tempos-ep04-dona_rapida.json"), "w"), indent=1)
print(f"total: {len(ep) / SR:.2f} s -> {len(x) / SR:.2f} s")
