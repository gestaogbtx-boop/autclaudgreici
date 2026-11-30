#!/usr/bin/env bash
# Gera os zips de venda em dist/ (sem node_modules, sem projetos e sem vídeos de teste).
set -e
cd "$(dirname "$0")"
mkdir -p dist
for P in studio-braba-automation studio-braba-cenas; do
  rm -f "dist/$P.zip"
  zip -r -q "dist/$P.zip" "$P" \
    -x "$P/node_modules" "$P/node_modules/*" "$P/projetos/*" "$P/entrada/*" "$P/studio/.modelos/*" "$P/studio/public/sons/*" "$P/.env" "*.DS_Store"
  zip -q "dist/$P.zip" "$P/projetos/.gitkeep" "$P/entrada/.gitkeep"
  echo "Pronto: dist/$P.zip ($(du -h "dist/$P.zip" | cut -f1))"
done
