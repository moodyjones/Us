# Build 334 (Moody, 23 Dec 22:45: "Why is this animation broken / what happened to the glass magnifying one?"). Run: python3 tools/check334/opening.py [folder]
# Every opening is stopped and read every 50 ms: one logo at a time, what flies in lands on the logo's own heart and tick, the turns, and the hand-over to the page.
import os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","check327","check327.py"); __file__=R; exec(open(R).read().split("\ntry:\n")[0])
SEQ="hidgadhedibdfcd"
AT="""(ms)=>{const el=document.getElementById('splash');if(!el)return null;el.getAnimations({subtree:true}).forEach(a=>{a.pause();a.currentTime=ms});
 const op=e=>{let o=1;for(;e&&e!==el.parentNode;e=e.parentElement){const c=getComputedStyle(e);if(c.visibility==='hidden'||c.display==='none')return 0;o*=+c.opacity}return o};
 const box=l=>{const r=l.map(e=>e.getBoundingClientRect());return [Math.min(...r.map(x=>x.left)),Math.min(...r.map(x=>x.top)),Math.max(...r.map(x=>x.right)),Math.max(...r.map(x=>x.bottom))]};
 const q=s=>[...el.querySelectorAll(s)],dash=s=>{const e=el.querySelector(s);return e?+parseFloat(getComputedStyle(e).strokeDashoffset):1};
 return {heart:Math.min(...q('.splash-lockup .wm-a,.splash-lockup .wm-b').map(op)),drawn:1-Math.max(dash('.dr-a'),dash('.dr-b')),anyheart:1-Math.min(dash('.dr-a'),dash('.dr-b')),tick:op(q('.splash-lockup .wm-c')[0]),tdrawn:1-dash('.dr-c'),word:op(q('.splash-lockup .wm-i')[0]),
  fly:q('.z9h').map(op)[0]||0,flyt:q('.z9t').map(op)[0]||0,sheet:q('#sp279.zf').map(op)[0]||0,hb:box(q('.splash-lockup .wm-a,.splash-lockup .wm-b')),fb:q('.z9h path').length?box(q('.z9h > i.z9x path, .z9h > i.z9y path')):0,tb:box(q('.splash-lockup .wm-c')),ftb:q('.z9t path:not(.pn)').length?box(q('.z9t path:not(.pn)')):0,rings:q('.sp-ring').map(op),old:!!el.querySelector('#sp279.zg,#sp279 .orb,#sp279 .tk')}}"""
def near(a,b,t=2.5): return bool(a and b) and all(abs(x-y)<=t for x,y in zip(a,b))
def start(b,st,mode,turn,now="2026-12-24T03:05:00+00:00",extra=None,live=False):
    cx=b.new_context(viewport={"width":393,"height":852},device_scale_factor=2,is_mobile=True,has_touch=True,timezone_id="America/Mexico_City",color_scheme=mode); cx.route("**/*", lambda r: r.continue_() if "127.0.0.1" in r.request.url else r.abort()); pg=cx.new_page(); pg.errs=[]; pg.on("pageerror",lambda e:pg.errs.append(str(e)[:160]))
    if not live: pg.clock.install(time=datetime.datetime.fromisoformat(now))
    s=dict(st); s["us-o5-v1"]="done"; [s.pop(k,None) for k in ("us-w2-throw-next","us-w2-ach-next","us-w2-ach-last")]; s["us-mode-v1"]=mode; s["us-w2-open-v3"]=str(turn); s["us-w2-open-v1"]="0"; s.update(extra or {})
    pg.add_init_script("(()=>{const s="+json.dumps(s)+";if(!sessionStorage.x9){sessionStorage.x9=1;for(const a in s)localStorage.setItem(a,s[a]);if(!s.x350)localStorage.setItem('us-w2-big',new Date().toLocaleDateString('en-CA'))}})()"); pg.goto(f"http://127.0.0.1:{PORT}/index.html"); return cx,pg
try:
  with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    cx,pg=open_(b,"day2","dark","2026-12-24T03:05:00+00:00"); st=pg.evaluate("Object.fromEntries(Object.entries(localStorage))"); cx.close()
    # a couple with a history, so the numbers on the two strands are there (350)
    K="us-tasks-rewards-v1"; j=json.loads(st[K]); D=lambda n:(datetime.date(2026,12,23)-datetime.timedelta(days=n)).isoformat(); G={"photo":"data:image/gif;base64,R0lGODlhAQABAAAAACw="}; bare=json.dumps({**j,"album":{},"tasks":[],"tripPhotos":{},"songs":{},"notes":[],"dailyPhotos":{},"installedAt":"2026-12-22"})
    j["installedAt"]="2026-09-14"; j["album"]={D(i):{"p1":{**G,"at":D(i)+"T15:00:00Z"},"p2":{**G,"at":D(i)+"T1"+("2" if i%3 else "8")+":00:00Z"}} for i in range(1,60)}; j["tasks"]+=[{"id":f"d{i}","title":"x","status":"done","assignedTo":"both","listId":"list-todo","completedAt":D(i)+"T18:00:00Z"} for i in range(1,30)]; st[K]=json.dumps(j)
    for mode in ("dark","light"):
      for k in "gefchi":
        cx,pg=start(b,st,mode,SEQ.index(k)); t=f"[{k.upper()} {mode}] "; F=[(ms,pg.evaluate(AT,ms)) for ms in range(0,5250 if k in "gefc" else 6500,50)]; F=[(m,f) for m,f in F if f]; ok(len(F)>90 and not pg.errs,t+f"plays, no errors {pg.errs}")
        two=[m for m,f in F if (f["fly"]>.05 and min(f["heart"],f["anyheart"])>.05 and not near(f["hb"],f["fb"])) or (f["flyt"]>.05 and min(f["tick"],f["tdrawn"])>.05 and not near(f["tb"],f["ftb"])) or (f["sheet"]>.02 and max(f["word"],f["heart"])>.02) or f["old"]]
        bg=pg.evaluate("(()=>{const e=document.querySelector('#sp279.zf')||document.getElementById('splash');return getComputedStyle(e).backgroundColor.match(/\\d+/g).slice(0,3).reduce((a,b)=>a+ +b,0)})()"); ok((bg>600)==(mode=="light"),t+f"day is day, night is night {bg}")
        ok(not two,t+f"never two logos at once {two[:6]}")
        if k in "gi": h=[f for m,f in F if f["fly"]>.05][-1]; ok(near(h["hb"],h["fb"]),t+f"the two hearts end exactly on the logo's heart {[round(x) for x in h['hb']]}"); gap=[m for m,f in F if m>1000 and f["fly"]<.5 and min(f["heart"],f["drawn"])<.5]; ok(not gap,t+f"the heart never blinks out {gap}")
        if k in "eh": h=[f for m,f in F if f["flyt"]>.05][-1]; ok(near(h["tb"],h["ftb"]),t+"the tick ends exactly on the logo's tick"); gap=[m for m,f in F if m>1700 and f["flyt"]<.5 and min(f["tick"],f["tdrawn"])<.5]; ok(not gap,t+f"the tick never blinks out {gap}")
        if k in "hi":   # 351: one side is the mirror of the other, and nothing touches (Moody, 31 Dec: "a lot of problems with symmetry and overlaps")
            import io; from PIL import Image,ImageFilter,ImageChops,ImageStat
            pg.add_style_tag(content="#sp279 .st,#sp279 .hc{visibility:hidden!important}")
            for ms in ((500,1000,1900,2700) if k=="h" else (700,1400,1950,2300)):
                pg.evaluate(AT,ms); im=Image.open(io.BytesIO(pg.screenshot())).convert("RGB"); r,g,bb=ImageChops.difference(im,im.filter(ImageFilter.GaussianBlur(40))).split(); m=ImageChops.lighter(ImageChops.lighter(r,g),bb).point(lambda v:255 if v>45 else 0); W,H2=m.size
                mm=m.transpose(Image.FLIP_LEFT_RIGHT); near2=m.filter(ImageFilter.MaxFilter(9)); off=ImageStat.Stat(ImageChops.subtract(mm,near2)).sum[0]/max(1,ImageStat.Stat(m).sum[0]); ok(off<.03 and ImageStat.Stat(m).sum[0]>255*800,t+f"{ms}: left mirrors right ({off:.1%} off)")
                if k=="i" and ms in (1400,1950):
                    c=[m.crop((x,0,x+1,H2)).getbbox() is not None for x in range(W//2)]; runs=sum(1 for x in range(W//2) if c[x] and not (x and c[x-1])); ok(runs==2 and not c[-1],t+f"{ms}: line, gap, heart, gap ({runs})")
            pg.evaluate(AT,6450)
        ok(all(max([0]+f["rings"])<.02 for m,f in F) or k not in "hi",t+"no ring crosses the words")
        l=F[-1][1]; ok(min(l["heart"],l["drawn"],l["tick"],l["tdrawn"],l["word"])>.98,t+"ends on the whole logo"); ok(max(F[1][1]["rings"] or [0])<.02,t+"no stray ring at the start"); cx.close()
    # the glass one, in real time
    cx,pg=start(b,st,"dark",2,live=True); pg.wait_for_timeout(700); g=pg.evaluate("(()=>{const e=document.getElementById('splash');return e&&[!!document.querySelector('#spLens canvas'),e.classList.contains('sp-hold'),getComputedStyle(e.querySelector('.splash-lockup')).visibility]})()"); ok(g==[True,True,"hidden"],f"[D] the glass opening runs, the logo waits {g}")
    pg.wait_for_function("document.querySelector('#splash')&&!document.getElementById('spLens')",timeout=9000); pg.wait_for_timeout(1200); g=pg.evaluate("(()=>{const e=document.getElementById('splash');return e&&[getComputedStyle(e.querySelector('.splash-lockup')).visibility,+getComputedStyle(e.querySelector('.splash-lockup')).opacity,+getComputedStyle(e).opacity]})()"); ok(g==["visible",1,1],f"[D] then the logo comes in whole {g}")
    pg.wait_for_function("!document.getElementById('splash')",timeout=9000); pg.wait_for_timeout(1500); ok(not pg.evaluate("[...document.querySelectorAll('.b298-on-stage')].some(e=>document.getElementById('w2Over').compareDocumentPosition(e)&4)"),"[D] the page after it is clean"); ok(not pg.errs,f"[D] no errors {pg.errs}"); cx.close()
    # turns
    N="()=>[localStorage['us-w2-open-v3'],document.getElementById('splash').getAttribute('data-y'),document.getElementById('splash').getAttribute('data-z'),document.getElementById('splash').getAttribute('data-x')]"
    got=[]; 
    for i in range(len(SEQ)): cx,pg=start(b,st,"dark",i); v=pg.evaluate(N); got.append(v[2] or v[1]); ok(v[0]==str((i+1)%len(SEQ)),f"turn {i} moves on"); cx.close()
    ok("".join(got).replace("a","a")==SEQ or "".join(got)==SEQ.replace("a","c"),f"the glass one every third time {got}")
    ach={"us-w2-ach-next":json.dumps({"big":"50","title":"things done","sub":"x"})}; cx,pg=start(b,st,"dark",2,extra=ach); v=pg.evaluate(N); ok(v==["2","c",None,"throw"],f"an achievement day keeps the glass one's turn {v}"); cx.close()
    cx,pg=start(b,st,"dark",2,now="2026-12-27T17:00:00+00:00"); v=pg.evaluate(N); ok(v[0]=="2" and v[1]=="c",f"Sunday keeps its turn too {v}"); cx.close();
    # 350: what the two openings say. Real numbers only; a big day jumps the queue once; a couple with no history gets the plain opening at once.
    SAY="()=>{const e=document.getElementById('splash'),x=window.__say350();return [e.getAttribute('data-z'),x.a,x.b,localStorage['us-w2-open-v3'],localStorage['us-w2-big'],e.style.getPropertyValue('--o'),[...document.querySelectorAll('#sp279 .st')].map(g=>g.textContent)]}"
    def say(turn,now,**k):
        x={"x350":"1",**k}; cx,pg=start(b,st,"dark",turn,now=now,extra=x); v=pg.evaluate(SAY); ok(not pg.errs,f"no errors {pg.errs}"); cx.close(); return v
    v=say(5,"2027-01-01T03:00:00+00:00"); ok(v[:2]==["i","Last night of 2026."] and v[2]=="You both posted on 59 days of it." and v[3]=="5" and v[4]=="2026-12-31",f"New Year's Eve opens on today, once, and keeps the turn {v}")
    v=say(5,"2027-01-01T03:00:00+00:00",**{"us-w2-big":"2026-12-31"}); ok(v[0] is None and v[3]=="6",f"the second time that day it is the next one's turn {v}")
    v=say(1,"2027-01-01T18:00:00+00:00"); ok(v[1]=="Day one of 2027.",f"New Year's Day {v}")
    v=say(0,"2027-01-05T18:00:00+00:00"); ok(v[0]=="h" and v[6][0]=="114days of you two" and "40times Rae posted first" in v[6] and len(v[6])==3,f"three of their own numbers {v}")
    v=say(0,"2026-12-24T03:05:00+00:00",**{K:bare}); ok(v[0] is None and v[5]=="0s",f"no history: straight to the logo, no wait {v}"); b.close()
except Exception as e: fails.append("FAIL stopped: "+str(e)[:300])
finally: srv.terminate()
print("\n".join(notes+fails)); print("ALL PASS" if not fails else f"{len(fails)} FAILED"); sys.exit(bool(fails))
