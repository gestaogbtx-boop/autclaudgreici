"""Ep. 6 e Ep. 7 (Gibizeira nº 1): Leila, Valentina, Enzo, Richard, Léo e Tito no Gemini Live, cada um com TODAS as falas
dos dois episódios numa sessão só, no modelo, voz, orientação e ritmo aprovados pela dona (padrão final de 15/12/2026).
Cada fala é conferida por transcrição. Não usa o Gemini TTS (a cota do TTS é só da Dona Gibi).

  python gibilandia_ep06_vozes_live.py leila valentina enzo richard leo tito
Saída: ../gibilandia/ep06/vozes/<quem>/fNNN.wav e <quem>.mp3 (as falas em ordem, para ouvir).
"""
import asyncio
import os
import sys

from google import genai
from google.genai import types

import gibilandia_ep04_dona_richard as R
import gibilandia_ep06_falas as F6

S9 = "gemini-2.5-flash-native-audio-preview-09-2025"
D12 = "gemini-2.5-flash-native-audio-preview-12-2025"
F31 = "gemini-3.1-flash-live-preview"
SAIDA = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "gibilandia", "ep06", "vozes"))
# quem: (modelo, voz, orientação aprovada, ritmo fixo, ritmo em vogais/s, nome na sessão)
VOZES = {
    "leo": (S9, "Puck", "um rapaz brasileiro de 32 anos, fotógrafo, empolgado e meio ingênuo, em tom de desenho animado, alegre e acelerado, voz natural de rapaz", 1.3, None, "leo"),
    "enzo": (D12, "Umbriel", "um adolescente brasileiro de 14 anos, entediado, sem vontade de falar, voz de menino, de poucas palavras", 1.3, None, "enzo"),
    "valentina": (S9, "Achernar", "uma menina brasileira de 10 anos, metida e nariz em pé, voz aguda de criança, falando com ar de superioridade e esticando o final das palavras", 1.3, None, "valentina"),
    # Leila: a base aprovada (Leda, 1,3x); no salão ela é a cabeleireira animada e fofoqueira
    "leila": (S9, "Leda", "uma moça brasileira de 30 anos, cabeleireira, animada, fofoqueira e simpática, em tom de desenho animado, bem audível", 1.3, None, "leila"),
    # Richard: o padrão final (Charon, sessão única, "bem debochado", 5,4 vogais/s)
    "richard": (S9, "Charon", R.RICHARD_BASE + R.RICHARD_V1["richard_v1_debochado"], None, 5.4, "richard_v1_debochado"),
    # Tito: a amostra aprovada (3.1 Live, Fenrir, a orientação original, 1,3x)
    "tito": (F31, "Fenrir", "um entregador brasileiro malandro e engraçado, no ritmo de stand-up", 1.3, None, "tito"),
}

PRONUNCIA = (". Pronúncia: 'Gibi' se diz gi-BÍ, com a força no último i (nunca 'Giba' nem 'Gíbi'); 'Gibizeira' se diz gi-bi-ZEI-ra; "
             "'chimarrão' se diz xi-ma-RRÃO; diga todas as palavras inteiras e claras, em português do Brasil")
RICHARD_COM_DIRECAO = {}  # dona, 16/12/2026: nenhuma direção por fala; ele fala sempre na mesma entonação

async def main():
    client = genai.Client(http_options=types.HttpOptions(api_version="v1beta"))
    for arg in [a for a in sys.argv[1:] if a.split(':')[0] in VOZES]:  # 'tito:tito_v2' grava o Tito na pasta tito_v2
        quem, destino = (arg.split(':') + [arg])[:2]  # uma sessão de cada vez: o modelo é trocado no módulo R
        modelo, voz, jeito, fixo, ritmo, nome = VOZES[quem]
        R.S9 = modelo
        falas = [(n, t, t, d) for n, t, d in F6.de(quem)]
        if destino != quem:  # regravação (dona, 16/12/2026: erros de pronúncia; o Richard diferente do padrão salvo)
            jeito += PRONUNCIA
            if quem == "richard":
                # 16/12/2026: o ajuste por vogais/s acelerava demais as falas com pausa (até 3,75x; no Ep. 4 aprovado a média foi 1,95x)
                fixo, ritmo = 1.95, None
            if quem == "richard":  # como no Ep. 4: quase sem direção por fala, para não sair do jeito aprovado
                falas = [(n, t, p_, d if n in RICHARD_COM_DIRECAO else "") for n, t, p_, d in falas]
        pasta = os.path.join(SAIDA, destino)
        await R.com_retentativa(nome, lambda nm=nome, v=voz, j=jeito, f=falas, k=fixo, r=ritmo, p=pasta: R.sessao(client, nm, v, j, f, k, r, p), pasta)

asyncio.run(main())
