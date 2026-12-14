"""Cenários e peças dos cartões dos moradores (trailer e episódios). Tudo desenhado em código.

fundo_orlando()  casa do Seu Orlando com o jardim cheio de vasos de planta
fundo_clara()    consultório da Dra. Clara (cadeira de dentista, luminária, pôster, armário)
moto_atras(X, Y, s) / moto_frente(X, Y, s)   moto de entrega do Tito (baú atrás, corpo na frente)
adesivo_microfone()   microfone pequeno em adesivo (borda branca), para o lado do nome do Tito
pipoca_colo(img, X, Y, s)   objeto: o Pipoca no colo (para usar na ficha da Bia)
"""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFilter, ImageFont  # noqa: E402
import gibilandia_personagens as gp  # noqa: E402
from gibilandia_personagens import INK, peca  # noqa: E402
from fonte_local import fonte  # noqa: E402

W, H = 1920, 1080
CHAO = 1000
VERDES = [(70, 160, 80), (50, 130, 70), (100, 180, 90), (40, 110, 60)]
VASOS = [(200, 100, 60), (226, 130, 80), (240, 236, 226), (90, 150, 200), (236, 196, 80), (170, 90, 60)]
FONT = fonte("/usr/share/fonts/opentype/inter/Inter-Black.otf")


# ---------------- plantas e vasos ----------------

def _folha(m, cx, cy, ang, L, larg):
    """Folha pontuda saindo de (cx, cy) na direção ang (graus, 0 = para cima)."""
    a = math.radians(ang)
    ux, uy = math.sin(a), -math.cos(a)
    px, py = -uy, ux
    lado1, lado2 = [], []
    for i in range(13):
        t = i / 12
        w = math.sin(math.pi * t) * larg / 2
        bx, by = cx + ux * L * t, cy + uy * L * t
        lado1.append((bx + px * w, by + py * w))
        lado2.append((bx - px * w, by - py * w))
    m.polygon(lado1 + lado2[::-1], fill=255)


def vaso(img, x, base, s, tipo, cor, rnd):
    """Vaso com planta, apoiado em (x, base). s = escala (1 = vaso de ~100 px)."""
    alt, lt = 90 * s, 100 * s
    topo = base - alt
    # planta (atrás da boca do vaso)
    if tipo == "folhas":
        for k in range(7):
            ang = -70 + k * 23 + rnd.uniform(-8, 8)
            peca(img, lambda m, ang=ang: _folha(m, x, topo + 6 * s, ang, rnd.uniform(110, 150) * s, 46 * s), VERDES[k % 4], ow=4)
    elif tipo == "espada":
        for k in range(5):
            ang = -26 + k * 13
            peca(img, lambda m, ang=ang: _folha(m, x + (k - 2) * 8 * s, topo + 6 * s, ang, rnd.uniform(170, 230) * s, 34 * s), (60, 140, 70) if k % 2 else (90, 170, 80), ow=4)
    elif tipo == "flores":
        peca(img, lambda m: m.ellipse([x - 62 * s, topo - 95 * s, x + 62 * s, topo + 12 * s], fill=255), (70, 150, 75), ow=4)
        cor_f = rnd.choice([(230, 50, 70), (250, 200, 60), (240, 120, 180), (250, 250, 250), (160, 100, 220)])
        for _ in range(6):
            fx, fy = x + rnd.uniform(-44, 44) * s, topo + rnd.uniform(-78, -16) * s
            peca(img, lambda m, fx=fx, fy=fy: m.ellipse([fx - 15 * s, fy - 15 * s, fx + 15 * s, fy + 15 * s], fill=255), cor_f, ow=3)
            ImageDraw.Draw(img).ellipse([fx - 5 * s, fy - 5 * s, fx + 5 * s, fy + 5 * s], fill=(250, 210, 60))
    elif tipo == "cacto":
        peca(img, lambda m: m.rounded_rectangle([x - 26 * s, topo - 130 * s, x + 26 * s, topo + 8 * s], int(26 * s), fill=255), (80, 160, 90), ow=4)
        peca(img, lambda m: m.rounded_rectangle([x + 18 * s, topo - 90 * s, x + 50 * s, topo - 56 * s], int(14 * s), fill=255), (80, 160, 90), ow=4)
        peca(img, lambda m: m.rounded_rectangle([x + 30 * s, topo - 120 * s, x + 54 * s, topo - 60 * s], int(12 * s), fill=255), (80, 160, 90), ow=4)
        d = ImageDraw.Draw(img)
        for yy in range(int(topo - 110 * s), int(topo), int(24 * s)):
            d.line([(x - 6 * s, yy), (x + 6 * s, yy + 6 * s)], fill=(40, 100, 50), width=max(2, int(3 * s)))
        peca(img, lambda m: m.ellipse([x - 12 * s, topo - 146 * s, x + 12 * s, topo - 124 * s], fill=255), (240, 110, 170), ow=3)
    elif tipo == "samambaia":
        for k in range(9):
            ang = -100 + k * 25
            peca(img, lambda m, ang=ang: _folha(m, x, topo + 4 * s, ang, rnd.uniform(90, 130) * s, 30 * s), VERDES[k % 4], ow=3)
    # vaso: boca e corpo
    peca(img, lambda m: m.polygon([(x - lt / 2 + 6 * s, topo + 14 * s), (x + lt / 2 - 6 * s, topo + 14 * s),
                                   (x + lt * 0.36, base), (x - lt * 0.36, base)], fill=255), cor, ow=5)
    peca(img, lambda m: m.rounded_rectangle([x - lt / 2, topo, x + lt / 2, topo + 22 * s], int(6 * s), fill=255), cor, ow=5)


def vaso_pendurado(img, x, y, s, rnd):
    d = ImageDraw.Draw(img)
    for dx in (-36, 0, 36):
        d.line([(x, 0), (x + dx * s, y)], fill=(120, 90, 60), width=4)
    for k in range(8):  # folhas caindo
        ang = 120 + k * 17
        peca(img, lambda m, ang=ang: _folha(m, x + (k - 4) * 6 * s, y + 30 * s, ang, rnd.uniform(110, 170) * s, 30 * s), VERDES[k % 4], ow=3)
    peca(img, lambda m: m.chord([x - 50 * s, y - 20 * s, x + 50 * s, y + 70 * s], 0, 180, fill=255), (226, 130, 80), ow=5)


# ---------------- casa do Seu Orlando ----------------

def fundo_orlando(porta_livre=False):
    """porta_livre: nada na frente da porta verde (o Orlando entra por ela no Ep. 2)."""
    img = Image.new("RGBA", (W, H), (250, 232, 196, 255))
    d = ImageDraw.Draw(img)
    rnd = random.Random(21)
    # tijolinhos aparentes discretos na parede
    for k in range(40):
        bx, by = rnd.randrange(60, W - 120), rnd.randrange(120, 820)
        d.rounded_rectangle([bx, by, bx + 70, by + 26], 6, outline=(226, 200, 160), width=4)
    # beiral do telhado (telhas)
    peca(img, lambda m: m.rectangle([-10, -10, W + 10, 70], fill=255), (196, 84, 56), ow=6)
    for x in range(0, W + 60, 60):
        peca(img, lambda m, x=x: m.chord([x - 32, 40, x + 32, 104], 0, 180, fill=255), (214, 100, 64), ow=5)
    # porta verde
    peca(img, lambda m: m.rectangle([100, 340, 360, CHAO], fill=255), (250, 248, 240), ow=6)
    peca(img, lambda m: m.rectangle([128, 368, 332, CHAO], fill=255), (60, 120, 80), ow=6)
    peca(img, lambda m: m.rounded_rectangle([160, 410, 300, 560], 10, fill=255), (150, 205, 235), ow=5)
    d.ellipse([300, 680, 322, 702], fill=(250, 210, 90), outline=INK, width=3)
    # janela com floreira
    peca(img, lambda m: m.rectangle([820, 230, 1080, 470], fill=255), (250, 248, 240), ow=6)
    peca(img, lambda m: m.rectangle([846, 256, 1054, 444], fill=255), (150, 205, 235), ow=5)
    d.line([(950, 256), (950, 444)], fill=INK, width=5)
    d.line([(846, 350), (1054, 350)], fill=INK, width=5)
    for k, xx in enumerate((870, 950, 1030)):
        vaso(img, xx, 500, 0.55, ["flores", "folhas", "flores"][k], VASOS[k], rnd)
    peca(img, lambda m: m.rectangle([800, 492, 1100, 516], fill=255), (170, 110, 70), ow=5)
    # vasos pendurados
    vaso_pendurado(img, 470, 210, 0.9, rnd)
    vaso_pendurado(img, 1860, 250, 0.9, rnd)
    # canteiro de tijolo ao longo da parede
    x_cant = 400 if porta_livre else -10
    peca(img, lambda m: m.rectangle([x_cant, 930, W + 10, CHAO], fill=255), (190, 90, 60), ow=5)
    for x in range(0, W, 80):
        if x > x_cant:
            d.line([(x, 930), (x, CHAO)], fill=INK, width=3)
    if porta_livre:  # degrau e capacho na frente da porta
        peca(img, lambda m: m.rectangle([90, 975, 370, CHAO], fill=255), (200, 196, 190), ow=5)
        peca(img, lambda m: m.rectangle([150, 985, 310, CHAO - 4], fill=255), (150, 110, 70), ow=3)
    # muitos vasos no chão (os maiores nas pontas, mais baixinhos embaixo da legenda)
    tipos = ["folhas", "flores", "espada", "cacto", "samambaia", "flores", "folhas", "espada"]
    posicoes = [(40, 1.25), (190, 0.95), (400, 1.1), (520, 0.8), (900, 1.0), (1030, 0.8), (1150, 0.9),
                (1290, 0.75), (1420, 0.85), (1560, 0.75), (1700, 0.95), (1860, 1.2)]
    for i, (x, sc) in enumerate(posicoes):
        if porta_livre and x < 400:
            continue
        vaso(img, x, CHAO, sc, tipos[i % len(tipos)], VASOS[i % len(VASOS)], rnd)
    return img


# ---------------- consultório da Dra. Clara ----------------

def _dente(d, cx, cy, s, cor=(255, 255, 255)):
    d.rounded_rectangle([cx - 50 * s, cy - 50 * s, cx + 50 * s, cy + 20 * s], int(30 * s), fill=cor, outline=INK, width=5)
    d.polygon([(cx - 50 * s, cy), (cx - 30 * s, cy + 70 * s), (cx - 8 * s, cy + 18 * s)], fill=cor, outline=INK)
    d.polygon([(cx + 50 * s, cy), (cx + 30 * s, cy + 70 * s), (cx + 8 * s, cy + 18 * s)], fill=cor, outline=INK)
    d.rectangle([cx - 44 * s, cy - 6 * s, cx + 44 * s, cy + 18 * s], fill=cor)
    d.ellipse([cx - 22 * s, cy - 30 * s, cx - 10 * s, cy - 14 * s], fill=INK)
    d.ellipse([cx + 10 * s, cy - 30 * s, cx + 22 * s, cy - 14 * s], fill=INK)
    d.arc([cx - 16 * s, cy - 18 * s, cx + 16 * s, cy + 2 * s], 20, 160, fill=INK, width=4)


def fundo_clara():
    img = Image.new("RGBA", (W, H), (222, 244, 240, 255))
    d = ImageDraw.Draw(img)
    # barrado e piso de ladrilho
    d.rectangle([0, 640, W, CHAO], fill=(186, 226, 220))
    d.line([(0, 640), (W, 640)], fill=INK, width=6)
    for y in range(CHAO, H, 40):
        for x in range(0, W, 80):
            cor = (236, 236, 232) if (x // 80 + y // 40) % 2 else (210, 214, 214)
            d.rectangle([x, y, x + 80, y + 40], fill=cor)
    d.line([(0, CHAO), (W, CHAO)], fill=INK, width=6)
    # janela com persiana
    peca(img, lambda m: m.rectangle([1120, 150, 1440, 400], fill=255), (250, 250, 250), ow=6)
    peca(img, lambda m: m.rectangle([1140, 170, 1420, 380], fill=255), (170, 215, 240), ow=4)
    for y in range(180, 380, 22):
        d.line([(1140, y), (1420, y)], fill=(240, 240, 236), width=10)
    # pôster com o dentinho sorrindo
    peca(img, lambda m: m.rectangle([20, 420, 200, 650], fill=255), (255, 255, 255), ow=6)
    d.rectangle([36, 436, 184, 634], fill=(255, 226, 120))
    _dente(d, 110, 515, 0.85)
    d.text((110, 612), "SORRIA!", font=ImageFont.truetype(FONT, 28), fill=INK, anchor="mm")
    # cadeira de dentista (à esquerda)
    peca(img, lambda m: m.rectangle([200, 820, 250, CHAO - 20], fill=255), (190, 196, 200), ow=5)
    peca(img, lambda m: m.rounded_rectangle([120, 980, 330, CHAO + 6], 10, fill=255), (170, 176, 182), ow=5)
    peca(img, lambda m: m.rounded_rectangle([40, 730, 440, 830], 40, fill=255), (60, 170, 160), ow=6)  # assento
    peca(img, lambda m: m.polygon([(330, 760), (420, 470), (500, 490), (430, 780)], fill=255), (60, 170, 160), ow=6)  # encosto
    peca(img, lambda m: m.rounded_rectangle([410, 420, 520, 480], 26, fill=255), (60, 170, 160), ow=6)  # apoio de cabeça
    peca(img, lambda m: m.rounded_rectangle([0, 760, 120, 860], 30, fill=255), (60, 170, 160), ow=6)  # pés
    # luminária no braço
    peca(img, lambda m: m.line([(140, 0), (140, 170), (300, 250)], fill=255, width=16), (190, 196, 200), ow=5)
    peca(img, lambda m: m.ellipse([250, 210, 380, 300], fill=255), (250, 250, 250), ow=6)
    d.ellipse([280, 236, 350, 280], fill=(255, 236, 150), outline=INK, width=4)
    # armário com bandeja (à direita, embaixo da legenda)
    peca(img, lambda m: m.rounded_rectangle([1480, 830, 1900, CHAO], 10, fill=255), (250, 250, 250), ow=6)
    for x in (1620, 1760):
        d.line([(x, 830), (x, CHAO)], fill=INK, width=5)
    for x in (1550, 1690, 1830):
        d.rounded_rectangle([x - 24, 900, x + 24, 912], 6, fill=(170, 176, 182), outline=INK, width=3)
    peca(img, lambda m: m.rounded_rectangle([1520, 806, 1720, 830], 8, fill=255), (190, 196, 200), ow=5)
    for k, x in enumerate((1560, 1610, 1660)):
        peca(img, lambda m, x=x: m.line([(x - 18, 812), (x + 20, 800)], fill=255, width=6), (150, 156, 162), ow=3)
    peca(img, lambda m: m.rounded_rectangle([1780, 750, 1850, 830], 10, fill=255), (150, 215, 240), ow=5)  # pote de escovinhas
    for x in (1795, 1815, 1835):
        peca(img, lambda m, x=x: m.line([(x, 760), (x + 4, 700)], fill=255, width=8), [(240, 110, 170), (90, 160, 230), (250, 200, 60)][(x // 20) % 3], ow=3)
    return img


# ---------------- moto do Tito ----------------

def moto_atras(img, X, Y, s):
    """Baú de entrega no bagageiro (fica atrás do Tito)."""
    peca(img, lambda m: m.line([(X(200), Y(-300)), (X(380), Y(-300))], fill=255, width=int(14 * s)), (90, 96, 110), ow=4)
    peca(img, lambda m: m.rounded_rectangle([X(230), Y(-500), X(440), Y(-300)], int(14 * s), fill=255), (226, 56, 50), ow=6)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([X(250), Y(-470), X(420), Y(-420)], int(8 * s), fill=(255, 214, 60), outline=INK, width=4)
    d.text((X(335), Y(-445)), "ENTREGAS", font=ImageFont.truetype(FONT, int(24 * s)), fill=INK, anchor="mm")
    for yy, w in ((-385, "TITO"), (-340, "FAST")):
        d.text((X(305), Y(yy)), w, font=ImageFont.truetype(FONT, int(38 * s)), fill=(255, 255, 255), anchor="mm")
    # raio amarelo ao lado do nome, como logo do TITO FAST
    raio = [(406, -408), (378, -360), (396, -360), (374, -314), (424, -372), (404, -372), (424, -408)]
    peca(img, lambda m: m.polygon([(X(x), Y(y)) for x, y in raio], fill=255), (255, 214, 40), ow=4)


def _roda(img, cx, cy, r):
    peca(img, lambda m: m.ellipse([cx - r, cy - r, cx + r, cy + r], fill=255), (40, 40, 46), ow=5)
    peca(img, lambda m: m.ellipse([cx - r * 0.5, cy - r * 0.5, cx + r * 0.5, cy + r * 0.5], fill=255), (200, 204, 210), ow=4)


def moto_frente(img, X, Y, s):
    """Corpo da motoca na frente das pernas do Tito (parado, com os pés no chão)."""
    _roda(img, X(-270), Y(-70), 72 * s)
    _roda(img, X(210), Y(-70), 72 * s)
    peca(img, lambda m: m.chord([X(-350), Y(-150), X(-190), Y(-10)], 180, 360, fill=255), (240, 120, 30), ow=5)  # para-lama
    # coluna da frente até o guidão
    peca(img, lambda m: m.polygon([(X(-250), Y(-345)), (X(-180), Y(-345)), (X(-140), Y(-110)), (X(-240), Y(-110))], fill=255), (240, 120, 30), ow=6)
    # corpo traseiro e assoalho (tapam as pernas)
    peca(img, lambda m: m.rounded_rectangle([X(-170), Y(-150), X(120), Y(-46)], int(20 * s), fill=255), (240, 120, 30), ow=6)
    peca(img, lambda m: m.rounded_rectangle([X(-90), Y(-300), X(330), Y(-80)], int(70 * s), fill=255), (240, 120, 30), ow=6)
    peca(img, lambda m: m.rounded_rectangle([X(-80), Y(-320), X(240), Y(-280)], int(18 * s), fill=255), (40, 40, 46), ow=5)  # banco
    d = ImageDraw.Draw(img)
    d.ellipse([X(220), Y(-230), X(270), Y(-190)], fill=(230, 50, 50), outline=INK, width=4)  # lanterna
    # guidão e farol
    peca(img, lambda m: m.line([(X(-230), Y(-345)), (X(-60), Y(-305))], fill=255, width=int(14 * s)), (60, 60, 66), ow=4)
    peca(img, lambda m: m.ellipse([X(-280), Y(-330), X(-200), Y(-260)], fill=255), (255, 236, 150), ow=5)


# ---------------- adesivo do microfone ----------------

def adesivo_microfone(size=170, angulo=14):
    s = size / 170
    L = Image.new("RGBA", (int(220 * s), int(260 * s)), (0, 0, 0, 0))
    peca(L, lambda m: m.line([(110 * s, 140 * s), (110 * s, 228 * s)], fill=255, width=int(22 * s)), (40, 40, 46), ow=4)
    peca(L, lambda m: m.rounded_rectangle([82 * s, 112 * s, 138 * s, 150 * s], int(10 * s), fill=255), (226, 56, 50), ow=4)
    peca(L, lambda m: m.ellipse([60 * s, 20 * s, 160 * s, 124 * s], fill=255), (180, 186, 194), ow=5)
    d = ImageDraw.Draw(L)
    for k in range(-2, 3):
        d.line([(110 * s + k * 18 * s, 30 * s), (110 * s + k * 18 * s, 114 * s)], fill=(120, 126, 134), width=max(2, int(3 * s)))
        d.line([(66 * s, 72 * s + k * 16 * s), (154 * s, 72 * s + k * 16 * s)], fill=(120, 126, 134), width=max(2, int(3 * s)))
    d.ellipse([60 * s, 20 * s, 160 * s, 124 * s], outline=INK, width=5)
    pad = int(26 * s)
    big = Image.new("RGBA", (L.width + 2 * pad, L.height + 2 * pad), (0, 0, 0, 0))
    big.alpha_composite(L, (pad, pad))
    borda = big.getchannel("A").point(lambda a: 255 if a > 10 else 0).filter(ImageFilter.MaxFilter(2 * int(16 * s) + 1))
    branco = Image.new("RGBA", big.size, (255, 255, 255, 255)); branco.putalpha(borda)
    sombra = Image.new("RGBA", big.size, (0, 0, 0, 0)); sombra.putalpha(borda.point(lambda a: a * 0.35))
    out = Image.new("RGBA", (big.width + 12, big.height + 12), (0, 0, 0, 0))
    out.alpha_composite(sombra.filter(ImageFilter.GaussianBlur(3)), (8, 10))
    out.alpha_composite(branco, (0, 0))
    out.alpha_composite(big, (0, 0))
    return out.rotate(angulo, resample=Image.BICUBIC, expand=True)


# ---------------- o Pipoca no colo ----------------

def pipoca_colo(img, X, Y, s):
    """O Pipoca sentado nos braços, na altura do peito (as luvinhas são desenhadas por cima)."""
    gp.pipoca(img, X(0), Y(-236), s * 0.72, olhando=-1)
