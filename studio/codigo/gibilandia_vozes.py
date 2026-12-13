"""Vozes do Gemini (Google) para a Gibilândia City, uma fala por pedido.

Gera arquivos .wav (24 kHz, mono) em studio/gibilandia/ep01/vozes/.
A chave vem da variável GEMINI_API_KEY (no computador da dona). Na nuvem, o proxy
coloca a chave salva nos segredos do ambiente, então qualquer valor serve.

Atenção: a cota grátis do Gemini TTS é de ~10 pedidos por dia por modelo.
Uso: python3 gibilandia_vozes.py            (gera só as falas que ainda não existem)
     python3 gibilandia_vozes.py --refazer leo
"""
import base64
import json
import os
import sys
import time
import urllib.error
import urllib.request
import wave

AQUI = os.path.dirname(os.path.abspath(__file__))
SAIDA = os.path.join(AQUI, "..", "gibilandia", "ep01", "vozes")
MODELO = "gemini-2.5-flash-preview-tts"

# Vozes do elenco (vozes prontas do Gemini)
VOZES = {
    "dona": "Gacrux",   # voz madura: senhora fofoqueira da janela, falando normal e animada (nunca sussurrando)
    "leo": "Puck",      # animado
    "bia": "Leda",      # jovem, irônica
}

# Falas do começo do ep. 1 (nome do arquivo, personagem, direção, texto)
FALAS = [
    ("01-dona", "dona", "Fale como uma senhora brasileira fofoqueira, em voz normal e bem audível (NÃO sussurre), animada, ligeira e cheia de malícia, como quem mal pode esperar para contar a fofoca, em português do Brasil:",
     "Você não sabe o que aconteceu ontem na Rua das Flores..."),
    ("02-leo", "leo", "Fale como um rapaz brasileiro empolgado e encantado, em português do Brasil:",
     "Olha essa luz, Bia! Olha essa rua! Vou fotografar tudo!"),
    ("03-bia", "bia", "Fale como uma moça brasileira irônica e cansada, seca e engraçada, em português do Brasil:",
     "Você vai é carregar caixa. Foram quarenta e sete caixas. Eu contei."),
]


def gerar(nome, voz, direcao, texto):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODELO}:generateContent"
    corpo = {
        "contents": [{"parts": [{"text": f"{direcao}\n{texto}"}]}],
        "generationConfig": {
            "responseModalities": ["AUDIO"],
            "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voz}}},
        },
    }
    cab = {"Content-Type": "application/json"}
    if os.environ.get("GEMINI_API_KEY"):  # no computador; na nuvem o proxy coloca a chave
        cab["x-goog-api-key"] = os.environ["GEMINI_API_KEY"]
    req = urllib.request.Request(url, data=json.dumps(corpo).encode(), method="POST", headers=cab)
    for tentativa in range(3):  # às vezes volta sem áudio: tenta de novo
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                resp = json.load(r)
        except urllib.error.HTTPError as e:
            raise SystemExit(f"{nome}: erro {e.code}: {e.read().decode()[:300]}")
        try:
            dados = resp["candidates"][0]["content"]["parts"][0]["inlineData"]["data"]
        except (KeyError, IndexError):
            time.sleep(2)
            continue
        pcm = base64.b64decode(dados)
        with wave.open(os.path.join(SAIDA, nome + ".wav"), "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(24000)
            w.writeframes(pcm)
        print("ok", nome, f"{len(pcm) / 48000:.1f} s")
        return
    raise SystemExit(f"{nome}: o Gemini respondeu sem áudio")


def main():
    os.makedirs(SAIDA, exist_ok=True)
    refazer = sys.argv[sys.argv.index("--refazer") + 1:] if "--refazer" in sys.argv else []
    for nome, quem, direcao, texto in FALAS:
        if os.path.exists(os.path.join(SAIDA, nome + ".wav")) and quem not in refazer:
            print("já existe", nome)
            continue
        gerar(nome, VOZES[quem], direcao, texto)


if __name__ == "__main__":
    main()
