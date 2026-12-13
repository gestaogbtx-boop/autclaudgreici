"""Capa (thumbnail 1280x720) de um episódio: Dona Gibi à esquerda, a placa de rua do episódio (modelo da abertura)
com o título, e o nome do canal embaixo. Uso: python3 gibilandia_capa_ep.py numero "Título" saida.png"""
import sys

from PIL import Image

import gibilandia_canal as gc
import gibilandia_capa_trailer as ct
import gibilandia_ep01 as ep
import gibilandia_selo_opcoes as so
import gibilandia_trailer_anim as ta
import gibilandia_abertura as ga

W, H = 1920, 1080


def capa(numero, titulo, cor=((248, 196, 214), (255, 224, 234))):
    img = ta.burst(500, 620, 36, *cor, 0.0)
    dn = ta.dona_busto("fechada", 0.84, janela=False)
    img.alpha_composite(dn, (480 - dn.width // 2, H - dn.height + 40))
    img = ep.acabamento(img)

    def cola(p, cx, cy):
        img.alpha_composite(p, (int(cx - p.width / 2), int(cy - p.height / 2)))

    placa = so.placa_rua(numero, titulo)
    k = min(1.45, 880 / placa.width)
    placa = placa.resize((int(placa.width * k), int(placa.height * k)), Image.LANCZOS)
    cola(placa, 1370, 290)
    nome = gc.lettering("GIBILÂNDIA", 158, stroke=15, shadow=15, angle=4)
    cola(nome, 1370, 640)
    city = ga.city_recortado(84)
    junta = 24
    x = 1590 - sum(p.width - junta for p in city) / 2
    for i, p in enumerate(city):
        cola(p, x + p.width / 2, 770 + (i % 2) * 10)
        x += p.width - junta
    botao = gc.botao_inscrever(48)
    cola(botao, 1600, 900)
    return img


if __name__ == "__main__":
    n, t, saida = int(sys.argv[1]), sys.argv[2], sys.argv[3]
    capa(n, t).convert("RGB").resize((1280, 720), Image.LANCZOS).save(saida)
    print("ok", saida)
