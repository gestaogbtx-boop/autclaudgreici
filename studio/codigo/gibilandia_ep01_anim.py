"""Gibilândia City ep. 1: teste de animação dos primeiros segundos (1920x1080, 24 fps, ~12 s).

Os tempos se ajustam ao tamanho das falas (vozes em studio/gibilandia/ep01/vozes/, geradas por gibilandia_vozes.py).
Plano A (0 a 4 s): Dona Gibi na janela, a câmera chega perto devagar e o balão pula.
Plano B (4 a 8,5 s): rua vazia, o caminhão da Mudanças Teixeirinha chega, freia e buzina (BI-BIII!).
Plano C (8,5 a 12 s): Léo e Bia na frente do caminhão; os balões pulam um depois do outro.
Sons por código: motor, freio, buzina e "pop" dos balões. Ainda sem vozes.

Uso: python3 gibilandia_ep01_anim.py <saida.mp4>
"""
import math
import os
import subprocess
import sys
import wave

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402
from PIL import Image  # noqa: E402
import gibilandia_canal as gc  # noqa: E402
import gibilandia_ep01 as ep  # noqa: E402

W, H, FPS = ep.W, ep.H, 24
SR = 44100
VOZES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "gibilandia", "ep01", "vozes")


VEL_VOZ = 1.2  # falas 20% mais rápidas, sem mudar o tom (pedido da dona)


def le_voz(nome):
    """Lê a voz do Gemini (24 kHz) e passa para 44,1 kHz. Sem o arquivo, devolve None."""
    c = os.path.join(VOZES, nome + ".wav")
    if not os.path.exists(c):
        return None
    rapido = c.replace(".wav", f"_x{VEL_VOZ}.tmp.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", c, "-filter:a", f"atempo={VEL_VOZ}", rapido], check=True)
    c = rapido
    with wave.open(c) as w:
        sr = w.getframerate()
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    os.remove(rapido)
    on = np.flatnonzero(np.abs(x) > 0.02)  # corta o silêncio do começo e do fim
    if len(on):
        x = x[max(0, on[0] - int(0.05 * sr)): on[-1] + int(0.15 * sr)]
    n = int(len(x) * SR / sr)
    return np.interp(np.arange(n) * sr / SR, np.arange(len(x)), x).astype(np.float32)


V_DONA, V_LEO, V_BIA = le_voz("01-dona"), le_voz("02-leo"), le_voz("03-bia")


def dur(v, padrao):
    return len(v) / SR if v is not None else padrao


# linha do tempo: cada plano dura o que a fala precisa
T_FALA_DONA = 0.5
T_A = max(3.0, T_FALA_DONA + dur(V_DONA, 3.0) + 0.4)
T_B = T_A + 3.8
T_FALA_LEO = T_B + 0.3
T_FALA_BIA = T_FALA_LEO + dur(V_LEO, 1.1) + 0.2
T_C = max(T_B + 3.5, T_FALA_BIA + dur(V_BIA, 1.4) + 0.7)


def envelope(v, t0):
    """Volume da fala v (que começa em t0) em cada quadro do vídeo, para mexer a boca."""
    if v is None:
        return lambda t: 0.0
    passo = SR // FPS
    pico = max(1e-3, float(np.abs(v).max()))
    niveis = [float(np.sqrt(np.mean(v[i:i + passo] ** 2))) / pico for i in range(0, len(v), passo)]

    def nivel(t):
        k = int((t - t0 - 0.08) * FPS)
        return niveis[k] if 0 <= k < len(niveis) else 0.0
    return nivel


def boca(nivel, t):
    """Escolhe a boca pelo volume; troca no máximo 12 vezes por segundo, como desenho animado."""
    t = math.floor(t * 12) / 12
    n = nivel(t)
    if n < 0.06:
        return "fechada"
    return "aberta" if n > 0.22 else "meia"


def ease_out(t):
    t = min(max(t, 0.0), 1.0)
    return 1 - (1 - t) ** 3


def pop(t):
    """Escala do balão pulando: 0 até 1,12 e assenta em 1 (0,3 s)."""
    if t <= 0:
        return 0.0
    if t < 0.18:
        return 1.12 * t / 0.18
    if t < 0.3:
        return 1.12 - 0.12 * (t - 0.18) / 0.12
    return 1.0


def camada_balao(spec):
    L = Image.new("RGBA", (W, H))
    t, cx, cy, pt, lg, sz = spec
    ep.balao(L, t, cx, cy, pt, larg=lg, size=sz)
    return L


def cola_escalado(img, L, sc, ancora):
    """Cola a camada L ampliada em volta de 'ancora' (a ponta do balão)."""
    if sc <= 0.02:
        return
    if abs(sc - 1) < 1e-3:
        img.alpha_composite(L)
        return
    bb = L.getbbox()
    peca = L.crop(bb)
    w, h = max(1, int(peca.width * sc)), max(1, int(peca.height * sc))
    peca = peca.resize((w, h), Image.BICUBIC)
    ax, ay = ancora
    x = int(ax + (bb[0] - ax) * sc)
    y = int(ay + (bb[1] - ay) * sc)
    tmp = Image.new("RGBA", (W, H))
    tmp.paste(peca, (x, y))
    img.alpha_composite(tmp)


def zoom(img, z, foco):
    if z <= 1.0001:
        return img
    w, h = W / z, H / z
    x0 = min(max(foco[0] - w / 2, 0), W - w)
    y0 = min(max(foco[1] - h / 2, 0), H - h)
    return img.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + w, y0 + h))


def onomatopeia(texto, sc):
    t = gc.lettering(texto, 150, fill=(255, 220, 60), stroke=12, shadow=12, angle=8)
    if sc != 1:
        t = t.resize((max(1, int(t.width * sc)), max(1, int(t.height * sc))), Image.BICUBIC)
    return t


def quadros():
    # plano A
    fundo, dona, pos, frente = ep.cena1_camadas()
    donas = {"fechada": dona, "meia": ep.dona_janela("meia"), "aberta": ep.dona_janela("aberta")}
    fala_dona = envelope(V_DONA, T_FALA_DONA)
    fala_leo = envelope(V_LEO, T_FALA_LEO)
    fala_bia = envelope(V_BIA, T_FALA_BIA)
    bal1 = camada_balao(ep.BALAO1)
    # plano B
    rua = Image.new("RGBA", (W, H))
    ep.cena_rua(rua, com_caminhao=False)
    # plano C
    # cena 2 em cada combinação de boca (só um fala por vez)
    BOCA_PESSOA = {"fechada": "sorriso", "meia": "o", "aberta": "aberta"}
    c2 = {}

    def cena2_com(bl, bb):
        if (bl, bb) not in c2:
            c2[(bl, bb)] = ep.cena2(baloes=False, boca_leo=BOCA_PESSOA[bl], boca_bia=BOCA_PESSOA[bb])
        return c2[(bl, bb)]
    bal2 = [camada_balao(b) for b in ep.BALOES2]

    n = int(T_C * FPS)
    for i in range(n):
        t = i / FPS
        if t < T_A:
            img = fundo.copy()
            bob = int(round(4 * math.sin(t * 2 * math.pi * 0.9)))
            img.alpha_composite(donas[boca(fala_dona, t)], (pos[0], pos[1] + bob))
            img.alpha_composite(frente)
            img = ep.acabamento(img)
            cola_escalado(img, bal1, pop(t - T_FALA_DONA), ep.BALAO1[3])
            img = zoom(img, 1 + 0.05 * ease_out(t / T_A), (1010, 540))
        elif t < T_B:
            tb = t - T_A
            chegada = ease_out(tb / 1.9)
            x = 2000 + (680 - 2000) * chegada
            andou = 2000 - x
            giro = -andou / 105
            if tb < 1.9:
                dy = int(round(5 * math.sin(tb * 2 * math.pi * 4) * (1 - chegada)))
            else:  # freada: o baú afunda e volta
                dy = int(round(10 * math.exp(-(tb - 1.9) * 6) * math.cos((tb - 1.9) * 22)))
            img = rua.copy()
            ep.caminhao(img, int(x), caixas=False, giro=giro, dy=dy)
            img = ep.acabamento(img)
            tbuz = tb - 2.05
            if tbuz > 0:
                o = onomatopeia("BI-BIII!", max(0.05, pop(tbuz)))
                tremor = int(6 * math.sin(tbuz * 60)) if tbuz < 0.8 else 0
                img.alpha_composite(o, (1330 - o.width // 2 + tremor, 230 - o.height // 2))
        else:
            tc = t - T_B
            img = cena2_com(boca(fala_leo, t), boca(fala_bia, t)).copy()
            cola_escalado(img, bal2[0], pop(t - T_FALA_LEO), ep.BALOES2[0][3])
            cola_escalado(img, bal2[1], pop(t - T_FALA_BIA), ep.BALOES2[1][3])
        yield img.convert("RGB")


def audio(caminho):
    n = int(T_C * SR)
    a = np.zeros(n, np.float32)
    rng = np.random.default_rng(7)
    tt = np.arange(n) / SR

    def janela(t0, t1):
        return slice(int(t0 * SR), int(t1 * SR))

    # motor: ronco grave enquanto o caminhão chega
    s = janela(T_A, T_A + 2.2)
    t = tt[s] - T_A
    env = np.clip(t / 0.4, 0, 1) * np.clip((2.2 - t) / 0.5, 0, 1)
    ronco = np.sin(2 * np.pi * 48 * t + 0.6 * np.sin(2 * np.pi * 7 * t)) + 0.5 * np.sin(2 * np.pi * 96 * t)
    a[s] += 0.22 * env * ronco
    # freio: chiado curto filtrado
    s = janela(T_A + 1.7, T_A + 2.05)
    ruido = rng.standard_normal(s.stop - s.start)
    ruido = np.convolve(ruido, np.ones(12) / 12, mode="same")
    a[s] += 0.10 * ruido * np.hanning(len(ruido))
    # buzina BI-BIII: duas notas juntas, onda quadrada suavizada
    for t0, dur in ((T_A + 2.05, 0.16), (T_A + 2.3, 0.55)):
        s = janela(t0, t0 + dur)
        t = tt[s] - t0
        som = sum(np.tanh(3 * np.sin(2 * np.pi * f * t)) for f in (392, 494))
        env = np.clip(t / 0.02, 0, 1) * np.clip((dur - t) / 0.05, 0, 1)
        a[s] += 0.16 * env * som
    # pop dos balões
    for t0 in (T_FALA_DONA, T_FALA_LEO, T_FALA_BIA):
        s = janela(t0, t0 + 0.12)
        t = tt[s] - t0
        a[s] += 0.25 * np.sin(2 * np.pi * (900 - 4000 * t) * t) * np.exp(-t * 40)
    # vozes do Gemini, um tiquinho depois do pop do balão; os efeitos ficam mais baixos que as falas
    for v, t0 in ((V_DONA, T_FALA_DONA), (V_LEO, T_FALA_LEO), (V_BIA, T_FALA_BIA)):
        if v is None:
            continue
        i0 = int((t0 + 0.08) * SR)
        v = v[: n - i0]
        a[i0:i0 + len(v)] += 0.9 * v / max(1e-3, np.abs(v).max())
    a = np.clip(a, -1, 1)
    print('vozes:', [x is not None for x in (V_DONA, V_LEO, V_BIA)], f'duração {T_C:.1f} s')
    with wave.open(caminho, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((a * 32767).astype(np.int16).tobytes())


def main(saida):
    wav = saida.replace(".mp4", ".wav")
    audio(wav)
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-i", wav, "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-preset", "medium",
           "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", saida]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for k, q in enumerate(quadros()):
        p.stdin.write(q.tobytes())
        if k % 24 == 0:
            print("quadro", k, flush=True)
    p.stdin.close()
    p.wait()
    os.remove(wav)
    print("ok", saida)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "ep01-teste-animacao.mp4")
