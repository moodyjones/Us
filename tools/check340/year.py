# Build 340 checks: the year's look-back and the three trophies. python3 tools/check340/year.py
# A sample couple with a made-up year (Sep 14 to Dec 29); every outside address is blocked. SHOTS=1 saves pictures to $OUT.
import sys, os
HERE=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(HERE,"..","check327","check327.py"); __file__=R
if len(sys.argv)<2: sys.argv=[R,os.path.join(HERE,"..","..")]
os.environ.setdefault("OUT","/tmp/check340")
exec(open(R).read().split("\ntry:\n")[0])
SHOTS=os.environ.get("SHOTS")=="1"
YEAR="""()=>{ const K='us-tasks-rewards-v1'; const s=JSON.parse(localStorage.getItem(K)); let seed=5; const r=()=>{seed=(seed*16807)%2147483647;return seed/2147483647};
 const img=(Object.values(s.tripPhotos||{})[0]||{}).photo||''; const pad=n=>String(n).padStart(2,'0'); const iso=d=>d.getFullYear()+'-'+pad(d.getMonth()+1)+'-'+pad(d.getDate());
 s.installedAt='2026-09-14'; s.album=s.album||{}; s.dailyCompletions={p1:{},p2:{}}; s.songs={}; let i=0;
 for(let d=new Date(2026,8,14,12); iso(d)<='2026-12-29'; d.setDate(d.getDate()+1), i++){ const k=iso(d); const a=r()<.88, b=r()<.9; if(k>='2026-12-27') continue;
   if(a||b) s.album[k]=s.album[k]||{}; if(a) s.album[k].p1={photo:img,at:k+'T'+pad(13+Math.floor(r()*8))+':10:00.000Z'}; if(b) s.album[k].p2={photo:img,at:k+'T'+pad(13+Math.floor(r()*8))+':40:00.000Z'};
   if(a) s.dailyCompletions.p1[k]=1+Math.floor(r()*4); if(b) s.dailyCompletions.p2[k]=1+Math.floor(r()*4);
   if(i%2===0) s.songs[k]={picker:i%4?'p1':'p2',title:'Sample song '+(i/2+1),rating:[3,4,5,5,4][i%5],ratedBy:i%4?'p2':'p1',at:k+'T15:00:00.000Z'}; }
 const T=(id,title,a,b)=>({id,title,trip:true,tripStart:a,tripEnd:b,tripLive:{v:true,day:a,by:'p1'},listId:'list-trips',assignedTo:'both',status:'done',createdAt:Date.parse(a),mtime:Date.parse(a),difficulty:'hard',repeat:'none',addedBy:'p1',completedBy:'p1',completedAt:b+'T18:00:00.000Z'});
 s.tasks.push(T('tripA','Big Sur','2026-10-10','2026-10-12'),T('tripB','Austin','2026-11-20','2026-11-23'));
 ['Sunrise at Lands End|2026-09-27','Cooking class, handmade pasta|2026-10-18','Hot springs in Big Sur|2026-10-11','Drive-in movie|2026-11-06','Dancing till close in Austin|2026-11-21','A very long adventure name that should still fit on its stub|2026-12-02','Whale watching|2026-12-20'].forEach((x,n)=>{const [t,d]=x.split('|'); s.tasks.push({id:'exp'+n,title:t,listId:'list-exp',assignedTo:'both',status:'done',difficulty:'medium',repeat:'none',addedBy:'p1',createdAt:Date.parse(d),mtime:Date.parse(d),completedBy:'p2',completedAt:d+'T20:00:00.000Z'})});
 s.milestones=(s.milestones||[]).concat([{key:'pts-1000',kind:'pts',value:1000,label:'1,000',at:'2026-10-09T18:00:00.000Z'},{key:'pts-5000',kind:'pts',value:5000,label:'5,000',at:'2026-12-14T18:00:00.000Z'}]);
 s.notes=(s.notes||[]).concat([{fromId:'p1',toId:'p2',text:'Just us now: Morning coffee.',date:'2026-11-09T16:00:00.000Z',kind:'ours',nk:'coffee',nn:'Morning coffee'}]);
 s.savedAt=new Date().toISOString(); localStorage.setItem(K,JSON.stringify(s)); return Object.keys(s.album).length }"""
def reload(pg):
    pg.goto(f"http://127.0.0.1:{PORT}/index.html"); pg.clock.run_for(7000); pg.wait_for_timeout(700)
def year(b,mode,now="2026-12-29T18:00:00+00:00"):
    cx,pg=open_(b,"day3",mode,now=now); pg.evaluate(YEAR); reload(pg); return cx,pg
SR="document.getElementById('y340').shadowRoot"
Q="(sel)=>{const e="+SR+".querySelector(sel); return e?e.textContent.trim():null}"
def tap(pg,sel,ms=1500): pg.evaluate("(sel)=>"+SR+".querySelector(sel).click()",sel); step(pg,ms)
VIS="""()=>{const r=document.getElementById('y340').shadowRoot; const on=r.querySelector('.scr.on'); const root=r.querySelector('.root');
 const o={small:[], fonts:new Set(), sizes:new Set(), empty:[]};
 on.querySelectorAll('*').forEach(e=>{ if(e.closest('svg')||e.hidden) return; const b=e.getBoundingClientRect(); if(!b.width) return; const cs=getComputedStyle(e);
   if([...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim())){ o.fonts.add(cs.fontFamily.split(',')[0].replace(/"/g,'')); o.sizes.add(cs.fontSize); if(/undefined|NaN|null|\\[object/.test(e.textContent)) o.empty.push(e.textContent.slice(0,40)); }
   if(e.tagName==='BUTTON'&&(b.height<44||b.width<44)) o.small.push(e.textContent.trim().slice(0,14)+' '+Math.round(b.width)+'x'+Math.round(b.height)); });
 return {id:on.id,side:root.scrollWidth-root.clientWidth,small:o.small,fonts:[...o.fonts],sizes:[...o.sizes],empty:o.empty} }"""
try:
  with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--no-sandbox'])
    for mode in ("dark","light"):
        cx,pg=year(b,mode); t=f"[{mode}] "
        ok(not pg.errs,t+f"no page errors {pg.errs}")
        c=pg.evaluate("(()=>{const e=document.getElementById('y340Card'); if(!e) return null; e.scrollIntoView({block:'center'}); return {d:getComputedStyle(e).display,t:e.textContent,btn:[...e.querySelectorAll('button')].map(x=>Math.round(x.getBoundingClientRect().height))}})()")
        ok(bool(c) and c["d"]=="block" and "Three trophies for" in c["t"],t+f"Today shows the year's card: {c and c['t'][:60]}")
        ok(bool(c) and all(h>=44 for h in c["btn"]),t+f"card buttons are 44px or more: {c and c['btn']}")
        step(pg,500)
        if SHOTS: pg.wait_for_timeout(600); pg.screenshot(path=OUT+f"/{mode}-card.png")
        ok(pg.evaluate("document.documentElement.scrollWidth-innerWidth")<=0,t+"Today has no sideways scroll with the card")
        pg.click("#y340Card button[data-y='look']"); step(pg,2500)
        D=pg.evaluate("(()=>{const Y=window.__y340,D=Y.days();return {n:D.n,both:D.both,start:D.start,trips:Y.trips().length,adv:Y.adventures().length,miles:Y.miles().list.length,ph:Y.photos(1).n,fives:Y.songs().fives.length,firsts:Y.firsts().length}})()")
        ok(D["start"]=="2026-09-14" and D["n"]==107,t+f"the year starts on day one and counts every day since: {D['start']}, {D['n']}")
        ok(D["trips"]==3 and D["adv"]==7 and D["miles"]>=3 and D["fives"]>5 and D["firsts"]>=5,t+f"trips, adventures, milestones, fives and firsts are read: {D}")
        seen=[]; faces=set(); sizes=set()
        for i in range(12):
            v=pg.evaluate(VIS); seen.append(v["id"]); faces|=set(v["fonts"]); sizes|=set(v["sizes"])
            ok(v["side"]<=0,t+f"{v['id']}: no sideways scroll ({v['side']})"); ok(not v["small"],t+f"{v['id']}: every button is 44px or more {v['small']}"); ok(not v["empty"],t+f"{v['id']}: no undefined or NaN in the words {v['empty']}")
            if SHOTS: step(pg,2500); pg.wait_for_timeout(4200); pg.screenshot(path=OUT+f"/{mode}-{i}-{v['id']}.png")
            if v["id"]=="s-count": step(pg,2500); ok(pg.evaluate(Q,"#bigN")==str(D["both"]),t+f"the big number is the days both showed up: {pg.evaluate(Q,'#bigN')} of {D['both']}")
            if v["id"]=="s-then":
                a=pg.evaluate(Q,"#tnSay"); tap(pg,"#tnSw",700); bb=pg.evaluate(Q,"#tnSay")
                ok(bool(a) and bool(bb) and a!=bb and bool(__import__("re").search(r"Build \d+", bb)),t+f"Day one and Today say different things: {a[:40]} / {bb[:50]}")
                if SHOTS: pg.screenshot(path=OUT+f"/{mode}-{i}-then-b.png")
            if v["id"]=="s-trips": ok(pg.evaluate(Q,"#trH").startswith("Three trips"),t+f"trips are counted: {pg.evaluate(Q,'#trH')}")
            if v["id"]=="s-end": break
            tap(pg,".scr.on [data-next]",1800)
        ok(seen==["s-count","s-then","s-trips","s-adv","s-miles","s-photos","s-songs","s-firsts","s-end"],t+f"the look-back runs in order: {seen}")
        ok(faces<= {"Instrument Serif","WeUI"},t+f"two typefaces: {faces}"); ok(sizes<= {"13px","15px","17px","26px","34px","46px","88px"},t+f"sizes on the scale: {sizes}")
        ok("Pick three for" in pg.evaluate(Q,"#endGo"),t+"the end asks for the trophies while they are not sealed")
        tap(pg,"#endGo",1200)
        n=pg.evaluate(SR+".querySelectorAll('#giveRail .gt').length"); ok(n>=4,t+f"at least four trophies to pick from: {n}")
        ok(pg.evaluate(SR+".querySelector('#giveGo').disabled"),t+"Seal three is off until three are picked")
        for k in range(3):
            pg.evaluate(f"{SR}.querySelectorAll('#giveRail .gt')[{k}].click()"); step(pg,300)
            pg.evaluate("(v)=>{const i="+SR+".querySelector('#toastIn'); i.value=v; i.dispatchEvent(new Event('input',{bubbles:true}))}",f"Toast number {k+1}")
        if SHOTS: step(pg,600); pg.screenshot(path=OUT+f"/{mode}-give.png")
        ok(not pg.evaluate(SR+".querySelector('#giveGo').disabled"),t+"Seal three turns on with three picked")
        tap(pg,"#giveGo",2200)
        s=pg.evaluate("window.__y340.sealed()"); ok(s["mine"]==3 and [x["s"] for x in s["items"]]==["Toast number 1","Toast number 2","Toast number 3"],t+f"three are sealed with their toasts: {s['mine']}")
        if SHOTS: pg.screenshot(path=OUT+f"/{mode}-sealed.png")
        reload(pg)
        ok(pg.evaluate("window.__y340.sealed().mine")==3,t+"sealed trophies survive a reload")
        ok("Sealed until the 31st" in (pg.evaluate("(document.getElementById('y340Card')||{}).textContent") or ""),t+"the card says sealed after a reload")
        m=pg.evaluate("""(()=>{const K='us-tasks-rewards-v1', me=window.__y340.me(), o=window.__y340.other(); const a=JSON.parse(localStorage.getItem(K)); const b=JSON.parse(JSON.stringify(a)); b.savedAt=new Date(Date.now()+5000).toISOString();
          b.year={'2026':{give:{}}}; b.year['2026'].give[o]={items:[{f:'gem',n:'X',w:'',s:'x'},{f:'gem',n:'Y',w:'',s:'y'},{f:'gem',n:'Z',w:'',s:'z'}],at:new Date().toISOString()};
          const m1=window.__y340._merge(a,b), m2=window.__y340._merge(b,a); const g=x=>Object.keys((x.year||{})['2026'].give).sort().join(); return [g(m1),g(m2),m1.year['2026'].give[me].items.length,m2.year['2026'].give[o].items[0].n]})()""")
        ok(m==["p1,p2","p1,p2",3,"X"],t+f"merging two phones keeps both people's trophies, either way round: {m}")
        ok(not pg.errs,t+f"no page errors at the end {pg.errs}")
        cx.close()
    cx,pg=open_(b,"normal","dark",now="2026-12-29T18:00:00+00:00")
    pg.evaluate("window.__y340ui.open('look')"); step(pg,2000); ids=[]
    for i in range(10):
        v=pg.evaluate(VIS); ids.append(v["id"]); ok(not v["empty"],f"[thin] {v['id']}: no undefined or NaN {v['empty']}")
        if SHOTS: step(pg,2000); pg.wait_for_timeout(4200); pg.screenshot(path=OUT+f"/thin-{i}-{v['id']}.png")
        if v["id"]=="s-end": break
        tap(pg,".scr.on [data-next]",1200)
    ok(ids[0]=="s-count" and ids[-1]=="s-end" and not pg.errs,f"[thin] a thin year still runs start to end, skipping what is empty: {ids} {pg.errs}")
    pg.add_init_script("try{localStorage.setItem('us-b340-off','1')}catch(e){}"); reload(pg)
    ok(pg.evaluate("!document.getElementById('y340Card') && !document.documentElement.classList.contains('b340')"),"[off] us-b340-off removes the card")
    b.close()
finally:
    srv.terminate()
print("\n".join(notes+fails)); print(f"\n{len(notes)} passed, {len(fails)} FAILED" if fails else f"\n{len(notes)} of {len(notes)}: ALL PASS"); sys.exit(1 if fails else 0)
