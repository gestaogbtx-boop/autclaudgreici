# Plano: os 10 estilos com o mesmo desenho

Objetivo: a mesma cena (mesma pose, mesmo enquadramento, mesmos personagens e objetos) em 10 estilos, animada, com voz em off e montada num vídeo vertical 9:16.

## Como chegar no "mesmo desenho"
O segredo não é gerar 10 imagens do zero: é gerar **uma imagem base** e **reestilizar essa mesma imagem** 10 vezes.
O editor de imagem recebe a base e muda só o estilo, mantendo pose, enquadramento e posição de cada coisa.

## Etapas
1. **Imagem base (9:16).** A cena com os personagens. Use os personagens do canal, se já existirem, ou crie um novo.
   Não copiamos a imagem do outro criador: a cena é nossa, os estilos são os mesmos.
2. **10 reestilizações.** Cada estilo usa o prompt do Studio sobre a imagem base.
   Revisão numa folha de contato com as 10 imagens lado a lado. Refaço as que fugirem da pose.
3. **Animação.** Cada imagem vira um clipe de 5 s com o mesmo movimento (o pulo, o gato saltando, o balão subindo).
4. **Voz em off.** Eu escrevo o roteiro e a versão para o ElevenLabs v3. Você gera e me manda o MP3.
5. **Montagem.** Eu junto os 10 clipes no ritmo da voz, com o nome de cada estilo na tela, música e efeitos a 50% da voz, e exporto o MP4 em 1080x1920.

## Onde gerar (escolha um)
| Caminho | Custo | O que precisa |
|---|---|---|
| **No seu computador** | Zero por geração | Placa NVIDIA com 12 GB ou mais de VRAM (ideal 16 a 24 GB). Num Mac com chip M e 32 GB ou mais, as imagens funcionam, mas o vídeo fica muito lento |
| **OpenArt** | Cerca de 350 créditos (imagem a 10 e vídeo a 25 por estilo) | Comprar créditos (hoje há 40) |
| **Misto** | Imagens no computador, vídeos no OpenArt | Os dois |

## Instalação no computador (se for esse o caminho)
1. **App Claude para desktop** com o Remote Control ligado, compartilhando uma pasta de trabalho (ex.: `Documentos/studio`). Assim eu rodo tudo na sua máquina.
2. **ComfyUI Desktop**, o programa que roda os modelos.
3. **Modelos**, que eu baixo pelo ComfyUI depois de conectado:
   - **Qwen-Image-Edit**, pra reestilizar a imagem base (licença Apache 2.0, dá pra usar em canal monetizado);
   - **Wan 2.2**, pra transformar imagem em vídeo (Apache 2.0).
4. Espaço livre em disco: uns 60 a 80 GB.

Evitar o FLUX Kontext dev, que tem licença não comercial.
