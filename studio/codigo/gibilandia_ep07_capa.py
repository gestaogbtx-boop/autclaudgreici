"""Capas do Ep. 7 "Gibizeira nº 1" (dona, 18/12/2026): fundo VERMELHO, com o TITO no lugar da Dona e o LETREIRO
do teatro (TITO SHOW / GIBIZEIRA, 3 estrelas). A placa do título continua a de sempre (etiqueta do Ep. 2).

Uso: python3 gibilandia_ep07_capa.py   -> ep07/capas/ (YouTube, em pé e o quadro do 1º segundo do Instagram/TikTok)
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image  # noqa: E402

import gibilandia_capa_ep as gce  # noqa: E402
import gibilandia_capas_verticais as cv  # noqa: E402
import gibilandia_ep04_capa as c4  # noqa: E402
import gibilandia_ep07_cenas as c7  # noqa: E402
import gibilandia_personagens as gp  # noqa: E402

TITULO = "Gibizeira nº 1"
MODELO, COR = "etiqueta", ((244, 128, 118), (253, 176, 166))  # dona, 18/12: fundo mais claro para o Tito aparecer  # vermelho mais suave (dona, 18/12: "ficou um vermelho muito forte")
SAIDA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "gibilandia", "ep07", "capas")


def letreiro(larg):
    """O letreiro do teatro sozinho (com as lâmpadas acesas), na largura pedida."""
    tela = Image.new("RGBA", (900, 520))
    box = (100, 60, 750, 380)
    c7.placa_teatro(tela, box)
    c7.lampadas(tela, 0.0, box=box)
    fig = tela.crop(tela.getbbox())
    k = larg / fig.width
    return fig.resize((int(larg), int(fig.height * k)), Image.LANCZOS)


def tito(alto):
    """O Tito de corpo inteiro, acenando, com o letreiro em cima da cabeça."""
    tela = Image.new("RGBA", (1600, 2300))
    gp.pessoa(tela, 800, 2250, 2.0, dict(c7.TITO, pose=("tchau", "cintura"), olhar=0, boca="aberta", aceno=10))
    fig = tela.crop(tela.getbbox())
    k = alto * 0.82 / fig.height
    fig = fig.resize((int(fig.width * k), int(fig.height * k)), Image.LANCZOS)
    return fig


def selo_letreiro(modelo=None, numero=7, titulo=TITULO):
    """dona, 18/12: no Ep. 7 o letreiro do teatro vai NO LUGAR da placa rosa, e o número do episódio vira só um
    adesivo pequeno embaixo dele."""
    from PIL import ImageDraw
    import gibilandia_selo_opcoes as so
    let = letreiro(1100)
    f = so.gt.F("bebas-neue", 74)
    txt = f"EPISÓDIO {numero}"
    w = int(so._medida(txt, f) + 70)
    ad = Image.new("RGBA", (w + 20, 120))
    d = ImageDraw.Draw(ad)
    d.rounded_rectangle((10, 10, w + 10, 110), 22, fill=c7.TITO["camisa"], outline=so.INK, width=6)  # dona, 18/12: verde da camisa do Tito
    d.text((10 + w / 2, 62), txt, font=f, fill=so.INK, anchor="mm")
    ad = so.borda(ad.rotate(4, resample=Image.BICUBIC, expand=True), 10)
    # dona, 18/12: a placa virada na mesma direção do nome (subindo para a direita), um pouco mais para a direita,
    # e o adesivo do episódio perto do acento do "Â" de GIBILÂNDIA
    # (2ª vez) maior e mais para a direita, começando em cima do "B"; o adesivo embaixo, na ponta direita
    let = let.rotate(GIRO, resample=Image.BICUBIC, expand=True)
    out = Image.new("RGBA", (let.width + DESLOCA, let.height + ad.height // 2))
    out.alpha_composite(let, (DESLOCA, 0))
    out.alpha_composite(ad, (DESLOCA + int(let.width * AD_X) - ad.width // 2, let.height - ad.height // 2 - 50))
    return out



c4.selo_ep = selo_letreiro

GIRO, DESLOCA, AD_X = 6, 420, 0.8  # (4ª vez) mais para a direita: o adesivo sai de trás do acento do Â


def cortina(tam=(1920, 1080)):
    """dona, 18/12: no lugar dos raios, o fundo do palco com a cortina vermelha (cobre o tamanho pedido, cortando o meio)."""
    # dona, 18/12: sem a bolinha amarela da cortina (a "amarração"), que ficava atrás do braço do Tito
    _peca = c7.peca
    c7.peca = lambda img, f, cor, *a, **k: None if cor == (250, 200, 70) else _peca(img, f, cor, *a, **k)
    try:
        pal = c7.fundo_palco(placa=False).convert("RGBA")
    finally:
        c7.peca = _peca
    k = max(tam[0] / pal.width, tam[1] / pal.height)
    pal = pal.resize((int(pal.width * k + 1), int(pal.height * k + 1)), Image.LANCZOS)
    x0, y0 = (pal.width - tam[0]) // 2, (pal.height - tam[1]) // 2
    return pal.crop((x0, y0, x0 + tam[0], y0 + tam[1]))


import gibilandia_trailer_anim as _ta  # noqa: E402
_ta.burst = lambda *a, **k: cortina()
cv.burst = lambda cx, cy, n, c1, c2, tam=(cv.W, cv.H): cortina(tam)


gce.dona_episodio = lambda alto, *a, **k: tito(alto)
cv.dona_corpo_inteiro = lambda alto: tito(alto * 1.38)

if __name__ == "__main__":
    os.makedirs(SAIDA, exist_ok=True)
    c4.capa(MODELO, COR, numero=7, titulo=TITULO).convert("RGB").save(os.path.join(SAIDA, "capa-ep07-youtube.png"))
    v = c4.capa_vertical(MODELO, COR, numero=7, titulo=TITULO)
    v.convert("RGB").save(os.path.join(SAIDA, "capa-ep07-vertical.png"))
    cv.quadro_horizontal(v, COR).convert("RGB").save(os.path.join(SAIDA, "capa-ep07-quadro-instagram.png"))
    print("ok", SAIDA)
