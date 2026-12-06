#!/bin/bash
# uso: ./addcover.sh <ep> -> põe a capa nos primeiros 0,3 s (o vídeo ganha 0,3 s no início, áudio acompanha)
set -e; EP=$1; V=$EP/rabiscast-$EP.mp4; C=capa/capa-$EP-vertical.png; T=/tmp/cov_$EP.mp4
[ -f "$C" ] || { echo "sem capa $C"; exit 1; }
ffmpeg -y -loglevel error -i $V -loop 1 -framerate 30 -t 0.3 -i $C -f lavfi -t 0.3 -i anullsrc=r=48000:cl=stereo \
 -filter_complex "[1:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30,format=yuv420p[c];[0:v]setsar=1,fps=30,format=yuv420p[v];[2:a]aresample=48000[ca];[0:a]aresample=48000[va];[c][ca][v][va]concat=n=2:v=1:a=1[ov][oa]" \
 -map "[ov]" -map "[oa]" -c:v libx264 -pix_fmt yuv420p -crf 18 -preset medium -c:a aac -b:a 192k $T
mv $T $V; ffprobe -v error -show_entries format=duration -of csv=p=0 $V
