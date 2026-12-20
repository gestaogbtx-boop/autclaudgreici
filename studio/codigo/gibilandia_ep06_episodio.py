"""Gibilândia City, episódio 6 "O Bilhete": o episódio inteiro, animado (1920x1080, 24 fps).

Mesmo motor dos Eps. 4 e 5. O som é o ÁUDIO APROVADO pela dona em 16/12/2026 (ep06/audio-ep06.wav, montado por
gibilandia_ep06_audio.py), usado inteiro; as cenas seguem os tempos de ep06/tempos-ep06.json.
Regras da dona neste episódio: a Dona Gibi DE BOBES em todas as cenas; ela não olha para a câmera (só na última fala,
na tela final); personagens sempre se mexendo.

Uso: python3 gibilandia_ep06_episodio.py <saida.mp4> [--ate SEGUNDOS] [--quadro SEGUNDO arquivo.png ...]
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
import gibilandia_ep04_episodio as E4  # noqa: E402,F401  (motor: PlanoT, AtorG, gesto)
import gibilandia_ep02_episodio as e2  # noqa: E402
import gibilandia_ep01_episodio as e1  # noqa: E402
import gibilandia_abertura as ga  # noqa: E402
import gibilandia_ep01 as ep  # noqa: E402
import gibilandia_ep01_anim as an  # noqa: E402
import gibilandia_ep04_capa as cp4  # noqa: E402
import gibilandia_ep05_cenas as c5  # noqa: E402
import gibilandia_ep06_cenas as c6  # noqa: E402
import gibilandia_ep06_capa  # noqa: E402,F401  (a capa com a Dona de roupa de musculação e o Pipoca)
import gibilandia_ep06_falas as F6  # noqa: E402
import gibilandia_fundos as gf  # noqa: E402
import gibilandia_personagens as gp  # noqa: E402
import gibilandia_selo_opcoes as so  # noqa: E402
import gibilandia_trailer as tr  # noqa: E402
import gibilandia_trailer_anim as ta  # noqa: E402
from gibilandia_ep01_episodio import W, H, FPS, SR, Ator, PlanoFuncao, ficha, onomatopeia, cola_pop, ease, boca_de  # noqa: E402
from gibilandia_ep04_episodio import AtorG, plano, fecha, em, A  # noqa: E402

TITULO = "O Bilhete"
AQUI = os.path.dirname(os.path.abspath(__file__))
EP = os.path.join(AQUI, "..", "gibilandia", "ep06")
AUDIO = os.path.join(EP, "audio-ep06.wav")
_TEMPOS = json.load(open(os.path.join(EP, "tempos-ep06.json")))
T = {int(k): v for k, v in _TEMPOS.items() if k.isdigit()}
EV = {k: v for k, v in _TEMPOS.items() if not k.isdigit()}
TOTAL_AUDIO = EV["fim"][1]
CH = c6.CH
CAPA_MODELO, CAPA_COR = "etiqueta", ((70, 150, 230), (130, 190, 246))  # dona, 16/12/2026: a placa é SEMPRE a do Ep. 2 (cabe título comprido); aqui em fundo azul
TEXTOS = {f[0]: (f[1], f[2]) for f in F6.FALAS if f[0] in T}


def prepara_vozes():
    r = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", AUDIO, "-ar", str(SR), "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True)
    x = np.frombuffer(r.stdout, np.float32).copy()
    e1.FALAS = {n: (n, 0, q, t, t) for n, (q, t) in TEXTOS.items()}
    e1._VOZ.clear()
    e1._NIVEIS.clear()
    for n in TEXTOS:
        e1._VOZ[n] = x[int(T[n][0] * SR): int(T[n][1] * SR)]


def F(p, n, balao=None):
    antes = T[n][0] - p.t0 - p.t
    assert antes >= -1e-6, (n, antes)
    return p.fala(n, antes=max(0, antes), balao=balao)


_FUNDOS = {}


def fundo(nome, depois=None):
    """O cenário c6.fundo_<nome>(), mais o que o plano põe por cima dele (depois(img))."""
    def f():
        if nome not in _FUNDOS:
            img = getattr(c6, "fundo_" + nome)()
            if depois:
                depois(img)
            _FUNDOS[nome] = img
        return _FUNDOS[nome].copy()
    return f


def falando(pose, braco=1, olhar=None, extra=None):
    """var de quem tem as mãos ocupadas: quando fala, o braço livre (braco: -1 esquerdo, 1 direito) sobe e balança."""
    i = 0 if braco == -1 else 1

    def var(t, fala):
        if fala is None:
            return dict(extra) if extra else None
        q = list(pose)
        q[i] = "tchau"
        d = {"pose": tuple(q), "aceno": int(round((24 + 20 * math.sin(t * 7.5)) / 5) * 5)}
        if extra:
            d.update(extra)
        return d
    return var


def dona(x, chao=CH, s=0.72, olhar=1, pose=("segura", "segura"), objeto=None, var="auto", sentada=False, braco=None):
    a = AtorG("dona", c6.ficha_dona(pose=pose, objeto=objeto, olhar=olhar, sentada=sentada), x, chao=chao, s=s)
    if var == "auto":
        if objeto is not None or sentada:
            a.var = falando(pose, braco or (1 if olhar >= 0 else -1))
        else:
            a.var = E4.gesto(pose, olhar, False)
    else:
        a.var = var
    return a


def virada(a, sq=0.8, ang=-4):
    """dona, 16/12/2026: a Dona andando fica um pouco DE LADO, no sentido da rua (o corpo mais estreito e inclinado
    para a frente). ang < 0: inclina para a direita."""
    orig, feitos = a.sprite, {}
    a._sq, a._ang = sq, ang

    def sp(b):
        spr, (ox, oy) = orig(b)
        if id(spr) not in feitos:
            im = spr.resize((max(1, int(spr.width * sq)), spr.height), Image.LANCZOS)
            nox = a.x + (ox - a.x) * sq
            im2 = im.rotate(ang, resample=Image.BICUBIC, expand=True)
            dx, dy = (im2.width - im.width) / 2, (im2.height - im.height) / 2
            feitos[id(spr)] = (im2, (nox - dx - (im.height / 2) * math.sin(math.radians(ang)), oy - dy), spr)
        return feitos[id(spr)][:2]
    a.sprite = sp
    return a


def camada_ator(img):
    bb = img.getbbox()
    spr = (img.crop(bb), (bb[0], bb[1]))
    return Ator("_cenario", sprites=lambda b: spr)


def anda(t, vel=9, alt=8):
    return -abs(math.sin(t * vel)) * alt


def bal(a, y, larg=560, dx=0, size=38, py=None, desce=0):
    hx, hy = a.cabeca()
    hy += desce
    return (min(max(hx + dx, larg / 2 + 30), W - larg / 2 - 30), y, (hx, (hy - 30) if py is None else py), larg, size)


def entre(t0, t1, mov=None):
    """O ator só aparece de t0 a t1 (tempo do plano); mov(t) dá o deslocamento."""
    return lambda t: ((mov(t) if mov else (0, 0)) if t0 <= t < t1 else None)


# ---------------- a rua andando junto com a Dona ----------------
_PANO = {}


def rua_andando(x_ini, vel):
    def f(img, t):
        if "p" not in _PANO:
            _PANO["p"] = c6.panorama_rua()
        pano = _PANO["p"]
        x = int(min(max(x_ini + vel * t, 0), pano.width - W))
        img.paste(pano.crop((x, 0, x + W, H)))
    return f


def gato_na_guia(dn, x_gato, chao, s=0.62, lag=0.0):
    """O Pipoca deitado, arrastado pela guia que sai da mão esquerda da Dona (o braço estendido para trás)."""
    def f(img, t):
        dxy = dn.mov(t) if dn.mov else (0, 0)
        if dxy is None:
            return
        tranco = 10 * math.sin(t * 9 + lag) ** 2
        g = c6.pipoca_deitado(img, x_gato + dxy[0] + tranco, chao, s, puxado=math.sin(t * 9))
        sq, ang = getattr(dn, "_sq", 1.0), getattr(dn, "_ang", 0)
        mao = (dn.x + dxy[0] - (66 + 187) * dn.s * sq - 350 * dn.s * math.sin(math.radians(ang)), dn.chao + dxy[1] - 350 * dn.s)
        c6.guia(img, mao, g)
    return f


SALAO_PEQ = (110, 0, 0.56)  # o salão encolhido durante o quadro: x da esquerda e escala


# ---------------- o quadro menor (mudo): o que aconteceu de verdade no salão ----------------
def quadro_priscila(t_abre, t_fecha, t_fala0, t_fala1, pos=(1030, 24), tam=(630, 410), amplia=1.3):
    """No ritmo da fala da Leila: a Priscila conversa animada, tapa a boca de repente, fica vermelha e aponta outro esmalte."""
    larg, alt = tam
    VERM = (250, 150, 140)

    def cena(estado, boca):
        L = Image.new("RGBA", (larg, alt), c6.ROSA_SALAO + (255,))
        d = ImageDraw.Draw(L)
        for x in range(0, larg, 80):
            d.rectangle([x, 0, x + 38, alt], fill=(252, 220, 232))
        c6.prateleira(L, 30, 250, 150)
        f = dict(c6.PRISCILA)
        if estado == "fala":
            f.update(pose=("cintura", "tchau"), aceno=10 if boca == "aberta" else 30, boca={"fechada": "sorriso", "meia": "o", "aberta": "aberta"}[boca])
        elif estado == "trava":
            f.update(pose=("camera", "camera"), sobrancelha=26)
        elif estado == "vermelha":
            f.update(pose=("camera", "camera"), sobrancelha=26, pele=VERM)
            f["detalhes_frente"] = [c5.decote(VERM, "V")]
        else:  # aponta outro esmalte
            f.update(pose=("estende", "cintura"), pele=VERM, boca="o", olhar=-1)
            f["detalhes_frente"] = [c5.decote(VERM, "V")]
        gp.pessoa(L, 340, alt + 250, 0.82, f)
        # a mesinha da manicure, na frente dela, com os vidrinhos de esmalte
        from gibilandia_personagens import peca, INK
        peca(L, lambda m: m.rounded_rectangle([150, alt - 80, larg + 20, alt + 30], 16, fill=255), (250, 248, 240), ow=5)
        for k, c in enumerate(((220, 40, 60), (240, 120, 180), (160, 110, 230), (250, 190, 70))):
            x = 196 + k * 50
            peca(L, lambda m, x=x: m.rounded_rectangle([x - 15, alt - 122, x + 15, alt - 78], 8, fill=255), c, ow=3)
            peca(L, lambda m, x=x: m.rectangle([x - 6, alt - 146, x + 6, alt - 122], fill=255), (40, 40, 50), ow=3)
        Q = Image.new("RGBA", (larg + 40, alt + 40))
        from PIL import ImageDraw as ID
        m = Image.new("L", (larg, alt), 0)
        ID.Draw(m).rounded_rectangle([0, 0, larg - 1, alt - 1], 34, fill=255)
        dq = ID.Draw(Q)
        dq.rounded_rectangle([0, 0, larg + 39, alt + 39], 50, fill=INK)
        dq.rounded_rectangle([7, 7, larg + 32, alt + 32], 44, fill=(255, 250, 240))
        Q.paste(L, (20, 20), m)
        dq.rounded_rectangle([20, 20, larg + 19, alt + 19], 34, outline=INK, width=5)
        return Q
    _cache = {}

    def f(img, t):
        if not (t_abre <= t < t_fecha):
            return
        u = (t - t_fala0) / max(0.1, t_fala1 - t_fala0)
        if u < 0.47:
            ciclo = int(t * 9) % 4
            chave = ("fala", ("aberta", "meia", "fechada", "meia")[ciclo])
        elif u < 0.63:
            chave = ("trava", "fechada")
        elif u < 0.80:
            chave = ("vermelha", "fechada")
        else:
            chave = ("aponta", "fechada")
        if chave not in _cache:
            _cache[chave] = cena(*chave)
        q = _cache[chave]
        k = an.pop(t - t_abre) * (1 - ease((t - (t_fecha - 0.2)) / 0.2))
        if k <= 0.02:
            return
        # dona, 16/12/2026: o salão diminui e vai para baixo; o quadro da Priscila, maior, fica em cima
        e = min(1.0, k)
        z = 1 - (1 - SALAO_PEQ[2]) * e
        cena_s = img.resize((int(W * z), int(H * z)), Image.BICUBIC)
        x0, y0 = int(SALAO_PEQ[0] * e), int(H - cena_s.height)
        # em volta, a parede e o chão do salão continuam (dona, 17/12/2026: "a parede completa em vez desse rosa único")
        dw = ImageDraw.Draw(img)
        dw.rectangle([0, 0, W, H], fill=c6.ROSA_SALAO + (255,))
        passo = 110 * z
        xk = x0 - passo * (int(x0 / passo) + 1)
        while xk < W:
            dw.rectangle([xk, 0, xk + 52 * z, H], fill=(252, 220, 232))
            xk += passo
        yc = y0 + 880 * z
        dw.rectangle([0, yc, W, H], fill=(236, 226, 214))
        dw.line([(0, yc), (W, yc)], fill=(24, 24, 30), width=max(3, int(6 * z)))
        img.paste(cena_s, (x0, y0))
        k *= amplia
        q = q.resize((max(1, int(q.width * k)), max(1, int(q.height * k))), Image.BICUBIC)
        cx, cy = pos[0] + (larg + 40) * amplia / 2, pos[1] + (alt + 40) * amplia / 2
        img.alpha_composite(q, (int(cx - q.width / 2), int(cy - q.height / 2)))
    return f


# ---------------- tela final: a Dona com o Pipoca no colo convida para o Gibizeira ----------------
def tela_final(t0, n=42):
    T_VOZ, d_voz = T[n][0] - t0, T[n][1] - T[n][0]
    t1 = T_VOZ + d_voz * 0.34  # o clique no "inscreva-se"
    t2 = T_VOZ + d_voz * 0.70  # o sininho
    donas = {}
    for b in ("fechada", "meia", "aberta"):
        L = Image.new("RGBA", (1400, 1900))
        gp.pessoa(L, 700, 1850, 1.55, c6.ficha_dona(olhar=0, pose=("segura", "segura"), objeto=gf.pipoca_colo)(b))
        donas[b] = L.crop(L.getbbox())
    CX, BY = 1290, 800
    # dona, 16/12/2026: encerramento com cara de SHOW (o Gibizeira): palco, cortina vermelha, holofotes e letreiro de luzes;
    # um escrito só ("SÁBADO TEM GIBIZEIRA!", o nome em vermelho) e sem o "ative o sininho"
    sabado = onomatopeia("SÁBADO TEM", 84, cor=(255, 214, 60), angulo=0)
    gibizeira = onomatopeia("GIBIZEIRA!", 128, cor=(226, 34, 44), angulo=0)
    botao = e2.botao_reto("INSCREVA-SE", (228, 30, 36))
    inscrito = e2.botao_reto("INSCRITO", (120, 120, 130))
    PL = (830, 250, 1750, 640)  # o letreiro, baixo e justo no escrito (dona, 16/12/2026)
    from gibilandia_personagens import peca, INK

    def palco():
        img = Image.new("RGBA", (W, H), (44, 22, 60, 255))
        d = ImageDraw.Draw(img)
        d.rectangle([0, 0, W, 700], fill=(58, 28, 76))
        luz = Image.new("RGBA", (W, H))
        dl = ImageDraw.Draw(luz)
        for x0, x1 in ((300, 410), (1620, 1290)):  # os holofotes
            dl.polygon([(x0 - 30, -20), (x0 + 30, -20), (x1 + 420, 900), (x1 - 420, 900)], fill=(255, 236, 170, 46))
        img.alpha_composite(luz)
        d = ImageDraw.Draw(img)
        d.rectangle([0, 880, W, H], fill=(150, 96, 60), outline=INK, width=8)  # o tablado
        for x in range(-200, W + 200, 240):
            d.line([(x, 880), (x - 120, H)], fill=(110, 68, 42), width=5)
        for sx in (0, 1):  # a cortina vermelha, dos dois lados
            for k in range(4):
                x0 = k * 70 if sx == 0 else W - (k + 1) * 70
                peca(img, lambda m, x0=x0: m.rectangle([x0, -20, x0 + 70, 900], fill=255), (200, 30, 44) if k % 2 == 0 else (160, 20, 36), ow=5)
            xb = 280 if sx == 0 else W - 280
            peca(img, lambda m, xb=xb: m.ellipse([xb - 46, 520, xb + 46, 580], fill=255), (250, 200, 70), ow=5)
        peca(img, lambda m: m.rectangle([-20, -20, W + 20, 70], fill=255), (160, 20, 36), ow=8)  # o bandô
        d = ImageDraw.Draw(img)
        for x in range(0, W + 1, 160):
            d.pieslice([x - 80, 0, x + 80, 140], 0, 180, fill=(200, 30, 44), outline=INK, width=6)
        peca(img, lambda m: m.rounded_rectangle(PL, 40, fill=255), (255, 244, 214), ow=8)
        return img
    fundo_palco = palco()

    def lampadas(img, t):  # as lâmpadas do letreiro, piscando em volta
        d = ImageDraw.Draw(img)
        x0, y0, x1, y1 = PL
        pts = [(x, y0) for x in range(x0 + 40, x1 - 20, 70)] + [(x1, y) for y in range(y0 + 50, y1 - 20, 70)] \
            + [(x, y1) for x in range(x1 - 40, x0 + 20, -70)] + [(x0, y) for y in range(y1 - 50, y0 + 20, -70)]
        for k, (x, y) in enumerate(pts):
            acesa = (k + int(t * 5)) % 3 != 0
            d.ellipse([x - 17, y - 17, x + 17, y + 17], fill=(255, 255, 255) if acesa else (176, 176, 190), outline=INK, width=4)

    def f(t, d):
        img = fundo_palco.copy()
        lampadas(img, t)
        dn = donas[boca_de(n, t - T_VOZ) if T_VOZ <= t < T_VOZ + d_voz else "fechada"]
        alto = int(dn.height * 0.74)
        img.alpha_composite(dn, (430 - dn.width // 2, H - alto), (0, 0, dn.width, alto))
        img = ep.acabamento(img)
        if t >= 0.15:
            cola_pop(img, sabado, t - 0.15, 1290, 360)
        if t >= 0.35:
            cola_pop(img, gibizeira, t - 0.35, 1290, 510)
        s = an.pop(t - 0.6)
        aperto = 0 <= t - t1 < 0.18
        b = inscrito if t >= t1 else botao
        if s > 0.02:
            sc = s * (0.92 if aperto else 1.0) * 1.2
            bb = b.resize((max(1, int(b.width * sc)), max(1, int(b.height * sc))), Image.BICUBIC)
            tr.cola(img, bb, CX, BY)
        if t1 - 1.0 < t < t1 + 1.2:
            k = ease((t - (t1 - 1.0)) / 0.9)
            e2.seta_mouse(img, 1900 + (CX + 60 - 1900) * k, 1100 + (BY + 10 - 1100) * k, aperto, 0.9)
        return img
    return f


# ---------------- o episódio ----------------

def episodio():
    P = []
    prepara_vozes()
    vazio = lambda: Image.new("RGBA", (W, H), (120, 190, 240, 255))  # noqa: E731

    # ===== capa no primeiro segundo =====
    capa_img = cp4.capa(CAPA_MODELO, CAPA_COR, numero=6, titulo=TITULO).convert("RGBA")
    P.append(PlanoFuncao(lambda t, d: capa_img.copy(), 0.6, corte="seco", musica=0))

    # ===== CENA 1: a caminhada matinal, o Pipoca arrastado na guia =====
    T_VIN = EV["vinheta"][0]
    S1, C1 = 0.74, CH - 6
    t_vira = T[2][0] - 0.25 - 0.6  # até o miado ela olha para trás, para o gato; depois, para a frente
    andar = lambda t: (0, anda(t, 8, 9))  # noqa: E731
    # dona, 17/12/2026: ela anda DE FRENTE, então a rua também é vista de frente (vem do fundo até a câmera);
    # o Pipoca vem arrastado atrás dela, pela guia que sai da mão esquerda
    XD1 = 1000
    dn_a = dona(XD1, chao=C1, s=S1, olhar=-1, pose=("baixo", "baixo"), var=falando(("baixo", "baixo"), 1))
    dn_b = dona(XD1, chao=C1, s=S1, olhar=1, pose=("baixo", "baixo"), var=falando(("baixo", "baixo"), 1))
    dn_a.mov = entre(0, t_vira, andar)
    dn_b.mov = entre(t_vira, 1e9, andar)
    p = plano(0.6, vazio, [dn_a, dn_b])

    def gato_atras(img, t):
        tranco = 8 * math.sin(t * 8) ** 2
        g = c6.pipoca_deitado(img, XD1 - 170, 880 + tranco, 0.5, puxado=math.sin(t * 8))
        c6.guia(img, (XD1 - 96 * S1, C1 - 262 * S1 + anda(t, 8, 9)), g)
    p.anim = (c6.rua_de_frente, gato_atras)
    b1 = (1340, 200, (XD1, C1 - 600 * S1 - 60), 700, 38)
    for n in (1, 2, 3, 4):
        F(p, n, b1)
    tm = em(p, EV["miado_1"][0])
    miau = onomatopeia("MIAU.", 84, cor=(255, 170, 60), angulo=-8)
    p.extras.append(lambda img, t: cola_pop(img, miau, t - tm, 700, 760) if 0 <= t - tm < 1.3 else None)
    fecha(p, T_VIN)
    P.append(p)

    # ===== ABERTURA (a vinheta está no áudio) =====
    f, d = ga.abertura(6, TITULO, selo=so.ajusta(cp4.selo_ep(CAPA_MODELO, 6, TITULO)), pos_selo="g")
    d = min(d, T[5][0] - 0.04 - T_VIN)
    P.append(PlanoFuncao(f, d, corte="slide", musica=0))
    t = T_VIN + d

    # ===== CENA 2: a vitrine do salão; a Leila chama pelo vidro =====
    SI, CI = 0.56, 828  # quem está lá dentro, atrás do vidro

    def dentro_vitrine(img):
        c6.sacola_guxi(img, 890, 798, 0.5)
        c6.bolsa_grife(img, 836, 796, 0.52)
        c6.cliente_de_perfil(img, 700, CI, SI)
    # dona, 17/12/2026: a Leila acena com a mão LIVRE (o pente fica na outra); a cliente, de lado, virada para ela
    leila = A("leila", dict(c6.LEILA, pose=("segura", "tchau")), 420, chao=CI, s=SI, olhar=1,
              var=lambda t, fala: {"aceno": int(round(30 * math.sin(t * 11) / 5) * 5)})
    SD2, CD2 = 0.8, CH - 4
    dn_b = dona(1500, chao=CD2, s=SD2, olhar=-1, pose=("estende", "baixo"), var=falando(("estende", "baixo"), 1))
    p = plano(t, fundo("vitrine", dentro_vitrine), [leila, camada_ator(c6.frente_salao()), dn_b], corte="slide")
    p.extras_antes.append(gato_na_guia(dn_b, 1030, CH + 12, s=0.68))
    F(p, 5, (440, 366, (430, 480), 420, 34))
    F(p, 6, (1500, 190, (1500, CD2 - 600 * SD2 - 60), 560, 38))
    T3 = (T[6][1] + T[7][0]) / 2
    fecha(p, T3)
    P.append(p)

    # ===== CENA 3: dentro do salão; o quadro menor mostra a Priscila =====
    SS, CS = 0.8, 1010
    XD = 300  # a Dona sentada à mesinha, com o Pipoca no colo

    def dentro_salao(img):
        c6.cadeirinha(img, XD, CS, SS)
    dn = dona(XD, chao=CS, s=SS, olhar=1, pose=("segura", "segura"), objeto=gf.pipoca_colo, sentada=True, braco=1)
    XL = c6.CAD_X - 250
    leila = A("leila", dict(c6.LEILA, pose=("segura", "tchau"), objeto=c6.pente), XL, chao=1000, s=SS, olhar=-1,
              var=lambda t, fala: {"aceno": int(round((14 + 16 * math.sin(t * 6)) / 4) * 4)})  # penteia sem parar, falando ou não
    # dona, 16/12/2026: a cliente fica DE COSTAS, só a cabeleira; o rosto dela aparece no espelho. A Leila de pé, do lado.
    costas = Image.new("RGBA", (W, H))
    c6.cliente_de_costas(costas, c6.CAD_X, c6.CAD_CH, SS)
    frente = Image.new("RGBA", (W, H))
    c6.mesinha(frente)
    c6.compras_cliente(frente)
    reflexo = {e: c6.cliente_no_espelho(e) for e in ("normal", "arregalada")}
    t_arreg = [1e9]
    p = plano(T3, fundo("salao", dentro_salao), [dn, camada_ator(costas), leila, camada_ator(frente)], corte="slide")
    p.anim = (lambda img, t: img.alpha_composite(reflexo["arregalada" if t >= t_arreg[0] else "normal"]),)
    t_arreg[0] = em(p, T[12][0])
    mx, my = c6.MESA
    tx = em(p, EV["xicara"][0] - 1.6)

    def cafe(img, t):  # a xícara na mesa, fumegando; no fim, parada no ar, na mão da Dona
        if t >= tx:
            k = ease((t - tx) / 0.3)
            x, y = mx - 40 + (XD + 150 - (mx - 40)) * k, my - 4 + (CS - 420 * SS - (my - 4)) * k
        else:
            x, y = mx - 40, my - 4
        c6.xicara_mesa(img, x, y, 1.0)
        c6.fumaca(img, x, y - 50, t)
    p.extras_antes.append(cafe)
    dn.var = lambda t, fala, v=dn.var: ({"pose": ("segura", "tchau"), "aceno": 26} if t >= tx else v(t, fala))
    hd = (XD, CS - (600 - 70) * SS)  # a cabeça da Dona sentada
    bd = lambda larg=560: (max(XD + 120, larg / 2 + 30), 170, (hd[0], hd[1] - 60), larg, 38)  # noqa: E731
    bl = lambda larg=600, x=740: (x, 150, (XL, 1000 - 600 * SS - 30), larg, 38)  # noqa: E731
    F(p, 7, bl(520))
    F(p, 8, bd(620))
    F(p, 9, bl(600))
    F(p, 10, bd(520))
    F(p, 11, (500, 200, (SALAO_PEQ[0] + XL * SALAO_PEQ[2], H - (H - (1000 - 600 * SS - 30)) * SALAO_PEQ[2]), 800, 36))
    p.extras.append(quadro_priscila(em(p, T[11][0] - 0.2), em(p, T[11][1] + 0.3), em(p, T[11][0]), em(p, T[11][1])))
    F(p, 12, bd(460))
    F(p, 13, bl(680))
    F(p, 14, bd(700))
    F(p, 15, bl(600))
    hmm = onomatopeia("HMMM...", 84, cor=(190, 232, 250), angulo=-6)
    p.extras.append(lambda img, t: cola_pop(img, hmm, t - tx - 0.2, 420, 150) if t >= tx + 0.2 else None)
    T4 = (T[15][1] + T[16][0]) / 2 + 0.05
    fecha(p, T4)
    P.append(p)

    # ===== CENA 4: a frente da mansão; os gêmeos de castigo e o Richard que sabe torcer pano =====
    SM, CM = 0.7, CH + 36
    t_fred = [0.0]
    fredc = e2.cabeca_fred(170)

    def carro_e_fred(img, t):
        k = max(0.0, min(1.0, (t - t_fred[0]) / 0.22)) * (1 - max(0.0, min(1.0, (t - t_fred[0] - 1.05) / 0.2)))
        if k > 0:  # a cabeleira ruiva do Fred sobe atrás do carro, olha e some
            topo = c6.CARRO[1] - 226 * 2.5
            cam = Image.new("RGBA", img.size, (0, 0, 0, 0))
            cam.alpha_composite(fredc, (int(c6.CARRO[0] + 40 - fredc.width / 2), int(topo + 20 - k * fredc.height * 0.8)))
            img.alpha_composite(cam)
        c6.carro(img)
        c6.balde(img, 925, CH + 72, 0.8)
    enzo = A("enzo", c6.ENZO, 556, chao=CM, s=SM, olhar=1, var=None)
    val = A("valentina", c6.VALENTINA, 800, chao=CM, s=SM, olhar=-1, var=None)
    PANO_SOLTO, PANO_TORCIDO = c6.pano(0.0), c6.pano(1.0)
    ric = A("richard", c6.RICHARD, 1090, chao=CM + 6, s=SM + 0.02, olhar=-1, var=None)
    dn = dona(190, chao=CM, s=SM + 0.02, olhar=1, pose=("segura", "segura"), objeto=gf.pipoca_colo, braco=1)
    p = plano(T4, fundo("mansao"), [enzo, val, ric, dn], corte="slide")
    p.anim = (carro_e_fred,)
    t_fecha_agua = em(p, T[25][0] + 1.7)
    p.extras_antes.append(lambda img, t: c6.mangueira(img, t, aberta=t < t_fecha_agua))
    t18, t19, t20 = em(p, T[18][0]), em(p, T[19][0]), em(p, T[20][0])
    t_dona = t19 - 0.2  # a Dona chega quando o Richard responde lá de dentro
    dn.mov = lambda t: None if t < t_dona else (-520 * (1 - ease((t - t_dona) / 1.3)), anda(t, 9, 8) if t < t_dona + 1.3 else 0)

    def var_val(t, fala):
        o = 1 if t18 - 0.2 <= t < t20 - 0.2 else -1  # grita para o pai (lá dentro) e depois fala com a Dona
        if fala is None:
            return {"olhar": o, "pose": ("cintura", "baixo") if (t % 5.0) < 3.2 else ("baixo", "cintura")}
        lado = ("tchau", "baixo") if o < 0 and fala == 16 else ("cintura", "tchau") if o > 0 else ("tchau", "cintura")
        return {"olhar": o, "pose": lado, "aceno": int(round((24 + 20 * math.sin(t * 7.5)) / 5) * 5)}
    val.var = var_val
    t17 = em(p, T[17][0])
    t_enzo_fecha = t_fecha_agua - 0.5

    def var_enzo(t, fala):  # o Enzo fica olhando a esponja; no "Castigo." levanta os olhos; no fim larga tudo e fecha a mangueira
        if t_enzo_fecha <= t < t_fecha_agua + 0.8:
            return {"pose": ("estende", "baixo"), "olhar": -1}
        if fala == 17:
            return {"olhar": 1, "sobrancelha": 14}
        return {"olhar": 0 if (t % 4.0) < 3.0 else 1}
    enzo.var = var_enzo
    t_ric = em(p, EV["richard_chega"][0] - 1.2)
    t26a, t26b = em(p, T[26][0]), em(p, T[26][1] + 0.4)
    t_sai = em(p, T[30][1] + 0.05)

    def mov_ric(t):
        if t < t_ric:
            return None
        if t >= t_sai:
            k = (t - t_sai) / 1.6
            return (900 * ease(k), anda(t, 6, 4)) if k < 1 else None
        k = ease((t - t_ric) / 1.2)
        return (760 * (1 - k), anda(t, 8, 6) if k < 1 else 0)
    ric.mov = mov_ric

    def var_ric(t, fala):
        if t >= t_sai:
            return {"olhar": 1, "pose": ("baixo", "baixo")}
        if t26a - 0.3 <= t < t26b:  # pega o pano e torce, até a última gota
            torce = t >= t26a + 0.5
            return {"pose": ("segura", "segura"), "objeto": PANO_TORCIDO if torce else PANO_SOLTO, "olhar": -1}
        if fala == 25:  # a bronca no Enzo
            return {"olhar": -1, "pose": ("tchau", "cintura"), "aceno": int(round((20 + 14 * math.sin(t * 7)) / 5) * 5)}
        if fala is not None:
            return {"pose": ("cintura", "tchau"), "aceno": int(round((20 + 12 * math.sin(t * 5)) / 4) * 4)}  # gesto calmo, de quem faz pose
        return {"pose": ("cintura", "baixo") if (t % 6.0) < 4.0 else ("cintura", "cintura")}
    ric.var = var_ric

    def gotas(img, t):
        if t26a + 0.5 <= t < t26b:
            d_ = ImageDraw.Draw(img)
            xr = ric.x
            for k in range(7):
                u = ((t - t26a) * 1.8 + k * 0.143) % 1.0
                x = xr - 40 + k * 14
                y = CM - 290 * (SM + 0.02) + u * 190
                d_.ellipse([x - 6, y - 8, x + 6, y + 8], fill=(150, 210, 250), outline=(60, 120, 200), width=2)
    p.extras_antes.append(gotas)
    bv = lambda larg, dx=0: bal(val, 200, larg=larg, dx=dx)  # noqa: E731
    bdn = lambda larg, dx=120: bal(dn, 210, larg=larg, dx=dx, py=CM - 600 * (SM + 0.02) - 70)  # noqa: E731
    br = lambda larg, dx=120, y=170: bal(ric, y, larg=larg, dx=dx)  # noqa: E731
    F(p, 16, bv(700))
    F(p, 17, bal(enzo, 290, larg=300))
    F(p, 18, bv(640, 60))
    F(p, 19, (1600, 300, (1915, 560), 520, 38))  # a voz vem do lado por onde ele vai chegar (dona, 17/12/2026)
    F(p, 20, bv(700, 40))
    F(p, 21, bdn(640, 200))
    F(p, 22, br(700, 160))
    F(p, 23, bdn(480, 140))
    F(p, 24, br(760, 200))
    F(p, 25, br(760, 200))
    F(p, 26, br(640, 220))
    F(p, 27, bdn(520, 160))
    F(p, 28, br(660, 180))
    F(p, 29, bdn(460, 140))
    F(p, 30, br(360, 60, y=230))
    t_fred[0] = em(p, T[30][0] + 0.15)
    T5 = T[31][0] - 0.1
    fecha(p, T5)
    P.append(p)

    # ===== CENA 5: indo embora, o Pipoca no colo, pensando alto =====
    dn = dona(XD1, chao=C1, s=S1 + 0.04, olhar=-1, pose=("segura", "segura"), objeto=gf.pipoca_colo, braco=-1)
    dn.mov = andar
    p = plano(T5, vazio, [dn], corte="slide")
    p.anim = (c6.rua_de_frente,)
    b5 = (1000, 170, (XD1, C1 - 600 * (S1 + 0.04) - 60), 820, 36)
    for n in (31, 32, 33):
        F(p, n, b5)
    T6 = T[34][0] - 0.12
    fecha(p, T6)
    P.append(p)

    # ===== CENA 6: a calçada da casa 12; o Léo e a Bia de cadeira de praia e chimarrão =====
    S6, C6 = 0.8, CH - 6
    XB, XL6, XD6 = 1180, 1520, 640

    def calcada12(img):
        for x in (XB, XL6):
            c6.cadeira_praia(img, x, C6, S6)
    t_ent, t_cuia, t_dev, t_olham = [0.0], [0.0], [0.0], [1e9]
    chega = lambda t: (-1250 * (1 - ease(t / 1.1)), anda(t, 9, 8) if t < 1.1 else 0)  # noqa: E731
    # dona, 17/12/2026: ela chega PERTO da Bia para entregar o gato, e depois dá uns passos para trás
    XG = XB - 250
    d_gato = dona(XG, chao=C6, s=S6 - 0.04, olhar=1, pose=("segura", "segura"), objeto=gf.pipoca_colo, braco=-1)
    d_livre = dona(XD6, chao=C6, s=S6 - 0.04, olhar=1, pose=("baixo", "estende"), var=None)
    d_cuia = dona(XD6, chao=C6, s=S6 - 0.04, olhar=1, pose=("segura", "segura"), objeto=c6.cuia, braco=-1)
    d_fim = dona(XD6, chao=C6, s=S6 - 0.04, olhar=1, pose=("cintura", "baixo"))
    d_gato.mov = lambda t: chega(t) if t < t_ent[0] else None
    def recua(t):
        if not t_ent[0] <= t < t_cuia[0]:
            return None
        u = t - t_ent[0]
        if u < 0.5:
            return (XG - XD6, 0)
        if u < 1.2:
            return ((XG - XD6) * (1 - ease((u - 0.5) / 0.7)), anda(t, 9, 7))
        return (0, 0)
    d_livre.mov = recua
    d_cuia.mov = lambda t: (0, 0) if t_cuia[0] <= t < t_dev[0] else None
    d_fim.mov = lambda t: (0, 0) if t >= t_dev[0] else None
    sust = lambda t, olhar: {"olhar": olhar, "sobrancelha": 26, "boca": "o"} if t >= t_olham[0] else None  # noqa: E731
    # com o Pipoca no colo, o decote da Bia vai por baixo do gato (senão "dá erro" no rosto dele; dona, 17/12/2026)
    BIA_GATO = dict(c6.BIA, detalhes_frente=list(c6.BIA["detalhes_frente"])[:-1],
                    detalhes_tronco=list(c6.BIA.get("detalhes_tronco", [])) + [c6.BIA["detalhes_frente"][-1]])
    bia_a = A("bia", dict(c6.BIA, sentado=True, pose=("segura", "segura"), olhar=-1), XB, chao=C6, s=S6, var=None)
    bia_b = A("bia", dict(BIA_GATO, sentado=True, pose=("segura", "segura"), olhar=-1, objeto=gf.pipoca_colo), XB, chao=C6, s=S6,
              var=lambda t, fala: sust(t, 1))
    bia_a.mov = lambda t: (0, 0) if t < t_ent[0] else None
    bia_b.mov = lambda t: (0, 0) if t >= t_ent[0] else None
    LEO_S = dict(c6.LEO, sentado=True, olhar=-1)
    leo_c = A("leo", dict(LEO_S, pose=("segura", "segura"), objeto=c6.cuia), XL6, chao=C6, s=S6,
              var=lambda t, fala: sust(t, -1) or ({"pose": ("segura", "tchau"), "aceno": 20} if fala is not None else None))
    # dona, 17/12/2026: o Léo LEVANTA e leva a cuia até a Dona ("experimenta um pouco disso"), em vez de jogar de longe
    XLP = XD6 + 250
    LEO_P = dict(c6.LEO, olhar=-1)
    t_lev, VAI = [0.0], 0.8
    leo_vai = A("leo", dict(LEO_P, pose=("segura", "segura"), objeto=c6.cuia), XLP, chao=C6, s=S6, var=None)
    leo_p = A("leo", dict(LEO_P, pose=("cintura", "baixo")), XLP, chao=C6, s=S6,
              var=lambda t, fala: {"pose": ("cintura", "tchau"), "aceno": int(round((20 + 16 * math.sin(t * 7)) / 4) * 4)} if fala is not None else None)
    leo_volta = A("leo", dict(LEO_P, pose=("segura", "segura"), objeto=c6.cuia, olhar=1), XLP, chao=C6, s=S6, var=None)
    leo_c.mov = lambda t: (0, 0) if (t < t_lev[0] or t >= t_dev[0] + VAI) else None
    leo_vai.mov = lambda t: ((XL6 - XLP) * (1 - ease((t - t_lev[0]) / VAI)), anda(t, 10, 7) if t < t_lev[0] + VAI else 0) if t_lev[0] <= t < t_cuia[0] else None
    leo_p.mov = lambda t: (0, 0) if t_cuia[0] <= t < t_dev[0] else None
    leo_volta.mov = lambda t: ((XL6 - XLP) * ease((t - t_dev[0]) / VAI), anda(t, 10, 7)) if t_dev[0] <= t < t_dev[0] + VAI else None
    frente6 = Image.new("RGBA", (W, H))
    p = plano(T6, fundo("casa12", calcada12), [bia_a, bia_b, leo_c, leo_vai, leo_p, leo_volta, d_gato, d_livre, d_cuia, d_fim], corte="slide")
    t_ent[0] = em(p, T[34][1] - 0.55)
    t_cuia[0] = em(p, EV["cuia"][0] - 0.05)
    t_lev[0] = em(p, T[43][0] - 0.15)
    t_dev[0] = em(p, T[37][1] + 0.1)
    t_olham[0] = em(p, T[41][1] - 0.2)
    tm2 = em(p, EV["miado_2"][0])
    miau2 = onomatopeia("MIAU!", 90, cor=(255, 170, 60), angulo=8)
    p.extras.append(lambda img, t: cola_pop(img, miau2, t - tm2, XB + 40, 330) if 0 <= t - tm2 < 1.2 else None)
    eca = onomatopeia("ECA!", 100, cor=(170, 220, 110), angulo=-8)
    p.extras.append(lambda img, t: cola_pop(img, eca, t - t_cuia[0] - 0.1, XD6 - 300, 420) if 0.1 <= t - t_cuia[0] < 1.0 else None)
    hd6 = C6 - 600 * (S6 - 0.04) - 60
    bd6 = lambda larg, dx=0, y=160: (min(max(XD6 + dx, larg / 2 + 30), W - larg / 2 - 30), y, (XD6, hd6), larg, 36)  # noqa: E731
    bleo = lambda larg: (XL6 - 60, 250, (XL6, C6 - (600 - 70) * S6 - 30), larg, 38)  # noqa: E731
    F(p, 34, (XG - 60, 160, (XG, hd6), 760, 36))
    bleo_pe = lambda larg: (XLP + 260, 250, (XLP, C6 - 600 * S6 - 30), larg, 38)  # noqa: E731
    F(p, 43, bleo_pe(520))
    F(p, 35, bd6(640))
    F(p, 36, bleo_pe(440))
    F(p, 37, bd6(420))
    F(p, 38, bd6(700))
    F(p, 39, bleo(360))
    F(p, 40, bd6(680))
    F(p, 41, bd6(780))
    T_FINAL = T[42][0] - 0.28
    fecha(p, T_FINAL)
    P.append(p)

    # ===== TELA FINAL: só aqui a Dona fala com o público =====
    P.append(PlanoFuncao(tela_final(T_FINAL), TOTAL_AUDIO + 0.6 - T_FINAL, corte="slide", musica=0))
    return P


def main():
    saida = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else "ep06.mp4"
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
        for arq in partes + [lista]:
            os.remove(arq)
        print("ok (sem som)", saida)
        return
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lista, "-i", AUDIO,
                    "-c:v", "copy", "-af", "apad", "-c:a", "aac", "-b:a", "192k", "-t", f"{n / FPS:.3f}", "-movflags", "+faststart", saida], check=True)
    for arq in partes + [lista]:
        os.remove(arq)
    print("ok", saida)


if __name__ == "__main__":
    main()
