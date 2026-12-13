"""Capas VERTICAIS (1080x1920) do canal Gibilândia City: mesmo desenho das capas horizontais,
rearrumado em pé (regra da dona: toda capa sai em horizontal E vertical).

Em pé: em cima o selo (placa do episódio ou etiqueta do trailer), no meio GIBILÂNDIA CITY e o botão,
embaixo a Dona Gibi grande. O que importa fica entre y 250 e 1670 (o que o feed mostra).

Uso: python3 gibilandia_capas_verticais.py ep 1 "A casa 12" saida.png
     python3 gibilandia_capas_verticais.py trailer saida.png
"""
import math
import sys

from PIL import Image, ImageDraw

import gibilandia_abertura as ga
import gibilandia_canal as gc
import gibilandia_capa_trailer as ct
import gibilandia_ep01 as ep
import gibilandia_selo_opcoes as so
import gibilandia_trailer_anim as ta

W, H = 1080, 1920


def burst(cx, cy, n, c1, c2):
    img = Image.new("RGBA", (W, H), c1)
    d = ImageDraw.Draw(img)
    R = 4000
    for k in range(0, n, 2):
        a0, a1 = 2 * math.pi * k / n, 2 * math.pi * (k + 1) / n
        d.polygon([(cx, cy), (cx + R * math.cos(a0), cy + R * math.sin(a0)), (cx + R * math.cos(a1), cy + R * math.sin(a1))], fill=c2)
    return img


def cabe(p, larg):
    if p.width <= larg:
        return p
    k = larg / p.width
    return p.resize((int(p.width * k), int(p.height * k)), Image.LANCZOS)


def nome_e_city(img, cola, y_nome, tam=158, city_tam=84):
    nome = cabe(gc.lettering("GIBILÂNDIA", tam, stroke=15, shadow=15, angle=4), 1000)
    cola(nome, W / 2, y_nome)
    city = ga.city_recortado(city_tam)
    junta = 24
    x = W / 2 + 180 - sum(p.width - junta for p in city) / 2  # embaixo do fim do nome, como na horizontal
    yc = y_nome + nome.height / 2 + 20
    for i, p in enumerate(city):
        cola(p, x + p.width / 2, yc + (i % 2) * 10)
        x += p.width - junta
    return yc + 60


def dona_embaixo(img, boca, k=1.0):
    dn = ta.dona_busto(boca, k, janela=False)
    img.alpha_composite(dn, (W // 2 - dn.width // 2, H - dn.height + 40))


def capa_ep(numero, titulo, cor=((248, 196, 214), (255, 224, 234))):
    img = burst(W / 2, 1250, 36, *cor)  # rosa claro, igual à horizontal aprovada
    dona_embaixo(img, "fechada", 0.9)
    img = ep.acabamento(img)

    def cola(p, cx, cy):
        img.alpha_composite(p, (int(cx - p.width / 2), int(cy - p.height / 2)))

    placa = cabe(so.placa_rua(numero, titulo), 900)
    k = min(1.45, 900 / placa.width)
    placa = placa.resize((int(placa.width * k), int(placa.height * k)), Image.LANCZOS)
    cola(placa, W / 2, 330)
    fim = nome_e_city(img, cola, 330 + placa.height / 2 + 130)
    cola(gc.botao_inscrever(48), W / 2 + 190, fim + 70)
    return img


def capa_trailer():
    img = burst(W / 2, 1250, 36, (70, 150, 230), (120, 190, 250))  # explosão azul, igual à horizontal
    dona_embaixo(img, "sorriso", 0.9)
    img = ep.acabamento(img)

    def cola(p, cx, cy):
        img.alpha_composite(p, (int(cx - p.width / 2), int(cy - p.height / 2)))

    tj = ct.tarja("NOVELA EM DESENHO!", 62, angulo=4)
    cola(tj, W / 2 - 60, 300)
    fim = nome_e_city(img, cola, 300 + tj.height / 2 + 90, tam=168, city_tam=98)
    botao = gc.botao_inscrever(80)
    cola(botao, W / 2, fim + 110)
    ta.mao_cursor(img, W / 2 + botao.width / 2 - 40, fim + 190, False)
    return img


if __name__ == "__main__":
    if sys.argv[1] == "ep":
        capa_ep(int(sys.argv[2]), sys.argv[3]).convert("RGB").save(sys.argv[4])
    else:
        capa_trailer().convert("RGB").save(sys.argv[2])
    print("ok")
