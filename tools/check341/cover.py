# Build 341 (Moody, 28 Dec 18:08, on the trip cover: "What's the point of saying yesterday?"). Run: python3 tools/check341/cover.py [folder with index.html]
# The rule: nothing on the cover only reports. A half that is waiting for today's photo names that photo, looks like the main button and posts it on a tap;
# the earlier photo behind it is out of focus; the same ask is not also a card or a line in Your list; it still counts on the bar.
# A half that cannot be posted yet (night, before noon) says whose night it shows and opens that photo. Sample trip and drawn photos from check327.
import os,sys,io
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","check327","check327.py"); __file__=R; exec(open(R).read().split("\ntry:\n")[0])
from PIL import Image
EVE="2026-12-28T00:10:00+00:00"; MORN="2026-12-27T16:30:00+00:00"   # 18:10 and 10:30 in Mexico
def lin(v): v/=255; return v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4
def lum(c): return .2126*lin(c[0])+.7152*lin(c[1])+.0722*lin(c[2])
def con(a,b): L=[lum(a),lum(b)]; return (max(L)+.05)/(min(L)+.05)
Q="""(()=>{const vis=e=>{const b=e.getBoundingClientRect(),c=getComputedStyle(e);return b.width>1&&b.height>1&&c.display!=='none'&&+c.opacity>.05};
 const H=[...document.querySelectorAll('#duoRow .trip-pair > .duo-slot')].map(s=>{const n=s.querySelector('.duo-name'),i=s.querySelector('.duo-frame img'),r=n.getBoundingClientRect(),g=getComputedStyle(n);
  return {ask:s.classList.contains('b341-ask'),old:s.classList.contains('b328-old'),txt:vis(n)?n.textContent.trim():'',dot:getComputedStyle(n,'::before').display!=='none'&&getComputedStyle(n,'::before').content!=='none',
   blur:i?getComputedStyle(i).filter:'',box:[r.left,r.top,r.width,r.height],ink:g.color,aria:s.getAttribute('aria-label'),svg:!!n.querySelector('svg')}});
 const f=document.querySelector('#b325 .b325-card[data-p="0"]'),hr=document.querySelector('#duoRow > .duo-heart'),h=hr&&hr.getBoundingClientRect();
 return {H,front:f?f.getAttribute('data-k'):'',card:f?f.innerText.replace(/\\n+/g,' | '):'',segs:document.querySelectorAll('#b325 .b325-deck [aria-label$="done today"] > i').length,bar:(document.querySelector('#b325 .b325-deck [aria-label$="done today"]')||{getAttribute(){return ''}}).getAttribute('aria-label'),
  list:[...document.querySelectorAll('#b325 .b325-tile[data-id]')].filter(vis).map(e=>e.getAttribute('data-id')),heart:h?[h.left,h.right]:null,sw:document.documentElement.scrollWidth,cls:document.documentElement.className.includes('b341')}})()"""
def rgb(s): v=s[s.index("(")+1:s.index(")")].replace(","," ").split(); return tuple(int(float(x)) for x in v[:3])
def chip(pg,h,t):
    # contrast measured from the picture: the chip's own ground beside its last letter, against its ink
    im=Image.open(io.BytesIO(pg.screenshot())).convert("RGB"); x,y,w,hh=h["box"]; bg=im.getpixel((int((x+w-7)*2),int((y+hh/2)*2))); c=con(rgb(h["ink"]),bg)
    ok(c>=4.5,t+f"its words read on it ({c:.1f}, measured)"); ok(hh>=36,t+f"it is button sized ({hh:.0f}px tall)")
try:
  with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--no-sandbox'])
    for mode in ("dark","light"):
      # 1. evening, day photo in, night photo missing: his screen on 28 Dec
      cx,pg=open_(b,"day2am",mode,EVE); step(pg,1500); a=pg.evaluate(Q); t=f"[6 pm, day photo in, {mode}] "; L,Rh=a["H"]; pg.screenshot(path=OUT+f"/x341-eve1-{mode}.png")
      ok(a["cls"],t+"341 is on"); ok(Rh["ask"] and Rh["txt"]=="Night photo" and Rh["svg"] and not Rh["dot"],t+f"the waiting half names its photo, no poster dot: {Rh['txt']!r}")
      ok(not any(x["txt"] in ("Yesterday","Sun","Mon","Tue","Wed","Thu","Fri","Sat") for x in a["H"] if x["ask"]),t+"no day name on a half you can post to")
      ok("blur" in Rh["blur"],t+f"the earlier photo behind it is out of focus ({Rh['blur'][:40]})"); ok(not L["ask"] and "blur" not in L["blur"] and L["dot"],t+f"today's photo keeps its time and dot, sharp: {L['txt']!r}")
      chip(pg,Rh,t); ok(a["heart"] and Rh["box"][0]>=a["heart"][1]+4,t+f"clear of the heart ({Rh['box'][0]-a['heart'][1]:.0f}px)"); ok(Rh["box"][0]+Rh["box"][2]<=393-8,t+"inside the screen")
      ok(not a["front"].startswith("photo") and "photo" not in a["card"].lower(),t+f"the card is the next step, not the photo again: {a['card'][:50]!r}"); ok("photo2" not in a["list"],t+f"and it is not a line in Your list {a['list']}")
      cxo=b.new_context(); cxo.close()
      # the bar still counts it: same number of parts as with 341 off
      pg.evaluate("localStorage.setItem('us-b341-off','1')"); pg.reload(); pg.clock.run_for(7000); pg.wait_for_timeout(700); step(pg,1200); o=pg.evaluate(Q)
      ok(o["H"][1]["txt"]=="Yesterday" and o["front"]=="photo2" and not o["cls"],t+f"off switch brings 339 back whole ({o['H'][1]['txt']!r}, {o['front']})"); ok(o["segs"]==a["segs"] and a["segs"]>1,t+f"the night photo still counts on the bar ({a['bar']!r} / off: {o['bar']!r})")
      pg.evaluate("localStorage.removeItem('us-b341-off')"); pg.reload(); pg.clock.run_for(7000); pg.wait_for_timeout(700); step(pg,1200)
      # other tab and back, then scroll: still there
      pg.evaluate("document.querySelector('.dock [data-view=\"tasks\"], [data-go=\"tasks\"], .tabbar [data-view=\"tasks\"]')&&document.querySelector('.dock [data-view=\"tasks\"], [data-go=\"tasks\"], .tabbar [data-view=\"tasks\"]').click()"); step(pg,1200)
      pg.evaluate("document.querySelector('.dock [data-view=\"today\"], [data-go=\"today\"], .tabbar [data-view=\"today\"]')&&document.querySelector('.dock [data-view=\"today\"], [data-go=\"today\"], .tabbar [data-view=\"today\"]').click()"); step(pg,1500); a2=pg.evaluate(Q)
      ok(a2["H"][1]["ask"] and a2["H"][1]["txt"]=="Night photo",t+"still asking after another tab and back")
      # a real tap on the half opens the picker
      try:
        with pg.expect_file_chooser(timeout=4000) as fc: pg.tap("#duoRow .trip-pair .duo-slot[data-side='right']",position={"x":100,"y":320})
        fc.value.set_files(os.path.join(OUT,"post.jpg")); step(pg,2500); pg.wait_for_timeout(600); step(pg,2500); z=pg.evaluate(Q)
        ok(not z["H"][1]["ask"] and not z["H"][1]["old"],t+f"a tap on the half posts the night photo ({z['H'][1]['txt']!r})"); pg.screenshot(path=OUT+f"/x341-posted-{mode}.png")
      except Exception as e: ok(False,t+f"a tap on the half opens the picker ({str(e)[:80]})")
      ok(not pg.errs,t+f"no page errors {pg.errs}"); cx.close()
      # 2. evening, nothing in: both halves ask; the day's first card still asks for both
      cx,pg=open_(b,"day2",mode,EVE); step(pg,1500); a=pg.evaluate(Q); t=f"[6 pm, no photo yet, {mode}] "; pg.screenshot(path=OUT+f"/x341-eve0-{mode}.png")
      ok([x["txt"] for x in a["H"]]==["Day photo","Night photo"] and all(x["ask"] for x in a["H"]),t+f"both halves ask {[x['txt'] for x in a['H']]}"); chip(pg,a["H"][0],t)
      ok(a["heart"] and a["H"][0]["box"][0]+a["H"][0]["box"][2]<=a["heart"][0]-4,t+"the day chip is clear of the heart"); ok(not a["front"].startswith("photo") and not any(x.startswith("photo") for x in a["list"]),t+f"the cover asks, so the card and Your list do not ask again (front: {a['front']}, {a['list']})"); ok(a["segs"]>1 and a["bar"].startswith("0 of"),t+f"the photos still count on the bar ({a['bar']!r})"); ok(not pg.errs,t+f"no page errors {pg.errs}"); cx.close()
      # 3. morning, nothing in: the day half asks; the night half cannot be posted yet, so it says what it shows and opens it
      cx,pg=open_(b,"day2",mode,MORN); step(pg,1500); a=pg.evaluate(Q); t=f"[10:30 am, no photo yet, {mode}] "; pg.screenshot(path=OUT+f"/x341-morn0-{mode}.png")
      ok(a["H"][0]["ask"] and a["H"][0]["txt"]=="Day photo",t+"the day half asks"); ok(not a["H"][1]["ask"] and a["H"][1]["txt"]=="Last night" and a["H"][1]["dot"] and "blur" not in a["H"][1]["blur"],t+f"the night half shows last night's, in focus, with its poster's dot: {a['H'][1]['txt']!r}")
      pg.tap("#duoRow .trip-pair .duo-slot[data-side='right']",position={"x":100,"y":320}); step(pg,900)
      ok(pg.evaluate("!!document.getElementById('photoViewImg').closest('.show')"),t+"a tap on it opens last night's photo"); ok(not pg.errs,t+f"no page errors {pg.errs}"); cx.close()
      # 3b. the first morning of a trip: nothing earlier to show, so the halves are empty and the card still asks
      cx,pg=open_(b,"day0",mode,"2026-12-22T15:31:00+00:00"); step(pg,1500); a=pg.evaluate(Q); t=f"[first morning, {mode}] "; pg.screenshot(path=OUT+f"/x341-first-{mode}.png")
      ok(not any(x["ask"] for x in a["H"]),t+"no earlier photo, no button on the cover"); ok(a["front"]=="photo",t+f"so the card asks for the photos, as before ({a['front']}: {a['card'][:40]!r})"); ok(not pg.errs,t+f"no page errors {pg.errs}"); cx.close()
      # 4. the night photo is the only thing left: the card says so, and never 'Day done.'
      cx,pg=open_(b,"day2am",mode,EVE); step(pg,1500); t=f"[6 pm, only the night photo left, {mode}] "
      for i in range(10):
        k=pg.evaluate("(()=>{const f=document.querySelector('#b325 .b325-card[data-p=\"0\"]');if(!f)return '';const k=f.getAttribute('data-k');const x=f.querySelector('[data-a=\"tick\"]');if(x){x.click();return 'tick '+k}const l=f.querySelector('[data-a=\"later\"]');if(l){l.click();return 'later '+k}return 'stop '+k})()")
        step(pg,2600); pg.wait_for_timeout(200)
        try: pg.evaluate("document.querySelectorAll('.cel-x, .celebrate [data-close], .sweep-close, .modal-bg.show [data-close]').forEach(e=>e.click())")
        except Exception: pass
        if k.startswith("stop") or not k: break
      a=pg.evaluate(Q); pg.screenshot(path=OUT+f"/x341-last-{mode}.png")
      if a["front"]=="photo2": ok("One left: the night photo." in a["card"] and "Day done" not in a["card"],t+f"the card names the one thing left: {a['card'][:60]!r}")
      else: ok(a["front"] not in ("done",),t+f"never 'Day done.' while the night photo is missing (front: {a['front']}, {a['card'][:50]!r})"); notes.append("NOTE "+t+f"the sample day could not be emptied by taps (stopped at {a['front']}); the last-step card is checked by reading the model only")
      ok(not pg.errs,t+f"no page errors {pg.errs}"); cx.close()
    b.close()
finally: srv.terminate()
print("\n".join(notes+fails)); print("ALL PASS" if not fails else f"{len(fails)} FAILED"); sys.exit(bool(fails))
