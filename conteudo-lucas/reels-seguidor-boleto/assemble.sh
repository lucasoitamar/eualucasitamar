#!/bin/bash
# Usage: S=<scratch dir> ./assemble.sh   (sem capa no início: o gancho começa no quadro 0)
set -e
ffmpeg -hide_banner -loglevel error -y -framerate 30 -i $S/out/o%05d.jpg -i $S/voice_clean.wav -i $S/music.wav -i $S/sfx.wav -filter_complex \
"[2:a]volume=0.80,equalizer=f=1200:t=q:w=1:g=3[m];[1:a]asplit[v1][v2];[m][v2]sidechaincompress=threshold=0.08:ratio=2.5:attack=30:release=500[md];[3:a]volume=0.55[fx];[v1][md][fx]amix=inputs=3:normalize=0:duration=first,volume=0.95,alimiter=limit=0.95,aformat=channel_layouts=stereo[a]" \
 -map 0:v -map "[a]" -c:v libx264 -preset medium -crf 20 -maxrate 7M -bufsize 14M -pix_fmt yuv420p -c:a aac -b:a 192k -ar 44100 -movflags +faststart reels-seguidor-boleto-final.mp4
ffprobe -v error -show_entries format=duration,size -of compact reels-seguidor-boleto-final.mp4
