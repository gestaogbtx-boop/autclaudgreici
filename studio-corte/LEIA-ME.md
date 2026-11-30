# Studio Corte

Seu editor de vídeo com inteligência artificial, rodando no seu computador.
Você grava, o Claude corta os silêncios e os erros, coloca legendas, zooms e animações — e você revisa tudo numa linha do tempo antes de exportar.

## O que você precisa (uma vez só)

1. **Aplicativo do Claude para computador** (Mac ou Windows), com um plano pago — baixe em https://claude.ai/download
2. **Node.js** versão LTS — baixe em https://nodejs.org e instale clicando em "avançar" até o fim
3. **Google Chrome** instalado (ou o Edge, que já vem no Windows)

## Como instalar

1. Descompacte esta pasta em um lugar fácil (por exemplo, em **Documentos**).
2. Abra o aplicativo do Claude e vá na aba **Code**.
3. Clique para escolher uma pasta e selecione a pasta **studio-corte**.
4. Escreva para o Claude:

   > prepara o estúdio

   Ele instala o que falta e abre o painel do estúdio ao lado da conversa. Quando ele pedir permissão para rodar comandos, pode autorizar. A primeira vez demora alguns minutos.

## Como editar um vídeo

1. **Arraste o vídeo** para o painel do estúdio (ou coloque o arquivo na pasta `entrada`).
2. Escreva:

   > edita esse vídeo

3. **Fase 1 — Corte.** O Claude tira silêncios, erros e repetições. No estúdio:
   - aperte ▶ para assistir como ficou;
   - clique em um corte da lista para ouvir a emenda;
   - desligue na chavinha os cortes que você não quer;
   - arraste as bordas vermelhas para ajustar;
   - use **✂ Cortar** e arraste na linha do tempo para criar um corte seu.

   Quando estiver bom, escreva: **aprovado, pode fazer o visual**.

4. **Fase 2 — Visual.** O Claude cria legendas, zooms e os gráficos animados. No estúdio, aba **Visual**:
   - clique em um gráfico para mudar o texto, o tempo ou o tamanho, e arraste no vídeo para mover;
   - quer que o Claude mude algo? Pare o vídeo no ponto, clique em **⚑ Nota**, escreva o recado e depois diga: **resolve as notas**.

5. Clique em **Exportar**. O vídeo final fica em `projetos/nome-do-video/final.mp4`.

## Pedidos que funcionam bem

- "Deixa os cortes mais secos" / "deixa mais respiro entre as frases"
- "Usa as cores da minha marca: roxo #6c4dff e verde limão"
- "Coloca um título forte nos 2 primeiros segundos"
- "Tira as legendas" / "legenda estilo karaokê, mais para baixo"
- "Menos gráficos, só nos números"
- "Coloca essa foto do produto quando eu falo dele" (ponha a imagem na pasta `midia` do projeto)

## Dúvidas comuns

**O painel do estúdio não apareceu.** Escreva "abre o estúdio". Você também pode abrir http://localhost:4747 no Chrome.

**A transcrição errou palavras.** Na aba **Legendas**, clique na palavra e corrija. Ou peça: "refaz a transcrição no modo preciso".

**Meus vídeos vão para a internet?** Não. O vídeo fica no seu computador; a transcrição e a exportação são feitas na sua máquina. O Claude lê apenas o texto falado para decidir os cortes.

**Atalhos:** espaço = tocar/pausar · ← → = quadro a quadro · Delete = apagar o selecionado · Ctrl/⌘+Z = desfazer · Ctrl/⌘+rolagem = zoom da linha do tempo.
