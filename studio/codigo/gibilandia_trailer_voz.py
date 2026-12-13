"""Voz da Dona Gibi para o trailer: as 9 falas num pedido só (economiza a cota grátis) e depois recortadas.

Saída: studio/gibilandia/trailer/vozes/trailer-inteiro.wav e t1.wav ... t9.wav
Uso: python3 gibilandia_trailer_voz.py [--so-recortar | --refazer N]
"""
import os
import sys
import wave

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402
import gibilandia_vozes as gv  # noqa: E402
from gibilandia_trailer import FALAS  # noqa: E402

SAIDA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "gibilandia", "trailer", "vozes")
DIRECAO = ("Leia em voz alta TODO o texto a seguir, do começo ao fim, sem pular nada, como uma senhora brasileira fofoqueira "
           "e simpática apresentando a vizinhança para uma visita: voz normal e bem audível (NÃO sussurre), animada e cheia de malícia, "
           "em português do Brasil. Entre uma linha e a próxima, faça uma pausa longa, de dois segundos.")


# Como se fala (o texto da tela continua com a grafia certa)
PRONUNCIA = {"ASMR": "ásmir"}


def falado(texto):
    for a, b in PRONUNCIA.items():
        texto = texto.replace(a, b)
    return texto


def refazer(k):
    """Regrava só a fala k (1 a 9) num pedido, com a mesma voz e direção."""
    gv.SAIDA = SAIDA
    gv.gerar(f"t{k}", gv.VOZES["dona"], DIRECAO.replace("Entre uma linha e a próxima, faça uma pausa longa, de dois segundos.", "")
             + "\n\nTexto:", falado(FALAS[k - 1]))


def recortar():
    with wave.open(os.path.join(SAIDA, "trailer-inteiro.wav")) as w:
        sr = w.getframerate()
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    jan = int(0.02 * sr)
    rms = np.array([np.sqrt(np.mean(x[i:i + jan] ** 2)) for i in range(0, len(x), jan)])
    fala = rms > 0.01
    # trechos de silêncio: (início, fim, tamanho) em janelas
    sil, i = [], 0
    while i < len(fala):
        if not fala[i]:
            j = i
            while j < len(fala) and not fala[j]:
                j += 1
            if i > 0 and j < len(fala):
                sil.append((i, j))
            i = j
        else:
            i += 1
    cortes = sorted(sorted(sil, key=lambda s: s[1] - s[0])[-(len(FALAS) - 1):])
    print("pausas (s):", [round((b - a) * 0.02, 2) for a, b in cortes])
    lim = [0] + [(a + b) // 2 * jan for a, b in cortes] + [len(x)]
    for k in range(len(FALAS)):
        with wave.open(os.path.join(SAIDA, f"t{k + 1}.wav"), "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(sr)
            w.writeframes((np.clip(x[lim[k]:lim[k + 1]], -1, 1) * 32767).astype(np.int16).tobytes())
        print(f"t{k + 1}: {(lim[k + 1] - lim[k]) / sr:.1f} s")


if __name__ == "__main__":
    os.makedirs(SAIDA, exist_ok=True)
    if "--refazer" in sys.argv:
        refazer(int(sys.argv[sys.argv.index("--refazer") + 1]))
        sys.exit()
    if "--so-recortar" not in sys.argv:
        gv.SAIDA = SAIDA
        gv.gerar("trailer-inteiro", gv.VOZES["dona"], DIRECAO + "\n\nTexto:", "\n".join(falado(f) for f in FALAS))
    recortar()
