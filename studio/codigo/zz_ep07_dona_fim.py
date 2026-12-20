"""Ep. 7: a fala nova da Dona Gibi no encerramento, num pedido SÓ ao Gemini TTS (Gacrux), padrão final: 1,43x com atempo.
Autorizado pela dona em 18/12/2026 ("sim a da gibi pode gerar"). Não regrava se o _bruto.wav já existir."""
import base64, json, os, subprocess, urllib.error, urllib.request, wave
import numpy as np
import gibilandia_ep04_dona_richard as R

SR = 24000
SAIDA = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "gibilandia", "ep06", "vozes", "dona_ep07_fim"))
os.makedirs(SAIDA, exist_ok=True)
TEXTO = "Aonde será que ele vai todo sábado à noite? Um dia eu descubro!"
DIRECAO = ("Fale como uma senhora brasileira fofoqueira, em voz normal e bem audível (NÃO sussurre), curiosa e cheia de malícia, "
           "desconfiada na pergunta e determinada no final, como quem promete descobrir o segredo, em português do Brasil. "
           "Diga a fala de uma vez só, sem parar no meio:")
bruto = os.path.join(SAIDA, "_bruto.wav")
if not os.path.exists(bruto):
    url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-preview-tts:generateContent"
    corpo = {"contents": [{"parts": [{"text": f"{DIRECAO}\n{TEXTO}"}]}],
             "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": "Gacrux"}}}}}
    chave = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
    req = urllib.request.Request(url, data=json.dumps(corpo).encode(), method="POST", headers={"Content-Type": "application/json", "x-goog-api-key": chave})
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            pcm = base64.b64decode(json.load(r)["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
    except urllib.error.HTTPError as e:
        raise SystemExit(f"FALHOU: erro {e.code}: {e.read().decode()[:200]}")
    with wave.open(bruto, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm)
x = R.pontas(R.le(bruto))
tmp = os.path.join(SAIDA, "_s136.wav"); R.grava_wav(tmp, x, SR)
fin = os.path.join(SAIDA, "f136.wav")
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", tmp, "-af", "atempo=1.43", "-ar", "24000", "-ac", "1", fin], check=True)
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", fin, "-b:a", "128k", os.path.join(SAIDA, "dona_ep07_fim.mp3")], check=True)
print("pronto %.1f s" % (len(x) / SR / 1.43))
