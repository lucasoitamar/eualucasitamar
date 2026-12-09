import json, subprocess
SRC = "/mnt/user-data/uploads/bf1fde20-1d9f-4304-8050-8a96c9c8d633/video instagram .MOV"
T = json.load(open('timeline.json')); parts = T['segs']
fc=[]
for i,(a,b) in enumerate(parts):
    fc.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={b-a-0.03:.3f}:d=0.03[a{i}]")
fc.append("".join(f"[v{i}][a{i}]" for i in range(len(parts)))+f"concat=n={len(parts)}:v=1:a=1[vc][ac]")
fc.append("[vc]scale=1080:1920:flags=lanczos,unsharp=5:5:0.5,format=yuv420p[s0]")
cmd=["ffmpeg","-hide_banner","-loglevel","error","-y","-i",SRC,"-filter_complex",";".join(fc),"-map","[s0]","-map","[ac]",
     "-c:v","libx264","-preset","medium","-crf","14","-r","30","-pix_fmt","yuv420p","-c:a","pcm_s16le","-ar","44100","base.mkv"]
subprocess.run(cmd,check=True); print("total",T['total'])
