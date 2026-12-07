#!/usr/bin/env python3
"""Capa vertical por tema + abertura de 0,3s (a capa vira o 1º quadro do vídeo).
Uso: python3 capa2.py bets|stuxnet|colonial   -> capa-<tema>.png e <tema>-FINAL.mp4 com a capa nos primeiros 0,3s"""
import math, os, sys, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, K = 1080, 1920, 2
OUT = os.path.dirname(os.path.abspath(__file__))
BLACK, RED, BLUE2, CREAM, WHITE, CARD = (10, 10, 10), (229, 19, 24), (105, 135, 240), (232, 226, 214), (255, 255, 255), (14, 17, 28)
FB = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"; FM = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
font = lambda s: ImageFont.truetype(FB, int(s * K)); mono = lambda s: ImageFont.truetype(FM, int(s * K))
P = lambda *a: [v * K for v in a]
THEMES = {
 "bets": dict(big="R$ 4,3 BI", pill="BETS, GOLPES E CRIPTO", top="DOSSIÊ • NOV/2026", stamp="CONFIDENCIAL", center="map", foot="NARCO AZIMUT III • ORIENTE • ALICERCE"),
 "stuxnet": dict(big="STUXNET", pill="O VÍRUS QUE SABOTOU O IRÃ", top="DOSSIÊ • 2010", stamp="AUTORIA NÃO ASSUMIDA", center="centrifugas", foot="PRIMEIRA ARMA CIBERNÉTICA CONHECIDA"),
 "colonial": dict(big="OLEODUTO PARADO", pill="RANSOMWARE • MAIO/2021", top="DOSSIÊ • 2021", stamp="RESGATE PAGO", center="oleoduto", foot="COLONIAL PIPELINE • DARKSIDE"),
}
BR = [(-60.0, 5.2), (-51.6, 4.2), (-50.0, 1.8), (-50.7, 0.0), (-48.0, -1.0), (-44.5, -2.3), (-40.0, -2.9), (-37.0, -4.9), (-34.9, -6.5), (-35.2, -9.0), (-37.0, -11.0), (-38.8, -13.0), (-39.2, -17.7), (-40.0, -20.0), (-41.0, -22.0), (-44.0, -23.0), (-48.0, -26.0), (-48.7, -28.5), (-50.5, -30.5), (-53.4, -33.7), (-57.6, -30.2), (-55.5, -28.0), (-54.5, -26.0), (-57.8, -22.0), (-58.2, -20.1), (-57.9, -17.5), (-60.2, -16.3), (-60.0, -13.5), (-65.4, -10.0), (-68.6, -11.2), (-72.5, -9.5), (-73.5, -7.5), (-70.0, -4.2), (-69.9, -1.0), (-67.0, 2.0), (-65.0, 1.5), (-63.8, 4.0)]

def make(name):
    t = THEMES[name]; img = Image.new("RGBA", (W * K, H * K), BLACK + (255,))
    def glow(box, col, a, blur):
        l = Image.new("L", img.size, 0); ImageDraw.Draw(l).ellipse(P(*box), fill=a); l = l.filter(ImageFilter.GaussianBlur(blur * K))
        img.alpha_composite(Image.composite(Image.new("RGBA", img.size, col + (255,)), Image.new("RGBA", img.size, (0, 0, 0, 0)), l))
    glow((-200, 150, 900, 900), (26, 40, 110), 150, 170); glow((-250, 1350, 1330, 2300), (170, 12, 22), 200, 190)
    st = Image.new("RGBA", img.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
    for x in range(-H, W, 90): sd.polygon([(x * K, 0), ((x + 30) * K, 0), ((x + 30 + H) * K, H * K), ((x + H) * K, H * K)], fill=(229, 19, 24, 14))
    img.alpha_composite(st); d = ImageDraw.Draw(img); M = 100
    def logo(cx, cy, r):
        d.ellipse(P(cx - r, cy - r, cx + r, cy + r), fill=CARD, outline=RED, width=int(r * .14 * K)); d.ellipse(P(cx - r * .22, cy - r * .5, cx + r * .22, cy - r * .06), fill=WHITE)
        d.polygon(P(cx - r * .3, cy + r * .6, cx - r * .14, cy - r * .02, cx + r * .14, cy - r * .02, cx + r * .3, cy + r * .6), fill=WHITE)
    logo(M + 34, 190, 34); d.text(P(M + 90, 190), "OPERAÇÃO SIGILO", font=mono(34), fill=CREAM, anchor="lm"); d.text(P(W - M, 190), t["top"], font=mono(30), fill=BLUE2, anchor="rm")
    def fit(text, size, mw):
        while font(size).getlength(text) / K > mw: size -= 2
        return size
    s1 = fit(t["big"], 250, W - 2 * M); d.text(P(W / 2 + 6, 440 + 6), t["big"], font=font(s1), fill=(0, 0, 0, 160), anchor="mm"); d.text(P(W / 2, 440), t["big"], font=font(s1), fill=WHITE, anchor="mm")
    s2 = fit(t["pill"], 80, W - 2 * M - 60); tw = font(s2).getlength(t["pill"]) / K
    d.rounded_rectangle(P(W / 2 - tw / 2 - 34, 585, W / 2 + tw / 2 + 34, 700), radius=24 * K, fill=RED); d.text(P(W / 2, 643), t["pill"], font=font(s2), fill=WHITE, anchor="mm")
    cy = 1160
    if t["center"] == "map":
        kk = 20; ll = lambda lo, la: (W / 2 + (lo + 54) * kk, cy - (la + 14) * kk + 0)
        pts = [ll(*p) for p in BR]
        sh = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).polygon([(x * K, y * K) for x, y in pts], fill=(50, 80, 220, 120)); img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(26 * K))); d = ImageDraw.Draw(img)
        d.polygon([(x * K, y * K) for x, y in pts], fill=(18, 42, 140, 255)); d.line([(x * K, y * K) for x, y in pts + [pts[0]]], fill=BLUE2 + (255,), width=4 * K, joint="curve")
        pins = [("SP", (-47.0, -23.2), -1), ("PE", (-34.9, -8.0), 1), ("GO / DF", (-47.9, -16.0), 1), ("RS", (-51.2, -30.0), -1)]
        gl = Image.new("RGBA", img.size, (0, 0, 0, 0)); gd = ImageDraw.Draw(gl)
        for lab, (lo, la), sd_ in pins: x, y = ll(lo, la); gd.ellipse(P(x - 46, y - 46, x + 46, y + 46), fill=(229, 19, 24, 190))
        img.alpha_composite(gl.filter(ImageFilter.GaussianBlur(20 * K))); d = ImageDraw.Draw(img)
        for lab, (lo, la), sd_ in pins:
            x, y = ll(lo, la); f = mono(30); w_ = f.getlength(lab) / K + 40; bx = x + 34 if sd_ > 0 else x - 34 - w_
            d.rounded_rectangle(P(bx, y - 28, bx + w_, y + 28), radius=12 * K, fill=CARD, outline=RED, width=3 * K); d.text(P(bx + w_ / 2, y), lab, font=f, fill=CREAM, anchor="mm")
            d.ellipse(P(x - 24, y - 24, x + 24, y + 24), outline=RED, width=5 * K); d.ellipse(P(x - 11, y - 11, x + 11, y + 11), fill=RED, outline=WHITE, width=3 * K)
    elif t["center"] == "centrifugas":
        for r in (420, 340, 260): d.ellipse(P(W / 2 - r, cy - r, W / 2 + r, cy + r), outline=(229, 19, 24, 90), width=4 * K)
        for i in range(5):
            x = 150 + i * 190; hot = i == 2
            d.rounded_rectangle(P(x, 860, x + 130, 1440), radius=30 * K, fill=RED if hot else (22, 30, 80), outline=WHITE, width=6 * K)
            for j in range(6): d.rectangle(P(x + 22, 900 + j * 85, x + 108, 912 + j * 85), fill=(255, 255, 255, 150))
            if hot: d.line(P(x + 65, 860, x + 40, 1060, x + 90, 1180, x + 55, 1440), fill=BLACK + (255,), width=10 * K)
        d.rounded_rectangle(P(200, 1480, 880, 1560), radius=18 * K, fill=CARD, outline=BLUE2, width=4 * K); d.text(P(W / 2, 1520), "PAINEL: TUDO NORMAL", font=mono(34), fill=CREAM, anchor="mm")
    elif t["center"] == "oleoduto":
        d.rounded_rectangle(P(80, 1090, 1000, 1230), radius=70 * K, fill=(30, 40, 90), outline=BLUE2, width=6 * K); d.rounded_rectangle(P(80, 1110, 1000, 1210), radius=50 * K, fill=(10, 26, 90))
        for x in (230, 850): d.rounded_rectangle(P(x - 26, 1060, x + 26, 1260), radius=10 * K, fill=BLUE2)
        d.ellipse(P(540 - 80, 1160 - 80, 540 + 80, 1160 + 80), fill=RED, outline=WHITE, width=9 * K); d.line(P(500, 1120, 580, 1200), fill=WHITE, width=13 * K); d.line(P(580, 1120, 500, 1200), fill=WHITE, width=13 * K)
        d.text(P(540, 1330), "COMBUSTÍVEL INTERROMPIDO", font=mono(36), fill=CREAM, anchor="mm")
    stp = Image.new("RGBA", img.size, (0, 0, 0, 0)); sd2 = ImageDraw.Draw(stp)
    sz = fit(t["stamp"], 80, 700); sd2.rounded_rectangle(P(W / 2 - 380, 1655 - 62, W / 2 + 380, 1655 + 62), radius=14 * K, fill=RED + (245,), outline=WHITE, width=7 * K); sd2.text(P(W / 2, 1655), t["stamp"], font=font(sz), fill=WHITE, anchor="mm")
    stp = stp.rotate(-5, resample=Image.BICUBIC, center=(W / 2 * K, 1655 * K)); img.alpha_composite(stp); d = ImageDraw.Draw(img)
    d.text(P(W / 2, 1768), t["foot"], font=mono(26), fill=CREAM + (200,), anchor="mm")
    rng = np.random.default_rng(7); n = (rng.random((H, W)) * 255).astype(np.uint8); g = Image.fromarray(n, "L").resize(img.size, Image.NEAREST)
    gl2 = Image.new("RGBA", img.size, (255, 255, 255, 0)); gl2.putalpha(g.point(lambda v: 14 if v > 228 else 0)); img.alpha_composite(gl2)
    out = img.convert("RGB").resize((W, H), Image.LANCZOS)
    p = os.path.join(OUT, f"capa-{name}.png"); out.save(p, optimize=True); return p

def prepend(name, secs=0.3):
    """capa nos primeiros 0,3s: o resto (vídeo e áudio) entra depois dela."""
    cap = make(name); src = os.path.join(OUT, f"{name}-FINAL.mp4"); tmp = os.path.join(OUT, f"{name}-com-capa.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-framerate", "30", "-t", str(secs), "-i", cap, "-f", "lavfi", "-t", str(secs), "-i", "anullsrc=r=44100:cl=stereo", "-i", src, "-filter_complex",
        f"[0:v]scale=720:1280,fps=30,format=yuv420p,setsar=1[cv];[2:v]fps=30,format=yuv420p,setsar=1[mv];[1:a]aformat=sample_rates=44100:channel_layouts=stereo[ca];[2:a]aformat=sample_rates=44100:channel_layouts=stereo[ma];[cv][ca][mv][ma]concat=n=2:v=1:a=1[v][a]",
        "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", tmp], check=True)
    os.replace(tmp, src); print("ok", src)

if __name__ == "__main__":
    name = sys.argv[1]
    if len(sys.argv) > 2 and sys.argv[2] == "--so-capa": print(make(name))
    else: prepend(name)
