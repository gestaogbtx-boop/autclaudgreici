"""Gibilândia City, Ep. 7 "Gibizeira nº 1": cenários, objetos e fichas do show do Tito.

O palco da Casa de Shows Gibizeira (o mesmo visual da tela final do Ep. 6, que a dona aprovou: cortina vermelha, tablado,
holofotes e o letreiro de lâmpadas), a plateia vista do palco, a moto, o capacete, o banquinho com a mochila de entrega,
o microfone no pedestal, o caderninho da Dona e a Dona Vilma (costureira, personagem nova, sem fala).
"""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont  # noqa: E402
import gibilandia_ep01 as ep  # noqa: E402
import gibilandia_ep05_cenas as c5  # noqa: E402
import gibilandia_ep06_cenas as c6  # noqa: E402
import gibilandia_fundos as gf  # noqa: E402
import gibilandia_personagens as gp  # noqa: E402
from gibilandia_personagens import peca, INK  # noqa: E402

W, H = 1920, 1080
FB = ep.FONT_B
ROXO, ROXO_ALTO = (44, 22, 60), (58, 28, 76)
VERMELHO, VERMELHO_ESC = (200, 30, 44), (160, 20, 36)
TABLADO = 880  # onde começa o tablado (o chão do palco)
CH_PALCO = 968  # os pés do Tito no palco
X_MOTO, X_BANCO, X_MIC = 420, 930, 1110
X_TITO = X_MIC + 190  # o Tito fica à direita do pedestal: o microfone na altura da boca, sem tapar o rosto  # onde a moto para, o banquinho e o pedestal do microfone
PLACA = (70, 96, 690, 330)  # o letreiro GIBIZEIRA, no alto à esquerda (os balões ficam à direita)


def _f(tam):
    return ImageFont.truetype(FB, max(8, int(tam)))


# ---------------- o palco ----------------
def fundo_palco():
    img = Image.new("RGBA", (W, H), ROXO + (255,))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 700], fill=ROXO_ALTO)
    # a parede do fundo: tábuas verticais escuras
    for x in range(160, W - 140, 120):
        d.line([(x, 70), (x, TABLADO)], fill=(50, 24, 68), width=6)
    luz = Image.new("RGBA", (W, H))
    dl = ImageDraw.Draw(luz)
    for x0, x1 in ((420, 640), (1500, 1080)):  # os holofotes
        dl.polygon([(x0 - 30, -20), (x0 + 30, -20), (x1 + 420, 940), (x1 - 420, 940)], fill=(255, 236, 170, 46))
    dl.ellipse([X_MIC - 420, TABLADO + 10, X_MIC + 420, TABLADO + 120], fill=(255, 236, 170, 60))  # o círculo de luz no chão
    img.alpha_composite(luz)
    d = ImageDraw.Draw(img)
    d.rectangle([0, TABLADO, W, H], fill=(150, 96, 60), outline=INK, width=8)  # o tablado
    for x in range(-200, W + 200, 240):
        d.line([(x, TABLADO), (x - 120, H)], fill=(110, 68, 42), width=5)
    for sx in (0, 1):  # a cortina vermelha, dos dois lados
        for k in range(4):
            x0 = k * 60 if sx == 0 else W - (k + 1) * 60
            peca(img, lambda m, x0=x0: m.rectangle([x0, -20, x0 + 60, TABLADO + 20], fill=255), VERMELHO if k % 2 == 0 else VERMELHO_ESC, ow=5)
        xb = 240 if sx == 0 else W - 240
        peca(img, lambda m, xb=xb: m.ellipse([xb - 40, 520, xb + 40, 576], fill=255), (250, 200, 70), ow=5)
    peca(img, lambda m: m.rectangle([-20, -20, W + 20, 60], fill=255), VERMELHO_ESC, ow=8)  # o bandô
    d = ImageDraw.Draw(img)
    for x in range(0, W + 1, 160):
        d.pieslice([x - 80, -10, x + 80, 120], 0, 180, fill=VERMELHO, outline=INK, width=6)
    # o letreiro de lâmpadas: GIBIZEIRA / O SHOW DO TITO
    peca(img, lambda m: m.rounded_rectangle(PLACA, 36, fill=255), (255, 244, 214), ow=8)
    x0, y0, x1, y1 = PLACA
    cx = (x0 + x1) / 2
    for dx, dy, cor in ((5, 6, INK), (0, 0, (226, 34, 44))):
        d.text((cx + dx, y0 + 112 + dy), "GIBIZEIRA", font=_f(104), fill=cor, anchor="mm", stroke_width=6, stroke_fill=INK)
    peca(img, lambda m: m.rounded_rectangle([cx - 200, y1 - 84, cx + 200, y1 - 34], 14, fill=255), (255, 214, 60), ow=5)
    d.text((cx, y1 - 59), "O SHOW DO TITO", font=_f(36), fill=INK, anchor="mm")
    return img


def lampadas(img, t, rapido=False):
    """As lâmpadas do letreiro, piscando em volta (rápido = na vinheta do fim)."""
    d = ImageDraw.Draw(img)
    x0, y0, x1, y1 = PLACA
    pts = [(x, y0) for x in range(x0 + 40, x1 - 20, 64)] + [(x1, y) for y in range(y0 + 46, y1 - 20, 64)] \
        + [(x, y1) for x in range(x1 - 40, x0 + 20, -64)] + [(x0, y) for y in range(y1 - 46, y0 + 20, -64)]
    v = 12 if rapido else 5
    for k, (x, y) in enumerate(pts):
        acesa = (k + int(t * v)) % 3 != 0
        cor = ((255, 214, 60) if k % 2 else (255, 255, 255)) if acesa else (150, 150, 166)
        d.ellipse([x - 15, y - 15, x + 15, y + 15], fill=cor, outline=INK, width=4)


def pedestal(img, x=X_MIC, chao=CH_PALCO, s=0.9):
    """O microfone no pedestal: base redonda, a haste e o microfone na altura da boca, um pouco à esquerda dele."""
    topo = chao - 400 * s
    peca(img, lambda m: m.ellipse([x - 70 * s, chao - 18 * s, x + 70 * s, chao + 10 * s], fill=255), (40, 40, 48), ow=5)
    peca(img, lambda m: m.line([(x, chao - 6 * s), (x, topo)], fill=255, width=int(12 * s)), (70, 70, 80), ow=4)
    peca(img, lambda m: m.line([(x, topo), (x + 40 * s, topo - 40 * s)], fill=255, width=int(10 * s)), (70, 70, 80), ow=4)
    peca(img, lambda m: m.rounded_rectangle([x + 26 * s, topo - 92 * s, x + 66 * s, topo - 30 * s], int(14 * s), fill=255), (60, 60, 70), ow=5)
    peca(img, lambda m: m.ellipse([x + 20 * s, topo - 120 * s, x + 72 * s, topo - 70 * s], fill=255), (190, 194, 204), ow=5)


def banquinho(img, x=X_BANCO, chao=CH_PALCO, s=0.9, capacete_em_cima=False, mochila=True):
    """O banquinho alto de bar; em cima, a mochila de entrega (e o capacete, depois que ele tira)."""
    topo = chao - 300 * s
    for sx in (-1, 1):
        peca(img, lambda m, sx=sx: m.line([(x + sx * 30 * s, topo), (x + sx * 62 * s, chao)], fill=255, width=int(12 * s)), (120, 74, 40), ow=4)
    peca(img, lambda m: m.line([(x - 50 * s, chao - 110 * s), (x + 50 * s, chao - 110 * s)], fill=255, width=int(9 * s)), (120, 74, 40), ow=3)
    peca(img, lambda m: m.rounded_rectangle([x - 74 * s, topo - 26 * s, x + 74 * s, topo + 6 * s], int(12 * s), fill=255), (200, 40, 50), ow=5)
    if mochila:
        mochila_entrega(img, x - 20 * s, topo - 26 * s, 0.62 * s)
    if capacete_em_cima:
        capacete_solto(img, x + 50 * s, topo - 26 * s, 0.75 * s)


def mochila_entrega(img, cx, base, s=1.0):
    """A mochila térmica quadrada do TITO FAST (vermelha, com o raio amarelo)."""
    peca(img, lambda m: m.rounded_rectangle([cx - 120 * s, base - 220 * s, cx + 120 * s, base], int(20 * s), fill=255), (226, 56, 50), ow=6)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([cx - 96 * s, base - 196 * s, cx + 96 * s, base - 150 * s], int(8 * s), fill=(255, 214, 60), outline=INK, width=4)
    d.text((cx, base - 173 * s), "TITO FAST", font=_f(30 * s), fill=INK, anchor="mm")
    raio = [(10, -140), (-26, -80), (-4, -80), (-30, -24), (34, -96), (10, -96), (32, -140)]
    peca(img, lambda m: m.polygon([(cx + x * s, base + y * s) for x, y in raio], fill=255), (255, 214, 40), ow=4)


def _casco(img, cx, cy, r, cor=(240, 120, 30)):
    peca(img, lambda m: m.chord([cx - r, cy - r, cx + r, cy + r], 160, 380, fill=255), cor, ow=6)
    d = ImageDraw.Draw(img)
    d.arc([cx - r * 0.78, cy - r * 0.78, cx + r * 0.78, cy + r * 0.78], 200, 340, fill=(255, 214, 60), width=max(4, int(r * 0.12)))


def capacete_solto(img, cx, base, s=1.0):
    """O capacete em cima do banquinho (ou na mão): o casco laranja com a faixa amarela."""
    r = 120 * s
    _casco(img, cx, base - r * 0.3, r)
    peca(img, lambda m: m.rounded_rectangle([cx - r, base - r * 0.36, cx + r, base], int(10 * s), fill=255), (40, 40, 46), ow=5)


def capacete_cabeca(img, hc, s):
    """Capacete aberto na cabeça do Tito: o casco cobre o boné e desce pelos lados, o rosto fica livre."""
    cx, cy = hc
    r = 150 * s
    for sx in (-1, 1):  # as laterais, até a altura do queixo, por fora do rosto
        peca(img, lambda m, sx=sx: m.rounded_rectangle([cx + sx * 126 * s - 30 * s, cy - 60 * s, cx + sx * 126 * s + 30 * s, cy + 70 * s], int(24 * s), fill=255), (240, 120, 30), ow=5)
    peca(img, lambda m: m.chord([cx - r, cy - 30 * s - r, cx + r, cy - 30 * s + r], 180, 360, fill=255), (240, 120, 30), ow=6)
    d = ImageDraw.Draw(img)
    d.arc([cx - r * 0.78, cy - 30 * s - r * 0.78, cx + r * 0.78, cy - 30 * s + r * 0.78], 200, 340, fill=(255, 214, 60), width=max(4, int(r * 0.12)))


def capacete_mao(img, X, Y, s):
    """objeto: o capacete seguro com as duas mãos, na frente da barriga."""
    capacete_solto(img, X(0), Y(-250), 0.8 * s)


def mochila_mao(img, X, Y, s):
    """objeto: a mochila de entrega segura na frente do corpo."""
    mochila_entrega(img, X(0), Y(-230), 0.7 * s)


# ---------------- a moto estacionada (o Ep. 1 tem a mesma) ----------------
def moto_parada(img, x=X_MOTO, chao=CH_PALCO + 6, s=0.9):
    X = lambda v: x + v * s  # noqa: E731
    Y = lambda v: chao + v * s  # noqa: E731
    gf.moto_atras(img, X, Y, s)
    peca(img, lambda m: m.line([(X(-10), Y(-70)), (X(30), Y(0))], fill=255, width=int(10 * s)), (60, 60, 66), ow=3)  # o descanso
    gf.moto_frente(img, X, Y, s)


# ---------------- a plateia ----------------
CH_FRENTE, S_FRENTE = 1074, 0.74  # a primeira fila
CH_TRAS, S_TRAS = 820, 0.56  # a segunda fila
PASSO = 270  # a mesma distância entre as cadeiras nas duas filas
X_DONA, X_LEO, X_BIA, X_RIC = 300, 300 + 2 * PASSO, 300 + 3 * PASSO, 300 + 5 * PASSO
X_LEILA, X_VILMA = 300 + PASSO, 300 + 4 * PASSO  # sentadas bem no meio da cadeira de trás


def poltrona(img, cx, chao, s, cor=(190, 30, 46)):
    """O encosto da poltrona de teatro, atrás de quem está sentado."""
    peca(img, lambda m: m.rounded_rectangle([cx - 130 * s, chao - 470 * s, cx + 130 * s, chao - 150 * s], int(46 * s), fill=255), cor, ow=5)
    peca(img, lambda m: m.rounded_rectangle([cx - 150 * s, chao - 240 * s, cx + 150 * s, chao - 170 * s], int(20 * s), fill=255), (150, 20, 36), ow=5)


def _cabecinha(img, cx, cy, s, rnd):
    """Gente lá do fundo da plateia: só a cabeça e os ombros, sem rosto (fica pequenininho e escuro)."""
    pele = rnd.choice(((232, 180, 140), (150, 98, 70), (120, 80, 56), (240, 200, 170), (200, 140, 100)))
    roupa = rnd.choice(((80, 120, 200), (230, 120, 60), (90, 170, 110), (200, 80, 140), (250, 210, 80), (130, 100, 200)))
    cab = rnd.choice(((40, 28, 24), (112, 70, 40), (250, 220, 110), (190, 190, 196), (200, 80, 40)))
    peca(img, lambda m: m.rounded_rectangle([cx - 52 * s, cy + 30 * s, cx + 52 * s, cy + 110 * s], int(30 * s), fill=255), roupa, ow=4)
    peca(img, lambda m: m.ellipse([cx - 40 * s, cy - 40 * s, cx + 40 * s, cy + 40 * s], fill=255), pele, ow=4)
    peca(img, lambda m: m.chord([cx - 42 * s, cy - 44 * s, cx + 42 * s, cy + 30 * s], 180, 360, fill=255), cab, ow=4)


def fundo_plateia():
    img = Image.new("RGBA", (W, H), (40, 20, 56, 255))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 300], fill=(30, 14, 44))
    for x in range(60, W, 220):  # as arandelas da parede do fundo
        peca(img, lambda m, x=x: m.pieslice([x - 34, 70, x + 34, 138], 180, 360, fill=255), (255, 214, 120), ow=4)
    luz = Image.new("RGBA", (W, H))
    ImageDraw.Draw(luz).ellipse([-200, 380, W + 200, H + 300], fill=(255, 220, 150, 34))  # a luz que vem do palco
    img.alpha_composite(luz)
    rnd = random.Random(7)
    # as fileiras do fundo: gente pequenininha nas poltronas
    for fy, fs in ((300, 0.42), (400, 0.5)):
        for k, x in enumerate(range(80 + (60 if fy == 400 else 0), W, 150)):
            poltrona(img, x, fy + 300 * fs, fs, cor=(150, 24, 40))
            if rnd.random() < 0.8:
                _cabecinha(img, x, fy + 300 * fs - 300 * fs, fs * 1.3, rnd)
    # a segunda fila (os moradores do meio) e a primeira (bem perto)
    for k in range(-2, 7):
        poltrona(img, X_DONA + k * PASSO, CH_TRAS, S_TRAS)
    return img


def poltronas_frente(img):
    """Os encostos da primeira fila (desenhados antes dos atores da frente)."""
    for x in (X_DONA + k * PASSO for k in range(-1, 7)):  # fila inteira, sem buracos
        poltrona(img, x, CH_FRENTE, S_FRENTE)


# ---------------- objetos de mão ----------------
def caderninho(img, X, Y, s, caneta=0.0):
    """O caderninho de anotações da Dona, aberto nas mãos, com a caneta (caneta: 0 a 1, onde a ponta está na linha)."""
    peca(img, lambda m: m.rounded_rectangle([X(-66), Y(-352), X(66), Y(-262)], int(8 * s), fill=255), (250, 120, 170), ow=5)
    peca(img, lambda m: m.rectangle([X(-58), Y(-344), X(58), Y(-270)], fill=255), (252, 250, 240), ow=3)
    d = ImageDraw.Draw(img)
    for k in range(3):
        d.line([(X(-48), Y(-330 + k * 20)), (X(-48 + 40 + 50 * min(1, caneta * 3 - k)), Y(-330 + k * 20))], fill=(120, 120, 140), width=max(2, int(4 * s))) if caneta * 3 > k else None
    d.line([(X(0), Y(-350)), (X(0), Y(-264))], fill=(200, 90, 130), width=max(2, int(4 * s)))
    px = -40 + 90 * (caneta * 3 % 1)
    py = -330 + 20 * min(2, int(caneta * 3))
    peca(img, lambda m: m.line([(X(px), Y(py)), (X(px + 40), Y(py - 70))], fill=255, width=int(12 * s)), (60, 110, 220), ow=3)


def caderno(caneta):
    return lambda img, X, Y, s: caderninho(img, X, Y, s, caneta)


def costura(img, X, Y, s):
    """A Dona Vilma com um pedaço de pano verde (a asa de dragão) e a agulha com linha vermelha."""
    asa = [(-80, -330), (-10, -380), (60, -350), (90, -300), (40, -306), (20, -270), (-20, -296), (-60, -268)]
    peca(img, lambda m: m.polygon([(X(x), Y(y)) for x, y in asa], fill=255), (90, 180, 100), ow=4)
    d = ImageDraw.Draw(img)
    d.line([(X(30), Y(-330)), (X(70), Y(-400))], fill=(210, 214, 224), width=max(2, int(5 * s)))
    d.line([(X(70), Y(-400)), (X(10), Y(-360)), (X(-30), Y(-330))], fill=(220, 40, 50), width=max(2, int(3 * s)))


# ---------------- fichas ----------------
def _fita_metrica(img, X, Y, s):
    """A fita métrica amarela por cima dos ombros, caindo dos dois lados do peito (por cima da blusa, não do pescoço)."""
    for sx in (-1, 1):
        pts = [(X(sx * 50), Y(-430)), (X(sx * 58), Y(-360)), (X(sx * 54), Y(-290))]
        peca(img, lambda m, pts=pts: m.line(pts, fill=255, width=int(20 * s), joint="curve"), (250, 210, 60), ow=3)
        d = ImageDraw.Draw(img)
        for k in range(5):
            y = -420 + k * 26
            d.line([(X(sx * 54 - 6), Y(y)), (X(sx * 54 + 4), Y(y))], fill=INK, width=max(1, int(3 * s)))


def _oculos_vilma(img, hc, s):
    d = ImageDraw.Draw(img)
    cx, cy = hc
    for sx in (-1, 1):
        d.ellipse([cx + sx * 44 * s - 30 * s, cy - 6 * s, cx + sx * 44 * s + 30 * s, cy + 46 * s], outline=(150, 60, 160), width=max(3, int(6 * s)))
    d.line([(cx - 14 * s, cy + 14 * s), (cx + 14 * s, cy + 14 * s)], fill=(150, 60, 160), width=max(3, int(6 * s)))


# Dona Vilma (personagem nova, sem fala): a costureira mais requisitada da cidade. Cabelo grisalho de cachinhos, óculos
# roxos, blusa lilás com decote pequeno em U, saia azul e a fita métrica nos ombros.
VILMA = c5.com_decote(dict(pele=(214, 160, 120), camisa=(196, 150, 230), calca=(60, 80, 150), baixo="saia", sapato=(120, 70, 50),
                           cabelo="cachos", cor_cabelo=(176, 176, 186), cor_sobr=(140, 140, 150), sobrancelha=6,
                           detalhes_cabeca=[_oculos_vilma], detalhes_tronco=[_fita_metrica], pose=("segura", "segura"), objeto=costura))

_SEM = ("objeto",)
TITO = c5.com_decote({k: v for k, v in gp.TITO.items() if k not in _SEM}, "V")
TITO_CAPACETE = dict(TITO, detalhes_cabeca=list(TITO.get("detalhes_cabeca", [])) + [capacete_cabeca])
LEO, BIA = c6.LEO, c6.BIA
LEILA = c5.com_decote({k: v for k, v in gp.LEILA.items() if k not in _SEM}, "V")
RICHARD = c6.RICHARD


def ficha_dona(pose=("segura", "segura"), objeto=None, olhar=0):
    """A Dona de sempre (casaquinho verde e saia lilás, de bobes), sentada na primeira fila."""
    base = c5.ficha_dona(pose=pose, objeto=objeto, olhar=olhar)

    def f(b):
        d = base(b)
        d["sentado"] = True
        if objeto is not None:  # com o caderninho nas mãos, o decote vai por baixo (o pescoço nunca por cima do que ela segura)
            frente = list(d.get("detalhes_frente", []))
            d["detalhes_tronco"] = list(d.get("detalhes_tronco", [])) + frente[-1:]
            d["detalhes_frente"] = frente[:-1]
        return d
    return f
