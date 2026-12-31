# Moody, 31 Dec 13:52: "The Home Screen keeps flickering". Watches Today's front card on every frame while the page rests, scrolls and is come back to: its glass may never switch off and on. python3 tools/check347/still.py
import sys,subprocess,time,os
from playwright.sync_api import sync_playwright
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."); v=subprocess.Popen([sys.executable,"-m","http.server","8617"],cwd=R,stdout=-3,stderr=-3); time.sleep(1); bad=[]
try:
  with sync_playwright() as p:
    for mode in ("light","dark"):
      cx=p.chromium.launch().new_context(viewport={"width":402,"height":681},color_scheme=mode,has_touch=True,is_mobile=True); cx.route("**/*",lambda r:r.continue_() if "localhost" in r.request.url else r.abort()); g=cx.new_page(); g.goto("http://localhost:8617/preview.html?photos=1"); g.wait_for_timeout(9000); g.evaluate("document.querySelectorAll('.wn,.b303-tour').forEach(e=>e.remove())")
      tab=lambda t:(g.evaluate("t=>document.querySelector('#w2Dock [data-place=\"'+t+'\"]').click()",t),g.wait_for_timeout(2600))
      tab("today"); g.evaluate("()=>{window.__b=[];let l='';const s=()=>{const c=document.querySelector('.b325-card[data-p=\"0\"]');if(c&&c.offsetParent){const k=getComputedStyle(c).backgroundColor;if(l&&k!==l)__b.push(l+' > '+k);l=k}requestAnimationFrame(s)};s()}")
      g.wait_for_timeout(6000)
      for y in (60,300,0,200,0): g.evaluate(f"scrollTo(0,{y})"); g.wait_for_timeout(400)
      tab("tasks"); tab("today"); g.wait_for_timeout(1500); n=g.evaluate("__b"); print(("PASS" if not n else "FAIL"),mode,"glass changes:",len(n)); bad+=n
finally: v.terminate()
print("ALL PASS" if not bad else "FAILED"); sys.exit(bool(bad))
