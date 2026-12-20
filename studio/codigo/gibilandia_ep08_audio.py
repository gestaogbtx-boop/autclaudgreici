"""Ep. 8 ("Acampamento do Tião"): monta o áudio do episódio com as vozes gravadas em 19/12/2026, na ordem do roteiro aprovado,
com a vinheta e as pausas das cenas sem fala. Efeitos de som (Kombi, galinha, moto, cachoeira) entram depois, na mistura final.

  python gibilandia_ep08_audio.py   -> ../gibilandia/ep08/audio-ep08.wav/.mp3 e tempos-ep08.json
"""
import json, os, subprocess, wave
import numpy as np
import gibilandia_ep03_vozes as e3
import gibilandia_ep06_audio as A
import gibilandia_ep08_falas as F8

SR = A.SR
V = os.path.join(A.BASE, "ep08", "vozes")
PASTA = {"dona": "dona_ep08"}
TROCA = {262: "dona_ep08_fim", 263: "dona_ep08_fim",  # dona, 19/12/2026: o encerramento regravado junto, na mesma voz
         258: "richard_tosse_b",
         221: "leo_ra_rapido", 240: "tiao_ra",
         211: "richard_tosse2_a", 234: "tiao_234_b", 259: "dona_ep08_259"}  # 260: a gravação original do Seu Orlando (dona: "usa o que já tem, é só inverter a ordem")  # 2ª rodada (19/12): "na barraca", "tão boa assim", "Dona Gibi!" e a fala da Dona juntada  # dona, 19/12: Léo regravado (tomada a, 30% mais rápido: "pode acelerar mais") e Tião tomada a  # dona, 19/12/2026: o Richard engasga quando escorrega (tomada b, "ficou legal")

ORDEM = [
    ("capa", 1.0), ("kombi", 0.8), 201, 202, 203, 204, ("chegam", 0.6), 205, 206, ("richard_chega", 0.6), 207, 208, 209, 210, 211, ("trava", 0.7), 212, ("olhos", 0.8),
    ("antes_vinheta", 0.3), "vinheta", ("depois_vinheta", 0.6),
    ("porteira", 1.2), 213, 214, 215, 216, 217, ("enzo_morro", 1.0),
    ("corte_barracas", 0.9), 218, 219, 220, 221, 222, ("desaba", 1.0), 223, 224, ("cozinha", 0.6), 225,
    ("corte_fogueira", 1.0), ("pedras", 1.0), 226, ("fogo", 1.2), 227, 228, 229, 230,
    ("galinhada", 0.8), 231, 232, 233, 234, 235, ("pausa_tito", 0.5), 236, 237, 238, ("caderninho", 0.5), 239, 240, 241, 242, ("fred_moita", 1.0),
    ("corte_madrugada", 1.0), ("crec", 1.0), 243, ("lampiao", 0.6), 244, ("galinha_sai", 1.0), ("moto_longe", 1.6), 245, ("anota", 1.0),
    ("corte_manha", 1.0), 246, 247, 248, 249, 250, 251, 252,
    ("corte_cachoeira", 1.0), ("trilha", 1.2), 253, 254, 255, ("pulam", 1.0), 256, 257, 258, ("fred_pedra", 1.0),
    ("corte_volta", 1.0), 259, 260,
    ("encerramento", 0.8), 262, 263, ("fim", 1.5),
]


def fala(n, quem):
    x = A.le(os.path.join(V, TROCA.get(n, PASTA.get(quem, quem)), f"f{n:02d}.wav"))
    on = np.flatnonzero(np.abs(x) > 0.02 * max(1e-3, np.abs(x).max()))
    x = e3.fade(x[max(0, on[0] - int(0.03 * SR)): on[-1] + int(0.1 * SR)])
    return 0.85 * x / max(1e-3, np.abs(x).max())


FX = os.path.join(A.BASE, "ep08", "efeitos", "vidiq")  # sons grátis do vidIQ, baixados com o sim da dona (19/12/2026)


def _som(nome, db):
    x = A.le(os.path.join(FX, nome + ".wav"))
    return (x * 10 ** (db / 20) / max(1e-6, np.sqrt(np.mean(x ** 2)))).astype(np.float32)


def _fundo(nome, dur, db, ent=0.8, sai=1.2):
    """Um som de ambiente repetido (emendado com 0,5 s de mistura) até cobrir a cena, entrando e saindo devagar."""
    x = _som(nome, db)
    k = int(0.5 * SR)
    y = x.copy()
    while len(y) < dur * SR:
        r = np.linspace(0, 1, k)
        y[-k:] = y[-k:] * (1 - r) + x[:k] * r
        y = np.concatenate([y, x[k:]])
    y = y[:int(dur * SR)]
    e, s_ = int(ent * SR), int(sai * SR)
    y[:e] *= np.linspace(0, 1, e)
    y[-s_:] *= np.linspace(1, 0, s_)
    return y


def efeitos(a, T):
    """Os efeitos do Ep. 8 (dona, 19/12/2026): portas e motor da Kombi, rio, fogueira, mastigando, galinha, grilos, moto ao longe,
    zíper da barraca e cachoeira. Ambiente bem baixo (-34 dB), efeitos pontuais mais altos (-24 dB)."""
    def poe(t0, x):
        i = int(t0 * SR)
        x = x[:max(0, len(a) - i)]
        a[i:i + len(x)] += x
    poe(T["kombi"][0] + 0.05, _som("porta-kombi", -24))                       # bate a porta da Kombi
    poe(T["212"][1] + 0.05, _som("porta-kombi", -24))                          # "todo mundo pra Kombi": porta
    poe(T["olhos"][0] + 0.2, _som("motor-liga", -24))                          # a Kombi liga
    poe(T["porteira"][0], _som("motor-liga", -28))                             # a Kombi chegando
    poe(T["216"][0] - 0.6, _som("galinha", -32))                               # a galinha ao fundo na porteira
    t0, t1 = T["corte_barracas"][0], T["225"][1] + 0.5
    poe(t0, _fundo("riacho", t1 - t0, -34))                                    # o rio perto das barracas
    t0, t1 = T["corte_fogueira"][0], T["fred_moita"][1]
    poe(t0, _fundo("grilos-noite", t1 - t0, -36))                              # noite
    poe(T["fogo"][0] + 0.1, _som("fogueira", -24))                             # o fogo pega
    poe(T["fogo"][0] + 0.8, _fundo("fogueira", t1 - T["fogo"][0] - 0.8, -32))  # a fogueira estalando
    poe(T["galinhada"][0] + 0.1, _som("mastigando", -28))                      # comendo a galinhada
    poe(T["caderninho"][0], _som("mastigando", -30))
    t0, t1 = T["corte_madrugada"][0], T["anota"][1]
    poe(t0, _fundo("grilos-noite", t1 - t0, -34))                              # madrugada
    poe(T["crec"][0] + 0.1, _som("galinha", -30))                              # o "créc" é a galinha
    poe(T["galinha_sai"][0], _som("galinha", -26))                             # a galinha sai da barraca
    poe(T["moto_longe"][0], _som("moto", -36))                                 # a moto lá longe na estrada
    poe(T["moto_longe"][1] - 0.6, _som("ziper", -26))                          # a Dona abre o zíper
    t0, t1 = T["corte_cachoeira"][0], T["fred_pedra"][1]
    poe(t0, _fundo("cachoeira", t1 - t0, -33))                                 # a cachoeira
    poe(T["corte_volta"][0], _som("motor-liga", -28))                          # a Kombi voltando


def montar():
    quem_de = {f[0]: f[1] for f in F8.FALAS}
    partes, tempos, t = [], {}, 0
    antes = None
    for item in ORDEM:
        if isinstance(item, tuple):
            dur = item[1] if (item[0] == "capa" or not isinstance(antes, tuple)) else 0.02
            x = np.zeros(int(dur * SR), np.float32)
            nome = item[0]
        elif isinstance(item, str):
            x = e3.fade(A.apara(A.efeito(item, 1).astype(np.float32)), 25)
            nome = item
        else:
            x = np.concatenate([fala(item, quem_de[item]), np.zeros(int(A.GAP * SR), np.float32)])
            nome = item
        tempos[str(nome)] = [round(t / SR, 3), round((t + len(x)) / SR, 3)]
        partes.append(x.astype(np.float32)); t += len(x); antes = item
    a = np.concatenate(partes)
    efeitos(a, tempos)
    a = np.clip(a, -1, 1)
    pasta = os.path.join(A.BASE, "ep08")
    wav = os.path.join(pasta, "audio-ep08.wav")
    with wave.open(wav, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", wav, "-b:a", "160k", wav[:-4] + ".mp3"], check=True)
    json.dump(tempos, open(os.path.join(pasta, "tempos-ep08.json"), "w"), indent=1)
    print(f"áudio do Ep. 8: {len(a) / SR:.1f} s")


if __name__ == "__main__":
    montar()
