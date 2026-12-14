"""Estilos de letra para nomes e legendas da Gibilândia City (só os textos; personagens e cenário não mudam).

Os 4 estilos escolhidos pela dona: quadrinhos, recorte (papel de jornal), anime dos anos 90 e maquete em miniatura.
nome(estilo, texto, size, angulo) e legenda(estilo, texto) devolvem uma imagem RGBA recortada.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402
from PIL import Image, ImageDraw, ImageFilter, ImageFont  # noqa: E402
from fonte_local import fonte  # noqa: E402

INK = (22, 22, 26)
F_BLACK_IT = fonte("/usr/share/fonts/opentype/inter/Inter-BlackItalic.otf")
F_BLACK = fonte("/usr/share/fonts/opentype/inter/Inter-Black.otf")
F_SERIF = fonte("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf")


def _mascara(texto, f, pad):
    l, t, r, b = f.getbbox(texto)
    m = Image.new("L", (r - l + 2 * pad, b - t + 2 * pad))
    ImageDraw.Draw(m).text((pad - l, pad - t), texto, font=f, fill=255)
    return m


def _cor(mask, cor):
    out = Image.new("RGBA", mask.size, cor if len(cor) == 4 else cor + (255,))
    out.putalpha(mask)
    return out


def _engorda(mask, px):
    return mask.filter(ImageFilter.MaxFilter(2 * px + 1)) if px > 0 else mask


def _fim(img, angulo):
    img = img.crop(img.getbbox())
    return img.rotate(angulo, resample=Image.BICUBIC, expand=True) if angulo else img


# ---------- 1. quadrinhos: letreiro de gibi, amarelo, contorno preto grosso e sombra ----------

def nome_quadrinhos(texto, size, angulo):
    import gibilandia_canal as gc
    return gc.lettering(texto, size, stroke=12, shadow=12, angle=angulo)


def legenda_quadrinhos(texto):
    import gibilandia_canal as gc
    return gc.lettering(texto, 50, fill=(255, 255, 255), stroke=8, shadow=8, angle=-3)


# ---------- 2. recorte: papel de jornal (preto, branco e cinza) ----------

def nome_recorte(texto, size, angulo):
    import gibilandia_trailer as tr
    return tr.recorte(texto, size, seed=len(texto), angulo=angulo)


def legenda_recorte(texto):
    import gibilandia_trailer as tr
    return tr.etiqueta(texto)


# ---------- 3. anime anos 90: título de abertura, degradê, contorno duplo, brilho e linhas de velocidade ----------

def nome_anime(texto, size, angulo):
    f = ImageFont.truetype(F_BLACK_IT, size)
    pad = 40
    m = _mascara(texto, f, pad)
    w, h = m.size
    a = np.linspace(0, 1, h)[:, None, None]
    topo, base = np.array([255, 250, 200]), np.array([255, 120, 40])  # amarelo claro para laranja
    grad = (topo * (1 - a) + base * a).astype(np.uint8)
    grad = np.broadcast_to(grad, (h, w, 3)).copy()
    meio = int(h * 0.52)  # faixa de brilho no meio das letras, típica das aberturas
    grad[meio:meio + max(2, h // 30)] = (255, 255, 255)
    fill = Image.fromarray(grad).convert("RGBA")
    fill.putalpha(m)
    out = Image.new("RGBA", (w + 40, h + 40))
    out.alpha_composite(_cor(_engorda(m, 14).filter(ImageFilter.GaussianBlur(6)), (255, 80, 160, 160)), (20, 20))  # brilho rosa
    out.alpha_composite(_cor(_engorda(m, 11), (255, 255, 255)), (20, 20))
    out.alpha_composite(_cor(_engorda(m, 6), (60, 20, 90)), (20, 20))
    out.alpha_composite(fill, (20, 20))
    # linhas de velocidade atrás
    fundo = Image.new("RGBA", out.size)
    d = ImageDraw.Draw(fundo)
    for k in range(9):
        y = 20 + (k + 0.5) * out.height / 9
        d.line([(0, y), (out.width * (0.25 + 0.1 * (k % 3)), y)], fill=(255, 255, 255, 200), width=4)
    fundo.alpha_composite(out)
    return _fim(fundo, angulo)


def legenda_anime(texto):
    f = ImageFont.truetype(F_BLACK_IT, 40)
    tw = f.getlength(texto)
    w, h = int(tw + 80), 70
    out = Image.new("RGBA", (w + 20, h + 20))
    d = ImageDraw.Draw(out)
    d.polygon([(28, 10), (w + 10, 10), (w - 8, h + 10), (10, h + 10)], fill=(60, 20, 90), outline=(255, 255, 255), width=4)
    d.text((10 + w / 2, 10 + h / 2), texto, font=f, fill=(255, 255, 255), anchor="mm")
    return _fim(out, 0)


# ---------- 4. maquete em miniatura: letras de madeira em pé, com volume e sombra no chão ----------

def nome_maquete(texto, size, angulo):
    f = ImageFont.truetype(F_BLACK, size)
    pad = 30
    m = _mascara(texto, f, pad)
    w, h = m.size
    prof = max(8, size // 9)
    out = Image.new("RGBA", (w + prof + 60, h + prof + 70))
    # sombra no chão, borrada
    sombra = Image.new("L", out.size)
    ImageDraw.Draw(sombra).ellipse([30, h + prof - 4, w + prof + 10, h + prof + 34], fill=150)
    out.alpha_composite(_cor(sombra.filter(ImageFilter.GaussianBlur(10)), (0, 0, 0, 110)))
    # volume da madeira (lateral mais escura) e a frente pintada com veios
    for k in range(prof, 0, -1):
        out.alpha_composite(_cor(m, (150, 96, 52)), (20 + k, 20 + k))
    frente = np.zeros((h, w, 3), np.uint8)
    yy, xx = np.mgrid[0:h, 0:w]
    veio = 0.5 + 0.5 * np.sin(yy / 5.0 + 2.5 * np.sin(xx / 40.0))
    for c, (a0, a1) in enumerate(((214, 236), (160, 182), (104, 122))):
        frente[..., c] = (a0 + (a1 - a0) * veio).astype(np.uint8)
    fr = Image.fromarray(frente).convert("RGBA")
    fr.putalpha(m)
    out.alpha_composite(_cor(_engorda(m, 2), (90, 54, 26)), (20, 20))
    out.alpha_composite(fr, (20, 20))
    # luz de cima: filete claro na borda superior
    borda = ImageChops_sub(m, m.transform(m.size, Image.AFFINE, (1, 0, 0, 0, 1, 3)))
    out.alpha_composite(_cor(borda, (255, 245, 220, 200)), (20, 20))
    return _fim(out, angulo)


def ImageChops_sub(a, b):
    from PIL import ImageChops
    return ImageChops.subtract(a, b)


def legenda_maquete(texto):
    """Plaquinha de madeira pintada de creme, presa em dois palitos."""
    f = ImageFont.truetype(F_SERIF, 34)
    tw = f.getlength(texto)
    w, h = int(tw + 60), 64
    out = Image.new("RGBA", (w + 40, h + 90))
    d = ImageDraw.Draw(out)
    for x in (40, w - 10):
        d.rectangle([x, h, x + 10, h + 70], fill=(150, 96, 52))
    d.rounded_rectangle([14, 14, w + 14, h + 14], 8, fill=(0, 0, 0, 90))
    d.rounded_rectangle([6, 6, w + 6, h + 6], 8, fill=(250, 240, 214), outline=(150, 96, 52), width=6)
    d.text((6 + w / 2, 6 + h / 2), texto, font=f, fill=(90, 60, 40), anchor="mm")
    return _fim(out, 0)


ESTILOS = ["quadrinhos", "recorte", "anime", "maquete"]
NOMES_ESTILO = {"quadrinhos": "QUADRINHOS", "recorte": "RECORTE DE PAPEL", "anime": "ANIME ANOS 90", "maquete": "MAQUETE EM MINIATURA"}


def nome(estilo, texto, size, angulo=0):
    return globals()["nome_" + estilo](texto, size, angulo)


def legenda(estilo, texto):
    return globals()["legenda_" + estilo](texto)
