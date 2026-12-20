"""Ep. 4: regrava as vozes da Dona Gibi (várias intenções) e do Richard, cada um em UMA sessão do Gemini Live.

Pedido da dona em 15/12/2026. Código só do PC, sem nada vindo da nuvem. Textos do roteiro dela.
Dona: Gacrux, 2.5 set, 1,3x. Richard: Charon, 2.5 set, ritmo 5,4 sons por segundo.
Cada fala é conferida por transcrição (já saiu fala cortada) e regravada na mesma sessão se vier errada.

  python gibilandia_ep04_dona_richard.py dona_atrevida dona_debochada dona_teatral dona_animada richard
Saída: ../gibilandia/ep04/vozes/novas/<nome>/fNN.wav e <nome>.mp3 (as falas em ordem, 0,7 s entre elas).
"""
import asyncio
import difflib
import os
import re
import subprocess
import sys
import unicodedata
import wave

import numpy as np
from google import genai
from google.genai import types

S9 = "gemini-2.5-flash-native-audio-preview-09-2025"
SAIDA = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "gibilandia", "ep04", "vozes", "novas"))
INSTRUCAO = ("Você é um dublador de desenho animado falando português do Brasil. Em cada mensagem, leia em voz alta "
             "SOMENTE o texto depois de 'Fala:', do começo ao fim, sem tirar nem acrescentar palavras, seguindo o jeito "
             "descrito em 'Interpretação'. Nunca leia a interpretação nem comente nada.")
VOGAIS = "aeiouáéíóúâêôãõàü"

DONA_BASE = "uma senhora brasileira fofoqueira e simpática, voz normal e bem audível (NÃO sussurre), animada, teatral e cheia de malícia"
INSTRUCAO_V2 = ("Você é dublador de um desenho animado brasileiro. Fale SOMENTE a fala que o usuário mandar, "
                "palavra por palavra, em português do Brasil, com sotaque brasileiro, na interpretação pedida. "
                "Não diga mais nada: sem cumprimentar, sem comentar, sem repetir.")  # a mesma instrução da Dona v2 aprovada
# variações da Dona v2 (pedido da dona, 15/12/2026): (timbre = fator de tom na edição, entonação = acréscimo ao jeito)
VARIACOES_V2 = {
    "dona_v2_calma_debochada": (0.94, ". Entonação mais calma e debochada, com ironia nas palavras-chave"),
    "dona_v2_animada_aguda": (1.06, ". Entonação mais empolgada, com subidas e descidas bem marcadas"),
    "dona_v2_fofoca_maliciosa": (1.00, ". Entonação de quem conta fofoca com malícia, alongando as palavras mais picantes"),
    "dona_v2_dramatica": (0.97, ". Entonação mais dramática e teatral, de novela"),
}
RICHARD_V1 = {  # variações do Richard da 1ª sessão a 5,4 (pedido da dona, 15/12/2026): só a atitude muda
    "richard_v1_debochado": ". Bem debochado, rindo por dentro de quem escuta, com ironia",
    "richard_v1_entojado": ". Entojado, com nojinho de tudo, torcendo o nariz, olhando todo mundo de cima",
    "richard_v1_snob": ". Muito esnobe, arrogante, com ar de superioridade, falando como quem faz um favor",
}
INTENCOES = {
    "dona_original": "",  # só a orientação aprovada do Caderno, sem acréscimo
    "dona_atrevida_leve": ". Um pouquinho mais atrevida e fofoqueira, sem exagerar",
    "dona_curiosa_leve": ". Um pouquinho mais curiosa e intrigada, como quem quer saber de tudo, sem exagerar",
    "dona_debochada_leve": ". Um pouquinho mais debochada e irônica, sem exagerar",
    "dona_calorosa_leve": ". Um pouquinho mais calorosa e expressiva, sem exagerar",
    "dona_ligeira_leve": ". Um pouquinho mais ligeira e animada, sem exagerar",
    "dona_atrevida": ". Ainda mais atrevida e fofoqueira: língua solta, curiosa e sem-vergonha, falando com intimidade de comadre, com uma risadinha maliciosa",
    "dona_debochada": ". Debochada e irônica, de sobrancelha levantada, com ar de quem sabe de tudo e adora uma fofoca quente",
    "dona_teatral": ". Super teatral e dramática, como atriz de novela das nove, cheia de suspense e de espanto",
    "dona_animada": ". Bem animada e ligeira, empolgada de curiosidade, falando rápido e quase atropelando as palavras",
}
# (número da fala, texto, direção só desta fala)
DONA = [
    (1, "Convite dourado, mansão, tapete vermelho... E eu ainda não sei quem é o dono. Isso nunca aconteceu.", ""),
    (8, "O homem do roupão... é o dono da mansão.", "chocada"),
    (15, "Internato? Coitadinhos! Aposto que veem os pais duas vezes no ano.", "cochichando de fofoca, mas bem audível"),
    (23, "E o senhor faz o quê da vida, seu Richard?", ""),
    (26, "Conde de onde?", ""),
    (32, "Conde de lugar nenhum... Esse homem tá escondendo alguma coisa.", "falando para a câmera, desconfiada"),
    (42, "Saindo no meio da festa... Aonde a senhora vai, doutora?", ""),
    (43, "Que saco é esse?", ""),
    (44, "Ai, meu Deus! Ela me viu!", "espantada e apavorada, de olhos arregalados, com um engasgo de susto, mas bem audível"),
    (45, "Se eu sumir na semana que vem, vocês já sabem quem foi. Se inscreve e ativa as notificações pra não perder o próximo capítulo.", "falando para a câmera"),
]
RICHARD_BASE = "um milionário brasileiro excêntrico, muito satisfeito consigo mesmo, voz grave e pomposa, falando devagar com sotaque chique e afetado"
# a pronúncia entra no pedido; a conferência usa o texto do roteiro
RICHARD = [
    (5, "Sejam bem-vindos à minha humilde residência.", "Sejam bem-vindos à minha humilde residência.", ""),
    (10, "Apresento a minha esposa, Priscila.", "Apresento a minha esposa, Priscila.", ""),
    (12, "E os meus herdeiros, Enzo e Valentina. Acabaram de chegar de Genebra. Estudam no Colégio Internacional Saint-Lumière de Montreux.",
     "E os meus herdeiros, Enzo e Valentina. Acabaram de chegar de Genebra. Estudam no Colégio Internacional Sân Lumiér de Montrô.", ""),
    (17, "Um brinde aos meus novos vizinhos! Obrigado pela presença de todos nesta noite tão... especial.",
     "Um brinde aos meus novos vizinhos! Obrigado pela presença de todos nesta noite tão... especial.", ""),
    (24, "Ah... família tradicional, Dona Gibi. Dinheiro antigo. Meu bisavô era conde.",
     "Ah... família tradicional, Dona Gibi. Dinheiro antigo. Meu bisavô era conde.", ""),
    (27, "De um lugar muito longe, a senhora não conhece. Olhem os carros na garagem!",
     "De um lugar muito longe, a senhora não conhece. Olhem os carros na garagem!",
     "começa com uma tossida engasgada e uma risadinha nervosa, sem graça, disfarçando, e só depois diz a fala"),
    (29, "Seis. Um para cada dia da semana.", "Seis... Um, para cada dia da semana.", ""),
    (31, "No domingo eu vou de helicóptero.", "No domingo eu vou de helicóptero.", ""),
]


def limpa(t):
    t = unicodedata.normalize("NFD", t.lower())
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9 ]", " ", t).split()


def confere_texto(esperado, ouvido):
    a, b = limpa(esperado), limpa(ouvido)
    razao = difflib.SequenceMatcher(None, a, b).ratio()
    fim = a[-1] in b[-3:] if a and b else False
    return razao >= 0.8 and fim, round(razao, 2)


async def transcreve(client, wav):
    mp3 = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", wav, "-ar", "16000", "-b:a", "48k", "-f", "mp3", "-"],
                         capture_output=True, check=True).stdout
    pergunta = "Transcreva exatamente e completo o que é falado, sem corrigir nem completar. Responda só o texto."
    for m in ("gemini-3.5-flash", "gemini-3.1-flash-lite", "gemini-3-flash-preview"):
        try:
            r = await asyncio.wait_for(client.aio.models.generate_content(model=m, contents=[pergunta, types.Part.from_bytes(data=mp3, mime_type="audio/mp3")]), 45)
            return (r.text or "").strip()
        except Exception:  # noqa: BLE001
            continue
    return ""


def grava_wav(cam, x, sr):
    with wave.open(cam, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())


def le(cam, filtro="anull", sr=24000):
    r = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", cam, "-af", filtro, "-ar", str(sr), "-ac", "1", "-f", "f32le", "-"],
                       capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).copy()


def pontas(x):
    x = x / max(1e-6, np.abs(x).max()) * 0.9
    on = np.where(np.abs(x) > 0.02)[0]
    return x[max(0, on[0] - 1200): on[-1] + 2880] if len(on) else x


def tempo(k):  # atempo aceita 0,5 a 2,0 por filtro: encadeia
    fs = []
    while k > 2.0:
        fs.append("atempo=2.0")
        k /= 2.0
    fs.append(f"atempo={k:.4f}")
    return ",".join(fs)


async def sessao(client, nome, voz, jeito_base, falas, vel_fixa, ritmo, pasta):
    os.makedirs(pasta, exist_ok=True)
    config = types.LiveConnectConfig(
        response_modalities=["AUDIO"],
        speech_config=types.SpeechConfig(voice_config=types.VoiceConfig(prebuilt_voice_config=types.PrebuiltVoiceConfig(voice_name=voz))),
        system_instruction=types.Content(parts=[types.Part(text=INSTRUCAO_V2 if (nome in VARIACOES_V2 or nome in RICHARD_V1) else INSTRUCAO)]))
    pitch = VARIACOES_V2.get(nome, (1.0, ""))[0]
    resumo = []
    async with client.aio.live.connect(model=S9, config=config) as s:
        async def uma(jeito, texto):
            await s.send_client_content(turns=types.Content(role="user", parts=[types.Part(text=f"Interpretação: {jeito}\nFala: {texto}")]), turn_complete=True)
            pcm = bytearray()
            async for m in s.receive():
                if m.data:
                    pcm.extend(m.data)
                if m.server_content and m.server_content.turn_complete:
                    break
            return np.frombuffer(bytes(pcm), np.int16).astype(np.float32) / 32768
        for item in falas:
            n, esperado, pedido, direcao = item
            jeito = jeito_base + (f". Nesta fala: {direcao}" if direcao else "")
            melhor = None
            for tent in range(5):
                texto = pedido + " " * tent  # espaço a mais muda o pedido, o modelo às vezes repete o mesmo áudio
                x = await asyncio.wait_for(uma(jeito, texto), 150)
                if len(x) < 6000:
                    continue
                bruto = os.path.join(pasta, f"_b{n}.wav")
                grava_wav(bruto, pontas(x), 24000)
                if ritmo:
                    dur = len(x) / 24000
                    k = ritmo / (sum(c in VOGAIS for c in esperado.lower()) / dur)
                else:
                    k = vel_fixa
                y = le(bruto, (f"asetrate={24000 * pitch:.0f},aresample=24000," if pitch != 1.0 else "") + tempo(max(k / pitch, 0.5)))
                y = 0.85 * y / np.abs(y).max()
                fin = os.path.join(pasta, f"f{n:02d}.wav")
                grava_wav(fin, y, 24000)
                ouvido = await transcreve(client, fin)
                ok, razao = confere_texto(esperado, ouvido)
                if melhor is None or razao > melhor[0]:
                    melhor = (razao, y, ouvido, ok)
                if ok:
                    break
            razao, y, ouvido, ok = melhor
            grava_wav(os.path.join(pasta, f"f{n:02d}.wav"), y, 24000)
            resumo.append((n, ok, razao, ouvido))
            print(f"{nome} f{n:02d} {'OK' if ok else 'CONFERIR'} ({razao}) {ouvido}", flush=True)
    # as falas em ordem, 0,7 s entre elas, para ouvir de uma vez
    saida = []
    for n, *_ in resumo:
        saida += [le(os.path.join(pasta, f"f{n:02d}.wav")), np.zeros(int(0.7 * 24000), np.float32)]
    wav = os.path.join(pasta, nome + ".wav")
    grava_wav(wav, np.concatenate(saida), 24000)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-b:a", "160k", wav[:-4] + ".mp3"], check=True)
    print("pronto:", nome, flush=True)


async def com_retentativa(nome, fazer, pasta):
    """Se a conexão cair, a sessão desse personagem recomeça do zero (a voz continua numa sessão só)."""
    import shutil
    for vez in range(3):
        try:
            await fazer()
            return
        except Exception as e:  # noqa: BLE001
            print(f"{nome}: conexão caiu ({type(e).__name__}); recomeçando a sessão ({vez + 1}/3)", flush=True)
            shutil.rmtree(pasta, ignore_errors=True)
    print(f"{nome}: DESISTI depois de 3 tentativas", flush=True)


async def main():
    client = genai.Client(http_options=types.HttpOptions(api_version="v1beta"))
    tarefas = []
    for nome in sys.argv[1:]:
        pasta = os.path.join(SAIDA, nome)
        if nome in RICHARD_V1:
            tarefas.append(com_retentativa(nome, lambda p=pasta, nm=nome: sessao(client, nm, "Charon", RICHARD_BASE + RICHARD_V1[nm], RICHARD, None, 5.4, p), pasta))
        elif nome.startswith("richard"):
            extra = " " if nome.endswith("_b") else ""  # a versão B muda só um espaço no pedido, para sair outra gravação
            lista = [(n, e, p + extra, d) for n, e, p, d in RICHARD]
            tarefas.append(com_retentativa(nome, lambda p=pasta, nm=nome, l=lista: sessao(client, nm, "Charon", RICHARD_BASE, l, None, 5.4, p), pasta))
        elif nome in VARIACOES_V2:
            falas = [(n, t, t, d) for n, t, d in DONA]
            tarefas.append(com_retentativa(nome, lambda n=nome, f=falas, p=pasta: sessao(client, n, "Gacrux", DONA_BASE + VARIACOES_V2[n][1], f, None, 5.9, p), pasta))
        else:
            falas = [(n, t, t, d) for n, t, d in DONA]
            tarefas.append(com_retentativa(nome, lambda n=nome, f=falas, p=pasta: sessao(client, n, "Gacrux", DONA_BASE + INTENCOES[n], f, 1.3, None, p), pasta))
    await asyncio.gather(*tarefas)


if __name__ == "__main__":
    asyncio.run(main())
