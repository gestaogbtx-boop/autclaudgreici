"""Ep. 4: as 10 falas da Dona Gibi num pedido SÓ ao Gemini TTS (Gacrux), para a voz não mudar de fala em fala.
Pedido da dona em 15/12/2026. Recorta pelas 9 pausas mais longas e acelera 1,3x."""
import os, subprocess, sys, wave

import numpy as np

import gibilandia_ep04_dona_richard as R
import gibilandia_ep04_dona_tts as T  # só a função gerar (o módulo não regrava o que já existe)

nome = sys.argv[1] if len(sys.argv) > 1 else "dona_tts_unico"
SAIDA = os.path.join(R.SAIDA, nome)
os.makedirs(SAIDA, exist_ok=True)
DIRECAO = ("Fale como uma senhora brasileira fofoqueira, em voz normal e bem audível (NÃO sussurre), animada, ligeira e cheia de malícia, "
           "como quem mal pode esperar para contar a fofoca, em português do Brasil. São dez falas separadas: mantenha exatamente a mesma voz "
           "e a mesma energia em todas, e faça uma pausa longa, de dois segundos em silêncio, entre uma fala e a outra. "
           "Na fala 'Ai, meu Deus! Ela me viu!' fique apavorada, de susto, mas bem audível:")
texto = "\n\n".join(t for _, t, _ in R.DONA)
bruto = os.path.join(SAIDA, "_bruto.wav")
if not os.path.exists(bruto):
    pcm, erro = T.gerar(texto, DIRECAO)
    if pcm is None:
        raise SystemExit("FALHOU: " + erro)
    with wave.open(bruto, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(pcm)
x = R.le(bruto)
SR = 24000
env = np.convolve(np.abs(x), np.ones(480) / 480, "same") > 0.012 * np.abs(x).max() / 0.3 * 0.3
# pausas: trechos em silêncio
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
cortes = sorted(sorted(pausas, reverse=True)[:len(R.DONA) - 1], key=lambda p: p[1])
print("duração total %.1f s; 9 maiores pausas (s):" % (len(x) / SR), [round(p[0] / SR, 2) for p in cortes], "| 10ª maior: %.2f" % (sorted(pausas, reverse=True)[9][0] / SR if len(pausas) > 9 else 0), flush=True)
lim = [0] + [(a + b) // 2 for _, a, b in cortes] + [len(x)]
feitas = []
for k, (n, t, _) in enumerate(R.DONA):
    seg = R.pontas(x[lim[k]:lim[k + 1]])
    tmp = os.path.join(SAIDA, f"_s{n}.wav")
    R.grava_wav(tmp, seg, SR)
    fin = os.path.join(SAIDA, f"f{n:02d}.wav")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", tmp, "-af", "atempo=1.3", "-ar", "24000", "-ac", "1", fin], check=True)
    feitas.append(fin)
    print(f"f{n:02d} {len(seg) / SR:.1f} s", flush=True)
sil = os.path.join(SAIDA, "_sil.wav")
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", "0.7", sil], check=True)
open(os.path.join(SAIDA, "_lista.txt"), "w").write("".join(f"file '{os.path.basename(f)}'\nfile '_sil.wav'\n" for f in feitas))
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", os.path.join(SAIDA, "_lista.txt"), "-b:a", "128k", os.path.join(SAIDA, nome + ".mp3")], check=True)
print("pronto", flush=True)
