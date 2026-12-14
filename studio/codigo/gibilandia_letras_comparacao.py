"""Comparação dos 4 estilos de letra (só os textos) nas primeiras cenas do trailer.

Uso: python3 gibilandia_letras_comparacao.py <saida.png>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont  # noqa: E402
import gibilandia_letras as gl  # noqa: E402
import gibilandia_trailer as tr  # noqa: E402
from fonte_local import fonte  # noqa: E402

w, h = 960, 540
folha = Image.new("RGB", (w * 2 + 30, (h + 70) * 4 + 10), (30, 30, 34))
f = ImageFont.truetype(fonte("/usr/share/fonts/opentype/inter/Inter-Black.otf"), 40)
d = ImageDraw.Draw(folha)
for i, est in enumerate(gl.ESTILOS):
    y = 10 + i * (h + 70)
    d.text((w + 15, y + 30), f"{i + 1}. {gl.NOMES_ESTILO[est]}", font=f, fill=(255, 255, 255), anchor="mm")
    for j, q in enumerate((tr.q3_casal, tr.q4_orlando)):
        folha.paste(q(est).convert("RGB").resize((w, h), Image.LANCZOS), (10 + j * (w + 10), y + 60))
folha.save(sys.argv[1])
