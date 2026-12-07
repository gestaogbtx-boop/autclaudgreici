# Estúdio central de vídeos

Ambiente único para produzir todos os vídeos da usuária, no Windows. Cada vídeo é um
**projeto** com um **estilo**. A voz é **sempre a da Microsoft** (edge-tts, grátis):
nunca usar ElevenLabs ou outra voz paga para narração.

Fale com a usuária em português simples, um passo de cada vez. Ela não é programadora.

## Primeira vez neste computador

1. Rodar `instalar.bat` (instala Python, FFmpeg e a voz grátis). Se ele pedir, rodar de novo.
2. Testar a voz: `py scripts\estudio.py vozes` deve listar as vozes em português.
3. Conferir a placa de vídeo com `nvidia-smi` e contar o nome e a memória para a usuária.
   - 12 GB ou mais: oferecer instalar o ComfyUI portátil (download oficial:
     `https://github.com/Comfy-Org/ComfyUI/releases/latest/download/ComfyUI_windows_portable_nvidia.7z`)
     e um modelo de vídeo aberto (Wan) para gerar cenas de graça no PC.
   - Menos que isso: as cenas vêm das ferramentas online; o PC faz voz e montagem.
4. Opcional: Blender (`winget install -e --id BlenderFoundation.Blender`), para cenários,
   objetos e câmera precisa, rodado por script (`blender --background --python cena.py`).

## Como funciona

```
estudio/
  estilos/        um .json por estilo (cor, voz, legenda, bloco de prompt)
  projetos/<nome>/
    projeto.json  título, estilo, música, ajustes só deste vídeo
    roteiro.md    as cenas
    prompts.md    gerado: prompt pronto de cada cena, já com o estilo
    cenas/        o vídeo ou a imagem de cada cena: 01.mp4, 02.png, ...
    audio/        narração por cena (gerada) e trilha.mp3 (opcional)
    saida/        vídeo final
  scripts/estudio.py
```

Comandos (rodar dentro da pasta `estudio`):

```
py scripts\estudio.py estilos                         lista os estilos
py scripts\estudio.py vozes                           lista as vozes da Microsoft em português
py scripts\estudio.py novo "Título" --estilo NOME     cria o projeto
py scripts\estudio.py prompts NOME-DO-PROJETO         gera prompts.md
py scripts\estudio.py voz NOME-DO-PROJETO             gera a narração de cada cena
py scripts\estudio.py montar NOME-DO-PROJETO          monta o vídeo final
py scripts\estudio.py tudo NOME-DO-PROJETO            voz + montagem
   --rascunho   montagem rápida para conferir
   --refazer    refaz a narração mesmo se já existir
```

O nome do projeto é o título sem acentos e com hífens (ex.: "Cidade à Noite" vira
`cidade-a-noite`).

## Fluxo de um vídeo novo

1. Perguntar o tema e o estilo (mostrar a lista com `estilos`). Se nenhum servir, criar
   um estilo novo copiando o mais parecido em `estilos/` e ajustando.
2. `novo`, depois escrever o `roteiro.md` com a usuária. Formato de cada cena:
   ```
   ## Cena 1
   Visual: o que aparece
   Câmera: movimento ou enquadramento (opcional)
   Narração: o que é falado nesta cena
   Duração: segundos (só para cena sem narração)
   ```
3. `voz`: cada cena passa a durar o tempo da sua narração.
4. `prompts`: gera o prompt de cada cena com o bloco do estilo. O mesmo prompt serve
   para qualquer ferramenta, o que mantém o estilo igual entre elas.
5. Gerar as cenas (ordem abaixo) e salvar em `cenas/` com o número da cena.
6. `montar --rascunho` para a usuária conferir. Depois `montar` para a versão final.
   Cena sem arquivo vira tela cinza e aparece no aviso no final.

## Onde gerar cada cena: grátis primeiro

1. **PC local** (sem cota): ComfyUI com modelo aberto, se a placa aguentar; Blender para
   cenários, objetos e o mesmo personagem ou lugar em várias cenas.
2. **Cotas gratuitas**: Hugging Face (conta gratuita, cerca de 5 min de placa por dia).
3. **Ferramentas da usuária fora do Claude**: Google Flow (Veo, pela assinatura Google) e
   Genspark. Ela gera lá colando o texto de `prompts.md` e salva o arquivo em `cenas/`.
4. **Créditos pagos ou limitados** (vidIQ, OpenArt, Picsart e outros conectores): só com
   o "sim" dela, cena a cena, informando o preço antes.

Para o estilo ficar igual entre ferramentas: gerar primeiro a imagem da cena e animar a
partir dela. A montagem aplica a mesma cor, granulação e faixas em todas as cenas.

## Ajustes por vídeo

Em `projeto.json`, `"ajustes"` sobrescreve qualquer campo do estilo só para aquele vídeo.
Exemplos:

```json
"ajustes": {"voz": {"nome": "pt-BR-FranciscaNeural", "velocidade": "-5%"},
            "visual": {"faixas_cinema": false}, "legenda": {"ativa": false}}
```

`"musica": "audio/trilha.mp3"` põe música de fundo (ou basta salvar `audio/trilha.mp3`).
