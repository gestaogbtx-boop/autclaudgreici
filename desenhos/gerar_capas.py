# Capas "se inscreva" (YouTube) e "siga" (Instagram). Vertical 720x1280 (renderiza em 1080x1920) e horizontal do YouTube 1280x720 (1920x1080).
from gerar_apresentador import DEFS, personagem, PURPLE, DPURPLE, INK
from gerar_canal import pauta
FONT = "font-family=\"'Inter Display','Inter',sans-serif\" font-weight=\"900\""
G = f'filter="url(#wob)" stroke="{INK}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none"'
EXTRA = '<linearGradient id="ig" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#feda75"/><stop offset=".35" stop-color="#f58529"/><stop offset=".6" stop-color="#dd2a7b"/><stop offset="1" stop-color="#8134af"/></linearGradient>'
estrela = lambda x, y, s, c: f'<path transform="translate({x} {y}) scale({s})" d="M0 -30 L8 -8 L30 -8 L12 6 L18 28 L0 14 L-18 28 L-12 6 L-30 -8 L-8 -8 Z" fill="{c}"/>'
def logo_yt(x, y, s):   # botão de play (sticker)
    return f'''<g transform="translate({x} {y}) scale({s})"><rect x="-150" y="-105" width="300" height="210" rx="60" fill="#fff" stroke="#fff" stroke-width="26"/>
<rect x="-150" y="-105" width="300" height="210" rx="60" fill="#ff1f1f"/><path d="M-36 -52 L64 0 L-36 52 z" fill="#fff"/></g>'''
def logo_ig(x, y, s):   # câmera em quadrado arredondado (sticker)
    return f'''<g transform="translate({x} {y}) scale({s})"><rect x="-130" y="-130" width="260" height="260" rx="72" fill="#fff" stroke="#fff" stroke-width="26"/>
<rect x="-130" y="-130" width="260" height="260" rx="72" fill="url(#ig)"/><rect x="-82" y="-82" width="164" height="164" rx="46" stroke="#fff" stroke-width="14"/>
<circle cx="0" cy="0" r="40" stroke="#fff" stroke-width="14"/><circle cx="58" cy="-58" r="9" fill="#fff" stroke="none"/></g>'''
sino = lambda x, y: f'<g transform="translate({x} {y})"><path d="M-44 26 q8 -10 8 -40 q0 -38 36 -38 q36 0 36 38 q0 30 8 40 z" fill="#ffe27a"/><circle cx="0" cy="40" r="10" fill="#ffe27a"/><path d="M0 -52 v-12"/></g><path d="M{x-62} {y-26} q-14 20 -8 44 M{x+62} {y-26} q14 20 8 44" stroke="{PURPLE}" stroke-width="5"/>'
cursor = lambda x, y: f'<path transform="translate({x} {y}) rotate(-20)" d="M0 0 L0 54 L14 42 L24 64 L34 60 L24 38 L42 38 Z" fill="#fff" stroke-width="4"/>'
def pill(x, y, w, txt, col, sz=44):
    return f'<rect x="{x-w/2}" y="{y-44}" width="{w}" height="88" rx="22" fill="{col}"/><text {FONT} x="{x}" y="{y+sz*0.36}" font-size="{sz}" fill="#fff" stroke="none" text-anchor="middle" letter-spacing="1">{txt}</text>'
def mesa_frente(cx, topo):   # mesa com o símbolo do microfone na frente (esconde as pernas)
    return f'''<g stroke-width="5"><rect x="{cx-215}" y="{topo+28}" width="430" height="124" fill="#c9965c"/>
<path d="M{cx-190} {topo+48} h380" stroke="#a8733f" stroke-width="3"/>
<rect x="{cx-230}" y="{topo}" width="460" height="34" rx="6" fill="#a8733f"/>
<circle cx="{cx}" cy="{topo+92}" r="44" fill="{PURPLE}"/><rect x="{cx-12}" y="{topo+62}" width="24" height="42" rx="12" fill="#fff" stroke-width="3"/>
<path d="M{cx-24} {topo+88} q0 28 24 28 q24 0 24 -28 M{cx} {topo+116} v10 M{cx-14} {topo+127} h28" stroke="#fff" stroke-width="5"/>
<path d="M{cx-215} {topo+152} h430" stroke-width="5"/></g>'''
def vertical(yt):
    # tudo na faixa central segura (y ~200-1090) e centrado em x=360, pois o feed corta o topo e a base
    logo = logo_yt(360, 440, 0.5) if yt else logo_ig(360, 440, 0.5)
    if yt:
        botao = pill(400, 630, 340, 'INSCREVA-SE', '#d8433f', 38) + sino(150, 636) + cursor(540, 648)
    else:
        botao = f'<text {FONT} x="360" y="552" font-size="36" fill="#7b3fc4" stroke="none" text-anchor="middle" letter-spacing="1">@rabiscastoficial</text>' + pill(360, 630, 340, 'SEGUIR', '#d6249f', 40) + cursor(490, 648)
    titulo1 = 'SE INSCREVE' if yt else 'SEGUE O'
    titulo2 = 'NO CANAL!' if yt else 'RABISCAST!'
    corpo = f'''<rect width="720" height="1280" fill="#f3f0e4"/><g filter="url(#wob)" fill="none">{pauta(720, 1280, 46, 64)}</g>
<g {G}>{estrela(80, 520, 1.2, '#ffe27a')}{estrela(640, 500, 1.2, '#c9a8f0')}{estrela(640, 800, 1.2, '#ffe27a')}{estrela(80, 820, 1.0, '#c9a8f0')}
<circle cx="640" cy="215" r="16" fill="#49c58f"/><circle cx="80" cy="220" r="13" fill="#d8433f"/>
<path d="M110 236 q250 -28 500 -2 l8 130 q-256 -24 -516 8 z" fill="#c9a8f0" stroke="none" opacity=".85"/>
{logo}{botao}
<g transform="translate(216,590) scale(.4)">{personagem(pernas=False, aceno=True)}</g>{mesa_frente(360, 916)}</g>
<g {FONT} text-anchor="middle" filter="url(#wob)"><text x="360" y="224" font-size="26" fill="#1d6a5c" letter-spacing="4">CURTIU O RABISCO?</text>
<text x="360" y="296" font-size="54" fill="{INK}">{titulo1}</text><text x="360" y="352" font-size="54" fill="{INK}">{titulo2}</text></g>
<rect width="720" height="1280" filter="url(#paper)" style="mix-blend-mode:multiply"/>'''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 1280" width="720" height="1280">{DEFS}{EXTRA}{corpo}</svg>'
def horizontal_yt():
    corpo = f'''<rect width="1280" height="720" fill="#f3f0e4"/><g filter="url(#wob)" fill="none">{pauta(1280, 720, 46, 64)}</g>
<g {G}>{estrela(90, 110, 1.3, '#ffe27a')}{estrela(1210, 400, 1.2, '#ffe27a')}{estrela(640, 330, 1.0, '#c9a8f0')}<circle cx="1190" cy="90" r="18" fill="#49c58f"/><circle cx="90" cy="640" r="14" fill="#d8433f"/>
<g transform="translate(162,30) scale(.55)">{personagem(pernas=False, aceno=True)}</g>{mesa_frente(360, 498)}
<path d="M690 110 q210 -24 420 -2 l8 170 q-216 -26 -436 8 z" fill="#c9a8f0" stroke="none" opacity=".85"/>
{logo_yt(900, 430, 0.62)}{pill(930, 600, 360, 'INSCREVA-SE', '#d8433f', 40)}{sino(690, 606)}{cursor(1090, 620)}</g>
<g {FONT} text-anchor="middle" filter="url(#wob)"><text x="900" y="95" font-size="26" fill="#1d6a5c" letter-spacing="4">CURTIU O RABISCO?</text><text x="900" y="190" font-size="62" fill="{INK}">SE INSCREVE</text><text x="900" y="262" font-size="62" fill="{INK}">NO CANAL!</text></g>
<rect width="1280" height="720" filter="url(#paper)" style="mix-blend-mode:multiply"/>'''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">{DEFS}{EXTRA}{corpo}</svg>'
D = '../capas/'
open(D+'capa-youtube-vertical.svg','w').write(vertical(True)); open(D+'capa-instagram-vertical.svg','w').write(vertical(False))
open(D+'capa-youtube-horizontal.svg','w').write(horizontal_yt())
