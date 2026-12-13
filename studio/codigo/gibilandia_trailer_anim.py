"""Trailer fixo do canal Gibilândia City, animado (1920x1080, 24 fps), com a voz da Dona Gibi e música feita por código.

Vozes: studio/gibilandia/trailer/vozes/t1.wav ... t9.wav (gibilandia_trailer_voz.py).
Cada quadro dura o tempo da sua fala. Entre um quadro e outro, o novo entra deslizando, como virar a página do gibi.
Uso: python3 gibilandia_trailer_anim.py <saida.mp4>
"""
import math
import os
import subprocess
import sys
import wave

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402
import gibilandia_canal as gc  # noqa: E402
import gibilandia_ep01 as ep  # noqa: E402
import gibilandia_ep01_anim as an  # noqa: E402
import gibilandia_personagens as gp  # noqa: E402
import gibilandia_trailer as tr
import gibilandia_textos as gt
import gibilandia_fundos as gf  # noqa: E402
from gibilandia_personagens import INK, pessoa  # noqa: E402

W, H, FPS, SR = 1920, 1080, 24, 44100
an.VEL_VOZ = 1.4  # pedido da dona: trailer mais ligeiro
an.VOZES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "gibilandia", "trailer", "vozes")
ANTES, DEPOIS = 0.12, 0.22  # respiro antes e depois de cada fala
SLIDE = 0.2  # duração da troca de quadro
BOCA_DONA = {"fechada": "sorriso", "meia": "meia", "aberta": "aberta"}

eventos = []  # (tempo, tipo de som) para a trilha


def camada(desenho):
    L = Image.new("RGBA", (W, H))
    desenho(L)
    return L


def cola_pop(img, L, t, ancora):
    an.cola_escalado(img, L, an.pop(t), ancora)


def recordatorio_camada(texto, **kw):
    return camada(lambda L: tr.recordatorio(L, texto, **kw))


def cola_desce(img, L, t):
    """A caixa de narração desce do alto e assenta."""
    if t <= 0:
        return
    dy = int(-260 * (1 - an.ease_out(t / 0.35)))
    if dy == 0:
        img.alpha_composite(L)
    else:
        tmp = Image.new("RGBA", (W, H))
        tmp.paste(L, (0, dy))
        img.alpha_composite(tmp)


def adesivo_camada(texto, cx, cy, **kw):
    return camada(lambda L: tr.cola(L, gc.adesivo(texto, **kw), cx, cy))


def lettering_camada(texto, cx, cy, size, **kw):
    return camada(lambda L: tr.cola(L, gc.lettering(texto, size, **kw), cx, cy))


def burst(cx, cy, n, c1, c2, giro):
    img = Image.new("RGBA", (W, H), c1)
    d = ImageDraw.Draw(img)
    R = 4000
    for k in range(0, n, 2):
        a0, a1 = 2 * math.pi * k / n + giro, 2 * math.pi * (k + 1) / n + giro
        d.polygon([(cx, cy), (cx + R * math.cos(a0), cy + R * math.sin(a0)), (cx + R * math.cos(a1), cy + R * math.sin(a1))], fill=c2)
    return img


def manga_claro(cx, cy, semente):
    """Fundo de mangá bem claro: creme com linhas de velocidade cinza-claro saindo do centro."""
    import random
    img = Image.new("RGBA", (W, H), (252, 250, 244, 255))
    d = ImageDraw.Draw(img)
    rnd = random.Random(semente)
    for i in range(90):
        a = i / 90 * 2 * math.pi + rnd.uniform(-0.02, 0.02)
        w = 0.008 + rnd.random() * 0.012
        r0 = 330 + rnd.random() * 160
        d.polygon([(cx + math.cos(a - w) * 2600, cy + math.sin(a - w) * 2600),
                   (cx + math.cos(a) * r0, cy + math.sin(a) * r0),
                   (cx + math.cos(a + w) * 2600, cy + math.sin(a + w) * 2600)], fill=(214, 212, 206))
    return img


def dona_busto(boca, k, janela=True):
    im = ep.dona_img(boca, janela).crop((0, 440, 1080, 1700))
    return im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS)


def bob(t, amp=4, f=0.9):
    """Desligado: regra da dona, personagem parado não balança."""
    return 0


# ---------------- quadros ----------------

def q1(fala):
    fundo, dona, pos, frente = ep.cena1_camadas()
    donas = {b: ep.dona_janela(BOCA_DONA[b]) for b in ("fechada", "meia", "aberta")}
    bal = camada(lambda L: ep.balao(L, tr.FALAS[0].upper(), 1640, 250, (1260, 430), larg=420, size=40))
    eventos.append((0.25, "pop"))

    def f(t, dur):
        img = fundo.copy()
        img.alpha_composite(donas[an.boca(fala, t)], (pos[0], pos[1] + bob(t)))
        img.alpha_composite(frente)
        img = ep.acabamento(img)
        cola_pop(img, bal, t - 0.25, (1260, 430))
        return an.zoom(img, 1 + 0.05 * an.ease_out(t / dur), (1010, 540))
    return f


def q2(fala):
    rua = Image.new("RGBA", (W, H))
    ep.cena_rua(rua, com_caminhao=False)
    rua = ep.acabamento(rua)
    logo = lettering_camada("GIBILÂNDIA", 1000, 560, 150, stroke=14, shadow=14, angle=4)
    city = camada(lambda L: tr.cola(L, gc.adesivo("CITY", 90, angle=4), 1420, 690))
    rec = recordatorio_camada(tr.FALAS[1], x=600, y=60, larg=760)
    eventos.extend([(0.2, "pop"), (0.55, "pop")])

    def f(t, dur):
        img = an.zoom(rua, 1.10 - 0.10 * an.ease_out(t / dur), (960, 600)).copy()
        cola_pop(img, logo, t - 0.2, (1000, 560))
        cola_pop(img, city, t - 0.55, (1420, 690))
        cola_desce(img, rec, t - 0.1)
        return img
    return f


def q3(fala):
    base = ep.cena2(baloes=False, colo=True)
    nome = camada(lambda L: tr.cola(L, gt.nome("papel", "LÉO & BIA", 84, (63, 124, 199), angulo=-3), 1000, 150))
    rec = recordatorio_camada(tr.FALAS[2], x=60, y=50, larg=560, size=36)
    eventos.append((0.5, "pop"))

    def f(t, dur):
        img = an.zoom(base, 1 + 0.06 * an.ease_out(t / dur), (1000, 600)).copy()
        cola_desce(img, rec, t - 0.1)
        cola_pop(img, nome, t - 0.5, (1000, 150))
        return img
    return f


def cartao(ficha, nome, cor_nome, c1, c2, frase, extra=None, legenda=None, t_extra=1.0, estilo="tarja", tema=None,
           fundo=None, atras=None, frente=None, selo=None, nome_x=1440, cor_leg=None):
    """fundo: cenário fixo no lugar da explosão; atras/frente: peças desenhadas antes/depois do personagem
    (ex.: moto do Tito); selo: (imagem, x, y) adesivo que pula do lado do nome."""
    # tchau: o antebraço balança pelo cotovelo; quadros prontos para alguns ângulos
    ACENOS = list(range(-24, 25, 6))
    X = lambda x: 620 + x * 1.32  # noqa: E731
    Y = lambda y: 1010 + y * 1.32  # noqa: E731

    def desenha_pessoa(L, ac):
        if atras:
            atras(L, X, Y, 1.32)
        pessoa(L, 620, 1010, 1.32, tr.tchau(ficha, ac))
        if frente:
            frente(L, X, Y, 1.32)
    pers = {ac: camada(lambda L, ac=ac: desenha_pessoa(L, ac)) for ac in ACENOS}
    sl = camada(lambda L: tr.cola(L, selo[0], selo[1], selo[2])) if selo else None
    ext = camada(extra) if extra else None
    chao = camada(lambda L: (ImageDraw.Draw(L).rectangle([0, 1000, W, H], fill=(214, 210, 200)),
                             ImageDraw.Draw(L).line([(0, 1000), (W, 1000)], fill=INK, width=6)))
    img_nome = gt.nome(estilo, nome, 190 if len(nome) < 9 else 150, tema, angulo=4)
    nm = camada(lambda L: tr.cola(L, img_nome, nome_x, 540))
    # legenda colada logo embaixo do nome (sem espaço sobrando)
    img_leg = gt.legenda(legenda, cor_leg or cor_nome, 42, angulo=2) if legenda else None
    leg_y = 540 + img_nome.height // 2 + (img_leg.height // 2 - 30 if img_leg else 0)
    lg = camada(lambda L: tr.cola(L, img_leg, nome_x, leg_y)) if legenda else None
    rec = recordatorio_camada(frase, x=1000, y=60, larg=780)
    eventos.extend([(0.05, "boing"), (0.45, "pop"), (0.75, "pop"), (t_extra, "pop")])

    def f(t, dur):
        if fundo is not None:
            img = fundo.copy()
        else:
            img = burst(620, 1080, 30, c1, c2, t * 0.12)
            img.alpha_composite(chao)
        ac = 24 * math.sin(t * 2 * math.pi * 1.3)  # tchau, tchau!
        img.alpha_composite(pers[min(ACENOS, key=lambda v: abs(v - ac))])
        if ext is not None:
            cola_pop(img, ext, t - t_extra, (620, 500))
        img = ep.acabamento(img)
        cola_desce(img, rec, t - 0.15)
        cola_pop(img, nm, t - 0.45, (nome_x, 540))
        if lg is not None:
            cola_pop(img, lg, t - 0.75, (nome_x, leg_y))
        if sl is not None:
            cola_pop(img, sl, t - 0.6, (selo[1], selo[2]))
        return img
    return f


def q8(fala):
    donas = {b: dona_busto(BOCA_DONA[b], 0.80) for b in ("fechada", "meia", "aberta")}
    mesa = camada(lambda L: [ep.peca(L, lambda m: m.rounded_rectangle([1180, 860, 1900, 920], 20, fill=255), (150, 90, 50)),
                             ep.peca(L, lambda m: m.rectangle([1500, 920, 1580, H + 20], fill=255), (130, 76, 40)),
                             ep.peca(L, lambda m: m.ellipse([1360, 830, 1560, 870], fill=255), (250, 250, 250)),
                             ep.peca(L, lambda m: m.rounded_rectangle([1400, 740, 1520, 850], 30, fill=255), (240, 120, 150)),
                             ep.peca(L, lambda m: m.ellipse([1500, 765, 1560, 825], fill=255), (240, 120, 150))])
    pra = camada(lambda L: tr.cola(L, gt.nome("onda", "PRA VOCÊ", 66, angulo=4), 1745, 785))
    fundos_manga = [manga_claro(760, 520, k) for k in range(4)]
    bal = camada(lambda L: ep.balao(L, tr.FALAS[7].upper(), 1450, 230, (1000, 420), larg=600, size=38))
    eventos.extend([(0.25, "pop"), (1.2, "pop")])

    def f(t, dur):
        img = fundos_manga[int(t * 8) % 4].copy()  # linhas de mangá tremendo de leve
        dn = donas[an.boca(fala, t)]
        img.alpha_composite(dn, (760 - dn.width // 2, H - dn.height + 30 + bob(t)))
        img.alpha_composite(mesa)
        d = ImageDraw.Draw(img)
        for j, x in enumerate((1430, 1460, 1490)):  # fumacinha do café subindo
            y = 700 - ((t * 40 + j * 25) % 60)
            d.arc([x - 14, y - 35, x + 14, y + 35], 100, 260, fill=(250, 250, 250), width=6)
        img = ep.acabamento(img)
        cola_pop(img, bal, t - 0.25, (1000, 420))
        cola_pop(img, pra, t - 1.2, (1745, 785))
        return img
    return f


def mao_cursor(img, x, y, apertando):
    """A luvinha da Dona Gibi faz de cursor e aperta o botão."""
    s = 1.3 * (0.9 if apertando else 1.0)
    gp.luvinha(img, x, y, -30, s, (240, 196, 165), dedao=1)


def botao_inscrito(size):
    """Botão depois do clique: cinza, escrito INSCRITO (mesmo formato do INSCREVA-SE)."""
    from PIL import ImageFont
    f = ImageFont.truetype(gc.FONT, size)
    tw = int(f.getlength("INSCREVA-SE"))
    w, h = tw + 190, size + 64
    img = Image.new("RGBA", (w + 16, h + 16))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([14, 14, w + 14, h + 14], h // 2, fill=INK)
    d.rounded_rectangle([0, 0, w, h], h // 2, fill=(120, 120, 130), outline=INK, width=7)
    bx, by = 72, h / 2
    d.pieslice([bx - 26, by - 30, bx + 26, by + 22], 180, 360, fill=(255, 255, 255))
    d.rectangle([bx - 26, by - 4, bx + 26, by + 14], fill=(255, 255, 255))
    d.rectangle([bx - 33, by + 12, bx + 33, by + 20], fill=(255, 255, 255))
    d.ellipse([bx - 9, by + 18, bx + 9, by + 34], fill=(255, 255, 255))
    d.text((122 + tw / 2, h / 2 + 2), "INSCRITO", font=f, fill=(255, 255, 255), anchor="mm")
    return img.rotate(-2, resample=Image.BICUBIC, expand=True)


def q9(fala, dur_fala):
    donas = {b: dona_busto(BOCA_DONA[b], 0.62) for b in ("fechada", "meia", "aberta")}
    logo = lettering_camada("GIBILÂNDIA", 1220, 330, 170, stroke=15, shadow=15, angle=4)
    city = camada(lambda L: tr.cola(L, gc.adesivo("CITY", 100, angle=4), 1700, 460))
    botao = gc.botao_inscrever(70)
    inscrito = botao_inscrito(70)
    rec = recordatorio_camada("SE INSCREVE E ATIVA O SININHO!", x=860, y=770, larg=820, size=36)
    t_clique1, t_clique2 = 0.9, 1.9  # "se inscreve" e "ativa as notificações"
    eventos.extend([(0.15, "pop"), (0.45, "pop"), (0.5, "pop"), (t_clique1, "clique"), (t_clique2, "clique"),
                    (t_clique2 + 0.05, "ding")])

    def f(t, dur):
        img = burst(960, 540, 36, (116, 184, 236), (150, 206, 246), t * 0.10)
        dn = donas[an.boca(fala, t)]
        img.alpha_composite(dn, (330 - dn.width // 2, H - dn.height + 20 + bob(t)))
        img = ep.acabamento(img)
        cola_pop(img, logo, t - 0.15, (1220, 330))
        cola_pop(img, city, t - 0.45, (1700, 460))
        # botão: aparece, depois é apertado duas vezes e fica cinza de "inscrito"
        s = an.pop(t - 0.5)
        aperto = any(0 <= t - tc < 0.18 for tc in (t_clique1, t_clique2))
        b = botao
        if t >= t_clique1:
            b = inscrito
        if s > 0.02:
            sc = s * (0.92 if aperto else 1.0)
            bb = b.resize((max(1, int(b.width * sc)), max(1, int(b.height * sc))), Image.BICUBIC)
            if t >= t_clique2 and t - t_clique2 < 0.8:  # sininho balançando
                bb = bb.rotate(8 * math.sin((t - t_clique2) * 30) * math.exp(-(t - t_clique2) * 3), resample=Image.BICUBIC, expand=True)
            tr.cola(img, bb, 1180, 620)
        # mão-cursor chega até o botão
        if 0.55 < t < t_clique2 + 0.6:
            k = an.ease_out((t - 0.55) / 0.35)
            x = 1900 + (1130 - 1900) * k
            y = 1100 + (700 - 1100) * k
            mao_cursor(img, x, y, aperto)
        cola_desce(img, rec, t - 0.3)
        return img
    return f


# ---------------- montagem ----------------

def monta():
    vozes = [an.le_voz(f"t{k}") for k in range(1, 10)]
    if any(v is None for v in vozes):
        raise SystemExit("faltam vozes: rode gibilandia_trailer_voz.py")
    cenas, t0 = [], 0.0
    fichas = [
        lambda fl: cartao(gp.ORLANDO, "SEU ORLANDO", (60, 150, 70), (200, 236, 170), (170, 220, 140), tr.FALAS[3],
                          extra=tr._fala_rosa, legenda="O VÉIO DAS PLANTAS", t_extra=0.9, estilo="imagem", tema="jardim",
                          fundo=gf.fundo_orlando(), cor_leg=(255, 255, 255)),
        lambda fl: cartao(gp.MARI, "MARI", (60, 70, 160), (196, 214, 250), (170, 192, 244), tr.FALAS[4],
                          extra=tr._gotas_mari, legenda="ANSIOSA (E BEM PAGA)", t_extra=1.0, estilo="onda"),
        lambda fl: cartao({k: v for k, v in gp.TITO.items() if k != "objeto"}, "TITO", (240, 100, 30), (228, 212, 250), (206, 184, 244), tr.FALAS[5],
                          legenda="ENTREGADOR E COMEDIANTE", estilo="pow", tema=(240, 100, 30),
                          atras=gf.moto_atras, frente=gf.moto_frente, selo=(gf.adesivo_microfone(150), 1845, 390), nome_x=1560),
        lambda fl: cartao(gp.CLARA, "DRA. CLARA", (40, 160, 150), (190, 236, 228), (160, 220, 212), tr.FALAS[6],
                          extra=tr._shhh, legenda="SÓ FALA SUSSURRANDO", t_extra=1.0, estilo="vhs",
                          fundo=gf.fundo_clara(), cor_leg=(245, 130, 40)),
    ]
    construtores = [q1, q2, q3] + fichas + [q8]
    for k, v in enumerate(vozes):
        dur = ANTES + len(v) / SR + DEPOIS
        if k == 8:
            dur += 1.0  # o final fica um pouco mais na tela
        fala = an.envelope(v, ANTES)
        n_ev = len(eventos)
        f = q9(fala, len(v) / SR) if k == 8 else construtores[k](fala)
        for j in range(n_ev, len(eventos)):  # tempos dos sons ficam absolutos
            eventos[j] = (eventos[j][0] + t0, eventos[j][1])
        if k:
            eventos.append((t0, "vush"))
        cenas.append((t0, dur, f, v))
        print(f"quadro {k + 1}: {t0:.1f} a {t0 + dur:.1f} s", flush=True)
        t0 += dur
    return cenas, t0


def quadros(cenas, total):
    anterior = None
    for i in range(int(total * FPS)):
        t = i / FPS
        k = max(j for j, c in enumerate(cenas) if c[0] <= t + 1e-9)
        t0, dur, f, _ = cenas[k]
        img = f(t - t0, dur).convert("RGB")
        if k and t - t0 < SLIDE and anterior is not None:  # página nova entra pela direita
            x = int(W * (1 - an.ease_out((t - t0) / SLIDE)))
            tela = anterior.copy()
            tela.paste(img, (x, 0))
            ImageDraw.Draw(tela).line([(x, 0), (x, H)], fill=INK, width=10)
            img = tela
        else:
            anterior = img
        yield img


# ---------------- som ----------------

def pluck(freq, dur, rng):
    """Corda dedilhada (Karplus-Strong): som de violãozinho."""
    n = int(dur * SR)
    p = max(2, int(SR / freq))
    buf = rng.uniform(-1, 1, p).astype(np.float32)
    out = np.empty(n, np.float32)
    for i in range(n):
        out[i] = buf[i % p]
        buf[i % p] = 0.996 * 0.5 * (buf[i % p] + buf[(i + 1) % p])
    return out


def musica(n):
    """Trilha leve e alegre: violãozinho em arpejo e baixo, C - Am - F - G, 112 bpm."""
    rng = np.random.default_rng(3)
    a = np.zeros(n + SR * 3, np.float32)
    bpm = 112
    beat = 60 / bpm
    acordes = [(261.6, 329.6, 392.0), (220.0, 261.6, 329.6), (174.6, 220.0, 261.6), (196.0, 246.9, 293.7)]
    cache = {}

    def nota(fq, dur):
        chave = (round(fq, 1), dur)
        if chave not in cache:
            cache[chave] = pluck(fq, dur, rng)
        return cache[chave]
    t, compasso = 0.0, 0
    while t * SR < n:
        c = acordes[compasso % 4]
        ordem = [c[0], c[1], c[2], c[1] * 2, c[2], c[1], c[0] * 2, c[2]]
        for j, fq in enumerate(ordem):  # colcheias
            i0 = int((t + j * beat / 2) * SR)
            s = nota(fq, 0.9)
            a[i0:i0 + len(s)] += 0.35 * s
        for j in (0, 2):  # baixo
            i0 = int((t + j * beat) * SR)
            s = nota(c[0] / 2, 1.0)
            a[i0:i0 + len(s)] += 0.55 * s
        t += 4 * beat
        compasso += 1
    a = a[:n]
    return a / max(1e-3, np.abs(a).max())


def musica_engracada(n):
    """Trilha de comédia: tuba no "um" e acorde curtinho no "pá" (oom-pah), com xilofone saltitante. 140 bpm."""
    a = np.zeros(n + SR * 2, np.float32)
    beat = 60 / 140

    def hz(m):  # nota MIDI
        return 440 * 2 ** ((m - 69) / 12)

    def tuba(m, d=0.28):
        t = np.arange(int(d * SR)) / SR
        f = hz(m) * (1 - 0.02 * t / d)
        fase = 2 * np.pi * np.cumsum(f) / SR
        s = np.sin(fase) + 0.5 * np.sin(2 * fase) + 0.25 * np.sin(3 * fase)
        return s * np.clip(t / 0.015, 0, 1) * np.exp(-t * 6)

    def pa(notas, d=0.1):
        t = np.arange(int(d * SR)) / SR
        s = sum(np.sign(np.sin(2 * np.pi * hz(m) * t)) * 0.3 + np.sin(2 * np.pi * hz(m) * t) for m in notas)
        return 0.35 * s * np.exp(-t * 30)

    def xilo(m, d=0.25):
        t = np.arange(int(d * SR)) / SR
        f = hz(m)
        return (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * 4 * f * t) * np.exp(-t * 40)) * np.exp(-t * 14)

    def poe(s, t0, g):
        i0 = int(t0 * SR)
        if i0 < len(a):
            a[i0:i0 + len(s)] += g * s[: len(a) - i0]

    # (baixo um, baixo pá-quinta, acorde) por compasso: C, G7, C, F
    harm = [(48, 43, (60, 64, 67)), (43, 50, (59, 62, 65)), (48, 43, (60, 64, 67)), (41, 48, (60, 65, 69))]
    # melodia em colcheias (None = pausa), 4 compassos x 8
    mel = [76, None, 79, None, 76, None, 72, None,
           74, None, 77, None, 74, None, 71, None,
           76, 79, 84, None, 79, None, 76, None,
           77, None, 81, None, 79, 78, 77, 76,
           76, None, 72, None, 67, None, 72, None,
           74, None, None, 71, None, None, 67, None,
           72, None, 76, None, 79, None, 84, None,
           81, None, 77, None, 74, None, 79, None]
    t, k = 0.0, 0
    while t * SR < n:
        b1, b2, ac = harm[k % 4]
        poe(tuba(b1), t, 0.55)
        poe(tuba(b2), t + 2 * beat, 0.5)
        for j in (1, 3):
            poe(pa(ac), t + j * beat, 0.35)
        for j in range(8):
            m = mel[(k % 8) * 8 + j]
            if m is not None:
                poe(xilo(m), t + j * beat / 2, 0.45)
        t += 4 * beat
        k += 1
    a = a[:n]
    return a / max(1e-3, np.abs(a).max())


def efeito(tipo):
    tt = np.arange(int(0.6 * SR)) / SR
    if tipo == "pop":
        s = np.sin(2 * np.pi * (900 - 4000 * tt) * tt) * np.exp(-tt * 40)
        return 0.22 * s[: int(0.12 * SR)]
    if tipo == "boing":  # apito de êmbolo subindo (fiiiu!), entrada cômica do morador
        d = 0.35
        t = tt[: int(d * SR)]
        fq = 700 + 1300 * (t / d) ** 1.5
        s = np.sin(2 * np.pi * np.cumsum(fq) / SR) * (1 + 0.15 * np.sin(2 * np.pi * 9 * t))
        return 0.10 * s * np.clip(t / 0.03, 0, 1) * np.clip((d - t) / 0.06, 0, 1)
    if tipo == "clique":
        s = np.random.default_rng(1).standard_normal(len(tt)) * np.exp(-tt * 300)
        return 0.35 * s[: int(0.03 * SR)]
    if tipo == "ding":
        s = sum(np.sin(2 * np.pi * fq * tt) * np.exp(-tt * dk) for fq, dk in ((1318.5, 4), (2637, 7), (3951, 10)))
        return 0.16 * s
    if tipo == "vush":
        r = np.random.default_rng(2).standard_normal(int(0.3 * SR))
        r = np.convolve(r, np.ones(6) / 6, mode="same")
        return 0.06 * r * np.hanning(len(r))
    return np.zeros(1)


def audio(caminho, cenas, total):
    n = int(total * SR)
    voz = np.zeros(n, np.float32)
    for t0, _, _, v in cenas:
        i0 = int((t0 + ANTES + 0.08) * SR)
        v = 0.9 * v / max(1e-3, np.abs(v).max())
        voz[i0:i0 + len(v)] += v[: n - i0]
    # música abaixa quando a Dona fala (ducking) e some no fim
    env = np.convolve(np.abs(voz), np.ones(SR // 5) / (SR // 5), mode="same")
    duck = 1 - 0.6 * np.clip(env / 0.08, 0, 1)
    fim = np.clip((total - np.arange(n) / SR) / 1.5, 0, 1)
    a = voz + 0.07 * musica_engracada(n) * duck * fim
    for te, tipo in eventos:
        s = efeito(tipo)
        i0 = int(te * SR)
        if 0 <= i0 < n:
            a[i0:i0 + len(s)] += s[: n - i0]
    a = np.clip(a, -1, 1)
    with wave.open(caminho, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((a * 32767).astype(np.int16).tobytes())


def main(saida):
    cenas, total = monta()
    wav = saida.replace(".mp4", ".wav")
    audio(wav, cenas, total)
    print(f"duração {total:.1f} s", flush=True)
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-i", wav, "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-preset", "medium",
           "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", saida]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for k, q in enumerate(quadros(cenas, total)):
        p.stdin.write(q.tobytes())
        if k % 120 == 0:
            print("quadro", k, flush=True)
    p.stdin.close()
    p.wait()
    os.remove(wav)
    print("ok", saida)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "trailer.mp4")
