# Builds timeline.json: kept source segments + word-timed captions (cut timeline)
import json
SEGS=[[1.55,6.28],[6.82,12.08],[12.82,19.48],[20.02,23.23],[23.52,24.33],[25.12,29.78],[30.12,31.43],[32.02,34.48],[35.57,38.03],[38.82,43.13],[48.37,55.53],[55.82,57.58],[58.22,61.28],[61.57,66.88],[67.47,70.33],[70.92,72.33],[72.57,74.88],[75.52,75.93],[76.17,81.33]]
FIX={"rodando":"rolando","sim.":"assim.","barretos.":"Barretos.","importantíssima":"importantíssima.","nas":"Nas","sociais.":"sociais,","interesse":"interesse.","pesquisa,":"pesquisa,"}
W=[w for s in json.load(open('transcript.json')) for w in s['words'] if not 38<=w[0]<57.6]
W+=[[w[0]+38,w[1]+38,w[2]] for s in json.load(open('transcript_38_58.json')) for w in s['words']]
W.sort(key=lambda w:w[0])
W=[w for w in W if not 43.5<=w[0]<48.3]  # retake removed
starts=[];acc=0
for a,b in SEGS: starts.append(acc); acc+=b-a
def cut(t):
    for (a,b),s in zip(SEGS,starts):
        if t<b+0.2: return round(max(0,(max(t,a)-a)+s),2)
    return round(acc,2)
words=[]
for i,(a,b,t) in enumerate(W):
    t=t.strip(); 
    if t=="na" and W[i-1][2].strip()=="interesse": t="Na"
    t=FIX.get(t,t) if t!="na" else t
    if t=="quer" and W[i+1][2].strip()=="uma": t="quero"
    if t=="você" and words and words[-1][2]=="sociais,": pass
    words.append([cut(a),cut(b),t])
# chunk: break at punctuation or every 4 words
caps=[];cur=[]
for w in words:
    cur.append(w)
    if w[2][-1] in ".,?" or len(cur)>=4:
        caps.append([cur[0][0],cur[-1][1]," ".join(x[2] for x in cur)]); cur=[]
if cur: caps.append([cur[0][0],cur[-1][1]," ".join(x[2] for x in cur)])
for i in range(len(caps)-1): caps[i][1]=max(caps[i][1],min(caps[i+1][0],caps[i][1]+0.4))
json.dump({"segs":SEGS,"total":round(acc,2),"caps":caps,"words":words},open('timeline.json','w'),ensure_ascii=False)
for w in words: print(f"{w[0]:6.2f} {w[2]}",end=" |")
print("\n")
for c in caps: print(c)
print(acc)
