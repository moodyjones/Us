"""Build 330: post, frame, sharp copy, a pretend GitHub, two phones.
Run: python3 tools/check330/photos.py light   (then: dark). Needs playwright and cairocffi.
Photos are drawn, the data is preview.html's sample. Pictures land in /tmp/check330."""
import asyncio, json, sys, base64, io, time, os, subprocess, atexit, tempfile
HERE=os.path.dirname(os.path.abspath(__file__)); OUT='/tmp/check330'; os.makedirs(OUT,exist_ok=True); os.chdir(OUT)
if not os.path.exists('wide.jpg'): subprocess.run([sys.executable,HERE+'/draw.py'],check=True)
_srv=subprocess.Popen([sys.executable,'-m','http.server','8397','--directory',os.path.join(HERE,'..','..')],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); atexit.register(_srv.terminate); time.sleep(1)
from PIL import Image
from playwright.async_api import async_playwright
sc=sys.argv[1] if len(sys.argv)>1 else 'dark'
U='http://localhost:8397/'; MAIN='a'*32; res=[]
def ok(c,w,i=''): res.append(bool(c)); print('PASS' if c else 'FAIL',w,'' if c else i,flush=True)
class Hub:
    def __init__(s): s.g={MAIN:{'wedo-state.json':''}}; s.n=0; s.fail=0; s.posts=0; s.deleted=[]; s.bytes=[]; s.slow=0; s.offline=set()
    def js(s,i): return {'id':i,'owner':{'login':'moody'},'files':{k:{'filename':k,'content':v,'truncated':False,'size':len(v)} for k,v in s.g[i].items()},'history':[{'version':'v1'}]}
    async def api(s,route,who):
        q=route.request; m=q.method; h={'access-control-allow-origin':'*','access-control-allow-headers':'*','access-control-allow-methods':'*'}
        if who in s.offline: await route.abort(); return
        if m=='OPTIONS': await route.fulfill(status=204,headers=h); return
        i=q.url.split('/gists')[1].strip('/').split('?')[0]
        if m=='POST':
            s.posts+=1
            if s.fail>0: s.fail-=1; await route.fulfill(status=502,headers=h,body='{}'); return
            if s.slow: await asyncio.sleep(s.slow)
            b=json.loads(q.post_data); s.n+=1; i=('%032x'%(0xbeef0000+s.n)); s.g[i]={k:v['content'] for k,v in b['files'].items()}; s.bytes.append(len(q.post_data)); assert b['public'] is False
            await route.fulfill(status=201,headers=h,content_type='application/json',body=json.dumps(s.js(i))); return
        if i not in s.g: await route.fulfill(status=404,headers=h,body='{}'); return
        if m=='DELETE': s.deleted.append(i); del s.g[i]; await route.fulfill(status=204,headers=h); return
        if m=='PATCH':
            for k,v in json.loads(q.post_data)['files'].items():
                if v is None: s.g[i].pop(k,None)
                else: s.g[i][k]=v['content']
        await route.fulfill(status=200,headers=h,content_type='application/json',body=json.dumps(s.js(i)))
    async def raw(s,route,who):
        if who in s.offline: await route.abort(); return
        p=route.request.url.split('.com/')[1].split('/'); t=s.g.get(p[1],{}).get(p[-1]); await route.fulfill(status=200 if t else 404,headers={'access-control-allow-origin':'*'},body=t or 'no')
def near(a,b): return all(abs(float(x.strip('%'))-float(y.strip('%')))<.1 for x,y in zip(a.split(),b.split()))
async def phone(b,hub,who,h=780):
    c=await b.new_context(viewport={'width':402,'height':h},device_scale_factor=3,color_scheme=sc,has_touch=True,is_mobile=True); pg=await c.new_page(); pg.E=[]; pg.on('pageerror',lambda e:pg.E.append(str(e)[:160]))
    if hub:
        await c.route('https://api.github.com/**',lambda r:hub.api(r,who)); await c.route('https://gist.githubusercontent.com/**',lambda r:hub.raw(r,who))
    await pg.goto(U+'preview.html'); await pg.wait_for_timeout(5500)
    await pg.evaluate("""([who,main])=>{localStorage.setItem('us-device-owner-v1',who);localStorage.setItem('us-whatsnew-v1','999');const k='us-tasks-rewards-v1',s=JSON.parse(localStorage.getItem(k));s.currentUser=who;if(main){s.healthGistUrl='https://gist.github.com/moody/'+main;localStorage.setItem('us-gh-token-v1','ghp_test')}localStorage.setItem(k,JSON.stringify(s))}""",[who,MAIN if hub else None])
    await go(pg); return c,pg
async def go(pg):
    await pg.goto(U+'index.html'); await pg.wait_for_timeout(3500); await quiet(pg)
async def quiet(pg): await pg.evaluate("document.querySelectorAll('.wn,.b303-tour,.b310-card').forEach(e=>e.remove())")
async def post(pg,f,click="document.querySelector('#duoRow .duo-slot[data-pid=\"'+window.__b330.me()+'\"]').click()"):
    async with pg.expect_file_chooser() as fc: await pg.evaluate(click)
    old=await pg.evaluate("window.__b330.idOf(window.__b330.photoOf(window.__b330.me())||'')"); await (await fc.value).set_files(f)
    # Build 337: the photo posts first, with no step in between; Frame it is on the message afterwards
    try: await pg.wait_for_function("o=>{const p=window.__b330.photoOf(window.__b330.me());return p&&window.__b330.idOf(p)!==o}",arg=old,timeout=4000); ok(await pg.evaluate("!document.querySelector('.b330-sheet')"),'337: '+f+' is posted with nothing to confirm')
    except Exception: ok(False,'337: '+f+' is posted with nothing to confirm')
    await pg.wait_for_timeout(1500); await pg.evaluate("(()=>{const q=document.getElementById('photoQBg');if(q)q.classList.remove('show')})()")
    await pg.wait_for_function("(document.querySelector('.toast.show .undo-btn')||{}).textContent==='Frame it'",timeout=9000); await pg.wait_for_timeout(300); await pg.screenshot(path=f'f-{sc}-posted.png')
    await pg.click('.toast.show .undo-btn'); await pg.wait_for_selector('.b330-sheet',timeout=4000); await pg.wait_for_timeout(500)
COV="""p=>{const i=document.querySelector('#duoRow .duo-slot[data-pid="'+p+'"] .duo-frame > img');if(!i)return null;const c=getComputedStyle(i);return {blob:i.src.startsWith('blob:'),nw:i.naturalWidth,nh:i.naturalHeight,pos:c.objectPosition,fit:c.objectFit,scale:c.scale,bg:!!i.parentNode.querySelector('.b330-bg'),up:(i.closest('.duo-slot').querySelector('.b330-up')||{}).textContent||''}}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(); hub=Hub()
    ca,a=await phone(b,hub,'p1'); cb,r=await phone(b,hub,'p2')
    # --- post with framing
    hub.slow=14
    await post(a,'am.jpg'); await a.screenshot(path=f'f-{sc}-sheet.png')
    ok(await a.evaluate("document.querySelector('.b330-sheet').getAttribute('data-w')")=='0','a tall photo opens on Fill')
    bx=await a.locator('.b330-half.me').bounding_box(); x=bx['x']+bx['width']/2; y=bx['y']+bx['height']/2
    sh=await a.evaluate("[...document.querySelectorAll('.b330-sheet button')].map(e=>{const r=e.getBoundingClientRect();return [e.textContent,Math.round(r.height),r.bottom<=innerHeight]})"); ok(all(z[1]>=44 and z[2] for z in sh),'every button on the sheet is on screen and 44px or more',sh)
    before=await a.evaluate("getComputedStyle(document.querySelector('.b330-half.me img')).objectPosition")
    await a.mouse.move(x,y); await a.mouse.down(); await a.mouse.move(x+40,y,steps=5); await a.mouse.up(); await a.wait_for_timeout(200)
    after=await a.evaluate("getComputedStyle(document.querySelector('.b330-half.me img')).objectPosition"); ok(before!=after,'drag moves the photo in the sheet',(before,after))
    ok(await a.evaluate("!!((JSON.parse(localStorage['us-tasks-rewards-v1']).dailyPhotos||{}).p1)"),'the photo is already in while framing')
    bx=await a.locator('.b330-half.me').bounding_box(); x=bx['x']+bx['width']/2; y=bx['y']+bx['height']/2
    await a.mouse.move(x,y); await a.mouse.down(); await a.mouse.move(x+30,y-80,steps=12); await a.mouse.up(); await a.wait_for_timeout(200); await a.screenshot(path=f'f-{sc}-up.png')
    after=await a.evaluate("getComputedStyle(document.querySelector('.b330-half.me img')).objectPosition"); zz=float(await a.evaluate("getComputedStyle(document.querySelector('.b330-half.me img')).scale"))/1.06
    ok(after.endswith('100%') and 1.1<zz<1.5,'pulling up lifts the photo',(after,zz)); ok(await a.evaluate("document.querySelectorAll('.b330-sheet').length")==1,'one sheet at a time')
    await a.click('.b330-main'); await a.wait_for_timeout(1700); await quiet(a); await a.evaluate("document.querySelectorAll('.pq-bg,.modal-bg.show,#photoQBg').forEach(e=>e.classList.remove('show'))")
    v=await a.evaluate(COV,'p1'); ok(v and v['blob'] and max(v['nw'],v['nh'])==1600,'the cover shows the 1600px copy',v)
    ok(v and near(v['pos'],after),'the cover frames it exactly as in the sheet',(v,after))
    sm=await a.evaluate("(()=>{const s=JSON.parse(localStorage['us-tasks-rewards-v1']).dailyPhotos.p1.photo;return new Promise(r=>{const i=new Image();i.onload=()=>r([i.naturalWidth,i.naturalHeight,s.length]);i.src=s})})()"); ok(max(sm[:2])==620,'the copy that syncs with the tasks is still 620px',sm)
    pill=''
    for _ in range(24):
        v=await a.evaluate(COV,'p1')
        if v and v['up']: pill=v['up']; await a.screenshot(path=f'f-{sc}-sending.png'); break
        await a.wait_for_timeout(250)
    ok(v and await a.evaluate("(()=>{const u=document.querySelector('.b330-up b');if(!u)return true;const l=getComputedStyle(u).color.match(/\\d+/g).slice(0,3).reduce((x,y)=>x+ +y,0)/3;return document.documentElement.dataset.mode==='light'?l<110:l>170})()"),'the Sending line is readable'); ok('Sending' in pill,'it says Sending while the sharp copy goes up',pill)
    hub.slow=0
    for _ in range(60):
        if not (await a.evaluate(COV,'p1'))['up']: break
        await a.wait_for_timeout(300)
    v=await a.evaluate(COV,'p1'); ok(v['up']=='','the line goes away when it is there',v)
    ok(hub.n==1 and hub.bytes[0]<1000000,'one photo, one secret gist, under 1 MB',(hub.n,hub.bytes))
    await a.wait_for_timeout(6500); m=hub.g[MAIN]; ok('wedo-photos.json' in m,'the facts file is in the shared gist',list(m)); fx=json.loads(m.get('wedo-photos.json','{}')); ok(len(fx)==1 and list(fx.values())[0]['g'].startswith('moody/'),'it says where the sharp copy is',fx)
    ok('photo.txt' not in m and len(m['wedo-state.json'])<200000,'the sharp copy is not in the shared gist, the state stays small',{k:len(z) for k,z in m.items()})
    # --- the other phone
    await go(r); await r.wait_for_timeout(7000); v=await r.evaluate(COV,'p1'); ok(v and near(v['pos'],after),'Rae gets the same framing',v)
    # --- wide photo, whole, with a dead signal
    hub.offline.add('p2'); await post(r,'wide.jpg'); ok(await r.evaluate("document.querySelector('.b330-sheet').getAttribute('data-w')")=='1','a wide photo opens on Whole photo'); await r.screenshot(path=f'f-{sc}-whole.png')
    await r.click('.b330-main'); await r.wait_for_timeout(4500); await quiet(r)
    v=await r.evaluate(COV,'p2'); ok(v and v['fit']=='contain' and v['bg'],'it sits whole over its own blur',v)
    for _ in range(20):
        v=await r.evaluate(COV,'p2')
        if 'again' in v['up'] or 'online' in v['up']: break
        await r.wait_for_timeout(400)
    ok('again' in v['up'] or 'online' in v['up'],'no signal: it says it will try again',v['up']); posts=hub.n
    await r.reload(); await r.wait_for_timeout(3500); await quiet(r); v=await r.evaluate(COV,'p2'); ok(v and await r.evaluate("(async()=>!!(await window.__b330.url(window.__b330.idOf(window.__b330.photoOf('p2')))))()"),'closed and reopened with no signal: the sharp copy is still on the phone',v)
    hub.offline.clear(); hub.fail=1; await r.evaluate("window.dispatchEvent(new Event('online'))"); await r.wait_for_timeout(12000); ok(hub.n==posts+1,'signal back, one error, then it arrives by itself',(hub.n,posts,hub.posts))
    await r.wait_for_timeout(6500); await go(a); await a.wait_for_timeout(7000)
    # --- rub to reveal, framed
    v=await a.evaluate("(()=>{const f=document.querySelector('#duoRow .duo-slot[data-pid=\"p2\"] .duo-frame');return [f.className,!!f.querySelector('.lq-cv')]})()"); ok(v[1],'Rae\'s photo waits to be rubbed clear',v)
    await a.screenshot(path=f'f-{sc}-rub.png'); await a.evaluate("(()=>{const c=document.querySelector('#duoRow .lq-cv');const b=c.getBoundingClientRect(),o={bubbles:true,pointerId:1,clientX:b.left+60,clientY:b.top+200};c.dispatchEvent(new PointerEvent('pointerdown',o));c.dispatchEvent(new PointerEvent('pointerup',o))})()")
    await a.wait_for_timeout(300); await a.screenshot(path=f'f-{sc}-rub2.png'); await a.wait_for_timeout(1500); await a.screenshot(path=f'f-{sc}-cover.png')
    v=await a.evaluate(COV,'p2'); ok(v['fit']=='contain' and v['bg'],'Moody sees her wide photo whole',v)
    # --- viewer
    await a.evaluate("document.querySelector('#duoRow .duo-slot[data-pid=\"p1\"]').click()"); await a.wait_for_timeout(900); await a.screenshot(path=f'f-{sc}-view.png')
    V="(()=>{const i=document.getElementById('photoViewImg');return {open:document.getElementById('photoViewBg').classList.contains('show'),cap:document.getElementById('photoViewCap').textContent,n:(document.querySelector('.v330-n')||{}).textContent,nw:i.naturalWidth,scale:getComputedStyle(i).scale,b:[...document.querySelectorAll('.v330-b')].map(e=>e.textContent)}})()"
    v=await a.evaluate(V); ok(v['open'] and 'Replace' in v['b'] and 'Frame it' in v['b'] and v['nw']==1200,'your own photo opens whole, with Frame it and Replace',v); ok(v['n']=='1 of 2','it knows there is a next one',v)
    bx=await a.locator('#photoViewImg').bounding_box(); x=bx['x']+bx['width']/2; y=bx['y']+bx['height']/2
    await a.mouse.move(x,y); await a.mouse.down(); await a.mouse.move(x-120,y,steps=6); await a.mouse.up(); await a.wait_for_timeout(1100); v=await a.evaluate(V); ok(v['n']=='2 of 2' and 'Alex' in v['cap'] and v['nw']==1600,'swipe goes to the next photo, sharp',v); ok('Frame it' not in v['b'] and 'Replace' not in v['b'],'no buttons for a photo that isn\'t yours',v)
    await a.mouse.dblclick(x,y); await a.wait_for_timeout(500); v=await a.evaluate(V); ok(float(v['scale'])>2,'double tap zooms',v); await a.screenshot(path=f'f-{sc}-zoom.png'); await a.mouse.dblclick(x,y); await a.wait_for_timeout(500); v=await a.evaluate(V); ok(v['scale'] in('none','1') and v['open'],'and back',v)
    await a.mouse.move(x,y); await a.mouse.down(); await a.mouse.move(x,y+170,steps=6); await a.mouse.up(); await a.wait_for_timeout(500); v=await a.evaluate(V); ok(not v['open'],'pull down closes it',v)
    # --- frame again, shared
    await a.evaluate("document.querySelector('#duoRow .duo-slot[data-pid=\"p1\"]').click()"); await a.wait_for_timeout(700); await a.click('.v330-b:has-text("Frame it")'); await a.wait_for_selector('.b330-sheet'); await a.click('.b330-seg button[data-w="1"]'); await a.wait_for_timeout(300); await a.click('.b330-main'); await a.wait_for_timeout(1000); v=await a.evaluate(COV,'p1'); ok(v['fit']=='contain','Frame it changes the cover',v)
    await a.wait_for_timeout(7000); await go(r); await r.wait_for_timeout(6500); v=await r.evaluate(COV,'p1'); ok(v['fit']=='contain','and Rae\'s phone too',v)
    # --- replace: the old sharp copy is deleted a day later, by the phone that sent it, and nothing else is
    await a.evaluate("document.querySelector('#duoRow .duo-slot[data-pid=\"p1\"]').click()"); await a.wait_for_timeout(600); await post(a,'pm.jpg',"[...document.querySelectorAll('.v330-b')].find(e=>e.textContent=='Replace').click()"); await a.click('.b330-main'); await a.wait_for_timeout(16000); n0=dict(hub.g)
    await a.evaluate("window.__b330.sweep()"); await a.wait_for_timeout(800); ok(not hub.deleted,'a replaced photo is not deleted at once',hub.deleted)
    await a.evaluate("(()=>{const d=JSON.parse(localStorage['us-sharp-dead-v1']||'{}');for(const k in d)d[k]-=9e7;localStorage['us-sharp-dead-v1']=JSON.stringify(d)})()"); await a.evaluate("window.__b330.sweep()"); await a.wait_for_timeout(1500)
    ok(len(hub.deleted)==1 and MAIN in hub.g and len(hub.g)==3,'a day later only that one gist is deleted',(hub.deleted,len(hub.g)))
    ok(not a.E and not r.E,'no page errors',(a.E,r.E)); await ca.close(); await cb.close()
    # --- older photo, sharp version added later; a different picture is turned away
    c,q=await phone(b,Hub(),'p1'); await post(q,'am.jpg'); await q.click('.b330-main'); await q.wait_for_timeout(1500)
    await q.evaluate("(async()=>{localStorage.removeItem('us-photo-facts-v1');localStorage.removeItem('us-sharp-up-v1');await new Promise(r=>{const d=indexedDB.open('wedo-sharp',1);d.onsuccess=()=>{const t=d.result.transaction('p','readwrite');t.objectStore('p').clear();t.oncomplete=r}})})()"); await go(q)
    v=await q.evaluate(COV,'p1'); ok(v['nw']==465,'an older photo has only its small copy',v); at=await q.evaluate("JSON.parse(localStorage['us-tasks-rewards-v1']).dailyPhotos.p1.at")
    await q.evaluate("document.querySelector('#duoRow .duo-slot[data-pid=\"p1\"]').click()"); await q.wait_for_timeout(700)
    async def add(f):
        async with q.expect_file_chooser() as fc: await q.evaluate("[...document.querySelectorAll('.v330-b')].find(e=>/sharp/.test(e.textContent)).click()")
        await (await fc.value).set_files(f); await q.wait_for_timeout(2500); return await q.evaluate("document.getElementById('toast').textContent")
    t=await add('pm.jpg'); ok('different' in t,'the wrong photo is turned away',t); t=await add('am.jpg'); ok('added' in t,'the right one is taken',t); v=await q.evaluate(V); ok(v['nw']==1200 and not any('sharp' in z for z in v['b']),'and shows at once',v)
    ok(await q.evaluate("JSON.parse(localStorage['us-tasks-rewards-v1']).dailyPhotos.p1.at")==at,'date and poster unchanged'); ok(not q.E,'no page errors',q.E); await c.close(); await b.close()
  print(sum(res),'of',len(res))
asyncio.run(main())
