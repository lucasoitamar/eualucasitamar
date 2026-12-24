#!/bin/bash
# S=<scratch>/k ./montar.sh <anuncio>  (precisa de $S/<anuncio>/{s.mov,src,out,cfg.json})
set -e
A=$1; D=$S/$A; T=$(python3 -c "import json;print(json.load(open('$D/cfg.json'))['total'])")
python3 audio.py $D; python3 ../reels-seguidor-boleto/music.py $D/music.wav $(python3 -c "print($T-58.2)") >/dev/null
ffmpeg -v error -y -framerate 30 -i $D/out/o%05d.jpg -i $D/s.mov -i $D/music.wav -i $D/sfx.wav -filter_complex "[1:a]apad,atrim=0:$T,asplit[v1][v2];[2:a]volume=0.55[m];[m][v2]sidechaincompress=threshold=0.06:ratio=3:attack=30:release=500[md];[3:a]volume=0.4[fx];[v1][md][fx]amix=inputs=3:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=44100,aformat=channel_layouts=stereo[a]" -map 0:v -map "[a]" -t $T -c:v libx264 -preset medium -crf 20 -maxrate 7M -bufsize 14M -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart anuncio-$A.mp4
