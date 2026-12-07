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
OY = (1920 - 1350) // 2   # 285: faixa central visível no feed (4:5)
P = lambda *a: [(v if i % 2 == 0 else v + OY) * K for i, v in enumerate(a)]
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
    def layer(self, fn, angle=0, center=(W / 2, 675)):
        l = Image.new("RGBA", self.im.size, (0, 0, 0, 0)); fn(ImageDraw.Draw(l))
        if angle: l = l.rotate(angle, resample=Image.BICUBIC, center=(center[0] * K, (center[1] + OY) * K))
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
    d.polygon(P(0, 905, W, 665, W, 1700, 0, 1700), fill=RED + (255,)); d.line(P(0, 905, W, 665), fill=CREAM + (255,), width=8 * K)
    st = Image.new("RGBA", c.im.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
    for x in range(-H, W, 90): sd.polygon([(x * K, 0), ((x + 24) * K, 0), ((x + 24 + H) * K, H * K), ((x + H) * K, H * K)], fill=(0, 0, 0, 36))
    c.im.alpha_composite(st); c.refresh(); c.glow((-300, -250, 700, 450), (26, 40, 110), 150, 170)
    c.logo(134, 100, 30); c.text((186, 100), "OPERAÇÃO SIGILO", 32, CREAM, "lm", True); c.text((W - 100, 100), "DOSSIÊ • NOV/2026", 26, BLUE2, "rm", True)
    def fn(d):
        d.text(P(100, 165), "R$", font=font(120), fill=CREAM, anchor="la"); d.text(P(W / 2 + 6, 462 + 8), "4,3", font=font(500), fill=(0, 0, 0, 170), anchor="mm"); d.text(P(W / 2, 462), "4,3", font=font(500), fill=WHITE, anchor="mm")
        d.rectangle(P(180, 680, 900, 780), fill=BLACK + (255,)); d.text(P(540, 730), "BILHÕES EM GOLPES", font=font(c.fit("BILHÕES EM GOLPES", 78, 660)), fill=WHITE, anchor="mm")
    c.layer(fn, 6, (W / 2, 540))
    cx, cy, R = 710, 1000, 215; kk = 10.8; ll = lambda lo, la: (cx + (lo + 46) * kk, cy - (la + 17) * kk)
    c.d.ellipse(P(cx - R - 12, cy - R - 12, cx + R + 12, cy + R + 12), fill=CREAM + (255,)); c.d.ellipse(P(cx - R, cy - R, cx + R, cy + R), fill=(18, 30, 110, 255))
    mask = Image.new("L", c.im.size, 0); ImageDraw.Draw(mask).ellipse(P(cx - R, cy - R, cx + R, cy + R), fill=255)
    mp = Image.new("RGBA", c.im.size, (0, 0, 0, 0)); md = ImageDraw.Draw(mp); pts = [ll(*p) for p in BR]
    md.polygon([(x * K, (y + OY) * K) for x, y in pts], fill=(50, 80, 220, 255), outline=BLUE2)
    for lo, la in ((-47.0, -23.2), (-34.9, -8.0), (-47.9, -16.0), (-51.2, -30.0)): x, y = ll(lo, la); md.ellipse(P(x - 14, y - 14, x + 14, y + 14), fill=RED + (255,), outline=WHITE, width=4 * K)
    mp.putalpha(Image.composite(mp.getchannel("A"), Image.new("L", c.im.size, 0), mask)); c.im.alpha_composite(mp); c.refresh()
    c.d.rectangle(P(100, 920, 112, 1100), fill=BLACK + (255,))
    c.text((130, 945), "3 operações", 38, CREAM, "lm"); c.text((130, 1010), "72 mandados", 38, WHITE, "lm"); c.text((130, 1075), "130 agentes", 38, CREAM, "lm")
    c.stamp("CONFIDENCIAL", 330, 1225, 520, 100, -6, 64); c.grain(); return c.save("bets")

def make_stuxnet():
    c = C(); g = Image.new("RGBA", c.im.size); gd = ImageDraw.Draw(g)
    for y in range(H * K): t = y / (H * K); gd.line([(0, y), (W * K, y)], fill=(int(26 * (1 - t) + 8 * t), int(70 * (1 - t) + 30 * t), int(210 * (1 - t) + 125 * t), 255))
    c.im = g; c.refresh(); d = c.d
    for x in range(0, W, 45): d.line(P(x, -OY, x, H - OY), fill=(255, 255, 255, 34 if x % 225 else 80), width=1 * K)
    for y in range(-OY - OY % 45, H, 45): d.line(P(0, y, W, y), fill=(255, 255, 255, 34 if y % 225 else 80), width=1 * K)
    c.logo(134, 100, 30); c.text((186, 100), "OPERAÇÃO SIGILO", 32, WHITE, "lm", True); c.text((W - 100, 100), "2010", 56, WHITE, "rm")
    cx, cy = 540, 450; d = c.d; d.ellipse(P(cx - 300, cy - 300, cx + 300, cy + 300), outline=WHITE + (255,), width=4 * K); d.ellipse(P(cx - 220, cy - 220, cx + 220, cy + 220), outline=(255, 255, 255, 120), width=3 * K)
    def cyl(x, y, ang, hot):
        l = Image.new("RGBA", c.im.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(l); ld.rounded_rectangle(P(x - 30, y - 66, x + 30, y + 66), radius=14 * K, fill=(RED if hot else (14, 17, 28)) + (255,), outline=WHITE, width=5 * K)
        for j in range(4): ld.rectangle(P(x - 18, y - 46 + j * 27, x + 18, y - 41 + j * 27), fill=(255, 255, 255, 170))
        c.im.alpha_composite(l.rotate(-ang, resample=Image.BICUBIC, center=(x * K, (y + OY) * K)))
    for i in range(8):
        a = i * 45 - 90; cyl(cx + 260 * math.cos(math.radians(a)), cy + 260 * math.sin(math.radians(a)), a + 90, i == 3)
    c.refresh(); d = c.d; c.text((cx, cy - 18), "NATANZ", 60, WHITE, "mm"); c.text((cx, cy + 46), "IRÃ", 38, BLUE2, "mm", True)
    d.line(P(cx + 230, cy - 190, 860, 215, 980, 215), fill=WHITE + (255,), width=3 * K); c.text((980, 188), "CENTRÍFUGAS", 24, WHITE, "rm", True)
    c.stamp("AUTORIA NÃO ASSUMIDA", 540, 880, 680, 96, -4, 46)
    c.text((100, 1040), "STUXNET", c.fit("STUXNET", 250, 880), WHITE, "lm", shadow=True)
    d.rectangle(P(100, 1155, 980, 1245), outline=CREAM + (255,), width=5 * K); c.text((540, 1200), "O VÍRUS QUE SABOTOU O IRÃ", c.fit("O VÍRUS QUE SABOTOU O IRÃ", 48, 820), CREAM, "mm")
    c.grain(); return c.save("stuxnet")

def make_colonial():
    c = C(); g = Image.new("RGBA", c.im.size); gd = ImageDraw.Draw(g)
    for y in range(H * K): t = y / (H * K); gd.line([(0, y), (W * K, y)], fill=(int(220 * (1 - t) + 140 * t), int(20 * (1 - t) + 8 * t), int(30 * (1 - t) + 16 * t), 255))
    c.im = g; c.refresh(); d = c.d
    st = Image.new("RGBA", c.im.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
    for x in range(-H, W, 120): sd.polygon([(x * K, 0), ((x + 40) * K, 0), ((x + 40 + H) * K, H * K), ((x + H) * K, H * K)], fill=(0, 0, 0, 40))
    c.im.alpha_composite(st); c.refresh(); d = c.d
    for gx in range(0, 12):
        for gy in range(0, 12):
            r = max(0, 11 - (gx + gy) * 0.5)
            if r > 1: d.ellipse(P(W - 80 - gx * 30 - r, 1260 - gy * 30 - r, W - 80 - gx * 30 + r, 1260 - gy * 30 + r), fill=(0, 0, 0, 90))
    c.logo(134, 100, 30); c.text((186, 100), "OPERAÇÃO SIGILO", 32, WHITE, "lm", True); c.text((W - 100, 100), "MAIO • 2021", 28, BLACK, "rm", True)
    cx, cy, R = 540, 330, 200; d.ellipse(P(cx - R, cy - R, cx + R, cy + R), fill=BLACK + (255,)); d.ellipse(P(cx - R + 18, cy - R + 18, cx + R - 18, cy + R - 18), outline=WHITE + (255,), width=5 * K)
    c.text((cx, cy - 20), "5", 310, WHITE, "mm"); c.text((cx, cy + 140), "DIAS SEM OLEODUTO", 30, CREAM, "mm", True)
    d.rounded_rectangle(P(100, 620, 980, 740), radius=60 * K, fill=BLACK + (255,)); d.rounded_rectangle(P(100, 638, 980, 722), radius=42 * K, fill=(70, 12, 18, 255))
    for x in (260, 820): d.rounded_rectangle(P(x - 20, 595, x + 20, 765), radius=8 * K, fill=CREAM + (255,))
    d.ellipse(P(540 - 72, 680 - 72, 540 + 72, 680 + 72), fill=WHITE + (255,), outline=BLACK, width=9 * K); d.line(P(504, 644, 576, 716), fill=RED + (255,), width=13 * K); d.line(P(576, 644, 504, 716), fill=RED + (255,), width=13 * K)
    sz = c.fit("OLEODUTO", 190, 880); c.text((100, 1000), "OLEODUTO", sz, WHITE, "ls", shadow=True); c.text((100, 1170), "PARADO", sz, WHITE, "ls", shadow=True)
    c.stamp("RESGATE PAGO", 800, 1232, 420, 88, -5, 46, fill=BLACK); d = c.d
    d.rectangle(P(100, 1215, 420, 1233), fill=BLACK + (255,)); c.text((100, 1262), "COLONIAL PIPELINE", 30, BLACK, "lm", True)
    c.grain(); return c.save("colonial")

MAKERS = {"bets": make_bets, "stuxnet": make_stuxnet, "colonial": make_colonial}
def make(name): return MAKERS[name]()

def prepend(name, secs=0.3, trocar=False):
    """capa nos primeiros 0,3s: o resto (vídeo e áudio) entra depois dela. trocar=True remove a capa antiga antes."""
    cap = make(name); src = os.path.join(OUT, f"{name}-FINAL.mp4"); tmp = os.path.join(OUT, f"{name}-com-capa.mp4")
    if trocar:
        base = os.path.join(OUT, f"{name}-sem-capa.mp4")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(secs), "-i", src, "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", base], check=True)
        os.replace(base, src)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-framerate", "30", "-t", str(secs), "-i", cap, "-f", "lavfi", "-t", str(secs), "-i", "anullsrc=r=44100:cl=stereo", "-i", src, "-filter_complex",
        f"[0:v]scale=720:1280,fps=30,format=yuv420p,setsar=1[cv];[2:v]fps=30,format=yuv420p,setsar=1[mv];[1:a]aformat=sample_rates=44100:channel_layouts=stereo[ca];[2:a]aformat=sample_rates=44100:channel_layouts=stereo[ma];[cv][ca][mv][ma]concat=n=2:v=1:a=1[v][a]",
        "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", tmp], check=True)
    os.replace(tmp, src); print("ok", src)

if __name__ == "__main__":
    name = sys.argv[1]
    if len(sys.argv) > 2 and sys.argv[2] == "--so-capa": print(make(name))
    elif len(sys.argv) > 2 and sys.argv[2] == "--trocar": prepend(name, trocar=True)
    else: prepend(name)
