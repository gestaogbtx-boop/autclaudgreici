"""Ep. 5: todas as falas da Dona Gibi num pedido SÓ ao Gemini TTS (Gacrux), padrão final aprovado no Ep. 4:
recorta pelas pausas mais longas e acelera 1,43x com atempo (não muda o timbre). Um pedido = uma unidade da cota.
A dona autorizou em 16/12/2026 ("pode gravar o áudio"). Não regrava se o _bruto.wav já existir.

  python gibilandia_ep05_dona_tts_unico.py [nome_da_pasta]
Saída: ../gibilandia/ep05/vozes/<nome>/_bruto.wav, _sNN.wav (recorte cru), fNN.wav (1,43x) e <nome>.mp3 (prévia).
"""
import asyncio
import base64
import json
import os
import subprocess
import sys
import urllib.error
import urllib.request
import wave

import numpy as np
from google import genai
from google.genai import types

import gibilandia_ep04_dona_richard as R  # só funções (le, pontas, grava_wav, transcreve, confere_texto)
import gibilandia_ep05_falas as F5

RITMO = 1.43
SR = 24000
nome = sys.argv[1] if len(sys.argv) > 1 else "dona_tts_unico"
SAIDA = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "gibilandia", "ep05", "vozes", nome))
os.makedirs(SAIDA, exist_ok=True)
DONA = F5.de("dona")
DIRECAO = ("Fale como uma senhora brasileira fofoqueira, em voz normal e bem audível (NÃO sussurre), animada, ligeira e cheia de malícia, "
           "como quem mal pode esperar para contar a fofoca, em português do Brasil. São %d falas separadas, uma em cada parágrafo: "
           "mantenha exatamente a mesma voz e a mesma energia em todas, diga cada fala de uma vez só, sem parar no meio dela, "
           "e faça uma pausa longa, de dois segundos em silêncio, entre uma fala e a outra. "
           "Na fala 'É agora...' e na fala 'Ela falou com a gente?' fale mais baixo, de tensão e de medo, mas bem audível. "
           # 16/12/2026: a dona ouviu "samanbarra" na 1ª gravação
           "Atenção à pronúncia: 'samambaia' é a planta e se diz sa-mam-BAI-a, terminando em 'baia', nunca 'barra'; 'adubo' se diz a-DU-bo:" % len(DONA))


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
    pcm, erro = gerar("\n\n".join(t for _, t, _ in DONA), DIRECAO)
    if pcm is None:
        raise SystemExit("FALHOU: " + erro)
    with wave.open(bruto, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm)
x = R.le(bruto)
env = np.convolve(np.abs(x), np.ones(480) / 480, "same") > 0.012 * np.abs(x).max()
pausas, i = [], 0
while i < len(env):
    if not env[i]:
        j = i
        while j < len(env) and not env[j]:
            j += 1
        if i > 0 and j < len(env):
            pausas.append((j - i, i, j))
        i = j
    else:
        i += 1
maiores = sorted(pausas, reverse=True)
cortes = sorted(maiores[:len(DONA) - 1], key=lambda p: p[1])
print("duração %.1f s; pausas usadas (s):" % (len(x) / SR), [round(p[0] / SR, 2) for p in cortes],
      "| maior pausa que sobrou: %.2f" % (maiores[len(DONA) - 1][0] / SR if len(maiores) >= len(DONA) else 0), flush=True)
lim = [0] + [(a + b) // 2 for _, a, b in cortes] + [len(x)]
feitas = []
for k, (n, t, _) in enumerate(DONA):
    seg = R.pontas(x[lim[k]:lim[k + 1]])
    cru = os.path.join(SAIDA, f"_s{n:02d}.wav")
    R.grava_wav(cru, seg, SR)
    fin = os.path.join(SAIDA, f"f{n:02d}.wav")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", cru, "-af", f"atempo={RITMO}", "-ar", str(SR), "-ac", "1", fin], check=True)
    feitas.append(fin)
sil = os.path.join(SAIDA, "_sil.wav")
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "lavfi", "-i", f"anullsrc=r={SR}:cl=mono", "-t", "0.7", sil], check=True)
open(os.path.join(SAIDA, "_lista.txt"), "w").write("".join(f"file '{os.path.basename(f)}'\nfile '_sil.wav'\n" for f in feitas))
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", os.path.join(SAIDA, "_lista.txt"), "-b:a", "128k", os.path.join(SAIDA, nome + ".mp3")], check=True)


async def confere():
    client = genai.Client(http_options=types.HttpOptions(api_version="v1beta"))
    ruins = 0
    for n, t, _ in DONA:
        ouvido = await R.transcreve(client, os.path.join(SAIDA, f"_s{n:02d}.wav"))
        ok, razao = R.confere_texto(t, ouvido)
        ruins += not ok
        print(f"f{n:02d} {'ok ' if ok else 'ERR'} {razao} | {ouvido}", flush=True)
    print("conferência: %d de %d falas batem com o roteiro" % (len(DONA) - ruins, len(DONA)), flush=True)

asyncio.run(confere())
