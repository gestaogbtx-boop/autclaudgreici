"""Banner do Gibilândia City v6, a partir da referência da dona (13/12/2026):
cidade colorida da v4, Dona Gibi de corpo inteiro na calçada (acenando, mão na cintura),
a casa dela à esquerda com ela também na janela, GIBILÂNDIA com borda de adesivo,
etiqueta vermelha CITY e botão INSCREVA-SE à direita.

Uso: python3 gibilandia_banner_v6.py <pasta_de_saida>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402
from PIL import Image, ImageDraw, ImageFilter, ImageFont  # noqa: E402
import gibilandia_canal as gc  # noqa: E402

INK = gc.INK
BW, BH = gc.BW, gc.BH
SAFE = gc.SAFE
CHAO = BH - 190  # calçada
SKIN = (240, 196, 165)
TEAL = (64, 168, 168)
SAIA = (142, 112, 196)


def ceu_e_cidade():
    sky = np.linspace(0, 1, BH)[:, None]
    top, bot = np.array([88, 172, 236]), np.array([150, 206, 246])
    g = top * (1 - sky) + bot * sky
    img = Image.fromarray(np.broadcast_to(g[:, None, :], (BH, BW, 3)).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(img)
    d.ellipse([2090, 110, 2300, 320], fill=(255, 220, 70), outline=INK, width=8)
    for cx, cy, s in [(230, 190, 1.0), (1040, 170, 0.95), (1720, 290, 1.0), (2400, 420, 0.85)]:
        for dx, dy, r in [(-80, 20, 70), (0, -10, 90), (85, 20, 70)]:
            d.ellipse([cx + (dx - r) * s, cy + (dy - r) * s, cx + (dx + r) * s, cy + (dy + r) * s], fill=(252, 252, 248), outline=INK, width=6)
        d.rectangle([cx - 130 * s, cy + 10 * s, cx + 130 * s, cy + 70 * s], fill=(252, 252, 248))
        d.line([(cx - 150 * s, cy + 90 * s), (cx + 155 * s, cy + 90 * s)], fill=INK, width=6)
    cores = [(246, 120, 100), (120, 196, 140), (170, 140, 220), (240, 150, 190), (110, 170, 230), (250, 200, 90)]
    x, k = 330, 0
    while x < BW:
        w = 230 + (k * 53) % 90
        h = 430 + (k * 71) % 200
        gc.predio(d, x, CHAO - h, w, h, cores[k % len(cores)], telhado="caixa" if k % 3 == 1 else None)
        x += w + 18
        k += 1
    # rua e calçada
    d.rectangle([0, CHAO + 40, BW, BH], fill=(80, 82, 96), outline=INK, width=7)
    for xx in range(40, BW, 220):
        d.rectangle([xx, BH - 80, xx + 110, BH - 66], fill=(255, 220, 90))
    d.rectangle([0, CHAO, BW, CHAO + 40], fill=(214, 210, 200), outline=INK, width=6)
    for xx in range(0, BW, 300):
        d.line([(xx, CHAO), (xx, CHAO + 40)], fill=INK, width=4)
    return img


def casa(img, dona):
    d = ImageDraw.Draw(img)
    hx, hy, hw = 30, 560, 330
    d.rectangle([hx, hy, hx + hw, CHAO], fill=(250, 200, 90), outline=INK, width=8)
    d.polygon([(hx - 25, hy), (hx + hw / 2, hy - 130), (hx + hw + 25, hy)], fill=(222, 56, 50), outline=INK, width=8)
    win = (hx + 50, hy + 60, hx + hw - 50, hy + 300)
    d.rectangle(win, fill=(92, 74, 104), outline=INK, width=8)
    d.line([((win[0] + win[2]) / 2, win[1]), ((win[0] + win[2]) / 2, win[3])], fill=(250, 248, 240), width=10)
    d.line([(win[0], (win[1] + win[3]) / 2), (win[2], (win[1] + win[3]) / 2)], fill=(250, 248, 240), width=10)
    cw = (win[2] - win[0]) * 0.32
    d.polygon([(win[0], win[1]), (win[0] + cw, win[1]), (win[0] + cw * 0.35, win[3]), (win[0], win[3])], fill=(242, 120, 160), outline=INK)
    d.polygon([(win[2], win[1]), (win[2] - cw, win[1]), (win[2] - cw * 0.35, win[3]), (win[2], win[3])], fill=(242, 120, 160), outline=INK)
    d.rectangle(win, outline=(250, 248, 240), width=12)
    d.rectangle(win, outline=INK, width=5)
    # toldinho vermelho com bico
    ty = win[3] + 6
    d.rectangle([win[0] - 20, ty, win[2] + 20, ty + 26], fill=(214, 50, 50), outline=INK, width=5)
    for x in range(win[0] - 20, win[2] + 20, 30):
        d.pieslice([x, ty + 10, x + 30, ty + 40], 0, 180, fill=(214, 50, 50), outline=INK, width=4)
    d.rectangle([hx + 110, CHAO - 210, hx + 220, CHAO], fill=(150, 90, 50), outline=INK, width=7)
    d.ellipse([hx + 195, CHAO - 115, hx + 207, CHAO - 103], fill=(250, 210, 90))


def membro(d, pts, larg, cor):
    for w, c in ((larg + 14, INK), (larg, cor)):
        d.line(pts, fill=c, width=w, joint="curve")
        for p in pts:
            d.ellipse([p[0] - w / 2, p[1] - w / 2, p[0] + w / 2, p[1] + w / 2], fill=c)


def luvinha(img, cx, cy, ang, dedao=1, escala=1.0):
    """Mão estilo luvinha: dedos juntos numa forma só e o polegar separado, contorno único."""
    s = escala
    lay = Image.new("L", (240, 240))
    md = ImageDraw.Draw(lay)
    md.rounded_rectangle([120 - 34 * s, 120 - 70 * s, 120 + 34 * s, 120 + 30 * s], int(30 * s), fill=255)
    tx = 120 + dedao * 36 * s
    md.ellipse([tx - 17 * s, 120 - 18 * s, tx + 17 * s, 120 + 26 * s], fill=255)
    lay = lay.rotate(ang, resample=Image.BICUBIC)
    m = Image.new("L", img.size)
    m.paste(lay, (int(cx - 120), int(cy - 120)))
    img.paste(Image.new("RGBA", img.size, INK), mask=m.filter(ImageFilter.MaxFilter(11)))
    img.paste(Image.new("RGBA", img.size, SKIN + (255,)), mask=m)


def dona_inteira(img, dona):
    sc = 0.5
    ox, oy = 392, 396

    def B(x, y):
        return ox + (x - 180) * sc, oy + (y - 440) * sc
    d = ImageDraw.Draw(img)
    l, r = B(300, 0)[0], B(800, 0)[0]
    topo = B(0, 1250)[1]
    cint = 965
    # pernas e sapatos
    for lx in (585 - 70, 665 - 70):
        d.rectangle([lx, 1080, lx + 34, CHAO - 26], fill=SKIN, outline=INK, width=6)
        d.ellipse([lx - 22, CHAO - 40, lx + 46, CHAO - 2], fill=INK)
    # saia rodada
    d.polygon([(l + 22, cint), (r - 22, cint), (r + 6, 1110), (l - 6, 1110)], fill=SAIA, outline=INK, width=7)
    d.line([(l + 60, cint + 20), (l + 40, 1100)], fill=(112, 86, 160), width=5)
    d.line([(r - 60, cint + 20), (r - 40, 1100)], fill=(112, 86, 160), width=5)
    # casaquinho verde-água com flores
    d.polygon([(l, topo), (r, topo), (r - 18, cint + 12), (l + 18, cint + 12)], fill=TEAL, outline=INK, width=7)
    mid = (l + r) / 2
    # blusa branca por baixo do casaquinho aberto
    d.polygon([(mid - 34, topo + 4), (mid + 34, topo + 4), (mid + 26, cint + 8), (mid - 26, cint + 8)], fill=(250, 246, 236), outline=INK, width=5)
    for k in range(3):
        y = topo + 70 + k * 45
        d.ellipse([mid - 6, y - 6, mid + 6, y + 6], fill=(200, 190, 175), outline=INK, width=2)
    for fx, fy in ((l + 40, topo + 60), (r - 50, topo + 110), (l + 70, topo + 140), (r - 30, cint - 20), (l + 30, cint - 30)):
        for a in range(5):
            import math
            px, py = fx + 9 * math.cos(a * 1.256), fy + 9 * math.sin(a * 1.256)
            d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=(242, 120, 160))
        d.ellipse([fx - 5, fy - 5, fx + 5, fy + 5], fill=(255, 220, 90))
    # braço do leitor-esquerdo: mão na cintura
    membro(d, [(l + 14, topo + 30), (l - 62, topo + 95), (l + 10, cint - 10)], 46, TEAL)
    luvinha(img, l + 22, cint - 8, 115, dedao=1, escala=0.75)
    # braço do leitor-direito: acenando
    d = ImageDraw.Draw(img)
    membro(d, [(r - 14, topo + 30), (r + 52, topo - 30), (r + 58, topo - 110)], 46, TEAL)
    luvinha(img, r + 62, topo - 150, -8, dedao=1, escala=0.85)
    # cabeça e gola (desenho aprovado da Dona Gibi), por cima do corpo
    crop = dona.crop((180, 440, 900, 1272))
    crop = crop.resize((int(crop.width * sc), int(crop.height * sc)), Image.LANCZOS)
    img.alpha_composite(crop, (ox, oy))
    return B


def titulo(texto, size, angle=3):
    """GIBILÂNDIA: amarelo descendo para laranja, contorno preto, borda branca de adesivo e fio preto."""
    f = ImageFont.truetype(gc.FONT_IT, size)
    pad = 80
    w, h = int(f.getlength(texto)) + 2 * pad, size + 2 * pad
    m = Image.new("L", (w, h))
    ImageDraw.Draw(m).text((w / 2, h / 2), texto, font=f, fill=255, anchor="mm")
    preto = m.filter(ImageFilter.MaxFilter(25))
    branco = preto.filter(ImageFilter.MaxFilter(23)).filter(ImageFilter.GaussianBlur(2)).point(lambda v: 255 if v > 100 else 0)
    fio = branco.filter(ImageFilter.MaxFilter(9))
    out = Image.new("RGBA", (w + 20, h + 20))

    def cam(mask, cor, off=(0, 0)):
        c = Image.new("RGBA", (w, h), cor)
        c.putalpha(mask)
        out.alpha_composite(c, off)
    cam(fio.point(lambda v: v * 0.45), INK, (14, 16))
    cam(fio, INK)
    cam(branco, (255, 255, 255))
    cam(preto, INK)
    # sombra 3D dentro do contorno
    sh = Image.new("L", (w, h))
    sh.paste(m, (8, 9))
    cam(sh, (120, 60, 20))
    grad = np.zeros((h, w, 4), np.uint8)
    t = np.clip((np.arange(h) - (h / 2 - size * 0.45)) / (size * 0.9), 0, 1)[:, None]
    top, bot = np.array([255, 222, 40]), np.array([246, 134, 24])
    grad[..., :3] = (top * (1 - t) + bot * t)[:, None, :].astype(np.uint8).repeat(w, axis=1) if False else (top * (1 - t) + bot * t)[:, :, None].transpose(0, 2, 1).repeat(w, axis=1).astype(np.uint8)
    grad[..., 3] = np.array(m)
    out.alpha_composite(Image.fromarray(grad))
    return out.rotate(angle, resample=Image.BICUBIC, expand=True)


def etiqueta(texto, size=78, angle=4):
    f = ImageFont.truetype(gc.FONT, size)
    tw = int(f.getlength(texto))
    w, h = tw + 70, size + 46
    pad = 30
    lay = Image.new("RGBA", (w + 2 * pad + 14, h + 2 * pad + 14))
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle([pad - 16 + 14, pad - 16 + 14, pad + w + 16 + 14, pad + h + 16 + 14], 20, fill=INK + (115,))
    d.rounded_rectangle([pad - 16, pad - 16, pad + w + 16, pad + h + 16], 20, fill=INK)
    d.rounded_rectangle([pad - 11, pad - 11, pad + w + 11, pad + h + 11], 17, fill=(255, 255, 255))
    d.rounded_rectangle([pad, pad, pad + w, pad + h], 10, fill=(222, 34, 40), outline=INK, width=5)
    d.text((pad + w / 2, pad + h / 2 + 2), texto, font=f, fill=(255, 255, 255), anchor="mm")
    return lay.rotate(angle, resample=Image.BICUBIC, expand=True)


def botao(size=40):
    f = ImageFont.truetype(gc.FONT, size)
    tw = int(f.getlength("INSCREVA-SE"))
    w, h = tw + 130, size + 56
    pad = 14
    lay = Image.new("RGBA", (w + 2 * pad + 12, h + 2 * pad + 12))
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle([pad - 10 + 12, pad - 10 + 12, pad + w + 10 + 12, pad + h + 10 + 12], h // 2 + 10, fill=INK + (115,))
    d.rounded_rectangle([pad - 10, pad - 10, pad + w + 10, pad + h + 10], h // 2 + 10, fill=INK)
    d.rounded_rectangle([pad - 4, pad - 4, pad + w + 4, pad + h + 4], h // 2 + 4, fill=(255, 255, 255))
    d.rounded_rectangle([pad + 2, pad + 2, pad + w - 2, pad + h - 2], h // 2, fill=(232, 30, 30))
    bx, by = pad + 52, pad + h / 2
    d.pieslice([bx - 20, by - 24, bx + 20, by + 16], 180, 360, fill=(255, 255, 255))
    d.rectangle([bx - 20, by - 4, bx + 20, by + 10], fill=(255, 255, 255))
    d.rectangle([bx - 26, by + 9, bx + 26, by + 15], fill=(255, 255, 255))
    d.ellipse([bx - 7, by + 14, bx + 7, by + 26], fill=(255, 255, 255))
    d.text((pad + 92 + tw / 2, pad + h / 2 + 1), "INSCREVA-SE", font=f, fill=(255, 255, 255), anchor="mm")
    return lay


def banner(dona):
    img = ceu_e_cidade()
    casa(img, dona)
    dona_inteira(img, dona)
    img = gc.halftone(img, period=12, forca=0.12, satur=1.15)  # textura leve, como a referência
    t = titulo("GIBILÂNDIA", 124, angle=3)
    tx, ty = 1250, 650
    img.alpha_composite(t, (tx - t.width // 2, ty - t.height // 2))
    e = etiqueta("CITY", 74, angle=4)
    img.alpha_composite(e, (tx + 270 - e.width // 2, ty + 160 - e.height // 2))
    b = botao(36)
    img.alpha_composite(b, (1870 - b.width // 2, 655 - b.height // 2))
    return img


def main(out):
    os.makedirs(out, exist_ok=True)
    import dona_gibi as dg
    dona = dg.dona_gibi(fundo=False)
    b = banner(dona)
    b.convert("RGB").save(f"{out}/gibilandia-banner.png")
    prev = b.copy()
    ImageDraw.Draw(prev).rectangle(SAFE, outline=(255, 0, 0), width=6)
    prev.convert("RGB").resize((1280, 720)).save(f"{out}/gibilandia-banner-area-segura.png")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
