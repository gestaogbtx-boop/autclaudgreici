"""Banner do Gibilândia City, versão pop art (referência enviada pela dona em 13/12/2026).

Explosão amarela e laranja, cidade retrô com torres-agulha, cúpulas e palmeiras, discos voadores,
piso xadrez em perspectiva, Dona Gibi apontando para o nome, GIBILÂNDIA em arco, etiqueta CITY
e botão INSCREVA-SE. 2560x1440, com o que importa na área do celular (x 507-2053, y 508-931).

Uso: python3 gibilandia_banner.py <pasta_de_saida>
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402
from PIL import Image, ImageDraw, ImageFilter, ImageFont  # noqa: E402
import gibilandia_canal as gc  # noqa: E402
from fonte_local import fonte  # noqa: E402

INK = gc.INK
BW, BH = 2560, 1440
SAFE = (507, 508, 2053, 931)
HOR = 1235  # onde começa o piso xadrez
SKIN = (240, 196, 165)
TEAL, PINK, CREAM, YEL, CORAL = (52, 160, 160), (236, 92, 128), (250, 238, 212), (250, 206, 70), (240, 120, 96)
SERIF = fonte("/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf")


def nuvem(img, cx, cy, s):
    lay = Image.new("RGBA", img.size)
    d = ImageDraw.Draw(lay)
    bolas = [(-150, 30, 80), (-60, -20, 110), (60, -40, 120), (170, 20, 85), (0, 40, 90)]
    for dx, dy, r in bolas:
        d.ellipse([cx + (dx - r) * s, cy + (dy - r) * s, cx + (dx + r) * s, cy + (dy + r) * s], fill=INK)
    m = lay.split()[3]
    fill = m.filter(ImageFilter.MinFilter(13))
    base = Image.new("RGBA", img.size, CREAM)
    pts = ImageDraw.Draw(base)
    for y in range(0, img.size[1], 18):  # pontinhos de retícula na parte de baixo da nuvem
        for x in range((y // 18) % 2 * 9, img.size[0], 18):
            if y > cy + 10 * s:
                pts.ellipse([x - 4, y - 4, x + 4, y + 4], fill=INK)
    img.alpha_composite(Image.composite(Image.new("RGBA", img.size, INK), Image.new("RGBA", img.size, (0, 0, 0, 0)), m))
    lay2 = Image.new("RGBA", img.size, (0, 0, 0, 0))
    lay2.paste(base, mask=fill)
    img.alpha_composite(lay2)


def disco(s=1.0, ang=0):
    w, h = int(300 * s), int(170 * s)
    lay = Image.new("RGBA", (w, h))
    d = ImageDraw.Draw(lay)
    cx, cy = w / 2, h * 0.58
    o = max(4, int(6 * s))
    d.ellipse([cx - 70 * s, cy - 95 * s, cx + 70 * s, cy + 20 * s], fill=(110, 205, 205), outline=INK, width=o)
    d.ellipse([cx - 40 * s, cy - 80 * s, cx - 10 * s, cy - 55 * s], fill=(220, 250, 250))
    d.ellipse([cx - 75 * s, cy + 5 * s, cx + 75 * s, cy + 45 * s], fill=(70, 80, 90), outline=INK, width=o)
    d.ellipse([cx - 145 * s, cy - 28 * s, cx + 145 * s, cy + 30 * s], fill=(176, 180, 190), outline=INK, width=o)
    for k in range(-4, 5):
        x = cx + k * 30 * s
        d.ellipse([x - 8 * s, cy - 4 * s, x + 8 * s, cy + 10 * s], fill=(255, 220, 60), outline=INK, width=max(2, int(3 * s)))
    return lay.rotate(ang, resample=Image.BICUBIC, expand=True)


def janelas(d, x0, y0, x1, y1, cor, passo=(26, 30)):
    esc = tuple(int(c * 0.62) for c in cor)
    for y in range(int(y0) + 18, int(y1) - 10, passo[1]):
        for x in range(int(x0) + 12, int(x1) - 18, passo[0]):
            d.rectangle([x, y, x + 12, y + 16], fill=esc)


def torre(d, x, w, h, cor, ponta=True):
    top = HOR - h
    d.rectangle([x, top, x + w, HOR], fill=cor, outline=INK, width=6)
    janelas(d, x, top, x + w, HOR, cor)
    if ponta:
        d.polygon([(x + w * 0.25, top), (x + w * 0.5, top - 90), (x + w * 0.75, top)], fill=cor, outline=INK, width=6)
        d.line([(x + w / 2, top - 90), (x + w / 2, top - 160)], fill=INK, width=6)


def agulha(d, cx, h, cor):
    top = HOR - h
    d.rectangle([cx - 14, top, cx + 14, HOR], fill=(230, 220, 200), outline=INK, width=5)
    d.polygon([(cx - 40, HOR), (cx - 14, top + 120), (cx + 14, top + 120), (cx + 40, HOR)], fill=(230, 220, 200), outline=INK, width=5)
    d.ellipse([cx - 95, top - 30, cx + 95, top + 30], fill=cor, outline=INK, width=6)
    d.rectangle([cx - 70, top - 30, cx + 70, top - 8], fill=cor)
    d.ellipse([cx - 70, top - 62, cx + 70, top - 10], fill=(250, 238, 212), outline=INK, width=6)
    d.line([(cx, top - 62), (cx, top - 170)], fill=INK, width=6)


def cupula(d, cx, w, h, cor, cor2):
    top = HOR - h
    d.rectangle([cx - w / 2, top, cx + w / 2, HOR], fill=cor2, outline=INK, width=6)
    janelas(d, cx - w / 2, top, cx + w / 2, HOR, cor2, (30, 34))
    d.pieslice([cx - w / 2 + 10, top - w / 2 + 20, cx + w / 2 - 10, top + w / 2 - 20], 180, 360, fill=cor, outline=INK, width=6)
    for k in range(-2, 3):
        d.line([(cx + k * w / 7, top), (cx + k * w / 12, top - w / 2 + 30)], fill=INK, width=3)


def palmeira(d, x, h, flip=1):
    pts = [(x + flip * 40 * math.sin(t / 10 * 1.4), HOR - h * t / 10) for t in range(11)]
    d.line(pts, fill=INK, width=22, joint="curve")
    tx, ty = pts[-1]
    for a in (-170, -140, -112, -68, -40, -10):
        r = math.radians(a)
        folha = []
        for t in range(11):
            L = 130 * t / 10
            folha.append((tx + L * math.cos(r), ty + L * math.sin(r) + 0.0032 * L * L))
        for k, wdt in enumerate((24, 20, 15, 10)):
            d.line(folha[k * 2:], fill=INK, width=wdt, joint="curve")
    d.ellipse([tx - 18, ty - 18, tx + 18, ty + 18], fill=INK)


def piso(img):
    d = ImageDraw.Draw(img)
    vx, vy = 1280, 560
    n_lin = 9
    ys = [HOR + (BH - HOR) * ((k / n_lin) ** 1.5) for k in range(n_lin + 1)]
    xb = list(range(-3200, 5800, 190))

    def xat(xbot, y):
        return vx + (xbot - vx) * (y - vy) / (BH - vy)
    for k in range(n_lin):
        ya, yb = ys[k], ys[k + 1]
        for i in range(len(xb) - 1):
            cor = INK if (i + k) % 2 else CREAM
            d.polygon([(xat(xb[i], ya), ya), (xat(xb[i + 1], ya), ya), (xat(xb[i + 1], yb), yb), (xat(xb[i], yb), yb)], fill=cor)
    d.line([(0, HOR), (BW, HOR)], fill=INK, width=8)


def nome_em_arco(img, texto, cx, cy, size, R, track=4):
    f = ImageFont.truetype(gc.FONT_IT, size)
    larg = [f.getlength(c) + track for c in texto]
    total = sum(larg)
    pos, s = [], -total / 2
    for c, w in zip(texto, larg):
        mid = s + w / 2
        phi = mid / R
        pos.append((c, cx + R * math.sin(phi), cy + R * (1 - math.cos(phi)), -math.degrees(phi)))
        s += w
    st, sh = 16, (12, 16)

    def letra(c, ang, fill, stroke):
        pad = size
        lay = Image.new("RGBA", (pad * 2, pad * 2))
        ImageDraw.Draw(lay).text((pad, pad), c, font=f, fill=fill, anchor="mm", stroke_width=stroke, stroke_fill=fill)
        return lay.rotate(ang, resample=Image.BICUBIC)
    for camada in ("sombra", "contorno", "miolo", "brilho"):
        for c, x, y, ang in pos:
            if camada == "sombra":
                L, dx, dy = letra(c, ang, INK, st + 4), sh[0], sh[1]
            elif camada == "contorno":
                L, dx, dy = letra(c, ang, INK, st), 0, 0
            elif camada == "miolo":
                L, dx, dy = letra(c, ang, (255, 214, 30), 0), 0, 0
            else:  # faixa laranja na parte de baixo de cada letra, como nas letras de gibi
                full = letra(c, ang, (246, 150, 30), 0)
                a = np.array(full)
                yy = np.arange(a.shape[0])[:, None]
                a[..., 3] = np.where(yy > a.shape[0] * 0.56, a[..., 3], 0)
                L, dx, dy = Image.fromarray(a), 0, 0
            img.alpha_composite(L, (int(x - L.width / 2 + dx), int(y - L.height / 2 + dy)))


def etiqueta_city(ang=7):
    f = ImageFont.truetype(SERIF, 110)
    tw = int(f.getlength("CITY"))
    w, h = tw + 110, 170
    pad = 40
    lay = Image.new("RGBA", (w + 2 * pad, h + 2 * pad))
    d = ImageDraw.Draw(lay)
    # adesivo: fio preto, borda branca grossa e o papel creme
    d.rounded_rectangle([pad - 20, pad - 20, pad + w + 20, pad + h + 20], 22, fill=INK)
    d.rounded_rectangle([pad - 13, pad - 13, pad + w + 13, pad + h + 13], 18, fill=(255, 255, 255))
    d.rounded_rectangle([pad, pad, pad + w, pad + h], 10, fill=(246, 232, 198))
    tinta = Image.new("RGBA", lay.size)
    t = ImageDraw.Draw(tinta)
    t.rounded_rectangle([pad + 12, pad + 12, pad + w - 12, pad + h - 12], 8, outline=(200, 34, 40), width=6)
    t.text((pad + w / 2, pad + h / 2 + 4), "CITY", font=f, fill=(200, 34, 40), anchor="mm")
    a = np.array(tinta)
    rng = np.random.default_rng(3)
    falha = rng.random(a.shape[:2]) < 0.12
    a[..., 3] = np.where(falha, a[..., 3] * 0.2, a[..., 3]).astype(np.uint8)
    lay.alpha_composite(Image.fromarray(a))
    sombra = Image.new("RGBA", (lay.width + 14, lay.height + 14))
    m = lay.split()[3].point(lambda v: v * 0.6)
    s = Image.new("RGBA", lay.size, INK)
    s.putalpha(m)
    sombra.alpha_composite(s, (14, 14))
    sombra.alpha_composite(lay, (0, 0))
    return sombra.rotate(ang, resample=Image.BICUBIC, expand=True)


def botao(size=60):
    f = ImageFont.truetype(gc.FONT_IT, size)
    tw = int(f.getlength("INSCREVA-SE"))
    w, h = tw + 170, size + 50
    pad = 20
    lay = Image.new("RGBA", (w + 2 * pad + 14, h + 2 * pad + 14))
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle([pad + 14, pad + 14, pad + w + 14, pad + h + 14], 22, fill=INK)
    d.rounded_rectangle([pad - 8, pad - 8, pad + w + 8, pad + h + 8], 26, fill=INK)
    d.rounded_rectangle([pad - 2, pad - 2, pad + w + 2, pad + h + 2], 22, fill=(255, 255, 255))
    d.rounded_rectangle([pad + 8, pad + 8, pad + w - 8, pad + h - 8], 16, fill=(222, 32, 36))
    d.text((pad + 50 + tw / 2, pad + h / 2 + 2), "INSCREVA-SE", font=f, fill=(255, 255, 255), anchor="mm",
           stroke_width=4, stroke_fill=INK)
    ax, ay = pad + w - 70, pad + h / 2
    seta = [(ax - 30, ay - 10), (ax, ay - 10), (ax, ay - 28), (ax + 32, ay), (ax, ay + 28), (ax, ay + 10), (ax - 30, ay + 10)]
    d.polygon(seta, fill=(255, 255, 255), outline=INK, width=4)
    return lay


def dona_apontando(dona, img):
    """Cola a Dona Gibi do peito para cima e desenha o braço erguido apontando para o nome."""
    sc = 0.66
    crop = dona.crop((180, 440, 900, 1385))
    tira = crop.crop((0, crop.height - 4, crop.width, crop.height))
    alto = int((HOR + 30 - 395) / sc) - crop.height
    corpo = Image.new("RGBA", (crop.width, crop.height + alto))
    corpo.paste(crop, (0, 0))
    corpo.paste(tira.resize((crop.width, alto)), (0, crop.height))
    crop = corpo.resize((int(corpo.width * sc), int(corpo.height * sc)), Image.LANCZOS)
    ox, oy = 420, 395

    def B(x, y):  # coordenada do desenho da Dona -> banner
        return ox + (x - 180) * sc, oy + (y - 440) * sc
    img.alpha_composite(crop, (ox, oy))
    d = ImageDraw.Draw(img)
    om = B(735, 1300)
    cot = (om[0] + 105, om[1] - 20)
    mao = (cot[0] + 95, cot[1] - 80)
    for wdt, cor in ((76, INK), (62, (64, 168, 168))):
        d.line([om, cot, mao], fill=cor, width=wdt, joint="curve")
        r = wdt / 2
        for p in (om, cot):
            d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=cor)
    # punho branco da manga
    d.ellipse([mao[0] - 44, mao[1] - 44, mao[0] + 44, mao[1] + 44], fill=INK)
    d.ellipse([mao[0] - 37, mao[1] - 37, mao[0] + 37, mao[1] + 37], fill=(250, 246, 236))
    # mão de luvinha com o indicador apontando (contorno único)
    hx, hy = mao[0] + 40, mao[1] - 18
    m = Image.new("L", img.size)
    md = ImageDraw.Draw(m)
    md.ellipse([hx - 46, hy - 38, hx + 40, hy + 42], fill=255)
    md.rounded_rectangle([hx + 10, hy - 34, hx + 112, hy - 6], 14, fill=255)
    md.ellipse([hx - 20, hy - 62, hx + 14, hy - 22], fill=255)  # polegar
    contorno = m.filter(ImageFilter.MaxFilter(13))
    img.paste(Image.new("RGBA", img.size, INK), mask=contorno)
    img.paste(Image.new("RGBA", img.size, SKIN + (255,)), mask=m)
    d = ImageDraw.Draw(img)
    d.arc([hx - 30, hy - 10, hx + 30, hy + 30], 200, 330, fill=INK, width=4)


def banner(dona):
    img = gc.burst((BW, BH), 1480, 760, 0, 0, 44, (255, 214, 50), (250, 168, 36))
    d = ImageDraw.Draw(img)
    # brilho no centro da explosão
    glow = Image.new("L", (BW, BH))
    ImageDraw.Draw(glow).ellipse([1080, 420, 1880, 1100], fill=120)
    glow = glow.filter(ImageFilter.GaussianBlur(160))
    img = Image.composite(Image.new("RGBA", (BW, BH), (255, 236, 120)), img, glow)
    nuvem(img, 260, 150, 1.25)
    nuvem(img, 2330, 170, 1.2)
    for s, x, y, a in ((0.75, 720, 110, 6), (0.65, 1920, 160, -5)):
        u = disco(s, a)
        img.alpha_composite(u, (x - u.width // 2, y - u.height // 2))
    d = ImageDraw.Draw(img)
    # cidade: blocos baixos no meio, agrupamentos altos nas laterais
    meio = [(980, 150, 150, PINK), (1120, 130, 190, CREAM), (1240, 160, 140, TEAL), (1390, 150, 210, YEL),
            (1530, 140, 160, CORAL), (1660, 170, 190, TEAL), (1820, 140, 150, PINK)]
    for x, w, h, c in meio:
        torre(d, x, w, h, c, ponta=False)
    cupula(d, 1360, 220, 120, YEL, PINK)
    # esquerda (atrás da Dona)
    torre(d, 40, 150, 560, TEAL)
    agulha(d, 300, 640, PINK)
    torre(d, 420, 130, 360, PINK)
    cupula(d, 560, 230, 160, YEL, TEAL)
    torre(d, 680, 150, 250, CREAM, ponta=False)
    palmeira(d, 140, 300, 1)
    # direita
    torre(d, 1950, 140, 330, TEAL)
    agulha(d, 2140, 560, CORAL)
    torre(d, 2250, 160, 620, PINK)
    torre(d, 2420, 150, 420, TEAL)
    cupula(d, 2090, 240, 150, CREAM, PINK)
    palmeira(d, 2010, 280, -1)
    palmeira(d, 2480, 320, 1)
    dona_apontando(dona, img)
    piso(img)
    img = gc.halftone(img, period=14)
    # disco grande ao lado do nome
    u = disco(1.05, -10)
    img.alpha_composite(u, (2250 - u.width // 2, 560 - u.height // 2))
    nome_em_arco(img, "GIBILÂNDIA", 1450, 625, 172, 1700)
    et = etiqueta_city(7)
    et = et.resize((int(et.width * 0.78), int(et.height * 0.78)), Image.LANCZOS)
    img.alpha_composite(et, (1900 - et.width // 2, 818 - et.height // 2))
    bt = botao(52)
    img.alpha_composite(bt, (1470 - bt.width // 2, 872 - bt.height // 2))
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
