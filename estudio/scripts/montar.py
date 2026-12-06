"""Monta o video final: junta as cenas, aplica o visual, poe narracao, musica e legenda.

Uso:
  python montar.py                                  -> usa cenas/, audio/narracao.mp3, saida/final.mp4
  python montar.py --cinema                         -> faixas pretas 2.39:1 + granulacao leve
  python montar.py --vertical                       -> 1080x1920 (Reels/TikTok/Shorts)
  python montar.py --narracao audio/x.mp3 --musica audio/trilha.mp3 --legenda audio/x.srt

As cenas sao lidas da pasta em ordem alfabetica: nomeie 01.mp4, 02.mp4, ...
"""
import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

PASTA = Path(__file__).resolve().parent.parent
EXTENSOES = {".mp4", ".mov", ".webm", ".mkv", ".png", ".jpg", ".jpeg"}


def rodar(cmd, cwd=None):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit("Erro no FFmpeg:\n" + r.stderr[-2000:])
    return r


def duracao(arquivo):
    r = rodar(["ffprobe", "-v", "error", "-show_entries", "format=duration",
               "-of", "json", str(arquivo)])
    return float(json.loads(r.stdout)["format"]["duration"])


def main():
    p = argparse.ArgumentParser(description="Monta o video final")
    p.add_argument("--cenas", default=str(PASTA / "cenas"))
    p.add_argument("--narracao", default=str(PASTA / "audio" / "narracao.mp3"))
    p.add_argument("--musica", help="trilha de fundo (fica baixinha sob a narracao)")
    p.add_argument("--volume-musica", type=float, default=0.15)
    p.add_argument("--legenda", help="arquivo .srt para queimar no video")
    p.add_argument("--cinema", action="store_true", help="faixas 2.39:1 e granulacao")
    p.add_argument("--vertical", action="store_true", help="1080x1920")
    p.add_argument("--fps", type=int, default=24)
    p.add_argument("--segundos-imagem", type=float, default=5.0,
                   help="duracao de cada imagem parada usada como cena")
    p.add_argument("--saida", default=str(PASTA / "saida" / "final.mp4"))
    a = p.parse_args()

    if not shutil.which("ffmpeg"):
        sys.exit("FFmpeg nao encontrado. Rode o instalador primeiro.")

    cenas = sorted(c for c in Path(a.cenas).iterdir() if c.suffix.lower() in EXTENSOES)
    if not cenas:
        sys.exit(f"Nenhuma cena em {a.cenas}")

    w, h = (1080, 1920) if a.vertical else (1920, 1080)
    tmp = PASTA / "saida" / "_tmp"
    shutil.rmtree(tmp, ignore_errors=True)
    tmp.mkdir(parents=True)

    # 1. Padroniza cada cena: mesmo tamanho (preenchendo o quadro), fps e formato.
    padrao = (f"scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},"
              f"fps={a.fps},format=yuv420p,setsar=1")
    lista = []
    for i, cena in enumerate(cenas, 1):
        destino = tmp / f"{i:03d}.mp4"
        entrada = ["-i", str(cena)]
        if cena.suffix.lower() in {".png", ".jpg", ".jpeg"}:
            entrada = ["-loop", "1", "-t", str(a.segundos_imagem), "-i", str(cena)]
        rodar(["ffmpeg", "-y", *entrada, "-vf", padrao, "-an", "-c:v", "libx264",
               "-preset", "medium", "-crf", "18", str(destino)])
        lista.append(f"file '{destino.name}'")
        print(f"Cena {i}/{len(cenas)}: {cena.name}")
    (tmp / "lista.txt").write_text("\n".join(lista), encoding="utf-8")

    # 2. Junta as cenas.
    rodar(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", "lista.txt",
           "-c", "copy", "video.mp4"], cwd=tmp)
    total = duracao(tmp / "video.mp4")

    # 3. Visual: leve correcao de cor e, se pedido, faixas de cinema e granulacao.
    filtros = ["eq=contrast=1.06:saturation=0.92", "vignette=PI/5"]
    if a.cinema:
        faixa = max(0, round((h - w / 2.39) / 2))
        filtros += ["noise=alls=5:allf=t",
                    f"drawbox=x=0:y=0:w=iw:h={faixa}:color=black:t=fill",
                    f"drawbox=x=0:y=ih-{faixa}:w=iw:h={faixa}:color=black:t=fill"]
    if a.legenda:
        shutil.copy(a.legenda, tmp / "leg.srt")
        margem = 50 if a.cinema else 25  # unidades da legenda (altura 288)
        filtros.append("subtitles=leg.srt:force_style='FontName=Arial,FontSize=18,"
                       f"Outline=2,MarginV={margem}'")

    # 4. Audio: narracao + musica baixa, cortados na duracao do video.
    entradas, audio = [], []
    narr = Path(a.narracao)
    if narr.exists():
        entradas += ["-i", str(narr.resolve())]
        audio.append("narr")
        d = duracao(narr)
        if d > total + 0.5:
            print(f"Aviso: a narracao ({d:.1f}s) e mais longa que as cenas ({total:.1f}s)"
                  " e sera cortada.")
    else:
        print("Sem narracao (arquivo nao encontrado).")
    if a.musica:
        entradas += ["-stream_loop", "-1", "-i", str(Path(a.musica).resolve())]
        audio.append("mus")

    cmd = ["ffmpeg", "-y", "-i", "video.mp4", *entradas]
    grafo = f"[0:v]{','.join(filtros)}[v]"
    if audio == ["narr"]:
        grafo += ";[1:a]anull[a]"
    elif audio == ["mus"]:
        grafo += f";[1:a]volume={a.volume_musica}[a]"
    elif audio:
        grafo += (f";[2:a]volume={a.volume_musica}[m];"
                  "[1:a][m]amix=inputs=2:duration=first:normalize=0[a]")
    cmd += ["-filter_complex", grafo, "-map", "[v]"]
    if audio:
        cmd += ["-map", "[a]", "-c:a", "aac", "-b:a", "192k"]
    saida = Path(a.saida).resolve()
    saida.parent.mkdir(parents=True, exist_ok=True)
    cmd += ["-t", f"{total:.3f}", "-c:v", "libx264", "-preset", "slow", "-crf", "18",
            "-movflags", "+faststart", str(saida)]
    rodar(cmd, cwd=tmp)
    shutil.rmtree(tmp, ignore_errors=True)
    print(f"\nPronto: {saida}  ({total:.1f}s, {len(cenas)} cenas)")


if __name__ == "__main__":
    main()
