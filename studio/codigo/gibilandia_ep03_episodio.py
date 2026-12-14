"""Gibilândia City, episódio 3 "O Churrasco de Boas-Vindas": o episódio inteiro, animado (1920x1080, 24 fps).

Mesmo motor do Ep. 1 e 2 (gibilandia_ep01_episodio.py). As cenas foram desenhadas antes do áudio final:
o tempo de cada plano e a boca vêm das falas gravadas (gibilandia_ep03_vozes.py), então regravar as vozes
não muda nada aqui, é só renderizar de novo.

Uso: python3 gibilandia_ep03_episodio.py <saida.mp4> [--ate SEGUNDOS] [--quadro SEGUNDO arquivo.png ...]
"""
import math
import os
import subprocess
import sys
from PIL import Image  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gibilandia_ep03_vozes as ev  # noqa: E402  (primeiro: aponta as falas para o Ep. 3)
import gibilandia_ep01_episodio as e1  # noqa: E402
import numpy as np  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402
import gibilandia_abertura as ga  # noqa: E402
import gibilandia_ep01 as ep  # noqa: E402
import gibilandia_ep01_anim as an  # noqa: E402
import gibilandia_ep02_episodio as e2  # noqa: E402
import gibilandia_ep03_cenas as c3  # noqa: E402
import gibilandia_personagens as gp  # noqa: E402
import gibilandia_titulo_opcoes as tto  # noqa: E402
import gibilandia_trailer as tr  # noqa: E402
import gibilandia_trailer_anim as ta  # noqa: E402
from gibilandia_personagens import INK, peca  # noqa: E402
import importlib  # noqa: E402
ev = importlib.reload(ev)  # o Ep. 2 (importado acima pelas peças) apontou as falas para ele: volta para o Ep. 3
e1.FALAS = {f[0]: f for f in ev.vz.falas()}
from gibilandia_ep01_episodio import W, H, Ator, Plano, PlanoFuncao, ficha, onomatopeia, cola_pop, ease, dur, boca_de  # noqa: E402

TITULO = "O Churrasco de Boas-Vindas"
CH = c3.CHAO
S = 0.72  # escala das pessoas no quintal
sem, ficha_dona_esq, cabeca_fred, espia = e2.sem, e2.ficha_dona_esq, e2.cabeca_fred, e2.espia

# ---------------- sons e vozes do Ep. 3 ----------------
_MEUS = {"bate-porta", "toc", "ding-dong", "papel", "cortina", "portao"}


def efeito(tipo):
    if tipo == "vush":  # o vush varrendo parecia rádio trocando de estação: no Ep. 3 o corte é mudo
        return np.zeros(10, np.float32)
    return ev.sfx(tipo) if tipo in _MEUS else e2._ORIG_EFEITO(tipo)


e1.efeito = efeito
e2.efeito = efeito


def prepara_vozes():
    """O miado (aprovado no Ep. 1) nas falas do Pipoca, e o 'A senhora não sabe?!' do Léo e da Bia juntos."""
    r = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", ev.MIADO, "-ar", str(e1.SR), "-ac", "1", "-f", "f32le", "-"],
                       capture_output=True, check=True)
    m = np.frombuffer(r.stdout, np.float32).copy()
    m = 0.55 * m / max(1e-3, np.abs(m).max())
    for n, f in e1.FALAS.items():
        if f[2] == "pipoca":
            e1._VOZ[n] = m
    x, y = e1.voz(38), e1.voz(41)
    z = np.zeros(max(len(x), len(y)), np.float32)
    z[:len(x)] += 0.7 * x
    z[:len(y)] += 0.7 * y
    e1._VOZ[38] = 0.85 * z / max(1e-3, np.abs(z).max())
    e1._NIVEIS.pop(38, None)


# ---------------- peças ----------------

def farofa(img, X, Y, s):
    """Tigela de farofa nas mãos da Dona."""
    peca(img, lambda d: d.chord([X(-70), Y(-330), X(70), Y(-250)], 0, 180, fill=255), (240, 120, 160))
    peca(img, lambda d: d.chord([X(-62), Y(-332), X(62), Y(-300)], 180, 360, fill=255), (236, 200, 120), ow=4)
    d = ImageDraw.Draw(img)
    for k in range(-44, 50, 14):
        d.ellipse([X(k) - 3 * s, Y(-318) - 3 * s, X(k) + 3 * s, Y(-318) + 3 * s], fill=(200, 150, 70))


def espeto(img, X, Y, s):
    """Espeto com linguiça na mão do Léo."""
    d = ImageDraw.Draw(img)
    d.line([(X(60), Y(-290)), (X(200), Y(-420))], fill=(170, 170, 180), width=max(3, int(7 * s)))
    for k in (0.45, 0.7, 0.95):
        x, y = X(60 + 140 * k), Y(-290 - 130 * k)
        peca(img, lambda m, x=x, y=y: m.ellipse([x - 22 * s, y - 15 * s, x + 22 * s, y + 15 * s], fill=255), (170, 70, 60), ow=4)


def ficha_dona(olhar=-1, pose=("segura", "segura"), objeto=None):
    return ficha_dona_esq(pose=pose, objeto=objeto, olhar=olhar)


def entra(dx, durac=0.9, t0=0.0):
    """Entra pela direita (dx > 0) ou esquerda (dx < 0), pulinho de caminhada."""
    return lambda t: (dx * (1 - ease(min(1, max(0, t - t0) / durac))),
                      -abs(math.sin((t - t0) * 10)) * 14 * (t0 <= t < t0 + durac)) if t >= t0 else None


def sai(dx, ts_fn, durac=0.8):
    def f(t):
        ts = ts_fn()
        if ts is None or t < ts:
            return (0, 0)
        k = (t - ts) / durac
        return None if k >= 1 else (dx * ease(k), -abs(math.sin((t - ts) * 10)) * 14)
    return f


def fumaca_viva(img, t, x=270, y=CH - 680):
    """Fumacinha subindo da churrasqueira (em cima do fundo parado)."""
    for k in range(3):
        u = (t * 0.5 + k / 3) % 1
        r = 30 + 40 * u
        cx = x + 20 * math.sin(u * 6 + k)
        cy = y - u * 260
        if 0 < cy - r:
            peca(img, lambda d, cx=cx, cy=cy, r=r: d.ellipse([cx - r, cy - r * 0.8, cx + r, cy + r * 0.8], fill=255), (232, 232, 238), ow=4)


_FUNDOS = {}


def quintal(portao=0.0, pipoca_x=None):
    def f():
        chave = (portao, pipoca_x)
        if chave not in _FUNDOS:
            img = c3.fundo_quintal(portao)
            if pipoca_x:
                gp.pipoca(img, pipoca_x, CH, 0.62, olhando=1)
            _FUNDOS[chave] = img
        return _FUNDOS[chave].copy()
    return f


def bal(x, y=180, ponta=None, larg=560, size=38):
    return (min(max(x, 320), W - 320), y, ponta, larg, size)


def B(a, y=170, larg=560, dx=0):
    """Balão em cima da cabeça do ator a."""
    hx, hy = a.cabeca()
    return (min(max(hx + dx, larg / 2 + 30), W - larg / 2 - 30), y, (hx, hy - 30), larg, 38)


# ---------------- tela final ----------------

def tela_final(n=40):
    """Claquete do Ep. 4 (A Festa do Convite Misterioso), botão de inscrever com a seta do mouse e a Dona olhando para a câmera (gancho + inscrição)."""
    texto = e1.FALAS[n][4]
    T_CLAQ, T_VOZ = 1.0, 1.5
    d_voz = dur(n)
    t1 = T_VOZ + d_voz * (texto.index("Se inscreve") + 6) / len(texto)
    t2 = T_VOZ + d_voz * (texto.index("notificações") + 6) / len(texto)
    donas = {}
    for b in ("fechada", "meia", "aberta"):
        L = Image.new("RGBA", (1400, 1700))
        gp.pessoa(L, 700, 1650, 1.55, ficha_dona(olhar=0, pose=("baixo", "cintura"))(b))
        donas[b] = L.crop(L.getbbox())
    corpo, bat, (hx, hy) = tto.claquete_partes(4, "A FESTA DO", "CONVITE MISTERIOSO", w=640)
    CX, y0, BY = 1180, 300, 790
    Lb = max(bat.size) * 2
    base_bat = Image.new("RGBA", (Lb, Lb))
    base_bat.alpha_composite(bat, (Lb // 2, Lb // 2 - bat.height))
    rots = {}
    botao = e2.botao_reto("INSCREVA-SE", (228, 30, 36))
    inscrito = e2.botao_reto("INSCRITO", (120, 120, 130))

    def angulo(t):
        if t < T_CLAQ - 0.14:
            return 13.0
        if t < T_CLAQ:
            return 13.0 * (1 - ease((t - (T_CLAQ - 0.14)) / 0.14))
        return 3.0 * math.exp(-(t - T_CLAQ) * 9) * abs(math.sin((t - T_CLAQ) * 25))

    def f(t, d):
        img = ta.burst(960, 540, 36, (116, 184, 236), (150, 206, 246), t * 0.10)
        dn = donas[boca_de(n, t - T_VOZ) if t >= T_VOZ else "fechada"]
        img.alpha_composite(dn, (340 - dn.width // 2, H - int(dn.height * 0.80)), (0, 0, dn.width, int(dn.height * 0.80)))
        img = ep.acabamento(img)
        s = an.pop(t - 0.15)
        if s > 0.02:
            ang = round(angulo(t), 1)
            if ang not in rots:
                rots[ang] = base_bat.rotate(ang, resample=Image.BICUBIC)
            pc = Image.new("RGBA", (corpo.width, corpo.height + Lb // 2))
            pc.alpha_composite(corpo, (0, Lb // 2))
            pc.alpha_composite(rots[ang].crop((Lb // 2 - hx, 0, Lb // 2 - hx + corpo.width, Lb // 2)), (0, hy))
            tremor = int(6 * math.sin(t * 80) * math.exp(-(t - T_CLAQ) * 10)) if t > T_CLAQ else 0
            cy = y0 - Lb // 2 + pc.height / 2
            if s < 0.999:
                pc = pc.resize((max(1, int(pc.width * s)), max(1, int(pc.height * s))), Image.BICUBIC)
            img.alpha_composite(pc, (int(CX - pc.width / 2), int(cy - pc.height / 2 + tremor)))
        s = an.pop(t - 1.4)
        aperto = any(0 <= t - tc < 0.18 for tc in (t1, t2))
        b = inscrito if t >= t1 else botao
        if s > 0.02:
            sc = s * (0.92 if aperto else 1.0)
            bb = b.resize((max(1, int(b.width * sc)), max(1, int(b.height * sc))), Image.BICUBIC)
            tr.cola(img, bb, CX, BY)
        if t1 - 1.2 < t < t2 + 0.6:
            k = ease((t - (t1 - 1.2)) / 1.1)
            e2.seta_mouse(img, 1900 + (CX + 60 - 1900) * k, 1100 + (BY + 10 - 1100) * k, aperto, 0.9)
        return img
    total = T_VOZ + d_voz + 1.2
    sons = [(0.15, "pop"), (T_CLAQ, "claquete"), (1.4, "pop"), (T_VOZ, ("voz_solta", n)),
            (t1, "clique"), (t2, "clique"), (t2 + 0.05, "ding")]
    return PlanoFuncao(f, total, sons=sons, musica=0)


# ---------------- o episódio ----------------

def episodio():
    P = []
    prepara_vozes()

    # ===== capa no primeiro segundo (miniatura em 0,5 s) =====
    import gibilandia_capa_ep as gce
    capa_img = gce.capa_v2(3, TITULO).convert("RGBA")
    P.append(PlanoFuncao(lambda t, d: capa_img.copy(), 0.6, corte="seco", musica=0, sons=[(0.0, "pop")]))

    # ===== CENA 1: janela da Dona Gibi (sozinha: olha para a câmera) =====
    fundo1, _, pos1, frente1 = ep.cena1_camadas()
    dj = {b: ep.dona_janela(e1.BOCA_DONA[b], olhar=0) for b in ("fechada", "meia", "aberta")}
    dona = Ator("dona", sprites=lambda b: (dj[b], pos1))
    p = Plano(lambda: fundo1.copy(), [dona], corte="seco")
    for n in (1, 2):
        p.fala(n, balao=(1560, 250, (1240, 430), 440, 40))
    p.extras_antes.append(lambda img, t: img.alpha_composite(frente1))
    dd = p.duracao
    p.zoom = lambda t: (1 + 0.10 * ease(t / dd), (1000, 520))
    P.append(p)

    # ===== ABERTURA =====
    f, d = ga.abertura(3, TITULO, modelo="etiqueta")
    P.append(PlanoFuncao(f, d, sons=[(0.0, "vinheta")], musica=0.0))

    # ===== CENA 2: quintal, a Dona chega com a farofa =====
    leo = Ator("leo", ficha(dict(gp.LEO_BRASA, pose=("baixo", "baixo"), olhar=1)), 520, chao=CH, s=S)
    bia = Ator("bia", ficha(dict(gp.BIA, olhar=1)), 850, chao=CH, s=S)
    dona = Ator("dona", ficha_dona(olhar=-1, objeto=farofa), 1250, chao=CH, s=S)
    dona.mov = entra(700, 1.0)
    p = Plano(quintal(0.8, pipoca_x=1000), [leo, bia, dona], corte="seco", pre=1.1)
    p.som("portao", -0.9)
    p.extras_antes.insert(0, lambda img, t: fumaca_viva(img, t))
    p.fala(3, balao=B(leo, dx=120))
    p.fala(4, balao=B(dona))
    p.fala(5, balao=B(bia))
    p.fala(6, balao=B(dona, larg=640))
    t7 = p.fala(7, balao=B(leo, dx=120))
    cof = onomatopeia("COF! COF!", 70, cor=(200, 200, 210), angulo=-8)
    p.extras.append(lambda img, t: cola_pop(img, cof, t - t7, 330, 430) if 0 <= t - t7 < 1.5 else None)
    t8 = p.fala(8)
    mrau = onomatopeia("MRAU.", 60, cor=(255, 170, 60), angulo=-6)
    p.extras.append(lambda img, t: cola_pop(img, mrau, t - t8, 1000, 700) if 0 <= t - t8 < 1.3 else None)
    p.pausa(0.4)
    P.append(p)

    # ===== CENA 3: o portão, os moradores novos chegando =====
    def turma_esq():
        """A Dona cochichando com o Léo, à esquerda; a Bia no meio, recebendo."""
        return (Ator("leo", ficha(dict(gp.LEO_BRASA, pose=("baixo", "baixo"), olhar=1)), 470, chao=CH, s=S),
                Ator("dona", ficha_dona(olhar=1, objeto=farofa), 740, chao=CH, s=S),
                Ator("bia", ficha(dict(gp.BIA, olhar=1)), 1020, chao=CH, s=S))

    # 3a: Zuleide e Bené
    leo, dona, bia = turma_esq()
    zul = Ator("zuleide", ficha(dict(gp.ZULEIDE, olhar=-1)), 1340, chao=CH, s=S, mov=entra(700, 1.0))
    ben = Ator("bene", ficha(dict(gp.BENE, olhar=-1)), 1640, chao=CH, s=S, mov=entra(700, 1.2))
    p = Plano(quintal(1.0), [leo, dona, bia, zul, ben], pre=1.2)
    p.som("portao", -1.1)
    p.fala(9, balao=B(zul))
    p.fala(10, balao=B(ben))
    p.fala(11, balao=B(zul, larg=620))
    p.fala(12, balao=B(ben))
    p.fala(13, balao=B(dona, larg=600))
    p.pausa(0.3)
    P.append(p)

    # 3b: Kaique
    leo, dona, bia = turma_esq()
    kai = Ator("kaique", ficha(dict(gp.KAIQUE, olhar=-1)), 1450, chao=CH, s=S, mov=entra(600, 0.8))
    p = Plano(quintal(1.0), [leo, dona, bia, kai], pre=0.9)
    p.fala(14, balao=B(kai, larg=640))
    p.fala(15, balao=B(dona))
    p.fala(16, balao=B(leo, dx=120))
    p.fala(17, balao=B(kai, larg=600))
    p.fala(18, balao=B(dona))
    p.pausa(0.3)
    P.append(p)

    # 3c: Leila
    leo, dona, bia = turma_esq()
    lei = Ator("leila", ficha(dict(gp.LEILA, olhar=-1)), 1450, chao=CH, s=S, mov=entra(600, 0.8))
    p = Plano(quintal(1.0), [leo, dona, bia, lei], pre=0.9)
    p.fala(19, balao=B(lei, larg=660))
    p.fala(20, balao=B(lei, larg=660))
    p.fala(21, balao=B(dona, larg=640))
    p.pausa(0.3)
    P.append(p)

    # 3d: Padre Juca
    leo, dona, bia = turma_esq()
    pad = Ator("padre", ficha(dict(gp.PADRE, olhar=-1)), 1450, chao=CH, s=S, mov=entra(600, 0.9))
    p = Plano(quintal(1.0), [leo, dona, bia, pad], pre=1.0)
    p.fala(22, balao=B(pad))
    p.fala(23, balao=B(dona))
    p.fala(24, balao=B(pad, larg=600))
    p.pausa(0.2)
    P.append(p)

    # 3e: a Dona para a câmera (close)
    dona = Ator("dona", ficha_dona(olhar=0, objeto=farofa), 960, chao=CH + 380, s=1.25)
    p = Plano(quintal(1.0), [dona], corte="seco", pre=0.1)
    p.fala(25, balao=(1420, 200, (1150, 330), 520, 40))
    p.pausa(0.5)
    P.append(p)

    # ===== CENA 4: a mesa, a turma de sempre =====
    orl = Ator("orlando", ficha(dict(gp.ORLANDO, olhar=1)), 430, chao=CH, s=S)
    mar = Ator("mari", ficha(dict(gp.MARI, olhar=1)), 820, chao=CH, s=S)
    tit = Ator("tito", ficha(sem(gp.TITO, "objeto", pose=("cintura", "baixo"), olhar=-1)), 1200, chao=CH, s=S)
    kai = Ator("kaique", ficha(dict(gp.KAIQUE, olhar=-1, pose=("baixo", "baixo"))), 1580, chao=CH, s=S)
    p = Plano(quintal(1.0, pipoca_x=230), [orl, mar, tit, kai], pre=0.4)
    p.fala(26, balao=B(orl, dx=150))
    t27 = p.fala(27)
    p.extras.append(lambda img, t: cola_pop(img, mrau, t - t27, 230, 700) if 0 <= t - t27 < 1.3 else None)
    p.fala(28, balao=B(mar, larg=640))
    p.fala(29, balao=B(tit, larg=680))
    t30 = p.fala(30, balao=B(kai))
    haha = onomatopeia("HAHAHA!", 80, cor=(255, 214, 60), angulo=8)
    p.extras.append(lambda img, t: cola_pop(img, haha, t - t30, 1580, 520) if 0 <= t - t30 < 1.6 else None)
    p.pausa(0.3)
    P.append(p)

    # 4b: a Clara oferece ajuda com a faca
    leo = Ator("leo", ficha(dict(gp.LEO_BRASA, pose=("baixo", "baixo"), olhar=1)), 560, chao=CH, s=S)
    cla = Ator("clara", ficha(dict(gp.CLARA, olhar=-1, pose=("cintura", "baixo"))), 960, chao=CH, s=S)
    p = Plano(quintal(1.0), [leo, cla], pre=0.3)
    p.extras_antes.insert(0, lambda img, t: fumaca_viva(img, t))
    p.fala(31, balao=B(cla, larg=600))
    tg = p.pausa(0.9)  # todo mundo se olha
    glup = onomatopeia("GLUP.", 70, cor=(120, 200, 255), angulo=-6)
    p.extras.append(lambda img, t: cola_pop(img, glup, t - tg + 0.8, 720, 380) if 0 <= t - tg + 0.8 < 1.2 else None)
    p.fala(32, balao=B(leo, dx=120))
    p.pausa(0.6)
    P.append(p)

    # ===== CENA 5: o homem de roupão =====
    bia = Ator("bia", ficha(dict(gp.BIA, olhar=1)), 900, chao=CH, s=S)
    ric = Ator("richard", ficha(dict(gp.RICHARD, olhar=-1)), 1380, chao=CH, s=S)
    p = Plano(quintal(1.0), [bia, ric], corte="seco", pre=0.2)
    p.som("bate-porta")
    p.pausa(0.3)
    ric.mov = entra(700, 1.1, t0=0.3)
    p.pausa(1.0)
    p.fala(33, balao=B(ric, larg=600))
    p.fala(34, balao=B(bia, larg=580))
    p.fala(35, balao=B(ric, larg=700))
    ts = p.marca("sai")
    ric.mov = (lambda m_in, ts=ts: lambda t: m_in(t) if t < ts else (
        None if t > ts + 0.9 else (700 * ease((t - ts) / 0.9), -abs(math.sin((t - ts) * 10)) * 14)))(ric.mov)
    p.pausa(0.5)
    p.som("bate-porta")
    p.pausa(0.5)
    P.append(p)

    # 5b: ninguém sabe quem é (e o Fred espiando por cima do muro)
    lei = Ator("leila", ficha(dict(gp.LEILA, olhar=1)), 640, chao=CH, s=S)
    dona = Ator("dona", ficha_dona(olhar=-1, objeto=farofa), 950, chao=CH, s=S)
    leo = Ator("leo", ficha(dict(gp.LEO_BRASA, pose=("baixo", "baixo"), olhar=-1)), 1260, chao=CH, s=S)
    bia = Ator("bia", ficha(dict(gp.BIA, olhar=-1)), 1560, chao=CH, s=S)
    p = Plano(quintal(1.0), [lei, dona, leo, bia], pre=0.3)
    p.extras_antes.insert(0, lambda img, t: fumaca_viva(img, t))
    p.fala(36, balao=B(lei))
    p.fala(37, balao=B(dona))
    p.fala(38, balao=(1410, 170, (1410, CH - 600 * S - 30), 620, 40))  # os dois juntos
    p.fala(39, balao=B(lei))
    tf = p.marca("fred")
    p.som("pop", 0.1)
    fred = cabeca_fred(190)
    MURO_TOPO = 452  # a cabeça sobe por trás do muro: só desenha o que fica acima dele

    def fred_no_muro(img, t):
        camada = Image.new("RGBA", img.size, (0, 0, 0, 0))
        espia(camada, fred, t, tf + 0.1, 470, MURO_TOPO, MURO_TOPO - int(fred.height * 0.62), fica=0.9)
        camada.paste((0, 0, 0, 0), (0, MURO_TOPO, img.width, img.height))
        img.alpha_composite(camada)
    p.extras_antes.append(fred_no_muro)
    p.pausa(1.6)
    P.append(p)

    # ===== TELA FINAL: gancho da Dona emendado na inscrição =====
    P.append(tela_final(40))
    return P


def main():
    e1.episodio = episodio
    e1.main()


if __name__ == "__main__":
    main()
