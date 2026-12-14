"""Folha dos moradores novos do ep. 3 (para a dona aprovar o visual)."""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont
import gibilandia_personagens as gp
import gibilandia_ep01 as ep
W, H = 1920, 1080
CH = 880
img = Image.new("RGBA", (W, H), (236, 244, 250))
d = ImageDraw.Draw(img)
d.rectangle([0, CH, W, H], fill=(214, 210, 200))
d.line([(0, CH), (W, CH)], fill=ep.INK, width=5)
fichas = ((175, gp.ZULEIDE, "DONA ZULEIDE", "50 anos de casada"), (470, gp.BENE, "SEU BENÉ", "trouxe a cadeira DELE"),
          (780, gp.KAIQUE, "KAIQUE", "\"o churras tá brabo\""), (1090, gp.LEILA, "LEILA", "cabeleireira do zap"),
          (1390, gp.PADRE, "PADRE JUCA", "sabe tudo, não conta"), (1720, gp.RICHARD, "RICHARD", "roupão de seda + Bijou"))
for x, f, _, _ in fichas:
    gp.pessoa(img, x, CH, 0.78, dict(f))
img = ep.acabamento(img)
fo = ImageFont.truetype(ep.FONT_B, 34)
fs = ImageFont.truetype(ep.FONT_B, 22)
d = ImageDraw.Draw(img)
for x, _, n, t in fichas:
    d.text((x, CH + 60), n, font=fo, fill=ep.INK, anchor="mm")
    d.text((x, CH + 105), t, font=fs, fill=(80, 80, 90), anchor="mm")
img.convert("RGB").save(sys.argv[1])
