"""Capas VERTICAIS (1080x1920) do canal Gibilândia City: mesmo desenho das capas horizontais,
rearrumado em pé (regra da dona: toda capa sai em horizontal E vertical).

Em pé: em cima o selo (placa do episódio ou etiqueta do trailer), no meio GIBILÂNDIA CITY e o botão,
embaixo a Dona Gibi. Tudo fica centrado no recorte do feed (1080x1350 do meio, y 285 a 1635).
Regra da dona: capa NUNCA tem botão de inscrever-se (nem mãozinha): o anúncio da Meta recusa botão falso.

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
import gibilandia_personagens as gp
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


FEED_TOPO, FEED_PE = (H - 1350) // 2, (H + 1350) // 2  # o feed do Instagram mostra o meio, 1080x1350


def dona_corpo_inteiro(alto):
    """Dona Gibi de corpo inteiro com a MESMA roupa dos episódios (casaquinho verde-água florido,
    blusa branca, saia lilás): o desenho de gibilandia_ep01.dona(). alto = dos bobes ao sapato."""
    tela = Image.new("RGBA", (1400, 2200))
    gp.pessoa(tela, 700, 2150, 2.0, ep.dona())
    fig = tela.crop(tela.getbbox())
    k = alto / fig.height
    return fig.resize((int(fig.width * k), int(alto)), Image.LANCZOS)


def fundo_com_dona(cor, boca, topo_livre):
    """Explosão e Dona Gibi de corpo inteiro: bobes logo abaixo do texto (nada em cima dos bobes)
    e sapatos no pé da capa; o recorte do feed (1350 do meio) pega ela até o meio do corpo."""
    img = burst(W / 2, 1250, 36, *cor)
    topo = topo_livre + 30
    # grande, até o pé da capa (pedido da dona): o feed corta ela mais ou menos no meio do corpo
    # sempre do mesmo tamanho grande (1130): se o texto for comprido, as pernas passam do pé da capa
    dn = dona_corpo_inteiro(max(H - 15 - topo, 1130))
    img.alpha_composite(dn, (W // 2 - dn.width // 2, int(topo)))
    return ep.acabamento(img)


def montar(cor, boca, pecas):
    """pecas: lista de (imagem, cx, cy) do texto; o texto começa logo abaixo do topo do feed
    e a Dona fica abaixo da última peça."""
    dy = FEED_TOPO + 40 - min(cy - p.height / 2 for p, cx, cy in pecas)
    pecas = [(p, cx, cy + dy) for p, cx, cy in pecas]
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
    k = min(1.2, 700 / placa.width)
    placa = placa.resize((int(placa.width * k), int(placa.height * k)), Image.LANCZOS)
    P(placa, W / 2, 300)
    nome = cabe(gc.lettering("GIBILÂNDIA", 158, stroke=15, shadow=15, angle=4), 860)
    y_nome = 300 + placa.height / 2 + nome.height / 2 - 110  # placa colada no nome
    nome_e_city(P, nome, ga.city_recortado(84), y_nome, 158)
    return montar(cor, "fechada", P)


def capa_ep_v2(numero, titulo, cor=((150, 212, 186), (192, 236, 214))):
    """Modelo do Ep. 2 em diante (dona, 13/12/2026): etiqueta rosa colada em cima do nome e começando
    no G, fundo que não é amarelo, sem botão."""
    P = Pecas()
    nome = cabe(gc.lettering("GIBILÂNDIA", 158, stroke=15, shadow=15, angle=4), 860)
    y_nome = 600
    esq = W / 2 - nome.width / 2
    e = so.etiqueta(numero, titulo)
    e = cabe(e, W - 30 - esq)
    P(e, esq + e.width / 2, y_nome - nome.height / 2 - e.height / 2 + 70)
    nome_e_city(P, nome, ga.city_recortado(84), y_nome, 158)
    return montar(cor, "fechada", P)


def capa_trailer():
    P = Pecas()
    nome = cabe(gc.lettering("GIBILÂNDIA", 168, stroke=15, shadow=15, angle=4), 1000)
    y_nome = 400
    tj = ct.tarja("NOVELA EM DESENHO!", 62, angulo=4)
    # etiqueta em cima do começo do nome, encostada nele (como na horizontal)
    P(tj, W / 2 - nome.width / 2 + 60 + tj.width / 2, y_nome - nome.height / 2 - tj.height / 2 + 115)
    nome_e_city(P, nome, ga.city_recortado(98), y_nome, 168)
    return montar(((70, 150, 230), (120, 190, 250)), "sorriso", P)


def quadro_horizontal(capa, cor):
    """Capa vertical no meio de um quadro 1920x1080 (1º segundo do vídeo do Instagram/TikTok),
    com a MESMA explosão da capa continuando pelos lados (pedido da dona: fundo completo).
    Monta em escala da capa (3413x1920) para os raios e a retícula baterem, depois reduz."""
    BW = round(H * 16 / 9)
    img = ep.acabamento(burst(BW / 2, 1250, 36, *cor, tam=(BW, H)))
    img.alpha_composite(capa.convert("RGBA"), (BW // 2 - W // 2, 0))
    return img.resize((1920, 1080), Image.LANCZOS)


CORES = {"ep": ((248, 196, 214), (255, 224, 234)), "ep2": ((150, 212, 186), (192, 236, 214)), "trailer": ((70, 150, 230), (120, 190, 250))}


if __name__ == "__main__":
    if sys.argv[1] == "quadro":  # quadro ep|trailer capa_vertical.png saida.png
        quadro_horizontal(Image.open(sys.argv[3]), CORES[sys.argv[2]]).convert("RGB").save(sys.argv[4])
        print("ok")
        sys.exit()
    if sys.argv[1] == "ep2":
        capa_ep_v2(int(sys.argv[2]), sys.argv[3]).convert("RGB").save(sys.argv[4])
    elif sys.argv[1] == "ep":
        capa_ep(int(sys.argv[2]), sys.argv[3]).convert("RGB").save(sys.argv[4])
    else:
        capa_trailer().convert("RGB").save(sys.argv[2])
    print("ok")
