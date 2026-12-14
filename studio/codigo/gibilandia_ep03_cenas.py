"""Ep. 3, O Churrasco de Boas-Vindas: cenário do quintal da casa 12 e prints de aprovação.
As cenas são desenhadas antes; boca e tempo entram depois, quando o áudio for aprovado."""
import math
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont  # noqa: E402
import gibilandia_personagens as gp  # noqa: E402
import gibilandia_ep01 as ep  # noqa: E402
from gibilandia_personagens import peca, INK  # noqa: E402

W, H = 1920, 1080
CHAO = 1010
PRINTS = os.path.join(os.path.dirname(__file__), "..", "gibilandia", "ep03", "prints")
FB = ep.FONT_B


def fumaca(img, x, y, s=1.0, n=4):
    for k in range(n):
        r = (40 + k * 16) * s
        cx, cy = x + math.sin(k * 1.3) * 30 * s, y - k * 70 * s
        peca(img, lambda d, cx=cx, cy=cy, r=r: d.ellipse([cx - r, cy - r * 0.8, cx + r, cy + r * 0.8], fill=255), (226, 226, 232), ow=4)


def churrasqueira(img, x, base=CHAO - 60):
    """Churrasqueira de tijolinho com grelha, linguiça e carvão (que quase não pega)."""
    peca(img, lambda d: d.rectangle([x - 150, base - 330, x + 150, base], fill=255), (190, 90, 60), ow=7)
    d = ImageDraw.Draw(img)
    for i, y in enumerate(range(base - 330, base, 34)):
        d.line([(x - 150, y), (x + 150, y)], fill=(150, 66, 44), width=4)
        for bx in range(x - 150 + (i % 2) * 30, x + 150, 60):
            d.line([(bx, y), (bx, y + 34)], fill=(150, 66, 44), width=4)
    peca(img, lambda d: d.rectangle([x - 110, base - 300, x + 110, base - 170], fill=255), (50, 40, 40), ow=5)
    d = ImageDraw.Draw(img)
    for k in range(-90, 100, 36):
        d.ellipse([x + k - 14, base - 200, x + k + 14, base - 176], fill=(80, 60, 55))
    d.ellipse([x - 20, base - 200, x + 6, base - 180], fill=(240, 110, 40))
    for k in range(-100, 110, 22):
        d.line([(x + k, base - 250), (x + k, base - 236)], fill=(160, 160, 170), width=4)
    d.line([(x - 110, base - 243), (x + 110, base - 243)], fill=(160, 160, 170), width=5)
    for k in (-60, 0, 60):
        peca(img, lambda m, k=k: m.rounded_rectangle([x + k - 26, base - 262, x + k + 26, base - 238], 12, fill=255), (170, 70, 60), ow=4)
    # chaminé
    peca(img, lambda d: d.polygon([(x - 150, base - 330), (x + 150, base - 330), (x + 60, base - 430), (x - 60, base - 430)], fill=255), (190, 90, 60), ow=7)
    peca(img, lambda d: d.rectangle([x - 50, base - 560, x + 50, base - 430], fill=255), (190, 90, 60), ow=7)
    fumaca(img, x + 10, base - 620, 1.0)


def mesa(img, x0, x1, topo=CHAO - 250):
    """Mesa comprida com toalha xadrez vermelha, farofa, vinagrete, refri e pratinhos."""
    for x in (x0 + 40, x1 - 60):
        peca(img, lambda d, x=x: d.rectangle([x, topo, x + 22, CHAO - 50], fill=255), (130, 90, 60), ow=5)
    peca(img, lambda d: d.polygon([(x0, topo), (x1, topo), (x1 + 20, topo + 110), (x0 - 20, topo + 110)], fill=255), (250, 250, 250), ow=6)
    d = ImageDraw.Draw(img)
    for x in range(x0, x1, 40):
        d.rectangle([x, topo + 4, x + 20, topo + 106], fill=(230, 70, 70))
    for y in range(topo + 10, topo + 106, 40):
        d.rectangle([x0 - 10, y, x1 + 10, y + 18], fill=(230, 70, 70))
    d.line([(x0 - 20, topo + 110), (x1 + 20, topo + 110)], fill=INK, width=6)
    # comidas
    xs = x0 + 80
    peca(img, lambda m: m.chord([xs - 60, topo - 50, xs + 60, topo + 30], 180, 360, fill=255), (240, 210, 130), ow=5)  # farofa
    ImageDraw.Draw(img).text((xs, topo - 70), "FAROFA", font=ImageFont.truetype(FB, 20), fill=INK, anchor="mm")
    xv = xs + 190
    peca(img, lambda m: m.ellipse([xv - 55, topo - 30, xv + 55, topo + 6], fill=255), (250, 250, 250), ow=5)
    d = ImageDraw.Draw(img)
    for k in range(-40, 45, 16):
        d.ellipse([xv + k - 6, topo - 22 + (k % 3) * 3, xv + k + 6, topo - 10 + (k % 3) * 3], fill=(220, 60, 50) if k % 32 else (70, 160, 70))
    xr = xv + 160
    peca(img, lambda m: m.rounded_rectangle([xr - 22, topo - 150, xr + 22, topo], 10, fill=255), (60, 40, 30), ow=5)
    peca(img, lambda m: m.rectangle([xr - 22, topo - 100, xr + 22, topo - 60], fill=255), (220, 40, 40), ow=3)
    for k in range(4):
        xp = xr + 110 + k * 120
        if xp > x1 - 60:
            break
        peca(img, lambda m, xp=xp: m.ellipse([xp - 44, topo - 18, xp + 44, topo + 8], fill=255), (250, 250, 250), ow=4)


def bandeirinhas(img, x0, x1, y, cores=((240, 80, 160), (255, 214, 60), (90, 170, 230), (110, 200, 120), (250, 130, 60))):
    d = ImageDraw.Draw(img)
    pts = [(x, y + 60 * math.sin(math.pi * (x - x0) / (x1 - x0))) for x in range(x0, x1 + 1, 20)]
    d.line(pts, fill=INK, width=4)
    for i, x in enumerate(range(x0 + 30, x1 - 20, 70)):
        yy = y + 60 * math.sin(math.pi * (x - x0) / (x1 - x0))
        peca(img, lambda m, x=x, yy=yy: m.polygon([(x - 24, yy), (x + 24, yy), (x + 24, yy + 50), (x, yy + 34), (x - 24, yy + 50)], fill=255), cores[i % len(cores)], ow=4)


def portao(img, x, aberto=0.0):
    """Portão de ferro verde para a rua (aberto de 0 a 1)."""
    larg = 300
    peca(img, lambda d: d.rectangle([x - 20, 330, x + 20, CHAO], fill=255), (200, 196, 186), ow=6)
    peca(img, lambda d: d.rectangle([x + larg - 20 + 40, 330, x + larg + 60, CHAO], fill=255), (200, 196, 186), ow=6)
    w = larg * (1 - 0.8 * aberto)
    peca(img, lambda d: d.rectangle([x + 20, 400, x + 20 + w, CHAO - 10], fill=255), (60, 140, 110), ow=6)
    d = ImageDraw.Draw(img)
    n = max(2, int(w / 36))
    for k in range(1, n):
        xx = x + 20 + k * w / n
        d.line([(xx, 400), (xx, CHAO - 10)], fill=INK, width=5)
    d.line([(x + 20, 520), (x + 20 + w, 520)], fill=INK, width=6)


def fundo_quintal(portao_aberto=0.0):
    img = Image.new("RGBA", (W, H))
    ep.ceu(img)
    for cx, cy, s in ((380, 130, 0.8), (1300, 90, 0.6)):
        ep.nuvem(img, cx, cy, s)
    d = ImageDraw.Draw(img)
    # casas do outro lado do muro (a janela da Dona lá atrás, à direita)
    ep.predio(d, 980, 360, (250, 214, 160), topo=170)
    ep.predio(d, 1380, 300, (180, 210, 240), topo=120)
    # muro
    peca(img, lambda m: m.rectangle([-10, 470, W + 10, CHAO], fill=255), (236, 220, 196), ow=7)
    d = ImageDraw.Draw(img)
    for y in range(500, CHAO, 70):
        d.line([(0, y), (W, y)], fill=(222, 204, 178), width=3)
    peca(img, lambda m: m.rectangle([-10, 450, W + 10, 484], fill=255), (250, 246, 236), ow=6)
    # chão de cimentado com grama nas bordas
    peca(img, lambda m: m.rectangle([-10, CHAO - 40, W + 10, H + 10], fill=255), (200, 196, 188), ow=6)
    d = ImageDraw.Draw(img)
    for x in range(-100, W, 200):
        d.line([(x, H), (x + 120, CHAO - 40)], fill=(184, 180, 172), width=4)
    for x in range(0, W, 26):
        d.polygon([(x, CHAO - 38), (x + 8, CHAO - 66 - (x % 3) * 6), (x + 16, CHAO - 38)], fill=(90, 170, 80))
    bandeirinhas(img, -20, 1500, 300)
    churrasqueira(img, 260)
    mesa(img, 720, 1360)
    portao(img, 1560, portao_aberto)
    return img


if __name__ == "__main__":
    os.makedirs(PRINTS, exist_ok=True)
    fundo_quintal().convert("RGB").save(os.path.join(PRINTS, "01-quintal-vazio.png"))
    img = fundo_quintal()
    gp.pessoa(img, 520, CHAO, 0.8, dict(gp.LEO_BRASA, pose=("baixo", "baixo")))
    gp.pessoa(img, 860, CHAO, 0.8, dict(gp.BIA))
    for x, f in ((1180, gp.ZULEIDE), (1420, gp.BENE), (1760, gp.RICHARD)):
        gp.pessoa(img, x, CHAO, 0.8, dict(f))
    ep.acabamento(img).convert("RGB").save(os.path.join(PRINTS, "02-quintal-com-gente.png"))
