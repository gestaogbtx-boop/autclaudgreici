"""Ep. 8, mudanças da dona em 19/12/2026 (2ª rodada), no Live, mesmas vozes: Richard 211 ("na barraca", com engasgo no "sogr"),
Tião 234 ("Nem a da minha mulher é tão boa assim") e Seu Orlando 260 ("Quarenta anos de experiência, Dona Gibi!"). Duas tomadas cada."""
import asyncio, os
from google import genai
from google.genai import types
import gibilandia_ep04_dona_richard as R
import gibilandia_ep08_falas as F8

R.S9 = "gemini-2.5-flash-native-audio-preview-09-2025"
SAIDA = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "gibilandia", "ep08", "vozes"))
PRON = ". Pronúncia: 'Gibi' se diz gi-BÍ; diga todas as palavras inteiras e claras, em português do Brasil"
T = {n: (t, d) for n, q, t, d in F8.FALAS}
R211 = "Não quis vir. Até parece que ela nunca dormiu na barraca no quintal da sogr"
JOBS = [
    ("richard_v1_debochado", "Charon", R.RICHARD_BASE + R.RICHARD_V1["richard_v1_debochado"] + PRON, 1.95, "richard_tosse2",
     [(211, R211, R211, "na palavra 'sogra' ele percebe que falou demais: corta a palavra no meio, no 'sogr', e emenda uma tossida engasgada e um pigarro, sem graça, disfarçando")]),
    ("tiao", "Sadachbia", "um fazendeiro caipira do interior de Minas Gerais, uns 60 anos, fala mansa, sem pressa e bem-humorada, sotaque caipira com o R puxado, "
     "simpático e esperto, em tom de desenho animado, português do Brasil" + PRON, 1.3, "tiao_234", [(234, T[234][0], T[234][0], T[234][1])]),
    ("orlando", "Algenib", "um senhor brasileiro de 72 anos, voz grave, ranzinza e resmungão, metido a sabe-tudo, em tom de desenho animado, português do Brasil" + PRON,
     1.3, "orlando_260", [(260, T[260][0], T[260][0], T[260][1])]),
]


async def main():
    client = genai.Client(http_options=types.HttpOptions(api_version="v1beta"))
    for nome, voz, jeito, vel, pasta0, falas in JOBS:
        for k in "ab":
            pasta = os.path.join(SAIDA, f"{pasta0}_{k}")
            await R.com_retentativa(nome, lambda p=pasta, n=nome, v=voz, j=jeito, f=falas, s=vel: R.sessao(client, n, v, j, f, s, None, p), pasta)

asyncio.run(main())
