"""Opções de título do próximo capítulo para a tela final (folha para a dona escolher).
Cada opção devolve uma peça RGBA com o título em duas linhas."""
import math
import os
import random
import sys

from PIL import Image, ImageDraw, ImageFilter

import gibilandia_textos as gt
import gibilandia_canal as gc
import gibilandia_trailer_anim as ta
import gibilandia_ep01 as ep

INK = (20, 20, 24)
L1, L2 = "O ESCÂNDALO", "DO SR. VALDEMAR"


def _borda_branca(im, raio=18, sombra=True):
    """Contorno branco de adesivo em volta da peça, com sombra."""
    pad = raio + 20
    big = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad))
    big.alpha_composite(im, (pad, pad))
    a = big.getchannel("A").point(lambda v: 255 if v > 30 else 0).filter(ImageFilter.MaxFilter(raio * 2 + 1))
    out = Image.new("RGBA", big.size)
    if sombra:
        s = Image.new("RGBA", big.size, (0, 0, 0, 0))
        s.putalpha(a.point(lambda v: int(v * 0.35)))
        out.alpha_composite(s.transform(big.size, Image.AFFINE, (1, 0, -10, 0, 1, -12)))
    b = Image.new("RGBA", big.size, (255, 255, 255, 255))
    b.putalpha(a)
    out.alpha_composite(b)
    out.alpha_composite(big)
    return out.crop(out.getbbox())


def _texto(d, xy, t, f, fill, sw, sc=INK, sombra=0):
    if sombra:
        d.text((xy[0] + sombra, xy[1] + sombra), t, font=f, fill=sc, anchor="mm", stroke_width=sw, stroke_fill=sc)
    d.text(xy, t, font=f, fill=fill, anchor="mm", stroke_width=sw, stroke_fill=sc)


def manchete():
    """1. Recorte de jornal: EXTRA! em vermelho e a manchete em letra de jornal."""
    f = gt.F("abril-fatface", 92)
    f2 = gt.F("abril-fatface", 78)
    fe = gt.F("anton", 64)
    w = 900
    im = Image.new("RGBA", (w, 360))
    d = ImageDraw.Draw(im)
    rnd = random.Random(4)
    borda = [(x, rnd.randint(0, 10)) for x in range(0, w + 1, 18)] + \
            [(x, 350 - rnd.randint(0, 10)) for x in range(w, -1, -18)]
    d.polygon(borda, fill=(246, 240, 222))
    for y in (300, 318, 336):
        d.line([(40, y), (w - 40, y)], fill=(170, 165, 150), width=6)
    d.rectangle((30, 22, 250, 96), fill=(220, 36, 46))
    d.text((140, 59), "EXTRA!", font=fe, fill=(255, 255, 255), anchor="mm")
    d.text((w / 2, 155), L1, font=f, fill=INK, anchor="mm")
    d.text((w / 2, 245), L2, font=f2, fill=INK, anchor="mm")
    return _borda_branca(im.rotate(-3, resample=Image.BICUBIC, expand=True), 14)


def faixa():
    """2. Faixa de fita vermelha com pontas dobradas, letra Luckiest Guy branca."""
    f = gt.F("luckiest-guy", 120)
    f2 = gt.F("luckiest-guy", 92)
    w, h = 1000, 300
    im = Image.new("RGBA", (w + 240, h + 80))
    d = ImageDraw.Draw(im)
    ox, oy = 120, 30
    for lado in (-1, 1):  # pontas atrás
        x0 = ox - 100 if lado < 0 else ox + w - 20
        pts = [(x0, oy + 70), (x0 + 120, oy + 70), (x0 + 120, oy + h + 30), (x0, oy + h + 30)]
        cauda = (x0 + 40, oy + 70 + (h - 40) / 2) if lado < 0 else (x0 + 80, oy + 70 + (h - 40) / 2)
        pts = [pts[0], pts[1], pts[2], pts[3]] if lado > 0 else pts
        d.polygon([(x0, oy + 70), (x0 + 120, oy + 70), (x0 + 120, oy + h + 30), (x0, oy + h + 30),
                   (cauda[0] - lado * 0, cauda[1])], fill=(160, 20, 40), outline=INK, width=6)
    d.rounded_rectangle((ox, oy, ox + w, oy + h), 18, fill=(225, 40, 60), outline=INK, width=7)
    d.line([(ox + 20, oy + 22), (ox + w - 20, oy + 22)], fill=(255, 120, 130), width=6)
    _texto(d, (ox + w / 2, oy + 100), L1, f, (255, 255, 255), 7, sombra=7)
    _texto(d, (ox + w / 2, oy + 215), L2, f2, (255, 232, 90), 7, sombra=7)
    return _borda_branca(im.rotate(3, resample=Image.BICUBIC, expand=True), 14)


def revista():
    """3. Letras de revista recortadas (bilhete de escândalo)."""
    a = gt.nome("revista", L1, 110)
    b = gt.nome("revista", L2, 92)
    im = Image.new("RGBA", (max(a.width, b.width) + 20, a.height + b.height + 10))
    im.alpha_composite(a, ((im.width - a.width) // 2, 0))
    im.alpha_composite(b, ((im.width - b.width) // 2, a.height + 4))
    return im


def fita():
    """4. Fita amarela de 'não ultrapasse' com letra Anton preta."""
    f = gt.F("anton", 96)
    f2 = gt.F("anton", 80)
    w, h = 1060, 140

    def tira(txt, fnt, ang):
        im = Image.new("RGBA", (w, h))
        d = ImageDraw.Draw(im)
        d.rectangle((0, 0, w, h), fill=(255, 214, 30))
        for x in range(-h, w + h, 70):
            d.polygon([(x, 0), (x + 30, 0), (x - h + 30, h), (x - h, h)], fill=(30, 30, 30, 40))
        d.rectangle((0, 0, w, 10), fill=INK)
        d.rectangle((0, h - 10, w, h), fill=INK)
        d.text((w / 2, h / 2 + 2), txt, font=fnt, fill=INK, anchor="mm")
        return im.rotate(ang, resample=Image.BICUBIC, expand=True)
    t1, t2 = tira(L1, f, 4), tira(L2, f2, -3)
    im = Image.new("RGBA", (max(t1.width, t2.width) + 20, t1.height + t2.height - 40))
    im.alpha_composite(t1, (0, 0))
    im.alpha_composite(t2, (10, t1.height - 50))
    return _borda_branca(im, 10)


def placa_neon():
    """5. Placa escura com o título em neon rosa e amarelo."""
    a = gt.nome("neon", L1, 150, (255, 80, 200))
    b = gt.nome("neon", L2, 120, (255, 220, 80))
    w = max(a.width, b.width) + 90
    h = a.height + b.height + 70
    im = Image.new("RGBA", (w, h))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 30, fill=(32, 22, 60), outline=(255, 255, 255), width=8)
    im.alpha_composite(a, ((w - a.width) // 2, 30))
    im.alpha_composite(b, ((w - b.width) // 2, 30 + a.height + 10))
    return _borda_branca(im.rotate(-2, resample=Image.BICUBIC, expand=True), 8)


def caixa_narracao():
    """6. Caixa amarela de narração de gibi, letra Permanent Marker, com 'escândalo' em vermelho."""
    f = gt.F("permanent-marker", 80)
    f2 = gt.F("permanent-marker", 70)
    w, h = 960, 290
    im = Image.new("RGBA", (w + 30, h + 30))
    d = ImageDraw.Draw(im)
    d.rectangle((16, 16, w + 16, h + 16), fill=INK)
    d.rectangle((0, 0, w, h), fill=(255, 222, 60), outline=INK, width=8)
    tmp = ImageDraw.Draw(Image.new("RGB", (5, 5)))
    l1a, l1b = "O ", "ESCÂNDALO"
    wa, wb = tmp.textlength(l1a, font=f), tmp.textlength(l1b, font=f)
    x0 = w / 2 - (wa + wb) / 2
    d.text((x0, 100), l1a, font=f, fill=INK, anchor="lm")
    d.text((x0 + wa, 100), l1b, font=f, fill=(220, 36, 46), anchor="lm")
    d.text((w / 2, 200), L2, font=f2, fill=INK, anchor="mm")
    return _borda_branca(im.rotate(2, resample=Image.BICUBIC, expand=True), 12)


def claquete():
    """7. Claquete de cinema: batedor listrado aberto em cima, lousa preta com o título em giz."""
    f = gt.F("bebas-neue", 118)
    f2 = gt.F("bebas-neue", 100)
    fp = gt.F("bebas-neue", 44)
    w, h = 820, 400
    im = Image.new("RGBA", (w + 80, h + 260))
    d = ImageDraw.Draw(im)
    ox, oy = 40, 200
    d.rounded_rectangle((ox, oy, ox + w, oy + h), 14, fill=(34, 34, 38), outline=INK, width=6)
    d.line([(ox + 30, oy + 80), (ox + w - 30, oy + 80)], fill=(235, 235, 235), width=4)
    d.text((ox + 40, oy + 45), "GIBILÂNDIA CITY", font=fp, fill=(235, 235, 235), anchor="lm")
    d.text((ox + w - 40, oy + 45), "EPISÓDIO 2", font=fp, fill=(255, 214, 60), anchor="rm")
    d.text((ox + w / 2, oy + 175), L1, font=f, fill=(250, 250, 250), anchor="mm")
    d.text((ox + w / 2, oy + 300), L2, font=f2, fill=(250, 250, 250), anchor="mm")
    # base listrada fixa
    base = Image.new("RGBA", (w, 70))
    db = ImageDraw.Draw(base)
    db.rectangle((0, 0, w, 70), fill=(250, 250, 250))
    for x in range(-70, w + 70, 110):
        db.polygon([(x, 70), (x + 55, 70), (x + 125, 0), (x + 70, 0)], fill=INK)
    db.rectangle((0, 0, w - 1, 69), outline=INK, width=6)
    im.alpha_composite(base, (ox, oy - 66))
    # batedor aberto, girando na dobradiça da esquerda
    bat = base.transpose(Image.FLIP_LEFT_RIGHT)
    batr = bat.rotate(14, resample=Image.BICUBIC, expand=True, center=(0, 70))
    im.alpha_composite(batr, (ox - 6, oy - 66 - batr.height + 66))
    return _borda_branca(im.crop(im.getbbox()).rotate(-3, resample=Image.BICUBIC, expand=True), 14)


def postit():
    """8. Post-it amarelo colado com fita, letra de caneta (Permanent Marker)."""
    f = gt.F("permanent-marker", 84)
    f1 = gt.F("permanent-marker", 70)
    lado = 600
    im = Image.new("RGBA", (lado + 60, lado + 80))
    d = ImageDraw.Draw(im)
    ox, oy = 20, 40
    # sombra com a ponta de baixo levantada
    sm = Image.new("RGBA", im.size)
    ImageDraw.Draw(sm).polygon([(ox + 14, oy + 18), (ox + lado + 10, oy + 18), (ox + lado + 22, oy + lado + 26), (ox + 30, oy + lado + 8)], fill=(0, 0, 0, 90))
    im.alpha_composite(sm.filter(ImageFilter.GaussianBlur(10)))
    d.polygon([(ox, oy), (ox + lado, oy), (ox + lado, oy + lado - 40), (ox + lado - 50, oy + lado), (ox, oy + lado)], fill=(255, 236, 110))
    d.polygon([(ox + lado, oy + lado - 40), (ox + lado - 50, oy + lado), (ox + lado - 42, oy + lado - 46)], fill=(230, 200, 70))
    d.rectangle((ox, oy, ox + lado, oy + 50), fill=(250, 226, 90))
    for i, (t, cor) in enumerate([("O ESCÂNDALO", (220, 36, 46)), ("DO SR.", INK), ("VALDEMAR", INK)]):
        d.text((ox + lado / 2, oy + 170 + i * 135), t, font=f1 if i == 0 else f, fill=cor, anchor="mm")
    d.line([(ox + 70, oy + 222), (ox + lado - 70, oy + 216)], fill=(220, 36, 46), width=7)
    # fita adesiva em cima
    fita = Image.new("RGBA", (220, 64), (240, 240, 230, 170))
    fita = fita.rotate(-6, resample=Image.BICUBIC, expand=True)
    im.alpha_composite(fita, (ox + lado // 2 - 110, oy - 32))
    return im.rotate(4, resample=Image.BICUBIC, expand=True)


OPCOES = [("1  JORNAL EXTRA", manchete), ("2  FAIXA DE FITA", faixa), ("3  LETRAS DE REVISTA", revista),
          ("4  FITA AMARELA", fita), ("5  PLACA NEON", placa_neon), ("6  CAIXA DE GIBI", caixa_narracao),
          ("7  CLAQUETE", claquete), ("8  POST-IT", postit)]


CX = 1090  # bloco mais para o meio (a Dona fica no canto esquerdo)


def tela(peca):
    img = ta.burst(960, 540, 36, (116, 184, 236), (150, 206, 246), 0)
    dn = ta.dona_busto("sorriso", 0.62, janela=False)
    img.alpha_composite(dn, (330 - dn.width // 2, 1080 - dn.height + 20))
    img = ep.acabamento(img)
    prox = gc.lettering("PRÓXIMO CAPÍTULO:", 70, stroke=8, shadow=8, angle=3)
    img.alpha_composite(prox, (CX - prox.width // 2, 170 - prox.height // 2))
    k = min(1, 1000 / peca.width, 430 / peca.height)
    p = peca.resize((int(peca.width * k), int(peca.height * k)), Image.LANCZOS)
    img.alpha_composite(p, (CX - p.width // 2, 485 - p.height // 2))
    bt = ta.botao_inscrito(70)
    img.alpha_composite(bt, (CX - bt.width // 2, 800 - bt.height // 2))
    return img


def main(saida):
    cel = (640, 360)
    folha = Image.new("RGB", (cel[0] * 3 + 40, (cel[1] + 70) * 3 + 20), (255, 255, 255))
    d = ImageDraw.Draw(folha)
    fr = gt.F("bangers", 40)
    for i, (rot, fn) in enumerate(OPCOES):
        x, y = 10 + (i % 3) * (cel[0] + 10), 10 + (i // 3) * (cel[1] + 70)
        folha.paste(tela(fn()).convert("RGB").resize(cel, Image.LANCZOS), (x, y + 50))
        d.text((x + 6, y + 4), rot, font=fr, fill=INK)
        print(rot, flush=True)
    folha.save(saida)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "titulo-opcoes.png")
