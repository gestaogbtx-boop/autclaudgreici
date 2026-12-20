"""Ep. 4: Dona Gibi no modelo dos episódios 1 a 3 e do trailer (Gemini TTS, Gacrux), uma fala por pedido, 1,3x.
Teste pedido em 15/12/2026: a dona mandou o trailer como referência da voz. Cota: ~10 pedidos por dia (a Dona tem 10 falas)."""
import base64, json, os, subprocess, sys, time, urllib.error, urllib.request, wave

import gibilandia_ep04_dona_richard as R

SAIDA = os.path.join(R.SAIDA, "dona_tts")
BASE = ("Fale como uma senhora brasileira fofoqueira, em voz normal e bem audível (NÃO sussurre), animada, ligeira e cheia de malícia, "
        "como quem mal pode esperar para contar a fofoca{extra}, em português do Brasil:")


def gerar(texto, direcao, voz="Gacrux"):
    url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-preview-tts:generateContent"
    corpo = {"contents": [{"parts": [{"text": f"{direcao}\n{texto}"}]}],
             "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voz}}}}}
    chave = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
    req = urllib.request.Request(url, data=json.dumps(corpo).encode(), method="POST", headers={"Content-Type": "application/json", "x-goog-api-key": chave})
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            resp = json.load(r)
    except urllib.error.HTTPError as e:
        return None, f"erro {e.code}: {e.read().decode()[:160]}"
    try:
        return base64.b64decode(resp["candidates"][0]["content"]["parts"][0]["inlineData"]["data"]), ""
    except (KeyError, IndexError):
        return None, "sem áudio"


def gerar_charon(texto, direcao):
    return gerar(texto, direcao, "Charon")


os.makedirs(SAIDA, exist_ok=True)
feitas = []
for n, texto, direcao in R.DONA:
    fin = os.path.join(SAIDA, f"f{n:02d}.wav")
    if os.path.exists(fin):
        feitas.append(fin); continue
    pcm, erro = gerar(texto, BASE.format(extra=(", " + direcao) if direcao else ""))
    if pcm is None:
        print(f"f{n:02d} FALHOU: {erro}", flush=True)
        if "429" in erro:
            break
        continue
    bruto = os.path.join(SAIDA, f"_b{n}.wav")
    with wave.open(bruto, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(pcm)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", bruto, "-af", "silenceremove=start_periods=1:start_threshold=-45dB,atempo=1.3", "-ar", "24000", "-ac", "1", fin], check=True)
    feitas.append(fin)
    print(f"f{n:02d} ok {len(pcm) / 48000:.1f} s", flush=True)
    time.sleep(3)
if feitas:
    lista = os.path.join(SAIDA, "_lista.txt")
    sil = os.path.join(SAIDA, "_sil.wav")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", "0.7", sil], check=True)
    open(lista, "w").write("".join(f"file '{os.path.basename(f)}'\nfile '_sil.wav'\n" for f in feitas))
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", lista, "-b:a", "128k", os.path.join(SAIDA, "dona_tts.mp3")], check=True)
print(f"pronto: {len(feitas)} de {len(R.DONA)} falas", flush=True)
