"""Capa (thumbnail) do trailer do canal Gibilândia City, com o botão INSCREVA-SE.

Uso: python3 gibilandia_capa_trailer.py saida.png   (gera 1280x720, o tamanho de capa do YouTube)
"""
import sys

from PIL import Image

import gibilandia_abertura as ga
import gibilandia_canal as gc
import gibilandia_ep01 as ep
import gibilandia_trailer_anim as ta

W, H = 1920, 1080


def capa():
    img = ta.burst(560, 620, 36, (255, 196, 40), (255, 222, 110), 0.0)  # explosão amarela atrás da Dona
    # Dona Gibi grande à esquerda, de boca aberta (contando a fofoca)
    dn = ta.dona_busto("aberta", 0.84, janela=False)
    img.alpha_composite(dn, (540 - dn.width // 2, H - dn.height + 40))
    img = ep.acabamento(img)

    def cola(peca, cx, cy):
        img.alpha_composite(peca, (int(cx - peca.width / 2), int(cy - peca.height / 2)))

    # nome do canal à direita, como na abertura: GIBILÂNDIA amarelo e o CITY em adesivos recortados
    cola(gc.lettering("GIBILÂNDIA", 150, stroke=14, shadow=14, angle=4), 1370, 250)
    city = ga.city_recortado(120)
    x = 1500 - sum(p.width - 4 for p in city) / 2
    for k, p in enumerate(city):
        cola(p, x + p.width / 2, 420 + (k % 2) * 14)
        x += p.width - 4
    # chamada e botão
    cola(gc.adesivo("NOVELA EM DESENHO!", size=64, cor=(58, 111, 240), branco=14, angle=-3), 1370, 600)
    botao = gc.botao_inscrever(92)
    cola(botao, 1370, 840)
    ta.mao_cursor(img, 1700, 930, False)
    return img


def main(saida):
    capa().convert("RGB").resize((1280, 720), Image.LANCZOS).save(saida)
    print("ok", saida)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "capa-trailer.png")
