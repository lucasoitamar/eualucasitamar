# python3 audio.py <pasta do anúncio com cfg.json>  -> sfx.wav (usa os efeitos do reels pet shop)
import numpy as np,wave,sys,json
D=sys.argv[1]; C=json.load(open(D+'/cfg.json'))
exec(open("../reels-heygen-petshop/sfx.py").read().split("W=whoosh(0.5)")[0].replace("TOTAL=23.9","TOTAL=C['total']"))
W=whoosh(0.5)
for c in C['cuts'][1:]: add(W,max(0,c-.12),.75)
for a,k in C['els']:
    if k=='pop': add(pop(),a,.8)
    if k=='up': add(pop(1200),a+.05,.6)
    if k=='stamp': add(hit(),a,.7)
    if k=='pulse': add(chime(),a,.6)
add(hit(),0,.45)
out=np.clip(out,-1,1)[:int(SR*C['total'])]
w=wave.open(D+'/sfx.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes()); w.close()
