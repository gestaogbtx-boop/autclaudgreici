"""Biblioteca de estilos de texto da Gibilândia City (nomes e legendas recortados, fundo transparente).

Os 12 estilos escolhidos pela dona em 13/12/2026, para variar conforme a história de cada episódio:
  tarja (1), pow (9), vhs (21), onda (22), 3d (7), manga (20),
  flat (A), papel (B), neon (C), imagem (D), revista (E), volume (F).

Uso:  nome(estilo, texto, size, tema=None, angulo=0)  ->  Image RGBA recortada
      legenda(texto, cor=(255, 205, 0), size=34)      ->  tarja de legenda (estilo 1)
tema: cor principal (tupla RGB) ou, no estilo "imagem", o nome do desenho de dentro ("jardim", "cafe", ...).
"""
import math
import os
import random

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont
from fonte_local import fonte  # noqa: E402

FT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "fontes")
INK = (20, 20, 24)
_SIS = {
    "inter": fonte("/usr/share/fonts/opentype/inter/Inter-Black.otf"),
    "inter_md": fonte("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"),
}


def F(nome, s):
    return ImageFont.truetype(_SIS.get(nome) or os.path.join(FT, nome + ".woff"), int(s))


def _tela(texto, size, extra=1.0):
    w = int(len(texto) * size * 0.95 * extra + size * 3)
    h = int(size * 3)
    return Image.new("RGBA", (w, h), (0, 0, 0, 0)), (w / 2, h / 2)


def _fim(img, angulo=0):
    bb = img.getbbox()
    img = img.crop(bb) if bb else img
    if angulo:
        img = img.rotate(angulo, resample=Image.BICUBIC, expand=True)
        bb = img.getchannel("A").point(lambda a: 255 if a > 20 else 0).getbbox()
        img = img.crop(bb) if bb else img
    return img


def _txt(d, xy, t, f, fill, sw=0, sc=None):
    d.text(xy, t, font=f, fill=fill, anchor="mm", stroke_width=sw, stroke_fill=sc)


def _mask(size_img, xy, t, f, sw=0):
    m = Image.new("L", size_img)
    ImageDraw.Draw(m).text(xy, t, font=f, fill=255, anchor="mm", stroke_width=sw, stroke_fill=255)
    return m


def _sombra(img, dx, dy, alfa=0.35, blur=3):
    s = Image.new("RGBA", img.size, (0, 0, 0, 0))
    s.putalpha(img.getchannel("A").point(lambda a: int(a * alfa)))
    out = Image.new("RGBA", (img.width + abs(dx) + 10, img.height + abs(dy) + 10), (0, 0, 0, 0))
    out.alpha_composite(s.filter(ImageFilter.GaussianBlur(blur)), (5 + max(dx, 0), 5 + max(dy, 0)))
    out.alpha_composite(img, (5 + max(-dx, 0), 5 + max(-dy, 0)))
    return out


# ---------------- 1. tarja de nome ----------------

def tarja(texto, size, tema=None, angulo=0):
    cor = tema or (255, 205, 0)
    f = F("bebas-neue", size)
    d0 = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    l, t, r, b = d0.textbbox((0, 0), texto, font=f)
    pad = int(size * 0.3)
    im = Image.new("RGBA", (r - l + 2 * pad + int(size * 0.2), b - t + 2 * pad), INK + (255,))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, int(size * 0.14), im.height), fill=cor)
    d.text((int(size * 0.2) + pad - l, pad - t), texto, font=f, fill="white")
    return _fim(_sombra(im, 6, 8), angulo)


def legenda(texto, cor=(255, 205, 0), size=34, angulo=0):
    """Tarja da legenda (estilo 1): faixa colorida com texto escuro."""
    f = F("inter_md", size)
    d0 = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    l, t, r, b = d0.textbbox((0, 0), texto, font=f)
    padx, pady = int(size * 0.6), int(size * 0.4)
    im = Image.new("RGBA", (r - l + 2 * padx, b - t + 2 * pady), cor + (255,))
    claro = sum(cor) > 450
    ImageDraw.Draw(im).text((padx - l, pady - t), texto, font=f, fill=INK if claro else (255, 255, 255))
    return _fim(_sombra(im, 5, 6), angulo)


# ---------------- 9. quadrinho POW ----------------

def pow(texto, size, tema=None, angulo=0):
    cor = tema or (230, 40, 50)
    f = F("bangers", size)
    im, c = _tela(texto, size, 0.75)
    d = ImageDraw.Draw(im)
    w = d.textlength(texto, font=f)
    rx, ry = w / 2 + size * 0.7, size * 1.05
    pts = [(c[0] + math.cos(i / 32 * 2 * math.pi) * rx * (1 if i % 2 == 0 else 0.8),
            c[1] + math.sin(i / 32 * 2 * math.pi) * ry * (1 if i % 2 == 0 else 0.75)) for i in range(32)]
    d.polygon(pts, fill=cor, outline=INK, width=max(4, size // 18))
    _txt(d, (c[0] + size * 0.06, c[1] + size * 0.06), texto, f, INK)
    _txt(d, c, texto, f, (255, 225, 40), sw=max(4, size // 18), sc=INK)
    return _fim(im, angulo)


# ---------------- 21. VHS ----------------

def vhs(texto, size, tema=None, angulo=0):
    f = F("inter", size * 0.8)
    im, c = _tela(texto, size)
    for cor, dx in [((255, 0, 60, 200), -size * 0.05), ((0, 220, 255, 200), size * 0.05)]:
        L = Image.new("RGBA", im.size, (0, 0, 0, 0))
        _txt(ImageDraw.Draw(L), (c[0] + dx, c[1]), texto, f, cor)
        im.alpha_composite(L)
    _txt(ImageDraw.Draw(im), c, texto, f, (255, 255, 255))
    a = im.getchannel("A")
    d = ImageDraw.Draw(a)
    for y in range(0, im.height, 4):
        d.line([(0, y), (im.width, y)], fill=0)
    fundo = Image.new("RGBA", im.size, (0, 0, 0, 0))
    _txt(ImageDraw.Draw(fundo), c, texto, f, (16, 16, 22, 255), sw=int(size * 0.12), sc=(16, 16, 22, 255))
    im.putalpha(ImageChops.lighter(a, im.getchannel("A").point(lambda v: v // 3)))
    fundo.alpha_composite(im)
    return _fim(fundo, angulo)


# ---------------- 22. texto onda ----------------

CORES_ONDA = [(255, 80, 80), (255, 160, 40), (250, 200, 30), (60, 190, 90), (40, 150, 240), (150, 90, 230)]


def onda(texto, size, tema=None, angulo=0, fase=0.0):
    f = F("luckiest-guy", size)
    im, c = _tela(texto, size)
    d = ImageDraw.Draw(im)
    w = sum(d.textlength(ch, font=f) + size * 0.05 for ch in texto)
    x = c[0] - w / 2
    for i, ch in enumerate(texto):
        y = c[1] + math.sin(i * 0.8 + fase) * size * 0.18
        d.text((x + size * 0.06, y + size * 0.06), ch, font=f, fill=INK, anchor="lm")
        d.text((x, y), ch, font=f, fill=CORES_ONDA[i % 6], anchor="lm", stroke_width=max(3, size // 24), stroke_fill=INK)
        x += d.textlength(ch, font=f) + size * 0.05
    return _fim(im, angulo)


# ---------------- 7. texto 3D / F. texto 3D com volume ----------------

def _extrudado(texto, size, fonte, frente, lado, contorno, prof, angulo):
    f = F(fonte, size)
    im, c = _tela(texto, size)
    d = ImageDraw.Draw(im)
    p = int(size * prof)
    for k in range(p, 0, -1):
        t = k / p
        cor = tuple(int(lado[i] * (1 - 0.4 * t)) for i in range(3))
        _txt(d, (c[0] + k, c[1] + k), texto, f, cor)
    _txt(d, c, texto, f, frente, sw=max(2, size // 30) if contorno else 0, sc=contorno)
    return _fim(im, angulo)


def tres_d(texto, size, tema=None, angulo=0):
    return _extrudado(texto, size, "luckiest-guy", tema or (200, 120, 255), (90, 30, 150), (60, 15, 110), 0.18, angulo)


def volume(texto, size, tema=None, angulo=0):
    return _extrudado(texto, size, "bebas-neue", tema or (255, 43, 214), (110, 40, 150), None, 0.14, angulo)


# ---------------- 20. mangá ----------------

def manga(texto, size, tema=None, angulo=0):
    f = F("bangers", size)
    im, c = _tela(texto, size, 0.8)
    d = ImageDraw.Draw(im)
    w = d.textlength(texto, font=f)
    rnd = random.Random(len(texto))
    rx, ry = w / 2 + size * 0.9, size * 1.2
    for i in range(70):  # linhas de impacto curtas em volta
        a = i / 70 * 2 * math.pi + rnd.uniform(-0.03, 0.03)
        r0, r1, lw = 0.72 + rnd.random() * 0.12, 1.0, 0.02 + rnd.random() * 0.02
        d.polygon([(c[0] + math.cos(a - lw) * rx * r1, c[1] + math.sin(a - lw) * ry * r1),
                   (c[0] + math.cos(a) * rx * r0, c[1] + math.sin(a) * ry * r0),
                   (c[0] + math.cos(a + lw) * rx * r1, c[1] + math.sin(a + lw) * ry * r1)], fill=INK)
    _txt(d, c, texto, f, INK, sw=max(6, size // 11), sc=(255, 255, 255))
    return _fim(im, angulo)


# ---------------- A. vetor flat ----------------

def flat(texto, size, tema=None, angulo=0):
    sombra = tema or (40, 110, 140)
    f = F("inter", size * 0.8)
    im, c = _tela(texto, size)
    d = ImageDraw.Draw(im)
    for k in range(1, int(size * 0.16)):
        _txt(d, (c[0] + k, c[1] + k), texto, f, sombra)
    _txt(d, c, texto, f, (255, 247, 234))
    return _fim(im, angulo)


# ---------------- B. papel recortado ----------------

def papel(texto, size, tema=None, angulo=3, fonte="bebas-neue", txt=(255, 255, 255)):
    cor = tema or (63, 124, 199)
    f = F(fonte, size)
    rnd = random.Random(len(texto) * 7)
    d0 = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    l, t, r, b = d0.textbbox((0, 0), texto, font=f)
    pad = int(size * 0.18)
    w, h = r - l + 2 * pad, b - t + 2 * pad
    p = Image.new("RGBA", (w + 20, h + 20), (0, 0, 0, 0))
    dp = ImageDraw.Draw(p)
    j = size * 0.04
    dp.polygon([(10 + rnd.uniform(-j, j), 10 + rnd.uniform(-j, j)), (10 + w + rnd.uniform(-j, j), 10 + rnd.uniform(-j, j)),
                (10 + w + rnd.uniform(-j, j), 10 + h + rnd.uniform(-j, j)), (10 + rnd.uniform(-j, j), 10 + h + rnd.uniform(-j, j))], fill=cor)
    dp.text((10 + pad - l, 10 + pad - t), texto, font=f, fill=txt)
    p = p.rotate(angulo, resample=Image.BICUBIC, expand=True)
    return _fim(_sombra(p, 6, 8, 0.3, 2))


# ---------------- C. neon synthwave ----------------

def neon(texto, size, tema=None, angulo=0):
    cor = tema or (255, 63, 164)
    f = F("bebas-neue", size)
    im, c = _tela(texto, size)
    L = Image.new("RGBA", im.size, (0, 0, 0, 0))
    _txt(ImageDraw.Draw(L), c, texto, f, cor + (255,))
    base = Image.new("RGBA", im.size, (0, 0, 0, 0))
    _txt(ImageDraw.Draw(base), c, texto, f, (30, 10, 50, 255), sw=int(size * 0.1), sc=(30, 10, 50, 255))
    base = base.filter(ImageFilter.GaussianBlur(size * 0.06))
    im.alpha_composite(base)
    for raio in (size * 0.12, size * 0.05):
        im.alpha_composite(L.filter(ImageFilter.GaussianBlur(raio)))
    miolo = Image.new("RGBA", im.size, (0, 0, 0, 0))
    _txt(ImageDraw.Draw(miolo), c, texto, f, tuple(min(255, v + 150) for v in cor) + (255,))
    im.alpha_composite(miolo)
    return _fim(im, angulo)


# ---------------- D. imagem dentro do texto ----------------

def _desenho(tema, w, h):
    """Desenhos que vão dentro das letras (todos feitos em código)."""
    rnd = random.Random(8)
    im = Image.new("RGBA", (w, h))
    d = ImageDraw.Draw(im)
    if tema == "jardim":  # folhas e rosas do Seu Orlando
        for y in range(h):
            t = y / h
            d.line([(0, y), (w, y)], fill=(int(140 - 60 * t), int(210 - 70 * t), int(120 - 60 * t)))
        for _ in range(int(w * h / 900)):
            x, y, r = rnd.randrange(w), rnd.randrange(h), rnd.randint(8, 22)
            d.ellipse((x - r, y - r // 2, x + r, y + r // 2), fill=(rnd.randint(30, 70), rnd.randint(120, 180), rnd.randint(40, 80)))
        for _ in range(int(w * h / 5000)):
            x, y, r = rnd.randrange(w), rnd.randrange(h), rnd.randint(7, 13)
            d.ellipse((x - r, y - r, x + r, y + r), fill=(225, 40, 60))
            d.ellipse((x - r // 2, y - r // 2, x + r // 2, y + r // 2), fill=(170, 20, 40))
    elif tema == "cafe":  # grãos de café
        d.rectangle((0, 0, w, h), fill=(120, 72, 40))
        for _ in range(int(w * h / 1200)):
            x, y, r = rnd.randrange(w), rnd.randrange(h), rnd.randint(8, 14)
            d.ellipse((x - r, y - r * 0.7, x + r, y + r * 0.7), fill=(70, 38, 20))
            d.line([(x - r * 0.6, y), (x + r * 0.6, y)], fill=(150, 95, 55), width=2)
    else:  # listras
        for x in range(-h, w, 24):
            d.polygon([(x, 0), (x + 12, 0), (x + 12 + h, h), (x + h, h)], fill=(255, 205, 0))
    return im


def imagem(texto, size, tema="jardim", angulo=0):
    f = F("anton", size)
    im, c = _tela(texto, size, 0.75)
    contorno = Image.new("RGBA", im.size, (0, 0, 0, 0))
    _txt(ImageDraw.Draw(contorno), c, texto, f, INK, sw=int(size * 0.1), sc=INK)
    _txt(ImageDraw.Draw(contorno), c, texto, f, (255, 255, 255), sw=int(size * 0.055), sc=(255, 255, 255))
    im.alpha_composite(contorno)
    im.paste(_desenho(tema, *im.size), (0, 0), _mask(im.size, c, texto, f))
    return _fim(_sombra(im, 6, 8, 0.3), angulo)


# ---------------- E. letras de revista ----------------

def revista(texto, size, tema=None, angulo=0):
    cores = [INK, (232, 52, 78), (255, 255, 255), (255, 216, 74), (58, 111, 240), (255, 43, 214)]
    fontes = ["bebas-neue", "caveat", "inter", "press-start-2p", "special-elite", "abril-fatface"]
    rnd = random.Random(len(texto) * 3)
    alt = int(size * 1.2)
    im, c = _tela(texto, size)
    x = size
    for i, ch in enumerate(texto):
        if ch == " ":
            x += size * 0.35
            continue
        k = rnd.randrange(6)
        f = F(fontes[k], size * (0.55 if k == 3 else 1))
        fc = cores[(i + k) % 6]
        tc = INK if fc in [(255, 255, 255), (255, 216, 74)] else (255, 255, 255)
        p = Image.new("RGBA", (int(size * 0.8), alt), fc + (255,))
        dp = ImageDraw.Draw(p)
        dp.text((p.width / 2, alt / 2), ch, font=f, fill=tc, anchor="mm")
        dp.rectangle((0, 0, p.width - 1, alt - 1), outline=(0, 0, 0, 50))
        p = _sombra(p.rotate(rnd.uniform(-9, 9), resample=Image.BICUBIC, expand=True), 3, 4, 0.25, 1)
        im.alpha_composite(p, (int(x), int(c[1] - p.height / 2 + rnd.randint(-int(size * 0.07), int(size * 0.07)))))
        x += p.width - size * 0.12
    return _fim(im, angulo)


ESTILOS = {
    "tarja": tarja, "pow": pow, "vhs": vhs, "onda": onda, "3d": tres_d, "manga": manga,
    "flat": flat, "papel": papel, "neon": neon, "imagem": imagem, "revista": revista, "volume": volume,
}
NUMERO = {"tarja": "1", "pow": "9", "vhs": "21", "onda": "22", "3d": "7", "manga": "20",
          "flat": "A", "papel": "B", "neon": "C", "imagem": "D", "revista": "E", "volume": "F"}


def nome(estilo, texto, size, tema=None, angulo=0):
    fn = ESTILOS[estilo]
    return fn(texto, size, tema, angulo) if tema is not None else fn(texto, size, angulo=angulo)
