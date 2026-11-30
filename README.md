# Studio Braba Automation — estúdio de edição para o Claude desktop

Produto: uma pasta que o comprador abre no aplicativo do Claude (aba Code). O Claude vira o editor e opera um estúdio local (linha do tempo + preview) em `http://localhost:4747`.

São **dois produtos** com o mesmo motor e layouts diferentes:

- `studio-braba-automation/` — abre no editor com linha do tempo; o pedido é uma aba (porta 4747)
- `studio-braba-cenas/` — abre num montador de cenas passo a passo; o editor fica em `/editor.html` (porta 4748)

Dentro de cada um:

  - `LEIA-ME.md` — manual do comprador
  - `CLAUDE.md` + `.claude/skills/editar-video/` — as instruções que fazem o Claude saber editar
  - `.claude/launch.json` — faz o painel do estúdio abrir dentro do Claude
  - `studio/` — o programa (servidor, interface, exportação)
- `empacotar.sh` — gera os dois zips em `dist/`, prontos para vender

O motor (`studio/lib`, `palco.js`, `componentes.css`, `catalogo.js`, `tempo.js`, `cli.mjs`) é igual nos dois: uma correção feita em um deve ser copiada para o outro.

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
