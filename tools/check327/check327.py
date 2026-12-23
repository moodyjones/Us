# Build 327 checks (Moody, 22 Dec 2026). Run before any Today build is shown: python3 tools/check327/check327.py
# Sample data and drawn stand-in photos only; every outside address is blocked. Fails loudly. Every part of the trip-day cover has one job and shows once.
import sys, json, time, subprocess, os, datetime
from playwright.sync_api import sync_playwright
HERE=os.path.dirname(os.path.abspath(__file__)); REPO=sys.argv[1] if len(sys.argv)>1 else os.path.join(HERE,"..",".."); OUT=os.environ.get("OUT","/tmp/check327"); os.makedirs(OUT,exist_ok=True); PORT=8399
srv=subprocess.Popen([sys.executable,"-m","http.server",str(PORT),"--bind","127.0.0.1"],cwd=REPO,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(.8)
subprocess.run([sys.executable,os.path.join(HERE,"photos.py"),OUT],check=True); P=json.load(open(os.path.join(OUT,"photos.json"))); SEED=open(os.path.join(HERE,"seed.js")).read()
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
    pg.goto(f"http://127.0.0.1:{PORT}/index.html"); pg.clock.run_for(7000); pg.wait_for_timeout(700)
    return cx,pg
def step(pg,ms=1200): pg.clock.run_for(ms); pg.wait_for_timeout(250)
AUDIT="""(() => { const vis=e=>{const b=e.getBoundingClientRect(),c=getComputedStyle(e);return b.width>1&&b.height>1&&c.display!=='none'&&c.visibility!=='hidden'&&+c.opacity>0.05};
 const duo=document.querySelector('#duoRow'); const txt=[...document.querySelectorAll('#w2Over *, #b325 *')].filter(e=>vis(e)&&e.children.length===0).map(e=>e.textContent.trim()).filter(Boolean);
 const imgs=[...duo.querySelectorAll('img')].filter(vis).map(i=>i.src.slice(-60));
 const small=[...document.querySelectorAll('#w2Over button, #b325 button')].filter(vis).map(e=>{const b=e.getBoundingClientRect();const a=getComputedStyle(e,'::after'),bf=getComputedStyle(e,'::before');return [Math.round(b.width),Math.round(b.height),(e.getAttribute('aria-label')||e.textContent||'').trim().slice(0,30)]}).filter(x=>x[1]<30);
 return {together:duo.classList.contains('together'), trip:txt.filter(t=>/Puerto Vallarta/.test(t)), imgs, dup:(()=>{const c=[...duo.querySelectorAll('.trip-pair img')].map(i=>i.src);return [...duo.querySelectorAll('.trip-strip img')].filter(i=>c.includes(i.src)).length + duo.querySelectorAll('.trip-strip .is-today').length})(), tb:!!duo.querySelector('.tb271'), heart:!!(duo.querySelector('.duo-heart')&&vis(duo.querySelector('.duo-heart'))),
  dots:[...duo.querySelectorAll('.trip-pair .duo-slot')].map(s=>getComputedStyle(s.querySelector('.duo-name'),'::before').backgroundColor), names:[...duo.querySelectorAll('.trip-pair .duo-name')].filter(vis).map(e=>e.textContent),
  halfwords:txt.filter(t=>/^(Morning|Evening)$/.test(t)), by:txt.filter(t=>/^by /.test(t)), deckH:document.querySelector('.b325-deck').offsetHeight, inH:(document.querySelector('.b325-card[data-p="0"] .b325-in')||{}).offsetHeight, small, sw:document.documentElement.scrollWidth}; })()"""
try:
  with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--no-sandbox'])
    for mode in ("dark","light"):
      for state,day in (("day1",1),("day3",3)):
        cx,pg=open_(b,state,mode); a=pg.evaluate(AUDIT); t=f"[{state} {mode}] "
        ok(a["together"],t+"trip cover is on")
        ok(len(a["trip"])==1 and a["trip"][0].endswith(f"Day {day} of 5"),t+f"trip is named once, as Day {day} of 5: {a['trip']}")
        ok(a["dup"]==0,t+f"today's photos are not repeated as small frames ({len(a['imgs'])} photos)")
        ok(not a["tb"],t+"no Not there button on the cover")
        ok(a["heart"],t+"heart is between the halves")
        ok(a["names"]==["10:42 AM","9:15 PM"],t+f"each half shows its time: {a['names']}")
        ok(len(set(a["dots"]))==2 and all("255, 243, 220" not in d for d in a["dots"]),t+f"dots are the two people's colours: {a['dots']}")
        ok(not a["halfwords"] and not a["by"],t+"no Morning/Evening label or by-line on a posted half")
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
    b.close()
finally: srv.terminate()
print("\n".join(notes)); print("\n".join(fails) or "ALL PASS"); sys.exit(1 if fails else 0)
