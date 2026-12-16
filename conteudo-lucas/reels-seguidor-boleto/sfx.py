import numpy as np, wave, sys, importlib.util
SR=44100; TOTAL=66.5
spec=importlib.util.spec_from_file_location("b","../reels-heygen-petshop/sfx.py")
# reuse generators by exec of the function section only
src=open("../reels-heygen-petshop/sfx.py").read().split("W=whoosh(0.5)")[0].replace("TOTAL=23.9","TOTAL=66.5")
exec(src)
W=whoosh(0.5)
cuts=[5.2,9.4,15.4,19.4,24.2,29.1,37.1,42.0,50.3,58.1,61.0]
for at in cuts: add(W,at-0.12,0.9)
for at in [1.6,6.18,14.36,15.74,16.84,18.32,22.92,26.4,28.18,40.64,51.26,58.42,59.58,61.12]: add(pop(),at)
for at in [19.94,21.14,21.92]: add(W,at-0.1,0.5); add(pop(600),at+0.1,0.8)
for at in [34.96,35.6,36.2]: add(ding(1568,0.4),at,0.6)
add(riser(1.6),40.4,0.7); add(hit(),42.0,0.45); add(hit(),40.64,0.35)
for at in [42.16,45.88,48.66]: add(W,at-0.1,0.6); add(pop(1200),at+0.15)
add(chime(),47.52,0.5)
for at in [53.34,53.92,55.06,55.66,56.54,57.56]: add(pop(1400),at,0.8)
for k in range(5): add(click(),62.2+k/4)
add(coin(),61.12,0.7); add(chime(),63.6,0.7)
out=np.clip(out,-1,1)
w=wave.open(sys.argv[1],'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((out*32767).astype(np.int16).tobytes()); w.close(); print("ok")
