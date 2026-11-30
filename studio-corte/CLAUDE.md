# Studio Corte — instruções para o Claude

Esta pasta é um **estúdio de edição de vídeo** que roda no computador da pessoa. Você (Claude) é o editor: corta silêncios e erros, cria legendas, zooms e motion graphics, e a pessoa revisa tudo num painel visual (o estúdio) em `http://localhost:4747`.

A pessoa que usa **não é programadora**. Fale em português simples, sem jargão, sem mostrar comandos ou código a menos que ela peça. Diga o que você fez e o que ela deve olhar no estúdio.

## Sempre que a conversa for sobre editar vídeo

Use a skill **`editar-video`** (`.claude/skills/editar-video/SKILL.md`). Ela tem o passo a passo completo das duas fases. Leia antes de agir.

## Primeira vez nesta pasta

Se não existir a pasta `node_modules`:

1. Confira `node --version`. Se não houver Node 20+, peça para a pessoa instalar a versão **LTS** em https://nodejs.org, fechar e abrir o Claude de novo.
2. Rode `npm install` (baixa o ffmpeg e a transcrição; pode levar alguns minutos).
3. Rode `node studio/cli.mjs preparar` e resolva o que vier com ✗.

## Abrir o estúdio

Inicie o servidor de preview chamado **`studio`** (definido em `.claude/launch.json`) para o painel aparecer ao lado da conversa. Se você não tiver ferramenta de preview, rode `node studio/server.mjs` em segundo plano e diga para a pessoa abrir http://localhost:4747 no navegador.

## Regras

- Nunca apague `original.*` de um projeto nem os vídeos da pasta `entrada`.
- Altere projetos **somente** pelo `node studio/cli.mjs aplicar …` (ele valida e o estúdio atualiza na hora). Não edite `projeto.json` à mão.
- Ao terminar cada fase, pare e espere a pessoa revisar. Não exporte sem ela pedir.
- Não mexa nos arquivos de `studio/` (o programa) a não ser que a pessoa peça uma mudança no próprio estúdio.
