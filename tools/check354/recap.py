"""BUILD 354: the card on Today leads with the year until it is watched, and the month's recap has one thing on a page."""
import os,subprocess,sys,time
from playwright.sync_api import sync_playwright
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); PORT=8957; bad=[]; n=0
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
LONG="It is really confusing because "+"sometimes I want to say no to things "*12
v=subprocess.Popen([sys.executable,"-m","http.server",str(PORT)],cwd=ROOT,stdout=-3,stderr=-3); time.sleep(1)
with sync_playwright() as p:
  b=p.chromium.launch()
  for mode,w,h in(("dark",402,874),("light",360,660)):
    print(mode); cx=b.new_context(viewport={"width":w,"height":h},color_scheme=mode,has_touch=True,is_mobile=True,timezone_id="America/Los_Angeles"); cx.add_init_script("const D=Date,F=new D('2027-01-01T21:30:00-08:00').getTime(),z=D.now();window.Date=class extends D{constructor(...a){a.length?super(...a):super(F+D.now()-z)}static now(){return F+D.now()-z}}"); cx.route("**/*",lambda r:r.continue_() if "localhost" in r.request.url else r.abort()); g=cx.new_page(); er=[]; g.on("pageerror",lambda e:er.append(str(e)[:160]))
    g.goto(f"http://localhost:{PORT}/preview.html?photos=1"); g.wait_for_timeout(5000); g.evaluate(SEED,{"sealed":1}); g.evaluate("t=>{localStorage.setItem('us-y342-opened-2026-p1','1');const K='us-tasks-rewards-v1',q=JSON.parse(localStorage.getItem(K));q.notes=q.notes.filter(n=>n.date<'2026-12');q.notes.push({id:'zz',fromId:'p1',date:'2026-12-13T12:00:00Z',photoDate:'2026-12-13',q:'Braver?',text:t.trim()});localStorage.setItem(K,JSON.stringify(q))}",LONG); g.reload(); g.wait_for_timeout(8000); g.evaluate("document.querySelectorAll('.wn,.b303-tour,.w2-tip,.b310-card,#b352T').forEach(e=>e.remove())")
    Y="['duoRow','y340Card','b325','w244Card'].map(i=>{const e=document.getElementById(i);return e&&e.offsetHeight?e.getBoundingClientRect().top+scrollY:-1})"
    for o in(1,0):
      g.evaluate("o=>document.documentElement.classList.toggle('b304o',!!o)",o); g.wait_for_timeout(500); t=g.evaluate(Y); ok(t[1]>0 and t[1]<t[2]<t[3],f"2026 stands first, December under the list, arranged={o} {t}")
    g.evaluate("document.querySelector('#w244Card .rc-solo').click()"); seen=0; B=[]
    for _ in range(14):
      g.wait_for_timeout(2600); seen+=1
      z=g.evaluate("(()=>{const q=document.querySelector('.rc-body'),l=document.querySelector('.rc-lnm'),t=[...q.querySelectorAll('.odo')].reduce((a,e)=>a.replace(e.innerText,'1'),q.innerText);q.scrollLeft=50;const sl=q.scrollLeft;q.scrollLeft=0;return [sl===0,t.split(/\\s+/).filter(Boolean).length,!!(l&&l.getAttribute('d')),!!q.querySelector('.rc-chart'),/undefined|NaN/.test(t),t.slice(-60),!!q.querySelector('.rc-said'),!!q.querySelector('.rc-share'),q.scrollHeight-q.clientHeight]})()")
      if not z[0] or z[4] or z[1]>46 or (z[2] and not z[3]) or z[8]>2: B.append(z)
      if z[6]: T=g.evaluate("document.querySelector('.rc-said').textContent"); ok(T.endswith("\u2026") and LONG.startswith(T[:-1]) and LONG[len(T)-1]==" ","a long answer ends at a word, with dots: "+T[-24:])
      if z[7]: ok(g.evaluate("(()=>{const c=document.querySelector('.rc-logo.big .wm-c');return getComputedStyle(c).fill+getComputedStyle(c).clipPath})()") .startswith("rgb(126, 211, 33)") and not z[2],"The end has its tick and no line across it")
      if g.evaluate("document.querySelector('.rc-next').disabled"): break
      g.evaluate("document.querySelector('.rc-next').click()")
    ok(seen>=7 and not B,f"{seen} pages, each fits, few words, the line only on its chart {B}")
    g.evaluate("document.querySelector('.rc-x').click()"); g.wait_for_timeout(600)
    g.evaluate("localStorage.setItem('us-b354-film-2026-p1','done')"); g.reload(); g.wait_for_timeout(8000); t=g.evaluate(Y); ok(t[1]==-1 or t[1]>t[2],f"once watched, the 2026 card steps down {t}")
    s=open(os.path.join(ROOT,"index.html")).read(); ok("Took too long" not in s,"a slow sync is never called failed at twelve seconds"); ok(not er,"no errors "+str(er[:2])); cx.close()
  b.close()
v.terminate(); print(f"{n-len(bad)} of {n} passed"); print("ALL PASS" if not bad else "FAILED: "+"; ".join(bad)); sys.exit(bool(bad))
