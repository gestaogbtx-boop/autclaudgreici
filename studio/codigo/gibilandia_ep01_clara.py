"""Regrava as falas da Dra. Clara (ep. 1) do jeito aprovado no ASMR da dentista (voz_asmr.py):
voz Aoede, modelo gemini-2.5-flash-preview-tts, uma fala por pedido, sussurrando.

Uso: python3 gibilandia_ep01_clara.py [45 47]   -> vozes/falas/f45.wav e f47.wav (44,1 kHz, mono)
Na nuvem o proxy coloca a chave; no computador, GEMINI_API_KEY.
"""
import base64, json, os, subprocess, time, urllib.error, urllib.request, wave

AQUI = os.path.dirname(os.path.abspath(__file__))
FALAS = os.path.join(AQUI, "..", "gibilandia", "ep01", "vozes", "falas")
MODELO = "gemini-2.5-flash-preview-tts"
ESTILO = "Sussurre em português do Brasil, bem baixinho e devagar, calma e carinhosa: "
# O modelo engolia o "Bem de leve." no fim da f47 (duas vezes): ele é gravado à parte e colado
# depois de uma pausa de 0,4 s. Lista = pedaços de uma fala só.
CLARA = {45: ["Olá, vizinhos novos... sejam bem-vindos..."],
         47: ["Se precisarem de dentista... é só bater.", "Bem de leve..."]}
PAUSA = 0.4
# Quem fala cada uma (a Bia sussurra de volta, sem querer, com a voz dela) e o jeito
VOZ = {45: "Aoede", 47: "Aoede", 46: "Leda"}
JEITO = {46: "Sussurre em português do Brasil, imitando sem querer a vizinha que sussurra, meio sem graça: "}
CLARA[46] = ["Olá..."]


def falar(texto, voz="Aoede", estilo=ESTILO):
    corpo = {"contents": [{"parts": [{"text": estilo + texto}]}],
             "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {
                 "voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voz}}}}}
    cab = {"Content-Type": "application/json"}
    if os.environ.get("GEMINI_API_KEY"):
        cab["x-goog-api-key"] = os.environ["GEMINI_API_KEY"]
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODELO}:generateContent"
    for _ in range(6):  # às vezes o Gemini devolve vazio: repete
        req = urllib.request.Request(url, data=json.dumps(corpo).encode(), method="POST", headers=cab)
        try:
            with urllib.request.urlopen(req, timeout=300) as r:
                resp = json.load(r)
            return base64.b64decode(resp["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
        except urllib.error.HTTPError as e:
            raise SystemExit(f"erro {e.code}: {e.read().decode()[:200]}")
        except (KeyError, IndexError):
            time.sleep(3)
    raise SystemExit("o Gemini não devolveu áudio para: " + texto)


def main():
    import sys
    so = [int(a) for a in sys.argv[1:]] or list(CLARA)
    for n, texto in CLARA.items():
        if n not in so:
            continue
        pcm = b"".join(falar(t, VOZ[n], JEITO.get(n, ESTILO)) + (b"\0\0" * int(24000 * PAUSA) if i < len(texto) - 1 else b"")
                       for i, t in enumerate(texto))
        tmp = os.path.join(FALAS, f"f{n:02d}.tmp.wav")
        with wave.open(tmp, "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(pcm)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af",
                        "silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
                        "silenceremove=start_periods=1:start_threshold=-45dB,areverse",
                        "-ar", "44100", "-ac", "1", os.path.join(FALAS, f"f{n:02d}.wav")], check=True)
        os.remove(tmp)
        print(f"f{n}: {len(pcm) / 48000:.1f} s  {' '.join(texto)}", flush=True)


if __name__ == "__main__":
    main()
