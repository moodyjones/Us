# Moody, 1 Jan 2027: four screens from his phone, and "when something gets marked done on the list the page scrolls up". python3 tools/check353/four.py
import os,subprocess,sys,time
from playwright.sync_api import sync_playwright
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."); PORT=8753; bad=0
def ok(c,t,x=""):
    global bad; bad+=not c; print("PASS" if c else "FAIL",t,"" if c else x)
PUT="""o=>{const K='us-tasks-rewards-v1',s=JSON.parse(localStorage.getItem(K)),d=n=>{const x=new Date();x.setDate(x.getDate()+n);return x.toLocaleDateString('en-CA')},n=Date.now(),iso=new Date().toISOString();
const c=document.createElement('canvas');c.width=c.height=60;const q=c.getContext('2d');q.fillStyle='#e04426';q.fillRect(0,0,60,60);const red=c.toDataURL('image/jpeg');
const T=(id,title,who,list,x)=>Object.assign({id,title,assignedTo:who,difficulty:'medium',status:'open',createdMonth:d(0).slice(0,7),completedBy:null,completedAt:null,repeat:'none',listId:list,addedBy:'p1',createdAt:n-864e5,mtime:n,quantity:1,unitPrice:0,currency:'USD',alternatives:[]},x||{});
s.tasks=[];for(let i=0;i<14;i++)s.tasks.push(T('L'+i,['Use card benefits and credits before they expire','Front license plate','Renew car insurance','Book the vet'][i%4]+' '+(i+1),i%3==1?'p2':'p1','list-todo',{dueDate:d(-(i%5))}));
for(let i=0;i<10;i++)s.tasks.push(T('F'+i,i?'Later thing '+(i+1):'Call the insurance people about the water damage',['p1','p2','both'][i%3],'list-todo',{dueDate:i<5?d(2+i):null}));
['Camping','Wellness getaway in the woods','Pottery class','Hot air balloon'].forEach((t,i)=>s.tasks.push(T('E'+i,t,'both','list-exp',{difficulty:'hard'})));
['Muay Thai class or other martial arts','Month of sobriety','Omakase at the counter','Averyveryverylongsinglewordnamethatneverends here','Salsa night','Cook a five course dinner'].forEach((t,i)=>s.tasks.push(T('X'+i,t,'both','list-exp',{status:'done',completedBy:'p1',completedAt:new Date(n-864e5*(18+i*6)).toISOString(),speakerId:i%2?'p2':'p1',photo:i==2||i==3?red:null,venue:i==2?'Ju-Ni':null})));
for(let i=0;i<9;i++)s.tasks.push(T('B'+i,'Shop item '+i,i%2?'p2':'p1','list-buy',{unitPrice:20}));
for(let i=0;i<9;i++)s.tasks.push(T('Z'+i,'Done '+i,i%2?'p2':'p1','list-todo',{status:'done',completedBy:i%2?'p2':'p1',completedAt:new Date(n-864e5*(5+i)).toISOString()}));
s.album=s.album||{};for(let i=1;i<20;i++)s.album[d(-i)]={p1:red,p2:red};s.photoRuleFrom=d(-60);s.installedAt=d(-90);
const mk=d(-new Date().getDate()).slice(0,7);s.recap={};s.recap[mk]={ready:{},seen:{}};(o.ready||[]).forEach(p=>s.recap[mk].ready[p]=iso);
const it=[1,2,3].map(i=>({f:'flame',n:'Trophy '+i,w:'why',s:'say'}));s.year={};if(o.year)s.year[mk.slice(0,4)]={give:{p1:{items:it,at:iso},p2:{items:it,at:iso}}};
s.dailyPhotos={p1:{date:d(-1),photo:red,at:new Date(n-864e5).toISOString()},p2:{date:d(-1),photo:red,at:new Date(n-864e5).toISOString()}};
localStorage.setItem(K,JSON.stringify(s));localStorage.setItem('us-device-owner-v1','p1');localStorage.setItem('us-w2-wn-v1','999');localStorage.setItem('us-o5-v1','done');localStorage.setItem('us-w2-dowe-on-p1','1');if(o.hand)localStorage.setItem('us-b304-off','1')}"""
CL="document.querySelectorAll('.wn,.b303-tour,.w2-tip,.b310-card,#b352T,.un246,.ms269,.dd').forEach(e=>e.remove())"
v=subprocess.Popen([sys.executable,"-m","http.server",str(PORT)],cwd=ROOT,stdout=-3,stderr=-3); time.sleep(1)
try:
  with sync_playwright() as p:
    b=p.chromium.launch()
    def phone(o,mode="light",w=393,h=852):
        cx=b.new_context(viewport={"width":w,"height":h},device_scale_factor=2,color_scheme=mode,has_touch=True,is_mobile=True,timezone_id="America/Los_Angeles"); cx.route("**/*",lambda r:r.continue_() if "localhost" in r.request.url else r.abort()); g=cx.new_page(); g.errs=[]; g.on("pageerror",lambda e:g.errs.append(str(e)[:200]))
        g.goto(f"http://localhost:{PORT}/preview.html"); g.wait_for_timeout(6000); g.evaluate(PUT,o); g.reload(); g.wait_for_timeout(6500); g.evaluate(CL)
        g.add_style_tag(content="*{overflow-anchor:none!important}"); return g      # Safari has no scroll anchoring: Chrome's would hide the fault
    def tab(g,t): g.evaluate(CL); g.evaluate("t=>document.querySelector('#w2Dock [data-place=\"'+t+'\"]').click()",t); g.wait_for_timeout(2300)
    def lst(g,t): g.evaluate("t=>[...document.querySelectorAll('#b347N button')].find(b=>b.textContent.trim()==t).click()",t); g.wait_for_timeout(2000)
    def track(g): g.evaluate("window.__t=[];window.__run=1;(function f(){__t.push(Math.round(scrollY));if(__run)requestAnimationFrame(f)})()")
    def moved(g): t=g.evaluate("__run=0;__t"); return max(t)-min(t),[t[0],min(t),max(t),t[-1]]
    SP="s=>{const r=[...document.querySelectorAll(s)].map(e=>e.getBoundingClientRect()).filter(r=>r.width&&r.top>230&&r.bottom<innerHeight-160);return r.length?[r[0].x+r[0].width/2,r[0].y+r[0].height/2]:null}"
    for mode,w,h in(("light",393,852),("dark",360,640)):
        t=f"[{mode} {w}] "; g=phone({"ready":["p1"],"year":1,"hand":1},mode,w,h)
        # Today
        r=g.evaluate("""()=>{const B=s=>{const e=document.querySelector(s);if(!e)return null;const r=e.getBoundingClientRect();return [r.top+scrollY,r.bottom+scrollY]};return {d:B('#duoRow'),c:B('#w244Card'),y:B('#y340Card'),l:B('#b325'),t:document.querySelector('#w244Card').innerText,o:document.querySelector('#w244Card').classList.contains('b298-on-stage'),cost:[...document.querySelectorAll('.duo-cost')].filter(e=>e.offsetHeight).length,ask:(document.querySelector('.b353-c')||{}).innerText||''}}""")
        ok(r["c"] and r["c"][0]>=r["d"][1],t+"the month's card is under the photos, not on them",r); ok(not r["o"],t+"not on the stage"); ok("is ready." in r["t"] and "Waiting for" in r["t"],t+"says what is ready and who it waits for",r["t"])
        ok(r["cost"]==0 and "midnight" in r["ask"],t+"the cost of no photo is on the photo's card, not on the photo",r)
        ink=g.evaluate("""()=>['h2','.rc-sub','.rc-solo'].map(s=>{const c=getComputedStyle(document.querySelector('#w244Card '+s)).color.match(/[\\d.]+/g).map(Number);return c[0]})"""); ok(all((x<110) if mode=="light" else (x>200) for x in ink),t+"its words read on its glass",ink)
        g.screenshot(path=f"/tmp/b353-{mode}-today.png")
        # the question after a photo
        g.evaluate("document.getElementById('photoQText').textContent='What do you admire?';document.getElementById('photoQBg').classList.add('show')"); g.focus("#photoQAnswer"); g.wait_for_timeout(500); ok(g.evaluate("getComputedStyle(document.getElementById('photoQBg')).backgroundColor")!="rgba(0, 0, 0, 0)",t+"a pop-up is never see-through, also with no photo light kept")
        q=g.evaluate("()=>{const c=getComputedStyle(document.getElementById('photoQAnswer'));return [c.outlineStyle,parseFloat(c.borderTopLeftRadius),parseFloat(c.paddingLeft),parseFloat(c.borderBottomWidth)]}"); ok(q[0]=="none" and q[1]>=18 and q[2]>=12 and q[3]==0,t+"the answer box is a soft well, no hard frame",q); g.screenshot(path=f"/tmp/b353-{mode}-q.png"); g.evaluate("document.getElementById('photoQBg').classList.remove('show')")
        # ticking keeps your place
        tab(g,"tasks"); g.evaluate("scrollTo(0,700)"); g.wait_for_timeout(500)
        for i in range(4):
            a=g.evaluate(SP,"#view-tasks .w2-chip .w2-ring"); track(g); g.touchscreen.tap(*a); g.wait_for_timeout(3600); m=moved(g); ok(m[0]<=2,t+f"Stuff: tick {i+1} in the middle of the list, the page stays",m[1]); g.evaluate(CL)
        # a miss
        y0=g.evaluate("scrollY"); g.evaluate("__fail269.go(__b347.find('Call the insurance people about the water damage'),'forgot')"); g.wait_for_timeout(1000)
        r=g.evaluate("()=>({pill:[...document.querySelectorAll('.un246,.toast.show')].filter(e=>e.offsetHeight&&getComputedStyle(e).visibility!='hidden').length,b:[...document.querySelectorAll('.ms269 button')].map(b=>b.textContent),y:scrollY})"); ok(r["pill"]==0 and r["b"]==["Undo","Back to it"],t+"a miss: nothing floats over it, Undo is on it",r); ok(abs(r["y"]-y0)<=2,t+"a miss keeps your place",[y0,r["y"]]); g.screenshot(path=f"/tmp/b353-{mode}-miss.png")
        g.tap(".ms269-un"); g.wait_for_timeout(1200); ok(g.evaluate("(__b347.find('Call the insurance people about the water damage').fails||[]).length")==0 and not g.evaluate("!!document.querySelector('.ms269')"),t+"Undo takes the miss back")
        g.evaluate(CL); g.evaluate("__fail269.go(__b347.find('Call the insurance people about the water damage'),'forgot')"); g.wait_for_timeout(900); g.tap(".ms269-ok"); g.wait_for_timeout(500); ok(g.evaluate("(__b347.find('Call the insurance people about the water damage').fails||[]).length")==1,t+"Back to it keeps it")
        # shopping
        lst(g,"Shopping"); g.evaluate("scrollTo(0,500)"); g.wait_for_timeout(500); a=g.evaluate(SP,"#openTasks .buy-check")
        if a: track(g); g.touchscreen.tap(*a); g.wait_for_timeout(3000); m=moved(g); ok(m[0]<=2,t+"Shopping: buying one keeps your place",m[1])
        else: ok(False,t+"Shopping: no ring to tap")
        # trophy case
        g.evaluate(CL); lst(g,"Experiences"); g.evaluate("document.querySelector('#doneBody').classList.contains('open')||document.getElementById('doneToggle').click()"); g.wait_for_timeout(900)
        r=g.evaluate("""()=>{const D=document.querySelector('#doneTasks'),b=D.getBoundingClientRect(),p=D.querySelector('.b353-l path'),hit=[];const P=[...D.querySelectorAll('.b353-l path:not(.hi)')];const s=D.querySelector('.b353-l');
          [...D.querySelectorAll('.exp-title,.trophy-meta,.exp-actions button')].forEach(e=>{const g=document.createRange();g.selectNodeContents(e);[...g.getClientRects()].forEach(r=>{for(let x=r.left+1;x<r.right;x+=6)for(let y=r.top+3;y<r.bottom-2;y+=5){const q=s.createSVGPoint();q.x=x-b.left;q.y=y-b.top;if(P.some(z=>z.isPointInFill(q)))hit.push(e.textContent)}})});
          return {n:D.querySelectorAll('.trophy-card').length,line:P.length,hit:[...new Set(hit)],wide:[...D.querySelectorAll('.trophy-card *')].filter(e=>!e.parentElement.closest('svg')).filter(e=>{const r=e.getBoundingClientRect();return r.width&&(r.right>innerWidth+1||r.left<-1)}).length,t:D.innerText,btn:[...D.querySelectorAll('.exp-actions button')].every(b=>b.offsetHeight>=44),head:document.querySelector('#doneToggle').innerText}}""")
        ok(r["n"]==6 and r["line"]>0,t+"every memory hangs on the green thread",r); ok(not r["hit"],t+"the thread touches no words",r["hit"]); ok(r["wide"]==0,t+"nothing wider than the phone",r["wide"]); ok("missing" not in r["t"] and "made together" not in r["t"] and r["t"].count("Add photo")==4,t+"said once: no warning box, no second count",r["t"]); ok(r["btn"],t+"buttons are 44 tall")
        g.evaluate("document.getElementById('doneToggle').scrollIntoView();scrollBy(0,-120)"); g.wait_for_timeout(500); g.screenshot(path=f"/tmp/b353-{mode}-case.png")
        g.evaluate("document.querySelector('.tc353.ph').click()"); g.wait_for_timeout(900); ok(g.evaluate("(()=>{const i=document.getElementById('photoViewImg');return !!i.offsetHeight&&/^data:/.test(i.src)})()"),t+"a tap on its photo opens it"); ok(not g.errs,t+"no errors",g.errs)
    for o,top,say in(({"year":1},0,"Watch it together"),({"year":1,"ready":["p2"]},1,"is here"),({"year":1,"ready":["p1","p2"]},1,"both here"),({"ready":["p1"],"hand":1},0,"Waiting")):
        g=phone(o); r=g.evaluate("()=>{const T=s=>{const e=document.querySelector(s);return e&&e.offsetHeight?e.getBoundingClientRect().top:0};return [T('#w244Card'),T('#b325'),T('#duoRow')+document.querySelector('#duoRow').offsetHeight,document.querySelector('#w244Card').innerText]}"); print("   ",o,r)
        if o.get("year") and top==0 and __import__("datetime").date.today().strftime("%m%d") in("0101","0102","0103","0104","0105","0106","0107"): ok(r[0]>r[1],"with the year's card first, the month waits under the list",r)
        elif top: ok(r[2]<=r[0]<r[1],f"{say}: right under the photos",r)
        ok(say in r[3],f"{say}: in its words",r[3])
finally: v.terminate()
print("ALL PASS" if not bad else f"{bad} FAILED"); sys.exit(bool(bad))
