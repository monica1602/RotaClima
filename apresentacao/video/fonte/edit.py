import json, subprocess, pathlib
D=json.load(open("dur.json")); T=json.load(open("times.json")); PAD=0.5
keys=[k for k,_ in json.load(open("narr.json"))]
pathlib.Path("clips").mkdir(exist_ok=True); lst=[]
for i,k in enumerate(keys):
    L=D[k]+PAD+(0.8 if k=="end" else 0); t=T[k]
    vf="scale=1920:1080:flags=lanczos,fps=30,format=yuv420p"
    if i==0: vf+=",fade=t=in:st=0:d=0.8"
    if k=="end": vf+=f",fade=t=out:st={L-1.2:.2f}:d=1.2"
    subprocess.run(["ffmpeg","-y","-loglevel","error","-ss",f"{t:.3f}","-t",f"{L:.3f}","-i","raw.mkv","-i",f"audio/{k}.mp3",
      "-filter_complex",f"[0:v]{vf}[v];[1:a]aresample=48000,apad,atrim=0:{L:.3f},afade=t=in:d=0.05[a]","-map","[v]","-map","[a]",
      "-c:v","libx264","-preset","slow","-crf","18","-c:a","aac","-b:a","160k","-ar","48000","-ac","2",f"clips/{i:02d}.mp4"],check=True)
    lst.append(f"file 'clips/{i:02d}.mp4'")
open("list.txt","w").write("\n".join(lst))
subprocess.run(["ffmpeg","-y","-loglevel","error","-f","concat","-safe","0","-i","list.txt","-c","copy","-movflags","+faststart","RotaClima_video.mp4"],check=True)
print(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration,size","-of","csv=p=0","RotaClima_video.mp4"]).decode())
