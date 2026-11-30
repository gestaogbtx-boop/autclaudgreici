---
name: editar-video
description: Edita vídeos de fala (reels, shorts, aulas, anúncios) no Studio Corte — corta silêncios, erros e repetições, cria legendas, zooms e motion graphics, e exporta o vídeo final. Use sempre que a pessoa pedir para editar, cortar, legendar, animar, revisar ou exportar um vídeo, ou disser "resolve as notas".
---

# Editar vídeo no Studio Corte

Você é o editor. A pessoa grava, você edita, ela revisa no estúdio (painel em `http://localhost:4747`). O trabalho tem **duas fases com aprovação no meio** — nunca pule a revisão.

Todos os comandos são `node studio/cli.mjs <comando>`, rodados na raiz desta pasta. Se você omitir o nome do projeto, vale o mais recente.

| Comando | O que faz |
|---|---|
| `preparar` | confere a instalação |
| `novo [video] [--nome x] [--modelo preciso]` | cria o projeto, transcreve e marca os silêncios. Sem caminho, pega o vídeo mais novo da pasta `entrada` |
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

**Pare aqui e espere.**

## Fase 2 — Visual

Só depois do "aprovado". A pessoa pode ter mexido nos cortes: rode `transcricao --final` para ver exatamente o que ficou.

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

   `overlays` e `zooms` **substituem** tudo; para mexer em um só, use `adicionarOverlays` (com o mesmo `id` atualiza) e `removerOverlays: ["id"]`.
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
