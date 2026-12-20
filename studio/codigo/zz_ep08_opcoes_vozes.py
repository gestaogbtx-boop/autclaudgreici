"""Ep. 8: opções de voz no Gemini Live (S9) para o Seu Orlando (no Ep. 1/2 era Algenib, no TTS) e para o Tião (novo).
A dona escolhe de ouvido antes de gravar o episódio (19/12/2026)."""
import asyncio, os
from google import genai
from google.genai import types
import gibilandia_ep04_dona_richard as R

R.S9 = "gemini-2.5-flash-native-audio-preview-09-2025"
SAIDA = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "gibilandia", "ep08", "opcoes-vozes"))
ORLANDO = "um senhor brasileiro de 72 anos, voz grave, ranzinza e resmungão, metido a sabe-tudo, em tom de desenho animado, português do Brasil"
TIAO = ("um fazendeiro caipira do interior de Minas Gerais, uns 60 anos, fala mansa, sem pressa e bem-humorada, sotaque caipira com o R puxado, "
        "simpático e esperto, em tom de desenho animado, português do Brasil")
F_ORL = [(1, "Barraca, lanterna, corda, repelente. Quarenta anos de acampamento.", "Barraca, lanterna, corda, repelente. Quarenta anos de acampamento.", ""),
         (2, "Não precisa. Tô conferindo o chão por baixo.", "Não precisa. Tô conferindo o chão por baixo.", "")]
F_TIAO = [(1, "Bão? Sejam bem-vindos. Aqui é tudo simples: tem rio, tem mato e tem eu.", "Bão? Sejam bem-vindos. Aqui é tudo simples: tem rio, tem mato e tem eu.", ""),
          (2, "Onça? Aqui o bicho mais perigoso é a galinha da minha mulher. Ela bica.", "Onça? Aqui o bicho mais perigoso é a galinha da minha mulher. Ela bica.", "")]
OPCOES = [("orlando", v, ORLANDO, F_ORL) for v in ("Algenib", "Schedar", "Orus")] + [("tiao", v, TIAO, F_TIAO) for v in ("Iapetus", "Enceladus", "Sadachbia")]


async def main():
    client = genai.Client(http_options=types.HttpOptions(api_version="v1beta"))
    for nome, voz, jeito, falas in OPCOES:
        pasta = os.path.join(SAIDA, f"{nome}-{voz}")
        await R.com_retentativa(nome, lambda p=pasta, n=nome, v=voz, j=jeito, f=falas: R.sessao(client, n, v, j, f, 1.3, None, p), pasta)

asyncio.run(main())
