"""Ep. 5: monta o áudio do episódio com as vozes que a dona aprovou em 16/12/2026 (previa-audio-ep05-v4):
as mesmas gravações, na ordem, com a vinheta, o miado do Pipoca e as pausas das cenas sem fala.
Não grava nada (não usa a cota). Saída: ../gibilandia/ep05/audio-ep05.wav/.mp3 e tempos-ep05.json.
"""
import json
import os
import subprocess
import wave

import numpy as np

import gibilandia_ep03_vozes as e3  # efeitos (vinheta, pop, clique), fade e o miado aprovado no Ep. 1
import gibilandia_ep05_falas as F5

SR = 44100
EP = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "gibilandia", "ep05"))
V = os.path.join(EP, "vozes")
DONA_NOVAS = {1, 19, 29}  # as três falas regravadas em 16/12 (dona_tts_unico_2); as outras são do 1º pedido
LEO_NOVAS = {20, 26}  # as duas frases trocadas; as outras são da gravação que a dona escolheu (leo_v2, "eu não te conheço" cochichado)
GAP = 0.3
VOL = {"clara": 0.6}  # a Clara sussurra: mais baixa que os outros

# o episódio em ordem: número = fala; texto = efeito; (nome, segundos) = pausa com nome, para as cenas acharem
ORDEM = [
    ("capa", 1.0), 1, 2, ("antes_vinheta", 0.4), "vinheta", ("depois_vinheta", 0.6),
    3, 4, 5, 6, 7, 8, 9, 10, ("clara_passa", 1.4), 11, ("corte_rua", 0.8),
    12, 13, ("poste", 0.7), 14, 15, ("lixeira", 1.0), 16, "miado", ("vasos", 1.8), 17, 18, ("fred", 0.3), "pop", ("corte_quintal", 1.0),
    19, 20, ("despeja", 2.0), 21, 22, ("clara_fala", 0.4), 23, 24, 25, 26, ("corte_calcada", 0.8),
    27, ("canteiro", 2.4), 28, 29, "clique", ("creditos", 1.4), 30, ("dona_ve_a_fita", 0.5), "trombone", ("pergunta", 0.5), "claquete", 31, ("fim", 1.2),
]


def le(cam, vel=1.0):
    af = ["-af", f"atempo={vel}"] if vel != 1.0 else []
    r = subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", cam, *af, "-ar", str(SR), "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).copy()


def fala(n, quem):
    pasta = ("dona_tts_unico_2" if n in DONA_NOVAS else "dona_tts_unico") if quem == "dona" else quem
    if n == 31:  # a pergunta do fim: regravada no TTS (dona, 16/12/2026: a do Live "ficou muito diferente")
        pasta = "dona_pergunta_tts"
    if quem == "leo" and n not in LEO_NOVAS:
        pasta = "leo_v2"
    x = le(os.path.join(V, pasta, f"f{n:02d}.wav"))
    on = np.flatnonzero(np.abs(x) > 0.02 * max(1e-3, np.abs(x).max()))
    x = e3.fade(x[max(0, on[0] - int(0.03 * SR)): on[-1] + int(0.1 * SR)])
    return VOL.get(quem, 0.85) * x / max(1e-3, np.abs(x).max())


def trombone():
    """Uá, uá, uá, uáááá: o trombone triste de quando dá tudo errado (a Dona vê a fita desenrolada). Pedido da dona, 16/12/2026."""
    partes = []
    for f0, dur in ((311, 0.38), (293, 0.38), (277, 0.38), (261, 1.25)):
        n = int(dur * SR)
        t = np.arange(n) / SR
        ultimo = dur > 1
        f = f0 * (1 - (0.06 * (t / dur) ** 2 if ultimo else 0.012 * t / dur)) * (1 + (0.02 if ultimo else 0.006) * np.sin(2 * np.pi * 5.5 * t))
        fase = 2 * np.pi * np.cumsum(f) / SR
        y = sum(np.sin(k * fase) / k ** 1.15 for k in range(1, 9))
        aberto = 0.5 + 0.5 * np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 0.6  # o "uá": abre e fecha
        env = np.minimum(1, t / 0.04) * np.minimum(1, (dur - t) / (0.5 if ultimo else 0.09))
        partes += [(y * aberto * env).astype(np.float32), np.zeros(int(0.05 * SR), np.float32)]
    x = np.concatenate(partes)
    return 0.5 * x / np.abs(x).max()


def claquete():
    """PÁ! A claquete batendo (madeira seca), antes da pergunta do fim. Pedido da dona, 16/12/2026."""
    rng = np.random.default_rng(3)
    n = int(0.28 * SR)
    t = np.arange(n) / SR
    y = rng.standard_normal(n) * np.exp(-t * 70) + 0.8 * np.sin(2 * np.pi * 950 * t) * np.exp(-t * 55) + 0.5 * np.sin(2 * np.pi * 420 * t) * np.exp(-t * 40)
    return (0.6 * y / np.abs(y).max()).astype(np.float32)


def musiquinha(n):
    """A trilha de fofoca do canal (a mesma dos episódios), baixinha, por baixo do convite do fim."""
    import gibilandia_ep01_episodio as e1
    m = e1.musica_fofoca(n)[:n].astype(np.float32)
    m = 0.14 * m / max(1e-3, np.abs(m).max())
    f = int(0.5 * SR)
    m[:f] *= np.linspace(0, 1, f)
    m[-f:] *= np.linspace(1, 0, f)
    return m


def montar():
    quem_de = {f[0]: f[1] for f in F5.FALAS}
    partes, t, tempos = [], 0, {}

    def poe(nome, x):
        nonlocal t
        tempos[str(nome)] = [round(t / SR, 3), round((t + len(x)) / SR, 3)]
        partes.append(x.astype(np.float32))
        t += len(x)

    for item in ORDEM:
        if isinstance(item, tuple):
            poe(item[0], np.zeros(int(item[1] * SR), np.float32))
        elif item == "miado":
            x = le(e3.MIADO)
            poe("miado", 0.55 * e3.fade(x) / max(1e-3, np.abs(x).max()))
            poe("_", np.zeros(int(GAP * SR), np.float32))
        elif isinstance(item, str):
            s = e3.fade((trombone() if item == "trombone" else claquete() if item == "claquete" else e3.sfx(item)).astype(np.float32), 25)
            if item == "vinheta":
                s = s / max(1e-3, np.abs(s).max()) * 0.8
            poe(item, s)
            poe("_", np.zeros(int(0.1 * SR), np.float32))
        else:
            poe(item, fala(item, quem_de[item]))
            poe("_", np.zeros(int(GAP * SR), np.float32))
    tempos.pop("_", None)
    a = np.concatenate(partes)
    # sem música no convite do fim (dona, 16/12/2026: "tá alta demais e não combinou"); fica só a batida da claquete
    a = np.clip(a, -1, 1)
    wav = os.path.join(EP, "audio-ep05.wav")
    with wave.open(wav, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((a * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", wav, "-b:a", "160k", wav[:-4] + ".mp3"], check=True)
    json.dump(tempos, open(os.path.join(EP, "tempos-ep05.json"), "w"), indent=1)
    print(f"áudio do episódio: {len(a) / SR:.1f} s")


if __name__ == "__main__":
    montar()
