#!/bin/bash
# Usage: S=<scratch> ./splice.sh <new_start> <new_end>  -> $S/comb.mp4 (orig 0-25.9 + trecho novo + orig 37.0-fim)
set -e
cd $S
ffmpeg -loglevel error -y -i heygen.mp4 -i novo.mp4 -filter_complex \
"[0:v]trim=0:25.9,setpts=PTS-STARTPTS,fps=30[a];[0:a]atrim=0:25.9,asetpts=PTS-STARTPTS[aa];\
[1:v]trim=$1:$2,setpts=PTS-STARTPTS,fps=30[b];[1:a]atrim=$1:$2,asetpts=PTS-STARTPTS[ba];\
[0:v]trim=start=37.0,setpts=PTS-STARTPTS,fps=30[c];[0:a]atrim=start=37.0,asetpts=PTS-STARTPTS[ca];\
[a][aa][b][ba][c][ca]concat=n=3:v=1:a=1[v][au]" -map "[v]" -map "[au]" -c:v libx264 -crf 16 -preset fast -c:a pcm_s16le comb.mov
ffprobe -v error -show_entries format=duration -of csv=p=0 comb.mov
