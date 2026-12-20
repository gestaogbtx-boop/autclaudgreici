"""Opções de fundo para a capa do Ep. 7 (dona, 18/12/2026: "não ficou legal esse vermelho; branco, cinza e vermelho, ou cortina")."""
import math, os
from PIL import Image, ImageDraw
import gibilandia_ep07_capa as cp  # já troca o selo e a Dona pelo Tito
import gibilandia_ep04_capa as c4
import gibilandia_trailer_anim as ta
import gibilandia_ep07_cenas as c7

W, H = 1920, 1080
OUT = os.path.join(cp.SAIDA, "opcoes")
os.makedirs(OUT, exist_ok=True)
_orig = ta.burst


def raios3(cx, cy, n, c1, c2, giro, cores=((255, 255, 255), (222, 222, 228), (232, 62, 58))):
    img = Image.new("RGBA", (W, H), cores[0])
    d = ImageDraw.Draw(img)
    R = 4000
    for k in range(n):
        a0, a1 = 2 * math.pi * k / n + giro, 2 * math.pi * (k + 1) / n + giro
        d.polygon([(cx, cy), (cx + R * math.cos(a0), cy + R * math.sin(a0)), (cx + R * math.cos(a1), cy + R * math.sin(a1))], fill=cores[k % 3])
    return img


def cortina(cx, cy, n, c1, c2, giro):
    return c7.fundo_palco(placa=False).convert("RGBA").resize((W, H))


opcoes = {
    "1-branco-cinza": lambda *a: _orig(a[0], a[1], a[2], (255, 255, 255), (226, 226, 232), a[5]),
    "2-branco-cinza-vermelho": raios3,
    "3-cortina": cortina,
}
fotos = []
for nome, f in opcoes.items():
    ta.burst = f
    arq = os.path.join(OUT, f"capa-ep07-{nome}.png")
    c4.capa(cp.MODELO, cp.COR, numero=7, titulo=cp.TITULO).convert("RGB").save(arq)
    fotos.append(arq)
S = Image.new("RGB", (1920, 1620), "white")
for i, a in enumerate(fotos):
    S.paste(Image.open(a).resize((960, 540)), ((i % 2) * 960, (i // 2) * 540))
S.paste(Image.open(os.path.join(cp.SAIDA, "capa-ep07-youtube.png")).resize((960, 540)), (960, 540))
S.save(os.path.join(OUT, "opcoes-fundo.jpg"), quality=86)
print("ok")
