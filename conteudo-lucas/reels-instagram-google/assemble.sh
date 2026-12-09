#!/bin/bash
# Usage: S=<scratch dir> ./assemble.sh
set -e
ffmpeg -hide_banner -loglevel error -y -framerate 30 -i $S/out/o%05d.jpg -i $S/voice_clean.wav -i $S/music.wav -i $S/sfx.wav -filter_complex \
"[2:a]volume=0.20[m];[1:a]asplit[v1][v2];[m][v2]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=450[md];[3:a]volume=0.55[fx];[v1][md][fx]amix=inputs=3:normalize=0:duration=first,alimiter=limit=0.95[a]" \
 -map 0:v -map "[a]" -c:v libx264 -preset medium -crf 20 -maxrate 7M -bufsize 14M -pix_fmt yuv420p -c:a aac -b:a 192k -ar 44100 -movflags +faststart reels-instagram-google-dinamico.mp4
ffmpeg -hide_banner -loglevel error -y -loop 1 -t 0.8 -framerate 30 -i capa-reels.png -f lavfi -t 0.8 -i anullsrc=r=44100:cl=stereo -i reels-instagram-google-dinamico.mp4 -filter_complex \
"[0:v]scale=1080:1920,format=yuv420p,setsar=1[c];[2:v]setsar=1[v];[2:a]aformat=channel_layouts=stereo[a2];[c][1:a][v][a2]concat=n=2:v=1:a=1[vv][aa]" \
 -map "[vv]" -map "[aa]" -c:v libx264 -preset medium -crf 20 -maxrate 7M -bufsize 14M -pix_fmt yuv420p -r 30 -c:a aac -b:a 192k -movflags +faststart reels-instagram-google-final.mp4
ffprobe -v error -show_entries format=duration,size -of compact reels-instagram-google-final.mp4
