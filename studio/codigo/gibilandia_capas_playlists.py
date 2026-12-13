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


def titulo(img, linhas, cx, y0, size=150, etiqueta="GIBILÂNDIA CITY", cor_etq=(232, 40, 90)):
    """Etiqueta do canal em cima e o nome da playlist em letreiro de gibi, uma linha embaixo da outra."""
    pecas = [gc.lettering(l, size, stroke=15, shadow=15, angle=4) for l in linhas]
    etq = ct.tarja(etiqueta, 56, cor=cor_etq, angulo=4)
    y = y0
    cola(img, etq, cx - pecas[0].width / 2 + 60 + etq.width / 2, y)
    y += etq.height / 2 - 20
    for p in pecas:
        cola(img, p, cx, y + p.height / 2 - 40)
        y += p.height - 95


def fundo(c1, c2, cx=520):
    return ta.burst(cx, 620, 36, c1, c2, 0.0)


def temporada():
    """Todos os episódios em ordem: a turma toda na rua."""
    img = fundo((255, 186, 40), (255, 214, 110))
    for x, f in ((130, gp.ORLANDO), (400, gp.MARI), (670, gp.TITO), (940, gp.CLARA)):
        gp.pessoa(img, x, CH - 150, 0.9, dict(f))
    for x, f in ((260, dict(gp.LEO, pose=("baixo", "acena"))), (540, ep.dona(pose=("cintura", "acena"))), (820, dict(gp.BIA, pose=("cintura", "baixo")))):
        gp.pessoa(img, x, CH + 60, 1.05, f)
    img = ep.acabamento(img)
    titulo(img, ["EPISÓDIOS"], 1440, 380, size=125)
    cola(img, ct.tarja("COMPLETOS, EM ORDEM", 60, cor=(58, 111, 240), angulo=-3), 1440, 700)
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


def simples(nome, cor, personagens, etq="GIBILÂNDIA CITY", cor_etq=(232, 40, 90), extra=None, size=150):
    """Capa genérica: explosão colorida, personagens à esquerda e o nome da playlist grande à direita."""
    img = fundo(*cor)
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
        cola(img, gf.adesivo_microfone(260, 14), 880, 430)
    return simples(["STAND-UP"], ((60, 170, 120), (110, 205, 160)),
                   [(480, CH + 60, 1.3, {k: v for k, v in dict(gp.TITO, pose=("acena", "baixo")).items() if k != "objeto"})], extra=mic, size=165)


def misterios():
    img = fundo((40, 40, 70), (70, 60, 110))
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
                   extra=lambda img: cola(img, coracao(220), 490, 250), cor_etq=(58, 111, 240), size=170)


def confusoes():
    return simples(["CONFUSÕES"], ((230, 60, 50), (250, 110, 90)),
                   [(330, CH + 40, 1.15, dict(gp.ORLANDO)), (760, CH + 40, 1.15, dict(gp.MARI))],
                   extra=lambda img: cola(img, gc.lettering("!!", 230, fill=(255, 214, 40), stroke=14, shadow=14, angle=-10), 550, 300),
                   cor_etq=(58, 111, 240), size=150)


def chegadas():
    return simples(["NOVOS", "MORADORES"], ((240, 120, 70), (255, 165, 110)),
                   [(280, CH + 40, 1.15, dict(gp.LEO, pose=("baixo", "acena"))), (680, CH + 40, 1.15, dict(gp.BIA, pose=("cintura", "baixo")))],
                   extra=lambda img: gp.pipoca(img, 880, 1040, 1.3, olhando=-1), size=140)


def sussurros():
    return simples(["SUSSURROS"], ((70, 170, 170), (120, 205, 200)),
                   [(500, CH + 60, 1.3, dict(gp.CLARA))], cor_etq=(150, 80, 200), size=150)


CAPAS = [("episodios-completos", episodios), ("fofocas", fofocas_gen), ("stand-up", standup), ("misterios", misterios),
         ("amores", amores), ("confusoes", confusoes), ("novos-moradores", chegadas), ("sussurros", sussurros)]


def main(pasta):
    os.makedirs(pasta, exist_ok=True)
    for nome, fn in CAPAS:
        fn().convert("RGB").resize((1280, 720), Image.LANCZOS).save(os.path.join(pasta, f"playlist-{nome}.png"))
        print(nome)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
