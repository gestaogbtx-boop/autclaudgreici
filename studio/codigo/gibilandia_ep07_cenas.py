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


def _f(tam):
    return ImageFont.truetype(FB, max(8, int(tam)))


# ---------------- o palco ----------------
SUBTITULO = "TITO SHOW"
LETREIRO_CONTORNO = False  # dona, 18/12: placa de teatro não tem esse contorno em volta


def fundo_palco(placa=True):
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
    # o letreiro de lâmpadas: GIBIZEIRA / TITO SHOW (nome dado pela dona, 18/12/2026)
    if not placa:
        return img
    placa_teatro(img)
    return img


# O letreiro escolhido pela dona (18/12/2026, "opção B"): placa branca de teatro, topo em arco, moldura dourada
# de lâmpadas, 3 estrelas no alto do arco, "TITO SHOW" pequeno e "GIBIZEIRA" grande entre dois fios.
PLACA = (70, 60, 720, 380)
OURO, OURO_ESC, LUZ = (246, 186, 60), (200, 130, 30), (255, 240, 170)
_ARCO = 56


def _estrela(d, cx, cy, r, cor):
    pts = []
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5
        rr = r if k % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(pts, fill=cor)


def placa_teatro(img, box=None):
    x0, y0, x1, y1 = box or PLACA
    cx = (x0 + x1) / 2
    ct = y0 + _ARCO + 10  # onde começa o corpo da placa (abaixo do arco)

    def forma(m, mx):
        m.rounded_rectangle([x0 + mx, ct + mx, x1 - mx, y1 - mx], 30, fill=255)
        m.chord([cx - 150 + mx, y0 + mx, cx + 150 - mx, ct + 2 * _ARCO - mx], 180, 360, fill=255)
    for mx, cor in ((0, INK), (6, OURO), (30, INK), (34, (252, 250, 244))):
        L = Image.new("L", img.size)
        forma(ImageDraw.Draw(L), mx)
        img.paste(cor, (0, 0), L)
    d = ImageDraw.Draw(img)
    for dx, dy, r in ((-36, 6, 12), (0, -2, 16), (36, 6, 12)):  # 3 estrelas pequenas, cabendo dentro do arco
        _estrela(d, cx + dx, ct + 2 + dy, r, INK)
    d.text((cx, ct + 82), SUBTITULO, font=_f(34), fill=(70, 70, 80), anchor="mm")
    d.line([(x0 + 90, ct + 108), (x1 - 90, ct + 108)], fill=(170, 170, 180), width=3)
    d.text((cx + 3, ct + 166), "GIBIZEIRA", font=_f(92), fill=(130, 14, 26), anchor="mm")
    d.text((cx, ct + 162), "GIBIZEIRA", font=_f(92), fill=(214, 30, 44), anchor="mm")
    d.line([(x0 + 90, ct + 222), (x1 - 90, ct + 222)], fill=(170, 170, 180), width=3)


def _pontos_lampadas(box=None):
    x0, y0, x1, y1 = box or PLACA
    cx = (x0 + x1) / 2
    ct = y0 + _ARCO + 10
    pts = [(x, ct + 18) for x in range(x0 + 40, int(cx) - 150, 44)]
    pts += [(cx - 132 * math.cos(a), ct + _ARCO + 4 - (_ARCO + 50) * math.sin(a)) for a in [math.pi * (0.1 + 0.8 * i / 6) for i in range(7)]]
    pts += [(x, ct + 18) for x in range(int(cx) + 170, x1 - 20, 44)]
    pts += [(x1 - 18, y) for y in range(ct + 60, y1 - 20, 44)]
    pts += [(x, y1 - 18) for x in range(x1 - 40, x0 + 20, -44)]
    pts += [(x0 + 18, y) for y in range(y1 - 40, ct + 40, -44)]
    return pts


def lampadas(img, t, rapido=False, box=None):
    """As lâmpadas do letreiro, piscando em volta, em fila (rápido = na vinheta do fim)."""
    d = ImageDraw.Draw(img)
    v = 12 if rapido else 5
    for k, (x, y) in enumerate(_pontos_lampadas(box)):
        acesa = (k + int(t * v)) % 3 != 0
        cor = ((255, 255, 255) if k % 2 else LUZ) if acesa else (190, 150, 90)
        d.ellipse([x - 10, y - 10, x + 10, y + 10], fill=cor, outline=OURO_ESC, width=3)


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
def moto_frente(img, X, Y, s):
    """A frente da moto do Tito com o FAROL PRESO na coluna (dona, 18/12: "a luz do guidão voando").
    Igual a gf.moto_frente; só o farol mudou (os outros episódios continuam com a de lá)."""
    gf._roda(img, X(-270), Y(-70), 72 * s)
    gf._roda(img, X(210), Y(-70), 72 * s)
    peca(img, lambda m: m.chord([X(-350), Y(-150), X(-190), Y(-10)], 180, 360, fill=255), (240, 120, 30), ow=5)  # para-lama
    peca(img, lambda m: m.polygon([(X(-250), Y(-345)), (X(-180), Y(-345)), (X(-140), Y(-110)), (X(-240), Y(-110))], fill=255), (240, 120, 30), ow=6)
    peca(img, lambda m: m.rounded_rectangle([X(-170), Y(-150), X(120), Y(-46)], int(20 * s), fill=255), (240, 120, 30), ow=6)
    peca(img, lambda m: m.rounded_rectangle([X(-90), Y(-300), X(330), Y(-80)], int(70 * s), fill=255), (240, 120, 30), ow=6)
    peca(img, lambda m: m.rounded_rectangle([X(-80), Y(-320), X(240), Y(-280)], int(18 * s), fill=255), (40, 40, 46), ow=5)  # banco
    d = ImageDraw.Draw(img)
    d.ellipse([X(220), Y(-230), X(270), Y(-190)], fill=(230, 50, 50), outline=INK, width=4)  # lanterna
    peca(img, lambda m: m.line([(X(-230), Y(-345)), (X(-60), Y(-305))], fill=255, width=int(14 * s)), (60, 60, 66), ow=4)  # guidão
    # o farol: uma carcaça laranja colada na frente da coluna, com a lente dentro
    peca(img, lambda m: m.rounded_rectangle([X(-268), Y(-340), X(-196), Y(-262)], int(26 * s), fill=255), (240, 120, 30), ow=5)
    peca(img, lambda m: m.ellipse([X(-258), Y(-328), X(-206), Y(-274)], fill=255), (255, 236, 150), ow=4)


def moto_parada(img, x=X_MOTO, chao=CH_PALCO + 6, s=0.9):
    X = lambda v: x + v * s  # noqa: E731
    Y = lambda v: chao + v * s  # noqa: E731
    gf.moto_atras(img, X, Y, s)
    peca(img, lambda m: m.line([(X(-10), Y(-70)), (X(30), Y(0))], fill=255, width=int(10 * s)), (60, 60, 66), ow=3)  # o descanso
    moto_frente(img, X, Y, s)


# ---------------- a plateia ----------------
CH_FRENTE, S_FRENTE = 1074, 0.74  # a primeira fila
CH_TRAS, S_TRAS = 820, 0.56  # a segunda fila
PASSO = 270  # a mesma distância entre as cadeiras nas duas filas
X_DONA, X_LEO, X_BIA, X_RIC = 300, 300 + 2 * PASSO, 300 + 3 * PASSO, 300 + 5 * PASSO
# o espaço entre as cadeiras é o mesmo em todas as fileiras: só diminui junto com a cadeira (quanto mais longe, menor)
def passo(s):
    return PASSO * s / S_FRENTE


X_LEILA, X_VILMA = X_DONA + passo(S_TRAS), X_DONA + 5 * passo(S_TRAS)  # sentadas bem no meio da cadeira de trás


COR_POLTRONA = (190, 30, 46)


def poltrona(img, cx, chao, s, cor=COR_POLTRONA, bracos=True):
    """A poltrona de teatro: o encosto e o assento atrás de quem está sentado; os braços vão na frente
    (bracos=False quando alguém senta nela: aí os braços são desenhados depois da pessoa, com bracos_poltrona)."""
    peca(img, lambda m: m.rounded_rectangle([cx - 130 * s, chao - 470 * s, cx + 130 * s, chao - 150 * s], int(46 * s), fill=255), cor, ow=5)
    peca(img, lambda m: m.rounded_rectangle([cx - 120 * s, chao - 200 * s, cx + 120 * s, chao - 40 * s], int(14 * s), fill=255), (130, 16, 32), ow=5)  # o pé do assento, até o chão
    peca(img, lambda m: m.rounded_rectangle([cx - 150 * s, chao - 240 * s, cx + 150 * s, chao - 170 * s], int(20 * s), fill=255), (150, 20, 36), ow=5)
    if bracos:
        bracos_poltrona(img, cx, chao, s, cor)


def bracos_poltrona(img, cx, chao, s, cor=COR_POLTRONA):
    """Os dois braços da poltrona, dos lados de quem está sentado (ficam NA FRENTE da pessoa: ela fica dentro da cadeira)."""
    for lado in (-1, 1):
        x0, x1 = sorted((cx + lado * 118 * s, cx + lado * 160 * s))
        peca(img, lambda m, x0=x0, x1=x1: m.rounded_rectangle([x0, chao - 270 * s, x1, chao - 30 * s], int(16 * s), fill=255), cor, ow=5)


def _cabecinha(img, cx, cy, s, rnd, roupa_fixa=None):
    """Gente lá do fundo da plateia: só a cabeça e os ombros, sem rosto (fica pequenininho e escuro)."""
    pele = rnd.choice(((232, 180, 140), (150, 98, 70), (120, 80, 56), (240, 200, 170), (200, 140, 100)))
    roupa = rnd.choice(((80, 120, 200), (230, 120, 60), (90, 170, 110), (200, 80, 140), (250, 210, 80), (130, 100, 200)))
    roupa = roupa_fixa or roupa  # a mesma cor da blusa no ombro e no tronco
    cab = rnd.choice(((40, 28, 24), (112, 70, 40), (250, 220, 110), (190, 190, 196), (200, 80, 40)))
    peca(img, lambda m: m.rounded_rectangle([cx - 52 * s, cy + 30 * s, cx + 52 * s, cy + 110 * s], int(30 * s), fill=255), roupa, ow=4)
    peca(img, lambda m: m.ellipse([cx - 40 * s, cy - 40 * s, cx + 40 * s, cy + 40 * s], fill=255), pele, ow=4)
    peca(img, lambda m: m.chord([cx - 42 * s, cy - 44 * s, cx + 42 * s, cy + 30 * s], 180, 360, fill=255), cab, ow=4)


def _pessoinha_sentada(img, cx, ch, s, rnd):
    """Gente do fundo, sentada na poltrona: cabeça e tronco, colo e as duas pernas descendo até o chão, com os sapatos."""
    calca = rnd.choice(((50, 60, 100), (70, 100, 160), (60, 60, 66), (120, 90, 60), (150, 150, 160)))
    sapato = rnd.choice(((250, 250, 250), (40, 30, 30), (120, 70, 40)))
    k = 1.3 * s
    roupa_cor = []
    r2 = random.Random(rnd.random())
    for sx in (-1, 1):  # as pernas (uma peça só, joelho redondo afinando) e os sapatos
        def perna(m, sx=sx):
            m.rounded_rectangle([cx + (sx * 26 - 24) * s, ch - 230 * s, cx + (sx * 26 + 24) * s, ch - 150 * s], int(22 * s), fill=255)
            m.rounded_rectangle([cx + (sx * 24 - 15) * s, ch - 175 * s, cx + (sx * 24 + 15) * s, ch - 24 * s], int(8 * s), fill=255)
        peca(img, perna, calca, ow=4)
        peca(img, lambda m, sx=sx: m.ellipse([cx + (sx * 24 - 24) * s, ch - 30 * s, cx + (sx * 24 + 24) * s, ch], fill=255), sapato, ow=4)
    # o tronco: começa nos ombros da cabecinha e desce até o colo
    estado = rnd.getstate()
    roupa = rnd.choice(((80, 120, 200), (230, 120, 60), (90, 170, 110), (200, 80, 140), (250, 210, 80), (130, 100, 200)))
    rnd.setstate(estado)
    cy = ch - 420 * s
    peca(img, lambda m: m.rounded_rectangle([cx - 52 * k, cy + 40 * k, cx + 52 * k, ch - 205 * s], int(26 * k), fill=255), roupa, ow=4)
    _cabecinha(img, cx, cy, k, rnd, roupa_fixa=roupa)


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
        for k, x in enumerate(range(80 + (60 if fy == 400 else 0) - 400, W + 200, round(passo(fs)))):
            ch = fy + 300 * fs
            poltrona(img, x, ch, fs, bracos=False)  # a mesma poltrona da frente, só menor (está mais longe)
            if rnd.random() < 0.8:  # sentado DENTRO da cadeira, de corpo inteiro (dona, 18/12: "estão sem pernas")
                _pessoinha_sentada(img, x, ch, fs, rnd)
            bracos_poltrona(img, x, ch, fs)
    # a segunda fila (os moradores do meio) e a primeira (bem perto)
    for k in range(-3, 10):
        x = X_DONA + k * passo(S_TRAS)
        poltrona(img, x, CH_TRAS, S_TRAS, bracos=k not in (1, 5))  # 1 e 5: a Leila e a Dona Vilma (braços por cima delas)
    return img


def poltronas_frente(img):
    """Os encostos da primeira fila (desenhados antes dos atores da frente)."""
    for x in (X_DONA + k * PASSO for k in range(-1, 7)):  # fila inteira, sem buracos
        poltrona(img, x, CH_FRENTE, S_FRENTE, bracos=False)


def bracos_frente(img):
    """Os braços da primeira fila (desenhados DEPOIS dos atores da frente, para eles ficarem dentro das cadeiras)."""
    for x in (X_DONA + k * PASSO for k in range(-1, 7)):
        bracos_poltrona(img, x, CH_FRENTE, S_FRENTE)


def bracos_tras(img):
    """Os braços das cadeiras da Leila e da Dona Vilma (por cima delas)."""
    for x in (X_LEILA, X_VILMA):
        bracos_poltrona(img, x, CH_TRAS, S_TRAS)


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
def _capuz_sentado(img, X, Y, s):
    """O moletom do Léo sentado: só as cordinhas do capuz. O bolso da barriga caía em cima dos joelhos (dona, 18/12)."""
    d = ImageDraw.Draw(img)
    d.line([(X(-14), Y(-398)), (X(-18), Y(-350))], fill=(250, 250, 250), width=int(5 * s))
    d.line([(X(14), Y(-398)), (X(18), Y(-350))], fill=(250, 250, 250), width=int(5 * s))


LEO = dict(c6.LEO, detalhes_tronco=[_capuz_sentado if f is gp._capuz else f for f in c6.LEO.get("detalhes_tronco", [])])
BIA = c6.BIA
# joelho de calça (dona, 18/12: "joelhos do Léo, Bia e Richard errados", estavam duas bolas): coxa reta e joelho pouco arredondado
JOELHO = dict(perna_inteira=True)  # dona, 18/12: sem risco dividindo joelho e canela, e nada quadrado
LEO, BIA = dict(LEO, **JOELHO), dict(BIA, **JOELHO)
LEILA = c5.com_decote({k: v for k, v in gp.LEILA.items() if k not in _SEM}, "V")
RICHARD = dict(c6.RICHARD, **JOELHO)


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


# ---------------- a fachada do teatro, à noite (cena da chegada; dona, 18/12/2026) ----------------
CH_RUA = 948  # os pés de quem anda na calçada
PLACA_FORA = (635, 160, 1285, 480)  # a mesma placa do palco, no alto da fachada
MARQ = (560, 420, 1360, 500)  # a marquise com a programação de hoje
PORTA_E, PORTA_D = (600, 545, 820, 905), (1100, 545, 1320, 905)
X_PORTA_E, X_PORTA_D = (PORTA_E[0] + PORTA_E[2]) // 2, (PORTA_D[0] + PORTA_D[2]) // 2
FOLHA = 34  # a largura da folha da porta aberta
_FRENTE_TEATRO = {}


def teatro_frente():
    """A parede do teatro em volta das portas, para desenhar POR CIMA de quem já passou da porta (assim a pessoa some
    para dentro do teatro, atrás do batente). Só o vão aberto fica transparente."""
    if "f" not in _FRENTE_TEATRO:
        img = fundo_teatro()
        m = Image.new("L", (W, H))
        dm = ImageDraw.Draw(m)
        dm.rectangle([530, 150, 1390, 905], fill=255)
        for (a, b, c, e) in (PORTA_E, PORTA_D):
            dm.rectangle([a + 16 + FOLHA, b + 16, c - 16 - FOLHA, e], fill=0)
        img.putalpha(m)
        bb = img.getbbox()
        _FRENTE_TEATRO["f"] = (img.crop(bb), (bb[0], bb[1]))
    return _FRENTE_TEATRO["f"]


def _casas_noite(img, base, rnd, x0, x1):
    """As mesmas casinhas de c5.casas_fundo (mesmo sorteio, mesmo desenho), com as cores da noite e a janela acesa."""
    cores = ((250, 214, 150), (190, 226, 236), (250, 190, 190), (206, 236, 190), (236, 214, 250))
    noite = lambda c: tuple(int(v * 0.55 + a) for v, a in zip(c, (8, 10, 40)))  # noqa: E731
    x = x0
    while x < x1:
        larg, alt = rnd.randint(230, 330), rnd.randint(250, 340)
        cor = cores[rnd.randrange(5)]
        peca(img, lambda m, x=x, larg=larg, alt=alt: m.rectangle([x, base - alt, x + larg, base], fill=255), noite(cor), ow=5)
        peca(img, lambda m, x=x, larg=larg, alt=alt: m.polygon([(x - 16, base - alt), (x + larg + 16, base - alt), (x + larg / 2, base - alt - 110)], fill=255), noite((200, 90, 70)), ow=5)
        d = ImageDraw.Draw(img)
        d.rectangle([x + 40, base - alt + 60, x + 110, base - alt + 150], fill=(255, 214, 120), outline=INK, width=4)  # a janela acesa
        d.line([(x + 75, base - alt + 60), (x + 75, base - alt + 150)], fill=INK, width=3)
        d.rectangle([x + larg - 110, base - 150, x + larg - 50, base], fill=noite((150, 90, 50)), outline=INK, width=4)
        x += larg + rnd.randint(30, 90)


def fundo_teatro():
    img = Image.new("RGBA", (W, H), (20, 22, 58, 255))
    d = ImageDraw.Draw(img)
    for y in range(0, 900, 6):  # o céu da noite, clareando perto do chão
        k = y / 900
        d.rectangle([0, y, W, y + 6], fill=(int(20 + 40 * k), int(22 + 24 * k), int(58 + 40 * k)))
    rnd = random.Random(3)
    for _ in range(90):
        x, y = rnd.randrange(W), rnd.randrange(0, 520)
        r = rnd.choice((2, 2, 3, 4))
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 250, 220))
    peca(img, lambda m: m.ellipse([1640, 70, 1760, 190], fill=255), (255, 244, 200), ow=5)  # a lua
    d = ImageDraw.Draw(img)
    d.ellipse([1666, 90, 1700, 124], fill=(236, 222, 170))
    # as casinhas do bairro dos lados (as mesmas dos outros episódios), de noite: as janelas delas acesas
    _casas_noite(img, 900, random.Random(11), -60, 560)
    _casas_noite(img, 900, random.Random(12), 1370, W + 60)
    # o prédio do teatro: vinho, com colunas, uma cornija e o arco de luz atrás da placa
    peca(img, lambda m: m.rectangle([540, 180, 1380, 905], fill=255), (126, 38, 58), ow=7)
    for x in (560, 1300):  # as colunas dos lados
        peca(img, lambda m, x=x: m.rectangle([x, 200, x + 60, 905], fill=255), (156, 58, 78), ow=5)
    peca(img, lambda m: m.rectangle([520, 160, 1400, 210], fill=255), (92, 26, 44), ow=6)  # a cornija
    placa_teatro(img, PLACA_FORA)
    # o toldo em cima das portas
    peca(img, lambda m: m.rectangle([MARQ[0] - 30, MARQ[3], MARQ[2] + 30, MARQ[3] + 36], fill=255), (60, 24, 40), ow=6)  # o teto da marquise
    # (dona, 18/12: sem o segundo quadro "HOJE"; fica só a placa)
    # a entrada: duas portas de vidro acesas e a bilheteria no meio
    for (a, b, c, e) in (PORTA_E, PORTA_D):  # as portas ABERTAS (dona, 18/12): dá para ver o saguão aceso lá dentro
        peca(img, lambda m, a=a, b=b, c=c, e=e: m.rectangle([a, b, c, e], fill=255), (92, 26, 44), ow=6)
        d = ImageDraw.Draw(img)
        d.rectangle([a + 16, b + 16, c - 16, e], fill=(255, 226, 170), outline=INK, width=4)  # o saguão
        d.rectangle([a + 18, b + 18, c - 18, b + 120], fill=(250, 200, 120))  # a parede do fundo, mais escura em cima
        d.polygon([(a + 60, e), (c - 60, e), (c - 80, e - 70), (a + 80, e - 70)], fill=(200, 30, 44))  # o tapete entrando
        d.ellipse([(a + c) / 2 - 26, b + 40, (a + c) / 2 + 26, b + 92], fill=(255, 246, 210), outline=INK, width=3)  # o lustre
        for lado in (-1, 1):  # as duas folhas da porta, abertas para dentro (estreitas, encostadas no batente)
            x_in = a + 16 if lado < 0 else c - 16
            x_out = x_in - lado * FOLHA
            d.polygon([(x_in, b + 16), (x_out, b + 30), (x_out, e - 10), (x_in, e)], fill=(255, 236, 196), outline=INK, width=4)
            d.line([(x_out + lado * 10, b + 150), (x_out + lado * 10, b + 200)], fill=(200, 150, 60), width=5)  # o puxador
    peca(img, lambda m: m.rounded_rectangle([870, 640, 1050, 905], 20, fill=255), (200, 36, 50), ow=6)  # a bilheteria
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([896, 680, 1024, 780], 14, fill=(255, 230, 170), outline=INK, width=4)
    peca(img, lambda m: m.rounded_rectangle([860, 580, 1060, 624], 12, fill=255), OURO, ow=5)
    ImageDraw.Draw(img).text((960, 602), "BILHETERIA", font=_f(26), fill=INK, anchor="mm")
    # a calçada com o tapete vermelho, e a rua
    d = ImageDraw.Draw(img)
    d.rectangle([0, 900, W, 990], fill=(150, 146, 150), outline=INK, width=5)
    for x in range(0, W, 280):
        d.line([(x, 900), (x - 40, 990)], fill=INK, width=3)
    peca(img, lambda m: m.polygon([(580, 905), (1340, 905), (1380, 990), (540, 990)], fill=255), (200, 30, 44), ow=5)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 990, W, H], fill=(50, 52, 70), outline=INK, width=5)
    for x in range(30, W, 260):
        d.rectangle([x, H - 34, x + 140, H - 24], fill=(255, 220, 90))
    for x in (440, 1480):  # os postes
        peca(img, lambda m, x=x: m.rectangle([x - 9, 560, x + 9, 960], fill=255), (60, 60, 70), ow=4)
        peca(img, lambda m, x=x: m.ellipse([x - 30, 520, x + 30, 580], fill=255), (255, 236, 160), ow=5)
    return img


def marquise_lampadas(img, t):
    """As lâmpadas da marquise e da placa da fachada, correndo em fila."""
    lampadas(img, t, box=PLACA_FORA)
