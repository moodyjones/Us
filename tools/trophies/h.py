import json,os,subprocess,sys,time
from playwright.sync_api import sync_playwright
PORT=int(os.environ.get("PORT","8790")); ROOT=os.environ.get("ROOT","/home/claude/us")
PUT="""o=>{const K='us-tasks-rewards-v1',s=JSON.parse(localStorage.getItem(K)),d=n=>{const x=new Date();x.setDate(x.getDate()+n);return x.toLocaleDateString('en-CA')},n=Date.now();
const c=document.createElement('canvas');c.width=c.height=60;const q=c.getContext('2d');q.fillStyle='#e04426';q.fillRect(0,0,60,60);const red=c.toDataURL('image/jpeg');
const T=(id,title,who,list,x)=>Object.assign({id,title,assignedTo:who,difficulty:'medium',status:'open',createdMonth:d(0).slice(0,7),completedBy:null,completedAt:null,repeat:'none',listId:list,addedBy:'p1',createdAt:n-864e5,mtime:n,quantity:1,unitPrice:0,currency:'USD',alternatives:[]},x||{});
s.tasks=[];for(let i=0;i<14;i++)s.tasks.push(T('L'+i,['Use card benefits and credits before they expire','Front license plate','Renew car insurance','Book the vet','Call the plumber about the sink','Send the lease renewal'][i%6]+' '+(i+1),i%3==1?'p2':'p1','list-todo',{dueDate:d(-(i%5))}));
for(let i=0;i<10;i++)s.tasks.push(T('F'+i,'Later thing '+(i+1),i%3==1?'p2':i%3==2?'both':'p1','list-todo',{dueDate:i<5?d(2+i):null}));
['Camping','Wellness getaway in the woods','Pottery class','Hot air balloon'].forEach((t,i)=>s.tasks.push(T('E'+i,t,'both','list-exp',{difficulty:'hard',emoji:'🏕'})));
['Muay Thai class or other martial arts','Month of sobriety','Omakase at the counter','Sunset sail','Salsa night','Cook a five course dinner','Concert in the park','Spa day','Roller skating','Museum late opening'].forEach((t,i)=>s.tasks.push(T('X'+i,t,'both','list-exp',{status:'done',completedBy:'p1',completedAt:new Date(n-864e5*(18+i*6)).toISOString(),speakerId:i%2?'p2':'p1',emoji:['🥊','🌱'][i%2],photo:i==2||i==5?red:null,venue:i==2?'Ju-Ni':null})));
for(let i=0;i<8;i++)s.tasks.push(T('B'+i,'Shop item '+i,i%2?'p2':'p1','list-buy',{unitPrice:20}));
for(let i=0;i<9;i++)s.tasks.push(T('Z'+i,'Done in December '+i,i%2?'p2':'p1','list-todo',{status:'done',completedBy:i%2?'p2':'p1',completedAt:new Date(n-864e5*(5+i)).toISOString()}));
s.installedAt=new Date(n-864e5*90).toISOString();s.album=s.album||{};for(let i=1;i<20;i++)s.album[d(-i)]={p1:red,p2:red};s.recap={};const mk=d(-20).slice(0,7);s.recap[mk]={ready:o.wait?{p1:new Date().toISOString()}:{},seen:{}};
if(o.year){const it=[1,2,3].map(i=>({f:'flame',n:'Trophy '+i,w:'why',s:'say'}));s.year={};s.year[2026]={give:{p1:{items:it,at:new Date().toISOString()},p2:{items:it,at:new Date().toISOString()}}}}
if(o.old){s.dailyPhotos={p1:{date:d(-1),photo:red,at:new Date(n-864e5).toISOString()},p2:{date:d(-1),photo:s.dailyPhotos.p2.photo,at:new Date(n-864e5).toISOString()}}}
localStorage.setItem(K,JSON.stringify(s));localStorage.setItem('us-device-owner-v1','p1');localStorage.setItem('us-w2-wn-v1','999');localStorage.setItem('us-o5-v1','done');localStorage.setItem('us-b352-seen','[]');localStorage.setItem('us-w2-dowe-on-p1','1');o.hand&&localStorage.setItem('us-b304-off','1')}"""
CL="document.querySelectorAll('.wn,.b303-tour,.w2-tip,.b310-card,#b352T').forEach(e=>e.remove())"
class S:
  def __enter__(s):
    s.v=subprocess.Popen([sys.executable,"-m","http.server",str(PORT)],cwd=ROOT,stdout=-3,stderr=-3); time.sleep(1); s.p=sync_playwright().start(); s.b=s.p.chromium.launch(); return s
  def __exit__(s,*a): s.b.close(); s.p.stop(); s.v.terminate()
  def phone(s,o={},mode="light",w=393,h=852,ev=None):
    cx=s.b.new_context(viewport={"width":w,"height":h},device_scale_factor=2,color_scheme=mode,has_touch=True,is_mobile=True,timezone_id="America/Los_Angeles"); cx.route("**/*",lambda r:r.continue_() if "localhost" in r.request.url else r.abort()); g=cx.new_page(); g.errs=[]; g.on("pageerror",lambda e:g.errs.append(str(e)[:200]))
    g.goto(f"http://localhost:{PORT}/preview.html?photos=1"); g.wait_for_timeout(6000); g.evaluate(PUT,o); g.reload(); g.wait_for_timeout(6500); g.evaluate(CL); return g
def place(g,t): g.evaluate(CL); g.evaluate("t=>document.querySelector('#w2Dock [data-place=\"'+t+'\"]').click()",t); g.wait_for_timeout(2300)
