"""Abertura fixa de todos os capítulos de Gibilândia City (vinheta de 8 s, desenho e música).

A cidade passa e o rufar de caixa termina no SELO do episódio, que bate primeiro, lá em cima (estilo
quadrinho POW, como o nome do Tito, com borda branca de adesivo), junto com o "TA-DÁ!". Então o carrinho
vermelho da Dona Gibi atravessa (ela espiando de binóculo) e as letras de GIBILÂNDIA pulam, uma por
colcheia da música, bem por onde ela passa. Por fim, o CITY: cada letra é um adesivo recortado separado,
de uma cor, colado um depois do outro com a buzina de palhaço.

Só o selo muda de um capítulo para o outro: abertura(numero, titulo).
A música (jingle) é sempre a mesma e fica guardada em studio/gibilandia/abertura/vinheta.wav.

Uso: python3 gibilandia_abertura.py   -> grava a vinheta.wav e uma prévia do selo
"""
import math
import os
import sys
import wave

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402
from PIL import Image, ImageDraw, ImageFilter  # noqa: E402
import gibilandia_canal as gc  # noqa: E402
import gibilandia_ep01 as ep  # noqa: E402
import gibilandia_ep01_anim as an  # noqa: E402
import gibilandia_textos as gt  # noqa: E402
from gibilandia_personagens import INK, peca  # noqa: E402

W, H, SR = 1920, 1080, 44100
AQUI = os.path.dirname(os.path.abspath(__file__))
PASTA = os.path.join(AQUI, "..", "gibilandia", "abertura")
BPM = 150
BEAT = 60 / BPM          # 0,4 s
T_LETRA0 = 1.6           # primeira letra no começo do compasso 2
COLCHEIA = BEAT / 2      # uma letra por colcheia
T_SELO = 1.2             # TA-DÁ! (o rufar termina aqui)
T_CITY = 4.6             # buzina de palhaço; uma letra do CITY a cada 0,12 s
DUR = 8.0


# ---------------- desenho ----------------

def city_recortado(size=130):
    """CITY com as letras separadas: cada uma é um adesivo recortado (cor própria, borda branca, sombra)."""
    cores = [(240, 70, 60), (58, 111, 240), (255, 190, 30), (60, 170, 90)]
    angs = [8, -6, 5, -9]
    out = []
    for ch, c, a in zip("CITY", cores, angs):
        im = gc.adesivo(ch, size, cor=c, branco=14, angle=a)
        out.append(im.crop(im.getbbox()))
    return out


def selo_episodio(numero, titulo, size=96, cores=((230, 40, 50), (255, 214, 40), (250, 150, 30), (255, 240, 120)), linha=0.93, topo="EPISÓDIO {n}", sobra=False):
    """Selo do episódio: explosão de quadrinho (amarelo e vermelho), letras Bangers com contorno preto,
    borda branca de adesivo. Título comprido quebra em duas linhas."""
    f1, f2 = gt.F("bangers", int(size * 0.55)), gt.F("bangers", size)
    l1 = topo.format(n=numero)
    pal = titulo.upper().split()
    linhas = [" ".join(pal)]
    if len(linhas[0]) > 14:  # divide no ponto que deixa as duas linhas mais parecidas
        k = min(range(1, len(pal)), key=lambda i: abs(len(" ".join(pal[:i])) - len(" ".join(pal[i:]))))
        linhas = [" ".join(pal[:k]), " ".join(pal[k:])]
    tmp = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    w = max([tmp.textlength(l1, font=f1)] + [tmp.textlength(l, font=f2) for l in linhas])
    alt = size * 0.98 + size * linha * len(linhas)
    if sobra:  # fundo bem maior que o texto, com sobra dos lados (tela final)
        rx, ry = w / 2 * 1.6 + size * 0.7, alt / 2 * 1.22 + size * 0.5  # comprido, não alto
    else:  # abertura: do tamanho aprovado
        rx, ry = w / 2 + size * 0.8, alt / 2 + size * 0.75
    pad = 60
    im = Image.new("RGBA", (int(2 * rx + 2 * pad), int(2 * ry + 2 * pad)))
    c = (im.width / 2, im.height / 2)
    pts = [(c[0] + math.cos(i / 36 * 2 * math.pi) * rx * (1 if i % 2 == 0 else 0.86),
            c[1] + math.sin(i / 36 * 2 * math.pi) * ry * (1 if i % 2 == 0 else 0.80)) for i in range(36)]
    m = Image.new("L", im.size)
    ImageDraw.Draw(m).polygon(pts, fill=255)
    borda = m.filter(ImageFilter.MaxFilter(29))
    sombra = Image.new("RGBA", im.size, (0, 0, 0, 0))
    sombra.putalpha(borda.point(lambda v: v * 0.35))
    im.alpha_composite(sombra.transform(im.size, Image.AFFINE, (1, 0, -10, 0, 1, -12)))
    branco = Image.new("RGBA", im.size, (255, 255, 255, 255))
    branco.putalpha(borda)
    im.alpha_composite(branco)
    d = ImageDraw.Draw(im)
    d.polygon(pts, fill=cores[0], outline=INK, width=7)
    pts2 = [(c[0] + (x - c[0]) * 0.82, c[1] + (y - c[1]) * 0.80) for x, y in pts]
    d.polygon(pts2, fill=cores[1])
    for i in range(24):
        a = i / 24 * 2 * math.pi
        d.line([(c[0] + math.cos(a) * rx * 0.66, c[1] + math.sin(a) * ry * 0.66),
                (c[0] + math.cos(a) * rx * 0.78, c[1] + math.sin(a) * ry * 0.76)], fill=cores[2], width=6)
    y = c[1] - alt / 2 + size * 0.3
    itens = [(l1, f1, cores[3], size * 0.98)] + [(l, f2, (255, 255, 255), size * linha) for l in linhas]
    for txt, f, cor, h in itens:
        yc = y + h / 2 - size * 0.05
        sw = max(5, f.size // 12)
        d.text((c[0] + 5, yc + 6), txt, font=f, fill=INK, anchor="mm", stroke_width=sw, stroke_fill=INK)
        d.text((c[0], yc), txt, font=f, fill=cor, anchor="mm", stroke_width=sw, stroke_fill=INK)
        y += h
    return im.rotate(-5, resample=Image.BICUBIC, expand=True)


def panorama(larg):
    """Faixa longa da cidade para a câmera passar: prédios e casinhas coloridas, calçada e asfalto."""
    img = Image.new("RGBA", (larg, H))
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / H
        d.line([(0, y), (larg, y)], fill=(int(88 + 60 * t), int(172 + 34 * t), int(236 + 10 * t)))
    rng = np.random.default_rng(12)
    cores = [(170, 140, 220), (240, 150, 190), (120, 196, 140), (250, 204, 70), (120, 180, 230), (250, 160, 90), (240, 110, 110)]
    x, k = -40, 0
    while x < larg:
        lg = int(rng.integers(300, 440))
        cor = cores[k % len(cores)]
        if k % 3 == 2:  # casinha com porta e janela
            d.rectangle([x, 430, x + lg, ep.CHAO], fill=cor, outline=INK, width=8)
            d.polygon([(x - 20, 440), (x + lg / 2, 330), (x + lg + 20, 440)], fill=(200, 90, 70), outline=INK)
            d.line([(x - 20, 440), (x + lg / 2, 330), (x + lg + 20, 440)], fill=INK, width=7)
            cx = x + lg * 0.68
            d.rectangle([cx - 80, ep.CHAO - 360, cx + 80, ep.CHAO], fill=(150, 90, 50), outline=INK, width=6)
            d.rectangle([x + 40, 520, x + 150, 640], fill=(150, 205, 235), outline=INK, width=6)
        else:
            ep.predio(d, x, lg, cor, topo=int(rng.integers(380, 520)))
        x += lg + int(rng.integers(0, 30))
        k += 1
    chao = ep.CHAO
    d.rectangle([0, chao, larg, chao + 40], fill=(214, 210, 200), outline=INK, width=5)
    for xx in range(0, larg, 320):
        d.line([(xx, chao), (xx, chao + 40)], fill=INK, width=3)
    d.rectangle([0, chao + 40, larg, H], fill=(80, 82, 96), outline=INK, width=5)
    for xx in range(30, larg, 260):
        d.rectangle([xx, H - 50, xx + 140, H - 38], fill=(255, 220, 90))
    return img


def carro_dona(giro=0.0):
    """Carrinho vermelho com a Dona Gibi na janela, de binóculo nos olhos. Devolve (imagem, ponto das rodas no chão)."""
    L = Image.new("RGBA", (900, 640))
    base = 600
    peca(L, lambda m: m.chord([150, 10, 760, 650], 180, 360, fill=255), (170, 214, 240), ow=8)
    # a Dona de perfil (virada para a frente do carro, para a direita), olhando de binóculo
    LIL, ROSA, PELE, PELE2 = (204, 196, 222), (240, 120, 160), (240, 196, 165), (236, 188, 156)
    peca(L, lambda m: m.ellipse([395, 300, 555, 420], fill=255), (64, 168, 168))           # ombro (casaquinho)
    peca(L, lambda m: m.rectangle([455, 270, 505, 330], fill=255), PELE)                   # pescoço
    peca(L, lambda m: m.ellipse([360, 120, 510, 300], fill=255), LIL)                       # cabelo de trás
    peca(L, lambda m: m.ellipse([405, 40, 495, 130], fill=255), LIL)                        # coque
    for x, y in ((420, 46), (470, 34)):                                                      # bobes
        peca(L, lambda m, x=x, y=y: m.rounded_rectangle([x - 26, y - 15, x + 26, y + 15], 12, fill=255), ROSA)
    peca(L, lambda m: m.ellipse([425, 135, 585, 300], fill=255), PELE)                      # rosto
    peca(L, lambda m: m.ellipse([568, 200, 604, 236], fill=255), PELE)                      # nariz
    peca(L, lambda m: [m.ellipse([x - 38, y - 30, x + 38, y + 30], fill=255) for x, y in ((420, 150), (470, 128), (530, 135))], LIL)  # franja
    peca(L, lambda m: m.ellipse([430, 205, 466, 250], fill=255), PELE2)                     # orelha
    d = ImageDraw.Draw(L)
    d.ellipse([440, 248, 456, 264], fill=(252, 250, 244), outline=INK, width=3)             # brinco de pérola
    d.ellipse([505, 238, 545, 262], fill=(246, 160, 150))                                   # bochecha
    d.chord([548, 250, 588, 280], 0, 180, fill=(204, 36, 64), outline=INK, width=4)        # boca, sorrisinho
    d.ellipse([538, 270, 546, 278], fill=(90, 50, 40))                                      # a pinta
    d.line([(455, 196), (540, 196)], fill=(214, 40, 48), width=7)                           # haste dos óculos
    # o binóculo: os canos saem do olho para a frente; o de trás aparece um pouco mais alto
    ey = 196
    for dy, cor in ((-16, (60, 60, 68)), (10, (40, 40, 48))):
        y = ey + dy
        peca(L, lambda m, y=y: m.rounded_rectangle([540, y - 18, 660, y + 18], 10, fill=255), cor, ow=5)
        peca(L, lambda m, y=y: m.ellipse([646, y - 22, 674, y + 22], fill=255), (110, 170, 220), ow=5)
        ImageDraw.Draw(L).ellipse([653, y - 14, 662, y - 4], fill=(240, 250, 255))
    peca(L, lambda m: m.rounded_rectangle([586, 214, 628, 246], 12, fill=255), PELE, ow=4)  # a mão segurando
    # o vidro: um azul clarinho transparente por cima da Dona, com um brilho
    vidro = Image.new("L", L.size)
    ImageDraw.Draw(vidro).chord([150, 10, 760, 650], 180, 360, fill=60)
    brilho = Image.new("RGBA", L.size, (215, 238, 252, 255))
    brilho.putalpha(vidro)
    L.alpha_composite(brilho)
    d = ImageDraw.Draw(L)
    d.arc([210, 60, 700, 600], 200, 235, fill=(255, 255, 255), width=14)
    d.chord([150, 10, 760, 650], 180, 360, outline=INK, width=8)
    peca(L, lambda m: m.rounded_rectangle([20, 330, 880, 560], 90, fill=255), (232, 70, 70), ow=8)
    d = ImageDraw.Draw(L)
    d.line([(330, 360), (330, 470)], fill=INK, width=5)
    d.rounded_rectangle([330, 400, 380, 416], 6, fill=(250, 240, 230), outline=INK, width=3)
    d.ellipse([835, 400, 875, 440], fill=(255, 230, 120), outline=INK, width=4)
    d.rectangle([20, 470, 880, 500], fill=(250, 248, 240), outline=INK, width=4)
    for wx in (210, 700):
        cy = base - 70
        d.ellipse([wx - 85, base - 155, wx + 85, base + 15], fill=INK)
        d.ellipse([wx - 40, cy - 40, wx + 40, cy + 40], fill=(200, 200, 210), outline=(60, 60, 70), width=4)
        for j in range(3):
            a = giro + j * 2 * math.pi / 3
            d.line([(wx, cy), (wx + 34 * math.cos(a), cy + 34 * math.sin(a))], fill=(90, 90, 100), width=6)
    L = L.resize((int(L.width * 0.72), int(L.height * 0.72)), Image.LANCZOS)
    return L, (int(450 * 0.72), int((base + 15) * 0.72))


def cola_pop(img, peca_img, t, cx, cy):
    s = an.pop(t)
    if s <= 0.02:
        return
    p = peca_img if abs(s - 1) < 1e-3 else peca_img.resize((max(1, int(peca_img.width * s)), max(1, int(peca_img.height * s))), Image.BICUBIC)
    img.paste(p, (int(cx - p.width / 2), int(cy - p.height / 2)), p)


MODELOS_SELO = ("placa", "etiqueta")  # os dois modelos aprovados pela dona (13/12/2026)


def selo_modelo(modelo, numero, titulo):
    """Selo do episódio num dos modelos aprovados: "placa" (placa de rua verde) ou "etiqueta" (etiqueta rosa)."""
    import gibilandia_selo_opcoes as so  # aqui dentro para não dar import circular
    fn = {"placa": so.placa_rua, "etiqueta": so.etiqueta}[modelo]
    return so.ajusta(fn(numero, titulo))


def abertura(numero, titulo, selo=None, pos_selo=None, modelo=None):
    """Devolve f(t, dur) que desenha a abertura, e a duração. A música é a vinheta() (som "vinheta")."""
    vel = 230
    pano = panorama(W + int(vel * DUR) + 200)
    letras = "GIBILÂNDIA"
    pecas_l = [gc.lettering(c, 170, stroke=15, shadow=15, angle=0) for c in letras]
    junta = 62
    x0 = 960 - sum(pl.width - junta for pl in pecas_l) / 2
    pos_l = []
    for pl in pecas_l:
        cx = x0 + pl.width / 2
        pos_l.append((cx, 400 - (cx - 960) * 0.07))
        x0 += pl.width - junta
    tempos = [T_LETRA0 + i * COLCHEIA for i in range(len(letras))]
    city = city_recortado()
    if selo is None and modelo is not None:
        selo = selo_modelo(modelo, numero, titulo)
        pos_selo = pos_selo or "g"  # os modelos ficam no começo do G, em cima do telhado da primeira casa
    selo = selo if selo is not None else selo_episodio(numero, titulo, size=104)
    if pos_selo is None:
        pos_selo = (960, 175)
    elif pos_selo == "g":  # no começo do G, em cima do telhado da primeira casa (pedido da dona)
        pos_selo = (pos_l[0][0] - 60 + selo.width / 2, pos_l[0][1] - 95 - selo.height / 2)
    # o carro passa por cada letra na hora dela (pontos da trajetória na tela)
    pts = [(0.0, -520.0), (T_LETRA0 - 0.05, pos_l[0][0])] + [(tempos[i] + 0.01, pos_l[i][0]) for i in range(1, len(letras))] + [(T_CITY + 0.2, 2400.0)]

    def x_carro(t):
        for (ta, xa), (tb, xb) in zip(pts, pts[1:]):
            if t <= tb:
                k = (t - ta) / (tb - ta)
                if ta == 0.0:
                    k = an.ease_out(k)
                return xa + (xb - xa) * k
        return None
    carros = {}

    def f(t, d):
        off = int(vel * t)
        img = pano.crop((off, 0, off + W, H))
        xc = x_carro(t)
        if xc is not None:
            g = round(-(off + xc) / 85, 1)
            if g not in carros:
                carros[g] = carro_dona(g)
            car, (ax, ay) = carros[g]
            quica = int(round(4 * math.sin(t * 2 * math.pi * 3)))
            img.alpha_composite(car, (int(xc - ax), int(ep.CHAO + 140 - ay + quica)))
        img = ep.acabamento(img)
        # selo antes das letras: o acento do Â fica por cima dele
        tremor = int(8 * math.sin(t * 70) * math.exp(-(t - T_SELO) * 8)) if t > T_SELO else 0
        cola_pop(img, selo, t - T_SELO, pos_selo[0] + tremor, pos_selo[1])
        for i, pl in enumerate(pecas_l):
            cola_pop(img, pl, t - tempos[i], *pos_l[i])
        x = 1440 - sum(pl.width - 4 for pl in city) / 2
        for k, pl in enumerate(city):
            cola_pop(img, pl, t - T_CITY - 0.12 * k, x + pl.width / 2, 560 + (k % 2) * 16)
            x += pl.width - 4
        return img
    return f, DUR


# ---------------- música (vinheta fixa) ----------------

def _hz(m):
    return 440 * 2 ** ((m - 69) / 12)


def _t(d):
    return np.arange(int(d * SR)) / SR


def kazoo(m, d, glide=0.0):
    """Kazoo: dente de serra com vibrato e zumbido (o som de quem canta no pente)."""
    t = _t(d)
    f = _hz(m) * (2 ** (glide * t / d / 12)) * (1 + 0.012 * np.sin(2 * np.pi * 6 * t))
    fase = 2 * np.pi * np.cumsum(f) / SR
    s = 2 * ((fase / (2 * np.pi)) % 1) - 1
    s = np.tanh(2.5 * s) + 0.25 * np.sin(fase * 7) * (0.5 + 0.5 * np.sin(2 * np.pi * 31 * t))
    return 0.5 * s * np.clip(t / 0.02, 0, 1) * np.clip((d - t) / 0.04, 0, 1)


def tuba(m, d=0.3):
    t = _t(d)
    fase = 2 * np.pi * np.cumsum(_hz(m) * (1 - 0.02 * t / d)) / SR
    s = np.sin(fase) + 0.5 * np.sin(2 * fase) + 0.25 * np.sin(3 * fase)
    return s * np.clip(t / 0.015, 0, 1) * np.exp(-t * 6)


def xilo(m, d=0.35):
    t = _t(d)
    f = _hz(m)
    return (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * 4 * f * t) * np.exp(-t * 40)) * np.exp(-t * 10)


def caixa_clara(d=0.12, rng=None):
    t = _t(d)
    rng = rng or np.random.default_rng(3)
    return (0.6 * rng.standard_normal(len(t)) + 0.5 * np.sin(2 * np.pi * 190 * t)) * np.exp(-t * 30)


def prato(d=1.6):
    t = _t(d)
    r = np.random.default_rng(8).standard_normal(len(t))
    r = np.diff(r, prepend=0)
    return 0.5 * r * np.exp(-t * 2.5)


def buzina_palhaco():
    """Fom-fom! de buzina de borracha: dois apertos, o segundo mais agudo."""
    out = np.zeros(int(0.6 * SR))
    for t0, m in ((0.0, 62), (0.22, 66)):
        t = _t(0.18)
        f = _hz(m) * (1 + 0.5 * np.exp(-t * 30)) * (1 + 0.03 * np.sin(2 * np.pi * 40 * t))
        fase = 2 * np.pi * np.cumsum(f) / SR
        s = np.tanh(4 * np.sin(fase)) * np.clip(t / 0.01, 0, 1) * np.clip((0.18 - t) / 0.04, 0, 1)
        i = int(t0 * SR)
        out[i:i + len(s)] += s
    return 0.5 * out


def apito_sobe(d=1.2):
    """Apito de êmbolo subindo (fiiiiu!), o carrinho entrando."""
    t = _t(d)
    f = 500 + 1500 * (t / d) ** 1.4
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * (1 + 0.1 * np.sin(2 * np.pi * 8 * t))
    return 0.35 * s * np.clip(t / 0.05, 0, 1) * np.clip((d - t) / 0.08, 0, 1)


def boing():
    t = _t(0.5)
    f = 180 * (1 + 0.9 * np.exp(-t * 6) * np.sin(2 * np.pi * 9 * t))
    return 0.5 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 5)


def tada(acorde=(60, 64, 67, 72)):
    """TA-DÁ! dos metais: um toque curtinho e um longo."""
    out = np.zeros(int(1.4 * SR))
    for t0, d in ((0.0, 0.12), (0.2, 1.1)):
        t = _t(d)
        s = 0
        for m in acorde:
            fase = 2 * np.pi * np.cumsum(_hz(m) * (1 + 0.004 * np.sin(2 * np.pi * 5 * t))) / SR
            s = s + np.tanh(1.8 * np.sin(fase)) + 0.3 * np.sin(2 * fase)
        s = s * np.clip(t / 0.02, 0, 1) * np.clip((d - t) / 0.15, 0, 1)
        i = int(t0 * SR)
        out[i:i + len(s)] += s
    return 0.18 * out


def vinheta():
    """A música da abertura, sempre a mesma (8 s, 150 bpm, dó maior)."""
    a = np.zeros(int((DUR + 1.5) * SR))

    def poe(s, t0, g=1.0):
        i = int(t0 * SR)
        a[i:i + len(s)] += g * s[: len(a) - i]
    rng = np.random.default_rng(4)
    # compasso 1: rufar de caixa crescendo e o apito subindo (o carrinho entra)
    for k in range(int(T_SELO / (BEAT / 4))):
        poe(caixa_clara(0.1, rng), k * BEAT / 4, 0.08 + 0.3 * k * BEAT / 4 / T_SELO)
    poe(apito_sobe(1.0), T_SELO + 0.4, 0.6)  # o carrinho entrando
    # compassos 2 a 5: oom-pah de tuba e caixa no contratempo
    baixo = [48, 43, 48, 43, 41, 48, 41, 48, 43, 50, 43, 47, 48, 43, 48, None]
    for b, m in enumerate(baixo):
        tb = T_LETRA0 + b * BEAT
        if tb >= DUR - 0.4:
            break
        if m:
            poe(tuba(m), tb, 0.35)
        poe(caixa_clara(0.08, rng), tb + BEAT / 2, 0.18)
    # as letras: xilofone subindo a escala, uma nota por letra
    for i, m in enumerate([72, 74, 76, 77, 79, 81, 83, 84, 86, 88]):
        poe(xilo(m), T_LETRA0 + i * COLCHEIA, 0.5)
    # o tema no kazoo (resposta depois das letras)
    tema = [(67, 0.5), (72, 0.5), (71, 0.25), (72, 0.25), (74, 0.5)]
    tt = T_LETRA0 + 10 * COLCHEIA
    for m, nb in tema:
        poe(kazoo(m, nb * BEAT * 0.9), tt, 0.5)
        tt += nb * BEAT
    poe(buzina_palhaco(), T_CITY, 0.7)          # CITY: fom-fom!
    for k in range(4):
        poe(xilo(84 + 3 * k, 0.2), T_CITY + 0.12 * k, 0.25)
    poe(tada(), T_SELO, 1.0)                     # o selo bate na tela
    poe(prato(), T_SELO + 0.2, 0.35)
    poe(boing(), T_SELO + 0.05, 0.5)
    # final: kazoo fazendo a escadinha e o "plim"
    fim = [(76, 0.5), (74, 0.5), (72, 0.5), (67, 0.5), (72, 1.0)]
    tt = T_CITY + 0.8
    for m, nb in fim:
        poe(kazoo(m, nb * BEAT * 0.85, glide=-1 if nb == 1.0 else 0), tt, 0.45)
        tt += nb * BEAT
    poe(xilo(96, 0.6), tt - 0.1, 0.4)
    a = a[: int(DUR * SR)]
    a *= np.clip((DUR - np.arange(len(a)) / SR) / 0.3, 0, 1)
    return (0.9 * a / np.abs(a).max()).astype(np.float32)


def main():
    os.makedirs(PASTA, exist_ok=True)
    v = vinheta()
    with wave.open(os.path.join(PASTA, "vinheta.wav"), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((v * 32767).astype(np.int16).tobytes())
    selo_episodio(1, "A casa 12").save(os.path.join(PASTA, "selo-ep01.png"))
    print("ok")


if __name__ == "__main__":
    main()
