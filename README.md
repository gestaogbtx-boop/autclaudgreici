# Studio Braba Automation — estúdio de edição para o Claude desktop

Produto: uma pasta que o comprador abre no aplicativo do Claude (aba Code). O Claude vira o editor e opera um estúdio local (linha do tempo + preview) em `http://localhost:4747`.

- `studio-braba-automation/` — **o produto** (é isso que vai dentro do zip)
  - `LEIA-ME.md` — manual do comprador
  - `CLAUDE.md` + `.claude/skills/editar-video/` — as instruções que fazem o Claude saber editar
  - `.claude/launch.json` — faz o painel do estúdio abrir dentro do Claude
  - `studio/` — o programa (servidor, interface, exportação)
- `empacotar.sh` — gera `dist/studio-braba-automation.zip` pronto para vender

## Gerar o arquivo de venda

```bash
./empacotar.sh
```

## Personalizar a marca

- Nome e logo: `studio-braba-automation/studio/public/index.html` (cabeçalho), `studio/public/logo.png` e `LEIA-ME.md`
- Cores da interface: variáveis no topo de `studio-braba-automation/studio/public/app.css`
- Estilos visuais, elementos e transições: `studio-braba-automation/studio/public/componentes.css`
- O que aparece na aba Pedido (e a receita que o Claude segue para cada item): `studio-braba-automation/studio/public/catalogo.js`
- Efeitos sonoros (sintetizados pelo próprio programa): `studio-braba-automation/studio/lib/sons.mjs`
- "Jeito de editar" (ritmo dos cortes, quantidade de gráficos): `studio-braba-automation/.claude/skills/editar-video/SKILL.md` e `visual.md`

## Testar na sua máquina

Abra a pasta `studio-braba-automation` no Claude desktop (aba Code) e escreva "prepara o estúdio".
