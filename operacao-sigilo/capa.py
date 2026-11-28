#!/usr/bin/env python3
"""Capa vertical 1080x1920 – 'Brasil sob ataque' (identidade Operação Sigilo). Uso: python3 capa.py"""
import math, os, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, K = 1080, 1920, 2                       # K = supersampling
OUT = os.path.dirname(os.path.abspath(__file__))
BLACK, RED, BLUE, BLUE2, CREAM, WHITE, CARD = (10, 10, 10), (229, 19, 24), (50, 80, 220), (105, 135, 240), (232, 226, 214), (255, 255, 255), (14, 17, 28)
FB = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
FM = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
def font(s): return ImageFont.truetype(FB, int(s * K))
def mono(s): return ImageFont.truetype(FM, int(s * K))
def P(*a): return [v * K for v in a]

img = Image.new("RGBA", (W * K, H * K), BLACK + (255,))
# --- fundo: brilho azul no alto, vermelho embaixo (como o final padrão)
def glow(box, col, a, blur):
    l = Image.new("L", img.size, 0); ImageDraw.Draw(l).ellipse(P(*box), fill=a); l = l.filter(ImageFilter.GaussianBlur(blur * K))
    img.alpha_composite(Image.composite(Image.new("RGBA", img.size, col + (255,)), Image.new("RGBA", img.size, (0, 0, 0, 0)), l))
glow((-200, 150, 900, 900), (26, 40, 110), 150, 170)
glow((-250, 1350, 1330, 2300), (170, 12, 22), 200, 190)
d = ImageDraw.Draw(img)
# listras diagonais discretas (textura da marca)
st = Image.new("RGBA", img.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
for x in range(-H, W, 90): sd.polygon([(x * K, 0), ((x + 30) * K, 0), ((x + 30 + H) * K, H * K), ((x + H) * K, H * K)], fill=(229, 19, 24, 14))
img.alpha_composite(st); d = ImageDraw.Draw(img)

M = 100  # margem segura
# --- topo: logo + nome
def logo(cx, cy, r):
    d.ellipse(P(cx - r, cy - r, cx + r, cy + r), fill=CARD, outline=RED, width=int(r * .14 * K))
    d.ellipse(P(cx - r * .22, cy - r * .5, cx + r * .22, cy - r * .06), fill=WHITE)
    d.polygon(P(cx - r * .3, cy + r * .6, cx - r * .14, cy - r * .02, cx + r * .14, cy - r * .02, cx + r * .3, cy + r * .6), fill=WHITE)
logo(M + 34, 190, 34)
d.text(P(M + 90, 190), "OPERAÇÃO SIGILO", font=mono(34), fill=CREAM + (255,), anchor="lm")
d.text(P(W - M, 190), "DOSSIÊ • NOV/2026", font=mono(30), fill=BLUE2 + (255,), anchor="rm")

# --- título
def fit(text, size, maxw):
    while font(size).getlength(text) / K > maxw: size -= 2
    return size
s1 = fit("5 ATAQUES", 250, W - 2 * M)
d.text(P(W / 2 + 6, 440 + 6), "5 ATAQUES", font=font(s1), fill=(0, 0, 0, 160), anchor="mm")
d.text(P(W / 2, 440), "5 ATAQUES", font=font(s1), fill=WHITE, anchor="mm")
s2 = fit("HACKERS EM 30 DIAS", 84, W - 2 * M - 60)
tw = font(s2).getlength("HACKERS EM 30 DIAS") / K
d.rounded_rectangle(P(W / 2 - tw / 2 - 34, 585, W / 2 + tw / 2 + 34, 700), radius=24 * K, fill=RED)
d.text(P(W / 2, 643), "HACKERS EM 30 DIAS", font=font(s2), fill=WHITE, anchor="mm")

# --- mapa do Brasil com os 5 alvos
BR = [(-60.0, 5.2), (-51.6, 4.2), (-50.0, 1.8), (-50.7, 0.0), (-48.0, -1.0), (-44.5, -2.3), (-40.0, -2.9), (-37.0, -4.9), (-34.9, -6.5), (-35.2, -9.0), (-37.0, -11.0), (-38.8, -13.0), (-39.2, -17.7), (-40.0, -20.0), (-41.0, -22.0), (-44.0, -23.0), (-48.0, -26.0), (-48.7, -28.5), (-50.5, -30.5), (-53.4, -33.7), (-57.6, -30.2), (-55.5, -28.0), (-54.5, -26.0), (-57.8, -22.0), (-58.2, -20.1), (-57.9, -17.5), (-60.2, -16.3), (-60.0, -13.5), (-65.4, -10.0), (-68.6, -11.2), (-72.5, -9.5), (-73.5, -7.5), (-70.0, -4.2), (-69.9, -1.0), (-67.0, 2.0), (-65.0, 1.5), (-63.8, 4.0)]
kk = 20; mx, my = W / 2, 1160
def ll(lo, la): return (mx + (lo + 54) * kk, my - (la + 14) * kk)
pts = [ll(*p) for p in BR]
# sombra/brilho do mapa
sh = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).polygon([(x * K, y * K) for x, y in pts], fill=(50, 80, 220, 120)); sh = sh.filter(ImageFilter.GaussianBlur(26 * K)); img.alpha_composite(sh); d = ImageDraw.Draw(img)
d.polygon([(x * K, y * K) for x, y in pts], fill=(18, 42, 140, 255))
d.line([(x * K, y * K) for x, y in pts + [pts[0]]], fill=BLUE2 + (255,), width=4 * K, joint="curve")
# pontilhado dentro do país
mask = Image.new("L", img.size, 0); ImageDraw.Draw(mask).polygon([(x * K, y * K) for x, y in pts], fill=255)
dots = Image.new("RGBA", img.size, (0, 0, 0, 0)); dd = ImageDraw.Draw(dots)
for gx in range(120, 980, 30):
    for gy in range(560 + 380, 1560, 30): pass
for gx in range(100, 1000, 28):
    for gy in range(600, 1560, 28): dd.ellipse(P(gx - 2.5, gy - 2.5, gx + 2.5, gy + 2.5), fill=BLUE2 + (120,))
dots.putalpha(Image.composite(dots.getchannel("A"), Image.new("L", img.size, 0), mask)); img.alpha_composite(dots); d = ImageDraw.Draw(img)

pins = [("TESOURO", (-47.9, -15.8), "L", (108, 900)), ("CAIXA VIDA", (-49.4, -17.6), "L", (108, 1080)), ("INEP", (-46.2, -14.2), "R", (None, 870)),
        ("PETROBRAS", (-43.2, -22.9), "R", (None, 1240)), ("PORTO DE SANTOS", (-46.3, -24.0), "R", (None, 1440))]
glw = Image.new("RGBA", img.size, (0, 0, 0, 0)); gd = ImageDraw.Draw(glw)
for lab, (lo, la), side, _ in pins:
    x, y = ll(lo, la); gd.ellipse(P(x - 46, y - 46, x + 46, y + 46), fill=(229, 19, 24, 190))
img.alpha_composite(glw.filter(ImageFilter.GaussianBlur(20 * K))); d = ImageDraw.Draw(img)
for lab, (lo, la), side, (lx, ly) in pins:
    x, y = ll(lo, la)
    f = mono(30); tw = f.getlength(lab) / K; bw = tw + 44
    bx = lx if side == "L" else W - M + 20 - bw
    d.line(P(x, y, bx + (bw if side == "L" else 0), ly), fill=RED + (255,), width=3 * K)
    d.rounded_rectangle(P(bx, ly - 28, bx + bw, ly + 28), radius=12 * K, fill=CARD + (255,), outline=RED, width=3 * K)
    d.text(P(bx + bw / 2, ly), lab, font=f, fill=CREAM + (255,), anchor="mm")
    d.ellipse(P(x - 24, y - 24, x + 24, y + 24), outline=RED, width=5 * K); d.ellipse(P(x - 11, y - 11, x + 11, y + 11), fill=RED, outline=WHITE, width=3 * K)

# --- carimbo CONFIDENCIAL + rodapé
stp = Image.new("RGBA", img.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(stp)
sd.rounded_rectangle(P(W / 2 - 380, 1655 - 62, W / 2 + 380, 1655 + 62), radius=14 * K, fill=RED + (245,), outline=WHITE, width=7 * K)
sd.text(P(W / 2, 1655), "CONFIDENCIAL", font=font(80), fill=WHITE, anchor="mm")
stp = stp.rotate(-5, resample=Image.BICUBIC, center=(W / 2 * K, 1655 * K)); img.alpha_composite(stp); d = ImageDraw.Draw(img)
d.text(P(W / 2, 1768), "TESOURO • CAIXA • PETROBRAS • INEP • PORTO", font=mono(26), fill=CREAM + (200,), anchor="mm")

# --- granulado leve
rng = np.random.default_rng(7); n = (rng.random((H, W)) * 255).astype(np.uint8)
g = Image.fromarray(n, "L").resize(img.size, Image.NEAREST); gl = Image.new("RGBA", img.size, (255, 255, 255, 0)); gl.putalpha(g.point(lambda v: 14 if v > 228 else 0)); img.alpha_composite(gl)

out = img.convert("RGB").resize((W, H), Image.LANCZOS)
out.save(os.path.join(OUT, "capa-vertical-1080x1920.png"), optimize=True)
out.resize((720, 1280), Image.LANCZOS).save(os.path.join(OUT, "capa-vertical-720x1280.png"), optimize=True)
print("ok")
