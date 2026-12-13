"""Gibilândia City, episódio 1 "O caminhão de mudança": o episódio inteiro, animado (1920x1080, 24 fps).

Tudo desenhado em código. As vozes são as falas gravadas por gibilandia_ep01_vozes.py
(studio/gibilandia/ep01/vozes/falas/fNN.wav, uma por fala do roteiro).

Como funciona:
- O episódio é uma lista de PLANOS (um enquadramento cada). Cada plano tem um fundo, os atores e as falas.
- Cada plano dura o tempo das suas falas; a boca de quem fala mexe pelo volume da voz e o balão pula
  quando a fala começa. Entre uma cena e outra, a página nova entra deslizando (como no trailer);
  dentro da mesma cena (campo e contracampo) o corte é seco.
- Os cartões dos moradores são os mesmos do trailer (aprovados pela dona).
- Sons e música feitos por código. A renderização usa os 4 núcleos (um pedaço do vídeo em cada).

Uso: python3 gibilandia_ep01_episodio.py <saida.mp4> [--ate SEGUNDOS] [--quadro SEGUNDO arquivo.png]
"""
import math
import os
import subprocess
import sys
import wave
from multiprocessing import Process

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402
from PIL import Image, ImageDraw, ImageFont  # noqa: E402
import gibilandia_canal as gc  # noqa: E402
import gibilandia_ep01 as ep  # noqa: E402
import gibilandia_ep01_anim as an  # noqa: E402
import gibilandia_ep01_vozes as vz  # noqa: E402
import gibilandia_fundos as gf  # noqa: E402
import gibilandia_personagens as gp  # noqa: E402
import gibilandia_trailer as tr  # noqa: E402
import gibilandia_trailer_anim as ta  # noqa: E402
from gibilandia_personagens import INK, peca, pessoa  # noqa: E402

W, H, FPS, SR = 1920, 1080, 24, 44100
CHAO = ep.CHAO + 10
VEL_VOZ = 1.2  # falas 20% mais rápidas, sem mudar o tom (pedido da dona no teste)
GAP = 0.28  # respiro entre uma fala e a seguinte
SLIDE = 0.25
FONT_B = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
FALAS = {f[0]: f for f in vz.falas()}  # n -> (n, cena, quem, texto_tela, texto_falado)


# ---------------- vozes ----------------

_VOZ = {}


def voz(n):
    """Fala n já acelerada e em 44,1 kHz (float32)."""
    if n not in _VOZ:
        cam = os.path.join(vz.FALAS_DIR, f"f{n:02d}.wav")
        r = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", cam, "-filter:a", f"atempo={VEL_VOZ}" if FALAS[n][2] != "pipoca" else "anull",
                            "-ar", str(SR), "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True)
        x = np.frombuffer(r.stdout, np.float32).copy()
        on = np.flatnonzero(np.abs(x) > 0.02 * max(1e-3, np.abs(x).max()))
        if len(on):
            x = x[max(0, on[0] - int(0.03 * SR)): on[-1] + int(0.1 * SR)]
        _VOZ[n] = 0.85 * x / max(1e-3, np.abs(x).max())
    return _VOZ[n]


def dur(n):
    return len(voz(n)) / SR


_NIVEIS = {}


def nivel(n, t):
    """Volume (0 a 1) da fala n no instante t (segundos desde o começo da fala)."""
    if n not in _NIVEIS:
        v = voz(n)
        passo = SR // 24
        pico = max(1e-3, float(np.abs(v).max()))
        _NIVEIS[n] = [float(np.sqrt(np.mean(v[i:i + passo] ** 2))) / pico for i in range(0, len(v), passo)]
    k = int(t * 24)
    nv = _NIVEIS[n]
    return nv[k] if 0 <= k < len(nv) else 0.0


def boca_de(n, t):
    t = math.floor(t * 12) / 12  # troca de boca no máximo 12 vezes por segundo, como desenho animado
    v = nivel(n, t)
    if v < 0.06:
        return "fechada"
    return "aberta" if v > 0.22 else "meia"


# ---------------- peças ----------------

def camada(desenho):
    L = Image.new("RGBA", (W, H))
    desenho(L)
    return L


def ease(t):
    return an.ease_out(t)


def cabeca_dona(boca):
    def f(img, hc, s):
        k = 0.58 * s
        crop = ep.dona_img(boca).crop((180, 440, 900, 1205))
        crop = crop.resize((int(crop.width * k), int(crop.height * k)), Image.LANCZOS)
        img.alpha_composite(crop, (int(hc[0] - (540 - 180) * k), int(hc[1] + 118 * s - (1180 - 440) * k)))
    return f


BOCA_DONA = {"fechada": "sorriso", "meia": "meia", "aberta": "aberta"}


def ficha_dona(pose=("segura", "segura"), objeto=None):
    def f(b):
        d = ep.dona(pose, objeto)
        d["cabeca_img"] = cabeca_dona(BOCA_DONA[b])
        return d
    return f


def ficha(base, **kw):
    """Ficha de personagem com a boca trocando: fechada = a boca normal dele; meia = 'o'; aberta = 'aberta'."""
    def f(b):
        d = dict(base, **kw)
        if b == "meia":
            d["boca"] = "o"
        elif b == "aberta":
            d["boca"] = "aberta"
        return d
    return f


def caixa(rotulo=None, cor=(206, 160, 100), larg=78, alt=150):
    """Caixa de mudança nos braços (com fita e um rótulo opcional)."""
    def f(img, X, Y, s):
        peca(img, lambda m: m.rectangle([X(-larg), Y(-300 - alt / 2), X(larg), Y(-300 + alt / 2)], fill=255), cor)
        d = ImageDraw.Draw(img)
        d.line([(X(0), Y(-300 - alt / 2)), (X(0), Y(-300 + alt / 2))], fill=(160, 120, 70), width=int(12 * s))
        if rotulo:
            fnt = ImageFont.truetype(FONT_B, int(26 * s))
            d.rectangle([X(-62), Y(-286), X(62), Y(-250)], fill=(255, 255, 255), outline=INK, width=max(2, int(3 * s)))
            d.text((X(0), Y(-268)), rotulo, font=fnt, fill=(220, 40, 40), anchor="mm")
    return f


def onomatopeia(texto, size=130, cor=(255, 220, 60), angulo=8):
    return gc.lettering(texto, size, fill=cor, stroke=max(6, size // 12), shadow=max(6, size // 12), angle=angulo)


def cola_pop(img, peca_img, t, cx, cy):
    """Cola uma peça (já recortada) pulando em volta do centro (cx, cy)."""
    s = an.pop(t)
    if s <= 0.02:
        return
    p = peca_img if abs(s - 1) < 1e-3 else peca_img.resize((max(1, int(peca_img.width * s)), max(1, int(peca_img.height * s))), Image.BICUBIC)
    img.alpha_composite(p, (int(cx - p.width / 2), int(cy - p.height / 2))) if (
        cx - p.width / 2 >= 0 and cy - p.height / 2 >= 0 and cx + p.width / 2 <= W and cy + p.height / 2 <= H) else \
        img.paste(p, (int(cx - p.width / 2), int(cy - p.height / 2)), p)


# ---------------- atores ----------------

class Ator:
    """Personagem num plano. ficha(boca) devolve a ficha do gp.pessoa; ou sprites(boca) devolve (imagem, (x, y)).
    mov(t) devolve (dx, dy) ou None (fora de cena)."""

    def __init__(self, quem, ficha=None, x=0, chao=CHAO, s=0.62, atras=None, frente=None, mov=None, sprites=None, respira=True):
        self.quem, self.ficha, self.x, self.chao, self.s = quem, ficha, x, chao, s
        self.atras, self.frente, self.mov, self._sprites = atras, frente, mov, sprites
        self.respira = respira
        self.cache = {}

    def sprite(self, b):
        if b not in self.cache:
            if self._sprites:
                self.cache[b] = self._sprites(b)
            else:
                L = Image.new("RGBA", (W + 1200, H + 400))
                ox, oy = 600, 200
                X = lambda x: ox + self.x + x * self.s  # noqa: E731
                Y = lambda y: oy + self.chao + y * self.s  # noqa: E731
                if self.atras:
                    self.atras(L, X, Y, self.s)
                pessoa(L, ox + self.x, oy + self.chao, self.s, self.ficha(b))
                if self.frente:
                    self.frente(L, X, Y, self.s)
                bb = L.getbbox()
                self.cache[b] = (L.crop(bb), (bb[0] - ox, bb[1] - oy))
        return self.cache[b]

    def cabeca(self):
        return (self.x, self.chao - 600 * self.s)


# ---------------- planos ----------------

class Plano:
    def __init__(self, fundo, atores=(), corte="slide", pre=0.35, zoom=None, musica=1.0):
        self._fundo = fundo  # função que devolve o fundo (RGBA), feita só quando precisa
        self.fundo_img = None
        self.atores = list(atores)
        self.corte, self.zoom, self.musica = corte, zoom, musica
        self.t = pre
        self.falas = []  # (n, t0, quem, balao)
        self.sons = []  # (t, tipo)
        self.extras_antes = []  # f(img, t) antes do acabamento
        self.extras = []  # f(img, t) por cima (depois do acabamento)
        self.marcas = {}

    # montagem da linha do tempo
    def fala(self, n, antes=GAP, balao=None):
        t0 = self.t + antes
        quem = FALAS[n][2]
        self.falas.append((n, t0, quem, balao))
        self.sons.append((t0, ("voz", n)))
        self.t = t0 + dur(n)
        return t0

    def pausa(self, s):
        self.t += s
        return self.t

    def marca(self, nome):
        self.marcas[nome] = self.t
        return self.t

    def som(self, tipo, dt=0.0):
        self.sons.append((self.t + dt, tipo))

    @property
    def duracao(self):
        return self.t + 0.35

    # desenho
    def fala_em(self, t):
        for n, t0, quem, _ in self.falas:
            if t0 <= t < t0 + dur(n):
                return n, t0, quem
        return None

    def fundo(self):
        if self.fundo_img is None:
            self.fundo_img = self._fundo()
        return self.fundo_img

    def balao_de(self, n, quem, balao):
        chave = ("balao", n)
        if chave not in self.marcas:
            texto = FALAS[n][3].upper()
            if balao is None:
                at = next((a for a in self.atores if a.quem == quem), None)
                hx, hy = at.cabeca() if at else (W / 2, 400)
                larg = 520
                cx = min(max(hx, 340), W - 340)
                balao = (cx, 210, (hx, hy - 40), larg, 38)
            cx, cy, ponta, larg, size = balao
            L = camada(lambda L: ep.balao(L, texto, cx, cy, ponta, larg=larg, size=size))
            bb = L.getbbox()
            self.marcas[chave] = (L.crop(bb), ponta, bb)
        return self.marcas[chave]

    def quadro(self, t):
        img = self.fundo().copy()
        atual = self.fala_em(t)
        for a in self.atores:
            dxy = a.mov(t) if a.mov else (0, 0)
            if dxy is None:
                continue
            b = "fechada"
            if atual and atual[2] == a.quem:
                b = boca_de(atual[0], t - atual[1])
            spr, (ox, oy) = a.sprite(b)
            dy = int(round(3 * math.sin(t * 2 * math.pi * 0.8 + a.x * 0.01))) if a.respira else 0
            img.paste(spr, (int(ox + dxy[0]), int(oy + dxy[1] + dy)), spr)
        for e in self.extras_antes:
            e(img, t)
        img = ep.acabamento(img)
        for e in self.extras:
            e(img, t)
        # balão de quem está falando (fica até um pouquinho depois da fala)
        for n, t0, quem, balao in self.falas:
            if quem == "pipoca":
                continue
            if t0 <= t < t0 + dur(n) + 0.25:
                peca_b, ponta, bb = self.balao_de(n, quem, balao)
                s = an.pop(t - t0)
                if s > 0.02:
                    p = peca_b if abs(s - 1) < 1e-3 else peca_b.resize((max(1, int(peca_b.width * s)), max(1, int(peca_b.height * s))), Image.BICUBIC)
                    x = int(ponta[0] + (bb[0] - ponta[0]) * s)
                    y = int(ponta[1] + (bb[1] - ponta[1]) * s)
                    img.paste(p, (x, y), p)
        if self.zoom:
            z, foco = self.zoom(t)
            img = an.zoom(img, z, foco)
        return img


class PlanoFuncao(Plano):
    """Plano desenhado por uma função f(t, dur) pronta (os cartões do trailer, a vinheta, o final)."""

    def __init__(self, f, duracao, corte="slide", musica=1.0, sons=()):
        super().__init__(lambda: None, corte=corte, pre=0, musica=musica)
        self.f, self.t = f, duracao
        self.sons = list(sons)

    @property
    def duracao(self):
        return self.t

    def quadro(self, t):
        return self.f(t, self.t)


# ---------------- cenários ----------------

def fundo_rua(caminhao_x=None, caixas_x=None):
    def f():
        img = Image.new("RGBA", (W, H))
        ep.cena_rua(img, com_caminhao=caminhao_x is not None, caminhao_x=caminhao_x or 0, caixas_x=caixas_x)
        return img
    return f


def fundo_sala():
    """Sala da casa 12: parede com papel listrado, janela com o céu escurecendo, caixas por todo lado e uma cadeira."""
    img = Image.new("RGBA", (W, H), (236, 214, 176, 255))
    d = ImageDraw.Draw(img)
    for x in range(0, W, 90):
        d.rectangle([x, 0, x + 40, 760], fill=(228, 202, 160))
    d.rectangle([0, 760, W, 800], fill=(250, 246, 236), outline=INK, width=5)
    d.rectangle([0, 800, W, H], fill=(176, 120, 76))
    for x in range(-200, W, 160):
        d.line([(x, H), (x + 260, 800)], fill=(150, 98, 60), width=4)
    d.line([(0, 800), (W, 800)], fill=INK, width=6)
    # janela (o tempo está fechando: vai trovejar)
    peca(img, lambda m: m.rectangle([140, 140, 560, 600], fill=255), (250, 248, 240), ow=7)
    peca(img, lambda m: m.rectangle([170, 170, 530, 570], fill=255), (70, 84, 120), ow=5)
    for cx, cy in ((260, 250), (420, 300)):
        ep.nuvem(img, cx, cy, 0.7)
    d = ImageDraw.Draw(img)
    d.line([(350, 170), (350, 570)], fill=INK, width=6)
    d.line([(170, 370), (530, 370)], fill=INK, width=6)
    # quadro torto deixado pelo antigo morador
    quadro = Image.new("RGBA", (220, 170))
    dq = ImageDraw.Draw(quadro)
    dq.rectangle([0, 0, 219, 169], fill=(150, 100, 60), outline=INK, width=6)
    dq.rectangle([20, 20, 199, 149], fill=(200, 230, 210), outline=INK, width=4)
    dq.text((110, 85), "V.", font=ImageFont.truetype(FONT_B, 60), fill=INK, anchor="mm")
    quadro = quadro.rotate(-9, resample=Image.BICUBIC, expand=True)
    img.alpha_composite(quadro, (1500, 180))
    # caixas empilhadas
    rot = ImageFont.truetype(FONT_B, 30)
    for bx, by, bw, bh, txt in ((1380, 560, 220, 200, "COZINHA"), (1600, 600, 200, 160, "LIVROS"), (1460, 400, 180, 160, "FRÁGIL"),
                                (60, 640, 200, 160, "QUARTO"), (240, 680, 180, 120, None), (120, 500, 170, 140, "DVDs")):
        peca(img, lambda m, bx=bx, by=by, bw=bw, bh=bh: m.rectangle([bx, by + 160, bx + bw, by + bh + 160], fill=255), (206, 160, 100))
        d = ImageDraw.Draw(img)
        d.line([(bx + bw / 2, by + 160), (bx + bw / 2, by + bh + 160)], fill=(160, 120, 70), width=10)
        if txt:
            d.text((bx + bw / 2, by + 230), txt, font=rot, fill=(200, 40, 40), anchor="mm")
    # a única cadeira montada
    peca(img, lambda m: m.rectangle([1150, 560, 1310, 600], fill=255), (110, 70, 50))
    peca(img, lambda m: m.rectangle([1150, 380, 1180, 820], fill=255), (110, 70, 50))
    peca(img, lambda m: m.rectangle([1280, 600, 1310, 820], fill=255), (110, 70, 50))
    peca(img, lambda m: m.rectangle([1150, 380, 1300, 420], fill=255), (110, 70, 50))
    return img


def fundo_jardim_crash():
    """Jardim do Seu Orlando no fim do dia: o Pipoca ao lado do vaso da Lurdes quebrado."""
    img = gf.fundo_orlando()
    d = ImageDraw.Draw(img)
    # cacos do vaso e a rosa caída
    for x, y, a in ((780, 975, 10), (850, 990, -20), (700, 990, 35), (900, 972, 60)):
        pts = [(x + 34 * math.cos(math.radians(a + k * 120)), y + 20 * math.sin(math.radians(a + k * 120))) for k in range(3)]
        d.polygon(pts, fill=(200, 100, 60), outline=INK, width=4)
    peca(img, lambda m: m.ellipse([760, 930, 820, 978], fill=255), (220, 40, 60))
    d = ImageDraw.Draw(img)
    d.line([(820, 960), (880, 940)], fill=(70, 150, 70), width=8)
    gp.pipoca(img, 1000, 1000, 0.9, olhando=-1)
    return img


# ---------------- sons ----------------

def efeito(tipo):
    rng = np.random.default_rng(5)
    if tipo in ("pop", "boing", "clique", "ding", "vush"):
        return ta.efeito(tipo)
    if tipo == "buzina":  # BI-BIII do caminhão
        out = np.zeros(int(0.9 * SR), np.float32)
        for t0, d in ((0.0, 0.16), (0.25, 0.55)):
            t = np.arange(int(d * SR)) / SR
            s = sum(np.tanh(3 * np.sin(2 * np.pi * f * t)) for f in (392, 494))
            env = np.clip(t / 0.02, 0, 1) * np.clip((d - t) / 0.05, 0, 1)
            i0 = int(t0 * SR)
            out[i0:i0 + len(t)] += 0.16 * env * s
        return out
    if tipo == "motor":  # caminhão chegando e freando
        d = 2.4
        t = np.arange(int(d * SR)) / SR
        env = np.clip(t / 0.4, 0, 1) * np.clip((2.2 - t) / 0.5, 0, 1)
        s = 0.22 * env * (np.sin(2 * np.pi * 48 * t + 0.6 * np.sin(2 * np.pi * 7 * t)) + 0.5 * np.sin(2 * np.pi * 96 * t))
        r = np.convolve(rng.standard_normal(int(0.35 * SR)), np.ones(12) / 12, mode="same")
        i0 = int(1.7 * SR)
        s[i0:i0 + len(r)] += 0.10 * r * np.hanning(len(r))
        return s.astype(np.float32)
    if tipo == "porta":  # nhééééc
        d = 0.9
        t = np.arange(int(d * SR)) / SR
        f = 180 + 120 * np.sin(2 * np.pi * 1.3 * t) + 40 * rng.standard_normal(len(t)).cumsum() / np.sqrt(len(t))
        fase = 2 * np.pi * np.cumsum(f) / SR
        s = np.sign(np.sin(fase)) * (0.5 + 0.5 * np.sin(2 * np.pi * 37 * t))
        return (0.05 * s * np.clip(t / 0.05, 0, 1) * np.clip((d - t) / 0.2, 0, 1)).astype(np.float32)
    if tipo == "moto":  # buzina fininha bi-bi e o motorzinho
        d = 1.6
        t = np.arange(int(d * SR)) / SR
        s = 0.10 * np.sign(np.sin(2 * np.pi * (85 + 25 * np.clip(t, 0, 1)) * t)) * np.clip(t / 0.2, 0, 1) * np.clip((d - t) / 0.4, 0, 1)
        for t0 in (0.0, 0.18):
            i0, n = int(t0 * SR), int(0.12 * SR)
            tt = np.arange(n) / SR
            s[i0:i0 + n] += 0.12 * np.tanh(3 * np.sin(2 * np.pi * 880 * tt))
        return s.astype(np.float32)
    if tipo == "ploft":  # coisas caindo no chão
        t = np.arange(int(0.35 * SR)) / SR
        s = np.sin(2 * np.pi * (140 - 200 * t) * t) * np.exp(-t * 18) + 0.4 * rng.standard_normal(len(t)) * np.exp(-t * 30)
        return (0.3 * s).astype(np.float32)
    if tipo == "trovao":
        d = 3.0
        r = rng.standard_normal(int(d * SR))
        for _ in range(3):
            r = np.convolve(r, np.ones(40) / 40, mode="same")
        t = np.arange(len(r)) / SR
        env = np.exp(-t * 1.4) * (1 + 0.6 * np.sin(2 * np.pi * 3 * t))
        r = r / np.abs(r).max()
        return (0.55 * r * env * np.clip(t / 0.02, 0, 1)).astype(np.float32)
    if tipo == "crash":  # vaso de barro quebrando
        d = 1.0
        t = np.arange(int(d * SR)) / SR
        s = 0.5 * rng.standard_normal(len(t)) * np.exp(-t * 12)
        for k in range(9):
            t0 = 0.02 + 0.06 * k * rng.random()
            f = rng.uniform(1800, 4200)
            m = t >= t0
            s[m] += 0.25 * np.sin(2 * np.pi * f * (t[m] - t0)) * np.exp(-(t[m] - t0) * 25)
        return (0.45 * s).astype(np.float32)
    if tipo == "sting":  # pá-rá-rá! da vinheta
        out = np.zeros(int(1.2 * SR), np.float32)
        for k, (m, t0) in enumerate(((72, 0.0), (76, 0.12), (79, 0.24), (84, 0.36))):
            n = int((0.8 if k == 3 else 0.14) * SR)
            t = np.arange(n) / SR
            f = 440 * 2 ** ((m - 69) / 12)
            s = (np.sign(np.sin(2 * np.pi * f * t)) * 0.4 + np.sin(2 * np.pi * f * t)) * np.exp(-t * (3 if k == 3 else 14))
            i0 = int(t0 * SR)
            out[i0:i0 + n] += 0.14 * s
        return out
    return np.zeros(1, np.float32)


# ---------------- o episódio ----------------

def episodio():
    P = []
    olha_dir, olha_esq = 1, -1

    # ===== CENA 1: janela da Dona Gibi =====
    fundo1, _, pos1, frente1 = ep.cena1_camadas()
    donas_j = {b: ep.dona_janela(BOCA_DONA[b]) for b in ("fechada", "meia", "aberta")}

    def plano_janela(falas, susto_depois=None, zoom_fim=1.08):
        p = Plano(lambda: fundo1.copy(), [Ator("dona", sprites=lambda b: (donas_j[b], pos1), respira=True)])
        p.extras_antes.append(lambda img, t: img.alpha_composite(frente1))
        for k, (n, bal) in enumerate(falas):
            p.fala(n, balao=bal)
            if susto_depois == n:
                p.pausa(0.3)
                t_buz = p.marca("buzina")
                p.som("buzina")
                bi = onomatopeia("BI-BIII!", 150)
                p.extras.append(lambda img, t, tb=t_buz, bi=bi: cola_pop(img, bi, t - tb, 1500 + int(8 * math.sin(t * 60)) * (t - tb < 0.8), 300) if t - tb < 2.2 else None)
                p.pausa(1.3)
        dd = p.duracao
        p.zoom = lambda t: (1 + (zoom_fim - 1) * ease(t / dd), (1000, 520))
        return p
    bal_j = (1560, 250, (1240, 430), 440, 40)
    P.append(plano_janela([(1, bal_j), (2, bal_j)], susto_depois=2, zoom_fim=1.04))
    p = plano_janela([(3, bal_j), (4, bal_j), (5, bal_j)], zoom_fim=1.18)
    p.corte = "seco"
    P.append(p)

    # ===== VINHETA =====
    rua_vinheta = ep.acabamento(fundo_rua()())
    logo = gc.lettering("GIBILÂNDIA", 170, stroke=15, shadow=15, angle=4)
    city = gc.adesivo("CITY", 100, angle=4)
    epi = tr.etiqueta("EPISÓDIO 1: O CAMINHÃO DE MUDANÇA", 40, angulo=-2)

    def vinheta(t, d):
        img = an.zoom(rua_vinheta, 1.12 - 0.12 * ease(t / d), (960, 600)).copy()
        cola_pop(img, logo, t - 0.15, 960, 470)
        cola_pop(img, city, t - 0.5, 1400, 610)
        cola_pop(img, epi, t - 0.9, 960, 800)
        return img
    P.append(PlanoFuncao(vinheta, 4.0, sons=[(0.15, "sting"), (0.5, "pop"), (0.9, "pop")]))

    # ===== CENA 2: o caminhão chega; Léo e Bia =====
    rua_vazia = fundo_rua()

    def chegada(t, d):
        img = rua_vazia().copy() if not hasattr(chegada, "bg") else chegada.bg.copy()
        chegada.bg = img if not hasattr(chegada, "bg") else chegada.bg
        img = chegada.bg.copy()
        k = ease(t / 1.9)
        x = 2000 + (680 - 2000) * k
        giro = -(2000 - x) / 105
        dy = int(round(5 * math.sin(t * 2 * math.pi * 4) * (1 - k))) if t < 1.9 else int(round(10 * math.exp(-(t - 1.9) * 6) * math.cos((t - 1.9) * 22)))
        ep.caminhao(img, int(x), giro=giro, dy=dy)
        img = ep.acabamento(img)
        if t > 2.05:
            bi = onomatopeia("BI-BIII!", 140)
            cola_pop(img, bi, t - 2.05, 1330 + (int(6 * math.sin(t * 60)) if t < 2.85 else 0), 230)
        return img
    P.append(PlanoFuncao(chegada, 3.6, sons=[(0.0, "motor"), (2.05, "buzina")]))

    leo_cam = dict(gp.LEO, pose=("camera", "camera"), olhar=1)
    leo_cam["detalhes_frente"] = [lambda im2, X, Y, s: peca(im2, lambda m: m.rounded_rectangle([X(-50), Y(-592), X(50), Y(-518)], int(10 * s), fill=255), (60, 60, 70))]
    p = Plano(fundo_rua(caminhao_x=680, caixas_x=330), [
        Ator("leo", ficha(leo_cam), 200),
        Ator("bia", ficha(gp.BIA, pose=("segura", "segura"), objeto=ep._caixa_pipoca, olhar=-1), 1790)], corte="seco")
    for n in (6, 7, 8, 9):
        p.fala(n)
    t_miau = p.fala(10)
    miau = onomatopeia("MRRRAU!", 70, cor=(255, 170, 60), angulo=-6)
    p.extras.append(lambda img, t, tm=t_miau: cola_pop(img, miau, t - tm, 1600 + int(5 * math.sin(t * 50)), 470) if 0 <= t - tm < 1.6 else None)
    p.fala(11, antes=0.6)
    p.pausa(0.4)
    t_porta = p.marca("porta")
    p.som("porta")
    nhec = onomatopeia("NHÉÉÉC...", 60, cor=(250, 250, 250), angulo=4)
    p.extras.append(lambda img, t, tp=t_porta: cola_pop(img, nhec, t - tp, 560, 330) if t - tp < 1.6 else None)
    p.pausa(1.2)
    P.append(p)

    # ===== CENA 3: a Dona atravessa a rua com o bolo =====
    p = Plano(fundo_rua(caminhao_x=1240, caixas_x=1290), [
        Ator("dona", ficha_dona(objeto=ep._bolo), 300, s=0.64, mov=lambda t: (-520 * (1 - ease(t / 1.4)), -abs(math.sin(t * 9)) * 14 * (t < 1.4))),
        Ator("leo", ficha(gp.LEO, olhar=-1), 760),
        Ator("bia", ficha(gp.BIA, pose=("baixo", "cintura"), olhar=-1), 1060)], pre=1.4)
    for n in (12, 13, 14, 15, 16, 17, 18, 19):
        p.fala(n)
    p.pausa(0.6)
    P.append(p)

    # ===== CENA 4: Seu Orlando (campo: o trio carregando caixas / contracampo: o jardim dele) =====
    rua_tour = fundo_rua()

    def trio(corte="slide", pre=0.35, leo_b=None):
        return Plano(rua_tour, [
            Ator("dona", ficha_dona(objeto=caixa("FRÁGIL", larg=56, alt=100)), 260, s=0.64),
            Ator("leo", ficha(gp.LEO, pose=("segura", "segura"), objeto=caixa(), olhar=1), 600),
            Ator("bia", ficha(gp.BIA, pose=("segura", "segura"), objeto=caixa(), olhar=-1), 900)], corte=corte, pre=pre)

    def orlando_jardim(corte="seco"):
        return Plano(gf.fundo_orlando, [Ator("orlando", ficha(gp.ORLANDO, olhar=-1), 1250, chao=gf.CHAO + 10, s=1.0)], corte=corte)
    bal_orl = (620, 230, (1150, 420), 560, 40)
    p = trio(pre=0.6)
    p.fala(20)
    p.fala(21)
    P.append(p)
    p = orlando_jardim()
    p.fala(22, balao=bal_orl)
    p.pausa(0.5)
    P.append(p)
    p = trio("seco")
    for n in (23, 24, 25):
        p.fala(n)
    p.pausa(1.1)  # silêncio: a Bia põe a mão no peito
    p.fala(26)
    p.pausa(0.5)
    P.append(p)
    P.append(cartao_morador("orlando"))

    # ===== CENA 5: Mari =====
    entra_mari = lambda t: (900 * (1 - ease(t / 1.1)), -abs(math.sin(t * 11)) * 16 * (t < 1.1))  # noqa: E731
    p = trio(pre=1.1)
    mari = Ator("mari", ficha(gp.MARI, olhar=-1), 1300, mov=None)
    p.atores.append(mari)
    for n in (27, 28, 29):
        p.fala(n)
    t_ploft = p.marca("ploft")
    p.som("ploft")
    ploft = onomatopeia("PLOFT!", 90, cor=(120, 200, 255))
    p.extras.append(lambda img, t, tp=t_ploft: cola_pop(img, ploft, t - tp, 1300, 860) if 0 <= t - tp < 1.4 else None)
    p.fala(30, antes=0.4)
    p.fala(31)
    t_sai = p.pausa(0.1)
    p.pausa(1.0)
    mari.mov = lambda t, ts=t_sai: entra_mari(t) if t < ts else ((900 * ease((t - ts) / 0.9), -abs(math.sin(t * 11)) * 16) if t < ts + 0.9 else None)
    for n in (32, 33, 34):
        p.fala(n)
    p.pausa(0.5)
    P.append(p)
    P.append(cartao_morador("mari"))

    # ===== CENA 6: Tito =====
    tito_f = dict(gp.TITO)
    p = trio(pre=1.4)
    tito = Ator("tito", ficha(tito_f, olhar=-1), 1330, atras=gf.moto_atras, frente=gf.moto_frente, respira=False)
    p.atores.append(tito)
    p.sons.append((0.0, "moto"))
    for n in (35, 36, 37, 38, 39, 40, 41):
        p.fala(n)
    t_sai = p.pausa(0.2)
    p.som("moto")
    p.pausa(1.0)
    tito.mov = lambda t, ts=t_sai: (900 * (1 - ease(t / 1.3)), 0) if t < ts else ((1000 * ((t - ts) / 0.9) ** 2, 0) if t < ts + 0.9 else None)
    for n in (42, 43, 44):
        p.fala(n)
    p.pausa(0.6)
    P.append(p)
    P.append(cartao_morador("tito"))

    # ===== CENA 7: Dra. Clara =====
    p = trio(pre=2.0)
    clara = Ator("clara", ficha(gp.CLARA, olhar=-1, pose=("segura", "baixo"), objeto=gp._cafe), 1300)
    p.atores.append(clara)
    for n in (45, 46, 47):
        p.fala(n, antes=0.5)
    t_sai = p.pausa(0.3)
    p.pausa(1.6)
    clara.mov = lambda t, ts=t_sai: (700 * (1 - ease(t / 2.0)), 0) if t < ts else ((700 * ((t - ts) / 1.6), 0) if t < ts + 1.6 else None)
    for n in (48, 49, 50, 51):
        p.fala(n)
    p.pausa(0.6)
    P.append(p)
    P.append(cartao_morador("clara"))

    # ===== CENA 8: o escândalo, dentro da casa 12 =====
    p = Plano(fundo_sala, [
        Ator("leo", ficha(gp.LEO, olhar=1), 380, chao=1000, s=0.68),
        Ator("bia", ficha(gp.BIA, olhar=1), 700, chao=1000, s=0.68),
        Ator("dona", ficha_dona(pose=("cintura", "segura")), 1420, chao=1010, s=0.7)], musica=0.35)
    for n in (52, 53, 54, 55, 56, 57):
        p.fala(n, antes=0.45)
    p.pausa(0.3)
    t_trov = p.marca("trovao")
    p.som("trovao")
    cra = onomatopeia("CRÁ-BUUUM!", 120, cor=(250, 250, 250), angulo=-6)

    def relampago(img, t, tt=t_trov):
        if 0 <= t - tt < 0.5:
            a = int(200 * (1 - (t - tt) / 0.5))
            img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 240, a)))
    p.extras.append(relampago)
    p.extras.append(lambda img, t, tt=t_trov: cola_pop(img, cra, t - tt, 640, 240) if 0 <= t - tt < 2.0 else None)
    p.pausa(1.4)
    for n in (58, 59, 60, 61):
        p.fala(n, antes=0.45)
    p.pausa(0.8)
    P.append(p)

    # ===== CENA 9: cadê o Pipoca? =====
    p = Plano(fundo_sala, [
        Ator("leo", ficha(gp.LEO, olhar=1, boca="o", pose=("segura", "segura"), objeto=caixa("PIPOCA")), 600, chao=1000, s=0.68),
        Ator("bia", ficha(gp.BIA, olhar=-1), 950, chao=1000, s=0.68)], musica=0.6)
    p.fala(62)
    p.fala(63)
    p.pausa(0.8)
    P.append(p)
    p = Plano(fundo_jardim_crash, [], corte="seco", musica=0.0)
    p.pausa(0.1)
    t_crash = p.marca("crash")
    p.som("crash")
    crash = onomatopeia("CRASH!", 170, cor=(255, 80, 60), angulo=-8)
    p.extras.append(lambda img, t, tc=t_crash: cola_pop(img, crash, t - tc, 820 + int(10 * math.sin(t * 70)) * (t - tc < 0.6), 700))
    p.fala(64, antes=0.6, balao=(1350, 260, (1910, 520), 560, 50))
    p.pausa(0.8)
    P.append(p)
    p = plano_janela([(65, bal_j), (66, bal_j)], zoom_fim=1.22)
    P.append(p)

    # ===== TELA FINAL =====
    P.append(PlanoFuncao(tela_final(), 6.0, sons=[(0.15, "pop"), (0.5, "pop"), (0.9, "pop"), (2.6, "clique"), (3.6, "clique"), (3.65, "ding")], musica=1.4))
    return P


def cartao_morador(quem):
    """Os cartões dos moradores do trailer, com a frase da ficha do roteiro."""
    fr = {
        "orlando": "SEU ORLANDO, 72. LATE, MAS NÃO MORDE. REGA A LURDES TODO DIA ÀS 18H.",
        "mari": "MARI, 25. PEDE DESCULPA ATÉ PRA PORTA. MAS NEGOCIA SALÁRIO QUE É UMA BELEZA.",
        "tito": "TITO, 28. ENTREGA PACOTE E PIADA. AS DUAS COISAS CHEGAM RÁPIDO.",
        "clara": "DRA. CLARA, 35. FALA BAIXO, ANDA SEM BARULHO. SUSPEITÍSSIMA.",
    }[quem]
    args = {
        "orlando": (gp.ORLANDO, "SEU ORLANDO", (60, 150, 70), (200, 236, 170), (170, 220, 140),
                    dict(extra=tr._fala_rosa, legenda="O VÉIO DAS PLANTAS", t_extra=0.9, estilo="imagem", tema="jardim",
                         fundo=gf.fundo_orlando(), cor_leg=(255, 255, 255))),
        "mari": (gp.MARI, "MARI", (60, 70, 160), (196, 214, 250), (170, 192, 244),
                 dict(extra=tr._gotas_mari, legenda="ANSIOSA (E BEM PAGA)", t_extra=1.0, estilo="onda")),
        "tito": ({k: v for k, v in gp.TITO.items() if k != "objeto"}, "TITO", (240, 100, 30), (228, 212, 250), (206, 184, 244),
                 dict(legenda="ENTREGADOR E COMEDIANTE", estilo="pow", tema=(240, 100, 30), atras=gf.moto_atras,
                      frente=gf.moto_frente, selo=(gf.adesivo_microfone(150), 1845, 390), nome_x=1560)),
        "clara": (gp.CLARA, "DRA. CLARA", (40, 160, 150), (190, 236, 228), (160, 220, 212),
                  dict(extra=tr._shhh, legenda="SÓ FALA SUSSURRANDO", t_extra=1.0, estilo="vhs", fundo=gf.fundo_clara(),
                       cor_leg=(245, 130, 40))),
    }[quem]
    ficha_, nome, cor, c1, c2, kw = args
    f = ta.cartao(ficha_, nome, cor, c1, c2, fr, **kw)
    return PlanoFuncao(f, 4.2, sons=[(0.05, "boing"), (0.45, "pop"), (0.75, "pop"), (kw.get("t_extra", 1.0), "pop")])


def tela_final():
    donas = {b: ta.dona_busto(BOCA_DONA[b], 0.62) for b in ("fechada",)}
    prox = gc.lettering("PRÓXIMO CAPÍTULO:", 70, stroke=8, shadow=8, angle=3)
    conv = gc.adesivo("O CONVITE", 110, angle=-4)
    botao = gc.botao_inscrever(70)
    inscrito = ta.botao_inscrito(70)
    t1, t2 = 2.6, 3.6

    def f(t, d):
        img = ta.burst(960, 540, 36, (116, 184, 236), (150, 206, 246), t * 0.10)
        dn = donas["fechada"]
        img.alpha_composite(dn, (330 - dn.width // 2, H - dn.height + 20 + ta.bob(t)))
        img = ep.acabamento(img)
        cola_pop(img, prox, t - 0.15, 1220, 230)
        cola_pop(img, conv, t - 0.5, 1220, 400)
        s = an.pop(t - 0.9)
        aperto = any(0 <= t - tc < 0.18 for tc in (t1, t2))
        b = inscrito if t >= t1 else botao
        if s > 0.02:
            sc = s * (0.92 if aperto else 1.0)
            bb = b.resize((max(1, int(b.width * sc)), max(1, int(b.height * sc))), Image.BICUBIC)
            if t2 <= t < t2 + 0.8:
                bb = bb.rotate(8 * math.sin((t - t2) * 30) * math.exp(-(t - t2) * 3), resample=Image.BICUBIC, expand=True)
            tr.cola(img, bb, 1220, 700)
        if 1.6 < t < t2 + 0.6:
            k = ease((t - 1.6) / 0.6)
            ta.mao_cursor(img, 1900 + (1170 - 1900) * k, 1100 + (780 - 1100) * k, aperto)
        return img
    return f


# ---------------- montagem ----------------

def linha_do_tempo(planos):
    t0, lt = 0.0, []
    for p in planos:
        lt.append((t0, p))
        t0 += p.duracao
    return lt, t0


def quadro_em(lt, t, cache_fim):
    k = max(j for j, (t0, _) in enumerate(lt) if t0 <= t + 1e-9)
    t0, p = lt[k]
    img = p.quadro(t - t0).convert("RGB")
    if k and p.corte == "slide" and t - t0 < SLIDE:
        if k not in cache_fim:
            ta0, pa = lt[k - 1]
            cache_fim[k] = pa.quadro(pa.duracao - 1 / FPS).convert("RGB")
        x = int(W * (1 - an.ease_out((t - t0) / SLIDE)))
        tela = cache_fim[k].copy()
        tela.paste(img, (x, 0))
        ImageDraw.Draw(tela).line([(x, 0), (x, H)], fill=INK, width=10)
        img = tela
    return img


def audio(caminho, lt, total):
    n = int(total * SR) + SR
    voz_ = np.zeros(n, np.float32)
    sfx = np.zeros(n, np.float32)
    mus_g = np.zeros(n, np.float32)
    for k, (t0, p) in enumerate(lt):
        i0, i1 = int(t0 * SR), int((t0 + p.duracao) * SR)
        mus_g[i0:i1] = p.musica
        if k and p.corte == "slide":
            s = efeito("vush")
            sfx[i0:i0 + len(s)] += s[: n - i0]
        for ts, tipo in p.sons:
            i = int((t0 + ts) * SR)
            if isinstance(tipo, tuple):  # voz
                v = voz(tipo[1])
                voz_[i:i + len(v)] += v[: n - i]
                s = efeito("pop") * 0.5
                sfx[i:i + len(s)] += s[: n - i]
            else:
                s = efeito(tipo)
                sfx[i:i + len(s)] += s[: n - i]
    mus_g = np.convolve(mus_g, np.ones(SR // 2) / (SR // 2), mode="same")  # troca de volume suave
    env = np.convolve(np.abs(voz_), np.ones(SR // 5) / (SR // 5), mode="same")
    duck = 1 - 0.65 * np.clip(env / 0.08, 0, 1)
    fim = np.clip((total - np.arange(n) / SR) / 2.0, 0, 1)
    a = voz_ + sfx + 0.06 * ta.musica_engracada(n) * duck * mus_g * fim
    a = np.clip(a[: int(total * SR)], -1, 1)
    with wave.open(caminho, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((a * 32767).astype(np.int16).tobytes())


def render_pedaco(lt, i0, i1, saida):
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-preset", "medium", saida]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    cache = {}
    for i in range(i0, i1):
        p.stdin.write(quadro_em(lt, i / FPS, cache).tobytes())
        if (i - i0) % 240 == 0:
            print(f"  pedaço {os.path.basename(saida)}: {i - i0}/{i1 - i0}", flush=True)
    p.stdin.close()
    p.wait()


def main():
    saida = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else "ep01.mp4"
    planos = episodio()
    lt, total = linha_do_tempo(planos)
    for t0, p in lt:
        print(f"{t0:7.1f} s  {type(p).__name__:12s} {p.duracao:5.1f} s  falas {[f[0] for f in p.falas]}")
    print(f"duração total: {total:.1f} s ({total / 60:.1f} min)", flush=True)
    if "--quadro" in sys.argv:
        k = sys.argv.index("--quadro")
        for ts, arq in zip(sys.argv[k + 1::2], sys.argv[k + 2::2]):
            quadro_em(lt, float(ts), {}).save(arq)
        return
    if "--ate" in sys.argv:
        total = min(total, float(sys.argv[sys.argv.index("--ate") + 1]))
    wav = saida.replace(".mp4", ".wav")
    audio(wav, lt, total)
    n = int(total * FPS)
    partes, procs = [], []
    nucleos = 4
    for k in range(nucleos):
        a, b = n * k // nucleos, n * (k + 1) // nucleos
        arq = saida.replace(".mp4", f".parte{k}.mp4")
        partes.append(arq)
        pr = Process(target=render_pedaco, args=(lt, a, b, arq))
        pr.start()
        procs.append(pr)
    for pr in procs:
        pr.join()
    lista = saida.replace(".mp4", ".lista.txt")
    with open(lista, "w") as fl:
        for arq in partes:
            fl.write(f"file '{os.path.abspath(arq)}'\n")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lista, "-i", wav,
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", saida], check=True)
    for arq in partes + [lista, wav]:
        os.remove(arq)
    print("ok", saida)


if __name__ == "__main__":
    main()
