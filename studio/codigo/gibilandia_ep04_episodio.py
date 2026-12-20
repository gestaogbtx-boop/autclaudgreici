"""Gibilândia City, episódio 4 "A Festa do Convite Misterioso": o episódio inteiro, animado (1920x1080, 24 fps).

Mesmo motor do Ep. 1 a 3 (gibilandia_ep01_episodio.py), com uma diferença: o som é o ÁUDIO APROVADO pela dona
(ep04/audio-ep04-dona_tts_unico.wav), usado inteiro e sem mexer. O tempo de cada plano e a boca de quem fala
seguem o tempo de cada fala dentro desse áudio (ep04/tempos-ep04.json, medido por gibilandia_ep04_tempos.py).

Uso: python3 gibilandia_ep04_episodio.py <saida.mp4> [--ate SEGUNDOS] [--quadro SEGUNDO arquivo.png ...]
"""
import json
import math
import os
import subprocess
import sys
from multiprocessing import Process

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402
import gibilandia_ep02_episodio as e2  # noqa: E402  (peças: Dona de lado, Fred espiando, botão, seta)
import gibilandia_ep01_episodio as e1  # noqa: E402
import gibilandia_abertura as ga  # noqa: E402
import gibilandia_ep01 as ep  # noqa: E402
import gibilandia_ep01_anim as an  # noqa: E402
import gibilandia_ep04_cenas as c4  # noqa: E402
import gibilandia_personagens as gp  # noqa: E402
import gibilandia_titulo_opcoes as tto  # noqa: E402
import gibilandia_trailer as tr  # noqa: E402
import gibilandia_trailer_anim as ta  # noqa: E402
from gibilandia_ep01_episodio import W, H, FPS, SR, Ator, Plano, PlanoFuncao, ficha, onomatopeia, cola_pop, ease, boca_de  # noqa: E402

TITULO = "A Festa do Convite Misterioso"
AQUI = os.path.dirname(os.path.abspath(__file__))
EP = os.path.join(AQUI, "..", "gibilandia", "ep04")
# 15/12/2026: a dona pediu a Dona Gibi um pouco mais rápida, sem mexer no timbre (gibilandia_ep04_dona_rapida.py)
AUDIO = os.path.join(EP, "audio-ep04-dona_rapida.wav")
_RAPIDA = json.load(open(os.path.join(EP, "tempos-ep04-dona_rapida.json")))


def N(t):
    """Hora do áudio aprovado antes -> hora no áudio de agora (as falas da Dona ficaram mais curtas)."""
    d = 0.0
    for a, b, L in _RAPIDA["mapa"]:
        if t >= b:
            d += (b - a) - L
        elif t > a:
            return a - d + (t - a) * L / (b - a)
    return t - d
CH = c4.CHAO
cabeca_fred, espia = e2.cabeca_fred, e2.espia
VERMELHO_DONA = (196, 22, 40)


def ficha_dona(pose=("segura", "segura"), objeto=None, olhar=-1):
    """A Dona Gibi de gala (pedido da dona, 15/12/2026): vestido longo vermelho, bem chique, com faixa dourada,
    lantejoulas e colar de pérolas. A cabeça é a de sempre."""
    base = e2.ficha_dona_esq(pose=pose, objeto=objeto, olhar=olhar)

    def f(b):
        d = base(b)
        d.update(camisa=VERMELHO_DONA, calca=VERMELHO_DONA, baixo="saia", sapato=c4.OURO, manga=VERMELHO_DONA,
                 detalhes_tronco=[c4._vestido_gala(VERMELHO_DONA, (255, 130, 140), d["pele"], lantejoula=c4.OURO_CLARO), c4._perolas])
        if objeto is c4.binoculo_rosto:
            d["detalhes_frente"] = list(d.get("detalhes_frente", [])) + [c4.maos_binoculo(d["pele"])]
            # a dona (16/12/2026): cotovelos para fora, braço menos dobrado
            d["bracos"] = lambda X, Y, s: [[(X(sx * 66), Y(-385)), (X(sx * 146), Y(-408)), (X(sx * 104), Y(-528))] for sx in (-1, 1)]
        return d
    return f

# n -> (quem, texto do balão). O texto é o que está gravado no áudio aprovado.
TEXTOS = {
    1: ("dona", "Convite dourado, mansão, tapete vermelho... E eu ainda não sei quem é o dono. Isso nunca aconteceu."),
    2: ("tito", "Esse smoking pinica, gente. Parece que tem formiga aqui dentro."),
    3: ("mari", "Pode ser alergia ao tecido. Eu li um artigo..."),
    4: ("tito", "Alergia a gente rica, isso sim."),
    5: ("richard", "Sejam bem-vindos à minha humilde residência."),
    6: ("bia", "Léo... é o moço do roupão!"),
    7: ("leo", "O que a gente ofereceu um pratinho!"),
    8: ("dona", "O homem do roupão... é o dono da mansão."),
    9: ("leila", "Hum... e será que ele é solteiro?"),
    10: ("richard", "Apresento a minha esposa, Priscila."),
    11: ("priscila", "Oi, gente. Amei o look de vocês. Muito... vintage."),
    12: ("richard", "E os meus herdeiros, Enzo e Valentina. Acabaram de chegar de Genebra. Estudam no Colégio Internacional Saint-Lumière de Montreux."),
    13: ("enzo", "Oi."),
    14: ("valentina", "Tem wi-fi aqui?"),
    15: ("dona", "Internato? Coitadinhos! Aposto que veem os pais duas vezes no ano."),
    16: ("valentina", "Uma vez."),
    17: ("richard", "Um brinde aos meus novos vizinhos! Obrigado pela presença de todos nesta noite tão... especial."),
    19: ("kaique", "Tim-tim, família! Festa braba demais!"),
    20: ("padre", "Que Deus abençoe essa bebida. E o dono dela."),
    21: ("bene", "Zuleide, ele disse que é pra beber tudo?"),
    22: ("zuleide", "Bené, deixa de ser pobretão! É pra brindar e beber um golinho, não virar a taça."),
    23: ("dona", "E o senhor faz o quê da vida, seu Richard?"),
    24: ("richard", "Ah... família tradicional, Dona Gibi. Dinheiro antigo. Meu bisavô era conde."),
    25: ("kaique", "Saquei! O senhor é um old money. Chique, hein, Seu Richardí!"),
    26: ("dona", "Conde de onde?"),
    27: ("richard", "De um lugar muito longe, a senhora não conhece. Olhem os carros na garagem!"),
    28: ("leo", "Quantos carros!"),
    29: ("richard", "Seis. Um para cada dia da semana."),
    30: ("bia", "E no domingo?"),
    31: ("richard", "No domingo eu vou de helicóptero."),
    32: ("dona", "Conde de lugar nenhum... Esse homem tá escondendo alguma coisa."),
    33: ("leila", "Gente, o que é esse ovinho preto?"),
    34: ("bia", "Caviar. Ovo de peixe."),  # dona, 16/12/2026: a voz gravada soa como a Bia; no bufê quem responde é a Bia
    35: ("leila", "Ovo de PEIXE? E eu achando que era chia."),
    36: ("tito", "E isso aqui? Escargô?"),
    37: ("bia", "É caracol."),
    38: ("tito", "Moço, tem um pãozinho com linguiça?"),
    39: ("leila", "E essa espuma verde?"),
    40: ("bia", "Diz aqui que é espuma de pepino."),
    41: ("tito", "Pagam caro pra comer o pepino depois de bater no liquidificador."),
    42: ("dona", "Saindo no meio da festa... Aonde a senhora vai, doutora?"),
    43: ("dona", "Que saco é esse?"),
    44: ("dona", "Ai, meu Deus! Ela me viu!"),
    45: ("dona", "Se eu sumir na semana que vem, vocês já sabem quem foi. Se inscreve e ativa as notificações pra não perder o próximo capítulo."),
}
T = {int(k): v for k, v in _RAPIDA["tempos"].items()}  # a 18 é o "Saúde!" de todo mundo, entre a fala 17 e a 19
TOTAL_AUDIO = _RAPIDA["total"]
T_VINHETA = N(16.84)  # a vinheta já está dentro do áudio, começa aqui e dura 8 s


def prepara_vozes():
    """As falas são pedaços do áudio aprovado: servem só para a boca mexer na hora certa (o som final é o arquivo inteiro)."""
    r = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", AUDIO, "-ar", str(SR), "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True)
    x = np.frombuffer(r.stdout, np.float32).copy()
    e1.FALAS = {n: (n, 0, q, t, t) for n, (q, t) in TEXTOS.items()}
    e1._VOZ.clear()
    e1._NIVEIS.clear()
    for n in TEXTOS:
        e1._VOZ[n] = x[int(T[n][0] * SR): int(T[n][1] * SR)]


# ---------------- montagem pelo relógio do áudio ----------------

class PlanoT(Plano):
    """Plano que acaba numa hora marcada do áudio (fim), e não 0,2 s depois da última fala.
    anim: desenhos que se mexem no fundo, atrás dos personagens (estrelas, água da fonte, helicóptero)."""
    fim = None
    anim = ()
    _tq = 0.0

    @property
    def duracao(self):
        return self.fim if self.fim is not None else self.t + 0.2

    def fundo(self):
        base = super().fundo()
        if not self.anim:
            return base
        img = base.copy()
        for f in self.anim:
            f(img, self._tq)
        return img

    def quadro(self, t):
        self._tq = t
        atual = self.fala_em(t)
        for a in self.atores:
            a._t, a._fala = t, (atual[0] if atual and atual[2] == a.quem else None)
        return super().quadro(t)


class AtorG(Ator):
    """Ator que muda de pose com o tempo: var(t, fala) devolve o que troca na ficha (ou None)."""
    var, _t, _fala = None, 0.0, None

    def sprite(self, b):
        ov = self.var(self._t, self._fala) if self.var else None
        chave = (b, tuple(sorted(ov.items(), key=lambda kv: kv[0])) if ov else None)
        if chave not in self.cache:
            L = Image.new("RGBA", (W + 1200, H + 400))
            ox, oy = 600, 200
            d = dict(self.ficha(b))
            if ov:
                d.update(ov)
            if "bracos" in d:  # braços desenhados do nosso jeito: bracos(X, Y, s) devolve os pontos dos dois braços
                d["detalhes_tronco"] = [lambda img, X, Y, s, d=d: d["_bracos"].__setitem__(slice(None), d["bracos"](X, Y, s))] + list(d.get("detalhes_tronco", []))
            gp.pessoa(L, ox + self.x, oy + self.chao, self.s, d)
            bb = L.getbbox()
            self.cache[chave] = (L.crop(bb), (bb[0] - ox, bb[1] - oy))
        return self.cache[chave]


_FASE = [0]


def gesto(pose, olhar=0, tem_objeto=False):
    """Braço que mexe (a dona: "não deixa os personagens fixos"): quem fala gesticula com o braço livre;
    quem escuta muda o braço de lugar de vez em quando."""
    _FASE[0] += 1
    fase = _FASE[0] * 2.4
    pref = 1 if olhar >= 0 else -1
    livres = [sx for sx, q in zip((-1, 1), pose) if q in ("baixo", "cintura")]
    if pref in livres:
        lado = pref
    elif livres:
        lado = livres[0]
    elif tuple(pose) == ("segura", "segura") and not tem_objeto:
        lado = pref
    else:
        return None
    i = 0 if lado == -1 else 1

    def var(t, fala):
        q = list(pose)
        if fala is not None:
            q[i] = "tchau"
            return {"pose": tuple(q), "aceno": int(round((24 + 20 * math.sin(t * 7.5 + fase)) / 5) * 5)}  # antebraço mais para cima: não esbarra no vizinho
        if pose[i] in ("baixo", "cintura") and (t + fase) % 6.0 < 1.4:
            q[i] = "cintura" if pose[i] == "baixo" else "baixo"
            return {"pose": tuple(q)}
        return None
    return var


def plano(t0, fundo, atores=(), corte="seco"):
    p = PlanoT(fundo, atores, corte=corte, pre=0)
    p.t0 = t0
    return p


def F(p, n, balao=None):
    """Põe a fala n no plano, na hora em que ela está no áudio."""
    antes = T[n][0] - p.t0 - p.t
    assert antes >= -1e-6, (n, antes)
    return p.fala(n, antes=max(0, antes), balao=balao)


def fecha(p, t1):
    assert t1 - p.t0 >= p.t - 1e-6, (p.t0, t1, p.t)
    p.fim = t1 - p.t0
    return p


def B(a, y=170, larg=560, dx=0, size=38):
    """Balão em cima da cabeça do ator a."""
    hx, hy = a.cabeca()
    return (min(max(hx + dx, larg / 2 + 30), W - larg / 2 - 30), y, (hx, hy - 30), larg, size)


def em(p, t_abs):
    return t_abs - p.t0


_FUNDOS = {}


def fundo(nome):
    def f():
        if nome not in _FUNDOS:
            _FUNDOS[nome] = getattr(c4, "fundo_" + nome)()
        return _FUNDOS[nome].copy()
    return f


def dona(x, chao=CH, s=0.68, olhar=1, pose=("segura", "segura"), objeto=None):
    a = AtorG("dona", ficha_dona(pose=pose, objeto=objeto, olhar=olhar), x, chao=chao, s=s)
    a.var = gesto(pose, olhar, objeto is not None)
    return a


def A(quem, base, x, chao=CH, s=0.68, var="auto", **kw):
    f = dict(base, **kw)
    a = AtorG(quem, ficha(f), x, chao=chao, s=s)
    a.var = gesto(f.get("pose", ("baixo", "baixo")), f.get("olhar", 0), "objeto" in f and f["objeto"] is not c4.taca) if var == "auto" else var
    return a


_VIS = {}


def ceu(p, nome, *mais):
    """Liga as estrelas piscando no plano p (cenário de nome), mais outras animações de fundo."""
    if nome not in _VIS:
        _VIS[nome] = c4.estrelas_visiveis(fundo(nome)())
    vis = _VIS[nome]
    p.anim = [lambda img, t: c4.pisca_estrelas(img, t, vis)] + list(mais)
    return p


def some_fora(t_ini, t_fim):
    """O ator só aparece entre t_ini e t_fim (tempo do plano)."""
    return lambda t: (0, 0) if t_ini <= t < t_fim else None


# ---------------- tela final ----------------

def tela_final(t0, n=45):
    """A Dona olhando para a câmera (gancho + inscrição), a claquete do próximo episódio e o botão de inscrever."""
    texto = e1.FALAS[n][4]
    T_CLAQ, T_VOZ = 1.0, T[n][0] - t0
    d_voz = T[n][1] - T[n][0]
    t1 = T_VOZ + d_voz * (texto.index("Se inscreve") + 6) / len(texto)
    t2 = T_VOZ + d_voz * (texto.index("notificações") + 6) / len(texto)
    donas = {}
    for b in ("fechada", "meia", "aberta"):
        L = Image.new("RGBA", (1400, 1700))
        gp.pessoa(L, 700, 1650, 1.55, ficha_dona(olhar=0, pose=("baixo", "cintura"))(b))
        donas[b] = L.crop(L.getbbox())
    corpo, bat, (hx, hy) = tto.claquete_partes(5, "O QUE TEM NO", "SACO PRETO?", w=820)  # nome dito pela dona em 15/12/2026
    CX, y0, BY = 1200, 190, 860  # a dona (16/12/2026): claquete um pouco maior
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
        dn = donas[boca_de(n, t - T_VOZ) if T_VOZ <= t < T_VOZ + d_voz else "fechada"]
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
    return f


# ---------------- o episódio ----------------

def episodio():
    P = []
    prepara_vozes()

    # ===== capa no primeiro segundo =====
    import gibilandia_ep04_capa as cp4  # cor e placa novas (a dona pediu: o verde com etiqueta rosa já foi usado na semana)
    import gibilandia_selo_opcoes as so
    capa_img = cp4.capa(cp4.MODELO, cp4.COR).convert("RGBA")
    P.append(PlanoFuncao(lambda t, d: capa_img.copy(), 0.6, corte="seco", musica=0))

    # ===== CENA 1: o portão da mansão, a turma de gala =====
    S1 = 0.68
    dn = dona(560, s=S1, olhar=1)
    tit = A("tito", c4.TITO_GALA, 860, s=S1, olhar=1)
    mar = A("mari", c4.MARI_GALA, 1130, s=S1, olhar=-1)
    leo = A("leo", c4.LEO_GALA, 1400, s=S1, olhar=-1)
    bia = A("bia", c4.BIA_GALA, 1640, s=S1, olhar=-1)
    p = plano(0.6, fundo("portao"), [dn, tit, mar, leo, bia])
    t2a, t2b = em(p, T[2][0]), em(p, T[2][1])
    tit.mov = lambda t: (7 * math.sin(t * 38), -4 * abs(math.sin(t * 19))) if t2a <= t < t2b else (0, 0)  # se coçando
    F(p, 1, B(dn, y=230, larg=640, dx=60))
    F(p, 2, B(tit, y=260, larg=600))
    F(p, 3, B(mar, y=300))
    F(p, 4, B(tit, y=300))
    coca = onomatopeia("COÇA! COÇA!", 64, cor=(255, 170, 60), angulo=-8)
    p.extras.append(lambda img, t: cola_pop(img, coca, t - t2a - 0.3, 860, 930) if 0 <= t - t2a - 0.3 < 2.6 else None)
    fecha(p, T_VINHETA)
    P.append(ceu(p, "portao"))

    # ===== ABERTURA (a vinheta está no áudio) =====
    f, d = ga.abertura(4, TITULO, selo=so.ajusta(cp4.selo_ep(cp4.MODELO, 4, TITULO)), pos_selo="g")
    P.append(PlanoFuncao(f, d, corte="slide", musica=0))
    t = T_VINHETA + d

    # ===== CENA 2: o salão, o anfitrião no alto da escada =====
    S2 = 0.64

    def turma_salao():
        return (A("bia", c4.BIA_GALA, 150, s=S2, olhar=1), A("leo", c4.LEO_GALA, 390, s=S2, olhar=1),
                dona(630, s=S2, olhar=1), A("leila", c4.LEILA_GALA, 860, s=S2, olhar=1))

    bia, leo, dn, lei = turma_salao()
    # a dona (15/12/2026): a família aparece do lado dele e ficam todos lá em cima, juntos, na mesma cena.
    # A câmera chega perto do patamar quando eles falam e volta quando a Dona cochicha lá embaixo.
    SA, SK, PT = 0.46, 0.40, c4.PATAMAR
    ric = A("richard", c4.RICHARD_GALA, 1350, chao=PT, s=SA, olhar=-1)
    pri = A("priscila", c4.PRISCILA, 1525, chao=PT, s=SA, olhar=0)
    enz = A("enzo", c4.ENZO, 1690, chao=PT, s=SK, olhar=0)
    val = A("valentina", c4.VALENTINA, 1830, chao=PT, s=SK, olhar=0)
    p = plano(t, fundo("salao"), [bia, leo, dn, lei, ric, pri, enz, val], corte="slide")
    grade = c4.grade_dourada(1250, W, c4.PATAMAR, alt=104)  # baixa, para a família aparecer por cima
    p.extras_antes.append(lambda img, t: img.alpha_composite(grade))
    t_ent = em(p, T[10][0] - 1.0)  # a família entra pela direita, um atrás do outro
    for k, a in enumerate((pri, enz, val)):
        a.mov = lambda t, k=k: (760 * (1 - ease((t - t_ent - 0.12 * k) / 0.7)), -6 * abs(math.sin(t * 13)) if t - t_ent - 0.12 * k < 0.7 else 0)
    z0, z1, z2, zf = em(p, T[10][0] - 0.6), em(p, T[15][0] - 0.45), em(p, T[16][0] - 0.3), 1.44

    def zoom(t):
        if t < z1:
            k = ease((t - z0) / 0.6)
        elif t < z2:
            k = 1 - ease((t - z1) / 0.45)
        else:
            k = ease((t - z2) / 0.3)
        return 1 + (zf - 1) * k, (1258, 400)
    p.zoom = zoom
    F(p, 5, (1010, 150, (1300, 290), 560, 38))
    F(p, 6, B(bia, y=400, dx=80))
    F(p, 7, B(leo, y=400))
    F(p, 8, B(dn, y=380, larg=600))
    F(p, 9, B(lei, y=400))
    F(p, 10, (1180, 130, (1350, 236), 560, 30))
    F(p, 11, (1500, 120, (1525, 236), 640, 30))
    F(p, 12, (1400, 122, (1350, 236), 900, 30))
    F(p, 13, (1640, 150, (1690, 270), 300, 30))
    F(p, 14, (1660, 150, (1830, 270), 440, 30))
    F(p, 15, B(dn, y=330, larg=640, dx=140))
    F(p, 16, (1700, 160, (1830, 270), 340, 30))
    fecha(p, N(63.6))
    P.append(p)

    # ===== CENA 3: o brinde =====
    S3 = 0.7
    dn = dona(250, s=S3, olhar=1)
    leo = A("leo", c4.com_taca(c4.LEO_GALA), 560, s=S3, olhar=1)
    ric = A("richard", c4.RICHARD_TACA, 960, s=S3, olhar=0)
    bia = A("bia", c4.com_taca(c4.BIA_GALA), 1360, s=S3, olhar=-1)
    tit = A("tito", c4.com_taca(c4.TITO_GALA), 1660, s=S3, olhar=-1)
    p = plano(N(63.6), fundo("brinde"), [dn, leo, ric, bia, tit], corte="slide")
    plim = onomatopeia("PLIM! PLIM!", 70, cor=(190, 232, 250), angulo=-8)
    tp = em(p, N(64.39))
    p.extras.append(lambda img, t: cola_pop(img, plim, t - tp, 1200, 330) if 0 <= t - tp < 1.2 else None)
    F(p, 17, B(ric, y=230, larg=720))
    saude = onomatopeia("SAÚDE!", 130, cor=(255, 214, 60), angulo=6)
    ts = em(p, T[18][0])
    for k, a in enumerate((dn, leo, ric, bia, tit)):
        a.mov = lambda t, k=k: (0, -26 * math.sin(math.pi * min(1, max(0, (t - ts - 0.04 * k) / 0.5))))
    p.extras.append(lambda img, t: cola_pop(img, saude, t - ts, 960, 250) if 0 <= t - ts < 1.2 else None)
    fecha(p, N(73.3))
    P.append(p)

    # 3b: os moradores brindando
    S3b = 0.72
    kai = A("kaique", c4.com_taca(c4.KAIQUE_GALA), 330, s=S3b, olhar=1)
    pad = A("padre", c4.com_taca(c4.PADRE_GALA), 760, s=S3b, olhar=1)
    ben = A("bene", c4.com_taca(c4.BENE_GALA), 1180, s=S3b, olhar=1)
    zul = A("zuleide", c4.com_taca(c4.ZULEIDE_GALA), 1580, s=S3b, olhar=-1)
    p = plano(N(73.3), fundo("brinde"), [kai, pad, ben, zul])
    F(p, 19, B(kai, y=250, dx=60))
    F(p, 20, B(pad, y=250, larg=600))
    # o Bené chega perto da Zuleide e cochicha, com a mão na boca
    c0, c1 = em(p, T[21][0] - 0.45), em(p, T[21][1] + 0.15)
    perto = lambda t: ease((t - c0) / 0.4) * (1 - ease((t - c1) / 0.4))  # noqa: E731
    ben.mov = lambda t: (105 * perto(t), 0)
    gesto_ben = ben.var
    ben.var = lambda t, fala: {"pose": ("tchau", "acena"), "aceno": -62, "cabeca_dx": 42} if c0 + 0.3 <= t < c1 else gesto_ben(t, fala)
    hx, hy = ben.cabeca()
    F(p, 21, (hx + 40, 250, (hx + 135, hy - 30), 560, 38))
    F(p, 22, B(zul, y=240, larg=680))
    fecha(p, N(88.7))
    P.append(p)

    # ===== CENA 4: o jardim =====
    dn = dona(330, olhar=1)
    ric = A("richard", c4.RICHARD_GALA, 640, olhar=-1)
    kai = A("kaique", c4.KAIQUE_GALA, 1330, olhar=-1)
    leo = A("leo", c4.LEO_GALA, 1560, olhar=-1)
    bia = A("bia", c4.BIA_GALA, 1780, olhar=-1)
    p = plano(N(88.7), fundo("jardim"), [dn, ric, kai, leo, bia], corte="slide")
    F(p, 23, B(dn, y=250, dx=40))
    F(p, 24, B(ric, y=240, larg=640, dx=120))
    F(p, 25, B(kai, y=250, larg=620))
    F(p, 26, B(dn, y=300, larg=400))
    t27 = F(p, 27, B(ric, y=240, larg=660, dx=140))
    cof = onomatopeia("COF! COF!", 70, cor=(200, 200, 210), angulo=-8)
    p.extras.append(lambda img, t: cola_pop(img, cof, t - t27, 900, 480) if 0 <= t - t27 < 1.3 else None)
    fecha(p, N(108.05))
    P.append(ceu(p, "jardim", c4.agua_fonte))

    # 4b: a garagem (e o Fred espiando atrás do carro preto)
    SG, CG = 0.55, 1072
    leo = A("leo", c4.LEO_GALA, 130, chao=CG, s=SG, olhar=1)
    bia = A("bia", c4.BIA_GALA, 330, chao=CG, s=SG, olhar=1)
    ric = A("richard", c4.RICHARD_GALA, 1790, chao=CG, s=SG, olhar=-1)
    p = plano(N(108.05), fundo("garagem"), [leo, bia, ric])
    F(p, 28, B(leo, y=440, larg=400, dx=120))
    F(p, 29, (1480, 400, (1740, 660), 560, 38))
    F(p, 30, B(bia, y=440, larg=400, dx=60))
    fred = cabeca_fred(120)
    teto = int(c4.CARRO_BASE - 226 * c4.CARRO_S)
    xf = c4.CARROS_X[3]
    tf = em(p, T[29][0] + 0.5)

    def fred_no_carro(img, t):
        camada = Image.new("RGBA", img.size, (0, 0, 0, 0))
        espia(camada, fred, t, tf, xf, teto, teto - int(fred.height * 0.7), fica=0.8)
        camada.paste((0, 0, 0, 0), (0, teto, img.width, img.height))
        img.alpha_composite(camada)
    p.extras_antes.append(fred_no_carro)
    T_HELI = T[31][0] - 0.12
    fecha(p, T_HELI)
    P.append(ceu(p, "garagem"))

    # 4b2: "No domingo eu vou de helicóptero": o helicóptero dourado no heliponto do telhado
    p = plano(T_HELI, fundo("heliponto"), [])
    ceu(p, "heliponto", c4.helicoptero)
    F(p, 31, (1380, 420, (1880, 760), 600, 40))
    vup = onomatopeia("VUP VUP VUP", 64, cor=(250, 250, 250), angulo=-6)
    p.extras.append(lambda img, t: cola_pop(img, vup, t - 0.15, 420, 330))
    fecha(p, N(115.15))
    P.append(p)

    # 4c: a Dona para a câmera
    dn = dona(960, chao=CH + 380, s=1.25, olhar=0)
    p = plano(N(115.15), fundo("garagem"), [dn])
    F(p, 32, (1430, 200, (1150, 330), 560, 40))
    fecha(p, N(118.8))
    P.append(ceu(p, "garagem"))

    # ===== CENA 5: o bufê =====
    S5, C5 = 0.84, CH - 30
    lei = A("leila", c4.LEILA_GALA, 480, chao=C5, s=S5, olhar=1)
    leo = A("bia", c4.BIA_GALA, 1000, chao=C5, s=S5, olhar=0)  # a Bia no lugar do Léo (a variável ficou com o nome antigo)
    tit = A("tito", c4.TITO_GALA, 1500, chao=C5, s=S5, olhar=-1)
    titc = A("tito", dict(c4.TITO_GALA, pose=("cintura", "acena"), objeto=c4.concha), 1500, chao=C5, s=S5, olhar=-1)
    p = plano(N(118.8), fundo("bufe"), [lei, leo, tit, titc], corte="slide")
    ta_, tb_ = em(p, T[36][0] - 0.15), em(p, T[38][0] + 0.25)
    tit.mov = lambda t: None if ta_ <= t < tb_ else (0, 0)
    titc.mov = some_fora(ta_, tb_)
    p.extras_antes.append(lambda img, t: c4.mesa_bufe(img))
    F(p, 33, B(lei, y=170, larg=600, dx=40))
    F(p, 34, B(leo, y=170, larg=460))
    F(p, 35, B(lei, y=170, larg=620, dx=60))
    F(p, 36, B(tit, y=170, larg=440))
    F(p, 37, B(leo, y=170, larg=360))
    F(p, 38, B(tit, y=170, larg=600))
    F(p, 39, B(lei, y=170, larg=480))
    F(p, 40, B(leo, y=170, larg=620))
    F(p, 41, B(tit, y=160, larg=700))
    fecha(p, N(139.7))
    P.append(p)

    # ===== CENA 6: o gancho, a Dona de binóculo =====
    dn = dona(760, chao=CH + 330, s=1.2, olhar=1, pose=("camera", "camera"), objeto=c4.binoculo_rosto)
    p = plano(N(139.7), fundo("varanda"), [dn], corte="slide")
    F(p, 42, (1370, 300, (1000, 560), 600, 40))
    fecha(p, N(143.42))
    P.append(ceu(p, "varanda"))

    # 6b: pelo binóculo, a Dra. Clara com o saco preto
    T_VIRA = N(144.6)
    cl1 = Ator("clara", ficha(dict(c4.CLARA_LUVAS, pose=("segura", "segura"), olhar=1, objeto=c4.saco_preto)), 820, chao=960, s=0.8)
    cl2 = A("clara", dict(c4.CLARA_LUVAS, pose=("baixo", "tchau"), olhar=0, aceno=8), 820, chao=960, s=0.8,
            var=lambda t, fala: {"aceno": int(round(8 + 22 * math.sin(t * 16)) / 5) * 5})
    p = plano(N(143.42), fundo("jardim_escuro"), [cl1, cl2])
    tv = em(p, T_VIRA)
    cl1.mov = lambda t: (40 * min(1, t / max(tv, 1e-3)), -abs(math.sin(t * 9)) * 8) if t < tv else None
    cl2.mov = lambda t: (40, 0) if t >= tv else None
    saco = Image.new("RGBA", (W, H))
    c4.saco_preto(saco, lambda v: 1010 + v * 0.8, lambda v: 960 + v * 0.8, 0.8, x=0, y=-230)
    p.extras_antes.append(lambda img, t: img.alpha_composite(saco) if t >= tv else None)
    masc = c4.mascara_binoculo()
    p.extras.append(lambda img, t: img.alpha_composite(masc))
    F(p, 43, (960, 990, (400, 1076), 520, 40))
    F(p, 44, (960, 990, (400, 1076), 620, 40))
    p.fim = N(145.62) - p.t0  # corta no meio da fala: o "Ela me viu!" já é no rosto da Dona
    P.append(ceu(p, "jardim_escuro"))

    # 6c: a Dona abaixa o binóculo, apavorada
    dn = dona(960, chao=CH + 300, s=1.25, olhar=0, objeto=c4.binoculo_peito)
    p = plano(N(145.62), fundo("varanda"), [dn])
    p.falas.append((44, T[44][0] - p.t0, "dona", (1430, 170, (1150, 300), 520, 40)))
    glup = onomatopeia("GLUP!", 90, cor=(120, 200, 255), angulo=-8)
    p.extras.append(lambda img, t: cola_pop(img, glup, t, 520, 330))
    T_FINAL = T[45][0] - 0.17
    fecha(p, T_FINAL)
    P.append(ceu(p, "varanda"))

    # ===== TELA FINAL: gancho da Dona emendado na inscrição =====
    P.append(PlanoFuncao(tela_final(T_FINAL), TOTAL_AUDIO + 0.6 - T_FINAL, corte="slide", musica=0))
    return P


# ---------------- render: imagem do motor + o áudio aprovado inteiro ----------------

def main():
    saida = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else "ep04.mp4"
    planos = episodio()
    lt, total = e1.linha_do_tempo(planos)
    for t0, p in lt:
        print(f"{t0:7.2f} s  {type(p).__name__:12s} {p.duracao:6.2f} s  falas {[f[0] for f in p.falas]}")
    print(f"duração total: {total:.2f} s ({total / 60:.1f} min); áudio aprovado: {TOTAL_AUDIO:.2f} s", flush=True)
    if "--quadro" in sys.argv:
        k = sys.argv.index("--quadro")
        for ts, arq in zip(sys.argv[k + 1::2], sys.argv[k + 2::2]):
            e1.quadro_em(lt, float(ts), {}).save(arq)
            print("ok", arq, flush=True)
        return
    if "--ate" in sys.argv:
        total = min(total, float(sys.argv[sys.argv.index("--ate") + 1]))
    n = int(total * FPS)
    nucleos = max(1, min(8, os.cpu_count() or 4))
    partes, procs = [], []
    for k in range(nucleos):
        a, b = n * k // nucleos, n * (k + 1) // nucleos
        arq = saida.replace(".mp4", f".parte{k}.mp4")
        partes.append(arq)
        pr = Process(target=e1.render_pedaco, args=(lt, a, b, arq))
        pr.start()
        procs.append(pr)
    for pr in procs:
        pr.join()
    lista = saida.replace(".mp4", ".lista.txt")
    with open(lista, "w") as fl:
        for arq in partes:
            fl.write(f"file '{os.path.abspath(arq)}'\n")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lista, "-i", AUDIO,
                    "-c:v", "copy", "-af", "apad", "-c:a", "aac", "-b:a", "192k", "-t", f"{n / FPS:.3f}", "-movflags", "+faststart", saida], check=True)
    for arq in partes + [lista]:
        os.remove(arq)
    print("ok", saida)


if __name__ == "__main__":
    main()
