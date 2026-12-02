import json, subprocess, asyncio, edge_tts, pathlib
pathlib.Path("audio").mkdir(exist_ok=True)
segs=json.load(open("narr.json")); dur={}
async def go(k,t):
    await edge_tts.Communicate(t,"pt-BR-FranciscaNeural",rate="+4%").save(f"audio/{k}.mp3")
async def main(): await asyncio.gather(*[go(k,t) for k,t in segs])
asyncio.run(main())
for k,_ in segs:
    dur[k]=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"audio/{k}.mp3"]))
json.dump(dur,open("dur.json","w"),indent=1); print(dur, sum(dur.values()))
