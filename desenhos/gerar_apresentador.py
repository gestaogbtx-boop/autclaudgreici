# Gera a ficha do apresentador do Rabiscast e o cenário da mesa com a TV.
DEFS = '''<defs>
<filter id="wob" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.018" numOctaves="2" seed="7" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="7"/></filter>
<filter id="paper" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="3" seed="3"/><feColorMatrix values="0 0 0 0 0.35  0 0 0 0 0.3  0 0 0 0 0.2  0 0 0 0.22 0"/></filter>
<linearGradient id="floor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ead9a6"/><stop offset="1" stop-color="#e3c98a"/></linearGradient>
</defs>'''
PAUTA = ''.join(f'<path d="M-10 {y} H730" stroke="#a9c4dc" stroke-width="2"/>' for y in range(60,1280,46)) + '<path d="M64 -10 V1290" stroke="#e08a8a" stroke-width="3"/>'
SKIN, PURPLE, DPURPLE, INK = '#e9b98f', '#7b3fc4', '#5a2a9c', '#1b1b1b'

def personagem(pernas=True, aceno=True):
    p = ''
    if pernas:
        p += f'''<path d="M286 846 h148 l6 104 h-60 l-10 -74 h-20 l-10 74 h-60 z" fill="#232323"/>
<path d="M276 948 h66 v18 q0 10 -10 10 h-70 q-14 0 -8 -14 q8 -10 22 -14 z" fill="#fff"/>
<path d="M258 972 h82" stroke="{PURPLE}" stroke-width="6"/><path d="M298 950 l-10 20 M316 950 l-10 20" stroke-width="6"/>
<path d="M444 948 h-66 v18 q0 10 10 10 h70 q14 0 8 -14 q-8 -10 -22 -14 z" fill="#fff"/>
<path d="M462 972 h-82" stroke="{PURPLE}" stroke-width="6"/><path d="M422 950 l10 20 M404 950 l10 20" stroke-width="6"/>'''
    # braços
    p += f'<path d="M246 772 q-14 40 -4 80"/><circle cx="242" cy="862" r="14" fill="{SKIN}"/>'
    if aceno:
        p += f'<path d="M474 772 q40 -10 56 -70"/><circle cx="532" cy="690" r="15" fill="{SKIN}"/><path d="M556 660 l10 -10 M566 684 l14 -4 M540 652 l4 -14" stroke-width="3.5"/>'
    else:
        p += f'<path d="M474 772 q14 40 4 80"/><circle cx="478" cy="862" r="14" fill="{SKIN}"/>'
    # camiseta
    p += '''<path d="M286 702 q-46 12 -58 64 l36 14 q8 -26 22 -34 z" fill="#fbfbf8"/>
<path d="M434 702 q46 12 58 64 l-36 14 q-8 -26 -22 -34 z" fill="#fbfbf8"/>
<path d="M282 700 q-8 80 4 150 h148 q12 -70 4 -150 z" fill="#fbfbf8"/>
<path d="M330 702 q30 26 60 0" stroke-width="4"/>'''
    # cabeça
    p += f'<path d="M338 668 v44 q22 18 44 0 v-44 z" fill="{SKIN}"/>'
    p += f'''<g transform="translate(0,-14)">
<circle cx="214" cy="520" r="24" fill="{SKIN}"/><circle cx="506" cy="520" r="24" fill="{SKIN}"/>
<path d="M214 500 q-6 -150 146 -152 q150 2 148 150 q-4 196 -148 198 q-140 -2 -146 -196 z" fill="{SKIN}"/>
<path d="M216 470 q-6 30 4 50 q10 -30 24 -44 z M504 470 q6 30 -4 50 q-10 -30 -24 -44 z" fill="#3a2a22"/>
<path d="M210 462 q-10 -164 150 -166 q160 2 150 166 q-150 -34 -300 0 z" fill="{PURPLE}"/>
<path d="M226 452 q134 -40 268 0 q22 34 -8 50 q-126 -34 -252 0 q-30 -16 -8 -50 z" fill="{DPURPLE}"/>
<path d="M360 300 v24" stroke-width="3"/>
<rect x="346" y="338" width="28" height="48" rx="14" fill="#fff" stroke-width="3"/>
<path d="M334 366 q0 34 26 34 q26 0 26 -34 M360 400 v18 M344 420 h32" stroke="#fff" stroke-width="6"/>
<circle cx="300" cy="548" r="34" fill="#fff"/><circle cx="420" cy="546" r="36" fill="#fff"/>
<circle cx="306" cy="552" r="7" fill="{INK}"/><circle cx="414" cy="550" r="7" fill="{INK}"/>
<path d="M266 510 q32 -14 62 0 M390 506 q34 -14 66 2" stroke-width="6"/>
<path d="M354 566 q-12 24 8 28" stroke-width="4"/>
<path d="M312 606 q48 14 96 0 q-6 44 -48 44 q-42 0 -48 -44 z" fill="#3a1420"/>
<path d="M322 610 q38 10 76 0 l-2 10 q-36 8 -72 0 z" fill="#fff" stroke-width="2.5"/>
<path d="M300 630 q-6 14 6 22 M420 630 q6 14 -6 22" stroke-width="2.5" stroke="#b98a66"/>
</g>'''
    return p

def svg(corpo, texto):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 1280" width="720" height="1280">{DEFS}
<rect width="720" height="1280" fill="#f3f0e4"/>
<g filter="url(#wob)" fill="none">{PAUTA}</g>
<g filter="url(#wob)" stroke="{INK}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none">{corpo}</g>
<g font-family="'Inter Display','Inter',sans-serif" font-weight="900" text-anchor="middle" filter="url(#wob)">{texto}</g>
<rect width="720" height="1280" filter="url(#paper)" style="mix-blend-mode:multiply"/></svg>'''

ficha = svg(f'<rect x="-20" y="976" width="760" height="330" fill="url(#floor)" opacity=".85" stroke="none"/><path d="M-20 976 H740" stroke-width="4"/>' + personagem(),
            f'<text x="360" y="180" font-size="52" letter-spacing="4" fill="{DPURPLE}">RABISCAST</text><text x="360" y="230" font-size="24" letter-spacing="3" fill="#1d6a5c">LINKON, O APRESENTADOR</text>')

tv = f'''<rect x="150" y="48" width="420" height="58" fill="#fff6b8" transform="rotate(-2 360 77)" stroke-width="3"/><rect x="130" y="40" width="60" height="24" fill="#d9c7f2" opacity=".8" stroke="none" transform="rotate(-28 160 52)"/><rect x="530" y="40" width="60" height="24" fill="#d9c7f2" opacity=".8" stroke="none" transform="rotate(24 560 52)"/>
<path d="M300 110 l60 44 l60 -44" stroke-width="4"/>
<rect x="110" y="150" width="500" height="300" rx="18" fill="#2a2a2e"/>
<rect x="132" y="170" width="456" height="260" rx="8" fill="#31485a"/>
<path d="M150 190 l60 0 M150 206 l30 0" stroke="#5f7d92" stroke-width="4"/>
<path d="M330 260 v80 l70 -40 z" fill="#fff" stroke-width="4"/>
<circle cx="580" cy="440" r="4" fill="#e04848" stroke="none"/>'''
mesa = f'''<rect x="-20" y="1180" width="760" height="120" fill="url(#floor)" opacity=".85" stroke="none"/><path d="M-20 1180 H740" stroke-width="4"/>
<rect x="60" y="930" width="600" height="250" fill="#c9965c"/>
<rect x="40" y="890" width="640" height="44" rx="6" fill="#a8733f"/>
<path d="M90 980 h540 M90 1130 h540" stroke="#a8733f" stroke-width="3"/>
<text/>
<rect x="250" y="1010" width="220" height="70" rx="8" fill="{DPURPLE}"/>
<!-- microfone de mesa -->
<path d="M560 890 v-70 q0 -40 -50 -70" stroke-width="6"/>
<rect x="470" y="716" width="46" height="74" rx="23" fill="#444" transform="rotate(-50 493 753)"/>
<path d="M530 890 h60" stroke-width="8"/>
<!-- caneca -->
<path d="M120 840 h56 l-6 50 h-44 z" fill="#4fb8a8"/><path d="M176 850 q26 4 20 22 q-6 14 -24 10"/>
<path d="M140 826 q-10 -14 0 -26 M158 826 q-10 -12 2 -24" stroke="#555" stroke-width="3"/>'''
cena = svg(tv + f'<g transform="translate(90,300) scale(.75)">{personagem(pernas=False)}</g>' + mesa,
           f'<text x="360" y="88" font-size="28" letter-spacing="2" fill="#8a1f4a" transform="rotate(-2 360 77)">NO EPISÓDIO DE HOJE</text><text x="360" y="1058" font-size="30" letter-spacing="3" fill="#fff">RABISCAST</text>')
logo = svg(f'''<path d="M110 700 q250 -40 500 -6 l6 70 q-256 -30 -508 8 z" fill="#c9a8f0" stroke="none" opacity=".85"/>
<circle cx="360" cy="400" r="190" fill="{PURPLE}"/>
<rect x="318" y="270" width="84" height="160" rx="42" fill="#fff"/>
<path d="M334 320 h30 M334 350 h30 M334 380 h30" stroke-width="4"/>
<path d="M282 380 q0 100 78 100 q78 0 78 -100 M360 480 v56 M310 540 h100" stroke="#fff" stroke-width="16"/>
<path d="M560 250 l26 -30 M590 300 l40 -10 M150 250 l-26 -30 M124 300 l-40 -10" stroke="{PURPLE}" stroke-width="7"/>
<path d="M150 800 q30 -24 60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0" stroke="{PURPLE}" stroke-width="6"/>''',
 f'<text x="360" y="752" font-size="92" letter-spacing="2" fill="{INK}">RABISCAST</text><text x="360" y="880" font-size="26" letter-spacing="4" fill="#1d6a5c">FILMES · ENTREVISTAS · POLÊMICAS</text>')
open('logo-rabiscast.svg','w').write(logo)
open('apresentador-ficha.svg','w').write(ficha); open('cenario-mesa.svg','w').write(cena)
