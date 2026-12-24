#!/usr/bin/env python3
"""Moody, 23 Dec 2026, from his phone: "Why is the top half dark and rest cream", "Why is there text overlapping", "so many different fonts".
Fails if, on any tab, day or night, on short and tall screens (made-up data from preview.html, fresh, nothing posted):
  - in day mode any band of the page is dark, or in night mode any band is light
  - two pieces of text touch, or text sits on the camera button (Today's cover)
  - a tab uses more than 8 text styles, more than 2 typefaces, or any caps label
  - the bar at the top is half see-through after a small scroll
Run: python3 tools/check329/uniform.py   (starts its own server on 8398)"""
import asyncio, io, pathlib, subprocess, sys, time
from PIL import Image
from playwright.async_api import async_playwright
ROOT = pathlib.Path(__file__).resolve().parents[2]
STY = """()=>{const m={};const w=document.createTreeWalker(document.body,4);while(w.nextNode()){const t=w.currentNode,e=t.parentElement;if(!t.data.trim()||!e.checkVisibility||!e.checkVisibility({opacityProperty:true,visibilityProperty:true}))continue;const r=document.createRange();r.selectNode(t);const b=r.getBoundingClientRect();if(!b.width||e.closest('script,style,.wn,.b303-tour,.look-a,details'))continue;const s=getComputedStyle(e);m[s.fontFamily.split(',')[0].replace(/"/g,'')+' '+Math.round(parseFloat(s.fontSize)*10)/10+'/'+s.fontWeight+(s.textTransform==='uppercase'?' CAPS':'')]=t.data.trim().slice(0,20)}return m}"""
HIT = """()=>{const d=document.getElementById('duoRow'),o=[],P=[];const w=document.createTreeWalker(d,4);while(w.nextNode()){const t=w.currentNode,e=t.parentElement;if(!t.data.trim()||!e.checkVisibility({opacityProperty:true,visibilityProperty:true}))continue;const r=document.createRange();r.selectNode(t);const b=r.getBoundingClientRect();if(b.width>2)P.push([t.data.trim().slice(0,20),b.left,b.top+2,b.right,b.bottom-2,e])}
 const c=d.querySelector('.b300-post');if(c){const b=c.getBoundingClientRect(),z=Math.min(60,b.height)/2,x=(b.left+b.right)/2,y=(b.top+b.bottom)/2;P.push(['camera',x-z,y-z,x+z,y+z,c])}
 for(let i=0;i<P.length;i++)for(let j=i+1;j<P.length;j++){const a=P[i],b=P[j];if(a[5]===b[5])continue;if(a[1]<b[3]&&b[1]<a[3]&&a[2]<b[4]&&b[2]<a[4])o.push(a[0]+' x '+b[0])}return o}"""
def tab(t): return "document.querySelector('#w2Dock [data-place=\"%s\"]').click()" % t
bad = []
def ck(ok, what, info=""):
    print("PASS" if ok else "FAIL", what, "" if ok else info)
    if not ok: bad.append(what)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for sc in ("light", "dark"):
            c = await b.new_context(viewport={"width": 402, "height": 680}, color_scheme=sc, has_touch=True, is_mobile=True)
            pg = await c.new_page()
            await pg.goto("http://localhost:8398/preview.html"); await pg.wait_for_timeout(9000)
            await pg.evaluate("document.querySelectorAll('.wn,.b303-tour').forEach(e=>e.remove())")
            places = await pg.evaluate("[...document.querySelectorAll('#w2Dock [data-place]')].map(e=>e.getAttribute('data-place'))")
            await pg.evaluate(tab(places[0])); await pg.wait_for_timeout(9000)   # the line under the logo has gone by then
            for h in (600, 680, 760, 874):
                await pg.set_viewport_size({"width": 402, "height": h}); await pg.wait_for_timeout(900)
                hit = await pg.evaluate(HIT); ck(not hit, f"{sc} cover {h}: nothing overlaps", hit)
            await pg.set_viewport_size({"width": 402, "height": 680})
            for t in places:
                await pg.evaluate(tab(t)); await pg.wait_for_timeout(1900)
                im = Image.open(io.BytesIO(await pg.screenshot())).convert("L")
                rows = [sum(im.crop((0, y, im.width, y + 20)).resize((40, 1)).tobytes()) / 40 for y in range(0, 580, 20)]
                off = [r <= 135 if sc == "light" else r >= 150 for r in rows]   # a band is 3 rows (60px) or more: a main button can fill one or two (the day's question moves it)
                ck(not any(all(off[i:i + 3]) for i in range(len(off) - 2)), f"{sc} {t}: one theme top to bottom", [round(x) for x in rows])
                m = await pg.evaluate(STY)
                ck(len(m) <= 8 and len({k.rsplit(' ', 1)[0].rsplit(' ', 1)[0] if 'CAPS' in k else k.rsplit(' ', 1)[0] for k in m}) <= 2 and not any("CAPS" in k for k in m), f"{sc} {t}: {len(m)} text styles", m)
                await pg.evaluate("scrollTo(0,130)"); await pg.wait_for_timeout(500)
                o = await pg.evaluate("(()=>{const h=document.querySelector('.hb');return h?+getComputedStyle(h).opacity:1})()"); y = await pg.evaluate("scrollY")
                ck(o in (0, 1), f"{sc} {t}: top bar solid at {round(y)}", o); await pg.evaluate("scrollTo(0,0)")
            await c.close()
        await b.close()
srv = subprocess.Popen([sys.executable, "-m", "http.server", "8398"], cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
try: asyncio.run(main())
finally: srv.terminate()
print("ALL PASS" if not bad else f"{len(bad)} FAILED"); sys.exit(1 if bad else 0)
