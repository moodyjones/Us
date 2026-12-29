"""Build 337: a photo always gets in. Run: python3 tools/check337/picker.py [folder with index.html]
Slow iCloud (the file arrives 4 minutes after the tap), a sharp copy going up at the same moment, a new build found while the picker is open,
a framing sheet that breaks, a picker that never came back. Pictures land in /tmp/check337."""
import os; os.environ["B341OFF"]="1"   # Build 341: on a trip the cover asks for the photo; 337 posts through the photo card, which still shows on a first morning and as the last step. The cover is checked by tools/check341/cover.py
import os,sys,json,subprocess,atexit,time
from playwright.sync_api import sync_playwright
HERE=os.path.dirname(os.path.abspath(__file__)); REPO=os.path.abspath(sys.argv[1]) if len(sys.argv)>1 else os.path.join(HERE,"..",".."); OUT="/tmp/check337"; os.makedirs(OUT,exist_ok=True)
sys.path.insert(0,HERE)
if not os.path.exists("/tmp/check330/am.jpg"): os.makedirs("/tmp/check330",exist_ok=True); subprocess.run([sys.executable,HERE+"/../check330/draw.py"],cwd="/tmp/check330",check=True)
srv=subprocess.Popen([sys.executable,"-m","http.server","8398","--directory",REPO],stdout=-3,stderr=-3); atexit.register(srv.terminate); time.sleep(1)
U="http://localhost:8398/"; res=[]
def ok(c,w,i=""): res.append(bool(c)); print("PASS" if c else "FAIL",w,"" if c else i,flush=True)
GH={"access-control-allow-origin":"*","access-control-allow-headers":"*","access-control-allow-methods":"*"}
def phone(b,trip=True):
    c=b.new_context(viewport={"width":402,"height":780},is_mobile=True,has_touch=True); pg=c.new_page(); pg.E=[]; pg.on("pageerror",lambda e:pg.E.append(str(e))); pg.sent=[]; pg.aborted=[]; pg.live=None
    def api(r):
        if r.request.method=="POST": pg.sent.append(r); return      # a sharp copy on hotel Wi-Fi: never answered
        r.fulfill(status=204 if r.request.method=="OPTIONS" else 200,headers=GH,content_type="application/json",body='{"files":{},"owner":{"login":"m"},"id":"a"}')
    c.route("https://api.github.com/**",api); pg.on("requestfailed",lambda q: pg.aborted.append(q.url) if q.method=="POST" and "gists" in q.url else None)
    pg.goto(U+"preview.html"+("?trip=1" if trip else "")); pg.wait_for_timeout(4500)
    pg.evaluate("(()=>{localStorage['us-o5-v1']='done';localStorage['us-whatsnew-v1']='999';const k='us-tasks-rewards-v1',s=JSON.parse(localStorage[k]);s.tripPhotos={};s.healthGistUrl='https://gist.github.com/moody/'+'a'.repeat(32);localStorage['us-gh-token-v1']='ghp_test';localStorage[k]=JSON.stringify(s)})()")
    pg.clock.install(); pg.goto(U+"index.html"); pg.clock.run_for(9000); pg.wait_for_timeout(800); pg.clock.run_for(3000); pg.evaluate("document.querySelectorAll('.wn,.b303-tour,.b310-card').forEach(e=>e.remove())"); return c,pg
N="Object.values(JSON.parse(localStorage['us-tasks-rewards-v1']).tripPhotos||{}).filter(p=>p&&p.photo).length"
def pick(pg):
    with pg.expect_file_chooser(timeout=5000) as fc: pg.evaluate("window.__noon337=1;(document.querySelector('.b331-b.main')||document.querySelector('.b331-b[data-h=\"0\"]')||document.querySelector('#duoRow .duo-slot')).click()")
    return fc.value
def come(pg):
    for _ in range(12):
        pg.wait_for_timeout(250); pg.clock.run_for(300)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get("CHROME","/usr/bin/google-chrome"),args=["--no-sandbox"])
    c,pg=phone(b); fc=pick(pg); fc.set_files("/tmp/check330/am.jpg"); pg.wait_for_timeout(150); t0=pg.evaluate("(document.querySelector('.toast.show')||{}).textContent||''"); come(pg)
    ok(pg.evaluate(N)==1 and pg.evaluate("!document.querySelector('.b330-sheet')"),"pick a photo: it's posted, nothing to confirm",pg.evaluate(N)); ok("photo" in t0.lower(),"it says so at once",t0); pg.screenshot(path=OUT+"/posted.png")
    for _ in range(20):
        if pg.sent: break
        pg.wait_for_timeout(200); pg.clock.run_for(500)
    ok(len(pg.sent)==1,"its sharp copy is on its way",len(pg.sent)); fc=pick2=None
    with pg.expect_file_chooser(timeout=5000) as f2: pg.evaluate("(()=>{const h=document.querySelector('.b331-b[data-h=\"1\"]')||document.querySelector('.b331-b');h?h.click():window.__b330.pick()})()")
    pg.wait_for_timeout(500); ok(len(pg.aborted)==1,"open the picker again: the sharp copy steps aside",pg.aborted)
    pg.clock.run_for(90000); pg.wait_for_timeout(300); ok(len(pg.sent)==1,"and nothing goes up while the picker is open",len(pg.sent))
    f2.value.set_files("/tmp/check330/pm.jpg"); come(pg)
    for _ in range(20):
        if len(pg.sent)>1: break
        pg.wait_for_timeout(200); pg.clock.run_for(1000)
    ok(len(pg.sent)>1,"it goes on by itself after",len(pg.sent)); ok(not pg.E,"no page errors",pg.E); c.close()
    c,pg=phone(b); fc=pick(pg); pg.clock.run_for(240000); ok(pg.evaluate("[...document.querySelectorAll('input[type=file]')].some(i=>i.style.left==='-9999px')"),"after 4 minutes of iCloud the picker is still being waited for"); fc.set_files("/tmp/check330/am.jpg") if pg.evaluate("[...document.querySelectorAll('input[type=file]')].some(i=>i.style.left==='-9999px')") else None; come(pg); ok(pg.evaluate(N)==1,"and the photo gets in",pg.evaluate(N)); c.close()
    c,pg=phone(b); pick(pg); fc=pick(pg); ok(pg.evaluate("[...document.querySelectorAll('input[type=file]')].filter(i=>i.style.left==='-9999px').length")==1,"a picker that never came back doesn't block the next tap"); fc.set_files("/tmp/check330/am.jpg"); come(pg); ok(pg.evaluate(N)==1,"the next one posts",pg.evaluate(N)); c.close()
    c,pg=phone(b); pg.evaluate("void(window.__frame330=function(){throw new Error('broken')})"); fc=pick(pg); fc.set_files("/tmp/check330/am.jpg"); come(pg); ok(pg.evaluate(N)==1,"framing broken: the photo still gets in",pg.evaluate(N)); c.close()
    c,pg=phone(b); fc=pick(pg); pg.evaluate("window.__same=1;(()=>{const f=window.fetch;window.fetch=function(u,o){return /_v=/.test(u)?Promise.resolve(new Response('<meta name=\"wedo-build\" content=\"999\">')):f.apply(this,arguments)}})();document.getElementById('forceUpdateBtn').click()"); pg.wait_for_timeout(300); pg.clock.run_for(3000); pg.wait_for_timeout(1200)
    ok(pg.evaluate("window.__same===1"),"a new build found while the picker is open waits"); c.close()
    c,pg=phone(b); pg.evaluate("void(URL.createObjectURL=function(){return 'blob:http://localhost/none'})"); fc=pick(pg); fc.set_files("/tmp/check330/am.jpg"); come(pg); ok(pg.evaluate(N)==1,"the quick way of reading fails: the old way takes over",pg.evaluate(N)); c.close(); b.close()
print(sum(res),"of",len(res)); print("ALL PASS" if all(res) else "NOT ALL"); sys.exit(0 if all(res) else 1)
