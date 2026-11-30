# Guia do visual (Fase 2)

Os gráficos são **HTML + CSS** desenhados por cima do vídeo. O mesmo código roda no preview e na exportação, então o que aparece no estúdio é o que sai no vídeo.

## O palco

- O palco tem o tamanho final do vídeo: **1080×1920** em vídeo vertical (1920×1080 em horizontal). Use `px`.
- Rosto costuma ocupar de 15% a 50% da altura. **Não cubra o rosto**: prefira `.baixo` e `.meio-baixo`; use `.centro` só para ganchos curtos e telas cheias.
- Margens seguras: nada importante a menos de 90px das laterais, 200px do topo e 320px do rodapé (a interface do Instagram/TikTok cobre isso).
- Tema: troque as cores no campo `css` do projeto — `.palco{--cor:#6c4dff;--cor2:#c8ff3d}`. `--cor` é a cor principal, `--cor2` o destaque (grifo e palavras fortes). Escolha cores que combinem com a roupa/cenário/marca da pessoa. Pode trocar `--fonte` também (só fontes do sistema, ou importe uma do Google Fonts com `@import` no `css`).

## Campos de um gráfico

```json
{ "id": "opcional", "nome": "aparece na linha do tempo", "start": 12.3, "end": 15.1,
  "entrada": "sobe | pop | fade | esq | dir | zoom | nenhuma",
  "saida": "fade | desce | pop | nenhuma",
  "legenda": "esconder (padrão) | manter | 40  ← número = move a legenda para essa altura % enquanto o gráfico aparece",
  "x": 0, "y": 0, "escala": 1,
  "html": "..." }
```

A entrada e a saída do gráfico inteiro são automáticas. Para animar as peças de dentro, use as classes abaixo.

## Componentes prontos

**Posição** (elemento de fora): `.centro` `.topo` `.baixo` `.meio-baixo`

**Card**: `.card` (branco) · `.card.escuro` · `.card.cor` · `.card.estreito` · `.card.centrado`

**Texto**: `.kicker` (rótulo pequeno) · `.titulo` (`.g` grande, `.p` pequeno) · `.sub` · `.cor-t` (pinta com a cor) · `.grifo` (marca-texto animado) · `.numero` (`.m` médio) · `.selo` (pílula; `.claro`)

**Listas e medidas**: `ul.lista` (`.check` para ✓) · `.bolinha` (número dentro de círculo) · `.linha` (lado a lado) · `.barra` com `<i></i>` dentro e `style="--v:70%"`

**Sem card**: `.chamada` (texto gigante com contorno; `<b>` pinta de destaque) · `.terco` com `.nome` e `.cargo` (crédito de nome)

**Tela cheia**: `.tela-cheia` (`.clara`) — cobre o vídeo inteiro; ótimo para separar blocos, mostrar um número ou um print.

**Vivos**: `.onda` com 10–16 `<i></i>` (barras de áudio) · `.pulsa` · `.seta`

**Imagem**: `<img class="foto" src="midia/arquivo.png">` — os arquivos ficam em `projetos/<nome>/midia/`. Peça prints/logos/fotos de produto para a pessoa quando ajudarem; não invente imagens.

**B-roll**: `<video src="midia/clipe.mp4" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover"></video>` (sem som; use `data-inicio="2"` para começar do segundo 2 do clipe).

**Número que conta**: `<span class="numero" data-conta="1500" data-pre="R$ " data-pos="" data-casas="0" data-dur="1.2"></span>`

## Animar as peças

- `.a-sobe` `.a-pop` `.a-fade` `.a-esq` `.a-dir` — cada peça entra com esse efeito.
- Atraso: `style="--d:.4s"`.
- **`.cascata`** no pai: os filhos entram um depois do outro (ajuste com `style="--passo:.15s;--d0:.2s"`). É o que dá cara de motion profissional — use sempre que houver 2+ peças.
- Pode escrever `@keyframes` próprios no `css` do projeto ou num `<style>` dentro do `html`. Qualquer animação CSS funciona e fica sincronizada. Use `animation-fill-mode: both`.
- **Não use** `transition`, `setTimeout`, JavaScript nem `backdrop-filter` — não saem na exportação.

## Exemplos

Passo numerado:
```html
<div class="baixo"><div class="card cascata">
  <div class="linha a-sobe"><div class="bolinha">1</div><div class="titulo p">Grave em pé, perto da janela</div></div>
  <div class="sub a-sobe">Luz de frente, nunca de costas</div>
</div></div>
```

Número de impacto:
```html
<div class="meio-baixo"><div class="card centrado estreito cascata">
  <div class="kicker a-fade">Em 30 dias</div>
  <div class="numero a-pop" data-conta="47" data-pos="%"></div>
  <div class="sub a-sobe">mais alcance</div>
</div></div>
```

Lista que vai aparecendo:
```html
<div class="baixo"><div class="card escuro">
  <div class="kicker">Você precisa de</div>
  <ul class="lista check cascata" style="--passo:.35s">
    <li class="a-esq">Celular</li><li class="a-esq">Luz natural</li><li class="a-esq">Um bom roteiro</li>
  </ul>
</div></div>
```

Comparação antes/depois:
```html
<div class="baixo"><div class="linha cascata" style="gap:24px">
  <div class="card estreito centrado a-esq" style="width:400px"><div class="kicker" style="color:#999">Antes</div><div class="numero m" style="color:#999">6h</div></div>
  <div class="card cor estreito centrado a-dir" style="width:400px"><div class="kicker">Depois</div><div class="numero m" style="color:#fff">15min</div></div>
</div></div>
```

Tela cheia de transição:
```html
<div class="tela-cheia cascata">
  <div class="selo a-pop">Parte 2</div>
  <div class="titulo g a-sobe">Agora o que <span class="cor-t">ninguém</span> te conta</div>
</div>
```

## Zooms

`{ "start", "end", "escala": 1.15, "x": 0.5, "y": 0.35, "rampa": 0.25 }` — `x`/`y` é o ponto de foco (0–1; o rosto costuma estar em y≈0.35). `rampa: 0` dá o zoom seco (corte de câmera), bom logo depois de uma emenda. Não sobreponha dois zooms. Alterne trechos com e sem zoom; zoom em tudo cansa.

## Legendas

`{ "ativo": true, "estilo": "destaque | caixa | karaoke | palavra | simples | limpa", "posicao": 70, "tamanho": 76, "cor": "#ffffff", "destaque": "#ffd60a", "maiusculas": true, "maxPalavras": 3 }`

Enquanto um gráfico aparece, a legenda some (padrão) para não brigar com ele. Se o gráfico é pequeno e está longe, use `"legenda": "manter"`.

## Música (opcional)

Se a pessoa colocar uma trilha em `midia/`: `"musica": { "arquivo": "midia/trilha.mp3", "volume": 0.1 }`. Ela entra só na exportação.

## Checklist antes de entregar

- [ ] `frame` em 3+ gráficos: texto cabe, nada cobre o rosto, contraste bom.
- [ ] Nenhum gráfico com menos de 1,5s na tela nem mais de 6s.
- [ ] Cores e estilo consistentes do início ao fim.
- [ ] Texto dos gráficos curto (até ~6 palavras por linha) e sem erro de português.
