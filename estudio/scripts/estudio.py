"""Estudio central de videos.

Cada canal (canais/<canal>.json) tem tema, tom e estilo proprios. Cada video e um projeto
em projetos/<canal>/<video>/ e herda o estilo do canal (estilos/<estilo>.json).
A voz e sempre a da Microsoft (edge-tts), de graca.

Comandos:
  python scripts/estudio.py canais                       lista os canais
  python scripts/estudio.py estilos                      lista os estilos
  python scripts/estudio.py vozes                        lista as vozes em portugues
  python scripts/estudio.py novo "Titulo" --canal X      cria um video do canal X
  python scripts/estudio.py novo "Titulo" --estilo X     cria um video avulso com o estilo X
  python scripts/estudio.py prompts <projeto>            gera os prompts das cenas
  python scripts/estudio.py voz <projeto>                gera a narracao de cada cena
  python scripts/estudio.py montar <projeto>             monta o video final
  python scripts/estudio.py tudo <projeto>               voz + montagem
"""
import argparse
import asyncio
import hashlib
import json
import re
import shutil
import subprocess
import sys
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ESTILOS = RAIZ / "estilos"
CANAIS = RAIZ / "canais"
PROJETOS = RAIZ / "projetos"
VIDEOS = {".mp4", ".mov", ".webm", ".mkv"}
IMAGENS = {".png", ".jpg", ".jpeg", ".webp"}
TAXA = 48000


# ---------------------------------------------------------------- utilidades

def erro(msg):
    sys.exit(f"Erro: {msg}")


def rodar(cmd, cwd=None):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    if r.returncode != 0:
        erro("o FFmpeg falhou:\n" + r.stderr[-2000:])
    return r


def duracao(arquivo):
    r = rodar(["ffprobe", "-v", "error", "-show_entries", "format=duration",
               "-of", "json", str(arquivo)])
    return float(json.loads(r.stdout)["format"]["duration"])


def sem_acento(texto):
    return unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()


def slug(texto):
    return re.sub(r"[^a-z0-9]+", "-", sem_acento(texto).lower()).strip("-") or "video"


def mesclar(base, extra):
    saida = dict(base)
    for chave, valor in extra.items():
        if isinstance(valor, dict) and isinstance(saida.get(chave), dict):
            saida[chave] = mesclar(saida[chave], valor)
        else:
            saida[chave] = valor
    return saida


# ---------------------------------------------------------------- estilos e projetos

def carregar_estilo(nome):
    arq = ESTILOS / f"{nome}.json"
    if not arq.exists():
        nomes = ", ".join(sorted(p.stem for p in ESTILOS.glob("*.json")))
        erro(f'estilo "{nome}" nao existe. Estilos: {nomes}')
    return json.loads(arq.read_text(encoding="utf-8"))


def carregar_canal(nome):
    arq = CANAIS / f"{nome}.json"
    if not arq.exists():
        nomes = ", ".join(sorted(p.stem for p in CANAIS.glob("*.json"))) or "nenhum"
        erro(f'canal "{nome}" nao existe. Canais: {nomes}')
    return json.loads(arq.read_text(encoding="utf-8"))


def achar_projeto(nome):
    if Path(nome).is_dir():
        return Path(nome)
    candidatos = [PROJETOS / nome, *PROJETOS.glob(f"*/{nome}")]
    achados = [c for c in candidatos if (c / "projeto.json").exists()]
    if not achados:
        erro(f'projeto "{nome}" nao encontrado em {PROJETOS}')
    if len(achados) > 1:
        erro(f'ha mais de um projeto "{nome}": use canal/{nome}')
    return achados[0]


def carregar_projeto(nome):
    """Junta as configuracoes: estilo, depois ajustes do canal, depois ajustes do video."""
    pasta = achar_projeto(nome)
    projeto = json.loads((pasta / "projeto.json").read_text(encoding="utf-8"))
    canal = carregar_canal(projeto["canal"]) if projeto.get("canal") else {}
    cfg = carregar_estilo(projeto.get("estilo") or canal["estilo"])
    cfg = mesclar(cfg, canal.get("ajustes", {}))
    cfg = mesclar(cfg, projeto.get("ajustes", {}))
    if canal.get("prompt_extra"):
        cfg["prompt_estilo"] = f'{canal["prompt_extra"]}, {cfg.get("prompt_estilo", "")}'
    return pasta.resolve(), projeto, cfg


def ler_roteiro(pasta):
    """Le roteiro.md: blocos '## Cena N' com Visual:, Camera:, Narracao:, Duracao:."""
    arq = pasta / "roteiro.md"
    if not arq.exists():
        erro(f"falta o roteiro: {arq}")
    texto = re.sub(r"<!--.*?-->", "", arq.read_text(encoding="utf-8"), flags=re.S)
    partes = re.split(r"^##\s*cena\s*(\d+)[^\n]*$", texto, flags=re.M | re.I)
    cenas = []
    for i in range(1, len(partes), 2):
        campos = {"visual": "", "camera": "", "narracao": "", "duracao": ""}
        atual = None
        for linha in partes[i + 1].splitlines():
            m = re.match(r"^\s*([^\W\d_]+)\s*:\s*(.*)$", linha)
            chave = sem_acento(m.group(1)).lower() if m else None
            if chave in campos:
                atual = chave
                campos[chave] = m.group(2).strip()
            elif atual and linha.strip():
                campos[atual] = (campos[atual] + " " + linha.strip()).strip()
        num = re.search(r"[\d.,]+", campos["duracao"])
        cenas.append({
            "numero": int(partes[i]),
            "visual": campos["visual"],
            "camera": campos["camera"],
            "narracao": campos["narracao"],
            "duracao": float(num.group().replace(",", ".")) if num else None,
        })
    if not cenas:
        erro("o roteiro nao tem nenhum bloco '## Cena 1'")
    numeros = [c["numero"] for c in cenas]
    repetidos = sorted({n for n in numeros if numeros.count(n) > 1})
    if repetidos:
        erro("o roteiro tem cenas com numero repetido: " + ", ".join(map(str, repetidos)))
    return cenas


# ---------------------------------------------------------------- comandos simples

def cmd_canais(_):
    for arq in sorted(CANAIS.glob("*.json")):
        c = json.loads(arq.read_text(encoding="utf-8"))
        print(f'{arq.stem:22} estilo: {c.get("estilo", ""):16} {c.get("tema", "")}')


def cmd_estilos(_):
    for arq in sorted(ESTILOS.glob("*.json")):
        e = json.loads(arq.read_text(encoding="utf-8"))
        print(f'{arq.stem:22} {e.get("formato", "horizontal"):10} {e.get("descricao", "")}')


def cmd_vozes(_):
    import edge_tts

    async def listar():
        for v in sorted(await edge_tts.list_voices(), key=lambda v: v["ShortName"]):
            if v["Locale"].startswith("pt-"):
                print(f'{v["ShortName"]:34} {v["Gender"]:7} {v["Locale"]}')
    asyncio.run(listar())


MODELO_ROTEIRO = """# {titulo}
{guia}
<!--
Escreva uma cena por bloco. Campos:
  Visual:   o que aparece (pode ser em portugues)
  Camera:   opcional, ex.: travelling lento, close, drone
  Narracao: o texto falado nessa cena (vazio = cena sem fala)
  Duracao:  opcional, em segundos; so vale para cena sem narracao
A cena dura o tempo da narracao. Coloque o video ou a imagem de cada cena
em cenas/ com o numero dela: 01.mp4, 02.png, ...
-->

## Cena 1
Visual:
Camera:
Narracao:

## Cena 2
Visual:
Camera:
Narracao:
"""


def cmd_novo(a):
    if bool(a.canal) == bool(a.estilo):
        erro("informe --canal OU --estilo")
    guia = ""
    if a.canal:
        canal = carregar_canal(a.canal)
        carregar_estilo(canal["estilo"])
        pasta = PROJETOS / a.canal / slug(a.titulo)
        projeto = {"titulo": a.titulo, "canal": a.canal, "musica": "", "ajustes": {}}
        itens = [("Canal", canal.get("nome", a.canal)), ("Tema", canal.get("tema")),
                 ("Publico", canal.get("publico")), ("Tom", canal.get("tom")),
                 ("Como escrever", canal.get("instrucoes_roteiro"))]
        guia = "\n<!--\n" + "\n".join(f"{k}: {v}" for k, v in itens if v) + "\n-->\n"
    else:
        carregar_estilo(a.estilo)
        pasta = PROJETOS / "avulsos" / slug(a.titulo)
        projeto = {"titulo": a.titulo, "estilo": a.estilo, "musica": "", "ajustes": {}}
    if pasta.exists():
        erro(f"ja existe um projeto em {pasta}")
    for sub in ("cenas", "audio", "saida"):
        (pasta / sub).mkdir(parents=True)
    (pasta / "projeto.json").write_text(
        json.dumps(projeto, ensure_ascii=False, indent=2), encoding="utf-8")
    (pasta / "roteiro.md").write_text(MODELO_ROTEIRO.format(titulo=a.titulo, guia=guia),
                                      encoding="utf-8")
    print(f"Projeto criado: {pasta}\nEscreva o roteiro em roteiro.md")


def cmd_prompts(a):
    pasta, projeto, cfg = carregar_projeto(a.projeto)
    cenas = ler_roteiro(pasta)
    proporcao = "9:16 vertical" if cfg.get("formato") == "vertical" else "16:9 widescreen"
    estilo = cfg.get("prompt_estilo", "")
    evitar = cfg.get("prompt_negativo", "")
    linhas = [f"# Prompts: {projeto['titulo']}", "",
              f"Canal: {projeto.get('canal') or 'avulso'}. Estilo: {cfg.get('nome', '')}. Formato: {proporcao}.", "",
              "Use o mesmo bloco de estilo em todas as cenas e em todas as ferramentas.",
              "Salve cada resultado em cenas/ com o numero da cena (01.mp4, 02.png, ...).", ""]
    for c in cenas:
        partes = [c["visual"], c["camera"], estilo, proporcao]
        linhas += [f"## Cena {c['numero']:02d}", "",
                   "**Prompt:** " + ". ".join(p.strip(" .") for p in partes if p.strip()) + ".", ""]
        if evitar:
            linhas += [f"**Evitar:** {evitar}", ""]
        if c["narracao"]:
            linhas += [f"**Narracao:** {c['narracao']}", ""]
    saida = pasta / "prompts.md"
    saida.write_text("\n".join(linhas), encoding="utf-8")
    print(f"Prompts de {len(cenas)} cenas: {saida}")


# ---------------------------------------------------------------- voz

async def gerar_voz(texto, voz, mp3):
    import edge_tts
    com = edge_tts.Communicate(texto, voz.get("nome", "pt-BR-FranciscaNeural"),
                               rate=voz.get("velocidade", "+0%"), pitch=voz.get("tom", "+0Hz"))
    legendas = edge_tts.SubMaker()
    with open(mp3, "wb") as f:
        async for parte in com.stream():
            if parte["type"] == "audio":
                f.write(parte["data"])
            elif parte["type"] in ("WordBoundary", "SentenceBoundary"):
                legendas.feed(parte)
    mp3.with_suffix(".srt").write_text(legendas.get_srt(), encoding="utf-8")


def cmd_voz(a):
    pasta, _, cfg = carregar_projeto(a.projeto)
    destino = pasta / "audio" / "cenas"
    destino.mkdir(parents=True, exist_ok=True)
    voz = cfg.get("voz", {})
    assinatura = json.dumps(voz, sort_keys=True)
    for c in ler_roteiro(pasta):
        if not c["narracao"]:
            continue
        mp3 = destino / f"{c['numero']:02d}.mp3"
        marca = mp3.with_suffix(".txt")
        chave = hashlib.sha1((assinatura + c["narracao"]).encode()).hexdigest()
        if mp3.exists() and marca.exists() and marca.read_text() == chave and not a.refazer:
            print(f"Cena {c['numero']:02d}: narracao ja pronta")
            continue
        asyncio.run(gerar_voz(c["narracao"], voz, mp3))
        marca.write_text(chave)
        print(f"Cena {c['numero']:02d}: narracao gerada ({duracao(mp3):.1f}s)")


# ---------------------------------------------------------------- montagem

def achar_midia(pasta, numero):
    for arq in sorted((pasta / "cenas").glob("*")):
        if arq.suffix.lower() in VIDEOS | IMAGENS and re.fullmatch(r"0*(\d+)", arq.stem) \
                and int(arq.stem) == numero:
            return arq
    return None


def filtro_cor(cfg, largura, altura):
    v = cfg.get("visual", {})
    f = [f"eq=contrast={v.get('contraste', 1.0)}:saturation={v.get('saturacao', 1.0)}"
         f":brightness={v.get('brilho', 0.0)}:gamma={v.get('gama', 1.0)}"]
    temperatura = v.get("temperatura", "neutra")
    if temperatura == "quente":
        f.append("colorbalance=rs=0.05:bs=-0.05:rm=0.04:bm=-0.04:rh=0.03:bh=-0.03")
    elif temperatura == "fria":
        f.append("colorbalance=rs=-0.04:bs=0.06:rm=-0.03:bm=0.04:rh=-0.02:bh=0.03")
    if v.get("vinheta"):
        f.append("vignette=PI/5")
    if v.get("granulacao"):
        f.append(f"noise=alls={int(v['granulacao'])}:allf=t")
    if v.get("faixas_cinema") and largura > altura:
        faixa = max(0, round((altura - largura / 2.39) / 2))
        f += [f"drawbox=x=0:y=0:w=iw:h={faixa}:color=black:t=fill",
              f"drawbox=x=0:y=ih-{faixa}:w=iw:h={faixa}:color=black:t=fill"]
    return f


TEMPO_SRT = re.compile(r"(\d+):(\d+):(\d+)[,.](\d+)\s*-->\s*(\d+):(\d+):(\d+)[,.](\d+)")


def _segundos(h, m, s, ms):
    return int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000


def _tempo(seg):
    ms = round(seg * 1000)
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def juntar_legendas(pedacos, destino):
    """pedacos: lista de (arquivo .srt, inicio em segundos). Junta tudo deslocando os tempos."""
    blocos = []
    for arq, inicio in pedacos:
        if not arq.exists():
            continue
        for bloco in re.split(r"\n\s*\n", arq.read_text(encoding="utf-8-sig").strip()):
            linhas = bloco.strip().splitlines()
            for i, linha in enumerate(linhas):
                m = TEMPO_SRT.search(linha)
                if m:
                    texto = "\n".join(linhas[i + 1:]).strip()
                    if texto:
                        ini = _segundos(*m.groups()[:4]) + inicio
                        fim = _segundos(*m.groups()[4:]) + inicio
                        blocos.append((ini, fim, texto))
                    break
    destino.write_text("".join(f"{n}\n{_tempo(a)} --> {_tempo(b)}\n{t}\n\n"
                               for n, (a, b, t) in enumerate(blocos, 1)), encoding="utf-8")
    return bool(blocos)


def cmd_montar(a):
    pasta, projeto, cfg = carregar_projeto(a.projeto)
    if not shutil.which("ffmpeg"):
        erro("FFmpeg nao encontrado. Rode instalar.bat primeiro.")
    cenas = ler_roteiro(pasta)
    vertical = cfg.get("formato") == "vertical"
    w, h = (1080, 1920) if vertical else (1920, 1080)
    fps = int(cfg.get("fps", 24))
    respiro = float(cfg.get("respiro_segundos", 0.4))
    padrao_seg = float(cfg.get("cena_padrao_segundos", 5))
    qualidade = ["-preset", "veryfast", "-crf", "26"] if a.rascunho else ["-preset", "medium", "-crf", "18"]

    tmp = pasta / "saida" / "_tmp"
    shutil.rmtree(tmp, ignore_errors=True)
    tmp.mkdir(parents=True)
    ajuste = f"scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},setsar=1"
    videos, audios, legendas, faltando = [], [], [], []
    inicio = 0.0
    for c in cenas:
        n = c["numero"]
        mp3 = pasta / "audio" / "cenas" / f"{n:02d}.mp3"
        if c["narracao"] and mp3.exists():
            dur = duracao(mp3) + respiro
        else:
            dur = c["duracao"] or padrao_seg
        midia = achar_midia(pasta, n)
        saida_v = tmp / f"v{n:03d}.mp4"
        if midia is None:
            faltando.append(n)
            entrada = ["-f", "lavfi", "-i", f"color=c=0x202020:s={w}x{h}:r={fps}:d={dur:.3f}"]
            filtro = "format=yuv420p"
        elif midia.suffix.lower() in IMAGENS:
            quadros = max(1, round(dur * fps))
            entrada = ["-loop", "1", "-framerate", str(fps), "-t", f"{dur:.3f}", "-i", str(midia)]
            if cfg.get("visual", {}).get("movimento_imagem", True):
                filtro = (f"scale={w * 2}:{h * 2}:force_original_aspect_ratio=increase,"
                          f"crop={w * 2}:{h * 2},zoompan=z='min(zoom+0.0007,1.15)':d={quadros}"
                          f":x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s={w}x{h}:fps={fps},"
                          "setsar=1,format=yuv420p")
            else:
                filtro = f"{ajuste},fps={fps},format=yuv420p"
        else:
            entrada = ["-i", str(midia)]
            filtro = (f"{ajuste},fps={fps},tpad=stop_mode=clone:stop_duration={dur:.3f},"
                      "format=yuv420p")
        rodar(["ffmpeg", "-y", *entrada, "-vf", filtro, "-t", f"{dur:.3f}", "-an",
               "-c:v", "libx264", *qualidade, str(saida_v)])
        videos.append(f"file '{saida_v.name}'")

        saida_a = tmp / f"a{n:03d}.wav"
        if c["narracao"] and mp3.exists():
            rodar(["ffmpeg", "-y", "-i", str(mp3), "-af", "apad", "-t", f"{dur:.3f}",
                   "-ar", str(TAXA), "-ac", "2", str(saida_a)])
            legendas.append((mp3.with_suffix(".srt"), inicio))
        else:
            rodar(["ffmpeg", "-y", "-f", "lavfi", "-i", f"anullsrc=r={TAXA}:cl=stereo",
                   "-t", f"{dur:.3f}", str(saida_a)])
        audios.append(f"file '{saida_a.name}'")
        inicio += dur
        print(f"Cena {n:02d}: {dur:.1f}s  {midia.name if midia else '(sem midia: tela cinza)'}")

    (tmp / "videos.txt").write_text("\n".join(videos), encoding="utf-8")
    (tmp / "audios.txt").write_text("\n".join(audios), encoding="utf-8")
    rodar(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", "videos.txt", "-c", "copy",
           "video.mp4"], cwd=tmp)
    rodar(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", "audios.txt", "-c", "copy",
           "narracao.wav"], cwd=tmp)

    filtros = filtro_cor(cfg, w, h)
    leg = cfg.get("legenda", {})
    if leg.get("ativa", True) and juntar_legendas(legendas, tmp / "leg.srt"):
        estilo_leg = (f"FontName={leg.get('fonte', 'Arial')},FontSize={leg.get('tamanho', 16)},"
                      f"PrimaryColour={leg.get('cor', '&H00FFFFFF')},Outline={leg.get('contorno', 2)},"
                      f"Bold={1 if leg.get('negrito') else 0},MarginV={leg.get('margem', 25)}")
        filtros.append(f"subtitles=leg.srt:force_style='{estilo_leg}'")

    entradas = ["-i", "video.mp4", "-i", "narracao.wav"]
    grafo = f"[0:v]{','.join(filtros)}[v]"
    musica = projeto.get("musica") or next(
        (str(p) for p in (pasta / "audio").glob("trilha.*")), "")
    if musica:
        caminho = (pasta / musica) if not Path(musica).is_absolute() else Path(musica)
        if not caminho.exists():
            erro(f"musica nao encontrada: {caminho}")
        entradas += ["-stream_loop", "-1", "-i", str(caminho)]
        grafo += (f";[2:a]volume={cfg.get('musica_volume', 0.15)}[m];"
                  "[1:a][m]amix=inputs=2:duration=first:normalize=0[a]")
    else:
        grafo += ";[1:a]anull[a]"

    saida = pasta / "saida" / f"{slug(projeto['titulo'])}{'-rascunho' if a.rascunho else ''}.mp4"
    rodar(["ffmpeg", "-y", *entradas, "-filter_complex", grafo, "-map", "[v]", "-map", "[a]",
           "-t", f"{inicio:.3f}", "-c:v", "libx264", *qualidade, "-c:a", "aac", "-b:a", "192k",
           "-movflags", "+faststart", str(saida)], cwd=tmp)
    shutil.rmtree(tmp, ignore_errors=True)
    print(f"\nPronto: {saida}\n{len(cenas)} cenas, {inicio:.1f}s")
    if faltando:
        print("Cenas sem video ou imagem (ficaram em tela cinza): "
              + ", ".join(f"{n:02d}" for n in faltando))


def cmd_tudo(a):
    cmd_voz(a)
    cmd_montar(a)


# ---------------------------------------------------------------- entrada

def main():
    p = argparse.ArgumentParser(description="Estudio central de videos")
    sub = p.add_subparsers(dest="comando", required=True)
    sub.add_parser("canais").set_defaults(f=cmd_canais)
    sub.add_parser("estilos").set_defaults(f=cmd_estilos)
    sub.add_parser("vozes").set_defaults(f=cmd_vozes)
    s = sub.add_parser("novo")
    s.add_argument("titulo")
    s.add_argument("--canal")
    s.add_argument("--estilo")
    s.set_defaults(f=cmd_novo)
    for nome, func in (("prompts", cmd_prompts), ("voz", cmd_voz),
                       ("montar", cmd_montar), ("tudo", cmd_tudo)):
        s = sub.add_parser(nome)
        s.add_argument("projeto")
        s.add_argument("--refazer", action="store_true", help="refaz a narracao mesmo se pronta")
        s.add_argument("--rascunho", action="store_true", help="montagem rapida, qualidade menor")
        s.set_defaults(f=func)
    a = p.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
