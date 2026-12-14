"""Gibilândia City, episódio 1 "O caminhão de mudança": prints das primeiras cenas (1920x1080).

Uso: python3 gibilandia_ep01.py <pasta_de_saida>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont  # noqa: E402
import gibilandia_canal as gc  # noqa: E402
import gibilandia_personagens as gp  # noqa: E402
from gibilandia_personagens import INK, peca, pessoa  # noqa: E402
from fonte_local import fonte  # noqa: E402

W, H = 1920, 1080
CHAO = 930
TEAL, SAIA = (64, 168, 168), (142, 112, 196)
FONT_B = fonte("/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf")

_DONA = {}


def dona_img(boca="sorriso", janela=True, olhar=1):
    if (boca, janela, olhar) not in _DONA:
        import dona_gibi as dg
        _DONA[(boca, janela, olhar)] = dg.dona_gibi(fundo=False, boca=boca, janela=janela, olhar=olhar)
    return _DONA[(boca, janela, olhar)]


def cabeca_dona(img, hc, s):
    k = 0.58 * s
    crop = dona_img().crop((180, 440, 900, 1205))
    crop = crop.resize((int(crop.width * k), int(crop.height * k)), Image.LANCZOS)
    img.alpha_composite(crop, (int(hc[0] - (540 - 180) * k), int(hc[1] + 118 * s - (1180 - 440) * k)))


def _casaquinho(img, X, Y, s):
    d = ImageDraw.Draw(img)
    d.polygon([(X(-22), Y(-400)), (X(22), Y(-400)), (X(18), Y(-232)), (X(-18), Y(-232))], fill=(250, 246, 236), outline=INK, width=int(4 * s))
    import math
    for fx, fy in ((-52, -360), (50, -330), (-46, -280), (52, -265)):
        for a in range(5):
            px, py = X(fx) + 8 * s * math.cos(a * 1.256), Y(fy) + 8 * s * math.sin(a * 1.256)
            d.ellipse([px - 6 * s, py - 6 * s, px + 6 * s, py + 6 * s], fill=(242, 120, 160))
        d.ellipse([X(fx) - 4 * s, Y(fy) - 4 * s, X(fx) + 4 * s, Y(fy) + 4 * s], fill=(255, 220, 90))


def _bolo(img, X, Y, s):
    peca(img, lambda d: d.ellipse([X(-85), Y(-300), X(85), Y(-270)], fill=255), (245, 245, 245))
    peca(img, lambda d: d.rounded_rectangle([X(-62), Y(-360), X(62), Y(-288)], int(14 * s), fill=255), (236, 150, 60))
    peca(img, lambda d: d.chord([X(-64), Y(-378), X(64), Y(-338)], 180, 360, fill=255), (110, 60, 40))
    peca(img, lambda d: d.rectangle([X(-64), Y(-360), X(64), Y(-346)], fill=255), (110, 60, 40), ow=0)
    d = ImageDraw.Draw(img)
    for x in (-40, -20, 0, 20, 40):
        d.ellipse([X(x - 4), Y(-366), X(x + 4), Y(-358)], fill=(255, 220, 90))


def dona(pose=("segura", "segura"), objeto=None):
    f = dict(pele=(240, 196, 165), camisa=TEAL, calca=SAIA, baixo="saia", sapato=INK,
             pose=pose, cabeca_img=cabeca_dona, detalhes_tronco=[_casaquinho])
    if objeto:
        f["objeto"] = objeto
    return f


# ---------------- cenários ----------------

def ceu(img):
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=(int(88 + 60 * t), int(172 + 34 * t), int(236 + 10 * t)))


def nuvem(img, cx, cy, s):
    def forma(m):
        for dx, dy, r in [(-60, 15, 52), (0, -8, 68), (64, 15, 52)]:
            m.ellipse([cx + (dx - r) * s, cy + (dy - r) * s, cx + (dx + r) * s, cy + (dy + r) * s], fill=255)
        m.rounded_rectangle([cx - 112 * s, cy + 10 * s, cx + 116 * s, cy + 67 * s], int(28 * s), fill=255)
    peca(img, forma, (252, 252, 248), ow=5)


def janelas(d, x0, y0, x1, y1, cores=((90, 160, 220), (250, 214, 90)), jw=96, jh=118, px=150, py=180):
    """Janelas em escala de gente: um personagem tem mais ou menos 3 janelas de altura."""
    k = 0
    y = y1 - jh
    while y > y0 - jh * 0.6:
        x = x0
        while x + jw < x1:
            d.rectangle([x, y, x + jw, y + jh], fill=cores[(k * 7 + int(x)) % 3 == 0], outline=INK, width=6)
            d.line([(x + jw / 2, y), (x + jw / 2, y + jh)], fill=INK, width=4)
            x += px
            k += 1
        y -= py
    return k


def rua(img):
    d = ImageDraw.Draw(img)
    d.rectangle([0, CHAO, W, CHAO + 40], fill=(214, 210, 200), outline=INK, width=5)
    for x in range(0, W, 320):
        d.line([(x, CHAO), (x, CHAO + 40)], fill=INK, width=3)
    d.rectangle([0, CHAO + 40, W, H], fill=(80, 82, 96), outline=INK, width=5)
    for x in range(30, W, 260):
        d.rectangle([x, H - 50, x + 140, H - 38], fill=(255, 220, 90))


PORTA_H = 470  # porta um pouco mais alta que os personagens (~430 px)


def porta(d, cx, cor=(150, 90, 50)):
    d.rectangle([cx - 115, CHAO - PORTA_H - 30, cx + 115, CHAO], fill=(250, 248, 240), outline=INK, width=6)
    d.rectangle([cx - 90, CHAO - PORTA_H, cx + 90, CHAO], fill=cor, outline=INK, width=6)
    d.rectangle([cx - 60, CHAO - PORTA_H + 40, cx + 60, CHAO - PORTA_H + 160], fill=(150, 205, 235), outline=INK, width=5)
    d.ellipse([cx + 52, CHAO - 250, cx + 72, CHAO - 230], fill=(250, 210, 90), outline=INK, width=3)


def predio(d, x, larg, cor, topo=-80):
    d.rectangle([x, topo, x + larg, CHAO], fill=cor, outline=INK, width=7)
    # térreo: toldo e vitrine
    d.rectangle([x, CHAO - 560, x + larg, CHAO - 520], fill=(250, 248, 240), outline=INK, width=6)
    janelas(d, x + 40, topo + 40, x + larg - 20, CHAO - 620)
    # vitrine do térreo
    d.rectangle([x + 30, CHAO - 470, x + larg - 30, CHAO - 150], fill=(150, 205, 235), outline=INK, width=6)
    d.line([(x + larg / 2, CHAO - 470), (x + larg / 2, CHAO - 150)], fill=INK, width=5)
    d.rectangle([x + 30, CHAO - 150, x + larg - 30, CHAO], fill=(250, 248, 240), outline=INK, width=6)


def letreiro_caminhao(larg):
    """MUDANÇAS / TEIXEIRINHA pintado direto no baú, em letra de gibi (sem placa)."""
    l1 = gc.lettering("MUDANÇAS", 70, fill=(230, 60, 50), stroke=8, shadow=8, angle=0)
    l2 = gc.lettering("TEIXEIRINHA", 120, fill=(255, 200, 50), stroke=10, shadow=10, angle=0)
    if l2.width > larg - 40:
        k = (larg - 40) / l2.width
        l2 = l2.resize((int(l2.width * k), int(l2.height * k)), Image.LANCZOS)
    t = Image.new("RGBA", (max(l1.width, l2.width), l1.height + l2.height - 50))
    t.alpha_composite(l1, ((t.width - l1.width) // 2, 0))
    t.alpha_composite(l2, ((t.width - l2.width) // 2, l1.height - 50))
    return t.rotate(4, resample=Image.BICUBIC, expand=True)


_LETREIRO = {}


def pilha_caixas(img, x):
    """Caixas de mudança empilhadas na calçada (base na linha dos pés), com sombra."""
    d = ImageDraw.Draw(img)
    chao = CHAO + 14
    d.ellipse([x - 20, chao - 12, x + 340, chao + 8], fill=(150, 146, 138))
    for bx, by in ((x, chao - 140), (x + 160, chao - 140), (x + 80, chao - 280)):
        d.rectangle([bx, by, bx + 150, by + 140], fill=(206, 160, 100), outline=INK, width=6)
        d.line([(bx + 75, by), (bx + 75, by + 140)], fill=(160, 120, 70), width=10)


def caminhao(img, x, larg_bau=660, caixas=False, giro=0.0, dy=0):
    """Caminhão em escala: o baú é mais alto que os personagens.
    giro: ângulo das rodas (radianos); dy: balanço da carroceria."""
    import math
    d = ImageDraw.Draw(img)
    base = CHAO + 120  # rodas no asfalto (o caminhão fica na rua, na frente da calçada)
    bx1 = x + larg_bau
    yb = base + dy
    d.rounded_rectangle([x, yb - 700, bx1, yb - 120], 18, fill=(240, 240, 236), outline=INK, width=8)
    if larg_bau not in _LETREIRO:
        _LETREIRO[larg_bau] = letreiro_caminhao(larg_bau)
    t = _LETREIRO[larg_bau]
    img.alpha_composite(t, (int((x + bx1) / 2 - t.width / 2), int(yb - 420 - t.height / 2)))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([bx1, yb - 500, bx1 + 330, yb - 120], 30, fill=(240, 196, 60), outline=INK, width=8)
    d.polygon([(bx1 + 40, yb - 460), (bx1 + 200, yb - 460), (bx1 + 290, yb - 300), (bx1 + 40, yb - 300)], fill=(150, 205, 235), outline=INK, width=6)
    for wx in (x + 170, bx1 - 150, bx1 + 190):
        cy = base - 105
        d.ellipse([wx - 105, base - 210, wx + 105, base], fill=INK)
        d.ellipse([wx - 48, cy - 48, wx + 48, cy + 48], fill=(180, 180, 190), outline=(60, 60, 70), width=4)
        for k in range(3):  # raios da calota (giram na animação)
            a = giro + k * 2 * math.pi / 3
            d.line([(wx, cy), (wx + 40 * math.cos(a), cy + 40 * math.sin(a))], fill=(90, 90, 100), width=7)
        d.ellipse([wx - 10, cy - 10, wx + 10, cy + 10], fill=(90, 90, 100))


def cena_rua(img, com_caminhao=True, caminhao_x=640, caixas_x=None, personagens=None):
    """personagens: função desenhada na calçada ANTES do caminhão (que está na rua, mais perto da câmera)."""
    ceu(img)
    d = ImageDraw.Draw(img)
    d = ImageDraw.Draw(img)
    # prédios do fundo, que passam do topo da tela (estão na escala dos personagens)
    predio(d, 560, 380, (170, 140, 220), topo=250)
    predio(d, 960, 400, (240, 150, 190), topo=-40)
    predio(d, 1380, 300, (120, 196, 140), topo=200)
    # casa da Dona Gibi (esquerda): parede amarela, janela da fofoca e porta
    d.rectangle([-20, -20, 560, CHAO], fill=(250, 204, 70), outline=INK, width=8)
    d.rectangle([60, 120, 300, 360], fill=(92, 74, 104), outline=INK, width=7)
    d.polygon([(60, 120), (150, 120), (90, 360), (60, 360)], fill=(242, 120, 160), outline=INK)
    d.polygon([(300, 120), (210, 120), (270, 360), (300, 360)], fill=(242, 120, 160), outline=INK)
    d.rectangle([40, 360, 320, 390], fill=(150, 90, 50), outline=INK, width=6)
    porta(d, 430)
    # casa 12 (direita)
    d.rectangle([1640, -20, 1940, CHAO], fill=(120, 180, 230), outline=INK, width=8)
    porta(d, 1790, cor=(110, 80, 60))
    peca(img, lambda m: m.ellipse([1735, 250, 1845, 330], fill=255), (255, 255, 255))
    ImageDraw.Draw(img).text((1790, 290), "12", font=ImageFont.truetype(FONT_B, 48), fill=INK, anchor="mm")
    rua(img)
    if caixas_x is not None:
        pilha_caixas(img, caixas_x)
    if personagens:
        personagens(img)
    if com_caminhao:
        caminhao(img, caminhao_x)


def balao(img, texto, cx, cy, ponta, larg=560, size=40):
    """Balão de fala branco, contorno preto e rabinho apontando para quem fala."""
    f = ImageFont.truetype(FONT_B, size)
    palavras, linhas, atual = texto.split(), [], ""
    for p in palavras:
        t = (atual + " " + p).strip()
        if f.getlength(t) > larg and atual:
            linhas.append(atual)
            atual = p
        else:
            atual = t
    linhas.append(atual)
    lh = size * 1.22
    bw = max(f.getlength(l) for l in linhas) + 90
    bh = lh * len(linhas) + 60

    def forma(d):
        d.rounded_rectangle([cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2], int(min(bh / 2, 60)), fill=255)
        bx = cx + max(-bw / 3, min(bw / 3, (ponta[0] - cx) * 0.4))
        by = cy + (bh / 2 - 6 if ponta[1] > cy else -bh / 2 + 6)
        d.polygon([(bx - 26, by), (bx + 26, by), ponta], fill=255)
    peca(img, forma, (255, 255, 255), ow=5)
    d = ImageDraw.Draw(img)
    y0 = cy - lh * len(linhas) / 2 + lh / 2
    for i, l in enumerate(linhas):
        d.text((cx, y0 + i * lh), l, font=f, fill=INK, anchor="mm")


def acabamento(img):
    return gc.halftone(img, period=10, forca=0.10, satur=1.12)


# ---------------- cenas ----------------

def dona_janela(boca="sorriso", olhar=1):
    """Dona Gibi recortada e no tamanho da cena da janela (boca: sorriso, meia ou aberta)."""
    dona = dona_img(boca, olhar=olhar).crop((60, 440, 1020, 1790))
    k = 0.70
    return dona.resize((int(dona.width * k), int(dona.height * k)), Image.LANCZOS)


BALAO1 = ("VOCÊ NÃO SABE O QUE ACONTECEU ONTEM NA RUA DAS FLORES...", 1640, 260, (1260, 430), 420, 40)


def cena1_camadas():
    """Camadas da cena 1 para animar: fundo, Dona (sprite e posição) e frente (moldura e floreira)."""
    fundo = Image.new("RGBA", (W, H), (250, 214, 140))
    img = fundo
    d = ImageDraw.Draw(img)
    for y in range(0, H, 60):  # tijolinhos
        off = 0 if (y // 60) % 2 else 60
        for x in range(-off, W, 120):
            d.rectangle([x + 4, y + 4, x + 116, y + 56], outline=(232, 186, 112), width=4)
    jx0, jy0, jx1, jy1 = 520, 70, 1400, 1010
    d.rectangle([jx0, jy0, jx1, jy1], fill=(96, 80, 120), outline=INK, width=8)
    # cortinas
    for sx, x in ((1, jx0), (-1, jx1)):
        peca(img, lambda m, x=x, sx=sx: m.polygon([(x, jy0), (x + sx * 230, jy0), (x + sx * 120, jy0 + 420), (x + sx * 200, jy1 - 140), (x, jy1 - 140)], fill=255), (242, 120, 160))
    dona = dona_janela()
    pos = (960 - dona.width // 2, jy1 - dona.height + 40)
    img = frente = Image.new("RGBA", (W, H))
    d = ImageDraw.Draw(img)
    d.rectangle([jx0 - 18, jy0 - 18, jx1 + 18, jy1 + 18], outline=(250, 248, 240), width=40)
    d.rectangle([jx0 - 18, jy0 - 18, jx1 + 18, jy1 + 18], outline=INK, width=7)
    d.rectangle([jx0 + 16, jy0 + 16, jx1 - 16, jy1 - 16], outline=INK, width=6)
    # floreira embaixo da janela
    peca(img, lambda m: m.rectangle([jx0 - 40, jy1 + 10, jx1 + 40, H + 20], fill=255), (150, 90, 50))
    for x in range(jx0 - 10, jx1 + 30, 70):
        peca(img, lambda m, x=x: m.ellipse([x - 26, jy1 - 6, x + 26, jy1 + 40], fill=255), (120, 196, 120))
        peca(img, lambda m, x=x: m.ellipse([x - 14, jy1 - 4, x + 14, jy1 + 22], fill=255), (242, 120, 160) if x % 140 else (255, 214, 60))
    return fundo, dona, pos, frente


def cena1():
    """Janela da Dona Gibi, manhã: close nela com a xícara."""
    fundo, dona, pos, frente = cena1_camadas()
    img = fundo.copy()
    img.alpha_composite(dona, pos)
    img.alpha_composite(frente)
    img = acabamento(img)
    t, cx, cy, pt, lg, sz = BALAO1
    balao(img, t, cx, cy, pt, larg=lg, size=sz)
    return img


BALOES2 = [("OLHA ESSA LUZ, BIA! OLHA ESSA RUA! VOU FOTOGRAFAR TUDO!", 480, 170, (230, 440), 440, 38),
           ("VOCÊ VAI É CARREGAR CAIXA. FORAM 47 CAIXAS. EU CONTEI.", 1430, 170, (1770, 420), 420, 38)]


def _caixa_pipoca(im, X, Y, s):
    peca(im, lambda m: m.rounded_rectangle([X(-80), Y(-340), X(80), Y(-220)], int(16 * s), fill=255), (110, 170, 230))
    dd = ImageDraw.Draw(im)
    for x in range(-50, 60, 22):
        dd.line([(X(x), Y(-320)), (X(x), Y(-240))], fill=INK, width=int(5 * s))
    dd.ellipse([X(-30), Y(-300), X(-10), Y(-282)], fill=(255, 210, 60))  # olho do Pipoca pela grade
    dd.ellipse([X(10), Y(-300), X(30), Y(-282)], fill=(255, 210, 60))


def cena2(baloes=True, boca_leo="sorriso", boca_bia="sorriso", colo=False):
    """Rua das Flores: o caminhão para na casa 12 (na rua); Léo fotografa, Bia segura a caixa do Pipoca."""
    img = Image.new("RGBA", (W, H))

    def gente(im):
        leo = dict(gp.LEO, pose=("camera", "camera"), olhar=1, boca=boca_leo)
        # câmera na altura dos olhos, deixando a boca à mostra
        leo["detalhes_frente"] = [lambda im2, X, Y, s: peca(im2, lambda m: m.rounded_rectangle([X(-50), Y(-592), X(50), Y(-518)], int(10 * s), fill=255), (60, 60, 70))]
        pessoa(im, 200, CHAO + 10, 0.62, leo)
        bia = dict(gp.BIA, pose=("segura", "segura"), objeto=_caixa_pipoca, olhar=-1, boca=boca_bia)
        if colo:  # o Pipoca no colo da Bia
            import gibilandia_fundos as gf
            bia["objeto"] = gf.pipoca_colo
        pessoa(im, 1790, CHAO + 10, 0.62, bia)
    cena_rua(img, caminhao_x=680, caixas_x=330, personagens=gente)
    img = acabamento(img)
    if baloes:
        for t, cx, cy, pt, lg, sz in BALOES2:
            balao(img, t, cx, cy, pt, larg=lg, size=sz)
    return img


def cena3():
    """A Dona Gibi atravessa a rua com o bolo de cenoura."""
    img = Image.new("RGBA", (W, H))

    def gente(im):
        pessoa(im, 300, CHAO + 10, 0.64, dona(objeto=_bolo))
        pessoa(im, 760, CHAO + 10, 0.62, dict(gp.LEO, olhar=-1, boca="o"))
        pessoa(im, 1060, CHAO + 10, 0.62, dict(gp.BIA, pose=("baixo", "cintura"), olhar=-1))
    cena_rua(img, caminhao_x=1240, caixas_x=1290, personagens=gente)
    img = acabamento(img)
    balao(img, "OIIIII! BEM-VINDOS! EU SOU A GIBI. MORO BEM ALI. NA JANELA.", 720, 160, (360, 400), larg=430, size=38)
    return img


def elenco():
    """Folha de personagens: Dona Gibi, Léo, Bia e Pipoca lado a lado."""
    img = Image.new("RGBA", (W, H), (236, 244, 250))
    d = ImageDraw.Draw(img)
    d.rectangle([0, CHAO, W, H], fill=(214, 210, 200))
    d.line([(0, CHAO), (W, CHAO)], fill=INK, width=5)
    pessoa(img, 330, CHAO, 0.95, dona(pose=("cintura", "acena")))
    pessoa(img, 850, CHAO, 0.95, dict(gp.LEO, pose=("baixo", "acena")))
    pessoa(img, 1360, CHAO, 0.95, dict(gp.BIA, pose=("cintura", "baixo")))
    gp.pipoca(img, 1720, CHAO, 1.1, olhando=-1)
    img = acabamento(img)
    f = ImageFont.truetype(FONT_B, 40)
    d = ImageDraw.Draw(img)
    for x, nome in ((330, "DONA GIBI"), (850, "LÉO"), (1360, "BIA"), (1720, "PIPOCA")):
        d.text((x, CHAO + 70), nome, font=f, fill=INK, anchor="mm")
    return img


def main(out):
    os.makedirs(out, exist_ok=True)
    for nome, fn in (("00-elenco", elenco), ("01-janela", cena1), ("02-chegada", cena2), ("03-bolo", cena3)):
        fn().convert("RGB").save(f"{out}/{nome}.png")
        print("ok", nome)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
