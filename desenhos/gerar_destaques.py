# Capas de destaque do Instagram (1080x1920 exibido em círculo): ícone no centro, bem dentro da área segura.
from gerar_apresentador import DEFS, PURPLE, DPURPLE, INK
from gerar_canal import pauta
import os
EXTRA = ''
G = f'filter="url(#wob)" stroke="{INK}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" fill="none"'
estrela = lambda x, y, s, c: f'<path transform="translate({x} {y}) scale({s})" d="M0 -30 L8 -8 L30 -8 L12 6 L18 28 L0 14 L-18 28 L-12 6 L-30 -8 L-8 -8 Z" fill="{c}"/>'

def claquete():
    barras = ''.join(f'<path d="M{-130+i*52} -118 l26 -52 h26 l-26 52 z" fill="{INK}"/>' for i in range(5))
    return f'''<rect x="-140" y="-40" width="280" height="170" rx="10" fill="#fff"/>
<path d="M-140 10 h280 M-140 70 h280" stroke-width="3"/>
<path d="M-30 20 v90 l70 -45 z" fill="#d8433f" stroke-width="5"/>
<g transform="rotate(-10 -140 -50)"><rect x="-140" y="-120" width="280" height="64" rx="8" fill="#fff"/>
<g stroke="none">{barras}</g><rect x="-140" y="-120" width="280" height="64" rx="8"/></g>
<rect x="-140" y="-56" width="280" height="22" rx="6" fill="#ffe27a"/>'''

def microfone():
    return f'''<rect x="-62" y="-170" width="124" height="210" rx="62" fill="{PURPLE}"/>
<path d="M-62 -110 h124 M-62 -70 h124 M-62 -30 h124 M-20 -168 v206 M20 -168 v206" stroke="#fff" stroke-width="4"/>
<path d="M-104 -20 q0 110 104 110 q104 0 104 -110" stroke-width="9"/>
<path d="M0 90 v62 M-62 152 h124" stroke-width="12"/>'''

def fogo():
    return f'''<path d="M0 -170 C34 -100 112 -70 112 30 C112 110 60 160 0 160 C-60 160 -112 110 -112 30 C-112 -10 -80 -44 -58 -80 C-46 -34 -22 -22 -10 -34 C-22 -90 -12 -136 0 -170 z" fill="#f08a3c"/>
<path d="M0 26 C28 60 58 80 58 116 C58 150 30 166 0 166 C-30 166 -58 150 -58 116 C-58 80 -28 60 0 26 z" fill="#ffe27a"/>
<path d="M-150 -90 l-30 -30 M150 -90 l30 -30 M-170 20 l-40 0 M170 20 l40 0" stroke="{PURPLE}" stroke-width="9"/>'''


def tv():
    return f'''<path d="M-40 -150 L-90 -215 M40 -150 L90 -215" stroke-width="9"/>
<circle cx="-90" cy="-215" r="9" fill="{INK}"/><circle cx="90" cy="-215" r="9" fill="{INK}"/>
<rect x="-165" y="-150" width="330" height="250" rx="34" fill="#fff"/>
<rect x="-135" y="-120" width="200" height="190" rx="24" fill="#ffe27a"/>
<path d="M-70 -70 v90 l78 -45 z" fill="#d8433f" stroke-width="5"/>
<circle cx="112" cy="-70" r="14" fill="{PURPLE}"/><circle cx="112" cy="-20" r="14" fill="#f08a3c"/>
<path d="M92 20 h40 M92 36 h40 M92 52 h40" stroke-width="4"/>
<path d="M-100 100 L-115 150 M100 100 L115 150" stroke-width="10"/>'''

def capa(nome, icone, cor_circulo, extras):
    corpo = f'''<rect width="720" height="1280" fill="#f3f0e4"/><g filter="url(#wob)" fill="none">{pauta(720, 1280, 46, 64)}</g>
<circle cx="360" cy="640" r="300" fill="{cor_circulo}" stroke="none"/><circle cx="360" cy="640" r="300" fill="url(#dotsL)" stroke="none"/>
<circle cx="360" cy="640" r="300" fill="none" stroke="#fff" stroke-width="14"/>
<g {G}>{extras}<circle cx="360" cy="640" r="300" stroke-width="5"/><g transform="translate(360 650) scale(1.15)">{icone}</g></g>
<rect width="720" height="1280" filter="url(#paper)" style="mix-blend-mode:multiply"/>'''
    defs = DEFS.replace('</defs>', '<pattern id="dotsL" width="14" height="14" patternUnits="userSpaceOnUse"><circle cx="7" cy="7" r="3.2" fill="#7b3fc4" opacity=".28"/></pattern></defs>') if 'dotsL' not in DEFS else DEFS
    open(f'../destaques/destaque-{nome}.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 1280" width="720" height="1280">{defs}{corpo}</svg>')

os.makedirs('../destaques', exist_ok=True)
capa('filmes', claquete(), '#ffe27a', estrela(150, 430, 1.1, '#fff') + estrela(580, 880, 1.0, '#c9a8f0'))
capa('entrevistas', microfone(), '#c9a8f0', estrela(160, 860, 1.0, '#ffe27a') + estrela(575, 440, 1.1, '#fff'))
capa('polemicas', fogo(), '#f6a39f', estrela(170, 450, 1.0, '#ffe27a') + estrela(570, 870, 1.1, '#fff'))
capa('series', tv(), '#9fd3e8', estrela(165, 440, 1.1, '#fff') + estrela(570, 880, 1.0, '#ffe27a'))
