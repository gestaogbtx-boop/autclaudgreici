"""Vozes e áudio completo do episódio 4 ("A Festa do Convite Misterioso"). Feito a partir do Ep. 3.

Primeiro o ÁUDIO inteiro do episódio, só som, para a dona aprovar; as cenas são desenhadas depois.
Saída: studio/gibilandia/ep04/vozes/lotes/<lote>.wav, .../falas/fNN.wav
       studio/gibilandia/ep04/audio-ep04.wav e .mp3

Uso: python3 gibilandia_ep04_vozes.py             grava os lotes que faltam e recorta
     python3 gibilandia_ep04_vozes.py --listar
     python3 gibilandia_ep04_vozes.py --regravar richard
     python3 gibilandia_ep04_vozes.py --montar    junta tudo no áudio do episódio
"""
import os
import re
import subprocess
import sys
import wave

import numpy as np

import gibilandia_ep01_vozes as vz

AQUI = os.path.dirname(os.path.abspath(__file__))
EP = os.path.join(AQUI, "..", "gibilandia", "ep04")
vz.ROTEIRO = os.path.join(AQUI, "..", "gibilandia", "ep04-a-festa-do-convite-misterioso.md")
vz.VOZES_DIR = os.path.join(EP, "vozes")
vz.LOTES = os.path.join(vz.VOZES_DIR, "lotes")
vz.FALAS_DIR = os.path.join(vz.VOZES_DIR, "falas")
MIADO = os.path.join(AQUI, "..", "gibilandia", "ep01", "vozes", "falas", "f10.wav")

vz.NOMES.update({"CLARA": "clara", "FRED": "fred", "RICHARD": "richard", "DONA ZULEIDE": "zuleide",
                 "SEU BENÉ": "bene", "KAIQUE": "kaique", "LEILA": "leila", "PADRE JUCA": "padre",
                 "PRISCILA": "priscila", "ENZO": "enzo", "VALENTINA": "valentina", "TODOS": "leo"})
vz.VOZ.update({"fred": "Algieba", "richard": "Charon", "zuleide": "Sulafat", "bene": "Schedar",
               "kaique": "Zubenelgenubi", "leila": "Zephyr", "padre": "Sadaltager",
               "priscila": "Despina", "enzo": "Umbriel", "valentina": "Achernar"})
vz.JEITO.update({
    "richard": "um milionário brasileiro excêntrico, muito satisfeito consigo mesmo, voz grave e pomposa, falando devagar com sotaque chique e afetado",
    "zuleide": "uma senhora brasileira de 75 anos, brava e mandona, reclamando do marido, mas no fundo carinhosa",
    "bene": "um senhor brasileiro de 78 anos, calmo, espertinho e debochado, que provoca a esposa com carinho",
    "kaique": "um adolescente brasileiro gamer de 16 anos, cheio de gíria, empolgado e descolado",
    "leila": "uma cabeleireira brasileira de 40 anos, falante, rápida, animada e meio exibida",
    "padre": "um padre brasileiro de 60 anos, voz calma e bondosa, mas com um tom misterioso de quem sabe segredos",
    "priscila": "uma madame brasileira rica e esnobe de 40 anos, falando arrastado e afetado, simpática por fora e debochada por dentro",
    "enzo": "um adolescente brasileiro rico de 15 anos, entediado, sem nenhuma vontade de falar, voz baixa e desanimada",
    "valentina": "uma adolescente brasileira rica de 14 anos, entediada e seca, falando sem tirar os olhos do celular",
})
vz.GRUPOS = [("dona1", ["dona"]), ("dona2", ["dona"]), ("richard", ["richard"]), ("leo", ["leo"]), ("bia", ["bia"]),
             ("tito", ["tito"]), ("mari", ["mari"]), ("leila", ["leila"]), ("kaique", ["kaique"]),
             ("priscila", ["priscila"]), ("enzo", ["enzo"]), ("valentina", ["valentina"]),
             ("padre", ["padre"]), ("bene", ["bene"]), ("zuleide", ["zuleide"])]
vz.PRONUNCIA = [("Saint-Lumière de Montreux", "Sân Lumiér de Montrrô"), ("wi-fi", "uai-fai"),
                ("old money", "ôld mâni"), ("Richardí", "Ritchardí"), ("look", "luk")]


def falas():
    """Como no Ep. 1. O "TODOS" é gravado pelo Léo, Bia, Mari e Tito, e as vozes se somam."""
    cena, out, juntos = 0, [], []
    for ln in open(vz.ROTEIRO, encoding="utf-8"):
        m = re.match(r"\*\*CENA (\d+)", ln)
        if m:
            cena = int(m.group(1))
        m = re.match(r"\*\*([A-ZÁÉÍÓÚÂÊÔÃÕÇ .]+?):\*\* (.*)", ln.strip())
        if m and m.group(1) in vz.NOMES:
            quem = vz.NOMES[m.group(1)]
            tela = re.sub(r"\*\(.*?\)\*", "", m.group(2)).strip()
            fal = tela.replace('"', "")
            for a, b in vz.PRONUNCIA:
                fal = fal.replace(a, b)
            out.append((len(out) + 1, cena, quem, tela, fal))
            if m.group(1) == "TODOS":
                juntos += [(cena, tela, fal, q) for q in ("bia", "mari", "tito")]
    for cena, tela, fal, q in juntos:  # no fim da lista, para não mudar a numeração
        out.append((len(out) + 1, cena, q, tela, fal))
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


# Só os modelos 2.5: os 3.8 deixaram um chiado de "rádio trocando de estação" nas vozes (Ep. 3, dona, 14/12/2026)
BONS = ["gemini-2.5-flash-preview-tts", "gemini-2.5-pro-preview-tts"]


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
            if not vz.pedido(nome, membros, lista, BONS):
                print("parei: cota do dia acabou. Rode de novo amanhã, ele continua de onde parou.")
                break
        if lista:  # mesmo com uma fala só, recorta: às vezes o modelo lê as instruções antes
            vz.recorta(nome, lista)


# ---------------- o áudio do episódio inteiro ----------------

SR = 44100
VEL = 1.3  # mesma velocidade do Ep. 1
GAP = 0.15


def carrega(cam, vel=VEL):
    filtro = (f"atempo={vel}," if vel != 1 else "") + "highpass=f=70,afftdn=nr=12:nf=-45:tn=1,lowpass=f=9000"
    r = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", cam, "-filter:a", filtro,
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
    if tipo == "portao":  # portão de ferro rangendo e batendo
        n = int(0.9 * SR)
        t = np.arange(n) / SR
        f = 900 + 500 * np.sin(2 * np.pi * 1.5 * t)
        ranger = 0.12 * np.sin(2 * np.pi * np.cumsum(f) / SR) * (t < 0.55) * np.sin(np.pi * np.clip(t / 0.55, 0, 1))
        tt = np.clip(t - 0.6, 0, None)
        bate = (t > 0.6) * (0.5 * np.sin(2 * np.pi * 220 * tt) + 0.3 * np.sin(2 * np.pi * 560 * tt)) * np.exp(-tt * 18)
        return (0.6 * bate).astype(np.float32)  # o rangido parecia rádio trocando de estação: saiu
    if tipo == "plim":  # colher na taça, duas vezes
        out = np.zeros(int(1.0 * SR), np.float32)
        for t0 in (0.0, 0.35):
            n = int(0.6 * SR)
            t = np.arange(n) / SR
            s = (np.sin(2 * np.pi * 2093 * t) + 0.4 * np.sin(2 * np.pi * 3520 * t) * np.exp(-t * 10)) * np.exp(-t * 7)
            out[int(t0 * SR):int(t0 * SR) + n] += 0.25 * s
        return out
    import gibilandia_ep01_episodio as e1  # clique, ding, vinheta, sting, carro...
    return e1.efeito(tipo)


def fade(x, ms=15):
    """Entra e sai suave: corte seco no meio do chiado vira estalo (a dona ouviu 'rádio trocando de estação')."""
    n = min(len(x) // 2, int(ms / 1000 * SR))
    if n > 1:
        x = x.copy()
        r = np.linspace(0, 1, n, dtype=np.float32)
        x[:n] *= r
        x[-n:] *= r[::-1]
    return x


def encurta_suave(x, limite=0.4):
    """Igual ao encurta_pausas do Ep. 1, mas cada corte é emendado com fade (sem estalo)."""
    passo = SR // 100
    nq = len(x) // passo
    if nq < 3:
        return x
    rms = np.sqrt(np.mean(x[: nq * passo].reshape(nq, passo) ** 2, axis=1))
    quieto = rms < 0.03 * max(1e-4, rms.max())
    pedacos, i, ult = [], 0, 0
    while i < nq:
        if quieto[i]:
            j = i
            while j < nq and quieto[j]:
                j += 1
            if (j - i) * passo > limite * SR and i > 0 and j < nq:
                meio = int(limite * SR / 2)
                pedacos.append(fade(x[ult: i * passo + meio], 20))
                ult = j * passo - meio
            i = j
        else:
            i += 1
    pedacos.append(fade(x[ult:], 20))
    return np.concatenate(pedacos)


def roteiro_som():
    """O episódio em ordem: falas (número), efeitos (texto) e pausas (segundos)."""
    F = {f[0]: f for f in falas()}
    principais = [n for n, f in F.items() if not any(m < n and F[m][3] == f[3] and F[m][1] == f[1] for m in F)]
    R = [("pausa", 1.0)]  # o 1º segundo é a capa
    cena = 1
    for n in principais:
        c = F[n][1]
        if c != cena:
            if cena == 1:
                R += [("pausa", 0.4), "vinheta", ("pausa", 0.6)]
            else:
                R.append(("pausa", 0.8))
            if c == 3:
                R += ["plim", ("pausa", 0.3)]
            cena = c
        if F[n][3].startswith("Quantos carros"):
            R.insert(len(R) - 0, ("pausa", 0.2))
        R.append(n)
        if F[n][3].startswith("Uma vez."):
            R.append(("pausa", 0.4))
    R += [("pausa", 0.6), "clique", ("pausa", 1.0)]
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
            if item == "carro":  # o motorzinho inteiro tinha 8 s de ronco: fica só a chegada, curtinha
                s = s[: int(2.0 * SR)]
            s = fade(s, 25)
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
            x = fade(encurta_suave(x))
            x = (0.55 if quem == "pipoca" else 0.85) * x / max(1e-3, np.abs(x).max())
            par = [n for n, f in F.items() if n > item and f[3] == F[item][3] and f[1] == F[item][1] and f[2] != quem]
            for p in par:  # TODOS falando juntos
                y = carrega(os.path.join(vz.FALAS_DIR, f"f{p:02d}.wav"))
                on = np.flatnonzero(np.abs(y) > 0.02 * max(1e-3, np.abs(y).max()))
                y = 0.85 * y[on[0]:on[-1]] / max(1e-3, np.abs(y).max())
                z = np.zeros(max(len(x), len(y) + 900), np.float32)
                z[:len(x)] += x
                z[900:900 + len(y)] += y
                x = z
            if par:
                x = 0.85 * x / max(1e-3, np.abs(x).max())
            partes.append(x)
            partes.append(np.zeros(int(GAP * SR), np.float32))
    a = np.concatenate(partes)
    a = np.clip(a, -1, 1)
    wav = os.path.join(EP, "audio-ep04.wav")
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
