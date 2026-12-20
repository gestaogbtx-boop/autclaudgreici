"""Ep. 8: o encerramento da Dona (falas 262 e 263) num pedido só ao Gemini TTS, com a mesma direção do pedido único do Ep. 8.
A dona: "se inscreve e ativa é outra voz" (a do Ep. 7 não casou). As duas falas juntas, para o encerramento sair numa voz só."""
import os, subprocess, wave
import numpy as np
import gibilandia_ep04_dona_richard as R
import base64, json, urllib.error, urllib.request


def gerar(texto, direcao, voz="Gacrux"):
    url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-preview-tts:generateContent"
    corpo = {"contents": [{"parts": [{"text": f"{direcao}\n{texto}"}]}],
             "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voz}}}}}
    chave = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
    req = urllib.request.Request(url, data=json.dumps(corpo).encode(), method="POST", headers={"Content-Type": "application/json", "x-goog-api-key": chave})
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            return base64.b64decode(json.load(r)["candidates"][0]["content"]["parts"][0]["inlineData"]["data"]), ""
    except urllib.error.HTTPError as e:
        return None, f"erro {e.code}: {e.read().decode()[:200]}"


SR = 24000
P = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "gibilandia", "ep08", "vozes", "dona_ep08_fim"))
os.makedirs(P, exist_ok=True)
import gibilandia_ep08_falas as F8
FALAS = [f for f in F8.de("dona") if f[0] in (262, 263)]
DIRECAO = ("Fale como uma senhora brasileira fofoqueira, em voz normal e bem audível (NÃO sussurre), animada, ligeira e cheia de malícia, "
           "como quem mal pode esperar para contar a fofoca, em português do Brasil. São 2 falas separadas, uma em cada parágrafo: "
           "mantenha exatamente a mesma voz e a mesma energia nas duas, diga cada fala de uma vez só, sem parar no meio dela, "
           "e faça uma pausa longa, de dois segundos em silêncio, entre uma fala e a outra. Atenção à pronúncia: 'Valdemar' se diz val-de-MAR:")
# 2ª vez: nas duas tentativas o TTS pulou o "Se inscreve..." quando vinha em parágrafo separado; agora vai tudo num parágrafo só
DIRECAO2 = ("Fale como uma senhora brasileira fofoqueira, em voz normal e bem audível (NÃO sussurre), animada, ligeira e cheia de malícia, "
            "falando direto com quem está assistindo, em português do Brasil. Leia o texto inteiro, sem pular nenhuma frase, "
            "e faça uma pausa de um segundo antes de 'Se inscreve'. Atenção à pronúncia: 'Valdemar' se diz val-de-MAR:")
bruto = os.path.join(P, "_bruto2.wav")
if not os.path.exists(bruto):
    pcm, erro = gerar(" ".join(t for _, t, _ in FALAS), DIRECAO2)
    if pcm is None:
        raise SystemExit("FALHOU: " + erro)
    with wave.open(bruto, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm)
x = R.le(bruto)
env = np.convolve(np.abs(x), np.ones(480) / 480, "same") > 0.012 * np.abs(x).max()
best, i = (0, 0, 0), 0
while i < len(env):
    if not env[i]:
        j = i
        while j < len(env) and not env[j]:
            j += 1
        if i > 0 and j < len(env) and j - i > best[0]:
            best = (j - i, i, j)
        i = j
    else:
        i += 1
m = (best[1] + best[2]) // 2
for (n, t, _), seg in zip(FALAS, (x[:m], x[m:])):
    cru = os.path.join(P, f"_s{n}.wav"); R.grava_wav(cru, R.pontas(seg), SR)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", cru, "-af", "atempo=1.43", "-ar", str(SR), "-ac", "1", os.path.join(P, f"f{n}.wav")], check=True)
print("pausa usada %.2f s" % (best[0] / SR))
