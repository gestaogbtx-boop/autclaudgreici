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


# ---------------- modelo do Ep. 2 em diante (pedidos da dona, 13/12/2026) ----------------
# - fundo nunca amarelo (o GIBILÂNDIA é amarelo e some);
# - selo = a etiqueta rosa (o outro modelo salvo), colada em cima do nome e começando no começo dele;
# - a Dona Gibi com a mesma roupa dos episódios (casaquinho verde-água florido, blusa branca, saia lilás).

COR_EP2 = ((150, 212, 186), (192, 236, 214))  # verde-menta


def dona_episodio(alto, boca="fechada", pose=("cintura", "acena")):
    """Dona Gibi de corpo inteiro na roupa dos episódios; alto = dos bobes ao sapato."""
    import gibilandia_personagens as gp

    def cab(img, hc, s):
        k = 0.58 * s
        crop = ep.dona_img(boca).crop((180, 440, 900, 1205))
        crop = crop.resize((int(crop.width * k), int(crop.height * k)), Image.LANCZOS)
        img.alpha_composite(crop, (int(hc[0] - (540 - 180) * k), int(hc[1] + 118 * s - (1180 - 440) * k)))
    f = ep.dona(pose)
    f["cabeca_img"] = cab
    tela = Image.new("RGBA", (1600, 2300))
    gp.pessoa(tela, 800, 2250, 2.0, f)
    fig = tela.crop(tela.getbbox())
    k = alto / fig.height
    return fig.resize((int(fig.width * k), int(alto)), Image.LANCZOS)


def selo_etiqueta(numero, titulo, larg):
    e = so.etiqueta(numero, titulo)
    k = min(1.0, larg / e.width)
    return e.resize((int(e.width * k), int(e.height * k)), Image.LANCZOS)


def capa_v2(numero, titulo, cor=COR_EP2, botao=True):
    img = ta.burst(500, 620, 36, *cor, 0.0)
    dn = dona_episodio(1300)
    img.alpha_composite(dn, (450 - dn.width // 2, 70), (0, 0, dn.width, min(dn.height, H - 70)))
    img = ep.acabamento(img)

    def cola(p, cx, cy):
        img.alpha_composite(p, (int(cx - p.width / 2), int(cy - p.height / 2)))

    nome = gc.lettering("GIBILÂNDIA", 158, stroke=15, shadow=15, angle=4)
    nx, ny = 1330, 580
    esq = nx - nome.width / 2
    selo = selo_etiqueta(numero, titulo, W - 50 - esq)
    cola(selo, esq + selo.width / 2, ny - nome.height / 2 - selo.height / 2 + 70)  # colado e começando no G
    cola(nome, nx, ny)
    city = ga.city_recortado(84)
    junta = 24
    x = 1590 - sum(p.width - junta for p in city) / 2
    for i, p in enumerate(city):
        cola(p, x + p.width / 2, ny + 130 + (i % 2) * 10)
        x += p.width - junta
    if botao:
        cola(gc.botao_inscrever(48), 1600, ny + 260)
    return img



def capa_v2_meio(numero, titulo, cor=COR_EP2, selo="etiqueta"):
    """Capa para IG/TikTok: continua HORIZONTAL (1920x1080), mas o desenho fica só na faixa do meio
    (a largura de um vídeo em pé, 9:16): texto em cima e a Dona Gibi inteira embaixo; nas laterais, só o fundo.
    Sem botão (regra das capas verticais)."""
    import gibilandia_capas_verticais as cv
    CW, CH = 1080, 1920  # a coluna desenhada em pé e depois reduzida para a altura da capa
    col = Image.new("RGBA", (CW, CH))

    def cola(p, cx, cy):
        col.alpha_composite(p, (int(cx - p.width / 2), int(cy - p.height / 2)))
    nome = cv.cabe(gc.lettering("GIBILÂNDIA", 158, stroke=15, shadow=15, angle=4), 980)
    e = cv.cabe(so.etiqueta(numero, titulo) if selo == "etiqueta" else so.placa_rua(numero, titulo), 1040)
    y_e = 190 + e.height / 2  # mais para baixo: o feed corta o alto da capa (dona, 14/12)
    cola(e, CW / 2, y_e)
    y_nome = y_e + e.height / 2 + nome.height / 2 - 70
    cola(nome, CW / 2, y_nome)
    city = ga.city_recortado(84)
    junta = 24
    x = CW / 2 + 180 - sum(q.width - junta for q in city) / 2
    yc = y_nome + 0.68 * 158
    for i, q in enumerate(city):
        cola(q, x + q.width / 2, yc + (i % 2) * 10)
        x += q.width - junta
    topo = int(yc + city[0].height / 2 + 40)
    dn = dona_episodio((CH - topo) / 0.88)  # da saia para cima: as pernas saem pelo pé da capa (dona, 14/12)
    if dn.width > CW:
        dn = cv.cabe(dn, CW)
    col.alpha_composite(dn, (CW // 2 - dn.width // 2, topo))
    k = H / CH
    col = col.resize((int(CW * k), H), Image.LANCZOS)
    img = ta.burst(W / 2, H * 0.62, 36, *cor, 0.0)
    img.alpha_composite(col, ((W - col.width) // 2, 0))
    return ep.acabamento(img)


def capa_v2_vertical(numero, titulo, cor=COR_EP2):
    """Vertical 1080x1920 (IG/TikTok): a capa horizontal no meio, sem botão, e o mesmo fundo de raios
    continuando em cima e embaixo (os raios saem do mesmo ponto, então não aparece emenda)."""
    import math
    from PIL import ImageDraw
    VW, VH = 1080, 1920
    k = VW / W
    hz = capa_v2(numero, titulo, cor, botao=False).resize((VW, int(H * k)), Image.LANCZOS)
    y0 = (VH - hz.height) // 2
    cx, cy, n = 500 * k, y0 + 620 * k, 36
    fundo = Image.new("RGBA", (VW, VH), cor[0])
    d = ImageDraw.Draw(fundo)
    for i in range(0, n, 2):
        a0, a1 = 2 * math.pi * i / n, 2 * math.pi * (i + 1) / n
        d.polygon([(cx, cy), (cx + 4000 * math.cos(a0), cy + 4000 * math.sin(a0)),
                   (cx + 4000 * math.cos(a1), cy + 4000 * math.sin(a1))], fill=cor[1])
    fundo = ep.acabamento(fundo)
    fundo.alpha_composite(hz, (0, y0))
    return fundo
