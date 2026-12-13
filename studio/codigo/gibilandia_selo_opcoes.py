"""Opções do selo do episódio na abertura (folha para a dona escolher).
Cada função recebe (numero, titulo) e devolve uma peça RGBA."""
import random
import sys

from PIL import Image, ImageDraw, ImageFilter

import gibilandia_abertura as ga
import gibilandia_textos as gt
import gibilandia_titulo_opcoes as tto

INK = (20, 20, 24)
borda = tto._borda_branca


def _medida(txt, f):
    return ImageDraw.Draw(Image.new("RGB", (4, 4))).textlength(txt, font=f)


def pow_atual(numero, titulo):
    """1. O selo de agora (explosão vermelha e amarela)."""
    return ga.selo_episodio(numero, titulo, size=104)


def claquete(numero, titulo):
    """2. Claquete pequena, igual à do encerramento."""
    corpo, bat, dob = tto.claquete_partes(numero, titulo.upper(), "", w=700, topo=("GIBILÂNDIA CITY", f"EPISÓDIO {numero}"))
    return tto._cola_batedor(corpo, bat, dob, 12)


def placa_rua(numero, titulo):
    """3. Placa de rua verde, com o número do episódio numa placa menor em cima."""
    f = gt.F("bebas-neue", 120)
    fp = gt.F("bebas-neue", 56)
    txt = titulo.upper()
    w = int(_medida(txt, f) + 120)
    h = 170
    im = Image.new("RGBA", (w + 40, h + 150))
    d = ImageDraw.Draw(im)
    ox, oy = 20, 110
    d.rounded_rectangle((ox, oy, ox + w, oy + h), 22, fill=(30, 130, 80), outline=INK, width=6)
    d.rounded_rectangle((ox + 12, oy + 12, ox + w - 12, oy + h - 12), 14, outline=(255, 255, 255), width=5)
    d.text((ox + w / 2, oy + h / 2 + 4), txt, font=f, fill=(255, 255, 255), anchor="mm")
    ep_txt = f"EPISÓDIO {numero}"
    we = _medida(ep_txt, fp) + 60
    d.rounded_rectangle((ox + w / 2 - we / 2, 10, ox + w / 2 + we / 2, 96), 14, fill=(255, 214, 40), outline=INK, width=5)
    d.text((ox + w / 2, 54), ep_txt, font=fp, fill=INK, anchor="mm")
    d.rectangle((ox + w / 2 - 6, 96, ox + w / 2 + 6, oy), fill=(150, 150, 160), outline=INK, width=3)
    return borda(im.rotate(-3, resample=Image.BICUBIC, expand=True), 12)


def etiqueta(numero, titulo):
    """4. Etiqueta adesiva rosa (como o CITY): EPISÓDIO 1 pequeno e o título grande."""
    f = gt.F("luckiest-guy", 104)
    fp = gt.F("luckiest-guy", 50)
    txt = titulo.upper()
    w = int(_medida(txt, f) + 110)
    h = 230
    im = Image.new("RGBA", (w + 20, h + 20))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((10, 10, 10 + w, 10 + h), 46, fill=(240, 80, 150), outline=INK, width=7)
    tto._texto(d, (10 + w / 2, 70), f"EPISÓDIO {numero}", fp, (255, 236, 110), 5, sombra=4)
    tto._texto(d, (10 + w / 2, 160), txt, f, (255, 255, 255), 7, sombra=7)
    return borda(im.rotate(4, resample=Image.BICUBIC, expand=True), 20)


def faixa(numero, titulo):
    """5. Faixa de fita azul com pontas dobradas."""
    f = gt.F("luckiest-guy", 100)
    fp = gt.F("luckiest-guy", 46)
    txt = titulo.upper()
    w = int(_medida(txt, f) + 140)
    h = 220
    im = Image.new("RGBA", (w + 260, h + 60))
    d = ImageDraw.Draw(im)
    ox, oy = 130, 10
    for lado in (-1, 1):
        x0 = ox - 120 if lado < 0 else ox + w - 10
        y0, y1 = oy + 60, oy + h + 40
        corte = (x0, (y0 + y1) / 2) if lado < 0 else (x0 + 130, (y0 + y1) / 2)
        pts = [(x0, y0), (x0 + 130, y0), (x0 + 130, y1), (x0, y1)]
        pts = pts[:3] + [pts[3], corte] if lado < 0 else [pts[0], pts[1], corte, pts[2], pts[3]]
        d.polygon(pts, fill=(30, 70, 170), outline=INK, width=6)
    d.rounded_rectangle((ox, oy, ox + w, oy + h), 16, fill=(58, 111, 240), outline=INK, width=7)
    tto._texto(d, (ox + w / 2, oy + 55), f"EPISÓDIO {numero}", fp, (255, 214, 40), 5, sombra=4)
    tto._texto(d, (ox + w / 2, oy + 145), txt, f, (255, 255, 255), 7, sombra=7)
    return borda(im.rotate(-3, resample=Image.BICUBIC, expand=True), 14)


def postit(numero, titulo):
    """6. Post-it amarelo com fita, escrito à caneta."""
    f = gt.F("permanent-marker", 96)
    fp = gt.F("permanent-marker", 56)
    lado = 520
    im = Image.new("RGBA", (lado + 60, lado - 140))
    d = ImageDraw.Draw(im)
    ox, oy, alt = 20, 30, lado - 200
    sm = Image.new("RGBA", im.size)
    ImageDraw.Draw(sm).rectangle((ox + 12, oy + 16, ox + lado + 10, oy + alt + 14), fill=(0, 0, 0, 90))
    im.alpha_composite(sm.filter(ImageFilter.GaussianBlur(9)))
    d.rectangle((ox, oy, ox + lado, oy + alt), fill=(255, 236, 110))
    d.rectangle((ox, oy, ox + lado, oy + 40), fill=(250, 226, 90))
    d.text((ox + lado / 2, oy + 90), f"EPISÓDIO {numero}", font=fp, fill=(220, 36, 46), anchor="mm")
    d.text((ox + lado / 2, oy + 205), titulo.upper(), font=f, fill=INK, anchor="mm")
    fita = Image.new("RGBA", (200, 56), (240, 240, 230, 170)).rotate(-6, resample=Image.BICUBIC, expand=True)
    im.alpha_composite(fita, (ox + lado // 2 - 100, 0))
    return im.rotate(5, resample=Image.BICUBIC, expand=True)


def jornal(numero, titulo):
    """7. Recorte de jornal: etiqueta vermelha EPISÓDIO 1 e o título na letra de jornal."""
    f = gt.F("abril-fatface", 120)
    fe = gt.F("anton", 52)
    txt = titulo.upper()
    w = int(_medida(txt, f) + 120)
    im = Image.new("RGBA", (w, 300))
    d = ImageDraw.Draw(im)
    rnd = random.Random(4)
    pts = [(x, rnd.randint(0, 10)) for x in range(0, w + 1, 18)] + [(x, 290 - rnd.randint(0, 10)) for x in range(w, -1, -18)]
    d.polygon(pts, fill=(246, 240, 222))
    for y in (250, 268):
        d.line([(40, y), (w - 40, y)], fill=(170, 165, 150), width=6)
    et = f"EPISÓDIO {numero}"
    we = _medida(et, fe)
    d.rectangle((30, 22, 80 + we, 92), fill=(220, 36, 46))
    d.text((55 + we / 2, 57), et, font=fe, fill=(255, 255, 255), anchor="mm")
    d.text((w / 2, 175), txt, font=f, fill=INK, anchor="mm")
    return borda(im.rotate(3, resample=Image.BICUBIC, expand=True), 14)


OPCOES = [("1  EXPLOSÃO (A DE AGORA)", pow_atual), ("2  CLAQUETE", claquete), ("3  PLACA DE RUA", placa_rua),
          ("4  ETIQUETA ROSA", etiqueta), ("5  FAIXA AZUL", faixa), ("6  POST-IT", postit), ("7  JORNAL", jornal)]


def ajusta(p, larg=700, alt=320):
    k = min(1.0, larg / p.width, alt / p.height)
    return p.resize((int(p.width * k), int(p.height * k)), Image.LANCZOS)


def main(saida, numero=1, titulo="A casa 12"):
    cel = (640, 360)
    cols = 3
    linhas = (len(OPCOES) + cols - 1) // cols
    folha = Image.new("RGB", (cel[0] * cols + 40, (cel[1] + 60) * linhas + 20), (255, 255, 255))
    d = ImageDraw.Draw(folha)
    fr = gt.F("bangers", 40)
    for i, (rot, fn) in enumerate(OPCOES):
        selo = ajusta(fn(numero, titulo)) if i else None
        f = ga.abertura(numero, titulo, selo=selo)[0]
        quadro = f(7.5, ga.DUR).convert("RGB").resize(cel, Image.LANCZOS)
        x, y = 10 + (i % cols) * (cel[0] + 10), 10 + (i // cols) * (cel[1] + 60)
        folha.paste(quadro, (x, y + 50))
        d.text((x + 6, y + 4), rot, font=fr, fill=INK)
        print(rot, flush=True)
    folha.save(saida)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "selo-opcoes.png")
