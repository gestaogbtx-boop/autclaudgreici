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


def burst(cx, cy, n, c1, c2, tam=(W, H)):
    img = Image.new("RGBA", tam, c1)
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


def nome_e_city(cola, nome, city, y_nome, tam):
    cola(nome, W / 2, y_nome)
    junta = 24
    x = W / 2 + 180 - sum(p.width - junta for p in city) / 2  # embaixo do fim do nome, como na horizontal
    yc = y_nome + 0.68 * tam  # colado no nome (pedido da dona: mais perto)
    for i, p in enumerate(city):
        cola(p, x + p.width / 2, yc + (i % 2) * 10)
        x += p.width - junta
    return yc + city[0].height / 2


def fundo_com_dona(cor, boca, topo_livre):
    """Explosão e Dona Gibi embaixo, do tamanho que cabe entre o texto e o pé da capa:
    o alto dos bobes fica sempre abaixo do texto (nada em cima dos bobes)."""
    img = burst(W / 2, 1250, 36, *cor)
    k = min(1.0, (H + 40 - topo_livre - 30) / 1260)
    dn = ta.dona_busto(boca, k, janela=False)
    y = max(H - dn.height + 40, int(topo_livre) + 30)
    img.alpha_composite(dn, (W // 2 - dn.width // 2, y))
    return ep.acabamento(img)


def montar(cor, boca, pecas):
    """pecas: lista de (imagem, cx, cy) do texto; a Dona fica abaixo da última."""
    fundo = max(cy + p.height / 2 for p, cx, cy in pecas)
    img = fundo_com_dona(cor, boca, fundo)
    for p, cx, cy in pecas:
        img.alpha_composite(p, (int(cx - p.width / 2), int(cy - p.height / 2)))
    return img


class Pecas(list):
    def __call__(self, p, cx, cy):
        self.append((p, cx, cy))


def capa_ep(numero, titulo, cor=((248, 196, 214), (255, 224, 234))):
    P = Pecas()
    placa = so.placa_rua(numero, titulo)
    k = min(1.45, 900 / placa.width)
    placa = placa.resize((int(placa.width * k), int(placa.height * k)), Image.LANCZOS)
    P(placa, W / 2, 300)
    nome = cabe(gc.lettering("GIBILÂNDIA", 158, stroke=15, shadow=15, angle=4), 1000)
    y_nome = 300 + placa.height / 2 + nome.height / 2 - 110  # placa colada no nome
    fim = nome_e_city(P, nome, ga.city_recortado(84), y_nome, 158)
    botao = gc.botao_inscrever(48)
    P(botao, W / 2 + 190, fim + botao.height / 2 + 10)
    return montar(cor, "fechada", P)


def capa_trailer():
    P = Pecas()
    nome = cabe(gc.lettering("GIBILÂNDIA", 168, stroke=15, shadow=15, angle=4), 1000)
    y_nome = 400
    tj = ct.tarja("NOVELA EM DESENHO!", 62, angulo=4)
    # etiqueta em cima do começo do nome, encostada nele (como na horizontal)
    P(tj, W / 2 - nome.width / 2 + 60 + tj.width / 2, y_nome - nome.height / 2 - tj.height / 2 + 115)
    fim = nome_e_city(P, nome, ga.city_recortado(98), y_nome, 168)
    botao = gc.botao_inscrever(80)
    yb = fim + botao.height / 2 + 10
    P(botao, W / 2, yb)
    img = montar(((70, 150, 230), (120, 190, 250)), "sorriso", P)
    ta.mao_cursor(img, W / 2 + botao.width / 2 - 40, yb + 80, False)
    return img


def quadro_horizontal(capa, cor):
    """Capa vertical no meio de um quadro 1920x1080 (1º segundo do vídeo do Instagram/TikTok),
    com a MESMA explosão da capa continuando pelos lados (pedido da dona: fundo completo).
    Monta em escala da capa (3413x1920) para os raios e a retícula baterem, depois reduz."""
    BW = round(H * 16 / 9)
    img = ep.acabamento(burst(BW / 2, 1250, 36, *cor, tam=(BW, H)))
    img.alpha_composite(capa.convert("RGBA"), (BW // 2 - W // 2, 0))
    return img.resize((1920, 1080), Image.LANCZOS)


CORES = {"ep": ((248, 196, 214), (255, 224, 234)), "trailer": ((70, 150, 230), (120, 190, 250))}


if __name__ == "__main__":
    if sys.argv[1] == "quadro":  # quadro ep|trailer capa_vertical.png saida.png
        quadro_horizontal(Image.open(sys.argv[3]), CORES[sys.argv[2]]).convert("RGB").save(sys.argv[4])
        print("ok")
        sys.exit()
    if sys.argv[1] == "ep":
        capa_ep(int(sys.argv[2]), sys.argv[3]).convert("RGB").save(sys.argv[4])
    else:
        capa_trailer().convert("RGB").save(sys.argv[2])
    print("ok")
