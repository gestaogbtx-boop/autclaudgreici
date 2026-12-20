"""Gibilândia City, episódio 5 "O que tem no saco preto?": o episódio inteiro, animado (1920x1080, 24 fps).

Mesmo motor do Ep. 4. O som é o ÁUDIO APROVADO pela dona em 16/12/2026 (ep05/audio-ep05.wav, montado por
gibilandia_ep05_audio.py), usado inteiro; as cenas seguem os tempos de ep05/tempos-ep05.json.

Uso: python3 gibilandia_ep05_episodio.py <saida.mp4> [--ate SEGUNDOS] [--quadro SEGUNDO arquivo.png ...]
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
import gibilandia_ep04_episodio as E4  # noqa: E402  (motor: PlanoT, AtorG, gesto, balão B)
import gibilandia_ep02_episodio as e2  # noqa: E402
import gibilandia_ep01_episodio as e1  # noqa: E402
import gibilandia_abertura as ga  # noqa: E402
import gibilandia_ep01 as ep  # noqa: E402
import gibilandia_ep01_anim as an  # noqa: E402
import gibilandia_ep04_capa as cp4  # noqa: E402
import gibilandia_ep04_cenas as c4  # noqa: E402
import gibilandia_ep05_cenas as c5  # noqa: E402
import gibilandia_ep05_falas as F5  # noqa: E402
import gibilandia_personagens as gp  # noqa: E402
import gibilandia_selo_opcoes as so  # noqa: E402
import gibilandia_titulo_opcoes as tto  # noqa: E402
import gibilandia_trailer as tr  # noqa: E402
import gibilandia_trailer_anim as ta  # noqa: E402
from gibilandia_ep01_episodio import W, H, FPS, SR, Ator, PlanoFuncao, ficha, onomatopeia, cola_pop, ease, boca_de  # noqa: E402
from gibilandia_ep04_episodio import AtorG, PlanoT, gesto, plano, fecha, B, em, A  # noqa: E402

TITULO = "O que tem no saco preto?"
AQUI = os.path.dirname(os.path.abspath(__file__))
EP = os.path.join(AQUI, "..", "gibilandia", "ep05")
AUDIO = os.path.join(EP, "audio-ep05.wav")
_TEMPOS = json.load(open(os.path.join(EP, "tempos-ep05.json")))
T = {int(k): v for k, v in _TEMPOS.items() if k.isdigit()}
EV = {k: v for k, v in _TEMPOS.items() if not k.isdigit()}
TOTAL_AUDIO = EV["fim"][1]
CH = c5.CH
CAPA_MODELO, CAPA_COR = "jornal", ((28, 28, 32), (74, 74, 82))  # manchete de jornal em fundo preto e cinza (ideia da dona, 16/12/2026)
TEXTOS = {f[0]: (f[1], f[2]) for f in F5.FALAS if f[0] in T}


def prepara_vozes():
    r = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", AUDIO, "-ar", str(SR), "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True)
    x = np.frombuffer(r.stdout, np.float32).copy()
    e1.FALAS = {n: (n, 0, q, t, t) for n, (q, t) in TEXTOS.items()}
    e1._VOZ.clear()
    e1._NIVEIS.clear()
    for n in TEXTOS:
        if n not in T:  # fala ainda não gravada (a pergunta do fim)
            continue
        e1._VOZ[n] = x[int(T[n][0] * SR): int(T[n][1] * SR)]


def F(p, n, balao=None):
    antes = T[n][0] - p.t0 - p.t
    assert antes >= -1e-6, (n, antes)
    return p.fala(n, antes=max(0, antes), balao=balao)


_FUNDOS = {}


def fundo(nome):
    def f():
        if nome not in _FUNDOS:
            _FUNDOS[nome] = getattr(c5, "fundo_" + nome)()
        return _FUNDOS[nome].copy()
    return f


def dona(x, chao=CH, s=0.7, olhar=1, pose=("segura", "segura"), objeto=None, fn=None, var="auto"):
    a = AtorG("dona", (fn or c5.ficha_dona)(pose=pose, objeto=objeto, olhar=olhar), x, chao=chao, s=s)
    a.var = gesto(pose, olhar, objeto is not None) if var == "auto" else var
    return a


def camada_ator(img):
    """Uma camada pronta (muro, parede) que entra na ordem dos atores."""
    bb = img.getbbox()
    spr = (img.crop(bb), (bb[0], bb[1]))
    return Ator("_cenario", sprites=lambda b: spr)


def anda(t, vel=9, alt=8):
    return -abs(math.sin(t * vel)) * alt


def bal(a, y, larg=560, dx=0, size=38, py=None):
    hx, hy = a.cabeca()
    return (min(max(hx + dx, larg / 2 + 30), W - larg / 2 - 30), y, (hx, (hy - 30) if py is None else py), larg, size)


# ---------------- tela final (sem claquete: o nome do Ep. 6 ainda não foi dito pela dona) ----------------

def tela_final(t0, n=29):
    texto = e1.FALAS[n][4]
    T_VOZ, d_voz = T[n][0] - t0, T[n][1] - T[n][0]
    t1 = T_VOZ + d_voz * (texto.index("Se inscreve") + 6) / len(texto)
    t2 = T_VOZ + d_voz * (texto.index("notificações") + 6) / len(texto)
    donas = {}
    for b in ("fechada", "meia", "aberta"):
        L = Image.new("RGBA", (1400, 1700))
        gp.pessoa(L, 700, 1650, 1.55, c5.ficha_dona(olhar=0, pose=("baixo", "cintura"))(b))
        donas[b] = L.crop(L.getbbox())
    CX, BY = 1250, 420
    ative = onomatopeia("ATIVE O SININHO!", 84, cor=(255, 214, 60), angulo=-3)
    botao = e2.botao_reto("INSCREVA-SE", (228, 30, 36))
    inscrito = e2.botao_reto("INSCRITO", (120, 120, 130))

    def f(t, d):
        img = ta.burst(960, 540, 36, (116, 184, 236), (150, 206, 246), t * 0.10)
        dn = donas[boca_de(n, t - T_VOZ) if T_VOZ <= t < T_VOZ + d_voz else "fechada"]
        img.alpha_composite(dn, (380 - dn.width // 2, H - int(dn.height * 0.80)), (0, 0, dn.width, int(dn.height * 0.80)))
        c5.samambaia_murcha(img, 880, H - 24, 1.9)  # a samambaia meio morta, na parte de baixo (dona, 16/12/2026)
        img = ep.acabamento(img)
        if t >= 0.5:  # em cima: o escrito com o sininho, que balança quando ela fala das notificações
            cola_pop(img, ative, t - 0.5, 1320, 170)
            if an.pop(t - 0.6) > 0.5:
                c5.sino(img, 835, 180, 0.9, ang=(22 * math.sin((t - t2) * 22) * math.exp(-(t - t2) * 2.5)) if t >= t2 else 6 * math.sin(t * 3))
        s = an.pop(t - (t1 - 1.6))
        aperto = any(0 <= t - tc < 0.18 for tc in (t1, t2))
        b = inscrito if t >= t1 else botao
        if s > 0.02:
            sc = s * (0.92 if aperto else 1.0) * 1.25
            bb = b.resize((max(1, int(b.width * sc)), max(1, int(b.height * sc))), Image.BICUBIC)
            tr.cola(img, bb, CX, BY)
        if t1 - 1.2 < t < t2 + 0.6:
            k = ease((t - (t1 - 1.2)) / 1.1)
            e2.seta_mouse(img, 1900 + (CX + 60 - 1900) * k, 1100 + (BY + 10 - 1100) * k, aperto, 0.9)
        return img
    return f


def tela_pergunta(t0, n=31):
    """Depois da fita (ideia da dona, 16/12/2026): a claquete do próximo episódio, só com um "?", BATE (PÁ!) e a Dona
    pergunta de qual morador o público quer fofocar, com a musiquinha por baixo."""
    T_VOZ, d_voz = T[n][0] - t0, T[n][1] - T[n][0]
    T_CLAQ = EV["claquete"][0] - t0
    donas = {}
    for b in ("fechada", "meia", "aberta"):
        L = Image.new("RGBA", (1400, 1700))
        gp.pessoa(L, 700, 1650, 1.55, c5.ficha_dona(olhar=0, pose=("cintura", "tchau"))(b))
        donas[b] = L.crop(L.getbbox())
    corpo, bat, (hx, hy) = tto.claquete_partes(6, "?", None, w=760)
    CX, y0 = 1280, 170
    Lb = max(bat.size) * 2
    base_bat = Image.new("RGBA", (Lb, Lb))
    base_bat.alpha_composite(bat, (Lb // 2, Lb // 2 - bat.height))
    rots = {}
    comenta = onomatopeia("COMENTA AÍ!", 84, cor=(255, 214, 60), angulo=-4)

    def angulo(t):
        if t < T_CLAQ - 0.12:
            return 20.0
        if t < T_CLAQ:
            return 20.0 * (1 - ease((t - (T_CLAQ - 0.12)) / 0.12))
        return 3.0 * math.exp(-(t - T_CLAQ) * 9) * abs(math.sin((t - T_CLAQ) * 25))

    def f(t, d):
        img = ta.burst(960, 540, 36, (116, 184, 236), (150, 206, 246), t * 0.10)
        dn = donas[boca_de(n, t - T_VOZ) if T_VOZ <= t < T_VOZ + d_voz else "fechada"]
        img.alpha_composite(dn, (400 - dn.width // 2, H - int(dn.height * 0.80)), (0, 0, dn.width, int(dn.height * 0.80)))
        img = ep.acabamento(img)
        s = an.pop(t - 0.02)
        if s > 0.02:
            ang = round(angulo(t), 1)
            if ang not in rots:
                rots[ang] = base_bat.rotate(ang, resample=Image.BICUBIC)
            pc = Image.new("RGBA", (corpo.width, corpo.height + Lb // 2))
            pc.alpha_composite(corpo, (0, Lb // 2))
            pc.alpha_composite(rots[ang].crop((Lb // 2 - hx, 0, Lb // 2 - hx + corpo.width, Lb // 2)), (0, hy))
            tremor = int(7 * math.sin(t * 80) * math.exp(-(t - T_CLAQ) * 10)) if t > T_CLAQ else 0
            cy = y0 - Lb // 2 + pc.height / 2
            k = s * (1 + 0.02 * math.sin(t * 5)) if t > T_CLAQ + 0.5 else s
            if abs(k - 1) > 0.001:
                pc = pc.resize((max(1, int(pc.width * k)), max(1, int(pc.height * k))), Image.BICUBIC)
            img.alpha_composite(pc, (int(CX - pc.width / 2), int(cy - pc.height / 2 + tremor)))
        tc = T_VOZ + d_voz * 0.5
        if t >= tc:
            cola_pop(img, comenta, t - tc, 1280, 900)
        return img
    return f


# ---------------- o episódio ----------------

def episodio():
    P = []
    prepara_vozes()

    # ===== capa no primeiro segundo =====
    capa_img = cp4.capa(CAPA_MODELO, CAPA_COR, numero=5, titulo=TITULO).convert("RGBA")
    P.append(PlanoFuncao(lambda t, d: capa_img.copy(), 0.6, corte="seco", musica=0))

    # ===== CENA 1: madrugada, a Dona de camisola =====
    T_VIN = EV["vinheta"][0]
    dn = dona(900, chao=CH + 150, s=1.25, olhar=0, objeto=c5.xicara, fn=c5.ficha_dona_camisola, var=None)
    p = plano(0.6, fundo("quarto_noite"), [dn])
    F(p, 1, (1440, 740, (1090, 540), 640, 40))
    F(p, 2, (1440, 740, (1090, 540), 640, 40))
    fecha(p, T_VIN)
    dd = p.duracao
    p.zoom = lambda t: (1 + 0.08 * ease(t / dd), (900, 500))
    zzz = onomatopeia("3:00", 80, cor=(190, 232, 250), angulo=-6)
    p.extras.append(lambda img, t: cola_pop(img, zzz, t - 0.3, 610, 205) if t < 2.4 else None)
    P.append(p)

    # ===== ABERTURA (a vinheta está no áudio) =====
    f, d = ga.abertura(5, TITULO, selo=so.ajusta(cp4.selo_ep(CAPA_MODELO, 5, TITULO)), pos_selo="g")
    P.append(PlanoFuncao(f, d, corte="slide", musica=0))
    t = T_VIN + d
    assert t <= T[3][0], (t, T[3][0])

    # ===== CENA 2 (dona, 16/12/2026): os gêmeos chegam na PORTA da casa da Dona (a casa padrão do canal); ela abre e
    # conversa ali; no "Entrem", a conversa da fita continua DENTRO, na sala, com a janela no fundo =====
    SD, CD = 0.58, ep.CHAO
    dn = dona(430, chao=CD, s=SD, olhar=1)
    enz = A("enzo", c5.ENZO_FERIAS, 800, chao=CD + 24, s=SD, olhar=-1)
    val = A("valentina", c5.VALENTINA_FERIAS, 1040, chao=CD + 24, s=SD, olhar=-1)
    p = plano(t, fundo("casa_dona"), [dn, enz, val], corte="slide")
    t_abre = max(0.1, em(p, T[3][0]) - 0.35)
    dn.mov = lambda t: (0, 0) if t >= t_abre else None
    enz.mov = lambda t: (620 * (1 - ease(t / 0.45)), anda(t, 12, 6) if t < 0.45 else 0)
    val.mov = lambda t: (620 * (1 - ease(t / 0.5)), anda(t + 0.2, 12, 6) if t < 0.5 else 0)
    p.anim = (lambda img, t: c5.porta_aberta(img) if t >= t_abre else None,)  # atrás dela: a porta aberta
    F(p, 3, bal(val, 230, larg=640, dx=120))
    F(p, 4, bal(enz, 300, larg=300))
    F(p, 5, bal(dn, 200, larg=640, dx=260))
    T2b = (T[5][1] + T[6][0]) / 2
    fecha(p, T2b)
    P.append(p)

    # 2b: na sala; pela janela do fundo a Dona vê a doutora passar com o saco
    dn = dona(330, chao=CH - 20, s=0.72, olhar=1)
    enz = A("enzo", c5.ENZO_FERIAS, 1000, chao=CH - 20, s=0.62, olhar=-1)
    val = A("valentina", c5.VALENTINA_FERIAS, 1260, chao=CH - 20, s=0.62, olhar=-1)
    p = plano(T2b, fundo("sala_dia"), [dn, enz, val], corte="slide")
    cp0, cp1 = em(p, T[10][0] + 0.3), em(p, EV["clara_passa"][1] + 0.5)
    Lc = Image.new("RGBA", (700, 900))
    gp.pessoa(Lc, 350, 800, 0.62, ficha(dict(c5.CLARA, pose=("segura", "segura"), olhar=1, objeto=lambda img, X, Y, s: c4.saco_preto(img, X, Y, s, y=-430)))("fechada"))
    jx0, jy0, jx1, jy1 = c5.JAN_S
    jfrente = c5.janela_sala_frente()

    def clara_na_janela(img, t):
        if cp0 <= t < cp1:
            x = jx0 - 160 + (jx1 + 160 - (jx0 - 160)) * (t - cp0) / (cp1 - cp0)
            cam = Image.new("RGBA", img.size, (0, 0, 0, 0))
            cam.alpha_composite(Lc, (int(x - 350), int(750 - 800 + anda(t, 11, 5))))
            rec = Image.new("RGBA", img.size, (0, 0, 0, 0))
            rec.paste(cam.crop(c5.JAN_S), c5.JAN_S)
            img.alpha_composite(rec)
            img.alpha_composite(jfrente)
    p.anim = (clara_na_janela,)  # lá fora, atrás de todo mundo
    t11 = em(p, T[11][0])
    t_sai = em(p, T[11][1] + 0.1)
    dn.mov = lambda t: (-900 * ease((t - t_sai) / 0.4), anda(t, 14, 8)) if t >= t_sai else ((0, -34 * abs(math.sin((t - t11) * 9))) if t11 <= t < t11 + 0.7 else (0, 0))
    bd = (640, 250, (380, 520), 600, 38)
    F(p, 6, bal(val, 330, larg=340))
    F(p, 7, bal(enz, 330, larg=400))
    F(p, 8, bd)
    F(p, 9, bal(val, 300, larg=520, dx=-60))
    F(p, 10, bd)
    F(p, 11, bd)
    T3 = T[12][0] - 0.45
    fecha(p, T3)
    P.append(p)

    # ===== CENA 3: a perseguição =====
    # 3a (dona, 16/12/2026): a Clara anda na frente, a Dona e o Léo andam atrás; o binóculo vai NA MÃO, nunca no olho
    def dupla(xd, xl, s=0.7, chao=CH - 10, leo_base=None, olhar_leo=1):
        d_ = dona(xd, chao=chao, s=s, olhar=1, pose=("segura", "segura"), objeto=c4.binoculo_peito, var=None)
        l_ = A("leo", leo_base or c5.LEO, xl, chao=chao, s=s, olhar=olhar_leo)
        return d_, l_

    dn, leo = dupla(800, 520)
    cl1 = Ator("clara", ficha(dict(c5.CLARA_SACO, olhar=1)), 1420, chao=CH - 40, s=0.5)
    cl2 = Ator("clara", ficha(dict(c5.CLARA_SACO, olhar=-1)), 1420, chao=CH - 40, s=0.5)
    p = plano(T3, fundo("rua"), [cl1, cl2, leo, dn, camada_ator(c5.arbusto(330, 1010, 770))], corte="slide")
    F(p, 12, bal(leo, 230, larg=560, dx=-60))
    F(p, 13, bal(dn, 220, larg=520, dx=160))
    T3b = EV["poste"][0] + 0.5
    ta_ = em(p, T[13][0] + (T[13][1] - T[13][0]) * 0.66)  # o "Abaixa!"
    t_olha = ta_ + 0.3

    def segue(lag):
        def f_(t):
            if t >= ta_ + lag:
                return (0, 215 * ease((t - ta_ - lag) / 0.18))
            return (-520 * (1 - min(1.0, t / (ta_ - 0.25))), anda(t + lag * 3, 10, 8) if t < ta_ - 0.25 else 0)
        return f_
    dn.mov, leo.mov = segue(0.0), segue(0.06)
    passo_c = lambda t: 70 * min(t, t_olha)  # noqa: E731
    cl1.mov = lambda t: (passo_c(t), anda(t, 9, 5)) if t < t_olha else None
    cl2.mov = lambda t: (passo_c(t), 0) if t >= t_olha else None
    fecha(p, T3b)
    P.append(p)

    # 3b: esconderijo 1, o poste fininho (a Clara lá na frente, com o saco)
    dn, leo = dupla(640, 800)
    cla = Ator("clara", ficha(dict(c5.CLARA_SACO, olhar=1)), 1560, chao=CH - 40, s=0.5)
    cla.mov = lambda t: (26 * t, anda(t, 9, 5))
    p = plano(T3b, fundo("rua"), [cla, leo, dn])
    p.extras_antes.append(lambda img, t: c5.poste_fino(img, 720))
    F(p, 14, bal(leo, 250, larg=560, dx=160))
    F(p, 15, bal(dn, 250, larg=440, dx=-60))
    t15 = em(p, T[15][0])
    leo.var = lambda t, fala: {"pose": ("segura", "segura")} if t >= t15 + 0.3 else None  # encolhe a barriga
    T3c = EV["lixeira"][0]
    fecha(p, T3c)
    P.append(p)

    # 3c: esconderijo 2, dentro do lixeirão (e o Pipoca)
    SL, CL = 0.8, 1075
    dn = dona(820, chao=CL, s=SL, olhar=1, var=None)
    leo = A("leo", dict(c5.LEO, detalhes_cabeca=list(c5.LEO.get("detalhes_cabeca", [])) + [c5.casca_banana]), 1110, chao=CL, s=SL, olhar=-1, var=None)
    p = plano(T3c, fundo("rua"), [dn, leo], corte="slide")
    corpo, tampa = c5.cacamba()
    BX, BY = 960, CH + 85  # o lixeirão desce até a beira do quadro: não aparece pé por baixo
    sobe = lambda t: ease((t - 0.15) / 0.8)  # noqa: E731
    dn.mov = lambda t: (0, 300 * (1 - sobe(t)))
    leo.mov = lambda t: (0, 300 * (1 - sobe(t - 0.1)))
    tm = em(p, EV["miado"][0])
    gato = Image.new("RGBA", (300, 300))
    gp.pipoca(gato, 150, 280, 1.1, olhando=1)
    gato = gato.crop(gato.getbbox())

    def lixo(img, t):
        if t >= tm - 0.15:
            k = ease((t - tm + 0.15) / 0.25)
            img.alpha_composite(gato, (int(BX + 10 - gato.width / 2), int(BY - 330 - k * (gato.height - 40))))
        img.alpha_composite(corpo, (BX - corpo.width // 2, BY - corpo.height + 20))
        img.alpha_composite(tampa, (BX - tampa.width // 2, int(BY - corpo.height - 40 - 235 * sobe(t))))
    p.extras_antes.append(lixo)
    F(p, 16, bal(leo, 150, larg=440, dx=160, py=560))
    miau = onomatopeia("MIAU!", 110, cor=(255, 170, 60), angulo=-8)
    p.extras.append(lambda img, t: cola_pop(img, miau, t - tm, 620, 300) if 0 <= t - tm < 1.5 else None)
    leo.var = lambda t, fala: {"boca": "o"} if t >= tm else None
    T3d = EV["vasos"][0]
    fecha(p, T3d)
    P.append(p)

    # 3d: esconderijo 3, as duas "moitas" atrás da Clara; depois a Bia de bicicleta e o Fred na outra lixeira
    S3 = 0.66
    dn = dona(640, chao=CH - 10, s=S3, olhar=1, pose=("segura", "segura"), objeto=c5.vaso_cintura("folhas", 3), var=None)
    leo_v = A("leo", dict(c5.LEO, pose=("segura", "segura"), objeto=c5.vaso_cintura("espada", 5)), 900, chao=CH - 10, s=S3, olhar=1, var=None)
    leo_n = A("leo", dict(c5.LEO, pose=("baixo", "baixo")), 900, chao=CH - 10, s=S3, olhar=1, var=None)
    cla = Ator("clara", ficha(dict(c5.CLARA_SACO, olhar=1)), 1400, chao=CH - 10, s=S3)
    bia = Ator("bia", ficha(dict(c5.BIA, olhar=-1, pose=("estende", "baixo"))), 1420, chao=CH + 46, s=S3,
               frente=lambda L, X, Y, s: c5.bicicleta(L, X, Y, s, lado=-1))
    p = plano(T3d, fundo("rua"), [cla, dn, leo_v, leo_n, bia], corte="slide")

    def passo(t):  # anda, para, anda, para (a Clara para e as plantas param)
        u = 0.0
        for a_, b_ in ((0.1, 0.55), (0.95, 1.4)):
            u += min(max(t - a_, 0), b_ - a_)
        return u, any(a_ <= t < b_ for a_, b_ in ((0.1, 0.55), (0.95, 1.4)))

    t17 = em(p, T[17][0])
    t_fora = t17 - 1.3

    def mv_clara(t):
        if t >= t_fora:
            k = t - t_fora
            return (150 * passo(t_fora)[0] + 620 * k, anda(t, 11, 7)) if 1400 + 150 * passo(t_fora)[0] + 620 * k < W + 200 else None
        u, andando = passo(t)
        return (150 * u, anda(t, 11, 7) if andando else 0)

    def mv_moita(lag):
        def f_(t):
            u, andando = passo(t - lag)
            return (150 * u, anda(t, 11, 7) if andando else 0)
        return f_
    cla.mov = mv_clara
    dn.mov = mv_moita(0.08)
    t_troca = t17 + 0.25
    mv_leo = mv_moita(0.14)
    leo_v.mov = lambda t: mv_leo(t) if t < t_troca else None
    leo_n.mov = lambda t: mv_leo(t) if t >= t_troca else None
    # o Léo: "Eu não te conheço", de braços para cima, mexendo as mãos feito mágico (pedido da dona, 16/12/2026)
    leo_n.var = lambda t, fala: {"pose": ("tchau", "tchau"), "aceno": int(round(28 * math.sin(t * 13) / 4) * 4)} if fala == 18 else None
    t_bia, t_vai = t17 - 0.9, em(p, T[18][1] + 0.25)
    # dona, 16/12/2026: quando a Bia fala com ele, o Léo põe a planta no chão (e mexe as mãos)
    vaso_chao = Image.new("RGBA", (W, H))
    c5.vaso_cintura("espada", 5)(vaso_chao, lambda v: 900 + 135 + 118 + v * S3, lambda v: CH - 4 + (v + 212) * S3, S3)
    p.extras_antes.append(lambda img, t: img.alpha_composite(vaso_chao) if t >= t_troca else None)
    bia.mov = lambda t: None if t < t_bia else ((760 * (1 - ease((t - t_bia) / 0.8)), 0) if t < t_vai else (-2200 * ease((t - t_vai) / 1.3), 0))
    F(p, 17, (1380, 190, (1440, 440), 620, 38))
    F(p, 18, bal(leo_n, 210, larg=460, dx=-140))
    # o Fred, na outra lixeira
    fred = e2.cabeca_fred(150)
    tf = em(p, EV["fred"][0] - 0.1)

    def fred_lixeira(img, t):
        k = max(0.0, min(1.0, (t - tf) / 0.2)) * (1 - max(0.0, min(1.0, (t - tf - 1.0) / 0.2)))
        cam = Image.new("RGBA", img.size, (0, 0, 0, 0))
        if k > 0:
            cam.alpha_composite(fred, (int(250 - fred.width / 2), int(CH - 10 - 225 - k * fred.height * 0.75)))
            cam.paste((0, 0, 0, 0), (0, CH - 10 - 225, 600, H))
            img.alpha_composite(cam)
        c5.lixeira(img, 250, CH - 10, 0.9, tampa=k * 1.9)
    p.extras_antes.append(fred_lixeira)
    T4 = EV["corte_quintal"][0] + 0.6
    fecha(p, T4)
    P.append(p)

    # ===== CENA 4: o quintal da Clara =====
    SQ, CQ = 0.72, 850
    dn = dona(330, chao=CQ, s=SQ, olhar=1, var=None)
    leo = A("leo", c5.LEO, 610, chao=CQ, s=SQ, olhar=1, var=None)
    chao_frente = fundo("quintal")()
    muro = c5.muro_quintal()
    muro.alpha_composite(chao_frente.crop((0, 800, W, H)), (0, 800))
    c5.jardim(muro)
    cl1 = Ator("clara", ficha(dict(c5.CLARA_SACO, olhar=1)), 1060, chao=CH - 30, s=0.76)
    XC2 = 1170  # onde ela para para despejar
    cld = A("clara", dict(c5.CLARA, pose=("segura", "segura"), olhar=1), 1060, chao=CH - 30, s=0.76, var=None)
    cl2 = A("clara", dict(c5.CLARA, pose=("tchau", "baixo"), olhar=-1, aceno=0), XC2, chao=CH - 30, s=0.76,
            var=lambda t, fala: {"aceno": int(round(18 * math.sin(t * 10) / 6) * 6)} if fala == 25 else None)
    p = plano(T4, fundo("quintal"), [dn, leo, camada_ator(muro), cl1, cld, cl2], corte="slide")
    t_vira = em(p, T[25][0] - 0.35)
    td0, td1 = em(p, EV["despeja"][0]), em(p, EV["despeja"][1])
    t_anda = td0 - 0.55  # ela anda até as plantas grandes e vira o saco de boca para baixo
    giros = {k: c5.saco_virando(k) for k in range(0, 126, 25)}
    cl1.mov = lambda t: (0, 0) if t < t_anda else None
    cld.mov = lambda t: ((XC2 - 1060) * ease((t - t_anda) / 0.5), anda(t, 11, 6) if t < t_anda + 0.5 else 0) if t_anda <= t < t_vira else None
    cld.var = lambda t, fala: {"objeto": giros[int(round(125 * ease((t - td0 + 0.1) / 0.4) / 25) * 25)]}
    cl2.mov = lambda t: (0, 0) if t >= t_vira else None
    t_some = em(p, T[26][1] + 0.1)
    espiar = lambda t, lag=0.0: (0, 330 * (1 - ease((t - 0.1 - lag) / 0.45)) + 420 * ease((t - t_some - lag) / 0.25))  # noqa: E731
    dn.mov = lambda t: espiar(t)
    leo.mov = lambda t: espiar(t, 0.1)
    saco_chao = Image.new("RGBA", (W, H))
    c4.saco_preto(saco_chao, lambda v: 1010 + v * 0.6, lambda v: CH - 20 + v * 0.6, 0.6, x=0, y=-200)
    BOCA = (XC2 + 150, 800)  # a boca do saco virado
    DEDO = (1575, CH - 52)

    def terra(img, t):
        d = ImageDraw.Draw(img)
        if td0 <= t < td1 + 0.15:
            for k in range(26):  # a terra caindo do saco no canteiro
                u = ((t - td0) * 1.7 + k * 0.137) % 1.0
                x = BOCA[0] + (1420 - BOCA[0]) * u + 30 * math.sin(k * 2.1)
                y = BOCA[1] + (CH - 60 - BOCA[1]) * u ** 2
                r = 7 + (k % 3) * 3
                d.ellipse([x - r, y - r, x + r, y + r], fill=(96, 60, 40), outline=(40, 26, 20), width=2)
        tq = td1 - 0.75  # o dedinho cai junto, no fim, sem ninguém notar
        if t >= tq:
            u = min(1.0, (t - tq) / 0.6)
            x = BOCA[0] + (DEDO[0] - BOCA[0]) * u
            y = BOCA[1] + (DEDO[1] - BOCA[1]) * u ** 2
            c5.dedinho(img, x, y, 0.5, ang=20 + 250 * (1 - u))
        if t >= t_vira:
            img.alpha_composite(saco_chao)
    p.extras_antes.append(terra)
    F(p, 19, bal(dn, 150, larg=640, dx=120))
    F(p, 20, bal(leo, 150, larg=700, dx=160))
    F(p, 21, bal(leo, 190, larg=440, dx=60))
    F(p, 22, bal(dn, 220, larg=320))
    F(p, 23, (1420, 300, (1200, 520), 600, 36))
    F(p, 24, bal(dn, 200, larg=480, dx=40))
    F(p, 25, (1400, 320, (1140, 520), 520, 36))
    F(p, 26, bal(leo, 150, larg=700, dx=160))
    vupt = onomatopeia("VUPT!", 100, cor=(250, 250, 250), angulo=-8)
    p.extras.append(lambda img, t: cola_pop(img, vupt, t - t_some - 0.05, 470, 430) if t >= t_some else None)
    T5 = EV["corte_calcada"][0] + 0.5
    fecha(p, T5)
    P.append(p)

    # ===== CENA 5: a calçada, o alívio... e as flores =====
    dn = dona(760, chao=CH - 10, s=0.74, olhar=1)
    leo = A("leo", c5.LEO, 1080, chao=CH - 10, s=0.74, olhar=-1)
    p = plano(T5, fundo("rua"), [leo, dn], corte="slide")
    dn.mov = lambda t: (-500 * (1 - ease(t / 1.2)), anda(t, 10, 7) if t < 1.2 else 0)
    leo.mov = lambda t: (-500 * (1 - ease(t / 1.2)), anda(t + 0.3, 10, 7) if t < 1.2 else 0)
    F(p, 27, bal(dn, 230, larg=680, dx=-40))
    ufa = onomatopeia("UFA!", 90, cor=(190, 232, 250), angulo=8)
    p.extras.append(lambda img, t: cola_pop(img, ufa, t - 0.3, 1380, 330) if t < 1.6 else None)
    T5b = EV["canteiro"][0] - 0.1
    fecha(p, T5b)
    P.append(p)

    # 5b: a câmera passeia pelo canteiro: flores ENORMES e, no meio, o dedinho
    def fundo_flores():
        img = fundo("quintal")()
        img.alpha_composite(c5.muro_quintal())
        img.alpha_composite(chao_frente.crop((0, 800, W, H)), (0, 800))
        c5.jardim(img, k=3.4)
        c5.dedinho(img, 1575, CH - 52, 0.62, ang=28)
        return img
    _FUNDOS["flores"] = None
    flores = lambda: (_FUNDOS.__setitem__("flores", _FUNDOS["flores"] or fundo_flores()), _FUNDOS["flores"].copy())[1]  # noqa: E731
    T5c = T[28][0] - 0.35
    p = plano(T5b, flores, [], corte="slide")
    fecha(p, T5c)
    dp = p.duracao
    def cam_flores(t):  # dona, 16/12/2026: da esquerda para a direita, passando pelas flores, até mostrar o dedo
        u = ease(t / (dp - 0.75))
        v = ease((t - (dp - 0.75)) / 0.45)
        return (1.75 + 0.5 * v, (550 + (1370 - 550) * u + (1500 - 1370) * v, 770 + 90 * v))
    p.zoom = cam_flores
    P.append(p)

    # 5c: a Dona volta e olha as flores por cima do muro
    dn = dona(420, chao=CQ + 110, s=1.0, olhar=1, var=None)
    muro2 = c5.muro_quintal()
    muro2.alpha_composite(chao_frente.crop((0, 800, W, H)), (0, 800))
    c5.jardim(muro2, k=3.4)
    c5.dedinho(muro2, 1575, CH - 52, 0.62, ang=28)
    p = plano(T5c, fundo("quintal"), [dn, camada_ator(muro2)])
    dn.mov = lambda t: (0, 380 * (1 - ease(t / 0.4)))
    F(p, 28, (900, 250, (560, 420), 520, 40))
    T_FINAL = T[29][0] - 0.17
    fecha(p, T_FINAL)
    P.append(p)

    # ===== TELA FINAL: a Dona para a câmera, emendada na inscrição =====
    T6 = EV["creditos"][1] - 0.55
    P.append(PlanoFuncao(tela_final(T_FINAL), T6 - T_FINAL, corte="slide", musica=0))

    # ===== CENA 6 (depois dos créditos): a fita "atualizada" =====
    def fundo_fita():
        img = fundo("sala_dia")()
        c5.fita_desenrolada(img)
        return img
    enz = A("enzo", dict(c5.ENZO_FERIAS, objeto=c5.lapis), 820, chao=CH - 20, s=0.7, olhar=-1, var=None)
    val = A("valentina", dict(c5.VALENTINA_FERIAS, objeto=c5.lapis), 1100, chao=CH - 20, s=0.7, olhar=-1, var=None)
    fd = c5.ficha_dona(olhar=1, pose=("tchau", "tchau"))
    dn = AtorG("dona_muda", lambda b: fd("aberta"), 300, chao=CH - 10, s=0.82)
    tdv = None
    p = plano(T6, fundo_fita, [dn, enz, val], corte="slide")
    tdv = em(p, EV["dona_ve_a_fita"][0] - 0.15)
    dn.mov = lambda t: None if t < tdv else (-700 * (1 - ease((t - tdv) / 0.35)), 0)
    dn.var = lambda t, fala: {"aceno": int(round(20 * math.sin(t * 18) / 5) * 5)}
    F(p, 30, bal(val, 210, larg=640, dx=60))
    ttr = em(p, EV["trombone"][0])
    nao = onomatopeia("MINHA NOVELA!", 96, cor=(255, 110, 110), angulo=-6)
    p.extras.append(lambda img, t: cola_pop(img, nao, t - ttr, 560, 180) if t >= ttr else None)
    if 31 in T:
        T7 = EV["pergunta"][0] + 0.12
        fecha(p, T7)
        P.append(p)
        P.append(PlanoFuncao(tela_pergunta(T7), TOTAL_AUDIO + 0.6 - T7, corte="slide", musica=0))
        return P
    fecha(p, TOTAL_AUDIO + 0.6)
    P.append(p)
    return P


def main():
    saida = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else "ep05.mp4"
    planos = episodio()
    lt, total = e1.linha_do_tempo(planos)
    for t0, p in lt:
        print(f"{t0:7.2f} s  {type(p).__name__:12s} {p.duracao:6.2f} s  falas {[f[0] for f in p.falas]}")
    print(f"duração total: {total:.2f} s ({total / 60:.1f} min); áudio aprovado: {TOTAL_AUDIO:.2f} s", flush=True)
    if "--quadro" in sys.argv:
        k = sys.argv.index("--quadro")
        for ts, arq in zip(sys.argv[k + 1::2], sys.argv[k + 2::2]):
            e1.quadro_em(lt, float(ts), {}).save(arq)
            print("ok", arq, flush=True)
        return
    if "--ate" in sys.argv:
        total = min(total, float(sys.argv[sys.argv.index("--ate") + 1]))
    n = int(total * FPS)
    n0 = int(float(sys.argv[sys.argv.index("--de") + 1]) * FPS) if "--de" in sys.argv else 0  # --de S: só o fim (sem som), para emendar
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
        for arq in partes + [lista]:
            os.remove(arq)
        print("ok (só o fim, sem som)", saida)
        return
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lista, "-i", AUDIO,
                    "-c:v", "copy", "-af", "apad", "-c:a", "aac", "-b:a", "192k", "-t", f"{n / FPS:.3f}", "-movflags", "+faststart", saida], check=True)
    for arq in partes + [lista]:
        os.remove(arq)
    print("ok", saida)


if __name__ == "__main__":
    main()
