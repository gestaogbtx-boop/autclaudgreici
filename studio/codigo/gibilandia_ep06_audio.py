"""Ep. 6 ("O Bilhete") e Ep. 7 ("Gibizeira nº 1"): monta o áudio de cada episódio com as vozes gravadas em 16/12/2026,
na ordem do roteiro aprovado, com a vinheta, o miado do Pipoca, as pausas das cenas sem fala e, no Gibizeira, os efeitos de
show (bateria, trompete, risadas, aplausos e a vinheta do Tito), todos feitos aqui no computador. Não grava voz (não usa cota).

  python gibilandia_ep06_audio.py 6     -> ../gibilandia/ep06/audio-ep06.wav/.mp3 e tempos-ep06.json
  python gibilandia_ep06_audio.py 7     -> ../gibilandia/ep07/audio-ep07.wav/.mp3 e tempos-ep07.json
"""
import json
import os
import subprocess
import sys
import wave

import numpy as np

import gibilandia_ep03_vozes as e3  # efeitos (vinheta, pop, clique), fade e o miado aprovado no Ep. 1
import gibilandia_ep06_falas as F6

SR = 44100
BASE = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "gibilandia"))
V = os.path.join(BASE, "ep06", "vozes")  # as vozes dos dois episódios foram gravadas juntas
PASTA = {"dona": "dona_130", "tito": "tito_v2", "leila": "leila_v2", "richard": "richard_v6", "leo": "leo_v4", "valentina": "valentina_v2"}  # tito_v2: a sessão única regravada com as piadas novas (16/12/2026)
GAP = 0.16
PAUSA_MAX = 0.3
VOL_RISADA = 0.2  # dona, 16/12/2026: risada bem baixinha (era 0.5)
SOBREPOE = 1.0  # segundos do fim da risada que tocam por baixo da fala seguinte

# número = fala; texto = efeito; (nome, segundos) = pausa com nome, para as cenas acharem
ORDEM6 = [
    ("capa", 1.0), 1, "miado", 2, 3, 4, ("antes_vinheta", 0.4), "vinheta", ("depois_vinheta", 0.6),
    ("vitrine", 1.4), 5, 6, ("corte_salao", 0.8), 7, 8, 9, 10, ("quadro_abre", 0.5), 11, ("quadro_fecha", 0.6), 12, 13, 14, 15, ("xicara", 1.0),
    ("corte_mansao", 0.9), 16, 17, 18, 19, 20, 21, ("richard_chega", 1.0), 22, 23, 24, 25, 26, 27, 28, 29, 30, ("richard_sai", 1.2), "pop",
    ("corte_calcada", 0.8), 31, 32, 33,
    ("corte_casa12", 1.0), 34, "miado", 43, ("cuia", 1.3), 35, 36, 37, 38, 39, 40, 41, ("se_olham", 1.1), "clique", ("tela_final", 0.6), 42, ("fim", 1.5),
]
ORDEM7 = [
    ("capa", 1.0), "moto_chega", 101, 102, "bateria_risada",  # sem a vinheta depois da 1ª piada (dona, 16/12/2026: "não ficou legal")
    103, 104, 105, 106, "bateria", 107, 108, 109, "bateria_risada",
    110, 111, ("maos", 1.0), 112, 113, 114, 115, "bateria_risada", 116, 117, "bateria_risada",
    118, 119, 120, "trompete_risada",
    121, 122, 123, "bateria", 124, 125, 126, "bateria",  # sem risada na da Leila e na da Dona Vilma (dona, 16/12/2026: em todas fica repetitivo)
    133, 134, 135, "bateria", 127, 128, 129, "bateria_risada", ("richard_acena", 1.0),
    130, 131, 132, ("sai", 0.3), "vinheta_tito_aplauso", ("dona_caderninho", 1.6), ("fim", 1.0),
]


def le(cam):
    r = subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", cam, "-ar", str(SR), "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).copy()


TROCA = {113: "leo_v5c"}  # dona, 18/12/2026: o Léo dizia "caipilá"; tomada c regravada no Live e aprovada ("esse")


def fala(n, quem):
    x = le(os.path.join(V, TROCA.get(n, PASTA.get(quem, quem)), f"f{n:02d}.wav"))
    on = np.flatnonzero(np.abs(x) > 0.02 * max(1e-3, np.abs(x).max()))
    x = e3.fade(x[max(0, on[0] - int(0.03 * SR)): on[-1] + int(0.1 * SR)])
    return 0.85 * x / max(1e-3, np.abs(x).max())


# ---------- efeitos de show (Gibizeira) ----------
def _norm(x, v):
    return (v * x / max(1e-6, np.abs(x).max())).astype(np.float32)


def _caixa(dur=0.16, seed=1):
    rng = np.random.default_rng(seed)
    t = np.arange(int(dur * SR)) / SR
    return rng.standard_normal(len(t)) * np.exp(-t * 34) + 0.6 * np.sin(2 * np.pi * 190 * t) * np.exp(-t * 26)


def _bumbo(dur=0.22):
    t = np.arange(int(dur * SR)) / SR
    return np.sin(2 * np.pi * (110 * np.exp(-t * 22) + 52) * t) * np.exp(-t * 14)


def _prato(dur=1.1, seed=2):
    rng = np.random.default_rng(seed)
    t = np.arange(int(dur * SR)) / SR
    y = rng.standard_normal(len(t))
    y = np.diff(y, prepend=0)  # tira o grave: fica o chiado do prato
    y += 0.25 * sum(np.sin(2 * np.pi * f * t) for f in (3170, 4210, 5330, 6710, 8140))
    return y * np.exp(-t * 4.2)


def _mix(dur, *pecas):
    a = np.zeros(int(dur * SR), np.float32)
    for t0, x, v in pecas:
        i = int(t0 * SR)
        x = x[:len(a) - i]
        a[i:i + len(x)] += v * x / max(1e-6, np.abs(x).max())
    return a


def bateria():
    """Ba-dum-tss: caixa, bumbo e prato, o fecho de piada de todo show de stand-up."""
    return _norm(_mix(1.35, (0.0, _caixa(), 0.9), (0.16, _bumbo(), 1.0), (0.34, _prato(), 0.7), (0.34, _caixa(0.1, 5), 0.5)), 0.55)


def _nota(f0, dur, vib=0.006):
    t = np.arange(int(dur * SR)) / SR
    f = f0 * (1 + vib * np.sin(2 * np.pi * 5.5 * t) * np.minimum(1, t / 0.25))
    fase = 2 * np.pi * np.cumsum(f) / SR
    brilho = 0.75 + 0.25 * np.minimum(1, t / 0.05)
    y = sum(np.sin(k * fase) * brilho ** k / k ** 0.85 for k in range(1, 11))
    return y * np.minimum(1, t / 0.025) * np.minimum(1, (dur - t) / 0.06)


def trompete(notas):
    return np.concatenate([np.concatenate([_nota(f, d), np.zeros(int(0.03 * SR))]) for f, d in notas])


def tada():
    """Ta-dááá no trompete, para a resposta da Dona Gibi."""
    return _norm(trompete(((523, 0.13), (784, 0.75))), 0.42)


def vinheta_tito():
    """A vinheta do Gibizeira: rufo de caixa, fanfarra de trompete e prato."""
    rufo = np.concatenate([np.concatenate([_caixa(0.07, k), np.zeros(int(0.012 * SR))]) * (0.4 + 0.6 * k / 9) for k in range(10)])
    fanf = trompete(((392, 0.14), (392, 0.14), (523, 0.14), (659, 0.2), (523, 0.12), (784, 0.9)))
    d = 0.8 + len(fanf) / SR + 0.9
    return _norm(_mix(d, (0.0, rufo, 0.6), (0.8, fanf, 0.75), (0.8, _bumbo(), 0.9), (0.8 + len(fanf) / SR - 0.9, _prato(1.6, 9), 0.6),
                      (0.8 + len(fanf) / SR - 0.9, _bumbo(), 0.9)), 0.6)


def risada(dur=1.9, gente=16, seed=4):
    """Plateia rindo: várias vozes, cada uma com o seu 'ha ha ha' (tom, ritmo e começo diferentes)."""
    rng = np.random.default_rng(seed)
    a = np.zeros(int(dur * SR), np.float32)
    for _ in range(gente):
        f0 = rng.uniform(140, 330)
        passo = rng.uniform(0.15, 0.21)
        t0 = rng.uniform(0, 0.35)
        nh = rng.integers(5, 9)
        for k in range(nh):
            d = passo * 0.62
            t = np.arange(int(d * SR)) / SR
            f = f0 * (1.12 - 0.05 * k) * (1 - 0.25 * t / d)
            fase = 2 * np.pi * np.cumsum(f) / SR
            h = np.arange(1, 22)
            fr = np.outer(h, f)
            peso = np.exp(-((fr - 760) / 260) ** 2) + 0.7 * np.exp(-((fr - 1180) / 300) ** 2) + 0.12
            y = (np.sin(np.outer(h, fase)) * peso).sum(0) + 0.35 * rng.standard_normal(len(t)) * 2
            y *= np.sin(np.pi * t / d) ** 0.7 * (0.92 ** k)
            i = int((t0 + k * passo) * SR)
            y = y[:max(0, len(a) - i)]
            if not len(y):
                continue
            a[i:i + len(y)] += (rng.uniform(0.5, 1.0) * y / max(1e-6, np.abs(y).max())).astype(np.float32)
    f = int(0.5 * SR)
    a[-f:] *= np.linspace(1, 0, f)
    return _norm(a, 0.4)


def aplauso(dur=2.6, gente=40, seed=6):
    rng = np.random.default_rng(seed)
    a = np.zeros(int(dur * SR), np.float32)
    tp = np.arange(int(0.03 * SR)) / SR
    for _ in range(gente):
        passo = rng.uniform(0.16, 0.26)
        cor = rng.uniform(900, 2400)
        t0 = rng.uniform(0, 0.3)
        while t0 < dur - 0.05:
            y = rng.standard_normal(len(tp)) * np.exp(-tp * 160) * (0.6 + 0.4 * np.sin(2 * np.pi * cor * tp))
            i = int(t0 * SR)
            y = y[:len(a) - i]
            a[i:i + len(y)] += rng.uniform(0.4, 1.0) * y
            t0 += passo * rng.uniform(0.9, 1.1)
    f0, f1 = int(0.15 * SR), int(0.9 * SR)
    a[:f0] *= np.linspace(0, 1, f0)
    a[-f1:] *= np.linspace(1, 0, f1)
    return _norm(a, 0.4)


def musica_entrada(dur):
    """A musiquinha de entrada do Tito (pedido da dona, 16/12/2026): batida animada de bumbo, caixa e chimbal,
    baixo saltitante e um riff de trompete, terminando numa batida de prato."""
    bpm = 126
    b = 60 / bpm
    pecas = []
    nb = int((dur - 1.0) / b)
    chim = _prato(0.06, 3)
    baixo_notas = [98, 98, 123.5, 147, 98, 98, 147, 123.5]  # sol, si, ré
    for i in range(nb):
        t0 = i * b
        pecas.append((t0, _bumbo() if i % 2 == 0 else _caixa(0.14, i), 0.8 if i % 2 == 0 else 0.55))
        pecas += [(t0, chim, 0.18), (t0 + b / 2, chim, 0.25)]
        for j, oit in enumerate((0, b / 2)):
            f = baixo_notas[(2 * i + j) % 8]
            tt = np.arange(int(0.2 * SR)) / SR
            pecas.append((t0 + oit, (np.sin(2 * np.pi * f * tt) + 0.4 * np.sin(4 * np.pi * f * tt)) * np.exp(-tt * 9), 0.5))
    riff = [(392, 0.5), (494, 0.5), (587, 1.0), (523, 0.5), (494, 0.5), (392, 1.0)]  # em tempos
    t0, volta = 0.0, 0
    while t0 + 4 * b < nb * b:
        tr = t0
        for f, d in riff:
            pecas.append((tr, _nota(f * (1 if volta % 2 == 0 else 1.122), d * b * 0.9), 0.38))
            tr += d * b
        t0, volta = tr, volta + 1
    fim = nb * b
    pecas += [(fim, _bumbo(), 0.9), (fim, _prato(0.95, 8), 0.6), (fim, _nota(784, 0.5), 0.45)]
    return _mix(dur, *pecas)


def musica_passeio(dur):
    """Musiquinha leve para a Dona andando e pensando (dona, 17/12/2026): notas curtinhas saltitantes, um baixo
    andando e um chimbal bem de leve, em 104 batidas por minuto."""
    b = 60 / 104
    pecas = []
    mel = [523, 659, 784, 659, 587, 698, 880, 698, 523, 659, 784, 1047, 988, 784, 659, 587]  # dó maior, sobe e desce
    bx = [131, 196, 147, 196, 131, 196, 175, 196]
    chim = _prato(0.05, 5)
    n = int(dur / (b / 2))
    for i in range(n):
        t0 = i * b / 2
        f = mel[i % 16]
        tt = np.arange(int(0.22 * SR)) / SR
        nota = (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(4 * np.pi * f * tt)) * np.exp(-tt * 14)
        if i % 8 != 7:
            pecas.append((t0, nota, 0.5))
        if i % 2 == 0:
            fb = bx[(i // 2) % 8]
            tb = np.arange(int(0.3 * SR)) / SR
            pecas.append((t0, np.sin(2 * np.pi * fb * tb) * np.exp(-tb * 7), 0.55))
        else:
            pecas.append((t0, chim, 0.12))
    return _mix(dur, *pecas)


def _fundo_musical(a, x, t0, vol, sobe=0.4, desce=0.8):
    """Põe a música x por baixo do áudio a, a partir de t0 (s), entrando e saindo devagar."""
    x = x.astype(np.float32).copy()
    x *= vol / max(1e-3, np.abs(x).max())
    ns, nd = int(sobe * SR), int(desce * SR)
    x[:ns] *= np.linspace(0, 1, ns)
    x[-nd:] *= np.linspace(1, 0, nd)
    i = int(t0 * SR)
    x = x[:len(a) - i]
    a[i:i + len(x)] += x


def moto_chega():
    """O Tito entra no palco de moto (ideia da dona, 16/12/2026): o motor vem chegando, dá duas aceleradas, freia,
    desliga, o descanso bate no chão e a plateia aplaude."""
    rng = np.random.default_rng(12)
    dur = 4.2
    n = int(dur * SR)
    t = np.arange(n) / SR
    # giro do motor (explosões por segundo): chega, duas aceleradas (vrum, vrum), cai e apaga
    giro = 34 + 16 * np.exp(-((t - 1.9) / 0.16) ** 2) + 20 * np.exp(-((t - 2.5) / 0.18) ** 2) - 12 * np.clip((t - 3.0) / 0.9, 0, 1)
    fase = 2 * np.pi * np.cumsum(giro) / SR
    pulso = np.maximum(0, np.sin(fase)) ** 6  # cada explosão do motor
    corpo = sum(np.sin(k * fase + k) / k for k in range(1, 7))
    ronco = pulso * (0.7 + 0.5 * rng.standard_normal(n)) + 0.45 * corpo
    ronco = np.convolve(ronco, np.ones(18) / 18, "same")  # abafa o chiado: fica o ronco grave
    vol = np.clip(t / 1.6, 0.08, 1) ** 1.5 * np.clip((3.9 - t) / 0.35, 0, 1)
    motor = ronco * vol
    tf = np.arange(int(0.35 * SR)) / SR  # freada: um guincho curto
    freio = np.sin(2 * np.pi * (1500 - 500 * tf / 0.35) * tf) * np.sin(np.pi * tf / 0.35) ** 2
    td = np.arange(int(0.12 * SR)) / SR  # o descanso batendo no chão
    descanso = rng.standard_normal(len(td)) * np.exp(-td * 60) + np.sin(2 * np.pi * 320 * td) * np.exp(-td * 45)
    return _mix(7.0, (0.0, motor, 0.6), (3.05, freio, 0.12), (4.1, descanso, 0.4), (0.0, musica_entrada(7.0), 0.5))


RISADA_VIDIQ = os.path.join(BASE, "efeitos", "vidiq", "reaction-crowd-laughter-01.wav")  # 4,7 s, baixada em 16/12/2026


# dona, 18/12/2026: as risadas de plateia geradas no ElevenLabs ("agora sim"), junto com a do vidIQ; uma diferente em cada piada
RISADAS = [os.path.join(BASE, "ep07", "efeitos", "risadas", "eleven", f"eleven-{i}.mp3") for i in (1, 2, 3, 4)] + [RISADA_VIDIQ]


def plateia(dur, k):
    """Um trecho de risada de plateia gravada; cada piada pega uma risada diferente, para não soar repetida."""
    x = le(RISADAS[(k - 1) % len(RISADAS)])
    n = min(int(dur * SR), len(x))
    i = 0 if len(x) - n < SR // 10 else int(((k * 0.37) % 1.0) * (len(x) - n) * 0.3)
    y = x[i:i + n].copy()
    f0, f1 = int(0.08 * SR), int(0.7 * SR)
    y[:f0] *= np.linspace(0, 1, f0)
    y[-f1:] *= np.linspace(1, 0, f1) ** 1.5
    return y / max(1e-6, np.abs(y).max())


def efeito(nome, k):
    if nome == "moto_chega":
        return moto_chega()
    if nome == "bateria":
        return bateria()
    # dona, 16/12/2026: a risada feita no computador "não ficou bom" no fim das piadas; no lugar entram palmas curtas
    # (o mesmo aplauso do começo, que ela aprovou). A função risada() fica guardada, sem uso.
    # dona, 16/12/2026 (2): as palmas feitas no computador "parecem plástico ou papel"; a batida no prato ficou legal.
    # Enquanto não entra uma gravação de plateia de verdade, fica só o instrumento. aplauso() e risada() ficam sem uso.
    # dona, 16/12/2026 (3): risada de plateia de verdade, da biblioteca do vidIQ, com o sim dela ("dá pra fazer isso vidIQ").
    if nome == "risada":
        return plateia(1.5, k)
    if nome == "bateria_risada":
        return _mix(2.4, (0.0, bateria(), 0.55), (0.4, plateia(2.0, k), VOL_RISADA))
    if nome == "trompete_risada":
        return _mix(2.6, (0.0, tada(), 0.42), (0.6, plateia(2.0, k + 3), VOL_RISADA))
    if nome == "aplauso_curto":
        return aplauso(2.0, seed=3)
    if nome == "vinheta_tito":
        return vinheta_tito()
    if nome == "vinheta_tito_aplauso":
        v = vinheta_tito()
        return _mix(len(v) / SR + 2.4, (0.0, v, 0.6))
    s = e3.sfx(nome).astype(np.float32)
    return s / max(1e-3, np.abs(s).max()) * 0.8 if nome == "vinheta" else s


def apara(x, sobra=0.12):
    """Tira o silêncio do começo e do fim de um efeito (o miado e a vinheta tinham quase 1 s de sobra)."""
    on = np.flatnonzero(np.abs(x) > 0.02 * max(1e-3, np.abs(x).max()))
    return x[max(0, on[0] - int(0.02 * SR)): on[-1] + int(sobra * SR)]


def montar(ep):
    ordem = ORDEM6 if ep == 6 else ORDEM7
    quem_de = {f[0]: f[1] for f in F6.FALAS}
    partes, t, tempos, conta, por_cima = [], 0, {}, {}, []

    def poe(nome, x):
        nonlocal t
        tempos[str(nome)] = [round(t / SR, 3), round((t + len(x)) / SR, 3)]
        partes.append(x.astype(np.float32))
        t += len(x)

    antes = None
    for item in ordem:
        pausa_seguida, antes = isinstance(antes, tuple) and isinstance(item, tuple), item
        if pausa_seguida:  # duas pausas em sequência contam como uma só
            poe(item[0], np.zeros(int(0.02 * SR), np.float32))
        elif isinstance(item, tuple):
            # dona, 16/12/2026: os silêncios bem menores (quase nada, sem grudar as falas); só a capa do 1º segundo fica inteira
            poe(item[0], np.zeros(int((item[1] if item[0] == "capa" else min(item[1], PAUSA_MAX)) * SR), np.float32))
        elif item == "miado":
            x = le(e3.MIADO)
            conta[item] = conta.get(item, 0) + 1
            poe(f"miado_{conta[item]}", 0.55 * e3.fade(apara(x)) / max(1e-3, np.abs(x).max()))
            poe("_", np.zeros(int(GAP * SR), np.float32))
        elif isinstance(item, str):
            conta[item] = conta.get(item, 0) + 1
            x = e3.fade(apara(efeito(item, conta[item]).astype(np.float32)), 25)
            if "risada" in item:  # dona, 16/12/2026: risada mais curta, e o Tito já fala enquanto a plateia ainda ri
                corte = max(int(0.5 * SR), len(x) - int(SOBREPOE * SR))
                por_cima.append((t + corte, x[corte:]))
                x = x[:corte]
                poe(f"{item}_{conta[item]}" if ep == 7 else item, x)
                continue
            poe(f"{item}_{conta[item]}" if ep == 7 else item, x)
            poe("_", np.zeros(int(0.1 * SR), np.float32))
        else:
            poe(item, fala(item, quem_de[item]))
            poe("_", np.zeros(int(GAP * SR), np.float32))
    tempos.pop("_", None)
    a = np.concatenate(partes)
    for i, x in por_cima:  # o fim de cada risada toca por baixo da fala seguinte
        x = x[:len(a) - i]
        a[i:i + len(x)] += x
    if ep == 6:  # dona, 17/12/2026: musiquinha enquanto ela anda pensando, e no fim uma prévia da música de abertura do Gibizeira
        t0, t1 = tempos["corte_calcada"][0], tempos["corte_casa12"][1]
        _fundo_musical(a, musica_passeio(t1 - t0), t0, 0.13)
        sobra = 1.6  # o fim da música (a batida de prato) passa um pouco da última fala
        a = np.concatenate([a, np.zeros(int(sobra * SR), np.float32)])
        t0 = tempos["tela_final"][0]
        _fundo_musical(a, musica_entrada(len(a) / SR - t0), t0, 0.2, sobe=0.3, desce=0.1)
        tempos["fim"][1] = round(len(a) / SR, 3)
    a = np.clip(a, -1, 1)
    pasta = os.path.join(BASE, f"ep{ep:02d}")
    os.makedirs(pasta, exist_ok=True)
    wav = os.path.join(pasta, f"audio-ep{ep:02d}.wav")
    with wave.open(wav, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((a * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", wav, "-b:a", "160k", wav[:-4] + ".mp3"], check=True)
    json.dump(tempos, open(os.path.join(pasta, f"tempos-ep{ep:02d}.json"), "w"), indent=1)
    print(f"áudio do Ep. {ep}: {len(a) / SR:.1f} s")


if __name__ == "__main__":
    for e in sys.argv[1:] or ["6", "7"]:
        montar(int(e))
