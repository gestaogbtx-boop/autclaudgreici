"""Opções de capa do Ep. 5 estilo jornal (ideia da dona, 16/12/2026): fundo preto, cinza e branco."""
import os
from PIL import Image
import gibilandia_ep04_capa as c4
T = "O que tem no saco preto?"
OP = (((28, 28, 32), (74, 74, 82)), ((60, 60, 66), (150, 150, 156)), ((150, 150, 156), (236, 236, 236)))
folha = Image.new("RGB", (1920, 360))
for k, cor in enumerate(OP):
    folha.paste(c4.capa("jornal", cor, numero=5, titulo=T).convert("RGB").resize((640, 360), Image.LANCZOS), (k * 640, 0))
folha.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "gibilandia", "ep05", "capas", "opcoes-capa-ep05-preto-e-branco.png"))
