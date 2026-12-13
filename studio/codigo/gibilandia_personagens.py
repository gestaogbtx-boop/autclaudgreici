"""Personagens de Gibilândia City desenhados em código, no traço da referência da dona:
contorno preto uniforme, cores chapadas, cabeça grande, corpo inteiro, mãos de luvinha.

Cada pessoa é desenhada por `pessoa(img, cx, chao, s, ficha)`, com os pés em (cx, chao)
e altura de cerca de 690*s pixels.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFilter  # noqa: E402

INK = (22, 22, 26)
OW = 6  # espessura do contorno


def peca(img, desenha, cor, ow=OW):
    """Desenha uma forma (máscara) com contorno preto por fora e preenchimento chapado."""
    m = Image.new("L", img.size)
    desenha(ImageDraw.Draw(m))
    bb = m.getbbox()
    if not bb:
        return
    x0, y0 = max(0, bb[0] - ow - 2), max(0, bb[1] - ow - 2)
    x1, y1 = min(img.width, bb[2] + ow + 2), min(img.height, bb[3] + ow + 2)
    mc = m.crop((x0, y0, x1, y1))
    if ow:
        img.paste(Image.new("RGBA", mc.size, INK + (255,)), (x0, y0), mc.filter(ImageFilter.MaxFilter(2 * ow + 1)))
    img.paste(Image.new("RGBA", mc.size, tuple(cor[:3]) + (255,)), (x0, y0), mc)


def membro(img, pts, larg, cor):
    """Braço ou perna: linha grossa arredondada com contorno."""
    def f(d):
        d.line(pts, fill=255, width=int(larg), joint="curve")
        for p in pts:
            d.ellipse([p[0] - larg / 2, p[1] - larg / 2, p[0] + larg / 2, p[1] + larg / 2], fill=255)
    peca(img, f, cor)


def luvinha(img, cx, cy, ang, s, pele, dedao=1):
    """Mão de luvinha: dedos juntos numa forma só, polegar separado, sem punho."""
    k = 300
    lay = Image.new("L", (k, k))
    d = ImageDraw.Draw(lay)
    c = k / 2
    d.rounded_rectangle([c - 26 * s, c - 52 * s, c + 26 * s, c + 22 * s], int(24 * s), fill=255)
    tx = c + dedao * 27 * s
    d.ellipse([tx - 13 * s, c - 12 * s, tx + 13 * s, c + 20 * s], fill=255)
    lay = lay.rotate(ang, resample=Image.BICUBIC)

    def f(dd):
        pass
    m = Image.new("L", img.size)
    m.paste(lay, (int(cx - c), int(cy - c)))
    bb = m.getbbox()
    if not bb:
        return
    img.paste(Image.new("RGBA", img.size, INK + (255,)), mask=m.filter(ImageFilter.MaxFilter(2 * OW + 1)))
    img.paste(Image.new("RGBA", img.size, tuple(pele) + (255,)), mask=m)


def rosto(img, cx, cy, s, f):
    """Olhos, sobrancelhas, nariz, boca e bochechas, na cabeça de centro (cx, cy)."""
    d = ImageDraw.Draw(img)
    ex = 38 * s
    ey = cy - 4 * s
    olhar = f.get("olhar", 0)  # desloca a pupila para o lado
    for sx in (-1, 1):
        x = cx + sx * ex
        d.ellipse([x - 16 * s, ey - 19 * s, x + 16 * s, ey + 19 * s], fill=(255, 255, 255), outline=INK, width=max(3, int(4 * s)))
        px = x + olhar * 6 * s
        d.ellipse([px - 9 * s, ey - 9 * s, px + 9 * s, ey + 11 * s], fill=INK)
        d.ellipse([px - 4 * s, ey - 6 * s, px + 1 * s, ey - 1 * s], fill=(255, 255, 255))
        # sobrancelha
        lev = f.get("sobrancelha", 0) if sx == 1 else 0
        d.arc([x - 22 * s, ey - 52 * s - lev, x + 22 * s, ey - 22 * s - lev], 200, 340, fill=f.get("cor_sobr", INK), width=int(7 * s))
    if f.get("bochecha", True):
        for sx in (-1, 1):
            x = cx + sx * 62 * s
            d.ellipse([x - 17 * s, cy + 26 * s, x + 17 * s, cy + 44 * s], fill=(244, 150, 150))
    # nariz
    d.arc([cx - 9 * s, cy + 12 * s, cx + 9 * s, cy + 30 * s], 20, 160, fill=INK, width=int(4 * s))
    boca = f.get("boca", "sorriso")
    if boca == "aberta":
        d.chord([cx - 30 * s, cy + 40 * s, cx + 30 * s, cy + 86 * s], 0, 180, fill=(190, 50, 60), outline=INK, width=int(4 * s))
        d.rectangle([cx - 20 * s, cy + 63 * s, cx + 20 * s, cy + 70 * s], fill=(255, 255, 255))
    elif boca == "o":
        d.ellipse([cx - 12 * s, cy + 52 * s, cx + 12 * s, cy + 78 * s], fill=(190, 50, 60), outline=INK, width=int(4 * s))
    else:
        d.arc([cx - 26 * s, cy + 34 * s, cx + 26 * s, cy + 70 * s], 20, 160, fill=INK, width=int(6 * s))


def cabelo(img, cx, cy, s, tipo, cor):
    """Cabelo desenhado por cima da cabeça (a parte da frente)."""
    rx, ry = 105 * s, 118 * s
    if tipo == "cachos":
        def f(d):
            for a in range(190, 351, 16):
                r = math.radians(a)
                x, y = cx + rx * 0.95 * math.cos(r), cy + ry * 0.9 * math.sin(r)
                d.ellipse([x - 36 * s, y - 36 * s, x + 36 * s, y + 36 * s], fill=255)
            for x in (-55, -18, 20, 58):
                d.ellipse([cx + x * s - 38 * s, cy - ry - 30 * s, cx + x * s + 38 * s, cy - ry + 40 * s], fill=255)
            d.ellipse([cx - rx, cy - ry - 10 * s, cx + rx, cy - 20 * s], fill=255)
        peca(img, f, cor)
    elif tipo == "puff":
        def f(d):
            d.chord([cx - rx - 6 * s, cy - ry - 8 * s, cx + rx + 6 * s, cy + ry * 0.2], 180, 360, fill=255)
            d.ellipse([cx - rx - 6 * s, cy - ry * 0.5, cx - rx + 26 * s, cy + 30 * s], fill=255)
            d.ellipse([cx + rx - 26 * s, cy - ry * 0.5, cx + rx + 6 * s, cy + 30 * s], fill=255)
        peca(img, f, cor)
        d = ImageDraw.Draw(img)
        d.arc([cx - 60 * s, cy - ry + 10 * s, cx + 10 * s, cy - 30 * s], 200, 300, fill=INK, width=int(4 * s))


def cabelo_tras(img, cx, cy, s, tipo, cor):
    """Parte de trás do cabelo, desenhada antes da cabeça."""
    if tipo == "puff":
        peca(img, lambda d: d.ellipse([cx - 82 * s, cy - 250 * s, cx + 82 * s, cy - 100 * s], fill=255), cor)


def pessoa(img, cx, chao, s, f):
    """Desenha um personagem de corpo inteiro. f é a ficha (cores, roupas, pose)."""
    pele = f["pele"]
    roupa = f["camisa"]
    X = lambda x: cx + x * s  # noqa: E731
    Y = lambda y: chao + y * s  # noqa: E731
    hc = (cx + f.get("cabeca_dx", 0) * s, Y(-540))
    # pés e pernas
    for sx in (-1, 1):
        if f.get("baixo") == "saia":
            membro(img, [(X(sx * 30), Y(-150)), (X(sx * 30), Y(-28))], 34 * s, pele)
        peca(img, lambda d, sx=sx: d.ellipse([X(sx * 32 - 38), Y(-32), X(sx * 32 + 38), Y(0)], fill=255), f.get("sapato", INK))
        if f.get("sapato") == (250, 250, 250):
            ImageDraw.Draw(img).line([(X(sx * 32 - 30), Y(-10)), (X(sx * 32 + 30), Y(-10))], fill=(200, 60, 60), width=int(5 * s))
    if f.get("baixo") == "calca":
        for sx in (-1, 1):
            peca(img, lambda d, sx=sx: d.rounded_rectangle([X(sx * 30 - 26), Y(-250), X(sx * 30 + 26), Y(-24)], int(10 * s), fill=255), f["calca"])
    else:
        peca(img, lambda d: d.polygon([(X(-62), Y(-250)), (X(62), Y(-250)), (X(78), Y(-110)), (X(-78), Y(-110))], fill=255), f["calca"])
    cabelo_tras(img, *hc, s, f.get("cabelo"), f.get("cor_cabelo", INK))
    # braços (atrás do corpo quando a pose pede)
    poses = f.get("pose", ("baixo", "baixo"))
    ombro = {-1: (X(-66), Y(-385)), 1: (X(66), Y(-385))}
    maos = []
    for sx, pose in zip((-1, 1), poses):
        o = ombro[sx]
        if pose == "baixo":
            pts = [o, (o[0] + sx * 22 * s, Y(-300)), (o[0] + sx * 18 * s, Y(-225))]
            maos.append((pts[-1][0], pts[-1][1] + 18 * s, 0 if sx < 0 else 0, -sx))
        elif pose == "acena":
            pts = [o, (o[0] + sx * 70 * s, Y(-420)), (o[0] + sx * 80 * s, Y(-520))]
            maos.append((pts[-1][0], pts[-1][1] - 30 * s, -sx * 8, sx))
        elif pose == "cintura":
            pts = [o, (o[0] + sx * 62 * s, Y(-310)), (X(sx * 58), Y(-260))]
            maos.append((pts[-1][0], pts[-1][1], sx * 110, sx))
        elif pose == "segura":
            pts = [o, (o[0] + sx * 18 * s, Y(-300)), (X(sx * 52), Y(-290))]
            maos.append((pts[-1][0], pts[-1][1], -sx * 80, -sx))
        elif pose == "camera":  # as duas mãos no rosto, segurando a câmera
            pts = [o, (o[0] + sx * 50 * s, Y(-400)), (X(sx * 46), Y(-520))]
            maos.append((pts[-1][0], pts[-1][1], -sx * 20, -sx))
        f.setdefault("_bracos", []).append(pts)
    # tronco
    if f.get("tronco") != "nenhum":
        peca(img, lambda d: d.rounded_rectangle([X(-76), Y(-402), X(76), Y(-230)], int(30 * s), fill=255), roupa)
    for desenho in f.get("detalhes_tronco", []):
        desenho(img, X, Y, s)
    # pescoço e cabeça
    peca(img, lambda d: d.rectangle([X(-17), Y(-430), X(17), Y(-396)], fill=255), pele)
    if "cabeca_img" in f:
        f["cabeca_img"](img, hc, s)
    else:
        for sx in (-1, 1):
            peca(img, lambda d, sx=sx: d.ellipse([hc[0] + sx * 103 * s - 17 * s, hc[1] - 24 * s, hc[0] + sx * 103 * s + 17 * s, hc[1] + 24 * s], fill=255), pele)
        peca(img, lambda d: d.ellipse([hc[0] - 105 * s, hc[1] - 118 * s, hc[0] + 105 * s, hc[1] + 118 * s], fill=255), pele)
        rosto(img, hc[0], hc[1], s, f)
        cabelo(img, *hc, s, f.get("cabelo"), f.get("cor_cabelo", INK))
        for desenho in f.get("detalhes_cabeca", []):
            desenho(img, hc, s)
    # braços e mãos por cima do tronco
    for pts in f.pop("_bracos"):
        membro(img, pts, 40 * s, f.get("manga", roupa))
    if "objeto" in f:
        f["objeto"](img, X, Y, s)
    for x, y, ang, dd in maos:
        luvinha(img, x, y, ang, s, pele, dedao=dd)
    for desenho in f.get("detalhes_frente", []):
        desenho(img, X, Y, s)


# ---------------- fichas ----------------

def _camera(img, X, Y, s):
    d = ImageDraw.Draw(img)
    d.line([(X(-40), Y(-400)), (X(0), Y(-330)), (X(40), Y(-400))], fill=INK, width=int(6 * s))
    peca(img, lambda dd: dd.rounded_rectangle([X(-34), Y(-345), X(34), Y(-298)], int(8 * s), fill=255), (60, 60, 70))
    peca(img, lambda dd: dd.ellipse([X(-16), Y(-338), X(16), Y(-306)], fill=255), (140, 190, 220))


def _capuz(img, X, Y, s):
    d = ImageDraw.Draw(img)
    d.line([(X(-14), Y(-398)), (X(-18), Y(-350))], fill=(250, 250, 250), width=int(5 * s))
    d.line([(X(14), Y(-398)), (X(18), Y(-350))], fill=(250, 250, 250), width=int(5 * s))
    d.rounded_rectangle([X(-46), Y(-290), X(46), Y(-252)], int(10 * s), outline=INK, width=int(4 * s))


def _argolas(img, hc, s):
    d = ImageDraw.Draw(img)
    for sx in (-1, 1):
        x = hc[0] + sx * 104 * s
        d.ellipse([x - 12 * s, hc[1] + 18 * s, x + 12 * s, hc[1] + 44 * s], outline=(240, 190, 40), width=int(5 * s))


def _blusa_bia(img, X, Y, s):
    d = ImageDraw.Draw(img)
    for x in (-40, 0, 40):
        for y in (-370, -320, -270):
            d.ellipse([X(x - 6), Y(y - 6), X(x + 6), Y(y + 6)], fill=(255, 255, 255))


LEO = dict(pele=(222, 170, 128), camisa=(214, 52, 52), calca=(70, 100, 160), baixo="calca",
           sapato=(250, 250, 250), cabelo="cachos", cor_cabelo=(112, 70, 40), cor_sobr=(90, 55, 30),
           detalhes_tronco=[_capuz], detalhes_frente=[_camera])
BIA = dict(pele=(150, 98, 70), camisa=(244, 130, 90), calca=(50, 60, 100), baixo="calca",
           sapato=(250, 250, 250), cabelo="puff", cor_cabelo=(40, 28, 24), cor_sobr=(40, 28, 24),
           detalhes_cabeca=[_argolas], detalhes_tronco=[_blusa_bia])


def pipoca(img, cx, chao, s, olhando=1):
    """Pipoca, o gato laranja rajado, sentado."""
    LAR, ESC = (246, 150, 50), (214, 110, 30)
    X = lambda x: cx + olhando * x * s  # noqa: E731
    Y = lambda y: chao + y * s  # noqa: E731
    membro(img, [(X(-50), Y(-20)), (X(-95), Y(-40)), (X(-105), Y(-100))], 22 * s, LAR)  # rabo
    peca(img, lambda d: d.ellipse([min(X(-60), X(60)), Y(-130), max(X(-60), X(60)), Y(0)], fill=255), LAR)
    for sx in (-1, 1):
        peca(img, lambda d, sx=sx: d.polygon([(X(sx * 52), Y(-210)), (X(sx * 30), Y(-270)), (X(sx * 8), Y(-215))], fill=255), LAR)
    peca(img, lambda d: d.ellipse([min(X(-62), X(62)), Y(-260), max(X(-62), X(62)), Y(-140)], fill=255), LAR)
    d = ImageDraw.Draw(img)
    for x in (-18, 0, 18):
        d.line([(X(x), Y(-258)), (X(x), Y(-238))], fill=ESC, width=int(6 * s))
    for y in (-100, -70, -40):
        d.arc([min(X(-58), X(-20)), Y(y - 10), max(X(-58), X(-20)), Y(y + 10)], 300, 60, fill=ESC, width=int(6 * s))
    for sx in (-1, 1):
        x = X(sx * 24)
        d.ellipse([x - 10 * s, Y(-212), x + 10 * s, Y(-190)], fill=INK)
        d.ellipse([x - 4 * s, Y(-208), x + 1 * s, Y(-203)], fill=(255, 255, 255))
    d.polygon([(X(-7), Y(-182)), (X(7), Y(-182)), (X(0), Y(-174))], fill=(240, 110, 120))
    for sx in (-1, 1):
        for k in (-1, 1):
            d.line([(X(sx * 20), Y(-176 + k * 4)), (X(sx * 58), Y(-180 + k * 10))], fill=INK, width=int(3 * s))
    for sx in (-1, 1):
        peca(img, lambda dd, sx=sx: dd.ellipse([min(X(sx * 28 - 20), X(sx * 28 + 20)), Y(-24), max(X(sx * 28 - 20), X(sx * 28 + 20)), Y(4)], fill=255), LAR)
