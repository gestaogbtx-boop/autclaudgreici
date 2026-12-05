# Gera a imagem de perfil (800x800) e o banner do canal (2560x1440, área segura central 1546x423).
from gerar_apresentador import DEFS, personagem, PURPLE, DPURPLE, INK
FONT = "font-family=\"'Inter Display','Inter',sans-serif\" font-weight=\"900\""
G = f'filter="url(#wob)" stroke="{INK}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none"'
def pauta(w, h, passo=46, margem=64):
    return ''.join(f'<path d="M-10 {y} H{w+10}" stroke="#a9c4dc" stroke-width="2"/>' for y in range(40, h, passo)) + f'<path d="M{margem} -10 V{h+10}" stroke="#e08a8a" stroke-width="3"/>'

perfil = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="60 190 600 600" width="800" height="800">{DEFS}
<rect x="60" y="190" width="600" height="600" fill="#f3f0e4"/><g filter="url(#wob)" fill="none">{pauta(720, 1280, 40, 150)}</g>
<g {G}><circle cx="360" cy="490" r="262" fill="#d9c7f2"/>{personagem(pernas=False)}</g>
<rect x="60" y="190" width="600" height="600" filter="url(#paper)" style="mix-blend-mode:multiply"/></svg>'''

estrela = lambda x, y, s, c: f'<path transform="translate({x} {y}) scale({s})" d="M0 -30 L8 -8 L30 -8 L12 6 L18 28 L0 14 L-18 28 L-12 6 L-30 -8 L-8 -8 Z" fill="{c}"/>'
onda = lambda x, y, c: f'<path d="M{x} {y} q30 -24 60 0 t60 0 t60 0 t60 0" stroke="{c}" stroke-width="7"/>'
banner = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2560 1440" width="2560" height="1440">{DEFS}
<rect width="2560" height="1440" fill="#f3f0e4"/><g filter="url(#wob)" fill="none">{pauta(2560, 1440, 62, 210)}</g>
<g {G}>
{estrela(330, 250, 1.6, '#ffe27a')}{estrela(2250, 1180, 1.8, '#ffe27a')}{estrela(1900, 230, 1.2, '#c9a8f0')}{estrela(620, 1200, 1.3, '#c9a8f0')}
{onda(900, 260, PURPLE)}{onda(1500, 1210, PURPLE)}{onda(260, 760, '#49c58f')}{onda(2120, 620, '#49c58f')}
<circle cx="1240" cy="330" r="34" fill="#49c58f"/><circle cx="2300" cy="330" r="26" fill="{PURPLE}"/><circle cx="330" cy="1120" r="30" fill="#d8433f"/><circle cx="1100" cy="1150" r="22" fill="#ffe27a"/>
<circle cx="700" cy="712" r="185" fill="#d9c7f2"/>
<clipPath id="bola"><circle cx="700" cy="712" r="183"/></clipPath><g clip-path="url(#bola)"><g transform="translate(473,385) scale(.63)">{personagem(pernas=False)}</g></g><circle cx="700" cy="712" r="185"/>
<path d="M900 646 q370 -36 740 -6 l8 104 q-376 -28 -752 8 z" fill="#c9a8f0" stroke="none" opacity=".85"/>
<circle cx="960" cy="566" r="46" fill="{PURPLE}"/><rect x="948" y="536" width="24" height="42" rx="12" fill="#fff" stroke-width="3"/><path d="M938 562 q0 28 22 28 q22 0 22 -28 M960 590 v12 M948 604 h24" stroke="#fff" stroke-width="5"/>
<rect x="1690" y="650" width="356" height="100" rx="20" fill="#d8433f"/>
<path d="M1716 716 q5 -6 5 -22 q0 -22 20 -22 q20 0 20 22 q0 16 5 22 z" fill="#ffe27a" stroke-width="3"/><circle cx="1741" cy="724" r="5" fill="#ffe27a" stroke-width="3"/>
<path d="M1850 560 q60 -10 70 70 M1896 606 l24 26 l22 -30" stroke="{DPURPLE}" stroke-width="7"/>
</g>
<g {FONT} text-anchor="middle" filter="url(#wob)">
<text x="1270" y="740" font-size="124" letter-spacing="2" fill="{INK}">RABISCAST</text>
<text x="1040" y="582" font-size="34" letter-spacing="3" fill="{DPURPLE}" text-anchor="start">COM O LINKON</text>
<text x="1285" y="826" font-size="34" letter-spacing="3" fill="#1d6a5c">FILMES · ENTREVISTAS · POLÊMICAS</text>
<text x="1900" y="714" font-size="34" letter-spacing="1" fill="#fff">INSCREVA-SE</text>
<text x="1720" y="556" font-size="30" letter-spacing="2" fill="{DPURPLE}">CLICA AQUI</text>
</g>
<rect width="2560" height="1440" filter="url(#paper)" style="mix-blend-mode:multiply"/></svg>'''
if __name__ == '__main__':
    open('../canal/perfil.svg', 'w').write(perfil); open('../canal/banner.svg', 'w').write(banner)
