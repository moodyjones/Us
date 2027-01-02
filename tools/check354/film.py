"""BUILD 354: the year as one film. Every screen, day and night, on a made-up year whose numbers are counted here on their own."""
import os,subprocess,sys,time
from playwright.sync_api import sync_playwright
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); PORT=8955; bad=[]; n=0
def ok(c,t):
  global n; n+=1; print(("  ok   " if c else "  FAIL ")+t); c or bad.append(t)
SEED="""o=>{const K='us-tasks-rewards-v1',s=JSON.parse(localStorage.getItem(K)),T=(id,t,w,x)=>Object.assign({id,title:t,assignedTo:w,difficulty:'medium',status:'done',completedBy:w=='both'?'p1':w,listId:'list-todo',createdAt:1789e9,mtime:1789e9,addedBy:'p1',repeat:'none'},x);
let sd=7;const R=()=>(sd=sd*16807%2147483647)/2147483647,D=n=>{const d=new Date('2026-09-14T12:00:00');d.setDate(d.getDate()+n);return d};const iso=d=>d.toLocaleDateString('en-CA');
const ph=(h1,h2,t)=>{const c=document.createElement('canvas');c.width=240;c.height=420;const g=c.getContext('2d'),q=g.createLinearGradient(0,0,0,420);q.addColorStop(0,h1);q.addColorStop(1,h2);g.fillStyle=q;g.fillRect(0,0,240,420);g.fillStyle='rgba(255,240,200,.8)';g.beginPath();g.arc(60+t*23%140,90+t*17%60,26,0,7);g.fill();g.fillStyle='rgba(30,20,40,.5)';g.beginPath();g.moveTo(0,420);for(let x=0;x<=240;x+=20)g.lineTo(x,300+Math.sin(x/30+t)*24);g.lineTo(240,420);g.fill();return c.toDataURL('image/jpeg',.7)};
const C=[['#f2b36b','#b4532a'],['#8fb4e8','#3f62b0'],['#9fd3b4','#3f8a6a'],['#f08f7a','#a43f4e'],['#b79cf5','#6a44b8']];
s.installedAt='2026-09-14T12:00:00Z';s.tasks=[];s.album={};s.tripPhotos={};s.notes=[];s.songs={};s.milestones=s.milestones||[];
for(let i=0;i<109;i++){const d=D(i),k=iso(d);for(let j=0;j<Math.floor(R()*5);j++){const w=['p1','p2','p1','both','p2'][Math.floor(R()*5)],z=new Date(d);z.setHours(9+j*2);const t=T('t'+i+'_'+j,'Thing '+i+'-'+j,w,{completedAt:z.toISOString()});if(w!='both'&&R()<.2)t.completedBy=w=='p1'?'p2':'p1';if(R()<.1)t.thanksLog=[{by:R()<.5?'p1':'p2',to:'p1',at:z.toISOString()}];s.tasks.push(t)}
 const a=new Date(d),b=new Date(d);a.setHours(10+Math.floor(R()*9),R()*59|0);b.setHours(7+Math.floor(R()*9),R()*59|0);s.album[k]={};if(R()<.93)s.album[k].p1={photo:ph(...C[i%5],i),at:a.toISOString()};if(R()<.95)s.album[k].p2={photo:ph(...C[(i+2)%5],i+3),at:b.toISOString()};
 if(i%9==0)s.notes.push({id:'n'+i,fromId:i%2?'p1':'p2',date:d.toISOString(),photoDate:k,q:['What made you laugh today?','What do you want more of?'][i%2],text:['The waiter who sang the whole dessert menu to us and then would not stop.','Mornings like this one, with nowhere to be and you still half asleep.'][i%2]});
 if(i%2==0)s.songs[k]={title:['Golden Hour','Slow Burn','Night Drive'][i%3],picker:i%4?'p1':'p2',rating:3+i%3};}
[['tahoe','Tahoe','2026-10-09','2026-10-12'],['jp','Japan','2026-11-06','2026-11-15'],['pv','Puerto Vallarta, Mexico','2026-12-22','2026-12-30']].forEach((x,q)=>{s.tasks.push(T(x[0],x[1],'both',{listId:'list-trips',status:'open',completedAt:null,tripStart:x[2],tripEnd:x[3],isTrip:true,tripOk:true}));if(q!=1)for(let d=new Date(x[2]+'T12:00:00');iso(d)<=x[3];d.setDate(d.getDate()+1)){delete s.album[iso(d)];s.tripPhotos[iso(d)]={photo:ph(...C[q],d.getDate()),by:'p1',at:d.toISOString(),tripId:x[0]};s.tripPhotos[iso(d)+'~pm']={photo:ph(...C[q+1],d.getDate()+4),by:'p2',at:d.toISOString(),tripId:x[0]}}});
['Snorkel with turtles','Cooking class','Sunset sail'].forEach((t,i)=>s.tasks.push(T('e'+i,t,'both',{listId:'list-exp',completedAt:iso(D(101+i))+'T20:00:00Z'})));
const it=a=>a.map((n,i)=>({f:['flame','gem','disc'][i],n,w:'why',s:'Because you did.'}));if(o.sealed)s.year={2026:{give:{p1:{items:it(['First light','Good ear','Ours']),at:'2026-12-31T00:00:00Z'},p2:{items:it(['Carried October','Long run','Yours']),at:'2026-12-31T00:00:00Z'}}}};
s.dd={mk:'2026-12',p:{p1:{join:'2026-12-01',g:['Move for 30 minutes','Read ten pages','In bed by eleven'],t:{}}}};if(o.sealed){s.year[2026].goals={p2:{items:[{t:'See Patagonia',us:1}],at:'2027-01-01T00:00:00Z'}};s.year[2026].jan={p2:{keep:['Stretch'],at:'2027-01-01T00:00:00Z'}}}localStorage.setItem(K,JSON.stringify(s));localStorage.setItem('us-device-owner-v1','p1');localStorage.setItem('us-w2-wn-v1','999');localStorage.setItem('us-o5-v1','done');localStorage.setItem('us-b352-seen','["trip-tahoe","trip-jp","trip-pv"]')}"""
COUNT="""()=>{const s=JSON.parse(localStorage.getItem('us-tasks-rewards-v1')),o={both:0,p1:0,p2:0,f:{p1:0,p2:0}};s.tasks.filter(t=>t.status=='done'&&t.completedAt&&new Date(t.completedAt).getFullYear()==2026).forEach(t=>{o[t.assignedTo=='both'?'both':t.completedBy]++});Object.entries(s.album).filter(e=>e[0].startsWith('2026')).forEach(([k,a])=>{if(a.p1&&a.p2)o.f[a.p1.at<a.p2.at?'p1':'p2']++});return o}"""
Q="document.getElementById('y340').shadowRoot"
v=subprocess.Popen([sys.executable,"-m","http.server",str(PORT)],cwd=ROOT,stdout=-3,stderr=-3); time.sleep(1)
with sync_playwright() as p:
  b=p.chromium.launch()
  for mode,w,h in(("dark",393,852),("light",360,640)):
    print(mode); cx=b.new_context(viewport={"width":w,"height":h},color_scheme=mode,has_touch=True,is_mobile=True,timezone_id="America/Los_Angeles"); cx.add_init_script("const D=Date,F=new D('2027-01-01T21:30:00-08:00').getTime(),z=D.now();window.Date=class extends D{constructor(...a){a.length?super(...a):super(F+D.now()-z)}static now(){return F+D.now()-z}}"); cx.route("**/*",lambda r:r.continue_() if "localhost" in r.request.url else r.abort()); g=cx.new_page(); er=[]; g.on("pageerror",lambda e:er.append(str(e))); g.on("console",lambda c:c.text.startswith("year") and er.append(c.text))
    g.goto(f"http://localhost:{PORT}/preview.html?photos=1"); g.wait_for_timeout(5000); g.evaluate(SEED,{"sealed":1}); g.reload(); g.wait_for_timeout(8000); g.evaluate("document.querySelectorAll('.wn,.b303-tour,.w2-tip,.b310-card,#b352T').forEach(e=>e.remove())")
    C=g.evaluate(COUNT); ok("all of it" in g.evaluate("document.getElementById('y340Card').innerText"),"the card on Today offers the film"); g.evaluate("document.querySelector('#y340Card [data-y=open]').click()"); seen=[]; ov=[]; faces=set()
    T=lambda s:g.evaluate(f"s=>{Q}.querySelector(s).textContent",s); click=lambda s:g.evaluate(f"s=>{Q}.querySelector(s).click()",s)
    for _ in range(40):
      g.wait_for_timeout(2300); k=g.evaluate(f"{Q}.querySelector('.scr.on').id"); seen.append(k)
      z=g.evaluate(f"(()=>{{const r={Q}.querySelector('.root'),s={Q}.querySelector('.scr.on');const B=[...s.querySelectorAll('button,a')].filter(e=>e.offsetHeight).every(e=>e.offsetHeight>=36);return [r.scrollWidth<=innerWidth,!/undefined|NaN|null/.test(s.innerText),B,[...new Set([...s.querySelectorAll('*')].filter(e=>e.textContent.trim()).map(e=>getComputedStyle(e).fontFamily.split(',')[0].replace(/\"/g,'')))]]}})()"); z[0] and z[1] and z[2] or ov.append((k,z[:3])); faces|=set(z[3])
      if k=="s-tasks": t=[x for x in g.evaluate(f"[...{Q}.querySelectorAll('.venn .vn')].map(e=>e.textContent)")]; ok(t==[str(C['p1']),str(C['both']),str(C['p2'])],f"yours, together, theirs: {t}"); ok(T("#tkN")==str(C['p1']+C['both']+C['p2']),"and they add up to the total")
      if k=="s-race": print('   counted',C['f']); ok(str(C['f']['p1']) in T("#rcH") and str(C['f']['p2']) in T("#rcH"),"who posted first: "+T("#rcH"))
      if k.startswith("s-p") and k[3:].isdigit(): ok(g.evaluate(f"[...{Q}.querySelectorAll('.scr.on .pfr i')].filter(e=>/url/.test(e.style.background)).length")>=2 and "night" in T(".scr.on .pm"),"a place with its own photos: "+T(".scr.on h1")+", "+T(".scr.on .pm"))
      if k=="s-songs": ok("picked" in T("#fives"),"whose picks")
      if k=="s-room": break
      if k=="s-goals": L=g.locator("#y340 #gls input"); L.nth(0).fill("Buy a place together"); L.nth(1).fill("Play ten shows"); click("#glGo"); continue
      if k=="s-jan": ok(g.evaluate(f"{Q}.querySelectorAll('#habs .st').length")==3,"December's habits are offered in January"); click("#habs .st"); g.locator("#y340 #hbIn").fill("Call mom"); click("#lock"); continue
      if k=="s-letter": g.locator("#y340 #ltIn").fill("Sunday mornings."); click("#ltGo"); continue
      if k=="s-hand": click("#raise"); continue
      if k=="s-next": click("#nxGo"); continue
      click(".scr.on .foot .btn")
    seq=[k for i,k in enumerate(seen) if not i or seen[i-1]!=k]; ok(seq[:3]==["s-count","s-tasks","s-race"] and seq[-8:]==["s-hand","s-title","s-goals","s-jan","s-next","s-letter","s-plan","s-room"] and {"s-p0","s-p1","s-p2","s-songs","s-words","s-each","s-who","s-adv","s-photos"}<=set(seq),"the year first, trophies and the new year last: "+" ".join(x[2:] for x in seq))
    ok(not ov,"every screen fits, nothing undefined, buttons big enough "+str(ov)); ok(faces<={"Instrument Serif","WeUI"},"two typefaces "+str(faces))
    R=g.evaluate("()=>{const s=JSON.parse(localStorage.getItem('us-tasks-rewards-v1'));return [s.tasks.filter(t=>/^goal2027/.test(t.id)).map(t=>[t.title,t.assignedTo,t.dueDate]),s.tasks.filter(t=>/^habit2027/.test(t.id)).map(t=>[t.title,t.repeat]),s.year['2026'].letter.p1.t]}"); ok(R==[[["Buy a place together","both","2027-12-31"],["Play ten shows","p1","2027-12-31"]],[["Move for 30 min","daily"],["Call mom","daily"]],"Sunday mornings."],"goals and habits are on the list, the line is sealed "+str(R))
    g.evaluate("window.__y340.setGoals([{t:'Buy a place together',us:1}])"); ok(g.evaluate("JSON.parse(localStorage.getItem('us-tasks-rewards-v1')).tasks.filter(t=>/^goal2027/.test(t.id)).length")==1,"changing goals replaces them, never doubles")
    m=g.evaluate("()=>{const a=JSON.parse(localStorage.getItem('us-tasks-rewards-v1')),b=JSON.parse(JSON.stringify(a));b.year['2026'].letter={p2:{t:'x',at:'2027-01-02T00:00:00Z'}};const r=window.__y340._merge(a,b).year['2026'];return [!!r.letter.p1,!!r.letter.p2,!!r.goals.p1,!!r.goals.p2]}"); ok(all(m),"both phones' slots survive a sync")
    ok(not er,"no errors "+str(er[:2])); cx.close()
  b.close()
v.terminate(); print(f"{n-len(bad)} of {n} passed"); print("ALL PASS" if not bad else "FAILED: "+"; ".join(bad)); sys.exit(bool(bad))
