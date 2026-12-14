"""Gibilândia City, episódio 2 "O escândalo do Sr. Valdemar": o episódio inteiro, animado (1920x1080, 24 fps).

Mesmo motor do Ep. 1 (gibilandia_ep01_episodio.py: planos, atores, balões, sons, render em 4 núcleos),
com as falas do Ep. 2 (gibilandia_ep02_vozes.py, áudio aprovado pela dona em 13/12/2026).

Uso: python3 gibilandia_ep02_episodio.py <saida.mp4> [--ate SEGUNDOS] [--quadro SEGUNDO arquivo.png ...]
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gibilandia_ep02_vozes as ev  # noqa: E402  (primeiro: aponta as falas para o Ep. 2)
import gibilandia_ep01_episodio as e1  # noqa: E402
import numpy as np  # noqa: E402
from PIL import Image, ImageDraw, ImageFont  # noqa: E402
import gibilandia_abertura as ga  # noqa: E402
import gibilandia_canal as gc  # noqa: E402
import gibilandia_ep01 as ep  # noqa: E402
import gibilandia_ep01_anim as an  # noqa: E402
import gibilandia_fundos as gf  # noqa: E402
import gibilandia_personagens as gp  # noqa: E402
import gibilandia_titulo_opcoes as tto  # noqa: E402
import gibilandia_trailer as tr  # noqa: E402
import gibilandia_trailer_anim as ta  # noqa: E402
from gibilandia_personagens import INK, peca  # noqa: E402
from gibilandia_ep01_episodio import (W, H, CHAO, Ator, Plano, PlanoFuncao, ficha, ficha_dona, BOCA_DONA,  # noqa: E402
                                      onomatopeia, cola_pop, ease, dur, boca_de)
from fonte_local import fonte  # noqa: E402

FONT_B = e1.FONT_B
SERIF_I = fonte("/usr/share/fonts/truetype/crosextra/Caladea-BoldItalic.ttf")
SERIF = fonte("/usr/share/fonts/truetype/crosextra/Caladea-Bold.ttf")
TITULO = "O escândalo do Sr. Valdemar"
COR_CAPA = ((250, 206, 110), (255, 230, 160))  # Ep. 2: amarelo-ouro (o Ep. 1 foi rosa)
OURO, OURO_ESC, CERA = (240, 196, 70), (196, 146, 40), (200, 40, 50)

# ---------------- sons e vozes do Ep. 2 ----------------

_ORIG_EFEITO = e1.efeito
_MEUS = {"bate-porta", "toc", "ding-dong", "papel", "cortina"}


def efeito(tipo):
    return ev.sfx(tipo) if tipo in _MEUS else _ORIG_EFEITO(tipo)


e1.efeito = efeito


def junta_onde():
    """'Onde?!' do Léo e da Bia juntos (fala 22 + fala 38), como no áudio aprovado."""
    x, y = e1.voz(22), e1.voz(38)
    z = np.zeros(max(len(x), len(y)), np.float32)
    z[:len(x)] += 0.7 * x
    z[:len(y)] += 0.7 * y
    e1._VOZ[22] = 0.85 * z / max(1e-3, np.abs(z).max())
    e1._NIVEIS.pop(22, None)


# ---------------- peças novas ----------------

def envelope(larg=150, aberto=False):
    """Envelope dourado e brilhante com lacre de cera vermelho."""
    h = int(larg * 0.66)
    L = Image.new("RGBA", (larg + 20, h + 20))
    peca(L, lambda m: m.rectangle([10, 10, 10 + larg, 10 + h], fill=255), OURO, ow=5)
    d = ImageDraw.Draw(L)
    if aberto:
        d.polygon([(10, 10), (10 + larg / 2, -h * 0.1), (10 + larg, 10)], fill=OURO_ESC)
        peca(L, lambda m: m.rectangle([24, 4, larg - 4, h - 10], fill=255), (255, 250, 236), ow=4)
        for k in range(3):
            d = ImageDraw.Draw(L)
            d.line([(40, 26 + 16 * k), (larg - 30, 26 + 16 * k)], fill=OURO_ESC, width=4)
    else:
        d.line([(10, 10), (10 + larg / 2, 10 + h * 0.55), (10 + larg, 10)], fill=OURO_ESC, width=5)
        cx, cy = 10 + larg / 2, 10 + h * 0.55
        peca(L, lambda m: m.ellipse([cx - 18, cy - 18, cx + 18, cy + 18], fill=255), CERA, ow=4)
        ImageDraw.Draw(L).text((cx, cy), "R", font=ImageFont.truetype(SERIF, 22), fill=(255, 200, 200), anchor="mm")
    d = ImageDraw.Draw(L)
    for sx, sy in ((26, 22), (larg - 10, h - 4)):  # brilhinho
        d.line([(sx - 8, sy), (sx + 8, sy)], fill=(255, 255, 230), width=4)
        d.line([(sx, sy - 8), (sx, sy + 8)], fill=(255, 255, 230), width=4)
    return L


def cartao_dourado(larg=90):
    L = Image.new("RGBA", (larg + 12, int(larg * 0.6) + 12))
    peca(L, lambda m: m.rounded_rectangle([6, 6, 6 + larg, 6 + larg * 0.6], 8, fill=255), OURO, ow=4)
    d = ImageDraw.Draw(L)
    d.text((6 + larg / 2, 6 + larg * 0.3), "FRED", font=ImageFont.truetype(FONT_B, int(larg * 0.22)), fill=INK, anchor="mm")
    return L


def saco_terra(img, X, Y, s):
    """Saquinho de TERRA ADUBADA pendurado na mão do Léo."""
    peca(img, lambda m: m.polygon([(X(66), Y(-205)), (X(150), Y(-205)), (X(160), Y(-70)), (X(56), Y(-70))], fill=255), (150, 104, 60))
    d = ImageDraw.Draw(img)
    d.rectangle([X(66), Y(-160), X(150), Y(-112)], fill=(250, 240, 200), outline=INK, width=max(2, int(3 * s)))
    f = ImageFont.truetype(FONT_B, max(8, int(15 * s)))
    d.text((X(108), Y(-145)), "TERRA", font=f, fill=(60, 120, 50), anchor="mm")
    d.text((X(108), Y(-126)), "ADUBADA", font=f, fill=(60, 120, 50), anchor="mm")


def leo_gato_saco(img, X, Y, s):
    gf.pipoca_colo(img, X, Y, s)
    saco_terra(img, X, Y, s)


LEO_COLO = dict(gp.LEO, pose=("segura", "baixo"), objeto=leo_gato_saco, detalhes_frente=[])
LEO_GATO = dict(gp.LEO, pose=("segura", "segura"), objeto=gf.pipoca_colo, detalhes_frente=[])


def sorrisao_fala(abre):
    """O sorrisão do Fred falando: a boca abre embaixo e os dentes de cima continuam aparecendo."""
    def f(img, hc, s):
        cx, cy = hc
        d = ImageDraw.Draw(img)
        a = abre * s
        d.chord([cx - 50 * s, cy + 30 * s - a, cx + 50 * s, cy + 86 * s + a], 0, 180, fill=(120, 30, 44), outline=INK, width=int(5 * s))
        d.rounded_rectangle([cx - 44 * s, cy + 60 * s, cx + 44 * s, cy + 74 * s], int(4 * s), fill=(255, 255, 255), outline=INK, width=int(3 * s))
        for x in (-22, 0, 22):
            d.line([(cx + x * s, cy + 60 * s), (cx + x * s, cy + 74 * s)], fill=INK, width=int(3 * s))
    return f


def ficha_fred(**kw):
    """O Fred mexe a boca quando fala (o sorrisão abre)."""
    def f(b):
        d = dict(gp.FRED, **kw)
        if b != "fechada":
            d["detalhes_cabeca"] = [x for x in d["detalhes_cabeca"] if x is not gp._sorrisao] + [sorrisao_fala(14 if b == "meia" else 30)]
        return d
    return f


def ficha_dona_esq(pose=("segura", "segura"), objeto=None, olhar=-1):
    """A Dona olhando para a esquerda (na sala, para o Léo e a Bia no sofá); olhar=0: para a câmera."""
    def cab(boca):
        def f(img, hc, s):
            k = 0.58 * s
            crop = ep.dona_img(boca, olhar=olhar).crop((180, 440, 900, 1205))
            crop = crop.resize((int(crop.width * k), int(crop.height * k)), Image.LANCZOS)
            img.alpha_composite(crop, (int(hc[0] - (540 - 180) * k), int(hc[1] + 118 * s - (1180 - 440) * k)))
        return f

    def f(b):
        d = ep.dona(pose, objeto)
        d["cabeca_img"] = cab(BOCA_DONA[b])
        return d
    return f


def sentada(fn):
    return lambda b: dict(fn(b), sentado=True)


def sem(base, *chaves, **kw):
    d = {k: v for k, v in base.items() if k not in chaves}
    d.update(kw)
    return d


_FRED_CAB = {}


def cabeca_fred(alvo=260):
    """A cabeça do Fred (cabelo, óculos e sorrisão) recortada, com 'alvo' px de altura."""
    if alvo not in _FRED_CAB:
        L = Image.new("RGBA", (900, 1400))
        gp.pessoa(L, 450, 1350, 1.6, dict(gp.FRED))
        cab = L.crop((450 - 260, 1350 - int(540 * 1.6) - 330, 450 + 260, 1350 - int(540 * 1.6) + 220))
        cab = cab.crop(cab.getbbox())
        k = alvo / cab.height
        _FRED_CAB[alvo] = cab.resize((int(cab.width * k), alvo), Image.LANCZOS)
    return _FRED_CAB[alvo]


def espia(img, peca_img, t, t0, x, y_fora, y_dentro, sobe=0.25, fica=0.6, desce=0.25):
    """Peça que aparece (de y_fora até y_dentro), fica um pouco e some de volta."""
    u = t - t0
    if u < 0 or u > sobe + fica + desce:
        return
    if u < sobe:
        k = ease(u / sobe)
    elif u < sobe + fica:
        k = 1.0
    else:
        k = 1 - ease((u - sobe - fica) / desce)
    y = y_fora + (y_dentro - y_fora) * k
    img.alpha_composite(peca_img, (int(x - peca_img.width / 2), int(y))) if (
        0 <= x - peca_img.width / 2 and x + peca_img.width / 2 <= W and 0 <= y and y + peca_img.height <= H) else \
        img.paste(peca_img, (int(x - peca_img.width / 2), int(y)), peca_img)


# ---------------- cenários novos ----------------

def fundo_jardim_lurdes():
    """Jardim do Seu Orlando no dia seguinte: o vaso da Lurdes quebrado no chão e a roseira caída."""
    img = gf.fundo_orlando(porta_livre=True)
    d = ImageDraw.Draw(img)
    for x, y, a in ((540, 985, 10), (610, 995, -20), (470, 992, 35), (660, 978, 60), (575, 970, 100)):
        pts = [(x + 38 * math.cos(math.radians(a + k * 120)), y + 22 * math.sin(math.radians(a + k * 120))) for k in range(3)]
        d.polygon(pts, fill=(200, 100, 60), outline=INK, width=4)
    peca(img, lambda m: m.ellipse([450, 955, 640, 1000], fill=255), (120, 80, 50))  # a terra espalhada
    d = ImageDraw.Draw(img)
    d.line([(520, 960), (600, 930)], fill=(70, 150, 70), width=9)
    peca(img, lambda m: m.ellipse([590, 900, 650, 950], fill=255), (220, 40, 60))  # a rosa (Lurdes)
    peca(img, lambda m: m.ellipse([540, 925, 575, 945], fill=255), (90, 170, 80))
    return img


def janelinha_dona(boca):
    """A Dona Gibi pequenininha, dentro da janela da casa dela na rua (janela de 60,120 a 300,360)."""
    dn = ep.dona_janela(BOCA_DONA[boca])
    k = 250 / dn.width
    dn = dn.resize((int(dn.width * k), int(dn.height * k)), Image.LANCZOS)
    L = Image.new("RGBA", (W, H))
    L.alpha_composite(dn, (180 - dn.width // 2, 152))
    m = Image.new("L", (W, H))
    ImageDraw.Draw(m).rectangle([64, 124, 296, 356], fill=255)
    L.putalpha(Image.composite(L.getchannel("A"), Image.new("L", (W, H)), m))
    bb = L.getbbox()
    return L.crop(bb), (bb[0], bb[1])


def noite(img, forca=110):
    """Escurece a cena (é de noite): azul por cima."""
    img.alpha_composite(Image.new("RGBA", img.size, (20, 26, 70, forca)))
    return img


JAN_SALA = (1380, 110, 1740, 420)  # janela da sala, em cima da poltrona da Dona
# sala: o sofá de um lado e a poltrona do outro, virados um para o outro (a ponta de dentro fica mais longe)
SOFA_X = (460, 1020)
POLT_CX = 1560
Y_ASS = 880                 # altura do assento
Y_COLO = Y_ASS - 40         # o colo de quem senta fica aqui
SOFA_K = (390, 1.0, 1090, 0.78)   # (x de fora, escala, x de dentro, escala)
POLT_K = (1780, 1.0, 1340, 0.78)
ELEV = 220                  # o que fica mais longe sobe na tela
S_SALA = 0.74
LUGAR_LEO = SOFA_X[0] + 30 + (SOFA_X[1] - SOFA_X[0] - 60) / 4
LUGAR_BIA = SOFA_X[0] + 30 + 3 * (SOFA_X[1] - SOFA_X[0] - 60) / 4


def k_em(x, kk):
    xa, ka, xb, kb = kk
    u = max(0.0, min(1.0, (x - xa) / (xb - xa)))
    return ka + (kb - ka) * u


def em_perspectiva(img, desenha, kk):
    """Desenha um móvel numa tela à parte e encolhe cada fatia na vertical em volta do assento:
    a ponta de dentro fica menor (mais longe), e o móvel parece virado para o meio da sala."""
    L = Image.new("RGBA", img.size)
    desenha(L)
    bb = L.getbbox()
    if not bb:
        return
    for x in range(bb[0], bb[2], 6):
        k = k_em(x + 3, kk)
        fat = L.crop((x, 0, x + 6, img.height))
        nh = max(1, int(img.height * k))
        fat = fat.resize((6, nh), Image.LANCZOS)
        img.alpha_composite(fat, (x, int(Y_COLO - Y_COLO * k - (1 - k) * ELEV)))


def sentado_em(x, kk):
    """Escala e chão (linha dos pés) de quem senta no lugar x de um móvel em perspectiva."""
    k = k_em(x, kk)
    s = S_SALA * k
    return s, Y_COLO - (1 - k) * ELEV + 176 * s


def sofa_grande(img, x0, x1, y_assento, lugares=3):
    """Sofá (o assento fica atrás do colo de quem senta)."""
    cor, esc = (120, 150, 200), (96, 124, 176)
    peca(img, lambda m: m.rounded_rectangle([x0, y_assento - 250, x1, y_assento + 30], 50, fill=255), cor)
    larg = (x1 - x0 - 60) / lugares
    for k in range(lugares):
        xa = x0 + 30 + k * larg
        peca(img, lambda m, xa=xa: m.rounded_rectangle([xa + 8, y_assento - 220, xa + larg - 8, y_assento - 30], 30, fill=255), esc, ow=5)
    peca(img, lambda m: m.rounded_rectangle([x0 - 10, y_assento - 40, x1 + 10, y_assento + 90], 30, fill=255), cor)
    for xa in (x0 - 70, x1 - 20):
        peca(img, lambda m, xa=xa: m.rounded_rectangle([xa, y_assento - 150, xa + 90, y_assento + 100], 36, fill=255), cor)
    for xa in (x0 + 20, x1 - 50):
        peca(img, lambda m, xa=xa: m.rectangle([xa, y_assento + 90, xa + 30, y_assento + 130], fill=255), (90, 60, 40))


def poltrona(img, cx, y_assento):
    cor, esc = (200, 110, 140), (176, 90, 120)
    peca(img, lambda m: m.rounded_rectangle([cx - 150, y_assento - 260, cx + 150, y_assento + 30], 60, fill=255), cor)
    peca(img, lambda m: m.rounded_rectangle([cx - 120, y_assento - 230, cx + 120, y_assento - 30], 36, fill=255), esc, ow=5)
    peca(img, lambda m: m.rounded_rectangle([cx - 160, y_assento - 40, cx + 160, y_assento + 90], 30, fill=255), cor)
    for xa in (cx - 220, cx + 140):
        peca(img, lambda m, xa=xa: m.rounded_rectangle([xa, y_assento - 150, xa + 80, y_assento + 100], 34, fill=255), cor)
    for xa in (cx - 190, cx + 160):
        peca(img, lambda m, xa=xa: m.rectangle([xa, y_assento + 90, xa + 26, y_assento + 130], fill=255), (90, 60, 40))


def mesa_centro(img, x0, x1, topo):
    """Mesinha de centro baixa, com o bolo de cenoura em cima."""
    peca(img, lambda m: m.rectangle([x0 + 20, topo + 20, x0 + 44, topo + 100], fill=255), (110, 70, 50))
    peca(img, lambda m: m.rectangle([x1 - 44, topo + 20, x1 - 20, topo + 100], fill=255), (110, 70, 50))
    peca(img, lambda m: m.rounded_rectangle([x0, topo, x1, topo + 30], 10, fill=255), (150, 100, 66))
    cx = (x0 + x1) / 2
    X = lambda v: cx + v * 0.9  # noqa: E731
    Y = lambda v: topo + 300 * 0.9 + v * 0.9  # noqa: E731
    ep._bolo(img, X, Y, 0.9)


def fundo_sala_noite():
    """A sala da casa 12 já arrumada (pedido da dona), à noite: sofá, tapete, abajur, quadro do V.,
    porta de entrada fechada à esquerda e a janela com cortinas em cima do lugar da Dona."""
    img = Image.new("RGBA", (W, H), (236, 214, 176, 255))
    d = ImageDraw.Draw(img)
    for x in range(0, W, 90):
        d.rectangle([x, 0, x + 40, 800], fill=(228, 202, 160))
    d.rectangle([0, 800, W, 840], fill=(250, 246, 236), outline=INK, width=5)
    d.rectangle([0, 840, W, H], fill=(176, 120, 76))
    for x in range(-200, W, 160):
        d.line([(x, H), (x + 260, 840)], fill=(150, 98, 60), width=4)
    d.line([(0, 840), (W, 840)], fill=INK, width=6)
    # janela (céu escuro, lua e estrelas) com as duas cortinas abertas
    x0, y0, x1, y1 = JAN_SALA
    peca(img, lambda m: m.rectangle([x0 - 26, y0 - 26, x1 + 26, y1 + 26], fill=255), (250, 248, 240), ow=7)
    d = ImageDraw.Draw(img)
    d.rectangle([x0, y0, x1, y1], fill=(28, 34, 70), outline=INK, width=5)
    for sx, sy in ((x0 + 50, y0 + 50), (x0 + 130, y0 + 140), (x1 - 60, y0 + 60), (x0 + 90, y1 - 60)):
        d.ellipse([sx - 4, sy - 4, sx + 4, sy + 4], fill=(250, 240, 200))
    d.ellipse([x1 - 130, y0 + 90, x1 - 70, y0 + 150], fill=(250, 240, 200), outline=INK, width=4)
    d.line([((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], fill=INK, width=6)
    d.line([(x0, (y0 + y1) / 2), (x1, (y0 + y1) / 2)], fill=INK, width=6)
    for sx, xb in ((1, x0 - 40), (-1, x1 + 40)):
        peca(img, lambda m, sx=sx, xb=xb: m.polygon([(xb, y0 - 40), (xb + sx * 90, y0 - 40), (xb + sx * 60, y1 + 50), (xb, y1 + 50)], fill=255), (242, 120, 160))
    peca(img, lambda m: m.rectangle([x0 - 70, y0 - 54, x1 + 70, y0 - 34], fill=255), (150, 100, 60), ow=4)  # varão
    # quadro do V. (deixado pelo antigo morador)
    quadro = Image.new("RGBA", (220, 170))
    dq = ImageDraw.Draw(quadro)
    dq.rectangle([0, 0, 219, 169], fill=(150, 100, 60), outline=INK, width=6)
    dq.rectangle([20, 20, 199, 149], fill=(200, 230, 210), outline=INK, width=4)
    dq.text((110, 85), "V.", font=ImageFont.truetype(FONT_B, 60), fill=INK, anchor="mm")
    img.alpha_composite(quadro.rotate(-6, resample=Image.BICUBIC, expand=True), (640, 220))
    porta_fechada(img)
    # abajur e plantinha
    peca(img, lambda m: m.rectangle([1128, 560, 1148, 840], fill=255), (110, 80, 60))
    peca(img, lambda m: m.polygon([(1083, 560), (1193, 560), (1166, 460), (1110, 460)], fill=255), (255, 214, 120))
    gf.vaso(img, 1250, 850, 0.7, "folhas", (240, 236, 226), __import__("random").Random(3))
    # tapete; o sofá (esquerda) e a poltrona (direita) virados um para o outro; a mesinha no meio
    peca(img, lambda m: m.ellipse([360, 930, 1780, 1070], fill=255), (200, 90, 90))
    em_perspectiva(img, lambda L: sofa_grande(L, *SOFA_X, Y_ASS, lugares=2), SOFA_K)
    em_perspectiva(img, lambda L: poltrona(L, POLT_CX, Y_ASS), POLT_K)
    mesa_centro(img, 1170, 1320, 940)
    gp.pipoca(img, 290, 1060, 0.55, olhando=1)
    img = noite(img, 60)
    luz = Image.new("RGBA", (W, H))
    ImageDraw.Draw(luz).ellipse([1300, 300, 2200, 1100], fill=(255, 220, 140, 45))
    img.alpha_composite(luz)
    return img


def porta_fechada(img):
    px, top = 250, 330
    peca(img, lambda m: m.rectangle([px - 130, top - 30, px + 130, 840], fill=255), (250, 248, 240), ow=7)
    peca(img, lambda m: m.rectangle([px - 105, top, px + 105, 840], fill=255), (110, 80, 60), ow=5)
    d = ImageDraw.Draw(img)
    for y0, y1 in ((top + 40, top + 220), (top + 260, 780)):
        d.rectangle([px - 75, y0, px + 75, y1], outline=(80, 56, 40), width=6)
    d.ellipse([px + 66, 560, px + 86, 580], fill=(250, 210, 90), outline=INK, width=3)


def carro_preto(img, x, y, s=1.0):
    """O carro preto do Fred, parado lá fora (visto de lado)."""
    X = lambda v: x + v * s  # noqa: E731
    Y = lambda v: y + v * s  # noqa: E731
    peca(img, lambda m: m.rounded_rectangle([X(-300), Y(-150), X(300), Y(-40)], int(40 * s), fill=255), (30, 30, 36))
    peca(img, lambda m: m.polygon([(X(-170), Y(-150)), (X(-110), Y(-250)), (X(130), Y(-250)), (X(200), Y(-150))], fill=255), (30, 30, 36))
    for x0, x1 in ((-150, -10), (10, 170)):
        peca(img, lambda m, x0=x0, x1=x1: m.polygon([(X(x0), Y(-160)), (X(x0 + 40), Y(-235)), (X(x1 - 30), Y(-235)), (X(x1), Y(-160))], fill=255), (70, 80, 110), ow=4)
    for cx in (-190, 190):
        peca(img, lambda m, cx=cx: m.ellipse([X(cx - 62), Y(-100), X(cx + 62), Y(24)], fill=255), (20, 20, 24))
        peca(img, lambda m, cx=cx: m.ellipse([X(cx - 26), Y(-64), X(cx + 26), Y(-12)], fill=255), (170, 170, 180), ow=4)
    d = ImageDraw.Draw(img)
    d.ellipse([X(270), Y(-130), X(296), Y(-104)], fill=(255, 240, 160))


def fundo_porta_fred():
    """A porta da casa 12 aberta, vista de dentro: lá fora a rua à noite e o carro preto."""
    img = Image.new("RGBA", (W, H), (236, 214, 176, 255))
    d = ImageDraw.Draw(img)
    for x in range(0, W, 90):
        d.rectangle([x, 0, x + 40, 900], fill=(228, 202, 160))
    d.rectangle([0, 900, W, H], fill=(176, 120, 76))
    d.line([(0, 900), (W, 900)], fill=INK, width=6)
    # vão da porta: lá fora é noite
    x0, x1, top = 620, 1300, 60
    d.rectangle([x0, top, x1, 940], fill=(26, 32, 66))
    for sx, sy in ((700, 140), (900, 100), (1180, 170), (1040, 250)):
        d.ellipse([sx - 5, sy - 5, sx + 5, sy + 5], fill=(250, 240, 200))
    d.rectangle([x0, 760, x1, 940], fill=(70, 70, 86))  # a rua lá fora
    d.line([(x0, 760), (x1, 760)], fill=INK, width=5)
    carro_preto(img, 1080, 790, 0.85)
    poste = (700, 300)
    d = ImageDraw.Draw(img)
    d.rectangle([poste[0] - 8, poste[1], poste[0] + 8, 770], fill=(60, 60, 70), outline=INK, width=3)
    d.ellipse([poste[0] - 26, poste[1] - 26, poste[0] + 26, poste[1] + 14], fill=(255, 236, 150), outline=INK, width=4)
    # batente e a folha da porta aberta (para dentro, à esquerda)
    peca(img, lambda m: m.rectangle([x0 - 40, top - 40, x1 + 40, 940], fill=255) or m.rectangle([x0, top, x1, 940], fill=0), (250, 248, 240), ow=7)
    peca(img, lambda m: m.polygon([(x0, top), (x0 - 200, top - 30), (x0 - 200, 990), (x0, 940)], fill=255), (110, 80, 60), ow=6)
    d = ImageDraw.Draw(img)
    d.ellipse([x0 - 186, 520, x0 - 162, 544], fill=(250, 210, 90), outline=INK, width=3)
    return noite(img, 60)


PORTA_FRED = (620, 1300, 60, 940)


def fechando_porta(t0, durac=0.35):
    """A porta se fechando por cima do vão (extra de plano)."""
    x0, x1, top, base = PORTA_FRED

    def f(img, t):
        if t < t0:
            return
        k = ease(min(1.0, (t - t0) / durac))
        xr = x0 + (x1 - x0) * k
        peca(img, lambda m: m.rectangle([x0, top, xr, base], fill=255), (110, 80, 60), ow=6)
        if k > 0.95:
            d = ImageDraw.Draw(img)
            d.ellipse([x1 - 60, 520, x1 - 36, 544], fill=(250, 210, 90), outline=INK, width=3)
    return f


# ---------------- tela dividida (Mari, Tito, Clara) ----------------

PAINEL = W // 3
# caixas de correio do lado da porta de cada um (o convite chega nelas)
CAIXA = {33: (PAINEL // 2 + 230, 690), 34: (PAINEL + PAINEL // 2 + 230, 690), 35: (2 * PAINEL + 440, 610)}


def caixa_correio(img, cx, topo, chao, cor):
    """Caixa de correio num poste, com a bandeirinha vermelha levantada (tem carta!)."""
    peca(img, lambda m: m.rectangle([cx - 10, topo + 60, cx + 10, chao], fill=255), (120, 84, 56), ow=4)
    peca(img, lambda m: m.polygon([(cx + 52, topo + 6), (cx + 58, topo - 54), (cx + 92, topo - 42), (cx + 62, topo - 30), (cx + 62, topo + 6)], fill=255), (220, 50, 50), ow=4)
    peca(img, lambda m: m.rounded_rectangle([cx - 70, topo, cx + 70, topo + 70], 26, fill=255), cor, ow=5)
    ImageDraw.Draw(img).line([(cx - 40, topo + 12), (cx + 40, topo + 12)], fill=INK, width=6)  # a abertura


def placa_casa(img, cx, cy, txt):
    f = ImageFont.truetype(FONT_B, 32)
    w = f.getlength(txt) / 2 + 26
    peca(img, lambda m: m.rounded_rectangle([cx - w, cy - 28, cx + w, cy + 28], 12, fill=255), (255, 255, 255), ow=4)
    ImageDraw.Draw(img).text((cx, cy), txt, font=f, fill=INK, anchor="mm")


def painel_mari(img, x0):
    d = ImageDraw.Draw(img)
    d.rectangle([x0, 0, x0 + PAINEL, H], fill=(196, 206, 244))
    for y in range(40, 900, 70):
        d.line([(x0, y), (x0 + PAINEL, y)], fill=(180, 192, 236), width=4)
    cx = x0 + PAINEL // 2
    peca(img, lambda m: m.rectangle([cx - 150, 260, cx + 150, 900], fill=255), (250, 248, 240), ow=6)
    peca(img, lambda m: m.rectangle([cx - 124, 286, cx + 124, 900], fill=255), (60, 70, 140), ow=5)
    d = ImageDraw.Draw(img)
    d.ellipse([cx + 84, 590, cx + 104, 610], fill=(250, 210, 90), outline=INK, width=3)
    placa_casa(img, cx, 208, "CASA 7")
    peca(img, lambda m: m.rectangle([cx - 110, 900, cx + 110, 930], fill=255), (170, 60, 60), ow=4)  # capacho
    d = ImageDraw.Draw(img)
    d.rectangle([x0, 930, x0 + PAINEL, H], fill=(190, 186, 196))
    d.line([(x0, 930), (x0 + PAINEL, 930)], fill=INK, width=5)
    caixa_correio(img, CAIXA[33][0], CAIXA[33][1], 940, (90, 110, 200))


def painel_tito(img, x0):
    """O Tito em casa, na porta da casa 15 (como a Mari e a Clara)."""
    d = ImageDraw.Draw(img)
    d.rectangle([x0, 0, x0 + PAINEL, H], fill=(240, 150, 190))
    for y in range(60, 900, 90):  # tijolinhos
        d.line([(x0, y), (x0 + PAINEL, y)], fill=(226, 132, 174), width=4)
    cx = x0 + PAINEL // 2
    d.rectangle([cx + 170, 420, cx + 290, 560], fill=(250, 214, 90), outline=INK, width=5)
    peca(img, lambda m: m.rectangle([cx - 150, 260, cx + 150, 900], fill=255), (250, 248, 240), ow=6)
    peca(img, lambda m: m.rectangle([cx - 124, 286, cx + 124, 900], fill=255), (200, 110, 50), ow=5)
    d = ImageDraw.Draw(img)
    for y0, y1 in ((330, 560), (610, 860)):
        d.rectangle([cx - 90, y0, cx + 90, y1], outline=(160, 84, 36), width=6)
    d.ellipse([cx + 84, 590, cx + 104, 610], fill=(250, 210, 90), outline=INK, width=3)
    placa_casa(img, cx, 208, "CASA 15")
    peca(img, lambda m: m.rectangle([cx - 110, 900, cx + 110, 930], fill=255), (60, 120, 170), ow=4)  # capacho
    d = ImageDraw.Draw(img)
    d.rectangle([x0, 930, x0 + PAINEL, H], fill=(190, 186, 196))
    d.line([(x0, 930), (x0 + PAINEL, 930)], fill=INK, width=5)
    caixa_correio(img, CAIXA[34][0], CAIXA[34][1], 940, (60, 160, 90))


def painel_clara(img, x0):
    d = ImageDraw.Draw(img)
    d.rectangle([x0, 0, x0 + PAINEL, H], fill=(196, 236, 226))
    cx = x0 + 230
    peca(img, lambda m: m.rectangle([cx - 140, 260, cx + 140, 900], fill=255), (250, 248, 240), ow=6)
    peca(img, lambda m: m.rectangle([cx - 116, 286, cx + 116, 900], fill=255), (40, 130, 120), ow=5)
    d = ImageDraw.Draw(img)
    d.ellipse([cx + 76, 590, cx + 96, 610], fill=(250, 210, 90), outline=INK, width=3)
    placa_casa(img, cx, 208, "CASA 28")
    d.rectangle([x0, 900, x0 + PAINEL, H], fill=(120, 180, 100))
    d.line([(x0, 900), (x0 + PAINEL, 900)], fill=INK, width=5)
    # o canteiro fofinho, de terra mexida há pouco (com florzinhas por cima)
    peca(img, lambda m: m.chord([x0 + 330, 860, x0 + 630, 990], 180, 360, fill=255), (120, 76, 46))
    d = ImageDraw.Draw(img)
    for fx in (x0 + 390, x0 + 480, x0 + 570):
        d.line([(fx, 900), (fx, 870)], fill=(60, 140, 60), width=5)
        d.ellipse([fx - 12, 856, fx + 12, 880], fill=(250, 250, 250), outline=INK, width=3)
        d.ellipse([fx - 4, 864, fx + 4, 872], fill=(255, 214, 60))
    caixa_correio(img, CAIXA[35][0], CAIXA[35][1], 920, (240, 150, 70))


def cerca_clara(img):
    """Cerquinha branca na frente do quintal da Clara (por cima do cabelo do Fred)."""
    x0 = 2 * PAINEL + 380
    d = ImageDraw.Draw(img)
    for x in range(x0, W, 50):
        peca(img, lambda m, x=x: m.polygon([(x, 960), (x, 760), (x + 18, 736), (x + 36, 760), (x + 36, 960)], fill=255), (252, 252, 250), ow=5)
    d = ImageDraw.Draw(img)
    for y in (800, 900):
        d.rectangle([x0 - 10, y, W, y + 22], fill=(252, 252, 250), outline=INK, width=4)


def fundo_tres():
    img = Image.new("RGBA", (W, H))
    painel_mari(img, 0)
    painel_tito(img, PAINEL)
    painel_clara(img, 2 * PAINEL)
    return img


def divisorias(img, t):
    d = ImageDraw.Draw(img)
    for x in (PAINEL, 2 * PAINEL):
        d.rectangle([x - 9, 0, x + 9, H], fill=(250, 250, 250))
        d.line([(x - 9, 0), (x - 9, H)], fill=INK, width=5)
        d.line([(x + 9, 0), (x + 9, H)], fill=INK, width=5)


# ---------------- o convite (close) ----------------

TEXTO_CONVITE = ["Olá, vizinho!", "Você está convidado para a", "FESTANÇA na minha casa.", "É a maior do bairro.",
                 "Vai ser na sexta.", "O traje é esporte chique.", "Até lá!"]


def convite_grande():
    w, h = 1300, 940
    L = Image.new("RGBA", (w + 40, h + 40))
    peca(L, lambda m: m.rectangle([20, 20, 20 + w, 20 + h], fill=255), OURO, ow=8)
    d = ImageDraw.Draw(L)
    d.rectangle([60, 60, w - 20, h - 20], fill=(255, 248, 226), outline=OURO_ESC, width=10)
    d.rectangle([84, 84, w - 44, h - 44], outline=OURO_ESC, width=4)
    for cx, cy in ((84, 84), (w - 44, 84), (84, h - 44), (w - 44, h - 44)):  # cantoneiras
        d.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], fill=OURO, outline=INK, width=4)
    fi = ImageFont.truetype(SERIF_I, 62)
    fg = ImageFont.truetype(SERIF, 70)
    y = 180
    for i, l in enumerate(TEXTO_CONVITE):
        f = fg if i == 0 else fi
        d.text((20 + w / 2, y), l, font=f, fill=(90, 50, 20), anchor="mm")
        y += 92 if i == 0 else 84
    fs = ImageFont.truetype(SERIF_I, 110)
    d.text((20 + w / 2 + 240, h - 165), "Richard", font=fs, fill=(150, 30, 40), anchor="mm")
    d.line([(20 + w / 2 + 60, h - 110), (20 + w / 2 + 430, h - 122)], fill=(150, 30, 40), width=5)
    brasao(L, 215, h - 200)
    return L


def brasao(L, cx, cy):
    """Brasão chique do Richard: escudo vinho com borda dourada, R dourado, coroinha e ramos de louro."""
    folha, caule = (150, 160, 70), (110, 110, 40)
    for sx in (-1, 1):  # ramos de louro curvando dos dois lados do escudo
        pts = []
        for k in range(9):
            u = k / 8
            ang = math.radians(-80 + 150 * u)  # de baixo para cima, abrindo para fora
            pts.append((cx + sx * (30 + 62 * math.cos(ang) + 8 * u), cy + 40 - 105 * math.sin(math.radians(150 * u - 60)) * 0.9 - 30 * u))
        ImageDraw.Draw(L).line(pts, fill=caule, width=5, joint="curve")
        for k in range(1, 9):
            (x0, y0), (x1, y1) = pts[k - 1], pts[k]
            dx, dy = x1 - x0, y1 - y0
            n = math.hypot(dx, dy) or 1
            ux, uy = dx / n, dy / n
            for lado in (-1, 1):
                px, py = -uy * lado, ux * lado
                bx, by = x1, y1
                tx, ty = bx + (px * 26 + ux * 14), by + (py * 26 + uy * 14)
                mx, my = (bx + tx) / 2, (by + ty) / 2
                folha_pts = [(bx, by), (mx + ux * 7, my + uy * 7), (tx, ty), (mx - ux * 7, my - uy * 7)]
                peca(L, lambda m, fp=folha_pts: m.polygon(fp, fill=255), folha, ow=3)
    escudo = [(cx - 62, cy - 70), (cx + 62, cy - 70), (cx + 62, cy + 10), (cx, cy + 86), (cx - 62, cy + 10)]
    peca(L, lambda m: m.polygon(escudo, fill=255), OURO, ow=5)
    dentro = [(cx - 50, cy - 58), (cx + 50, cy - 58), (cx + 50, cy + 6), (cx, cy + 70), (cx - 50, cy + 6)]
    peca(L, lambda m: m.polygon(dentro, fill=255), CERA, ow=0)
    d = ImageDraw.Draw(L)
    d.text((cx, cy - 4), "R", font=ImageFont.truetype(SERIF, 76), fill=OURO, anchor="mm", stroke_width=2, stroke_fill=INK)
    coroa = [(cx - 44, cy - 78), (cx - 44, cy - 118), (cx - 22, cy - 96), (cx, cy - 128), (cx + 22, cy - 96), (cx + 44, cy - 118), (cx + 44, cy - 78)]
    peca(L, lambda m: m.polygon(coroa, fill=255), OURO, ow=4)
    for px, py in ((cx - 44, cy - 122), (cx, cy - 132), (cx + 44, cy - 122)):
        peca(L, lambda m, px=px, py=py: m.ellipse([px - 8, py - 8, px + 8, py + 8], fill=255), (255, 240, 200), ow=3)


def plano_convite():
    conv = convite_grande()
    t_voz = 0.9
    d = t_voz + dur(36) + 0.9
    fundo = ta.burst(960, 540, 36, (250, 206, 110), (255, 230, 160), 0.0)

    def f(t, dd):
        img = fundo.copy()
        s = an.pop(t * 1.3)
        if s > 0.02:
            c = conv.resize((max(1, int(conv.width * 0.74 * s)), max(1, int(conv.height * 0.74 * s))), Image.BICUBIC)
            img.alpha_composite(c, (int(960 - c.width / 2), int(560 - c.height / 2)))
        img = ep.acabamento(img)
        # brilhinhos piscando em volta
        dr = ImageDraw.Draw(img)
        for k, (sx, sy) in enumerate(((330, 160), (1600, 220), (290, 880), (1640, 900), (960, 70))):
            a = 0.5 + 0.5 * math.sin(t * 5 + k * 1.7)
            r = 10 + 14 * a
            dr.line([(sx - r, sy), (sx + r, sy)], fill=(255, 250, 220), width=6)
            dr.line([(sx, sy - r), (sx, sy + r)], fill=(255, 250, 220), width=6)
        return an.zoom(img, 1 + 0.10 * ease(t / dd), (960, 540))
    return PlanoFuncao(f, d, sons=[(0.0, "sting"), (t_voz, ("voz_solta", 36))])


# ---------------- tela final ----------------

def botao_reto(texto, cor, largura=560, alt=110):
    """Botão de inscrever reto e limpo (sem inclinação): pílula com sino, sombra e contorno."""
    m = 14
    L = Image.new("RGBA", (largura + m * 2 + 12, alt + m * 2 + 12))
    d = ImageDraw.Draw(L)
    d.rounded_rectangle([m + 10, m + 12, m + 10 + largura, m + 12 + alt], alt // 2, fill=INK)
    d.rounded_rectangle([m, m, m + largura, m + alt], alt // 2, fill=cor, outline=INK, width=7)
    # sino
    bx, by = m + alt * 0.62, m + alt / 2
    r = alt * 0.22
    d.chord([bx - r, by - r * 1.25, bx + r, by + r * 0.9], 180, 360, fill="white")
    d.rectangle([bx - r, by - r * 0.2, bx + r, by + r * 0.55], fill="white")
    d.rounded_rectangle([bx - r * 1.3, by + r * 0.45, bx + r * 1.3, by + r * 0.8], 4, fill="white")
    d.ellipse([bx - r * 0.3, by + r * 0.8, bx + r * 0.3, by + r * 1.3], fill="white")
    f = ImageFont.truetype(FONT_B, int(alt * 0.46))
    d.text((m + alt * 0.95 + (largura - alt * 0.95) / 2 - 8, m + alt / 2), texto, font=f, fill="white", anchor="mm")
    return L


def seta_mouse(img, x, y, aperto=False, s=1.0):
    """Seta de mouse branca com contorno preto, a ponta em (x, y); encolhe um pouco no clique."""
    if aperto:
        s *= 0.88
    pts = [(0, 0), (0, 150), (36, 116), (62, 172), (88, 160), (62, 106), (110, 106)]
    P = [(x + px * s, y + py * s) for px, py in pts]
    d = ImageDraw.Draw(img)
    d.polygon([(px + 8 * s, py + 8 * s) for px, py in P], fill=(0, 0, 0, 90))  # sombrinha
    d.polygon(P, fill="white", outline=INK, width=max(3, int(8 * s)))
    d.line(P + [P[0]], fill=INK, width=max(3, int(8 * s)), joint="curve")


def tela_final():
    """Claquete do próximo episódio, botão de inscrever e a Dona Gibi (com a roupa dos episódios) segurando o convite."""
    n = 37
    texto = e1.FALAS[n][4]
    T_CLAQ, T_VOZ = 1.0, 1.5
    d_voz = dur(n)
    t1 = T_VOZ + d_voz * (texto.index("Se inscreve") + 6) / len(texto)
    t2 = T_VOZ + d_voz * (texto.index("notificações") + 6) / len(texto)

    def segura_convite(img, X, Y, s):
        e = envelope(int(150 * s), aberto=True)
        img.alpha_composite(e, (int(X(52) - e.width / 2), int(Y(-330) - e.height / 2)))
    donas = {}
    for b in ("fechada", "meia", "aberta"):
        L = Image.new("RGBA", (1400, 1700))
        gp.pessoa(L, 700, 1650, 1.55, ficha_dona_esq(pose=("baixo", "segura"), objeto=segura_convite, olhar=0)(b))  # olhando para a câmera
        donas[b] = L.crop(L.getbbox())
    corpo, bat, (hx, hy) = tto.claquete_partes(3, "O CHURRASCO", "DE BOAS-VINDAS", w=640)
    CX = 1180
    y0 = 300
    BY = 790  # o botão logo embaixo da claquete
    Lb = max(bat.size) * 2
    base_bat = Image.new("RGBA", (Lb, Lb))
    base_bat.alpha_composite(bat, (Lb // 2, Lb // 2 - bat.height))
    rots = {}
    botao = botao_reto("INSCREVA-SE", (228, 30, 36))
    inscrito = botao_reto("INSCRITO", (120, 120, 130))

    def angulo(t):
        if t < T_CLAQ - 0.14:
            return 13.0
        if t < T_CLAQ:
            return 13.0 * (1 - ease((t - (T_CLAQ - 0.14)) / 0.14))
        return 3.0 * math.exp(-(t - T_CLAQ) * 9) * abs(math.sin((t - T_CLAQ) * 25))

    def f(t, d):
        img = ta.burst(960, 540, 36, (116, 184, 236), (150, 206, 246), t * 0.10)
        dn = donas[boca_de(n, t - T_VOZ) if t >= T_VOZ else "fechada"]
        img.alpha_composite(dn, (340 - dn.width // 2, H - int(dn.height * 0.80)), (0, 0, dn.width, int(dn.height * 0.80)))
        img = ep.acabamento(img)
        s = an.pop(t - 0.15)
        if s > 0.02:
            ang = round(angulo(t), 1)
            if ang not in rots:
                rots[ang] = base_bat.rotate(ang, resample=Image.BICUBIC)
            peca_ = Image.new("RGBA", (corpo.width, corpo.height + Lb // 2))
            peca_.alpha_composite(corpo, (0, Lb // 2))
            peca_.alpha_composite(rots[ang].crop((Lb // 2 - hx, 0, Lb // 2 - hx + corpo.width, Lb // 2)), (0, hy))
            tremor = int(6 * math.sin(t * 80) * math.exp(-(t - T_CLAQ) * 10)) if t > T_CLAQ else 0
            cy = y0 - Lb // 2 + peca_.height / 2
            if s < 0.999:
                peca_ = peca_.resize((max(1, int(peca_.width * s)), max(1, int(peca_.height * s))), Image.BICUBIC)
            img.alpha_composite(peca_, (int(CX - peca_.width / 2), int(cy - peca_.height / 2 + tremor)))
        s = an.pop(t - 1.4)
        aperto = any(0 <= t - tc < 0.18 for tc in (t1, t2))
        b = inscrito if t >= t1 else botao
        if s > 0.02:
            sc = s * (0.92 if aperto else 1.0)
            bb = b.resize((max(1, int(b.width * sc)), max(1, int(b.height * sc))), Image.BICUBIC)
            tr.cola(img, bb, CX, BY)
        if t1 - 1.2 < t < t2 + 0.6:
            k = ease((t - (t1 - 1.2)) / 1.1)
            seta_mouse(img, 1900 + (CX + 60 - 1900) * k, 1100 + (BY + 10 - 1100) * k, aperto, 0.9)
        return img
    total = T_VOZ + d_voz + 1.2
    sons = [(0.15, "vush"), (T_CLAQ, "claquete"), (1.4, "pop"), (T_VOZ, ("voz_solta", n)),
            (t1, "clique"), (t2, "clique"), (t2 + 0.05, "ding")]
    return PlanoFuncao(f, total, sons=sons, musica=0)


# ---------------- o episódio ----------------

def episodio():
    P = []
    junta_onde()

    # ===== a capa no primeiro segundo =====
    import gibilandia_capa_ep as gce
    capa_img = gce.capa_v2(2, TITULO).convert("RGBA")
    P.append(PlanoFuncao(lambda t, d: capa_img.copy(), 0.6, corte="seco", musica=0, sons=[(0.0, "pop")]))  # rapidinha, com um POP (miniatura em 0,5 s)

    # ===== CENA 1: janela da Dona Gibi =====
    fundo1, _, pos1, frente1 = ep.cena1_camadas()
    donas_j = {b: ep.dona_janela(BOCA_DONA[b]) for b in ("fechada", "meia", "aberta")}
    donas_cam = {b: ep.dona_janela(BOCA_DONA[b], olhar=0) for b in ("fechada", "meia", "aberta")}  # falando com o público
    bal_j = (1560, 250, (1240, 430), 440, 40)

    def plano_janela(falas, zoom_fim=1.08, corte="slide", fecha=False, camera=False):
        dj = donas_cam if camera else donas_j  # sozinha: olha para a câmera; com o Léo na rua: olha para ele
        dona = Ator("dona", sprites=lambda b: (dj[b], pos1))
        p = Plano(lambda: fundo1.copy(), [dona], corte=corte)
        jx0, jy0, jx1, jy1 = 520, 70, 1400, 1010
        for n in falas:
            p.fala(n, balao=bal_j)
        if fecha:  # ela sai da janela e a cortina fecha
            p.pausa(0.2)
            ts = p.marca("sai")
            p.som("cortina")
            dona.mov = lambda t, ts=ts: (0, 0) if t < ts else ((0, 700 * ease((t - ts) / 0.4)) if t < ts + 0.4 else None)

            def cortina(img, t, ts=ts):
                if t < ts + 0.2:
                    return
                k = ease(min(1.0, (t - ts - 0.2) / 0.5))
                larg = (jx1 - jx0) / 2 * k
                for sx, x in ((1, jx0), (-1, jx1)):
                    xa, xb = sorted((x, x + sx * larg))
                    peca(img, lambda m, xa=xa, xb=xb: m.rectangle([xa, jy0, xb, jy1], fill=255), (242, 120, 160))
                    d = ImageDraw.Draw(img)
                    for k2 in range(1, 5):
                        xx = xa + (xb - xa) * k2 / 5
                        d.line([(xx, jy0), (xx, jy1)], fill=(214, 90, 130), width=6)
                img.alpha_composite(frente1)
            p.extras_antes.append(lambda img, t: img.alpha_composite(frente1))
            p.extras_antes.append(cortina)
            p.pausa(1.0)
        else:
            p.extras_antes.append(lambda img, t: img.alpha_composite(frente1))
        dd = p.duracao
        p.zoom = lambda t: (1 + (zoom_fim - 1) * ease(t / dd), (1000, 520))
        return p
    p = plano_janela([1, 2], zoom_fim=1.10, camera=True)
    p.corte = "seco"
    P.append(p)

    # ===== ABERTURA =====
    f, d = ga.abertura(2, TITULO, modelo="etiqueta")
    P.append(PlanoFuncao(f, d, sons=[(0.0, "vinheta")], musica=0.0))

    # ===== CENA 2: jardim do Seu Orlando =====
    orl_b = sem(gp.ORLANDO, "objeto", pose=("baixo", "baixo"), olhar=1, boca="o")
    orl_aponta = sem(gp.ORLANDO, "objeto", pose=("baixo", "acena"), olhar=1)
    orlando = Ator("orlando", ficha(orl_b), 760, chao=gf.CHAO + 10, s=1.0)
    leo = Ator("leo", ficha(LEO_COLO, olhar=-1), 1400, chao=gf.CHAO + 10, s=1.0)
    p = Plano(fundo_jardim_lurdes, [orlando], pre=0.4)
    bal_o = (700, 200, (760, 360), 560, 40)
    t3 = p.fala(3, balao=bal_o)
    gotas = onomatopeia("SNIF!", 80, cor=(120, 200, 255), angulo=-8)
    p.extras.append(lambda img, t: cola_pop(img, gotas, t - t3 - 0.6, 1060, 300) if 0 <= t - t3 - 0.6 < 1.8 else None)
    p.pausa(0.3)
    P.append(p)

    orlando = Ator("orlando", ficha(orl_b), 760, chao=gf.CHAO + 10, s=1.0)  # outro ator: o do plano anterior fica parado
    p = Plano(fundo_jardim_lurdes, [orlando, leo], corte="seco", pre=1.0)
    leo.mov = lambda t: (700 * (1 - ease(min(1, t / 0.9))), -abs(math.sin(t * 10)) * 14 * (t < 0.9))
    bal_o2 = (520, 200, (760, 360), 560, 40)
    bal_l = (1400, 200, (1400, 380), 560, 40)
    p.fala(4, balao=bal_l)
    t5 = p.fala(5, balao=bal_o2)
    orl_ap = Ator("orlando", ficha(orl_aponta), 760, chao=gf.CHAO + 10, s=1.0)
    t6 = p.fala(6)
    mrau = onomatopeia("MRAU.", 60, cor=(255, 170, 60), angulo=-6)
    p.extras.append(lambda img, t: cola_pop(img, mrau, t - t6, 1240, 560) if 0 <= t - t6 < 1.4 else None)
    p.fala(7, balao=bal_l)
    p.pausa(0.4)
    t8 = p.fala(8, balao=bal_o2)
    p.pausa(0.2)
    t_sai = p.marca("sai")
    p.som("bate-porta", 0.45)
    pa = onomatopeia("PÁ!", 120, cor=(255, 90, 60), angulo=-10)
    p.extras.append(lambda img, t: cola_pop(img, pa, t - t_sai - 0.45, 240, 420) if 0 <= t - t_sai - 0.45 < 1.2 else None)

    def porta_abre(img, t):
        """A porta verde abre quando o Orlando chega e bate (PÁ!) assim que ele entra."""
        if not (t_sai + 0.12 <= t < t_sai + 0.45):
            return
        ch = gf.CHAO
        d = ImageDraw.Draw(img)
        d.rectangle([128, 368, 332, ch], fill=(40, 34, 40), outline=INK, width=6)
        peca(img, lambda m: m.polygon([(128, 368), (70, 350), (70, ch + 14), (128, ch)], fill=255), (60, 120, 80), ow=5)
        dxy = orl_sai.mov(t)  # os extras vêm depois dos atores: o Orlando é desenhado de novo, na frente da porta
        if dxy is not None:
            spr, (ox, oy) = orl_sai.sprite("fechada")
            img.paste(spr, (int(ox + dxy[0]), int(oy + dxy[1])), spr)
    p.extras_antes.append(porta_abre)
    p.pausa(0.6)
    t_poe = p.marca("poe_saco")  # o Léo deixa a terra no chão para o Orlando
    p.pausa(0.3)
    p.fala(9, balao=bal_l)
    p.pausa(0.5)
    ch_l = gf.CHAO + 10
    p.extras_antes.append(lambda img, t: saco_terra(img, lambda v: 1560 + v - 108, lambda v: ch_l + v + 66, 1.0) if t >= t_poe else None)
    entra = leo.mov
    leo.mov = lambda t: entra(t) if t < t_poe else None
    leo_sem = Ator("leo", ficha(LEO_GATO, olhar=-1), 1400, chao=gf.CHAO + 10, s=1.0)
    leo_sem.mov = lambda t: None if t < t_poe else (0, 0)
    # o Orlando aponta no "criminoso"; depois vai embora para a porta verde (x ~230)
    orlando.mov = lambda t: (0, 0) if t < t5 or t >= t6 else None
    orl_ap.mov = lambda t: (0, 0) if t5 <= t < t6 else None
    orl_sai = Ator("orlando", ficha(sem(orl_b, olhar=-1)), 760, chao=gf.CHAO + 10, s=1.0)
    orlando.mov = lambda t: (0, 0) if (t < t5 or t6 <= t < t_sai) else None
    orl_sai.mov = lambda t: None if t < t_sai else ((-530 * ease(min(1, (t - t_sai) / 0.45)), -abs(math.sin((t - t_sai) * 12)) * 12) if t < t_sai + 0.45 else None)
    p.atores = [orlando, orl_ap, orl_sai, leo, leo_sem]
    P.append(p)

    # ===== CENA 2B: a rua, o Léo na calçada e a Dona Gibi na janela =====
    rua = e1.fundo_rua()
    jan = {b: janelinha_dona(b) for b in ("fechada", "meia", "aberta")}
    dona_mini = Ator("dona", sprites=lambda b: jan[b])
    leo_rua = Ator("leo", ficha(dict(LEO_GATO, olhar=-1)), 1250, s=0.62)
    bal_l2 = (1100, 210, (1250, 520), 560, 40)
    p = Plano(rua, [dona_mini, leo_rua], pre=0.3)
    p.fala(10, balao=bal_l2)
    p.pausa(0.1)
    P.append(p)
    p = plano_janela([11], corte="seco", zoom_fim=1.04)
    P.append(p)
    p = Plano(rua, [dona_mini, leo_rua], corte="seco", pre=0.2)
    p.fala(12, balao=bal_l2)
    p.pausa(0.15)
    t_f1 = p.marca("fred1")
    p.som("vush")
    cab_inv = cabeca_fred(230).rotate(180)
    p.extras_antes.append(lambda img, t: espia(img, cab_inv, t, t_f1, 470, -cab_inv.height, -40, sobe=0.18, fica=0.55, desce=0.18))
    p.pausa(1.1)
    P.append(p)
    P.append(plano_janela([13], corte="seco", zoom_fim=1.06, fecha=True))

    # ===== CENA 3: a sala da casa 12, à noite =====
    def sala_atores(pula_t=None):
        def mov_pula(t):
            if pula_t is None or not (pula_t <= t < pula_t + 0.45):
                return (0, 0)
            return (0, -90 * math.sin(math.pi * (t - pula_t) / 0.45))
        sd, cd = sentado_em(POLT_CX, POLT_K)
        sl, cl = sentado_em(LUGAR_LEO, SOFA_K)
        sb, cb = sentado_em(LUGAR_BIA, SOFA_K)
        return [Ator("dona", sentada(ficha_dona_esq()), POLT_CX, chao=cd, s=sd, mov=mov_pula),
                Ator("leo", ficha(sem(gp.LEO, "detalhes_frente"), olhar=1.4, sentado=True, pose=("segura", "segura")), LUGAR_LEO, chao=cl, s=sl, mov=mov_pula),
                Ator("bia", ficha(gp.BIA, olhar=1.4, sentado=True, pose=("segura", "segura")), LUGAR_BIA, chao=cb, s=sb, mov=mov_pula)]
    jx0, jy0, jx1, jy1 = JAN_SALA

    def cortina_sala(t_ini):
        """A Dona fecha a cortina da esquerda até o meio (sobra uma fresta à direita)."""
        def f(img, t):
            k = 0.0 if t < t_ini else ease(min(1.0, (t - t_ini) / 0.5))
            xr = jx0 + (jx1 - jx0) * 0.55 * k
            if xr < jx0 + 4:
                return
            peca(img, lambda m: m.rectangle([jx0, jy0, xr, jy1], fill=255), (190, 90, 120))
            d = ImageDraw.Draw(img)
            for k2 in range(1, 4):
                xx = jx0 + (xr - jx0) * k2 / 4
                d.line([(xx, jy0), (xx, jy1)], fill=(160, 70, 100), width=5)
        return f
    bal_d = (1500, 180, (1560, 470), 560, 40)
    p = Plano(fundo_sala_noite, sala_atores(), pre=0.4)
    p.fala(14, balao=(900, 180, (865, 490), 560, 40))
    p.pausa(0.3)
    for n in (15, 16, 17, 18, 19, 20, 21, 22):
        quem = e1.FALAS[n][2]
        bal = bal_d if quem == "dona" else ((600, 180, (615, 480), 560, 40) if quem == "leo" else (900, 180, (865, 490), 560, 40))
        if n == 22:
            bal = (740, 180, (740, 480), 560, 40)
        p.fala(n, balao=bal)
    p.pausa(0.2)
    P.append(p)
    # close na Dona: o zíper na boca e a fofoca que ela não conta; o Fred espia pela fresta da janela
    p = Plano(fundo_sala_noite, sala_atores(), corte="seco", pre=0.2)
    bal_dc = (1060, 300, (1480, 560), 520, 40)
    t23 = p.fala(23, balao=bal_dc)
    zip_ = onomatopeia("ZÍÍÍP!", 70, cor=(250, 250, 250), angulo=6)
    p.extras.append(lambda img, t: cola_pop(img, zip_, t - t23 - 0.9, 1730, 620) if 0 <= t - t23 - 0.9 < 1.2 else None)
    p.fala(24, balao=(700, 300, (865, 560), 520, 40))
    p.fala(25, balao=bal_dc)
    p.pausa(0.6)
    p.fala(26, balao=bal_dc)
    p.pausa(0.2)
    t_f2 = p.marca("fred2")
    p.som("vush")
    cab = cabeca_fred(170)
    so_cab = cab.crop((0, 0, cab.width, int(cab.height * 0.66)))  # o cabelo e os óculos escuros (até os olhos)
    mask_jan = Image.new("L", (W, H))
    ImageDraw.Draw(mask_jan).rectangle([jx0 + 3, jy0 + 3, jx1 - 3, jy1 - 3], fill=255)
    jxc = (jx0 + jx1) / 2

    def fred2(img, t, t0=t_f2):
        if not (t0 <= t < t0 + 2.0):
            return
        L = Image.new("RGBA", (W, H))
        espia(L, so_cab, t, t0, jxc + 70, jy1 + 10, jy1 - so_cab.height - 6, sobe=0.7, fica=0.6, desce=0.5)
        L.putalpha(Image.composite(L.getchannel("A"), Image.new("L", (W, H)), mask_jan))
        img.alpha_composite(L)
        d = ImageDraw.Draw(img)  # os caixilhos da janela por cima (ele está do lado de fora do vidro)
        d.line([(jxc, jy0), (jxc, jy1)], fill=INK, width=6)
        d.line([(jx0 + 40, (jy0 + jy1) / 2), (jx1 - 40, (jy0 + jy1) / 2)], fill=INK, width=6)  # só no vidro, atrás das cortinas
    p.extras_antes.insert(1, fred2)
    p.pausa(2.0)
    t_toc = p.marca("toc")
    p.som("toc")
    toc = onomatopeia("TOC TOC TOC!", 90, cor=(255, 220, 60), angulo=-5)
    p.extras.append(lambda img, t: cola_pop(img, toc, t - t_toc, 330, 260) if 0 <= t - t_toc < 1.4 else None)
    p.pausa(0.6)
    t_pulo = p.marca("pulo")
    p.som("boing")
    p.atores = sala_atores(pula_t=t_pulo)
    p.pausa(0.6)
    p.fala(27, balao=(700, 300, (865, 560), 520, 40))  # quem pergunta é a Bia
    p.pausa(0.4)
    p.zoom = lambda t: (1.12, (1100, 560))
    P.append(p)

    # ===== a porta: o Fred de corpo inteiro =====
    fred = Ator("fred", ficha_fred(), 960, chao=1010, s=0.92)
    leo_p = Ator("leo", ficha(sem(gp.LEO, "detalhes_frente"), olhar=1), 330, chao=1060, s=0.8)
    bia_p = Ator("bia", ficha(gp.BIA, olhar=-1, pose=("cintura", "baixo")), 1620, chao=1060, s=0.8)
    bal_f = (960, 140, (960, 330), 640, 40)
    p = Plano(fundo_porta_fred, [fred, leo_p, bia_p], corte="seco", pre=0.3)  # corte seco: sem o chiado do vush
    p.fala(28, balao=bal_f)
    p.fala(29, balao=bal_f)
    p.pausa(0.5)
    P.append(p)
    # a Dona com a boca cheia de bolo
    # close na Dona, de boca cheia: ela pegou o bolo da mesinha
    atores_b = sala_atores()
    dona_bolo = Ator("dona", sentada(ficha_dona_esq(objeto=ep._bolo)), POLT_CX, chao=atores_b[0].chao, s=atores_b[0].s)
    atores_b[0] = dona_bolo
    p = Plano(fundo_sala_noite, atores_b, corte="seco", pre=0.5)
    nhac = onomatopeia("NHAC!", 50, cor=(255, 200, 80), angulo=8)
    p.extras.append(lambda img, t: cola_pop(img, nhac, t - 0.05, 1730, 470) if t < 1.0 else None)
    hx, hy = dona_bolo.cabeca()
    hy += 70 * dona_bolo.s  # sentada: a cabeça fica mais baixa
    k = dona_bolo.s

    def migalhas(img, t):
        d = ImageDraw.Draw(img)
        for mx, my in ((-40, 70), (30, 80), (60, 60), (-70, 60), (0, 95)):
            x, y = hx + mx * k, hy + (my + 30) * k
            d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=(150, 90, 50), outline=INK, width=2)
        for sx in (-1, 1):  # bochechas cheias
            d.ellipse([hx + (sx * 95 - 40) * k, hy - 10 * k, hx + (sx * 95 + 40) * k, hy + 70 * k], outline=INK, width=4)
    # (sem migalhas nem bochechas desenhadas no rosto: a dona achou estranho)
    p.fala(30, balao=(1310, 420, (1500, 520), 320, 26))
    p.pausa(0.3)
    p.zoom = lambda t: (1.75, (1560, 620))
    P.append(p)
    # de volta à porta: o cartão dourado e a saída
    fred = Ator("fred", ficha_fred(), 960, chao=1010, s=0.92)
    p = Plano(fundo_porta_fred, [fred, leo_p, bia_p], corte="seco", pre=0.2)
    p.fala(31, balao=bal_f)
    t32 = p.fala(32, balao=bal_f)
    cart = cartao_dourado(110)

    # o Fred estica o braço com o cartão, o Léo estica o dele e pega
    fs, ls = fred.s, leo_p.s
    mao_f = (fred.x - (66 + 187) * fs, fred.chao - 350 * fs)
    mao_l = (leo_p.x + (66 + 187) * ls, leo_p.chao - 350 * ls)
    t_ent = t32 + dur(32) * 0.45
    fred_e = Ator("fred", ficha_fred(pose=("estende", "baixo")), 960, chao=1010, s=0.92)
    leo_e = Ator("leo", ficha(sem(gp.LEO, "detalhes_frente"), olhar=1, pose=("baixo", "estende")), leo_p.x, chao=leo_p.chao, s=ls)
    fred_e.mov = lambda t: (0, 0) if t_ent <= t < t_ent + 1.5 else None
    leo_seg = Ator("leo", ficha(sem(gp.LEO, "detalhes_frente"), olhar=1, pose=("baixo", "segura")), leo_p.x, chao=leo_p.chao, s=ls)
    mao_seg = (leo_p.x + 70 * ls, leo_p.chao - 300 * ls)
    leo_e.mov = lambda t: (0, 0) if t_ent + 0.6 <= t < t_ent + 1.5 else None

    def cartao(img, t):
        if t < t_ent:
            return
        if t < t_ent + 0.9:  # na mão do Fred
            x, y = mao_f
        elif t < t_ent + 1.5:  # passa para a mão do Léo
            k = ease(min(1.0, (t - t_ent - 0.9) / 0.3))
            x, y = mao_f[0] + (mao_l[0] - mao_f[0]) * k, mao_f[1] + (mao_l[1] - mao_f[1]) * k
        else:  # o Léo fica com o cartão na mão, na frente do peito
            x, y = mao_seg[0], mao_seg[1] - cart.height * 0.32
        img.alpha_composite(cart, (int(x - cart.width / 2), int(y - cart.height / 2)))
        if t >= t_ent + 1.5:  # a mão do Léo por cima da borda de baixo do cartão (segurando)
            d = ImageDraw.Draw(img)
            hx, hy, r = mao_seg[0], mao_seg[1] + 4 * ls, 24 * ls
            d.rounded_rectangle([hx - r, hy - r * 0.8, hx + r, hy + r * 0.9], int(r * 0.6), fill=gp.LEO["pele"], outline=INK, width=max(2, int(7 * ls)))
    p.extras_antes.append(cartao)
    p.pausa(0.3)
    t_sai = p.marca("sai")
    fred.mov = lambda t: None if t_ent <= t < t_ent + 1.5 else ((0, 0) if t < t_sai else ((260 * ease(min(1, (t - t_sai) / 0.5)), -30 * ease(min(1, (t - t_sai) / 0.5))) if t < t_sai + 0.5 else None))
    p.pausa(0.5)
    t_fecha = p.marca("fecha")
    # a porta fecha por cima do vão (depois do Fred e antes do Léo e da Bia: eles ficam na frente)
    fecha = fechando_porta(t_fecha)
    p.atores = [fred, fred_e]
    frente_lb = [leo_p, bia_p]

    def frente(img, t):
        fecha(img, t)
        for a in frente_lb:
            if a is leo_p and t_ent + 0.6 <= t < t_ent + 1.5:
                a = leo_e  # o Léo com o braço esticado, pegando o cartão
            elif a is leo_p and t >= t_ent + 1.5:
                a = leo_seg  # depois, segurando o cartão na mão
            spr, (ox, oy) = a.sprite("fechada")
            img.paste(spr, (int(ox), int(oy)), spr)
    p.extras_antes.insert(0, frente)
    p.som("bate-porta", 0.3)
    pa2 = onomatopeia("PÁ!", 120, cor=(255, 90, 60), angulo=8)
    p.extras.append(lambda img, t: cola_pop(img, pa2, t - t_fecha - 0.3, 960, 300) if 0 <= t - t_fecha - 0.3 < 1.2 else None)
    p.pausa(2.0)  # silêncio
    P.append(p)

    # ===== CENA 4: tela dividida em três =====
    mari = Ator("mari", ficha(sem(gp.MARI, "objeto", pose=("segura", "segura"), olhar=1)), PAINEL // 2 - 60, chao=1000, s=0.6)
    tito = Ator("tito", ficha(sem(gp.TITO, "objeto", pose=("segura", "segura"))), PAINEL + PAINEL // 2 - 60, chao=1000, s=0.6)
    clara = Ator("clara", ficha(sem(gp.CLARA, pose=("segura", "segura"))), 2 * PAINEL + 200, chao=990, s=0.6)
    p = Plano(fundo_tres, [mari, tito, clara], pre=0.2)
    p.som("ding-dong")
    env = envelope(130)
    env_ab = envelope(130, aberto=True)
    falas_env = {}
    bal = {33: (PAINEL // 2, 170, (PAINEL // 2 - 60, 560), 420, 36),
           34: (PAINEL + PAINEL // 2, 170, (PAINEL + PAINEL // 2 - 60, 560), 420, 36),
           35: (2 * PAINEL + PAINEL // 2, 170, (2 * PAINEL + 200, 560), 420, 36)}
    p.pausa(1.2)
    for n, a in ((33, mari), (34, tito), (35, clara)):
        p.som("papel", 0.1)
        falas_env[n] = (p.fala(n, antes=0.35, balao=bal[n]), a)
        p.pausa(0.15)
    p.pausa(1.4)  # (sem o Fred espiando atrás da cerca: a dona pediu para tirar)

    def envelopes(img, t):
        for n, (tn, a) in falas_env.items():
            if t < tn - 0.2:  # saindo da caixa de correio, ao lado da porta
                s = an.pop(t - 0.2)
                if s > 0.02:
                    e = env.resize((max(1, int(env.width * 0.8 * s)), max(1, int(env.height * 0.8 * s))), Image.BICUBIC)
                    bx, by = CAIXA[n]
                    img.alpha_composite(e, (int(bx - e.width / 2), int(by + 14 - e.height * 0.75)))
                    ImageDraw.Draw(img).line([(bx - 40, by + 12), (bx + 40, by + 12)], fill=INK, width=6)
            else:  # aberto, na mão
                hx_, hy_ = a.x, a.chao - 300 * a.s
                img.alpha_composite(env_ab, (int(hx_ - env_ab.width / 2), int(hy_ - env_ab.height / 2)))

    p.extras_antes += [envelopes, lambda img, t: cerca_clara(img), divisorias]
    ding = onomatopeia("DING-DONG!", 90, cor=(255, 220, 60), angulo=-4)
    p.extras.append(lambda img, t: cola_pop(img, ding, t - 0.2, 960, 120) if 0.2 <= t < 1.4 else None)
    P.append(p)

    # ===== CENA 5: o convite do Richard =====
    P.append(plano_convite())

    # ===== TELA FINAL =====
    P.append(tela_final())
    return P


def main():
    e1.episodio = episodio
    e1.main()


if __name__ == "__main__":
    main()
