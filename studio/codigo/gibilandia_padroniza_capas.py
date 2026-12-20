"""Capas do YouTube padronizadas (pedido da dona, 19/12/2026: "quero igual a do churrasco").
A Dona Gibi de todas as capas fica igual à do Ep. 3 (O Churrasco de Boas-Vindas): corpo inteiro, casaquinho
verde-água aberto, blusa branca sem gola aparente e o braço acenando. O resto de cada capa (cor, placa, textos) fica igual.
NÃO importa gibilandia_ep05_cenas (aquele troca a roupa: decote em U e gola).

Uso: python3 gibilandia_padroniza_capas.py  -> gibilandia/padroniza/
"""
import os

from PIL import Image

import gibilandia_abertura as ga
import gibilandia_canal as gc
import gibilandia_capa_ep as gce
import gibilandia_capa_trailer as ct
import gibilandia_ep01 as ep
import gibilandia_ep04_capa as c4
import gibilandia_selo_opcoes as so
import gibilandia_trailer_anim as ta

W, H = 1920, 1080
SAIDA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "gibilandia", "padroniza")


def fundo_com_dona(cx, cy, cor):
    img = ta.burst(cx, cy, 36, *cor, 0.0)
    dn = gce.dona_episodio(1300)
    img.alpha_composite(dn, (450 - dn.width // 2, 70), (0, 0, dn.width, min(dn.height, H - 70)))
    return ep.acabamento(img)


def cola_em(img):
    return lambda p, cx, cy: img.alpha_composite(p, (int(cx - p.width / 2), int(cy - p.height / 2)))


def capa_ep01():  # mesmo layout da gibilandia_capa_ep.capa (placa de rua, rosa)
    img = fundo_com_dona(500, 620, ((248, 196, 214), (255, 224, 234)))
    cola = cola_em(img)
    placa = so.placa_rua(1, "A Casa 12")
    k = min(1.45, 880 / placa.width)
    cola(placa.resize((int(placa.width * k), int(placa.height * k)), Image.LANCZOS), 1370, 290)
    cola(gc.lettering("GIBILÂNDIA", 158, stroke=15, shadow=15, angle=4), 1370, 640)
    city, junta = ga.city_recortado(84), 24
    x = 1590 - sum(p.width - junta for p in city) / 2
    for i, p in enumerate(city):
        cola(p, x + p.width / 2, 770 + (i % 2) * 10)
        x += p.width - junta
    cola(gc.botao_inscrever(48), 1600, 900)
    return img


def capa_trailer():  # mesmo layout da gibilandia_capa_trailer.capa (azul, NOVELA EM DESENHO!)
    img = fundo_com_dona(520, 620, ((70, 150, 230), (120, 190, 250)))
    cola = cola_em(img)
    nome = gc.lettering("GIBILÂNDIA", 168, stroke=15, shadow=15, angle=4)
    cola(nome, 1360, 360)
    tj = ct.tarja("NOVELA EM DESENHO!", 56, angulo=4)
    cola(tj, 1360 - nome.width / 2 + 60 + tj.width / 2, 360 - nome.height / 2 - tj.height / 2 + 115)
    city, junta = ga.city_recortado(98), 30
    x = 1600 - sum(p.width - junta for p in city) / 2
    for i, p in enumerate(city):
        cola(p, x + p.width / 2, 470 + (i % 2) * 12)
        x += p.width - junta
    cola(gc.botao_inscrever(92), 1370, 720)
    ta.mao_cursor(img, 1700, 810, False)
    return img


if __name__ == "__main__":
    os.makedirs(SAIDA, exist_ok=True)
    capas = {
        "capa-trailer-boas-vindas": capa_trailer(),
        "capa-ep01": capa_ep01(),
        "capa-ep04": c4.capa(c4.MODELO, c4.COR),
        "capa-ep05": c4.capa("jornal", ((28, 28, 32), (74, 74, 82)), numero=5, titulo="O que tem no saco preto?"),
    }
    for nome, img in capas.items():
        img.convert("RGB").resize((1280, 720), Image.LANCZOS).save(os.path.join(SAIDA, nome + ".png"))
    print("ok", SAIDA)
