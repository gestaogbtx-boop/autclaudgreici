# Guia do episódio (para o Claude Code ou para você)

Peça ao Claude Code (aberto nesta pasta, dentro do contêiner ou fora) algo como: "faça o episódio xx com este roteiro".
Fluxo: `narrar` → `preparar` (words.js; corrija à mão nomes que o Whisper errou) → escrever `segs.js`, `extra.json`, `mk.sh`
(modelo: `episodios/lk/`) → `capa` → `renderizar`.

## Motor "gibi" (episodios/)
`window.EPD={title,OUT,introEnd,segs:[{a,b,mode:'walk',layout:'L1|L2|L3|L4',panels:[{l,bg,t0,shake,draw:(t,t0,W,H)=>svg}]}]}`
- Cada seg cobre o intervalo a–b (segundos da narração) com 1–4 quadros; `draw` devolve SVG.
- Ajudantes: K(nome,x,y,escala,t,t0) personagem; CAP, BOX (textos); SFX; BURST; pop, numero, interro, clap, coroa, trofeu,
  grana, relogio, cubo, coracoes; IW(nome,t,t0,W,H,k,dx,dy) ilustrações em `IL.nome`.
- Regra de ouro do canal: **desenhe mais, escreva menos** (nada de quadro só de texto), música baixa (`mix.py` MUSICA_DB=-23).
- `extra.json`: efeitos nos tempos, ex.: `[{"f":"ding","a":[10.98,1568]},{"f":"thud","a":[8.76]}]` (thud/ding/whoosh/sting/buzz).
- Capa: cadastre o episódio no dicionário EPS de `episodios/capa/capa-ep.html`, variando o layout (`lay`) entre episódios;
  mantenha o conteúdo central (zona segura y≈280–1000 de 1280) por causa do corte do feed.
- Legenda do post: sem emoji, 3 hashtags, aviso de spoiler, chamada para comentar.
Veja `episodios/lk/` (segs.js, extra.json, mk.sh) como exemplo completo de 92 s.
