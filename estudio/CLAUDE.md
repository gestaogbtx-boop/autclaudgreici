# Estúdio de vídeo

Pasta de produção de vídeos com aparência de cinema, no Windows. Meta: pelo menos
1 vídeo por dia (formato de referência: 23 cenas, cerca de 2 min 30 s) sem gastar
crédito pago.

## Regra principal: grátis primeiro

Gerar cada cena na opção gratuita que atende, nesta ordem:

1. **PC local, sem limite de cota**
   - Blender: cenário, objetos, câmera precisa, mesmo personagem ou lugar em várias cenas.
     Rodar por script: `blender --background --python cena.py`.
   - ComfyUI + modelo de vídeo aberto (Wan): pessoas e movimentos naturais.
     Depende da placa NVIDIA; conferir com `nvidia-smi`.
   - Voz: `scripts/voz.py` (edge-tts, grátis). Gera também a legenda `.srt`.
   - Montagem: `scripts/montar.py` (FFmpeg).
2. **Cotas gratuitas que renovam** (complemento, poucas cenas por dia)
   - Hugging Face, conta gratuita: 5 min de placa por dia (cerca de 2 a 5 clipes curtos).
3. **Créditos pagos ou limitados: só com aprovação do usuário, cena a cena**
   - vidIQ: MiniMax H3 = 60 créditos por clipe de 8 s; Veo 3.1 Lite = 80; Veo 3.1 = 640.
   - ElevenLabs (plano gratuito, 10 mil caracteres por mês): só para uma voz especial.
     A narração comum vai pelo edge-tts.
   - Picsart: 5 créditos que renovam; não usar para geração em série.

Antes de qualquer gasto pago, informar o preço e esperar o "sim" do usuário.
Consultar o saldo antes (vidIQ: `vidiq_balance`; ElevenLabs: `account_get_usage`;
Picsart: `picsart_balance`).

## Manter o mesmo estilo entre ferramentas

- Escrever um bloco fixo de estilo (lente, luz, paleta, textura, movimento de câmera)
  e repetir igual em todos os prompts.
- Preferir imagem primeiro e animação depois: gerar o quadro no estilo certo
  (Blender ou modelo de imagem) e animar a partir dele.
- Na montagem, usar `--cinema` para aplicar a mesma cor, faixas 2.39:1 e granulação
  em todas as cenas.

## Pastas

- `roteiro/` texto da narração e prompts das cenas
- `cenas/` clipes ou imagens na ordem: `01.mp4`, `02.mp4`, ...
- `audio/` narração, legenda e trilha
- `saida/` vídeo final

## Comandos

```
python scripts\voz.py roteiro\narracao.txt --saida audio\narracao.mp3
python scripts\voz.py --listar
python scripts\montar.py --cinema --musica audio\trilha.mp3 --legenda audio\narracao.srt
python scripts\montar.py --vertical
```

## Ainda falta configurar no PC

- Instalar Python, FFmpeg, Blender, edge-tts.
- Conferir a placa de vídeo e, se tiver memória suficiente (12 GB ou mais), instalar
  o ComfyUI portátil e o modelo Wan.
- Opcional: Blender MCP (projeto da comunidade) para controlar o Blender aberto na tela.
  Conferir o código antes de instalar.
- Testar `voz.py` (não foi testado na nuvem porque a rede bloqueava o servidor de vozes).
