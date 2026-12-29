# Build 342 (Moody, 29 Dec 11:16, day mode on his phone: "Everything looks chunky - it doesn't look sleek or translucent liquid so the visuals are highlighted.
# The buttons and notifications look sloppy"). Run: python3 tools/check342/glass.py [folder with index.html]
# The rule: a part that sits on a photo is glass in BOTH modes. Day is compared with night, part by part, so a part that is glass at night and a solid pill by day fails.
# Also: chip sizes, their middles on one line, words readable (measured from the picture), and messages as one slim line.
import os,sys,io,re
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","check327","check327.py"); __file__=R; exec(open(R).read().split("\ntry:\n")[0])
from PIL import Image
def lin(v): v/=255; return v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4
def lum(c): return .2126*lin(c[0])+.7152*lin(c[1])+.0722*lin(c[2])
def con(a,b): L=[lum(a),lum(b)]; return (max(L)+.05)/(min(L)+.05)
def rgb(s): v=re.findall(r"[\d.]+",s[s.index("("):]) ; v=[float(x) for x in v[:3]]; return tuple(int(x*255) if "srgb" in s else int(x) for x in v)
Q="""(()=>{const al=s=>{const m=[...String(s).matchAll(/rgba?\\(([^)]+)\\)/g)].map(x=>x[1].split(',').map(parseFloat));return m.length?Math.max(...m.map(v=>v.length>3?v[3]:1)):0};
 const S={time:'#duoRow.b300-cover .duo-slot:not(.b341-ask):not(.b328-old) > :is(.duo-name,.b300-t)',old:'#duoRow.b300-cover .duo-slot.b328-old:not(.b341-ask) > .duo-name',pill:'#duoRow > .trip-banner',heart:'#duoRow > .duo-heart',door:'.w2-otop > #jDoor',more:'header .h9-more',badge:'#duoRow .lq-badge'};
 const o={full:document.documentElement.classList.contains('b331-full'),on:document.documentElement.classList.contains('b342'),parts:{}};
 for(const k in S){const e=[...document.querySelectorAll(S[k])].filter(e=>{const b=e.getBoundingClientRect(),c=getComputedStyle(e);return b.width>1&&c.display!=='none'&&+c.opacity>.05})[0];if(!e)continue;const g=getComputedStyle(e),r=e.getBoundingClientRect();
  o.parts[k]={a:Math.max(al(g.backgroundImage.split('),')[0]+')'),0),top:al(g.backgroundImage),h:Math.round(r.height),cy:Math.round(r.top+r.height/2),box:[r.left,r.top,r.width,r.height],ink:g.color,blur:(g.backdropFilter||'none')!=='none',txt:e.textContent.trim().length>0}}
 return o})()"""
TOAST="(function(){var t=document.getElementById('toast')||document.querySelector('.toast');t.innerHTML=%s;t.classList.add('show');})()"
TQ="""(()=>{const t=document.querySelector('.toast.show'),g=getComputedStyle(t),r=t.getBoundingClientRect(),u=t.querySelector('.undo-btn'),ur=u&&u.getBoundingClientRect(),ua=u&&getComputedStyle(u,'::after');
 const a=(s=>{const m=String(s).match(/[\\d.]+/g)||[];return m.length>3?parseFloat(m[m.length-1]):1})(g.backgroundColor);const d=[...document.querySelectorAll('nav, .dock, .tabbar, [role=tablist]')].map(e=>e.getBoundingClientRect()).filter(b=>b.top>600&&b.height>40&&b.width>150)[0];
 return {h:Math.round(r.height),bottom:Math.round(r.bottom),a,blur:(g.backdropFilter||'none')!=='none',undo:u?[Math.round(ur.height),ua?ua.inset||ua.top:'']:null,dock:d?Math.round(d.top):null,w:Math.round(r.width)}})()"""
def ink_ok(pg,part,t,name):
    im=Image.open(io.BytesIO(pg.screenshot())).convert("RGB"); x,y,w,h=part["box"]
    px=[im.getpixel((int((x+w-6-i)*2),int((y+h/2)*2))) for i in range(0,3)]; bg=tuple(sum(c[i] for c in px)//len(px) for i in range(3)); c=con(rgb(part["ink"]),bg)
    ok(c>=4.5,t+f"{name}: its words read on the glass ({c:.1f}, measured from the picture)")
try:
  with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--no-sandbox'])
    for state,now,nm in (("day2am","2026-12-28T17:15:00+00:00","trip morning, day photo in"),("day1","2026-12-28T02:10:00+00:00","trip, both photos in"),("normal","2026-12-28T02:10:00+00:00","an everyday cover")):
      seen={}
      for mode in ("dark","light"):
        cx,pg=open_(b,state,mode,now); step(pg,1500); pg.wait_for_timeout(900); step(pg,900); a=pg.evaluate(Q); t=f"[{nm}, {mode}] "; seen[mode]=a; pg.screenshot(path=OUT+f"/x342-{state}-{mode}.png")
        ok(a["on"] and a["full"],t+"342 is on and both halves show a photo")
        for k,v in a["parts"].items():
          ok(v["top"]<=.36 and v["blur"],t+f"{k} is glass: at most 36% solid, blurred ({v['top']:.2f})")
        PT=a["parts"]
        for k in ("time","old","heart"):
          if k in PT: ok(PT[k]["h"]==28,t+f"{k} is 28 tall ({PT[k]['h']})")
        if "pill" in PT: ok(PT["pill"]["h"]==30,t+f"the trip pill is 30 tall ({PT['pill']['h']})")
        row=[PT[k]["cy"] for k in ("time","old","heart") if k in PT]; ok(max(row)-min(row)<=1,t+f"chips and hearts share one middle line {row}")
        for k in ("time","old","pill"):
          if k in PT and PT[k]["txt"]: ink_ok(pg,PT[k],t,k)
        ok(not pg.errs,t+f"no page errors {pg.errs}"); cx.close()
      dk,lt=seen["dark"]["parts"],seen["light"]["parts"]
      for k in dk:
        if k in lt: ok(abs(dk[k]["top"]-lt[k]["top"])<=.08 and dk[k]["h"]==lt[k]["h"],f"[{nm}] {k}: day matches night (solid {lt[k]['top']:.2f} by day, {dk[k]['top']:.2f} at night; {lt[k]['h']} and {dk[k]['h']} tall)")
      ok(set(dk)==set(lt),f"[{nm}] the same parts by day and at night {sorted(set(dk)^set(lt))}")
    for mode in ("light","dark"):
      # scrolled: the "..." is on the top bar and keeps the bar's look; back at the top it is glass again. Other tab and back.
      cx,pg=open_(b,"day2am",mode,"2026-12-28T17:15:00+00:00"); step(pg,1500); pg.wait_for_timeout(900); step(pg,900); t=f"[scroll, {mode}] "
      pg.evaluate("scrollTo(0,500)"); step(pg,900); ok(not pg.evaluate("document.documentElement.classList.contains('b342-top')"),t+"scrolled: the top-bar button is no longer treated as on the photo")
      pg.evaluate("scrollTo(0,0)"); step(pg,900); pg.wait_for_timeout(500); step(pg,600); a=pg.evaluate(Q); ok(a["parts"].get("more",{}).get("top",1)<=.55,t+f"back at the top it is see-through again ({a['parts'].get('more',{}).get('top')})")
      # messages
      pg.evaluate(TOAST%"'<span>Said.</span><button class=\"undo-btn\">Undo</button>'"); step(pg,500); z=pg.evaluate(TQ); pg.screenshot(path=OUT+f"/x342-toast-{mode}.png")
      ok(z["h"]<=46,t+f"a message with Undo is one slim line ({z['h']} tall; it was 58)"); ok(z["a"]<=.7 and z["blur"],t+f"it is glass ({z['a']:.2f} solid; it was .88)"); ok(z["undo"] and z["undo"][0]==32 and "-6" in str(z["undo"][1]),t+f"Undo is 32 tall with a 44 target {z['undo']}")
      ok(z["dock"] is None or z["bottom"]<=z["dock"]-8,t+f"it sits clear above the dock ({z['bottom']} / {z['dock']})")
      pg.evaluate(TOAST%"'<span>Framed for both of you</span>'"); step(pg,400); z=pg.evaluate(TQ); ok(z["h"]<=40,t+f"a plain message is {z['h']} tall")
      ok(not pg.errs,t+f"no page errors {pg.errs}")
      # off switch
      pg.evaluate("localStorage.setItem('us-b342-off','1')"); pg.reload(); pg.clock.run_for(7000); pg.wait_for_timeout(700); step(pg,1200); o=pg.evaluate(Q)
      hs=[v["h"] for k,v in o["parts"].items() if k in ("time","old","heart")]; ok(not o["on"] and hs and all(h==32 for h in hs),t+f"off switch brings 341's chips back {hs}"); cx.close()
    b.close()
finally: srv.terminate()
print("\n".join(notes+fails)); print("ALL PASS" if not fails else f"{len(fails)} FAILED"); sys.exit(bool(fails))
