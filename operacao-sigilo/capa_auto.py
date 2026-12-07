"""Capa genérica (layout da marca) a partir dos campos '# capa_*' do roteiro + abertura de 0,3 s."""
import capa2
from capa2 import C, P, W, H, K, BLACK, RED, BLUE2, CREAM, WHITE
from PIL import Image, ImageDraw

def make(name, meta):
    big = meta.get("capa_titulo", meta.get("titulo", name)).upper(); faixa = meta.get("capa_faixa", "").upper()
    topo = meta.get("capa_topo", "DOSSIÊ").upper(); carimbo = meta.get("capa_carimbo", "CONFIDENCIAL").upper(); rodape = meta.get("capa_rodape", "").upper()
    c = C(); d = c.d
    d.polygon(P(0, 905, W, 665, W, 1700, 0, 1700), fill=RED + (255,)); d.line(P(0, 905, W, 665), fill=CREAM + (255,), width=8 * K)
    st = Image.new("RGBA", c.im.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
    for x in range(-H, W, 90): sd.polygon([(x * K, 0), ((x + 24) * K, 0), ((x + 24 + H) * K, H * K), ((x + H) * K, H * K)], fill=(0, 0, 0, 36))
    c.im.alpha_composite(st); c.refresh(); c.glow((-300, -250, 700, 450), (26, 40, 110), 150, 170)
    c.logo(134, 100, 30); c.text((186, 100), "OPERAÇÃO SIGILO", 32, CREAM, "lm", True); c.text((W - 100, 100), topo, 26, BLUE2, "rm", True)
    words = big.split(); linhas = [big] if len(words) < 3 else [" ".join(words[:len(words) // 2]), " ".join(words[len(words) // 2:])]
    sz = min(c.fit(l, 230, 880) for l in linhas)
    for i, l in enumerate(linhas): c.text((100, 360 + i * (sz * 1.05)), l, sz, WHITE, "lm", shadow=True)
    y = 360 + len(linhas) * sz * 1.05 + 60
    if faixa:
        d = c.d; d.rectangle(P(100, y, 980, y + 96), outline=CREAM + (255,), width=5 * K); c.text((540, y + 48), faixa, c.fit(faixa, 46, 820), CREAM, "mm"); y += 150
    c.stamp(carimbo, 540, max(y + 120, 1100), 700, 100, -5, 54)
    if rodape: c.text((540, 1520), rodape, c.fit(rodape, 28, 880, True), CREAM, "mm", True)
    c.grain(); return c.save(name)

def aplicar(tema, meta):
    capa2.MAKERS[tema] = lambda: make(tema, meta)
    capa2.prepend(tema)
