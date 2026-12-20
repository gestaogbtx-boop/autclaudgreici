"""Ep. 4: só a fala 27 do Richard com o texto novo, numa sessão aquecida com as falas anteriores dele (pedido da dona, 15/12/2026).
Mantém o resto da 1ª sessão (a que ela escolheu a 5,4). Confere também as falas 17 e 31 dessa sessão, que voltaram sem transcrição."""
import asyncio
import os

import numpy as np
from google import genai
from google.genai import types

import gibilandia_ep04_dona_richard as R

A = r"C:\automation-claude\autclaudgreici\studio\gibilandia\ep04\vozes\aprovadas\sessao\falas"
SAIDA = os.path.join(R.SAIDA, "richard_f27")
TEXTOS = {n: pedido for n, _, pedido, _ in R.RICHARD}


async def main():
    os.makedirs(SAIDA, exist_ok=True)
    client = genai.Client(http_options=types.HttpOptions(api_version="v1beta"))
    for n in (17, 31):
        o = await R.transcreve(client, rf"{A}\f{n:02d}.wav")
        print(f"1ª sessão f{n}: {o or '(transcrição vazia de novo)'}", flush=True)
    config = types.LiveConnectConfig(
        response_modalities=["AUDIO"],
        speech_config=types.SpeechConfig(voice_config=types.VoiceConfig(prebuilt_voice_config=types.PrebuiltVoiceConfig(voice_name="Charon"))),
        system_instruction=types.Content(parts=[types.Part(text=R.INSTRUCAO)]))
    esperado = "De um lugar muito longe, a senhora não conhece. Olhem os carros na garagem!"
    jeito27 = R.RICHARD_BASE + ". Nesta fala: começa com uma tossida engasgada e uma risadinha nervosa, sem graça, disfarçando, e só depois diz a fala"
    async with client.aio.live.connect(model=R.S9, config=config) as s:
        async def uma(jeito, texto):
            await s.send_client_content(turns=types.Content(role="user", parts=[types.Part(text=f"Interpretação: {jeito}\nFala: {texto}")]), turn_complete=True)
            pcm = bytearray()
            async for m in s.receive():
                if m.data:
                    pcm.extend(m.data)
                if m.server_content and m.server_content.turn_complete:
                    break
            return np.frombuffer(bytes(pcm), np.int16).astype(np.float32) / 32768
        for n in (5, 10, 12, 17, 24):  # aquecimento, descartado
            await uma(R.RICHARD_BASE, TEXTOS[n])
        k = 0
        for tent in range(8):
            x = await asyncio.wait_for(uma(jeito27, esperado + " " * tent), 150)
            if len(x) < 6000:
                continue
            bruto = os.path.join(SAIDA, "_b.wav")
            R.grava_wav(bruto, R.pontas(x), 24000)
            r = 5.4 / (sum(c in R.VOGAIS for c in esperado.lower()) / (len(x) / 24000))
            y = R.le(bruto, R.tempo(max(r, 0.5)))
            y = 0.85 * y / np.abs(y).max()
            cam = os.path.join(SAIDA, f"f27_tentativa{tent + 1}.wav")
            R.grava_wav(cam, y, 24000)
            ouvido = await R.transcreve(client, cam)
            ok, razao = R.confere_texto(esperado, ouvido)
            print(f"f27 tentativa {tent + 1}: {'OK' if ok else 'CONFERIR'} ({razao}) {ouvido}", flush=True)
            if ok:
                k += 1
                os.replace(cam, os.path.join(SAIDA, f"f27_opcao{k}.wav"))
                if k >= 3:
                    break
    print("pronto: f27", flush=True)

asyncio.run(main())
