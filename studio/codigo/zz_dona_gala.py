"""Rascunho: destaque do Instagram (1080x1920) com a Dona Gibi de gala num fundo de festa.
Pescoço corrigido (regra do decote): sem o risco de baixo, pescoço por dentro do vestido."""
import math, random
from PIL import Image, ImageDraw
import gibilandia_ep04_episodio as e4
import gibilandia_ep04_cenas as c4
import gibilandia_ep05_cenas as c5
import gibilandia_personagens as gp

W, H = 1080, 1920
INK = (26, 22, 30)
rng = random.Random(7)
img = Image.new("RGBA", (W, H), (0, 0, 0, 255))
d = ImageDraw.Draw(img)
for y in range(H):  # parede de salão: vinho em cima, roxo embaixo
    t = y / H
    d.line([(0, y), (W, y)], fill=(int(120 - 50 * t), int(24 + 10 * t), int(70 + 50 * t)))
# raios dourados suaves atrás dela
ray = Image.new("RGBA", (W, H), (0, 0, 0, 0))
dr = ImageDraw.Draw(ray)
for k in range(24):
    if k % 2:
        continue
    a0, a1 = k * math.pi / 12, (k + 1) * math.pi / 12
    dr.polygon([(540, 960), (540 + 2200 * math.cos(a0), 960 + 2200 * math.sin(a0)),
                (540 + 2200 * math.cos(a1), 960 + 2200 * math.sin(a1))], fill=(255, 200, 90, 34))
img.alpha_composite(ray)
d = ImageDraw.Draw(img)
# chão de festa
d.rectangle([0, 1640, W, H], fill=(64, 20, 70))
d.line([(0, 1640), (W, 1640)], fill=INK, width=6)
# luzinhas penduradas
for y0, amp in ((150, 90), (330, 70)):
    pts = [(x, y0 + amp * math.sin(math.pi * x / W)) for x in range(-20, W + 21, 20)]
    d.line(pts, fill=INK, width=4)
    for i, (x, y) in enumerate(pts[2::4]):
        c = ((255, 214, 90), (255, 120, 160), (120, 220, 255), (170, 240, 150))[i % 4]
        d.ellipse([x - 17, y + 4, x + 17, y + 44], fill=c, outline=INK, width=3)
# balões nos cantos
for bx, by, c in ((120, 760, (255, 200, 70)), (230, 640, (240, 90, 140)), (960, 740, (255, 200, 70)), (850, 620, (120, 200, 250)),
                  (90, 1180, (240, 90, 140)), (990, 1160, (170, 120, 240))):
    d.line([(bx, by + 86), (bx + rng.randint(-30, 30), by + 420)], fill=INK, width=3)
    d.ellipse([bx - 70, by - 88, bx + 70, by + 88], fill=c, outline=INK, width=5)
    d.ellipse([bx - 40, by - 60, bx - 16, by - 26], fill=(255, 255, 255))
# confete
for _ in range(170):
    x, y = rng.randint(0, W), rng.randint(0, H)
    if 240 < x < 840 and 440 < y < 1920:
        continue
    r = rng.randint(6, 13)
    c = ((255, 214, 90), (255, 120, 160), (120, 220, 255), (170, 240, 150), (255, 255, 255))[rng.randint(0, 4)]
    if rng.random() < 0.5:
        d.ellipse([x - r, y - r, x + r, y + r], fill=c)
    else:
        d.rectangle([x - r, y - r // 2, x + r, y + r // 2], fill=c)

f = dict(e4.ficha_dona(olhar=0)("fechada"))
f["detalhes_tronco"] = [t for t in f["detalhes_tronco"] if t is not c4._perolas]
def decote_v(pele):
    """Decote em V do vestido de gala: pescoço por dentro, sem o risco de baixo, e cobre o decote antigo."""
    def g(im, X, Y, s):
        dd = ImageDraw.Draw(im)
        dd.rectangle([X(-33), Y(-418), X(33), Y(-402)], fill=pele)
        pts = [(X(-36), Y(-403)), (X(0), Y(-344)), (X(36), Y(-403))]
        dd.polygon(pts, fill=pele)
        dd.line(pts, fill=INK, width=max(2, int(round(5 * s))), joint="curve")
    return g


f["detalhes_frente"] = list(f.get("detalhes_frente", [])) + [decote_v(f["pele"]), c4._perolas]
S, CHAO = 1.75, 1901
sombra = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ImageDraw.Draw(sombra).ellipse([290, CHAO - 30, 790, CHAO + 19], fill=(0, 0, 0, 90))
img.alpha_composite(sombra)
gp.pessoa(img, 540, CHAO, S, f)
out = "/studio/gibilandia/destaques/destaque-dona-de-gala.png"
img.convert("RGB").save(out)
# prévia: o círculo como aparece no perfil, e o detalhe do pescoço
c = img.crop((0, 420, 1080, 1500)).convert("RGB")
m = Image.new("L", (1080, 1080), 0)
ImageDraw.Draw(m).ellipse([0, 0, 1079, 1079], fill=255)
p = Image.new("RGB", (1080, 1080), (255, 255, 255)); p.paste(c, (0, 0), m)
p.resize((540, 540)).save("/studio/gibilandia/destaques/zz-previa-circulo-dona-de-gala.png")
img.crop((340, 1080, 740, 1380)).convert("RGB").resize((800, 600)).save("/studio/gibilandia/destaques/zz-pescoco.png")
