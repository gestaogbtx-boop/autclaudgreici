"""Rascunho: tira quadros de conferência do Ep. 5 nos momentos-chave (tempos lidos do áudio)."""
import json, subprocess, sys
t = json.load(open("../gibilandia/ep05/tempos-ep05.json"))
m = lambda k, f=0.5: t[str(k)][0] + (t[str(k)][1] - t[str(k)][0]) * f
Q = [("c1", m(1)), ("porta1", m(3, .1)), ("porta2", m(5)), ("sala1", m(8)), ("sala2", m("clara_passa", .6)), ("sala3", m(11, .5)),
     ("rua1", m(12)), ("rua2", m(13, .3)), ("rua3", t["poste"][0] + 0.35), ("poste", m(15)), ("lixo", m(16)), ("vasos1", t["vasos"][0] + 0.9), ("vasos2", m(18)),
     ("q1", m(19)), ("q2", m("despeja", .5)), ("q3", m(23)), ("q4", m(25)),
     ("f1", t["canteiro"][0] + 0.2), ("f2", t["canteiro"][0] + 1.0), ("f3", t["canteiro"][1] - 0.5), ("muro", m(28)),
     ("final1", m(29, .45)), ("final2", m(29, .95)), ("fita", m(30)), ("perg1", t["claquete"][0] - 0.06), ("perg2", m(31))]
sel = sys.argv[1:] or [q[0] for q in Q]
args = []
for n, x in Q:
    if n in sel:
        args += [f"{x:.2f}", f"/studio/gibilandia/ep05/prints/zq_{n}.png"]
subprocess.run(["python3", "gibilandia_ep05_episodio.py", "x.mp4", "--quadro", *args], check=True)
