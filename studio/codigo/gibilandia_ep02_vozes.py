"""Vozes e áudio completo do episódio 2 ("O escândalo do Sr. Valdemar").

Jeito novo de trabalhar (pedido da dona): primeiro o ÁUDIO inteiro do episódio, só som,
para ela aprovar; as cenas só são desenhadas depois.

Usa as mesmas funções do Ep. 1 (gibilandia_ep01_vozes): um pedido por personagem, recortado nas pausas.
Saída: studio/gibilandia/ep02/vozes/lotes/<lote>.wav, .../falas/fNN.wav
       studio/gibilandia/ep02/audio-ep02.wav e .mp3 (o episódio inteiro, só áudio)

Uso: python3 gibilandia_ep02_vozes.py             grava os lotes que faltam e recorta
     python3 gibilandia_ep02_vozes.py --listar
     python3 gibilandia_ep02_vozes.py --regravar fred richard
     python3 gibilandia_ep02_vozes.py --montar    junta tudo no áudio do episódio
"""
import os
import re
import subprocess
import sys
import wave

import numpy as np

import gibilandia_ep01_vozes as vz

AQUI = os.path.dirname(os.path.abspath(__file__))
EP = os.path.join(AQUI, "..", "gibilandia", "ep02")
vz.ROTEIRO = os.path.join(AQUI, "..", "gibilandia", "ep02-o-escandalo-do-sr-valdemar.md")
vz.VOZES_DIR = os.path.join(EP, "vozes")
vz.LOTES = os.path.join(vz.VOZES_DIR, "lotes")
vz.FALAS_DIR = os.path.join(vz.VOZES_DIR, "falas")
MIADO = os.path.join(AQUI, "..", "gibilandia", "ep01", "vozes", "falas", "f10.wav")  # o miado aprovado no Ep. 1

vz.NOMES.update({"CLARA": "clara", "FRED": "fred", "RICHARD": "richard"})
vz.VOZ.update({"fred": "Algieba", "richard": "Charon"})
vz.JEITO.update({
    "fred": "um agiota brasileiro malandro e simpático demais, voz macia e arrastada, sorrindo enquanto fala, educado mas ameaçador por baixo",
    "richard": "um homem brasileiro rico e muito satisfeito consigo mesmo, voz grave e pomposa, lendo um convite chique com orgulho",
})
vz.GRUPOS = [("dona1", ["dona"]), ("dona2", ["dona"]), ("leo", ["leo"]), ("bia", ["bia"]), ("orlando", ["orlando"]),
             ("fred", ["fred"]), ("mari", ["mari"]), ("tito", ["tito"]), ("clara", ["clara"]), ("richard", ["richard"])]
vz.PRONUNCIA = [("Mmmhm-mm", "Mmmm-hmm"), ("Psiu!", "Psiu!")]


def falas():
    """Como no Ep. 1, mais a leitura do convite do Richard (que está em citação, com > no começo)."""
    cena, out, conv, juntos = 0, [], [], []
    for ln in open(vz.ROTEIRO, encoding="utf-8"):
        m = re.match(r"\*\*CENA (\d+)", ln)
        if m:
            cena = int(m.group(1))
        if ln.startswith(">"):
            t = ln[1:].strip().strip('"').replace("**", "")
            conv.append(t.strip('"'))
            if t == "Richard":
                tela = " ".join(conv[:-1]).strip('"') + " Richard."
                out.append((len(out) + 1, cena, "richard", tela, tela))
            continue
        m = re.match(r"\*\*([A-ZÁÉÍÓÚÂÊÔÃÕÇ .]+?)( \(fora de cena\))?:\*\* (.*)", ln.strip())
        if m and m.group(1) in vz.NOMES:
            quem = vz.NOMES[m.group(1)]
            tela = re.sub(r"\*\(.*?\)\*", "", m.group(3)).strip()
            fal = tela.replace('"', "")
            for a, b in vz.PRONUNCIA:
                fal = fal.replace(a, b)
            out.append((len(out) + 1, cena, quem, tela, fal))
            if m.group(1) == "LÉO E BIA":  # os dois juntos: a Bia grava também e as vozes se somam
                juntos.append((cena, tela, fal))
    for cena, tela, fal in juntos:  # no fim da lista, para não mudar a numeração
        out.append((len(out) + 1, cena, "bia", tela, fal))
    return out


vz.falas = falas


def so_uma(nome, f):
    """Lote de uma fala só: não precisa recortar, só tirar o silêncio das pontas."""
    with wave.open(os.path.join(vz.LOTES, nome + ".wav")) as w:
        sr = w.getframerate()
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    x = x / max(1e-6, np.abs(x).max()) * 0.9
    on = np.where(np.abs(x) > 0.02)[0]
    y = x[max(0, on[0] - int(0.05 * sr)):on[-1] + int(0.12 * sr)]
    with wave.open(os.path.join(vz.FALAS_DIR, f"f{f[0]:02d}.wav"), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes())
    print(f"  f{f[0]:02d} {f[2]:8s} {len(y) / sr:5.1f} s  {f[3][:60]}")


def grava(nomes=None, regravar=False):
    todas = falas()
    os.makedirs(vz.LOTES, exist_ok=True)
    os.makedirs(vz.FALAS_DIR, exist_ok=True)
    for nome, membros in vz.GRUPOS:
        if nomes and nome not in nomes:
            continue
        lista = [f for f in todas if vz.lote_de(f, todas) == nome]
        cam = os.path.join(vz.LOTES, nome + ".wav")
        if regravar:
            for ext in (".wav", ".tempos.json"):
                if os.path.exists(os.path.join(vz.LOTES, nome + ext)):
                    os.remove(os.path.join(vz.LOTES, nome + ext))
        if not os.path.exists(cam):
            if not vz.pedido(nome, membros, lista):
                print("parei: cota do dia acabou. Rode de novo amanhã, ele continua de onde parou.")
                break
        if len(lista) == 1:
            so_uma(nome, lista[0])
        else:
            vz.recorta(nome, lista)


# ---------------- o áudio do episódio inteiro ----------------

SR = 44100
VEL = 1.3  # mesma velocidade do Ep. 1
GAP = 0.15


def carrega(cam, vel=VEL):
    r = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", cam, "-filter:a", f"atempo={vel}" if vel != 1 else "anull",
                        "-ar", str(SR), "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).copy()


def sfx(tipo):
    rng = np.random.default_rng(7)
    if tipo == "bate-porta":  # PÁ! porta batendo com força
        n = int(0.7 * SR)
        t = np.arange(n) / SR
        baque = np.sin(2 * np.pi * 70 * t) * np.exp(-t * 14) + 0.6 * np.sin(2 * np.pi * 140 * t) * np.exp(-t * 22)
        estalo = rng.standard_normal(n) * np.exp(-t * 60)
        return (0.55 * baque + 0.25 * estalo).astype(np.float32)
    if tipo == "toc":  # TOC TOC TOC na madeira
        out = np.zeros(int(1.0 * SR), np.float32)
        for t0 in (0.0, 0.22, 0.44):
            n = int(0.18 * SR)
            t = np.arange(n) / SR
            s = (np.sin(2 * np.pi * 180 * t) + 0.5 * np.sin(2 * np.pi * 420 * t)) * np.exp(-t * 45)
            s += 0.3 * rng.standard_normal(n) * np.exp(-t * 120)
            out[int(t0 * SR):int(t0 * SR) + n] += 0.5 * s
        return out
    if tipo == "ding-dong":  # campainha
        out = np.zeros(int(1.8 * SR), np.float32)
        for f, t0 in ((659.3, 0.0), (523.3, 0.45)):
            n = int(1.3 * SR)
            t = np.arange(n) / SR
            s = (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * 2.76 * f * t) * np.exp(-t * 6)) * np.exp(-t * 3)
            i0 = int(t0 * SR)
            out[i0:i0 + n] += 0.22 * s
        return out
    if tipo == "papel":  # envelope abrindo (shhrrk)
        n = int(0.5 * SR)
        t = np.arange(n) / SR
        s = rng.standard_normal(n)
        s = s - np.convolve(s, np.ones(8) / 8, mode="same")
        return (0.12 * s * np.sin(np.pi * t / 0.5) ** 0.5).astype(np.float32)
    if tipo == "cortina":  # cortina correndo
        n = int(0.6 * SR)
        t = np.arange(n) / SR
        s = np.convolve(rng.standard_normal(n), np.ones(20) / 20, mode="same")
        return (0.25 * s * np.sin(np.pi * t / 0.6)).astype(np.float32)
    import gibilandia_ep01_episodio as e1  # clique, ding, vinheta, sting, carro...
    return e1.efeito(tipo)


def roteiro_som():
    """O episódio em ordem: falas (número), efeitos (texto) e pausas (segundos)."""
    F = {f[0]: f for f in falas()}
    num = {}
    for n, f in F.items():  # acha a fala pelo começo do texto
        num[f[3][:25]] = n

    def fala(inicio):
        for k, n in num.items():
            if k.startswith(inicio[:25]) or inicio.startswith(k):
                return n
        raise SystemExit("não achei a fala: " + inicio)

    R = []
    add = R.append
    # ABERTURA
    add(("pausa", 1.0))  # o 1º segundo é a capa
    add(fala("Ontem a Lurdes caiu"))
    add(("pausa", 0.5))
    add(fala("Eu sei. Mas vamos"))
    add(("pausa", 0.4))
    add("vinheta")
    add(("pausa", 0.6))
    # PARTE 1
    add(fala("Lurdes... trinta anos"))
    add(fala("Seu Orlando... eu vim"))
    add(fala("Esse aí é um criminoso"))
    add(fala("Mrau"))
    add(fala("Eu trouxe terra"))
    add(("pausa", 0.4))
    add(fala("...Adubo de loja"))
    add("bate-porta")
    add(("pausa", 0.5))
    add(fala("Ele aceitou, né?"))
    add(("pausa", 0.9))
    add(fala("Dona Gibi! Oi, a senhora"))
    add(fala("Tudo, e contigo, Léo?"))
    add(fala("Não liga pro Orlando"))
    add(fala("Dona Gibi... e o Seu Valdemar"))
    add(fala("O Valdemar..."))
    add(("pausa", 0.6))
    add(fala("Não. Aqui não"))
    add("vush")  # o Fred aparece de ponta-cabeça e some
    add(("pausa", 0.3))
    add(fala("Já marquei com a Bia"))
    add(("pausa", 1.0))
    # PARTE 2
    add(fala("E então, Dona Gibi?"))
    add("cortina")
    add(fala("Tá. O Seu Valdemar devia"))
    add(fala("Pra quem?"))
    add(fala("Pra um agiota"))
    add(fala("E ele fugiu?"))
    add(fala("Fugiu. Deixou o feijão"))
    add(fala("E a senhora sabe onde"))
    add(fala("Sei."))
    add(fala("Onde?!"))
    add(fala("Essa fofoca... eu não conto"))
    add(fala("A senhora?! Não contar"))
    add(fala("Se o agiota descobre"))
    add(("pausa", 0.6))
    add(fala("São poucas. Essa é uma"))
    add("vush")  # Fred 2 na janela
    add(("pausa", 0.4))
    add("toc")
    add(("pausa", 0.4))
    add("boing")  # os três dão um pulo
    add(("pausa", 0.4))
    add(fala("E aí, vizinhos!"))
    add(fala("Vocês por acaso viram"))
    add(("pausa", 0.5))
    add(fala("Mmmhm-mm. Nunca ouvi"))
    add(fala("Engraçado... todo mundo"))
    add(fala("Se ele aparecer, me liga"))
    add(("pausa", 0.4))
    add("bate-porta")
    add(("pausa", 1.2))  # silêncio
    add(fala("Ihhh. Chegou o cobrador"))
    add(("pausa", 1.0))
    # PARTE 3
    add("ding-dong")
    add("papel")
    add(fala("Um convite? Pra mim?"))
    add("papel")
    add(fala("Festança?! Já tenho piada"))
    add(fala("Que lindo... Eu adoro"))
    add("vush")  # Fred 3 atrás da cerca
    add(("pausa", 0.8))
    add("sting")
    add(fala("Olá, vizinho!"))
    add(("pausa", 1.0))
    # TELA FINAL
    add("claquete")
    add(("pausa", 0.4))
    add(fala("E você acha que esse foi"))
    add("clique")
    add(("pausa", 1.0))
    return R, F


def montar():
    R, F = roteiro_som()
    import gibilandia_ep01_episodio as e1
    partes = []
    for item in R:
        if isinstance(item, tuple):
            partes.append(np.zeros(int(item[1] * SR), np.float32))
        elif isinstance(item, str):
            s = sfx(item).astype(np.float32)
            if item == "vinheta":
                s = s / max(1e-3, np.abs(s).max()) * 0.8
            partes.append(s)
            partes.append(np.zeros(int(0.1 * SR), np.float32))
        else:
            quem = F[item][2]
            cam = MIADO if quem == "pipoca" else os.path.join(vz.FALAS_DIR, f"f{item:02d}.wav")
            x = carrega(cam, 1 if quem == "pipoca" else VEL)
            on = np.flatnonzero(np.abs(x) > 0.02 * max(1e-3, np.abs(x).max()))
            x = x[max(0, on[0] - int(0.03 * SR)): on[-1] + int(0.1 * SR)]
            x = e1.encurta_pausas(x)
            x = (0.55 if quem == "pipoca" else 0.85) * x / max(1e-3, np.abs(x).max())
            par = [n for n, f in F.items() if n > item and f[3] == F[item][3] and f[2] != quem]
            if par:  # LÉO E BIA falando juntos
                y = carrega(os.path.join(vz.FALAS_DIR, f"f{par[0]:02d}.wav"))
                on = np.flatnonzero(np.abs(y) > 0.02 * max(1e-3, np.abs(y).max()))
                y = 0.85 * y[on[0]:on[-1]] / max(1e-3, np.abs(y).max())
                z = np.zeros(max(len(x), len(y)), np.float32)
                z[:len(x)] += 0.7 * x
                z[:len(y)] += 0.7 * y
                x = z
            partes.append(x)
            partes.append(np.zeros(int(GAP * SR), np.float32))
    a = np.concatenate(partes)
    a = np.clip(a, -1, 1)
    wav = os.path.join(EP, "audio-ep02.wav")
    with wave.open(wav, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((a * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-b:a", "160k", wav[:-4] + ".mp3"], check=True)
    print(f"áudio do episódio: {len(a) / SR:.1f} s -> {wav[:-4]}.mp3")


if __name__ == "__main__":
    if "--listar" in sys.argv:
        todas = falas()
        for f in todas:
            print(f[0], f[1], f[2], "|", f[4], "|", vz.lote_de(f, todas))
    elif "--montar" in sys.argv:
        montar()
    elif "--regravar" in sys.argv:
        grava(sys.argv[sys.argv.index("--regravar") + 1:], regravar=True)
    else:
        grava()
