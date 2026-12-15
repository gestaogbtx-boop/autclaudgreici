"""Mede a "impressão digital" de cada voz da Gibilândia a partir das falas já gravadas.

Para cada personagem: tom médio (Hz), faixa de tom, rapidez (sílabas por segundo, antes de acelerar),
brilho (centro do espectro, Hz) e agudos/chiado (% da energia acima de 6 kHz).
Serve para comparar uma voz nova com a aprovada: se os números mudarem muito, a voz mudou.

Uso: python3 gibilandia_medir_vozes.py            (usa as falas do Ep. 3 e o Fred do Ep. 2)
"""
import os
import wave

import numpy as np

VOGAIS = set("aeiouáéíóúâêôãõà")


def ler(cam):
    with wave.open(cam) as w:
        sr = w.getframerate()
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    return x / max(1e-6, np.abs(x).max()), sr


def tons(x, sr):
    """Tom (frequência fundamental) a cada 10 ms, pela autocorrelação, só onde tem voz."""
    out, n, h = [], int(0.04 * sr), int(0.01 * sr)
    lo, hi = int(sr / 400), int(sr / 70)
    for i in range(0, len(x) - n, h):
        s = x[i:i + n]
        if np.sqrt(np.mean(s ** 2)) < 0.03:
            continue
        s = s - s.mean()
        a = np.correlate(s, s, "full")[n - 1:]
        k = lo + int(np.argmax(a[lo:hi]))
        if a[k] > 0.45 * a[0]:
            out.append(sr / k)
    return out


def mede(cams, textos):
    f, tempo, brilho, agudos = [], 0.0, [], []
    for cam in cams:
        x, sr = ler(cam)
        f += tons(x, sr)
        tempo += len(x) / sr
        X = np.abs(np.fft.rfft(x))
        fr = np.fft.rfftfreq(len(x), 1 / sr)
        brilho.append((X * fr).sum() / X.sum())
        agudos.append(X[fr > 6000].sum() / X.sum())
    sil = sum(sum(ch in VOGAIS for ch in t.lower()) for t in textos)
    f = np.array(f)
    return {"tom": int(np.median(f)), "faixa": f"{int(np.percentile(f, 10))}-{int(np.percentile(f, 90))}",
            "silabas_s": round(sil / tempo, 1), "brilho": int(np.median(brilho)),
            "agudos_pct": round(100 * float(np.median(agudos)), 1)}


def main():
    import gibilandia_ep03_vozes as e3
    por = {}
    for n, _, q, _, fala in e3.falas():
        cam = os.path.join(e3.vz.FALAS_DIR, f"f{n:02d}.wav")
        if q != "pipoca" and os.path.exists(cam):
            por.setdefault(q, ([], []))
            por[q][0].append(cam)
            por[q][1].append(fala)
    voz = dict(e3.vz.VOZ)
    import gibilandia_ep02_vozes as e2  # o Fred só fala no Ep. 2
    for n, _, q, _, fala in e2.falas():
        if q == "fred":
            por.setdefault(q, ([], []))
            por[q][0].append(os.path.join(e2.vz.FALAS_DIR, f"f{n:02d}.wav"))
            por[q][1].append(fala)
    print(f"{'personagem':10s} {'voz':14s} {'tom':>5s} {'faixa':>9s} {'síl/s':>6s} {'brilho':>7s} {'agudos':>7s}")
    for q, (cams, textos) in por.items():
        d = mede(cams, textos)
        print(f"{q:10s} {voz.get(q, '?'):14s} {d['tom']:5d} {d['faixa']:>9s} {d['silabas_s']:6.1f} {d['brilho']:7d} {d['agudos_pct']:6.1f}%")


if __name__ == "__main__":
    main()
