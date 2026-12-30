# Build 343 checks: the 31st. Opening the trophies, the title, next year, January, the trophy room. python3 tools/check343/open.py
# Uses check340's made-up year. SHOTS=1 saves pictures to $OUT.
import sys, os, re
HERE=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(HERE,"..","check327","check327.py"); __file__=R
if len(sys.argv)<2: sys.argv=[R,os.path.join(HERE,"..","..")]
os.environ.setdefault("OUT","/tmp/check343")
exec(open(R).read().split("\ntry:\n")[0])
SHOTS=os.environ.get("SHOTS")=="1"
YEAR=re.search(r'YEAR="""(.*?)"""',open(os.path.join(HERE,"..","check340","year.py")).read(),re.S).group(1)
GIVE="""()=>{ const K='us-tasks-rewards-v1'; const s=JSON.parse(localStorage.getItem(K)); const own=localStorage.getItem('us-owner')||s.currentUser; const ids=s.people.map(p=>p.id);
 s.year={'2026':{give:{}}}; ids.forEach((p,i)=>{ s.year['2026'].give[p]={at:'2026-12-29T10:0'+i+':00.000Z',items:[{f:'steps',n:'Carried October '+p,w:'68 things done that month, the most of you two',s:'You held the whole month. I noticed every bit. '+p},{f:'disc',n:'The long run '+p,w:'41 days in a row without a miss',s:''},{f:'gem',n:'Best trip planner '+p,w:'',s:'Do it again in spring.'}]} });
 s.savedAt=new Date().toISOString(); localStorage.setItem(K,JSON.stringify(s)); return ids }"""
def reload(pg):
    pg.goto(f"http://127.0.0.1:{PORT}/index.html"); pg.clock.run_for(7000); pg.wait_for_timeout(700)
def year(b,mode,now):
    cx,pg=open_(b,"day3",mode,now=now); pg.evaluate(YEAR); pg.evaluate(GIVE); reload(pg); return cx,pg
SR="document.getElementById('y340').shadowRoot"
Q="(sel)=>{const e="+SR+".querySelector(sel); return e?e.textContent.trim():null}"
def tap(pg,sel,ms=1500): pg.evaluate("(sel)=>"+SR+".querySelector(sel).click()",sel); step(pg,ms)
VIS="""()=>{const r=document.getElementById('y340').shadowRoot; const on=r.querySelector('.scr.on'); const root=r.querySelector('.root');
 const o={small:[], fonts:new Set(), sizes:new Set(), empty:[]};
 on.querySelectorAll('*').forEach(e=>{ if(e.closest('svg')||e.hidden||e.closest('[hidden]')) return; const b=e.getBoundingClientRect(); if(!b.width) return; const cs=getComputedStyle(e);
   if([...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim())){ o.fonts.add(cs.fontFamily.split(',')[0].replace(/"/g,'')); o.sizes.add(cs.fontSize); if(/undefined|NaN|null|\\[object/.test(e.textContent)) o.empty.push(e.textContent.slice(0,40)); }
   if((e.tagName==='BUTTON'||e.tagName==='INPUT')&&(b.height<44||b.width<44)) o.small.push((e.textContent||e.placeholder).trim().slice(0,14)+' '+Math.round(b.width)+'x'+Math.round(b.height)); });
 return {id:on.id,side:root.scrollWidth-root.clientWidth,small:o.small,fonts:[...o.fonts],sizes:[...o.sizes],empty:o.empty} }"""
faces=set(); sizes=set()
def look(pg,t,name,mode):
    v=pg.evaluate(VIS); faces.update(v["fonts"]); sizes.update(v["sizes"])
    ok(v["side"]<=0,t+f"{v['id']}: no sideways scroll ({v['side']})"); ok(not v["small"],t+f"{v['id']}: buttons and boxes are 44px or more {v['small']}"); ok(not v["empty"],t+f"{v['id']}: no undefined or NaN {v['empty']}")
    if SHOTS: pg.wait_for_timeout(3600); pg.screenshot(path=OUT+f"/{mode}-{name}.png")
    # nothing dark leaks in along the foot of the screen (a closed pop-up's shadow did, by day, live in 340 to 342)
    import io; from PIL import Image
    im=Image.open(io.BytesIO(pg.screenshot())).convert("L"); w,h=im.size; f=[im.getpixel((int(w*.62),y)) for y in (int(h*.9),h-6)]
    ok(abs(f[0]-f[1])<=24,f"[31st {mode}] {name}: no dark band at the foot {f}")
    return v["id"]
try:
  with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--no-sandbox'])
    # before the 31st nothing of the other person's is handed over
    cx,pg=year(b,"dark","2026-12-29T18:00:00+00:00")
    r=pg.evaluate("(()=>{const Y=window.__y340; return {open:Y.canOpen(),forMe:Y.gifts().forMe.length,fromMe:Y.gifts().fromMe.length,card:(document.getElementById('y340Card')||{}).textContent||''}})()")
    ok(r["open"] is False and r["forMe"]==0 and r["fromMe"]==3 and "Sealed until the 31st" in r["card"],f"[29th] sealed stays sealed: {r['open']}, {r['forMe']} handed over, card: {r['card'][:40]}")
    pg.evaluate("window.__y340ui.open('room')"); step(pg,900)
    o=pg.evaluate("window.__y340.other()"); txt=pg.evaluate(SR+".querySelector('.root').innerHTML")
    ok(("Carried October "+o) not in txt and pg.evaluate(SR+".querySelector('#shelf1').hidden"),"[29th] the trophy room shows only what you gave; theirs is not in the page")
    cx.close()
    for mode in ("dark","light"):
        cx,pg=year(b,mode,"2026-12-31T20:00:00+00:00"); t=f"[31st {mode}] "
        me=pg.evaluate("window.__y340.me()"); o=pg.evaluate("window.__y340.other()")
        ok(not pg.errs,t+f"no page errors {pg.errs}")
        c=pg.evaluate("(()=>{const e=document.getElementById('y340Card'); e&&e.scrollIntoView({block:'center'}); return e?e.textContent:''})()")
        ok("Your 2026 is ready" in c and "Open 2026" in c,t+f"the card opens the year: {c[:50]}")
        if SHOTS: step(pg,500); pg.wait_for_timeout(500); pg.screenshot(path=OUT+f"/{mode}-card.png")
        pg.evaluate("window.__dd325=function(){return {items:[{label:'No phones at dinner'},{label:'Move for 30 minutes'},{label:'In bed by 11'},{label:'Read ten pages'}]}}")
        g=pg.evaluate("(()=>{const r=q=>{const b=document.querySelector(q).getBoundingClientRect();return [Math.round(b.left),Math.round(b.right)]};const e=document.querySelector('#y340Card .y340-b2'),p=document.createElement('i');p.style.background='var(--wg-btn)';e.parentElement.appendChild(p);const m=getComputedStyle(p).backgroundImage===getComputedStyle(e).backgroundImage;p.remove();return {card:r('#y340Card'),deck:r('#b325 .b325-deck'),main:m}})()")
        ok(max(abs(a-b) for a,b in zip(g["card"],g["deck"]))<=1 and g["main"],t+f"the card is as wide as the day's card, with a main button {g}")
        pg.click("#y340Card button[data-y='open']"); step(pg,2500)
        names=[]
        for k in range(3):
            ok(look(pg,t,f"hand{k}",mode)=="s-hand",t+f"trophy {k+1} is on the stand")
            names.append(pg.evaluate(Q,"#handName")); 
            if k==1: ok(pg.evaluate(SR+".querySelector('#handSay').hidden"),t+"a trophy with no toast shows no empty quote marks")
            if k==0: ok("I noticed every bit" in (pg.evaluate(Q,"#handSay") or ""),t+"the toast is theirs, word for word")
            tap(pg,"#raise",1800)
        ok(names==["Carried October "+o,"The long run "+o,"Best trip planner "+o],t+f"the three are the ones the other person sealed, in order: {names}")
        ok(look(pg,t,"title",mode)=="s-title" and pg.evaluate(Q,"#ttl").startswith("The year") and pg.evaluate(Q,"#ttlY")=="2026",t+f"the title: {pg.evaluate(Q,'#ttl')} / {(pg.evaluate(Q,'#ttlWhy') or '')[:60]}")
        tap(pg,".scr.on [data-next]",1500)
        ok(pg.evaluate(Q,"#nxH")=="2027, on the table." and pg.evaluate(SR+".querySelector('#nxGo').disabled"),t+"next year starts with nothing picked and Save off")
        pg.evaluate("(()=>{const i="+SR+".querySelector('#nxIn'); i.value='Lisbon'; i.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',bubbles:true}))})()"); step(pg,400)
        n=pg.evaluate(SR+".querySelectorAll('#nxPlaces .pk').length"); pg.evaluate(SR+".querySelector('#nxPlaces .pk').click()"); step(pg,300)
        look(pg,t,"next",mode)
        ok(n>=2 and "Lisbon" in pg.evaluate(Q,"#nxPlaces") and not pg.evaluate(SR+".querySelector('#nxGo').disabled"),t+f"a typed place joins the picks and Save turns on ({n} places)")
        tap(pg,"#nxGo",1200)
        s=pg.evaluate("window.__y340.next()"); ok(bool(s["mine"]) and "Lisbon" in s["mine"]["places"] and "hasn" in (pg.evaluate(Q,"#nxBoth") or ""),t+f"next year is saved and says the other hasn't picked: {s['mine'] and s['mine']['places']}")
        tap(pg,"#nxGo",1500)
        ok(look(pg,t,"jan",mode)=="s-jan" and pg.evaluate(Q,"#janH")=="Three for January.",t+f"January offers the December habits: {pg.evaluate(Q,'#janH')}")
        for k in (0,1,3): pg.evaluate(f"{SR}.querySelectorAll('#habs .st')[{k}].click()"); step(pg,200)
        pg.evaluate(f"{SR}.querySelectorAll('#habs .st')[2].click()"); step(pg,200)
        ok(pg.evaluate(SR+".querySelectorAll('#habs .st[aria-pressed=\"true\"]').length")==3,t+"no more than three can be kept")
        tap(pg,"#lock",1500); j=pg.evaluate("window.__y340.jan()")
        ok(bool(j["mine"]) and j["mine"]["keep"]==["No phones at dinner","Move for 30 minutes","Read ten pages"] and pg.evaluate(Q,"#janH")=="January is set.",t+f"January is locked with those three: {j['mine'] and j['mine']['keep']}")
        if SHOTS: pg.wait_for_timeout(1500); pg.screenshot(path=OUT+f"/{mode}-jan-locked.png")
        tap(pg,"#lock",1500)
        ok(look(pg,t,"room",mode)=="s-room" and pg.evaluate(SR+".querySelectorAll('#shelf1 button').length")==3 and pg.evaluate(SR+".querySelectorAll('#shelf2 button').length")==3,t+"the trophy room has both shelves")
        pg.evaluate(SR+".querySelector('#shelf1 button').click()"); step(pg,700)
        ok("I noticed every bit" in pg.evaluate(Q,"#shBody") and pg.evaluate(SR+".querySelector('#sheet').classList.contains('on')"),t+"a tap on a trophy opens its toast")
        if SHOTS: pg.wait_for_timeout(700); pg.screenshot(path=OUT+f"/{mode}-sheet.png")
        tap(pg,"#shX",500); tap(pg,"#rmGo",900)
        ok(pg.evaluate("document.getElementById('y340').hidden") and "2026, kept." in pg.evaluate("document.getElementById('y340Card').textContent"),t+"Done closes it and the card reads 2026, kept.")
        reload(pg)
        r=pg.evaluate("(()=>{const Y=window.__y340; return [Y.next().mine.places.includes('Lisbon'), Y.jan().mine.keep.length, Y.sealed().mine]})()"); ok(r==[True,3,3],t+f"next year, January and the trophies survive a reload: {r}")
        m=pg.evaluate("""(()=>{const K='us-tasks-rewards-v1',Y=window.__y340,me=Y.me(),o=Y.other(); const a=JSON.parse(localStorage.getItem(K)); const b=JSON.parse(JSON.stringify(a)); b.savedAt=new Date(Date.now()+5000).toISOString();
          delete b.year['2026'].next[me]; delete b.year['2026'].jan[me]; b.year['2026'].next[o]={places:['Lisbon','Tokyo'],things:[],at:new Date().toISOString()}; b.year['2026'].jan[o]={keep:['X'],at:new Date().toISOString()};
          const k=x=>['give','next','jan'].map(q=>Object.keys(x.year['2026'][q]||{}).sort().join('+')).join(' '); return [k(Y._merge(a,b)),k(Y._merge(b,a))]})()""")
        ok(m==["p1+p2 p1+p2 p1+p2"]*2,t+f"merging two phones keeps both people's trophies, picks and habits, either way round: {m}")
        pg.evaluate("""(()=>{const K='us-tasks-rewards-v1',Y=window.__y340,o=Y.other(); const s=JSON.parse(localStorage.getItem(K)); s.year['2026'].next[o]={places:['lisbon ','Tokyo'],things:[],at:new Date().toISOString()}; s.savedAt=new Date().toISOString(); localStorage.setItem(K,JSON.stringify(s))})()"""); reload(pg)
        ok(pg.evaluate("window.__y340.next().both.places")==["Lisbon"],t+"what you both picked is found, whatever the capitals")
        ok(not pg.errs,t+f"no page errors at the end {pg.errs}"); cx.close()
    ok(faces<= {"Instrument Serif","WeUI"},f"two typefaces: {faces}"); ok(sizes<= {"13px","15px","17px","26px","34px","46px","88px"},f"sizes on the scale: {sizes}")
    # the first week of January still belongs to the year just ended
    cx,pg=year(b,"dark","2027-01-03T18:00:00+00:00")
    r=pg.evaluate("(()=>{const Y=window.__y340; return [Y.year(),Y.canOpen(),Y.days().n>100,(document.getElementById('y340Card')||{}).textContent||'']})()")
    ok(r[0]=="2026" and r[1] is True and r[2] is True and "2026" in r[3],f"[3 Jan] it is still 2026's year: {r[:3]} {r[3][:30]}"); cx.close()
    # the 31st with one side missing
    cx,pg=open_(b,"day3","dark",now="2026-12-31T20:00:00+00:00"); pg.evaluate(YEAR)
    pg.evaluate("""(()=>{const K='us-tasks-rewards-v1'; const s=JSON.parse(localStorage.getItem(K)); const o=s.people.map(p=>p.id); s.year={'2026':{give:{}}}; s.savedAt=new Date().toISOString(); localStorage.setItem(K,JSON.stringify(s))})()"""); reload(pg)
    c=pg.evaluate("(document.getElementById('y340Card')||{}).textContent||''"); ok("Today is the day" in c and "Pick three" in c and pg.evaluate("window.__y340.canOpen()") is False,f"[31st, nothing sealed] the card asks for yours: {c[:50]}")
    b.close()
finally:
    srv.terminate()
print("\n".join(notes+fails)); print(f"\n{len(notes)} passed, {len(fails)} FAILED" if fails else f"\n{len(notes)} of {len(notes)}: ALL PASS"); sys.exit(1 if fails else 0)
