"""Capas das playlists do canal Gibilândia City (1280x720), no mesmo estilo da capa do trailer.

Uso: python3 gibilandia_capas_playlists.py pasta_saida
"""
import os
import sys

from PIL import Image

import gibilandia_canal as gc
import gibilandia_capa_trailer as ct
import gibilandia_ep01 as ep
import gibilandia_personagens as gp
import gibilandia_trailer_anim as ta

W, H = 1920, 1080
CH = 1130  # chão um pouco abaixo da tela: os personagens aparecem do joelho para cima


def cola(img, peca, cx, cy):
    img.alpha_composite(peca, (int(cx - peca.width / 2), int(cy - peca.height / 2)))


def titulo(img, linhas, cx=1390, y0=None, size=None, etiqueta=None, cor_etq=(232, 40, 90)):
    """Nome da playlist dentro do quadro (tarja) em cima e, logo embaixo, GIBILÂNDIA CITY como sempre."""
    import gibilandia_abertura as ga
    etq = ct.tarja(" ".join(linhas), 175, cor=cor_etq, angulo=4)
    h0 = etq.height
    if etq.width > 960:
        k = 960 / etq.width
        etq = etq.resize((int(etq.width * k), int(etq.height * k)), Image.LANCZOS)
    # quadro menor (nome comprido) desce para ficar colado no nome, como os outros
    cola(img, etq, cx, 395 + (h0 - etq.height) / 2)
    nome = gc.lettering("GIBILÂNDIA", 158, stroke=15, shadow=15, angle=4)
    cola(img, nome, cx, 620)
    city = ga.city_recortado(84)
    junta = 24
    x = cx + 230 - sum(p.width - junta for p in city) / 2
    for i, p in enumerate(city):
        cola(img, p, x + p.width / 2, 750 + (i % 2) * 10)
        x += p.width - junta


def _mistura(c, d, k):
    return tuple(int(c[i] * (1 - k) + d[i] * k) for i in range(3))


def predios(img, c1, c2, semente=3):
    """Fileira de prédios na base da capa, nas cores do fundo (mais escuros), com janelinhas acesas."""
    import random
    from PIL import ImageDraw
    rnd = random.Random(semente)
    d = ImageDraw.Draw(img)
    ink = (22, 22, 26)
    base = H - 95
    x = -30
    while x < W:
        w = rnd.randint(150, 260)
        hmax = 400 if x < 1000 else 230  # do lado do nome os prédios ficam baixos
        h = rnd.randint(170, hmax)
        y = base - h + 60
        cor = _mistura(c1, ink, rnd.choice((0.25, 0.38, 0.5)))
        d.rectangle([x, y, x + w, base], fill=cor, outline=ink, width=6)
        if rnd.random() < 0.35:
            d.rectangle([x + w * 0.2, y - 45, x + w * 0.45, y], fill=cor, outline=ink, width=6)
        for yy in range(y + 30, base - 50, 70):
            for xx in range(x + 24, x + w - 40, 56):
                acesa = rnd.random() < 0.45
                d.rectangle([xx, yy, xx + 26, yy + 36], fill=(255, 225, 120) if acesa else _mistura(c2, ink, 0.15), outline=ink, width=3)
        x += w - 6
    # calçada e meio-fio: o chão onde todo mundo pisa
    d.rectangle([-10, base, W + 10, H + 10], fill=(214, 208, 198), outline=ink, width=6)
    for xx in range(0, W, 160):
        d.line([(xx, base + 6), (xx - 40, H)], fill=(180, 174, 164), width=5)


def fundo(c1, c2, cx=520, estilo="burst", semente=3):
    """Fundo da capa: explosão, listras, bolinhas ou céu, sempre com prédios embaixo."""
    import math
    from PIL import ImageDraw
    if estilo == "burst":
        img = ta.burst(cx, 620, 36, c1, c2, 0.0)
    else:
        img = Image.new("RGBA", (W, H), c1)
        d = ImageDraw.Draw(img)
        if estilo == "listras":
            for k in range(-H, W + H, 120):
                d.polygon([(k, 0), (k + 60, 0), (k + 60 - H, H), (k - H, H)], fill=c2)
        elif estilo == "bolinhas":
            for j, y in enumerate(range(0, H + 80, 80)):
                for x in range(-40 * (j % 2), W + 80, 80):
                    d.ellipse([x - 18, y - 18, x + 18, y + 18], fill=c2)
        elif estilo == "ceu":
            for y in range(H):
                d.line([(0, y), (W, y)], fill=_mistura(c1, c2, y / H))
            d.ellipse([1560, 60, 1720, 220], fill=(255, 236, 160), outline=(22, 22, 26), width=6)
    predios(img, c1, c2, semente)
    return img


def temporada():
    """Todos os episódios em ordem: a turma toda na rua."""
    img = fundo((255, 186, 40), (255, 214, 110))
    for x, f in ((130, gp.ORLANDO), (400, gp.MARI), (670, gp.TITO), (940, gp.CLARA)):
        gp.pessoa(img, x, CH - 150, 0.9, dict(f))
    for x, f in ((260, dict(gp.LEO, pose=("baixo", "acena"))), (540, ep.dona(pose=("cintura", "acena"))), (820, dict(gp.BIA, pose=("cintura", "baixo")))):
        gp.pessoa(img, x, CH + 60, 1.05, f)
    img = ep.acabamento(img)
    titulo(img, ["EPISÓDIOS COMPLETOS"], 1440, cor_etq=(58, 111, 240))
    return img


def mudanca():
    """Arco 1: o casal novo chegando, com caixas e o Pipoca."""
    img = fundo((240, 120, 70), (255, 165, 110))
    gp.pessoa(img, 280, CH + 40, 1.15, dict(gp.LEO, pose=("baixo", "acena")))
    gp.pessoa(img, 680, CH + 40, 1.15, dict(gp.BIA, pose=("cintura", "baixo")))
    gp.pipoca(img, 880, 1040, 1.3, olhando=-1)
    img = ep.acabamento(img)
    titulo(img, ["ARCO 1", "A MUDANÇA"], 1400, 250, size=150)
    return img


def fofocas():
    """As fofocas da Dona Gibi: ela grande, de sorrisinho, com o café."""
    img = fundo((150, 80, 200), (185, 125, 230))
    dn = ta.dona_busto("sorriso", 0.84, janela=False)
    img.alpha_composite(dn, (500 - dn.width // 2, H - dn.height + 40))
    img = ep.acabamento(img)
    titulo(img, ["AS FOFOCAS", "DA DONA GIBI"], 1390, 250, size=130, cor_etq=(255, 150, 30))
    return img


def valdemar():
    """O mistério do Seu Valdemar: a silhueta dele, que ninguém viu, com um ponto de interrogação."""
    img = fundo((40, 40, 70), (70, 60, 110))
    sil = Image.new("RGBA", (W, H))
    gp.pessoa(sil, 480, CH, 1.05, dict(gp.ORLANDO))
    preto = Image.new("RGBA", (W, H), (18, 18, 28, 255))
    preto.putalpha(sil.getchannel("A"))
    img.alpha_composite(preto)
    cola(img, gc.lettering("?", 330, fill=(255, 214, 40), stroke=16, shadow=16, angle=-8), 480, 470)
    img = ep.acabamento(img)
    titulo(img, ["O MISTÉRIO DO", "SEU VALDEMAR"], 1390, 250, size=125, cor_etq=(232, 40, 90))
    return img


def coracao(size=200, cor=(232, 40, 90)):
    """Coração adesivo: vermelho-rosa, borda branca, contorno e sombra."""
    import math
    from PIL import ImageDraw
    pts = [(16 * math.sin(t) ** 3, -(13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)))
           for t in [k * 2 * math.pi / 120 for k in range(120)]]
    k = size / 34
    im = Image.new("RGBA", (size + 60, size + 60))
    d = ImageDraw.Draw(im)
    c = (size + 60) / 2
    for dx, dy, esc, cor_ in ((12, 12, 1.18, (22, 22, 26)), (0, 0, 1.18, (22, 22, 26)), (0, 0, 1.12, (255, 255, 255)), (0, 0, 0.9, (22, 22, 26)), (0, 0, 0.84, cor)):
        d.polygon([(c + dx + x * k * esc, c + dy + y * k * esc) for x, y in pts], fill=cor_)
    return im.rotate(-10, resample=Image.BICUBIC, expand=True)


def simples(nome, cor, personagens, etq="GIBILÂNDIA CITY", cor_etq=(232, 40, 90), extra=None, size=150, estilo="burst"):
    """Capa genérica: explosão colorida, personagens à esquerda e o nome da playlist grande à direita."""
    img = fundo(*cor, estilo=estilo, semente=len(nome[0]))
    for x, chao, s, f in personagens:
        gp.pessoa(img, x, chao, s, f)
    if extra:
        extra(img)
    img = ep.acabamento(img)
    titulo(img, nome, 1400, 380 - 70 * (len(nome) - 1), size=size, etiqueta=etq, cor_etq=cor_etq)
    return img


def episodios():
    img = temporada()
    return img


def fofocas_gen():
    img = fundo((150, 80, 200), (185, 125, 230))
    dn = ta.dona_busto("sorriso", 0.84, janela=False)
    img.alpha_composite(dn, (500 - dn.width // 2, H - dn.height + 40))
    img = ep.acabamento(img)
    titulo(img, ["FOFOCAS"], 1400, 380, size=170, cor_etq=(255, 150, 30))
    return img


def standup():
    import gibilandia_fundos as gf

    def mic(img):
        cola(img, gf.adesivo_microfone(260, 14), 820, 330)
    return simples(["GIBIZEIRA STAND-UP"], ((60, 170, 120), (110, 205, 160)),
                   [(480, CH + 60, 1.3, {k: v for k, v in dict(gp.TITO, pose=("acena", "baixo")).items() if k != "objeto"})], extra=mic, size=165, estilo="listras")


def misterios():
    img = fundo((40, 40, 70), (70, 60, 110), estilo="ceu")
    sil = Image.new("RGBA", (W, H))
    gp.pessoa(sil, 480, CH, 1.05, dict(gp.ORLANDO))
    preto = Image.new("RGBA", (W, H), (18, 18, 28, 255))
    preto.putalpha(sil.getchannel("A"))
    img.alpha_composite(preto)
    cola(img, gc.lettering("?", 330, fill=(255, 214, 40), stroke=16, shadow=16, angle=-8), 480, 470)
    img = ep.acabamento(img)
    titulo(img, ["MISTÉRIOS"], 1400, 380, size=160)
    return img


def amores():
    return simples(["AMORES"], ((240, 90, 140), (255, 140, 180)),
                   [(300, CH + 40, 1.15, dict(gp.LEO, pose=("baixo", "acena"))), (680, CH + 40, 1.15, dict(gp.BIA, pose=("cintura", "baixo")))],
                   extra=lambda img: cola(img, coracao(220), 490, 250), cor_etq=(58, 111, 240), size=170, estilo="bolinhas")


def confusoes():
    return simples(["CONFUSÕES"], ((230, 60, 50), (250, 110, 90)),
                   [(330, CH + 40, 1.15, dict(gp.ORLANDO)), (760, CH + 40, 1.15, dict(gp.MARI))],
                   extra=lambda img: cola(img, gc.lettering("!!", 230, fill=(255, 214, 40), stroke=14, shadow=14, angle=-10), 550, 300),
                   cor_etq=(58, 111, 240), size=150)


def chegadas():
    return simples(["NOVOS", "MORADORES"], ((240, 120, 70), (255, 165, 110)),
                   [(280, CH + 40, 1.15, dict(gp.LEO, pose=("baixo", "acena"))), (680, CH + 40, 1.15, dict(gp.BIA, pose=("cintura", "baixo")))],
                   extra=lambda img: gp.pipoca(img, 880, 1040, 1.3, olhando=-1), size=140, estilo="ceu")


def sussurros():
    return simples(["SUSSURROS"], ((70, 170, 170), (120, 205, 200)),
                   [(500, CH + 60, 1.3, dict(gp.CLARA))], cor_etq=(150, 80, 200), size=150, estilo="ceu")


def misterios_gib():
    """Mistérios da Gibilândia: a Dona desconfiada no escuro, com interrogações."""
    img = fundo((30, 50, 80), (55, 85, 125), estilo="listras")
    dn = ta.dona_busto("fechada", 0.84, janela=False)
    img.alpha_composite(dn, (480 - dn.width // 2, H - dn.height + 40))
    cola(img, gc.lettering("?", 220, fill=(255, 214, 40), stroke=14, shadow=14, angle=-12), 150, 300)
    cola(img, gc.lettering("?", 160, fill=(255, 214, 40), stroke=12, shadow=12, angle=10), 830, 230)
    img = ep.acabamento(img)
    titulo(img, ["MISTÉRIOS DA GIBILÂNDIA"], 1400, cor_etq=(150, 80, 200))
    return img


def gibizeira():
    """Gibizeira: a Dona Gibi de corpo inteiro, acenando, com o Pipoca."""
    return simples(["GIBIZEIRA STAND-UP"], ((255, 120, 170), (255, 170, 200)),
                   [(470, CH + 60, 1.25, ep.dona(pose=("cintura", "acena")))],
                   extra=lambda img: gp.pipoca(img, 860, 1040, 1.3, olhando=-1), cor_etq=(255, 150, 30), estilo="listras")


def moradores():
    """Moradores: a vizinhança toda, sem a Dona (cada um vai ter sua história)."""
    img = fundo((110, 180, 230), (160, 210, 245), estilo="ceu")
    for x, f in ((110, gp.ORLANDO), (370, gp.MARI), (630, gp.TITO)):
        gp.pessoa(img, x, CH - 150, 0.9, {k: v for k, v in dict(f).items() if k != "objeto"})
    for x, f in ((230, dict(gp.LEO, pose=("baixo", "acena"))), (500, dict(gp.CLARA)), (770, dict(gp.BIA, pose=("cintura", "baixo")))):
        gp.pessoa(img, x, CH + 60, 1.05, f)
    img = ep.acabamento(img)
    titulo(img, ["MORADORES"], 1420, cor_etq=(232, 40, 90))
    return img


CAPAS = [("misterios-da-gibilandia", misterios_gib), ("moradores", moradores), ("fofocas", fofocas_gen), ("gibizeira", standup), ("misterios", misterios),
         ("amores", amores), ("confusoes", confusoes), ("novos-moradores", chegadas), ("sussurros", sussurros)]


def main(pasta):
    os.makedirs(pasta, exist_ok=True)
    for nome, fn in CAPAS:
        fn().convert("RGB").resize((1280, 720), Image.LANCZOS).save(os.path.join(pasta, f"playlist-{nome}.png"))
        print(nome)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
