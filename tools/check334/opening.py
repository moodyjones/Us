# Build 334 (Moody, 23 Dec 22:45: "Why is this animation broken / what happened to the glass magnifying one?"). Run: python3 tools/check334/opening.py [folder]
# Every opening is stopped and read every 50 ms: one logo at a time, what flies in lands on the logo's own heart and tick, the turns, and the hand-over to the page.
import os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","check327","check327.py"); __file__=R; exec(open(R).read().split("\ntry:\n")[0])
SEQ="dgadebdfc"
AT="""(ms)=>{const el=document.getElementById('splash');if(!el)return null;el.getAnimations({subtree:true}).forEach(a=>{a.pause();a.currentTime=ms});
 const op=e=>{let o=1;for(;e&&e!==el.parentNode;e=e.parentElement){const c=getComputedStyle(e);if(c.visibility==='hidden'||c.display==='none')return 0;o*=+c.opacity}return o};
 const box=l=>{const r=l.map(e=>e.getBoundingClientRect());return [Math.min(...r.map(x=>x.left)),Math.min(...r.map(x=>x.top)),Math.max(...r.map(x=>x.right)),Math.max(...r.map(x=>x.bottom))]};
 const q=s=>[...el.querySelectorAll(s)],dash=s=>{const e=el.querySelector(s);return e?+parseFloat(getComputedStyle(e).strokeDashoffset):1};
 return {heart:Math.min(...q('.splash-lockup .wm-a,.splash-lockup .wm-b').map(op)),drawn:1-Math.max(dash('.dr-a'),dash('.dr-b')),anyheart:1-Math.min(dash('.dr-a'),dash('.dr-b')),tick:op(q('.splash-lockup .wm-c')[0]),tdrawn:1-dash('.dr-c'),word:op(q('.splash-lockup .wm-i')[0]),
  fly:q('.z9h').map(op)[0]||0,flyt:q('.z9t').map(op)[0]||0,sheet:q('#sp279.zf').map(op)[0]||0,hb:box(q('.splash-lockup .wm-a,.splash-lockup .wm-b')),fb:q('.z9h path').length?box(q('.z9h > i.z9x path, .z9h > i.z9y path')):0,tb:box(q('.splash-lockup .wm-c')),ftb:q('.z9t path').length?box(q('.z9t path')):0,rings:q('.sp-ring').map(op),old:!!el.querySelector('#sp279.zg,#sp279 .orb,#sp279 .tk')}}"""
def near(a,b,t=2.5): return bool(a and b) and all(abs(x-y)<=t for x,y in zip(a,b))
def start(b,st,mode,turn,now="2026-12-24T03:05:00+00:00",extra=None,live=False):
    cx=b.new_context(viewport={"width":393,"height":852},device_scale_factor=2,is_mobile=True,has_touch=True,timezone_id="America/Mexico_City",color_scheme=mode); cx.route("**/*", lambda r: r.continue_() if "127.0.0.1" in r.request.url else r.abort()); pg=cx.new_page(); pg.errs=[]; pg.on("pageerror",lambda e:pg.errs.append(str(e)[:160]))
    if not live: pg.clock.install(time=datetime.datetime.fromisoformat(now))
    s=dict(st); s["us-o5-v1"]="done"; [s.pop(k,None) for k in ("us-w2-throw-next","us-w2-ach-next","us-w2-ach-last")]; s["us-mode-v1"]=mode; s["us-w2-open-v2"]=str(turn); s["us-w2-open-v1"]=str("abcdefg".index(SEQ[turn])); s.update(extra or {})
    pg.add_init_script("(()=>{const s="+json.dumps(s)+";if(!sessionStorage.x9){sessionStorage.x9=1;for(const a in s)localStorage.setItem(a,s[a])}})()"); pg.goto(f"http://127.0.0.1:{PORT}/index.html"); return cx,pg
try:
  with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    cx,pg=open_(b,"day2","dark","2026-12-24T03:05:00+00:00"); st=pg.evaluate("Object.fromEntries(Object.entries(localStorage))"); cx.close()
    for mode in ("dark","light"):
      for k in "gefc":
        cx,pg=start(b,st,mode,SEQ.index(k)); t=f"[{k.upper()} {mode}] "; F=[(ms,pg.evaluate(AT,ms)) for ms in range(0,5250,50)]; F=[(m,f) for m,f in F if f]; ok(len(F)>90 and not pg.errs,t+f"plays, no errors {pg.errs}")
        two=[m for m,f in F if (f["fly"]>.05 and min(f["heart"],f["anyheart"])>.05 and not near(f["hb"],f["fb"])) or (f["flyt"]>.05 and min(f["tick"],f["tdrawn"])>.05 and not near(f["tb"],f["ftb"])) or (f["sheet"]>.02 and max(f["word"],f["heart"])>.02) or f["old"]]
        bg=pg.evaluate("(()=>{const e=document.querySelector('#sp279.zf')||document.getElementById('splash');return getComputedStyle(e).backgroundColor.match(/\\d+/g).slice(0,3).reduce((a,b)=>a+ +b,0)})()"); ok((bg>600)==(mode=="light"),t+f"day is day, night is night {bg}")
        ok(not two,t+f"never two logos at once {two[:6]}")
        if k=="g": h=[f for m,f in F if f["fly"]>.05][-1]; ok(near(h["hb"],h["fb"]),t+f"the two hearts end exactly on the logo's heart {[round(x) for x in h['hb']]}"); gap=[m for m,f in F if m>1000 and f["fly"]<.5 and min(f["heart"],f["drawn"])<.5]; ok(not gap,t+f"the heart never blinks out {gap}")
        if k=="e": h=[f for m,f in F if f["flyt"]>.05][-1]; ok(near(h["tb"],h["ftb"]),t+"the tick ends exactly on the logo's tick"); gap=[m for m,f in F if m>1700 and f["flyt"]<.5 and min(f["tick"],f["tdrawn"])<.5]; ok(not gap,t+f"the tick never blinks out {gap}")
        l=F[-1][1]; ok(min(l["heart"],l["drawn"],l["tick"],l["tdrawn"],l["word"])>.98,t+"ends on the whole logo"); ok(max(F[1][1]["rings"] or [0])<.02,t+"no stray ring at the start"); cx.close()
    # the glass one, in real time
    cx,pg=start(b,st,"dark",0,live=True); pg.wait_for_timeout(700); g=pg.evaluate("(()=>{const e=document.getElementById('splash');return e&&[!!document.querySelector('#spLens canvas'),e.classList.contains('sp-hold'),getComputedStyle(e.querySelector('.splash-lockup')).visibility]})()"); ok(g==[True,True,"hidden"],f"[D] the glass opening runs, the logo waits {g}")
    pg.wait_for_function("document.querySelector('#splash')&&!document.getElementById('spLens')",timeout=9000); pg.wait_for_timeout(1200); g=pg.evaluate("(()=>{const e=document.getElementById('splash');return e&&[getComputedStyle(e.querySelector('.splash-lockup')).visibility,+getComputedStyle(e.querySelector('.splash-lockup')).opacity,+getComputedStyle(e).opacity]})()"); ok(g==["visible",1,1],f"[D] then the logo comes in whole {g}")
    pg.wait_for_function("!document.getElementById('splash')",timeout=9000); pg.wait_for_timeout(1500); ok(not pg.evaluate("[...document.querySelectorAll('.b298-on-stage')].some(e=>document.getElementById('w2Over').compareDocumentPosition(e)&4)"),"[D] the page after it is clean"); ok(not pg.errs,f"[D] no errors {pg.errs}"); cx.close()
    # turns
    N="()=>[localStorage['us-w2-open-v2'],document.getElementById('splash').getAttribute('data-y'),document.getElementById('splash').getAttribute('data-z'),document.getElementById('splash').getAttribute('data-x')]"
    got=[]; 
    for i in range(9): cx,pg=start(b,st,"dark",i); v=pg.evaluate(N); got.append(v[2] or v[1]); ok(v[0]==str((i+1)%9),f"turn {i} moves on"); cx.close()
    ok("".join(got).replace("a","a")==SEQ or "".join(got)==SEQ.replace("a","c"),f"the glass one every third time {got}")
    ach={"us-w2-ach-next":json.dumps({"big":"50","title":"things done","sub":"x"})}; cx,pg=start(b,st,"dark",0,extra=ach); v=pg.evaluate(N); ok(v==["0","c",None,"throw"],f"an achievement day keeps the glass one's turn {v}"); cx.close()
    cx,pg=start(b,st,"dark",0,now="2026-12-27T17:00:00+00:00"); v=pg.evaluate(N); ok(v[0]=="0" and v[1]=="c",f"Sunday keeps its turn too {v}"); cx.close(); b.close()
except Exception as e: fails.append("FAIL stopped: "+str(e)[:300])
finally: srv.terminate()
print("\n".join(notes+fails)); print("ALL PASS" if not fails else f"{len(fails)} FAILED"); sys.exit(bool(fails))
