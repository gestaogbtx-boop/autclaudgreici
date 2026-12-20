"""Personagens de Gibilândia City desenhados em código, no traço da referência da dona:
contorno preto uniforme, cores chapadas, cabeça grande, corpo inteiro, mãos de luvinha.

Cada pessoa é desenhada por `pessoa(img, cx, chao, s, ficha)`, com os pés em (cx, chao)
e altura de cerca de 690*s pixels.
"""
import math
from fonte_local import fonte  # noqa: E402
FONT_GP = fonte("/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf")
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont, ImageFilter  # noqa: E402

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
        px = x + olhar * 6 * s
        if f.get("olho") == "fino":  # olho amendoado e estreito (Seu Bené)
            ini, fim = (x - sx * 20 * s, ey + 4 * s), (x + sx * 22 * s, ey - 9 * s)  # canto de fora mais alto
            cima = [ini, (x - sx * 4 * s, ey - 9 * s), (x + sx * 10 * s, ey - 12 * s), fim]
            baixo = [fim, (x + sx * 8 * s, ey + 4 * s), (x - sx * 8 * s, ey + 8 * s), ini]
            d.polygon(cima + baixo[1:-1], fill=(255, 255, 255), outline=INK, width=max(3, int(4 * s)))
            d.ellipse([px - 6 * s, ey - 7 * s, px + 6 * s, ey + 5 * s], fill=INK)
            d.line(cima, fill=INK, width=max(3, int(6 * s)), joint="curve")
        else:
            d.ellipse([x - 16 * s, ey - 19 * s, x + 16 * s, ey + 19 * s], fill=(255, 255, 255), outline=INK, width=max(3, int(4 * s)))
            d.ellipse([px - 9 * s, ey - 9 * s, px + 9 * s, ey + 11 * s], fill=INK)
            d.ellipse([px - 4 * s, ey - 6 * s, px + 1 * s, ey - 1 * s], fill=(255, 255, 255))
        # sobrancelha
        lev = f.get("sobrancelha", 0) if sx == 1 else 0
        if f.get("olho") == "fino":  # sobrancelha reta e inclinada, subindo junto com o canto do olho
            d.line([(x - sx * 22 * s, ey - 20 * s), (x + sx * 24 * s, ey - 34 * s)], fill=f.get("cor_sobr", INK), width=int(9 * s))
            continue
        d.arc([x - 22 * s, ey - 52 * s - lev, x + 22 * s, ey - 22 * s - lev], 200, 340, fill=f.get("cor_sobr", INK), width=int(7 * s))
    if f.get("bochecha", False):  # padrão da dona: sem bolinha na bochecha
        for sx in (-1, 1):
            x = cx + sx * 62 * s
            d.ellipse([x - 17 * s, cy + 26 * s, x + 17 * s, cy + 44 * s], fill=(244, 150, 150))
    # nariz
    d.arc([cx - 9 * s, cy + 12 * s, cx + 9 * s, cy + 30 * s], 20, 160, fill=INK, width=int(4 * s))
    boca = f.get("boca", "sorriso")
    if boca == "aberta":
        d.chord([cx - 30 * s, cy + 40 * s, cx + 30 * s, cy + 86 * s], 0, 180, fill=(190, 50, 60), outline=INK, width=int(4 * s))
        d.rectangle([cx - 20 * s, cy + 63 * s, cx + 20 * s, cy + 70 * s], fill=(255, 255, 255))
    elif boca == "nenhuma":  # a boca vem num detalhe (ex.: o sorrisão do Fred)
        pass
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
    elif tipo == "enrolado":  # cabeleira de cachinhos miúdos e volumosa (o Fred)
        def f(d):
            d.ellipse([cx - rx - 20 * s, cy - ry - 40 * s, cx + rx + 20 * s, cy - 10 * s], fill=255)
            for a in range(160, 381, 14):
                r = math.radians(a)
                x, y = cx + (rx + 18 * s) * math.cos(r), cy - 40 * s + (ry + 14 * s) * math.sin(r) * 0.9
                if y < cy + 30 * s:
                    d.ellipse([x - 30 * s, y - 30 * s, x + 30 * s, y + 30 * s], fill=255)
        peca(img, f, cor)
        d = ImageDraw.Draw(img)
        for x, y in ((-60, -120), (-10, -140), (45, -125), (-35, -85), (20, -95), (70, -80)):
            d.arc([cx + x * s - 16 * s, cy + y * s - 16 * s, cx + x * s + 16 * s, cy + y * s + 16 * s], 30, 300, fill=(170, 60, 20), width=int(4 * s))
    elif tipo == "puff":
        def f(d):
            d.chord([cx - rx - 6 * s, cy - ry - 8 * s, cx + rx + 6 * s, cy + ry * 0.2], 180, 360, fill=255)
            d.ellipse([cx - rx - 6 * s, cy - ry * 0.5, cx - rx + 26 * s, cy + 30 * s], fill=255)
            d.ellipse([cx + rx - 26 * s, cy - ry * 0.5, cx + rx + 6 * s, cy + 30 * s], fill=255)
        peca(img, f, cor)
        d = ImageDraw.Draw(img)
        d.arc([cx - 60 * s, cy - ry + 10 * s, cx + 10 * s, cy - 30 * s], 200, 300, fill=INK, width=int(4 * s))


    elif tipo == "careca":  # careca em cima, tufos brancos dos lados
        for sx in (-1, 1):
            peca(img, lambda d, sx=sx: d.ellipse([cx + sx * 98 * s - 20 * s, cy - 44 * s, cx + sx * 98 * s + 20 * s, cy + 6 * s], fill=255), cor)
        d = ImageDraw.Draw(img)
        d.arc([cx - 50 * s, cy - ry + 14 * s, cx + 10 * s, cy - ry + 60 * s], 200, 290, fill=(255, 240, 225), width=int(7 * s))
    elif tipo == "liso":  # chanel com franja reta; laterais só até a bochecha (nunca na frente do queixo)
        def f(d):
            d.chord([cx - rx - 10 * s, cy - ry - 12 * s, cx + rx + 10 * s, cy + ry * 0.5], 180, 360, fill=255)
            d.rectangle([cx - rx * 0.92, cy - ry * 0.75, cx + rx * 0.92, cy - ry * 0.32], fill=255)
            for sx in (-1, 1):
                d.rounded_rectangle([cx + sx * rx - 26 * s, cy - 60 * s, cx + sx * rx + 26 * s, cy + 46 * s], int(14 * s), fill=255)
        peca(img, f, cor)
    elif tipo == "rabo":  # cabelo puxado para trás
        peca(img, lambda d: d.chord([cx - rx - 6 * s, cy - ry - 10 * s, cx + rx + 6 * s, cy + ry * 0.1], 180, 360, fill=255), cor)
        d = ImageDraw.Draw(img)
        for x in (-40, 0, 40):
            d.arc([cx + x * s - 50 * s, cy - ry + 4 * s, cx + x * s + 50 * s, cy - 40 * s], 200, 290, fill=INK, width=int(4 * s))
    elif tipo == "bone":  # boné com aba virada para a frente
        def f(d):
            d.chord([cx - rx - 4 * s, cy - ry - 14 * s, cx + rx + 4 * s, cy + ry * 0.15], 180, 360, fill=255)
        peca(img, f, cor)
        peca(img, lambda d: d.rounded_rectangle([cx - rx - 30 * s, cy - 52 * s, cx + 40 * s, cy - 24 * s], int(12 * s), fill=255), cor)
        peca(img, lambda d: d.ellipse([cx + 20 * s, cy - ry - 2 * s, cx + 70 * s, cy - ry + 40 * s], fill=255), (255, 255, 255))
        ImageDraw.Draw(img).text((cx + 45 * s, cy - ry + 19 * s), "G", font=ImageFont.truetype(FONT_GP, int(30 * s)), fill=cor, anchor="mm")


def cabelo_tras(img, cx, cy, s, tipo, cor):
    """Parte de trás do cabelo, desenhada antes da cabeça."""
    if tipo == "rabo":  # rabo de cavalo alto, aparecendo atrás da cabeça
        peca(img, lambda d: d.ellipse([cx + 60 * s, cy - 150 * s, cx + 170 * s, cy + 40 * s], fill=255), cor)
    if tipo == "bone":  # cabelo curto aparecendo embaixo do boné
        peca(img, lambda d: d.ellipse([cx - 110 * s, cy - 70 * s, cx + 110 * s, cy + 10 * s], fill=255), (30, 22, 20))
    if tipo == "puff":
        peca(img, lambda d: d.ellipse([cx - 82 * s, cy - 250 * s, cx + 82 * s, cy - 100 * s], fill=255), cor)


def pessoa_sentada(img, cx, chao, s, f, desce=70):
    """Personagem sentado de frente (no sofá): o colo aparece em cima do assento e as canelas descem
    até o chão (regra: sentado mostra colo e pernas, nunca afundado). chao = linha dos pés.
    Poses boas sentado: segura, cintura, camera (as mãos ficam em cima do colo)."""
    X = lambda x: cx + x * s  # noqa: E731
    Y = lambda y: chao + y * s  # noqa: E731
    saia = f.get("baixo") == "saia"
    perna = f["pele"] if saia else f["calca"]
    inteira = f.get("perna_inteira") and not saia  # joelho e canela numa peça só, sem risco no meio
    for sx in (-1, 1):  # canelas e sapatos
        if not inteira:
            peca(img, lambda d, sx=sx: d.rounded_rectangle([X(sx * 36 - 22), Y(-120), X(sx * 36 + 22), Y(-24)], int(10 * s), fill=255), perna)
        peca(img, lambda d, sx=sx: d.ellipse([X(sx * 36 - 36), Y(-32), X(sx * 36 + 36), Y(0)], fill=255), f.get("sapato", INK))
    # o corpo de cima, desenhado em pé numa tela à parte e baixado até o assento
    L = Image.new("RGBA", img.size)
    pessoa(L, cx, chao, s, dict(f, sentado=False))
    corte = int(Y(-236))
    img.alpha_composite(L.crop((0, 0, img.width, max(1, corte))), (0, int(desce * s)))
    topo = -236 + desce - 10
    if saia:  # a saia cobre o colo e termina num joelho de cada lado
        peca(img, lambda d: d.rounded_rectangle([X(-82), Y(topo), X(82), Y(-118)], int(24 * s), fill=255), f["calca"])
        return
    if inteira:  # cada perna é um contorno só: o joelho redondo afina até a canela e desce até o sapato
        for sx in (-1, 1):
            def perna_toda(d, sx=sx):
                d.rounded_rectangle([X(sx * 38 - 36), Y(topo), X(sx * 38 + 36), Y(-96)], int(34 * s), fill=255)
                d.polygon([(X(sx * 38 - 34), Y(-124)), (X(sx * 38 + 34), Y(-124)), (X(sx * 36 + 22), Y(-70)), (X(sx * 36 - 22), Y(-70))], fill=255)
                d.rounded_rectangle([X(sx * 36 - 22), Y(-90), X(sx * 36 + 22), Y(-24)], int(10 * s), fill=255)
            peca(img, perna_toda, f["calca"])
        for sx in (-1, 1):  # os sapatos de novo, por cima da barra da calça
            peca(img, lambda d, sx=sx: d.ellipse([X(sx * 36 - 36), Y(-32), X(sx * 36 + 36), Y(0)], fill=255), f.get("sapato", INK))
        return
    raio = f.get("raio_joelho", 30)  # 30: o joelho redondo dos episódios antigos; menor = coxa e joelho de calça
    baixo = f.get("joelho_baixo", -108)
    for sx in (-1, 1):  # os dois joelhos, separados, vindo para a frente
        peca(img, lambda d, sx=sx: d.rounded_rectangle([X(sx * 38 - 36), Y(topo), X(sx * 38 + 36), Y(baixo)], int(raio * s), fill=255), f["calca"])


def pessoa(img, cx, chao, s, f):
    """Desenha um personagem de corpo inteiro. f é a ficha (cores, roupas, pose)."""
    if f.get("sentado"):
        return pessoa_sentada(img, cx, chao, s, f)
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
        elif pose == "tchau":  # dando tchau: antebraço para cima, balança pelo cotovelo (f["aceno"], em graus)
            cot = (o[0] + sx * 78 * s, Y(-330))
            a = math.radians(sx * (18 + f.get("aceno", 0)))
            mao = (cot[0] + 120 * s * math.sin(a), cot[1] - 120 * s * math.cos(a))
            pts = [o, cot, mao]
            maos.append((mao[0], mao[1] - 22 * s, -sx * (18 + f.get("aceno", 0)), sx))
        elif pose == "cintura":
            pts = [o, (o[0] + sx * 62 * s, Y(-310)), (X(sx * 58), Y(-260))]
            maos.append((pts[-1][0], pts[-1][1], sx * 110, sx))
        elif pose == "segura":
            pts = [o, (o[0] + sx * 18 * s, Y(-300)), (X(sx * 52), Y(-290))]
            maos.append((pts[-1][0], pts[-1][1], -sx * 80, -sx))
        elif pose == "estende":  # braço esticado para o lado (entregar ou pegar alguma coisa)
            pts = [o, (o[0] + sx * 90 * s, Y(-365)), (o[0] + sx * 175 * s, Y(-350))]
            maos.append((pts[-1][0] + sx * 12 * s, pts[-1][1], sx * 90, sx))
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
    for x, y, ang, dd in maos:  # de costas (f["costas"]): o polegar fica escondido na frente, só o dorso da mão
        luvinha(img, x, y, ang, s, pele, dedao=0 if f.get("costas") else dd)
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


# ---------------- moradores da Rua das Flores ----------------

def _bigode(img, hc, s):
    """Bigode branco cheio, embaixo do nariz (a boca continua aparecendo)."""
    cx, cy = hc
    for sx in (-1, 1):
        x0, x1 = sorted((cx + sx * 2 * s, cx + sx * 44 * s))
        peca(img, lambda d, x0=x0, x1=x1: d.ellipse([x0, cy + 26 * s, x1, cy + 50 * s], fill=255), (245, 245, 240), ow=4)


def _oculos_redondos(img, hc, s):
    cx, cy = hc
    d = ImageDraw.Draw(img)
    for sx in (-1, 1):
        x = cx + sx * 42 * s
        d.ellipse([x - 28 * s, cy - 28 * s, x + 28 * s, cy + 22 * s], outline=INK, width=int(5 * s))
    d.line([(cx - 14 * s, cy - 6 * s), (cx + 14 * s, cy - 6 * s)], fill=INK, width=int(5 * s))


def _cardiga(img, X, Y, s):
    """Cardigã bege aberto sobre a camisa verde, com botões."""
    peca(img, lambda d: d.polygon([(X(-22), Y(-402)), (X(22), Y(-402)), (X(10), Y(-232)), (X(-10), Y(-232))], fill=255), (110, 140, 90), ow=4)
    d = ImageDraw.Draw(img)
    for y in (-350, -300, -255):
        d.ellipse([X(-34), Y(y - 7), X(-20), Y(y + 7)], fill=(120, 80, 50))


def _vaso_lurdes(img, X, Y, s):
    """Vasinho com a rosa vermelha (a Lurdes), na altura da barriga para não tapar o rosto."""
    peca(img, lambda d: d.line([(X(0), Y(-320)), (X(0), Y(-372))], fill=255, width=int(10 * s)), (70, 150, 70), ow=4)
    peca(img, lambda d: d.ellipse([X(-34), Y(-352), X(-4), Y(-334)], fill=255), (90, 170, 80), ow=4)
    peca(img, lambda d: d.ellipse([X(-30), Y(-420), X(30), Y(-362)], fill=255), (220, 40, 60))
    d = ImageDraw.Draw(img)
    d.arc([X(-16), Y(-406), X(16), Y(-376)], 0, 300, fill=(150, 20, 40), width=int(5 * s))
    peca(img, lambda d: d.polygon([(X(-58), Y(-330)), (X(58), Y(-330)), (X(44), Y(-245)), (X(-44), Y(-245))], fill=255), (200, 100, 60))


def _cracha_blazer(img, X, Y, s):
    """Camisa branca na gola do blazer e crachá no cordão."""
    peca(img, lambda d: d.polygon([(X(-30), Y(-402)), (X(30), Y(-402)), (X(0), Y(-330))], fill=255), (250, 250, 250), ow=4)
    d = ImageDraw.Draw(img)
    d.line([(X(-26), Y(-398)), (X(-6), Y(-300))], fill=(230, 60, 60), width=int(5 * s))
    d.line([(X(26), Y(-398)), (X(6), Y(-300))], fill=(230, 60, 60), width=int(5 * s))
    peca(img, lambda dd: dd.rounded_rectangle([X(-22), Y(-305), X(22), Y(-262)], int(6 * s), fill=255), (250, 250, 250), ow=4)


def _cafe(img, X, Y, s):
    """Copo de café para viagem (a Mari vive no café)."""
    peca(img, lambda d: d.polygon([(X(-30), Y(-350)), (X(30), Y(-350)), (X(24), Y(-268)), (X(-24), Y(-268))], fill=255), (250, 248, 240))
    peca(img, lambda d: d.rounded_rectangle([X(-36), Y(-364), X(36), Y(-346)], int(6 * s), fill=255), (110, 70, 50))
    peca(img, lambda d: d.rectangle([X(-27), Y(-325), X(27), Y(-295)], fill=255), (190, 140, 100), ow=3)


def _uniforme_tito(img, X, Y, s):
    peca(img, lambda d: d.rounded_rectangle([X(-40), Y(-375), X(40), Y(-340)], int(8 * s), fill=255), (255, 214, 60), ow=4)
    ImageDraw.Draw(img).text((X(0), Y(-357)), "GIBI", font=ImageFont.truetype(FONT_GP, int(24 * s)), fill=INK, anchor="mm")


def _pacote(img, X, Y, s):
    """Caixa de entrega com fita."""
    peca(img, lambda d: d.rectangle([X(-70), Y(-350), X(70), Y(-250)], fill=255), (206, 160, 100))
    d = ImageDraw.Draw(img)
    d.line([(X(0), Y(-350)), (X(0), Y(-250))], fill=(160, 120, 70), width=int(10 * s))
    d.text((X(-42), Y(-320)), "!", font=ImageFont.truetype(FONT_GP, int(30 * s)), fill=(220, 50, 50), anchor="mm")


def _jaleco(img, X, Y, s):
    """Jaleco branco com o pijama cirúrgico verde-água por baixo e um dentinho bordado."""
    peca(img, lambda d: d.polygon([(X(-30), Y(-402)), (X(30), Y(-402)), (X(0), Y(-340))], fill=255), (90, 190, 180), ow=4)
    d = ImageDraw.Draw(img)
    d.line([(X(0), Y(-340)), (X(0), Y(-232))], fill=INK, width=int(4 * s))
    d.rectangle([X(22), Y(-330), X(56), Y(-300)], outline=INK, width=int(4 * s))
    peca(img, lambda dd: dd.rounded_rectangle([X(-56), Y(-330), X(-28), Y(-300)], int(8 * s), fill=255), (255, 255, 255), ow=3)


def _oculos_escuros(img, hc, s):
    """Óculos escuros grandes (o Fred nunca tira)."""
    cx, cy = hc
    for sx in (-1, 1):
        x = cx + sx * 40 * s
        peca(img, lambda d, x=x: d.rounded_rectangle([x - 36 * s, cy - 30 * s, x + 36 * s, cy + 18 * s], int(16 * s), fill=255), (30, 30, 40))
    d = ImageDraw.Draw(img)
    d.line([(cx - 6 * s, cy - 10 * s), (cx + 6 * s, cy - 10 * s)], fill=INK, width=int(7 * s))
    for sx in (-1, 1):  # brilho na lente
        x = cx + sx * 40 * s
        d.line([(x - 22 * s, cy - 18 * s), (x - 8 * s, cy - 24 * s)], fill=(200, 200, 220), width=int(5 * s))


def _sorrisao(img, hc, s):
    """Sorriso largo demais, de dentes."""
    cx, cy = hc
    d = ImageDraw.Draw(img)
    d.chord([cx - 50 * s, cy + 30 * s, cx + 50 * s, cy + 86 * s], 0, 180, fill=(255, 255, 255), outline=INK, width=int(5 * s))
    for x in (-25, 0, 25):
        d.line([(cx + x * s, cy + 58 * s), (cx + x * s, cy + 80 * s)], fill=INK, width=int(3 * s))


def _terno(img, X, Y, s):
    """Camisa amarela, gravata rosa e lapelas do terno roxo."""
    peca(img, lambda d: d.polygon([(X(-30), Y(-402)), (X(30), Y(-402)), (X(0), Y(-300))], fill=255), (255, 214, 60), ow=4)
    peca(img, lambda d: d.polygon([(X(-10), Y(-392)), (X(10), Y(-392)), (X(14), Y(-310)), (X(0), Y(-292)), (X(-14), Y(-310))], fill=255), (240, 70, 140), ow=4)
    for sx in (-1, 1):
        peca(img, lambda d, sx=sx: d.polygon([(X(sx * 30), Y(-402)), (X(sx * 52), Y(-402)), (X(sx * 22), Y(-300)), (X(0), Y(-292))], fill=255), (100, 40, 140), ow=4)
    d = ImageDraw.Draw(img)
    for y in (-275, -248):
        d.ellipse([X(-7), Y(y - 7), X(7), Y(y + 7)], fill=(255, 214, 60), outline=INK, width=int(3 * s))
    peca(img, lambda d: d.polygon([(X(40), Y(-372)), (X(64), Y(-372)), (X(60), Y(-350)), (X(44), Y(-350))], fill=255), (255, 255, 255), ow=3)  # lencinho no bolso


ORLANDO = dict(pele=(232, 186, 150), camisa=(214, 190, 140), calca=(120, 90, 60), baixo="calca", sapato=(90, 60, 40),
               cabelo="careca", cor_cabelo=(245, 245, 240), cor_sobr=(230, 230, 225), sobrancelha=0,
               detalhes_cabeca=[_bigode, _oculos_redondos], detalhes_tronco=[_cardiga],
               pose=("segura", "segura"), objeto=_vaso_lurdes)
MARI = dict(pele=(246, 214, 190), camisa=(60, 70, 120), calca=(120, 120, 130), baixo="saia", sapato=INK,
            cabelo="liso", cor_cabelo=(50, 36, 30), cor_sobr=(50, 36, 30), sobrancelha=10, boca="o",
            detalhes_tronco=[_cracha_blazer], pose=("segura", "baixo"), objeto=_cafe)
TITO = dict(pele=(120, 80, 56), camisa=(60, 170, 90), calca=(50, 60, 90), baixo="calca", sapato=(250, 250, 250),
            cabelo="bone", cor_cabelo=(240, 80, 40), cor_sobr=(30, 22, 20), boca="aberta",
            pose=("segura", "segura"), objeto=_pacote)
CLARA = dict(pele=(240, 200, 170), camisa=(252, 252, 250), calca=(90, 190, 180), baixo="calca", sapato=(250, 250, 250),
             cabelo="rabo", cor_cabelo=(200, 80, 40), cor_sobr=(170, 60, 30), olhar=1, sobrancelha=8,
             detalhes_tronco=[_jaleco], pose=("cintura", "baixo"))
FRED = dict(pele=(246, 210, 186), camisa=(140, 60, 190), calca=(140, 60, 190), baixo="calca", sapato=INK,
            cabelo="enrolado", cor_cabelo=(226, 96, 30), cor_sobr=(200, 80, 25), bochecha=False, boca="nenhuma",
            detalhes_cabeca=[_oculos_escuros, _sorrisao], detalhes_tronco=[_terno], pose=("cintura", "baixo"))


# ---------------- moradores novos (ep. 3) ----------------

def _cabelo_extra(img, cx, cy, s, tipo, cor):
    """Cabelos novos do ep. 3 (chamado pela cabelo() quando o tipo não é dos antigos)."""
    rx, ry = 105 * s, 118 * s
    if tipo == "coque":  # cabelo branco puxado, coque alto (Dona Zuleide)
        peca(img, lambda d: d.chord([cx - rx - 6 * s, cy - ry - 10 * s, cx + rx + 6 * s, cy + ry * 0.15], 180, 360, fill=255), cor)
        peca(img, lambda d: d.ellipse([cx - 46 * s, cy - ry - 78 * s, cx + 46 * s, cy - ry + 6 * s], fill=255), cor)
        d = ImageDraw.Draw(img)
        d.arc([cx - 30 * s, cy - ry - 62 * s, cx + 30 * s, cy - ry - 8 * s], 200, 340, fill=(190, 190, 200), width=int(4 * s))
        for x in (-50, 0, 50):
            d.arc([cx + x * s - 46 * s, cy - ry + 6 * s, cx + x * s + 46 * s, cy - 40 * s], 200, 300, fill=(190, 190, 200), width=int(4 * s))
    elif tipo == "chapeu":  # chapéu de palha (Seu Bené)
        peca(img, lambda d: d.ellipse([cx - rx - 46 * s, cy - ry + 14 * s, cx + rx + 46 * s, cy - ry + 62 * s], fill=255), cor)
        peca(img, lambda d: d.rounded_rectangle([cx - 78 * s, cy - ry - 52 * s, cx + 78 * s, cy - ry + 40 * s], int(26 * s), fill=255), cor)
        d = ImageDraw.Draw(img)
        d.rectangle([cx - 76 * s, cy - ry + 8 * s, cx + 76 * s, cy - ry + 30 * s], fill=(140, 50, 40))
        for x in range(-60, 61, 30):
            d.line([(cx + x * s, cy - ry - 44 * s), (cx + x * s, cy - ry + 4 * s)], fill=(200, 160, 70), width=int(3 * s))
    elif tipo == "degrade":  # topo de cachinhos curtos com lateral raspada e risquinho (Kaique)
        peca(img, lambda d: d.chord([cx - rx + 4 * s, cy - ry - 30 * s, cx + rx - 4 * s, cy + ry * 0.05], 180, 360, fill=255), cor)
        d = ImageDraw.Draw(img)
        for x, y in ((-55, -110), (-15, -128), (25, -126), (62, -108), (-35, -80), (5, -92), (45, -80)):
            d.arc([cx + x * s - 13 * s, cy + y * s - 13 * s, cx + x * s + 13 * s, cy + y * s + 13 * s], 20, 300, fill=(70, 50, 40), width=int(4 * s))
        d.line([(cx + 70 * s, cy - 56 * s), (cx + 92 * s, cy - 40 * s)], fill=(250, 220, 190), width=int(5 * s))
    elif tipo == "volume":  # escova armada loira de salão (Leila): franja de lado, rosto livre
        def f(d):
            d.chord([cx - rx - 40 * s, cy - ry - 56 * s, cx + rx + 40 * s, cy + ry * 0.2], 180, 360, fill=255)
            d.ellipse([cx - rx - 10 * s, cy - ry - 30 * s, cx + 30 * s, cy - 44 * s], fill=255)
        peca(img, f, cor)
        d = ImageDraw.Draw(img)
        d.arc([cx - 90 * s, cy - ry - 40 * s, cx + 20 * s, cy - 50 * s], 200, 300, fill=(200, 150, 40), width=int(5 * s))
        d.arc([cx - 10 * s, cy - ry - 36 * s, cx + 100 * s, cy - 40 * s], 240, 330, fill=(200, 150, 40), width=int(5 * s))
    elif tipo == "padre":  # calvo no meio, aro grisalho em volta
        for sx in (-1, 1):
            peca(img, lambda d, sx=sx: d.ellipse([cx + sx * 92 * s - 16 * s, cy - 84 * s, cx + sx * 92 * s + 16 * s, cy - 34 * s], fill=255), cor)
        d = ImageDraw.Draw(img)
        d.arc([cx - 50 * s, cy - ry + 14 * s, cx + 10 * s, cy - ry + 60 * s], 200, 290, fill=(255, 240, 225), width=int(7 * s))
    elif tipo == "juba":  # cabeleira branca enorme penteada pra trás (Richard)
        def f(d):
            d.ellipse([cx - rx - 34 * s, cy - ry - 70 * s, cx + rx + 34 * s, cy - 6 * s], fill=255)
            d.ellipse([cx - rx - 10 * s, cy - ry - 96 * s, cx + 30 * s, cy - ry + 20 * s], fill=255)
            for sx in (-1, 1):
                d.ellipse([cx + sx * (rx + 8 * s) - 30 * s, cy - 80 * s, cx + sx * (rx + 8 * s) + 30 * s, cy + 30 * s], fill=255)
        peca(img, f, cor)
        d = ImageDraw.Draw(img)
        for a, b in ((-80, -150), (-30, -175), (20, -160), (60, -130)):
            d.arc([cx + a * s - 40 * s, cy + b * s, cx + a * s + 60 * s, cy + b * s + 90 * s], 190, 280, fill=(200, 200, 210), width=int(5 * s))


def _cabelo_tras_extra(img, cx, cy, s, tipo, cor):
    if tipo == "volume":
        peca(img, lambda d: d.ellipse([cx - 150 * s, cy - 130 * s, cx + 150 * s, cy + 150 * s], fill=255), cor)
    if tipo == "juba":
        peca(img, lambda d: d.ellipse([cx - 130 * s, cy - 100 * s, cx + 130 * s, cy + 80 * s], fill=255), cor)


_cabelo_antigo, _cabelo_tras_antigo = cabelo, cabelo_tras


def cabelo(img, cx, cy, s, tipo, cor):  # noqa: F811
    if tipo in ("coque", "chapeu", "degrade", "volume", "padre", "juba"):
        return _cabelo_extra(img, cx, cy, s, tipo, cor)
    return _cabelo_antigo(img, cx, cy, s, tipo, cor)


def cabelo_tras(img, cx, cy, s, tipo, cor):  # noqa: F811
    _cabelo_tras_extra(img, cx, cy, s, tipo, cor)
    return _cabelo_tras_antigo(img, cx, cy, s, tipo, cor)


def _oculos_corrente(img, hc, s):
    """Óculos de vovó com cordinha."""
    cx, cy = hc
    d = ImageDraw.Draw(img)
    for sx in (-1, 1):
        x = cx + sx * 40 * s
        d.rounded_rectangle([x - 26 * s, cy - 20 * s, x + 26 * s, cy + 18 * s], int(10 * s), outline=(150, 60, 120), width=int(5 * s))
    d.line([(cx - 14 * s, cy - 4 * s), (cx + 14 * s, cy - 4 * s)], fill=(150, 60, 120), width=int(5 * s))
    for sx in (-1, 1):
        d.line([(cx + sx * 66 * s, cy), (cx + sx * 80 * s, cy + 110 * s)], fill=(230, 190, 60), width=int(3 * s))


def _vestido_florido(img, X, Y, s):
    d = ImageDraw.Draw(img)
    for x, y in ((-45, -370), (20, -340), (-20, -290), (45, -270), (-50, -230), (10, -200), (55, -170), (-30, -150)):
        for a in range(0, 360, 72):
            px, py = X(x) + 9 * s * math.cos(math.radians(a)), Y(y) + 9 * s * math.sin(math.radians(a))
            d.ellipse([px - 6 * s, py - 6 * s, px + 6 * s, py + 6 * s], fill=(250, 240, 120))
        d.ellipse([X(x) - 5 * s, Y(y) - 5 * s, X(x) + 5 * s, Y(y) + 5 * s], fill=(230, 120, 40))


def _bolsa_vo(img, X, Y, s):
    peca(img, lambda d: d.arc([X(64), Y(-330), X(130), Y(-250)], 180, 360, fill=255, width=int(8 * s)), (120, 70, 50), ow=3)
    peca(img, lambda d: d.rounded_rectangle([X(56), Y(-292), X(138), Y(-226)], int(12 * s), fill=255), (150, 60, 120))


def _bigodinho_branco(img, hc, s):
    cx, cy = hc
    peca(img, lambda d: d.chord([cx - 40 * s, cy + 24 * s, cx + 40 * s, cy + 52 * s], 180, 360, fill=255), (240, 240, 236), ow=4)


def _xadrez_suspensorio(img, X, Y, s):
    d = ImageDraw.Draw(img)
    for x in (-50, -20, 10, 40):
        d.line([(X(x), Y(-400)), (X(x), Y(-234))], fill=(170, 40, 40), width=int(6 * s))
    for y in (-370, -330, -290, -250):
        d.line([(X(-72), Y(y)), (X(72), Y(y))], fill=(170, 40, 40), width=int(6 * s))
    for sx in (-1, 1):
        peca(img, lambda m, sx=sx: m.line([(X(sx * 40), Y(-400)), (X(sx * 34), Y(-236))], fill=255, width=int(14 * s)), (60, 60, 70), ow=3)


def _cadeira_praia(img, X, Y, s):
    """Cadeira de praia dobrada, listrada (a cadeira DELE)."""
    def f(d):
        d.polygon([(X(84), Y(-410)), (X(132), Y(-420)), (X(150), Y(-40)), (X(104), Y(-30))], fill=255)
    peca(img, f, (250, 250, 250))
    d = ImageDraw.Draw(img)
    for k in range(6):
        y0 = -400 + k * 64
        d.polygon([(X(88 + k * 3), Y(y0)), (X(134 + k * 3), Y(y0 - 8)), (X(137 + k * 3), Y(y0 + 24)), (X(91 + k * 3), Y(y0 + 32))], fill=(40, 120, 200))
    d.line([(X(108), Y(-415)), (X(127), Y(-35))], fill=INK, width=int(4 * s))


def _camisetao(img, X, Y, s):
    """Camiseta larga com estampa e corrente dourada."""
    d = ImageDraw.Draw(img)
    d.arc([X(-40), Y(-420), X(40), Y(-330)], 30, 150, fill=(240, 200, 60), width=int(7 * s))
    for k in range(5):
        a = math.radians(40 + k * 25)
        x, y = X(0) + 40 * s * math.cos(a), Y(-375) + 45 * s * math.sin(a)
        d.ellipse([x - 5 * s, y - 5 * s, x + 5 * s, y + 5 * s], outline=INK, width=int(2 * s))
    d.text((X(0), Y(-300)), "BRABO", font=ImageFont.truetype(FONT_GP, int(28 * s)), fill=(250, 250, 250), anchor="mm")


def _bermuda(img, X, Y, s):
    """Bermuda larga até o joelho (por cima da canela de pele)."""
    pass


def _batom_brinco(img, hc, s):
    cx, cy = hc
    d = ImageDraw.Draw(img)
    for sx in (-1, 1):
        x = cx + sx * 106 * s
        d.polygon([(x, cy + 20 * s), (x + 12 * s, cy + 44 * s), (x, cy + 68 * s), (x - 12 * s, cy + 44 * s)], fill=(240, 80, 160), outline=INK)
    for sx in (-1, 1):  # cílios
        x = cx + sx * 38 * s
        for k in (-1, 0, 1):
            d.line([(x + k * 9 * s, cy - 22 * s), (x + k * 13 * s, cy - 34 * s)], fill=INK, width=int(4 * s))


def _onca(img, X, Y, s):
    d = ImageDraw.Draw(img)
    for x, y in ((-50, -380), (-10, -360), (36, -385), (55, -330), (-40, -320), (8, -300), (-55, -265), (40, -270), (0, -248)):
        d.ellipse([X(x) - 10 * s, Y(y) - 8 * s, X(x) + 10 * s, Y(y) + 8 * s], outline=(110, 60, 30), width=int(5 * s))


def _celular(img, X, Y, s):
    peca(img, lambda d: d.rounded_rectangle([X(-82), Y(-330), X(-38), Y(-250)], int(8 * s), fill=255), (40, 40, 50))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([X(-77), Y(-322), X(-43), Y(-262)], int(5 * s), fill=(110, 220, 140))
    for k in range(3):
        d.rounded_rectangle([X(-74), Y(-316 + k * 18), X(-50 + (k % 2) * 4), Y(-306 + k * 18)], int(3 * s), fill=(250, 250, 250))


def _batina(img, X, Y, s):
    """Batina preta até o pé, colarinho branco e cruz de madeira."""
    peca(img, lambda d: d.rectangle([X(-12), Y(-404), X(12), Y(-386)], fill=255), (252, 252, 250), ow=3)
    d = ImageDraw.Draw(img)
    for y in range(-370, -60, 34):
        d.ellipse([X(-4), Y(y - 4), X(4), Y(y + 4)], fill=(90, 90, 100))
    d.line([(X(-30), Y(-398)), (X(0), Y(-330)), (X(30), Y(-398))], fill=(160, 110, 60), width=int(4 * s))
    peca(img, lambda m: m.rectangle([X(-5), Y(-340), X(5), Y(-290)], fill=255), (170, 120, 70), ow=3)
    peca(img, lambda m: m.rectangle([X(-18), Y(-328), X(18), Y(-318)], fill=255), (170, 120, 70), ow=3)


def _saia_batina(img, X, Y, s):
    peca(img, lambda d: d.polygon([(X(-70), Y(-260)), (X(70), Y(-260)), (X(86), Y(-26)), (X(-86), Y(-26))], fill=255), (40, 40, 50))


def _roupao(img, X, Y, s):
    """Roupão de seda dourado aberto, com R bordado, faixa amarrada e gola de cetim vinho."""
    ouro = (236, 184, 60)
    for sx in (-1, 1):
        peca(img, lambda d, sx=sx: d.polygon([(X(sx * 18), Y(-404)), (X(sx * 80), Y(-400)), (X(sx * 96), Y(-70)), (X(sx * 30), Y(-70))], fill=255), ouro)
        peca(img, lambda d, sx=sx: d.polygon([(X(sx * 18), Y(-404)), (X(sx * 40), Y(-404)), (X(sx * 34), Y(-260)), (X(sx * 24), Y(-260))], fill=255), (150, 30, 60), ow=4)
    d = ImageDraw.Draw(img)
    for sx in (-1, 1):  # brilho da seda
        d.line([(X(sx * 70), Y(-370)), (X(sx * 82), Y(-120))], fill=(252, 226, 140), width=int(6 * s))
    peca(img, lambda m: m.rounded_rectangle([X(-82), Y(-262), X(82), Y(-236)], int(8 * s), fill=255), (150, 30, 60), ow=4)
    peca(img, lambda m: m.polygon([(X(10), Y(-240)), (X(40), Y(-240)), (X(52), Y(-160)), (X(30), Y(-166))], fill=255), (150, 30, 60), ow=4)
    peca(img, lambda m: m.rounded_rectangle([X(-84), Y(-200), X(-38), Y(-150)], int(8 * s), fill=255), (150, 30, 60), ow=3)
    ImageDraw.Draw(img).text((X(-61), Y(-175)), "R", font=ImageFont.truetype(FONT_GP, int(30 * s)), fill=ouro, anchor="mm")


def _oculos_redondos_escuros(img, hc, s):
    cx, cy = hc
    for sx in (-1, 1):
        x = cx + sx * 40 * s
        peca(img, lambda d, x=x: d.ellipse([x - 30 * s, cy - 28 * s, x + 30 * s, cy + 24 * s], fill=255), (30, 30, 40), ow=5)
    d = ImageDraw.Draw(img)
    d.line([(cx - 10 * s, cy - 10 * s), (cx + 10 * s, cy - 10 * s)], fill=(230, 190, 60), width=int(6 * s))
    for sx in (-1, 1):
        x = cx + sx * 40 * s
        d.line([(x - 16 * s, cy - 12 * s), (x - 4 * s, cy - 18 * s)], fill=(200, 200, 220), width=int(5 * s))


def _chinelo_pelucia(img, X, Y, s):
    for sx in (-1, 1):
        def f(d, sx=sx):
            for k in range(-3, 4):
                d.ellipse([X(sx * 32 + k * 12 - 16), Y(-40), X(sx * 32 + k * 12 + 16), Y(-8)], fill=255)
        peca(img, f, (250, 200, 220), ow=4)


def _cachorrinho(img, X, Y, s):
    """Cachorrinho de madame no colo (a Bijou): branquinha, orelhas caramelo, laço e coleira rosa."""
    cx, cy = X(0), Y(-292)
    s = s * 1.15
    peca(img, lambda d: d.ellipse([cx - 56 * s, cy - 20 * s, cx + 56 * s, cy + 46 * s], fill=255), (250, 250, 248))
    for sx in (-1, 1):
        peca(img, lambda d, sx=sx: d.ellipse([cx + sx * 44 * s - 18 * s, cy - 84 * s, cx + sx * 44 * s + 18 * s, cy - 24 * s], fill=255), (214, 160, 100), ow=4)
    peca(img, lambda d: d.ellipse([cx - 40 * s, cy - 88 * s, cx + 40 * s, cy - 14 * s], fill=255), (250, 250, 248))
    d = ImageDraw.Draw(img)
    for sx in (-1, 1):
        x = cx + sx * 17 * s
        d.ellipse([x - 8 * s, cy - 64 * s, x + 8 * s, cy - 46 * s], fill=INK)
        d.ellipse([x - 4 * s, cy - 61 * s, x, cy - 56 * s], fill=(255, 255, 255))
    d.ellipse([cx - 8 * s, cy - 44 * s, cx + 8 * s, cy - 33 * s], fill=INK)
    d.ellipse([cx - 6 * s, cy - 30 * s, cx + 6 * s, cy - 18 * s], fill=(240, 110, 130), outline=INK, width=max(2, int(3 * s)))
    for sx in (-1, 1):
        d.arc([cx + sx * 7 * s - 8 * s, cy - 38 * s, cx + sx * 7 * s + 8 * s, cy - 26 * s], 20, 160, fill=INK, width=max(2, int(3 * s)))
    peca(img, lambda m: m.rounded_rectangle([cx - 34 * s, cy - 18 * s, cx + 34 * s, cy - 8 * s], int(4 * s), fill=255), (240, 80, 160), ow=3)
    peca(img, lambda m: m.polygon([(cx - 18 * s, cy - 104 * s), (cx, cy - 92 * s), (cx + 18 * s, cy - 104 * s), (cx + 18 * s, cy - 80 * s), (cx, cy - 92 * s), (cx - 18 * s, cy - 80 * s)], fill=255), (240, 80, 160), ow=3)


def _avental_brasa(img, X, Y, s):
    """Avental do Léo no churrasco: MESTRE DA BRASA."""
    peca(img, lambda d: d.polygon([(X(-48), Y(-380)), (X(48), Y(-380)), (X(64), Y(-200)), (X(-64), Y(-200))], fill=255), (40, 40, 48), ow=5)
    d = ImageDraw.Draw(img)
    f = ImageFont.truetype(FONT_GP, int(20 * s))
    d.text((X(0), Y(-336)), "MESTRE", font=f, fill=(255, 214, 60), anchor="mm")
    d.text((X(0), Y(-310)), "DA BRASA", font=f, fill=(255, 214, 60), anchor="mm")
    for k, x in enumerate((-20, 0, 20)):  # foguinho
        peca(img, lambda m, x=x, k=k: m.polygon([(X(x - 12), Y(-240)), (X(x), Y(-290 + (k % 2) * 14)), (X(x + 12), Y(-240))], fill=255), (240, 110, 40), ow=3)


ZULEIDE = dict(pele=(214, 160, 120), camisa=(120, 170, 220), calca=(120, 170, 220), baixo="saia", sapato=(150, 60, 120),
               cabelo="coque", cor_cabelo=(240, 240, 244), cor_sobr=(220, 220, 225), sobrancelha=10,
               detalhes_cabeca=[_oculos_corrente], detalhes_tronco=[_vestido_florido], pose=("cintura", "baixo"),
               detalhes_frente=[_bolsa_vo])
BENE = dict(pele=(240, 196, 165), olho="fino",  # mesma pele da Dona Gibi
            camisa=(240, 236, 226), calca=(90, 80, 70), baixo="calca", sapato=(90, 60, 40),
            cabelo="chapeu", cor_cabelo=(232, 196, 100), cor_sobr=(150, 150, 156),
            detalhes_cabeca=[_bigodinho_branco], detalhes_tronco=[_xadrez_suspensorio], pose=("baixo", "segura"),
            detalhes_frente=[_cadeira_praia])
KAIQUE = dict(pele=(140, 92, 62), camisa=(30, 30, 36), calca=(70, 110, 180), baixo="calca", sapato=(250, 250, 250),
              cabelo="degrade", cor_cabelo=(30, 22, 20), cor_sobr=(30, 22, 20), boca="aberta",
              detalhes_tronco=[_camisetao], pose=("baixo", "tchau"), aceno=10)
LEILA = dict(pele=(232, 180, 140), camisa=(244, 196, 120), calca=(240, 80, 160), baixo="calca", sapato=(240, 80, 160),
             cabelo="volume", cor_cabelo=(250, 220, 110), cor_sobr=(160, 110, 40), sobrancelha=6,
             detalhes_cabeca=[_batom_brinco], detalhes_tronco=[_onca], pose=("segura", "cintura"), objeto=_celular)
PADRE = dict(pele=(236, 196, 160), camisa=(40, 40, 50), calca=(40, 40, 50), baixo="saia", sapato=INK,
             cabelo="padre", cor_cabelo=(190, 190, 196), cor_sobr=(170, 170, 176), olhar=-1,
             detalhes_tronco=[_saia_batina, _batina], pose=("segura", "segura"))
RICHARD = dict(pele=(246, 214, 190), camisa=(250, 248, 240), calca=(250, 248, 240), baixo="calca", sapato=(250, 200, 220),
               cabelo="juba", cor_cabelo=(250, 250, 252), cor_sobr=(230, 230, 236), bochecha=False, sobrancelha=8,
               detalhes_cabeca=[_oculos_redondos_escuros], detalhes_tronco=[_roupao], manga=(236, 184, 60),
               pose=("segura", "segura"), detalhes_frente=[_chinelo_pelucia, _cachorrinho])
LEO_BRASA = dict(LEO, detalhes_tronco=[_capuz, _avental_brasa], detalhes_frente=[])
