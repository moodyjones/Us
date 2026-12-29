# Build 327 checks (Moody, 22 Dec 2026). Run before any Today build is shown: python3 tools/check327/check327.py
# Sample data and drawn stand-in photos only; every outside address is blocked. Fails loudly. Every part of the trip-day cover has one job and shows once.
import sys, json, time, subprocess, os, datetime
from playwright.sync_api import sync_playwright
HERE=os.path.dirname(os.path.abspath(__file__)); REPO=sys.argv[1] if len(sys.argv)>1 else os.path.join(HERE,"..",".."); OUT=os.environ.get("OUT","/tmp/check327"); os.makedirs(OUT,exist_ok=True); PORT=8399
srv=subprocess.Popen([sys.executable,"-m","http.server",str(PORT),"--bind","127.0.0.1"],cwd=REPO,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(.8)
subprocess.run([sys.executable,os.path.join(HERE,"photos.py"),OUT],check=True); P=json.load(open(os.path.join(OUT,"photos.json"))); import base64; open(os.path.join(OUT,"post.jpg"),"wb").write(base64.b64decode(P["am"].split(",")[1])); SEED=open(os.path.join(HERE,"seed.js")).read()
fails=[]; notes=[]
def ok(c,msg):
    (notes if c else fails).append(("PASS " if c else "FAIL ")+msg)
def open_(b,state,mode,now="2026-12-23T05:34:00+00:00"):
    cx=b.new_context(viewport={"width":393,"height":852},device_scale_factor=2,is_mobile=True,has_touch=True,timezone_id="America/Mexico_City",color_scheme=mode)
    cx.route("**/*", lambda r: r.continue_() if "127.0.0.1" in r.request.url else r.abort())
    pg=cx.new_page(); pg.errs=[]; pg.on("pageerror", lambda e: pg.errs.append(str(e)[:200]))
    pg.clock.install(time=datetime.datetime.fromisoformat(now))
    pg.add_init_script("addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.textContent='#b310Card{display:none!important}';document.head.appendChild(s)})")
    pg.goto(f"http://127.0.0.1:{PORT}/index.html"); pg.clock.run_for(2500); pg.wait_for_timeout(500)
    pg.evaluate("([P,STATE,mode])=>{"+SEED+"}",[P,state,mode])
    pg.add_init_script("try{localStorage.setItem('us-o5-v1','done')}catch(e){}")
    if os.environ.get("B341OFF"): pg.add_init_script("try{localStorage.setItem('us-b341-off','1')}catch(e){}")   # checks of the 331 photo card itself: it still shows on a first morning and as the last step   # the blank phone's welcome screen could write over the sample couple as the page left
    pg.goto(f"http://127.0.0.1:{PORT}/index.html"); pg.clock.run_for(7000); pg.wait_for_timeout(700)
    return cx,pg
def step(pg,ms=1200): pg.clock.run_for(ms); pg.wait_for_timeout(250)
AUDIT="""(() => { const vis=e=>{const b=e.getBoundingClientRect(),c=getComputedStyle(e);return b.width>1&&b.height>1&&c.display!=='none'&&c.visibility!=='hidden'&&+c.opacity>0.05};
 const duo=document.querySelector('#duoRow'); const txt=[...document.querySelectorAll('#w2Over *, #b325 *')].filter(e=>vis(e)&&e.children.length===0).map(e=>e.textContent.trim()).filter(Boolean);
 const imgs=[...duo.querySelectorAll('img')].filter(vis).map(i=>i.src.slice(-60));
 const small=[...document.querySelectorAll('#w2Over button, #b325 button')].filter(vis).map(e=>{const b=e.getBoundingClientRect();const a=getComputedStyle(e,'::after'),bf=getComputedStyle(e,'::before');return [Math.round(b.width),Math.round(b.height),(e.getAttribute('aria-label')||e.textContent||'').trim().slice(0,30)]}).filter(x=>x[1]<30);
 return {together:duo.classList.contains('together'), trip:txt.filter(t=>/Puerto Vallarta/.test(t)), imgs, dup:(()=>{const c=[...duo.querySelectorAll('.trip-pair img')].map(i=>i.src);return [...duo.querySelectorAll('.trip-strip img')].filter(i=>c.includes(i.src)).length + duo.querySelectorAll('.trip-strip .is-today').length})(), tb:!!duo.querySelector('.tb271'), heart:!!(duo.querySelector('.duo-heart')&&vis(duo.querySelector('.duo-heart'))),
  dots:[...duo.querySelectorAll('.trip-pair .duo-slot')].map(s=>getComputedStyle(s.querySelector('.duo-name'),'::before').backgroundColor), names:[...duo.querySelectorAll('.trip-pair .duo-name')].filter(vis).map(e=>e.textContent),
  halfwords:txt.filter(t=>/^(Morning|Evening|Day|Night)$/.test(t)), by:txt.filter(t=>/^by /.test(t)), deckH:document.querySelector('.b325-deck').offsetHeight, inH:(document.querySelector('.b325-card[data-p="0"] .b325-in')||{}).offsetHeight, small, sw:document.documentElement.scrollWidth}; })()"""
try:
  with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--no-sandbox'])
    for mode in ("dark","light"):
      for state,day in (("day1",1),("day3",3)):
        cx,pg=open_(b,state,mode); a=pg.evaluate(AUDIT); t=f"[{state} {mode}] "
        ok(a["together"],t+"trip cover is on")
        ok(len(a["trip"])==1 and a["trip"][0].endswith(f"Día {day} de 5")   # Build 336: Puerto Vallarta speaks Spanish
               ,t+f"trip is named once, as Day {day} of 5: {a['trip']}")
        ok(a["dup"]==0,t+f"today's photos are not repeated as small frames ({len(a['imgs'])} photos)")
        ok(not a["tb"],t+"no Not there button on the cover")
        ok(a["heart"],t+"heart is between the halves")
        ok(a["names"]==[],t+f"both photos in: no times on them (337): {a['names']}")
        ok(len(set(a["dots"]))==2 and all("255, 243, 220" not in d for d in a["dots"]),t+f"dots are the two people's colours: {a['dots']}")
        ok(not a["halfwords"] and not a["by"],t+"no Day/Night label or by-line on a posted half")
        ok(a["deckH"]<=a["inH"]+4 and a["deckH"]<150,t+f"task card is as tall as its words: {a['deckH']} for {a['inH']}")
        ok(a["sw"]==393,t+"no sideways scroll"); ok(not pg.errs,t+f"no page errors {pg.errs}")
        if state=="day1" and mode=="dark":
            # the menu holds the way out, with Undo
            pg.click(".h9-more"); step(pg,400); items=pg.evaluate("[...document.querySelectorAll('#m9 button')].map(b=>b.textContent)")
            ok("Turn off trip mode" in items,t+f"menu has Turn off trip mode: {items}")
            pg.screenshot(path=OUT+"/x-menu.png")
            pg.click("#m9 button:has-text('Turn off trip mode')"); step(pg,900)
            ok(not pg.evaluate("document.querySelector('#duoRow').classList.contains('together')"),t+"turning it off brings the two photos back")
            und=pg.evaluate("(()=>{const b=document.querySelector('.toast .undo-btn');return b&&b.offsetParent?b.textContent:null})()"); ok(bool(und),t+f"Undo is offered: {und}")
            pg.screenshot(path=OUT+"/x-off.png")
            if und: pg.click(".toast .undo-btn"); step(pg,900)
            ok(pg.evaluate("document.querySelector('#duoRow').classList.contains('together')"),t+"Undo turns trip mode back on")
            # a posted half opens the photo, with Remove
            pg.click("#duoRow .trip-pair .duo-slot[data-side='left']",position={"x":90,"y":300}); step(pg,700)
            v=pg.evaluate("(()=>{const bg=document.getElementById('photoViewImg').closest('.show');const r=document.getElementById('photoViewRemove');return {open:!!bg,cap:document.getElementById('photoViewCap').textContent,rm:r&&r.style.display!=='none'}})()")
            ok(v["open"] and v["rm"] and "Day 1" in v["cap"],t+f"tap on a posted half opens it with Remove: {v}")
            pg.screenshot(path=OUT+"/x-view.png"); pg.click("#photoViewClose"); step(pg,500)
            # the heart answers
            pg.click("#duoRow > .duo-heart"); step(pg,700)
            m=pg.evaluate("(()=>{const m=[...document.querySelectorAll('.modal-bg.show,.modal.show,[class*=modal]')].filter(e=>e.offsetParent&&/hearts sit/.test(e.textContent))[0];return !!m})()"); ok(m,t+"tap on the heart explains it")
            pg.screenshot(path=OUT+"/x-heart.png")
            pg.keyboard.press("Escape"); step(pg,300)
            pg.evaluate("(()=>{const b=[...document.querySelectorAll('button')].filter(x=>x.offsetParent&&/^(ok|got it|close|nice)/i.test(x.textContent.trim()))[0]; if(b) b.click();})()"); step(pg,600)
            # swipe left = snooze choices, sized to fit; X puts it back
            box=pg.evaluate("(()=>{const b=document.querySelector('.b325-card[data-p=\"0\"]').getBoundingClientRect();return [b.left+b.width*.7,b.top+b.height*.5]})()")
            pg.evaluate("""([x,y])=>{const e=document.elementFromPoint(x,y);const T=(t,px)=>{const touch=new Touch({identifier:1,target:e,clientX:px,clientY:y});e.dispatchEvent(new TouchEvent(t,{bubbles:true,cancelable:true,touches:t==='touchend'?[]:[touch],changedTouches:[touch],targetTouches:t==='touchend'?[]:[touch]}))};T('touchstart',x);for(let i=1;i<=8;i++)T('touchmove',x-i*25);T('touchend',x-200)}""",box); step(pg,1200)
            z=pg.evaluate("(()=>{const c=document.querySelector('.b325-card[data-p=\"0\"]');return {snz:c.classList.contains('snz'),deck:document.querySelector('.b325-deck').offsetHeight,inn:c.querySelector('.b325-in').offsetHeight,opts:[...c.querySelectorAll('.b326-w b')].map(b=>b.textContent)}})()")
            ok(z["snz"] and z["deck"]>=z["inn"] and "After the trip" in z["opts"],t+f"swipe left still asks when, and fits: {z}")
            pg.screenshot(path=OUT+"/x-snooze.png")
            pg.click(".b325-card[data-p='0'] .b326-x"); step(pg,900)
            # tick = done, next card comes up
            before=pg.evaluate("document.querySelector('.b325-card[data-p=\"0\"]').getAttribute('data-k')")
            pg.click(".b325-card[data-p='0'] .b325-ring"); pg.clock.run_for(350); pg.wait_for_timeout(120); pg.screenshot(path=OUT+"/x-tick.png"); step(pg,5000)
            pg.evaluate("document.querySelectorAll('.cel,.celebrate,[class*=celeb]').forEach(e=>e.click&&e.click())"); step(pg,3000)
            after=pg.evaluate("(document.querySelector('.b325-card[data-p=\"0\"]')||{getAttribute(){return null}}).getAttribute('data-k')")
            ok(before!=after,t+f"tick finishes the task and brings the next card: {before} -> {after}")
            pg.screenshot(path=OUT+"/x-after.png")
        cx.close()
    # a normal day keeps its own chips and heart
    cx,pg=open_(b,"normal","dark"); n=pg.evaluate("(()=>{const d=document.querySelector('#duoRow');return {tog:d.classList.contains('together'),chips:[...d.querySelectorAll('.b300-t')].map(e=>e.textContent),heart:!!d.querySelector(':scope > .duo-heart'),menu:null}})()")
    pg.click(".h9-more"); step(pg,400); n["menu"]=pg.evaluate("[...document.querySelectorAll('#m9 button')].map(b=>b.textContent)")
    ok(not n["tog"] and n["chips"]==["10:42 AM","9:15 PM"] and n["heart"] and "Turn off trip mode" not in n["menu"],f"[normal] unchanged: {n}"); ok(not pg.errs,f"[normal] no page errors {pg.errs}"); cx.close()
    # Build 328 (Moody, 23 Dec): a morning with nothing posted yet keeps yesterday's photos up, has no small frames, and no two pieces of text touch
    OV="""(()=>{const L=[];for(const e of document.querySelectorAll('#duoRow *')){if(e.children.length||!e.textContent.trim()||!e.offsetParent)continue;const g=document.createRange();g.selectNodeContents(e);const q=g.getBoundingClientRect();if(q.width>1&&+getComputedStyle(e).opacity>.05)L.push([e.textContent.trim(),q])}
     const im=[...document.querySelectorAll('#duoRow .trip-strip,#duoRow .duo-empty')].filter(e=>e.offsetParent&&e.classList.contains('trip-strip'));const bad=[];for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length;j++){const a=L[i][1],b=L[j][1];if(a.left<b.right-1&&b.left<a.right-1&&a.top<b.bottom-1&&b.top<a.bottom-1)bad.push(L[i][0]+' / '+L[j][0])}
     return {bad,strip:im.length,words:L.map(x=>x[0]),imgs:[...document.querySelectorAll('#duoRow .trip-pair img')].map(i=>i.src.length),op:[...document.querySelectorAll('#duoRow .trip-pair .duo-slot')].map(s=>getComputedStyle(s).opacity),head:document.querySelector('.b300-head').offsetHeight}})()"""
    NOTE="(()=>{const K='us-tasks-rewards-v1',s=JSON.parse(localStorage[K]);s.notes=[{id:'n9',fromId:'p2',toId:'p1',text:'Best day in a long time. Thank you for planning all of it, and for the tacos, and for dancing with me until they closed the place.',date:new Date().toISOString()}];localStorage[K]=JSON.stringify(s)})()"
    for mode in ("dark","light"):
      for state,now,names in (("day2","2026-12-23T17:31:00+00:00",["Day photo","Last night"]),("day2am","2026-12-23T17:31:00+00:00",["10:42 AM","Last night"]),("day0","2026-12-22T15:31:00+00:00",[]),("day3","2026-12-23T05:34:00+00:00",["10:42 AM","9:15 PM"])):
        for note in (0,1):
          cx,pg=open_(b,state,mode,now); t=f"[{state} {mode}{' long note' if note else ''}] "
          if note: pg.evaluate(NOTE); pg.reload(); pg.clock.run_for(7000); pg.wait_for_timeout(600)
          a=pg.evaluate(OV); ok(not a["bad"],t+f"no text on top of other text {a['bad']}"); ok(not a["strip"],t+"no small frames")
          ok(len(a["imgs"])==len(names),t+f"photos on the cover: {len(a['imgs'])}"); ok([w for w in a["words"] if w in ("Yesterday","Last night","Day photo","Night photo","10:42 AM","9:15 PM")]==(names if "Last night" in names or len(names)<2 else []),t+f"chips {names}")   # 337: none once both are in
          if state=="day0": lum=pg.evaluate("[...document.querySelectorAll('#duoRow .trip-pair .duo-empty')].map(e=>getComputedStyle(e,'::before').color.match(/\\d+/g).slice(0,3).reduce((x,y)=>x+ +y,0)/3)"); ok(lum and all((x<120) if mode=="light" else (x>150) for x in lum),t+f"Day and Night are dark ink by day, cream by night {lum}")
          if names: ok(a["op"]==["1","1"] or state=="day3",t+f"photos at full strength {a['op']}")
          ok(not pg.errs,t+f"no page errors {pg.errs}"); step(pg,900); pg.screenshot(path=OUT+f"/y-{state}-{mode}-{note}.png")
          if state=="day2" and mode=="dark" and not note:
            with pg.expect_file_chooser(timeout=4000) as fc: pg.click("#duoRow .trip-pair .duo-slot[data-side='left']",position={"x":90,"y":300})
            ok(bool(fc.value),t+"tap yesterday's morning = add today's")
            pg.click("#duoRow .trip-pair .duo-slot[data-side='right']",position={"x":90,"y":300}); step(pg,700)
            ok("Day 1" in pg.evaluate("document.getElementById('photoViewCap').textContent"),t+"before noon, tap yesterday's evening = open it"); pg.click("#photoViewClose"); step(pg,500)
            pg.click("#duoRow .trip-banner"); step(pg,800); n=pg.evaluate("document.querySelectorAll('#albumGrid .album-cell:not(.b328-add)').length"); lb=pg.evaluate("[...document.querySelectorAll('#albumGrid .album-lab')].map(e=>e.textContent)"); ok(lb==["Day 1, morning","Day 1, evening"],t+f"album labels {lb}"); ok(n==2,t+f"tap the trip = its album ({n} photos)"); pg.screenshot(path=OUT+"/y-album.png")
            pg.evaluate("document.getElementById('albumBg').classList.remove('show')")
            with pg.expect_file_chooser(timeout=4000) as fc: pg.click("#duoRow .trip-pair .duo-slot[data-side='left']",position={"x":90,"y":300})   # 341: the cover half is the button
            fc.value.set_files(OUT+"/post.jpg"); step(pg,1500); pg.wait_for_timeout(900); step(pg,900); pg.screenshot(path=OUT+"/y-frame.png"); ok(pg.evaluate("!document.querySelector('.b330-sheet')"),t+"Post it posts, with no step in between"); step(pg,4000); pg.wait_for_timeout(1500); step(pg,4000)
            z=pg.evaluate("(()=>{const s=JSON.parse(localStorage['us-tasks-rewards-v1']);return [Object.keys(s.tripPhotos).length,[...document.querySelectorAll('#duoRow .trip-pair .duo-name')].map(e=>e.textContent)]})()"); ok(z[0]==3 and z[1][0] not in ("Yesterday","Day photo") and z[1][1]=="Last night",t+f"Post it puts today's morning in, yesterday's evening stays: {z}")
          cx.close()
    b.close()
finally: srv.terminate()
print("\n".join(notes)); print("\n".join(fails) or "ALL PASS"); sys.exit(1 if fails else 0)
