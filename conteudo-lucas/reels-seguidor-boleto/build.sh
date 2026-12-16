#!/bin/bash
# Usage: S=<scratch> ./build.sh   (precisa de $S/heygen.mp4 e $S/novo.mp4)
set -e
P=$(pwd); SP=$(dirname $S)
cd $SP && python3 tr.py wm/model $S/novo.mp4 $S/tr_novo.json > /dev/null
read A B <<< $(python3 -c "import json;w=[x for s in json.load(open('$S/tr_novo.json')) for x in s['words']];print(max(0,w[0][0]-0.08),w[-1][1]+0.35)")
cd $P && ./splice.sh $A $B
cd $S && ffmpeg -loglevel error -y -i comb.mov -vn -ac 1 -ar 44100 voice.wav
ffmpeg -loglevel error -y -i voice.wav -af "highpass=f=80,afftdn=nr=14:nf=-32:tn=1,equalizer=f=3500:t=q:w=1.2:g=2,loudnorm=I=-14:TP=-1.5:LRA=11" -ar 44100 -ac 1 voice_clean.wav
rm -rf src out; mkdir -p src out; ffmpeg -loglevel error -y -i comb.mov -q:v 3 src/f%05d.jpg
cd $SP && python3 tr.py wm/model $S/comb.mov $P/transcript.json > /dev/null
cd $P && python3 - <<PY
import json
D=round(($B)-($A)-11.1,2)
W=[w for s in json.load(open('transcript.json')) for w in s['words']]
def find(cond,after):
    for a,b,t in W:
        if a>=after and cond(t.strip().lower()): return round(a,2)
F1=find(lambda t:'trezentos' in t or t=='350',25.9)
F2=find(lambda t:'quinhentos' in t or t=='545',F1+0.5)
F3=find(lambda t:t.startswith('mil') or t.startswith('1.317') or t=='1317',F2+0.5)
F4=find(lambda t:'pagou' in t,F3+0.5)
json.dump({"D":D,"F1":F1,"F2":F2,"F3":F3,"F4":F4},open('params.json','w'))
print("params",D,F1,F2,F3,F4)
PY
sed -i "s/^END=.*/END=round(58.0+$(python3 -c "import json;print(json.load(open('params.json'))['D'])"),2)/" timeline.py && python3 timeline.py > /dev/null
read D F1 F2 F3 F4 <<< $(python3 -c "import json;p=json.load(open('params.json'));print(p['D'],p['F1'],p['F2'],p['F3'],p['F4'])")
python3 sfx.py $S/sfx.wav $D $F1 $F2 $F3 $F4 && python3 music.py $S/music.wav $D
N=$(ls $S/src | wc -l); Q=$(( (N+3)/4 ))
for i in 0 1 2 3; do node render_dyn.js range $((i*Q)) $(( (i+1)*Q < N ? (i+1)*Q : N )) > $S/r$i.log 2>&1 & done; wait
./assemble.sh
