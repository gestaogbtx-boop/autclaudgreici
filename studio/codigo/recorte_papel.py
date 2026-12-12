"""Cena do rapaz e do gato em recorte de papel, desenhada e animada só por código.

Uso: ESTILO=<papel|pixel|quadrinhos|cartaz|anime> python3 recorte_papel.py <pasta_de_saida>
Gera quadros PNG a 12 fps (5 s) em 1080x1920. O ffmpeg junta depois.
"""
import math
import sys
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops

W, H = 1080, 1920
FPS, SECS = 12, 5
rng = np.random.default_rng(3)
STYLE = os.environ.get("ESTILO", "papel")
PAPER = STYLE == "papel"
OUTLINE = {"quadrinhos": (9, (16, 16, 16)), "anime": (3, (70, 40, 35))}.get(STYLE)

# Textura de papel: grão fino + fibras
def paper_tex(w, h, strength=0.07):
    g = rng.normal(1.0, strength * 0.5, (h // 2, w // 2)).astype(np.float32)
    g = np.array(Image.fromarray(((g - 0.8) * 640).clip(0, 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)
                 .filter(ImageFilter.GaussianBlur(0.8)), np.float32) / 640 + 0.8
    fib = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(fib)
    for _ in range(w * h // 9000):
        x, y = rng.uniform(0, w), rng.uniform(0, h)
        a = rng.uniform(0, math.pi)
        L = rng.uniform(8, 30)
        d.line([(x, y), (x + L * math.cos(a), y + L * math.sin(a))], fill=int(rng.uniform(20, 60)), width=1)
    fib = np.array(fib.filter(ImageFilter.GaussianBlur(0.6)), np.float32) / 255
    return g - fib * strength

TEX = paper_tex(W, H)

def colored(mask, color, ox=0, oy=0):
    """Papel colorido com textura, recortado pela máscara, com borda de corte mais clara."""
    w, h = mask.size
    t = TEX[oy:oy + h, ox:ox + w]
    if t.shape != (h, w) or not PAPER:
        t = np.ones((h, w), np.float32)
    rgb = np.empty((h, w, 3), np.float32)
    for i in range(3):
        rgb[..., i] = color[i] * t
    # borda de corte: faixa fina mais clara na beirada
    inner = mask.filter(ImageFilter.MinFilter(5))
    edge = np.array(ImageChops.subtract(mask, inner), np.float32)[..., None] / 255
    if PAPER:
        rgb = rgb * (1 - edge * 0.35) + 255 * edge * 0.35
    img = Image.fromarray(rgb.clip(0, 255).astype(np.uint8), "RGB").convert("RGBA")
    img.putalpha(mask)
    return img

def rough(mask):
    """Deixa o contorno levemente irregular, como papel cortado à mão."""
    if not PAPER:
        return mask.filter(ImageFilter.GaussianBlur(0.7))
    m = mask.filter(ImageFilter.GaussianBlur(1.6))
    return m.point(lambda v: 255 if v > 118 else 0).filter(ImageFilter.GaussianBlur(0.7))

def piece(base, draw_fn, color, shadow=(6, 10, 9, 0.38), ox=0, oy=0):
    mask = Image.new("L", base.size, 0)
    draw_fn(ImageDraw.Draw(mask))
    mask = rough(mask)
    if not PAPER:
        if OUTLINE and shadow:
            wpx, col = OUTLINE
            ol = Image.new("RGBA", base.size, (*col, 0))
            ol.putalpha(mask.filter(ImageFilter.MaxFilter(2 * wpx + 1)))
            base.alpha_composite(ol)
        base.alpha_composite(colored(mask, color, ox, oy))
        return
    if shadow:
        dx, dy, blur, op = shadow
        sh = Image.new("RGBA", base.size, (40, 30, 20, 0))
        a = mask.filter(ImageFilter.GaussianBlur(blur)).point(lambda v: int(v * op))
        sh.putalpha(a)
        base.alpha_composite(sh, (dx, dy))
    base.alpha_composite(colored(mask, color, ox, oy))

def thick(d, pts, w):
    d.line(pts, fill=255, width=w, joint="curve")
    for x, y in (pts[0], pts[-1]):
        d.ellipse([x - w / 2, y - w / 2, x + w / 2, y + w / 2], fill=255)

# ---------- cenário fixo ----------
def sky():
    img = Image.new("RGBA", (W, H))
    top, bot = np.array([118, 182, 232]), np.array([176, 218, 244])
    y = np.linspace(0, 1, H)[:, None, None]
    g = (top * (1 - y) + bot * y) * TEX[..., None]
    img = Image.fromarray(np.broadcast_to(g, (H, W, 3)).clip(0, 255).astype(np.uint8)).convert("RGBA")
    if STYLE == "anime":
        blot = rng.normal(0, 1, (24, 14)).astype(np.float32)
        blot = np.array(Image.fromarray(((blot + 3) * 40).clip(0, 255).astype(np.uint8)).resize((W, H), Image.BICUBIC), np.float32) / 255 - 0.5
        a = np.array(img, np.float32)
        a[..., :3] += blot[..., None] * np.array([30, 26, 14])
        return Image.fromarray(a.clip(0, 255).astype(np.uint8))
    if not PAPER:
        return img
    # faixas de papel no céu (camadas)
    for i, (yy, c) in enumerate([(380, (132, 192, 236)), (760, (148, 202, 240)), (1080, (164, 212, 243))]):
        piece(img, lambda d, yy=yy: d.pieslice([-400, yy, W + 400, yy + 900], 180, 360, fill=255), c, shadow=(0, -6, 10, 0.18))
    return img

def hills_back():
    img = Image.new("RGBA", (W, H))
    piece(img, lambda d: d.ellipse([-500, 1180, 1650, 2600], fill=255), (112, 176, 92))
    # árvores
    for x, y, s in [(120, 1150, 1.0), (215, 1215, 0.7), (930, 1225, 0.85), (850, 1290, 0.55)]:
        piece(img, lambda d, x=x, y=y, s=s: d.rectangle([x - 12 * s, y, x + 12 * s, y + 120 * s], fill=255), (122, 84, 52))
        piece(img, lambda d, x=x, y=y, s=s: d.ellipse([x - 62 * s, y - 120 * s, x + 62 * s, y + 40 * s], fill=255), (60, 138, 70))
    return img

def hills_front():
    img = Image.new("RGBA", (W, H))
    piece(img, lambda d: d.ellipse([-700, 1360, 1800, 3000], fill=255), (88, 160, 76), shadow=(0, -8, 12, 0.3))
    # flores e tufos
    for x, y in [(90, 1560), (690, 1500), (160, 1800), (980, 1600)]:
        piece(img, lambda d, x=x, y=y: d.polygon([(x - 30, y + 20), (x - 10, y - 25), (x, y + 10), (x + 12, y - 30), (x + 30, y + 20)], fill=255), (56, 128, 58), shadow=(3, 5, 4, 0.3))
    piece(img, lambda d: d.ellipse([60, 1470, 100, 1510], fill=255), (246, 205, 72), shadow=(3, 5, 4, 0.3))
    # arbustos da frente
    for cx, cy, r in [(60, 1900, 170), (220, 1940, 120), (1010, 1910, 160), (860, 1960, 110)]:
        piece(img, lambda d, cx=cx, cy=cy, r=r: d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=255), (52, 122, 60))
    return img

# ---------- peças que se mexem ----------
def sprite(size, parts):
    img = Image.new("RGBA", size)
    for fn, col, sh in parts:
        piece(img, fn, col, shadow=sh)
    return img

S = (5, 8, 6, 0.35)
SMALL = (3, 4, 3, 0.3)

def sun_sprite():
    def rays(d):
        for k in range(10):
            a = 2 * math.pi * k / 10
            cx, cy = 200, 200
            p = [(cx + 175 * math.cos(a), cy + 175 * math.sin(a)),
                 (cx + 118 * math.cos(a + 0.16), cy + 118 * math.sin(a + 0.16)),
                 (cx + 118 * math.cos(a - 0.16), cy + 118 * math.sin(a - 0.16))]
            d.polygon(p, fill=255)
    return sprite((400, 400), [(rays, (247, 196, 64), S),
                               (lambda d: d.ellipse([90, 90, 310, 310], fill=255), (250, 214, 82), S),
                               (lambda d: d.ellipse([125, 125, 275, 275], fill=255), (253, 228, 120), SMALL)])

def cloud_sprite(sc):
    w, h = int(420 * sc), int(220 * sc)
    def c(d):
        for x, y, r in [(110, 140, 80), (210, 100, 100), (310, 140, 80), (200, 160, 70)]:
            d.ellipse([(x - r) * sc, (y - r) * sc, (x + r) * sc, (y + r) * sc], fill=255)
    return sprite((w, h), [(c, (250, 250, 246), (5, 9, 8, 0.25))])

def balloon_sprite():
    def env(d):
        d.ellipse([20, 10, 260, 290], fill=255)
        d.polygon([(70, 240), (210, 240), (160, 320), (120, 320)], fill=255)
    def stripes(d):
        m = Image.new("L", (300, 420), 0)
        ImageDraw.Draw(m).ellipse([20, 10, 260, 290], fill=255)
        for x in (60, 120, 180):
            d.rectangle([x, 0, x + 30, 330], fill=255)
    parts = [(env, (222, 64, 52), S)]
    img = sprite((300, 420), parts)
    # listras brancas cortadas pelo envelope
    st = Image.new("L", (300, 420), 0)
    sd = ImageDraw.Draw(st)
    for x in (62, 125, 188):
        sd.ellipse([x - 8, 10, x + 38, 300], fill=255)
    envm = Image.new("L", (300, 420), 0)
    ImageDraw.Draw(envm).ellipse([20, 10, 260, 290], fill=255)
    st = ImageChops.multiply(rough(st), envm)
    img.alpha_composite(colored(st, (246, 240, 228)))
    def ropes(d):
        d.line([(100, 300), (115, 350)], fill=255, width=5)
        d.line([(180, 300), (165, 350)], fill=255, width=5)
    piece(img, ropes, (90, 60, 40), shadow=None)
    piece(img, lambda d: d.rounded_rectangle([105, 345, 175, 400], 8, fill=255), (150, 98, 58), S)
    return img

def boy_sprite():
    R, R2, SKIN, JEANS, HAIR = (214, 58, 48), (180, 42, 38), (240, 190, 150), (62, 100, 170), (96, 58, 34)
    parts = [
        # pernas: uma esticada, outra dobrada para trás
        (lambda d: thick(d, [(305, 650), (285, 990)], 96), JEANS, S),
        (lambda d: thick(d, [(400, 650), (470, 840), (575, 770)], 92), (56, 92, 160), S),
        (lambda d: d.rounded_rectangle([215, 970, 345, 1030], 26, fill=255), (248, 248, 244), S),
        (lambda d: d.rounded_rectangle([560, 715, 640, 820], 26, fill=255), (248, 248, 244), S),
        # braços para cima
        (lambda d: thick(d, [(255, 400), (190, 250), (160, 120)], 88), R2, S),
        (lambda d: thick(d, [(445, 400), (520, 250), (555, 120)], 88), R2, S),
        # moletom
        (lambda d: d.ellipse([255, 260, 445, 400], fill=255), R2, S),
        (lambda d: d.rounded_rectangle([215, 340, 485, 690], 70, fill=255), R, S),
        (lambda d: d.rounded_rectangle([270, 540, 430, 640], 30, fill=255), R2, SMALL),
        (lambda d: (d.line([(325, 360), (320, 450)], fill=255, width=9), d.line([(375, 360), (380, 450)], fill=255, width=9)), (250, 244, 236), SMALL),
        # mãos
        (lambda d: d.ellipse([115, 60, 205, 150], fill=255), SKIN, S),
        (lambda d: d.ellipse([510, 60, 600, 150], fill=255), SKIN, S),
        # câmera na mão esquerda (do leitor)
        (lambda d: d.line([(150, 110), (70, 210)], fill=255, width=8), (40, 40, 44), SMALL),
        (lambda d: d.rounded_rectangle([20, 180, 140, 255], 12, fill=255), (52, 54, 60), S),
        (lambda d: d.ellipse([55, 192, 107, 244], fill=255), (150, 160, 170), SMALL),
        # cabeça
        (lambda d: d.ellipse([235, 120, 465, 350], fill=255), SKIN, S),
        (lambda d: (d.ellipse([222, 215, 262, 265], fill=255), d.ellipse([438, 215, 478, 265], fill=255)), SKIN, SMALL),
        (lambda d: [d.ellipse([x - 48, y - 48, x + 48, y + 48], fill=255) for x, y in
                    [(265, 165), (320, 125), (385, 128), (440, 170), (295, 150), (410, 150), (350, 110)]], HAIR, S),
        # rosto
        (lambda d: (d.ellipse([300, 230, 322, 256], fill=255), d.ellipse([378, 230, 400, 256], fill=255)), (40, 30, 30), None),
        (lambda d: d.chord([310, 255, 390, 325], 0, 180, fill=255), (150, 40, 40), None),
        (lambda d: (d.ellipse([268, 262, 300, 286], fill=255), d.ellipse([400, 262, 432, 286], fill=255)), (240, 140, 130), None),
    ]
    return sprite((660, 1060), parts)

def cat_sprite():
    O, O2, W2 = (238, 140, 54), (200, 104, 36), (250, 236, 210)
    parts = [
        (lambda d: d.line([(300, 170), (360, 110), (380, 40)], fill=255, width=34, joint="curve"), O2, S),
        (lambda d: (d.line([(110, 210), (70, 280)], fill=255, width=32), d.line([(250, 210), (300, 270)], fill=255, width=32)), O2, S),
        (lambda d: d.ellipse([90, 110, 320, 240], fill=255), O, S),
        (lambda d: [d.line([(x, 120), (x - 10, 200)], fill=255, width=14) for x in (170, 215, 260)], O2, None),
        (lambda d: (d.line([(140, 220), (120, 300)], fill=255, width=32), d.line([(280, 215), (320, 290)], fill=255, width=32)), O, S),
        (lambda d: (d.polygon([(20, 70), (40, 0), (80, 50)], fill=255), d.polygon([(110, 50), (150, 0), (160, 70)], fill=255)), O, S),
        (lambda d: d.ellipse([10, 30, 170, 170], fill=255), O, S),
        (lambda d: d.ellipse([55, 105, 125, 160], fill=255), W2, SMALL),
        (lambda d: (d.ellipse([52, 82, 68, 100], fill=255), d.ellipse([112, 82, 128, 100], fill=255)), (40, 30, 30), None),
    ]
    return sprite((420, 330), parts)

def ground_shadow(w, op):
    img = Image.new("RGBA", (int(w), 60), (40, 70, 30, 0))
    m = Image.new("L", img.size, 0)
    ImageDraw.Draw(m).ellipse([0, 0, int(w) - 1, 59], fill=int(255 * op))
    img.putalpha(m.filter(ImageFilter.GaussianBlur(10)))
    return img

def paste(base, spr, cx, by, angle=0, sx=1.0, sy=1.0):
    """Cola a peça com o centro x em cx e a base em by, girada e esticada."""
    if sx != 1 or sy != 1:
        spr = spr.resize((max(1, int(spr.width * sx)), max(1, int(spr.height * sy))), Image.BICUBIC)
    if angle:
        spr = spr.rotate(angle, resample=Image.BICUBIC, expand=True)
    base.alpha_composite(spr, (int(cx - spr.width / 2), int(by - spr.height)))

# ---------- acabamento de cada estilo ----------
GRAIN = rng.normal(0, 1, (H, W)).astype(np.float32)
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)

def screen(angle, period):
    """Retícula de pontos (meio-tom) num ângulo."""
    a = math.radians(angle)
    u = XX * math.cos(a) + YY * math.sin(a)
    v = -XX * math.sin(a) + YY * math.cos(a)
    return (np.cos(u * 2 * math.pi / period) * np.cos(v * 2 * math.pi / period) + 1) / 2

SCR_P, SCR_B, SCR_K = screen(15, 11), screen(75, 11), screen(45, 14)

def post(img):
    if STYLE == "pixel":
        small = img.convert("RGB").resize((180, 320), Image.NEAREST)
        return small.resize((W, H), Image.NEAREST)
    a = np.array(img.convert("RGB"), np.float32) / 255
    if STYLE == "quadrinhos":
        lum = a.mean(axis=2)
        dots = (SCR_K < (0.9 - lum) * 0.8).astype(np.float32)[..., None]
        a = a * (1 - dots * 0.35)
        m = a.mean(axis=2, keepdims=True)
        a = m + (a - m) * 1.35
    elif STYLE == "cartaz":
        pink = np.clip(1.0 - a[..., 1] * 1.3, 0, 1)
        blue = np.clip(0.95 - a[..., 0] * 1.25, 0, 1)
        ink_p = (SCR_P < pink).astype(np.float32)
        ink_b = (SCR_B < blue).astype(np.float32)
        ink_b = np.roll(ink_b, (5, 7), axis=(0, 1))  # cores levemente fora do registro
        paper = np.array([0.96, 0.94, 0.89])
        a = paper * (1 - ink_p[..., None] * (1 - np.array([1.0, 0.37, 0.64])))
        a = a * (1 - ink_b[..., None] * (1 - np.array([0.2, 0.36, 0.86])))
        a += GRAIN[..., None] * 0.035
    elif STYLE == "anime":
        m = a.mean(axis=2, keepdims=True)
        a = m + (a - m) * 0.88
        a = a * 0.9 + np.array([0.07, 0.05, 0.04])
        a += GRAIN[..., None] * 0.025
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))

def starburst(fr, cx, cy):
    def burst(d):
        pts = []
        for k in range(28):
            r = 340 if k % 2 == 0 else 200
            ang = k * math.pi / 14
            pts.append((cx + r * math.cos(ang), cy + r * 1.15 * math.sin(ang)))
        d.polygon(pts, fill=255)
    piece(fr, burst, (255, 255, 250))

def main(out):
    os.makedirs(out, exist_ok=True)
    bg, hb, hf = sky(), hills_back(), hills_front()
    sun, balloon, boy, cat = sun_sprite(), balloon_sprite(), boy_sprite(), cat_sprite()
    boy = boy.resize((int(boy.width * 0.8), int(boy.height * 0.8)), Image.LANCZOS)
    clouds = [(cloud_sprite(1.1), 880, 300, 14), (cloud_sprite(0.9), 150, 920, 9), (cloud_sprite(1.0), 950, 1130, 11), (cloud_sprite(0.6), 520, 640, 6)]
    N = FPS * SECS
    for f in range(N):
        t = f / FPS
        fr = bg.copy()
        s = sun.rotate(-t * 8, resample=Image.BICUBIC)
        fr.alpha_composite(s, (90, 140))
        for spr, x, y, v in clouds:
            fr.alpha_composite(spr, (int(x - spr.width / 2 + v * t), int(y - spr.height / 2)))
        paste(fr, balloon, 830 + 14 * math.sin(t * 1.3), 640 - 22 * t, angle=3 * math.sin(t * 1.3))
        fr.alpha_composite(hb)
        fr.alpha_composite(hf)
        # pulo do rapaz: agacha, sobe, aterrissa (ciclo de 2,5 s)
        p = (t % 2.5) / 2.5
        if p < 0.14:
            hgt, sx, sy = 0, 1.05, 0.93
        elif p < 0.86:
            q = (p - 0.14) / 0.72
            hgt, sx, sy = 240 * math.sin(math.pi * q), 0.98, 1.03
        else:
            hgt, sx, sy = 0, 1.06, 0.92
        fr.alpha_composite(ground_shadow(260 - hgt * 0.5, 0.35 - hgt / 1200), (int(500 - (260 - hgt * 0.5) / 2), 1735))
        # gato salta um pouco depois
        pc = ((t - 0.3) % 2.5) / 2.5
        hc = 170 * math.sin(math.pi * min(1, max(0, (pc - 0.1) / 0.75)))
        fr.alpha_composite(ground_shadow(200 - hc * 0.4, 0.3), (int(880 - (200 - hc * 0.4) / 2), 1735))
        paste(fr, cat, 880 + 20 * math.sin(pc * math.pi * 2), 1770 - hc, angle=12 * math.sin(pc * math.pi * 2))
        if STYLE == "quadrinhos":
            starburst(fr, 470, 1050)
        paste(fr, boy, 500, 1770 - hgt, angle=4 * math.sin(t * 2 * math.pi / 2.5), sx=sx, sy=sy)
        post(fr).save(f"{out}/f{f:04d}.png")
        print(f"quadro {f + 1}/{N}", flush=True)

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "quadros")
