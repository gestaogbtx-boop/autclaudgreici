"""Duas opções de letreiro do Gibizeira, a partir das referências da dona (18/12/2026):
A = placa vermelha com moldura dourada de lâmpadas e as letras de GIBIZEIRA em bolinhas em cima;
B = placa branca de teatro, com topo em arco, estrelinhas e o nome entre dois fios.
Só gera as imagens de teste (não muda o episódio)."""
import os
import sys

from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gibilandia_ep07_cenas as c7  # noqa: E402

INK = c7.INK
OURO, OURO_ESC = (246, 186, 60), (200, 130, 30)
LUZ = (255, 240, 170)


def estrela(d, cx, cy, r, cor):
    import math
    pts = []
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5
        rr = r if k % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(pts, fill=cor)


def lampadas_em(d, pts, r=11):
    for k, (x, y) in enumerate(pts):
        d.ellipse([x - r, y - r, x + r, y + r], fill=LUZ if k % 3 else (255, 255, 255), outline=OURO_ESC, width=3)


def contorno(poly, passo):
    """Pontos espaçados ao longo de um polígono fechado."""
    import math
    out = []
    for (xa, ya), (xb, yb) in zip(poly, poly[1:] + poly[:1]):
        n = max(1, int(math.hypot(xb - xa, yb - ya) / passo))
        out += [(xa + (xb - xa) * i / n, ya + (yb - ya) * i / n) for i in range(n)]
    return out


def opcao_a(img, box=(70, 70, 700, 360)):
    x0, y0, x1, y1 = box
    cx = (x0 + x1) / 2
    d = ImageDraw.Draw(img)
    top, bot = y0 + 70, y1 - 10
    ext = [(x0 + 20, top), (x1 - 20, top), (x1 + 10, (top + bot) / 2 - 20), (x1 - 40, bot), (x0 + 40, bot), (x0 - 10, (top + bot) / 2 - 20)]
    d.polygon(ext, fill=OURO, outline=INK, width=6)
    m = 26
    inn = [(x0 + 20 + m, top + m), (x1 - 20 - m, top + m), (x1 + 10 - m, (top + bot) / 2 - 20), (x1 - 40 - m * 0.6, bot - m), (x0 + 40 + m * 0.6, bot - m), (x0 - 10 + m, (top + bot) / 2 - 20)]
    d.polygon(inn, fill=(200, 30, 44), outline=OURO_ESC, width=4)
    lampadas_em(d, contorno(ext, 46)[::1], r=9)
    # GIBIZEIRA em bolinhas douradas no alto
    letras = "GIBIZEIRA"
    rr = 31
    passo = 2 * rr + 4
    xs = [cx + (i - (len(letras) - 1) / 2) * passo for i in range(len(letras))]
    for x, ch in zip(xs, letras):
        d.ellipse([x - rr, top - rr - 4, x + rr, top + rr - 4], fill=(255, 232, 150), outline=OURO_ESC, width=5)
        d.text((x, top - 4), ch, font=c7._f(40), fill=(170, 20, 34), anchor="mm")
    cy = (top + bot) / 2 + 22
    d.text((cx + 3, cy + 4), "TITO SHOW", font=c7._f(84), fill=(120, 10, 24), anchor="mm")
    d.text((cx, cy), "TITO SHOW", font=c7._f(84), fill=(255, 236, 220), anchor="mm")
    for sx in (-1, 1):
        estrela(d, cx + sx * 262, cy, 16, (255, 236, 220))


def opcao_b(img, box=(70, 70, 700, 360)):
    x0, y0, x1, y1 = box
    cx = (x0 + x1) / 2
    d = ImageDraw.Draw(img)
    arco = 56
    corpo_top = y0 + arco + 10

    def forma(m, mx):
        m.rounded_rectangle([x0 + mx, corpo_top + mx, x1 - mx, y1 - mx], 30, fill=255)
        m.chord([cx - 150 + mx, y0 + mx, cx + 150 - mx, corpo_top + 2 * arco - mx], 180, 360, fill=255)
    # moldura dourada e o painel branco
    for mx, cor in ((0, INK), (6, OURO), (30, INK), (34, (252, 250, 244))):
        L = Image.new("L", img.size)
        forma(ImageDraw.Draw(L), mx)
        img.paste(cor, (0, 0), L)
    d = ImageDraw.Draw(img)
    pts = [(x, corpo_top + 18) for x in range(x0 + 40, int(cx) - 150, 44)] + [(x, corpo_top + 18) for x in range(int(cx) + 170, x1 - 20, 44)]
    import math
    pts += [(cx + 132 * math.cos(a), corpo_top + arco + 4 - (arco + 50) * math.sin(a)) for a in [math.pi * (0.1 + 0.8 * i / 6) for i in range(7)]]
    pts += [(x1 - 18, y) for y in range(corpo_top + 60, y1 - 20, 44)] + [(x0 + 18, y) for y in range(corpo_top + 60, y1 - 20, 44)]
    pts += [(x, y1 - 18) for x in range(x0 + 40, x1 - 20, 44)]
    lampadas_em(d, pts, r=10)
    for k, dx in enumerate((-70, -36, 0, 36, 70)):
        estrela(d, cx + dx, corpo_top + 30 - (14 if dx == 0 else 0), 20 if dx == 0 else 14, INK)
    d.text((cx, corpo_top + 82), "TITO SHOW", font=c7._f(34), fill=(70, 70, 80), anchor="mm")
    d.line([(x0 + 90, corpo_top + 108), (x1 - 90, corpo_top + 108)], fill=(170, 170, 180), width=3)
    d.text((cx + 3, corpo_top + 166), "GIBIZEIRA", font=c7._f(92), fill=(130, 14, 26), anchor="mm")
    d.text((cx, corpo_top + 162), "GIBIZEIRA", font=c7._f(92), fill=(214, 30, 44), anchor="mm")
    d.line([(x0 + 90, corpo_top + 222), (x1 - 90, corpo_top + 222)], fill=(170, 170, 180), width=3)


if __name__ == "__main__":
    base = c7.fundo_palco
    saida = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "gibilandia", "ep07", "prints")
    vistas = []
    for nome, f in (("A", opcao_a), ("B", opcao_b)):
        img = c7.fundo_palco(placa=False)
        f(img, (70, 60, 720, 380))
        img.convert("RGB").save(os.path.join(saida, f"letreiro-opcao-{nome}.png"))
        vistas.append(img.crop((0, 0, 960, 540)))
    S = Image.new("RGB", (1940, 540), "white")
    for i, v in enumerate(vistas):
        S.paste(v.convert("RGB"), (i * 980, 0))
    S.save(os.path.join(saida, "letreiro-opcoes-A-e-B.png"))
    print("ok")
