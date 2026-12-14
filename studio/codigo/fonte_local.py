"""Acha o arquivo de fonte: primeiro em studio/fontes/ (funciona no Windows), senão no caminho antigo do Linux."""
import os

PASTA_FONTES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fontes")


def fonte(caminho):
    local = os.path.join(PASTA_FONTES, os.path.basename(caminho))
    return local if os.path.exists(local) else caminho
