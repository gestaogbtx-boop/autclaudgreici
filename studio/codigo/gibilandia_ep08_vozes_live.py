"""Ep. 8 (Acampamento do Tião): todos os personagens, menos a Dona Gibi, no Gemini Live, cada um com TODAS as falas numa sessão só,
nas vozes aprovadas pela dona. Seu Orlando: a mesma voz dos Eps. 1 e 2 (Algenib). Tião: tiao-opcao-3 (Sadachbia), escolhida em 19/12/2026.
Richard: Charon, sem direção por fala, 1,95x fixo (regra do Ep. 6). Cada fala é conferida por transcrição.

  python gibilandia_ep08_vozes_live.py orlando tiao leo bia valentina enzo richard
Saída: ../gibilandia/ep08/vozes/<quem>/fNNN.wav e <quem>.mp3
"""
import asyncio
import os
import sys

from google import genai
from google.genai import types

import gibilandia_ep04_dona_richard as R
import gibilandia_ep08_falas as F8

S9 = "gemini-2.5-flash-native-audio-preview-09-2025"
D12 = "gemini-2.5-flash-native-audio-preview-12-2025"
SAIDA = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "gibilandia", "ep08", "vozes"))
VOZES = {
    "orlando": (S9, "Algenib", "um senhor brasileiro de 72 anos, voz grave, ranzinza e resmungão, metido a sabe-tudo, em tom de desenho animado, português do Brasil", 1.3),
    "tiao": (S9, "Sadachbia", "um fazendeiro caipira do interior de Minas Gerais, uns 60 anos, fala mansa, sem pressa e bem-humorada, sotaque caipira com o R puxado, "
                             "simpático e esperto, em tom de desenho animado, português do Brasil", 1.3),
    "leo": (S9, "Puck", "um rapaz brasileiro de 32 anos, fotógrafo, empolgado e meio ingênuo, em tom de desenho animado, alegre e acelerado, voz natural de rapaz", 1.3),
    "bia": (S9, "Leda", "uma moça brasileira de 30 anos, prática, doce, com humor seco, em tom de desenho animado", 1.3),
    "enzo": (D12, "Umbriel", "um adolescente brasileiro de 14 anos, entediado, sem vontade de falar, voz de menino, de poucas palavras", 1.3),
    "valentina": (S9, "Achernar", "uma menina brasileira de 10 anos, metida e nariz em pé, voz aguda de criança, falando com ar de superioridade e esticando o final das palavras", 1.3),
    "richard": (S9, "Charon", R.RICHARD_BASE + R.RICHARD_V1["richard_v1_debochado"], 1.95),
}
PRONUNCIA = (". Pronúncia: 'Gibi' se diz gi-BÍ, com a força no último i (nunca 'Giba'); 'Tião' se diz tchi-ÃO; 'Kombi' se diz KÔM-bi; "
             "'wi-fi' se diz uai-fai; 'ocê' é o 'você' caipira; diga todas as palavras inteiras e claras, em português do Brasil")
NOME_SESSAO = {"richard": "richard_v1_debochado"}


async def main():
    client = genai.Client(http_options=types.HttpOptions(api_version="v1beta"))
    for quem in [a for a in sys.argv[1:] if a in VOZES]:
        modelo, voz, jeito, vel = VOZES[quem]
        R.S9 = modelo
        falas = [(n, t, t, "" if quem == "richard" else d) for n, t, d in F8.de(quem)]
        pasta = os.path.join(SAIDA, quem)
        nome = NOME_SESSAO.get(quem, quem)
        await R.com_retentativa(nome, lambda nm=nome, v=voz, j=jeito + PRONUNCIA, f=falas, k=vel, p=pasta: R.sessao(client, nm, v, j, f, k, None, p), pasta)

asyncio.run(main())
