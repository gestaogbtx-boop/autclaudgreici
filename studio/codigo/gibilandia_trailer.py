"""Trailer fixo do canal Gibilândia City: quadros-chave (1920x1080) para aprovar antes de animar.

Uso: python3 gibilandia_trailer.py <pasta_de_saida>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont  # noqa: E402
import gibilandia_canal as gc  # noqa: E402
import gibilandia_personagens as gp  # noqa: E402
import gibilandia_ep01 as ep  # noqa: E402
from gibilandia_personagens import INK, peca, pessoa  # noqa: E402
from fonte_local import fonte  # noqa: E402

W, H = 1920, 1080
FONT_B = ep.FONT_B

# Falas da Dona Gibi (texto da dona do canal, só com a ortografia acertada)
FALAS = [
    "Ah, você chegou! Senta aqui que eu tenho uma fofoca fresquinha!",
    "É cada um que me aparece nessa cidade que você nem acredita.",
    "Tem o casal que se mudou agora, do gato fujão.",
    "Seu Orlando, o véio das plantas.",
    "A Mari é a ansiosa mais bem paga da rua. Viciada num ansiolítico.",
    "O Tito... ah, o Tito é um querido! Entregador de dia e comediante à noite.",
    "A doutora Clara, que parece que tá sempre fazendo ASMR, porque só fala sussurrando.",
    "Ixi, é tanta gente que tu precisa vir tomar um café comigo pelo menos uma vez na semana.",
    "Então se inscreve e ativa as notificações pra não perder o próximo capítulo. E seja bem-vindo a Gibilândia City!",
]


def recordatorio(img, texto, x=60, y=50, larg=900, size=40):
    """Caixa amarela de narração, como nos gibis (a Dona narrando fora de quadro)."""
    f = ImageFont.truetype(FONT_B, size)
    palavras, linhas, atual = texto.upper().split(), [], ""
    for p in palavras:
        t = (atual + " " + p).strip()
        if f.getlength(t) > larg and atual:
            linhas.append(atual)
            atual = p
        else:
            atual = t
    linhas.append(atual)
    lh = size * 1.2
    bw = max(f.getlength(l) for l in linhas) + 60
    bh = lh * len(linhas) + 40
    d = ImageDraw.Draw(img)
    d.rectangle([x + 10, y + 10, x + bw + 10, y + bh + 10], fill=INK)
    d.rectangle([x, y, x + bw, y + bh], fill=(255, 226, 92), outline=INK, width=6)
    for i, l in enumerate(linhas):
        d.text((x + 30, y + 20 + i * lh), l, font=f, fill=INK)


FONTES_RECORTE = [
    fonte("/usr/share/fonts/opentype/inter/Inter-Black.otf"),
    fonte("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"),
    fonte("/usr/share/fonts/truetype/crosextra/Caladea-Bold.ttf"),
    fonte("/usr/share/fonts/truetype/freefont/FreeSerifBold.ttf"),
    fonte("/usr/share/fonts/truetype/crosextra/Carlito-Bold.ttf"),
    fonte("/usr/share/fonts/truetype/freefont/FreeSansBold.ttf"),
    fonte("/usr/share/fonts/truetype/crosextra/Caladea-BoldItalic.ttf"),
]
# papel e cor da letra (revista, jornal, papel kraft, cartolina colorida)
PAPEIS = [((250, 248, 240), INK), ((24, 24, 28), (250, 248, 240)), ((232, 228, 216), INK), ((210, 206, 196), INK),
          ((255, 255, 255), INK), ((40, 40, 44), (255, 255, 255))]  # só papel de jornal: branco, creme, cinza e preto


def recorte(texto, size=110, seed=1, angulo=0):
    """Letras de recorte e colagem: cada letra recortada de um papel diferente, com fonte própria,
    bordas tortinhas, um pouco girada e com sombra, coladas lado a lado."""
    import random
    from PIL import ImageFilter
    rnd = random.Random(seed * 7919 + len(texto))
    pecas = []
    for i, ch in enumerate(texto):
        if ch == " ":
            pecas.append(None)
            continue
        sz = int(size * rnd.uniform(0.85, 1.12))
        f = ImageFont.truetype(FONTES_RECORTE[rnd.randrange(len(FONTES_RECORTE))], sz)
        papel, tinta = PAPEIS[rnd.randrange(len(PAPEIS))]
        l, t, r, b = f.getbbox(ch)
        pad = int(size * 0.14)
        w, h = r - l + 2 * pad, b - t + 2 * pad
        # contorno do recorte: polígono irregular em volta da letra
        pts = []
        for k in range(10):
            ang = 2 * 3.14159 * k / 10
            import math
            ex = w / 2 * 1.06 * (1 if abs(math.cos(ang)) > 0.3 else abs(math.cos(ang)) / 0.3) * (1 if math.cos(ang) >= 0 else -1)
            ey = h / 2 * 1.06 * (1 if abs(math.sin(ang)) > 0.3 else abs(math.sin(ang)) / 0.3) * (1 if math.sin(ang) >= 0 else -1)
            pts.append((ex + rnd.uniform(-pad * 0.5, pad * 0.5), ey + rnd.uniform(-pad * 0.5, pad * 0.5)))
        M = int(max(w, h) * 1.4) + 20
        c = M / 2
        lay = Image.new("RGBA", (M, M))
        sombra = Image.new("L", (M, M))
        ImageDraw.Draw(sombra).polygon([(c + x + 6, c + y + 8) for x, y in pts], fill=110)
        lay.paste(Image.new("RGBA", (M, M), INK), mask=sombra.filter(ImageFilter.GaussianBlur(2)))
        ImageDraw.Draw(lay).polygon([(c + x, c + y) for x, y in pts], fill=papel)
        ImageDraw.Draw(lay).text((c - (r - l) / 2 - l, c - (b - t) / 2 - t), ch, font=f, fill=tinta)
        lay = lay.rotate(rnd.uniform(-9, 9), resample=Image.BICUBIC)
        pecas.append((lay, w, rnd.uniform(-size * 0.08, size * 0.08)))
    larg = sum(p[1] * 0.92 if p else size * 0.35 for p in pecas) + size
    out = Image.new("RGBA", (int(larg), int(size * 2.2)))
    x = size * 0.5
    for p in pecas:
        if p is None:
            x += size * 0.35
            continue
        lay, w, dy = p
        out.alpha_composite(lay, (int(x + w / 2 - lay.width / 2), int(out.height / 2 + dy - lay.height / 2)))
        x += w * 0.92
    out = out.crop(out.getbbox())
    return out.rotate(angulo, resample=Image.BICUBIC, expand=True)


def etiqueta(texto, size=40, angulo=-2):
    """Tira de papel rasgada com o texto à máquina de escrever (legenda colada embaixo do nome)."""
    import random
    from PIL import ImageFilter
    rnd = random.Random(len(texto))
    f = ImageFont.truetype(fonte("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"), size)
    tw = f.getlength(texto)
    w, h = int(tw + size * 1.4), int(size * 1.9)
    M = 30
    lay = Image.new("RGBA", (w + 2 * M, h + 2 * M))
    topo = [(M + x, M + rnd.uniform(-5, 5)) for x in range(0, w + 1, 14)]
    base = [(M + x, M + h + rnd.uniform(-5, 5)) for x in range(w, -1, -14)]
    sombra = Image.new("L", lay.size)
    ImageDraw.Draw(sombra).polygon([(x + 6, y + 8) for x, y in topo + base], fill=110)
    lay.paste(Image.new("RGBA", lay.size, INK), mask=sombra.filter(ImageFilter.GaussianBlur(2)))
    ImageDraw.Draw(lay).polygon(topo + base, fill=(250, 248, 238))
    ImageDraw.Draw(lay).text((M + w / 2, M + h / 2), texto, font=f, fill=INK, anchor="mm")
    return lay.rotate(angulo, resample=Image.BICUBIC, expand=True)


def cola(img, peca_img, cx, cy):
    img.alpha_composite(peca_img, (int(cx - peca_img.width / 2), int(cy - peca_img.height / 2)))


def tchau(ficha, aceno):
    """Mesma ficha, com a mão do lado direito da tela dando tchau (a outra continua segurando o objeto)."""
    f = dict(ficha)
    esq = f.get("pose", ("baixo", "baixo"))[0]
    f["pose"] = (esq, "tchau")
    f["aceno"] = aceno
    return f


def cartao(ficha, nome, cor_nome, c1, c2, frase, extra=None, legenda=None, estilo="recorte"):
    """Quadro de apresentação de um morador: fundo de explosão, personagem grande e adesivo com o nome."""
    img = gc.burst((W, H), 620, 1080, 0, 0, 30, c1, c2)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 1000, W, H], fill=(214, 210, 200))
    d.line([(0, 1000), (W, 1000)], fill=INK, width=6)
    pessoa(img, 620, 1010, 1.32, tchau(ficha, 20))
    if extra:
        extra(img)
    img = ep.acabamento(img)
    import gibilandia_letras as gl
    cola(img, gl.nome(estilo, nome, 120 if len(nome) < 9 else 100, 4), 1440, 540)
    if legenda:
        cola(img, gl.legenda(estilo, legenda), 1440, 720)
    recordatorio(img, frase, x=1000, y=60, larg=780)
    return img


def q1_janela():
    fundo, dona, pos, frente = ep.cena1_camadas()
    img = fundo.copy()
    img.alpha_composite(dona, pos)
    img.alpha_composite(frente)
    img = ep.acabamento(img)
    ep.balao(img, FALAS[0].upper(), 1640, 250, (1260, 430), larg=420, size=40)
    return img


def q2_rua():
    img = Image.new("RGBA", (W, H))
    ep.cena_rua(img, com_caminhao=False)
    img = ep.acabamento(img)
    t1 = gc.lettering("GIBILÂNDIA", 150, stroke=14, shadow=14, angle=4)
    cola(img, t1, 1000, 560)
    cola(img, gc.adesivo("CITY", 90, angle=4), 1420, 690)
    recordatorio(img, FALAS[1], x=600, y=60, larg=760)
    return img


def q3_casal(estilo="recorte"):
    import gibilandia_letras as gl
    img = ep.cena2(baloes=False)
    cola(img, gl.nome(estilo, "LÉO & BIA", 72, -3), 1000, 150)
    recordatorio(img, FALAS[2], x=60, y=50, larg=560, size=36)
    return img


def _fala_rosa(img):
    """A Lurdes (a rosa) respondendo: balãozinho."""
    ep.balao(img, "OI!", 330, 330, (560, 480), larg=120, size=44)


def _gotas_mari(img):
    for x, y in ((470, 250), (800, 230), (830, 320)):
        peca(img, lambda m, x=x, y=y: m.polygon([(x, y - 30), (x + 18, y + 6), (x, y + 22), (x - 18, y + 6)], fill=255), (140, 200, 250), ow=4)


def _microfone_tito(img):
    """Holofote do palco atrás do Tito: ele é comediante à noite."""
    peca(img, lambda m: m.line([(1000, 1000), (1000, 560)], fill=255, width=12), (90, 90, 100), ow=4)
    peca(img, lambda m: m.ellipse([968, 470, 1032, 570], fill=255), (60, 60, 70))
    d = ImageDraw.Draw(img)
    for y in range(486, 560, 14):
        d.line([(976, y), (1024, y)], fill=(130, 130, 140), width=3)


def _shhh(img):
    cola(img, gc.lettering("shhh...", 70, fill=(250, 250, 250), stroke=8, shadow=6, angle=8), 300, 330)


def q4_orlando(estilo="recorte"):
    return cartao(gp.ORLANDO, "SEU ORLANDO", (60, 150, 70), (200, 236, 170), (170, 220, 140), FALAS[3],
                  extra=_fala_rosa, legenda="O VÉIO DAS PLANTAS", estilo=estilo)


def q5_mari():
    return cartao(gp.MARI, "MARI", (60, 70, 160), (196, 214, 250), (170, 192, 244), FALAS[4],
                  extra=_gotas_mari, legenda="ANSIOSA (E BEM PAGA)")


def q6_tito():
    return cartao(gp.TITO, "TITO", (240, 100, 30), (255, 214, 120), (255, 190, 90), FALAS[5],
                  extra=_microfone_tito, legenda="ENTREGADOR E COMEDIANTE")


def q7_clara():
    return cartao(gp.CLARA, "DRA. CLARA", (40, 160, 150), (190, 236, 228), (160, 220, 212), FALAS[6],
                  extra=_shhh, legenda="SÓ FALA SUSSURRANDO")


def q8_cafe():
    img = gc.burst((W, H), 760, 1080, 0, 0, 32, (255, 226, 92), (255, 176, 60))
    dona = ep.dona_img().crop((0, 440, 1080, 1700))
    k = 0.80
    dona = dona.resize((int(dona.width * k), int(dona.height * k)), Image.LANCZOS)
    img.alpha_composite(dona, (760 - dona.width // 2, H - dona.height + 30))
    # mesinha com a segunda xícara, a do convidado
    d = ImageDraw.Draw(img)
    peca(img, lambda m: m.rounded_rectangle([1180, 860, 1900, 920], 20, fill=255), (150, 90, 50))
    peca(img, lambda m: m.rectangle([1500, 920, 1580, H + 20], fill=255), (130, 76, 40))
    peca(img, lambda m: m.ellipse([1360, 830, 1560, 870], fill=255), (250, 250, 250))
    peca(img, lambda m: m.rounded_rectangle([1400, 740, 1520, 850], 30, fill=255), (240, 120, 150))
    peca(img, lambda m: m.ellipse([1500, 765, 1560, 825], fill=255, outline=0, width=0), (240, 120, 150))
    d = ImageDraw.Draw(img)
    for x in (1430, 1460, 1490):
        d.arc([x - 14, 660, x + 14, 730], 100, 260, fill=(250, 250, 250), width=6)
    img = ep.acabamento(img)
    cola(img, recorte("PRA VOCÊ", 70, seed=5, angulo=6), 1640, 690)
    ep.balao(img, FALAS[7].upper(), 1450, 230, (1000, 420), larg=600, size=38)
    return img


def q9_inscreva():
    img = gc.burst((W, H), 960, 540, 0, 0, 36, (116, 184, 236), (150, 206, 246))
    dona = ep.dona_img().crop((0, 440, 1080, 1700))
    k = 0.62
    dona = dona.resize((int(dona.width * k), int(dona.height * k)), Image.LANCZOS)
    img.alpha_composite(dona, (330 - dona.width // 2, H - dona.height + 20))
    img = ep.acabamento(img)
    cola(img, gc.lettering("GIBILÂNDIA", 170, stroke=15, shadow=15, angle=4), 1220, 330)
    cola(img, gc.adesivo("CITY", 100, angle=4), 1700, 460)
    cola(img, gc.botao_inscrever(70), 1180, 620)
    recordatorio(img, "SE INSCREVE E ATIVA O SININHO!", x=860, y=770, larg=820, size=36)
    return img


QUADROS = [q1_janela, q2_rua, q3_casal, q4_orlando, q5_mari, q6_tito, q7_clara, q8_cafe, q9_inscreva]


def main(out):
    os.makedirs(out, exist_ok=True)
    mini = []
    for i, q in enumerate(QUADROS, 1):
        im = q().convert("RGB")
        im.save(os.path.join(out, f"T{i}-{q.__name__[3:]}.png"))
        mini.append(im.resize((640, 360), Image.LANCZOS))
        print("ok", i, q.__name__)
    folha = Image.new("RGB", (640 * 3 + 40, 360 * 3 + 40), (30, 30, 34))
    for i, m in enumerate(mini):
        folha.paste(m, (10 + (i % 3) * 650, 10 + (i // 3) * 370))
    folha.save(os.path.join(out, "T0-todos.png"))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "trailer")
