#!/usr/bin/env bash
# Gera dist/studio-braba-automation.zip (sem node_modules, sem projetos e sem vídeos de teste).
set -e
cd "$(dirname "$0")"
mkdir -p dist
rm -f dist/studio-braba-automation.zip
zip -r -q dist/studio-braba-automation.zip studio-braba-automation \
  -x "studio-braba-automation/node_modules/*" "studio-braba-automation/projetos/*" "studio-braba-automation/entrada/*" \
     "studio-braba-automation/studio/.modelos/*" "studio-braba-automation/.env" "*.DS_Store"
zip -q dist/studio-braba-automation.zip studio-braba-automation/projetos/.gitkeep studio-braba-automation/entrada/.gitkeep
echo "Pronto: dist/studio-braba-automation.zip ($(du -h dist/studio-braba-automation.zip | cut -f1))"
