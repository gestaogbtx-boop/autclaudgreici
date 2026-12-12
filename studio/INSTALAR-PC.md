# Rodar o Studio de estilos no PC (sem limite diário)

## 1. Conferir a placa de vídeo
No PowerShell, rode:

```
nvidia-smi --query-gpu=name,memory.total --format=csv
```

- **12 GB ou mais:** dá pra rodar imagens e vídeos.
- **8 GB:** dá pra rodar imagens. O vídeo só funciona no modelo menor (Wan 2.2 5B), devagar.
- **O comando não existe:** o PC não tem placa NVIDIA. Siga com o Hugging Face, que tem uma cota gratuita por dia.

## 2. Deixar o Claude da nuvem usar o PC
O computador **AGreici-GbTx** já aparece no Remote Control, mas as pastas dele não estão liberadas para sessões na nuvem. Pra liberar:
1. Atualize o app Claude para desktop (no Windows, só as versões novas servem pastas para a nuvem).
2. Em Configurações → Claude Code → Remote Control, confira se as sessões na nuvem podem rodar comandos nesse computador.
3. Crie e compartilhe uma pasta nova pro estúdio, por exemplo `Documentos\studio-estilos`.

Se não der certo, faça tudo numa sessão do Claude Code aberta no próprio PC, colando o pedido do passo 3.

## 3. Pedido para a sessão no PC
```
Instale o ComfyUI Desktop neste PC (confirme comigo antes de instalar).
Depois baixe pelo ComfyUI:
- FLUX.1 Kontext dev (fp8), para reestilizar imagens mantendo a composição;
- Wan 2.2 de imagem para vídeo (14B fp8 se a placa tiver 16 GB ou mais; 5B se tiver menos), para animar.
Teste com uma imagem: reestilize em massinha e anime 3 segundos.
Os prompts dos 10 estilos estão em studio/index.html, no array S.
```

## Espaço em disco
Reserve de 60 a 80 GB livres.
