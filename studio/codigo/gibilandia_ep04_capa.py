"""Ep. 4: capa com outra cor de fundo e outro modelo de placa (pedido da dona, 15/12/2026: o verde com etiqueta rosa
já foi usado nesta semana). Mesmo desenho da capa_v2; só mudam a cor dos raios e a placa do título.

Uso: python3 gibilandia_ep04_capa.py opcoes   -> ep04/capas/opcoes-capa-ep04.png (quatro opções lado a lado)
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

import gibilandia_abertura as ga
import gibilandia_canal as gc
import gibilandia_capa_ep as gce
import gibilandia_ep01 as ep
import gibilandia_selo_opcoes as so
import gibilandia_trailer_anim as ta

W, H = 1920, 1080
TITULO = "A Festa do Convite Misterioso"
CAPAS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "gibilandia", "ep04", "capas")
OPCOES = {
    "A": ("placa_rua", ((150, 120, 220), (184, 160, 240)), "placa de rua, fundo roxo"),
    "B": ("faixa", ((250, 196, 80), (255, 222, 130)), "faixa, fundo dourado"),
    "C": ("postit", ((110, 176, 240), (150, 204, 248)), "post-it, fundo azul"),
    "D": ("jornal", ((244, 130, 110), (252, 170, 150)), "jornal, fundo coral"),
}


MODELO, COR = OPCOES["A"][0], OPCOES["A"][1]  # a capa do Ep. 4 (escolha da dona): placa de rua em fundo roxo
# regra da dona (15/12/2026): a placa é SEMPRE inclinada no mesmo sentido do nome GIBILÂNDIA (sobe para a direita, 4 graus)
def placa_rua_ep(numero, titulo):
    """Placa de rua verde como a do so.placa_rua, com a plaquinha amarela do episódio MAIOR e inclinada para o lado do nome."""
    f, fp = so.gt.F("bebas-neue", 120), so.gt.F("bebas-neue", 86)
    txt, ep_txt = titulo.upper(), f"EPISÓDIO {numero}"
    w, h, alto = int(so._medida(txt, f) + 120), 170, 126  # alto = altura da plaquinha amarela
    im = Image.new("RGBA", (w + 40, h + alto + 54))
    d = ImageDraw.Draw(im)
    ox, oy = 20, alto + 34
    d.rounded_rectangle((ox, oy, ox + w, oy + h), 22, fill=(30, 130, 80), outline=so.INK, width=6)
    d.rounded_rectangle((ox + 12, oy + 12, ox + w - 12, oy + h - 12), 14, outline=(255, 255, 255), width=5)
    d.text((ox + w / 2, oy + h / 2 + 4), txt, font=f, fill=(255, 255, 255), anchor="mm")
    we = so._medida(ep_txt, fp) + 84
    d.rectangle((ox + w / 2 - 7, 10 + alto, ox + w / 2 + 7, oy), fill=(150, 150, 160), outline=so.INK, width=3)
    d.rounded_rectangle((ox + w / 2 - we / 2, 10, ox + w / 2 + we / 2, 10 + alto), 18, fill=(255, 214, 40), outline=so.INK, width=6)
    d.text((ox + w / 2, 10 + alto / 2 + 3), ep_txt, font=fp, fill=so.INK, anchor="mm")
    return so.borda(im.rotate(4, resample=Image.BICUBIC, expand=True), 12)


def selo_ep(modelo, numero=4, titulo=TITULO):
    return placa_rua_ep(numero, titulo) if modelo == "placa_rua" else getattr(so, modelo)(numero, titulo)


def capa(modelo, cor, numero=4, titulo=TITULO, botao=True):
    img = ta.burst(500, 620, 36, *cor, 0.0)
    dn = gce.dona_episodio(1300)
    img.alpha_composite(dn, (450 - dn.width // 2, 70), (0, 0, dn.width, min(dn.height, H - 70)))
    img = ep.acabamento(img)

    def cola(p, cx, cy):
        img.alpha_composite(p, (int(cx - p.width / 2), int(cy - p.height / 2)))
    nome = gc.lettering("GIBILÂNDIA", 158, stroke=15, shadow=15, angle=4)
    nx, ny = 1330, 580
    esq = nx - nome.width / 2
    e = selo_ep(modelo, numero, titulo)
    k = min(1.0, (W - 50 - esq) / e.width, 380 / e.height)
    selo = e.resize((int(e.width * k), int(e.height * k)), Image.LANCZOS)
    cola(selo, esq + selo.width / 2, ny - nome.height / 2 - selo.height / 2 + 128)  # colada no nome: o acento do Â fica em cima da placa (dona, 15/12)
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


def capa_vertical(modelo=None, cor=None, numero=4, titulo=TITULO):
    """Capa em pé (1080x1920) para TikTok e Instagram (dona, 16/12/2026): o texto em cima, a Dona Gibi embaixo,
    fundo completo, sem botão. Mesma placa e mesma cor da horizontal; a placa colada no nome, no mesmo sentido."""
    import gibilandia_capas_verticais as cv
    modelo, cor = modelo or MODELO, cor or COR
    P = cv.Pecas()
    nome = cv.cabe(gc.lettering("GIBILÂNDIA", 158, stroke=15, shadow=15, angle=4), 860)
    y_nome = 640
    e = selo_ep(modelo, numero, titulo)
    k = min(1.0, 1010 / e.width, 330 / e.height)
    selo = e.resize((int(e.width * k), int(e.height * k)), Image.LANCZOS)
    P(selo, cv.W / 2, y_nome - nome.height / 2 - selo.height / 2 + 100)
    cv.nome_e_city(P, nome, ga.city_recortado(84), y_nome, 158)
    return cv.montar(cor, "fechada", P)


def quadro_instagram(modelo=None, cor=None):
    """A capa em pé no meio de um quadro 1920x1080, com a explosão continuando pelos lados: é o 1º segundo
    do vídeo do Instagram/TikTok (o feed corta o meio)."""
    import gibilandia_capas_verticais as cv
    return cv.quadro_horizontal(capa_vertical(modelo, cor), cor or COR)


def opcoes():
    os.makedirs(CAPAS, exist_ok=True)
    folha = Image.new("RGB", (1920, 1160), (30, 30, 36))
    f = ImageFont.truetype(ep.FONT_B, 34)
    for i, (letra, (modelo, cor, nome)) in enumerate(OPCOES.items()):
        c = capa(modelo, cor).convert("RGB")
        c.save(os.path.join(CAPAS, f"opcao-{letra}.png"))
        x, y = (i % 2) * 960, (i // 2) * 580
        folha.paste(c.resize((960, 540)), (x, y + 40))
        ImageDraw.Draw(folha).text((x + 20, y + 20), f"{letra}: {nome}", font=f, fill=(255, 255, 255), anchor="lm")
    folha.save(os.path.join(CAPAS, "opcoes-capa-ep04.png"))
    print("ok")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "vertical":
        capa_vertical().convert("RGB").save(os.path.join(CAPAS, "capa-ep04-vertical.png"))
        quadro_instagram().convert("RGB").save(os.path.join(CAPAS, "capa-ep04-quadro-instagram.png"))
        print("ok vertical")
    else:
        opcoes()
