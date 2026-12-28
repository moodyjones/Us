# Build 339 (Moody, 27 Dec 22:58: the relationship quotes, "haven't seen them in a while"). Run: python3 tools/check339/quotes.py [folder with index.html]
# 1. Today shows the day's line under the tiles, once, readable, day and night, on a normal day and a trip day
# 2. the milestone card carries a line and keeps the same one when it is drawn again   3. the library has 200 or more, none over 70 among the new ones' moments
import os,sys,io
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","check327","check327.py"); __file__=R; exec(open(R).read().split("\ntry:\n")[0])
from PIL import Image
def lin(v): v/=255; return v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4
def con(a,b): L=[.2126*lin(c[0])+.7152*lin(c[1])+.0722*lin(c[2]) for c in (a,b)]; return (max(L)+.05)/(min(L)+.05)
def rgb(s):
    v=s[s.index("(")+1:s.index(")")].replace(","," ").replace("/"," ").split(); f=v[0]=="srgb"; v=[float(x) for x in (v[1:] if f else v)]
    return tuple(int(x*255) if f else int(x) for x in v[:3])
Q="""(()=>{const e=document.getElementById('b339Q');if(!e)return null;const q=e.querySelector('q');if(!q)return {t:''};const r=q.getBoundingClientRect(),c=getComputedStyle(q);
 const tiles=document.querySelector('#b325');return {t:q.textContent,n:document.querySelectorAll('#b339Q q').length,face:c.fontFamily.split(',')[0].replace(/"/g,''),col:c.color,top:r.top+scrollY,left:r.left,w:r.width,h:r.height,under:r.top>=tiles.getBoundingClientRect().bottom-1,sw:document.documentElement.scrollWidth,
  head:(document.querySelector('#duoRow .b300-head')||{}).textContent||'',lib:window.__q339.n()}})()"""
try:
  with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--no-sandbox'])
    for mode in ("light","dark"):
      for st in ("normal","day2am"):
        cx,pg=open_(b,st,mode,"2026-12-29T17:10:00+00:00"); t=f"[{st}, {mode}] "; step(pg,1500)
        g=pg.evaluate(Q); ok(bool(g and g["t"]) and g["n"]==1,t+f"one line for the day on Today: {g and g['t']!r}")
        if g and g["t"]:
          pg.evaluate(f"scrollTo(0,{g['top']}-300)"); step(pg,600); pg.wait_for_timeout(300); y=pg.evaluate("document.querySelector('#b339Q q').getBoundingClientRect().top")
          im=Image.open(io.BytesIO(pg.screenshot())).convert("RGB"); bg=im.getpixel((int(max(4,g["left"]-10))*2,int(y+g["h"]/2)*2)); pg.screenshot(path=OUT+f"/x339-{st}-{mode}.png")
          ok(con(rgb(g["col"]),bg)>=4.5,t+f"it reads on the page ({con(rgb(g['col']),bg):.1f})"); ok(g["face"]=="Instrument Serif" and g["under"] and g["sw"]<=393,t+f"serif, under the tiles, no sideways scroll ({g['face']}, {g['sw']})")
          ok(g["t"].strip() not in g["head"],t+"not the same words as the cover's headline"); ok(g["lib"]>=200,t+f"{g['lib']} lines in the library")
          again=pg.evaluate("(()=>{const a=window.__q339.held('ms-test','milestone',70),b=window.__q339.held('ms-test','milestone',70);return [a&&a.q,b&&b.q,a&&a.q.length]})()"); ok(again[0] and again[0]==again[1] and again[2]<=70,t+f"a milestone keeps its line {again}")
        ok(not pg.errs,t+f"no page errors {pg.errs}"); cx.close()
    b.close()
finally: srv.terminate()
print("\n".join(notes+fails)); print("ALL PASS" if not fails else f"{len(fails)} FAILED"); sys.exit(bool(fails))
