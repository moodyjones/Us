"""BUILD 354. Trophies, one icon set, the logo on a white photo, tickets, what you can do now first, and a tour that never covers what it shows."""
import json,os,re,subprocess,sys,time
from playwright.sync_api import sync_playwright
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); PORT=8954; bad=[]; n=0
def ok(c,t):
  global n; n+=1; print(("  ok   " if c else "  FAIL ")+t); c or bad.append(t)
H=open(ROOT+"/index.html",encoding="utf-8").read()
ok(H.count("M 3.99 12.21")<=1,"the old tick is gone from everything drawn")
ok(len(json.load(open(ROOT+"/tools/icons/set.json")))>80,"the set holds every icon")
PUT="""o=>{const K='us-tasks-rewards-v1',s=JSON.parse(localStorage.getItem(K)),d=n=>{const x=new Date();x.setDate(x.getDate()+n);return x.toLocaleDateString('en-CA')},n=Date.now(),at=new Date().toISOString();
const ph=(a)=>{const c=document.createElement('canvas');c.width=300;c.height=600;const g=c.getContext('2d');g.fillStyle=a;g.fillRect(0,0,300,600);return c.toDataURL('image/jpeg')};
const T=(id,title,who,x)=>Object.assign({id,title,assignedTo:who,difficulty:'medium',status:'open',createdMonth:d(0).slice(0,7),completedBy:null,completedAt:null,repeat:'none',listId:'list-todo',addedBy:'p1',createdAt:n-864e5,mtime:n},x||{});
s.tasks=[];for(let i=0;i<14;i++)s.tasks.push(T('L'+i,'Late thing '+i,i%3==1?'p2':'p1',{dueDate:d(-1-i)}));
s.tasks.push(T('BIG','Long job due today','p1',{dueDate:d(0),difficulty:'hard',createdAt:n-5*864e5}),T('QUICK','Send one screenshot','p1',{dueDate:d(0),difficulty:'easy'}),T('NEXT','Comes tomorrow','p1',{dueDate:d(1)}),T('NODAY','Some day','p1'));
['Hike in the redwoods','Muay Thai class','Month of sobriety','Camping','Half marathon','Pottery'].forEach((t,i)=>s.tasks.push(T('X'+i,t,'both',{listId:'list-exp',status:'done',completedBy:'p1',completedAt:new Date(n-864e5*(5+i)).toISOString()})));
s.dailyPhotos={p1:{date:d(0),photo:ph(o.a),at},p2:{date:d(0),photo:ph(o.b),at}};s.installedAt=new Date(n-864e5*90).toISOString();
localStorage.setItem(K,JSON.stringify(s));localStorage.setItem('us-device-owner-v1','p1');localStorage.setItem('us-w2-wn-v1','999');localStorage.setItem('us-o5-v1','done');localStorage.setItem('us-b352-seen','[]');localStorage.removeItem('us-w2-ms-played-v1')}"""
CL="document.querySelectorAll('.wn,.b303-tour,.w2-tip,.b310-card,#b352T').forEach(e=>e.remove())"
v=subprocess.Popen([sys.executable,"-m","http.server",str(PORT)],cwd=ROOT,stdout=-3,stderr=-3); time.sleep(1)
with sync_playwright() as p:
  b=p.chromium.launch()
  for mode in("light","dark"):
    print(mode); cx=b.new_context(viewport={"width":402,"height":874},color_scheme=mode,has_touch=True,is_mobile=True); cx.route("**/*",lambda r:r.continue_() if "localhost" in r.request.url else r.abort()); g=cx.new_page(); er=[]; g.on("pageerror",lambda e:er.append(str(e)))
    def tab(t): g.evaluate(CL); g.evaluate("t=>document.querySelector('#w2Dock [data-place=\"'+t+'\"]').click()",t); g.wait_for_timeout(2200)
    for a,c,w in(("#fff","#fff","ll"),("#fff","#123","ld"),("#123","#fff","dl"),("#123","#234",None)):
      g.goto(f"http://localhost:{PORT}/preview.html?photos=1"); g.wait_for_timeout(4500); g.evaluate(PUT,{"a":a,"b":c}); g.reload(); won=0
      for _ in range(70):
        if g.query_selector(".w2m.v-won"): won=1; break
        g.wait_for_timeout(120)
      if a==c:
        ok(won,"a milestone plays with its trophy"); g.wait_for_timeout(900); ok(g.evaluate("(()=>{const m=document.querySelector('.w2m.v-won');return !!m&&getComputedStyle(m.querySelector('.bg')).opacity==='1'&&!!m.querySelector('svg.tro')&&!m.querySelector('.rows')})()"),"on solid ground, no outlined numbers")
      g.wait_for_timeout(3600); ok(g.evaluate("document.documentElement.getAttribute('data-top')")==w,f"logo on {a} and {c} is {w}")
    tab("today"); o=g.evaluate("[document.querySelector('.b325-card[data-p=\"0\"]')?.textContent||''].concat([...document.querySelectorAll('.b325-tiles .b325-tile[data-id]')].filter(e=>e.offsetHeight).sort((a,b)=>a.getBoundingClientRect().top-b.getBoundingClientRect().top).map(e=>e.textContent))"); i=lambda t:next((k for k,x in enumerate(o) if t in x),99)
    ok(i("Send one screenshot")<i("Long job due today")<i("Late thing 0")<i("Late thing 2"),"Today: today's quick one, today's, then late, newest first")
    tab("tasks"); y=g.evaluate("t=>t.map(x=>[...document.querySelectorAll('.w2-chip')].find(c=>c.textContent.includes(x))?.getBoundingClientRect().top)",["Send one screenshot","Long job due today","Late thing 0","Late thing 2","Comes tomorrow","Some day"]); ok(y==sorted(y),"Tasks: the same order"); ok(y[0]<874*.55,"the quick one due today is on the first screen")
    ok(g.evaluate("document.querySelector('.b347-day').textContent")=="Today","the first heading is Today")
    tab("us"); ok(g.evaluate("document.querySelectorAll('#u9Earn .u9-tk svg.wdp').length")>=5,"every reward is a ticket with its picture"); ok(not g.query_selector("#u9Earn .b347H"),"no thread, no circles on rewards")
    c=g.evaluate("new Promise(r=>{let n=0;const m=new MutationObserver(l=>n+=l.length);m.observe(document.querySelector('#view-rewards'),{childList:true,subtree:true});setTimeout(()=>{m.disconnect();r(n)},6000)})"); ok(c==0,f"Rewards stands still when nothing happens ({c})")
    nav=lambda t:(g.evaluate("t=>[...document.querySelectorAll('#b347N button')].find(b=>b.textContent.trim()==t).click()",t),g.wait_for_timeout(1400)); H2="t=>document.getElementById(t).offsetHeight>200"
    nav("Scores"); ok(g.evaluate(H2,"view-board"),"Scores opens from Rewards"); nav("Trophies"); ok(g.evaluate(H2,"b348Wins"),"Trophies opens"); nav("Scores"); ok(g.evaluate(H2,"view-board"),"Scores opens from Trophies"); nav("Rewards"); ok(g.evaluate(H2,"view-rewards"),"and Rewards again")
    r=g.evaluate("[...document.querySelectorAll('#u9Earn .u9-tk')].every(t=>{const q=t.getBoundingClientRect();return [...t.querySelectorAll('b,small')].every(e=>{const z=e.getBoundingClientRect();return z.bottom<=q.bottom+6&&z.top>=q.top+110})&&t.querySelector('b').scrollHeight<=t.querySelector('b').clientHeight+2})"); ok(r,"names fit on their tickets")
    g.evaluate("document.querySelectorAll('#u9Earn .u9-tk')[2].click()"); ok(g.evaluate("document.querySelectorAll('#u9Earn .u9-tk')[2].getAttribute('aria-checked')")=="true","a tap picks it"); g.evaluate("document.querySelector('#u9Earn [data-start]').click()"); g.wait_for_timeout(900); ok(g.evaluate("!!document.querySelector('#u9Earn .u9-now svg.wdp')"),"and the one you're earning shows its picture")
    ok(g.evaluate("document.documentElement.scrollWidth")<=402,"nothing wider than the phone")
    g.evaluate("window.__wnTour.start(null)"); cov=0; seen=0
    for _ in range(20):
      g.wait_for_timeout(1900)
      if not g.query_selector(".b303-tour"): break
      if g.query_selector(".b303-tour.find"): continue
      g.wait_for_timeout(700)   # let it finish sliding into place
      z=g.evaluate("(()=>{const a=document.querySelector('.b303-ring').getBoundingClientRect(),b=document.querySelector('.b303-tip').getBoundingClientRect();return [Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top),a.width,b.top,b.bottom]})()"); seen+=1; q=z[0]>1 or z[1]<20 or z[2]<0 or z[3]>874; cov+=q; q and print('   ', z, g.evaluate("document.querySelector('.b303-tip h3').textContent")); g.evaluate("document.querySelector('.b303-next').click()")
    ok(seen>6 and not cov,f"the tour never covers what it points at ({seen} steps, {cov} bad)"); ok(not er,"no errors "+str(er[:2])); cx.close()
  b.close()
v.terminate(); print(f"{n-len(bad)} of {n} passed"); print("ALL PASS" if not bad else "FAILED: "+"; ".join(bad)); sys.exit(bool(bad))
