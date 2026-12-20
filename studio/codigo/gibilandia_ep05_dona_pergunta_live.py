"""Ep. 5: só a última fala da Dona Gibi (a pergunta dos comentários), gravada no Gemini LIVE a pedido da dona
(16/12/2026: "Grava apenas a última fala do episódio da dona gibi no live"). Não usa o Gemini TTS.
Padrão do Live da Dona na tabela de vozes: S9, Gacrux, 1,3x. Saída: ../gibilandia/ep05/vozes/dona_pergunta/f31.wav
"""
import asyncio
import os

from google import genai
from google.genai import types

import gibilandia_ep04_dona_richard as R

TEXTO = "Qual personagem você quer fofocar no próximo episódio? Deixa aqui nos comentários sobre qual morador você quer saber."
PASTA = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "gibilandia", "ep05", "vozes", "dona_pergunta"))


async def main():
    client = genai.Client(http_options=types.HttpOptions(api_version="v1beta"))
    falas = [(31, TEXTO, TEXTO, "para a câmera, curiosa, convidando quem assiste a comentar")]
    await R.com_retentativa("dona_pergunta", lambda: R.sessao(client, "dona_pergunta", "Gacrux", R.DONA_BASE, falas, 1.3, None, PASTA), PASTA)

asyncio.run(main())
