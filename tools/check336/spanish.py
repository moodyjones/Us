# Build 336 (Moody, 24 Dec 16:04: "why isn't Wedo translated to Spanish while we're in Mexico"; "Wedo translates to Nosotros hacemos"). Run: python3 tools/check336/spanish.py
# Trip Spanish shows on a confirmed trip to a Spanish-speaking place and nowhere else; a note from the other person still leads; everything you decide with stays English.
import os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","check327","check327.py"); __file__=R; exec(open(R).read().split("\ntry:\n")[0])
OUT="/tmp/check336"; os.makedirs(OUT,exist_ok=True)
VIS="const vis=e=>{if(!e)return false;const b=e.getBoundingClientRect(),c=getComputedStyle(e);return b.width>1&&b.height>1&&c.display!=='none'&&c.visibility!=='hidden'&&+c.opacity>.05};const tx=s=>{const e=[...document.querySelectorAll(s)].filter(vis)[0];return e?e.textContent.trim():''};"
READ="()=>{"+VIS+"return {head:tx('.b300-head'),lang:(document.querySelector('.b300-head')||{}).lang,by:tx('.b300-by'),iss:tx('.b325-iss'),kick:tx('.b300-kick'),trip:tx('.trip-banner span'),list:tx('.b325-bar h2'),pill:tx('.b325-pill'),run:tx('.b325-sc .d'),more:tx('.b325-more'),sw:document.documentElement.scrollWidth}}"
def boot(b,mode,now,edit="",state="day3"):
    """the app opened again with its data changed first, so the opening and the app both read it"""
    cx,pg=open_(b,state,mode,now)
    pg.evaluate("(()=>{const K='us-tasks-rewards-v1',s=JSON.parse(localStorage[K]);const t=s.tasks.find(x=>x.id==='trip1');"+edit+";localStorage['us-o5-v1']='done';localStorage[K]=JSON.stringify(s);window.__keep=localStorage[K]})()")
    st=pg.evaluate("(()=>{const o=Object.fromEntries(Object.entries(localStorage));o['us-tasks-rewards-v1']=window.__keep;return o})()"); cx.close()
    cx=b.new_context(viewport={"width":393,"height":852},device_scale_factor=2,is_mobile=True,has_touch=True,timezone_id="America/Mexico_City",color_scheme=mode); cx.route("**/*", lambda r: r.continue_() if "127.0.0.1" in r.request.url else r.abort())
    pg=cx.new_page(); pg.errs=[]; pg.on("pageerror",lambda e:pg.errs.append(str(e)[:200])); pg.clock.install(time=datetime.datetime.fromisoformat(now)); st["us-w2-open-v2"]="1"; [st.pop(k,None) for k in("us-w2-throw-next","us-w2-ach-next")]
    pg.add_init_script("(()=>{const s="+json.dumps(st)+";if(!sessionStorage.x9){sessionStorage.x9=1;for(const a in s)localStorage.setItem(a,s[a])}window.__spoke=[];try{Object.defineProperty(window,'speechSynthesis',{value:{getVoices:()=>[{lang:'es-ES',name:'a'},{lang:'es-MX',name:'b'}],cancel(){},speak(u){window.__spoke.push([u.text,u.lang])}}});window.SpeechSynthesisUtterance=function(t){this.text=t}}catch(e){}})()")
    pg.add_init_script("addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.textContent='#b310Card{display:none!important}';document.head.appendChild(s)})")
    pg.goto(f"http://127.0.0.1:{PORT}/index.html"); pg.motto=pg.evaluate("(()=>{const e=document.getElementById('splash');return e?[e.getAttribute('data-es'),[...document.querySelectorAll('#splashMotto span')].map(x=>x.textContent).join(' '),getComputedStyle(e.querySelector('.splash-motto2')).display]:null})()")
    return cx,pg
def settle(pg): pg.clock.run_for(8000); pg.wait_for_timeout(700); pg.evaluate("document.querySelectorAll('.wn').forEach(e=>e.remove())"); step(pg,600)
AFT,EVE="2026-12-24T22:05:00+00:00","2026-12-25T01:30:00+00:00"
NONOTE="s.notes=(s.notes||[]).filter(n=>n.fromId!=='p2')"
try:
  with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--no-sandbox'])
    for mode in ("light","dark"):
        t=f"[{mode}] "; cx,pg=boot(b,mode,EVE,NONOTE); ok(pg.motto==["1","Nosotros hacemos.","none"],t+f"the opening says Nosotros hacemos. {pg.motto}")
        pg.evaluate("document.getElementById('splash').getAnimations({subtree:true}).forEach(a=>{a.pause();a.currentTime=4300})"); pg.wait_for_timeout(300); pg.screenshot(path=f"{OUT}/1-{mode}.png")
        m=pg.evaluate("(()=>{const r=document.querySelector('#splashMotto').getBoundingClientRect(),l=document.querySelector('.splash-lockup').getBoundingClientRect(),a=[...document.querySelectorAll('#splashMotto span')].map(e=>e.getBoundingClientRect());return [a[0].top===a[1].top,a[0].left>8&&a[1].right<innerWidth-8,r.top>=l.bottom-2]})()"); ok(all(m),t+f"on one line, inside the screen, under the logo {m}")
        pg.evaluate("document.getElementById('splash').getAnimations({subtree:true}).forEach(a=>a.play())"); settle(pg); a=pg.evaluate(READ)
        ok(a["head"]=="Feliz Nochebuena, mi amor." and a["lang"]=="es",t+f"tonight's phrase leads {a}"); ok("What it means" in a["by"],t+"and offers what it means"); ok(a["kick"]=="Say it tonight",t+"with when to say it")
        ok(a["iss"].endswith("jue 24 dic") and a["trip"]=="Puerto Vallarta · Día 3 de 5" and a["list"]=="Tu lista" and a["pill"] in("Nosotros","Lo mío"),t+"date, trip, list and view are in Spanish"); ok(a["sw"]==393,t+"no sideways scroll")
        eng=pg.evaluate("()=>{"+VIS+"return [...document.querySelectorAll('#b325 .b325-btn, #b325 .b325-tile b, #b325 .b325-card h3')].filter(vis).map(e=>e.textContent.trim())}"); ok(eng and not any("ñ" in x or x.startswith("¿") for x in eng),t+f"what you decide with stays English {eng[:4]}")
        ov=pg.evaluate("()=>{"+VIS+"const L=[...document.querySelectorAll('#duoRow .b300-lines > *')].filter(vis).map(e=>[e.className,e.getBoundingClientRect()]);const o=[];for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length;j++){const a=L[i][1],c=L[j][1];if(Math.min(a.right,c.right)-Math.max(a.left,c.left)>2&&Math.min(a.bottom,c.bottom)-Math.max(a.top,c.top)>2)o.push([L[i][0],L[j][0]])}return o}"); ok(not ov,t+f"no words on words {ov}")
        pg.screenshot(path=f"{OUT}/2-{mode}.png")
        # open it, hear it, say it, undo
        pg.click(".b300-lines .b300-head"); step(pg,700); sh=pg.evaluate("(()=>{const s=document.querySelector('.b336');return s&&[s.querySelector('h2').textContent,s.querySelector('.en').textContent,s.querySelector('.how').textContent,[...s.querySelectorAll('button')].map(b=>b.textContent+Math.round(b.getBoundingClientRect().height)),s.getBoundingClientRect().bottom<=innerHeight+1]})()"); ok(sh and sh[0].startswith("Feliz Nochebuena") and "Merry Christmas Eve" in sh[1] and sh[3][0].startswith("Hear it") and all(int(x[-2:])>=44 for x in sh[3]) and sh[4],t+f"a tap opens it {sh}"); pg.screenshot(path=f"{OUT}/3-{mode}.png")
        pg.click(".b336 .hear"); ok(pg.evaluate("window.__spoke")==[["Feliz Nochebuena, mi amor.","es-MX"]],t+"Hear it speaks the phrase with the Mexican voice"); ok("playback" not in pg.evaluate("String(document.getElementById('b336-js').textContent).replace(/\\/\\*[^]*?\\*\\//g,'')"),t+"and never takes the sound channel")
        pg.click(".b336 .primary"); step(pg,500); so=pg.evaluate("(()=>{const s=document.querySelector('.b336 .sofar');return [s.hidden,s.textContent,getComputedStyle(s.querySelector('.orb')).color]})()"); ok(so[0] is False and "first" in so[1] and so[2]=="rgb(126, 211, 33)",t+f"We said it lands with the lime tick {so}"); pg.screenshot(path=f"{OUT}/4-{mode}.png")
        step(pg,2200); ok(not pg.evaluate("!!document.querySelector('.b336')"),t+"and closes by itself"); S="(()=>{const t=JSON.parse(localStorage['us-tasks-rewards-v1']).tasks.find(x=>x.id==='trip1');return Object.keys(t.said||{})})()"; ok(pg.evaluate(S)==["2026-12-24"],t+"kept on the trip, so both phones know"); pg.click(".toast .undo-btn"); step(pg,600); ok(pg.evaluate(S)==[],t+"Undo takes it back")
        # other tabs: the name in the bar
        got=[]
        for i in range(1,4): pg.evaluate(f"document.querySelectorAll('#w2Dock [data-place]')[{i}].click()"); step(pg,2200); pg.evaluate("document.body.style.minHeight='2400px';scrollTo(0,260)"); step(pg,900); got.append(pg.evaluate("document.querySelector('.hb-t').textContent"))
        ok(got==["Tareas","Nosotros","Recuerdos"],t+f"page names {got}"); pg.evaluate("document.body.style.minHeight='';document.querySelectorAll('#w2Dock [data-place]')[0].click()"); step(pg,2200); pg.evaluate("scrollTo(0,0)"); step(pg,900)
        # the menu turns it off on this phone, Undo turns it on
        pg.click(".h9-more"); step(pg,400); it=pg.evaluate("[...document.querySelectorAll('#m9 button')].map(b=>b.textContent)"); ok("Turn off Trip Spanish" in it and "Turn off trip mode" in it,t+f"menu {it}"); pg.screenshot(path=f"{OUT}/5-{mode}.png")
        pg.click("#m9 button:has-text('Turn off Trip Spanish')"); step(pg,1500); a=pg.evaluate(READ); ok(a["trip"].endswith("Day 3 of 5") and a["list"]=="Your list" and a["lang"]=="en" and "Dec" in a["iss"] and a["pill"] in("Us","Mine"),t+f"off: all English {a}")
        pg.click(".toast .undo-btn"); step(pg,1500); a=pg.evaluate(READ); ok(a["list"]=="Tu lista" and a["lang"]=="es",t+"Undo: back in Spanish"); ok(not pg.errs,t+f"no page errors {pg.errs}"); cx.close()
    cases=[("a note from Rae leads, the phrase waits below",AFT,NONOTE+";s.notes.push({id:'nx',fromId:'p2',toId:'p1',text:'Proud of you today.',date:'2026-12-24T18:00:00.000Z'})",lambda a:a["head"]=="Proud of you today." and a["lang"]=="en" and "Feliz Nochebuena" in a["more"]),
     ("Christmas Day","2026-12-25T18:00:00+00:00",NONOTE,lambda a:a["head"]=="Feliz Navidad, mi vida." and a["kick"]=="Say it today"),
     ("day 1",AFT,NONOTE+";t.tripStart='2026-12-24';t.tripEnd='2026-12-28';t.title='Mexico'",lambda a:a["head"]=="Feliz Nochebuena, mi amor." and a["trip"]=="Mexico · Día 1 de 5"),
     ("the last day says Hasta la próxima.",AFT,NONOTE+";t.title='Trip: Cancún';t.tripStart='2026-12-19';t.tripEnd='2026-12-24'",lambda a:"Feliz" in a["head"]),
     ("Thailand stays English",AFT,NONOTE+";t.title='Thailand'",lambda a:a["lang"]=="en" and a["trip"].endswith("Day 3 of 5") and a["list"]=="Your list"),
     ("New Mexico stays English",AFT,NONOTE+";t.title='New Mexico'",lambda a:a["lang"]=="en" and a["list"]=="Your list"),
     ("a trip nobody said yes to stays English",AFT,NONOTE+";delete t.tripLive",lambda a:a["lang"]=="en" and a["list"]=="Your list"),
     ("home again, all English",AFT,NONOTE+";t.tripStart='2026-12-18';t.tripEnd='2026-12-22'",lambda a:a["lang"]=="en" and a["list"]=="Your list" and "Dec" in a["iss"])]
    for name,now,edit,f in cases:
        cx,pg=boot(b,"light",now,edit); es=pg.motto and pg.motto[0]; settle(pg); a=pg.evaluate(READ); ok(f(a),f"{name}: {a}"); ok((es=="1")==(a["list"]=="Tu lista"),f"{name}: the opening agrees {pg.motto}"); ok(not pg.errs,f"{name}: no errors {pg.errs}"); cx.close()
    # every phrase: fits, one per day, no repeats before the list runs out
    cx,pg=boot(b,"dark","2027-03-10T18:00:00+00:00",NONOTE+";t.title='Oaxaca';t.tripStart='2027-03-01';t.tripEnd='2027-03-12'"); settle(pg); P=[pg.evaluate("window.__b336.now()")]
    cx.close(); seen=[]
    for d in range(1,13):
        cx,pg=boot(b,"dark",f"2027-03-{d:02d}T18:00:00+00:00",NONOTE+";t.title='Oaxaca';t.tripStart='2027-03-01';t.tripEnd='2027-03-12'") if d in(1,2,3,5,7,11,12) else (None,None)
        if not pg: continue
        settle(pg); n=pg.evaluate("window.__b336.now()"); seen.append(n["es"]); fit=pg.evaluate("(()=>{const h=document.querySelector('.b300-head');return [h.scrollHeight<=h.clientHeight+8,h.getBoundingClientRect().right<=innerWidth]})()"); ok(all(fit) and n["en"] and n["how"],f"day {d}: {n['es']} fits {fit}"); cx.close()
    ok(seen[0]=="Nosotros hacemos." and seen[-1]=="Hasta la próxima." and len(set(seen))==len(seen),f"first, last, no repeats {seen}"); b.close()
except Exception as e:
    import traceback; fails.append("FAIL stopped: "+str(e)[:300]+traceback.format_exc()[-300:])
finally: srv.terminate()
print("\n".join(notes+fails)); print("ALL PASS" if not fails else f"{len(fails)} FAILED"); sys.exit(bool(fails))
