"""Ep. 4: folha com TODOS os personagens como aparecem na festa, para a dona conferir."""
import os

from PIL import Image, ImageDraw, ImageFont

import gibilandia_ep04_cenas as c4
import gibilandia_ep04_episodio as E
import gibilandia_ep01 as ep
import gibilandia_personagens as gp

W, H = 1920, 1080
img = Image.new("RGBA", (W, H), (250, 240, 214, 255))
ImageDraw.Draw(img).text((960, 44), "EP. 4: TODOS OS PERSONAGENS NA FESTA", font=ImageFont.truetype(c4.FB, 46), fill=c4.INK, anchor="mm")
f = ImageFont.truetype(c4.FB, 28)
LINHAS = (
    (("DONA GIBI", E.ficha_dona(olhar=0)("fechada")), ("RICHARD", c4.RICHARD_GALA), ("PRISCILA", c4.PRISCILA), ("ENZO", c4.ENZO),
     ("VALENTINA", c4.VALENTINA), ("TITO", c4.TITO_GALA), ("MARI", c4.MARI_GALA), ("LÉO", c4.LEO_GALA)),
    (("BIA", c4.BIA_GALA), ("LEILA", c4.LEILA_GALA), ("KAIQUE", c4.KAIQUE_GALA), ("PADRE JUCA", c4.PADRE_GALA),
     ("SEU BENÉ", c4.BENE_GALA), ("D. ZULEIDE", c4.ZULEIDE_GALA), ("DRA. CLARA", c4.CLARA_LUVAS), ("FRED (espiando)", gp.FRED)),
)
for li, linha in enumerate(LINHAS):
    chao = 520 + li * 500
    for k, (nome, fch) in enumerate(linha):
        x = 130 + k * 237
        gp.pessoa(img, x, chao, 0.58, dict(fch))
        ImageDraw.Draw(img).text((x, chao + 36), nome, font=f, fill=c4.INK, anchor="mm")
ep.acabamento(img).convert("RGB").save(os.path.join(E.EP, "prints", "00c-todos-os-personagens.png"))
print("ok")
