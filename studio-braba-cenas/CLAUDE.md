# Studio Braba Cenas — instruções para o Claude

Esta pasta é um **estúdio de edição de vídeo** que roda no computador da pessoa. Você (Claude) é o editor: junta vários vídeos e imagens, corta silêncios e erros, trata o áudio, aplica estilos visuais, legendas, zooms, motion graphics e efeitos sonoros. A pessoa monta o vídeo cena por cena e faz o pedido num painel visual (o estúdio) em `http://localhost:4748`; depois revisa no editor (`/editor.html`).

A pessoa que usa **não é programadora**. Fale em português simples, sem jargão, sem mostrar comandos ou código a menos que ela peça. Diga o que você fez e o que ela deve olhar no estúdio.

## Sempre que a conversa for sobre editar vídeo

Use a skill **`editar-video`** (`.claude/skills/editar-video/SKILL.md`). Ela tem o passo a passo completo das duas fases. Leia antes de agir.

## Primeira vez nesta pasta

Se não existir a pasta `node_modules`:

1. Confira `node --version`. Se não houver Node 20+, peça para a pessoa instalar a versão **LTS** em https://nodejs.org, fechar e abrir o Claude de novo.
2. Rode `npm install` (baixa o ffmpeg e a transcrição; pode levar alguns minutos).
3. Rode `node studio/cli.mjs preparar` e resolva o que vier com ✗.

## Abrir o estúdio

Inicie o servidor de preview chamado **`studio`** (definido em `.claude/launch.json`) para o painel aparecer ao lado da conversa. **Em seguida, rode `node studio/cli.mjs esperar` em segundo plano** — é isso que faz o botão "Salvar e fazer pedido" do painel chamar você automaticamente (detalhes na skill, seção *Ficar escutando*). Se você não tiver ferramenta de preview, rode `node studio/server.mjs` em segundo plano e diga para a pessoa abrir http://localhost:4748 no navegador.

## Regras

- Nunca apague `original.*` de um projeto nem os vídeos da pasta `entrada`.
- Altere projetos **somente** pelo `node studio/cli.mjs aplicar …` (ele valida e o estúdio atualiza na hora). Não edite `projeto.json` à mão.
- Se a pessoa disser "faz o pedido", siga o **Pedido automático** da skill: faça tudo e exporte sem parar (a não ser que o pedido peça revisão). Sem pedido, pare ao fim de cada fase e não exporte sem ela pedir.
- Não mexa nos arquivos de `studio/` (o programa) a não ser que a pessoa peça uma mudança no próprio estúdio.
