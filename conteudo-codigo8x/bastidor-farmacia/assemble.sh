#!/bin/bash
# Usage: S=<scratch dir> ./assemble.sh   (sem voz: música + efeitos)
set -e
ffmpeg -hide_banner -loglevel error -y -framerate 30 -i $S/out/o%05d.jpg -i $S/music.wav -i $S/sfx.wav -filter_complex \
"[1:a]volume=0.85[m];[2:a]volume=0.8[fx];[m][fx]amix=inputs=2:normalize=0:duration=longest,atrim=0:29.2,loudnorm=I=-14:TP=-1.5:LRA=11[a]" \
 -map 0:v -map "[a]" -c:v libx264 -preset medium -crf 20 -maxrate 7M -bufsize 14M -pix_fmt yuv420p -c:a aac -b:a 192k -ar 44100 -shortest -movflags +faststart bastidor-dinamico.mp4
ffmpeg -hide_banner -loglevel error -y -loop 1 -t 0.8 -framerate 30 -i capa-reels.png -f lavfi -t 0.8 -i anullsrc=r=44100:cl=stereo -i bastidor-dinamico.mp4 -filter_complex \
"[0:v]scale=1080:1920,format=yuv420p,setsar=1[c];[2:v]setsar=1[v];[2:a]aformat=channel_layouts=stereo[a2];[c][1:a][v][a2]concat=n=2:v=1:a=1[vv][aa]" \
 -map "[vv]" -map "[aa]" -c:v libx264 -preset medium -crf 20 -maxrate 7M -bufsize 14M -pix_fmt yuv420p -r 30 -c:a aac -b:a 192k -movflags +faststart bastidor-farmacia-final.mp4
ffprobe -v error -show_entries format=duration,size -of compact bastidor-farmacia-final.mp4
