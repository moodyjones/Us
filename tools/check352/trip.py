# Build 352: a finished trip gives both phones a trophy, one moment each, and a memory. Run: python3 tools/check352/trip.py
import json,os,subprocess,sys,time
from playwright.sync_api import sync_playwright
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."); PORT=8752; bad=0
def ok(c,t):
    global bad; bad+=not c; print("PASS" if c else "FAIL",t)
PUT="""o=>{const K='us-tasks-rewards-v1',s=JSON.parse(localStorage.getItem(K)),d=n=>{const x=new Date();x.setDate(x.getDate()+n);return x.toLocaleDateString('en-CA')},n=Date.now();
const c=document.createElement('canvas');c.width=c.height=40;c.getContext('2d').fillRect(0,0,40,40);const ph=c.toDataURL('image/jpeg');
s.tasks=s.tasks.filter(t=>t.listId!=='list-trips');s.tripPhotos={};s.milestones=[];
s.tasks.push({id:'tp1',trip:true,title:'Puerto Vallarta',assignedTo:'both',status:'open',listId:'list-trips',createdAt:n,mtime:n,tripStart:d(o.a),tripEnd:d(o.b),repeat:'none',tripLive:o.live===undefined?{v:true}:o.live});
for(let i=0;i<(o.ph||0);i++)s.tripPhotos[d(o.a+i)]={photo:ph,by:i%2?'p1':'p2',at:new Date().toISOString(),tripId:'tp1'};
if(o.ms)s.milestones.push({key:'trip-tp1',kind:'trip',value:5,label:'Puerto Vallarta',at:d(o.a)});
localStorage.setItem(K,JSON.stringify(s));localStorage.setItem('us-device-owner-v1',o.who||'p1');localStorage.removeItem('us-b352-seen');localStorage.setItem('us-w2-wn-v1','999');localStorage.setItem('us-o5-v1','done')}"""
CL="document.querySelectorAll('.wn,.b303-tour,.w2-tip,.b310-card').forEach(e=>e.remove())"
v=subprocess.Popen([sys.executable,"-m","http.server",str(PORT)],cwd=ROOT,stdout=-3,stderr=-3); time.sleep(1)
try:
  with sync_playwright() as p:
    b=p.chromium.launch()
    def phone(o,mode="light",h=874,w=402):
        cx=b.new_context(viewport={"width":w,"height":h},color_scheme=mode,has_touch=True,is_mobile=True,timezone_id="America/Los_Angeles"); cx.route("**/*",lambda r:r.continue_() if "localhost" in r.request.url else r.abort()); g=cx.new_page(); g.errs=[]; g.on("pageerror",lambda e:g.errs.append(str(e)[:200]))
        g.goto(f"http://localhost:{PORT}/preview.html?photos=1"); g.wait_for_timeout(7000); g.evaluate(PUT,o); g.reload(); g.wait_for_timeout(5000); return g
    def wait(g,s=14):
        for _ in range(s):
            if g.evaluate("!!document.getElementById('b352T')"): return True
            g.evaluate(CL); g.wait_for_timeout(1000)
        return False
    def place(g,t): g.evaluate(CL+";document.querySelector('#w2Dock [data-place=\""+t+"\"]').click()"); g.wait_for_timeout(2200)
    for mode,who,h,w in(("light","p1",874,402),("dark","p2",667,360)):
        t=f"[{mode} {who}] "; g=phone({"a":-9,"b":-1,"ph":7,"ms":1,"who":who},mode,h,w)
        ok(wait(g),t+"the trophy comes up by itself"); g.wait_for_timeout(2600)
        r=g.evaluate("(()=>{const e=document.getElementById('b352T'),q=[...e.querySelectorAll('h2,p,q,button,.pin')].filter(x=>x.getClientRects().length).map(x=>x.getBoundingClientRect());return {t:e.textContent,inn:q.every(x=>x.left>=0&&x.right<=innerWidth&&x.top>=0&&x.bottom<=innerHeight),hit:q.every((x,i)=>!i||x.top>=q[i-1].bottom-14),album:document.getElementById('albumBg').classList.contains('show'),mid:Math.abs(e.querySelector('.pin').getBoundingClientRect().left+e.querySelector('.pin').getBoundingClientRect().width/2-innerWidth/2)}})()")
        ok("Puerto Vallarta, done." in r["t"] and "9 days away" in r["t"] and "7 photos" in r["t"],t+"says the trip, the days and the photos "+r["t"][:90]); ok(r["inn"] and r["hit"],t+"everything fits, nothing touches"); ok(r["mid"]<1,t+"the pin stands in the middle"); ok(not r["album"],t+"the old album does not open behind it")
        g.evaluate("document.querySelector('#b352T .go').click()"); g.wait_for_timeout(900); ok(g.evaluate("document.getElementById('albumBg').classList.contains('show')&&document.querySelectorAll('#albumGrid .album-cell:not(.b328-add)').length")==7,t+"See the photos opens the seven"); g.evaluate("document.getElementById('albumClose').click()"); g.wait_for_timeout(500)
        place(g,"us"); g.evaluate("window.__wins(true)"); g.wait_for_timeout(1500); r=g.evaluate("[...document.querySelectorAll('#b348Wins .m')].filter(x=>/Puerto Vallarta/.test(x.textContent)).map(x=>[x.hasAttribute('data-trip'),!!x.querySelector('.pin i')])"); ok(r==[[True,True]],t+f"once on Trophies, as the pin with the photo {r}")
        g.evaluate("document.querySelector('#b348Wins [data-trip]').click()"); g.wait_for_timeout(400); ok(g.evaluate("!!document.getElementById('b352T')"),t+"a tap plays it again"); g.evaluate("document.querySelector('#b352T .x').click()"); g.wait_for_timeout(500)
        place(g,"keep"); g.evaluate("[...document.querySelectorAll('#b347N button')].find(x=>/Memories/.test(x.textContent)).click()"); g.wait_for_timeout(1800)
        r=g.evaluate("(()=>{const m=__b352.trips()[0],mk=m.to.slice(0,7)===__b352.month();return [mk,[...document.querySelectorAll('.b352-m')].map(x=>x.textContent)]})()"); ok(len(r[1])==(1 if r[0] else 0),t+f"in Memories, in its month {r}")
        r=g.evaluate("(()=>{const a=[...document.querySelectorAll('#memGrid .mem-cell:not(.empty)')].map(x=>x.getBoundingClientRect());let n=0;a.forEach((p,i)=>a.slice(i+1).forEach(q=>{const d=Math.hypot(p.x+p.width/2-q.x-q.width/2,p.y+p.height/2-q.y-q.height/2);if(d<(p.width+q.width)/2-1)n++}));return [a.length,n]})()"); ok(r[1]==0,t+f"no photo in Memories covers another {r}")
        if r and g.evaluate("!!document.querySelector('.b352-m')"): g.evaluate("document.querySelector('.b352-m').click()"); g.wait_for_timeout(600); ok(g.evaluate("document.getElementById('albumBg').classList.contains('show')"),t+"a tap opens the trip"); g.evaluate("document.getElementById('albumClose').click()")
        g.reload(); g.wait_for_timeout(5000); ok(not wait(g,7),t+"it does not come up twice"); ok(not g.errs,t+f"no errors {g.errs}"); g.context.close()
    for name,o,n,m in(("still away",{"a":-3,"b":1,"ph":2},0,False),("ends today",{"a":-3,"b":0,"ph":2},0,False),("never said yes",{"a":-9,"b":-1,"live":None},0,False),("said not there",{"a":-9,"b":-1,"live":{"v":False}},0,False),("three weeks ago",{"a":-30,"b":-21,"ph":2},1,False),("no photos",{"a":-5,"b":-1},1,True)):
        g=phone(o); w=wait(g,7); c=g.evaluate("__b352.trips().length"); ok(c==n and w==m,f"[{name}] {c} trophy, moment {w}"); ok(not g.errs,f"[{name}] no errors {g.errs}"); g.context.close()
    # trips from before (Moody, 31 Dec 19:24: "Did u do the other trips too? Tahoe and Japan and Egypt?")
    g=phone({"a":-9,"b":-1,"ph":2}); wait(g); g.evaluate("document.querySelector('#b352T .x').click()"); g.wait_for_timeout(500)
    g.evaluate("""()=>{const K='us-tasks-rewards-v1',s=JSON.parse(localStorage.getItem(K)),n=Date.now(),T=(id,t,o)=>s.tasks.push({id,trip:true,title:t,assignedTo:'both',status:'open',listId:'list-trips',createdAt:n,mtime:n,repeat:'none',...o});T('jp','Japan',{tripStart:'2026-04-02',tripEnd:'2026-04-12'});T('ta','Tahoe',{});T('eg','Egypt',{status:'done',tripStart:'2026-07-20',tripEnd:'2026-07-28'});localStorage.setItem(K,JSON.stringify(s))}"""); g.reload(); g.wait_for_timeout(6000)
    ok(g.evaluate("__b352.trips().map(t=>t.t).join()")=="Puerto Vallarta,Egypt,Japan","[before] dated ones get a trophy, booked or not"); ok(not wait(g,5),"[before] old ones do not pop up")
    place(g,"us"); g.evaluate("window.__wins(true)"); g.wait_for_timeout(1500); ok(g.evaluate("[...document.querySelectorAll('[data-been]')].map(x=>x.textContent).join()")=="Tahoe","[before] the one with no dates is asked for")
    g.screenshot(path="/tmp/been.png",full_page=True)
    g.evaluate("document.querySelector('[data-been]').click()"); g.wait_for_timeout(500); g.fill("#tripDatesStart","2026-03-06"); g.fill("#tripDatesEnd","2026-03-08"); g.evaluate("document.getElementById('tripDatesSave').click()"); g.wait_for_timeout(1200)
    r=g.evaluate("[(document.getElementById('b352T')||{}).textContent,document.querySelectorAll('.modal-bg.show').length]"); ok("Tahoe, done." in (r[0] or "") and "3 days away" in r[0] and "Add a photo" in r[0] and r[1]==0,f"[before] dates in, trophy out, no packing list {r}")
    g.evaluate("document.querySelector('#b352T .go').click()"); g.wait_for_timeout(900); ok(g.evaluate("[...document.querySelectorAll('#albumGrid button')].map(x=>x.textContent).join()")=="Add a photo","[before] one place to add a photo"); g.evaluate("document.getElementById('albumClose').click()"); g.wait_for_timeout(500)
    ok(g.evaluate("__b352.trips().length")==4,"[before] four trophies"); place(g,"keep"); g.evaluate("[...document.querySelectorAll('#b347N button')].find(x=>/Memories/.test(x.textContent)).click()"); g.wait_for_timeout(1500); seen=[]
    for _ in range(14):
        seen+=g.evaluate("[...document.querySelectorAll('.b352-m b')].map(x=>x.textContent)");
        if g.evaluate("document.getElementById('memPrev').disabled"): break
        g.evaluate("document.getElementById('memPrev').click()"); g.wait_for_timeout(500)
    ok(seen==["Puerto Vallarta","Egypt","Japan","Tahoe"],f"[before] each in its own month of Memories {seen}"); ok(not g.errs,f"[before] no errors {g.errs}"); g.context.close()
finally: v.terminate()
print("ALL PASS" if not bad else f"{bad} FAILED"); sys.exit(bool(bad))
