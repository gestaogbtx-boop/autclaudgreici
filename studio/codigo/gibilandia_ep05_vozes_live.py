"""Ep. 5: Léo, Bia, Enzo e Valentina no Gemini Live, cada um com TODAS as falas numa sessão só (voz não muda de
fala em fala), no modelo, voz, orientação e ritmo aprovados pela dona (tabela de 14/12/2026, padrão final de 15/12).
Cada fala é conferida por transcrição. Não usa o Gemini TTS (a cota do TTS é só da Dona Gibi).

  python gibilandia_ep05_vozes_live.py leo bia enzo valentina
Saída: ../gibilandia/ep05/vozes/<quem>/fNN.wav e <quem>.mp3 (as falas em ordem, para ouvir).
"""
import asyncio
import os
import sys

from google import genai
from google.genai import types

import gibilandia_ep04_dona_richard as R
import gibilandia_ep05_falas as F5

S9 = "gemini-2.5-flash-native-audio-preview-09-2025"
D12 = "gemini-2.5-flash-native-audio-preview-12-2025"
SAIDA = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "gibilandia", "ep05", "vozes"))
# quem: (modelo, voz, orientação aprovada, ritmo)
VOZES = {
    "leo": (S9, "Puck", "um rapaz brasileiro de 32 anos, fotógrafo, empolgado e meio ingênuo, em tom de desenho animado, alegre e acelerado, voz natural de rapaz", 1.3),
    "bia": (S9, "Leda", "uma moça brasileira de 30 anos, prática, doce e com humor seco, em tom de desenho animado", 1.3),
    "enzo": (D12, "Umbriel", "um adolescente brasileiro de 14 anos, entediado, sem vontade de falar, voz de menino, de poucas palavras", 1.3),
    # Dra. Clara: a opção 1 que a dona escolheu em 16/12/2026 (Aoede no 2.5 set, a orientação do sussurro, 1,3x)
    "clara": (S9, "Aoede", "uma dentista brasileira que só fala sussurrando, calma e suave, mas um sussurro AUDÍVEL e claro, bem perto do microfone, com todas as palavras", 1.3),
    "valentina": (S9, "Achernar", "uma menina brasileira de 10 anos, metida e nariz em pé, voz aguda de criança, falando com ar de superioridade e esticando o final das palavras", 1.3),
}


async def main():
    client = genai.Client(http_options=types.HttpOptions(api_version="v1beta"))
    for quem in [a for a in sys.argv[1:] if a in VOZES]:  # uma sessão de cada vez: o modelo é trocado no módulo R
        modelo, voz, jeito, ritmo = VOZES[quem]
        R.S9 = modelo
        falas = [(n, t, t, d) for n, t, d in F5.de(quem)]
        pasta = os.path.join(SAIDA, quem)
        await R.com_retentativa(quem, lambda q=quem, v=voz, j=jeito, f=falas, k=ritmo, p=pasta: R.sessao(client, q, v, j, f, k, None, p), pasta)

asyncio.run(main())
