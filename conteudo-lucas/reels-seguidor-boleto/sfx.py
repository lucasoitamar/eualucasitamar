import numpy as np, wave, sys
src=open("../reels-heygen-petshop/sfx.py").read().split("W=whoosh(0.5)")[0].replace("TOTAL=23.9","TOTAL=58.2+float(sys.argv[2])")
D,F1,F2,F3,F4=map(float,sys.argv[2:7])
sh=lambda x:x+D if x>=37 else x
_add=None
exec(src)
_a=add
def add(sig,at,g=1.0): _a(sig,sh(at),g)
W=whoosh(0.5)
# gancho: boleto cai, contador, carimbo
import os,subprocess
R=os.environ.get("RISER")
if R:  # riser que sobe ate o carimbo (0.9s) e corta seco logo depois
    r=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-ss","1.62","-t","0.98","-i",R,"-ac","1","-ar",str(SR),"-f","s16le","-"],capture_output=True).stdout,np.int16).astype(float)/32768
    r*=np.minimum(1,np.arange(len(r))/(0.08*SR)); r[-int(0.03*SR):]*=np.linspace(1,0,int(0.03*SR))
    add(r/max(1e-6,abs(r).max()),0.0,0.85)
else: add(W,0.15,0.9)
add(hit(),0.0,0.35)
for k in range(10): add(click(),0.35+k*0.05,0.7)
add(hit(),0.9,0.9); add(pop(300,0.15),0.9,1.0)
cuts=[2.1,3.66,7.94,13.06,14.44,18.72,21.16,26.0,37.08,40.86,49.38,52.02,56.36]
for at in cuts: add(W,at-0.12,0.8)
for k in range(14): add(click(),4.36+k*0.05,0.6)
add(pop(400),5.88,0.9)
for at in [10.16,10.98,11.9]: add(ding(1568,0.4),at,0.6)
for at in [2.52,13.4,19.9,20.3,21.6,38.6,39.75,46.9,50.2,51.05,52.1]: add(pop(),at)
add(pop(600),15.4); add(hit(),16.3,0.35); add(pop(1200),17.5)
for at in [23.3,41.8,44.7]: add(W,at-0.1,0.5)
for k in range(20): _a(click(),F1+0.1+k*0.05,0.6)
for at in [F2,F3]: _a(W,at-0.1,0.6); _a(pop(1200),at+0.15)
_a(chime(),F2+0.2,0.5); _a(coin(),F4,0.6)
for k in range(5): add(click(),56.7+k/4)
add(coin(),56.36,0.7); add(chime(),57.4,0.6)
out=np.clip(out,-1,1)
w=wave.open(sys.argv[1],'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((out*32767).astype(np.int16).tobytes()); w.close(); print("ok")
