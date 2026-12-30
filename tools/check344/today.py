#!/usr/bin/env python3
"""Build 344, second part: Today's list, count, dock and the trip phrase (Moody, 29 Dec 21:15). Day and night.
Fails if the unlabelled dashes show, the count is missing or wrong, two pieces of the list have been stretched to the same width, a piece is
under 44px, the page scrolls sideways, the dock is over 56px, the list row's words collide, or the phrase breaks anywhere but a comma.
Run: python3 tools/check344/today.py"""
import subprocess, sys, time, pathlib
from playwright.sync_api import sync_playwright
ROOT = pathlib.Path(__file__).resolve().parents[2]; bad = []
def ok(c, m, i=""):
    print("PASS" if c else "FAIL", m, i)
    if not c: bad.append(m)
FILL = """()=>{const K='us-tasks-rewards-v1',s=JSON.parse(localStorage[K]),n=Date.now(),p=x=>String(x).padStart(2,'0'),iso=d=>{const x=new Date(n+d*864e5);return x.getFullYear()+'-'+p(x.getMonth()+1)+'-'+p(x.getDate())};s.notes=[];
[['Create art wall',-1],['Call the building manager about the leak in the kitchen ceiling again',-1],['Fix the kitchen light',-4],['Order new pillows',0],['Mail the package',0],['Return the rental car',0],['Unpack',0]].forEach((t,i)=>s.tasks.push({id:'h'+i,title:t[0],assignedTo:'both',difficulty:'easy',status:'open',createdMonth:iso(0).slice(0,7),repeat:'none',listId:'list-todo',addedBy:'p1',createdAt:n-i,mtime:n,dueDate:iso(t[1])}));localStorage[K]=JSON.stringify(s)}"""
FRONT = "()=>document.querySelector('.b325-card[data-p=\"0\"]').getAttribute('data-k')"
srv = subprocess.Popen([sys.executable, "-m", "http.server", "8394"], cwd=ROOT, stdout=-3, stderr=-3); time.sleep(1); U = "http://localhost:8394/"
try:
  with sync_playwright() as p:
    b = p.chromium.launch()
    for sc, w, q in (("dark", 393, "?trip=1&photos=1"), ("light", 375, "?trip=1&photos=1"), ("dark", 360, "?photos=1")):
      T = f"[{sc} {w}{' trip' if 'trip' in q else ''}] "; c = b.new_context(viewport={"width": w, "height": 852}, color_scheme=sc, has_touch=True, is_mobile=True); g = c.new_page(); er = []; g.on("pageerror", lambda e: er.append(str(e)[:160]))
      g.goto(U + "preview.html" + q); g.wait_for_timeout(8000); g.evaluate(FILL); g.goto(U + "index.html"); g.wait_for_timeout(10000); g.evaluate("document.querySelectorAll('.wn,.b303-tour').forEach(e=>e.remove())")
      ok(not g.evaluate("document.querySelector('.b325-segs').checkVisibility()"), T + "no unlabelled dashes")
      a, n = g.evaluate("[document.querySelector('.b325-segs').getAttribute('aria-label'),document.querySelector('.b344-n').textContent]"); d, _, t = a.split()[:3]; ok(f"{int(t)-int(d)} to go" in n and (d == "0" or f"{d} done" in n), T + "the count says what is done and left", n)
      r = g.evaluate("(()=>{const q=s=>document.querySelector(s).getBoundingClientRect(),h=q('.b325-bar h2'),n=q('.b344-n'),p=q('.b325-pill');return [h.right<=n.left,n.right<=p.left,p.right<=innerWidth,p.height>=44]})()"); ok(all(r), T + "heading, count and view sit side by side", r)
      r = g.evaluate("[...document.querySelectorAll('.b325-tile')].map(e=>[Math.round(e.offsetWidth),e.offsetHeight,e.querySelector('b').textContent.slice(0,16)])"); ok(all(x[1] >= 44 for x in r) and (len(r) < 4 or len({x[0] for x in r}) >= len(r) - 1), T + "each piece is as wide as its words, 44px or more", r)
      ok(g.evaluate("document.documentElement.scrollWidth<=innerWidth"), T + "the page does not scroll sideways")
      r = g.evaluate("['#w2Dock .w2-bar','#w2Dock .w2-add','#w2Dock [data-place=us]'].map(s=>Math.round(document.querySelector(s).getBoundingClientRect().height))"); ok(r[0] <= 56 and r[1] <= 56 and r[2] >= 44, T + "the dock is slim and its tabs are 44", r)
      if "trip" in q:
        for ph in ("La cuenta, por favor.", "Una mesa para dos, por favor.", "Buenos días."):
          g.evaluate("t=>{document.querySelector('#duoRow .b300-head').textContent=t}", ph); g.wait_for_timeout(500)
          r = g.evaluate("(()=>{const h=document.querySelector('#duoRow .b300-head'),r=document.createRange(),o=[];r.selectNodeContents(h);const ys=[...new Set([...r.getClientRects()].filter(x=>x.width>2).map(x=>Math.round(x.top)))];return [h.textContent,ys.length,!!h.querySelector('br'),r.getBoundingClientRect().right<=innerWidth-20,parseFloat(getComputedStyle(h).fontSize)]})()"); ok(r[0] == ph and r[1] == (2 if r[2] else 1) and r[3] and r[4] >= 34, T + "the phrase is one line, or breaks at the comma", r)
        g.evaluate("document.querySelector('.b325-deck').scrollIntoView({block:'start'});scrollBy(0,-90)"); g.wait_for_timeout(700)
        f = g.evaluate(FRONT); g.locator(".b325-tile[data-id='t:h0']").tap(); g.wait_for_timeout(1300); ok(g.evaluate(FRONT) == "t:h0", T + "a tap brings it to the card", f)
        g.evaluate("document.querySelector('.b325-tiles').scrollLeft=220"); g.wait_for_timeout(300); g.locator(".b325-card[data-p='0'] .b325-ring").tap(); g.wait_for_timeout(4500)
        k = g.evaluate("[document.querySelector('.b344-n').textContent,document.querySelector('.b325-tiles').scrollLeft,JSON.parse(localStorage['us-tasks-rewards-v1']).tasks.find(t=>t.id==='h0').status]"); ok(k[2] == "done" and f"{int(d)+1} done" in k[0] and k[1] > 60, T + "a tick counts and the list stays where it was slid", k)
      # 345 (Moody, 30 Dec 09:37: "Did u add new fonts again?"): one look on the list's line, one size in the list
      r = g.evaluate("(()=>{const f=(e)=>{const s=getComputedStyle(e);return s.fontFamily.split(',')[0]+s.fontSize+s.fontWeight+s.color},A=q=>[...new Set([...document.querySelectorAll(q)].map(f))];return [A('.b344-n,.b344-n b,.b325-pill,.b325-pill b').map(x=>x.replace(/rgb.*/,'')),A('.b325-tile b').map(x=>x.replace(/rgb.*/,''))]})()"); ok(len(set(r[0])) == 1 and len(set(r[1])) == 1, T + "one text style on the line and one in the list", r)
      # baselines from the text's own box: a probe dropped into a flex button is centred by it and lies (it did, by 4px)
      r = g.evaluate("""['.b325-bar h2','.b344-n','.b325-pill'].map(q=>{const el=document.querySelector(q),w=document.createTreeWalker(el,4);let n;while((n=w.nextNode())&&!n.data.trim());const R=document.createRange();R.selectNodeContents(n);const b=R.getBoundingClientRect(),c=document.createElement('canvas').getContext('2d'),s=getComputedStyle(n.parentNode);c.font=s.fontWeight+' '+s.fontSize+' '+s.fontFamily;const m=c.measureText('x'),A=m.fontBoundingBoxAscent,D=m.fontBoundingBoxDescent;return Math.round((b.top+(b.height-A-D)/2+A)*10)/10})"""); ok(max(r) - min(r) <= 1.5, T + "they stand on one baseline", r)
      ok(not er, T + "no page errors", er); c.close()
    # his phone, just opened: both rows of the list are above the bar, and the sun's glow stays inside it
    for sc in ("light", "dark"):
      T = f"[{sc} his phone] "; c = b.new_context(viewport={"width": 402, "height": 874}, color_scheme=sc, has_touch=True, is_mobile=True); g = c.new_page()
      g.goto(U + "preview.html?trip=1&photos=1"); g.wait_for_timeout(8000); g.evaluate(FILL); g.goto(U + "index.html"); g.add_style_tag(content="html{--sat:72px!important;--sab:34px!important}"); g.wait_for_timeout(10000)
      r = g.evaluate("[...document.querySelectorAll('.b344-s')].map(e=>Math.round(e.getBoundingClientRect().bottom)).concat(Math.round(document.querySelector('#w2Dock .w2-bar').getBoundingClientRect().top))"); ok(len(r) == 3 and r[1] + 8 <= r[2], T + "both rows of the list clear the bar on opening", r)
      r = g.evaluate("(()=>{const s=getComputedStyle(document.querySelector('.b302-lens')).boxShadow;return s.split(/,(?![^(]*\\))/).filter(x=>!/inset/.test(x)).map(x=>{const n=x.replace(/rgba?\\([^)]*\\)/,'').match(/-?[\\d.]+px/g).map(parseFloat);return Math.max(Math.abs(n[0]),Math.abs(n[1]))+n[2]+n[3]})})()"); ok(all(x <= 5 for x in r), T + "the sun's glow stays inside the bar", r); c.close()
    b.close()
finally: srv.terminate()
print("ALL PASS" if not bad else f"{len(bad)} FAILED"); sys.exit(bool(bad))
