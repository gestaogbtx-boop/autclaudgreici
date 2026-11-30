# Studio Braba Cenas

Seu editor de vídeo com inteligência artificial, rodando no seu computador.
Você manda os vídeos e imagens, escolhe os estilos e escreve o que quer. O Claude junta tudo, corta silêncios e erros, ajusta o áudio, aplica legendas, animações e efeitos sonoros — e entrega o vídeo pronto, que você ainda pode ajustar numa linha do tempo.

## O que você precisa (uma vez só)

1. **Aplicativo do Claude para computador** (Mac ou Windows), com um plano pago — baixe em https://claude.ai/download
2. **Node.js** versão LTS — baixe em https://nodejs.org e instale clicando em "avançar" até o fim
3. **Google Chrome** instalado (ou o Edge, que já vem no Windows)

## Como instalar

1. Descompacte esta pasta em um lugar fácil (por exemplo, em **Documentos**).
2. Abra o aplicativo do Claude e vá na aba **Code**.
3. Clique para escolher uma pasta e selecione a pasta **studio-braba-cenas**.
4. Escreva para o Claude:

   > prepara o estúdio

   Ele instala o que falta e abre o painel do estúdio ao lado da conversa. Quando ele pedir permissão para rodar comandos, pode autorizar. A primeira vez demora alguns minutos.

## Como criar um vídeo

O estúdio abre no **montador de cenas**. Siga os passos da esquerda:

1. **Cenas** — escolha quantas cenas o vídeo tem e coloque uma imagem ou um vídeo em cada uma (clique na cena, ou arraste os arquivos). Em cada cena você pode:
   - escrever o que quer que aconteça ali (“título forte”, “zoom no produto”, “mostra o preço”);
   - definir quantos segundos uma imagem fica na tela;
   - escolher como a cena entra (corte seco, flash, cortina…) e o estilo dela;
   - mudar a ordem com as setas ← →.

   Cena sem arquivo vira uma tela só com o texto que você escrever. Clique numa cena para ver no celular ao lado.
2. **Estilo** — até 3 estilos visuais (passe o mouse para ver a prévia).
3. **Sons** — clique para ouvir e escolher os efeitos sonoros.
4. **Efeitos** — textos, elementos e movimentos de câmera que podem aparecer.
5. **Pedido** — nome do vídeo e, com as suas palavras, como ele deve ficar.

Depois clique em **Criar vídeo automático**.

Se na lateral estiver escrito **● Claude pronto para receber**, ele começa sozinho: junta as cenas, tira pausas e erros, ajusta o áudio, aplica estilos, legendas, animações e sons, e exporta. O vídeo pronto fica em `projetos/nome-do-video/final.mp4`.

Se estiver escrito **○ Claude não está escutando**, escreva para ele: **faz o pedido** (ou **abre o estúdio**, para ele voltar a escutar).

## Como ajustar depois

Clique no vídeo em **Meus vídeos** (na lateral) para abrir o editor com a linha do tempo:

- **Corte**: aperte ▶, clique em um corte para ouvir a emenda, desligue na chavinha o que não quiser, arraste as bordas vermelhas, ou use **✂ Cortar** para criar um corte seu.
- **Legendas**: troque o estilo, a posição e as cores; clique numa palavra para corrigir.
- **Visual**: clique num gráfico para mudar texto, tempo, tamanho, estilo ou som, e arraste no vídeo para mover. **+ Som aqui** coloca um efeito sonoro no ponto em que o vídeo está.
- Quer que o Claude mude algo? Pare no ponto, clique em **⚑ Nota**, escreva o recado e depois diga: **resolve as notas**.
- Clique em **Exportar** para gerar o vídeo de novo.

Prefere aprovar o corte antes das animações? No passo Pedido, ligue **Quero revisar o corte antes**.

## Pedidos que funcionam bem

- "Deixa os cortes mais secos" / "deixa mais respiro entre as frases"
- "Usa as cores da minha marca: roxo #6c4dff e verde limão"
- "Coloca um título forte nos 2 primeiros segundos"
- "Tira as legendas" / "legenda estilo karaokê, mais para baixo"
- "Menos gráficos, só nos números"
- "Coloca essa foto do produto quando eu falo dele" (ponha a imagem na pasta `midia` do projeto)

## Dúvidas comuns

**O painel do estúdio não apareceu.** Escreva "abre o estúdio". Você também pode abrir http://localhost:4748 no Chrome.

**A transcrição errou palavras.** Na aba **Legendas**, clique na palavra e corrija. Ou peça: "refaz a transcrição no modo preciso".

**Meus vídeos vão para a internet?** Não. O vídeo fica no seu computador; a transcrição e a exportação são feitas na sua máquina. O Claude lê apenas o texto falado para decidir os cortes.

**Atalhos:** espaço = tocar/pausar · ← → = quadro a quadro · Delete = apagar o selecionado · Ctrl/⌘+Z = desfazer · Ctrl/⌘+rolagem = zoom da linha do tempo.
