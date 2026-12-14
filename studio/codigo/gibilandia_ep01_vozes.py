"""Vozes do episódio 1 inteiro, economizando a cota grátis do Gemini TTS (~10 pedidos por dia).

Cada lote é UM pedido com todas as falas de um personagem (ou de uma dupla, no modo de duas vozes),
com pausa longa entre as falas. Depois o áudio é recortado nas pausas, uma fala por arquivo.

Falas lidas do roteiro studio/gibilandia/ep01-o-caminhao-de-mudanca.md (linhas **NOME:** texto).
Saída: studio/gibilandia/ep01/vozes/lotes/<lote>.wav e studio/gibilandia/ep01/vozes/falas/fNN.wav
O miado do Pipoca é feito por código (não usa a cota).

Uso: python3 gibilandia_ep01_vozes.py            grava os lotes que faltam e recorta
     python3 gibilandia_ep01_vozes.py --listar   só mostra as falas
     python3 gibilandia_ep01_vozes.py --so-recortar
"""
import base64
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
import wave

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
ROTEIRO = os.path.join(AQUI, "..", "gibilandia", "ep01-o-caminhao-de-mudanca.md")
VOZES_DIR = os.path.join(AQUI, "..", "gibilandia", "ep01", "vozes")
LOTES = os.path.join(VOZES_DIR, "lotes")
FALAS_DIR = os.path.join(VOZES_DIR, "falas")
MODELOS = ["gemini-2.5-flash-preview-tts", "gemini-2.5-pro-preview-tts", "gemini-3.1-flash-tts-preview",
           "gemini-3.8-flash-tts", "gemini-3.8-flash-lite-tts"]  # cada modelo tem a sua cota

NOMES = {"DONA GIBI": "dona", "LÉO": "leo", "BIA": "bia", "SEU ORLANDO": "orlando", "MARI": "mari",
         "TITO": "tito", "DRA. CLARA": "clara", "PIPOCA": "pipoca", "LÉO E BIA": "leo"}

VOZ = {"dona": "Gacrux", "leo": "Puck", "bia": "Leda", "orlando": "Algenib", "mari": "Laomedeia",
       "tito": "Fenrir", "clara": "Aoede"}  # a mesma voz do ASMR da dentista (aprovada pela dona)

JEITO = {
    "dona": "uma senhora brasileira fofoqueira e simpática, voz normal e bem audível (NÃO sussurre), animada, teatral e cheia de malícia",
    "leo": "um rapaz brasileiro de 32 anos, fotógrafo, empolgado e meio ingênuo",
    "bia": "uma moça brasileira de 30 anos, prática, doce e com humor seco",
    "orlando": "um senhor brasileiro de 72 anos, voz grave, ranzinza e resmungão",
    "mari": "uma moça brasileira de 25 anos, ansiosa, falando rápido e aflita",
    "tito": "um entregador brasileiro malandro e engraçado, no ritmo de stand-up",
    "clara": "uma dentista brasileira que só fala sussurrando, calma e suave, mas um sussurro AUDÍVEL e claro, bem perto do microfone, com todas as palavras",
}

# Lotes: um pedido cada. Duplas usam o modo de duas vozes do Gemini.
GRUPOS = [("dona1", ["dona"]), ("dona2", ["dona"]), ("bia", ["bia"]), ("leo", ["leo"]),
          ("mari", ["mari"]), ("tito", ["tito"]), ("orlando", ["orlando"]), ("clara", ["clara"])]

# Como se fala (o texto da tela continua igual)
PRONUNCIA = [(r"\b47\b", "quarenta e sete"), (r"\b46\b", "Quarenta e seis"), (r"\b12\b", "doze"),
             ("ASMR", "ásmir")]


def falas():
    """Lista (n, cena, quem, texto_tela, texto_falado), na ordem do roteiro."""
    cena, out = 0, []
    for ln in open(ROTEIRO, encoding="utf-8"):
        m = re.match(r"\*\*CENA (\d+)", ln)
        if m:
            cena = int(m.group(1))
        m = re.match(r"\*\*([A-ZÁÉÍÓÚÂÊÔÃÕÇ .]+?)( \(fora de cena\))?:\*\* (.*)", ln.strip())
        if m:
            quem = NOMES[m.group(1)]
            tela = re.sub(r"\*\(.*?\)\*", "", m.group(3)).strip()
            fal = tela.replace('"', "")
            for a, b in PRONUNCIA:
                fal = re.sub(a, b, fal)
            out.append((len(out) + 1, cena, quem, tela, fal))
    return out


def lote_de(f, todas):
    """Em qual lote cai a fala f. A Dona é dividida em dois pedidos (metade das falas em cada)."""
    n, _, quem, _, _ = f
    if quem == "dona":
        dn = [x[0] for x in todas if x[2] == "dona"]
        return "dona1" if dn.index(n) < len(dn) // 2 else "dona2"
    for nome, membros in GRUPOS:
        if quem in membros and not nome.startswith("dona"):
            return nome
    return None  # pipoca


def pedido(nome, membros, lista, modelos=None):
    if len(membros) == 1:
        q = membros[0]
        txt = (f"Leia em voz alta TODO o texto a seguir, do começo ao fim, sem pular nenhuma linha, como {JEITO[q]}, "
               "em português do Brasil, em tom de desenho animado. Cada linha é uma fala separada: entre uma linha e a "
               "próxima, faça uma pausa longa, de dois segundos.\n\n" + "\n".join(f[4] for f in lista))
        voz = {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": VOZ[q]}}}
    else:
        rot = {q: q.capitalize() for q in membros}
        txt = ("Leia em voz alta TODO o diálogo a seguir, sem pular nenhuma linha, em português do Brasil, em tom de desenho "
               "animado. " + " ".join(f"{rot[q]} é {JEITO[q]}." for q in membros) +
               " Entre uma fala e a próxima, faça uma pausa longa, de dois segundos.\n\n" +
               "\n".join(f"{rot[f[2]]}: {f[4]}" for f in lista))
        voz = {"multiSpeakerVoiceConfig": {"speakerVoiceConfigs": [
            {"speaker": rot[q], "voiceConfig": {"prebuiltVoiceConfig": {"voiceName": VOZ[q]}}} for q in membros]}}
    corpo = {"contents": [{"parts": [{"text": txt}]}],
             "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": voz}}
    cab = {"Content-Type": "application/json"}
    if os.environ.get("GEMINI_API_KEY"):  # no computador; na nuvem o proxy coloca a chave
        cab["x-goog-api-key"] = os.environ["GEMINI_API_KEY"]
    for modelo in (modelos or MODELOS):
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{modelo}:generateContent"
        req = urllib.request.Request(url, data=json.dumps(corpo).encode(), method="POST", headers=cab)
        esperas = 0
        for _ in range(8):  # às vezes volta sem áudio, ou pede pra esperar um minuto: tenta de novo
            try:
                with urllib.request.urlopen(req, timeout=300) as r:
                    resp = json.load(r)
            except urllib.error.HTTPError as e:
                msg = e.read().decode()
                if e.code == 429:
                    # 429 nem sempre é a cota do dia: muitas vezes é só o limite por minuto
                    if "PerDay" not in msg and esperas < 5:
                        esperas += 1
                        print(f"{nome}: limite por minuto do {modelo}, esperando 65 s")
                        time.sleep(65)
                        continue
                    print(f"{nome}: cota do {modelo} acabou ({msg[:300]})")
                    break
                raise SystemExit(f"{nome}: erro {e.code}: {msg}")
            try:
                pcm = base64.b64decode(resp["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
            except (KeyError, IndexError):
                time.sleep(2)
                continue
            with wave.open(os.path.join(LOTES, nome + ".wav"), "wb") as w:
                w.setnchannels(1)
                w.setsampwidth(2)
                w.setframerate(24000)
                w.writeframes(pcm)
            print("ok", nome, modelo, f"{len(pcm) / 48000:.1f} s")
            return True
    return False


def pede_tempos(nome, lista, modelo="gemini-3.5-flash-lite"):
    """Pergunta ao Gemini (modelo de texto, que ouve áudio) onde começa e termina cada fala do lote.
    Guarda em lotes/<nome>.tempos.json para não perguntar de novo."""
    import subprocess
    cam = os.path.join(LOTES, nome + ".tempos.json")
    if os.path.exists(cam):
        return json.load(open(cam))
    mp3 = os.path.join(LOTES, nome + ".tmp.mp3")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(LOTES, nome + ".wav"), "-b:a", "64k", mp3], check=True)
    b = base64.b64encode(open(mp3, "rb").read()).decode()
    os.remove(mp3)
    linhas = "\n".join(f"{k + 1}. {f[4]}" for k, f in enumerate(lista))
    p = ("Este áudio é uma pessoa lendo, em ordem, as falas numeradas abaixo, com pausas entre elas. "
         "Para cada fala, diga o segundo exato (com décimos) em que ela COMEÇA e em que TERMINA no áudio. "
         'Responda só com JSON: [{"n":1,"inicio":0.0,"fim":2.3}, ...]\n\n' + linhas)
    corpo = {"contents": [{"parts": [{"inlineData": {"mimeType": "audio/mp3", "data": b}}, {"text": p}]}],
             "generationConfig": {"responseMimeType": "application/json"}}
    req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{modelo}:generateContent",
                                 data=json.dumps(corpo).encode(), headers={"Content-Type": "application/json"}, method="POST")
    for _ in range(6):
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                t = json.loads(json.load(r)["candidates"][0]["content"]["parts"][0]["text"])
            if len(t) == len(lista):
                json.dump(t, open(cam, "w"))
                return t
        except Exception as e:  # noqa: BLE001
            print(f"{nome}: tentando de novo ({e})")
        time.sleep(10)
    return None


def escolhe_cortes(sil, lista, total):
    """Escolhe n-1 pausas para cortar: cada trecho deve ter o tamanho esperado pelo número de letras da fala,
    e pausas longas valem mais. Programação dinâmica sobre as pausas, em ordem."""
    n, m = len(lista), len(sil)
    pesos = np.array([len(f[4]) + 8 for f in lista], float)
    esperado = pesos / pesos.sum() * total
    meio = [(a + b) / 2 for a, b in sil]

    def custo(k, ini, fim, pausa):
        d = fim - ini
        return ((d - esperado[k]) / esperado[k]) ** 2 - 0.02 * pausa

    INF = 1e18
    # best[k][j]: melhor custo com a fala k terminando na pausa j
    best = np.full((n - 1, m), INF)
    de = np.zeros((n - 1, m), int)
    for j in range(m):
        best[0][j] = custo(0, 0, meio[j], sil[j][1] - sil[j][0])
    for k in range(1, n - 1):
        for j in range(k, m):
            for i in range(k - 1, j):
                c = best[k - 1][i] + custo(k, meio[i], meio[j], sil[j][1] - sil[j][0])
                if c < best[k][j]:
                    best[k][j], de[k][j] = c, i
    fim = [best[n - 2][j] + custo(n - 1, meio[j], total, 0) for j in range(m)]
    j = int(np.argmin(fim))
    esc = [j]
    for k in range(n - 2, 0, -1):
        j = de[k][j]
        esc.append(j)
    return [sil[j] for j in sorted(esc)]


def recorta(nome, lista):
    """Corta o lote nas N-1 pausas mais longas. Devolve True se deu certo."""
    with wave.open(os.path.join(LOTES, nome + ".wav")) as w:
        sr = w.getframerate()
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    x = x / max(1e-6, np.abs(x).max()) * 0.9  # volume normalizado (o sussurro da Clara é baixinho)
    jan = int(0.02 * sr)
    rms = np.array([np.sqrt(np.mean(x[i:i + jan] ** 2)) for i in range(0, len(x) - jan, jan)])
    fala = rms > 0.01
    sil, i = [], 0
    while i < len(fala):
        if not fala[i]:
            j = i
            while j < len(fala) and not fala[j]:
                j += 1
            if i > 0 and j < len(fala):
                sil.append((i, j))
            i = j
        else:
            i += 1
    n = len(lista)
    todas_sil = [(a, b) for a, b in sil if b - a >= 6]  # pausas de 0,12 s ou mais
    sil = [(a, b) for a, b in sil if b - a >= 12]  # pausas de 0,24 s ou mais
    if len(sil) < n - 1:
        print(f"{nome}: achei só {len(sil) + 1} trechos para {n} falas")
        return False
    tempos = pede_tempos(nome, lista)
    if tempos:
        cortes = []
        for k in range(n - 1):
            alvo = (tempos[k]["fim"] + tempos[k + 1]["inicio"]) / 2 / 0.02  # em janelas de 20 ms
            perto = [sv for sv in todas_sil if sv not in cortes]
            cortes.append(min(perto, key=lambda sv: abs((sv[0] + sv[1]) / 2 - alvo)))
        cortes.sort()
    else:
        cortes = escolhe_cortes(sil, lista, len(fala))
    menor = min((b - a) * 0.02 for a, b in cortes) if cortes else 0
    lim = [0] + [(a + b) // 2 * jan for a, b in cortes] + [len(x)]
    if tempos and tempos[0]["inicio"] > 1.0:  # o modelo leu as instruções antes das falas: corta fora
        alvo = tempos[0]["inicio"] / 0.02
        a, b = min(todas_sil, key=lambda sv: abs(sv[1] - alvo))
        lim[0] = (a + b) // 2 * jan
    for k, f in enumerate(lista):
        y = x[lim[k]:lim[k + 1]]
        on = np.where(np.abs(y) > 0.02)[0]
        if len(on):
            y = y[max(0, on[0] - int(0.05 * sr)):on[-1] + int(0.12 * sr)]
        with wave.open(os.path.join(FALAS_DIR, f"f{f[0]:02d}.wav"), "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(sr)
            w.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes())
        print(f"  f{f[0]:02d} {f[2]:8s} {len(y) / sr:5.1f} s  {f[3][:60]}")
    print(f"{nome}: {n} falas, menor pausa usada {menor:.2f} s")
    return True


def miado():
    """Miau do Pipoca: "mi-áau" de gato, com o som da vogal mudando (i -> a -> u) e o tom subindo e descendo.
    (O de antes era um zumbido de tom grave e parecia um elefante.)"""
    sr, d = 24000, 0.75
    t = np.linspace(0, d, int(sr * d), endpoint=False)
    u = t / d
    f0 = 620 + 420 * np.sin(np.pi * np.clip(u * 1.15, 0, 1)) ** 1.5 - 120 * u  # sobe no "mi", desce no "au"
    f0 *= 1 + 0.008 * np.sin(2 * np.pi * 6 * t)  # vibrato leve, de gato
    # formantes da boca: i (fechado) -> a (aberto) -> u (fechando)
    def interp(a, b, c):
        return np.where(u < 0.35, a + (b - a) * u / 0.35, b + (c - b) * (u - 0.35) / 0.65)
    F1 = interp(450.0, 1100.0, 700.0)
    F2 = interp(2600.0, 1700.0, 1100.0)
    fase = 2 * np.pi * np.cumsum(f0) / sr
    y = np.zeros_like(t)
    for k in range(1, 14):
        fk = k * f0
        amp = np.exp(-((fk - F1) / 380) ** 2) + 0.7 * np.exp(-((fk - F2) / 500) ** 2) + 0.05 / k
        y += amp * np.sin(k * fase)
    ruido = np.random.default_rng(1).standard_normal(len(t))
    y += 0.03 * ruido * np.exp(-t / 0.05)  # um pouquinho de ar no começo
    env = np.minimum(1, t / 0.05) * np.minimum(1, (d - t) / 0.22)
    y *= env
    return (y / np.abs(y).max() * 0.6).astype(np.float32), sr


def main():
    todas = falas()
    if "--regravar" in sys.argv:  # --regravar tito clara: refaz esses lotes nos modelos mais novos
        for nome in sys.argv[sys.argv.index("--regravar") + 1:]:
            membros = dict(GRUPOS)[nome]
            lista = [f for f in todas if lote_de(f, todas) == nome]
            for ext in (".wav", ".tempos.json"):
                if os.path.exists(os.path.join(LOTES, nome + ext)):
                    os.remove(os.path.join(LOTES, nome + ext))
            pedido(nome, membros, lista, MODELOS if nome == "clara" else ["gemini-3.8-flash-tts", "gemini-3.8-flash-lite-tts", "gemini-3.1-flash-tts-preview"])
            recorta(nome, lista)
        return
    if "--listar" in sys.argv:
        for f in todas:
            print(f[0], f[1], f[2], "|", f[4], "|", lote_de(f, todas))
        return
    os.makedirs(LOTES, exist_ok=True)
    os.makedirs(FALAS_DIR, exist_ok=True)
    for nome, membros in GRUPOS:
        lista = [f for f in todas if lote_de(f, todas) == nome]
        cam = os.path.join(LOTES, nome + ".wav")
        if not os.path.exists(cam) and "--so-recortar" not in sys.argv:
            if not pedido(nome, membros, lista):
                print("parei: cota do dia acabou. Rode de novo amanhã, ele continua de onde parou.")
                break
        if os.path.exists(cam):
            recorta(nome, lista)
    for f in todas:
        if f[2] == "pipoca" and "--miado-codigo" in sys.argv:  # o miado agora é gravado com voz (miado-4 aprovado pela dona); o de código fica só como opção
            y, sr = miado()
            with wave.open(os.path.join(FALAS_DIR, f"f{f[0]:02d}.wav"), "wb") as w:
                w.setnchannels(1)
                w.setsampwidth(2)
                w.setframerate(sr)
                w.writeframes((y * 32767).astype(np.int16).tobytes())


if __name__ == "__main__":
    main()
