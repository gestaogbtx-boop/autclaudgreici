"""Folha de comparacao: SO os textos (nome + legenda) nos estilos de texto
do artefato "Studio Braba Effects". Sem personagem, sem cenario.
Saida: studio/gibilandia/trailer/prints/textos-estilos-artefato.png
"""
import math, random, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
from fonte_local import fonte  # noqa: E402

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
FT = os.path.join(RAIZ, "fontes")
SAIDA = os.path.join(RAIZ, "gibilandia", "trailer", "prints", "textos-estilos-artefato.png")

NOME, LEG = "SEU ORLANDO", "O VÉIO DAS PLANTAS"
W, H = 640, 360


def F(nome, s):
    caminhos = {
        "inter": fonte("/usr/share/fonts/opentype/inter/Inter-Black.otf"),
        "inter_it": fonte("/usr/share/fonts/opentype/inter/Inter-BlackItalic.otf"),
        "inter_md": fonte("/usr/share/fonts/opentype/inter/Inter-Medium.otf"),
        "inter_lt": fonte("/usr/share/fonts/opentype/inter/Inter-Light.otf"),
        "mono": fonte("/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Bold.ttf"),
        "serif": fonte("/usr/share/fonts/truetype/crosextra/Caladea-Regular.ttf"),
    }
    return ImageFont.truetype(caminhos.get(nome) or os.path.join(FT, nome + ".woff"), s)


def tam(d, t, f, sp=0):
    b = d.textbbox((0, 0), t, font=f)
    return b[2] - b[0] + sp * (len(t) - 1), b[3] - b[1], b


def escreve(d, xy, t, f, fill, ancora="mm", sw=0, sc=None, sp=0):
    if not sp:
        d.text(xy, t, font=f, fill=fill, anchor=ancora, stroke_width=sw, stroke_fill=sc)
        return
    w, _, _ = tam(d, t, f, sp)
    x = xy[0] - w / 2
    for ch in t:
        d.text((x, xy[1]), ch, font=f, fill=fill, anchor="lm", stroke_width=sw, stroke_fill=sc)
        x += d.textlength(ch, font=f) + sp


def camada():
    return Image.new("RGBA", (W, H), (0, 0, 0, 0))


def brilho(img, cam, raio, vezes=2):
    g = cam.filter(ImageFilter.GaussianBlur(raio))
    for _ in range(vezes):
        img.alpha_composite(g)
    img.alpha_composite(cam)


def fundo(cor):
    return Image.new("RGBA", (W, H), cor)


# ---------------- estilos ----------------

def tarja_nome():
    im = fundo((236, 236, 236)); d = ImageDraw.Draw(im)
    fn, fl = F("bebas-neue", 78), F("inter_md", 26)
    wn = d.textlength(NOME, font=fn); wl = d.textlength(LEG, font=fl)
    d.rectangle((70, 120, 70 + wn + 50, 200), fill=(20, 20, 24))
    d.rectangle((70, 120, 82, 200), fill=(255, 205, 0))
    d.text((105, 160), NOME, font=fn, fill="white", anchor="lm")
    d.rectangle((70, 204, 70 + wl + 44, 246), fill=(255, 205, 0))
    d.text((92, 225), LEG, font=fl, fill=(20, 20, 24), anchor="lm")
    return im


def marca_texto():
    im = fundo((250, 248, 242)); d = ImageDraw.Draw(im)
    fn, fl = F("inter", 66), F("caveat", 46)
    w, _, _ = tam(d, NOME, fn)
    hl = camada(); dh = ImageDraw.Draw(hl)
    dh.polygon([(320 - w / 2 - 18, 132), (320 + w / 2 + 14, 126), (320 + w / 2 + 20, 184), (320 - w / 2 - 12, 190)], fill=(255, 232, 40, 200))
    im.alpha_composite(hl)
    escreve(d, (320, 158), NOME, fn, (20, 20, 24))
    escreve(d, (320, 240), LEG, fl, (60, 60, 70))
    return im


def escrita_mao():
    im = fundo((250, 248, 242)); d = ImageDraw.Draw(im)
    escreve(d, (320, 150), "Seu Orlando", F("caveat", 104), (25, 35, 90))
    escreve(d, (320, 245), "o véio das plantas", F("caveat", 50), (25, 35, 90))
    d.line([(190, 205), (330, 200), (460, 206)], fill=(25, 35, 90), width=3)
    return im


def maquina_escrever():
    im = fundo((244, 238, 222)); d = ImageDraw.Draw(im)
    escreve(d, (320, 150), NOME, F("special-elite", 64), (30, 30, 30))
    f = F("special-elite", 32)
    escreve(d, (310, 230), LEG, f, (70, 60, 50))
    w = d.textlength(LEG, font=f)
    d.rectangle((310 + w / 2 + 6, 214, 310 + w / 2 + 22, 248), fill=(30, 30, 30))
    return im


def caixa_desenhada():
    im = fundo((250, 248, 242)); d = ImageDraw.Draw(im)
    fn = F("permanent-marker", 64)
    w, h, _ = tam(d, NOME, fn)
    escreve(d, (320, 150), NOME, fn, (20, 20, 24))
    rnd = random.Random(3)
    for k in range(2):
        pts = []
        for i in range(41):
            a = i / 40 * 2 * math.pi + k * 0.15
            pts.append((320 + math.cos(a) * (w / 2 + 40) + rnd.uniform(-5, 5), 152 + math.sin(a) * (h / 2 + 34) + rnd.uniform(-4, 4)))
        d.line(pts, fill=(230, 40, 60), width=5, joint="curve")
    escreve(d, (320, 270), LEG, F("permanent-marker", 34), (230, 40, 60))
    return im


def neon():
    im = fundo((14, 10, 26)); d = ImageDraw.Draw(im)
    for x in range(0, W, 32):
        d.line([(x, 0), (x, H)], fill=(24, 18, 40))
    c = camada(); dc = ImageDraw.Draw(c)
    escreve(dc, (320, 145), NOME, F("monoton", 64), (255, 80, 220))
    escreve(dc, (320, 250), LEG, F("bebas-neue", 50), (80, 240, 255), sp=4)
    brilho(im, c, 10, 3)
    return im


def extrudado_3d():
    im = fundo((245, 240, 255)); d = ImageDraw.Draw(im)
    fn = F("luckiest-guy", 76)
    for k in range(14, 0, -1):
        escreve(d, (320 + k, 150 + k), NOME, fn, (90, 30, 150))
    escreve(d, (320, 150), NOME, fn, (200, 120, 255), sw=3, sc=(60, 15, 110))
    fl = F("luckiest-guy", 38)
    for k in range(6, 0, -1):
        escreve(d, (320 + k, 255 + k), LEG, fl, (20, 20, 24), sp=5)
    escreve(d, (320, 255), LEG, fl, (255, 220, 60), sw=2, sc=(20, 20, 24), sp=5)
    return im


def contorno():
    im = fundo((245, 245, 245)); d = ImageDraw.Draw(im)
    fn = F("anton", 96)
    escreve(d, (326, 156), NOME, fn, (255, 205, 0))
    escreve(d, (320, 150), NOME, fn, (245, 245, 245), sw=4, sc=(20, 20, 24))
    escreve(d, (320, 262), LEG, F("anton", 36), (20, 20, 24), sp=6)
    return im


def quadrinho_pow():
    im = fundo((255, 250, 235)); d = ImageDraw.Draw(im)
    pts = []
    for i in range(36):
        a = i / 36 * 2 * math.pi
        r = 260 if i % 2 == 0 else 200
        pts.append((320 + math.cos(a) * r, 175 + math.sin(a) * r * 0.62))
    d.polygon(pts, fill=(230, 40, 50), outline=(20, 20, 24), width=6)
    escreve(d, (326, 146), NOME, F("bangers", 92), (20, 20, 24))
    escreve(d, (320, 140), NOME, F("bangers", 92), (255, 225, 40), sw=5, sc=(20, 20, 24))
    d.rectangle((160, 222, 480, 270), fill="white", outline=(20, 20, 24), width=4)
    escreve(d, (320, 246), LEG, F("bangers", 36), (20, 20, 24), sp=2)
    return im


def quadro_giz():
    im = fundo((36, 64, 52)); d = ImageDraw.Draw(im)
    rnd = random.Random(5)
    for _ in range(900):
        x, y = rnd.randrange(W), rnd.randrange(H)
        d.point((x, y), fill=(52, 82, 68))
    c = camada(); dc = ImageDraw.Draw(c)
    escreve(dc, (320, 150), "Seu Orlando", F("caveat", 100), (240, 240, 232))
    escreve(dc, (320, 245), "o véio das plantas", F("caveat", 50), (255, 235, 150))
    # textura de giz: apaga pontinhos
    px = c.load()
    for _ in range(9000):
        x, y = rnd.randrange(W), rnd.randrange(H)
        r, g, b, a = px[x, y]
        if a:
            px[x, y] = (r, g, b, int(a * 0.25))
    im.alpha_composite(c.filter(ImageFilter.GaussianBlur(0.6)))
    return im


def caderno_esboco():
    im = fundo((252, 252, 246)); d = ImageDraw.Draw(im)
    for y in range(40, H, 34):
        d.line([(0, y), (W, y)], fill=(170, 200, 235), width=2)
    d.line([(70, 0), (70, H)], fill=(240, 140, 140), width=2)
    c = camada(); dc = ImageDraw.Draw(c)
    escreve(dc, (330, 145), "Seu Orlando", F("caveat", 96), (70, 70, 78))
    escreve(dc, (330, 245), "o véio das plantas", F("caveat", 48), (70, 70, 78))
    c2 = c.copy(); im.alpha_composite(c2.transform(c.size, Image.AFFINE, (1, 0, 1.5, 0, 1, 1)))
    im.alpha_composite(c)
    return im


def suico_minimal():
    im = fundo((242, 240, 236)); d = ImageDraw.Draw(im)
    d.rectangle((60, 90, 72, 270), fill=(230, 40, 30))
    d.text((96, 85), "SEU", font=F("inter", 52), fill=(20, 20, 24))
    d.text((96, 135), "ORLANDO", font=F("inter", 84), fill=(20, 20, 24))
    d.text((100, 240), LEG.lower(), font=F("inter_md", 26), fill=(110, 110, 110))
    return im


def vidro():
    im = fundo((0, 0, 0)); d = ImageDraw.Draw(im)
    for i, (cx, cy, r, cor) in enumerate([(160, 120, 150, (255, 110, 170)), (470, 250, 170, (90, 150, 255)), (520, 70, 90, (255, 210, 90))]):
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=cor)
    im = im.filter(ImageFilter.GaussianBlur(40))
    card = camada(); dc = ImageDraw.Draw(card)
    dc.rounded_rectangle((90, 95, 550, 275), 28, fill=(255, 255, 255, 60), outline=(255, 255, 255, 150), width=2)
    im.alpha_composite(card); d = ImageDraw.Draw(im)
    escreve(d, (320, 165), NOME, F("inter", 60), "white")
    escreve(d, (320, 230), LEG, F("inter_md", 26), (255, 255, 255, 220), sp=3)
    return im


def cinematografico():
    im = fundo((10, 10, 12)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 40), fill="black"); d.rectangle((0, H - 40, W, H), fill="black")
    escreve(d, (320, 160), NOME, F("serif", 60), (235, 225, 200), sp=14)
    d.line([(250, 205), (390, 205)], fill=(200, 170, 110), width=2)
    escreve(d, (320, 235), LEG, F("inter_lt", 22), (200, 190, 170), sp=8)
    return im


def duotone_riso():
    im = fundo((246, 240, 230))
    for cor, dx, dy in [((255, 72, 176, 210), -4, -3), ((47, 107, 255, 210), 4, 3)]:
        c = camada(); dc = ImageDraw.Draw(c)
        escreve(dc, (320 + dx, 150 + dy), NOME, F("bebas-neue", 120), cor)
        escreve(dc, (320 + dx, 250 + dy), LEG, F("bebas-neue", 46), cor, sp=5)
        im = ImageChops.multiply(im, Image.alpha_composite(Image.new("RGBA", (W, H), "white"), c))
    return im


def pixel():
    im = fundo((40, 44, 80)); d = ImageDraw.Draw(im)
    d.rectangle((50, 100, 590, 280), fill=(16, 16, 40), outline="white", width=6)
    d.rectangle((62, 112, 578, 268), outline=(120, 120, 200), width=3)
    escreve(d, (320, 160), NOME, F("press-start-2p", 40), (255, 230, 80))
    escreve(d, (320, 222), LEG, F("press-start-2p", 20), "white")
    d.polygon([(545, 245), (565, 245), (555, 258)], fill="white")
    return im


def terminal():
    im = fundo((8, 12, 8)); d = ImageDraw.Draw(im)
    c = camada(); dc = ImageDraw.Draw(c)
    dc.text((60, 120), "> " + NOME, font=F("mono", 52), fill=(60, 255, 120))
    dc.text((60, 200), "  " + LEG.lower() + "_", font=F("mono", 28), fill=(60, 255, 120))
    brilho(im, c, 6, 1)
    for y in range(0, H, 4):
        d.line([(0, y), (W, y)], fill=(0, 0, 0, 90))
    return im


def grafite():
    im = fundo((107, 91, 83)); d = ImageDraw.Draw(im)
    for y in range(0, H, 30):
        off = 0 if (y // 30) % 2 == 0 else 40
        for x in range(-40 + off, W, 80):
            d.rectangle((x + 2, y + 2, x + 78, y + 28), fill=(125, 106, 96))
    c = camada(); dc = ImageDraw.Draw(c)
    escreve(dc, (320, 150), NOME, F("permanent-marker", 76), (255, 43, 214), sw=3, sc=(57, 255, 20))
    rnd = random.Random(2)
    for i in range(9):
        x = 140 + i * 42 + rnd.randint(-8, 8); ln = rnd.randint(14, 46)
        dc.rectangle((x, 180, x + 3, 180 + ln), fill=(255, 43, 214)); dc.ellipse((x - 2, 178 + ln, x + 5, 185 + ln), fill=(255, 43, 214))
    brilho(im, c, 5, 1)
    escreve(ImageDraw.Draw(im), (320, 270), LEG, F("permanent-marker", 34), "white")
    return im


def synthwave():
    im = fundo((0, 0, 0)); d = ImageDraw.Draw(im)
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=(int(18 + 200 * t), int(0 + 20 * t), int(46 + 120 * t)))
    m = camada(); dm = ImageDraw.Draw(m)
    escreve(dm, (320, 150), NOME, F("bebas-neue", 118), "white")
    grad = Image.new("RGBA", (W, H)); dg = ImageDraw.Draw(grad)
    for y in range(H):
        t = max(0, min(1, (y - 100) / 100))
        cor = (int(255 - 40 * t), int(240 - 160 * t), int(120 + 100 * t)) if y < 150 else (int(80 + 150 * t), int(200 - 80 * t), 255)
        dg.line([(0, y), (W, y)], fill=cor)
    som = camada(); ImageDraw.Draw(som)
    escreve(d, (324, 154), NOME, F("bebas-neue", 118), (60, 0, 90))
    im.paste(grad, (0, 0), m)
    c = camada(); dc = ImageDraw.Draw(c)
    escreve(dc, (320, 250), LEG, F("caveat", 56), (255, 80, 220))
    brilho(im, c, 8, 2)
    return im


def manga():
    im = fundo((255, 255, 255)); d = ImageDraw.Draw(im)
    rnd = random.Random(7)
    for i in range(80):
        a = i / 80 * 2 * math.pi + rnd.uniform(-0.02, 0.02); w = 0.012 + rnd.random() * 0.02; r0 = 190 + rnd.random() * 40
        d.polygon([(320 + math.cos(a - w) * 600, 180 + math.sin(a - w) * 600), (320 + math.cos(a) * r0, 180 + math.sin(a) * r0 * 0.6), (320 + math.cos(a + w) * 600, 180 + math.sin(a + w) * 600)], fill=(20, 20, 20))
    escreve(d, (320, 150), NOME, F("bangers", 96), (20, 20, 20), sw=8, sc="white")
    escreve(d, (320, 240), LEG, F("bangers", 40), "white", sw=6, sc=(20, 20, 20))
    return im


def vhs():
    im = fundo((16, 16, 22)); d = ImageDraw.Draw(im)
    fn = F("inter", 70)
    for cor, dx in [((255, 0, 60, 160), -4), ((0, 220, 255, 160), 4)]:
        c = camada(); escreve(ImageDraw.Draw(c), (320 + dx, 160), NOME, fn, cor); im.alpha_composite(c)
    escreve(d, (320, 160), NOME, fn, "white")
    escreve(d, (320, 235), LEG, F("mono", 26), (230, 230, 230))
    d.text((40, 30), "PLAY ▶", font=F("mono", 26), fill="white")
    d.text((470, 310), "SP 0:00:12", font=F("mono", 20), fill="white")
    for y in range(0, H, 3):
        d.line([(0, y), (W, y)], fill=(0, 0, 0, 70))
    return im


def onda():
    im = fundo((255, 248, 236)); d = ImageDraw.Draw(im)
    fn = F("luckiest-guy", 72)
    cores = [(255, 80, 80), (255, 160, 40), (250, 200, 30), (60, 190, 90), (40, 150, 240), (150, 90, 230)]
    w, _, _ = tam(d, NOME, fn, 4); x = 320 - w / 2
    for i, ch in enumerate(NOME):
        y = 150 + math.sin(i * 0.8) * 14
        d.text((x + 4, y + 4), ch, font=fn, fill=(20, 20, 24), anchor="lm")
        d.text((x, y), ch, font=fn, fill=cores[i % 6], anchor="lm", stroke_width=3, stroke_fill=(20, 20, 24))
        x += d.textlength(ch, font=fn) + 4
    escreve(d, (320, 255), LEG, F("luckiest-guy", 34), (20, 20, 24), sp=2)
    return im


def nanquim():
    im = fundo((241, 234, 219)); d = ImageDraw.Draw(im)
    rnd = random.Random(9)
    pts = [(60 + i * 13, 215 + math.sin(i * 0.4) * 6 + rnd.uniform(-2, 2)) for i in range(41)]
    d.line(pts, fill=(25, 25, 25), width=40, joint="curve")
    escreve(d, (320, 140), NOME, F("permanent-marker", 74), (20, 20, 20))
    escreve(d, (320, 215), LEG, F("special-elite", 30), (241, 234, 219), sp=2)
    d.rectangle((540, 270, 590, 320), fill=(198, 40, 40))
    d.rectangle((548, 278, 582, 312), outline=(241, 234, 219), width=3)
    return im


def cartaz_lambe():
    """Bonus: tipografia de cartaz (Abril Fatface + Bebas), preto e branco."""
    im = fundo((238, 233, 222)); d = ImageDraw.Draw(im)
    d.rectangle((40, 40, 600, 320), outline=(20, 20, 24), width=6)
    escreve(d, (320, 140), NOME, F("abril-fatface", 64), (20, 20, 24))
    d.rectangle((40, 205, 600, 262), fill=(20, 20, 24))
    escreve(d, (320, 233), LEG, F("bebas-neue", 44), (238, 233, 222), sp=6)
    return im


def letreiro_pacifico():
    """Bonus: letreiro de loja antiga (Pacifico)."""
    im = fundo((30, 70, 80)); d = ImageDraw.Draw(im)
    escreve(d, (325, 145), "Seu Orlando", F("pacifico", 78), (10, 30, 36))
    escreve(d, (320, 140), "Seu Orlando", F("pacifico", 78), (255, 236, 200))
    d.rounded_rectangle((150, 220, 490, 268), 24, fill=(230, 90, 60))
    escreve(d, (320, 244), LEG, F("bebas-neue", 36), "white", sp=3)
    return im


ESTILOS = [
    ("tarja-nome", "Tarja de nome", tarja_nome),
    ("marca-texto", "Marca-texto", marca_texto),
    ("escrita-mao", "Escrita à mão", escrita_mao),
    ("maquina-escrever", "Máquina de escrever", maquina_escrever),
    ("caixa-desenhada", "Caixa desenhada", caixa_desenhada),
    ("texto-neon", "Neon pulsando", neon),
    ("texto-3d-extrudado", "Texto 3D", extrudado_3d),
    ("texto-contorno", "Texto contorno", contorno),
    ("quadrinho", "Quadrinho POW", quadrinho_pow),
    ("quadro-giz", "Quadro de giz", quadro_giz),
    ("caderno-esboco", "Caderno / lápis", caderno_esboco),
    ("suico", "Suíço minimal", suico_minimal),
    ("vidro", "Vidro (glass)", vidro),
    ("cinematografico", "Cinematográfico", cinematografico),
    ("risografia", "Risografia / duotone", duotone_riso),
    ("pixel", "Pixel (videogame)", pixel),
    ("terminal", "Terminal", terminal),
    ("grafite", "Grafite / spray", grafite),
    ("synthwave", "Synthwave anos 80", synthwave),
    ("manga", "Mangá", manga),
    ("vhs", "VHS", vhs),
    ("texto-onda", "Texto onda", onda),
    ("nanquim", "Nanquim", nanquim),
    ("cartaz", "Cartaz lambe-lambe", cartaz_lambe),
]


def main():
    cols = 4
    rows = math.ceil(len(ESTILOS) / cols)
    PAD, LAB = 24, 54
    folha = Image.new("RGB", (cols * (W + PAD) + PAD, rows * (H + LAB + PAD) + PAD + 90), (24, 22, 30))
    d = ImageDraw.Draw(folha)
    d.text((PAD, 28), "GIBILÂNDIA CITY · estilos de texto do artefato Studio Braba Effects (só os textos)", font=F("inter", 40), fill="white")
    fl = F("inter", 28)
    for i, (sid, nome, fn) in enumerate(ESTILOS):
        cx, cy = i % cols, i // cols
        x = PAD + cx * (W + PAD); y = 90 + PAD + cy * (H + LAB + PAD)
        folha.paste(fn().convert("RGB"), (x, y))
        d.rounded_rectangle((x, y + H + 8, x + 46, y + H + 46), 8, fill=(255, 205, 0))
        d.text((x + 23, y + H + 27), str(i + 1), font=fl, fill=(20, 20, 24), anchor="mm")
        d.text((x + 58, y + H + 27), nome, font=fl, fill="white", anchor="lm")
    os.makedirs(os.path.dirname(SAIDA), exist_ok=True)
    folha.save(SAIDA)
    print(SAIDA, folha.size)


if __name__ == "__main__":
    main()
