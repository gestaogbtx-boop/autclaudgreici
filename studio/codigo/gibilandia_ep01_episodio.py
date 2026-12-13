"""Gibilândia City, episódio 1 "A casa 12": o episódio inteiro, animado (1920x1080, 24 fps).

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
VEL_VOZ = 1.3  # falas 30% mais rápidas, sem mudar o tom (a dona pediu mais rápido duas vezes)
GAP = 0.15  # respiro entre uma fala e a seguinte
SLIDE = 0.22
PAUSA_MAX = 0.4  # pausa dentro de uma fala nunca passa disso (a Mari tinha 2,5 s parada no "Tchau... prazer")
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
        x = encurta_pausas(x)
        _VOZ[n] = 0.85 * x / max(1e-3, np.abs(x).max())
    return _VOZ[n]


def encurta_pausas(x, limite=PAUSA_MAX):
    """Silêncios dentro da fala maiores que o limite viram o limite (corta o meio do silêncio)."""
    passo = SR // 100
    nq = len(x) // passo
    if nq < 3:
        return x
    rms = np.sqrt(np.mean(x[: nq * passo].reshape(nq, passo) ** 2, axis=1))
    quieto = rms < 0.03 * max(1e-4, rms.max())
    pedacos, i, ult = [], 0, 0
    while i < nq:
        if quieto[i]:
            j = i
            while j < nq and quieto[j]:
                j += 1
            if (j - i) * passo > limite * SR and i > 0 and j < nq:
                meio = int(limite * SR / 2)
                pedacos.append(x[ult: i * passo + meio])
                ult = j * passo - meio
            i = j
        else:
            i += 1
    pedacos.append(x[ult:])
    return np.concatenate(pedacos)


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
    def __init__(self, fundo, atores=(), corte="slide", pre=0.2, zoom=None, musica=1.0):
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
        return self.t + 0.2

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
    # porta de entrada, aberta: lá fora já é fim de tarde
    px, top = PORTA_SALA[0], 300
    peca(img, lambda m: m.rectangle([px - 130, top - 30, px + 130, 800], fill=255), (250, 248, 240), ow=7)
    peca(img, lambda m: m.rectangle([px - 105, top, px + 105, 800], fill=255), (60, 70, 110), ow=5)
    d = ImageDraw.Draw(img)
    d.rectangle([px - 100, 690, px + 100, 795], fill=(150, 146, 160))
    d.line([(px - 100, 690), (px + 100, 690)], fill=INK, width=4)
    ImageDraw.Draw(img).ellipse([px - 60, top + 60, px - 20, top + 100], fill=(250, 240, 200))  # primeira estrela
    peca(img, lambda m: m.polygon([(px + 105, top), (px + 175, top - 40), (px + 175, 840), (px + 105, 800)], fill=255), (110, 80, 60), ow=6)
    d = ImageDraw.Draw(img)
    d.ellipse([px + 150, 560, px + 166, 576], fill=(250, 210, 90), outline=INK, width=3)
    # a única cadeira montada
    peca(img, lambda m: m.rectangle([1150, 560, 1310, 600], fill=255), (110, 70, 50))
    peca(img, lambda m: m.rectangle([1150, 380, 1180, 820], fill=255), (110, 70, 50))
    peca(img, lambda m: m.rectangle([1280, 600, 1310, 820], fill=255), (110, 70, 50))
    peca(img, lambda m: m.rectangle([1150, 380, 1300, 420], fill=255), (110, 70, 50))
    return img


PORTA_SALA = (860, 800)  # onde fica a porta da sala (x do meio, linha do chão da soleira)


def fundo_bau():
    """Dentro do baú do caminhão: paredes com frisos, chão de madeira, e as coisas que a Dona vai notando."""
    img = Image.new("RGBA", (W, H), (226, 226, 222, 255))
    d = ImageDraw.Draw(img)
    for x in range(-40, W, 220):  # frisos da parede do baú
        d.rectangle([x, 0, x + 26, 800], fill=(206, 206, 200))
        d.line([(x, 0), (x, 800)], fill=(170, 170, 166), width=3)
    d.rectangle([0, 800, W, H], fill=(170, 116, 70))
    for y in (860, 940, 1020):
        d.line([(0, y), (W, y)], fill=(140, 92, 54), width=5)
    d.line([(0, 800), (W, 800)], fill=INK, width=7)
    # moldura da porta do baú (estamos olhando lá de fora para dentro)
    peca(img, lambda m: m.rectangle([0, 0, W, H], fill=255) or m.rectangle([70, 60, W - 70, H - 40], fill=0), (240, 240, 236), ow=8)
    return img


def sofa(img, x, y):
    cinza, escuro = (150, 154, 164), (120, 124, 134)
    peca(img, lambda m: m.rounded_rectangle([x - 300, y - 330, x + 300, y - 150], 40, fill=255), cinza)
    peca(img, lambda m: m.rounded_rectangle([x - 290, y - 180, x + 290, y - 60], 26, fill=255), escuro)
    for bx in (-340, 260):
        peca(img, lambda m, bx=bx: m.rounded_rectangle([x + bx, y - 250, x + bx + 80, y - 50], 30, fill=255), cinza)
    for bx in (-260, 220):
        peca(img, lambda m, bx=bx: m.rectangle([x + bx, y - 60, x + bx + 30, y], fill=255), (90, 60, 40))


def geladeira(img, x, y):
    peca(img, lambda m: m.rounded_rectangle([x - 140, y - 640, x + 140, y], 30, fill=255), (250, 250, 252))
    d = ImageDraw.Draw(img)
    d.line([(x - 140, y - 420), (x + 140, y - 420)], fill=INK, width=6)
    for y0, y1 in ((y - 590, y - 470), (y - 370, y - 220)):
        d.rounded_rectangle([x + 90, y0, x + 108, y1], 8, fill=(190, 196, 206), outline=INK, width=3)
    for k in range(3):  # brilho de nova
        d.line([(x - 100 + 20 * k, y - 600), (x - 120 + 20 * k, y - 520)], fill=(200, 220, 240), width=6)
    # etiqueta de loja ainda pendurada
    d.line([(x - 140, y - 400), (x - 190, y - 340)], fill=INK, width=3)
    peca(img, lambda m: m.polygon([(x - 170, y - 350), (x - 240, y - 350), (x - 260, y - 320), (x - 240, y - 290), (x - 170, y - 290)], fill=255), (255, 214, 60), ow=4)
    ImageDraw.Draw(img).text((x - 210, y - 320), "NOVA", font=ImageFont.truetype(FONT_B, 22), fill=INK, anchor="mm")


def arara(img, x, y):
    """Arara de roupas: muita roupa de casa (moletom, pijama) e um vestido de festa só."""
    d = ImageDraw.Draw(img)
    d.rectangle([x - 260, y - 600, x + 260, y - 584], fill=(150, 150, 160), outline=INK, width=4)
    for bx in (-250, 236):
        d.rectangle([x + bx, y - 600, x + bx + 14, y], fill=(150, 150, 160), outline=INK, width=4)
    cores = [(200, 60, 60), (120, 130, 150), (110, 170, 110), (150, 150, 160), (90, 120, 200), None]
    for k, c in enumerate(cores):
        cx = x - 190 + k * 76
        d = ImageDraw.Draw(img)
        d.arc([cx - 16, y - 612, cx + 16, y - 580], 180, 360, fill=INK, width=4)
        if c:
            peca(img, lambda m, cx=cx: m.rounded_rectangle([cx - 34, y - 584, cx + 34, y - 330], 14, fill=255), c, ow=5)
        else:  # o único vestido de festa, brilhando
            peca(img, lambda m, cx=cx: m.polygon([(cx - 20, y - 584), (cx + 20, y - 584), (cx + 50, y - 300), (cx - 50, y - 300)], fill=255), (190, 90, 220), ow=5)
            for sx, sy in ((cx - 10, y - 520), (cx + 14, y - 440), (cx - 22, y - 360)):
                d = ImageDraw.Draw(img)
                d.line([(sx - 9, sy), (sx + 9, sy)], fill=(255, 240, 150), width=4)
                d.line([(sx, sy - 9), (sx, sy + 9)], fill=(255, 240, 150), width=4)


def plano_bau(n):
    """Fala n da Dona (fora de quadro), com a câmera dentro do baú: cada coisa pula quando ela fala dela."""
    p = Plano(fundo_bau, [], corte="seco")
    p.pausa(0.1)
    t0 = p.fala(n, balao=(600, 240, (200, 400), 620, 40))
    d = dur(n)
    p.pausa(0.3)
    itens = [(sofa, 520, 800, 0.0, 0.0), (geladeira, 1110, 800, 0.17, 0.0), (arara, 1530, 800, 0.36, 0.0)]
    camadas = []
    for f, x, y, frac, _ in itens:
        L = Image.new("RGBA", (W, H))
        f(L, x, y)
        bb = L.getbbox()
        camadas.append((L.crop(bb), (bb[0], bb[1], bb[2], bb[3]), t0 + frac * d))

    def poe(img, t):
        for peca_img, (x0, y0, x1, y1), ti in camadas:
            s = an.pop(t - ti) if t >= ti else 0
            if s > 0.02:
                q = peca_img if abs(s - 1) < 1e-3 else peca_img.resize((max(1, int(peca_img.width * s)), max(1, int(peca_img.height * s))), Image.BICUBIC)
                img.alpha_composite(q, (int((x0 + x1) / 2 - q.width / 2), int(y1 - q.height)))
    p.extras_antes.append(poe)
    p.sons += [(it[2], "pop") for it in camadas]
    dd = p.duracao
    p.zoom = lambda t: (1.0 + 0.08 * ease(t / dd), (1000, 760))
    return p


# ---------------- abertura ----------------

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
    # vidro da cabine
    peca(L, lambda m: m.chord([150, 10, 760, 650], 180, 360, fill=255), (170, 214, 240), ow=8)
    # a Dona: cabeça e ombro aparecendo na janela
    k = 0.45
    cab = ep.dona_img("sorriso").crop((300, 440, 820, 1300))
    cab = cab.resize((int(cab.width * k), int(cab.height * k)), Image.LANCZOS)
    hx, hy = 355, 40
    L.alpha_composite(cab, (hx, hy))
    # binóculo: dois canos pretos na frente dos olhos (olhos em (190, 480) e (324, 480) no recorte)
    d = ImageDraw.Draw(L)
    for ex in (190, 324):
        cx, cy = hx + ex * k, hy + 480 * k
        d.ellipse([cx - 29, cy - 29, cx + 29, cy + 29], fill=(40, 40, 48), outline=INK, width=5)
        d.ellipse([cx - 18, cy - 18, cx + 18, cy + 18], fill=(110, 170, 220), outline=(20, 20, 26), width=4)
        d.ellipse([cx - 10, cy - 12, cx - 1, cy - 3], fill=(240, 250, 255))
    # mãozinha de luvinha segurando o binóculo
    peca(L, lambda m: m.ellipse([hx + 200 * k, hy + 480 * k + 20, hx + 200 * k + 70, hy + 480 * k + 80], fill=255), (240, 196, 165), ow=5)
    # coluna da porta e moldura por cima
    d = ImageDraw.Draw(L)
    d.chord([150, 10, 760, 650], 180, 360, outline=INK, width=8)
    d.rectangle([292, 110, 306, 360], fill=INK)
    # lataria
    peca(L, lambda m: m.rounded_rectangle([20, 330, 880, 560], 90, fill=255), (232, 70, 70), ow=8)
    d = ImageDraw.Draw(L)
    d.line([(300, 360), (300, 540)], fill=INK, width=5)
    d.rounded_rectangle([330, 400, 380, 416], 6, fill=(250, 240, 230), outline=INK, width=3)
    d.ellipse([835, 400, 875, 440], fill=(255, 230, 120), outline=INK, width=4)  # farol
    d.rectangle([20, 470, 880, 500], fill=(250, 248, 240), outline=INK, width=4)  # friso
    for wx in (210, 700):
        cy = base - 70
        d.ellipse([wx - 85, base - 155, wx + 85, base + 15], fill=INK)
        d.ellipse([wx - 40, cy - 40, wx + 40, cy + 40], fill=(200, 200, 210), outline=(60, 60, 70), width=4)
        for j in range(3):
            a = giro + j * 2 * math.pi / 3
            d.line([(wx, cy), (wx + 34 * math.cos(a), cy + 34 * math.sin(a))], fill=(90, 90, 100), width=6)
    L = L.resize((int(L.width * 0.72), int(L.height * 0.72)), Image.LANCZOS)
    return L, (int(450 * 0.72), int((base + 15) * 0.72))


def abertura():
    """Abertura (8,5 s): a cidade passa, o carrinho da Dona Gibi atravessa espiando de binóculo e, por onde
    ela passa, as letras de GIBILÂNDIA vão aparecendo. Depois o CITY e o nome do episódio."""
    D = 8.5
    vel = 230  # px/s da cidade passando
    pano = panorama(W + int(vel * D) + 200)
    letras = "GIBILÂNDIA"
    pecas_l = [gc.lettering(c, 170, stroke=15, shadow=15, angle=0) for c in letras]
    junta = 62  # as letras se encostam, como uma palavra só
    larg_total = sum(pl.width - junta for pl in pecas_l)
    x0 = 960 - larg_total / 2
    pos_l = []
    for i, pl in enumerate(pecas_l):
        cx = x0 + pl.width / 2
        pos_l.append((cx, 215 - (cx - 960) * 0.07))  # palavra subindo um pouquinho para a direita
        x0 += pl.width - junta
    city = gc.adesivo("CITY", 100, angle=4)
    epi = tr.etiqueta("EPISÓDIO 1: A CASA 12", 46, angulo=-2)
    carros = {}

    def x_carro(t):  # posição do meio do carro na tela
        if t < 1.6:
            return -500 + (520 + 500) * ease(t / 1.6)
        if t < 6.2:
            return 520 + (1300 - 520) * (t - 1.6) / 4.6
        return 1300 + 1300 * ((t - 6.2) / 1.6) ** 2

    def t_letra(i):  # a letra aparece quando o carro passa por ela
        cx = pos_l[i][0]
        for k in range(0, int(D * 48)):
            tt = k / 48
            if x_carro(tt) >= cx:
                return tt
        return D

    tempos = [t_letra(i) for i in range(len(letras))]

    def f(t, d):
        off = int(vel * t)
        img = pano.crop((off, 0, off + W, H))
        g = round(-(off + x_carro(t)) / 85, 1)
        if g not in carros:
            carros[g] = carro_dona(g)
        car, (ax, ay) = carros[g]
        quica = int(round(4 * math.sin(t * 2 * math.pi * 3)))
        img.alpha_composite(car, (int(x_carro(t) - ax), int(ep.CHAO + 140 - ay + quica)))
        img = ep.acabamento(img)
        for i, pl in enumerate(pecas_l):
            cola_pop(img, pl, t - tempos[i], *pos_l[i])
        cola_pop(img, city, t - max(tempos) - 0.45, 1480, 340)
        cola_pop(img, epi, t - max(tempos) - 0.9, 960, 470)
        return img
    sons = [(0.0, "carro")] + [(ti, f"xilo{i}") for i, ti in enumerate(tempos)] + [(max(tempos) + 0.45, "pop"), (max(tempos) + 0.9, "pop")]
    return PlanoFuncao(f, D, sons=sons, musica=1.3)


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
    if tipo.startswith("xilo"):  # nota de xilofone subindo, uma por letra do nome
        m = [72, 74, 76, 77, 79, 81, 83, 84, 86, 88][int(tipo[4:]) % 10]
        t = np.arange(int(0.4 * SR)) / SR
        f = 440 * 2 ** ((m - 69) / 12)
        s = (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * 4 * f * t) * np.exp(-t * 40)) * np.exp(-t * 10)
        return (0.16 * s).astype(np.float32)
    if tipo == "carro":  # motorzinho passando (sobe e desce)
        d = 8.0
        t = np.arange(int(d * SR)) / SR
        env = np.clip(t / 1.0, 0, 1) * np.clip((d - t) / 1.5, 0, 1) * (0.6 + 0.4 * np.exp(-((t - 4) / 2.0) ** 2))
        fq = 70 + 8 * np.sin(2 * np.pi * 0.5 * t)
        fase = 2 * np.pi * np.cumsum(fq) / SR
        s = np.sin(fase) + 0.5 * np.sin(2 * fase + 0.4 * np.sin(2 * np.pi * 11 * t))
        return (0.10 * env * s).astype(np.float32)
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


# ---------------- música ----------------

_CORDA = {}


def corda(m, d=0.5):
    """Corda beliscada (pizzicato), pelo método Karplus-Strong. Guardada por nota."""
    if (m, d) not in _CORDA:
        f = 440 * 2 ** ((m - 69) / 12)
        p = max(2, int(round(SR / f)))
        n = int(d * SR)
        rng = np.random.default_rng(m)
        buf = list(rng.uniform(-1, 1, p))
        out = np.zeros(n, np.float32)
        k = 0
        for i in range(n):
            v = buf[k]
            out[i] = v
            buf[k] = 0.497 * (v + buf[(k + 1) % p])
            k = (k + 1) % p
        t = np.arange(n) / SR
        out *= np.exp(-t * 5) * np.clip((d - t) / 0.03, 0, 1)
        _CORDA[(m, d)] = out / max(1e-3, np.abs(out).max())
    return _CORDA[(m, d)]


def musica_fofoca(n):
    """Trilha de fofoca: cordas beliscadas na ponta dos pés (pizzicato), baixo andando e estalo de dedos
    no 2 e no 4. Ré menor, 104 bpm, com a melodia descendo de mansinho em semitons, como quem espia."""
    a = np.zeros(n + SR * 2, np.float32)
    beat = 60 / 104
    rng = np.random.default_rng(9)

    def poe(s, t0, g):
        i0 = int(t0 * SR)
        if i0 < len(a):
            a[i0:i0 + len(s)] += g * s[: len(a) - i0]

    estalo = rng.standard_normal(int(0.05 * SR))
    estalo = np.diff(estalo, prepend=0) * np.exp(-np.arange(len(estalo)) / SR * 120)
    estalo = (estalo / np.abs(estalo).max()).astype(np.float32)
    # baixo: 4 semínimas por compasso
    baixo = [(38, 45, 41, 45), (38, 45, 41, 44), (43, 50, 46, 50), (45, 52, 49, 45),
             (38, 45, 41, 45), (43, 46, 50, 46), (45, 49, 52, 49), (38, 45, 38, None)]
    N = None
    mel = [74, N, 77, N, 81, N, 80, N, 79, N, N, 77, N, 74, N, N,
           74, N, 77, N, 81, N, 80, N, 79, 78, 77, 76, 77, N, N, N,
           79, N, 82, N, 86, N, 85, N, 84, N, N, 82, N, 79, N, N,
           81, N, 80, N, 79, N, 78, N, 77, N, 76, N, 73, N, N, N,
           74, N, 77, N, 81, N, 80, N, 79, N, N, 77, N, 74, N, N,
           79, N, 82, N, 79, N, 77, 76, 74, N, N, N, 70, N, N, N,
           73, N, 76, N, 79, N, 82, N, 81, 80, 79, 77, 76, N, 73, N,
           74, N, N, 69, N, N, 74, N, N, N, N, N, N, N, N, N]
    ciclo = 8 * 4 * beat
    t0 = 0.0
    while t0 < n / SR:
        for b, nb in enumerate(baixo):
            for q, m in enumerate(nb):
                tq = t0 + (b * 4 + q) * beat
                if m:
                    poe(corda(m, 0.45), tq, 0.55)
                if q in (1, 3):
                    poe(estalo, tq, 0.18)
        for k, m in enumerate(mel):
            if m:
                poe(corda(m, 0.3), t0 + k * beat / 2 + 0.008 * abs(rng.standard_normal()), 0.42)
        t0 += ciclo
    return a[:n]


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
                p.pausa(1.0)
        dd = p.duracao
        p.zoom = lambda t: (1 + (zoom_fim - 1) * ease(t / dd), (1000, 520))
        return p
    bal_j = (1560, 250, (1240, 430), 440, 40)
    P.append(plano_janela([(1, bal_j), (2, bal_j)], susto_depois=2, zoom_fim=1.04))
    p = plano_janela([(3, bal_j), (4, bal_j), (5, bal_j)], zoom_fim=1.18)
    p.corte = "seco"
    P.append(p)

    # ===== ABERTURA: a cidade passando, a Dona Gibi de binóculo no carro e o nome aparecendo =====
    P.append(abertura())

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
        return ep.acabamento(img)
    P.append(PlanoFuncao(chegada, 2.6, sons=[(0.0, "motor")]))  # a buzina já tocou na janela: não repete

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
    p.fala(11, antes=0.4)
    p.pausa(0.2)
    t_porta = p.marca("porta")
    p.som("porta")
    nhec = onomatopeia("NHÉÉÉC...", 60, cor=(250, 250, 250), angulo=4)
    p.extras.append(lambda img, t, tp=t_porta: cola_pop(img, nhec, t - tp, 560, 330) if t - tp < 1.6 else None)
    p.pausa(0.9)
    P.append(p)

    # ===== CENA 3: a Dona atravessa a rua com o bolo =====
    p = Plano(fundo_rua(caminhao_x=1240, caixas_x=1290), [
        Ator("dona", ficha_dona(objeto=ep._bolo), 300, s=0.64, mov=lambda t: (-520 * (1 - ease(t / 1.4)), -abs(math.sin(t * 9)) * 14 * (t < 1.4))),
        Ator("leo", ficha(gp.LEO, olhar=-1), 760),
        Ator("bia", ficha(gp.BIA, pose=("baixo", "cintura"), olhar=-1), 1060)], pre=1.2)
    for n in (12, 13, 14, 15, 16):
        p.fala(n)
    P.append(p)
    P.append(plano_bau(17))  # "Sofá cinza. Geladeira nova. Pouca roupa de festa...": zoom dentro do caminhão
    p = Plano(fundo_rua(caminhao_x=1240, caixas_x=1290), [
        Ator("dona", ficha_dona(objeto=ep._bolo), 300, s=0.64),
        Ator("leo", ficha(gp.LEO, olhar=-1), 760),
        Ator("bia", ficha(gp.BIA, pose=("baixo", "cintura"), olhar=-1), 1060)], corte="seco")
    for n in (18, 19):
        p.fala(n)
    p.pausa(0.3)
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
    p = trio(pre=0.3)
    p.fala(20)
    p.fala(21)
    P.append(p)
    p = orlando_jardim()
    p.fala(22, balao=bal_orl)
    p.pausa(0.3)
    P.append(p)
    p = trio("seco")
    for n in (23, 24, 25):
        p.fala(n)
    p.pausa(0.7)  # silêncio: a Bia põe a mão no peito
    p.fala(26)
    p.pausa(0.3)
    P.append(p)

    # ===== CENA 5: Mari =====
    entra_mari = lambda t: (900 * (1 - ease(t / 1.1)), -abs(math.sin(t * 11)) * 16 * (t < 1.1))  # noqa: E731
    p = trio(pre=0.9)
    mari = Ator("mari", ficha(gp.MARI, olhar=-1), 1300, mov=None)
    p.atores.append(mari)
    for n in (27, 28, 29):
        p.fala(n)
    t_ploft = p.marca("ploft")
    p.som("ploft")
    ploft = onomatopeia("PLOFT!", 90, cor=(120, 200, 255))
    p.extras.append(lambda img, t, tp=t_ploft: cola_pop(img, ploft, t - tp, 1300, 860) if 0 <= t - tp < 1.4 else None)
    p.fala(30, antes=0.25)
    p.fala(31)
    t_sai = p.pausa(0.1)
    p.pausa(1.0)
    mari.mov = lambda t, ts=t_sai: entra_mari(t) if t < ts else ((900 * ease((t - ts) / 0.9), -abs(math.sin(t * 11)) * 16) if t < ts + 0.9 else None)
    for n in (32, 33, 34):
        p.fala(n)
    p.pausa(0.3)
    P.append(p)

    # ===== CENA 6: Tito =====
    tito_f = dict(gp.TITO)
    p = trio(pre=1.2)
    tito = Ator("tito", ficha(tito_f, olhar=-1), 1330, chao=CHAO + 110, atras=gf.moto_atras, frente=gf.moto_frente, respira=False)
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
    p.pausa(0.3)
    P.append(p)

    # ===== CENA 7: Dra. Clara =====
    p = trio(pre=1.6)
    clara = Ator("clara", ficha(gp.CLARA, olhar=-1, pose=("segura", "baixo"), objeto=gp._cafe), 1300)
    p.atores.append(clara)
    for n in (45, 46, 47):
        p.fala(n, antes=0.3)
    t_sai = p.pausa(0.2)
    p.pausa(1.2)
    clara.mov = lambda t, ts=t_sai: (700 * (1 - ease(t / 1.6)), 0) if t < ts else ((700 * ((t - ts) / 1.2), 0) if t < ts + 1.2 else None)
    for n in (48, 49, 50, 51):
        p.fala(n)
    p.pausa(0.3)
    P.append(p)

    # ===== CENA 8: o escândalo, dentro da casa 12 =====
    def entra(alvo_x, t_ini, dur_=1.0):
        """Entra pela porta da sala (no fundo, em PORTA_SALA) e anda até o lugar dele."""
        def mov(t):
            if t < t_ini:
                return None
            k = ease(min(1.0, (t - t_ini) / dur_))
            return ((PORTA_SALA[0] - alvo_x) * (1 - k), (PORTA_SALA[1] - 1000) * (1 - k) - abs(math.sin((t - t_ini) * 10)) * 12 * (k < 1))
        return mov
    p = Plano(fundo_sala, [
        Ator("dona", ficha_dona(objeto=ep._bolo), 1420, chao=1010, s=0.7, mov=entra(1420, 1.0)),
        Ator("bia", ficha(gp.BIA, olhar=1), 700, chao=1000, s=0.68, mov=entra(700, 0.5)),
        Ator("leo", ficha(gp.LEO, olhar=1), 380, chao=1000, s=0.68, mov=entra(380, 0.0))], musica=0.35, pre=2.1)
    p.sons.append((0.0, "porta"))
    for n in (52, 53, 54, 55, 56, 57):
        p.fala(n, antes=0.3)
    p.pausa(0.2)
    t_trov = p.marca("trovao")
    p.som("trovao")
    cra = onomatopeia("CRÁ-BUUUM!", 120, cor=(250, 250, 250), angulo=-6)

    def relampago(img, t, tt=t_trov):
        if 0 <= t - tt < 0.5:
            a = int(200 * (1 - (t - tt) / 0.5))
            img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 240, a)))
    p.extras.append(relampago)
    p.extras.append(lambda img, t, tt=t_trov: cola_pop(img, cra, t - tt, 640, 240) if 0 <= t - tt < 2.0 else None)
    p.pausa(1.0)
    for n in (58, 59, 60, 61):
        p.fala(n, antes=0.3)
    p.pausa(0.5)
    P.append(p)

    # ===== CENA 9: cadê o Pipoca? =====
    p = Plano(fundo_sala, [
        Ator("leo", ficha(gp.LEO, olhar=1, boca="o"), 600, chao=1000, s=0.68),
        Ator("bia", ficha(gp.BIA, olhar=-1), 950, chao=1000, s=0.68)], musica=0.6)
    p.fala(62)
    p.fala(63)
    p.pausa(0.5)
    P.append(p)
    p = Plano(fundo_jardim_crash, [], corte="seco", musica=0.0)
    p.pausa(0.1)
    t_crash = p.marca("crash")
    p.som("crash")
    crash = onomatopeia("CRASH!", 170, cor=(255, 80, 60), angulo=-8)
    p.extras.append(lambda img, t, tc=t_crash: cola_pop(img, crash, t - tc, 820 + int(10 * math.sin(t * 70)) * (t - tc < 0.6), 700))
    p.fala(64, antes=0.4, balao=(1350, 260, (1910, 520), 560, 50))
    p.pausa(0.5)
    P.append(p)
    p = plano_janela([(65, bal_j), (66, bal_j)], zoom_fim=1.22)
    P.append(p)

    # ===== TELA FINAL =====
    P.append(PlanoFuncao(tela_final(), 6.0, sons=[(0.15, "pop"), (0.5, "pop"), (0.7, "pop"), (0.9, "pop"), (2.6, "clique"), (3.6, "clique"), (3.65, "ding")], musica=1.4))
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
    conv = gc.adesivo("O ESCÂNDALO", 96, angle=-4)
    conv2 = gc.adesivo("DO SR. VALDEMAR", 80, angle=-4)
    botao = gc.botao_inscrever(70)
    inscrito = ta.botao_inscrito(70)
    t1, t2 = 2.6, 3.6

    def f(t, d):
        img = ta.burst(960, 540, 36, (116, 184, 236), (150, 206, 246), t * 0.10)
        dn = donas["fechada"]
        img.alpha_composite(dn, (330 - dn.width // 2, H - dn.height + 20 + ta.bob(t)))
        img = ep.acabamento(img)
        cola_pop(img, prox, t - 0.15, 1220, 220)
        cola_pop(img, conv, t - 0.5, 1220, 380)
        cola_pop(img, conv2, t - 0.7, 1240, 505)
        s = an.pop(t - 0.9)
        aperto = any(0 <= t - tc < 0.18 for tc in (t1, t2))
        b = inscrito if t >= t1 else botao
        if s > 0.02:
            sc = s * (0.92 if aperto else 1.0)
            bb = b.resize((max(1, int(b.width * sc)), max(1, int(b.height * sc))), Image.BICUBIC)
            if t2 <= t < t2 + 0.8:
                bb = bb.rotate(8 * math.sin((t - t2) * 30) * math.exp(-(t - t2) * 3), resample=Image.BICUBIC, expand=True)
            tr.cola(img, bb, 1220, 740)
        if 1.6 < t < t2 + 0.6:
            k = ease((t - 1.6) / 0.6)
            ta.mao_cursor(img, 1900 + (1170 - 1900) * k, 1100 + (820 - 1100) * k, aperto)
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
    a = voz_ + sfx + 0.07 * musica_fofoca(n) * duck * mus_g * fim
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
