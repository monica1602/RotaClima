from playwright.sync_api import sync_playwright
import subprocess, json, time
D=json.load(open("dur.json")); PAD=0.5; T={}
with sync_playwright() as p:
    b=p.chromium.launch(headless=False,args=["--window-position=0,0","--window-size=1448,901","--force-device-scale-factor=1.3333333","--disable-infobars"],ignore_default_args=["--enable-automation"])
    ctx=b.new_context(no_viewport=True); pg=ctx.new_page()
    pg.goto("https://rotaclima10.streamlit.app/~/+/",timeout=120000); pg.wait_for_timeout(12000)
    g=pg.evaluate("({ow:outerWidth,oh:outerHeight,iw:innerWidth,ih:innerHeight,dpr:devicePixelRatio})"); print(g,flush=True)
    s=g["dpr"]; bx=round((g["ow"]-g["iw"])/2*s); by=round((g["oh"]-g["ih"])*s-bx); W=round(g["iw"]*s)//2*2; H=round(g["ih"]*s)//2*2
    print(bx,by,W,H,flush=True)
    ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","x11grab","-draw_mouse","0","-framerate","30","-video_size",f"{W}x{H}","-i",f":0.0+{bx},{by}","-c:v","libx264","-preset","ultrafast","-crf","14","raw.mkv"],stdin=subprocess.PIPE)
    T0=time.time()+0.25; time.sleep(1.5)
    def seg(k): T[k]=time.time()-T0; return D[k]+PAD
    def hold(t): time.sleep(t)
    def scroll(dist,dur):
        n=max(1,int(dur/0.04)); st=time.time()
        for i in range(n):
            pg.mouse.wheel(0,dist/n); 
            dt=st+(i+1)*dur/n-time.time()
            if dt>0: time.sleep(dt)
    def nav(name,w=18000):
        pg.locator("label",has_text=name).first.click(); pg.wait_for_timeout(w); pg.mouse.move(1000,500)
    pg.mouse.move(1000,450)
    L=seg("home1"); hold(5); scroll(600,L-5)
    L=seg("home2"); scroll(1500,L)
    pg.get_by_text("Try RotaClima").first.click(); pg.wait_for_timeout(16000); pg.mouse.move(1000,500)
    L=seg("farm1"); hold(3); scroll(1000,L-3)
    L=seg("farm2"); scroll(500,6); hold(L-6)
    nav("What to plant")
    L=seg("plant1"); hold(4); scroll(450,L-4)
    L=seg("plant2"); scroll(300,4); hold(L-4)
    L=seg("plant3"); st=time.time()
    try: pg.get_by_text("Back in time: what about the worst season?").first.click(timeout=3000)
    except Exception as e: print("exp fail",e)
    hold(1.5); scroll(300,4); hold(max(0,L-(time.time()-st)))
    nav("Farm climate")
    L=seg("clim1"); hold(5); scroll(300,L-5)
    L=seg("clim2"); scroll(1700,L)
    nav("Report",15000)
    L=seg("rep1"); st=time.time(); hold(6)
    try: pg.locator("label",has_text="Advanced tools").first.click(timeout=3000)
    except Exception as e: print("adv fail",e)
    hold(max(0,L-(time.time()-st)))
    try: pg.get_by_role("button",name="Home").first.click(timeout=5000)
    except Exception as e: print("home fail",e)
    pg.wait_for_timeout(12000)
    L=seg("end"); hold(L+1)
    ff.communicate(b"q"); json.dump(T,open("times.json","w"),indent=1); print(T)
    b.close()
