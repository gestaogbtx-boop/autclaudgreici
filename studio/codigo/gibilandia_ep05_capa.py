"""Capas do Ep. 5 "O que tem no saco preto?": a do YouTube (deitada), a em pé (Instagram/TikTok, sem botão)
e o quadro do 1º segundo do vídeo do Instagram/TikTok. Manchete de jornal em fundo preto e cinza (ideia da dona, 16/12/2026).

Uso: python3 gibilandia_ep05_capa.py   -> ep05/capas/
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gibilandia_capas_verticais as cv  # noqa: E402
import gibilandia_ep04_capa as c4  # noqa: E402
import gibilandia_ep05_cenas  # noqa: E402,F401  (põe a Dona Gibi corrigida: decote em U e blusa até a barra)

TITULO = "O que tem no saco preto?"
MODELO, COR = "jornal", ((28, 28, 32), (74, 74, 82))
SAIDA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "gibilandia", "ep05", "capas")

# Capa em pé: a Dona Gibi MAIOR, de meio corpo (dona, 16/12/2026: "coloca a dona meio corpo, pra deixar ela maior").
_dona_inteira = cv.dona_corpo_inteiro
cv.dona_corpo_inteiro = lambda alto: _dona_inteira(alto * 1.38)

# Capa em pé refeita (dona, 18/12/2026: "conserta ali a camisa dela, o risco muito grosso no pescoço"):
# a gola fina, do mesmo traço do resto do desenho.
import gibilandia_ep01 as _ep  # noqa: E402
_dona_cap = _ep.dona


def _dona_gola_fina(pose=("segura", "segura"), objeto=None):
    f = _dona_cap(pose, objeto)
    f["detalhes_frente"] = [gibilandia_ep05_cenas.decote(f["pele"], "U", larg=36, grossura=GROSSURA_GOLA)]
    return f


GROSSURA_GOLA = 2.5


def contorno_pescoco(img, cx=540, y0=1530, y1=1612):
    """Risco fino dos dois lados do pescoço, do queixo até a gola (a beirada é medida pela cor da pele)."""
    from PIL import ImageDraw
    rgb = img.convert("RGB")
    pele = rgb.getpixel((cx, (y0 + y1) // 2 + 30))
    perto = lambda c: sum(abs(a - b) for a, b in zip(c, pele)) < 40  # noqa: E731
    lin = []
    for y in range(y0, y1):
        xs = [x for x in range(cx - 120, cx + 120) if perto(rgb.getpixel((x, y)))]
        if xs:
            lin.append((y, min(xs), max(xs)))
    meio = sorted(lin, key=lambda r: r[2] - r[1])[len(lin) // 2]  # a largura do pescoço (sem o queixo)
    pes = [r for r in lin if abs((r[2] - r[1]) - (meio[2] - meio[1])) <= 12]
    ya, yb = pes[0][0] + 6, pes[-1][0] + 3  # começa por baixo do queixo
    d = ImageDraw.Draw(img)
    for x in (meio[1] - 1, meio[2] + 1):
        d.line([(x, ya), (x, yb)], fill=(30, 28, 34), width=3)
    return img
_ep.dona = _dona_gola_fina

if __name__ == "__main__":
    os.makedirs(SAIDA, exist_ok=True)
    c4.capa(MODELO, COR, numero=5, titulo=TITULO).convert("RGB").save(os.path.join(SAIDA, "capa-ep05-youtube.png"))
    v = contorno_pescoco(c4.capa_vertical(MODELO, COR, numero=5, titulo=TITULO))
    v.convert("RGB").save(os.path.join(SAIDA, "capa-ep05-vertical.png"))
    cv.quadro_horizontal(v, COR).convert("RGB").save(os.path.join(SAIDA, "capa-ep05-quadro-instagram.png"))
    print("ok", SAIDA)
