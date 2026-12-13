"""Capa (thumbnail) do trailer do canal Gibilândia City, com o botão INSCREVA-SE.

Uso: python3 gibilandia_capa_trailer.py saida.png   (gera 1280x720, o tamanho de capa do YouTube)
"""
import sys

from PIL import ImageDraw, ImageFont

import gibilandia_textos as gt

from PIL import Image

import gibilandia_abertura as ga
import gibilandia_canal as gc
import gibilandia_ep01 as ep
import gibilandia_trailer_anim as ta
import gibilandia_selo_opcoes as so

W, H = 1920, 1080


def tarja(texto, size=70, cor=(232, 40, 90), angulo=-3):
    """Etiqueta de quadrinho: caixa colorida com borda branca grossa, contorno preto e sombra; letra branca com contorno preto."""
    f = gt.F("bangers", size)
    tw = f.getlength(texto)
    w, h = int(tw + 90), int(size * 1.55)
    b = 14  # borda branca
    im = Image.new("RGBA", (w + 2 * b + 30, h + 2 * b + 30))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([14, 14, w + 2 * b + 14, h + 2 * b + 14], 30, fill=(20, 20, 30))  # sombra
    d.rounded_rectangle([0, 0, w + 2 * b, h + 2 * b], 30, fill=(255, 255, 255), outline=(20, 20, 30), width=5)
    d.rounded_rectangle([b, b, w + b, h + b], 22, fill=cor, outline=(20, 20, 30), width=5)
    d.text((b + w / 2 + 4, b + h / 2 + 8), texto, font=f, fill=(20, 20, 30), anchor="mm", stroke_width=6, stroke_fill=(20, 20, 30))
    d.text((b + w / 2, b + h / 2 + 4), texto, font=f, fill=(255, 255, 255), anchor="mm", stroke_width=6, stroke_fill=(20, 20, 30))
    return im.rotate(angulo, resample=Image.BICUBIC, expand=True)


def placa(texto):
    """Placa de rua verde, no mesmo modelo do selo da abertura (só a placa, sem a plaquinha amarela)."""
    f = gt.F("bebas-neue", 110)
    w, h = int(so._medida(texto, f) + 110), 160
    im = Image.new("RGBA", (w + 40, h + 40))
    d = ImageDraw.Draw(im)
    ox, oy = 20, 20
    d.rounded_rectangle((ox, oy, ox + w, oy + h), 22, fill=(30, 130, 80), outline=so.INK, width=6)
    d.rounded_rectangle((ox + 12, oy + 12, ox + w - 12, oy + h - 12), 14, outline=(255, 255, 255), width=5)
    d.text((ox + w / 2, oy + h / 2 + 4), texto, font=f, fill=(255, 255, 255), anchor="mm")
    return so.borda(im.rotate(-3, resample=Image.BICUBIC, expand=True), 12)


def capa():
    img = ta.burst(520, 620, 36, (70, 150, 230), (120, 190, 250), 0.0)  # explosão azul: o nome amarelo salta na frente
    # Dona Gibi grande à esquerda, de boca fechada, com o sorrisinho dela (pedido da dona)
    dn = ta.dona_busto("sorriso", 0.84, janela=False)
    img.alpha_composite(dn, (500 - dn.width // 2, H - dn.height + 40))
    img = ep.acabamento(img)

    def cola(peca, cx, cy):
        img.alpha_composite(peca, (int(cx - peca.width / 2), int(cy - peca.height / 2)))

    # nome do canal à direita, como na abertura: GIBILÂNDIA amarelo e o CITY em adesivos recortados
    nome = gc.lettering("GIBILÂNDIA", 168, stroke=15, shadow=15, angle=4)
    cola(nome, 1360, 360)
    # etiqueta rosa "NOVELA EM DESENHO!" em cima do começo do nome (pedido da dona)
    tj = tarja("NOVELA EM DESENHO!", 56, angulo=4)  # girada para o outro lado (pedido da dona)
    cola(tj, 1360 - nome.width / 2 + 60 + tj.width / 2, 360 - nome.height / 2 - tj.height / 2 + 115)
    city = ga.city_recortado(98)  # menor e colado embaixo do fim do nome, como na abertura
    junta = 30  # letras do CITY coladinhas uma na outra
    x = 1600 - sum(p.width - junta for p in city) / 2
    for k, p in enumerate(city):
        cola(p, x + p.width / 2, 470 + (k % 2) * 12)
        x += p.width - junta
    # chamada e botão
    botao = gc.botao_inscrever(92)
    cola(botao, 1370, 720)
    ta.mao_cursor(img, 1700, 810, False)
    return img


def main(saida):
    capa().convert("RGB").resize((1280, 720), Image.LANCZOS).save(saida)
    print("ok", saida)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "capa-trailer.png")
