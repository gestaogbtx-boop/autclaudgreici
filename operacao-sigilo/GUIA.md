# Operação Sigilo — gerador local de vídeos (voz grátis da Microsoft)

Gera o vídeo vertical 9:16 completo no seu computador: narração (voz neural grátis da Microsoft, via `edge-tts`),
animação na identidade da marca, legenda cinética, trilha + efeitos, final padrão e capa nos primeiros 0,3 s.
Não precisa de conta nem de chave. Precisa só de internet na hora de gerar a voz.

## Instalar (uma vez)
- **Windows:** dê dois cliques em `instalar.bat` (instala Python, ffmpeg e as bibliotecas). Feche e abra de novo.
- **Mac/Linux:** instale o ffmpeg e rode `./instalar.sh`.

## Gerar um vídeo
1. Copie `roteiros/exemplo-colonial.txt`, renomeie e troque o texto.
2. Windows: arraste o `.txt` em cima do `gerar.bat`.  Mac/Linux: `python3 gerar.py roteiros/seu-roteiro.txt`
3. O vídeo sai na pasta como `<tema>-FINAL.mp4` (~2 min por vídeo de 1 min 40 s, depende do PC).

Opções: `--so-voz` (só a narração, para ouvir antes) · `--voz pt-BR-FranciscaNeural` · `--velocidade +5%` · `--sem-final` · `--teste` (sem internet).

Vozes pt-BR grátis: `pt-BR-AntonioNeural` (masculina, padrão), `pt-BR-FranciscaNeural`, `pt-BR-ThalitaNeural`.
Ver todas: `python -m edge_tts --list-voices`

## Formato do roteiro
```
# titulo: Nome do vídeo
# tema: nome-do-arquivo
# voz: pt-BR-AntonioNeural
# capa_titulo: Oleoduto parado          (texto grande da capa)
# capa_faixa: Ransomware • Maio/2021
# capa_topo: Dossiê • 2021
# capa_carimbo: Resgate pago
# capa_rodape: Colonial Pipeline

## data :: 7|MAIO 2021 :: redbold,zoom,push,top,slam     (cena :: texto do desenho :: estilo — os 2 últimos são opcionais)
*7 de maio de 2021*
uma empresa desliga | o _próprio oleoduto_
```
- Cada linha abaixo de `##` é **uma legenda** (máx. 2 linhas na tela) **e** um trecho de fala. O tempo vem da própria voz, então a legenda sempre sincroniza.
- `*palavra*` = destaque creme/azul · `_palavra_` = destaque vermelho · `|` = quebra de linha na legenda.
- Para a voz falar diferente do que aparece (siglas, números): `legenda => fala`.  Ex.: `R$ 4,3 bi => quatro vírgula três bilhões de reais`
- Comentário: linha começando com `//`.

## Cenas disponíveis (`## nome :: texto do desenho`)
| cena | texto do desenho |
|---|---|
| `data` | `24|NOVEMBRO 2026` (dia\|mês) |
| `numero` | `30 MIL|CADASTROS` (vários: separe por `;`) |
| `carimbo` | `TÍTULO|CARIMBO` |
| `cadeia` | `A>B>C>D` (fluxo) |
| `estados` | `72|MANDADOS` |
| `dicas` | `DICA 1;DICA 2;DICA 3` |
| `scan` | `TEXTO DA VARREDURA` |
| `moedas` | `75 BITCOINS` |
| `oleoduto`, `resgate`, `autent`, `postos`, `pendrive`, `zeroday`, `centrifuga`, `espalha`, `deposito`, `vaga` | ilustrações prontas (sem texto) |
| `pastas` | cena "arquivos" (2 legendas) — use antes do CTA |
| `cta2` | final "segue o Operação Sigilo" (4 legendas, como no exemplo) |

Estilo (opcional, 5 itens): fundo `noir|redbold|blueprint|split|datarain|radar`, transição `glitch|zoom|flash|punch`,
câmera `push|pan|pull|rot`, texto `top|bottom`, animação `slam|pop|slide|drop`. Sem estilo, o gerador alterna sozinho.

## Observações
- Cada cena dura o tempo da fala (mínimo 2,6 s). Cenas muito curtas podem ficar corridas: junte linhas.
- O final padrão da marca (`audio/final-padrao-fixos.mp4`) é anexado automaticamente; os 0,3 s iniciais são a capa.
- Conferir fatos e fontes do roteiro é sempre com você — o gerador só monta o vídeo.
