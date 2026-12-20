"""Gibilândia City, episódio 7 "Gibizeira nº 1": o primeiro show do Tito, animado (1920x1080, 24 fps).

Mesmo motor dos Eps. 4 a 6. O som é ep07/audio-ep07.wav (gibilandia_ep06_audio.py 7, remontado em 18/12/2026 com a voz
nova do Léo); a dona disse que a fala não muda mais, só vão entrar os efeitos. As cenas seguem ep07/tempos-ep07.json.
Dois cenários: o palco (o Tito no microfone) e a plateia vista do palco (os moradores reagindo). Regras da dona: só o
Tito conta piada; os moradores reagem; a Dona Gibi de bobes; personagens sempre se mexendo.

Uso: python3 gibilandia_ep07_episodio.py <saida.mp4> [--ate S] [--de S] [--sem-som] [--quadro SEGUNDO arquivo.png ...]
"""
import json
import math
import os
import subprocess
import sys
from multiprocessing import Process

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402
import gibilandia_ep04_episodio as E4  # noqa: E402
import gibilandia_ep01_episodio as e1  # noqa: E402
import gibilandia_ep01 as ep  # noqa: E402
import gibilandia_ep04_capa as cp4  # noqa: E402
import gibilandia_ep06_falas as F6  # noqa: E402
import gibilandia_ep07_cenas as c7  # noqa: E402
import gibilandia_ep05_cenas as c5  # noqa: E402
import gibilandia_personagens as gp  # noqa: E402
import gibilandia_fundos as gf  # noqa: E402
from gibilandia_ep01_episodio import W, H, FPS, SR, Ator, PlanoFuncao, onomatopeia, cola_pop, ease  # noqa: E402
from gibilandia_ep04_episodio import AtorG, plano, fecha, em  # noqa: E402

TITULO = "Gibizeira nº 1"
AQUI = os.path.dirname(os.path.abspath(__file__))
EP = os.path.join(AQUI, "..", "gibilandia", "ep07")
# A chegada ao teatro (dona, 18/12/2026): depois da capa entram ENTRADA segundos novos (a fachada à noite e o pessoal
# sentando). O áudio aprovado não muda: só ganha esse silêncio depois de CORTE (onde a capa termina no áudio); o
# barulho de gente conversando entra depois, junto com os outros efeitos. Tudo o que vem depois anda ENTRADA segundos.
ENTRADA, CORTE = 7.0, 1.0
AUDIO_ORIG = os.path.join(EP, "audio-ep07.wav")
AUDIO = os.path.join(EP, "audio-ep07-com-entrada.wav")
_TEMPOS = json.load(open(os.path.join(EP, "tempos-ep07.json")))


def _anda_tempo(v):
    if isinstance(v, list):
        return [_anda_tempo(x) for x in v]
    return v + ENTRADA if isinstance(v, (int, float)) and v >= CORTE - 1e-6 else v


_TEMPOS = {k: _anda_tempo(v) for k, v in _TEMPOS.items()}


def _audio_com_entrada():
    if os.path.exists(AUDIO) and os.path.getmtime(AUDIO) >= os.path.getmtime(AUDIO_ORIG):
        return
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", AUDIO_ORIG, "-filter_complex",
                    f"[0]atrim=0:{CORTE},asetpts=N/SR/TB[a];[0]atrim={CORTE},asetpts=N/SR/TB,adelay={int(ENTRADA * 1000)}:all=1[b];"
                    "[a][b]concat=n=2:v=0:a=1[o]", "-map", "[o]", AUDIO], check=True)


_audio_com_entrada()

# dona, 18/12/2026: a musiquinha de fofoca (sem o baixo de corda) bem baixinha no episódio todo, depois da capa.
# O áudio das vozes (AUDIO) fica limpo para a boca dos personagens; a mistura final vai para AUDIO_MIX.
MUSICA = os.path.join(EP, "efeitos", "musica-fundo-ep07-synth1.wav")  # dona, 19/12: só a Synth 1, repetida ("não mistura")
AUDIO_MIX = os.path.join(EP, "audio-ep07-final.wav")
VOL_MUSICA = 0.034  # dona, 19/12: "pode abaixar um pouquinho" (era 0.043)


FX = os.path.join(EP, "efeitos")


def _le(cam):
    r = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", cam, "-ar", str(SR), "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).copy()


def _efeito(cam, dur=None, db=-24.0, ent=0.03, sai=0.6, apara=True):
    x = cam if isinstance(cam, np.ndarray) else _le(cam)
    if apara:
        on = np.flatnonzero(np.abs(x) > 0.03 * max(1e-4, np.abs(x).max()))
        if len(on):
            x = x[max(0, on[0] - int(0.02 * SR)):]
    if dur:
        x = x[:int(dur * SR)]
    x = x.copy()
    rms = np.sqrt(np.mean(x ** 2)) + 1e-9
    x *= 10 ** (db / 20) / rms
    a, b = int(ent * SR), min(len(x), int(sai * SR))
    if a:
        x[:a] *= np.linspace(0, 1, a)
    if b:
        x[-b:] *= np.linspace(1, 0, b)
    return x


def efeitos_ep07():
    """Os efeitos que a dona gerou no ElevenLabs e os do vidIQ (18/12/2026), cada um na hora certa: (início em s, som)."""
    E = os.path.join(FX, "eleven-dona")
    T13 = TOTAL_AUDIO + 1.6
    lista = [
        (CORTE - 0.1, _efeito(os.path.join(E, "rua-1.mp3"), 6.6, -32, ent=0.8, sai=1.8)),  # a rua à noite, antes do burburinho
        (CORTE + 1.6, _efeito(os.path.join(FX, "burburinho-plateia.wav"), 6.2, -30, ent=1.2, sai=1.2, apara=False)),
        (EV["moto_chega_1"][0] + 5.3, _efeito(os.path.join(E, "capacete.mp3"), 0.6, -24, sai=0.2)),  # o capacete no banquinho
        (T[132][1] + 0.05, _efeito(os.path.join(E, "moto-1.mp3"), 3.0, -22, sai=1.2)),  # o Tito sai de moto do palco
        (EV["vinheta_tito_aplauso_1"][0] + 0.6, _efeito(os.path.join(E, "aplauso.mp3"), 4.5, -22, ent=0.3, sai=1.5)),
        (T13 + R_MOTO - 0.3, _efeito(os.path.join(E, "moto-2.mp3"), 3.0, -26, ent=0.4, sai=1.2)),  # a moto passando na rua
        (T_CLIQUE, _efeito(e1.efeito("clique"), None, -24, ent=0, sai=0.01, apara=False)),
        (T_DING, _efeito(e1.efeito("ding"), None, -26, ent=0, sai=0.2, apara=False)),
        (T[136][0], VOZ_FIM * 0.85 / max(1e-3, np.abs(VOZ_FIM).max())),
        (T[137][0], VOZ_INSC * 0.85 / max(1e-3, np.abs(VOZ_INSC).max())),
    ]
    return lista


def mistura_final(total):
    n = int(total * SR)
    a = np.zeros(n, np.float32)
    v = _le(AUDIO)[:n]
    a[:len(v)] += v
    m = _le(MUSICA)
    # dona, 19/12: a música só toca do Tito descer da moto até o fim da última fala dele (não o episódio todo)
    i = int((EV["moto_chega_1"][0] + 4.2) * SR)
    fim = int((T[132][1] + 0.5) * SR)
    m = m[:min(n, fim) - i] * (VOL_MUSICA / max(1e-3, np.abs(m).max()))
    f0, f1 = int(1.5 * SR), int(2.5 * SR)
    m[:f0] *= np.linspace(0, 1, f0)
    m[-f1:] *= np.linspace(1, 0, f1)
    a[i:i + len(m)] += m
    for t0, x in efeitos_ep07():
        j = int(t0 * SR)
        x = x[:max(0, n - j)]
        a[j:j + len(x)] += x
    a = np.clip(a, -1, 1)
    import wave
    with wave.open(AUDIO_MIX, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((a * 32767).astype(np.int16).tobytes())


T = {int(k): v for k, v in _TEMPOS.items() if k.isdigit()}
EV = {k: v for k, v in _TEMPOS.items() if not k.isdigit()}
TOTAL_AUDIO = EV["fim"][1]
CAPA_MODELO, CAPA_COR = "etiqueta", ((236, 96, 40), (250, 160, 80))  # a placa de sempre (a do Ep. 2); fundo laranja (provisório)
TEXTOS = {f[0]: (f[1], f[2]) for f in F6.FALAS if f[0] in T}
S_TITO = 0.95

# dona, 18/12/2026: a fala nova da Dona no encerramento (Gemini TTS, aprovada: "ok"); entra depois da cena da rua
FALA_FIM = os.path.join(EP, "..", "ep06", "vozes", "dona_ep07_fim", "f136.wav")
R_MOTO, R_ESCREVE, DUR_RUA = 0.6, 2.8, 4.6
_r = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", FALA_FIM, "-ar", str(SR), "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True)
VOZ_FIM = np.frombuffer(_r.stdout, np.float32).copy()
T_ENC = TOTAL_AUDIO + 1.6 + DUR_RUA
T[136] = [T_ENC + 0.5, T_ENC + 0.5 + len(VOZ_FIM) / SR]
TEXTOS[136] = ("dona", "Aonde será que ele vai todo sábado à noite? Um dia eu descubro!")
# dona, 18/12/2026: depois, o convite de sempre ("isso"): se inscreve e ativa as notificações
FALA_INSC = os.path.join(EP, "..", "ep06", "vozes", "dona_ep07_inscreve", "f137.wav")
_r = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", FALA_INSC, "-ar", str(SR), "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True)
VOZ_INSC = np.frombuffer(_r.stdout, np.float32).copy()
T[137] = [T[136][1] + 0.35, T[136][1] + 0.35 + len(VOZ_INSC) / SR]
TEXTOS[137] = ("dona", "Se inscreve e ativa as notificações pra não perder o próximo episódio!")
T_CLIQUE = T[137][0] + 0.25 * (T[137][1] - T[137][0])  # no "se inscreve"
T_DING = T[137][0] + 0.55 * (T[137][1] - T[137][0])  # no "notificações"
DUR_ENC = T[137][1] - T_ENC + 1.4

# quando a plateia ri: do começo do efeito até um pouco depois (a risada toca por baixo da fala seguinte)
RISOS = [(v[0] + 0.25, v[1] + 0.9) for k, v in EV.items() if "risada" in k] + [(EV["vinheta_tito_aplauso_1"][0], 1e9)]
BATERIAS = [v[0] for k, v in EV.items() if k.startswith("bateria")]


def rindo(t_abs):
    return any(a <= t_abs < b for a, b in RISOS)


def prepara_vozes():
    r = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", AUDIO, "-ar", str(SR), "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True)
    x = np.frombuffer(r.stdout, np.float32).copy()
    e1.FALAS = {n: (n, 0, q, t, t) for n, (q, t) in TEXTOS.items()}
    e1._VOZ.clear()
    e1._NIVEIS.clear()
    for n in TEXTOS:
        e1._VOZ[n] = {136: VOZ_FIM, 137: VOZ_INSC}.get(n) if n in (136, 137) else x[int(T[n][0] * SR): int(T[n][1] * SR)]


def F(p, n, balao=None):
    antes = T[n][0] - p.t0 - p.t
    assert antes >= -1e-6, (n, antes)
    return p.fala(n, antes=max(0, antes), balao=balao)


def anda(t, vel=9, alt=8):
    return -abs(math.sin(t * vel)) * alt


def entre(t0, t1, mov=None):
    return lambda t: ((mov(t) if mov else (0, 0)) if t0 <= t < t1 else None)


_FUNDOS = {}


def fundo(nome):
    def f():
        if nome not in _FUNDOS:
            _FUNDOS[nome] = getattr(c7, "fundo_" + nome)()
        return _FUNDOS[nome].copy()
    return f


BA_DUM = onomatopeia("BA-DUM-TSS!", 78, cor=(255, 214, 60), angulo=-6)
HAHA = onomatopeia("HAHAHA!", 88, cor=(255, 150, 190), angulo=6)
CLAP = onomatopeia("CLAP! CLAP! CLAP!", 76, cor=(150, 220, 255), angulo=-4)


def pops(p, lista, img_pop, x, y, dur=1.1):
    """Põe o escrito img_pop na tela a cada hora (absoluta) da lista que cai dentro do plano."""
    ts = [em(p, a) for a in lista]
    p.extras.append(lambda img, t: [cola_pop(img, img_pop, t - a, x, y) for a in ts if 0 <= t - a < dur] and None)


# ---------------- o palco ----------------
def cabecas_plateia(p):
    """A primeira fila de costas, escura, no pé da tela: balança quando a plateia ri."""
    xs = list(range(-40, W + 120, 190))

    def f(img, t):
        r = rindo(p.t0 + t)
        lay = Image.new("RGBA", (W, H))
        d = ImageDraw.Draw(lay)
        for k, x in enumerate(xs):
            dy = -abs(math.sin(t * 13 + k)) * 14 if r else 0
            y = H - 40 + dy + (k % 2) * 18
            d.rounded_rectangle([x - 110, y + 30, x + 110, H + 80], 60, fill=(26, 12, 34))
            d.ellipse([x - 62, y - 70, x + 62, y + 50], fill=(26, 12, 34))
        img.alpha_composite(lay)
    p.extras_antes.append(f)


def palco(t0, objetos=True, banco_capacete=lambda t: True, banco_mochila=lambda t: False, moto=lambda t: True, corte="seco"):
    """Um plano no palco. objetos(t) controla o que está no banquinho e se a moto está estacionada."""
    p = plano(t0, fundo("palco"), [], corte=corte)
    p.vinheta = None

    def cenario(img, t):
        c7.lampadas(img, t, rapido=p.vinheta is not None and t >= p.vinheta)
    p.anim = (cenario,)

    def na_frente(img, t):  # do fundo para a frente (dona, 18/12): o Tito, o microfone, o banquinho e a moto
        c7.banquinho(img, capacete_em_cima=banco_capacete(t), mochila=banco_mochila(t))
        if moto(t):
            c7.moto_parada(img)
    p.extras_antes.append(na_frente)
    return p


def tito_mic(p, ini=0.0, fim=1e9):
    a = AtorG("tito", e1.ficha(dict(c7.TITO, pose=("baixo", "baixo"), olhar=0)), c7.X_TITO, chao=c7.CH_PALCO, s=S_TITO)
    a.var = E4.gesto(("baixo", "baixo"), 0, False)
    a.mov = entre(ini, fim)
    p.atores.append(a)
    return a


def pedestal(p):
    p.extras_antes.insert(0, lambda img, t: c7.pedestal(img))


def bt(larg=820, y=150):
    """O balão do Tito no palco, em cima dele (à direita do letreiro)."""
    cx = min(max(c7.X_TITO - 60, 720 + larg / 2), W - larg / 2 - 30)
    return (cx, y, (c7.X_TITO, c7.CH_PALCO - 600 * S_TITO - 30), larg, 38)


# ---------------- a plateia ----------------
def BT_PLATEIA(larg=1000):
    """O balão do Tito quando a câmera está na plateia: a ponta sai pelo alto da tela, para o palco."""
    return (960, 120, (960, -120), larg, 36)


def reage(base_var=None, extra=None):
    """var de quem está na plateia: ri junto com todo mundo; extra(t_abs, fala) põe o que é só dele por cima."""
    def var(t, fala):
        d = {}
        if base_var:
            d.update(base_var(t, fala) or {})
        if rindo(var.p.t0 + t) and fala is None:
            d.update(boca="aberta", sobrancelha=4)
        if extra:
            d.update(extra(var.p.t0 + t, fala) or {})
        return d or None
    return var


def pula(a, p, extra=None):
    """mov de quem está sentado: balança quando ri."""
    def mov(t):
        ta = p.t0 + t
        if extra:
            r = extra(ta)
            if r is not None:
                return r
        return (0, -abs(math.sin(t * 12 + a.x)) * 8) if rindo(ta) else (0, 0)
    return mov


def plateia(t0, quem=("dona", "leo", "bia", "leila", "vilma", "richard"), cfg=None, corte="seco"):
    """Um plano na plateia, com os moradores sentados. cfg[nome] = dict(var=extra(t_abs, fala), mov=extra(t_abs),
    ficha=...) para o que cada um faz de especial nesse plano."""
    cfg = cfg or {}
    p = plano(t0, fundo("plateia"), [], corte=corte)
    fichas = {"leo": c7.LEO, "bia": c7.BIA, "leila": dict(c7.LEILA, pose=("cintura", "cintura")), "vilma": c7.VILMA,
              "richard": dict(c7.RICHARD, pose=("cintura", "baixo"))}
    pos = {"dona": (c7.X_DONA, c7.CH_FRENTE, c7.S_FRENTE), "leo": (c7.X_LEO, c7.CH_FRENTE, c7.S_FRENTE),
           "bia": (c7.X_BIA, c7.CH_FRENTE, c7.S_FRENTE), "richard": (c7.X_RIC, c7.CH_FRENTE, c7.S_FRENTE),
           "leila": (c7.X_LEILA, c7.CH_TRAS, c7.S_TRAS), "vilma": (c7.X_VILMA, c7.CH_TRAS, c7.S_TRAS)}
    atores = {}
    for nome in ("leila", "vilma"):  # a segunda fila primeiro (fica atrás)
        if nome in quem:
            x, ch, s = pos[nome]
            c = cfg.get(nome, {})
            a = AtorG(nome, e1.ficha(dict(c.get("ficha", fichas[nome]), sentado=True, olhar=c.get("olhar", 0))), x, chao=ch, s=s)
            atores[nome] = a
    frente = Ator("_poltronas", sprites=lambda b: _poltronas())
    for nome in ("dona", "leo", "bia", "richard"):
        if nome in quem:
            x, ch, s = pos[nome]
            c = cfg.get(nome, {})
            if nome == "dona":
                a = AtorDona(x, ch, s)
            else:
                a = AtorG(nome, e1.ficha(dict(c.get("ficha", fichas[nome]), sentado=True, olhar=c.get("olhar", 0))), x, chao=ch, s=s)
            atores[nome] = a
    tras = Ator("_bracos_tras", sprites=lambda b: _camada("bt", c7.bracos_tras))
    bracos = Ator("_bracos", sprites=lambda b: _camada("bf", c7.bracos_frente))
    p.atores = ([atores[n] for n in ("leila", "vilma") if n in atores] + [tras, frente]
                + [atores[n] for n in ("dona", "leo", "bia", "richard") if n in atores] + [bracos])
    for nome, a in atores.items():
        c = cfg.get(nome, {})
        v = reage(None, c.get("var"))
        v.p = p
        a.var = v
        a.mov = pula(a, p, c.get("mov"))
    p.quem = atores
    return p


class AtorDona(AtorG):
    """A Dona sentada: os olhos dela são desenhados junto com a cabeça, então cada olhar é uma ficha à parte."""

    def __init__(self, x, chao, s):
        super().__init__("dona", None, x, chao=chao, s=s)
        self.fichas = {o: c7.ficha_dona(objeto=c7.caderno(0.0), olhar=o) for o in (-1, 0, 1)}

    def sprite(self, b):
        ov = self.var(self._t, self._fala) if self.var else None
        self.ficha = self.fichas[(ov or {}).get("olhar", 0)]
        return super().sprite(b)


_POLT = {}


def _camada(chave, desenha):
    """Uma camada fixa da plateia (desenhada uma vez só), recortada no tamanho certo."""
    if chave not in _POLT:
        L = Image.new("RGBA", (W, H))
        desenha(L)
        bb = L.getbbox()
        _POLT[chave] = (L.crop(bb), (bb[0], bb[1]))
    return _POLT[chave]


def _poltronas():
    if "p" not in _POLT:
        L = Image.new("RGBA", (W, H))
        c7.poltronas_frente(L)
        bb = L.getbbox()
        _POLT["p"] = (L.crop(bb), (bb[0], bb[1]))
    return _POLT["p"]


def cabeca_de(nome):
    x, ch, s = {"dona": (c7.X_DONA, c7.CH_FRENTE, c7.S_FRENTE), "leo": (c7.X_LEO, c7.CH_FRENTE, c7.S_FRENTE),
                "bia": (c7.X_BIA, c7.CH_FRENTE, c7.S_FRENTE), "richard": (c7.X_RIC, c7.CH_FRENTE, c7.S_FRENTE)}[nome]
    return (x, ch - (600 - 70) * s - 70)


def escreve(t0, dur=1.6):
    """A Dona anotando no caderninho: a caneta corre as linhas de t0 a t0+dur (horas absolutas)."""
    def f(ta, fala):
        if ta < t0:
            return None
        k = min(0.99, (ta - t0) / dur)
        return {"objeto": c7.caderno(round(k * 12) / 12)}
    return f


def junta(*fs):
    def f(ta, fala):
        d = {}
        for g in fs:
            d.update(g(ta, fala) or {})
        return d
    return f


# ---------------- a chegada ao teatro ----------------
def _roupao_costas(img, X, Y, s):
    """O roupão do Richard visto por trás (dona, 18/12): só o roupão dourado, das costas até perto do chão, e a faixa."""
    ouro = (236, 184, 60)
    gp.peca(img, lambda m: m.polygon([(X(-80), Y(-404)), (X(80), Y(-404)), (X(104), Y(-40)), (X(-104), Y(-40))], fill=255), ouro)
    d = ImageDraw.Draw(img)
    for sx in (-1, 1):  # brilho da seda
        d.line([(X(sx * 56), Y(-370)), (X(sx * 74), Y(-80))], fill=(252, 226, 140), width=max(2, int(6 * s)))
    gp.peca(img, lambda m: m.rounded_rectangle([X(-86), Y(-262), X(86), Y(-236)], int(8 * s), fill=255), (150, 30, 60), ow=4)


def de_costas(ficha):
    """A mesma pessoa vista DE COSTAS (dona, 18/12: entrando pela porta): sem rosto, a cabeça coberta pelo cabelo,
    sem o que fica na frente da roupa (decote, objeto na mão) e com os braços soltos."""
    def f(b):
        d = dict(ficha(b))
        cor = d.get("cor_cabelo", gp.INK)
        careca = d.get("cabelo") == "careca"
        cab = d.pop("cabeca_img", None)

        def cabeca(img, hc, s, cab=cab):
            if cab:  # cabeça própria (a Dona com os bobes): desenha e cobre o rosto com o cabelo DELA (os bobes ficam)
                cab(img, hc, s)
                px = img.getpixel((int(hc[0] - 40 * s), int(hc[1] - 150 * s)))  # o lilás dos cachos dela
                gp.peca(img, lambda m: m.ellipse([hc[0] - 112 * s, hc[1] - 110 * s, hc[0] + 112 * s, hc[1] + 120 * s], fill=255), px[:3], ow=max(2, int(4 * s)))
                gp.peca(img, lambda m: m.ellipse([hc[0] - 112 * s, hc[1] - 150 * s, hc[0] + 112 * s, hc[1] - 60 * s], fill=255), px[:3], ow=0)
                return
            else:
                for sx in (-1, 1):
                    gp.peca(img, lambda m, sx=sx: m.ellipse([hc[0] + sx * 103 * s - 17 * s, hc[1] - 24 * s, hc[0] + sx * 103 * s + 17 * s, hc[1] + 24 * s], fill=255), d["pele"])
                gp.peca(img, lambda m: m.ellipse([hc[0] - 105 * s, hc[1] - 118 * s, hc[0] + 105 * s, hc[1] + 118 * s], fill=255), d["pele"])
                gp.cabelo(img, *hc, s, d.get("cabelo"), cor)
            if not careca:  # a nuca como a da Dona (dona, 18/12): cabeça + penteado numa peça só, da cor do cabelo,
                # com um contorno só por fora (sem círculo nem risco por dentro)
                L = Image.new("RGBA", img.size)
                gp.cabelo_tras(L, *hc, s, d.get("cabelo"), cor)
                if d.get("cabelo") == "volume":  # cabelo SOLTO (Leila): cai pelas costas até os ombros, não é redondo
                    gp.peca(L, lambda m: m.rounded_rectangle([hc[0] - 132 * s, hc[1] - 70 * s, hc[0] + 132 * s, hc[1] + 190 * s], int(95 * s), fill=255), cor)
                gp.peca(L, lambda m: m.ellipse([hc[0] - 105 * s, hc[1] - 118 * s, hc[0] + 105 * s, hc[1] + 118 * s], fill=255), cor)
                gp.cabelo(L, *hc, s, d.get("cabelo"), cor)
                forma = L.split()[3].point(lambda v: 255 if v > 0 else 0)
                gp.peca(img, lambda m: m.bitmap((0, 0), forma, fill=255), cor, ow=max(2, int(gp.OW * s / 0.6)) if hasattr(gp, "OW") else 4)
                if d.get("cabelo") == "volume":  # os fios do cabelo solto
                    dd = ImageDraw.Draw(img)
                    for k in (-60, 0, 60):  # mechas caindo
                        dd.line([(hc[0] + k * s, hc[1] + 30 * s), (hc[0] + k * 1.15 * s, hc[1] + 150 * s)], fill=(200, 150, 40), width=max(2, int(5 * s)))
                    dd.arc([hc[0] - 90 * s, hc[1] - 160 * s, hc[0] + 20 * s, hc[1] - 50 * s], 200, 300, fill=(200, 150, 40), width=max(2, int(5 * s)))
                    dd.arc([hc[0] - 10 * s, hc[1] - 156 * s, hc[0] + 100 * s, hc[1] - 40 * s], 240, 330, fill=(200, 150, 40), width=max(2, int(5 * s)))
        d["cabeca_img"] = lambda img, hc, s: None
        dx = d.get("cabeca_dx", 0)
        d["detalhes_cabeca"] = []
        d["_cabeca_costas"] = lambda img, X, Y, s: cabeca(img, (X(dx), Y(-540)), s)
        tronco = d.get("detalhes_tronco", [])
        frente = d.get("detalhes_frente", [])
        d["detalhes_tronco"] = [_roupao_costas] if gp._roupao in tronco else []
        # de costas só ficam os pés (o chinelo do Richard) e a cabeça por cima de tudo
        d["detalhes_frente"] = [x for x in frente if x is gp._chinelo_pelucia] + [d.pop("_cabeca_costas")]
        d.pop("objeto", None)
        d["pose"] = ("baixo", "baixo")
        d["costas"] = True
        return d
    return f


def chegada(t0, t1, t2):
    """t0..t1: a fachada à noite, cada um anda até uma porta e entra; t1..t2: a plateia, cada um caindo sentado
    na sua cadeira, todo mundo conversando."""
    p = plano(t0, fundo("teatro"), [], corte="seco")
    p.anim = (lambda img, t: c7.marquise_lampadas(img, t),)
    S = 0.29  # do tamanho certo para a porta (dona, 18/12: a porta bem mais alta que as pessoas)
    # (quem, ficha, de onde vem, que porta, quando sai, quanto tempo anda)
    turma = [
        ("dona", c5.ficha_dona(pose=("segura", "segura"), objeto=c7.caderno(0.0), olhar=1), -160, c7.X_PORTA_E, 0.0, 2.2),
        ("leo", dict(c7.LEO, pose=("cintura", "baixo"), olhar=-1), W + 120, c7.X_PORTA_D, 0.3, 2.5),
        ("bia", dict(c7.BIA, pose=("baixo", "cintura"), olhar=-1), W + 260, c7.X_PORTA_D, 0.3, 2.9),
        ("leila", dict(c7.LEILA, pose=("cintura", "baixo"), olhar=1), -160, c7.X_PORTA_E, 1.5, 2.2),
        ("vilma", dict(c7.VILMA, olhar=-1), W + 140, c7.X_PORTA_D, 1.7, 2.5),
        ("richard", dict(c7.RICHARD, pose=("cintura", "baixo"), olhar=1), -160, c7.X_PORTA_E, 2.5, 2.2),
    ]
    PORTA_Y = c7.PORTA_E[3]  # o pé da porta: ao entrar, a pessoa sobe o degrau até aqui
    dentro, fora = [], []
    for nome, fic, x_ini, x_porta, ini, dur in turma:
        f = fic if callable(fic) else e1.ficha(fic)
        lado = 1 if x_porta > x_ini else -1
        # na calçada: anda até a porta e sobe o degrau
        a = AtorG(nome, f, x_ini, chao=c7.CH_RUA, s=S)
        a.var = None

        def mov(t, x_ini=x_ini, x_porta=x_porta, ini=ini, dur=dur):
            u = (t - ini) / dur
            if u < 0 or u >= 1:
                return None
            return ((x_porta - x_ini) * u, anda(t, 10, 5))
        a.mov = mov
        fora.append(a)
        # na porta: VIRA DE COSTAS, sobe para dentro e some atrás do batente (a parede é desenhada por cima)
        b = AtorG(nome, de_costas(f), x_porta, chao=PORTA_Y, s=S)
        b.var = None

        def mov_d(t, ini=ini, dur=dur, lado=lado):
            u = (t - ini - dur) / 1.0
            if u < 0 or u >= 1:
                return None
            sobe = min(1.0, u / 0.6)  # entra andando para o fundo do saguão
            vira = max(0.0, (u - 0.6) / 0.4)  # e dobra para o lado, atrás da parede
            return (lado * 150 * vira, (c7.CH_RUA - PORTA_Y) * (1 - sobe) - 40 * sobe + anda(t, 10, 4))
        b.mov = mov_d
        dentro.append(b)
    parede = Ator("_parede", sprites=lambda b: c7.teatro_frente())
    parede.mov = lambda t: (0, 0)
    p.atores = dentro + [parede] + fora
    fecha(p, t1)
    planos = [p]
    # o pessoal sentando: cada um cai na cadeira numa hora, e todo mundo conversando (boca mexendo)
    hora = {"dona": 0.15, "leo": 0.35, "bia": 0.45, "leila": 0.6, "vilma": 0.75, "richard": 0.9}

    def senta(nome):
        def mov(ta):
            u = (ta - t1 - hora[nome]) / 0.3
            if u < 0:
                return (0, -2000)  # a cadeira ainda vazia (fora da tela)
            return (0, -90 * (1 - ease(min(1.0, u)))) if u < 1 else (0, 0)
        return mov

    def conversa(nome):
        return lambda ta, fala: {"boca": "aberta" if int(ta * 7 + len(nome)) % 2 else "fechada"}
    q = plateia(t1, cfg={n: {"mov": senta(n), "var": conversa(n)} for n in hora})
    fecha(q, t2)
    planos.append(q)
    return planos


# ---------------- o episódio ----------------
def episodio():
    P = []
    prepara_vozes()

    # ===== capa no primeiro segundo =====
    capa_img = Image.open(os.path.join(EP, "capas", "capa-ep07-youtube.png")).convert("RGBA").resize((W, H))  # dona, 18/12: capa vermelha com o Tito e o letreiro
    P.append(PlanoFuncao(lambda t, d: capa_img.copy(), 0.6, corte="seco", musica=0))

    # ===== CENA 0: a chegada ao teatro, à noite, e o pessoal sentando (dona, 18/12/2026) =====
    P.extend(chegada(0.6, 0.6 + ENTRADA - 2.0, 0.6 + ENTRADA))

    # ===== CENA 1: o Tito entra DE MOTO no palco, estaciona, tira o capacete e vai ao microfone =====
    M0 = EV["moto_chega_1"][0]
    r_para, r_desce, r_tira, r_leva, r_poe, r_mic = 3.2, 4.2, 4.45, 4.85, 5.3, 6.1
    Q1 = 0.6 + ENTRADA  # início do plano (as funções abaixo não podem usar p.t0: p muda nos planos seguintes)
    p = palco(Q1, banco_capacete=lambda t: Q1 + t >= M0 + r_poe, moto=lambda t: Q1 + t >= M0 + r_desce)
    r = lambda t: Q1 + t - M0  # noqa: E731  (o relógio da moto)

    def mov_moto(t):
        u = r(t)
        if u >= r_desce:
            return None
        dx = 1700 * (1 - min(1.0, max(0.0, u) / r_para)) ** 2  # chega e vai freando
        dy = -10 * math.exp(-((u - 1.9) / 0.12) ** 2) - 12 * math.exp(-((u - 2.5) / 0.12) ** 2) + (anda(u, 16, 3) if u < r_para else 0)
        return (dx, dy)
    rider = Ator("tito", e1.ficha(dict(c7.TITO_CAPACETE, pose=("segura", "segura"), olhar=-1)), c7.X_MOTO, chao=c7.CH_PALCO + 6, s=0.9,
                 atras=gf.moto_atras, frente=c7.moto_frente, respira=False)
    rider.mov = mov_moto
    XD = c7.X_MOTO + 250  # onde ele desce, do lado da moto
    t_cap = AtorG("tito", e1.ficha(dict(c7.TITO_CAPACETE, olhar=1)), XD, chao=c7.CH_PALCO, s=S_TITO)
    t_cap.var = lambda t, fala: {"pose": ("camera", "camera")} if r(t) >= r_tira else {"pose": ("baixo", "baixo")}
    FUNDO = -45  # o fundo do palco: atrás do banquinho e da moto
    XD2 = c7.X_MOTO + 470  # desce pelo outro lado e sai de trás do baú, para tirar o capacete à vista
    t_cap.mov = lambda t: ((XD2 - XD) * ease(min(1.0, (r(t) - r_desce) / 0.25)), FUNDO + anda(t, 10, 5)) if r_desce <= r(t) < r_leva else None
    t_leva = AtorG("tito", e1.ficha(dict(c7.TITO, pose=("segura", "segura"), objeto=c7.capacete_mao, olhar=1)), XD2, chao=c7.CH_PALCO, s=S_TITO)
    t_leva.var = None
    XB = c7.X_BANCO  # bem atrás do banquinho: deixa o capacete nele por trás
    t_leva.mov = lambda t: ((XB - XD2) * ease((r(t) - r_leva) / (r_poe - r_leva)), FUNDO + anda(t, 10, 7)) if r_leva <= r(t) < r_poe else None
    t_vai = AtorG("tito", e1.ficha(dict(c7.TITO, pose=("cintura", "baixo"), olhar=1)), XB, chao=c7.CH_PALCO, s=S_TITO)
    t_vai.var = None
    t_vai.mov = lambda t: ((c7.X_TITO - XB) * ease((r(t) - r_poe) / (r_mic - r_poe)), FUNDO * (1 - ease((r(t) - r_poe) / (r_mic - r_poe))) + anda(t, 10, 7)) if r_poe <= r(t) < r_mic else None
    p.atores = [rider, t_cap, t_leva, t_vai]
    tito = tito_mic(p, ini=em(p, M0 + r_mic))
    pedestal(p)
    cabecas_plateia(p)
    for n in range(101, 110):
        F(p, n, bt(860 if n in (103, 105, 107, 109) else 760))
    pops(p, BATERIAS, BA_DUM, 1600, 250)
    T2 = T[110][0] - 0.1
    fecha(p, T2)
    P.append(p)

    # ===== CENA 2: a plateia; o casal da casa 12 levanta a mão, o miojo do Léo =====
    t_maos = EV["maos"][0]
    R3, R4 = EV["bateria_risada_3"], EV["bateria_risada_4"]

    def leo_var(ta, fala):
        d = {}
        if t_maos - 0.3 <= ta < T[112][0] + 0.8:
            d.update(pose=("acena", "segura"), sobrancelha=22)
        if fala == 113 or T[113][0] - 0.3 <= ta < T[114][1]:
            d.update(sobrancelha=24, olhar=1 if fala != 113 else 0)
        if R3[0] <= ta < R3[1] + 1.0:  # a Bia ri dele; ele, sem graça
            d.update(boca="fechada", sobrancelha=26, olhar=1)
        if R4[0] <= ta < R4[1] + 1.0:  # agora ele ri da Bia
            d.update(boca="aberta", olhar=1, sobrancelha=4, pose=("tchau", "segura"), aceno=int(round(20 * math.sin(ta * 12) / 5) * 5) + 20)
        return d

    def leo_mov(ta):
        if T[113][0] - 0.3 <= ta < R3[1] + 1.0:
            return (0, 14)  # encolhido na cadeira
        return None

    def bia_var(ta, fala):
        d = {}
        if t_maos - 0.1 <= ta < T[112][0] + 0.8:
            d.update(pose=("segura", "acena"), sobrancelha=22)
        if R3[0] <= ta < T[116][0] + 0.3:  # ri do Léo, olhando para ele
            d.update(boca="aberta", olhar=-1, sobrancelha=4)
        if T[116][0] + 0.3 <= ta < R4[0]:  # "tá rindo, Bia?": para de rir na hora
            d.update(boca="o", sobrancelha=26, olhar=0)
        if R4[0] <= ta < R4[1] + 1.0:
            d.update(boca="fechada", sobrancelha=26, olhar=-1)
        return d
    p = plateia(T2, cfg={"leo": {"var": leo_var, "mov": leo_mov}, "bia": {"var": bia_var}})
    for n in (110, 111, 112):
        F(p, n, BT_PLATEIA(1040 if n == 112 else 900))
    hl = cabeca_de("leo")
    F(p, 113, (hl[0] - 40, 300, (hl[0], hl[1]), 520, 38))
    for n in (114, 115, 116, 117):
        F(p, n, BT_PLATEIA(960))
    pops(p, [R3[0] + 0.3, R4[0] + 0.3], HAHA, 1480, 330)
    T3 = T[118][0] - 0.1
    fecha(p, T3)
    P.append(p)

    # ===== CENA 3: o palco; a Dona Gibi é o melhor rastreamento =====
    p = palco(T3)
    tito_mic(p)
    pedestal(p)
    cabecas_plateia(p)
    F(p, 118, bt(900))
    F(p, 119, bt(700))
    T4 = T[120][0] - 0.15
    fecha(p, T4)
    P.append(p)

    # ===== CENA 4: a plateia; "E com que roupa." =====
    TR = EV["trompete_risada_1"]
    p = plateia(T4, cfg={"dona": {"var": lambda ta, fala: {"sobrancelha": 4, "olhar": 0} if fala == 120 else None}})
    hd = cabeca_de("dona")
    F(p, 120, (hd[0] + 160, 330, (hd[0], hd[1]), 420, 40))
    pops(p, [TR[0] + 0.2], HAHA, 1480, 330)
    T5 = T[121][0] - 0.1
    fecha(p, T5)
    P.append(p)

    # ===== CENA 5: o palco; o Dia do Cabelo Maluco =====
    p = palco(T5)
    tito_mic(p)
    pedestal(p)
    cabecas_plateia(p)
    F(p, 121, bt(820))
    F(p, 122, bt(900))
    T6 = T[123][0] - 0.1
    fecha(p, T6)
    P.append(p)

    # ===== CENA 6: a plateia; a Leila concorda com a cabeça, cansada =====
    B2 = EV["bateria_2"]

    def leila_var(ta, fala):
        return {"sobrancelha": 26, "boca": "fechada"}

    def leila_mov(ta):
        if B2[0] - 0.2 <= ta < B2[1] + 1.4:  # balança a cabeça: "é isso mesmo"
            return (0, 10 * abs(math.sin((ta - B2[0]) * 7)))
        return (0, 0)
    p = plateia(T6, cfg={"leila": {"var": leila_var, "mov": leila_mov}})
    F(p, 123, BT_PLATEIA(1100))
    pops(p, [B2[0]], BA_DUM, 1480, 360)
    T7 = T[124][0] - 0.06
    fecha(p, T7)
    P.append(p)

    # ===== CENA 7: o palco; a mochila maluca =====
    p = palco(T7)
    tito_mic(p)
    pedestal(p)
    cabecas_plateia(p)
    F(p, 124, bt(820))
    F(p, 125, bt(900))
    T8 = T[126][0] - 0.1
    fecha(p, T8)
    P.append(p)

    # ===== CENA 8: a plateia; a Dona Vilma costurando a asa de dragão, e acena com a agulha =====
    B3 = EV["bateria_3"]

    def vilma_var(ta, fala):
        if ta >= B3[0]:
            return {"pose": ("segura", "tchau"), "aceno": int(round((24 + 22 * math.sin(ta * 9)) / 5) * 5), "boca": "sorriso" if not rindo(ta) else "aberta"}
        return {"olhar": 0}

    def vilma_mov(ta):
        if ta < B3[0]:  # costurando: a mão vai e volta
            return (0, 3 * math.sin(ta * 10))
        return None
    p = plateia(T8, cfg={"vilma": {"var": vilma_var, "mov": vilma_mov}})
    F(p, 126, BT_PLATEIA(1100))
    pops(p, [B3[0]], BA_DUM, 1480, 360)
    T9 = T[133][0] - 0.1
    fecha(p, T9)
    P.append(p)

    # ===== CENA 9: o palco; a festa na mansão e a gorjeta de cem =====
    p = palco(T9)
    tito_mic(p)
    pedestal(p)
    cabecas_plateia(p)
    for n in (133, 134, 135, 127, 128):
        F(p, n, bt(900))
    pops(p, BATERIAS, BA_DUM, 1600, 250)
    T10 = T[129][0] - 0.1
    fecha(p, T10)
    P.append(p)

    # ===== CENA 10: a plateia; o Richard acena sem graça e a Dona anota no caderninho =====
    B5, RA = EV["bateria_risada_5"], EV["richard_acena"]

    def ric_var(ta, fala):
        if ta < B5[0]:
            return {"boca": "sorriso", "pose": ("cintura", "tchau"), "aceno": 10}  # todo satisfeito com a fama de bom de gorjeta
        return {"pose": ("cintura", "tchau"), "aceno": int(round((20 + 18 * math.sin(ta * 8)) / 5) * 5), "sobrancelha": 24, "boca": "fechada"}
    t_esc = B5[0] + 0.5
    p = plateia(T10, cfg={"richard": {"var": ric_var},
                          "dona": {"var": junta(lambda ta, fala: {"olhar": 1, "sobrancelha": 18, "boca": "fechada"} if ta >= B5[0] + 0.2 else None,
                                               escreve(t_esc, 1.4))}})
    F(p, 129, BT_PLATEIA(1000))
    T11 = T[130][0] - 0.1
    fecha(p, T11)
    P.append(p)

    # ===== CENA 11: o palco; o recado para quem está em casa, e ele sai correndo =====
    t132 = T[132][0]
    t_vira, t_pega, t_corre = t132 + 0.2, t132 + 1.1, T[132][1] + 0.05
    Q11 = T11
    # dona, 18/12: ele vai embora DE MOTO, não a pé: pega o capacete, volta pelo fundo do palco até a moto, sobe e
    # sai pilotando pela esquerda (entrou pela direita no começo; a moto já está virada para a esquerda)
    p = palco(T11, banco_capacete=lambda t: Q11 + t < t_pega, moto=lambda t: Q11 + t < t_corre)  # sem a caixa no banquinho (dona, 18/12)
    tito = tito_mic(p, fim=em(p, t_vira))
    tito.var = lambda t, fala, v=E4.gesto(("baixo", "baixo"), 0, False): v(t, fala)
    XB2 = c7.X_BANCO  # por trás do banquinho, para pegar o capacete
    FUNDO2 = -45
    t_ao_banco = AtorG("tito", e1.ficha(dict(c7.TITO, pose=("cintura", "baixo"), olhar=-1)), c7.X_TITO, chao=c7.CH_PALCO, s=S_TITO)
    t_ao_banco.var = None
    t_ao_banco.mov = lambda t: ((XB2 - c7.X_TITO) * min(1.0, (Q11 + t - t_vira) / 0.8), FUNDO2 * min(1.0, (Q11 + t - t_vira) / 0.8) + (anda(t, 10, 7) if Q11 + t < t_vira + 0.8 else 0)) \
        if t_vira <= Q11 + t < t_pega else None
    XM = c7.X_MOTO + 260  # atrás da moto, onde ele sobe
    t_sai = AtorG("tito", e1.ficha(dict(c7.TITO_CAPACETE, pose=("baixo", "baixo"), olhar=-1)), XB2, chao=c7.CH_PALCO, s=S_TITO)
    t_sai.var = None
    t_sai.mov = lambda t: ((XM - XB2) * ease(min(1.0, (Q11 + t - t_pega) / (t_corre - t_pega))), FUNDO2 + anda(t, 10, 7)) \
        if t_pega <= Q11 + t < t_corre else None
    rider2 = Ator("tito", e1.ficha(dict(c7.TITO_CAPACETE, pose=("segura", "segura"), olhar=-1)), c7.X_MOTO, chao=c7.CH_PALCO + 6, s=0.9,
                  atras=gf.moto_atras, frente=c7.moto_frente, respira=False)
    rider2.mov = lambda t: (-1900 * ((Q11 + t - t_corre) / 1.3) ** 2, anda(t, 16, 3)) if Q11 + t >= t_corre else None
    p.atores += [t_ao_banco, t_sai, rider2]
    pedestal(p)
    cabecas_plateia(p)
    F(p, 130, bt(860))
    F(p, 131, bt(820))
    F(p, 132, bt(700))
    p.vinheta = em(p, EV["vinheta_tito_aplauso_1"][0])
    T12 = EV["vinheta_tito_aplauso_1"][0] + 0.9
    fecha(p, T12)
    P.append(p)

    # ===== CENA 12: a plateia aplaude; só a Dona não bate palma: olha para a porta e anota =====
    def palmas(ta, fala):
        return {"pose": ("segura", "segura") if int(ta * 8) % 2 else ("cintura", "cintura"), "boca": "aberta"}
    p = plateia(T12, cfg={n: {"var": palmas} for n in ("leo", "bia", "leila", "vilma", "richard")} | {
        "dona": {"var": junta(lambda ta, fala: {"olhar": -1, "sobrancelha": 18, "boca": "fechada"}, escreve(T12 + 0.4, 1.8))}})
    pops(p, [T12 + 0.1], CLAP, 1300, 330, dur=2.2)
    T13 = TOTAL_AUDIO + 1.6
    fecha(p, T13)
    P.append(p)

    # ===== CENA 13 (dona, 18/12): a rua; a Dona sai do teatro, vê o Tito passar de moto e ir embora, e anota =====
    P.append(rua_final(T13))
    # ===== ENCERRAMENTO (dona, 18/12): corta da porta para a Dona de perto, falando com o público =====
    P.append(encerramento(T13 + DUR_RUA))
    return P




def rua_final(t0):
    p = plano(t0, fundo("teatro"), [], corte="seco")
    p.anim = (lambda img, t: c7.marquise_lampadas(img, t),)
    S = 0.29
    # a Dona fica NA PORTA da esquerda (dona, 18/12): olha a moto passar e anota
    dona = AtorG("dona", c5.ficha_dona(pose=("segura", "segura"), objeto=c7.caderno(0.0), olhar=1), c7.X_PORTA_E, chao=c7.PORTA_E[3], s=S)

    def dona_var(t, fala):
        if t < R_MOTO:
            return {"olhar": 1, "sobrancelha": 14}
        if t < R_ESCREVE:  # acompanha a moto: da direita para a esquerda
            u = (t - R_MOTO) / (R_ESCREVE - R_MOTO)
            return {"olhar": 1 if u < 0.45 else -1, "sobrancelha": 20, "boca": "o"}
        return {"olhar": 0, "sobrancelha": 16}
    caneta = escreve(t0 + R_ESCREVE, 1.4)
    dona.var = lambda t, fala: dict(dona_var(t, fala), **(caneta(t0 + t, fala) or {}))

    dona.mov = lambda t: (0, -abs(math.sin(t * 3)) * 3)
    # o Tito de moto, de capacete, passa pela rua da direita para a esquerda e vai embora
    moto = Ator("tito", e1.ficha(dict(c7.TITO_CAPACETE, pose=("segura", "segura"), olhar=-1)), W + 300, chao=1052, s=0.36,
                atras=gf.moto_atras, frente=c7.moto_frente, respira=False)
    moto.mov = lambda t: (-(W + 800) * ((t - R_MOTO) / (R_ESCREVE - R_MOTO)), anda(t, 16, 2)) if R_MOTO <= t < R_ESCREVE else None
    p.atores = [dona, moto]
    p.musica = 0.25  # a musiquinha de espiar, bem baixinha
    fecha(p, t0 + DUR_RUA)
    return p


def encerramento(t0):
    """A Dona de perto, na frente do teatro à noite, com o caderninho: fala com o público. Botão de inscrever-se."""
    import gibilandia_ep02_episodio as e2

    def fundo_enc():
        img = c7.fundo_teatro()
        escuro = Image.new("RGBA", (W, H), (10, 10, 40, 110))
        img.alpha_composite(escuro)
        return img
    _FUNDOS.setdefault("encerramento", None)
    p = plano(t0, lambda: fundo_enc(), [], corte="seco")
    dona = AtorG("dona", c5.ficha_dona(pose=("segura", "segura"), objeto=c7.caderno(0.99), olhar=0), 1320, chao=1420, s=1.25)
    dona.var = E4.gesto(("segura", "segura"), 0, True)
    dona.mov = lambda t: (0, -abs(math.sin(t * 2.2)) * 6)
    p.atores = [dona]
    F(p, 136)
    F(p, 137)
    botao, inscrito = e2.botao_reto("INSCREVA-SE", (228, 30, 36)), e2.botao_reto("INSCRITO", (120, 120, 130))

    # dona, 18/12/2026: a claquete do próximo episódio (Ep. 8, domingo: o passeio) em cima do botão
    import gibilandia_titulo_opcoes as tto
    corpo, bat, (hx, hy) = tto.claquete_partes(8, "ACAMPAMENTO", "DO TIÃO", w=640)
    claq = Image.new("RGBA", (corpo.width, corpo.height + bat.height))
    claq.alpha_composite(corpo, (0, bat.height))
    claq.alpha_composite(bat, (hx, hy + bat.height - bat.height))
    CX, CY, BY = 520, 400, 860

    def btn(img, t):
        k = min(1.0, max(0.0, (t - 0.2) / 0.35))
        if k > 0.02:
            sc = k * (1 + 0.12 * math.sin(k * math.pi))
            c = claq.resize((max(1, int(claq.width * sc)), max(1, int(claq.height * sc))), Image.BICUBIC)
            img.alpha_composite(c, (int(CX - c.width / 2), int(CY - c.height / 2)))
        b = inscrito if t0 + t >= T_CLIQUE else botao
        img.alpha_composite(b, (int(CX - b.width / 2), int(BY - b.height / 2)))
    p.extras.append(btn)
    p.musica = 0.25
    fecha(p, t0 + DUR_ENC)
    return p


def main():
    saida = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else "ep07.mp4"
    planos = episodio()
    lt, total = e1.linha_do_tempo(planos)
    for t0, p in lt:
        print(f"{t0:7.2f} s  {type(p).__name__:12s} {p.duracao:6.2f} s  falas {[f[0] for f in p.falas]}")
    print(f"duração total: {total:.2f} s ({total / 60:.1f} min); áudio: {TOTAL_AUDIO:.2f} s", flush=True)
    if "--quadro" in sys.argv:
        k = sys.argv.index("--quadro")
        for ts, arq in zip(sys.argv[k + 1::2], sys.argv[k + 2::2]):
            e1.quadro_em(lt, float(ts), {}).save(arq)
            print("ok", arq, flush=True)
        return
    if "--ate" in sys.argv:
        total = min(total, float(sys.argv[sys.argv.index("--ate") + 1]))
    n = int(total * FPS)
    n0 = int(float(sys.argv[sys.argv.index("--de") + 1]) * FPS) if "--de" in sys.argv else 0
    nucleos = max(1, min(8, os.cpu_count() or 4))
    partes, procs = [], []
    for k in range(nucleos):
        a, b = n0 + (n - n0) * k // nucleos, n0 + (n - n0) * (k + 1) // nucleos
        arq = saida.replace(".mp4", f".parte{k}.mp4")
        partes.append(arq)
        pr = Process(target=e1.render_pedaco, args=(lt, a, b, arq))
        pr.start()
        procs.append(pr)
    for pr in procs:
        pr.join()
    lista = saida.replace(".mp4", ".lista.txt")
    with open(lista, "w") as fl:
        for arq in partes:
            fl.write(f"file '{os.path.abspath(arq)}'\n")
    if n0 or "--sem-som" in sys.argv:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lista, "-c", "copy", saida], check=True)
    else:
        mistura_final(n / FPS)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lista, "-i", AUDIO_MIX,
                        "-c:v", "copy", "-af", "apad", "-c:a", "aac", "-b:a", "192k", "-t", f"{n / FPS:.3f}", "-movflags", "+faststart", saida], check=True)
    for arq in partes + [lista]:
        os.remove(arq)
    print("ok", saida)


if __name__ == "__main__":
    main()
