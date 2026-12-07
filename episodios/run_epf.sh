#!/bin/bash
# uso: ./run_epf.sh <ep>  (versão file:// — sem servidor http): pops -> deixas -> áudio -> vídeo
set -e; EP=$1; cd "$(dirname "$0")"
N=$(python3 -c "import wave;w=wave.open('/home/user/shorts/$EP/voice.wav');print(int((w.getnframes()/w.getframerate()+0.6)*30))")
node popsf.js $EP $N /tmp/pops_$EP.json && python3 mkdeixas.py $EP && ./build_audio.sh $EP
S=/home/user/shorts/$EP; W=$S/work; D=$(cut -d' ' -f2 $W/dur.txt); N=$(python3 -c "print(int($D*30))")
rm -rf $S/frames; node render.js "file://$PWD/gibif.html?ep=$EP" $S/frames "0-$((N-1))" 720 1280 paper.png
ffmpeg -y -loglevel error -framerate 30 -i $S/frames/f%04d.jpg -i $W/mix.wav -c:v libx264 -pix_fmt yuv420p -crf 20 -preset medium -c:a aac -b:a 192k -af "loudnorm=I=-14:TP=-1.5:LRA=11,apad" -t $D $EP/rabiscast-$EP.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 $EP/rabiscast-$EP.mp4
