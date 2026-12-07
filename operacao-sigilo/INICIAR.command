#!/usr/bin/env bash
cd "$(dirname "$0")"
command -v python3 >/dev/null || { echo "Instale o Python 3 (python.org) e abra de novo."; exit 1; }
[ -f .instalado ] || { python3 -m pip install -r requirements.txt && echo ok > .instalado; }
python3 app.py
