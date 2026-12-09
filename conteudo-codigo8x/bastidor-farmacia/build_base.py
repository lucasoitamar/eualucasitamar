# Base do bastidor: trechos da filmagem da tela, recortados em 9:16, estabilizados e com cor corrigida (um trecho por vez)
import subprocess, os
SRC="/mnt/user-data/uploads/b34d7522-bc47-48ba-b4a2-2361573978af/bastidores (1).mov"
S=os.environ["S"]
SEGS=[(3.0,9.0,1700,3022,300,0),(39.0,41.5,1560,2773,0,0),(55.5,58.5,1545,2747,0,0),(66.5,73.0,1300,2311,250,300)]
parts=[]
for i,(a,b,w,h,x,y) in enumerate(SEGS):
    out=f"{S}/seg{i}.mp4"; parts.append(out)
    vf=(f"fps=30,crop={w}:{h}:{x}:{y},scale=1080:1920:flags=lanczos,deshake=rx=32:ry=32,"
        f"eq=contrast=1.45:brightness=-0.12:saturation=1.35:gamma=0.9,unsharp=7:7:1.0,setsar=1,format=yuv420p")
    subprocess.run(["ffmpeg","-hide_banner","-loglevel","error","-y","-threads","2","-ss",str(a),"-t",str(b-a),"-i",SRC,"-vf",vf,"-an",
                    "-c:v","libx264","-crf","16","-preset","fast","-threads","2",out],check=True)
open(f"{S}/list.txt","w").write("".join(f"file '{p}'\n" for p in parts))
subprocess.run(["ffmpeg","-hide_banner","-loglevel","error","-y","-f","concat","-safe","0","-i",f"{S}/list.txt","-vf","tpad=stop_mode=clone:stop_duration=11.2",
                "-c:v","libx264","-crf","16","-preset","fast","base.mp4"],check=True)
