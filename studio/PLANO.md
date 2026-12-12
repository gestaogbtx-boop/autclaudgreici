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

## Caminho escolhido: Hugging Face (gratuito, sem créditos)
Testado em 12/12/2026, tudo pelo conector do Hugging Face:
- **Imagem base:** Z-Image Turbo, 720x1280.
- **Reestilização:** FLUX.1 Kontext dev. Manteve pose e composição (teste: massinha).
- **Vídeo:** Wan 2.2 de imagem para vídeo, clipes de 3,5 a 5 s.

Limite: a conta gratuita do Hugging Face tem uma cota diária de GPU. Os 10 estilos podem levar alguns dias, gerando um lote por dia.
Pra baixar os arquivos e montar o vídeo aqui, a sessão precisa liberar os endereços `*.hf.space` usados (hoje estão bloqueados).

## Outros caminhos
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

Sobre o FLUX Kontext dev: a licença não permite usar o modelo comercialmente, mas libera o uso comercial das imagens geradas. Vale confirmar na licença da Black Forest Labs antes de monetizar.

## Andamento (12/12/2026)
- Prontos pelo Hugging Face: pixel art, PlayStation 2, história em quadrinhos, Lego e massinha (mais o vídeo de teste em massinha).
- Faltam: recorte de papel, anime dos anos 90, animação 3D, cartaz antigo e maquete em miniatura. A cota gratuita acabou e volta em cerca de 24 h.
- O PC tem placa NVIDIA MX450 de 2 GB: não roda os modelos. Geração segue pelo Hugging Face, um lote por dia. O PC serve só pra gravar a voz (Aoede).
- O clipe de teste em massinha expirou no Hugging Face: gerar de novo junto com os outros vídeos.
