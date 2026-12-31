# Moody, 31 Dec 15:32: tasks piled on one line, photos shaded and covered in words, trips showing a blur, trophies buried. A long, late list and real pictures, day and night. python3 tools/check348/day.py
import sys,subprocess,time,os
from playwright.sync_api import sync_playwright
SEED='''()=>{const K='us-tasks-rewards-v1',s=JSON.parse(localStorage.getItem(K)),n=Date.now(),d=k=>new Date(n+k*864e5).toLocaleDateString('en-CA'),c=document.createElement('canvas');c.width=60;c.height=90;const x=c.getContext('2d');x.fillStyle='#2aa055';x.fillRect(0,0,60,90);const im=c.toDataURL('image/jpeg');
s.tasks=s.tasks.filter(t=>t.listId!=='list-trips');for(let i=0;i<14;i++)s.tasks.push({id:'z'+i,title:(i+1)+'. A long late task name that will not fit '+i,assignedTo:'p1',difficulty:'easy',status:'open',repeat:'none',listId:'list-todo',addedBy:'p1',createdAt:n,mtime:n,dueDate:d(-2-i%3)});
s.tasks.push({id:'tp1',title:'Puerto Vallarta',assignedTo:'both',status:'open',listId:'list-trips',createdAt:n,mtime:n,tripStart:d(-9),tripEnd:d(-1),image:im,repeat:'none'},{id:'tp2',title:'Thailand',assignedTo:'both',status:'open',listId:'list-trips',createdAt:n,mtime:n,image:im,repeat:'none'});
s.milestones=[{key:'pts-1',kind:'pts',value:2500,label:'2,500',at:d(-60)+'T20:00:00Z',photo:im},{key:'pts-2',kind:'pts',value:5000,label:'5,000',at:d(-11)+'T20:00:00Z'}];localStorage.setItem(K,JSON.stringify(s))}'''
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."); v=subprocess.Popen([sys.executable,"-m","http.server","8618"],cwd=R,stdout=-3,stderr=-3); time.sleep(1); bad=[]
def ok(m,t,c,x=""):
  print("PASS" if c else "FAIL",m,t,"" if c else x); c or bad.append(t)
try:
  with sync_playwright() as p:
    for m in ("light","dark"):
      cx=p.chromium.launch().new_context(viewport={"width":402,"height":874},color_scheme=m,has_touch=True,is_mobile=True,timezone_id="America/Los_Angeles"); cx.route("**/*",lambda r:r.continue_() if "localhost" in r.request.url else r.abort()); g=cx.new_page(); err=[]; g.on("pageerror",lambda e:err.append(str(e)))
      g.clock.install(time="2026-12-31T15:32:00-08:00"); g.goto("http://localhost:8618/preview.html?photos=1"); g.wait_for_timeout(8000); g.evaluate(SEED); g.reload(); g.wait_for_timeout(9000)
      cl=lambda:g.evaluate("document.querySelectorAll('.wn,.b303-tour,.toast').forEach(e=>e.remove())")
      tab=lambda t:(cl(),g.evaluate("t=>document.querySelector('#w2Dock [data-place=\"'+t+'\"]').click()",t),g.wait_for_timeout(2600),cl())
      nav=lambda t:(g.evaluate("t=>{const b=[...document.querySelectorAll('#b347N button')].find(e=>e.textContent===t);b&&b.click()}",t),g.wait_for_timeout(1800),cl())
      tab("tasks"); tab("today")
      q="()=>{const T=[...document.querySelectorAll('.b325-tiles .b325-tile, #b347M, #b347E')].filter(e=>e.offsetWidth).map(e=>e.getBoundingClientRect()).sort((a,b)=>a.top-b.top);return [T.length,T.some((a,i)=>i&&a.top<T[i-1].bottom-8)]}"
      n=g.evaluate(q); ok(m,"no task lies on another",n[0]>4 and not n[1],n)
      g.evaluate("document.getElementById('b347M').click()"); g.wait_for_timeout(500); n=g.evaluate(q); ok(m,"nor when all of them are open",n[0]>9 and not n[1],n)
      s=g.evaluate("()=>{const d=document.querySelector('#duoRow'),b=x=>getComputedStyle(d,x).backgroundImage;return [b('::before'),b('::after'),getComputedStyle(d).maskImage||getComputedStyle(d).webkitMaskImage]}"); ok(m,"no shade or fade on the photos",s==["none"]*3,s)
      s=g.evaluate("()=>{const d=document.querySelector('#duoRow').getBoundingClientRect(),o=[];const w=document.createTreeWalker(document.querySelector('main'),4);let n;while(n=w.nextNode()){if(!n.data.trim()||!n.parentElement.checkVisibility({opacityProperty:true,visibilityProperty:true}))continue;const r=document.createRange();r.selectNodeContents(n);const b=r.getBoundingClientRect();if(b.width>2&&b.top<d.bottom-4&&b.bottom>d.top)o.push(n.data.trim())}return o}"); ok(m,"only times on the photos: "+", ".join(s),len(s)<=3 and all(len(x)<16 for x in s),s)
      ok(m,"trophies are the first thing under the photos",g.evaluate("()=>{const c=document.getElementById('y340Card').getBoundingClientRect(),d=document.getElementById('duoRow').getBoundingClientRect(),b=document.getElementById('b325').getBoundingClientRect();return c.height>80&&c.top>=d.bottom&&c.bottom<=b.top+2&&c.bottom<780}"))
      tab("tasks"); nav("Trips"); s=g.evaluate("[...document.querySelectorAll('.trip-card')].filter(e=>e.offsetWidth).map(e=>[e.querySelector('.trip-dest').textContent,getComputedStyle(e.querySelector('.trip-bg')).backgroundImage.slice(0,14)])"); ok(m,"each trip shows its own photo",len(s)==2 and all("data:im" in x[1] for x in s),s); ok(m,"a trip that is over is not ahead",g.evaluate("document.querySelector('#view-tasks .b347-h').textContent")=="One trip ahead.")
      tab("us"); nav("Trophies"); s=g.evaluate("()=>{const E=document.getElementById('b348Wins');return [E.offsetHeight,E.querySelectorAll('.m').length,E.scrollWidth<=innerWidth,document.getElementById('view-rewards').offsetHeight]}"); ok(m,"Trophies page: milestones on it, Rewards off it",s[0]>400 and s[1]>=2 and s[2] and s[3]==0,s)
      nav("Scores"); ok(m,"and Scores comes back",g.evaluate("!document.getElementById('b348Wins').offsetHeight&&document.getElementById('view-board').offsetHeight>200")); nav("Trophies"); tab("us") if 0 else None; tab("today"); ok(m,"and it lets go on another tab",g.evaluate("!document.documentElement.hasAttribute('data-wins')")); ok(m,"no script errors",not err,err[:2])
finally: v.terminate()
print("ALL PASS" if not bad else "FAILED"); sys.exit(bool(bad))
