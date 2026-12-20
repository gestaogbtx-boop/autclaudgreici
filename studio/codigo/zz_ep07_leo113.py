"""Ep. 7: regrava só a fala 113 do Léo no Gemini Live (dona, 18/12/2026: ele falou "caipilá").
Mesma voz aprovada (S9 Puck, 1,3x). Duas tomadas, em pastas separadas, para ela escolher de ouvido."""
import asyncio, os
from google import genai
from google.genai import types
import gibilandia_ep04_dona_richard as R

R.S9 = "gemini-2.5-flash-native-audio-preview-09-2025"
JEITO = ("um rapaz brasileiro de 32 anos, fotógrafo, empolgado e meio ingênuo, em tom de desenho animado, alegre e acelerado, voz natural de rapaz"
         ". Pronúncia: 'caipira' se diz cai-PI-ra, com R bem brasileiro no fim (nunca 'caipilá'); diga todas as palavras inteiras e claras, em português do Brasil")
FALAS = [(113, "É miojo de galinha caipira.", "É miojo de galinha caipira.", "se defendendo, encolhido, sem graça")]
SAIDA = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "gibilandia", "ep06", "vozes"))


async def main():
    client = genai.Client(http_options=types.HttpOptions(api_version="v1beta"))
    for k in ("a", "b", "c"):
        pasta = os.path.join(SAIDA, f"leo_v5{k}")
        await R.com_retentativa("leo", lambda p=pasta: R.sessao(client, "leo", "Puck", JEITO, FALAS, 1.3, None, p), pasta)

asyncio.run(main())
