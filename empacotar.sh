#!/usr/bin/env bash
# Gera dist/studio-corte.zip (sem node_modules, sem projetos e sem vídeos de teste).
set -e
cd "$(dirname "$0")"
mkdir -p dist
rm -f dist/studio-corte.zip
zip -r -q dist/studio-corte.zip studio-corte \
  -x "studio-corte/node_modules/*" "studio-corte/projetos/*" "studio-corte/entrada/*" \
     "studio-corte/studio/.modelos/*" "studio-corte/.env" "*.DS_Store"
zip -q dist/studio-corte.zip studio-corte/projetos/.gitkeep studio-corte/entrada/.gitkeep
echo "Pronto: dist/studio-corte.zip ($(du -h dist/studio-corte.zip | cut -f1))"
