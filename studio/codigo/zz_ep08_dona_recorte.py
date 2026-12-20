"""Ep. 8: recorta de novo o _bruto.wav da Dona (sem pedir outro TTS). O recorte automático partiu a fala 225 numa pausa curta
e o TTS não disse a fala 263 ("Se inscreve..."); essa vem do Ep. 7 (mesmo texto, dona_ep07_inscreve/f137.wav)."""
import asyncio, os, shutil, subprocess
import numpy as np
from google import genai
from google.genai import types
import gibilandia_ep04_dona_richard as R
import gibilandia_ep08_falas as F8

SR = 24000
P = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "gibilandia", "ep08", "vozes", "dona_ep08"))
DONA = [f for f in F8.de("dona") if f[0] != 263]
x = R.le(os.path.join(P, "_bruto.wav"))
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
cortes = sorted(sorted(pausas, reverse=True)[:len(DONA) - 1], key=lambda p: p[1])
lim = [0] + [(a + b) // 2 for _, a, b in cortes] + [len(x)]
for k, (n, t, _) in enumerate(DONA):
    cru = os.path.join(P, f"_s{n:03d}.wav")
    R.grava_wav(cru, R.pontas(x[lim[k]:lim[k + 1]]), SR)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", cru, "-af", "atempo=1.43", "-ar", str(SR), "-ac", "1", os.path.join(P, f"f{n:02d}.wav")], check=True)
shutil.copy(os.path.join(P, "..", "..", "..", "ep06", "vozes", "dona_ep07_inscreve", "f137.wav"), os.path.join(P, "f263.wav"))


async def confere():
    c = genai.Client(http_options=types.HttpOptions(api_version="v1beta"))
    for n, t, _ in DONA:
        o = await R.transcreve(c, os.path.join(P, f"_s{n:03d}.wav"))
        ok, r = R.confere_texto(t, o)
        print(f"f{n} {'ok ' if ok else 'ERR'} {r} | {o}", flush=True)
asyncio.run(confere())
