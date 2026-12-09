import json, subprocess, sys
SRC = "/root/.claude/uploads/d4f64dbc-4904-500c-904c-a84c72885bc7/5ecb4179-lucas_sem_marca_dagua.MOV"
caps = json.load(open('captions.json'))
parts=[]; ov=[]; t=0.0; k=0
for a,b,txts in caps:
    d=b-a; parts.append((a,b))
    n=len(txts)
    for i in range(n):
        ov.append((t+d*i/n, t+d*(i+1)/n, f"caps/c{k:02d}.png")); k+=1
    t+=d
total=t
fc=[]
for i,(a,b) in enumerate(parts):
    fc.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={b-a-0.03:.3f}:d=0.03[a{i}]")
fc.append("".join(f"[v{i}][a{i}]" for i in range(len(parts)))+f"concat=n={len(parts)}:v=1:a=1[vc][ac]")
fc.append("[vc]scale=1080:1920:flags=lanczos,unsharp=5:5:0.6,format=yuv420p[s0]")
inputs=["-i",SRC,"-i","caps/tag.png"]
fc.append("[s0][1:v]overlay=0:0[o0]")
last="o0"
for j,(s,e,f) in enumerate(ov):
    inputs+=["-i",f]
    fc.append(f"[{last}][{j+2}:v]overlay=0:0:enable='between(t,{s:.3f},{e:.3f})'[o{j+1}]"); last=f"o{j+1}"
fc.append("[ac]loudnorm=I=-14:TP=-1.5:LRA=11[aout]")
cmd=["ffmpeg","-hide_banner","-loglevel","error","-y",*inputs,"-filter_complex",";".join(fc),"-map",f"[{last}]","-map","[aout]",
     "-c:v","libx264","-preset","medium","-crf","20","-r","30","-g","60","-maxrate","6M","-bufsize","12M","-pix_fmt","yuv420p",
     "-c:a","aac","-b:a","192k","-ar","44100","-movflags","+faststart","reels-farmacia.mp4"]
subprocess.run(cmd,check=True); print("total",round(total,2))
