"""Dona Gibi na janela: a fofoqueira mais famosa de Gibilândia (retrato em quadrinhos).

Uso: python3 dona_gibi.py <saida.png>
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ["ESTILO"] = "quadrinhos"
import recorte_papel as rp  # noqa: E402
import historia_quadrinhos as hq  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402

W, H = rp.W, rp.H
S, SM = rp.S, rp.SMALL
OY = 660  # desloca o desenho para baixo, deixando o topo para os textos

def P(*xy):
    """Soma o deslocamento vertical em pares (x, y)."""
    return [v + (OY if i % 2 else 0) for i, v in enumerate(xy)]

def T(*xy):
    """Como P, mas em lista de pontos (x, y)."""
    f = P(*xy)
    return list(zip(f[0::2], f[1::2]))

def piece(img, fn, col, sh=S):
    rp.piece(img, fn, col, shadow=sh)

def dona_gibi(fundo=True, boca="sorriso", janela=True, olhar=1):
    """boca: 'sorriso' (fechada, de lado), 'meia' ou 'aberta' (para a boca mexer quando ela fala)."""
    img = Image.new("RGBA", (W, H))
    if fundo:
        # parede da casa e tijolinhos aparentes
        piece(img, lambda d: d.rectangle([0, 0, W, H], fill=255), (250, 214, 140), None)
        for x, y in [(60, 120), (930, 300), (80, 900), (960, 1050), (40, 1500), (990, 1700)]:
            piece(img, lambda d, x=x, y=y: d.rounded_rectangle([x - 45, y + OY - 18, x + 45, y + OY + 18], 6, fill=255), (226, 168, 110), SM)
        # janela: interior escuro, cortinas de renda, moldura branca
        piece(img, lambda d: d.rectangle(P(150, -40, 930, 1500), fill=255), (92, 74, 104), None)
        piece(img, lambda d: d.rectangle(P(130, -60, 950, -20), fill=255), (250, 248, 240))
        piece(img, lambda d: d.polygon(P(150, -20, 330, -20, 250, 500, 150, 560), fill=255), (246, 176, 196))
        piece(img, lambda d: d.polygon(P(930, -20, 750, -20, 830, 500, 930, 560), fill=255), (246, 176, 196))
        for x0, s in ((150, 1), (930, -1)):
            piece(img, lambda d, x0=x0, s=s: [d.ellipse([x0 + s * 40 - 14, y + OY - 14, x0 + s * 40 + 14, y + OY + 14], fill=255) for y in range(20, 480, 70)], (252, 226, 234), None)
        piece(img, lambda d: d.rectangle(P(110, -60, 150, 1500), fill=255), (250, 248, 240))
        piece(img, lambda d: d.rectangle(P(930, -60, 970, 1500), fill=255), (250, 248, 240))

    # corpo: a mesma roupa dos episódios (casaquinho verde-água, frente branca e florzinhas rosa)
    piece(img, lambda d: d.rounded_rectangle(P(290, 560, 790, 1300), 120, fill=255), (64, 168, 168))
    piece(img, lambda d: d.polygon(P(478, 585, 602, 585, 596, 1300, 484, 1300), fill=255), (250, 246, 236))
    import math
    flores = [(440, 650), (640, 640), (445, 820), (638, 830)]
    piece(img, lambda d: [d.ellipse(P(fx + 22 * math.cos(a * 1.256) - 17, fy + 22 * math.sin(a * 1.256) - 17,
                                       fx + 22 * math.cos(a * 1.256) + 17, fy + 22 * math.sin(a * 1.256) + 17), fill=255)
                          for fx, fy in flores for a in range(5)], (242, 120, 160), None)
    piece(img, lambda d: [d.ellipse(P(fx - 11, fy - 11, fx + 11, fy + 11), fill=255) for fx, fy in flores], (255, 220, 90), None)
    # pescoço
    piece(img, lambda d: d.rounded_rectangle(P(475, 470, 605, 600), 30, fill=255), (232, 184, 152))

    # cabelo grisalho-lilás por trás, coque alto e bobes
    piece(img, lambda d: d.ellipse(P(340, 40, 740, 470), fill=255), (204, 196, 222))
    piece(img, lambda d: d.ellipse(P(420, -150, 660, 90), fill=255), (204, 196, 222))
    for x, y, a in [(445, -95, -25), (535, -150, 0), (630, -95, 25)]:
        piece(img, lambda d, x=x, y=y: d.rounded_rectangle(P(x - 45, y - 26, x + 45, y + 26), 22, fill=255), (240, 120, 160))
    # orelhas com brincos de pérola
    piece(img, lambda d: (d.ellipse(P(352, 230, 412, 320), fill=255), d.ellipse(P(668, 230, 728, 320), fill=255)), (236, 188, 156))
    piece(img, lambda d: (d.ellipse(P(366, 318, 398, 350), fill=255), d.ellipse(P(682, 318, 714, 350), fill=255)), (252, 250, 244), SM)
    # rosto
    piece(img, lambda d: d.ellipse(P(380, 70, 700, 520), fill=255), (240, 196, 165))
    # franja ondulada
    piece(img, lambda d: [d.ellipse(P(x - 70, y - 55, x + 70, y + 55), fill=255) for x, y in [(430, 110), (520, 80), (610, 95), (670, 140)]], (204, 196, 222))

    # bochechas e rugas de riso
    piece(img, lambda d: (d.ellipse(P(400, 330, 470, 380), fill=255), d.ellipse(P(610, 330, 680, 380), fill=255)), (246, 160, 150), None)
    piece(img, lambda d: [d.line(P(*l), fill=255, width=5) for l in
                          [(395, 255, 375, 245), (395, 272, 377, 278), (685, 255, 705, 245), (685, 272, 703, 278)]], (150, 90, 80), None)
    # olhos (um olhar de canto, desconfiado)
    piece(img, lambda d: (d.ellipse(P(440, 230, 505, 285), fill=255), d.ellipse(P(575, 230, 640, 285), fill=255)), (255, 255, 255), SM)
    # olhar=1: de canto para a direita (o normal dela); olhar=-1: para a esquerda
    # olhar=0: para a frente (para a câmera)
    ox = 0 if olhar > 0 else (-16 if olhar == 0 else -30)
    piece(img, lambda d: (d.ellipse(P(470 + ox, 240, 503 + ox, 278), fill=255), d.ellipse(P(605 + ox, 240, 638 + ox, 278), fill=255)), (70, 44, 36), None)
    piece(img, lambda d: (d.ellipse(P(484 + ox, 248, 494 + ox, 258), fill=255), d.ellipse(P(619 + ox, 248, 629 + ox, 258), fill=255)), (255, 255, 255), None)
    # pálpebras meio fechadas (cara de "hmmm")
    piece(img, lambda d: (d.chord(P(436, 222, 509, 262), 180, 360, fill=255), d.chord(P(571, 222, 644, 262), 180, 360, fill=255)), (226, 176, 150), None)
    # sobrancelhas: uma levantada
    piece(img, lambda d: (d.line(P(432, 205, 505, 200), fill=255, width=13), d.line(P(570, 170, 640, 190), fill=255, width=13)), (150, 136, 170), None)
    # óculos gatinho vermelhos com cordinha
    def glasses(d):
        for cx in (472, 608):
            d.polygon(P(cx - 62, 228, cx + 62, 222, cx + 72, 196 if cx > 540 else 230, cx + 58, 292, cx - 58, 292, cx - 74, 196 if cx < 540 else 230), fill=255)
        d.line(P(534, 240, 546, 240), fill=255, width=10)
    gm = Image.new("L", (W, H), 0)
    glasses(ImageDraw.Draw(gm))
    piece(img, lambda d: d.bitmap((0, 0), gm, fill=255), (214, 40, 48))
    piece(img, lambda d: [d.polygon(P(cx - 48, 236, cx + 48, 231, cx + 46, 282, cx - 46, 282), fill=255) for cx in (472, 608)], (214, 236, 246), None)
    piece(img, lambda d: (d.ellipse(P(440, 240, 505, 284), fill=255), d.ellipse(P(575, 240, 640, 284), fill=255)), (255, 255, 255), None)
    piece(img, lambda d: (d.ellipse(P(474 + ox, 248, 503 + ox, 280), fill=255), d.ellipse(P(609 + ox, 248, 638 + ox, 280), fill=255)), (70, 44, 36), None)
    piece(img, lambda d: (d.ellipse(P(484 + ox, 254, 493 + ox, 263), fill=255), d.ellipse(P(619 + ox, 254, 628 + ox, 263), fill=255)), (255, 255, 255), None)
    piece(img, lambda d: (d.chord(P(436, 232, 509, 268), 180, 360, fill=255), d.chord(P(571, 232, 644, 268), 180, 360, fill=255)), (226, 176, 150), None)
    piece(img, lambda d: (d.line(P(410, 240, 392, 380), fill=255, width=4), d.line(P(672, 240, 690, 380), fill=255, width=4)), (230, 190, 70), None)
    # nariz, boca de sorrisinho de lado com batom e a pinta
    piece(img, lambda d: d.arc(P(515, 290, 565, 345), 20, 160, fill=255, width=7), (196, 136, 118), None)
    if boca == "fechada":  # boca fechada: lábios de batom num sorrisinho, sem mostrar os dentes (capas)
        piece(img, lambda d: d.chord(P(505, 372, 605, 408), 0, 180, fill=255), (204, 36, 64), SM)
        piece(img, lambda d: d.arc(P(512, 352, 598, 394), 20, 160, fill=255, width=5), (120, 20, 40), None)
    elif boca == "sorriso":
        piece(img, lambda d: d.chord(P(500, 360, 610, 425), 0, 180, fill=255), (204, 36, 64), SM)
        # dentes de cima: uma faixa por dentro da boca, abaixo do lábio de cima (antes saía para fora)
        piece(img, lambda d: d.polygon(P(509, 398, 601, 398, 596, 409, 514, 409), fill=255), (252, 250, 244), None)
    else:
        y1 = 440 if boca == "aberta" else 412
        piece(img, lambda d: d.ellipse(P(505, 352, 605, y1), fill=255), (204, 36, 64), SM)
        piece(img, lambda d: d.ellipse(P(519, 364, 591, y1 - 12), fill=255), (110, 28, 40), None)
        piece(img, lambda d: d.chord(P(519, 362, 591, 392), 180, 360, fill=255), (252, 250, 244), None)
        if boca == "aberta":
            piece(img, lambda d: d.chord(P(530, 398, 580, 428), 0, 180, fill=255), (236, 110, 120), None)
    piece(img, lambda d: d.ellipse(P(620, 380, 634, 394), fill=255), (90, 50, 40), None)

    # parapeito com almofada (a almofada da janela!); sem janela, fica só a Dona
    if janela:
      piece(img, lambda d: d.rounded_rectangle(P(170, 960, 910, 1070), 40, fill=255), (220, 64, 80))
      piece(img, lambda d: [d.ellipse(P(x - 10, y - 10, x + 10, y + 10), fill=255) for x in range(220, 880, 60) for y in (995, 1035)], (250, 200, 90), None)
      piece(img, lambda d: d.rectangle(P(0, 1100, W, 1400), fill=255), (250, 214, 140), None)
      piece(img, lambda d: d.rectangle(P(90, 1060, 990, 1150), fill=255), (250, 248, 240))
    SKIN = (240, 196, 165)
    # braços apoiados na almofada: antebraços deitados, mãos no meio
    piece(img, lambda d: rp.thick(d, T(340, 720, 292, 955, 410, 960), 92), (64, 168, 168))
    piece(img, lambda d: rp.thick(d, T(740, 720, 788, 955, 718, 960), 92), (56, 150, 150))
    # mãos no estilo "luvinha": uma forma só para os dedos, mais o polegar,
    # num contorno único (sem desenhar cada dedo)
    # mão direita (do leitor) deitada na almofada, com os dedos para a esquerda
    piece(img, lambda d: (d.rounded_rectangle(P(608, 918, 730, 990), 36, fill=255),
                          d.ellipse(P(626, 886, 676, 946), fill=255)), SKIN)
    # xícara e a mão esquerda segurando pela lateral, com o polegar por cima da borda
    piece(img, lambda d: d.rounded_rectangle(P(430, 830, 550, 950), 22, fill=255), (252, 250, 244))
    piece(img, lambda d: d.arc(P(525, 856, 582, 922), 270, 90, fill=255, width=14), (252, 250, 244))
    piece(img, lambda d: d.ellipse(P(442, 835, 538, 860), fill=255), (120, 72, 44), None)
    piece(img, lambda d: (d.rounded_rectangle(P(378, 880, 456, 978), 36, fill=255),
                          d.ellipse(P(420, 860, 466, 906), fill=255)), SKIN)
    piece(img, lambda d: [d.arc(P(x - 20, 740, x + 20, 830), 90, 270, fill=255, width=6) for x in (475, 515)], (250, 250, 250), None)
    # vasinho de violetas no canto do parapeito
    if not janela:
        return img
    piece(img, lambda d: d.polygon(P(790, 1000, 900, 1000, 885, 1065, 805, 1065), fill=255), (196, 110, 70))
    piece(img, lambda d: [d.ellipse(P(x - 30, y - 30, x + 30, y + 30), fill=255) for x, y in [(815, 975), (875, 975), (845, 945)]], (80, 150, 70))
    piece(img, lambda d: [d.ellipse(P(x - 14, y - 14, x + 14, y + 14), fill=255) for x, y in [(812, 960), (868, 968), (845, 932), (880, 945)]], (150, 90, 200), SM)
    return img

def main(out):
    fr = dona_gibi()
    img = hq.frame_border(rp.post(fr).convert("RGBA"))
    hq.paste_scaled(img, hq.caption("DONA GIBI, A MORADORA MAIS BEM INFORMADA DE GIBILÂNDIA"), W / 2, 170, 1)
    b, _ = hq.bubble("VOCÊ NÃO SABE O QUE ACONTECEU ONTEM NA RUA DAS FLORES...", (110, 230))
    hq.paste_scaled(img, b, 400, 455, 0.9)
    img.convert("RGB").save(out)

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "dona_gibi.png")
