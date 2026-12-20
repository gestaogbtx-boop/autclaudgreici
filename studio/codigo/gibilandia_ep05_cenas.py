"""Ep. 5, "O que tem no saco preto?": roupas, objetos e a folha de personagens para a dona conferir antes das cenas.

  python3 gibilandia_ep05_cenas.py folha  -> ../gibilandia/ep05/prints/00-personagens-ep05.png
"""
import os
import random
import sys

from PIL import Image, ImageDraw, ImageFont

import gibilandia_ep01 as ep
import gibilandia_ep02_episodio as e2
import gibilandia_ep04_cenas as c4
import gibilandia_fundos as gf
import gibilandia_personagens as gp
from gibilandia_personagens import INK, peca

W, H = 1920, 1080
FB = ep.FONT_B
PRINTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "gibilandia", "ep05", "prints")
LILAS = (206, 186, 240)
PELE_DEDO = (240, 200, 170)


# ---------- objetos ----------
def xicara(img, X, Y, s, x=0, y=-318):
    """Xícara de chá da madrugada, segurada com as duas mãos na frente do corpo."""
    peca(img, lambda d: d.arc([X(x + 14), Y(y - 44), X(x + 58), Y(y - 4)], -90, 90, fill=255, width=max(4, int(11 * s))), (250, 250, 252), ow=3)
    peca(img, lambda d: d.rounded_rectangle([X(x - 34), Y(y - 56), X(x + 34), Y(y + 6)], int(12 * s), fill=255), (250, 250, 252))
    d = ImageDraw.Draw(img)
    d.line([(X(x - 34), Y(y - 30)), (X(x + 34), Y(y - 30))], fill=(240, 110, 150), width=max(2, int(6 * s)))
    for k in (-1, 1):  # fumacinha
        d.arc([X(x + k * 12 - 10), Y(y - 104), X(x + k * 12 + 10), Y(y - 66)], 90 if k < 0 else 270, 270 if k < 0 else 90, fill=(170, 170, 184), width=max(2, int(4 * s)))


def _camisola(img, X, Y, s):
    """Gola de renda, lacinho e bolinhas na camisola."""
    d = ImageDraw.Draw(img)
    peca(img, lambda m: m.polygon([(X(0), Y(-352)), (X(-22), Y(-364)), (X(-22), Y(-338))], fill=255), (240, 110, 150), ow=3)
    peca(img, lambda m: m.polygon([(X(0), Y(-352)), (X(22), Y(-364)), (X(22), Y(-338))], fill=255), (240, 110, 150), ow=3)
    rnd = random.Random(5)
    for _ in range(16):
        x, y = rnd.randint(-48, 48), rnd.randint(-340, -150)  # só no pano: as bolinhas não podem cair nas pernas (dona, 16/12)
        d.ellipse([X(x) - 5 * s, Y(y) - 5 * s, X(x) + 5 * s, Y(y) + 5 * s], fill=(252, 250, 255))


def dedinho(img, cx, cy, s=1.0, ang=0):
    """O dedinho no canteiro (pedido da dona, 16/12/2026): uma salsicha, só que com uma unha na ponta. Sem sangue."""
    L, R = int(120 * s), int(22 * s)
    t = Image.new("RGBA", (L + 80, 2 * R + 80))
    X0, Y0 = 40, 40 + R
    peca(t, lambda d: d.rounded_rectangle([X0, Y0 - R, X0 + L, Y0 + R], R, fill=255), PELE_DEDO)
    peca(t, lambda d: d.rounded_rectangle([X0 + L - int(34 * s), Y0 - int(14 * s), X0 + L - int(4 * s), Y0 + int(14 * s)], int(9 * s), fill=255), (255, 236, 226), ow=3)
    d = ImageDraw.Draw(t)
    for k in (0.42, 0.50):  # dobrinhas da junta
        d.arc([X0 + L * k - 8 * s, Y0 - R * 0.7, X0 + L * k + 8 * s, Y0 + R * 0.7], 100, 260, fill=(200, 150, 124), width=max(2, int(3 * s)))
    t = t.rotate(ang, resample=Image.BICUBIC, expand=True)
    img.alpha_composite(t, (int(cx - t.width / 2), int(cy - t.height / 2)))


def lixeira(img, cx, base, s=1.0, tampa=0.0):
    """Lixeira de rua verde com tampa. tampa: 0 = fechada; 1 = levantada (dá para espiar)."""
    w, h = 190 * s, 250 * s
    peca(img, lambda d: d.polygon([(cx - w / 2, base - h), (cx + w / 2, base - h), (cx + w * 0.42, base), (cx - w * 0.42, base)], fill=255), (60, 150, 90))
    d = ImageDraw.Draw(img)
    for k in (-0.2, 0, 0.2):
        d.line([(cx + w * k, base - h + 26 * s), (cx + w * k * 0.9, base - 18 * s)], fill=(40, 110, 66), width=max(3, int(8 * s)))
    y = base - h - tampa * 70 * s
    peca(img, lambda d: d.rounded_rectangle([cx - w * 0.56, y - 30 * s, cx + w * 0.56, y], int(12 * s), fill=255), (44, 120, 72))
    peca(img, lambda d: d.rounded_rectangle([cx - 26 * s, y - 46 * s, cx + 26 * s, y - 28 * s], int(8 * s), fill=255), (44, 120, 72), ow=4)


def fita_vhs(img, cx, cy, s=1.0):
    """A fita da novela da Dona Gibi."""
    w, h = 200 * s, 120 * s
    peca(img, lambda d: d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], int(10 * s), fill=255), (34, 34, 42))
    peca(img, lambda d: d.rounded_rectangle([cx - w * 0.38, cy - h * 0.36, cx + w * 0.38, cy - h * 0.02], int(6 * s), fill=255), (250, 246, 230), ow=3)
    ImageDraw.Draw(img).text((cx, cy - h * 0.19), "NOVELA", font=ImageFont.truetype(FB, max(8, int(24 * s))), fill=(200, 40, 60), anchor="mm")
    for k in (-1, 1):
        peca(img, lambda d, k=k: d.ellipse([cx + k * w * 0.2 - 16 * s, cy + h * 0.1, cx + k * w * 0.2 + 16 * s, cy + h * 0.1 + 32 * s], fill=255), (250, 250, 252), ow=3)


def celular_costas(cor=(40, 40, 50), fruta=(250, 204, 60)):
    """Celular visto por trás (dona, 16/12/2026): quem olha vê as costas do aparelho, com a câmera e um ABACAXI no lugar da maçã."""
    def f(img, X, Y, s):
        peca(img, lambda d: d.rounded_rectangle([X(-28), Y(-360), X(28), Y(-262)], int(10 * s), fill=255), cor)
        d = ImageDraw.Draw(img)
        d.rounded_rectangle([X(-22), Y(-354), X(-6), Y(-338)], int(4 * s), fill=(90, 90, 104))  # câmera
        d.ellipse([X(-18), Y(-350), X(-10), Y(-342)], fill=(20, 20, 26))
        for ang in (-28, 0, 28):  # coroa do abacaxi
            import math
            a = math.radians(ang)
            bx, by = X(4), Y(-322)
            d.polygon([(bx - 5 * s, by), (bx + 5 * s, by), (bx + 15 * s * math.sin(a), by - 15 * s * math.cos(a))], fill=(70, 170, 80))
        d.ellipse([X(-7), Y(-324), X(15), Y(-290)], fill=fruta, outline=INK, width=max(1, int(2 * s)))
        for k in (-1, 0, 1):  # quadriculado
            d.line([(X(-5), Y(-308 + k * 8)), (X(13), Y(-316 + k * 8))], fill=(200, 140, 30), width=max(1, int(2 * s)))
            d.line([(X(-5), Y(-316 + k * 8)), (X(13), Y(-308 + k * 8))], fill=(200, 140, 30), width=max(1, int(2 * s)))
        # a mordida (dona, 16/12/2026: "abacaxi mordido"), do lado direito, como na maçã
        d.ellipse([X(3), Y(-321), X(27), Y(-297)], fill=cor)  # mordida maior (dona, 16/12/2026)
        d.arc([X(3), Y(-321), X(27), Y(-297)], 100, 260, fill=INK, width=max(1, int(2 * s)))
    return f


def _camiseta_estampa(cor):
    def f(img, X, Y, s):
        peca(img, lambda d: d.ellipse([X(-22), Y(-350), X(22), Y(-306)], fill=255), cor, ow=3)
    return f


def _casaquinho_aberto(img, X, Y, s):
    """O casaquinho da Dona ABERTO: a blusa branca aparece do decote até a barra, abrindo para baixo."""
    import math
    d = ImageDraw.Draw(img)
    pts = [(X(-40), Y(-402)), (X(40), Y(-402)), (X(30), Y(-229)), (X(-30), Y(-229))]
    d.polygon(pts, fill=(250, 246, 236))
    w = max(3, int(round(6 * s)))
    d.line([pts[0], pts[3]], fill=INK, width=w)
    d.line([pts[1], pts[2]], fill=INK, width=w)
    for fx, fy in ((-58, -350), (58, -330), (-54, -280), (56, -262)):
        for a in range(5):
            px, py = X(fx) + 8 * s * math.cos(a * 1.256), Y(fy) + 8 * s * math.sin(a * 1.256)
            d.ellipse([px - 6 * s, py - 6 * s, px + 6 * s, py + 6 * s], fill=(242, 120, 160))
        d.ellipse([X(fx) - 4 * s, Y(fy) - 4 * s, X(fx) + 4 * s, Y(fy) + 4 * s], fill=(255, 220, 90))


def decote(pele, forma="U", larg=32, grossura=5):
    """Regra da dona (16/12/2026): a roupa SEMPRE tem um decote pequeno em U ou em V em cima, na cor da pele,
    e o pescoço não tem o risco de baixo: assim o pescoço fica por dentro da roupa, e não por cima dela.
    Vai em detalhes_frente (a gola fica acima das mãos e dos objetos do peito)."""
    def f(img, X, Y, s):
        d = ImageDraw.Draw(img)
        w = max(2, int(round(grossura * s)))  # dona, 16/12/2026: o risco da gola estava grosso demais
        if larg > 32:  # pescoço largo (Dona Gibi): limpa a linha do ombro em toda a boca do decote, antes de desenhar a gola
            d.rectangle([X(-larg), Y(-420), X(larg), Y(-402)], fill=pele)
        if forma == "V":
            pts = [(X(-larg), Y(-403)), (X(0), Y(-403 + larg * 1.15)), (X(larg), Y(-403))]
            d.polygon(pts, fill=pele)
            d.line(pts, fill=INK, width=w, joint="curve")
        else:
            cx = [X(-larg), Y(-432), X(larg), Y(-374)]
            d.chord(cx, 0, 180, fill=pele)
            d.arc(cx, 0, 180, fill=INK, width=w)
        if larg <= 32:
            d.rectangle([X(-17) + 1, Y(-416), X(17) - 1, Y(-398)], fill=pele)  # some o risco de baixo do pescoço
    return f


def com_decote(f, forma="U"):
    return dict(f, detalhes_frente=list(f.get("detalhes_frente", [])) + [decote(f["pele"], forma)])


def samambaia_murcha(img, x, base, s):
    """A samambaia da Dona, meio morta: folhas caídas, amareladas e marrons, só uma verdinha teimosa."""
    topo = base - 110 * s
    cores = ((170, 140, 70), (200, 170, 80), (150, 110, 60), (190, 180, 90), (160, 130, 70), (200, 170, 80))
    for k, ang in enumerate((-150, -125, -100, 100, 125, 150)):
        peca(img, lambda m, ang=ang, k=k: gf._folha(m, x, topo + 4 * s, ang, (120 - 8 * (k % 3)) * s, 26 * s), cores[k], ow=3)
    peca(img, lambda m: gf._folha(m, x, topo + 4 * s, 12, 80 * s, 24 * s), (110, 180, 90), ow=3)
    gf.vaso(img, x, base, s, "seca", (190, 100, 60), random.Random(1))


# A Dona Gibi corrigida vale em TODO lugar do Ep. 5, capas inclusive (dona, 16/12/2026: "precisa redesenhar a dona gibi
# das capas"): decote em U, pescoço por dentro e a blusa branca até a barra. Quem importa este arquivo já desenha assim.
_dona_antiga = ep.dona


def _dona_corrigida(pose=("segura", "segura"), objeto=None):
    f = _dona_antiga(pose, objeto)
    f["detalhes_tronco"] = [_casaquinho_aberto]
    f["detalhes_frente"] = [decote(f["pele"], "U", larg=36)]
    return f


ep.dona = _dona_corrigida

# ---------- fichas ----------
def ficha_dona_camisola(pose=("segura", "segura"), objeto=xicara, olhar=0):
    """Cena 1: a Dona de madrugada, de camisola lilás comprida e pantufa, com a xícara. A cabeça é a de sempre (com os bobes)."""
    base = e2.ficha_dona_esq(pose=pose, objeto=objeto, olhar=olhar)

    def f(b):
        d = base(b)
        d.update(camisa=LILAS, calca=LILAS, baixo="saia", manga=LILAS, sapato=(244, 150, 190), detalhes_tronco=[_camisola], aceno=0,
                 detalhes_frente=[decote(d["pele"], "U", larg=36)])
        return d
    return f


def ficha_dona(pose=("segura", "segura"), objeto=None, olhar=-1):
    """De dia: a Dona de sempre (casaquinho verde e saia lilás). Com o binóculo: mãos pelos lados e cotovelos para fora
    (como a dona aprovou no Ep. 4)."""
    base = e2.ficha_dona_esq(pose=pose, objeto=objeto, olhar=olhar)

    def f(b):
        d = base(b)
        # dona, 16/12/2026: casaquinho ABERTO até a barra (sem pedaço sobrando embaixo) e decote em U
        if objeto is not c4.binoculo_rosto:
            return d
        d["detalhes_frente"] = d["detalhes_frente"] + [c4.maos_binoculo(d["pele"])]
        d["bracos"] = lambda X, Y, s: [[(X(sx * 66), Y(-385)), (X(sx * 146), Y(-408)), (X(sx * 104), Y(-528))] for sx in (-1, 1)]
        return d
    return f


# os gêmeos de férias: sem o uniforme do colégio, ainda de cara no celular
ENZO_FERIAS = dict(c4.ENZO, camisa=(120, 124, 136), calca=(40, 44, 60), sapato=(250, 250, 250),
                   detalhes_tronco=[gp._capuz, _camiseta_estampa((240, 200, 60))], objeto=celular_costas())
VALENTINA_FERIAS = dict(c4.VALENTINA, camisa=(250, 170, 200), calca=(100, 140, 210), baixo="saia", sapato=(250, 250, 250),
                        detalhes_tronco=[_camiseta_estampa((252, 250, 255))], objeto=celular_costas((240, 80, 160)))
ENZO_FERIAS, VALENTINA_FERIAS = com_decote(ENZO_FERIAS, "V"), com_decote(VALENTINA_FERIAS)
LEO, BIA, CLARA = com_decote(gp.LEO), com_decote(gp.BIA, "V"), com_decote(c4.CLARA_LUVAS, "V")
CLARA_SACO = dict(CLARA, pose=("segura", "segura"), objeto=c4.saco_preto)


def folha():
    img = Image.new("RGBA", (W, H), (250, 240, 214, 255))
    d = ImageDraw.Draw(img)
    d.text((960, 44), "EP. 5: PERSONAGENS E OBJETOS", font=ImageFont.truetype(FB, 46), fill=INK, anchor="mm")
    f = ImageFont.truetype(FB, 26)
    gente = (("DONA (madrugada)", ficha_dona_camisola()("fechada")), ("DONA (de dia)", ficha_dona(olhar=0)("fechada")),
             ("ENZO", ENZO_FERIAS), ("VALENTINA", VALENTINA_FERIAS), ("LÉO", LEO), ("BIA", BIA),
             ("DRA. CLARA", CLARA_SACO), ("FRED (espiando)", gp.FRED))
    for k, (nome, fch) in enumerate(gente):
        x = 130 + k * 237
        gp.pessoa(img, x, 600, 0.66, dict(fch))
        ImageDraw.Draw(img).text((x, 640), nome, font=f, fill=INK, anchor="mm")
    # objetos
    gp.pipoca(img, 150, 960, 1.0)
    lixeira(img, 420, 970, 0.7, tampa=1.0)
    gf.vaso(img, 700, 970, 1.1, "folhas", (190, 100, 60), random.Random(3))
    c4.saco_preto(img, lambda x: 980 + x * 0.8, lambda y: 990 + y * 0.8, 0.8)
    dedinho(img, 1290, 880, 1.6, ang=12)
    samambaia_murcha(img, 1840, 990, 0.9)
    fita_vhs(img, 1640, 880, 1.2)
    for x, nome in ((150, "PIPOCA"), (420, "LIXEIRA"), (700, "VASO"), (980, "SACO PRETO"), (1290, "DEDINHO"), (1640, "FITA DA NOVELA")):
        ImageDraw.Draw(img).text((x, 1020), nome, font=f, fill=INK, anchor="mm")
    os.makedirs(PRINTS, exist_ok=True)
    ep.acabamento(img).convert("RGB").save(os.path.join(PRINTS, "00-personagens-ep05.png"))
    print("ok")


if __name__ == "__main__":
    if sys.argv[1:] == ["folha"]:
        folha()


# ====================== CENÁRIOS (16/12/2026) ======================
CH = 1000  # chão da calçada
MURO_TOPO = 560


def _camada():
    return Image.new("RGBA", (W, H))


def fundo_quarto_noite():
    """Cena 1: a sala da Dona de madrugada: parede escura, janela com a lua, abajur aceso e a poltrona."""
    img = Image.new("RGBA", (W, H), (70, 62, 110, 255))
    d = ImageDraw.Draw(img)
    for x in range(0, W, 120):  # papel de parede listrado
        d.rectangle([x, 0, x + 60, 820], fill=(78, 70, 120))
    d.rectangle([0, 820, W, H], fill=(96, 66, 60))
    d.line([(0, 820), (W, 820)], fill=INK, width=6)
    # janela com a lua
    peca(img, lambda m: m.rectangle([1280, 130, 1700, 560], fill=255), (250, 248, 240))
    d = ImageDraw.Draw(img)
    d.rectangle([1306, 156, 1674, 534], fill=(24, 30, 80))
    d.ellipse([1520, 200, 1640, 320], fill=(255, 246, 200))
    rnd = random.Random(2)
    for _ in range(14):
        x, y = rnd.randint(1320, 1660), rnd.randint(170, 520)
        d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(255, 250, 220))
    d.line([(1490, 156), (1490, 534)], fill=(250, 248, 240), width=14)
    d.line([(1306, 345), (1674, 345)], fill=(250, 248, 240), width=14)
    # abajur aceso
    halo = _camada()
    ImageDraw.Draw(halo).ellipse([120, 260, 620, 760], fill=(255, 230, 140, 60))
    img.alpha_composite(halo)
    peca(img, lambda m: m.rectangle([355, 560, 385, 830], fill=255), (150, 110, 70))
    peca(img, lambda m: m.polygon([(290, 560), (450, 560), (410, 420), (330, 420)], fill=255), (255, 226, 130))
    peca(img, lambda m: m.ellipse([300, 815, 440, 850], fill=255), (150, 110, 70))
    # relógio de parede PARADO nas 3 horas, em cima do abajur (dona, 16/12/2026)
    import math
    RX, RY, RR = 370, 210, 100
    peca(img, lambda m: m.ellipse([RX - RR - 14, RY - RR - 14, RX + RR + 14, RY + RR + 14], fill=255), (150, 100, 60))
    peca(img, lambda m: m.ellipse([RX - RR, RY - RR, RX + RR, RY + RR], fill=255), (250, 248, 240), ow=5)
    d = ImageDraw.Draw(img)
    for k in range(12):
        a = math.radians(k * 30)
        r0 = RR - (22 if k % 3 == 0 else 12)
        d.line([(RX + r0 * math.sin(a), RY - r0 * math.cos(a)), (RX + (RR - 6) * math.sin(a), RY - (RR - 6) * math.cos(a))], fill=INK, width=6 if k % 3 == 0 else 3)
    d.line([(RX, RY), (RX, RY - 72)], fill=INK, width=7)   # ponteiro dos minutos no 12
    d.line([(RX, RY), (RX + 52, RY)], fill=INK, width=10)  # ponteiro das horas no 3
    d.ellipse([RX - 9, RY - 9, RX + 9, RY + 9], fill=(200, 60, 60), outline=INK, width=3)
    return img


def casas_fundo(img, base, rnd, x0=0, x1=W):
    """Fileira de casinhas ao longe."""
    cores = ((250, 214, 150), (190, 226, 236), (250, 190, 190), (206, 236, 190), (236, 214, 250))
    x = x0
    while x < x1:
        larg, alt = rnd.randint(230, 330), rnd.randint(250, 340)
        cor = cores[rnd.randrange(5)]
        peca(img, lambda m, x=x, larg=larg, alt=alt: m.rectangle([x, base - alt, x + larg, base], fill=255), cor, ow=5)
        peca(img, lambda m, x=x, larg=larg, alt=alt: m.polygon([(x - 16, base - alt), (x + larg + 16, base - alt), (x + larg / 2, base - alt - 110)], fill=255), (200, 90, 70), ow=5)
        d = ImageDraw.Draw(img)
        d.rectangle([x + 40, base - alt + 60, x + 110, base - alt + 150], fill=(150, 205, 235), outline=INK, width=4)
        d.rectangle([x + larg - 110, base - 150, x + larg - 50, base], fill=(150, 90, 50), outline=INK, width=4)
        x += larg + rnd.randint(30, 90)


def calcada(img, topo=CH):
    d = ImageDraw.Draw(img)
    d.rectangle([0, topo - 60, W, topo + 30], fill=(214, 210, 200), outline=INK, width=5)
    for x in range(0, W, 280):
        d.line([(x, topo - 60), (x - 40, topo + 30)], fill=INK, width=3)
    d.rectangle([0, topo + 30, W, H], fill=(80, 82, 96), outline=INK, width=5)
    for x in range(30, W, 260):
        d.rectangle([x, H - 34, x + 140, H - 24], fill=(255, 220, 90))


def fundo_rua():
    """A rua de dia: céu, casinhas ao fundo, grama, calçada e asfalto."""
    img = _camada()
    ep.ceu(img)
    ep.nuvem(img, 380, 150, 0.9)
    ep.nuvem(img, 1380, 220, 1.1)
    casas_fundo(img, CH - 60, random.Random(11))
    ImageDraw.Draw(img).rectangle([0, CH - 90, W, CH - 60], fill=(120, 180, 100), outline=INK, width=4)
    calcada(img)
    return img


JAN = (170, 250, 690, 790)  # o vão da janela da Dona na fachada


def fundo_fachada():
    """Cena 2: a rua vista da frente da casa da Dona (a parede com a janela é a camada parede_dona)."""
    img = fundo_rua()
    ImageDraw.Draw(img).rectangle([JAN[0] - 40, JAN[1] - 40, JAN[2] + 40, JAN[3] + 60], fill=(120, 80, 90))  # dentro da casa
    return img


def parede_dona():
    """A parede cor-de-rosa da casa da Dona, com o vão da janela aberto (vai por cima dela)."""
    L = _camada()
    peca(L, lambda m: m.rectangle([-20, -20, 860, CH - 60], fill=255), (250, 190, 200))
    d = ImageDraw.Draw(L)
    d.rectangle([-20, CH - 200, 860, CH - 60], fill=(230, 150, 166), outline=INK, width=5)
    peca(L, lambda m: m.rectangle([JAN[0] - 30, JAN[1] - 30, JAN[2] + 30, JAN[3] + 30], fill=255), (250, 248, 240))
    L.paste((0, 0, 0, 0), JAN)
    d = ImageDraw.Draw(L)
    d.rectangle(JAN, outline=INK, width=6)
    peca(L, lambda m: m.rounded_rectangle([JAN[0] - 60, JAN[3] + 20, JAN[2] + 60, JAN[3] + 62], 14, fill=255), (250, 248, 240))
    for k, x in enumerate((JAN[0] + 40, JAN[2] - 40)):  # vasinhos no parapeito
        gf.vaso(L, x, JAN[3] + 22, 0.7, "flores", (190, 100, 60), random.Random(4 + k))
    for sx, x in ((1, JAN[0]), (-1, JAN[2])):  # cortininha
        peca(L, lambda m, sx=sx, x=x: m.polygon([(x, JAN[1]), (x + sx * 120, JAN[1]), (x + sx * 30, JAN[1] + 300), (x, JAN[1] + 300)], fill=255), (242, 120, 160))
    return L


def poste_fino(img, x, base=CH - 20):
    """Poste fininho (esconderijo 1): não esconde ninguém."""
    peca(img, lambda m: m.rectangle([x - 13, 60, x + 13, base], fill=255), (130, 134, 150))
    peca(img, lambda m: m.rounded_rectangle([x - 26, base - 16, x + 26, base + 8], 6, fill=255), (100, 104, 120))
    peca(img, lambda m: m.rectangle([x - 13, 96, x + 150, 114], fill=255), (130, 134, 150))
    peca(img, lambda m: m.rounded_rectangle([x + 100, 110, x + 190, 150], 12, fill=255), (255, 236, 150))


def cacamba(larg=640, alt=330, cor=(60, 150, 90)):
    """Lixeirão de rua (esconderijo 2): devolve (corpo, tampa), cada um numa camada recortada."""
    c = Image.new("RGBA", (larg + 40, alt + 40))
    peca(c, lambda m: m.polygon([(20, 20), (larg + 20, 20), (larg - 10, alt + 20), (50, alt + 20)], fill=255), cor)
    d = ImageDraw.Draw(c)
    for k in range(1, 6):
        x = 20 + larg * k / 6
        d.line([(x, 46), (x + (larg / 2 + 20 - x) * 0.06, alt)], fill=(40, 110, 66), width=9)
    d.text((larg / 2 + 20, alt / 2 + 30), "LIXO", font=ImageFont.truetype(FB, 64), fill=(230, 250, 236), anchor="mm")
    t = Image.new("RGBA", (larg + 100, 90))
    peca(t, lambda m: m.rounded_rectangle([10, 30, larg + 90, 76], 16, fill=255), (44, 120, 72))
    peca(t, lambda m: m.rounded_rectangle([larg / 2 + 10, 8, larg / 2 + 90, 34], 10, fill=255), (44, 120, 72), ow=4)
    return c, t


def casca_banana(img, hc, s):
    """Casca de banana na cabeça do Léo."""
    cx, cy = hc[0], hc[1] - 150 * s
    for ang, L in ((-70, 80), (-20, 90), (30, 86), (75, 70)):
        import math
        a = math.radians(ang)
        peca(img, lambda m, a=a, L=L: m.line([(cx, cy), (cx + L * s * math.sin(a), cy + L * s * abs(math.cos(a)) * 0.9 + 10 * s)], fill=255, width=max(6, int(30 * s))), (250, 214, 70), ow=4)
    peca(img, lambda m: m.ellipse([cx - 14 * s, cy - 26 * s, cx + 14 * s, cy + 6 * s], fill=255), (120, 90, 40), ow=3)


def vaso_rosto(tipo="folhas", semente=3):
    """Esconderijo 3: o vaso de planta seguro na frente do rosto (pose 'camera')."""
    def f(img, X, Y, s):
        gf.vaso(img, X(0), Y(-440), 1.75 * s, tipo, (190, 100, 60), random.Random(semente))
    return f


def bicicleta(img, X, Y, s, lado=1):
    """A bicicleta da Bia (vai na frente das pernas dela). lado=-1: virada para a esquerda."""
    import math
    X0 = X
    X = lambda v: X0(lado * v)  # noqa: E731
    R = lambda a, b, c, d_: [min(a, c), min(b, d_), max(a, c), max(b, d_)]  # noqa: E731
    for x in (-150, 150):
        peca(img, lambda m, x=x: m.ellipse(R(X(x - 100), Y(-200), X(x + 100), Y(0)), fill=255), (40, 40, 50))
        ImageDraw.Draw(img).ellipse(R(X(x - 76), Y(-176), X(x + 76), Y(-24)), fill=(214, 226, 236), outline=INK, width=max(2, int(4 * s)))
        d = ImageDraw.Draw(img)
        for k in range(6):
            a = math.radians(k * 30)
            d.line([(X(x - 76 * math.cos(a)), Y(-100 - 76 * math.sin(a))), (X(x + 76 * math.cos(a)), Y(-100 + 76 * math.sin(a)))], fill=(150, 156, 170), width=max(1, int(3 * s)))
    for a, b in (((-150, -100), (-40, -250)), ((-40, -250), (110, -260)), ((110, -260), (150, -100)), ((-40, -250), (20, -100)), ((20, -100), (-150, -100)), ((110, -260), (120, -330))):
        peca(img, lambda m, a=a, b=b: m.line([(X(a[0]), Y(a[1])), (X(b[0]), Y(b[1]))], fill=255, width=max(4, int(16 * s))), (240, 90, 120), ow=3)
    peca(img, lambda m: m.rounded_rectangle(R(X(86), Y(-346), X(170), Y(-326)), int(8 * s), fill=255), (40, 40, 50), ow=3)  # guidão
    peca(img, lambda m: m.polygon([(X(130), Y(-330)), (X(230), Y(-330)), (X(214), Y(-250)), (X(146), Y(-250))], fill=255), (250, 214, 150), ow=4)  # cestinha


def flor(img, x, base, alt, cor, r=46, folhas=True):
    """Flor de canteiro: caule, folhas e miolo. alt = altura do caule."""
    import math
    peca(img, lambda m: m.line([(x, base), (x + alt * 0.04, base - alt)], fill=255, width=max(6, int(r * 0.3))), (60, 150, 70), ow=3)
    if folhas:
        for sx in (-1, 1):
            peca(img, lambda m, sx=sx: gf._folha(m, x, base - alt * 0.35, sx * 62, r * 1.6, r * 0.7), (70, 160, 80), ow=3)
    cx, cy = x + alt * 0.04, base - alt
    for k in range(8):
        a = math.radians(k * 45)
        px, py = cx + r * 0.9 * math.cos(a), cy + r * 0.9 * math.sin(a)
        peca(img, lambda m, px=px, py=py: m.ellipse([px - r * 0.55, py - r * 0.55, px + r * 0.55, py + r * 0.55], fill=255), cor, ow=3)
    peca(img, lambda m: m.ellipse([cx - r * 0.5, cy - r * 0.5, cx + r * 0.5, cy + r * 0.5], fill=255), (255, 214, 60), ow=3)


CORES_FLOR = ((240, 80, 120), (250, 250, 250), (170, 110, 230), (250, 150, 60), (240, 80, 120), (250, 250, 250))
CANT = (1230, 1840)  # o canteiro da Clara, de x a x


def canteiro(img, base=CH - 10, k=1.0):
    """O canteiro de terra escura com as flores. k = tamanho das flores (no fim elas são ENORMES)."""
    x0, x1 = CANT
    peca(img, lambda m: m.chord([x0, base - 70, x1, base + 70], 180, 360, fill=255), (96, 60, 40))
    d = ImageDraw.Draw(img)
    rnd = random.Random(8)
    for _ in range(40):
        x, y = rnd.randint(x0 + 40, x1 - 40), rnd.randint(base - 50, base - 6)
        d.ellipse([x - 6, y - 4, x + 6, y + 4], fill=(70, 44, 30))
    for i, cor in enumerate(CORES_FLOR):
        x = x0 + 70 + i * (x1 - x0 - 140) / 5
        flor(img, x, base - 30, (120 + 30 * (i % 2)) * k, cor, r=30 * k ** 0.6)


def _tulipa(img, x, base, alt, cor, r):
    peca(img, lambda m: m.line([(x, base), (x, base - alt)], fill=255, width=max(5, int(r * 0.3))), (60, 150, 70), ow=3)
    for sx in (-1, 1):
        peca(img, lambda m, sx=sx: gf._folha(m, x, base - alt * 0.15, sx * 28, alt * 0.6, r * 0.7), (70, 160, 80), ow=3)
    y = base - alt
    peca(img, lambda m: m.polygon([(x - r, y - r * 0.2), (x - r, y - r * 1.5), (x - r * 0.4, y - r * 0.9), (x, y - r * 1.7), (x + r * 0.4, y - r * 0.9), (x + r, y - r * 1.5),
                                   (x + r, y - r * 0.2), (x, y + r * 0.5)], fill=255), cor, ow=3)


def _lavanda(img, x, base, alt, cor, r):
    for dx in (-r * 0.9, 0, r * 0.9):
        topo = base - alt * (1.0 if dx == 0 else 0.82)
        peca(img, lambda m, dx=dx, topo=topo: m.line([(x + dx * 0.4, base), (x + dx, topo)], fill=255, width=max(4, int(r * 0.22))), (60, 150, 70), ow=2)
        for k in range(5):
            yy = topo + k * r * 0.55
            peca(img, lambda m, dx=dx, yy=yy, k=k: m.ellipse([x + dx - r * (0.3 + 0.05 * k), yy - r * 0.34, x + dx + r * (0.3 + 0.05 * k), yy + r * 0.34], fill=255), cor, ow=2)


def _girassol(img, x, base, alt, cor, r):
    import math
    peca(img, lambda m: m.line([(x, base), (x, base - alt)], fill=255, width=max(6, int(r * 0.32))), (60, 150, 70), ow=3)
    for sx in (-1, 1):
        peca(img, lambda m, sx=sx: gf._folha(m, x, base - alt * 0.4, sx * 70, r * 1.7, r * 0.8), (70, 160, 80), ow=3)
    cy = base - alt
    for k in range(12):
        a = math.radians(k * 30)
        px, py = x + r * 1.05 * math.cos(a), cy + r * 1.05 * math.sin(a)
        peca(img, lambda m, px=px, py=py: m.ellipse([px - r * 0.4, py - r * 0.4, px + r * 0.4, py + r * 0.4], fill=255), (255, 204, 40), ow=3)
    peca(img, lambda m: m.ellipse([x - r * 0.8, cy - r * 0.8, x + r * 0.8, cy + r * 0.8], fill=255), (120, 76, 40), ow=3)


def _roseira(img, x, base, alt, cor, r):
    rnd = random.Random(int(x))
    peca(img, lambda m: m.ellipse([x - r * 2.0, base - alt, x + r * 2.0, base + r * 0.3], fill=255), (60, 140, 72), ow=3)
    for _ in range(6):
        fx, fy = x + rnd.uniform(-1.4, 1.4) * r, base - rnd.uniform(0.2, 0.85) * alt
        peca(img, lambda m, fx=fx, fy=fy: m.ellipse([fx - r * 0.42, fy - r * 0.42, fx + r * 0.42, fy + r * 0.42], fill=255), cor, ow=3)
        ImageDraw.Draw(img).arc([fx - r * 0.2, fy - r * 0.2, fx + r * 0.2, fy + r * 0.2], 0, 250, fill=INK, width=2)


TIPOS_FLOR = (flor, _tulipa, _lavanda, _girassol, _roseira)


def jardim(img, k=1.0):
    """O canteiro da Clara (dona, 16/12/2026): UM canteiro bonito e comprido, ao pé do muro, com várias flores de tipos
    diferentes (margarida, tulipa, lavanda, girassol, roseira); só as do pedaço onde ela joga o adubo são maiores.
    k = tamanho dessas (no fim, ENORMES)."""
    rnd = random.Random(31)
    x0, x1 = CANT
    base = CH - 10

    def terra(m):
        m.rounded_rectangle([30, 822, x1 - 40, 900], 38, fill=255)
        m.chord([x0, base - 70, x1, base + 70], 180, 360, fill=255)
        m.polygon([(x0 + 40, 880), (x1 - 40, 860), (x1 - 20, base - 20), (x0 + 10, base - 30)], fill=255)
    peca(img, terra, (96, 60, 40))
    d = ImageDraw.Draw(img)
    for _ in range(70):
        x, y = rnd.randint(60, x1 - 60), rnd.randint(838, 890)
        d.ellipse([x - 6, y - 4, x + 6, y + 4], fill=(70, 44, 30))
    for x in range(44, x0 - 20, 58):  # bordinha de pedras
        peca(img, lambda m, x=x: m.ellipse([x - 26, 884, x + 26, 916], fill=255), (214, 210, 200), ow=3)
    cores = ((240, 80, 120), (250, 250, 250), (170, 110, 230), (250, 150, 60), (250, 214, 70), (120, 170, 250), (230, 50, 70))
    for i, x in enumerate(range(90, x0 - 30, 104)):  # a parte comprida: flores de todo tipo, de tamanho normal
        tipo = TIPOS_FLOR[(i * 2 + i // 3) % 5]
        tipo(img, x + rnd.randint(-10, 10), 876, rnd.randint(84, 128) * (0.75 if tipo is _roseira else 1), cores[(i * 3) % 7], rnd.randint(19, 24))
    d = ImageDraw.Draw(img)
    for _ in range(26):
        x, y = rnd.randint(x0 + 50, x1 - 50), rnd.randint(base - 50, base - 6)
        d.ellipse([x - 6, y - 4, x + 6, y + 4], fill=(70, 44, 30))
    tipos_g = (flor, _girassol, _tulipa, flor, _girassol, flor)
    for i, cor in enumerate(CORES_FLOR):  # o pedaço do adubo: as maiores
        x = x0 + 70 + i * (x1 - x0 - 140) / 5
        tipos_g[i](img, x, base - 30, (150 + 34 * (i % 2)) * k, cor, 32 * k ** 0.6)


def fundo_quintal():
    """Cena 4: o quintal da Clara visto de dentro. O muro (camada muro_quintal) fica no fundo."""
    img = _camada()
    ep.ceu(img)
    ep.nuvem(img, 500, 150, 0.9)
    rnd = random.Random(5)
    for x in (140, 960, 1500):  # copas de árvore do outro lado do muro
        peca(img, lambda m, x=x: m.ellipse([x - 190, 180, x + 190, 520], fill=255), (70, 150, 80))
    ImageDraw.Draw(img).rectangle([0, 800, W, H], fill=(120, 180, 100), outline=INK, width=5)
    for _ in range(60):
        x, y = rnd.randint(0, W), rnd.randint(830, H - 10)
        ImageDraw.Draw(img).line([(x, y), (x + 6, y - 16)], fill=(90, 150, 80), width=4)
    return img


def muro_quintal():
    """O muro de tijolinho do quintal (vai por cima de quem espia e atrás da Clara)."""
    L = _camada()
    peca(L, lambda m: m.rectangle([-20, MURO_TOPO, W + 20, 804], fill=255), (226, 150, 120))
    d = ImageDraw.Draw(L)
    for j, y in enumerate(range(MURO_TOPO + 44, 800, 44)):
        d.line([(0, y), (W, y)], fill=(180, 110, 86), width=4)
        for x in range(-60 + (j % 2) * 60, W, 120):
            d.line([(x, y - 44), (x, y)], fill=(180, 110, 86), width=4)
    peca(L, lambda m: m.rectangle([-20, MURO_TOPO - 22, W + 20, MURO_TOPO + 8], fill=255), (250, 240, 226))
    return L


def fundo_sala_dia():
    """Cena 6: a sala da Dona de dia, com a TV e o videocassete."""
    img = Image.new("RGBA", (W, H), (250, 226, 190, 255))
    d = ImageDraw.Draw(img)
    for x in range(0, W, 120):
        d.rectangle([x, 0, x + 60, 800], fill=(252, 234, 204))
    d.rectangle([0, 800, W, H], fill=(190, 140, 100))
    d.line([(0, 800), (W, 800)], fill=INK, width=6)
    peca(img, lambda m: m.ellipse([420, 850, 1500, 1060], fill=255), (240, 130, 150))  # tapete
    # estante com a TV de tubo e o videocassete
    peca(img, lambda m: m.rectangle([1300, 560, 1800, 820], fill=255), (150, 100, 60))
    peca(img, lambda m: m.rounded_rectangle([1360, 250, 1740, 560], 26, fill=255), (90, 70, 60))
    peca(img, lambda m: m.rounded_rectangle([1392, 280, 1650, 520], 30, fill=255), (150, 205, 235), ow=5)
    d = ImageDraw.Draw(img)
    for y in (330, 400):
        d.ellipse([1676, y, 1716, y + 40], fill=(60, 50, 46), outline=INK, width=3)
    d.line([(1480, 250), (1420, 150)], fill=INK, width=7)
    d.line([(1620, 250), (1690, 150)], fill=INK, width=7)
    peca(img, lambda m: m.rounded_rectangle([1380, 600, 1720, 690], 12, fill=255), (40, 40, 50))
    d = ImageDraw.Draw(img)
    d.rectangle([1420, 630, 1600, 664], fill=(20, 20, 26), outline=(90, 90, 104), width=3)
    d.text((1660, 646), "12:00", font=ImageFont.truetype(FB, 26), fill=(120, 250, 140), anchor="mm")
    # quadro do Pipoca na parede
    peca(img, lambda m: m.rectangle([120, 200, 380, 460], fill=255), (250, 248, 240))
    gp.pipoca(img, 250, 440, 0.9)
    # a poltrona da Dona, embaixo do quadro do Pipoca (dona, 16/12/2026)
    COR_P, COR_P2 = (120, 176, 170), (96, 150, 146)
    peca(img, lambda m: m.rounded_rectangle([110, 520, 390, 840], 46, fill=255), COR_P)       # encosto
    peca(img, lambda m: m.rounded_rectangle([70, 650, 150, 850], 34, fill=255), COR_P2)        # braços
    peca(img, lambda m: m.rounded_rectangle([350, 650, 430, 850], 34, fill=255), COR_P2)
    peca(img, lambda m: m.rounded_rectangle([140, 720, 360, 800], 26, fill=255), (150, 200, 194))  # almofada do assento
    peca(img, lambda m: m.rectangle([120, 800, 380, 850], fill=255), COR_P)
    for x in (120, 360):
        peca(img, lambda m, x=x: m.rectangle([x, 850, x + 26, 880], fill=255), (110, 76, 50), ow=4)
    d = ImageDraw.Draw(img)
    for cx, cy in ((190, 590), (310, 590), (250, 650)):  # botões do capitonê
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=COR_P2, outline=INK, width=3)
    # a janela da sala, no fundo, dando para a rua (dona, 16/12/2026: a Dona vê a doutora passar por ela)
    img.alpha_composite(janela_sala_fundo())
    img.alpha_composite(janela_sala_frente())
    return img


JAN_S = (560, 130, 1160, 600)  # o vão da janela da sala


def janela_sala_fundo():
    """O que se vê pela janela da sala: céu, casinhas e a calçada do outro lado."""
    L = _camada()
    x0, y0, x1, y1 = JAN_S
    peca(L, lambda m: m.rectangle([x0 - 26, y0 - 26, x1 + 26, y1 + 26], fill=255), (250, 248, 240))
    fora = _camada()
    ep.ceu(fora)
    ep.nuvem(fora, 760, 230, 0.6)
    casas_fundo(fora, y1 - 40, random.Random(21), x0 - 100, x1 + 100)
    ImageDraw.Draw(fora).rectangle([0, y1 - 40, W, y1 + 10], fill=(120, 180, 100), outline=INK, width=4)
    L.paste(fora.crop(JAN_S), JAN_S)
    ImageDraw.Draw(L).rectangle(JAN_S, outline=INK, width=6)
    return L


def janela_sala_frente():
    """O que fica NA FRENTE de quem passa lá fora: a cruz da janela, as cortinas e o parapeito."""
    L = _camada()
    x0, y0, x1, y1 = JAN_S
    d = ImageDraw.Draw(L)
    d.line([((x0 + x1) // 2, y0), ((x0 + x1) // 2, y1)], fill=INK, width=20)
    d.line([((x0 + x1) // 2, y0), ((x0 + x1) // 2, y1)], fill=(250, 248, 240), width=12)
    for sx, x in ((1, x0), (-1, x1)):
        peca(L, lambda m, sx=sx, x=x: m.polygon([(x, y0), (x + sx * 150, y0), (x + sx * 46, y1), (x, y1)], fill=255), (242, 120, 160))
    peca(L, lambda m: m.rounded_rectangle([x0 - 50, y1 + 14, x1 + 50, y1 + 52], 12, fill=255), (250, 248, 240))
    peca(L, lambda m: m.rectangle([x0 - 40, y0 - 50, x1 + 40, y0 - 26], fill=255), (150, 100, 60))  # varão da cortina
    return L


def fundo_casa_dona():
    """A frente da casa da Dona no PADRÃO do canal (a mesma rua dos Eps. 1 e 2): parede amarela, a janela da fofoca
    lá no alto e a porta. A porta abre por cima (porta_aberta)."""
    img = _camada()
    ep.cena_rua(img, com_caminhao=False)
    return img


def porta_aberta(img, cx=430):
    """A porta da casa da Dona aberta: o escuro de dentro e a folha da porta virada para o lado."""
    d = ImageDraw.Draw(img)
    C, PH = ep.CHAO, ep.PORTA_H
    d.rectangle([cx - 90, C - PH, cx + 90, C], fill=(92, 74, 104), outline=INK, width=6)
    d.polygon([(cx - 90, C - PH), (cx - 150, C - PH - 22), (cx - 150, C + 22), (cx - 90, C)], fill=(150, 90, 50), outline=INK)
    d.line([(cx - 90, C - PH), (cx - 150, C - PH - 22), (cx - 150, C + 22), (cx - 90, C), (cx - 90, C - PH)], fill=INK, width=6)
    d.ellipse([cx - 142, C - 250, cx - 126, C - 230], fill=(250, 210, 90), outline=INK, width=3)


def arbusto(x0, x1, topo, base=H + 30, semente=4):
    """Arbusto grande, em primeiro plano (esconderijo da Dona e do Léo no 'Abaixa!'). Devolve uma camada."""
    L = _camada()
    rnd = random.Random(semente)
    bolas = []
    x = x0
    while x < x1:
        r = rnd.randint(90, 130)
        bolas.append((x, topo + r + rnd.randint(-10, 30), r))
        x += int(r * 1.05)

    def forma(m):
        for bx, by, r in bolas:
            m.ellipse([bx - r, by - r, bx + r, by + r], fill=255)
        m.rectangle([x0 - 60, topo + 130, x1 + 60, base], fill=255)
    peca(L, forma, (60, 140, 72))
    d = ImageDraw.Draw(L)
    for _ in range(46):
        fx, fy = rnd.randint(x0 - 30, x1 + 30), rnd.randint(topo + 60, H - 10)
        d.arc([fx - 26, fy - 18, fx + 26, fy + 18], 200, 340, fill=(40, 104, 54), width=5)
    for _ in range(9):
        fx, fy = rnd.randint(x0, x1), rnd.randint(topo + 70, H - 60)
        d.ellipse([fx - 11, fy - 11, fx + 11, fy + 11], fill=(240, 80, 120), outline=INK, width=3)
    return L


def vaso_cintura(tipo="folhas", semente=3):
    """Esconderijo 3 (dona, 16/12/2026): o vaso MAIOR, seguro na altura da cintura; as plantas sobem até o rosto,
    deixando de fora só os olhos e um pedaço do cabelo."""
    def f(img, X, Y, s):
        rnd = random.Random(semente)
        x, topo = X(0), Y(-372)
        if tipo == "espada":
            folhas = [(-38, 250), (-25, 300), (-12, 112), (12, 112), (25, 300), (38, 250), (0, 96)]
            larg, cores = 40, ((60, 140, 70), (90, 170, 80))
        else:
            folhas = [(-62, 210), (-44, 270), (-27, 300), (-12, 128), (0, 108), (12, 128), (27, 300), (44, 270), (62, 210)]
            larg, cores = 58, gf.VERDES
        for k, (ang, comp) in enumerate(folhas):
            peca(img, lambda m, ang=ang, comp=comp: gf._folha(m, x, topo + 8 * s, ang, (comp + rnd.uniform(-8, 8)) * s, larg * s), cores[k % len(cores)], ow=4)
        peca(img, lambda m: m.polygon([(X(-92), Y(-372)), (X(92), Y(-372)), (X(70), Y(-212)), (X(-70), Y(-212))], fill=255), (190, 100, 60))
        peca(img, lambda m: m.rounded_rectangle([X(-104), Y(-392), X(104), Y(-352)], int(10 * s), fill=255), (206, 116, 72))
    return f


_SACO_GIRO = {}


def saco_virando(ang):
    """O saco preto nas mãos da Clara, virado de boca para baixo (ang em graus) para despejar o adubo."""
    def f(img, X, Y, s):
        chave = (round(s, 3), ang)
        if chave not in _SACO_GIRO:
            L = Image.new("RGBA", (int(700 * s) + 40, int(700 * s) + 40))
            c = L.width / 2
            c4.saco_preto(L, lambda v: c + v * s, lambda v: c + v * s, s, x=0, y=-105)
            _SACO_GIRO[chave] = L.rotate(-ang, resample=Image.BICUBIC)
        g = _SACO_GIRO[chave]
        img.alpha_composite(g, (int(X(ang * 0.6) - g.width / 2), int(Y(-195 - ang * 0.9) - g.height / 2)))
    return f


def sino(img, cx, cy, s=1.0, ang=0.0):
    """O sininho das notificações (amarelo), balançando em ang graus."""
    L = Image.new("RGBA", (int(260 * s), int(260 * s)))
    c = L.width / 2
    peca(L, lambda m: m.ellipse([c - 14 * s, c - 96 * s, c + 14 * s, c - 68 * s], fill=255), (255, 204, 60), ow=4)
    peca(L, lambda m: (m.pieslice([c - 70 * s, c - 80 * s, c + 70 * s, c + 60 * s], 180, 360, fill=255), m.rectangle([c - 70 * s, c - 12 * s, c + 70 * s, c + 44 * s], fill=255),
                       m.rounded_rectangle([c - 92 * s, c + 36 * s, c + 92 * s, c + 62 * s], int(12 * s), fill=255)), (255, 204, 60))
    peca(L, lambda m: m.ellipse([c - 20 * s, c + 56 * s, c + 20 * s, c + 94 * s], fill=255), (240, 150, 40), ow=4)
    g = L.rotate(ang, resample=Image.BICUBIC, center=(c, c - 80 * s))
    img.alpha_composite(g, (int(cx - c), int(cy - c)))


def fita_desenrolada(img, semente=7):
    """A fita da novela toda desenrolada pelo chão: um rabisco marrom-escuro brilhante, enrolado em tudo."""
    import math
    rnd = random.Random(semente)
    d = ImageDraw.Draw(img)
    for volta in range(7):
        pts, x, y = [], rnd.randint(250, 500), rnd.randint(840, 1040)
        fase, amp = rnd.uniform(0, 6), rnd.uniform(40, 90)
        for k in range(60):
            x += 22
            pts.append((x, y + amp * math.sin(k * 0.35 + fase) + 20 * math.sin(k * 1.3 + volta)))
        d.line(pts, fill=INK, width=16, joint="curve")
        d.line(pts, fill=(96, 60, 44), width=9, joint="curve")
    fita_vhs(img, 520, 960, 1.0)


def lapis(img, X, Y, s):
    """O lápis de rebobinar a fita, na mão: PEQUENO (dona, 16/12/2026), só a ponta e a borracha aparecendo acima das mãos."""
    peca(img, lambda m: m.polygon([(X(-6), Y(-352)), (X(6), Y(-352)), (X(6), Y(-296)), (X(0), Y(-282)), (X(-6), Y(-296))], fill=255), (255, 204, 60), ow=3)
    peca(img, lambda m: m.rectangle([X(-6), Y(-362), X(6), Y(-352)], fill=255), (240, 130, 150), ow=3)
