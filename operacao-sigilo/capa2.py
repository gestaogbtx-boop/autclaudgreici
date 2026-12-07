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

class C:
    """canvas de supersampling com atalhos."""
    def __init__(self, bg=BLACK):
        self.im = Image.new("RGBA", (W * K, H * K), bg + (255,)); self.d = ImageDraw.Draw(self.im)
    def refresh(self): self.d = ImageDraw.Draw(self.im)
    def glow(self, box, col, a, blur):
        l = Image.new("L", self.im.size, 0); ImageDraw.Draw(l).ellipse(P(*box), fill=a); l = l.filter(ImageFilter.GaussianBlur(blur * K))
        self.im.alpha_composite(Image.composite(Image.new("RGBA", self.im.size, col + (255,)), Image.new("RGBA", self.im.size, (0, 0, 0, 0)), l)); self.refresh()
    def text(self, xy, t, size, fill=WHITE, anchor="mm", mono_=False, shadow=False):
        f = mono(size) if mono_ else font(size)
        if shadow: self.d.text(P(xy[0] + 6, xy[1] + 6), t, font=f, fill=(0, 0, 0, 170), anchor=anchor)
        self.d.text(P(*xy), t, font=f, fill=fill, anchor=anchor)
    def fit(self, t, size, mw, mono_=False):
        f = mono if mono_ else font
        while f(size).getlength(t) / K > mw and size > 20: size -= 2
        return size
    def layer(self, fn, angle=0, center=(W / 2, H / 2)):
        l = Image.new("RGBA", self.im.size, (0, 0, 0, 0)); fn(ImageDraw.Draw(l))
        if angle: l = l.rotate(angle, resample=Image.BICUBIC, center=(center[0] * K, center[1] * K))
        self.im.alpha_composite(l); self.refresh()
    def logo(self, cx, cy, r):
        d = self.d; d.ellipse(P(cx - r, cy - r, cx + r, cy + r), fill=CARD, outline=RED, width=int(r * .14 * K)); d.ellipse(P(cx - r * .22, cy - r * .5, cx + r * .22, cy - r * .06), fill=WHITE)
        d.polygon(P(cx - r * .3, cy + r * .6, cx - r * .14, cy - r * .02, cx + r * .14, cy - r * .02, cx + r * .3, cy + r * .6), fill=WHITE)
    def grain(self):
        rng = np.random.default_rng(7); n = (rng.random((H, W)) * 255).astype(np.uint8); g = Image.fromarray(n, "L").resize(self.im.size, Image.NEAREST)
        gl = Image.new("RGBA", self.im.size, (255, 255, 255, 0)); gl.putalpha(g.point(lambda v: 14 if v > 228 else 0)); self.im.alpha_composite(gl)
    def save(self, name):
        out = self.im.convert("RGB").resize((W, H), Image.LANCZOS); p = os.path.join(OUT, f"capa-{name}.png"); out.save(p, optimize=True); return p
    def stamp(self, t, cx, cy, w, h, rot, size, fill=RED):
        def fn(d): d.rounded_rectangle(P(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), radius=14 * K, fill=fill + (245,), outline=WHITE, width=7 * K); d.text(P(cx, cy), t, font=font(self.fit(t, size, w - 60)), fill=WHITE, anchor="mm")
        self.layer(fn, rot, (cx, cy))

def make_bets():
    c = C(); d = c.d
    # fundo diagonal preto/vermelho (como o estilo "diagonal" do vídeo)
    d.polygon(P(0, 1180, W, 820, W, H, 0, H), fill=RED + (255,)); d.line(P(0, 1180, W, 820), fill=CREAM + (255,), width=8 * K)
    st = Image.new("RGBA", c.im.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
    for x in range(-H, W, 90): sd.polygon([(x * K, 0), ((x + 24) * K, 0), ((x + 24 + H) * K, H * K), ((x + H) * K, H * K)], fill=(0, 0, 0, 36))
    c.im.alpha_composite(st); c.refresh(); c.glow((-300, -100, 700, 700), (26, 40, 110), 150, 170)
    c.logo(134, 190, 34); c.text((190, 190), "OPERAÇÃO SIGILO", 34, CREAM, "lm", True); c.text((W - 100, 190), "DOSSIÊ • NOV/2026", 28, BLUE2, "rm", True)
    # número gigante inclinado
    def fn(d):
        d.text(P(110, 270), "R$", font=font(140), fill=CREAM, anchor="la"); d.text(P(W / 2 + 6, 640 + 8), "4,3", font=font(560), fill=(0, 0, 0, 170), anchor="mm"); d.text(P(W / 2, 640), "4,3", font=font(560), fill=WHITE, anchor="mm")
        d.rounded_rectangle(P(180, 905, 900, 1020), radius=0, fill=BLACK + (255,)); d.text(P(540, 962), "BILHÕES EM GOLPES", font=font(c.fit("BILHÕES EM GOLPES", 84, 680)), fill=WHITE, anchor="mm")
    c.layer(fn, 6, (W / 2, 800))
    # emblema redondo com o mapa
    cx, cy, R = 700, 1440, 270; kk = 13.5; ll = lambda lo, la: (cx + (lo + 46) * kk, cy - (la + 17) * kk)
    c.d.ellipse(P(cx - R - 14, cy - R - 14, cx + R + 14, cy + R + 14), fill=CREAM + (255,)); c.d.ellipse(P(cx - R, cy - R, cx + R, cy + R), fill=(18, 30, 110, 255))
    mask = Image.new("L", c.im.size, 0); ImageDraw.Draw(mask).ellipse(P(cx - R, cy - R, cx + R, cy + R), fill=255)
    mp = Image.new("RGBA", c.im.size, (0, 0, 0, 0)); md = ImageDraw.Draw(mp); pts = [ll(*p) for p in BR]
    md.polygon([(x * K, y * K) for x, y in pts], fill=(50, 80, 220, 255), outline=BLUE2)
    for lo, la in ((-47.0, -23.2), (-34.9, -8.0), (-47.9, -16.0), (-51.2, -30.0)): x, y = ll(lo, la); md.ellipse(P(x - 16, y - 16, x + 16, y + 16), fill=RED + (255,), outline=WHITE, width=4 * K)
    mp.putalpha(Image.composite(mp.getchannel("A"), Image.new("L", c.im.size, 0), mask)); c.im.alpha_composite(mp); c.refresh()
    c.text((130, 1370), "3 operações", 38, CREAM, "lm"); c.text((130, 1440), "72 mandados", 38, WHITE, "lm"); c.text((130, 1510), "130 agentes", 38, CREAM, "lm")
    c.d.rectangle(P(100, 1330, 112, 1550), fill=BLACK + (255,)); c.stamp("CONFIDENCIAL", 330, 1730, 560, 110, -6, 70); c.grain(); return c.save("bets")

def make_stuxnet():
    c = C(); g = Image.new("RGBA", c.im.size); gd = ImageDraw.Draw(g)
    for y in range(H * K): t = y / (H * K); gd.line([(0, y), (W * K, y)], fill=(int(26 * (1 - t) + 8 * t), int(70 * (1 - t) + 30 * t), int(210 * (1 - t) + 125 * t), 255))
    c.im = g; c.refresh(); d = c.d
    for x in range(0, W, 45): d.line(P(x, 0, x, H), fill=(255, 255, 255, 34 if x % 225 else 80), width=1 * K)
    for y in range(0, H, 45): d.line(P(0, y, W, y), fill=(255, 255, 255, 34 if y % 225 else 80), width=1 * K)
    c.logo(134, 190, 34); c.text((190, 190), "OPERAÇÃO SIGILO", 34, WHITE, "lm", True)
    c.text((W - 100, 190), "2010", 60, WHITE, "rm")
    # painel técnico: centrífugas em círculo, linhas de cota
    cx, cy = 540, 730; d.ellipse(P(cx - 330, cy - 330, cx + 330, cy + 330), outline=WHITE + (255,), width=4 * K); d.ellipse(P(cx - 240, cy - 240, cx + 240, cy + 240), outline=(255, 255, 255, 120), width=3 * K)
    def cyl(x, y, ang, hot):
        l = Image.new("RGBA", c.im.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(l); ld.rounded_rectangle(P(x - 34, y - 74, x + 34, y + 74), radius=16 * K, fill=(RED if hot else (14, 17, 28)) + (255,), outline=WHITE, width=5 * K)
        for j in range(4): ld.rectangle(P(x - 20, y - 52 + j * 30, x + 20, y - 46 + j * 30), fill=(255, 255, 255, 170))
        c.im.alpha_composite(l.rotate(-ang, resample=Image.BICUBIC, center=(x * K, y * K)))
    for i in range(8):
        a = i * 45 - 90; cyl(cx + 285 * math.cos(math.radians(a)), cy + 285 * math.sin(math.radians(a)), a + 90, i == 3)
    c.refresh(); d = c.d; c.text((cx, cy - 20), "NATANZ", 64, WHITE, "mm"); c.text((cx, cy + 50), "IRÃ", 40, BLUE2, "mm", True)
    d.line(P(cx + 250, cy - 210, 880, 440, 980, 440), fill=WHITE + (255,), width=3 * K); c.text((980, 410), "CENTRÍFUGAS", 26, WHITE, "rm", True)
    c.stamp("AUTORIA NÃO ASSUMIDA", 540, 1200, 700, 100, -4, 48)
    c.text((100, 1430), "STUXNET", c.fit("STUXNET", 280, 880), WHITE, "lm", shadow=True)
    d.rectangle(P(100, 1590, 980, 1690), outline=CREAM + (255,), width=5 * K); c.text((540, 1640), "O VÍRUS QUE SABOTOU O IRÃ", c.fit("O VÍRUS QUE SABOTOU O IRÃ", 52, 820), CREAM, "mm")
    c.grain(); return c.save("stuxnet")

def make_colonial():
    c = C(); d = c.d
    g = Image.new("RGBA", c.im.size); gd = ImageDraw.Draw(g)
    for y in range(H * K): t = y / (H * K); gd.line([(0, y), (W * K, y)], fill=(int(220 * (1 - t) + 140 * t), int(20 * (1 - t) + 8 * t), int(30 * (1 - t) + 16 * t), 255))
    c.im = g; c.refresh(); d = c.d
    st = Image.new("RGBA", c.im.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
    for x in range(-H, W, 120): sd.polygon([(x * K, 0), ((x + 40) * K, 0), ((x + 40 + H) * K, H * K), ((x + H) * K, H * K)], fill=(0, 0, 0, 40))
    c.im.alpha_composite(st); c.refresh(); d = c.d
    for gx in range(0, 12):
        for gy in range(0, 14):
            r = max(0, 11 - (gx + gy) * 0.5)
            if r > 1: d.ellipse(P(W - 90 - gx * 30 - r, 1500 - gy * 30 - r, W - 90 - gx * 30 + r, 1500 - gy * 30 + r), fill=(0, 0, 0, 90))
    c.logo(134, 190, 34); c.text((190, 190), "OPERAÇÃO SIGILO", 34, WHITE, "lm", True); c.text((W - 100, 190), "MAIO • 2021", 30, BLACK, "rm", True)
    # selo redondo preto com 5 dias
    cx, cy, R = 540, 520, 230; d.ellipse(P(cx - R, cy - R, cx + R, cy + R), fill=BLACK + (255,)); d.ellipse(P(cx - R + 22, cy - R + 22, cx + R - 22, cy + R - 22), outline=WHITE + (255,), width=5 * K)
    c.text((cx, cy - 20), "5", 380, WHITE, "mm"); c.text((cx, cy + 170), "DIAS SEM OLEODUTO", 34, CREAM, "mm", True)
    # oleoduto horizontal na altura do meio, com válvula fechada
    d.rounded_rectangle(P(100, 830, 980, 960), radius=65 * K, fill=BLACK + (255,)); d.rounded_rectangle(P(100, 850, 980, 940), radius=45 * K, fill=(70, 12, 18, 255))
    for x in (260, 820): d.rounded_rectangle(P(x - 22, 800, x + 22, 990), radius=8 * K, fill=CREAM + (255,))
    d.ellipse(P(540 - 80, 895 - 80, 540 + 80, 895 + 80), fill=WHITE + (255,), outline=BLACK, width=9 * K); d.line(P(500, 855, 580, 935), fill=RED + (255,), width=14 * K); d.line(P(580, 855, 500, 935), fill=RED + (255,), width=14 * K)
    # título em duas linhas alinhado à esquerda
    sz = c.fit("OLEODUTO", 240, 880); c.text((100, 1320), "OLEODUTO", sz, WHITE, "ls", shadow=True); c.text((100, 1540), "PARADO", sz, WHITE, "ls", shadow=True)
    c.d.rectangle(P(100, 1590, 420, 1610), fill=BLACK + (255,)); c.text((100, 1650), "COLONIAL PIPELINE • DARKSIDE", 34, BLACK, "lm", True)
    c.stamp("RESGATE PAGO", 700, 1745, 520, 100, -5, 56, fill=BLACK); c.grain(); return c.save("colonial")

MAKERS = {"bets": make_bets, "stuxnet": make_stuxnet, "colonial": make_colonial}
def make(name): return MAKERS[name]()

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
