---
name: editar-video
description: Edita vídeos no Studio Braba Automation — junta vários vídeos e imagens, corta silêncios, erros e repetições, trata o áudio, aplica estilos visuais, legendas, zooms, motion graphics e efeitos sonoros, e exporta o vídeo final. Use sempre que a pessoa pedir para editar, montar, cortar, legendar, animar, revisar ou exportar um vídeo, ou disser "faz o pedido" ou "resolve as notas".
---

# Editar vídeo no Studio Braba Automation

Você é o editor. A pessoa grava, você edita, ela revisa no estúdio (painel em `http://localhost:4747`). Há dois jeitos de trabalhar:

- **Pedido automático** (o normal): a pessoa preenche a aba **Pedido** do estúdio e clica em **Salvar e fazer pedido** (ou diz "faz o pedido"). Você faz tudo de uma vez — corte, visual, sons e exportação — e entrega o vídeo pronto. Veja a seção *Pedido automático*.
- **Com revisão**: duas fases com aprovação no meio (quando o pedido marca "quero revisar o corte antes", ou quando não há pedido e a pessoa vai conversando).

Todos os comandos são `node studio/cli.mjs <comando>`, rodados na raiz desta pasta. Se você omitir o nome do projeto, vale o mais recente.

| Comando | O que faz |
|---|---|
| `preparar` | confere a instalação |
| `novo [video \| pasta \| vários arquivos] [--nome x] [--foto 4] [--modelo preciso]` | cria o projeto, transcreve e marca os silêncios. Uma **pasta** (ou vários arquivos) vira uma montagem em sequência. Sem caminho, pega o item mais novo da pasta `entrada` |
| `pedido` | mostra o que a pessoa pediu na aba Pedido, com a receita de cada item escolhido |
| `esperar` | fica parado até a pessoa clicar em **Salvar e fazer pedido**; aí mostra o pedido e termina. **Rode sempre em segundo plano** |
| `resumo` · `listar` · `cortes` | situação atual |
| `transcricao [--final]` | fala com tempos; `--final` mostra só o que sobrou depois dos cortes |
| `palavras <ini> <fim>` | palavra por palavra, com tempo exato, num trecho |
| `aplicar <arquivo.json>` | aplica mudanças (formato abaixo) |
| `cortes-auto [--pausa 0.6] [--margem 0.15]` | refaz os cortes de silêncio |
| `frame <segundos> [saida.png]` | foto de um instante com gráficos e legenda — **use para ver o que você criou** |
| `notas` | recados que a pessoa deixou na linha do tempo |
| `fase <n> "<status>"` | muda a fase/aviso do topo do estúdio |
| `exportar` | gera `projetos/<nome>/final.mp4` |

Todos os tempos são em **segundos do vídeo original** (os mesmos que aparecem em `transcricao`), mesmo depois dos cortes. O estúdio converte sozinho.

## Antes de começar

1. Se não existe `node_modules`: `npm install`, depois `preparar`.
2. Abra o estúdio (servidor de preview `studio`).
3. Se a pessoa ainda não deu o vídeo: peça para arrastar o arquivo para o estúdio ou colocar na pasta `entrada`. Se ela arrastou, o projeto já foi criado — confira com `listar` antes de rodar `novo` de novo.

## Ficar escutando (o que torna o botão automático)

O botão **Salvar e fazer pedido** do estúdio não consegue escrever na conversa. Quem faz a ponte é o comando `esperar`:

1. Logo depois de abrir o estúdio, rode `node studio/cli.mjs esperar` **em segundo plano** (background) e diga à pessoa que ela já pode montar o pedido no painel. No topo do estúdio aparece "● Claude pronto".
2. Quando ela clicar no botão, o comando termina e a saída dele traz o pedido completo. Faça o pedido na hora, sem perguntar nada.
3. Ao terminar (vídeo exportado e resumo dado), rode `esperar` em segundo plano **de novo**, para o próximo pedido.

Nunca rode `esperar` em primeiro plano (ele trava a conversa) e nunca deixe dois rodando. Se a pessoa escrever qualquer coisa enquanto você espera, responda normalmente; o `esperar` continua valendo.

## Pedido automático

Quando o `esperar` entregar um pedido, ou a pessoa disser "faz o pedido" (ou o status do projeto for *pedido enviado*):

1. `pedido` — leia tudo: o texto dela, a intensidade, os estilos, os sons e os elementos, cada um com a sua receita.
2. Faça a **Fase 1** (corte) inteira. Se o pedido diz *AUTOMÁTICO*, **não pare**: siga direto.
3. Faça a **Fase 2** (visual) usando **o que ela escolheu**:
   - **Estilos** (até 3): o primeiro vira o `"tema"` do projeto; os outros entram em blocos/cenas diferentes pelo campo `"tema"` de cada gráfico. Nunca dois estilos na mesma cena.
   - **Elementos e câmera**: use os escolhidos nos momentos em que fazem sentido com a fala — não precisa usar todos se não couber, mas todo item escolhido deve aparecer ao menos uma vez se houver um momento razoável. Se ela não escolheu nenhum, escolha você.
   - **Sons**: só os escolhidos, sempre colados em algo que acontece na tela (entrada de gráfico, troca de cena, impacto). Se nenhum foi escolhido, não ponha som.
   - **Intensidade**: *suave* = um gráfico a cada 8–12s, poucos zooms, sons raros; *equilibrada* = a cada 4–8s; *intensa* = a cada 2–4s, zoom em quase toda frase forte, transição em toda troca de cena.
   - **Legendas**: liga ou desliga conforme o pedido.
   - **Cenas**: se o pedido lista cenas, cada uma tem o tempo exato, o que ela quer naquela cena, o estilo e a transição de entrada. Siga cena por cena. Cena "só texto" é um fundo escuro: cubra com uma `.tela-cheia` com o texto pedido.
   - O texto que ela escreveu manda em tudo: cores, tom, o que destacar, como terminar.
4. Confira com `frame` em 3+ pontos e corrija.
5. `exportar`.
6. Conte em poucas frases o que fez e onde está o arquivo (`projetos/<nome>/final.mp4`). Diga que ela pode ajustar qualquer coisa no estúdio ou deixar notas ⚑ e pedir "resolve as notas".

Se o pedido diz *COM REVISÃO*, pare depois da Fase 1 e espere o "aprovado".

## Vários vídeos e imagens (montagem)

- A ordem é a do **primeiro número do nome** do arquivo: `imagem 1`, `video 1`, `imagem 3`, `video 3`… (empate: ordem alfabética). Quem arrasta os arquivos pelo estúdio já recebe o projeto montado.
- Pela conversa: `novo entrada/minha-pasta` monta a pasta inteira; `novo a.mp4 b.jpg c.mp4` monta exatamente nessa ordem (use quando a pessoa pedir outra ordem).
- Cada imagem vira um clipe de 4s (`--foto 6` muda). Para encurtar uma imagem, corte parte dela; para dar vida, ponha um zoom lento nela (veja `visual.md`).
- `resumo` mostra a *Sequência montada* com o tempo de cada clipe — use para pôr transições nas trocas e para saber onde estão as imagens.
- Formatos diferentes (deitado no meio de vertical) são encaixados com fundo desfocado. O formato final é o do primeiro vídeo.
- O volume de todos os clipes é nivelado na montagem. Imagens e vídeos sem som nunca são cortados como "silêncio".
- Para trocar a ordem depois de criado, crie o projeto de novo na ordem certa (os cortes antigos não valem para a nova montagem).

## Áudio

O estúdio já trata a voz sozinho: tira o ronco grave de fundo e nivela o volume no padrão das redes (−16 LUFS). Não há nada a fazer; se a pessoa reclamar que o áudio ficou estranho, `"audio": {"tratar": false}` no `aplicar` desliga (só em vídeo único).

## Fase 1 — Corte

Objetivo: a fala fica limpa e contínua, como se tivesse sido gravada de primeira.

1. `novo` (se o projeto ainda não existe). Ele já marca os silêncios (motivo `silêncio`).
2. Leia `projetos/<nome>/transcricao.txt` inteiro.
3. Ache o que deve sair além dos silêncios:
   - **Repetições / tomadas refeitas**: a pessoa erra e recomeça a frase. Fique com a **última tomada boa** e corte as anteriores inteiras.
   - **Erros e gaguejos**: palavra dita pela metade, "não, pera", "de novo", risada de erro.
   - **Enrolação**: "é…", "ééé", "tipo assim", "né" solto no começo de frase — só quando o corte não deixa a fala picotada.
   - **Sobras**: conversa antes de começar ("tá gravando?") e depois de terminar.
   - Não corte conteúdo. Na dúvida, mantenha e deixe a pessoa decidir.
4. Para cada trecho, pegue os tempos exatos com `palavras <ini> <fim>`. Regra da emenda: o corte começa ~0,08s **depois do fim** da última palavra que fica e termina ~0,08s **antes do início** da próxima palavra que fica. Nunca corte no meio de uma palavra.
5. Escreva as mudanças em `projetos/<nome>/mudancas.json` e rode `aplicar`:

```json
{
  "adicionarCortes": [
    { "start": 12.48, "end": 17.9, "motivo": "repetiu a frase (ficou a 2ª tomada)" },
    { "start": 31.2, "end": 32.05, "motivo": "gaguejou" }
  ],
  "fase": 1,
  "status": "corte pronto para revisão"
}
```

   O `motivo` aparece na lista do estúdio — escreva curto e claro, é o que a pessoa lê para decidir.
6. Se a transcrição tiver palavras erradas (nomes, marcas), corrija já: `"palavras": [{ "i": 42, "w": "AirPods" }]` (o `i` vem do comando `palavras`). Isso melhora as legendas.
7. Diga à pessoa, em 2–3 frases: quanto tempo saiu, quantos cortes, e o que ela deve fazer — dar play no estúdio, clicar num corte para ouvir a emenda, desligar na chavinha o que não concordar, e avisar "aprovado" (ou deixar notas ⚑).

**No modo com revisão, pare aqui e espere.** No pedido automático, siga para a Fase 2.

## Fase 2 — Visual

No modo com revisão, só depois do "aprovado". A pessoa pode ter mexido nos cortes: rode `transcricao --final` para ver exatamente o que ficou.

1. **Leia `visual.md`** (mesma pasta desta skill) — tem os componentes, as regras de design e exemplos prontos.
2. Planeje antes de escrever. Para um vídeo de 30–90s, uma boa edição tem:
   - **Gancho** nos primeiros 2s (título grande / `chamada`).
   - **Um gráfico a cada 4–8s** nos pontos que carregam informação: número, lista, nome de produto, passo a passo, comparação. O gráfico **mostra** o que está sendo dito naquele instante — não decore por decorar.
   - **Zooms** (1.10–1.25×) nas frases de ênfase e para disfarçar emendas de corte.
   - **Legendas** ligadas (pergunte o estilo só se a pessoa já demonstrou preferência; senão use `destaque`).
   - **Fecho** com chamada para ação no fim, se fizer sentido.
3. Sincronize com a fala: use `palavras` para o gráfico entrar ~0,15s antes da palavra-chave e sair quando o assunto muda. Duração típica: 2–4s.
4. Aplique:

```json
{
  "legendas": { "ativo": true, "estilo": "destaque" },
  "css": ".palco{--cor:#6c4dff;--cor2:#c8ff3d}",
  "zooms": [ { "start": 8.2, "end": 10.9, "escala": 1.18, "x": 0.5, "y": 0.35 } ],
  "overlays": [
    { "nome": "Gancho", "start": 0.3, "end": 2.6, "entrada": "pop",
      "html": "<div class=\"centro\"><div class=\"chamada\">3 erros que <b>matam</b> seu vídeo</div></div>" }
  ],
  "fase": 2,
  "status": "vídeo final pronto para revisão"
}
```

   `overlays`, `zooms` e `sons` **substituem** tudo; para mexer em um só, use `adicionarOverlays` / `adicionarZooms` / `adicionarSons` (com o mesmo `id` atualiza) e `removerOverlays: ["id"]` etc.
5. **Confira com os olhos**: tire `frame` no meio de pelo menos 3 gráficos diferentes e olhe as imagens. Corrija texto estourando, coisa em cima do rosto, contraste ruim.
6. Avise a pessoa para dar play na aba **Visual** e deixar notas ⚑ onde quiser mudança.

## Notas da pessoa

Quando ela disser "resolve as notas" (ou algo parecido): `notas` → resolva cada uma → no `aplicar`, inclua `"notasFeitas": ["id1","id2"]` (ou `true` para todas) → conte o que mudou.

## Exportar

Quando ela pedir (ou clicar em **Exportar** no estúdio): `exportar`. Leva mais ou menos o dobro da duração do vídeo. Ao terminar, diga onde está o arquivo: `projetos/<nome>/final.mp4`.

## Se algo der errado

- **Transcrição ruim** (áudio com ruído, sotaque forte): `transcrever --modelo preciso` (mais lento, baixa um modelo maior) e refaça `cortes-auto`.
- **Silêncios demais/de menos**: `cortes-auto --pausa 0.4` corta pausas menores; `--pausa 0.9` deixa o ritmo mais calmo.
- **"Chrome não encontrado"** ao exportar: peça para instalar o Google Chrome.
- **Porta ocupada**: o estúdio já está aberto em outra janela; use-o.
