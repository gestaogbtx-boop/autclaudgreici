# Studio Corte — estúdio de edição para o Claude desktop

Produto: uma pasta que o comprador abre no aplicativo do Claude (aba Code). O Claude vira o editor e opera um estúdio local (linha do tempo + preview) em `http://localhost:4747`.

- `studio-corte/` — **o produto** (é isso que vai dentro do zip)
  - `LEIA-ME.md` — manual do comprador
  - `CLAUDE.md` + `.claude/skills/editar-video/` — as instruções que fazem o Claude saber editar
  - `.claude/launch.json` — faz o painel do estúdio abrir dentro do Claude
  - `studio/` — o programa (servidor, interface, exportação)
- `empacotar.sh` — gera `dist/studio-corte.zip` pronto para vender

## Gerar o arquivo de venda

```bash
./empacotar.sh
```

## Personalizar a marca

- Nome e logo: `studio-corte/studio/public/index.html` (cabeçalho) e `LEIA-ME.md`
- Cores da interface: variáveis no topo de `studio-corte/studio/public/app.css`
- Estilo padrão dos gráficos: `studio-corte/studio/public/componentes.css`
- "Jeito de editar" (ritmo dos cortes, quantidade de gráficos): `studio-corte/.claude/skills/editar-video/SKILL.md` e `visual.md`

## Testar na sua máquina

Abra a pasta `studio-corte` no Claude desktop (aba Code) e escreva "prepara o estúdio".
