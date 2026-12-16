import json
END=round(58.0+10.95,2)
W=[w for s in json.load(open('transcript.json')) for w in s['words']]
words=[]
for a,b,t in W:
    t=t.strip()
    if t in (".317",): continue
    t={"Há":"A Tá","jeito":"Jeito,","barretos":"Barretos,","calhas":"calhas,","1":"1.317"}.get(t,t)
    words.append([round(a,2),round(b,2),t])
caps=[];cur=[]
for w in words:
    cur.append(w)
    if w[2][-1] in ".,?:" or len(cur)>=4:
        caps.append([cur[0][0],cur[-1][1]," ".join(x[2] for x in cur)]); cur=[]
if cur: caps.append([cur[0][0],cur[-1][1]," ".join(x[2] for x in cur)])
for i in range(len(caps)-1): caps[i][1]=max(caps[i][1],min(caps[i+1][0],caps[i][1]+0.4))
caps[-1][1]=END
json.dump({"total":END,"caps":caps,"words":words},open('timeline.json','w'),ensure_ascii=False)
for c in caps: print(c)
