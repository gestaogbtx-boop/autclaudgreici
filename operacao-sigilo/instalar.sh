#!/usr/bin/env bash
# Instalador (Mac/Linux). Requer Python 3 e ffmpeg (brew install ffmpeg | sudo apt install ffmpeg)
set -e
command -v ffmpeg >/dev/null || { echo "Instale o ffmpeg primeiro (brew install ffmpeg / sudo apt install ffmpeg)"; exit 1; }
python3 -m pip install -r requirements.txt
echo "Pronto. Use: python3 gerar.py roteiros/exemplo-colonial.txt"
