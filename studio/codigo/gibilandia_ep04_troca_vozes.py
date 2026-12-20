"""Ep. 4: troca a voz da Dona e a do Richard dentro da junção aprovada (v4 até o passeio + passeio da v6).

Tudo o que não é Dona nem Richard fica exatamente como está. Uso:
  python gibilandia_ep04_troca_vozes.py dona_atrevida dona_debochada dona_teatral dona_animada
Saída: ep04/audio-ep04-<intenção>.mp3 (uma por intenção da Dona; o Richard é o mesmo em todas).
"""
import os
import subprocess
import sys
import wave

import numpy as np

import gibilandia_ep04_compara_dona as C
import gibilandia_ep04_localiza as L

SR, EP = L.SR, L.EP
NOVAS = EP + r"\vozes\novas"
V4, V6 = EP + r"\vozes\aprovadas\falas_v4", EP + r"\vozes\aprovadas\falas_v6"
CORTE = 95.35  # onde começa o passeio (fala 23)
DONA, RICHARD = L.DONA, L.RICHARD
RICHARD_PASTA = "richard_v1_debochado"  # escolhido pela dona em 15/12/2026


def grava(cam, x):
    with wave.open(cam, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())


def acha(ep, n):
    """Posição (início, fim) da fala n na junção: falas até o passeio vêm da v4, as do passeio da v6."""
    antes = n < 23
    fala = L.le(rf"{V4 if antes else V6}\f{n:02d}.wav")
    base = 0 if antes else int(CORTE * SR) - SR
    ini, vi = L.corr(ep[base:], fala[: int(0.8 * SR)])
    ini += base
    fim_rel, vf = L.corr(ep[ini:], fala[-int(0.8 * SR):])
    return ini, ini + fim_rel + int(0.8 * SR), min(vi, vf)


def aperta_pausas(x, maxs=0.4):
    """Pausa dentro da fala no máximo 0,4 s (combinado com a dona)."""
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
            ok = j - i if (i == 0 or j == n) else min(j - i, lim)
            saida.append(x[i * h:(i + ok) * h])
            i = j
        else:
            saida.append(x[i * h:(i + 1) * h])
            i += 1
    return np.concatenate(saida) if saida else x


def ritmo_v2(n):
    """Ritmo (vogais por segundo) da Dona v2 aprovada nesta fala; para a 44, que mudou de texto, a média."""
    medidas = {m: C.medidas(rf"{C.V2}\f{m:02d}.wav", m)[1] for m in C.TEXTOS if m != 44}
    return medidas.get(n, float(np.mean(list(medidas.values()))))


def prepara(cam, alvo=None, n=None):
    x = L.le(cam)
    if alvo:  # leva a fala ao ritmo da v2 aprovada (entre 0,8x e 1,6x)
        on = np.where(np.abs(x) > 0.02)[0]
        atual = sum(c in C.VOG for c in C.TEXTOS[n].lower()) / ((on[-1] - on[0]) / SR)
        k = min(1.6, max(0.8, alvo / atual))
        r = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", cam, "-af", f"atempo={k:.4f}", "-ar", str(SR), "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True)
        x = np.frombuffer(r.stdout, np.float32).copy()
    x = aperta_pausas(x)
    f = int(0.025 * SR)
    x[:f] *= np.linspace(0, 1, f)
    x[-f:] *= np.linspace(1, 0, f)
    return x


def main():
    ep = L.le(EP + r"\audio-ep04-juncao-v4-v6.wav")
    pos = {n: acha(ep, n) for n in DONA + RICHARD}
    ruim = {n: round(p[2], 2) for n, p in pos.items() if p[2] < 0.9}
    print("posições achadas; correlação fraca em:", ruim or "nenhuma")
    for nome in sys.argv[1:]:
        novo = ep.copy() if False else None
        partes, cursor = [], 0
        for n in sorted(pos):
            ini, fim, _ = pos[n]
            pasta = NOVAS + (rf"\{RICHARD_PASTA}" if n in RICHARD else rf"\{nome}")
            nova = prepara(rf"{pasta}\f{n:02d}.wav")  # como a dona aprovou, sem mexer no ritmo
            alto = lambda q: np.sqrt(np.mean(q[np.abs(q) > 0.02 * np.abs(q).max()] ** 2))
            nova = nova * min(2.5, alto(ep[ini:fim]) / alto(nova))  # mesmo volume da fala que sai
            partes += [ep[cursor:ini], nova]
            cursor = fim
        partes.append(ep[cursor:])
        x = np.concatenate(partes)
        wav = EP + rf"\audio-ep04-{nome}.wav"
        grava(wav, x)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-b:a", "160k", wav[:-4] + ".mp3"], check=True)
        print(f"{nome}: {len(x) / SR:.1f} s -> {wav[:-4]}.mp3")


if __name__ == "__main__":
    main()
