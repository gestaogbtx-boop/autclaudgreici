#!/usr/bin/env python3
"""Gera o vídeo completo (voz grátis da Microsoft + animação + trilha + final padrão + capa) a partir de um roteiro .txt.

Uso:   python gerar.py roteiros/meu-tema.txt
       python gerar.py roteiros/meu-tema.txt --voz pt-BR-FranciscaNeural --velocidade +5%
       python gerar.py roteiros/meu-tema.txt --so-voz        (só a narração, para ouvir antes)
       python gerar.py roteiros/meu-tema.txt --teste         (sem internet: voz de mentira, só valida a animação)

Formato do roteiro: veja GUIA.md e roteiros/exemplo-colonial.txt
"""
import argparse, asyncio, json, os, re, subprocess, sys, wave
import ambiente; ambiente.garantir_ffmpeg()

AQUI = os.path.dirname(os.path.abspath(__file__))
AUDIO = os.path.join(AQUI, "audio")
FINAL_PADRAO = os.path.join(AUDIO, "final-padrao-fixos.mp4")
GAP = 0.18      # pausa entre legendas (s)
TAIL = 0.25     # respiro no fim de cada cena (s)
MIN_CENA = 2.6  # as animações precisam de um tempo mínimo
CFG_AUTO = [("redbold", "zoom", "push", "top", "slam"), ("blueprint", "glitch", "pan", "bottom", "drop"), ("radar", "punch", "pull", "top", "slide"),
            ("datarain", "flash", "rot", "bottom", "pop"), ("split", "zoom", "push", "top", "slam"), ("noir", "glitch", "pan", "top", "drop"),
            ("redbold", "punch", "pull", "bottom", "slide"), ("blueprint", "flash", "rot", "top", "pop"), ("radar", "zoom", "push", "bottom", "slam"),
            ("datarain", "glitch", "pan", "top", "drop"), ("split", "punch", "pull", "bottom", "slide"), ("noir", "flash", "rot", "top", "pop")]
KINDS = "numero carimbo data cadeia estados deposito vaga pendrive zeroday scan centrifuga espalha oleoduto resgate autent moedas postos dicas pastas cta2".split()


def slug(s):
    s = re.sub(r"[^a-z0-9]+", "-", s.lower().encode("ascii", "ignore").decode() or "video").strip("-")
    return s or "video"


def parse_roteiro(path):
    meta = dict(tema="", titulo="", voz="pt-BR-AntonioNeural", velocidade="+0%", tom="+0Hz")
    cenas, cur = [], None
    for n, raw in enumerate(open(path, encoding="utf-8").read().splitlines(), 1):
        ln = raw.strip()
        if not ln or ln.startswith("//"): continue
        m = re.match(r"^#\s*(\w+)\s*:\s*(.*)$", ln)
        if m and not ln.startswith("##"):
            meta[m.group(1).lower()] = m.group(2).strip(); continue
        if ln.startswith("##"):
            parts = [p.strip() for p in ln[2:].split("|")]
            # "## kind | etext | cfg" — etext pode conter "|" (ex.: 24|NOVEMBRO 2026) => use "##kind :: etext :: cfg"
            if "::" in ln:
                parts = [p.strip() for p in ln[2:].split("::")]
            kind = parts[0].strip()
            if kind not in KINDS: sys.exit(f"linha {n}: cena '{kind}' não existe. Use: {', '.join(KINDS)}")
            cfg = None
            if len(parts) > 2 and parts[2]:
                cfg = [x.strip() for x in parts[2].split(",")]
                if len(cfg) != 5: sys.exit(f"linha {n}: cfg precisa de 5 itens (fundo,transição,câmera,posição,texto)")
            cur = dict(kind=kind, etext=parts[1] if len(parts) > 1 else "", cfg=cfg, linhas=[]); cenas.append(cur); continue
        if cur is None: sys.exit(f"linha {n}: texto antes de qualquer '## cena'")
        if "=>" in ln: leg, fala = [x.strip() for x in ln.split("=>", 1)]
        else: leg, fala = ln, ln
        fala = re.sub(r"[*_|~]", " ", fala); fala = re.sub(r"\s+", " ", fala).strip()
        cur["linhas"].append((leg, fala))
    if not cenas: sys.exit("roteiro vazio")
    meta["tema"] = slug(meta["tema"] or meta["titulo"] or os.path.splitext(os.path.basename(path))[0])
    return meta, cenas


async def _tts(texto, voz, vel, tom, dest):
    import edge_tts
    last = None
    for _ in range(3):
        try:
            await edge_tts.Communicate(texto, voz, rate=vel, pitch=tom).save(dest)
            if os.path.getsize(dest) > 500: return
        except Exception as e: last = e
        await asyncio.sleep(1.5)
    sys.exit(f"Falha na voz da Microsoft (internet?): {last}")


def para_wav(src, dst):
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", src, "-ar", "44100", "-ac", "1", "-sample_fmt", "s16", dst], check=True)


def dur_wav(p):
    with wave.open(p) as w: return w.getnframes() / w.getframerate()


def silencio(p, secs):
    with wave.open(p, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(44100); w.writeframes(b"\0\0" * int(44100 * secs))


def tom_teste(p, secs):  # voz de mentira para testar sem internet
    import math
    with wave.open(p, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(44100)
        w.writeframes(b"".join(int(3000 * math.sin(2 * math.pi * (180 + 40 * (i // 4410 % 3)) * i / 44100)).to_bytes(2, "little", signed=True) for i in range(int(44100 * secs))))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("roteiro"); ap.add_argument("--voz"); ap.add_argument("--velocidade"); ap.add_argument("--so-voz", action="store_true")
    ap.add_argument("--teste", action="store_true"); ap.add_argument("--sem-final", action="store_true", help="não anexa o final padrão")
    a = ap.parse_args()
    meta, cenas = parse_roteiro(a.roteiro)
    voz = a.voz or meta["voz"]; vel = a.velocidade or meta["velocidade"]; tema = meta["tema"]
    os.makedirs(AUDIO, exist_ok=True); tmp = os.path.join(AUDIO, "_tmp_" + tema); os.makedirs(tmp, exist_ok=True)
    print(f"Tema: {tema} | voz: {voz} ({vel}) | {len(cenas)} cenas")

    # 1) voz: uma fala por legenda => duração exata de cada pedaço (sem precisar alinhar nada)
    wavs, t, saida = [], 0.0, []
    for ci, c in enumerate(cenas):
        ch, t0 = [], t
        for li, (leg, fala) in enumerate(c["linhas"]):
            base = os.path.join(tmp, f"c{ci:02d}_{li:02d}"); w = base + ".wav"
            if a.teste: tom_teste(w, max(1.2, len(fala) / 14))
            else:
                asyncio.run(_tts(fala, voz, vel, meta["tom"], base + ".mp3")); para_wav(base + ".mp3", w)
            d = dur_wav(w); ws = t
            wavs.append(w); t += d
            gap = os.path.join(tmp, f"g{ci:02d}_{li:02d}.wav"); silencio(gap, GAP); wavs.append(gap); t += GAP
            ch.append(dict(start=round(ws - t0 - (0.04 if li else 0), 3), wstart=round(ws - t0, 3), wdur=round(d, 3), text=leg))
        falta = max(0.0, MIN_CENA - (t - t0 + TAIL))
        extra = TAIL + falta; g = os.path.join(tmp, f"t{ci:02d}.wav"); silencio(g, extra); wavs.append(g); t += extra
        saida.append(dict(kind=c["kind"], start=round(t0, 3), dur=round(t - t0, 3), chunks=ch, etext=c["etext"], cfg=c["cfg"] or list(CFG_AUTO[ci % len(CFG_AUTO)])))
    # chunks[].start é relativo à cena no JSON final? não: no JSON dos temas ele é absoluto
    for c in saida:
        for ch in c["chunks"]: ch["start"] = round(c["start"] + ch["start"], 3); ch["wstart"] = round(c["start"] + ch["wstart"], 3)
        c["chunks"][0]["start"] = c["start"]

    lista = os.path.join(tmp, "lista.txt")
    open(lista, "w").write("".join(f"file '{os.path.basename(w)}'\n" for w in wavs))
    voice = os.path.join(AUDIO, f"narracao-{tema}.mp3")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lista, "-c:a", "libmp3lame", "-b:a", "192k", voice], check=True)
    print(f"Narração pronta: {voice} ({t:.1f} s)")
    if a.so_voz: return

    # 2) animação -> trilha/efeitos -> final padrão -> capa
    nome_json = f"cenas-ataque-{tema}.json"   # "ataque" no nome liga a identidade da marca
    json.dump(saida, open(os.path.join(AQUI, nome_json), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    env = dict(os.environ, CENAS=nome_json, PREFIX=tema, AUDIO=voice, VOICE=voice, PYTHONIOENCODING="utf-8")
    if not a.sem_final and os.path.exists(FINAL_PADRAO): env["OUTRO"] = FINAL_PADRAO
    py = sys.executable
    subprocess.run([py, os.path.join(AQUI, "build.py")], check=True, env=env, cwd=AQUI)
    subprocess.run([py, os.path.join(AQUI, "sfx.py")], check=True, env=env, cwd=AQUI)
    try:
        import capa_auto
        capa_auto.aplicar(tema, meta)
    except Exception as e:
        print("Aviso: não consegui aplicar a capa:", e)
    for f in os.listdir(tmp): os.remove(os.path.join(tmp, f))
    os.rmdir(tmp)
    print("\nPRONTO:", os.path.join(AQUI, f"{tema}-FINAL.mp4"))


if __name__ == "__main__":
    main()
