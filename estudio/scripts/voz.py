"""Gera narracao gratis com as vozes publicas da Microsoft (edge-tts).

Uso:
  python voz.py roteiro.txt                       -> audio/roteiro.mp3 + audio/roteiro.srt
  python voz.py roteiro.txt --voz pt-BR-AntonioNeural --velocidade -5%
  python voz.py --texto "Ola, mundo" --saida audio/teste.mp3
  python voz.py --listar                           -> lista vozes em portugues
"""
import argparse
import asyncio
import sys
from pathlib import Path

import edge_tts

PASTA = Path(__file__).resolve().parent.parent
VOZ_PADRAO = "pt-BR-FranciscaNeural"


async def listar():
    vozes = await edge_tts.list_voices()
    for v in sorted(vozes, key=lambda v: v["ShortName"]):
        if v["Locale"].startswith("pt-"):
            print(f'{v["ShortName"]:32} {v["Gender"]:7} {v["Locale"]}')


async def gerar(texto, voz, velocidade, tom, saida: Path):
    saida.parent.mkdir(parents=True, exist_ok=True)
    com = edge_tts.Communicate(texto, voz, rate=velocidade, pitch=tom)
    legendas = edge_tts.SubMaker()
    with open(saida, "wb") as f:
        async for parte in com.stream():
            if parte["type"] == "audio":
                f.write(parte["data"])
            elif parte["type"] in ("WordBoundary", "SentenceBoundary"):
                legendas.feed(parte)
    srt = saida.with_suffix(".srt")
    srt.write_text(legendas.get_srt(), encoding="utf-8")
    print(f"Audio:    {saida}")
    print(f"Legendas: {srt}")


def main():
    p = argparse.ArgumentParser(description="Narracao gratis (edge-tts)")
    p.add_argument("arquivo", nargs="?", help="arquivo .txt com o texto")
    p.add_argument("--texto", help="texto direto, em vez de arquivo")
    p.add_argument("--voz", default=VOZ_PADRAO)
    p.add_argument("--velocidade", default="+0%", help="ex.: -10%% ou +5%%")
    p.add_argument("--tom", default="+0Hz", help="ex.: -5Hz")
    p.add_argument("--saida", help="arquivo .mp3 de saida")
    p.add_argument("--listar", action="store_true", help="lista vozes em portugues")
    a = p.parse_args()

    if a.listar:
        asyncio.run(listar())
        return
    if a.texto:
        texto = a.texto
        saida = Path(a.saida) if a.saida else PASTA / "audio" / "narracao.mp3"
    elif a.arquivo:
        origem = Path(a.arquivo)
        texto = origem.read_text(encoding="utf-8")
        saida = Path(a.saida) if a.saida else PASTA / "audio" / (origem.stem + ".mp3")
    else:
        p.print_help()
        sys.exit(1)
    if not texto.strip():
        sys.exit("O texto esta vazio.")
    asyncio.run(gerar(texto, a.voz, a.velocidade, a.tom, saida))


if __name__ == "__main__":
    main()
