"""Vozes da Gibilândia City pelos modelos Gemini LIVE (RPM ilimitado), para rodar NO COMPUTADOR da dona.

A nuvem do Claude não consegue abrir a conexão do Live (WebSocket), por isso este script roda no PC.
Usa a biblioteca google-genai (a mesma do gerar_narracao.py, já instalada no PC) e a chave em
GEMINI_API_KEY ou GOOGLE_API_KEY.

As falas e vozes são as mesmas de gibilandia_vozes.py. Os .wav saem em studio/gibilandia/ep01/vozes/
com os mesmos nomes; depois é só mandar os 3 arquivos no chat (ou subir no repositório).

Uso (na pasta studio/codigo):
    python gibilandia_vozes_live.py                 (todas as falas, sobrescreve)
    python gibilandia_vozes_live.py --so dona leo   (só algumas)
    python gibilandia_vozes_live.py --modelo gemini-4-live
"""
import asyncio
import os
import sys
import wave

from google import genai
from google.genai import types

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gibilandia_vozes import FALAS, SAIDA, VOZES  # noqa: E402

MODELO = "gemini-3.8-live"

INSTRUCAO = (
    "Você é dublador de um desenho animado brasileiro. Fale SOMENTE a fala que o usuário mandar, "
    "palavra por palavra, em português do Brasil, com sotaque brasileiro, na interpretação pedida. "
    "Não diga mais nada: sem cumprimentar, sem comentar, sem repetir."
)


async def gerar(client, modelo, nome, voz, direcao, texto):
    config = types.LiveConnectConfig(
        response_modalities=["AUDIO"],
        speech_config=types.SpeechConfig(
            voice_config=types.VoiceConfig(prebuilt_voice_config=types.PrebuiltVoiceConfig(voice_name=voz))
        ),
        system_instruction=types.Content(parts=[types.Part(text=INSTRUCAO)]),
    )
    pcm = bytearray()
    async with client.aio.live.connect(model=modelo, config=config) as sessao:
        pedido = f"Interpretação: {direcao}\nFala: {texto}"
        await sessao.send_client_content(
            turns=types.Content(role="user", parts=[types.Part(text=pedido)]), turn_complete=True
        )
        async for msg in sessao.receive():
            if msg.data:
                pcm.extend(msg.data)
            if msg.server_content and msg.server_content.turn_complete:
                break
    if not pcm:
        raise SystemExit(f"{nome}: o Live não mandou áudio")
    with wave.open(os.path.join(SAIDA, nome + ".wav"), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(24000)
        w.writeframes(bytes(pcm))
    print("ok", nome, voz, f"{len(pcm) / 48000:.1f} s")


async def main():
    os.makedirs(SAIDA, exist_ok=True)
    modelo = sys.argv[sys.argv.index("--modelo") + 1] if "--modelo" in sys.argv else MODELO
    so = []
    if "--so" in sys.argv:
        so = [a for a in sys.argv[sys.argv.index("--so") + 1:] if not a.startswith("--")]
    client = genai.Client(http_options=types.HttpOptions(api_version="v1beta"))
    for nome, quem, direcao, texto in FALAS:
        if so and quem not in so:
            continue
        await gerar(client, modelo, nome, VOZES[quem], direcao, texto)


if __name__ == "__main__":
    asyncio.run(main())
