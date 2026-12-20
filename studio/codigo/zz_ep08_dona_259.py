"""Ep. 8: a fala 259 nova da Dona ("O senhor, como sempre, arrasando nos passeios, seu Orlando. Mas eu quero a minha casa."), dona 19/12/2026, num pedido só. Antes era: o encerramento da Dona (falas 262 e 263) num pedido só ao Gemini TTS, com a mesma direção do pedido único do Ep. 8.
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
P = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "gibilandia", "ep08", "vozes", "dona_ep08_259"))
os.makedirs(P, exist_ok=True)
import gibilandia_ep08_falas as F8
FALAS = [f for f in F8.de("dona") if f[0] == 259]
DIRECAO = ("Fale como uma senhora brasileira fofoqueira, em voz normal e bem audível (NÃO sussurre), animada, ligeira e cheia de malícia, "
           "como quem mal pode esperar para contar a fofoca, em português do Brasil. São 2 falas separadas, uma em cada parágrafo: "
           "mantenha exatamente a mesma voz e a mesma energia nas duas, diga cada fala de uma vez só, sem parar no meio dela, "
           "e faça uma pausa longa, de dois segundos em silêncio, entre uma fala e a outra. Atenção à pronúncia: 'Valdemar' se diz val-de-MAR:")
# 2ª vez: nas duas tentativas o TTS pulou o "Se inscreve..." quando vinha em parágrafo separado; agora vai tudo num parágrafo só
DIRECAO2 = ("Fale como uma senhora brasileira fofoqueira, em voz normal e bem audível (NÃO sussurre), animada, ligeira e cheia de malícia, "
            "em português do Brasil. Leia o texto inteiro, sem pular nenhuma frase, "
            "cansada e feliz, carinhosa com o Seu Orlando, e no fim suspirando, sincera:")
bruto = os.path.join(P, "_bruto2.wav")
if not os.path.exists(bruto):
    pcm, erro = gerar(" ".join(t for _, t, _ in FALAS), DIRECAO2)
    if pcm is None:
        raise SystemExit("FALHOU: " + erro)
    with wave.open(bruto, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm)
x = R.pontas(R.le(bruto))
cru = os.path.join(P, "_s259.wav"); R.grava_wav(cru, x, SR)
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", cru, "-af", "atempo=1.43", "-ar", str(SR), "-ac", "1", os.path.join(P, "f259.wav")], check=True)
print("pronto %.1f s" % (len(x) / SR / 1.43))
