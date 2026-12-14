"""Historinha em quadrinhos: "O balão fujão" (rapaz, gato e um balão).

Usa as peças do recorte_papel.py no estilo quadrinhos, com contorno preto fino.
Uso: python3 historia_quadrinhos.py <pasta_de_saida>
Gera quadros PNG 1080x1920 a 12 fps; o ffmpeg junta depois.
"""
import math
import os
import sys

os.environ["ESTILO"] = "quadrinhos"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import recorte_papel as rp  # noqa: E402
from PIL import Image, ImageDraw, ImageFont, ImageFilter  # noqa: E402
from fonte_local import fonte  # noqa: E402

W, H, FPS = rp.W, rp.H, 12
GROUND = 1770
FONT = fonte("/usr/share/fonts/opentype/inter/Inter-Black.otf")
FONT_IT = fonte("/usr/share/fonts/opentype/inter/Inter-BlackItalic.otf")
INK = (16, 16, 16)
YEL = (255, 226, 80)

# ---------- texto de quadrinho ----------
def font(size, italic=False):
    return ImageFont.truetype(FONT_IT if italic else FONT, size)

def wrap(text, f, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if f.getlength(t) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    return lines

def pop(t, t0, dur=0.22):
    """Escala de entrada com um pulinho (0 antes de t0, passa de 1 e volta)."""
    if t < t0:
        return 0
    x = min(1, (t - t0) / dur)
    c = 1.70158
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2

def paste_scaled(base, img, cx, cy, s):
    if s <= 0.02:
        return
    im = img.resize((max(1, int(img.width * s)), max(1, int(img.height * s))), Image.BICUBIC)
    base.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))

def caption(text):
    """Caixa amarela de narração, no topo do quadro."""
    f = font(50)
    lines = wrap(text, f, 860)
    lh = 62
    w, h = 940, lh * len(lines) + 56
    img = Image.new("RGBA", (w + 16, h + 16))
    d = ImageDraw.Draw(img)
    d.rectangle([10, 10, w + 10, h + 10], fill=INK)
    d.rectangle([0, 0, w, h], fill=YEL, outline=INK, width=6)
    for i, ln in enumerate(lines):
        d.text((w / 2, 30 + i * lh + lh / 2), ln, font=f, fill=INK, anchor="mm")
    return img

def bubble(text, tail):
    """Balão de fala branco com rabinho. tail = (dx, dy) da ponta, a partir do centro."""
    f = font(56)
    lines = wrap(text, f, 520)
    lh = 66
    tw = max(f.getlength(l) for l in lines)
    bw, bh = tw + 140, lh * len(lines) + 110
    pad = 40 + int(max(abs(tail[0]), abs(tail[1])))
    S = (int(bw + 2 * pad), int(bh + 2 * pad))
    cx, cy = S[0] / 2, S[1] / 2
    m = Image.new("L", S, 0)
    d = ImageDraw.Draw(m)
    d.ellipse([cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2], fill=255)
    tx, ty = cx + tail[0], cy + tail[1]
    ang = math.atan2(tail[1], tail[0]) + math.pi / 2
    bx, by = cx + tail[0] * 0.35, cy + tail[1] * 0.35
    k = 34
    d.polygon([(bx - k * math.cos(ang), by - k * math.sin(ang)), (bx + k * math.cos(ang), by + k * math.sin(ang)), (tx, ty)], fill=255)
    img = Image.new("RGBA", S, (*INK, 0))
    img.putalpha(m.filter(ImageFilter.MaxFilter(13)))
    white = Image.new("RGBA", S, (255, 255, 255, 0))
    white.putalpha(m)
    img.alpha_composite(white)
    d2 = ImageDraw.Draw(img)
    y0 = cy - lh * len(lines) / 2
    for i, ln in enumerate(lines):
        d2.text((cx, y0 + i * lh + lh / 2), ln, font=f, fill=INK, anchor="mm")
    return img, (cx, cy)

def sfx(text, size=170, color=YEL, angle=-8):
    """Onomatopeia: letras grossas com contorno preto e sombra."""
    f = font(size, italic=True)
    w = int(f.getlength(text)) + 120
    img = Image.new("RGBA", (w, size + 120))
    d = ImageDraw.Draw(img)
    d.text((w / 2 + 10, img.height / 2 + 12), text, font=f, fill=INK, anchor="mm", stroke_width=14, stroke_fill=INK)
    d.text((w / 2, img.height / 2), text, font=f, fill=color, anchor="mm", stroke_width=12, stroke_fill=INK)
    return img.rotate(angle, resample=Image.BICUBIC, expand=True)

def frame_border(img):
    """Moldura de quadro de gibi: margem branca e linha preta."""
    d = ImageDraw.Draw(img)
    m = 26
    d.rectangle([0, 0, W - 1, m], fill=(250, 248, 240))
    d.rectangle([0, H - m - 1, W - 1, H - 1], fill=(250, 248, 240))
    d.rectangle([0, 0, m, H - 1], fill=(250, 248, 240))
    d.rectangle([W - m - 1, 0, W - 1, H - 1], fill=(250, 248, 240))
    d.rectangle([m, m, W - m - 1, H - m - 1], outline=INK, width=8)
    return img

# ---------- peças ----------
print("preparando peças...", flush=True)
BG, HB, HF = rp.sky(), rp.hills_back(), rp.hills_front()
SUN = rp.sun_sprite()
BALLOON = rp.balloon_sprite()
BOY_S = 0.68
BOY = rp.boy_sprite()
BOY = BOY.resize((int(BOY.width * BOY_S), int(BOY.height * BOY_S)), Image.LANCZOS)
CAT = rp.cat_sprite()
CAT = CAT.resize((int(CAT.width * 0.75), int(CAT.height * 0.75)), Image.LANCZOS)
CLOUDS = [(rp.cloud_sprite(1.1), 880, 300, 14), (rp.cloud_sprite(0.9), 150, 920, 9),
          (rp.cloud_sprite(1.0), 950, 1130, 11), (rp.cloud_sprite(0.6), 520, 640, 6)]
HANDS = BOY.height * 0.1  # altura das mãos a partir do topo do rapaz

def sky_layer(t, sun=True):
    fr = BG.copy()
    if sun:
        fr.alpha_composite(SUN.rotate(-t * 8, resample=Image.BICUBIC), (90, 140))
    for spr, x, y, v in CLOUDS:
        fr.alpha_composite(spr, (int(x - spr.width / 2 + v * t), int(y - spr.height / 2)))
    return fr

def shadow(fr, x, w, hgt):
    w = max(60, w - hgt * 0.4)
    fr.alpha_composite(rp.ground_shadow(w, max(0.08, 0.35 - hgt / 1400)), (int(x - w / 2), GROUND - 35))

def rope(fr, x0, y0, x1, y1):
    rp.piece(fr, lambda d: d.line([(x0, y0), (x1, y1)], fill=255, width=7), (120, 80, 48))

def balloon(fr, cx, by, sc=1.0, ang=0):
    """Balão com a base da cestinha em (cx, by)."""
    rp.paste(fr, BALLOON, cx, by + 20 * sc, angle=ang, sx=sc, sy=sc)

# ---------- cenas ----------
def cena1(t):
    """Dia de sol no parque; o gato chega."""
    fr = sky_layer(t)
    fr.alpha_composite(HB)
    fr.alpha_composite(HF)
    bob = 10 * abs(math.sin(t * 3))
    shadow(fr, 400, 240, 0)
    rp.paste(fr, BOY, 400, GROUND - bob * 0.3, angle=2 * math.sin(t * 2))
    q = min(1, t / 2.2)
    cx = 1250 - 430 * (1 - (1 - q) ** 2)
    hop = 30 * abs(math.sin(t * 7)) * (1 - q)
    shadow(fr, cx, 190, hop)
    rp.paste(fr, CAT, cx, GROUND - hop)
    out = frame_border(rp.post(fr).convert("RGBA"))
    paste_scaled(out, caption("UM DIA DE SOL NO PARQUE..."), W / 2, 150, pop(t, 0.1))
    b, _ = bubble("QUE DIA LINDO PRA TIRAR FOTO!", (-60, 210))
    paste_scaled(out, b, 470, 640, pop(t, 1.0))
    return out

def cena2(t):
    """Close: o balão passa bem baixinho."""
    fr = sky_layer(t + 4, sun=False)
    rp.starburst(fr, 560, 980)
    x = 1350 - 760 * min(1, t / 2.0) ** 0.6
    balloon(fr, x, 1500 + 20 * math.sin(t * 2), sc=2.3, ang=4 * math.sin(t * 1.6))
    fr.alpha_composite(HF, (0, 160))
    out = frame_border(rp.post(fr).convert("RGBA"))
    paste_scaled(out, caption("...ATÉ QUE UM BALÃO PASSOU BEM BAIXINHO!"), W / 2, 165, pop(t, 0.1))
    b, _ = bubble("UAU!", (90, 200))
    paste_scaled(out, b, 330, 1530, pop(t, 1.1))
    return out

BX = 760          # x do balão nas cenas 3 e 4
ROPE = 250        # comprimento da corda
CAT_H = CAT.height

def cena3(t):
    """O gato pula e se pendura na corda."""
    fr = sky_layer(t + 7.5)
    by = 760 - 30 * t
    sway = 10 * math.sin(t * 1.5)
    fr.alpha_composite(HB)
    balloon(fr, BX + sway, by, ang=2 * math.sin(t * 1.5))
    end_y = by + ROPE
    rope(fr, BX + sway, by, BX + sway * 0.4, end_y)
    fr.alpha_composite(HF)
    shadow(fr, 330, 240, 0)
    rp.paste(fr, BOY, 330, GROUND, angle=3 * math.sin(t * 5))
    if t < 0.8:  # agachado, mirando a corda
        shadow(fr, BX, 190, 0)
        rp.paste(fr, CAT, BX, GROUND, sx=1.06, sy=0.9 - 0.06 * (t / 0.8))
    elif t < 1.4:  # pulo
        q = (t - 0.8) / 0.6
        top = GROUND - CAT_H + (end_y - (GROUND - CAT_H)) * (1 - (1 - q) ** 2)
        shadow(fr, BX, 190, GROUND - CAT_H - top)
        rp.paste(fr, CAT, BX, top + CAT_H, angle=-25 * q)
    else:  # pendurado
        sw = 14 * math.sin((t - 1.4) * 4)
        shadow(fr, BX, 190, GROUND - CAT_H - end_y)
        rp.paste(fr, CAT, BX + sway * 0.4, end_y + CAT_H - 10, angle=-70 + sw)
    out = frame_border(rp.post(fr).convert("RGBA"))
    paste_scaled(out, caption("O GATO NÃO RESISTIU..."), W / 2, 150, pop(t, 0.1))
    b, _ = bubble("MIAU!", (130, 170))
    paste_scaled(out, b, 560, 560, pop(t, 1.5))
    if t >= 2.2:
        b2, _ = bubble("EI! VOLTA AQUI!", (-40, 230))
        paste_scaled(out, b2, 330, 860, pop(t, 2.2))
    return out

# cena 4: o rapaz pula e pega o gato no ponto mais alto do pulo
J0, J1, JH = 0.6, 2.2, 260
T_CATCH = (J0 + J1) / 2
HAND_APEX = GROUND - JH - BOY.height + HANDS
BY_CATCH = HAND_APEX - CAT_H + 10 - ROPE
BY4_0 = 760 - 30 * 4
BY4_V = (BY4_0 - BY_CATCH) / T_CATCH

def cena4(t):
    fr = sky_layer(t + 11.5)
    by = BY4_0 - BY4_V * t
    fr.alpha_composite(HB)
    balloon(fr, BX, by)
    end_y = by + ROPE
    rope(fr, BX, by, BX, end_y)
    fr.alpha_composite(HF)
    # pulo do rapaz
    if t < J0:
        hgt, sx, sy = 0, 1.05 + 0.03 * (t > 0.4), 0.95 - 0.03 * (t > 0.4)
    elif t < J1:
        hgt, sx, sy = JH * math.sin(math.pi * (t - J0) / (J1 - J0)), 0.98, 1.03
    elif t < J1 + 0.25:
        hgt, sx, sy = 0, 1.07, 0.91
    else:
        hgt, sx, sy = 0, 1, 1
    q = min(1, max(0, (t - J0) / (T_CATCH - J0)))
    bx = 330 + (BX - 330) * (1 - (1 - q) ** 2) - 40 * max(0, min(1, (t - T_CATCH) / 0.8))
    shadow(fr, bx, 240, hgt)
    boy_bottom = GROUND - hgt
    if t < T_CATCH:
        rp.paste(fr, CAT, BX, end_y + CAT_H - 10, angle=-70 + 14 * math.sin(t * 4))
        rp.paste(fr, BOY, bx, boy_bottom, sx=sx, sy=sy)
    else:
        rp.paste(fr, BOY, bx, boy_bottom, sx=sx, sy=sy)
        hands_y = boy_bottom - BOY.height * sy + HANDS
        rp.paste(fr, CAT, bx + 10, hands_y + 20, angle=6 * math.sin(t * 6))
    out = frame_border(rp.post(fr).convert("RGBA"))
    paste_scaled(out, caption("MAS O AMIGO DELE FOI MAIS RÁPIDO!"), W / 2, 150, pop(t, 0.1))
    if J0 - 0.1 <= t < J0 + 1.0:
        paste_scaled(out, sfx("BOING!"), 400, 1430, pop(t, J0 - 0.1))
    if t >= T_CATCH:
        b, _ = bubble("TE PEGUEI!", (-120, 160))
        paste_scaled(out, b, 360 if bx > 600 else 700, 560, pop(t, T_CATCH))
    return out

def cena5_base(t):
    fr = sky_layer(t + 15.5)
    balloon(fr, 900 + 25 * t, 520 - 50 * t, sc=0.38)
    fr.alpha_composite(HB)
    fr.alpha_composite(HF)
    shadow(fr, 420, 240, 0)
    rp.paste(fr, BOY, 420, GROUND)
    hands_y = GROUND - BOY.height + HANDS
    rp.paste(fr, CAT, 430, hands_y + 20, angle=4 * math.sin(t * 3))
    return rp.post(fr).convert("RGBA")

def cena5(t):
    """Clique! A foto do dia vira polaroide."""
    T_FLASH = 1.6
    if t < T_FLASH + 0.15:
        out = frame_border(cena5_base(t))
        paste_scaled(out, caption("E NO FIM DO DIA..."), W / 2, 150, pop(t, 0.1))
        b, _ = bubble("SORRIA, AMIGÃO!", (-150, 170))
        paste_scaled(out, b, 650, 620, pop(t, 0.5))
        if t >= T_FLASH:
            k = (t - T_FLASH) / 0.15
            out = Image.blend(out, Image.new("RGBA", out.size, (255, 255, 255, 255)), min(1, k))
            paste_scaled(out, sfx("CLIQUE!", 190), W / 2, H / 2, 1)
        return out
    # polaroide sobre fundo de retícula
    tt = t - (T_FLASH + 0.15)
    photo = cena5_base(T_FLASH)
    bg = Image.new("RGBA", (W, H), (255, 214, 64, 255))
    d = ImageDraw.Draw(bg)
    for y in range(0, H, 34):
        for x in range((y // 34) % 2 * 17, W, 34):
            d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=(245, 170, 40, 255))
    crop = photo.crop((0, 260, W, 1820)).resize((720, 1040), Image.LANCZOS)
    pol = Image.new("RGBA", (800, 1260), (252, 251, 246, 255))
    pol.alpha_composite(crop, (40, 40))
    pd = ImageDraw.Draw(pol)
    pd.rectangle([0, 0, 799, 1259], outline=INK, width=6)
    pd.text((400, 1160), "A MELHOR FOTO DO DIA!", font=font(44), fill=INK, anchor="mm")
    s = min(1, tt / 0.35)
    ang = -4 * s + 0.6 * math.sin(tt * 2)
    p = pol.rotate(ang, resample=Image.BICUBIC, expand=True)
    sh = Image.new("RGBA", p.size, (*INK, 0))
    sh.putalpha(p.getchannel("A"))
    bg.alpha_composite(sh, (int(W / 2 - p.width / 2 + 18), int(H / 2 - p.height / 2 + 30)))
    bg.alpha_composite(p, (int(W / 2 - p.width / 2), int(H / 2 - p.height / 2 + 20)))
    out = frame_border(bg)
    if tt >= 1.4:
        paste_scaled(out, sfx("FIM!", 150, color=(255, 255, 255), angle=6), W - 260, H - 260, pop(tt, 1.4))
    return out

CENAS = [(cena1, 4.0), (cena2, 3.5), (cena3, 4.0), (cena4, 4.0), (cena5, 4.6)]

def main(out):
    os.makedirs(out, exist_ok=True)
    n = 0
    total = sum(int(d * FPS) for _, d in CENAS)
    for fn, dur in CENAS:
        for f in range(int(dur * FPS)):
            img = fn(f / FPS)
            img.convert("RGB").save(f"{out}/f{n:04d}.png")
            n += 1
            print(f"quadro {n}/{total}", flush=True)

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "quadros_historia")
