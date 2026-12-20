"""Ep. 8: regravações pedidas pela dona em 19/12/2026, no Live, mesmas vozes do episódio, três tomadas cada:
Léo 221 ("Chame alguém que saiba." saiu enrolado) e Tião 240 ("Ué, pra buscar as... A senhora não sabe?")."""
import asyncio, os
from google import genai
from google.genai import types
import gibilandia_ep04_dona_richard as R
import gibilandia_ep08_falas as F8

R.S9 = "gemini-2.5-flash-native-audio-preview-09-2025"
SAIDA = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "gibilandia", "ep08", "vozes"))
CLARO = ". Fale devagar e bem articulado, cada palavra inteira e clara, sem enrolar, em português do Brasil"
LEO = "um rapaz brasileiro de 32 anos, fotógrafo, empolgado e meio ingênuo, em tom de desenho animado, alegre e acelerado, voz natural de rapaz" + CLARO
TIAO = ("um fazendeiro caipira do interior de Minas Gerais, uns 60 anos, fala mansa, sem pressa e bem-humorada, sotaque caipira com o R puxado, "
        "simpático e esperto, em tom de desenho animado, português do Brasil" + CLARO)
TXT = {n: (t, d) for n, q, t, d in F8.FALAS}
JOBS = [("leo", "Puck", LEO, [(221, TXT[221][0], TXT[221][0], "lendo o manual, desanimado")]),
        ("tiao", "Sadachbia", TIAO, [(240, TXT[240][0], TXT[240][0], "começa natural, para de repente no 'as', olha para ela e pergunta desconfiado: 'A senhora não sabe?'")])]


async def main():
    client = genai.Client(http_options=types.HttpOptions(api_version="v1beta"))
    for quem, voz, jeito, falas in JOBS:
        for k in "abc":
            pasta = os.path.join(SAIDA, f"{quem}_r{k}")
            await R.com_retentativa(quem, lambda p=pasta, q=quem, v=voz, j=jeito, f=falas: R.sessao(client, q, v, j, f, 1.3, None, p), pasta)

asyncio.run(main())
