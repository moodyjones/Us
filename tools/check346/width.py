#!/usr/bin/env python3
"""Build 346: nothing is wider than the phone (Moody, 30 Dec 14:35, Keep > Saved: cards ran off the right side, words enlarged).
Fills every list with very long titles, links and unbroken words, opens every tab, sub-tab, the menu, Add and a task's sheet, day and night,
at 360 and 402, and fails if any visible part runs past the screen outside a row that is meant to slide. Also: iPhone may not enlarge text.
Run: python3 tools/check346/width.py   (SRC=<folder> checks another copy, SHOTS=<folder> saves pictures)"""
import os, subprocess, sys, time, pathlib
from playwright.sync_api import sync_playwright
ROOT = pathlib.Path(os.environ.get("SRC") or pathlib.Path(__file__).resolve().parents[2]); SH = os.environ.get("SHOTS"); bad = []
def ok(c, m, i=""):
    print("PASS" if c else "FAIL", m, i if not c else "", flush=True)
    if not c: bad.append(m)
FILL = """()=>{const K='us-tasks-rewards-v1',s=JSON.parse(localStorage[K]),now=Date.now(),iso=n=>new Date(now+n*864e5).toISOString().slice(0,10);
const L='Review the brand direction and send every note back before the call on Monday morning',U='https://www.a-very-long-shop-name-for-furniture.com/p/coffee-table-downstairs-walnut-round-extra-large-abcdefghijklmnopqrstuvwxyz-',W='Donaudampfschifffahrtsgesellschaftskapitaensmuetze';
const lists=['list-todo'].concat((s.lists||[]).map(l=>l.id));[...new Set(lists)].forEach((l,k)=>{[[L,-3],[W+' '+W,0],['Sheets',1],[L+' '+L,null]].forEach((t,i)=>s.tasks.push({id:'w'+k+'-'+i,title:t[0],link:U+k+i,assignedTo:['both','p1','p2','p1'][i],difficulty:'medium',status:i==2?'done':'open',createdMonth:iso(0).slice(0,7),completedBy:i==2?'p1':null,completedAt:i==2?new Date().toISOString():null,repeat:'none',listId:l,addedBy:'p1',createdAt:now,mtime:now,unitPrice:l=='list-buy'?1299:undefined,...(t[1]===null?{}:{dueDate:iso(t[1])})}))});
s.tasks.filter(t=>!/^w/.test(t.id)).forEach((t,i)=>{if(i%2)t.title=t.title+' '+L});
s.saved=[{id:'sv1',url:U+'z',title:L,type:null,by:'p1',at:iso(0),mtime:now},{id:'sv2',url:U+'y',title:W+W,type:'video',by:'p2',at:iso(0),mtime:now}];
s.notes=s.notes||[];[L+' '+L,W+W,U].forEach((x,i)=>s.notes.push({id:'wn'+i,fromId:i%2?'p1':'p2',toId:i%2?'p2':'p1',text:x,date:new Date(now-i*864e5).toISOString()}));
s.rewards=s.rewards||[];[['p1',L],['p2',W]].forEach((x,i)=>s.rewards.push({id:'wr'+i,name:x[1],title:x[1],tier:'common',proposedBy:x[0],createdAt:now}));
s.rewardsWon=s.rewardsWon||[];(s.rewards||[]).slice(-6).forEach((r,i)=>s.rewardsWon.push({...r,id:'cp-p1-'+r.id+'-1-'+i,rewardId:r.id,src:'cp',playerId:i%2?'p2':'p1',wonBy:i%2?'p2':'p1',date:new Date(now-i*864e5).toISOString()}));localStorage[K]=JSON.stringify(s)}"""
WIDE = """()=>{const W=innerWidth,o=[];document.querySelectorAll('body *').forEach(e=>{if(!e.checkVisibility({opacityProperty:true,visibilityProperty:true}))return;if(e.closest('svg')&&e.tagName!='svg')return;const r=e.getBoundingClientRect();if(r.width<2||r.height<2||r.bottom<0)return;if(r.right<=W+1&&r.left>=-1)return;
let p=e,skip=false,hid=false;while(p&&p!==document.documentElement){const c=getComputedStyle(p);if(c.position=='fixed'&&c.pointerEvents=='none')skip=true;if(p!==e){if(/auto|scroll/.test(c.overflowX)&&p.scrollWidth>p.clientWidth+1&&p.getBoundingClientRect().right<=W+1)skip=true;if(/hidden|clip/.test(c.overflowX)&&p!==document.body&&p.tagName!='MAIN'&&p.getBoundingClientRect().right<=W+1&&p.getBoundingClientRect().left>=-1){hid=true}}p=p.parentElement}
if(skip||hid)return;if(e.parentElement&&o.some(x=>x.e.contains(e)))return;const t=e.textContent.trim();if(!t&&e.getAttribute('aria-hidden')=='true')return;o.push({e,s:(e.id?'#'+e.id:'')+'.'+String(e.className.baseVal??e.className).slice(0,40),l:Math.round(r.left),r:Math.round(r.right),t:t.slice(0,24)})});return o.map(({s,l,r,t})=>[s,l,r,t]).slice(0,8)}"""
srv = subprocess.Popen([sys.executable, "-m", "http.server", "8395"], cwd=ROOT, stdout=-3, stderr=-3); time.sleep(1); U = "http://localhost:8395/"
try:
  with sync_playwright() as p:
    b = p.chromium.launch()
    for sc, w in (("light", 402), ("dark", 360)):
      T = f"[{sc} {w}] "; c = b.new_context(viewport={"width": w, "height": 874}, device_scale_factor=2, color_scheme=sc, has_touch=True, is_mobile=True); g = c.new_page(); er = []; g.on("pageerror", lambda e: er.append(str(e)[:160]))
      g.goto(U + "preview.html?photos=1"); g.wait_for_timeout(8000); g.evaluate(FILL); g.goto(U + "index.html"); g.wait_for_timeout(10000); g.evaluate("document.querySelectorAll('.wn,.b303-tour').forEach(e=>e.remove())")
      ok(g.evaluate("(s=>s.webkitTextSizeAdjust||s.textSizeAdjust)(getComputedStyle(document.documentElement))") == "100%", T + "iPhone does not enlarge text by itself")
      def look(n):
        r = g.evaluate(WIDE); ok(not r, T + n + ": nothing runs past the screen", r)
        ok(g.evaluate("innerWidth") == w, T + n + ": the page is not zoomed out", g.evaluate("innerWidth"))
        if SH: g.screenshot(path=f"{SH}/w-{sc}-{n.replace(' ', '')}.png")
      def go(t): g.evaluate("t=>document.querySelector('#w2Dock [data-place=\"'+t+'\"]').click()", t); g.wait_for_timeout(2300)
      def tap(t):
        r = g.evaluate("t=>{const e=[...document.querySelectorAll('button,[role=button],[role=tab],a')].find(e=>e.checkVisibility({opacityProperty:true,visibilityProperty:true})&&(e.textContent.trim()===t||(e.getAttribute('aria-label')||'').startsWith(t)));if(e){e.click();return 1}return 0}", t); g.wait_for_timeout(1700); ok(r, T + "found " + t)
      go("today"); look("Today"); go("tasks"); look("Tasks"); g.evaluate("document.querySelector('#view-tasks .w2-chip .t').click()"); g.wait_for_timeout(1500); look("Task sheet"); g.keyboard.press("Escape"); g.reload(); g.wait_for_timeout(9000); g.evaluate("document.querySelectorAll('.wn,.b303-tour').forEach(e=>e.remove())"); go("tasks"); tap("Day"); look("Day"); tap("Us"); look("Day Us"); tap("Stuff")
      for t in ("Experiences", "Trips", "Shopping", "Stuff"): tap(t); look(t)
      go("us"); look("Us"); tap("Scores"); look("Scores"); go("keep"); look("Notes"); tap("Memories"); look("Memories"); tap("Saved"); look("Saved")
      r = g.evaluate("[...document.querySelectorAll('.w2-sv-row')].map(e=>{const l=e.parentElement.getBoundingClientRect(),q=e.getBoundingClientRect();return q.right<=l.right+1&&q.right<innerWidth-10})"); ok(len(r) > 4 and all(r), T + "every saved link stays inside its card", r)
      for q in g.evaluate("[...document.querySelectorAll('.w2-sv-chips button')].map((e,i)=>i)"): g.evaluate("i=>document.querySelectorAll('.w2-sv-chips button')[i].click()", q); g.wait_for_timeout(300); look(f"Saved filter {q}")
      go("today"); tap("Add a task"); look("Add"); g.keyboard.press("Escape"); g.reload(); g.wait_for_timeout(9000); g.evaluate("document.querySelectorAll('.wn,.b303-tour').forEach(e=>e.remove())"); tap("More"); look("Menu")
      ok(not er, T + "no page errors", er); c.close()
    b.close()
finally: srv.terminate()
print("ALL PASS" if not bad else f"{len(bad)} FAILED"); sys.exit(bool(bad))
