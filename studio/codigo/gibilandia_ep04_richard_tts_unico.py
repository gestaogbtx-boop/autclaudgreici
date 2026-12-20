"""Ep. 4: as 8 falas do Richard num pedido SÓ ao Gemini TTS (Charon), o modelo do Ep. 3 (churrasco).
Autorizado pela dona em 15/12/2026 ("sim dispara se ainda tem cota"). Recorta pelas 7 maiores pausas; ritmo 5,4."""
import os, subprocess, wave

import numpy as np

import gibilandia_ep04_dona_richard as R
import gibilandia_ep04_dona_tts as T

nome = "richard_tts_unico"
SAIDA = os.path.join(R.SAIDA, nome)
os.makedirs(SAIDA, exist_ok=True)
DIRECAO = ("Fale como um milionário brasileiro excêntrico, muito satisfeito consigo mesmo, voz grave e pomposa, falando devagar com sotaque "
           "chique e afetado, em português do Brasil. São oito falas separadas: mantenha exatamente a mesma voz em todas e faça uma pausa "
           "longa, de dois segundos em silêncio, entre uma fala e a outra. Na fala que começa com 'De um lugar muito longe', comece com uma "
           "tossida engasgada e uma risadinha nervosa, disfarçando, e só depois diga a fala:")
texto = "\n\n".join(p for _, _, p, _ in R.RICHARD)
bruto = os.path.join(SAIDA, "_bruto.wav")
if not os.path.exists(bruto):
    pcm, erro = T.gerar_charon(texto, DIRECAO)
    if pcm is None:
        raise SystemExit("FALHOU: " + erro)
    with wave.open(bruto, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(pcm)
x = R.le(bruto)
SR = 24000
env = np.convolve(np.abs(x), np.ones(480) / 480, "same") > 0.04 * np.abs(x).max()
pausas, i = [], 0
while i < len(env):
    if not env[i]:
        j = i
        while j < len(env) and not env[j]:
            j += 1
        if i > 0 and j < len(env):
            pausas.append((j - i, i, j))
        i = j
    else:
        i += 1
ordem = sorted(pausas, reverse=True)
cortes = sorted(ordem[:len(R.RICHARD) - 1], key=lambda p: p[1])
print("duração total %.1f s; 7 maiores pausas (s):" % (len(x) / SR), [round(p[0] / SR, 2) for p in cortes], "| 8ª maior: %.2f" % (ordem[7][0] / SR if len(ordem) > 7 else 0), flush=True)
lim = [0] + [(a + b) // 2 for _, a, b in cortes] + [len(x)]
feitas = []
for k, (n, esperado, _, _) in enumerate(R.RICHARD):
    seg = R.pontas(x[lim[k]:lim[k + 1]])
    tmp = os.path.join(SAIDA, f"_s{n}.wav")
    R.grava_wav(tmp, seg, SR)
    on = np.where(np.abs(seg) > 0.02)[0]
    atual = sum(c in R.VOGAIS for c in esperado.lower()) / ((on[-1] - on[0]) / SR)
    fator = 5.4 / atual
    fin = os.path.join(SAIDA, f"f{n:02d}.wav")
    R.grava_wav(fin, R.le(tmp, R.tempo(max(fator, 0.5))), SR)
    feitas.append(fin)
    print(f"f{n:02d} {len(seg) / SR:.1f} s, ritmo original {atual:.1f}, acelerado {fator:.2f}x", flush=True)
sil = os.path.join(SAIDA, "_sil.wav")
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", "0.7", sil], check=True)
open(os.path.join(SAIDA, "_lista.txt"), "w").write("".join(f"file '{os.path.basename(f)}'\nfile '_sil.wav'\n" for f in feitas))
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", os.path.join(SAIDA, "_lista.txt"), "-b:a", "128k", os.path.join(SAIDA, nome + ".mp3")], check=True)
print("pronto", flush=True)
