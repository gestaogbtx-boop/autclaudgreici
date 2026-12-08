# Estúdio Rabiscast: tudo que o pipeline precisa (Node + Chromium, Python, ffmpeg, Whisper, edge-tts)
FROM node:22-bookworm
ENV DEBIAN_FRONTEND=noninteractive PIP_BREAK_SYSTEM_PACKAGES=1 PIP_NO_CACHE_DIR=1
RUN apt-get update && apt-get install -y --no-install-recommends python3 python3-pip ffmpeg fonts-inter fontconfig git ca-certificates \
 && rm -rf /var/lib/apt/lists/*
RUN npm i -g playwright@1.49.1 && npx playwright install --with-deps chromium
ENV NODE_PATH=/usr/local/lib/node_modules
RUN pip install numpy faster-whisper edge-tts pillow piper-tts
# baixa o modelo de transcrição uma vez só (fica dentro da imagem)
RUN python3 -c "from faster_whisper import WhisperModel; WhisperModel('small', compute_type='int8')"
# voz offline e ilimitada (Piper, pt-BR)
RUN mkdir -p /opt/piper && cd /opt/piper && for f in pt_BR-faber-medium.onnx pt_BR-faber-medium.onnx.json; do curl -fsSL -o $f https://huggingface.co/rhasspy/piper-voices/resolve/main/pt/pt_BR/faber/medium/$f; done
# os scripts do projeto usam estes caminhos fixos
RUN mkdir -p /home/user/autclaudgreici /home/user/shorts
ENV PATH=/home/user/autclaudgreici/estudio/bin:$PATH
WORKDIR /home/user/autclaudgreici/episodios
CMD ["bash"]
