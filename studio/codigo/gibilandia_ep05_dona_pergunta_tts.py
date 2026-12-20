"""Ep. 5: a pergunta do fim (fala 31) da Dona Gibi no Gemini TTS (Gacrux), padrão das outras falas dela: 1,43x com atempo.
A dona autorizou usar a cota em 16/12/2026 ("usa a cota, ficou muito diferente" a do Live). UM pedido só.
Não regrava se o _bruto.wav já existir. Saída: ../gibilandia/ep05/vozes/dona_pergunta_tts/f31.wav"""
import asyncio
import base64
import json
import os
import subprocess
import sys
import urllib.error
import urllib.request
import wave

from google import genai
from google.genai import types

import gibilandia_ep04_dona_richard as R
import gibilandia_ep05_falas as F5

RITMO, SR = 1.43, 24000
SAIDA = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "gibilandia", "ep05", "vozes", "dona_pergunta_tts"))
os.makedirs(SAIDA, exist_ok=True)
TEXTO = [t for n, q, t, d in F5.FALAS if n == 31][0]
DIRECAO = ("Fale como uma senhora brasileira fofoqueira, em voz normal e bem audível (NÃO sussurre), animada, ligeira e cheia de malícia, "
           "como quem mal pode esperar para contar a fofoca, em português do Brasil, olhando para a câmera e convidando o público a comentar. "
           "Diga a fala de uma vez só, sem parar no meio dela:")
def gerar(texto, direcao, voz="Gacrux"):
    url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-preview-tts:generateContent"
    corpo = {"contents": [{"parts": [{"text": f"{direcao}\n{texto}"}]}],
             "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voz}}}}}
    chave = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
    req = urllib.request.Request(url, data=json.dumps(corpo).encode(), method="POST", headers={"Content-Type": "application/json", "x-goog-api-key": chave})
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            resp = json.load(r)
    except urllib.error.HTTPError as e:
        return None, f"erro {e.code}: {e.read().decode()[:200]}"
    try:
        return base64.b64decode(resp["candidates"][0]["content"]["parts"][0]["inlineData"]["data"]), ""
    except (KeyError, IndexError):
        return None, "sem áudio"


bruto = os.path.join(SAIDA, "_bruto.wav")
if not os.path.exists(bruto):
    pcm, erro = gerar(TEXTO, DIRECAO)
    if pcm is None:
        raise SystemExit("FALHOU: " + erro)
    with wave.open(bruto, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm)
x = R.pontas(R.le(bruto))
cru = os.path.join(SAIDA, "_s31.wav")
R.grava_wav(cru, x, SR)
subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", cru, "-af", f"atempo={RITMO}", "-ar", str(SR), "-ac", "1", os.path.join(SAIDA, "f31.wav")], check=True)
subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", os.path.join(SAIDA, "f31.wav"), "-b:a", "128k", os.path.join(SAIDA, "dona_pergunta_tts.mp3")], check=True)
print("duração crua %.1f s" % (len(x) / SR))


async def confere():
    client = genai.Client(http_options=types.HttpOptions(api_version="v1beta"))
    ouvido = await R.transcreve(client, cru)
    print(R.confere_texto(TEXTO, ouvido), "|", ouvido)

asyncio.run(confere())
