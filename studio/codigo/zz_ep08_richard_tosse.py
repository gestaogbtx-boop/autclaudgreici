"""Ep. 8: o Richard engasga quando escorrega (dona, 19/12/2026: "antes do esquece tem que fazer algum som ou voz trocada quando fala sogr...").
Fala 211 cortada no "sogr" com tossida engasgada, e a 258 começando com tossida e risadinha nervosa, como a fala 27 aprovada no Ep. 4.
Mesma voz do Ep. 8 (S9 Charon, base debochada, 1,95x). Duas tomadas (a, b) para ela escolher."""
import asyncio, os
from google import genai
from google.genai import types
import gibilandia_ep04_dona_richard as R

R.S9 = "gemini-2.5-flash-native-audio-preview-09-2025"
JEITO = R.RICHARD_BASE + R.RICHARD_V1["richard_v1_debochado"] + ". Pronúncia: diga as palavras inteiras e claras, em português do Brasil"
FALAS = [
    (211, "Não quis vir. Até parece que ela nunca dormiu de barraca no quintal da sogr",
     "Não quis vir. Até parece que ela nunca dormiu de barraca no quintal da sogr",
     "na palavra 'sogra' ele percebe que falou demais: corta a palavra no meio, no 'sogr', e emenda uma tossida engasgada e um pigarro, sem graça, disfarçando"),
    (258, "Eu tava brincando. Imagina. Eu, comprar fazenda.", "Eu tava brincando. Imagina. Eu, comprar fazenda.",
     "começa com uma tossida engasgada e uma risadinha nervosa, sem graça, disfarçando, e só depois diz a fala"),
]
SAIDA = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "gibilandia", "ep08", "vozes"))


async def main():
    client = genai.Client(http_options=types.HttpOptions(api_version="v1beta"))
    for k in ("a", "b"):
        pasta = os.path.join(SAIDA, f"richard_tosse_{k}")
        await R.com_retentativa("richard_v1_debochado", lambda p=pasta: R.sessao(client, "richard_v1_debochado", "Charon", JEITO, FALAS, 1.95, None, p), pasta)

asyncio.run(main())
