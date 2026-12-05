#!/bin/bash
# uso: ./build_audio.sh <ep>   (precisa de /home/user/shorts/<ep>/voice.wav e <ep>/deixas.json)
set -e; EP=$1; W=/home/user/shorts/$EP/work; mkdir -p $W
VD=$(python3 -c "import wave;w=wave.open('/home/user/shorts/$EP/voice.wav');print(w.getnframes()/w.getframerate())")
D=$(python3 -c "print(round($VD+0.6,2))"); echo "dur $D" > $W/dur.txt
python3 audio.py $D $W $EP/deixas.json
python3 mix.py /home/user/shorts/$EP/voice.wav $W/music.wav $W/sfx.wav $W/crowd.wav $W/mix.wav
echo $D
