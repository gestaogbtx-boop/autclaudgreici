"""Ep. 6, "O Bilhete": roupas, objetos e cenários novos (o salão da Leila por fora e por dentro, a mansão de dia,
a calçada da casa 12) e a folha de personagens para a dona conferir antes das cenas.

  python3 gibilandia_ep06_cenas.py folha  -> ../gibilandia/ep06/prints/00-personagens-ep06.png
"""
import math
import os
import random
import sys

from PIL import ImageOps, Image, ImageDraw, ImageFont

import gibilandia_ep01 as ep
import gibilandia_ep04_cenas as c4
import gibilandia_ep05_cenas as c5
import gibilandia_fundos as gf
import gibilandia_personagens as gp
from gibilandia_personagens import INK, peca, membro

W, H = 1920, 1080
FB = ep.FONT_B
CH = c5.CH
PRINTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "gibilandia", "ep06", "prints")
RUIVO = (214, 74, 36)
ROSA_SALAO = (250, 206, 222)


def _f(tam):
    return ImageFont.truetype(FB, max(8, int(tam)))


# ---------- a Dona Gibi de caminhada: os bobes de sempre, mais viseira e tênis ----------
def viseira(img, hc, s):
    """Viseira de caminhada: a faixa na testa, por baixo dos bobes, e a aba para a frente."""
    cx, cy = hc
    cor, aba = (250, 250, 252), (240, 80, 140)
    peca(img, lambda d: d.chord([cx - 122 * s, cy - 96 * s, cx + 122 * s, cy - 6 * s], 180, 360, fill=255), aba, ow=4)
    peca(img, lambda d: d.rounded_rectangle([cx - 104 * s, cy - 84 * s, cx + 104 * s, cy - 54 * s], int(10 * s), fill=255), cor, ow=4)


def ficha_dona(pose=("segura", "segura"), objeto=None, olhar=1, sentada=False):
    """A Dona do Ep. 6 (dona, 16/12/2026): roupa de musculação, de legging, camiseta e tênis; DE BOBES e de viseira."""
    base = c5.ficha_dona(pose=pose, objeto=objeto, olhar=olhar)

    def f(b):
        d = base(b)
        cab = d["cabeca_img"]
        d["cabeca_img"] = lambda img, hc, s: (cab(img, hc, s), viseira(img, hc, s))
        pele, TEE, LEG = d["pele"], (250, 120, 170), (60, 50, 110)

        def mangas(img, X, Y, s):  # a manga curta da camiseta, nos ombros
            for sx in (-1, 1):
                peca(img, lambda m, sx=sx: m.rounded_rectangle([X(sx * 70 - 26), Y(-412), X(sx * 70 + 26), Y(-362)], int(14 * s), fill=255), TEE, ow=4)

        def faixa(img, X, Y, s):  # a listra da legging
            m = ImageDraw.Draw(img)
            for sx in (-1, 1):
                m.line([(X(sx * 44), Y(-200)), (X(sx * 44), Y(-40))], fill=(250, 120, 170), width=max(3, int(7 * s)))
        # com o Pipoca (ou outra coisa) no colo, o decote vai POR BAIXO: senão o pescoço dela cobre a cabeça do gato (dona, 16/12/2026)
        gola = c5.decote(pele, "U", larg=36)
        d.update(camisa=TEE, calca=LEG, baixo="calca", manga=pele, sapato=(250, 250, 250),
                 detalhes_tronco=[gola] if objeto is not None else [],
                 detalhes_frente=[mangas] + ([] if objeto is not None else [gola]) + ([] if sentada else [faixa]))
        if sentada:
            d["sentado"] = True
        return d
    return f


# ---------- o Pipoca ----------
def pipoca_deitado(img, cx, chao, s, puxado=0.0):
    """O Pipoca deitado de barriga no chão, esticado, de olho fechado, sendo arrastado pela coleira (a cabeça vai na frente)."""
    LAR, ESC = (246, 150, 50), (214, 110, 30)
    X = lambda x: cx + x * s  # noqa: E731
    Y = lambda y: chao + y * s  # noqa: E731
    membro(img, [(X(-150), Y(-30)), (X(-215), Y(-24)), (X(-250), Y(-50 - 10 * puxado))], 22 * s, LAR)  # rabo para trás
    for x in (-120, -90):  # patas de trás esticadas
        peca(img, lambda d, x=x: d.rounded_rectangle([X(x - 60), Y(-20), X(x), Y(4)], int(12 * s), fill=255), LAR)
    peca(img, lambda d: d.rounded_rectangle([X(-150), Y(-86), X(70), Y(0)], int(42 * s), fill=255), LAR)
    for x in (40, 76):  # patas da frente
        peca(img, lambda d, x=x: d.rounded_rectangle([X(x), Y(-18), X(x + 70), Y(6)], int(12 * s), fill=255), LAR)
    hx, hy = 96, -62
    for sx in (-1, 1):
        peca(img, lambda d, sx=sx: d.polygon([(X(hx + sx * 46), Y(hy - 34)), (X(hx + sx * 30), Y(hy - 86)), (X(hx + sx * 8), Y(hy - 44))], fill=255), LAR)
    peca(img, lambda d: d.ellipse([X(hx - 58), Y(hy - 54), X(hx + 58), Y(hy + 54)], fill=255), LAR)
    d = ImageDraw.Draw(img)
    for x in (-18, 0, 18):
        d.line([(X(hx + x), Y(hy - 52)), (X(hx + x), Y(hy - 32))], fill=ESC, width=max(2, int(6 * s)))
    for x in (-110, -70, -30):
        d.arc([X(x - 12), Y(-84), X(x + 12), Y(-40)], 200, 340, fill=ESC, width=max(2, int(6 * s)))
    for sx in (-1, 1):  # olhos fechados, de preguiça
        d.arc([X(hx + sx * 24 - 12), Y(hy - 14), X(hx + sx * 24 + 12), Y(hy + 6)], 20, 160, fill=INK, width=max(2, int(4 * s)))
    d.polygon([(X(hx - 7), Y(hy + 16)), (X(hx + 7), Y(hy + 16)), (X(hx), Y(hy + 24))], fill=(240, 110, 120))
    for sx in (-1, 1):
        for k in (-1, 1):
            d.line([(X(hx + sx * 20), Y(hy + 22 + k * 4)), (X(hx + sx * 58), Y(hy + 18 + k * 10))], fill=INK, width=max(1, int(3 * s)))
    d.line([(X(hx - 40), Y(hy + 46)), (X(hx + 40), Y(hy + 46))], fill=(60, 120, 220), width=max(3, int(9 * s)))  # coleira
    return X(hx + 30), Y(hy + 46)  # onde a guia prende


def guia(img, mao, gato):
    """A guia da coleira, da mão da Dona até o gato."""
    d = ImageDraw.Draw(img)
    meio = ((mao[0] + gato[0]) / 2, max(mao[1], gato[1]) - 6)
    d.line([mao, meio, gato], fill=INK, width=9, joint="curve")
    d.line([mao, meio, gato], fill=(60, 120, 220), width=5, joint="curve")


# ---------- objetos de mão ----------
def pente(img, X, Y, s, x=0, y=-318):
    peca(img, lambda d: d.rounded_rectangle([X(x - 52), Y(y - 30), X(x + 52), Y(y - 12)], int(6 * s), fill=255), (240, 80, 160), ow=4)
    d = ImageDraw.Draw(img)
    for k in range(-46, 47, 12):
        d.line([(X(x + k), Y(y - 12)), (X(x + k), Y(y + 14))], fill=INK, width=max(2, int(5 * s)))


def pente_alto(img, X, Y, s):
    """O pente na mão que acena (a mão do tchau)."""
    pente(img, X, Y, s, x=150, y=-470)


def esponja(img, X, Y, s, x=0, y=-312):
    peca(img, lambda d: d.rounded_rectangle([X(x - 44), Y(y - 30), X(x + 44), Y(y + 22)], int(12 * s), fill=255), (250, 214, 70), ow=4)
    peca(img, lambda d: d.rounded_rectangle([X(x - 44), Y(y - 30), X(x + 44), Y(y - 12)], int(8 * s), fill=255), (70, 170, 90), ow=4)
    d = ImageDraw.Draw(img)
    for dx, dy in ((-20, 4), (8, -2), (24, 10), (-4, 12)):
        d.ellipse([X(x + dx) - 4 * s, Y(y + dy) - 4 * s, X(x + dx) + 4 * s, Y(y + dy) + 4 * s], fill=(226, 180, 40))


def pano(torcido=0.0):
    """O pano de chão nas mãos do Richard; torcido > 0: enrolado, pingando."""
    def f(img, X, Y, s):
        if torcido <= 0:
            peca(img, lambda d: d.polygon([(X(-58), Y(-330)), (X(58), Y(-330)), (X(46), Y(-236)), (X(-50), Y(-244))], fill=255), (150, 196, 230), ow=4)
            return
        peca(img, lambda d: d.rounded_rectangle([X(-64), Y(-318), X(64), Y(-290)], int(14 * s), fill=255), (150, 196, 230), ow=4)
        d = ImageDraw.Draw(img)
        for k in range(-48, 49, 24):
            d.line([(X(k - 8), Y(-316)), (X(k + 8), Y(-292))], fill=(90, 140, 190), width=max(2, int(5 * s)))
    return f


def cuia(img, X, Y, s, x=0, y=-300):
    """A cuia do chimarrão, com a bomba."""
    d = ImageDraw.Draw(img)
    d.line([(X(x + 6), Y(y - 40)), (X(x + 40), Y(y - 110))], fill=INK, width=max(3, int(9 * s)))
    d.line([(X(x + 6), Y(y - 40)), (X(x + 40), Y(y - 110))], fill=(200, 200, 212), width=max(2, int(5 * s)))
    peca(img, lambda m: m.ellipse([X(x - 38), Y(y - 52), X(x + 38), Y(y + 30)], fill=255), (120, 76, 44), ow=4)
    peca(img, lambda m: m.ellipse([X(x - 34), Y(y - 58), X(x + 34), Y(y - 30)], fill=255), (90, 150, 60), ow=4)
    ImageDraw.Draw(img).arc([X(x - 34), Y(y - 28), X(x + 34), Y(y - 4)], 20, 160, fill=(210, 190, 150), width=max(2, int(5 * s)))


def cuia_estendida(lado=1):
    return lambda img, X, Y, s: cuia(img, X, Y, s, x=lado * 250, y=-372)


def xicara_mesa(img, cx, base, s=1.0):
    peca(img, lambda d: d.ellipse([cx - 44 * s, base - 14 * s, cx + 44 * s, base + 4 * s], fill=255), (250, 250, 252), ow=3)
    peca(img, lambda d: d.arc([cx + 10 * s, base - 50 * s, cx + 46 * s, base - 14 * s], -90, 90, fill=255, width=max(4, int(9 * s))), (250, 250, 252), ow=3)
    peca(img, lambda d: d.rounded_rectangle([cx - 28 * s, base - 58 * s, cx + 28 * s, base - 8 * s], int(10 * s), fill=255), (250, 250, 252), ow=3)
    ImageDraw.Draw(img).line([(cx - 28 * s, base - 36 * s), (cx + 28 * s, base - 36 * s)], fill=(240, 110, 150), width=max(2, int(5 * s)))


def fumaca(img, cx, y, t, s=1.0):
    d = ImageDraw.Draw(img)
    for k in (-1, 1):
        dy = (t * 26 + (k + 1) * 9) % 34
        d.arc([cx + k * 12 * s - 10 * s, y - 46 * s - dy, cx + k * 12 * s + 10 * s, y - 10 * s - dy], 90 if k < 0 else 270, 270 if k < 0 else 90, fill=(170, 170, 184), width=max(2, int(4 * s)))


# ---------- as marcas de brincadeira ----------
def bolsa_grife(img, cx, base, s=1.0):
    """A bolsa "LUIZ VITÃO": marrom, com a estampa de letrinhas douradas e alça."""
    w, h = 190 * s, 150 * s
    ImageDraw.Draw(img).arc([cx - 60 * s, base - h - 80 * s, cx + 60 * s, base - h + 50 * s], 180, 360, fill=INK, width=max(6, int(18 * s)))
    ImageDraw.Draw(img).arc([cx - 60 * s, base - h - 80 * s, cx + 60 * s, base - h + 50 * s], 180, 360, fill=(200, 150, 70), width=max(3, int(9 * s)))
    peca(img, lambda d: d.rounded_rectangle([cx - w / 2, base - h, cx + w / 2, base], int(22 * s), fill=255), (110, 70, 44))
    d = ImageDraw.Draw(img)
    f = _f(22 * s)
    for i in range(4):
        for j in range(3):
            x, y = cx - w / 2 + 28 * s + i * 46 * s, base - h + 26 * s + j * 44 * s
            if (i + j) % 2 == 0:
                d.text((x, y), "LV", font=f, fill=(226, 180, 90), anchor="mm")
            else:
                r = 8 * s
                d.polygon([(x, y - r), (x + r, y), (x, y + r), (x - r, y)], fill=(226, 180, 90))
    peca(img, lambda m: m.rounded_rectangle([cx - 78 * s, base - h * 0.52, cx + 78 * s, base - h * 0.22], int(8 * s), fill=255), (236, 196, 110), ow=3)
    ImageDraw.Draw(img).text((cx, base - h * 0.37), "LUIZ VITÃO", font=_f(21 * s), fill=(90, 50, 30), anchor="mm")


def sacola_guxi(img, cx, base, s=1.0):
    """A sacola de compras da "GUXI"."""
    w, h = 150 * s, 180 * s
    d = ImageDraw.Draw(img)
    for sx in (-1, 1):
        d.arc([cx - 40 * s, base - h - 60 * s, cx + 40 * s, base - h + 40 * s], 180, 360, fill=INK, width=max(3, int(7 * s)))
    peca(img, lambda m: m.polygon([(cx - w / 2, base - h), (cx + w / 2, base - h), (cx + w * 0.44, base), (cx - w * 0.44, base)], fill=255), (40, 96, 70))
    d = ImageDraw.Draw(img)
    d.rectangle([cx - w * 0.46, base - h * 0.62, cx + w * 0.46, base - h * 0.5], fill=(200, 40, 50))
    d.text((cx, base - h * 0.3), "GUXI", font=_f(40 * s), fill=(236, 196, 110), anchor="mm")


# ---------- fichas ----------
LEILA = c5.com_decote(dict(gp.LEILA, pose=("segura", "cintura"), objeto=pente), "V")
LEILA_ACENA = dict(LEILA, pose=("cintura", "tchau"), objeto=pente_alto)


def _vestido_cliente(img, X, Y, s):
    d = ImageDraw.Draw(img)
    for k in (-1, 1):  # brinco de pérola e colar fininho
        pass
    d.arc([X(-30), Y(-420), X(30), Y(-372)], 20, 160, fill=(236, 196, 110), width=max(2, int(5 * s)))
    peca(img, lambda m: m.rounded_rectangle([X(-78), Y(-262), X(78), Y(-240)], int(8 * s), fill=255), (236, 196, 110), ow=3)


# a cliente do salão: ruiva, cabelo um pouco comprido, elegante, de olho arregalado; não fala (vai ser a esposa do Fred)
CLIENTE = c5.com_decote(dict(pele=(250, 226, 208), camisa=(30, 30, 40), calca=(30, 30, 40), baixo="saia", sapato=(200, 40, 50),
                             cabelo="longo", cor_cabelo=RUIVO, cor_sobr=(150, 50, 24), sobrancelha=12,
                             detalhes_cabeca=[c4._cilios_batom((200, 30, 50))], detalhes_tronco=[_vestido_cliente],
                             pose=("segura", "segura")), "V")
PRISCILA = c5.com_decote(dict(c4.PRISCILA, pose=("segura", "segura")), "V")
ENZO = dict(c5.ENZO_FERIAS, pose=("segura", "segura"), objeto=esponja)
VALENTINA = dict(c5.VALENTINA_FERIAS, pose=("cintura", "baixo"))
VALENTINA.pop("objeto", None)
RICHARD = c5.com_decote(dict(gp.RICHARD, detalhes_frente=[gp._chinelo_pelucia], pose=("cintura", "baixo")), "V")
LEO = dict(c5.LEO, detalhes_frente=[d for d in c5.LEO.get("detalhes_frente", []) if d is not gp._camera])
BIA = c5.BIA


def cadeira_praia(img, cx, chao, s, cor=(40, 120, 200)):
    """Cadeira de praia aberta, vista de frente: encosto listrado alto, braços e pés de alumínio."""
    X = lambda x: cx + x * s  # noqa: E731
    Y = lambda y: chao + y * s  # noqa: E731
    for sx in (-1, 1):
        peca(img, lambda d, sx=sx: d.line([(X(sx * 96), Y(-360)), (X(sx * 110), Y(0))], fill=255, width=max(6, int(14 * s))), (200, 204, 214), ow=4)
    peca(img, lambda d: d.rounded_rectangle([X(-100), Y(-470), X(100), Y(-150)], int(18 * s), fill=255), (250, 250, 250))
    d = ImageDraw.Draw(img)
    for k in range(5):
        y0 = -462 + k * 64
        d.rectangle([X(-94), Y(y0), X(94), Y(y0 + 32)], fill=cor)
    for sx in (-1, 1):  # braços
        peca(img, lambda m, sx=sx: m.rounded_rectangle([X(sx * 108 - 14), Y(-268), X(sx * 108 + 14), Y(-244)], int(8 * s), fill=255), (200, 204, 214), ow=4)


def assento_praia(img, cx, chao, s, cor=(40, 120, 200)):
    X = lambda x: cx + x * s  # noqa: E731
    Y = lambda y: chao + y * s  # noqa: E731
    peca(img, lambda d: d.rounded_rectangle([X(-104), Y(-176), X(104), Y(-140)], int(12 * s), fill=255), cor, ow=5)


# ====================== CENÁRIOS ======================
def _camada():
    return Image.new("RGBA", (W, H))


def panorama_rua(larg=W * 2):
    """A rua de manhã, larga, para a câmera andar junto com a Dona (emenda sozinha: começa igual a como termina)."""
    img = Image.new("RGBA", (larg, H))
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / H
        d.line([(0, y), (larg, y)], fill=(int(120 + 70 * t), int(190 + 30 * t), int(240 + 8 * t)))
    halo = Image.new("RGBA", img.size)
    ImageDraw.Draw(halo).ellipse([larg // 2 - 260, -60, larg // 2 + 260, 460], fill=(255, 240, 170, 70))
    img.alpha_composite(halo)
    peca(img, lambda m: m.ellipse([larg // 2 - 90, 110, larg // 2 + 90, 290], fill=255), (255, 226, 110), ow=5)  # o sol da manhã
    for x, y, s in ((380, 150, 0.9), (1500, 230, 1.1), (2500, 140, 1.0), (3300, 240, 0.8)):
        ep.nuvem(img, x, y, s)
    c5.casas_fundo(img, CH - 60, random.Random(21), x0=0, x1=larg)
    d = ImageDraw.Draw(img)
    d.rectangle([0, CH - 90, larg, CH - 60], fill=(120, 180, 100), outline=INK, width=4)
    d.rectangle([0, CH - 60, larg, CH + 30], fill=(214, 210, 200), outline=INK, width=5)
    for x in range(0, larg, 280):
        d.line([(x, CH - 60), (x - 40, CH + 30)], fill=INK, width=3)
    d.rectangle([0, CH + 30, larg, H], fill=(80, 82, 96), outline=INK, width=5)
    for x in range(30, larg, 260):
        d.rectangle([x, H - 34, x + 140, H - 24], fill=(255, 220, 90))
    for k, x in enumerate(range(240, larg, 640)):  # árvores e postes na calçada
        if k % 2 == 0:
            peca(img, lambda m, x=x: m.rectangle([x - 14, CH - 330, x + 14, CH - 56], fill=255), (120, 84, 54), ow=5)
            for dx, dy, r in ((-70, -360, 80), (60, -370, 86), (-6, -440, 96)):
                peca(img, lambda m, x=x, dx=dx, dy=dy, r=r: m.ellipse([x + dx - r, CH + dy - r, x + dx + r, CH + dy + r], fill=255), (86, 168, 96), ow=5)
        else:
            c5.poste_fino(img, x, base=CH - 56)
    return img


_CASAS = {}


def _casa_frente(k):
    """Uma casinha de frente (parede, telhado, porta e janela), para a rua vista em perspectiva."""
    if k not in _CASAS:
        cores = ((252, 214, 150), (190, 226, 240), (250, 190, 190), (200, 232, 190), (232, 204, 244))
        L = Image.new("RGBA", (640, 640))
        peca(L, lambda m: m.rectangle([70, 260, 570, 630], fill=255), cores[k % 5], ow=8)
        peca(L, lambda m: m.polygon([(30, 270), (320, 40), (610, 270)], fill=255), (214, 84, 60), ow=8)
        peca(L, lambda m: m.rectangle([150, 430, 270, 630], fill=255), (150, 100, 60), ow=7)
        peca(L, lambda m: m.rectangle([350, 360, 500, 490], fill=255), (150, 205, 240), ow=7)
        _CASAS[k] = L
    return _CASAS[k]


_FUNDO_FRENTE = []


def rua_de_frente(img, t, vel=0.55):
    """dona, 17/12/2026: a Dona caminha DE FRENTE. O fundo é a MESMA rua da abertura (os prédios e as casinhas coloridas),
    vista do outro lado. Conforme ela anda, os prédios vão ficando menores e o parque vai aparecendo: a calçada vem
    para a frente e as árvores, moitas e flores passam por ela."""
    import numpy as np
    import gibilandia_abertura as ga
    if not _FUNDO_FRENTE:
        larg = 5340
        pano = np.array(ga.panorama(larg).convert("RGBA"))
        ys = np.arange(H) / H  # o mesmo degradê de céu do panorama, para recortar só os prédios e a rua
        grad = np.stack([(88 + 60 * ys).astype(int), (172 + 34 * ys).astype(int), (236 + 10 * ys).astype(int)], 1)
        ceu_ = (np.abs(pano[:, :, :3].astype(int) - grad[:, None, :]).sum(2) < 4)
        ceu_[500:] = False
        pano[ceu_, 3] = 0
        _FUNDO_FRENTE.append(Image.fromarray(pano).resize((3200, 648), Image.LANCZOS))
    HZ, F, CXc = 540, 270, 990
    k = max(0.6, 1 - 0.03 * t)  # os prédios encolhem enquanto ela se afasta
    Y0 = int(HZ + 126 * k)  # onde acaba a rua do fundo
    ep.ceu(img)
    ep.nuvem(img, 330, 150, 1.0)
    ep.nuvem(img, 1560, 110, 0.8)
    d = ImageDraw.Draw(img)
    d.rectangle([0, HZ - 40, W, H], fill=(120, 190, 104))
    fundo = _FUNDO_FRENTE[0].resize((int(3200 * k), int(648 * k)), Image.BILINEAR)
    img.alpha_composite(fundo, (int(CXc - 1600 * k), Y0 - fundo.height))
    d = ImageDraw.Draw(img)
    d.line([(0, Y0), (W, Y0)], fill=INK, width=6)
    meia = lambda y: 73 + 293.5 * (y - HZ) / F  # noqa: E731  meia largura da calçada
    d.polygon([(CXc - meia(Y0), Y0), (CXc + meia(Y0), Y0), (CXc + meia(H), H), (CXc - meia(H), H)], fill=(214, 210, 200))
    av = t * vel
    for i in range(8):  # as juntas da calçada vindo para a frente
        z = 0.5 + ((i * 0.45 + av) % 3.6)  # dona, 18/12/2026: o chão vai PARA TRÁS dela (ela anda para a frente)
        y = HZ + F / z
        if Y0 + 6 < y < H:
            d.line([(CXc - meia(y), y), (CXc + meia(y), y)], fill=(150, 146, 138), width=max(3, int(4 / z)))
    for sx in (-1, 1):
        d.line([(CXc + sx * meia(Y0), Y0), (CXc + sx * meia(H), H)], fill=INK, width=6)
    # o verde do parque: árvores, moitas e flores dos dois lados, passando por ela
    objs = []
    for i in range(16):
        z = 0.42 + ((i * 0.45 + 0.2 + av) % 7.2)  # as árvores entram pela frente e ficam para trás dela
        objs.append((z, i))
    for z, i in sorted(objs, reverse=True):
        y = HZ + F / z
        if y < Y0 + 14:
            continue
        lado = -1 if i % 2 else 1
        tipo = ("arvore", "moita", "flores", "arvore", "moita")[i % 5]
        m = (2.3, 1.45, 1.25, 3.0, 1.9)[i % 5]
        x, e = CXc + lado * meia(y) * m, 0.55 / z
        ow = max(2, int(7 * e))
        if tipo == "arvore":
            peca(img, lambda mk: mk.rectangle([x - 16 * e, y - 300 * e, x + 16 * e, y], fill=255), (120, 84, 54), ow=ow)
            for dx, dy, r in ((-70, -330, 86), (66, -340, 92), (0, -430, 104)):
                peca(img, lambda mk, dx=dx, dy=dy, r=r: mk.ellipse([x + (dx - r) * e, y + (dy - r) * e, x + (dx + r) * e, y + (dy + r) * e], fill=255),
                     (86, 168, 96), ow=ow)
        elif tipo == "moita":
            for dx, r in ((-56, 46), (52, 50), (0, 64)):
                peca(img, lambda mk, dx=dx, r=r: mk.ellipse([x + (dx - r) * e, y - 2 * r * e, x + (dx + r) * e, y], fill=255), (70, 150, 84), ow=ow)
        else:
            for q, dx in enumerate((-50, 0, 50)):
                peca(img, lambda mk, dx=dx: mk.rectangle([x + (dx - 3) * e, y - 46 * e, x + (dx + 3) * e, y], fill=255), (60, 130, 70), ow=max(1, ow // 2))
                peca(img, lambda mk, dx=dx: mk.ellipse([x + (dx - 18) * e, y - 76 * e, x + (dx + 18) * e, y - 40 * e], fill=255),
                     ((250, 120, 160), (255, 214, 80), (240, 240, 250))[(q + i) % 3], ow=max(1, ow // 2))


VIT = (170, 300, 950, 800)  # o vidro da vitrine do salão


def letreiro_leila(larg=1040):
    L = Image.new("RGBA", (larg + 40, 200))
    peca(L, lambda d: d.rounded_rectangle([20, 20, larg + 20, 170], 30, fill=255), (240, 80, 160))
    d = ImageDraw.Draw(L)
    d.rounded_rectangle([34, 34, larg + 6, 156], 22, outline=(255, 236, 244), width=5)
    d.text((larg / 2 + 20, 94), "CABELEIREIRA LEILA", font=_f(82), fill=(255, 255, 255), anchor="mm", stroke_width=5, stroke_fill=INK)
    return L


def interior_salao(img, x0=0, y0=0, x1=W, y1=H, chao=None):
    """Parede e chão do salão (dentro de um retângulo: serve para a vitrine e para a cena de dentro)."""
    chao = chao or y1 - 130
    d = ImageDraw.Draw(img)
    d.rectangle([x0, y0, x1, chao], fill=ROSA_SALAO)
    for x in range(x0, x1, 110):
        d.rectangle([x, y0, x + 52, chao], fill=(252, 220, 232))
    d.rectangle([x0, chao, x1, y1], fill=(236, 226, 214))
    d.line([(x0, chao), (x1, chao)], fill=INK, width=6)


def espelho(img, cx, topo, larg=260, alt=360):
    peca(img, lambda d: d.rounded_rectangle([cx - larg / 2 - 16, topo - 16, cx + larg / 2 + 16, topo + alt + 16], 40, fill=255), (236, 196, 110))
    peca(img, lambda d: d.rounded_rectangle([cx - larg / 2, topo, cx + larg / 2, topo + alt], 30, fill=255), (196, 226, 240), ow=4)
    d = ImageDraw.Draw(img)
    d.line([(cx - larg / 2 + 30, topo + 60), (cx - larg / 2 + 90, topo + 20)], fill=(255, 255, 255), width=10)
    d.line([(cx - larg / 2 + 30, topo + 110), (cx - larg / 2 + 130, topo + 40)], fill=(255, 255, 255), width=6)
    for k in range(5):  # lampadinhas de camarim
        x = cx - larg / 2 + 20 + k * (larg - 40) / 4
        d.ellipse([x - 12, topo - 28, x + 12, topo - 4], fill=(255, 240, 170), outline=INK, width=3)


def cadeira_salao(img, cx, chao, s=1.0, encosto=True, base=True):
    X = lambda x: cx + x * s  # noqa: E731
    Y = lambda y: chao + y * s  # noqa: E731
    if base:
        peca(img, lambda d: d.rectangle([X(-12), Y(-150), X(12), Y(-14)], fill=255), (190, 194, 206), ow=5)
        peca(img, lambda d: d.ellipse([X(-110), Y(-30), X(110), Y(8)], fill=255), (190, 194, 206), ow=5)
    if encosto:
        peca(img, lambda d: d.rounded_rectangle([X(-118), Y(-520), X(118), Y(-160)], int(40 * s), fill=255), (140, 60, 150))
        for sx in (-1, 1):
            peca(img, lambda d, sx=sx: d.rounded_rectangle([X(sx * 132 - 20), Y(-320), X(sx * 132 + 20), Y(-200)], int(14 * s), fill=255), (110, 44, 120), ow=5)


def assento_salao(img, cx, chao, s=1.0):
    X = lambda x: cx + x * s  # noqa: E731
    Y = lambda y: chao + y * s  # noqa: E731
    peca(img, lambda d: d.rounded_rectangle([X(-124), Y(-190), X(124), Y(-140)], int(20 * s), fill=255), (140, 60, 150), ow=5)


ESP = (CAD_X_ESP := 1180, 130, 380, 430)  # o espelho da cena de dentro: x do meio, topo, largura, altura


def cliente_no_espelho(estado="normal"):
    """O rosto da cliente refletido no espelho (ela está de costas para nós). estado: normal ou arregalada."""
    cx, topo, larg, alt = ESP
    L = Image.new("RGBA", (W, H))
    f = dict(CLIENTE, olhar=-1)
    if estado == "arregalada":
        f.update(sobrancelha=28, boca="o", olhar=0)
    gp.pessoa(L, cx, topo + alt + 110, 0.6, f)  # dona, 16/12/2026: menor no espelho
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).rounded_rectangle([cx - larg / 2 + 6, topo + 6, cx + larg / 2 - 6, topo + alt - 6], 26, fill=255)
    R = Image.new("RGBA", (W, H))
    R.paste(L, (0, 0), m)
    return R


def cliente_de_costas(img, cx, chao, s=0.8):
    """A cliente sentada DE COSTAS (dona, 16/12/2026): a cabeleira ruiva comprida, por cima do encosto baixo da cadeira."""
    X = lambda x: cx + x * s  # noqa: E731
    Y = lambda y: chao + y * s  # noqa: E731
    peca(img, lambda d: d.rounded_rectangle([X(-96), Y(-420), X(96), Y(-300)], int(30 * s), fill=255), (30, 30, 40))  # ombros
    peca(img, lambda d: d.rectangle([X(-12), Y(-150), X(12), Y(-14)], fill=255), (190, 194, 206), ow=5)  # pé da cadeira
    peca(img, lambda d: d.ellipse([X(-130), Y(-34), X(130), Y(10)], fill=255), (190, 194, 206), ow=5)
    peca(img, lambda d: d.rounded_rectangle([X(-150), Y(-370), X(150), Y(-130)], int(40 * s), fill=255), (140, 60, 150))  # encosto baixo
    for sx in (-1, 1):
        peca(img, lambda d, sx=sx: d.rounded_rectangle([X(sx * 166 - 22), Y(-330), X(sx * 166 + 22), Y(-200)], int(14 * s), fill=255), (110, 44, 120), ow=5)

    def cabelo(d):
        d.ellipse([X(-112), Y(-600), X(112), Y(-380)], fill=255)
        d.rounded_rectangle([X(-112), Y(-500), X(112), Y(-290)], int(46 * s), fill=255)
    peca(img, cabelo, RUIVO)
    d = ImageDraw.Draw(img)
    for k in (-64, -22, 22, 64):  # mechas
        d.arc([X(k - 30), Y(-560), X(k + 30), Y(-300)], 80 if k < 0 else 280, 180 if k < 0 else 100, fill=(160, 46, 20), width=max(3, int(6 * s)))
    d.line([(X(-30), Y(-596)), (X(10), Y(-420))], fill=(246, 130, 80), width=max(3, int(7 * s)))  # brilho


def cliente_de_perfil(img, cx, chao, s=0.56):
    """A cliente sentada DE LADO, virada para a direita (para a parede do espelho, que fica fora do quadro): é como a
    rua vê quem está na cadeira (dona, 17/12/2026)."""
    X = lambda x: cx + x * s  # noqa: E731
    Y = lambda y: chao + y * s  # noqa: E731
    PELE, PRETO, ROXO = (250, 226, 208), (30, 30, 40), (140, 60, 150)
    r = lambda v: max(2, int(v * s))  # noqa: E731
    peca(img, lambda d: d.ellipse([X(-100), Y(-26), X(100), Y(8)], fill=255), (190, 194, 206), ow=4)  # pé da cadeira
    peca(img, lambda d: d.rectangle([X(-10), Y(-170), X(10), Y(-14)], fill=255), (190, 194, 206), ow=4)
    peca(img, lambda d: d.rounded_rectangle([X(-150), Y(-470), X(-96), Y(-170)], r(26), fill=255), ROXO, ow=5)  # encosto
    peca(img, lambda d: d.rounded_rectangle([X(-150), Y(-215), X(110), Y(-160)], r(24), fill=255), ROXO, ow=5)  # assento
    peca(img, lambda d: d.rounded_rectangle([X(-112), Y(-560), X(-20), Y(-300)], r(40), fill=255), RUIVO, ow=5)  # cabelo comprido, nas costas
    peca(img, lambda d: d.rounded_rectangle([X(96), Y(-240), X(132), Y(-40)], r(16), fill=255), PELE, ow=5)  # canela
    peca(img, lambda d: d.rounded_rectangle([X(90), Y(-56), X(176), Y(-14)], r(18), fill=255), (200, 40, 50), ow=5)  # sapato
    peca(img, lambda d: d.rounded_rectangle([X(-90), Y(-430), X(36), Y(-210)], r(40), fill=255), PRETO, ow=5)  # vestido (tronco)
    peca(img, lambda d: d.rounded_rectangle([X(-90), Y(-262), X(136), Y(-196)], r(30), fill=255), PRETO, ow=5)  # saia (coxa)
    # a cabeça do tamanho das dos outros bonecos (dona, 17/12/2026: refazer o perfil), com o olho grande e os cílios
    peca(img, lambda d: d.rectangle([X(-40), Y(-450), X(4), Y(-414)], fill=255), PELE, ow=4)  # pescoço (por dentro da gola)
    peca(img, lambda d: d.rounded_rectangle([X(-176), Y(-640), X(-50), Y(-330)], r(56), fill=255), RUIVO, ow=5)  # cabelo comprido atrás
    peca(img, lambda d: (d.ellipse([X(-150), Y(-716), X(128), Y(-438)], fill=255),
                         d.ellipse([X(110), Y(-578), X(146), Y(-544)], fill=255)), PELE, ow=5)  # cabeça com o narizinho, pequeno e arredondado
    peca(img, lambda d: (d.pieslice([X(-166), Y(-734), X(140), Y(-428)], 140, 326, fill=255),
                         d.rounded_rectangle([X(-166), Y(-600), X(-70), Y(-440)], r(40), fill=255)), RUIVO, ow=5)  # cabelo de cima
    d = ImageDraw.Draw(img)
    d.line([(X(-120), Y(-690)), (X(-90), Y(-560))], fill=(246, 130, 80), width=r(8))  # brilho do cabelo
    d.ellipse([X(34), Y(-612), X(84), Y(-540)], fill=(255, 255, 255), outline=INK, width=r(6))  # olho
    d.ellipse([X(56), Y(-592), X(82), Y(-556)], fill=INK)
    d.ellipse([X(66), Y(-586), X(76), Y(-576)], fill=(255, 255, 255))
    for k in (0, 1, 2):  # cílios
        d.line([(X(52 + k * 14), Y(-612)), (X(58 + k * 16), Y(-630))], fill=INK, width=r(5))
    d.arc([X(40), Y(-530), X(104), Y(-476)], 30, 130, fill=INK, width=r(7))  # sorriso
    d.ellipse([X(-74), Y(-548), X(-52), Y(-526)], fill=(255, 255, 255), outline=INK, width=r(4))  # brinco de pérola
    bra = [(X(-30), Y(-400)), (X(20), Y(-300)), (X(90), Y(-268))]  # o braço, pousado no colo
    d.line(bra, fill=INK, width=r(52), joint="curve")
    d.line(bra, fill=PRETO, width=r(38), joint="curve")
    peca(img, lambda d: d.ellipse([X(70), Y(-296), X(122), Y(-244)], fill=255), PELE, ow=4)  # mão


def prateleira(img, x0, x1, y):
    peca(img, lambda d: d.rectangle([x0, y, x1, y + 16], fill=255), (250, 248, 240), ow=5)
    rnd = random.Random(x0)
    cores = ((240, 80, 160), (120, 200, 230), (250, 204, 70), (160, 110, 230), (110, 200, 150), (240, 120, 60))
    x = x0 + 26
    while x < x1 - 30:
        a, l = rnd.randint(44, 84), rnd.randint(16, 24)
        peca(img, lambda d, x=x, a=a, l=l: d.rounded_rectangle([x - l, y - a, x + l, y], 8, fill=255), cores[rnd.randrange(6)], ow=4)
        peca(img, lambda d, x=x, a=a, l=l: d.rectangle([x - l * 0.5, y - a - 14, x + l * 0.5, y - a], fill=255), (60, 60, 70), ow=3)
        x += rnd.randint(54, 76)


PORTA = (1020, CH - 60 - 580, 1300, CH - 60)  # a porta de vidro, larga (dona, 16/12/2026)


def fundo_vitrine():
    """Cena 2: a calçada do centro, com o salão visto de fora. Pelo vidro: a parede cor-de-rosa, o espelho e a prateleira."""
    img = _camada()
    ep.ceu(img)
    d = ImageDraw.Draw(img)
    d.rectangle([1320, -20, 1960, CH - 60], fill=(170, 140, 220), outline=INK, width=8)  # a loja do lado
    # dona, 17/12/2026: o prédio do lado tem só DUAS fileiras de janelas e um portão de garagem ALTO, de ripas
    for jy in (24,):  # dona, 17/12/2026: uma fileira só de janelas, para o portão ficar BEM mais alto
        for k, jx in enumerate((1390, 1560, 1730)):
            d.rectangle([jx, jy, jx + 110, jy + 84], fill=(255, 214, 80) if (k + jy) % 3 == 0 else (80, 160, 230), outline=INK, width=6)
            d.line([(jx + 55, jy), (jx + 55, jy + 84)], fill=INK, width=5)
    # dona, 17/12/2026: portão de prédio é BEM mais alto que uma pessoa
    d.rectangle([1380, 160, 1900, CH - 60], fill=(196, 202, 214), outline=INK, width=8)
    for gy in range(210, CH - 60, 50):
        d.line([(1384, gy), (1896, gy)], fill=(130, 138, 156), width=5)
    d.rectangle([1610, CH - 110, 1670, CH - 92], fill=(90, 96, 112), outline=INK, width=4)  # o puxador
    interior_salao(img, VIT[0], VIT[1], PORTA[2], CH - 60, chao=VIT[3] - 30)
    # dona, 17/12/2026: daqui de fora não aparece o espelho, só a parede; no lugar dele, um quadro
    peca(img, lambda m: m.rectangle([780, 350, 920, 530], fill=255), (236, 196, 110), ow=6)
    peca(img, lambda m: m.rectangle([796, 366, 904, 514], fill=255), (255, 248, 236), ow=4)
    peca(img, lambda m: (m.ellipse([816, 400, 854, 438], fill=255), m.ellipse([846, 400, 884, 438], fill=255),
                         m.polygon([(819, 428), (881, 428), (850, 478)], fill=255)), (240, 80, 160), ow=4)
    prateleira(img, 240, 560, 480)
    return img


def frente_salao():
    """A parede do salão com o vão do vidro aberto (vai por cima de quem está lá dentro)."""
    L = _camada()
    peca(L, lambda m: m.rectangle([-20, -20, 1320, CH - 60], fill=255), (252, 240, 226), ow=8)
    d = ImageDraw.Draw(L)
    d.rectangle([-20, VIT[3] + 30, 1320, CH - 60], fill=(240, 80, 160), outline=INK, width=6)  # barra de baixo
    L.paste((0, 0, 0, 0), VIT)
    d = ImageDraw.Draw(L)
    d.rectangle(VIT, outline=INK, width=8)
    d.rectangle([VIT[0] - 14, VIT[1] - 14, VIT[2] + 14, VIT[3] + 14], outline=(250, 248, 240), width=12)
    d.rectangle([VIT[0] - 22, VIT[1] - 22, VIT[2] + 22, VIT[3] + 22], outline=INK, width=6)
    brilho = _camada()
    db = ImageDraw.Draw(brilho)
    db.polygon([(VIT[0] + 60, VIT[1]), (VIT[0] + 170, VIT[1]), (VIT[0] + 20, VIT[1] + 240), (VIT[0], VIT[1] + 240), (VIT[0], VIT[1] + 90)], fill=(255, 255, 255, 70))
    db.polygon([(VIT[2] - 260, VIT[1]), (VIT[2] - 200, VIT[1]), (VIT[2] - 420, VIT[3]), (VIT[2] - 480, VIT[3])], fill=(255, 255, 255, 46))
    L.alpha_composite(brilho)
    # toldo listrado e letreiro
    tol = [(VIT[0] - 60, 150), (VIT[2] + 60, 150), (VIT[2] + 100, 262), (VIT[0] - 100, 262)]
    peca(L, lambda m: m.polygon(tol, fill=255), (250, 250, 252), ow=6)
    d = ImageDraw.Draw(L)
    n = 11
    for k in range(0, n, 2):
        xa0, xa1 = tol[0][0] + (tol[1][0] - tol[0][0]) * k / n, tol[0][0] + (tol[1][0] - tol[0][0]) * (k + 1) / n
        xb0, xb1 = tol[3][0] + (tol[2][0] - tol[3][0]) * k / n, tol[3][0] + (tol[2][0] - tol[3][0]) * (k + 1) / n
        d.polygon([(xa0, 150), (xa1, 150), (xb1, 262), (xb0, 262)], fill=(240, 80, 160))
    d.line(tol + [tol[0]], fill=INK, width=6)
    let = letreiro_leila(900)
    L.alpha_composite(let, (int((VIT[0] + VIT[2]) / 2 - let.width / 2), -24))
    # a porta de vidro, do lado: larga e transparente (dá para ver lá dentro)
    px0, py0, px1, py1 = PORTA
    peca(L, lambda m: m.rectangle([px0 - 18, py0 - 18, px1 + 18, py1], fill=255), (250, 248, 240), ow=6)
    L.paste((0, 0, 0, 0), (px0, py0, px1, py1 - 14))
    vid = _camada()
    dv = ImageDraw.Draw(vid)
    dv.rectangle([px0, py0, px1, py1 - 14], fill=(190, 226, 244, 36))
    dv.polygon([(px0 + 30, py0), (px0 + 80, py0), (px0, py0 + 200), (px0, py0 + 80)], fill=(255, 255, 255, 70))
    L.alpha_composite(vid)
    d = ImageDraw.Draw(L)
    d.rectangle([px0, py0, px1, py1 - 14], outline=INK, width=6)
    peca(L, lambda m: m.rounded_rectangle([px0 + 14, CH - 360, px0 + 26, CH - 250], 6, fill=255), (250, 210, 90), ow=3)  # puxador
    pl = Image.new("RGBA", (120, 70))
    peca(pl, lambda m: m.rounded_rectangle([8, 8, 112, 62], 10, fill=255), (110, 200, 150), ow=4)
    ImageDraw.Draw(pl).text((60, 35), "ABERTO", font=_f(22), fill=(255, 255, 255), anchor="mm", stroke_width=2, stroke_fill=INK)
    L.alpha_composite(pl.rotate(-6, resample=Image.BICUBIC, expand=True), (PORTA[0] + 40, PORTA[1] + 60))
    c5.calcada(L)
    return L


MESA = (590, 830)   # a mesinha do café: x do meio e altura do tampo
CAD_X, CAD_CH = 1180, 1000  # a cadeira da cliente


def fundo_salao():
    """Cena 3: dentro do salão. À esquerda, a mesinha do café (a Dona senta ali); no meio, a cadeira da cliente em frente
    ao espelho; a bolsa "LUIZ VITÃO" e a sacola "GUXI" no chão, bem à mostra."""
    img = _camada()
    interior_salao(img, 0, 0, W, H, chao=880)
    d = ImageDraw.Draw(img)
    # a janela para a rua, à esquerda: só céu, nuvem e a copa de uma árvore (dona, 16/12/2026: o desenho antigo confundia)
    peca(img, lambda m: m.rectangle([60, 150, 560, 560], fill=255), (250, 248, 240))
    jan = Image.new("RGBA", (452, 362), (150, 205, 240, 255))
    ep.nuvem(jan, 150, 90, 0.7)
    peca(jan, lambda m: m.rectangle([330, 200, 352, 362], fill=255), (120, 84, 54), ow=5)
    for dx, dy, r in ((-50, 0, 70), (50, -10, 76), (0, -70, 84)):
        peca(jan, lambda m, dx=dx, dy=dy, r=r: m.ellipse([340 + dx - r, 190 + dy - r, 340 + dx + r, 190 + dy + r], fill=255), (86, 168, 96), ow=5)
    img.paste(jan, (84, 174))
    d = ImageDraw.Draw(img)
    d.rectangle([84, 174, 536, 536], outline=INK, width=6)
    d.line([(310, 174), (310, 536)], fill=(250, 248, 240), width=14)
    espelho(img, CAD_X, 130, 380, 430)
    prateleira(img, 1500, 1860, 330)
    prateleira(img, 1500, 1860, 520)
    peca(img, lambda m: m.rectangle([CAD_X - 280, 600, CAD_X + 280, 630], fill=255), (250, 248, 240), ow=5)  # bancada
    for k, c in enumerate(((240, 80, 160), (120, 200, 230), (250, 204, 70))):
        peca(img, lambda m, k=k: m.rounded_rectangle([CAD_X - 250 + k * 56, 540, CAD_X - 216 + k * 56, 600], 8, fill=255), c, ow=4)
    # secador de pé, no canto
    peca(img, lambda m: m.rectangle([760, 380, 776, 880], fill=255), (190, 194, 206), ow=5)
    peca(img, lambda m: m.chord([660, 250, 880, 470], 180, 360, fill=255), (160, 110, 230))
    peca(img, lambda m: m.ellipse([700, 860, 836, 896], fill=255), (190, 194, 206), ow=5)
    # quadrinho de preços
    peca(img, lambda m: m.rounded_rectangle([600, 130, 900, 240], 14, fill=255), (255, 250, 240), ow=5)
    d = ImageDraw.Draw(img)
    d.text((750, 164), "ESCOVA + FOFOCA", font=_f(26), fill=(240, 80, 160), anchor="mm")
    d.text((750, 204), "PREÇO ÚNICO", font=_f(24), fill=INK, anchor="mm")
    return img


def mesinha(img):
    """A mesinha do café (vai NA FRENTE das pernas da Dona) com a toalhinha, a garrafa e os biscoitos."""
    cx, topo = MESA
    peca(img, lambda m: m.rectangle([cx - 12, topo, cx + 12, 1010], fill=255), (150, 110, 70), ow=5)
    peca(img, lambda m: m.ellipse([cx - 90, 996, cx + 90, 1030], fill=255), (150, 110, 70), ow=5)
    peca(img, lambda m: m.ellipse([cx - 170, topo - 26, cx + 170, topo + 26], fill=255), (255, 250, 240))
    d = ImageDraw.Draw(img)
    d.ellipse([cx - 150, topo - 18, cx + 150, topo + 18], outline=(240, 80, 160), width=4)
    peca(img, lambda m: m.rounded_rectangle([cx + 84, topo - 150, cx + 140, topo - 4], 16, fill=255), (220, 60, 60), ow=4)  # garrafa térmica
    peca(img, lambda m: m.rectangle([cx + 96, topo - 174, cx + 128, topo - 150], fill=255), (60, 60, 70), ow=4)
    peca(img, lambda m: m.ellipse([cx - 150, topo - 30, cx - 60, topo - 2], fill=255), (250, 250, 252), ow=4)  # pratinho de biscoitos
    for dx in (-128, -106, -84):
        peca(img, lambda m, dx=dx: m.ellipse([cx + dx - 14, topo - 38, cx + dx + 14, topo - 16], fill=255), (226, 170, 100), ow=3)


def cadeirinha(img, cx, chao, s=1.0):
    """A cadeira simples onde "sentaram" a Dona (o encosto aparece atrás dela)."""
    X = lambda x: cx + x * s  # noqa: E731
    Y = lambda y: chao + y * s  # noqa: E731
    for sx in (-1, 1):
        peca(img, lambda d, sx=sx: d.rectangle([X(sx * 92 - 9), Y(-470), X(sx * 92 + 9), Y(0)], fill=255), (250, 248, 240), ow=5)
    peca(img, lambda d: d.rounded_rectangle([X(-104), Y(-480), X(104), Y(-330)], int(20 * s), fill=255), (240, 80, 160))
    peca(img, lambda d: d.rounded_rectangle([X(-110), Y(-180), X(110), Y(-140)], int(12 * s), fill=255), (240, 80, 160), ow=5)


def compras_cliente(img):
    bolsa_grife(img, CAD_X + 290, 1040, 1.15)
    sacola_guxi(img, CAD_X + 470, 1046, 1.0)


CARRO = (1400, CH + 40)  # o carro na frente da mansão (x do meio, base)


def fundo_mansao():
    """Cena 4: a frente da mansão, de dia: a fachada, o gramado, a entrada de pedra e o carro para lavar."""
    img = _camada()
    ep.ceu(img)
    ep.nuvem(img, 300, 150, 1.0)
    ep.nuvem(img, 1640, 120, 0.8)
    c4.cerca_viva(img, -20, W + 20, 560, CH - 60, cor=(60, 140, 90))
    c4.mansao(img, 500, 1420, 300, 760)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 760, W, CH - 40], fill=(120, 190, 104), outline=INK, width=5)  # gramado
    d.rectangle([0, CH - 40, W, H], fill=(214, 210, 200), outline=INK, width=5)  # calçada
    peca(img, lambda m: m.polygon([(840, 760), (1080, 760), (1560, H + 10), (640, H + 10)], fill=255), (206, 200, 190), ow=6)  # entrada de pedra
    c4.topiaria(img, 150, 800, 1.0, cor=(50, 130, 86))
    c4.topiaria(img, 1780, 800, 1.0, cor=(50, 130, 86))
    return img


def carro(img):
    c4.carro_frente(img, CARRO[0], CARRO[1], (214, 40, 50), s=2.5)


def balde(img, cx, base, s=1.0):
    ImageDraw.Draw(img).arc([cx - 60 * s, base - 190 * s, cx + 60 * s, base - 70 * s], 180, 360, fill=INK, width=max(3, int(7 * s)))
    peca(img, lambda m: m.polygon([(cx - 66 * s, base - 130 * s), (cx + 66 * s, base - 130 * s), (cx + 50 * s, base), (cx - 50 * s, base)], fill=255), (90, 150, 220))
    peca(img, lambda m: m.ellipse([cx - 66 * s, base - 146 * s, cx + 66 * s, base - 114 * s], fill=255), (200, 232, 250), ow=4)
    d = ImageDraw.Draw(img)
    for dx, r in ((-30, 16), (0, 22), (32, 14)):  # espuma
        d.ellipse([cx + dx * s - r * s, base - 150 * s - r * s, cx + dx * s + r * s, base - 150 * s + r * s], fill=(255, 255, 255), outline=INK, width=2)


MANG = (668, CH + 56)  # a ponta da mangueira, no chão


def mangueira(img, t, aberta=True):
    """A mangueira aberta no chão, esguichando para cima e molhando tudo, menos o carro."""
    d = ImageDraw.Draw(img)
    # dona, 16/12/2026: a mangueira sai de um REGISTRO no gramado, não do nada
    rx, ry = 384, CH - 70
    peca(img, lambda m: m.rectangle([rx - 9, ry - 110, rx + 9, ry + 10], fill=255), (150, 156, 170), ow=5)  # o cano
    peca(img, lambda m: m.rounded_rectangle([rx - 16, ry - 124, rx + 44, ry - 96], 8, fill=255), (190, 194, 206), ow=5)  # a torneira
    peca(img, lambda m: m.rectangle([rx + 30, ry - 100, rx + 46, ry - 78], fill=255), (190, 194, 206), ow=4)  # o bico
    peca(img, lambda m: m.ellipse([rx - 6, ry - 156, rx + 34, ry - 126], fill=255), (226, 60, 60), ow=5)  # o volante vermelho
    d = ImageDraw.Draw(img)
    pts = [(rx + 38, ry - 80), (rx + 40, ry + 20), (rx + 20, ry + 90), (rx + 110, ry + 136), MANG]
    d.line(pts, fill=INK, width=22, joint="curve")
    d.line(pts, fill=(70, 170, 90), width=14, joint="curve")
    peca(img, lambda m: m.rounded_rectangle([MANG[0] - 6, MANG[1] - 16, MANG[0] + 40, MANG[1] + 10], 8, fill=255), (236, 196, 110), ow=4)
    if not aberta:
        return
    d = ImageDraw.Draw(img)
    for k in range(34):  # o esguicho: um arco de gotas para o lado do gramado (longe do carro)
        u = ((t * 1.5) + k * 0.0731) % 1.0
        ang = math.radians(90 + 7 * math.sin(k * 1.7))
        v0 = 1000 + 70 * math.sin(k * 2.3)
        x = MANG[0] + 30 + v0 * math.cos(ang) * u * 0.9
        y = MANG[1] - 8 - v0 * math.sin(ang) * u + 900 * u * u
        r = 7 + (k % 3) * 3
        d.ellipse([x - r, y - r, x + r, y + r], fill=(150, 210, 250), outline=(60, 120, 200), width=2)
    for k in range(3):  # poça
        d.ellipse([470 + k * 60, CH + 56 + k * 6, 600 + k * 70, CH + 76 + k * 6], fill=(150, 210, 250), outline=(60, 120, 200), width=3)


def fundo_casa12():
    """Cena 6: a calçada da casa 12 (a casa azul do Léo e da Bia), com a porta, a janela e o número."""
    img = _camada()
    ep.ceu(img)
    d = ImageDraw.Draw(img)
    d.rectangle([-20, -20, 420, CH - 60], fill=(240, 150, 190), outline=INK, width=8)  # a casa do lado
    ep.janelas(d, 40, 60, 380, 560)
    d.rectangle([420, -20, W + 20, CH - 60], fill=(120, 180, 230), outline=INK, width=8)
    d.rectangle([420, CH - 190, W + 20, CH - 60], fill=(96, 150, 204), outline=INK, width=6)
    # porta da casa 12
    PX, PH = 700, 500
    d.rectangle([PX - 125, CH - 60 - PH - 30, PX + 125, CH - 60], fill=(250, 248, 240), outline=INK, width=6)
    d.rectangle([PX - 100, CH - 60 - PH, PX + 100, CH - 60], fill=(110, 80, 60), outline=INK, width=6)
    d.rectangle([PX - 66, CH - 60 - PH + 44, PX + 66, CH - 60 - PH + 170], fill=(150, 205, 235), outline=INK, width=5)
    d.ellipse([PX + 58, CH - 330, PX + 80, CH - 308], fill=(250, 210, 90), outline=INK, width=3)
    peca(img, lambda m: m.ellipse([PX - 60, 290, PX + 60, 380], fill=255), (255, 255, 255))
    ImageDraw.Draw(img).text((PX, 335), "12", font=_f(56), fill=INK, anchor="mm")
    # janelão com cortina e floreira
    JX0, JX1, JY0, JY1 = 1040, 1680, 300, 640
    peca(img, lambda m: m.rectangle([JX0 - 26, JY0 - 26, JX1 + 26, JY1 + 26], fill=255), (250, 248, 240))
    d = ImageDraw.Draw(img)
    d.rectangle([JX0, JY0, JX1, JY1], fill=(92, 110, 150), outline=INK, width=6)
    for sx, x in ((1, JX0), (-1, JX1)):
        d.polygon([(x, JY0), (x + sx * 150, JY0), (x + sx * 40, JY1), (x, JY1)], fill=(250, 214, 110), outline=INK)
    d.line([((JX0 + JX1) / 2, JY0), ((JX0 + JX1) / 2, JY1)], fill=(250, 248, 240), width=14)
    # dona, 17/12/2026: o Léo e a Bia são "pais de pet", não de planta: sai a floreira e os vasos grandes;
    # ficam o potinho de ração, a bolinha do Pipoca e uma plantinha só
    c5.calcada(img)
    BX, BY = 470, CH - 34
    peca(img, lambda m: m.polygon([(BX - 70, BY - 44), (BX + 70, BY - 44), (BX + 88, BY), (BX - 88, BY)], fill=255), (230, 70, 80), ow=6)
    peca(img, lambda m: m.ellipse([BX - 66, BY - 60, BX + 66, BY - 30], fill=255), (170, 110, 60), ow=5)
    ImageDraw.Draw(img).text((BX, BY - 16), "PIPOCA", font=_f(22), fill=(255, 255, 255), anchor="mm")
    peca(img, lambda m: m.ellipse([BX + 120, BY - 50, BX + 170, BY], fill=255), (80, 170, 230), ow=5)
    gf.vaso(img, 1830, CH - 30, 0.9, "folhas", (90, 150, 200), random.Random(8))
    return img


# ---------- folha de conferência ----------
def folha():
    img = Image.new("RGBA", (W, H), (250, 240, 214, 255))
    d = ImageDraw.Draw(img)
    d.text((960, 44), "EP. 6: PERSONAGENS E OBJETOS", font=_f(46), fill=INK, anchor="mm")
    f = _f(24)
    gente = (("DONA (caminhada)", ficha_dona(olhar=1)("fechada")), ("LEILA", LEILA), ("CLIENTE (nova)", CLIENTE), ("PRISCILA", PRISCILA),
             ("ENZO", ENZO), ("VALENTINA", VALENTINA), ("RICHARD", RICHARD), ("LÉO", LEO))
    for k, (nome, fch) in enumerate(gente):
        x = 130 + k * 237
        gp.pessoa(img, x, 600, 0.66, dict(fch))
        ImageDraw.Draw(img).text((x, 640), nome, font=f, fill=INK, anchor="mm")
    g = pipoca_deitado(img, 250, 960, 0.9)
    guia(img, (60, 760), g)
    bolsa_grife(img, 640, 990, 1.2)
    sacola_guxi(img, 900, 990, 1.1)
    balde(img, 1140, 990, 1.0)
    xicara_mesa(img, 1340, 980, 1.6)
    cuia(img, lambda v: 1540 + v * 1.4, lambda v: 1400 + v * 1.4, 1.4)
    cadeira_praia(img, 1780, 1010, 0.6)
    assento_praia(img, 1780, 1010, 0.6)
    for x, nome in ((250, "PIPOCA NA GUIA"), (640, "BOLSA"), (900, "SACOLA"), (1140, "BALDE"), (1340, "CAFÉ"), (1540, "CUIA"), (1780, "CADEIRA")):
        ImageDraw.Draw(img).text((x, 1030), nome, font=f, fill=INK, anchor="mm")
    os.makedirs(PRINTS, exist_ok=True)
    ep.acabamento(img).convert("RGB").save(os.path.join(PRINTS, "00-personagens-ep06.png"))
    for nome, fn in (("vitrine", lambda: (lambda b: (b.alpha_composite(frente_salao()), b)[1])(fundo_vitrine())),
                     ("salao", lambda: (lambda b: (mesinha(b), compras_cliente(b), b)[2])(fundo_salao())),
                     ("mansao", lambda: (lambda b: (carro(b), mangueira(b, 0.3), balde(b, 960, CH + 60), b)[3])(fundo_mansao())),
                     ("casa12", fundo_casa12), ("rua", lambda: panorama_rua().crop((0, 0, W, H)))):
        ep.acabamento(fn()).convert("RGB").save(os.path.join(PRINTS, f"z-fundo-{nome}.png"))
    print("ok")


if __name__ == "__main__":
    if sys.argv[1:] == ["folha"]:
        folha()
