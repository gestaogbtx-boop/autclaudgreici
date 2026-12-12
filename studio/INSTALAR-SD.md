# Stable Diffusion no PC (grátis, sem limite)

Placa: NVIDIA MX450 com 2 GB. Funciona com o modelo SD 1.5 no modo de pouca memória, com cerca de 1 a 3 minutos por imagem. Vídeo não dá.

## 1. Instalar o ComfyUI (versão portátil para Windows)
1. Abra a página de versões do ComfyUI no GitHub (github.com/comfyanonymous/ComfyUI → Releases).
2. Baixe o arquivo **portable para NVIDIA** (termina em `.7z`).
3. Extraia com o 7-Zip (grátis) numa pasta curta, por exemplo `C:\ComfyUI`.

## 2. Baixar um modelo SD 1.5 (cerca de 2 GB)
1. Baixe um modelo SD 1.5 em `.safetensors`. Um bom para desenho e cartoon é o **DreamShaper 8**, que está no Civitai e no Hugging Face.
2. Coloque o arquivo em `C:\ComfyUI\ComfyUI\models\checkpoints`.

## 3. Ligar o modo de pouca memória
1. Na pasta do ComfyUI, clique com o botão direito em `run_nvidia_gpu.bat` → Editar.
2. No fim da linha que começa com `.\python_embeded\python.exe`, acrescente ` --lowvram`.
3. Salve e dê dois cliques no arquivo. Se aparecer erro de memória, troque `--lowvram` por `--novram`.

## 4. Gerar
1. O navegador abre em `http://127.0.0.1:8188`.
2. No quadro **Load Checkpoint**, escolha o DreamShaper.
3. No quadro de texto de cima (positivo), cole o prompt do estilo (está na página Studio de estilos). No de baixo (negativo): `text, watermark, blurry, extra limbs`.
4. Em **Empty Latent Image**, use 512 x 768 (vertical).
5. Clique em **Queue** (ou **Run**).

## Pra manter o mesmo desenho
Use a imagem base: arraste a imagem para a tela, ligue **Load Image** → **VAE Encode** → no lugar do Empty Latent, e no **KSampler** use **denoise** entre 0,5 e 0,65. Quanto menor, mais parecido com a base.
