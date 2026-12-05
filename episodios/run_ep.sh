#!/bin/bash
# uso: ./run_ep.sh <ep>   (pops -> deixas -> áudio -> vídeo)
set -e; EP=$1
N=$(python3 -c "import wave;w=wave.open('/home/user/shorts/$EP/voice.wav');print(int((w.getnframes()/w.getframerate()+0.6)*30))")
node pops.js $EP $N /tmp/pops_$EP.json && python3 mkdeixas.py $EP && ./build_audio.sh $EP && ./build_video.sh $EP
