"""Vozes do Ep. 4 pelos modelos Gemini LIVE (sem limite por dia), para rodar NO COMPUTADOR da dona.

A nuvem não abre a conexão do Live, por isso este script roda no PC. Ele grava cada fala dos
personagens pedidos direto em studio/gibilandia/ep04/vozes/falas/fNN.wav (mesmo nome que o episódio usa)
e faz uma prévia em studio/gibilandia/ep04/previa-vozes-live.mp3 (se o ffmpeg existir no PC).

Precisa: pip install google-genai numpy   e a chave em GEMINI_API_KEY (ou GOOGLE_API_KEY).

Uso (na pasta studio/codigo):
    python gibilandia_ep04_vozes_live.py todos          (o episódio inteiro)
    python gibilandia_ep04_vozes_live.py priscila enzo  (só esses)
    python gibilandia_ep04_vozes_live.py richard --modelo gemini-3.8-live
"""
import asyncio
import os
import shutil
import subprocess
import sys
import wave

import numpy as np
from google import genai
from google.genai import types

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gibilandia_ep04_vozes as ev  # noqa: E402  (aponta as falas e vozes para o Ep. 4)

vz = ev.vz
MODELO = "gemini-3.8-live"
SR = 24000

INSTRUCAO = (
    "Você é dublador de um desenho animado brasileiro. Fale SOMENTE a fala que o usuário mandar, "
    "palavra por palavra, em português do Brasil, com sotaque brasileiro, na interpretação pedida. "
    "Não diga mais nada: sem cumprimentar, sem comentar, sem repetir."
)


async def uma(client, modelo, voz, jeito, texto):
    config = types.LiveConnectConfig(
        response_modalities=["AUDIO"],
        speech_config=types.SpeechConfig(
            voice_config=types.VoiceConfig(prebuilt_voice_config=types.PrebuiltVoiceConfig(voice_name=voz))),
        system_instruction=types.Content(parts=[types.Part(text=INSTRUCAO)]),
    )
    pcm = bytearray()
    async with client.aio.live.connect(model=modelo, config=config) as sessao:
        pedido = f"Interpretação: {jeito}\nFala: {texto}"
        await sessao.send_client_content(
            turns=types.Content(role="user", parts=[types.Part(text=pedido)]), turn_complete=True)
        async for msg in sessao.receive():
            if msg.data:
                pcm.extend(msg.data)
            if msg.server_content and msg.server_content.turn_complete:
                break
    return np.frombuffer(bytes(pcm), np.int16).astype(np.float32) / 32768


def salva(n, x):
    x = x / max(1e-6, np.abs(x).max()) * 0.9
    on = np.where(np.abs(x) > 0.02)[0]
    y = x[max(0, on[0] - int(0.05 * SR)):on[-1] + int(0.12 * SR)] if len(on) else x
    cam = os.path.join(vz.FALAS_DIR, f"f{n:02d}.wav")
    with wave.open(cam, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes())
    return cam, len(y) / SR


async def main():
    modelo = sys.argv[sys.argv.index("--modelo") + 1] if "--modelo" in sys.argv else MODELO
    quem_pedido = [a for a in sys.argv[1:] if not a.startswith("--") and a != modelo]
    if not quem_pedido:
        raise SystemExit("diga quem: ex.  python gibilandia_ep04_vozes_live.py todos")
    if "todos" in quem_pedido:
        quem_pedido = sorted({f[2] for f in ev.falas()})
    os.makedirs(vz.FALAS_DIR, exist_ok=True)
    client = genai.Client(http_options=types.HttpOptions(api_version="v1beta"))
    feitos = []
    for f in ev.falas():
        n, _, quem, tela, fala = f
        if quem not in quem_pedido:
            continue
        for tentativa in range(3):
            try:
                x = await uma(client, modelo, vz.VOZ[quem], vz.JEITO.get(quem, ""), fala)
                if len(x) > SR * 0.3:
                    break
            except Exception as e:  # noqa: BLE001
                print(f"  f{n:02d}: tentando de novo ({e})")
                await asyncio.sleep(3)
        else:
            raise SystemExit(f"f{n:02d} ({quem}): o Live não mandou áudio")
        cam, dur = salva(n, x)
        feitos.append(cam)
        print(f"ok f{n:02d} {quem:8s} {dur:4.1f} s  {tela[:60]}")
    if feitos and shutil.which("ffmpeg"):
        saida = os.path.join(ev.EP, "previa-vozes-live.mp3")
        lista = os.path.join(ev.EP, "_lista.txt")
        with open(lista, "w", encoding="utf-8") as fl:
            for cam in feitos:
                fl.write(f"file '{os.path.abspath(cam)}'\n")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lista,
                        "-af", "apad=pad_dur=0.6", "-b:a", "128k", saida], check=False)
        os.remove(lista)
        print("prévia:", saida)
    print(f"pronto: {len(feitos)} falas gravadas pelo {modelo}")


if __name__ == "__main__":
    asyncio.run(main())
