# Moody, 31 Dec 17:16: "Why is the list back looking like this" (a sync redrew it while another tab was open) and "why is there no random notification". python3 tools/check350/list.py
import sys,subprocess,time,os
from playwright.sync_api import sync_playwright
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."); v=subprocess.Popen([sys.executable,"-m","http.server","8619"],cwd=R,stdout=-3,stderr=-3); time.sleep(1); bad=[]
def ok(t,c,x=""):
  print("PASS" if c else "FAIL",t,"" if c else x); c or bad.append(t)
REDRAW="()=>{const L=document.querySelector('#openTasks .w2-line');const n=L.cloneNode(true);n.className='w2-line';n.style.cssText='';n.querySelectorAll('.b347-svg,.b347-day').forEach(e=>e.remove());L.replaceWith(n)}"
COUNT="()=>{window.__o=0;window.__n=0;const f=()=>{const L=document.querySelector('#view-tasks .w2-line');if(L&&L.offsetParent){__n++;if(!L.classList.contains('b347-w')&&getComputedStyle(L).opacity!=='0')__o++}requestAnimationFrame(f)};f()}"
try:
  with sync_playwright() as p:
    for slow in (1,6):
      cx=p.chromium.launch().new_context(viewport={"width":402,"height":874},has_touch=True,is_mobile=True,timezone_id="America/Los_Angeles"); cx.route("**/*",lambda r:r.continue_() if "localhost" in r.request.url else r.abort()); g=cx.new_page(); err=[]; g.on("pageerror",lambda e:err.append(str(e))); g.goto("http://localhost:8619/preview.html?photos=1"); g.wait_for_timeout(9000)
      cl=lambda:g.evaluate("document.querySelectorAll('.wn,.b303-tour,.toast').forEach(e=>e.remove())"); go=lambda t:(cl(),g.evaluate("t=>document.querySelector('#w2Dock [data-place=\"'+t+'\"]').click()",t))
      go("tasks"); g.wait_for_timeout(2500); go("today"); g.wait_for_timeout(2500); cx.new_cdp_session(g).send("Emulation.setCPUThrottlingRate",{"rate":slow})
      g.evaluate(REDRAW); g.wait_for_timeout(300); g.evaluate(COUNT); go("tasks"); g.wait_for_timeout(3000 if slow==1 else 9000); s=g.evaluate("[__n,__o,!!document.querySelector('#view-tasks .b347-w .b347-svg')]"); ok(f"redrawn behind another tab, speed 1/{slow}: never the old columns",s[0]>3 and s[1]==0 and s[2],s)
      g.evaluate("__o=0"); g.evaluate(REDRAW); g.wait_for_timeout(1500*slow); s=g.evaluate("[__o,!!document.querySelector('#view-tasks .b347-w .b347-svg')]"); ok(f"redrawn in view, speed 1/{slow}",s==[0,True],s); ok("no script errors",not err,err[:2])
    W="()=>{const o={};__w245.pushWant(o,(h,m)=>{const d=new Date();d.setHours(h,m,0,0);return d},d=>d-Date.now()>3e5);return Object.entries(o).filter(x=>x[0].startsWith('nudge-')).map(x=>[x[0],x[1].at.getTime(),x[1].at.getHours()*60+x[1].at.getMinutes(),x[1].title,x[1].body,x[1].sig])}"
    a=g.evaluate(W); [print("   ",x[0][6:],"%d:%02d"%divmod(x[2],60),x[3],"/",x[4]) for x in a]; ok("one nudge a day for the next six days or seven",len(a) in (6,7) and len({x[0] for x in a})==len(a),len(a)); ok("between 10:30 and 20:00",all(630<=x[2]<=1200 for x in a)); ok("never the same time",len({x[2] for x in a})==len(a)); ok("asked twice, same answer",g.evaluate(W)==a); ok("no holes in the words",not any(("undefined" in x[4]) or "#" in x[4] or "null" in x[4] for x in a))
    g.evaluate("__w245.nudge(false)"); ok("off means none",g.evaluate(W)==[]); g.evaluate("__w245.nudge(true)"); ok("and on again",len(g.evaluate(W))==len(a)); g.wait_for_timeout(3500); ok("the switch is in Settings",g.evaluate("!!document.getElementById('b350N')"))
finally: v.terminate()
print("ALL PASS" if not bad else "FAILED"); sys.exit(bool(bad))
