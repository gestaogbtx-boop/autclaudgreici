"""Capas de destaques do Instagram (1080x1920), no mesmo estilo das capas de playlist.

Cada destaque usa o fundo, as cores e os personagens da playlist dele, sem o nome
(o Instagram mostra o nome embaixo do círculo). O desenho fica no meio, dentro do círculo.

Uso: python3 gibilandia_destaques.py pasta_saida
"""
import os
import sys

from PIL import Image, ImageDraw

import gibilandia_capas_playlists as cp

# onde fica o desenho em cada capa de playlist (centro x, centro y, lado do quadrado), em 1920x1080
RECORTE = {
    "misterios-da-gibilandia": (480, 500, 1040),
    "moradores": (470, 600, 1000),
    "fofocas": (500, 500, 1040),
    "gibizeira": (620, 560, 900),
    "misterios": (480, 560, 900),
    "amores": (500, 560, 950),
    "confusoes": (550, 560, 950),
    "novos-moradores": (580, 600, 1000),
    "sussurros": (500, 520, 780),
}


def destaque(nome, fn):
    titulo = cp.titulo
    cp.titulo = lambda *a, **k: None  # sem o nome: só o desenho
    try:
        img = fn().convert("RGB")
    finally:
        cp.titulo = titulo
    cx, cy, lado = RECORTE[nome]
    y0 = max(0, min(cy - lado // 2, img.height - lado))
    quadro = img.crop((cx - lado // 2, y0, cx + lado // 2, y0 + lado)).resize((1080, 1080), Image.LANCZOS)
    tela = Image.new("RGB", (1080, 1920))
    # em cima e embaixo, o fundo continua (a primeira e a última linha esticadas)
    tela.paste(quadro.crop((0, 0, 1080, 1)).resize((1080, 420)), (0, 0))
    tela.paste(quadro.crop((0, 1079, 1080, 1080)).resize((1080, 420)), (0, 1500))
    tela.paste(quadro, (0, 420))
    return tela


def folha(capas):
    """Prévia: cada destaque no círculo, como aparece no perfil."""
    d = 300
    f = Image.new("RGB", (len(capas) * (d + 40) + 40, d + 80), (255, 255, 255))
    for i, im in enumerate(capas):
        c = im.crop((0, 420, 1080, 1500)).resize((d, d), Image.LANCZOS)
        m = Image.new("L", (d, d), 0)
        ImageDraw.Draw(m).ellipse([0, 0, d - 1, d - 1], fill=255)
        x = 40 + i * (d + 40)
        ImageDraw.Draw(f).ellipse([x - 6, 34, x + d + 6, 46 + d], outline=(200, 200, 200), width=3)
        f.paste(c, (x, 40), m)
    return f


def main(pasta):
    os.makedirs(pasta, exist_ok=True)
    capas = []
    for nome, fn in cp.CAPAS:
        im = destaque(nome, fn)
        im.save(os.path.join(pasta, f"destaque-{nome}.png"))
        capas.append(im)
        print(nome)
    folha(capas).save(os.path.join(pasta, "destaques-folha.png"))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
