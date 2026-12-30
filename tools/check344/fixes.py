#!/usr/bin/env python3
"""Build 344: the faults from the 29 Dec review. Day and night, on preview.html's sample couple.
  - on Shopping the two menus don't sit on any card, and are 44px tall
  - the Discipline December invitation can be read (it was dark on dark at night)
  - retired spins never show as a number on Us
  - Tasks opens due first; a sort picked later stays after a reload
Run: python3 tools/check344/fixes.py"""
import subprocess, sys, time, pathlib, re
from playwright.sync_api import sync_playwright
ROOT = pathlib.Path(__file__).resolve().parents[2]; bad = []
def ok(c, m, i=""):
    print("PASS" if c else "FAIL", m, i)
    if not c: bad.append(m)
def lum(c):
    v = [float(x) / 255 for x in re.findall(r"[\d.]+", c)[:3]]; v = [x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4 for x in v]; return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]
srv = subprocess.Popen([sys.executable, "-m", "http.server", "8396"], cwd=ROOT, stdout=-3, stderr=-3); time.sleep(1)
U = "http://localhost:8396/"; TAB = "t=>document.querySelector('#w2Dock [data-place=\"'+t+'\"]').click()"; BTN = "t=>[...document.querySelectorAll('button')].find(e=>e.textContent.trim()==t&&e.checkVisibility()).click()"
try:
  with sync_playwright() as p:
    b = p.chromium.launch()
    for sc in ("dark", "light"):
      c = b.new_context(viewport={"width": 393, "height": 852}, color_scheme=sc, has_touch=True, is_mobile=True); g = c.new_page(); er = []; g.on("pageerror", lambda e: er.append(str(e)[:160]))
      g.goto(U + "preview.html?photos=1"); g.wait_for_timeout(8000)
      sp = g.evaluate("(()=>{localStorage.removeItem('us-b344-sort');const K='us-tasks-rewards-v1',s=JSON.parse(localStorage[K]);s.viewFilter={assignee:'all',sort:'newest'};for(const k in s.points)s.points[k].spinsAvailable=3;localStorage[K]=JSON.stringify(s);return Object.keys(s.points).length})()")
      g.goto(U + "index.html"); g.wait_for_timeout(8000); g.evaluate("document.querySelectorAll('.wn,.b303-tour').forEach(e=>e.remove())")
      n = g.evaluate("(document.querySelector('#w2Dock [data-place=us] .w2-n')||{}).textContent||''"); ok(sp and not n, f"[{sc}] no number on Us from retired spins", n)
      ink = g.evaluate("(()=>{const e=document.getElementById('w252DD');if(!e||!e.classList.contains('offer'))return null;e.classList.add('b298-on-stage');const o=['.d4t','.d4s','.d4e span','.ghost'].map(q=>getComputedStyle(e.querySelector(q)).color);return o})()")
      ok(bool(ink) and all((lum(x) > .4) if sc == "dark" else (lum(x) < .2) for x in ink), f"[{sc}] the December invitation is light on dark, dark on light", ink)
      g.evaluate(TAB, "tasks"); g.wait_for_timeout(2200); ok(g.evaluate("document.querySelector('#sortTasks').value") == "due", f"[{sc}] Tasks opens due first")
      g.evaluate(BTN, "Shopping"); g.wait_for_timeout(1500)
      r = g.evaluate("(()=>{const q=s=>document.querySelector(s).getBoundingClientRect(),o=[];for(const a of ['#filterAssignee','#sortTasks']){const x=q(a);if(x.height<44||x.width<120)o.push(a+' '+x.width+'x'+x.height);if(document.elementFromPoint(x.left+40,x.top+3)!==document.querySelector(a))o.push(a+' covered');for(const s of ['#wgSum','.list-pills button.active','#dpSwitch']){const y=q(s);if(x.top<y.bottom-1&&y.top<x.bottom-1&&x.left<y.right&&y.left<x.right)o.push(a+' on '+s)}}return o})()"); ok(not r, f"[{sc}] Shopping: both menus clear of everything, 44px", r)
      g.evaluate(BTN, "Stuff"); g.wait_for_timeout(700); g.select_option("#sortTasks", "newest"); g.wait_for_timeout(500); g.reload(); g.wait_for_timeout(7000); ok(g.evaluate("document.querySelector('#sortTasks').value") == "newest", f"[{sc}] a sort you pick stays")
      ok(not er, f"[{sc}] no page errors", er); c.close()
    b.close()
finally: srv.terminate()
print("ALL PASS" if not bad else f"{len(bad)} FAILED"); sys.exit(bool(bad))
