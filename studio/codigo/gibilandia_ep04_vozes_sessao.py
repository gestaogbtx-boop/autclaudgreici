"""Ep. 4: grava as falas de cada voz numa SÓ sessão do Live, em ordem, para o tom não mudar de fala em fala.

Regra da dona (15/12/2026): personagem com muitas falas grava o episódio inteiro só com as falas dela;
personagens com poucas falas e a MESMA voz/modelo (Bia, Mari e Leila: S9 Leda) gravam juntas na mesma sessão.
Voz e modelo diferentes não cabem numa sessão (a voz é fixada ao abrir). Quem tem uma ou duas falas
continua com o corte da amostra aprovada.

  python gibilandia_ep04_vozes_sessao.py dona richard leo tito leda
Saída: ep04/vozes/aprovadas/sessao/bruto/fNN.wav (como o modelo falou) e sessao/falas/fNN.wav (velocidade e tom aprovados).
"""
import asyncio
import json
import os
import sys

import numpy as np
from google import genai
from google.genai import types

import gibilandia_ep04_vozes_aprovadas as g

lv, ev = g.lv, g.ev
EXTRA = os.environ.get("JEITO_EXTRA", "")  # acréscimo à interpretação, pedido da dona
SUF = sys.argv[sys.argv.index("--saida") + 1] if "--saida" in sys.argv else ""
SES = os.path.join(g.BASE, "sessao" + SUF)
MEDO = ". Nesta fala: espantada e apavorada, de olhos arregalados, com um engasgo de susto, mas bem audível (NÃO sussurre)"
TOSSE = ". Nesta fala: começa com uma tossida engasgada e uma risadinha nervosa, sem graça, disfarçando, e só depois diz o resto, devagar e pomposo"
TEXTO_NOVO = {44: ("Ai, meu Deus! Ela me viu!", MEDO),  # pedido da dona em 15/12/2026
              27: ("De um lugar muito longe, a senhora não conhece. Olhem os carros na garagem!", TOSSE)}
BR, FA = os.path.join(SES, "bruto"), os.path.join(SES, "falas")
GRUPOS = {"dona": ["dona"], "richard": ["richard"], "leo": ["leo"], "tito": ["tito"], "leda": ["bia", "mari", "leila"]}


async def sessao(client, quem_do_grupo, F, refs, conf):
    modelo, voz = g.VOZES[quem_do_grupo[0]][:2]
    meus = [n for n, f in sorted(F.items()) if f[2] in quem_do_grupo]
    config = types.LiveConnectConfig(
        response_modalities=["AUDIO"],
        speech_config=types.SpeechConfig(
            voice_config=types.VoiceConfig(prebuilt_voice_config=types.PrebuiltVoiceConfig(voice_name=voz))),
        system_instruction=types.Content(parts=[types.Part(text=lv.INSTRUCAO)]))
    async with client.aio.live.connect(model=modelo, config=config) as s:
        async def uma(jeito, texto):
            await s.send_client_content(turns=types.Content(role="user", parts=[types.Part(
                text=f"Interpretação: {jeito}\nFala: {texto}")]), turn_complete=True)
            pcm = bytearray()
            async for m in s.receive():
                if m.data:
                    pcm.extend(m.data)
                if m.server_content and m.server_content.turn_complete:
                    break
            return np.frombuffer(bytes(pcm), np.int16).astype(np.float32) / 32768
        for n in meus:
            quem, fala_ev = F[n][2], F[n][4]
            jeito, fala = g.pedido_de(quem, fala_ev)
            jeito += EXTRA
            if n in TEXTO_NOVO and SUF:
                fala, jeito = TEXTO_NOVO[n][0], jeito + TEXTO_NOVO[n][1]
            melhor, vistos = None, []
            for tent in range(4):
                x = await asyncio.wait_for(uma(jeito, fala), 120)
                if len(x) < 6000 or any(np.array_equal(x, v) for v in vistos):
                    continue
                vistos.append(x)
                g.grava_wav(os.path.join(BR, f"_t{n}.wav"), g.pontas(x), 24000)
                y = g.aprovado(quem, os.path.join(BR, f"_t{n}.wav"))
                nota, info = g.confere(quem, fala, y, refs[quem])
                clique = float(np.abs(np.diff(y / max(1e-6, np.abs(y).max()))).max())
                if clique > 0.5:
                    nota += 10
                    info["avisos"].append("estalo")
                if melhor is None or nota < melhor[0]:
                    melhor = (nota, x, y, info)
                if not info["avisos"]:
                    break
            if melhor is None:
                print(f"f{n:02d} {quem}: sem áudio", flush=True)
                continue
            g.grava_wav(os.path.join(BR, f"f{n:02d}.wav"), g.pontas(melhor[1]), 24000)
            g.grava_wav(os.path.join(FA, f"f{n:02d}.wav"), 0.85 * melhor[2] / np.abs(melhor[2]).max(), ev.SR)
            conf[n] = melhor[3]
            print(f"f{n:02d} {quem}: {melhor[3]}", flush=True)


async def main():
    os.makedirs(BR, exist_ok=True)
    os.makedirs(FA, exist_ok=True)
    F = g.lista()
    refs = {q: g.altura(g.le(os.path.join(g.EP, v[6]))) for q, v in g.VOZES.items()}
    client = genai.Client(http_options=types.HttpOptions(api_version="v1beta"))
    conf = {}
    for nome in [a for a in sys.argv[1:] if a in GRUPOS]:
        print("== sessão", nome, flush=True)
        await sessao(client, GRUPOS[nome], F, refs, conf)
    json.dump(conf, open(os.path.join(SES, "conferencia_" + "_".join(a for a in sys.argv[1:] if a in GRUPOS) + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


asyncio.run(main())
