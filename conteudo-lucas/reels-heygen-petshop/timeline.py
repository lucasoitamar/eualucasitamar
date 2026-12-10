# Builds timeline.json from the HeyGen transcript (no cuts; 1.0s hold at the end for the CTA)
import json
END=22.84; HOLD=1.0
FIX={"Barretus,":"Barretos,","WhatsApp,":"WhatsApp,"}
W=[w for s in json.load(open('transcript.json')) for w in s['words']]
words=[]
for i,(a,b,t) in enumerate(W):
    t=t.strip(); t=FIX.get(t,t)
    if t=="a" and W[i-1][2].strip()=="Comenta": continue
    if t=="Pet" and W[i-1][2].strip()=="a": t="PET"
    words.append([round(a,2),round(b,2),t])
caps=[];cur=[]
for w in words:
    cur.append(w)
    if w[2][-1] in ".,?:" or len(cur)>=4:
        caps.append([cur[0][0],cur[-1][1]," ".join(x[2] for x in cur)]); cur=[]
if cur: caps.append([cur[0][0],cur[-1][1]," ".join(x[2] for x in cur)])
for i in range(len(caps)-1): caps[i][1]=max(caps[i][1],min(caps[i+1][0],caps[i][1]+0.4))
caps[-1][1]=END+HOLD
json.dump({"segs":[[0,END+HOLD]],"total":round(END+HOLD,2),"caps":caps,"words":words},open('timeline.json','w'),ensure_ascii=False)
for c in caps: print(c)
