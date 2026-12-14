"""Identidade do canal Gibilândia City: foto de perfil (800x800) e banner (2560x1440).

Uso: python3 gibilandia_canal.py <pasta_de_saida>
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ["ESTILO"] = "quadrinhos"
import numpy as np  # noqa: E402
import recorte_papel as rp  # noqa: E402
import dona_gibi as dg  # noqa: E402
from PIL import Image, ImageDraw, ImageFont  # noqa: E402
from fonte_local import fonte  # noqa: E402

INK = (16, 16, 16)
YEL = (255, 214, 64)
FONT_IT = fonte("/usr/share/fonts/opentype/inter/Inter-BlackItalic.otf")
FONT = fonte("/usr/share/fonts/opentype/inter/Inter-Black.otf")

def halftone(img, period=14, forca=0.35, satur=1.35):
    """Retícula de pontos e cores vivas (o mesmo acabamento do estilo quadrinhos), em qualquer tamanho."""
    a = np.array(img.convert("RGB"), np.float32) / 255
    h, w = a.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    ang = math.radians(45)
    u = xx * math.cos(ang) + yy * math.sin(ang)
    v = -xx * math.sin(ang) + yy * math.cos(ang)
    scr = (np.cos(u * 2 * math.pi / period) * np.cos(v * 2 * math.pi / period) + 1) / 2
    lum = a.mean(axis=2)
    dots = (scr < (0.9 - lum) * 0.8).astype(np.float32)[..., None]
    a = a * (1 - dots * forca)
    m = a.mean(axis=2, keepdims=True)
    a = m + (a - m) * satur
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).convert("RGBA")

def burst(size, cx, cy, r_out, r_in, n, c1, c2):
    """Fundo de explosão de quadrinho: raios alternando duas cores."""
    img = Image.new("RGBA", size, c1)
    d = ImageDraw.Draw(img)
    R = max(size) * 2
    for k in range(n):
        if k % 2:
            continue
        a0, a1 = 2 * math.pi * k / n, 2 * math.pi * (k + 1) / n
        d.polygon([(cx, cy), (cx + R * math.cos(a0), cy + R * math.sin(a0)), (cx + R * math.cos(a1), cy + R * math.sin(a1))], fill=c2)
    return img

def lettering(text, size, fill=YEL, stroke=14, shadow=14, angle=-4, font=FONT_IT):
    """Letreiro de gibi: letras grossas, contorno preto e sombra."""
    f = ImageFont.truetype(font, size)
    w = int(f.getlength(text)) + 4 * stroke + shadow + 40
    h = size + 4 * stroke + shadow + 40
    img = Image.new("RGBA", (w, h))
    d = ImageDraw.Draw(img)
    d.text((w / 2 + shadow, h / 2 + shadow), text, font=f, fill=INK, anchor="mm", stroke_width=stroke, stroke_fill=INK)
    d.text((w / 2, h / 2), text, font=f, fill=fill, anchor="mm", stroke_width=stroke, stroke_fill=INK)
    return img.rotate(angle, resample=Image.BICUBIC, expand=True)

def dona_sem_fundo():
    """Dona Gibi recortada (sem parede nem janela), antes do acabamento."""
    return dg.dona_gibi(fundo=False)

# ---------- foto de perfil ----------
def perfil(dona):
    W, H = rp.W, rp.H
    cx, cy = 540, 980
    bg = burst((W, H), cx, cy, 0, 0, 36, (255, 226, 92), (255, 176, 60))
    bg.alpha_composite(dona)
    img = halftone(bg)
    side = 1000
    top = 470
    crop = img.crop((cx - side // 2, top, cx + side // 2, top + side)).resize((800, 800), Image.LANCZOS)
    # nome na parte de baixo, dentro do círculo que o YouTube mostra
    tag = lettering("DONA GIBI", 92, stroke=10, shadow=9, angle=-5)
    crop.alpha_composite(tag, (400 - tag.width // 2, 655 - tag.height // 2))
    return crop

# ---------- banner ----------
BW, BH = 2560, 1440
SAFE = (507, 508, 2053, 931)  # área que aparece em todos os aparelhos

def predio(d, x, y, w, h, cor, janelas=True, telhado=None):
    d.rectangle([x, y, x + w, BH], fill=cor, outline=INK, width=7)
    if telhado == "triangulo":
        d.polygon([(x - 20, y), (x + w / 2, y - 120), (x + w + 20, y)], fill=(214, 72, 64), outline=INK, width=7)
    elif telhado == "caixa":
        d.rectangle([x + w * 0.2, y - 60, x + w * 0.5, y], fill=(170, 170, 190), outline=INK, width=7)
    if janelas:
        jw, jh = 46, 62
        for yy in range(int(y + 50), BH - 120, 120):
            for xx in range(int(x + 34), int(x + w - jw - 20), 92):
                acesa = (xx * 7 + yy * 3) % 5 < 2
                d.rounded_rectangle([xx, yy, xx + jw, yy + jh], 8, fill=(255, 224, 120) if acesa else (120, 160, 210), outline=INK, width=5)

def carimbo(texto, size=96, cor=(214, 36, 44), angle=12, seed=7):
    """Carimbo de borracha: moldura dupla, letras vazadas e falhas de tinta."""
    f = ImageFont.truetype(FONT, size)
    tw = int(f.getlength(texto))
    w, h = tw + 90, size + 70
    img = Image.new("RGBA", (w + 20, h + 20))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([10, 10, w + 10, h + 10], 18, fill=(255, 248, 232, 235), outline=cor, width=9)
    d.rounded_rectangle([24, 24, w - 4, h - 4], 12, outline=cor, width=4)
    d.text(((w + 20) / 2, (h + 20) / 2 + 2), texto, font=f, fill=cor, anchor="mm")
    a = np.array(img)
    rng = np.random.default_rng(seed)
    falha = rng.random(a.shape[:2]) < 0.06
    a[..., 3] = np.where(falha, a[..., 3] * 0.25, a[..., 3]).astype(np.uint8)
    return Image.fromarray(a).rotate(angle, resample=Image.BICUBIC, expand=True)

def adesivo(texto, size=110, cor=(240, 70, 60), branco=18, angle=10):
    """Adesivo recortado: letras coloridas, borda branca grossa, fio preto e sombra."""
    from PIL import ImageFilter
    f = ImageFont.truetype(FONT_IT, size)
    pad = branco + 40
    # altura extra para os acentos (É, Ê, Â) não serem cortados
    w, h = int(f.getlength(texto)) + 2 * pad, int(size * 1.5) + 2 * pad
    m = Image.new("L", (w, h))
    ImageDraw.Draw(m).text((w / 2, h / 2), texto, font=f, fill=255, anchor="mm", stroke_width=4, stroke_fill=255)
    k = 2 * branco + 1
    bran = m.filter(ImageFilter.MaxFilter(k)).filter(ImageFilter.GaussianBlur(3)).point(lambda v: 255 if v > 90 else 0)
    fio = bran.filter(ImageFilter.MaxFilter(9))
    out = Image.new("RGBA", (w + 16, h + 16))
    sombra = Image.new("RGBA", (w, h), INK + (0,)); sombra.putalpha(fio.point(lambda v: v * 0.55))
    out.alpha_composite(sombra, (12, 12))
    camada = Image.new("RGBA", (w, h), INK); camada.putalpha(fio); out.alpha_composite(camada, (0, 0))
    camada = Image.new("RGBA", (w, h), (255, 255, 255)); camada.putalpha(bran); out.alpha_composite(camada, (0, 0))
    camada = Image.new("RGBA", (w, h), cor); camada.putalpha(m); out.alpha_composite(camada, (0, 0))
    # brilho de adesivo: faixa clara no alto das letras
    a = np.array(out)
    return Image.fromarray(a).rotate(angle, resample=Image.BICUBIC, expand=True)

def botao_inscrever(size=62):
    f = ImageFont.truetype(FONT, size)
    tw = int(f.getlength("INSCREVA-SE"))
    w, h = tw + 190, size + 64
    img = Image.new("RGBA", (w + 16, h + 16))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([14, 14, w + 14, h + 14], h // 2, fill=INK)
    d.rounded_rectangle([0, 0, w, h], h // 2, fill=(232, 30, 30), outline=INK, width=7)
    # sininho
    bx, by = 72, h / 2
    d.pieslice([bx - 26, by - 30, bx + 26, by + 22], 180, 360, fill=(255, 255, 255))
    d.rectangle([bx - 26, by - 4, bx + 26, by + 14], fill=(255, 255, 255))
    d.rectangle([bx - 33, by + 12, bx + 33, by + 20], fill=(255, 255, 255))
    d.ellipse([bx - 9, by + 18, bx + 9, by + 34], fill=(255, 255, 255))
    d.text((122 + tw / 2, h / 2 + 2), "INSCREVA-SE", font=f, fill=(255, 255, 255), anchor="mm")
    return img.rotate(-2, resample=Image.BICUBIC, expand=True)

def banner(dona):
    img = Image.new("RGBA", (BW, BH))
    sky = np.linspace(0, 1, BH)[:, None]
    top, bot = np.array([116, 184, 236]), np.array([190, 226, 248])
    g = top * (1 - sky) + bot * sky
    img = Image.fromarray(np.broadcast_to(g[:, None, :], (BH, BW, 3)).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(img)
    # sol e nuvens
    d.ellipse([2080, 120, 2300, 340], fill=(255, 220, 90), outline=INK, width=8)
    for cx, cy, s in [(300, 260, 1.2), (1050, 170, 0.9), (1750, 300, 1.0), (2450, 520, 0.8)]:
        for dx, dy, r in [(-80, 20, 70), (0, -10, 90), (85, 20, 70)]:
            d.ellipse([cx + (dx - r) * s, cy + (dy - r) * s, cx + (dx + r) * s, cy + (dy + r) * s], fill=(252, 252, 248), outline=INK, width=6)
        d.rectangle([cx - 130 * s, cy + 10 * s, cx + 130 * s, cy + 70 * s], fill=(252, 252, 248))
    # cidade: prédios de fundo e casinhas da frente
    cores = [(246, 140, 120), (130, 196, 160), (250, 200, 110), (170, 150, 220), (110, 180, 220), (240, 160, 190)]
    x = -40
    k = 0
    while x < BW:
        w = 220 + (k * 53) % 140
        h = 520 + (k * 97) % 360
        predio(d, x, BH - h, w, h, cores[k % len(cores)], telhado="caixa" if k % 3 == 0 else None)
        x += w - 10
        k += 1
    # rua e calçada
    d.rectangle([0, BH - 150, BW, BH], fill=(96, 96, 110), outline=INK, width=7)
    for xx in range(40, BW, 220):
        d.rectangle([xx, BH - 80, xx + 110, BH - 66], fill=(255, 230, 120))
    d.rectangle([0, BH - 190, BW, BH - 150], fill=(210, 206, 196), outline=INK, width=6)
    # casa da Dona Gibi (esquerda da área segura) com ela na janela
    hx, hy, hw = 520, 540, 420
    d.rectangle([hx, hy, hx + hw, BH - 190], fill=(250, 214, 140), outline=INK, width=8)
    d.polygon([(hx - 40, hy), (hx + hw / 2, hy - 150), (hx + hw + 40, hy)], fill=(214, 72, 64), outline=INK, width=8)
    win = (hx + 60, hy + 70, hx + hw - 60, hy + 360)
    d.rectangle(win, fill=(92, 74, 104), outline=INK, width=8)
    bust = dona.crop((200, 420, 880, 1500))
    bust = bust.resize((int(bust.width * 0.42), int(bust.height * 0.42)), Image.LANCZOS)
    janela = Image.new("RGBA", (win[2] - win[0], win[3] - win[1]))
    janela.alpha_composite(bust, ((janela.width - bust.width) // 2, -10))
    img.alpha_composite(janela, (win[0], win[1]))
    d = ImageDraw.Draw(img)
    d.rectangle(win, outline=(250, 248, 240), width=14)
    d.rectangle(win, outline=INK, width=5)
    d.rounded_rectangle([win[0] - 20, win[3] - 10, win[2] + 20, win[3] + 30], 10, fill=(220, 64, 80), outline=INK, width=6)
    d.rectangle([hx + 150, BH - 400, hx + 270, BH - 190], fill=(150, 90, 60), outline=INK, width=7)
    # placa da cidade, ao lado da casa (dentro da área que aparece no celular)
    px, py, pw, ph = 968, 720, 300, 160
    d.rectangle([px + 70, py + ph - 10, px + 92, BH - 190], fill=(120, 120, 130), outline=INK, width=5)
    d.rectangle([px + pw - 92, py + ph - 10, px + pw - 70, BH - 190], fill=(120, 120, 130), outline=INK, width=5)
    d.rounded_rectangle([px, py, px + pw, py + ph], 16, fill=(64, 168, 96), outline=INK, width=7)
    d.rounded_rectangle([px + 12, py + 12, px + pw - 12, py + ph - 12], 10, outline=(255, 255, 255), width=4)
    f = ImageFont.truetype(FONT, 33)
    d.text((px + pw / 2, py + 56), "BEM-VINDO A", font=f, fill=(255, 255, 255), anchor="mm")
    d.text((px + pw / 2, py + 106), "GIBILÂNDIA", font=f, fill=(255, 255, 255), anchor="mm")
    img = halftone(img, period=16)
    # letreiro, carimbo CITY e botão de inscrever, no meio da área segura
    tx = 1610
    t1 = lettering("GIBILÂNDIA", 122, stroke=13, shadow=13, angle=4)
    img.alpha_composite(t1, (tx - t1.width // 2, 682 - t1.height // 2))
    st = adesivo("CITY", 64, branco=14, angle=-6)
    img.alpha_composite(st, (tx + 330 - st.width // 2, 772 - st.height // 2))
    bt = botao_inscrever(52)
    img.alpha_composite(bt, (tx - 40 - bt.width // 2, 868 - bt.height // 2))
    return img

def main(out):
    os.makedirs(out, exist_ok=True)
    dona = dona_sem_fundo()
    perfil(dona).convert("RGB").save(f"{out}/gibilandia-perfil.png")
    b = banner(dona)
    b.convert("RGB").save(f"{out}/gibilandia-banner.png")
    # prévia com a área segura marcada (só para conferir)
    prev = b.copy()
    ImageDraw.Draw(prev).rectangle(SAFE, outline=(255, 0, 0), width=6)
    prev.convert("RGB").resize((1280, 720)).save(f"{out}/gibilandia-banner-area-segura.png")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
