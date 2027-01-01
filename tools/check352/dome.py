# Build 352: finishing DO ME says so, and no text box makes iPhone zoom. Run: python3 tools/check352/dome.py
import os,subprocess,sys,time
from playwright.sync_api import sync_playwright
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."); PORT=8763; bad=0
def ok(c,t):
    global bad; bad+=not c; print("PASS" if c else "FAIL",t)
v=subprocess.Popen([sys.executable,"-m","http.server",str(PORT)],cwd=ROOT,stdout=-3,stderr=-3); time.sleep(1)
FIT="(()=>{const o=document.querySelector('.jn'),b=o.querySelector('.dw-body'),q=[...o.querySelectorAll('.j-done-h,h1,.dw-l,.j-wk,.j-wk-n,.j-tell,.dw-foot')].map(x=>x.getBoundingClientRect()),h=o.querySelector('.dk-heart').getBoundingClientRect();return {in:q.every(x=>x.left>=0&&x.right<=innerWidth),hit:q.every((x,i)=>!i||x.top>=q[i-1].bottom-1),still:o.scrollLeft+o.scrollTop===0,mid:Math.abs(h.x+h.width/2-innerWidth/2),scroll:b.scrollHeight-b.clientHeight,t:o.textContent,on:o.querySelectorAll('.j-wk .on').length,f:getComputedStyle(o.querySelector('h1')).fontFamily}})()"
try:
  with sync_playwright() as p:
    b=p.chromium.launch()
    for mode,who,w,h in (("light","p1",402,874),("dark","p2",360,640)):
        cx=b.new_context(viewport={"width":w,"height":h},color_scheme=mode,has_touch=True,is_mobile=True,device_scale_factor=2,timezone_id="America/Los_Angeles"); cx.route("**/*",lambda r:r.continue_() if "localhost" in r.request.url else r.abort()); g=cx.new_page(); errs=[]; g.on("pageerror",lambda e:errs.append(str(e)[:200])); t=f"[{mode} {who}] "
        g.goto(f"http://localhost:{PORT}/preview.html"); g.wait_for_timeout(6000); g.evaluate("w=>{localStorage.setItem('us-w2-dowe-on-'+w,'1');localStorage.setItem('us-device-owner-v1',w);localStorage.setItem('us-w2-wn-v1','999');localStorage.removeItem('us-w2-dowe-'+w);const K='us-tasks-rewards-v1',s=JSON.parse(localStorage.getItem(K));s.doweOpen=new Date().toISOString();localStorage.setItem(K,JSON.stringify(s))}",who); g.reload(); g.wait_for_timeout(5000)
        g.evaluate("document.documentElement.style.setProperty('font-size','14px','important')")   # a phone with smaller text, like his
        g.evaluate("__w245.dowe('t')"); g.wait_for_timeout(600); a=g.evaluate("parseFloat(getComputedStyle(document.querySelector('.j-ta')).fontSize)"); g.tap(".j-ta"); ok(a<16<=g.evaluate("parseFloat(getComputedStyle(document.querySelector('.j-ta')).fontSize)"),t+f"the text box is at least 16px when tapped (was {a})")
        g.tap(".j-save"); ok("Write a line" in g.inner_text(".j-msg"),t+"nothing to save: says so, no well done")
        def fin(name,must,n=1,wk=True):
            g.wait_for_timeout(2300); r=g.evaluate(FIT); g.screenshot(path=f"/tmp/dome-{mode}-{name}.png")
            ok(all(m in r["t"] for m in must),t+f"{name}: {must}"); ok(r["still"] and r["in"] and r["hit"] and r["mid"]<1.5 and "Instrument" in r["f"],t+f"{name}: centred, nothing touches"); ok(r["scroll"]<=0 or h<700,t+f"{name}: all on one screen ({r['scroll']})"); ok(r["on"]==(n if wk else 0),t+f"{name}: the week has {r['on']}")
        g.fill(".j-ta","x"); g.tap('[data-f="Stressed"]'); g.tap(".j-save"); fin("note",["You let it out.","Well done","Saved at","first one"])
        g.tap(".j-w"); g.wait_for_timeout(400); ok(g.locator(".j-tech").count()==4,t+"Breathe opens the four"); g.tap(".dw-x"); g.wait_for_timeout(300); ok(g.locator(".j-en").count()==1,t+"the note is in Looking back")
        g.evaluate("w=>{const k='us-w2-dowe-'+w,d=JSON.parse(localStorage.getItem(k));d.e.push({id:'old',at:Date.now()-864e5*30,kind:'note',text:'y',feel:''});localStorage.setItem(k,JSON.stringify(d))}",who)
        for f,hd in (("Proud","Be proud of it."),("Sad","You named it.")):
            g.tap(f'[data-f="{f}"]'); g.tap(".j-save"); fin(f,[hd,"Saved at","First one this week."]); g.tap(".j-w"); g.wait_for_timeout(300)
            if f=="Sad": g.tap(".dw-x"); g.wait_for_timeout(300)
        g.tap('[data-t="work"]')
        for i in range(3): g.wait_for_timeout(250); g.fill(".dw-ta","z"); (i==2 and g.evaluate("window._s=Storage.prototype.setItem;Storage.prototype.setItem=function(k,v){if(/^us-w2-dowe-p/.test(k))throw 1;return _s.call(this,k,v)};0")); g.tap(".j-n")
        g.wait_for_timeout(300); ok("Couldn" in g.inner_text(".j-msg") and g.input_value(".dw-ta")=="z",t+"a full phone: says it isn't saved, keeps the words")
        g.evaluate("Storage.prototype.setItem=_s;0"); g.tap(".j-n"); fin("work",["You worked it through.","Saved at"]); g.tap(".j-c"); g.wait_for_timeout(500); ok(not g.evaluate("!!document.querySelector('.jn')"),t+"Done closes it")
        g.evaluate("__w245.dowe('t','breathe')"); g.wait_for_timeout(400); g.evaluate("window._pn=performance.now.bind(performance);window._o=0;performance.now=()=>_pn()+_o;0"); g.tap('[data-k="sigh"]'); g.wait_for_timeout(500); g.evaluate("_o=119000"); g.evaluate("document.querySelector('.j-end').click()"); fin("breath",["2 minutes. Well done.","Saved.","know you took time"])
        g.tap("#jTellC"); g.screenshot(path=f"/tmp/dome-{mode}-tell.png"); ok(g.evaluate("document.getElementById('jTellC').checked"),t+"the switch to tell the other one works"); g.tap(".j-w"); g.wait_for_timeout(300); g.evaluate("document.querySelector('.j-ask').click()"); g.wait_for_timeout(300); g.tap(".j-n"); fin("ask",["Asked.","will show on Today"],wk=False)
        ok(not errs,t+f"no errors {errs}"); cx.close()
finally: v.terminate()
print("ALL PASS" if not bad else f"{bad} FAILED"); sys.exit(bool(bad))
