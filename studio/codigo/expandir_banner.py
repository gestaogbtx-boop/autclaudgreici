import sys
from PIL import Image, ImageOps, ImageDraw
src, out = sys.argv[1], sys.argv[2]
o = Image.open(src).convert("RGB")           # 1360x768
S = 1.35
W, H = 2560, 1440
m = o.resize((round(o.width * S), round(o.height * S)), Image.LANCZOS)
ox, oy = 236, 268
c = Image.new("RGB", (W, H))
# céu: azulejo de um pedaço limpo de céu
import numpy as np
from PIL import ImageFilter
ceu = np.array(o.crop((650, 150, 840, 225))).reshape(-1, 3)
c = Image.new("RGB", (W, H), tuple(int(v) for v in np.median(ceu, axis=0)))
# retícula bem leve, como no céu original
d0 = ImageDraw.Draw(c)
cor = tuple(max(0, int(v) - 10) for v in np.median(ceu, axis=0))
for y in range(0, H, 10):
    for x in range((y // 10) % 2 * 5, W, 10):
        d0.point((x, y), fill=cor)
def strip(x0, x1, y0):
    return o.crop((x0, y0, x1, o.height)).resize((round((x1 - x0) * S), round((o.height - y0) * S)), Image.LANCZOS)
# lado esquerdo: prédio amarelo e rua espelhados
L = ImageOps.mirror(strip(0, 190, 260))
x = ox
while x > 0:
    x -= L.width
    c.paste(L, (x, oy + round(260 * S)))
# lado direito: prédio lilás espelhado
R = ImageOps.mirror(strip(1180, 1360, 410))
x = ox + m.width
while x < W:
    c.paste(R, (x, oy + round(410 * S)))
    x += R.width
# rua para baixo: repete o asfalto escuro
road = o.crop((0, 700, o.width, 712)).resize((W, round(12 * S)))
y = oy + m.height
while y < H:
    c.paste(road, (0, y))
    y += road.height
# só a borda de cima (céu) é esfumada; laterais e rua ficam retas, porque continuam iguais
mask = Image.new("L", m.size, 255)
dm = ImageDraw.Draw(mask)
for y in range(60):
    dm.line([(0, y), (m.width, y)], fill=int(255 * y / 60))
# céu das laterais acima dos prédios: esfuma as bordas esquerda/direita só na parte do céu
ceu_ate = round(400 * S)
for x in range(60):
    a = int(255 * x / 60)
    dm.line([(x, 0), (x, ceu_ate)], fill=a)
    dm.line([(m.width - 1 - x, 0), (m.width - 1 - x, ceu_ate)], fill=a)
c.paste(m, (ox, oy), mask)
c.save(out)
p = c.copy()
ImageDraw.Draw(p).rectangle((507, 508, 2053, 931), outline=(255, 0, 0), width=6)
p.resize((1280, 720)).save(out.replace(".png", "-area.png"))
