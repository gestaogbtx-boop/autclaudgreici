"""Render de um pedaço do Ep. 7 direto no Windows, sem multiprocessing (o Docker caiu em 18/12/2026).
  python zz_ep07_pedaco.py k K saida.mp4   -> pedaço k de K (sem som)"""
import sys
k, K, arq = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
sys.argv = ["x"]
import gibilandia_ep07_episodio as e  # noqa: E402
import gibilandia_ep01_episodio as e1  # noqa: E402
lt, total = e1.linha_do_tempo(e.episodio())
n = int(total * e.FPS)
e1.render_pedaco(lt, n * k // K, n * (k + 1) // K, arq)
print("ok", arq, n, flush=True)
