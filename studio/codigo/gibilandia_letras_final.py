"""Folha com as escolhas da dona (só os textos):
linha de cima = 1ª escolha (1, 9, 21, 22, 7, 20 da folha de 24);
linhas de baixo = 2ª lista (flat, papel recortado, neon synthwave,
imagem dentro do texto, letras de revista, texto 3D com volume).
Saída: studio/gibilandia/trailer/prints/textos-escolhidos.png
"""
import math, random, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFilter  # noqa: E402
import gibilandia_letras_artefato as la  # noqa: E402
from gibilandia_letras_artefato import F, escreve, tam, camada, brilho, fundo, W, H, NOME, LEG  # noqa: E402

INK = (20, 20, 24)
SAIDA = os.path.join(os.path.dirname(la.SAIDA), "textos-escolhidos.png")


def flat():
    im = fundo((143, 214, 236)); d = ImageDraw.Draw(im)
    d.ellipse((470, 30, 560, 120), fill=(255, 209, 102))
    d.ellipse((-140, 250, 300, 560), fill=(92, 191, 138)); d.ellipse((360, 270, 820, 600), fill=(71, 168, 118))
    fn = F("inter", 74)
    # sombra longa chapada
    for k in range(1, 12):
        escreve(d, (320 + k, 150 + k), NOME, fn, (40, 110, 140))
    escreve(d, (320, 150), NOME, fn, (255, 247, 234))
    w = d.textlength(LEG, font=F("inter", 28))
    d.rounded_rectangle((320 - w / 2 - 22, 218, 320 + w / 2 + 22, 266), 24, fill=(239, 108, 74))
    escreve(d, (320, 242), LEG, F("inter", 28), (255, 247, 234))
    return im


def _papel(texto, f, cor_papel, cor_txt, ang, pad=16, seed=1):
    rnd = random.Random(seed)
    d0 = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    b = d0.textbbox((0, 0), texto, font=f)
    w, h = b[2] - b[0] + 2 * pad, b[3] - b[1] + 2 * pad
    p = Image.new("RGBA", (w + 20, h + 20), (0, 0, 0, 0)); dp = ImageDraw.Draw(p)
    pts = [(10 + rnd.uniform(-3, 3), 10 + rnd.uniform(-3, 3)), (10 + w + rnd.uniform(-3, 3), 10 + rnd.uniform(-3, 3)),
           (10 + w + rnd.uniform(-3, 3), 10 + h + rnd.uniform(-3, 3)), (10 + rnd.uniform(-3, 3), 10 + h + rnd.uniform(-3, 3))]
    dp.polygon(pts, fill=cor_papel)
    dp.text((10 + pad - b[0], 10 + pad - b[1]), texto, font=f, fill=cor_txt)
    p = p.rotate(ang, resample=Image.BICUBIC, expand=True)
    sombra = Image.new("RGBA", p.size, (0, 0, 0, 0)); sombra.putalpha(p.getchannel("A").point(lambda a: a * 0.3))
    out = Image.new("RGBA", (p.width + 8, p.height + 10), (0, 0, 0, 0))
    out.alpha_composite(sombra.filter(ImageFilter.GaussianBlur(2)), (6, 8)); out.alpha_composite(p, (0, 0))
    return out


def papel_recortado():
    im = fundo((239, 226, 200))
    rnd = random.Random(4)
    for _ in range(1500):  # fibra do papel
        x, y = rnd.randrange(W), rnd.randrange(H)
        im.putpixel((x, y), (226, 212, 186, 255))
    a = _papel(NOME, F("bebas-neue", 96), (63, 124, 199), (255, 255, 255), 3, seed=2)
    b = _papel(LEG, F("caveat", 46), (255, 255, 255), (34, 34, 34), -3, pad=12, seed=5)
    im.alpha_composite(a, (int(320 - a.width / 2), 60)); im.alpha_composite(b, (int(320 - b.width / 2), 205))
    return im


def neon_synthwave():
    im = fundo((0, 0, 0)); d = ImageDraw.Draw(im)
    for y in range(200):
        t = y / 200
        d.line([(0, y), (W, y)], fill=(int(18 + 160 * t), 0, int(46 + 80 * t)))
    d.rectangle((0, 200, W, H), fill=(11, 0, 32))
    for i in range(-10, 11):
        d.line([(320 + i * 20, 200), (320 + i * 110, H)], fill=(176, 38, 255), width=2)
    for k in range(7):
        y = 200 + ((k + 0.5) / 7) ** 2 * 160
        d.line([(0, y), (W, y)], fill=(176, 38, 255), width=2)
    c = camada(); dc = ImageDraw.Draw(c)
    escreve(dc, (320, 120), NOME, F("bebas-neue", 110), (255, 214, 238))
    brilho_c = camada(); db = ImageDraw.Draw(brilho_c)
    escreve(db, (320, 120), NOME, F("bebas-neue", 110), (255, 63, 164))
    im.alpha_composite(brilho_c.filter(ImageFilter.GaussianBlur(12))); im.alpha_composite(brilho_c.filter(ImageFilter.GaussianBlur(5)))
    im.alpha_composite(c)
    c2 = camada(); escreve(ImageDraw.Draw(c2), (320, 245), LEG, F("caveat", 54), (120, 250, 255))
    brilho(im, c2, 8, 2)
    return im


def _jardim(w, h):
    """Imagem de dentro do texto: canteiro de plantas e rosas (do Seu Orlando)."""
    im = Image.new("RGBA", (w, h), (120, 200, 110)); d = ImageDraw.Draw(im)
    for y in range(h):
        t = y / h
        d.line([(0, y), (w, y)], fill=(int(140 - 60 * t), int(210 - 70 * t), int(120 - 60 * t)))
    rnd = random.Random(8)
    for _ in range(260):
        x, y = rnd.randrange(w), rnd.randrange(h); r = rnd.randint(8, 22); a = rnd.uniform(0, math.pi)
        d.ellipse((x - r, y - r // 2, x + r, y + r // 2), fill=(rnd.randint(30, 70), rnd.randint(120, 180), rnd.randint(40, 80)))
    for _ in range(45):
        x, y = rnd.randrange(w), rnd.randrange(h); r = rnd.randint(7, 13)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(225, 40, 60)); d.ellipse((x - r // 2, y - r // 2, x + r // 2, y + r // 2), fill=(170, 20, 40))
    return im


def texto_com_imagem():
    im = fundo((24, 24, 28)); d = ImageDraw.Draw(im)
    m = Image.new("L", (W, H)); dm = ImageDraw.Draw(m)
    escreve(dm, (320, 140), NOME, F("anton", 118), 255)
    jardim = _jardim(W, H)
    contorno = camada(); escreve(ImageDraw.Draw(contorno), (320, 140), NOME, F("anton", 118), (255, 255, 255), sw=5, sc=(255, 255, 255))
    im.alpha_composite(contorno)
    im.paste(jardim, (0, 0), m)
    escreve(ImageDraw.Draw(im), (320, 270), LEG, F("bebas-neue", 46), (150, 230, 120), sp=6)
    return im


def letras_revista():
    im = fundo((239, 230, 214))
    cores = [INK, (232, 52, 78), (255, 255, 255), (255, 216, 74), (58, 111, 240), (255, 43, 214)]
    fontes = ["bebas-neue", "caveat", "inter", "press-start-2p", "special-elite", "abril-fatface"]
    rnd = random.Random(6)

    def linha(texto, y, size, alt):
        pecas = []
        for i, ch in enumerate(texto):
            if ch == " ":
                pecas.append(None); continue
            k = rnd.randrange(6)
            f = F(fontes[k], int(size * (0.55 if fontes[k] == "press-start-2p" else 1)))
            fundo_c = cores[(i + k) % 6]; txt = INK if fundo_c in [(255, 255, 255), (255, 216, 74)] else (255, 255, 255)
            p = Image.new("RGBA", (int(size * 0.8), alt), fundo_c + (255,)); dp = ImageDraw.Draw(p)
            dp.text((p.width / 2, alt / 2), ch, font=f, fill=txt, anchor="mm")
            dp.rectangle((0, 0, p.width - 1, alt - 1), outline=(0, 0, 0, 40))
            pecas.append(p.rotate(rnd.uniform(-9, 9), resample=Image.BICUBIC, expand=True))
        larg = sum((p.width - 6) if p else size * 0.35 for p in pecas)
        x = 320 - larg / 2
        for p in pecas:
            if p is None:
                x += size * 0.35; continue
            sh = Image.new("RGBA", p.size, (0, 0, 0, 0)); sh.putalpha(p.getchannel("A").point(lambda a: a * 0.25))
            im.alpha_composite(sh, (int(x + 3), int(y - p.height / 2 + 4)))
            im.alpha_composite(p, (int(x), int(y - p.height / 2 + rnd.randint(-5, 5))))
            x += p.width - 6
    linha(NOME, 140, 62, 76)
    linha(LEG, 255, 34, 44)
    return im


def texto_3d_volume():
    im = fundo((20, 16, 31)); d = ImageDraw.Draw(im)
    fn = F("bebas-neue", 124)
    for k in range(16, 0, -1):
        escreve(d, (320 + k * 0.9, 140 + k * 0.9), NOME, fn, (int(30 + k * 6), int(14 + k * 2), int(50 + k * 8)))
    escreve(d, (320, 140), NOME, fn, (255, 43, 214))
    fl = F("bebas-neue", 50)
    for k in range(7, 0, -1):
        escreve(d, (320 + k, 260 + k), LEG, fl, (60, 30, 90), sp=4)
    escreve(d, (320, 260), LEG, fl, (255, 255, 255), sp=4)
    return im


PRIMEIRA = [("1", "Tarja de nome", la.tarja_nome), ("9", "Quadrinho POW", la.quadrinho_pow), ("21", "VHS", la.vhs),
            ("22", "Texto onda", la.onda), ("7", "Texto 3D", la.extrudado_3d), ("20", "Mangá", la.manga)]
SEGUNDA = [("A", "Vetor flat", flat), ("B", "Papel recortado", papel_recortado), ("C", "Neon synthwave", neon_synthwave),
           ("D", "Imagem dentro do texto", texto_com_imagem), ("E", "Letras de revista", letras_revista),
           ("F", "Texto 3D com volume", texto_3d_volume)]


def main():
    cols, PAD, LAB = 3, 24, 54
    blocos = [("1ª ESCOLHA (números da folha de 24)", PRIMEIRA), ("2ª LISTA (letras A a F)", SEGUNDA)]
    alt_bloco = 2 * (H + LAB + PAD) + 70
    folha = Image.new("RGB", (cols * (W + PAD) + PAD, 90 + len(blocos) * alt_bloco), (24, 22, 30))
    d = ImageDraw.Draw(folha)
    d.text((PAD, 28), "GIBILÂNDIA CITY · textos escolhidos pela dona", font=F("inter", 40), fill="white")
    fl = F("inter", 28)
    y0 = 90
    for titulo, lista in blocos:
        d.text((PAD, y0 + 18), titulo, font=F("inter", 32), fill=(255, 205, 0))
        for i, (num, nome, fn) in enumerate(lista):
            x = PAD + (i % cols) * (W + PAD); y = y0 + 70 + (i // cols) * (H + LAB + PAD)
            folha.paste(fn().convert("RGB"), (x, y))
            d.rounded_rectangle((x, y + H + 8, x + 50, y + H + 46), 8, fill=(255, 205, 0))
            d.text((x + 25, y + H + 27), num, font=fl, fill=INK, anchor="mm")
            d.text((x + 62, y + H + 27), nome, font=fl, fill="white", anchor="lm")
        y0 += alt_bloco
    folha.save(SAIDA)
    print(SAIDA, folha.size)


if __name__ == "__main__":
    main()
