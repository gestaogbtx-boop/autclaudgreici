"""Ep. 4, A Festa do Convite Misterioso: cenários da mansão do Richard, personagens novos
(Priscila, Enzo e Valentina), roupas de gala e prints de aprovação.

Uso: python3 gibilandia_ep04_cenas.py   (grava os prints em gibilandia/ep04/prints)
"""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont  # noqa: E402
import gibilandia_personagens as gp  # noqa: E402
import gibilandia_ep01 as ep  # noqa: E402
from gibilandia_personagens import peca, INK  # noqa: E402

W, H = 1920, 1080
CHAO = 1010
PRINTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "gibilandia", "ep04", "prints")
FB = ep.FONT_B
OURO = (236, 184, 60)
OURO_CLARO = (252, 226, 140)
VINHO = (150, 30, 60)
TAPETE = (206, 36, 52)


# ======================= cabelos novos =======================

_cab_antes, _cab_tras_antes = gp.cabelo, gp.cabelo_tras


def _cabelo(img, cx, cy, s, tipo, cor):
    rx, ry = 105 * s, 118 * s
    if tipo == "longo":  # Priscila: loiro platinado liso, risca de lado, sem franja
        def f(d):
            d.chord([cx - rx - 10 * s, cy - ry - 16 * s, cx + rx + 10 * s, cy + ry * 0.2], 180, 360, fill=255)
            d.ellipse([cx - rx - 14 * s, cy - ry - 6 * s, cx + 46 * s, cy - 50 * s], fill=255)
        peca(img, f, cor)
        d = ImageDraw.Draw(img)
        d.arc([cx - 96 * s, cy - ry - 4 * s, cx + 40 * s, cy - 30 * s], 200, 300, fill=(214, 190, 120), width=int(5 * s))
        d.arc([cx + 10 * s, cy - ry - 8 * s, cx + 110 * s, cy - 20 * s], 230, 330, fill=(214, 190, 120), width=int(5 * s))
    elif tipo == "topete":  # Enzo: topete de lado, caindo na testa
        def f(d):
            d.chord([cx - rx - 4 * s, cy - ry - 14 * s, cx + rx + 4 * s, cy + ry * 0.05], 180, 360, fill=255)
            d.ellipse([cx - rx - 8 * s, cy - ry - 34 * s, cx + 70 * s, cy - 46 * s], fill=255)
            d.polygon([(cx - rx, cy - 70 * s), (cx - 10 * s, cy - 80 * s), (cx - rx + 6 * s, cy - 14 * s)], fill=255)
        peca(img, f, cor)
        d = ImageDraw.Draw(img)
        d.arc([cx - 90 * s, cy - ry - 26 * s, cx + 50 * s, cy - 40 * s], 200, 310, fill=(120, 84, 50), width=int(5 * s))
    elif tipo == "maria":  # Valentina: franja reta e duas marias-chiquinhas altas
        def f(d):
            d.chord([cx - rx - 6 * s, cy - ry - 12 * s, cx + rx + 6 * s, cy + ry * 0.2], 180, 360, fill=255)
            d.rectangle([cx - rx * 0.9, cy - ry * 0.72, cx + rx * 0.9, cy - ry * 0.36], fill=255)
        peca(img, f, cor)
        d = ImageDraw.Draw(img)
        for sx in (-1, 1):
            x = cx + sx * 96 * s
            d.ellipse([x - 16 * s, cy - 96 * s, x + 16 * s, cy - 64 * s], fill=(240, 80, 160), outline=INK, width=max(2, int(3 * s)))
    else:
        _cab_antes(img, cx, cy, s, tipo, cor)


def _cabelo_tras(img, cx, cy, s, tipo, cor):
    if tipo == "longo":
        peca(img, lambda d: d.rounded_rectangle([cx - 128 * s, cy - 110 * s, cx + 128 * s, cy + 230 * s], int(60 * s), fill=255), cor)
    elif tipo == "maria":
        for sx in (-1, 1):
            peca(img, lambda d, sx=sx: d.ellipse([cx + sx * 150 * s - 52 * s, cy - 120 * s, cx + sx * 150 * s + 52 * s, cy + 90 * s], fill=255), cor)
    else:
        _cab_tras_antes(img, cx, cy, s, tipo, cor)


gp.cabelo, gp.cabelo_tras = _cabelo, _cabelo_tras


# ======================= detalhes de roupa =======================

def _borboleta(cor=(200, 30, 50)):
    def f(img, X, Y, s):
        for sx in (-1, 1):
            peca(img, lambda d, sx=sx: d.polygon([(X(0), Y(-398)), (X(sx * 30), Y(-414)), (X(sx * 30), Y(-380))], fill=255), cor, ow=4)
        peca(img, lambda d: d.ellipse([X(-8), Y(-406), X(8), Y(-390)], fill=255), cor, ow=3)
    return f


def _smoking(lapela=(20, 20, 26), peito=(252, 252, 250), gravata=(20, 20, 26)):
    """Peito branco, lapelas de cetim e gravata-borboleta por cima da camisa (que é o paletó)."""
    def f(img, X, Y, s):
        peca(img, lambda d: d.polygon([(X(-30), Y(-402)), (X(30), Y(-402)), (X(0), Y(-262))], fill=255), peito, ow=4)
        for sx in (-1, 1):
            peca(img, lambda d, sx=sx: d.polygon([(X(sx * 30), Y(-402)), (X(sx * 56), Y(-402)), (X(sx * 22), Y(-290)), (X(0), Y(-262))], fill=255), lapela, ow=4)
        d = ImageDraw.Draw(img)
        for y in (-360, -330, -300):
            d.ellipse([X(-4), Y(y - 4), X(4), Y(y + 4)], fill=INK)
        _borboleta(gravata)(img, X, Y, s)
    return f


def _lenco(img, X, Y, s):
    peca(img, lambda d: d.polygon([(X(42), Y(-372)), (X(66), Y(-372)), (X(62), Y(-350)), (X(46), Y(-350))], fill=255), (255, 255, 255), ow=3)


def _brilho_ouro(img, X, Y, s):
    d = ImageDraw.Draw(img)
    for sx in (-1, 1):
        d.line([(X(sx * 64), Y(-384)), (X(sx * 68), Y(-250))], fill=OURO_CLARO, width=max(2, int(6 * s)))


def _perolas(img, X, Y, s):
    d = ImageDraw.Draw(img)
    for k in range(9):
        a = math.radians(20 + k * 17.5)
        x, y = X(0) + 44 * s * math.cos(a), Y(-408) + 34 * s * math.sin(a)
        d.ellipse([x - 7 * s, y - 7 * s, x + 7 * s, y + 7 * s], fill=(252, 250, 244), outline=INK, width=max(2, int(2 * s)))


def _vestido_longo(cor, brilho):
    """Vestido de festa até o pé, com fenda de brilho."""
    def f(img, X, Y, s):
        peca(img, lambda d: d.polygon([(X(-70), Y(-262)), (X(70), Y(-262)), (X(104), Y(-22)), (X(-104), Y(-22))], fill=255), cor)
        d = ImageDraw.Draw(img)
        d.line([(X(40), Y(-250)), (X(70), Y(-40))], fill=brilho, width=max(2, int(7 * s)))
        d.line([(X(-30), Y(-250)), (X(-52), Y(-40))], fill=brilho, width=max(2, int(4 * s)))
        peca(img, lambda m: m.rounded_rectangle([X(-78), Y(-272), X(78), Y(-250)], int(8 * s), fill=255), OURO, ow=4)
    return f


def _cilios_batom(cor=(214, 40, 70)):
    def f(img, hc, s):
        cx, cy = hc
        d = ImageDraw.Draw(img)
        for sx in (-1, 1):
            x = cx + sx * 38 * s
            for k in (-1, 0, 1):
                d.line([(x + k * 9 * s, cy - 22 * s), (x + k * 13 * s, cy - 36 * s)], fill=INK, width=max(2, int(4 * s)))
            xb = cx + sx * 106 * s  # brinco de pérola
            d.ellipse([xb - 10 * s, cy + 24 * s, xb + 10 * s, cy + 44 * s], fill=(252, 250, 244), outline=INK, width=max(2, int(3 * s)))
    return f


def _palpebras(pele):
    """Olho de tédio: pálpebra caída por cima da metade do olho (os gêmeos no celular)."""
    def f(img, hc, s):
        cx, cy = hc
        d = ImageDraw.Draw(img)
        ey = cy - 4 * s
        for sx in (-1, 1):
            x = cx + sx * 38 * s
            d.chord([x - 17 * s, ey - 20 * s, x + 17 * s, ey + 20 * s], 180, 360, fill=pele, outline=INK, width=max(2, int(4 * s)))
            d.line([(x - 17 * s, ey), (x + 17 * s, ey)], fill=INK, width=max(2, int(5 * s)))
    return f


def _blazer_colegio(img, X, Y, s):
    """Blazer azul-marinho do colégio suíço: camisa branca, gravatinha vinho e brasão dourado."""
    peca(img, lambda d: d.polygon([(X(-26), Y(-402)), (X(26), Y(-402)), (X(0), Y(-290))], fill=255), (252, 252, 250), ow=4)
    peca(img, lambda d: d.polygon([(X(-8), Y(-396)), (X(8), Y(-396)), (X(11), Y(-320)), (X(0), Y(-304)), (X(-11), Y(-320))], fill=255), VINHO, ow=3)
    for sx in (-1, 1):
        peca(img, lambda d, sx=sx: d.polygon([(X(sx * 26), Y(-402)), (X(sx * 50), Y(-402)), (X(sx * 20), Y(-300)), (X(0), Y(-290))], fill=255), (24, 34, 74), ow=4)
    peca(img, lambda d: d.polygon([(X(36), Y(-372)), (X(66), Y(-372)), (X(66), Y(-346)), (X(51), Y(-330)), (X(36), Y(-346))], fill=255), OURO, ow=3)
    ImageDraw.Draw(img).text((X(51), Y(-354)), "SL", font=ImageFont.truetype(FB, max(8, int(17 * s))), fill=(24, 34, 74), anchor="mm")


def _saia_plissada(img, X, Y, s):
    d = ImageDraw.Draw(img)
    for x in (-40, -14, 14, 40):
        d.line([(X(x), Y(-246)), (X(x * 1.2), Y(-114))], fill=(90, 20, 40), width=max(2, int(4 * s)))


def celular_mao(cor=(40, 40, 50), tela=(120, 200, 250)):
    """Celular seguro com as duas mãos, na frente do peito."""
    def f(img, X, Y, s):
        peca(img, lambda d: d.rounded_rectangle([X(-26), Y(-352), X(26), Y(-262)], int(9 * s), fill=255), cor)
        ImageDraw.Draw(img).rounded_rectangle([X(-20), Y(-344), X(20), Y(-272)], int(5 * s), fill=tela)
    return f


def taca(img, X, Y, s, x=146, y=-560, cor=(250, 226, 130)):
    """Taça de espumante na mão levantada (pose 'acena' no braço direito)."""
    peca(img, lambda d: d.polygon([(X(x - 24), Y(y - 96)), (X(x + 24), Y(y - 96)), (X(x + 8), Y(y - 36)), (X(x - 8), Y(y - 36))], fill=255), (236, 244, 250), ow=4)
    d = ImageDraw.Draw(img)
    d.polygon([(X(x - 19), Y(y - 82)), (X(x + 19), Y(y - 82)), (X(x + 7), Y(y - 40)), (X(x - 7), Y(y - 40))], fill=cor)
    for bx, by in ((-6, -70), (5, -58), (-2, -50)):
        d.ellipse([X(x + bx) - 3 * s, Y(y + by) - 3 * s, X(x + bx) + 3 * s, Y(y + by) + 3 * s], fill=(255, 255, 255))
    d.line([(X(x), Y(y - 36)), (X(x), Y(y + 14))], fill=INK, width=max(3, int(6 * s)))
    d.line([(X(x - 18), Y(y + 14)), (X(x + 18), Y(y + 14))], fill=INK, width=max(3, int(6 * s)))


def binoculo_rosto(img, X, Y, s, baixo=-500):
    """Binóculo na frente dos olhos (pose 'camera')."""
    for sx in (-1, 1):
        peca(img, lambda d, sx=sx: d.rounded_rectangle([X(sx * 40 - 34), Y(-588), X(sx * 40 + 34), Y(baixo)], int(16 * s), fill=255), (40, 44, 60))
        peca(img, lambda d, sx=sx: d.ellipse([X(sx * 40 - 28), Y(-580), X(sx * 40 + 28), Y(-524)], fill=255), (120, 190, 230), ow=4)
        ImageDraw.Draw(img).line([(X(sx * 40 - 14), Y(-566)), (X(sx * 40 + 2), Y(-574))], fill=(255, 255, 255), width=max(2, int(5 * s)))
    peca(img, lambda d: d.rectangle([X(-10), Y(-560), X(10), Y(-536)], fill=255), (40, 44, 60), ow=4)


def maos_binoculo(pele):
    """A dona (16/12/2026): as mãos seguram o binóculo pelos LADOS, nunca na frente das lentes.
    Vai em detalhes_frente: redesenha o binóculo por cima das mãos da pose 'camera' e põe uma mão de cada lado."""
    def f(img, X, Y, s):
        # as mãos primeiro e o binóculo POR CIMA: a mão abraça o lado de fora do tubo, nenhum dedo passa na frente
        for sx in (-1, 1):
            gp.luvinha(img, X(sx * 96), Y(-534), -sx * 10, s, pele, dedao=sx)
        binoculo_rosto(img, X, Y, s, baixo=-490)
    return f


def binoculo_peito(img, X, Y, s):
    """Binóculo abaixado, seguro na altura do peito."""
    for sx in (-1, 1):
        peca(img, lambda d, sx=sx: d.rounded_rectangle([X(sx * 30 - 26), Y(-350), X(sx * 30 + 26), Y(-268)], int(14 * s), fill=255), (40, 44, 60))
        peca(img, lambda d, sx=sx: d.ellipse([X(sx * 30 - 20), Y(-348), X(sx * 30 + 20), Y(-318)], fill=255), (120, 190, 230), ow=4)


def concha(img, X, Y, s, x=146, y=-570):
    """Escargô (concha de caracol) na mão levantada do Tito."""
    peca(img, lambda d: d.ellipse([X(x - 34), Y(y - 60), X(x + 34), Y(y)], fill=255), (196, 150, 96))
    d = ImageDraw.Draw(img)
    d.arc([X(x - 22), Y(y - 48), X(x + 22), Y(y - 10)], 0, 300, fill=(120, 80, 44), width=max(3, int(6 * s)))
    d.arc([X(x - 10), Y(y - 38), X(x + 10), Y(y - 20)], 0, 300, fill=(120, 80, 44), width=max(3, int(5 * s)))


def saco_preto(img, X, Y, s, x=0, y=-300):
    """O saco preto grande e pesado da Dra. Clara."""
    peca(img, lambda d: d.ellipse([X(x - 110), Y(y - 20), X(x + 110), Y(y + 230)], fill=255), (26, 26, 32))
    peca(img, lambda d: d.polygon([(X(x - 30), Y(y - 10)), (X(x + 30), Y(y - 10)), (X(x + 46), Y(y - 70)), (X(x), Y(y - 44)), (X(x - 46), Y(y - 70))], fill=255), (26, 26, 32))
    d = ImageDraw.Draw(img)
    d.line([(X(x - 30), Y(y - 12)), (X(x + 30), Y(y - 12))], fill=(200, 60, 60), width=max(3, int(8 * s)))
    d.arc([X(x - 80), Y(y + 20), X(x + 20), Y(y + 190)], 120, 220, fill=(90, 90, 104), width=max(3, int(7 * s)))


def _vestido_gala(cor, brilho, pele, faixa=None, lantejoula=None, xale=None):
    """Vestido de festa até o pé, com decote, faixa na cintura e brilho. Opcional: lantejoulas e xale nos ombros."""
    faixa = faixa or OURO

    def f(img, X, Y, s):
        _vestido_longo(cor, brilho)(img, X, Y, s)
        peca(img, lambda m: m.rounded_rectangle([X(-78), Y(-272), X(78), Y(-250)], int(8 * s), fill=255), faixa, ow=4)
        peca(img, lambda d: d.polygon([(X(-30), Y(-404)), (X(30), Y(-404)), (X(0), Y(-352))], fill=255), pele, ow=4)  # decote
        d = ImageDraw.Draw(img)
        if lantejoula:
            for k, (x, y) in enumerate(((-52, -210), (-8, -226), (36, -200), (-64, -150), (-20, -168), (22, -146), (62, -164),
                                        (-76, -90), (-34, -104), (6, -84), (48, -98), (84, -70), (-58, -50), (-10, -40), (34, -48))):
                r = (5 if k % 2 else 7) * s
                d.ellipse([X(x) - r, Y(y) - r, X(x) + r, Y(y) + r], fill=lantejoula)
            for x, y in ((-46, -372), (44, -366), (-52, -318), (50, -312), (-18, -300), (16, -330)):
                d.ellipse([X(x) - 5 * s, Y(y) - 5 * s, X(x) + 5 * s, Y(y) + 5 * s], fill=lantejoula)
        if xale:
            peca(img, lambda m: m.polygon([(X(-84), Y(-404)), (X(-30), Y(-404)), (X(0), Y(-330)), (X(30), Y(-404)), (X(84), Y(-404)),
                                           (X(84), Y(-336)), (X(0), Y(-286)), (X(-84), Y(-336))], fill=255), xale, ow=4)
    return f


# ======================= fichas =======================

def sem(base, *chaves, **kw):
    d = {k: v for k, v in base.items() if k not in chaves}
    d.update(kw)
    return d


# o anfitrião de smoking dourado, ainda de óculos escuros e com a Bijou no colo
RICHARD_GALA = dict(pele=(246, 214, 190), camisa=OURO, calca=OURO, baixo="calca", sapato=INK,
                    cabelo="juba", cor_cabelo=(250, 250, 252), cor_sobr=(230, 230, 236), bochecha=False, sobrancelha=8,
                    detalhes_cabeca=[gp._oculos_redondos_escuros], detalhes_tronco=[_smoking(lapela=VINHO, gravata=VINHO), _brilho_ouro, _lenco],
                    pose=("segura", "segura"), detalhes_frente=[gp._cachorrinho])
RICHARD_TACA = sem(RICHARD_GALA, "detalhes_frente", pose=("baixo", "acena"), objeto=taca)
PELE_PRI = (250, 222, 200)
PRISCILA = dict(pele=PELE_PRI, camisa=(20, 140, 120), calca=(20, 140, 120), baixo="saia", sapato=OURO,
                cabelo="longo", cor_cabelo=(250, 234, 170), cor_sobr=(190, 160, 90), sobrancelha=10,
                detalhes_cabeca=[_cilios_batom()], detalhes_tronco=[_vestido_longo((20, 140, 120), (120, 220, 196)), _perolas],
                pose=("cintura", "tchau"), aceno=0)
PELE_GEM = (248, 218, 196)
ENZO = dict(pele=PELE_GEM, camisa=(24, 34, 74), calca=(110, 110, 120), baixo="calca", sapato=INK,
            cabelo="topete", cor_cabelo=(170, 124, 70), cor_sobr=(140, 100, 56), bochecha=False,
            detalhes_cabeca=[_palpebras(PELE_GEM)], detalhes_tronco=[_blazer_colegio],
            pose=("segura", "segura"), objeto=celular_mao())
VALENTINA = dict(pele=PELE_GEM, camisa=(24, 34, 74), calca=VINHO, baixo="saia", sapato=INK,
                 cabelo="maria", cor_cabelo=(250, 226, 150), cor_sobr=(190, 160, 90), bochecha=False,
                 detalhes_cabeca=[_palpebras(PELE_GEM)], detalhes_tronco=[_blazer_colegio, _saia_plissada],
                 pose=("segura", "segura"), objeto=celular_mao((240, 80, 160), (250, 240, 200)))
# a turma de gala (15/12/2026, a dona: "os personagens não estão com as roupas de gala"): cada um mantém a cabeça e o
# jeito, mas o corpo é de festa: smoking nos homens e vestido longo nas mulheres
TITO_GALA = sem(gp.TITO, "objeto", camisa=(24, 24, 30), calca=(24, 24, 30), sapato=INK,
                detalhes_tronco=[_smoking(gravata=(214, 40, 50))], pose=("cintura", "baixo"))
LEO_GALA = dict(gp.LEO, camisa=(40, 50, 100), calca=(30, 38, 76), sapato=INK,
                detalhes_tronco=[_smoking(lapela=(24, 30, 60), gravata=(124, 64, 176)), _lenco],  # gravata roxa, combinando com o vestido da Bia
                detalhes_frente=[], pose=("baixo", "baixo"))
ROXO_BIA, AZUL_MARI, ROSA_LEILA, VINHO_ZU = (124, 64, 176), (60, 120, 220), (236, 60, 150), (150, 36, 80)
BIA_GALA = dict(gp.BIA, camisa=ROXO_BIA, calca=ROXO_BIA, baixo="saia", sapato=OURO, manga=gp.BIA["pele"],
                detalhes_tronco=[_vestido_gala(ROXO_BIA, (196, 156, 240), gp.BIA["pele"]), _perolas])
MARI_GALA = sem(gp.MARI, "objeto", camisa=AZUL_MARI, calca=AZUL_MARI, baixo="saia", sapato=(236, 240, 250), manga=gp.MARI["pele"],
                pose=("baixo", "baixo"),
                detalhes_tronco=[_vestido_gala(AZUL_MARI, (170, 208, 252), gp.MARI["pele"], faixa=(236, 240, 250)), _perolas])
LEILA_GALA = sem(gp.LEILA, "objeto", camisa=ROSA_LEILA, calca=ROSA_LEILA, baixo="saia", sapato=OURO, manga=gp.LEILA["pele"],
                 pose=("cintura", "baixo"),
                 detalhes_tronco=[_vestido_gala(ROSA_LEILA, (255, 176, 216), gp.LEILA["pele"], lantejoula=OURO_CLARO)])
KAIQUE_GALA = dict(gp.KAIQUE, camisa=(130, 26, 56), calca=(24, 24, 30), pose=("baixo", "baixo"),  # paletó de veludo e tênis branco
                   detalhes_tronco=[_smoking(lapela=(84, 14, 34), gravata=OURO)])
PADRE_GALA = dict(gp.PADRE)  # a batina já é a roupa de festa do padre
BENE_GALA = sem(gp.BENE, "detalhes_frente", camisa=(86, 86, 100), calca=(86, 86, 100), sapato=INK, pose=("baixo", "baixo"),
                detalhes_tronco=[_smoking(lapela=(52, 52, 64), gravata=(200, 30, 50))])
XALE_ZU = (246, 232, 200)
ZULEIDE_GALA = sem(gp.ZULEIDE, "detalhes_frente", camisa=VINHO_ZU, calca=VINHO_ZU, baixo="saia", sapato=OURO, manga=XALE_ZU,
                   pose=("cintura", "baixo"),
                   detalhes_tronco=[_vestido_gala(VINHO_ZU, (224, 124, 156), gp.ZULEIDE["pele"], xale=XALE_ZU), _perolas])
CLARA_LUVAS = dict(gp.CLARA, manga=(60, 40, 90))


def com_taca(base):
    return sem(base, "objeto", "detalhes_frente", pose=("baixo", "acena"), objeto=taca)


# ======================= peças de cenário =======================

def ceu_noite(img, y1=H):
    d = ImageDraw.Draw(img)
    for y in range(y1):
        t = y / H
        d.line([(0, y), (W, y)], fill=(int(18 + 30 * t), int(22 + 40 * t), int(64 + 66 * t)))
    for x, y, r in ESTRELAS:
        d.ellipse([x - r, y - r, x + r, y + r], fill=COR_ESTRELA)


COR_ESTRELA = (255, 250, 220)
_rng = random.Random(4)
ESTRELAS = [(_rng.randint(0, W), _rng.randint(0, int(H * 0.55)), _rng.choice((2, 2, 3, 4))) for _ in range(90)]


def estrelas_visiveis(fundo_img):
    """As estrelas que o cenário não cobriu (só essas piscam)."""
    px = fundo_img.convert("RGB").load()
    return [(i, x, y, r) for i, (x, y, r) in enumerate(ESTRELAS) if 12 < x < W - 12 and y > 12 and px[x, y] == COR_ESTRELA
            and all(px[x + a, y + b][2] > 60 and px[x + a, y + b][0] < 70 for a, b in ((-11, 0), (11, 0), (0, -11), (0, 11)))]


def pisca_estrelas(img, t, visiveis):
    """Uma em cada duas estrelas pisca: ora some no céu, ora abre um brilho de quatro pontas."""
    d = ImageDraw.Draw(img)
    for i, x, y, r in visiveis:
        if i % 2:
            continue
        v = math.sin(t * (1.6 + (i % 5) * 0.35) + i * 1.7)
        if v < -0.45:
            k = y / H
            d.ellipse([x - r - 1, y - r - 1, x + r + 1, y + r + 1], fill=(int(18 + 30 * k), int(22 + 40 * k), int(64 + 66 * k)))
        elif v > 0.45:
            q = r + 9 * (v - 0.45) / 0.55
            d.polygon([(x, y - q), (x + q * 0.28, y - q * 0.28), (x + q, y), (x + q * 0.28, y + q * 0.28),
                       (x, y + q), (x - q * 0.28, y + q * 0.28), (x - q, y), (x - q * 0.28, y - q * 0.28)], fill=(255, 255, 240))


def lua(img, cx, cy, r=90):
    peca(img, lambda d: d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=255), (255, 246, 200), ow=5)
    d = ImageDraw.Draw(img)
    for dx, dy, q in ((-30, -20, 18), (26, 14, 12), (-6, 36, 9)):
        d.ellipse([cx + dx - q, cy + dy - q, cx + dx + q, cy + dy + q], fill=(236, 222, 170))


def mansao(img, x0, x1, topo, base, cor=(244, 232, 208)):
    """Fachada da mansão: colunas, frontão, janelas acesas e porta dupla."""
    cx = (x0 + x1) // 2
    peca(img, lambda d: d.rectangle([x0, topo, x1, base], fill=255), cor, ow=7)
    peca(img, lambda d: d.polygon([(x0 - 30, topo), (x1 + 30, topo), (cx, topo - 150)], fill=255), (230, 214, 184), ow=7)
    peca(img, lambda d: d.ellipse([cx - 44, topo - 100, cx + 44, topo - 20], fill=255), OURO, ow=5)
    ImageDraw.Draw(img).text((cx, topo - 60), "R", font=ImageFont.truetype(FB, 54), fill=VINHO, anchor="mm")
    d = ImageDraw.Draw(img)
    n = 6
    for k in range(n):
        x = x0 + 60 + k * (x1 - x0 - 120) / (n - 1)
        if abs(x - cx) < 90:
            continue
        for y in (topo + 50, topo + 240):
            if y + 130 > base - 20:
                continue
            d.rounded_rectangle([x - 44, y, x + 44, y + 130], 40, fill=(255, 226, 120), outline=INK, width=6)
            d.line([(x, y), (x, y + 130)], fill=INK, width=4)
            d.line([(x - 44, y + 70), (x + 44, y + 70)], fill=INK, width=4)
    for sx in (-1, 1):
        peca(img, lambda m, sx=sx: m.rectangle([cx + sx * 130 - 22, topo + 20, cx + sx * 130 + 22, base], fill=255), (252, 248, 236), ow=6)
    # porta dupla reta, de madeira com almofadas (a dona: "porta errada, redonda")
    peca(img, lambda m: m.rectangle([cx - 104, base - 316, cx + 104, base + 40], fill=255), (252, 248, 236), ow=6)
    peca(img, lambda m: m.rectangle([cx - 86, base - 298, cx + 86, base + 40], fill=255), (110, 70, 46), ow=6)
    d = ImageDraw.Draw(img)
    d.line([(cx, base - 298), (cx, base)], fill=INK, width=5)
    for sx in (-1, 1):
        for ya, yb in ((base - 276, base - 176), (base - 116, base - 16)):
            d.rectangle([cx + sx * 46 - 28, ya, cx + sx * 46 + 28, yb], outline=(78, 48, 30), width=5)
    for sx in (-1, 1):
        d.ellipse([cx + sx * 18 - 8, base - 150, cx + sx * 18 + 8, base - 134], fill=OURO, outline=INK, width=3)


def poste(img, x, base, alt=420):
    peca(img, lambda d: d.rectangle([x - 9, base - alt, x + 9, base], fill=255), (40, 44, 60), ow=5)
    halo = Image.new("RGBA", img.size)
    ImageDraw.Draw(halo).ellipse([x - 150, base - alt - 190, x + 150, base - alt + 110], fill=(255, 236, 150, 60))
    img.alpha_composite(halo)
    peca(img, lambda d: d.ellipse([x - 40, base - alt - 80, x + 40, base - alt], fill=255), (255, 240, 170), ow=5)
    peca(img, lambda d: d.polygon([(x - 30, base - alt - 76), (x + 30, base - alt - 76), (x, base - alt - 116)], fill=255), (40, 44, 60), ow=4)


def cerca_viva(img, x0, x1, topo, base, cor=(40, 110, 76)):
    def f(d):
        d.rectangle([x0, topo + 30, x1, base], fill=255)
        for x in range(x0, x1, 70):
            d.ellipse([x - 10, topo, x + 90, topo + 80], fill=255)
    peca(img, f, cor, ow=6)
    d = ImageDraw.Draw(img)
    rng = random.Random(x0)
    for _ in range(int((x1 - x0) / 26)):
        x, y = rng.randint(x0 + 10, max(x0 + 11, x1 - 20)), rng.randint(topo + 30, max(topo + 31, base - 20))
        d.arc([x, y, x + 26, y + 20], 200, 340, fill=(28, 84, 56), width=4)


def topiaria(img, x, base, s=1.0, cor=(40, 120, 80)):
    peca(img, lambda d: d.rectangle([x - 8 * s, base - 150 * s, x + 8 * s, base], fill=255), (110, 76, 50), ow=5)
    for r, y in ((70, 150), (50, 250), (32, 326)):
        peca(img, lambda d, r=r, y=y: d.ellipse([x - r * s, base - (y + r) * s, x + r * s, base - (y - r) * s], fill=255), cor, ow=6)
    peca(img, lambda d: d.polygon([(x - 46 * s, base - 60 * s), (x + 46 * s, base - 60 * s), (x + 34 * s, base), (x - 34 * s, base)], fill=255), (200, 110, 70), ow=5)


def tapete_vermelho(img, x0_baixo, x1_baixo, x0_cima, x1_cima, y_cima, y_baixo=H + 10):
    peca(img, lambda d: d.polygon([(x0_cima, y_cima), (x1_cima, y_cima), (x1_baixo, y_baixo), (x0_baixo, y_baixo)], fill=255), TAPETE, ow=6)
    d = ImageDraw.Draw(img)
    for k in (0.06, 0.94):
        xa = x0_cima + (x1_cima - x0_cima) * k
        xb = x0_baixo + (x1_baixo - x0_baixo) * k
        d.line([(xa, y_cima), (xb, y_baixo)], fill=OURO, width=7)


def pedestal_corda(img, xs, base, alt=150):
    """Pedestais dourados com corda de veludo."""
    d = ImageDraw.Draw(img)
    for a, b in zip(xs, xs[1:]):
        pts = [(a + (b - a) * k / 10, base - alt + 16 + 44 * math.sin(math.pi * k / 10)) for k in range(11)]
        d.line(pts, fill=INK, width=20, joint="curve")
        d.line(pts, fill=VINHO, width=10, joint="curve")
    for x in xs:
        peca(img, lambda m, x=x: m.rectangle([x - 7, base - alt, x + 7, base], fill=255), OURO, ow=5)
        peca(img, lambda m, x=x: m.ellipse([x - 18, base - alt - 32, x + 18, base - alt + 4], fill=255), OURO, ow=5)
        peca(img, lambda m, x=x: m.ellipse([x - 30, base - 14, x + 30, base + 10], fill=255), OURO, ow=5)


def lustre(img, cx, topo, s=1.0):
    d = ImageDraw.Draw(img)
    d.line([(cx, 0), (cx, topo)], fill=INK, width=int(8 * s))
    halo = Image.new("RGBA", img.size)
    ImageDraw.Draw(halo).ellipse([cx - 330 * s, topo - 120 * s, cx + 330 * s, topo + 330 * s], fill=(255, 240, 170, 50))
    img.alpha_composite(halo)
    peca(img, lambda m: m.polygon([(cx - 190 * s, topo + 40 * s), (cx + 190 * s, topo + 40 * s), (cx + 110 * s, topo + 110 * s), (cx - 110 * s, topo + 110 * s)], fill=255), OURO, ow=6)
    peca(img, lambda m: m.polygon([(cx - 50 * s, topo), (cx + 50 * s, topo), (cx + 80 * s, topo + 44 * s), (cx - 80 * s, topo + 44 * s)], fill=255), OURO, ow=6)
    for k in range(-3, 4):
        x = cx + k * 58 * s
        peca(img, lambda m, x=x: m.rectangle([x - 7 * s, topo - 6 * s, x + 7 * s, topo + 42 * s], fill=255), (252, 250, 240), ow=4)
        peca(img, lambda m, x=x: m.ellipse([x - 11 * s, topo - 40 * s, x + 11 * s, topo - 4 * s], fill=255), (255, 214, 90), ow=4)
    for k in range(-2, 3):
        x = cx + k * 50 * s
        peca(img, lambda m, x=x, k=k: m.polygon([(x, topo + 110 * s), (x + 14 * s, topo + (150 + 14 * (2 - abs(k))) * s), (x, topo + (190 + 20 * (2 - abs(k))) * s), (x - 14 * s, topo + (150 + 14 * (2 - abs(k))) * s)], fill=255), (190, 232, 250), ow=4)


def parede_salao(img, base, cor=(250, 236, 208), lambri=(222, 196, 150)):
    """Parede de salão com painéis, rodapé e friso dourado."""
    img.paste(cor + (255,), (0, 0, W, base))
    d = ImageDraw.Draw(img)
    for x in range(40, W, 240):
        d.rounded_rectangle([x, 120, x + 190, base - 210], 14, outline=lambri, width=8)
    peca(img, lambda m: m.rectangle([-10, base - 170, W + 10, base], fill=255), lambri, ow=6)
    d = ImageDraw.Draw(img)
    for x in range(40, W, 240):
        d.rectangle([x, base - 140, x + 190, base - 30], outline=(196, 168, 120), width=6)
    peca(img, lambda m: m.rectangle([-10, 60, W + 10, 84], fill=255), OURO, ow=5)


def piso_xadrez(img, topo, cores=((250, 246, 236), (60, 56, 70))):
    """Mármore xadrez em perspectiva."""
    L = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    linhas = [topo + (H - topo) * (k / 5) ** 1.5 for k in range(6)]
    fuga = (W / 2, topo - 420)
    for i in range(5):
        ya, yb = linhas[i], linhas[i + 1]
        for j in range(-14, 15):
            def xx(j, y):
                xb = W / 2 + j * 260
                return fuga[0] + (xb - fuga[0]) * (y - fuga[1]) / (H - fuga[1])
            d.polygon([(xx(j, ya), ya), (xx(j + 1, ya), ya), (xx(j + 1, yb), yb), (xx(j, yb), yb)], fill=cores[(i + j) % 2])
    img.alpha_composite(L)
    ImageDraw.Draw(img).line([(0, topo), (W, topo)], fill=INK, width=7)


def cortina(img, x0, x1, topo, base, cor=VINHO):
    def f(d):
        d.polygon([(x0, topo), (x1, topo), (x1 - (x1 - x0) * 0.25, base), (x0 + (x1 - x0) * 0.05, base)], fill=255)
    peca(img, f, cor, ow=6)
    d = ImageDraw.Draw(img)
    for k in (0.3, 0.55, 0.8):
        xa = x0 + (x1 - x0) * k
        d.line([(xa, topo + 10), (xa - (x1 - x0) * 0.12, base - 10)], fill=(110, 20, 44), width=6)
    peca(img, lambda m: m.rounded_rectangle([min(x0, x1) - 10, topo - 26, max(x0, x1) + 10, topo + 10], 14, fill=255), OURO, ow=5)


def janelao_noite(img, x0, x1, topo, base):
    peca(img, lambda d: d.rounded_rectangle([x0, topo, x1, base], 90, fill=255), (30, 40, 96), ow=7)
    d = ImageDraw.Draw(img)
    rng = random.Random(x0)
    for _ in range(12):
        x, y = rng.randint(x0 + 20, x1 - 20), rng.randint(topo + 40, base - 40)
        d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(255, 250, 220))
    cx = (x0 + x1) // 2
    d.line([(cx, topo), (cx, base)], fill=INK, width=7)
    d.line([(x0, (topo + base) // 2), (x1, (topo + base) // 2)], fill=INK, width=7)


def retrato(img, cx, cy, larg=250, alt=320):
    """O retrato do dono da casa, de moldura dourada."""
    peca(img, lambda d: d.rectangle([cx - larg / 2, cy - alt / 2, cx + larg / 2, cy + alt / 2], fill=255), OURO, ow=7)
    peca(img, lambda d: d.rectangle([cx - larg / 2 + 22, cy - alt / 2 + 22, cx + larg / 2 - 22, cy + alt / 2 - 22], fill=255), (120, 40, 70), ow=5)
    L = Image.new("RGBA", (700, 900))
    gp.pessoa(L, 350, 1180, 1.0, dict(RICHARD_GALA, pose=("baixo", "baixo"), detalhes_frente=[]))
    cab = L.crop((120, 330, 580, 860))
    k = (larg - 60) / cab.width
    cab = cab.resize((int(cab.width * k), int(cab.height * k)), Image.LANCZOS)
    cab = cab.crop((0, 0, cab.width, min(cab.height, alt - 50)))
    img.alpha_composite(cab, (int(cx - cab.width / 2), int(cy + alt / 2 - 24 - cab.height)))


def carro_frente(img, cx, base, cor, s=1.0):
    """Carro de luxo visto de frente."""
    X = lambda v: cx + v * s  # noqa: E731
    Y = lambda v: base + v * s  # noqa: E731
    for sx in (-1, 1):
        peca(img, lambda m, sx=sx: m.rounded_rectangle([X(sx * 96 - 26), Y(-60), X(sx * 96 + 26), Y(0)], int(12 * s), fill=255), (22, 22, 26), ow=5)
    peca(img, lambda m: m.polygon([(X(-84), Y(-150)), (X(84), Y(-150)), (X(64), Y(-226)), (X(-64), Y(-226))], fill=255), cor)
    peca(img, lambda m: m.polygon([(X(-70), Y(-156)), (X(70), Y(-156)), (X(54), Y(-214)), (X(-54), Y(-214))], fill=255), (150, 200, 232), ow=4)
    peca(img, lambda m: m.rounded_rectangle([X(-128), Y(-156), X(128), Y(-30)], int(34 * s), fill=255), cor)
    d = ImageDraw.Draw(img)
    d.line([(X(-100), Y(-140)), (X(-30), Y(-146))], fill=(255, 255, 255), width=max(2, int(6 * s)))
    for sx in (-1, 1):
        d.ellipse([X(sx * 88 - 26), Y(-124), X(sx * 88 + 26), Y(-78)], fill=(255, 246, 190), outline=INK, width=max(3, int(5 * s)))
    d.rounded_rectangle([X(-50), Y(-110), X(50), Y(-62)], int(10 * s), fill=(40, 40, 50), outline=INK, width=max(3, int(5 * s)))
    for k in range(-40, 41, 16):
        d.line([(X(k), Y(-106)), (X(k), Y(-66))], fill=(180, 180, 196), width=max(2, int(4 * s)))
    d.rectangle([X(-34), Y(-52), X(34), Y(-36)], fill=(250, 250, 250), outline=INK, width=max(2, int(3 * s)))


# ======================= cenários =======================

def fundo_portao():
    """Cena 1: o portão da mansão, à noite, com tapete vermelho."""
    img = Image.new("RGBA", (W, H))
    ceu_noite(img)
    lua(img, 1640, 170)
    cerca_viva(img, -20, W + 20, 560, CHAO - 30, cor=(30, 86, 64))
    mansao(img, 560, 1360, 330, 780)
    # muro e portão dourado aberto
    for x0, x1 in ((-10, 330), (1590, W + 10)):
        peca(img, lambda d, x0=x0, x1=x1: d.rectangle([x0, 520, x1, CHAO - 30], fill=255), (226, 214, 196), ow=7)
        peca(img, lambda d, x0=x0, x1=x1: d.rectangle([x0, 496, x1, 530], fill=255), (250, 246, 236), ow=6)
    for x in (360, 1560):
        peca(img, lambda d, x=x: d.rectangle([x - 46, 380, x + 46, CHAO - 30], fill=255), (240, 230, 214), ow=7)
        peca(img, lambda d, x=x: d.rectangle([x - 60, 356, x + 60, 392], fill=255), (250, 246, 236), ow=6)
        peca(img, lambda d, x=x: d.ellipse([x - 34, 290, x + 34, 358], fill=255), (255, 240, 170), ow=5)
        halo = Image.new("RGBA", img.size)
        ImageDraw.Draw(halo).ellipse([x - 160, 170, x + 160, 480], fill=(255, 236, 150, 60))
        img.alpha_composite(halo)
    for sx, x in ((-1, 406), (1, 1514)):  # as duas folhas do portão, abertas para dentro
        xs = [x, x + sx * -150]
        peca(img, lambda d, xs=xs: d.polygon([(xs[0], 420), (xs[1], 470), (xs[1], CHAO - 70), (xs[0], CHAO - 30)], fill=255), (60, 50, 30), ow=6)
        d = ImageDraw.Draw(img)
        for k in range(1, 6):
            xx = xs[0] + (xs[1] - xs[0]) * k / 6
            d.line([(xx, 428 + 8 * k), (xx, CHAO - 36 - 6 * k)], fill=OURO, width=7)
        d.line([(xs[0], 560), (xs[1], 590)], fill=OURO, width=8)
    # chão: calçada, tapete e pedestais
    peca(img, lambda d: d.rectangle([-10, CHAO - 34, W + 10, H + 10], fill=255), (150, 146, 156), ow=6)
    tapete_vermelho(img, 520, 1400, 800, 1120, 770)
    pedestal_corda(img, [330, 500], CHAO + 30)
    pedestal_corda(img, [1420, 1590], CHAO + 30)
    topiaria(img, 180, CHAO - 20, 1.0, cor=(34, 100, 70))
    topiaria(img, 1760, CHAO - 20, 1.0, cor=(34, 100, 70))
    return img


def fundo_salao(escada=True):
    """Cena 2: o salão da mansão, com lustre, retrato e a escada que sobe para o patamar à direita."""
    img = Image.new("RGBA", (W, H))
    parede_salao(img, 820)
    piso_xadrez(img, 820)
    janelao_noite(img, 90, 330, 170, 640)
    cortina(img, 40, 150, 150, 700)
    cortina(img, 380, 270, 150, 700)
    retrato(img, 640, 380)
    lustre(img, 900, 90, 1.0)
    if escada:
        PX, PY = 1250, 560  # canto do patamar
        # corpo da escada e do patamar
        n = 8
        dx, dy = 52, (CHAO - PY) / n
        pts = [(W + 10, PY), (PX, PY)]
        for k in range(n):
            pts += [(PX - k * dx, PY + (k + 1) * dy), (PX - (k + 1) * dx, PY + (k + 1) * dy)]
        pts += [(PX - n * dx, CHAO + 4), (W + 10, CHAO + 4)]
        peca(img, lambda d: d.polygon(pts, fill=255), (236, 220, 196), ow=7)
        d = ImageDraw.Draw(img)
        for k in range(n):  # passadeira vermelha nos degraus
            xa, ya = PX - (k + 1) * dx, PY + (k + 1) * dy
            d.rectangle([xa, ya - dy, xa + dx, ya - dy + 14], fill=TAPETE)
            d.line([(xa, ya - dy), (xa + dx + 2, ya - dy)], fill=INK, width=6)
            d.line([(xa + dx, ya - dy), (xa + dx, ya)], fill=INK, width=6) if k else None
        d.rectangle([PX, PY, W, PY + 16], fill=TAPETE)
        d.line([(PX, PY), (W, PY)], fill=INK, width=7)
        # painéis na lateral do patamar
        for x in range(PX + 40, W, 220):
            d.rounded_rectangle([x, PY + 70, x + 170, CHAO - 50], 12, outline=(206, 184, 150), width=7)
        # corrimão dourado descendo
        d.line([(PX - n * dx - 20, CHAO - 104), (PX, PY - 104)], fill=INK, width=24)
        d.line([(PX - n * dx - 20, CHAO - 104), (PX, PY - 104)], fill=OURO, width=13)
        for k in range(n + 1):
            xa = PX - k * dx
            ya = PY + k * dy
            d.line([(xa - 10, ya), (xa - 10, ya - 104)], fill=INK, width=9)
            d.line([(xa - 10, ya), (xa - 10, ya - 104)], fill=OURO, width=4)
        peca(img, lambda m: m.ellipse([PX - n * dx - 46, CHAO - 150, PX - n * dx + 6, CHAO - 98], fill=255), OURO, ow=5)
    return img


PATAMAR = 560  # altura do chão do patamar no fundo_salao


def fundo_patamar():
    """Cena 2 (perto): o alto da escada, onde a família posa. Parede vinho, retrato e corrimão dourado atrás."""
    img = Image.new("RGBA", (W, H))
    parede_salao(img, CHAO - 60, cor=(128, 36, 62), lambri=(104, 26, 50))
    janelao_noite(img, 1500, 1800, 150, 700)
    cortina(img, 1440, 1570, 130, 760, cor=OURO)
    cortina(img, 1860, 1730, 130, 760, cor=OURO)
    retrato(img, 250, 400, 280, 360)
    lustre(img, 960, 60, 0.9)
    d = ImageDraw.Draw(img)
    # balaustrada dourada atrás
    for x in range(20, W, 90):
        peca(img, lambda m, x=x: m.rounded_rectangle([x - 12, CHAO - 250, x + 12, CHAO - 60], 12, fill=255), OURO, ow=4)
    peca(img, lambda m: m.rounded_rectangle([-20, CHAO - 276, W + 20, CHAO - 240], 16, fill=255), OURO, ow=6)
    peca(img, lambda m: m.rectangle([-10, CHAO - 64, W + 10, H + 10], fill=255), TAPETE, ow=7)
    d = ImageDraw.Draw(img)
    d.line([(0, CHAO - 30), (W, CHAO - 30)], fill=OURO, width=8)
    return img


def fundo_brinde():
    """Cena 3: o salão do brinde, com janelões, cortinas, lustres e mesa de taças."""
    img = Image.new("RGBA", (W, H))
    parede_salao(img, 840, cor=(250, 236, 208))
    piso_xadrez(img, 840)
    for x in (240, 960, 1680):
        janelao_noite(img, x - 130, x + 130, 150, 660)
        cortina(img, x - 190, x - 80, 130, 720)
        cortina(img, x + 190, x + 80, 130, 720)
    lustre(img, 600, 70, 0.8)
    lustre(img, 1320, 70, 0.8)
    return img


def fundo_jardim():
    """Cena 4: o jardim da mansão à noite, com chafariz, cerca viva e postes."""
    img = Image.new("RGBA", (W, H))
    ceu_noite(img)
    lua(img, 300, 160, 80)
    mansao(img, -260, 420, 380, 800, cor=(224, 214, 196))
    cerca_viva(img, 380, W + 20, 600, 860, cor=(30, 92, 66))
    for x in (640, 1500):
        topiaria(img, x, 870, 0.9, cor=(36, 108, 74))
    # gramado e caminho de pedra
    peca(img, lambda d: d.rectangle([-10, 850, W + 10, H + 10], fill=255), (46, 120, 80), ow=6)
    peca(img, lambda d: d.polygon([(-10, 950), (W + 10, 950), (W + 10, H + 10), (-10, H + 10)], fill=255), (190, 182, 170), ow=6)
    d = ImageDraw.Draw(img)
    for x in range(-60, W, 170):
        d.line([(x, H), (x + 60, 950)], fill=(160, 152, 142), width=4)
    # chafariz
    cx = 1070
    peca(img, lambda m: m.ellipse([cx - 220, 820, cx + 220, 930], fill=255), (214, 208, 200), ow=7)
    peca(img, lambda m: m.ellipse([cx - 190, 830, cx + 190, 900], fill=255), (110, 190, 230), ow=5)
    peca(img, lambda m: m.rectangle([cx - 18, 680, cx + 18, 870], fill=255), (214, 208, 200), ow=6)
    peca(img, lambda m: m.ellipse([cx - 90, 650, cx + 90, 700], fill=255), (214, 208, 200), ow=6)
    poste(img, 520, 900)
    poste(img, 1780, 900)
    return img


FONTE_X = 1070


def agua_fonte(img, t, cx=FONTE_X):
    """A água do chafariz se mexendo: dois jatos em arco, gotas correndo, o borbulho no alto e as ondinhas na bacia."""
    d = ImageDraw.Draw(img)

    def pt(sx, u):
        return cx + sx * (16 + 156 * u), 648 - 250 * u + 464 * u * u
    for sx in (-1, 1):
        d.line([pt(sx, k / 24) for k in range(25)], fill=(150, 210, 240), width=7, joint="curve")
        for k in range(8):
            u = (k / 8 + t * 0.9) % 1
            x, y = pt(sx, u)
            r = 9 - 3 * u
            d.ellipse([x - r, y - r, x + r, y + r], fill=(232, 248, 255))
        for k in range(2):  # ondinhas onde o jato cai
            q = (t * 1.4 + k * 0.5) % 1
            x, y = pt(sx, 1)
            d.arc([x - 14 - 46 * q, y - 2 - 10 * q, x + 14 + 46 * q, y + 10 + 10 * q], 0, 360, fill=(226, 246, 255), width=max(1, int(5 * (1 - q))))
    h = 20 + 9 * math.sin(t * 11)
    d.chord([cx - 26, 652 - h, cx + 26, 652 + h * 0.5], 180, 360, fill=(226, 246, 255), outline=INK, width=4)


def grade_dourada(x0, x1, base, alt=150):
    """Corrimão de ferro dourado, de grade trabalhada (camada para pôr na frente de quem está no patamar)."""
    L = Image.new("RGBA", (W, H))
    d = ImageDraw.Draw(L)

    def traco(f):
        f(INK, 11)
        f(OURO, 5)
    topo = base - alt
    passo = (x1 - x0) / max(1, round((x1 - x0) / 132))
    k = 0
    while x0 + k * passo < x1 - 1:
        xa, xb = x0 + k * passo, x0 + (k + 1) * passo
        xm, q = (xa + xb) / 2, passo / 2 - 10
        traco(lambda c, w: d.arc([xa + 6, topo + 14, xa + 6 + q, topo + 14 + q], 180, 90, fill=c, width=w))          # voluta de cima, esquerda
        traco(lambda c, w: d.arc([xb - 6 - q, topo + 14, xb - 6, topo + 14 + q], 90, 0, fill=c, width=w))             # voluta de cima, direita
        traco(lambda c, w: d.arc([xa + 6, base - 20 - q, xa + 6 + q, base - 20], 270, 180, fill=c, width=w))          # voluta de baixo, esquerda
        traco(lambda c, w: d.arc([xb - 6 - q, base - 20 - q, xb - 6, base - 20], 0, 270, fill=c, width=w))            # voluta de baixo, direita
        traco(lambda c, w: d.line([(xm, topo + 12), (xm, base - 14)], fill=c, width=w))
        traco(lambda c, w: d.polygon([(xm, topo + alt / 2 - 22), (xm + 16, topo + alt / 2), (xm, topo + alt / 2 + 22), (xm - 16, topo + alt / 2)], outline=c, width=w))
        k += 1
    for c, w in ((INK, 16), (OURO, 8)):
        d.line([(x0, base - 14), (x1 + 20, base - 14)], fill=c, width=w)
    for c, w in ((INK, 24), (OURO, 13)):
        d.line([(x0, topo), (x1 + 20, topo)], fill=c, width=w)
    k = 0
    while x0 + k * passo < x1 + 1:
        x = x0 + k * passo
        for c, w in ((INK, 17), (OURO, 9)):
            d.line([(x, topo), (x, base)], fill=c, width=w)
        k += 1
    peca(L, lambda m: m.ellipse([x0 - 24, topo - 44, x0 + 24, topo + 4], fill=255), OURO, ow=5)
    return L


def fundo_heliponto():
    """O heliponto no telhado da mansão, de noite (a fala do helicóptero)."""
    img = Image.new("RGBA", (W, H))
    ceu_noite(img)
    lua(img, 1620, 180, 90)
    cerca_viva(img, -20, W + 20, 700, 900, cor=(20, 64, 52))
    peca(img, lambda d: d.rectangle([-10, 840, W + 10, H + 10], fill=255), (226, 216, 200), ow=7)   # a laje do telhado
    peca(img, lambda d: d.rectangle([-10, 812, W + 10, 846], fill=255), (250, 246, 236), ow=6)
    peca(img, lambda d: d.ellipse([430, 900, 1490, 1060], fill=255), (90, 94, 110), ow=7)             # o heliponto
    peca(img, lambda d: d.ellipse([480, 914, 1440, 1046], fill=255), (90, 94, 110), ow=7)
    ImageDraw.Draw(img).ellipse([480, 914, 1440, 1046], outline=OURO, width=10)
    ImageDraw.Draw(img).text((960, 982), "R", font=ImageFont.truetype(FB, 96), fill=OURO, anchor="mm")
    for x in (520, 1400):  # luzinhas
        peca(img, lambda d, x=x: d.ellipse([x - 12, 968, x + 12, 992], fill=255), (255, 90, 80), ow=4)
    return img


def helicoptero(img, t, cx=940, base=900):
    """O helicóptero dourado do Richard, pairando em cima do heliponto, com a hélice girando."""
    base = base + 8 * math.sin(t * 3.2)
    Y = lambda v: base + v  # noqa: E731
    d = ImageDraw.Draw(img)
    for sx in (-110, 60):  # pés e esquis
        d.line([(cx + sx, Y(-70)), (cx + sx - 14, Y(-14))], fill=INK, width=12)
    d.line([(cx - 190, Y(-14)), (cx + 150, Y(-14))], fill=INK, width=16)
    d.line([(cx - 190, Y(-14)), (cx + 150, Y(-14))], fill=(200, 204, 216), width=7)
    # cauda
    peca(img, lambda m: m.polygon([(cx - 150, Y(-210)), (cx - 560, Y(-232)), (cx - 560, Y(-200)), (cx - 150, Y(-120))], fill=255), OURO)
    peca(img, lambda m: m.polygon([(cx - 560, Y(-200)), (cx - 500, Y(-210)), (cx - 560, Y(-330)), (cx - 600, Y(-330))], fill=255), VINHO)
    # corpo e vidro
    peca(img, lambda m: m.ellipse([cx - 230, Y(-270), cx + 190, Y(-50)], fill=255), OURO)
    peca(img, lambda m: m.chord([cx - 30, Y(-254), cx + 174, Y(-70)], 250, 60, fill=255), (150, 206, 240), ow=5)
    d = ImageDraw.Draw(img)
    d.line([(cx + 60, Y(-230)), (cx + 110, Y(-190))], fill=(255, 255, 255), width=8)
    d.arc([cx - 226, Y(-266), cx + 186, Y(-54)], 20, 160, fill=OURO_CLARO, width=8)
    peca(img, lambda m: m.ellipse([cx - 150, Y(-200), cx - 70, Y(-120)], fill=255), VINHO, ow=5)
    ImageDraw.Draw(img).text((cx - 110, Y(-160)), "R", font=ImageFont.truetype(FB, 54), fill=OURO, anchor="mm")
    # mastro e hélice (um disco borrado e a pá passando)
    peca(img, lambda m: m.rectangle([cx - 34, Y(-312), cx - 6, Y(-262)], fill=255), (70, 74, 90), ow=5)
    L = Image.new("RGBA", img.size)
    dl = ImageDraw.Draw(L)
    dl.ellipse([cx - 20 - 470, Y(-336), cx - 20 + 470, Y(-300)], fill=(230, 236, 246, 110))
    img.alpha_composite(L)
    d = ImageDraw.Draw(img)
    pa = 470 * math.cos(t * 31)
    d.line([(cx - 20 - pa, Y(-318) - 5 * math.sin(t * 31)), (cx - 20 + pa, Y(-318) + 5 * math.sin(t * 31))], fill=INK, width=12)
    d.ellipse([cx - 36, Y(-332), cx - 4, Y(-304)], fill=(70, 74, 90), outline=INK, width=5)
    # hélice da cauda e luz piscando
    a = t * 40
    d.line([(cx - 580 - 44 * math.cos(a), Y(-300) - 44 * math.sin(a)), (cx - 580 + 44 * math.cos(a), Y(-300) + 44 * math.sin(a))], fill=INK, width=9)
    if int(t * 3) % 2 == 0:
        d.ellipse([cx - 22, Y(-60), cx + 6, Y(-32)], fill=(255, 70, 60), outline=INK, width=4)


CORES_CARROS = ((214, 40, 50), (250, 204, 50), (40, 90, 200), (250, 250, 250), (30, 30, 36), (240, 120, 40))
CARROS_X = [395 + k * 226 for k in range(6)]
CARRO_BASE, CARRO_S = 800, 0.84


def fundo_garagem():
    """Cena 4 (garagem): a porta levantada e os seis carros de luxo em fila, brilhando."""
    img = Image.new("RGBA", (W, H))
    ceu_noite(img, 400)
    peca(img, lambda d: d.rectangle([-10, 150, W + 10, 860], fill=255), (226, 216, 200), ow=7)
    peca(img, lambda d: d.rectangle([250, 250, 1670, 860], fill=255), (60, 62, 76), ow=7)  # o vão da garagem
    d = ImageDraw.Draw(img)
    for x in range(250, 1670, 118):
        d.line([(x, 250), (x, 860)], fill=(72, 74, 90), width=5)
    for x in range(420, 1600, 290):  # luminárias
        d.rounded_rectangle([x, 300, x + 150, 322], 8, fill=(255, 250, 220), outline=INK, width=4)
    peca(img, lambda m: m.rectangle([240, 190, 1680, 262], fill=255), (190, 192, 204), ow=6)  # a porta enrolada em cima
    d = ImageDraw.Draw(img)
    for y in (208, 226, 244):
        d.line([(244, y), (1676, y)], fill=(150, 152, 166), width=4)
    peca(img, lambda m: m.rounded_rectangle([760, 96, 1160, 176], 20, fill=255), OURO, ow=6)
    ImageDraw.Draw(img).text((960, 136), "GARAGEM DO RICHARD", font=ImageFont.truetype(FB, 30), fill=VINHO, anchor="mm")
    # piso
    peca(img, lambda m: m.rectangle([-10, 800, W + 10, H + 10], fill=255), (170, 172, 184), ow=7)
    d = ImageDraw.Draw(img)
    for x in range(-200, W + 200, 220):
        d.line([(x, H), (x + 140 if x < 960 else x - 140, 800)], fill=(150, 152, 166), width=4)
    for cx, cor in zip(CARROS_X, CORES_CARROS):
        d.ellipse([cx - 120, CARRO_BASE - 16, cx + 120, CARRO_BASE + 22], fill=(120, 122, 136))
        carro_frente(img, cx, CARRO_BASE, cor, CARRO_S)
    d = ImageDraw.Draw(img)
    rng = random.Random(7)
    for cx in CARROS_X:  # brilhinhos
        x, y = cx + rng.randint(-80, 80), CARRO_BASE - rng.randint(150, 190)
        d.polygon([(x, y - 22), (x + 6, y - 6), (x + 22, y), (x + 6, y + 6), (x, y + 22), (x - 6, y + 6), (x - 22, y), (x - 6, y - 6)], fill=(255, 255, 255))
    return img


MESA_TOPO = 760


def mesa_bufe(img):
    """A mesa do bufê, na frente dos personagens: caviar, escargô e espuma de pepino, com plaquinhas."""
    peca(img, lambda d: d.polygon([(40, MESA_TOPO), (W - 40, MESA_TOPO), (W + 10, MESA_TOPO + 90), (-10, MESA_TOPO + 90)], fill=255), (252, 250, 244), ow=7)
    peca(img, lambda d: d.rectangle([-10, MESA_TOPO + 90, W + 10, H + 10], fill=255), (244, 240, 230), ow=7)
    d = ImageDraw.Draw(img)
    for x in range(60, W, 150):
        d.line([(x, MESA_TOPO + 100), (x - 12, H)], fill=(220, 214, 200), width=5)
    for x in range(0, W, 240):
        d.arc([x, MESA_TOPO + 60, x + 240, MESA_TOPO + 180], 0, 180, fill=OURO, width=7)
    f = ImageFont.truetype(FB, 24)

    def placa(x, txt):
        mw = f.getlength(txt) / 2 + 22
        peca(img, lambda m: m.rounded_rectangle([x - mw, MESA_TOPO + 24, x + mw, MESA_TOPO + 70], 8, fill=255), (255, 250, 220), ow=4)
        ImageDraw.Draw(img).text((x, MESA_TOPO + 47), txt, font=f, fill=INK, anchor="mm")
    # caviar numa taça de prata
    x = 480
    peca(img, lambda m: m.polygon([(x - 26, MESA_TOPO + 10), (x + 26, MESA_TOPO + 10), (x + 10, MESA_TOPO - 34), (x - 10, MESA_TOPO - 34)], fill=255), (200, 204, 216), ow=5)
    peca(img, lambda m: m.chord([x - 96, MESA_TOPO - 116, x + 96, MESA_TOPO - 6], 0, 180, fill=255), (200, 204, 216), ow=5)
    peca(img, lambda m: m.ellipse([x - 90, MESA_TOPO - 84, x + 90, MESA_TOPO - 40], fill=255), (26, 26, 32), ow=4)
    d = ImageDraw.Draw(img)
    rng = random.Random(2)
    for _ in range(40):
        a, b = rng.randint(-74, 74), rng.randint(-76, -50)
        d.ellipse([x + a - 5, MESA_TOPO + b - 5, x + a + 5, MESA_TOPO + b + 5], fill=(60, 60, 72))
    placa(x, "CAVIAR")
    # escargôs num prato
    x = 1000
    peca(img, lambda m: m.ellipse([x - 150, MESA_TOPO - 46, x + 150, MESA_TOPO + 14], fill=255), (252, 252, 250), ow=5)
    for k in (-90, -30, 30, 90):
        concha(img, lambda v: x + v, lambda v: MESA_TOPO + v, 1.0, x=k, y=-22)
    placa(x, "ESCARGOT")
    # espuma de pepino em tacinhas
    x = 1500
    for k in (-80, 0, 80):
        xx = x + k
        peca(img, lambda m, xx=xx: m.polygon([(xx - 30, MESA_TOPO - 90), (xx + 30, MESA_TOPO - 90), (xx + 16, MESA_TOPO - 6), (xx - 16, MESA_TOPO - 6)], fill=255), (236, 244, 250), ow=4)

        def esp(m, xx=xx):
            for a, r in ((-18, 20), (0, 26), (18, 20)):
                m.ellipse([xx + a - r, MESA_TOPO - 112 - r, xx + a + r, MESA_TOPO - 112 + r], fill=255)
        peca(img, esp, (150, 220, 130), ow=4)
    placa(x, "ESPUMA DE PEPINO")
    # castiçais nas pontas
    for x in (150, 1790):
        peca(img, lambda m, x=x: m.rectangle([x - 8, MESA_TOPO - 150, x + 8, MESA_TOPO], fill=255), OURO, ow=5)
        peca(img, lambda m, x=x: m.ellipse([x - 40, MESA_TOPO - 16, x + 40, MESA_TOPO + 12], fill=255), OURO, ow=5)
        peca(img, lambda m, x=x: m.rectangle([x - 10, MESA_TOPO - 230, x + 10, MESA_TOPO - 150], fill=255), (252, 250, 240), ow=4)
        peca(img, lambda m, x=x: m.ellipse([x - 13, MESA_TOPO - 276, x + 13, MESA_TOPO - 232], fill=255), (255, 190, 70), ow=4)


def fundo_bufe():
    """Cena 5: a parede do salão atrás do bufê (a mesa entra por cima dos personagens)."""
    img = Image.new("RGBA", (W, H))
    parede_salao(img, H, cor=(250, 236, 208))
    for x in (300, 1620):
        janelao_noite(img, x - 130, x + 130, 150, 700)
        cortina(img, x - 190, x - 80, 130, 760)
        cortina(img, x + 190, x + 80, 130, 760)
    lustre(img, 960, 60, 0.9)
    return img


def fundo_varanda():
    """Cena 6: a Dona na varanda, de noite, olhando o jardim escuro."""
    img = Image.new("RGBA", (W, H))
    ceu_noite(img)
    lua(img, 1560, 190, 100)
    cerca_viva(img, -20, W + 20, 640, 900, cor=(20, 64, 52))
    for x in (260, 900, 1700):
        topiaria(img, x, 900, 1.0, cor=(24, 76, 58))
    # balaustrada da varanda
    for x in range(30, W, 110):
        peca(img, lambda m, x=x: m.rounded_rectangle([x - 16, 860, x + 16, H + 10], 14, fill=255), (232, 222, 206), ow=5)
    peca(img, lambda m: m.rounded_rectangle([-20, 826, W + 20, 872], 18, fill=255), (250, 244, 232), ow=7)
    return img


def fundo_jardim_escuro():
    """Cena 6 (pelo binóculo): o fundo do jardim, escuro, com o carro de porta-malas aberto."""
    img = Image.new("RGBA", (W, H))
    ceu_noite(img)
    cerca_viva(img, -20, W + 20, 420, 800, cor=(18, 58, 48))
    for x in (200, 1750):
        topiaria(img, x, 820, 1.2, cor=(22, 70, 54))
    peca(img, lambda d: d.rectangle([-10, 790, W + 10, H + 10], fill=255), (30, 86, 62), ow=6)
    # o carro, de traseira, com o porta-malas levantado
    cx, base = 1340, 900
    for sx in (-1, 1):
        peca(img, lambda m, sx=sx: m.rounded_rectangle([cx + sx * 190 - 40, base - 90, cx + sx * 190 + 40, base], 16, fill=255), (22, 22, 26), ow=5)
    peca(img, lambda m: m.rounded_rectangle([cx - 250, base - 260, cx + 250, base - 40], 50, fill=255), (232, 232, 238))
    peca(img, lambda m: m.rounded_rectangle([cx - 200, base - 240, cx + 200, base - 90], 30, fill=255), (30, 30, 40), ow=5)  # porta-malas aberto (escuro)
    peca(img, lambda m: m.polygon([(cx - 210, base - 250), (cx + 210, base - 250), (cx + 170, base - 470), (cx - 170, base - 470)], fill=255), (214, 214, 224))  # a tampa levantada
    peca(img, lambda m: m.polygon([(cx - 150, base - 290), (cx + 150, base - 290), (cx + 126, base - 430), (cx - 126, base - 430)], fill=255), (110, 150, 190), ow=4)
    d = ImageDraw.Draw(img)
    for sx in (-1, 1):
        d.rounded_rectangle([cx + sx * 215 - 24, base - 200, cx + sx * 215 + 24, base - 130], 10, fill=(214, 40, 50), outline=INK, width=5)
    return img


def mascara_binoculo():
    """Preto em volta de dois círculos juntos (a vista do binóculo), sem risco no meio: a borda só contorna por fora."""
    r = 470
    L = Image.new("RGBA", (W, H), (8, 8, 14, 255))
    d = ImageDraw.Draw(L)
    for cx in (960 - 330, 960 + 330):
        d.ellipse([cx - r - 12, 540 - r - 12, cx + r + 12, 540 + r + 12], fill=(60, 64, 80, 255))
    m = Image.new("L", (W, H), 255)
    d = ImageDraw.Draw(m)
    for cx in (960 - 330, 960 + 330):
        d.ellipse([cx - r, 540 - r, cx + r, 540 + r], fill=0)
    L.putalpha(m)
    return L


# ======================= prints de aprovação =======================

def _poe(img, lista, chao=CHAO, s=0.7):
    for x, f in lista:
        gp.pessoa(img, x, chao, s, dict(f))


def folha_novos():
    """Os três personagens novos e o Richard de gala, lado a lado, com o nome embaixo."""
    img = Image.new("RGBA", (W, H), (250, 240, 214, 255))
    d = ImageDraw.Draw(img)
    f = ImageFont.truetype(FB, 44)
    d.text((960, 70), "EP. 4: QUEM É NOVO NA FESTA", font=ImageFont.truetype(FB, 56), fill=INK, anchor="mm")
    for x, fch, nome, s in ((300, RICHARD_GALA, "RICHARD (de gala)", 1.0), (760, PRISCILA, "PRISCILA", 1.0),
                            (1200, ENZO, "ENZO", 0.9), (1620, VALENTINA, "VALENTINA", 0.9)):
        gp.pessoa(img, x, 920, 1.05 * s, dict(fch))
        ImageDraw.Draw(img).text((x, 1000), nome, font=f, fill=INK, anchor="mm")
    return img


def folha_gala():
    """A turma toda de gala, lado a lado, com o nome embaixo."""
    img = Image.new("RGBA", (W, H), (250, 240, 214, 255))
    ImageDraw.Draw(img).text((960, 70), "EP. 4: A TURMA DE GALA", font=ImageFont.truetype(FB, 56), fill=INK, anchor="mm")
    f = ImageFont.truetype(FB, 34)
    turma = (("TITO", TITO_GALA), ("MARI", MARI_GALA), ("LÉO", LEO_GALA), ("BIA", BIA_GALA), ("LEILA", LEILA_GALA),
             ("KAIQUE", KAIQUE_GALA), ("PADRE JUCA", PADRE_GALA), ("SEU BENÉ", BENE_GALA), ("D. ZULEIDE", ZULEIDE_GALA))
    for k, (nome, fch) in enumerate(turma):
        x = 130 + k * 207
        gp.pessoa(img, x, 900, 0.78, dict(fch))
        ImageDraw.Draw(img).text((x, 970), nome, font=f, fill=INK, anchor="mm")
    return img


def prints():
    os.makedirs(PRINTS, exist_ok=True)

    def salva(img, nome):
        ep.acabamento(img).convert("RGB").save(os.path.join(PRINTS, nome))
        print("ok", nome)

    salva(folha_novos(), "00-personagens-novos.png")
    img = fundo_portao()
    _poe(img, [(560, ep.dona()), (860, TITO_GALA), (1130, MARI_GALA), (1400, LEO_GALA), (1640, BIA_GALA)], s=0.68)
    salva(img, "01-portao.png")
    img = fundo_salao()
    _poe(img, [(150, BIA_GALA), (390, LEO_GALA), (630, ep.dona()), (860, LEILA_GALA)], s=0.64)
    gp.pessoa(img, 1580, PATAMAR, 0.58, dict(RICHARD_GALA))
    salva(img, "02-salao-escada.png")
    img = fundo_patamar()
    _poe(img, [(520, RICHARD_GALA), (900, PRISCILA)], s=0.74)
    _poe(img, [(1270, ENZO), (1560, VALENTINA)], s=0.66)
    salva(img, "03-familia.png")
    img = fundo_brinde()
    _poe(img, [(330, com_taca(KAIQUE_GALA)), (760, com_taca(PADRE_GALA)), (1180, com_taca(BENE_GALA)), (1580, com_taca(ZULEIDE_GALA))], s=0.72)
    salva(img, "04-brinde.png")
    img = fundo_jardim()
    _poe(img, [(330, ep.dona()), (640, RICHARD_GALA), (1330, KAIQUE_GALA), (1560, LEO_GALA), (1780, BIA_GALA)], s=0.68)
    salva(img, "05-jardim.png")
    img = fundo_garagem()
    _poe(img, [(130, LEO_GALA), (330, BIA_GALA), (1790, RICHARD_GALA)], chao=1072, s=0.55)
    salva(img, "06-garagem.png")
    img = fundo_bufe()
    _poe(img, [(480, LEILA_GALA), (1000, LEO_GALA), (1500, dict(TITO_GALA, pose=("cintura", "acena"), objeto=concha))], chao=CHAO - 30, s=0.84)
    mesa_bufe(img)
    salva(img, "07-bufe.png")
    img = fundo_varanda()
    gp.pessoa(img, 760, CHAO + 330, 1.2, dict(ep.dona(("camera", "camera"), binoculo_rosto)))
    salva(img, "08-dona-binoculo.png")
    img = fundo_jardim_escuro()
    gp.pessoa(img, 820, 960, 0.8, dict(CLARA_LUVAS, pose=("segura", "segura"), olhar=1, objeto=saco_preto))
    img = ep.acabamento(img)
    img.alpha_composite(mascara_binoculo())
    img.convert("RGB").save(os.path.join(PRINTS, "09-pelo-binoculo.png"))
    print("ok 09-pelo-binoculo.png")


if __name__ == "__main__":
    prints()
