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
    titulo(img, ["TEMPORADA 1"], 1440, 380, size=112)
    cola(img, ct.tarja("TODOS OS EPISÓDIOS", 60, cor=(58, 111, 240), angulo=-3), 1440, 700)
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


CAPAS = [("temporada-1", temporada), ("arco-1-a-mudanca", mudanca), ("fofocas-da-dona-gibi", fofocas), ("misterio-do-seu-valdemar", valdemar)]


def main(pasta):
    os.makedirs(pasta, exist_ok=True)
    for nome, fn in CAPAS:
        fn().convert("RGB").resize((1280, 720), Image.LANCZOS).save(os.path.join(pasta, f"playlist-{nome}.png"))
        print(nome)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
