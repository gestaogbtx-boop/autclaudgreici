"""Compara as falas da Dona de cada versão nova com a Dona v2 aprovada: tom (Hz) e ritmo (vogais por segundo).
Medidor próprio: só serve para tirar da frente as versões que fugiram da v2; quem escolhe é o ouvido da dona."""
import os
import sys

import numpy as np

import gibilandia_ep04_localiza as L

SR = L.SR
EP = L.EP
V2 = EP + r"\vozes\aprovadas\sessao_v2\falas"
TEXTOS = {1: "Convite dourado, mansão, tapete vermelho... E eu ainda não sei quem é o dono. Isso nunca aconteceu.",
          8: "O homem do roupão... é o dono da mansão.", 15: "Internato? Coitadinhos! Aposto que veem os pais duas vezes no ano.",
          23: "E o senhor faz o quê da vida, seu Richard?", 26: "Conde de onde?",
          32: "Conde de lugar nenhum... Esse homem tá escondendo alguma coisa.",
          42: "Saindo no meio da festa... Aonde a senhora vai, doutora?", 43: "Que saco é esse?",
          44: "Ai, meu Deus! Ela me viu!",
          45: "Se eu sumir na semana que vem, vocês já sabem quem foi. Se inscreve e ativa as notificações pra não perder o próximo capítulo."}
VOG = "aeiouáéíóúâêôãõàü"


def tom(x):
    h, n = int(0.01 * SR), int(0.04 * SR)
    teto = np.abs(x).max()
    f0 = []
    for i in range(0, len(x) - n, h):
        q = x[i:i + n]
        if np.sqrt(np.mean(q ** 2)) < 0.05 * teto:
            continue
        q = q - q.mean()
        c = np.correlate(q, q, "full")[n - 1:]
        lo, hi = SR // 400, SR // 70
        k = lo + int(np.argmax(c[lo:hi]))
        if c[k] / (c[0] + 1e-9) > 0.4:
            f0.append(SR / k)
    return float(np.median(f0)) if len(f0) > 10 else 0.0


def medidas(cam, n):
    x = L.le(cam)
    on = np.where(np.abs(x) > 0.02)[0]
    dur = (on[-1] - on[0]) / SR
    return tom(x), sum(c in VOG for c in TEXTOS[n].lower()) / dur


def main():
    ref = {n: medidas(rf"{V2}\f{n:02d}.wav", n) for n in TEXTOS}
    print("v2 (referência):", {n: (round(a), round(b, 1)) for n, (a, b) in ref.items()})
    for nome in sys.argv[1:]:
        d = rf"{EP}\vozes\novas\{nome}"
        linhas, dist = [], []
        for n in TEXTOS:
            hz, r = medidas(rf"{d}\f{n:02d}.wav", n)
            dist.append(abs(hz / ref[n][0] - 1) + abs(r / ref[n][1] - 1))
            linhas.append(f"f{n}:{hz:.0f}Hz/{r:.1f}")
        print(f"{nome}: distância média da v2 = {np.mean(dist):.2f}  | " + " ".join(linhas))


if __name__ == "__main__":
    main()
