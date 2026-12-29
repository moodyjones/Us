# Build 331 (Moody, 23 Dec 18:07 and 19:06). Run: python3 tools/check331/trip.py [folder with index.html]
# 1. a trip day asks for the day photo AND the night photo, at every hour, until both are in   2. by day the photos reach the top edge uncovered and melt into the page
# 3. an older photo opens. Sample trip and drawn photos from check327; everything outside is blocked.
import os; os.environ["B341OFF"]="1"   # Build 341: on a trip the cover asks for the photo; 331 checks the photo card itself, which still shows on a first morning and as the last step. The cover is checked by tools/check341/cover.py
import os,sys,io,re
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","check327","check327.py"); __file__=R; exec(open(R).read().split("\ntry:\n")[0])
from PIL import Image
CARD="(()=>{const c=document.querySelector('.b325-card[data-p=\"0\"]');return {t:c.innerText.replace(/\\s+/g,' '),b:[...c.querySelectorAll('.b331-b')].map(e=>[e.textContent.trim(),e.className.includes(' in')?'in':e.className.includes('two')?'second':'main',Math.round(e.getBoundingClientRect().height),e.scrollWidth<=e.clientWidth+1]),list:[...document.querySelectorAll('.b325-tile b')].map(e=>e.textContent)}})()"
def px(pg,x,y): im=Image.open(io.BytesIO(pg.screenshot())).convert("RGB"); return im.getpixel((x*2,y*2))
def lin(v): v/=255; return v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4
def con(a,b): L=[.2126*lin(c[0])+.7152*lin(c[1])+.0722*lin(c[2]) for c in (a,b)]; return (max(L)+.05)/(min(L)+.05)
E9,PM3,AM="2026-12-24T01:06:00+00:00","2026-12-23T21:00:00+00:00","2026-12-23T15:31:00+00:00"
try:
  with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--no-sandbox'])
    for mode in ("light","dark"):
      cx,pg=open_(b,"day2",mode,E9); t=f"[7 pm, none in, {mode}] "; c=pg.evaluate(CARD); ok([x[:2] for x in c["b"]]==[["Day photo","second"],["Night photo","main"]],t+f"asks for both, night leads {c['b']}"); ok(all(x[2]>=44 and x[3] for x in c["b"]),t+"44px and the words fit")
      with pg.expect_file_chooser(timeout=4000) as fc: pg.click('.b331-b[data-h="1"]')
      fc.value.set_files(os.path.join(OUT,"post.jpg")); step(pg,1500); pg.wait_for_timeout(900); step(pg,900); ok(pg.evaluate("!document.querySelector('.b330-sheet') && !!JSON.parse(localStorage['us-tasks-rewards-v1']).tripPhotos['2026-12-23~pm']"),t+"the photo posts first, nothing to confirm"); pg.screenshot(path=OUT+"/posted-"+mode+".png"); pg.click(".toast.show .undo-btn",timeout=4000); step(pg,700); pg.wait_for_timeout(300); ok(pg.evaluate("[...document.querySelectorAll('.b330-half')].findIndex(x=>x.classList.contains('me'))")==1,t+"Frame it shows the night photo in the night half"); pg.screenshot(path=OUT+"/frame-night-"+t[1:5].strip()+t[-6:].strip("[] ")+".png"); pg.click(".b330-main"); step(pg,2500); pg.wait_for_timeout(900); step(pg,1500)
      s=pg.evaluate("Object.keys(JSON.parse(localStorage['us-tasks-rewards-v1']).tripPhotos).sort()"); ok(s[-1]=="2026-12-23~pm" and len(s)==3,t+f"Night photo posts the night half {s}")
      for _ in range(4):
        if "day photo" in pg.evaluate(CARD)["t"].lower(): break
        pg.evaluate("document.querySelectorAll('.modal-bg.show .ghost,.modal-bg.show button').forEach(e=>e.click())"); step(pg,1500)
      c=pg.evaluate(CARD); ok("Day photo" in c["list"] or ["Night photo","in"] in [x[:2] for x in c["b"]],t+f"then the day photo is still asked for {c}"); ok(not pg.errs,t+f"no page errors {pg.errs}"); cx.close()
      cx,pg=open_(b,"day2am",mode,E9); t=f"[7 pm, day in, {mode}] "; c=pg.evaluate(CARD); ok([x[:2] for x in c["b"]]==[["Day photo","in"],["Night photo","main"]],t+f"asks for the night one {c['b']}")
      with pg.expect_file_chooser(timeout=4000) as fc: pg.click('.b331-b[data-h="1"]')
      fc.value.set_files(os.path.join(OUT,"post.jpg")); step(pg,1500); pg.wait_for_timeout(900); step(pg,900); ok(pg.evaluate("!document.querySelector('.b330-sheet') && !!JSON.parse(localStorage['us-tasks-rewards-v1']).tripPhotos['2026-12-23~pm']"),t+"the photo posts first, nothing to confirm"); pg.screenshot(path=OUT+"/posted-"+mode+".png"); pg.click(".toast.show .undo-btn",timeout=4000); step(pg,700); pg.wait_for_timeout(300); ok(pg.evaluate("[...document.querySelectorAll('.b330-half')].findIndex(x=>x.classList.contains('me'))")==1,t+"Frame it shows the night photo in the night half"); pg.screenshot(path=OUT+"/frame-night-"+t[1:5].strip()+t[-6:].strip("[] ")+".png"); pg.click(".b330-main"); step(pg,2500); pg.wait_for_timeout(900); step(pg,2500); c=pg.evaluate(CARD); ok(not c["b"] and not [x for x in c["list"] if "photo" in x],t+f"both in: no more asking {c}"); cx.close()
      cx,pg=open_(b,"day2am",mode,PM3); t=f"[3 pm, day in, {mode}] "; c=pg.evaluate(CARD); ok("Night photo" in c["list"],t+f"the night photo waits in Your list {c['list']}"); pg.evaluate("document.querySelector('.b325-tile[data-id=\"photo2\"]').click()"); step(pg,900); c=pg.evaluate(CARD); ok(["Night photo","main"] in [x[:2] for x in c["b"]],t+"a tap brings it up"); cx.close()
      cx,pg=open_(b,"day2",mode,AM); t=f"[9 am, none in, {mode}] "; c=pg.evaluate(CARD); ok([x[1] for x in c["b"]]==["main","second"],t+f"the day photo leads {c['b']}"); pg.click('.b331-b[data-h="1"]'); step(pg,300); ok("noon" in pg.evaluate("document.getElementById('toast').textContent"),t+"night says it opens at noon"); cx.close()
      cx,pg=open_(b,"day1",mode); t=f"[both in, {mode}] "; ok(not pg.evaluate(CARD)["b"],t+"no photo card")
      # white photos: every word on the cover still reads, and nothing lies over the photo between the chips and the words
      P2=dict(P); im=Image.new("RGB",(620,827),(252,252,250)); o=io.BytesIO(); im.save(o,"JPEG"); w="data:image/jpeg;base64,"+base64.b64encode(o.getvalue()).decode()
      for k in ("am","pm"): P[k]=w
      cx.close(); cx,pg=open_(b,"day1",mode); step(pg,1500); pg.wait_for_timeout(400); g=pg.evaluate("(()=>{const r=e=>{const b=document.querySelector(e).getBoundingClientRect();return [b.left,b.top,b.bottom]};return {chip:r('#duoRow .duo-name'),line:r('#duoRow .b300-lines'),head:r('#duoRow .b300-head'),logo:r('header .wm')}})()")
      pg.evaluate("document.querySelectorAll('#duoRow .b300-lines,header .wm').forEach(e=>e.style.opacity=0)"); step(pg,300); pg.wait_for_timeout(300)
      mid=px(pg,90,int((g["chip"][2]+g["line"][1])/2)-20); top=px(pg,90,1); ln=px(pg,100,int(g["line"][1])+8); hd=px(pg,100,int(g["head"][1])+20); lg=px(pg,int(g["logo"][0])+4,int(g["logo"][1])+14); ink=(255,243,220)
      if mode=="light": ok(min(mid)>200,t+f"white photos stay white in the middle {mid}")   # Build 332: there is no strip to colour any more (the page draws under the clock); tools/check332/top.py checks the top edge
      if mode=="light": ok(con(ink,ln)>=4.5,t+f"small line reads on white photos {con(ink,ln):.1f}"); ok(con(ink,hd)>=3,t+f"headline reads {con(ink,hd):.1f}"); ok(con(ink,lg)>=3,t+f"logo reads {con(ink,lg):.1f}"); cx.close(); P.update(P2)
      # the photo is not covered: compare the top of the cover with the photo itself
      cx,pg=open_(b,"day1",mode); step(pg,1200); v=pg.evaluate("[getComputedStyle(document.querySelector('#duoRow'),'::before').backgroundImage,getComputedStyle(document.querySelector('#duoRow'),'::after').backgroundImage]")
      if mode=="light": ok("252, 240, 216" not in v[0]+v[1],t+"no cream over the photos")
      B="[getComputedStyle(document.body).backgroundColor,document.documentElement.classList.contains('b331-full'),getComputedStyle(document.querySelector('.b300-head')).color]"; one=pg.evaluate(B)
      pg.evaluate("scrollTo(0,500)"); step(pg,900); dn=pg.evaluate(B); pg.evaluate("document.getElementById('tab-tasks').click()"); step(pg,1800); pg.wait_for_timeout(500); tk=pg.evaluate("getComputedStyle(document.querySelector('header .wm-i')||document.body).fill+' '+getComputedStyle(document.body).backgroundColor")
      pg.evaluate("document.getElementById('tab-today').click()"); step(pg,1800); pg.wait_for_timeout(600); step(pg,900); ok(pg.evaluate(B)==one,t+f"same cover after a scroll and another tab and back {one} / on Tasks {tk}"); pg.screenshot(path=OUT+f"/x331-back-{mode}.png"); cx.close()
    b.close()
finally: srv.terminate()
print("\n".join(notes+fails)); print("ALL PASS" if not fails else f"{len(fails)} FAILED"); sys.exit(bool(fails))
