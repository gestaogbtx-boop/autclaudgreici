"""Capas do Ep. 6 "O Bilhete": a do YouTube (deitada), a em pé (Instagram/TikTok, sem botão)
e o quadro do 1º segundo do vídeo do Instagram/TikTok. Placa do Ep. 2 (a de sempre) em fundo azul (dona, 16/12/2026).

Uso: python3 gibilandia_ep06_capa.py   -> ep06/capas/
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gibilandia_capas_verticais as cv  # noqa: E402
import gibilandia_ep04_capa as c4  # noqa: E402
import gibilandia_ep05_cenas  # noqa: E402,F401  (põe a Dona Gibi corrigida: decote em U e blusa até a barra)

TITULO = "O Bilhete"
MODELO, COR = "etiqueta", ((70, 150, 230), (130, 190, 246))
SAIDA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "gibilandia", "ep06", "capas")

# dona, 17/12/2026: na capa do Ep. 6 a Dona vai com a roupa de musculação do episódio (legging, camiseta, viseira,
# bobes) e com o Pipoca no colo. Na capa em pé ela vai MAIOR, de meio corpo.
from PIL import Image  # noqa: E402
import gibilandia_capa_ep as gce  # noqa: E402
import gibilandia_ep06_cenas as c6  # noqa: E402
import gibilandia_fundos as gf  # noqa: E402
import gibilandia_personagens as gp  # noqa: E402


def dona_ep6(alto):
    tela = Image.new("RGBA", (1600, 2300))
    gp.pessoa(tela, 800, 2250, 2.0, c6.ficha_dona(olhar=0, pose=("segura", "segura"), objeto=gf.pipoca_colo)("fechada"))
    fig = tela.crop(tela.getbbox())
    k = alto / fig.height
    return fig.resize((int(fig.width * k), int(alto)), Image.LANCZOS)


gce.dona_episodio = lambda alto, *a, **k: dona_ep6(alto)
cv.dona_corpo_inteiro = lambda alto: dona_ep6(alto * 1.38)

if __name__ == "__main__":
    os.makedirs(SAIDA, exist_ok=True)
    c4.capa(MODELO, COR, numero=6, titulo=TITULO).convert("RGB").save(os.path.join(SAIDA, "capa-ep06-youtube.png"))
    v = c4.capa_vertical(MODELO, COR, numero=6, titulo=TITULO)
    v.convert("RGB").save(os.path.join(SAIDA, "capa-ep06-vertical.png"))
    cv.quadro_horizontal(v, COR).convert("RGB").save(os.path.join(SAIDA, "capa-ep06-quadro-instagram.png"))
    print("ok", SAIDA)
