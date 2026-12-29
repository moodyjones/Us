# Build 338 (Moody, 27 Dec 18:11, on his trip cover and "More for today": "Improve these designs"). Run: python3 tools/check338/more.py [folder with index.html]
# 1. Sunday Reset reads in day and night, has no lime on it before it is done, and its button fits its word
# 2. the old "No photo from Day N yet" card is not drawn on a trip day   3. a sending photo is a thin line, not a second label
# 4. no gap between the two trip photos   5. on the photo card the one that is in is smaller than the one to post
# Sample trip and drawn photos from check327; everything outside is blocked.
import os; os.environ["B341OFF"]="1"   # Build 341: on a trip the cover asks for the photo; 338 checks the photo card's two parts, which still shows on a first morning and as the last step. The cover is checked by tools/check341/cover.py
import os,sys,io
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","check327","check327.py"); __file__=R; exec(open(R).read().split("\ntry:\n")[0])
from PIL import Image
SUN="2026-12-28T00:10:00+00:00"   # Sunday, 18:10 in Mexico: Sunday Reset is offered and the old photo nudge would show
def lin(v): v/=255; return v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4
def con(a,b): L=[.2126*lin(c[0])+.7152*lin(c[1])+.0722*lin(c[2]) for c in (a,b)]; return (max(L)+.05)/(min(L)+.05)
def rgb(s):
    v=s[s.index("(")+1:s.index(")")].replace(","," ").replace("/"," ").split(); f=v[0]=="srgb"; v=[float(x) for x in (v[1:] if f else v)]
    return tuple(int(x*255) if f else int(x) for x in v[:3])
CARD="""(()=>{const c=document.querySelector('#w2Reset'),q=s=>c.querySelector(s),g=(e,p)=>getComputedStyle(e,p||null),b=q('.w2r-go'),r=b.getBoundingClientRect(),h=q('h2').getBoundingClientRect(),cr=c.getBoundingClientRect();
 return {ink:g(q('h2')).color,sub:g(q('.w2r-sub')).color,eye:g(q('.w2r-eye')).color,face:g(q('h2')).fontFamily,ring:g(c,'::after').backgroundImage+' '+g(c,'::after').backgroundColor,btn:g(b).backgroundColor+' '+g(b).backgroundImage,bw:r.width,bh:r.height,cw:cr.width,at:[Math.round(h.left-14),Math.round(h.top+h.height/2)],
  nudge:(()=>{const n=document.getElementById('nudgeCard');return !!n&&/No photo from Day/.test(n.textContent)})(),h2s:[...document.querySelectorAll('#w2StackCards > .card h2')].map(e=>getComputedStyle(e).fontFamily.split(',')[0].replace(/"/g,''))}})()"""
try:
  with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--no-sandbox'])
    for mode in ("light","dark"):
      cx,pg=open_(b,"day2",mode,SUN); t=f"[Sunday 6 pm, trip day 2, no photo yet, {mode}] "; step(pg,1500)
      g=pg.evaluate("(()=>{const p=document.querySelector('#duoRow .trip-pair'),s=[...p.children].map(e=>e.getBoundingClientRect());return Math.round((s[1].left-s[0].right)*10)/10})()"); ok(g<=0.5,t+f"no gap between the two photos ({g}px)")
      pg.evaluate("document.querySelector('#b325 [data-a=\"more\"]').click()"); step(pg,1500)
      pg.evaluate("scrollTo(0,document.querySelector('#w2Reset').getBoundingClientRect().top+scrollY-130)"); step(pg,700); pg.wait_for_timeout(300)
      c=pg.evaluate(CARD); im=Image.open(io.BytesIO(pg.screenshot())).convert("RGB"); bg=im.getpixel((c["at"][0]*2,c["at"][1]*2)); pg.screenshot(path=OUT+f"/x338-more-{mode}.png")
      ok(con(rgb(c["ink"]),bg)>=4.5,t+f"Sunday Reset's heading reads on its card ({con(rgb(c['ink']),bg):.1f})"); ok(con(rgb(c["sub"]),bg)>=4.5,t+f"and its line ({con(rgb(c['sub']),bg):.1f})")
      ok("126, 211, 33" not in c["eye"]+c["btn"]+c["ring"] and "conic" in c["ring"],t+f"no lime before it is done; the ring is the two colours ({c['eye']})")
      ok("Instrument Serif" in c["face"] and all(x=="Instrument Serif" for x in c["h2s"]),t+f"every heading in the pile is the serif {sorted(set(c['h2s']))}")
      ok(c["bh"]>=44 and c["bw"]<c["cw"]*.6,t+f"Start fits its word ({c['bw']:.0f} of {c['cw']:.0f}px, {c['bh']:.0f} tall)"); ok(not c["nudge"],t+"the old 'No photo from Day N yet' card is not drawn")
      ok(not pg.errs,t+f"no page errors {pg.errs}"); cx.close()
      cx,pg=open_(b,"day2am",mode,SUN); t=f"[day photo in and still sending, {mode}] "; step(pg,1200)
      pg.evaluate("window.__b330.status=function(){return {k:'send',pct:99}};window.dispatchEvent(new Event('resize'))"); step(pg,1500); pg.wait_for_timeout(300)
      u=pg.evaluate("[...document.querySelectorAll('#duoRow .b330-up')].map(e=>{const r=e.getBoundingClientRect(),n=e.parentNode.querySelector('.duo-name').getBoundingClientRect();return [e.getAttribute('data-k'),r.height,r.width,Math.round(r.top-n.bottom),e.textContent]})")
      ok(len(u)==1 and u[0][0]=="send" and u[0][1]<=6 and 0<=u[0][3]<=12 and "Sending" in u[0][4],t+f"a thin line right under the time, the words kept for a screen reader {u}"); pg.screenshot(path=OUT+f"/x338-send-{mode}.png")
      pg.evaluate("window.__b330.status=function(){return {k:'wait'}};window.dispatchEvent(new Event('resize'))"); step(pg,1500); pg.wait_for_timeout(300)
      u=pg.evaluate("[...document.querySelectorAll('#duoRow .b330-up')].map(e=>[e.getAttribute('data-k'),e.getBoundingClientRect().height,e.textContent])"); ok(len(u)==1 and u[0][0]=="wait" and u[0][1]>=20,t+f"waiting still says so in words {u}")
      w=pg.evaluate("[...document.querySelectorAll('#b325 .b325-card[data-p=\"0\"] .b331-b')].map(e=>[e.className.includes(' in'),Math.round(e.getBoundingClientRect().width),Math.round(e.getBoundingClientRect().height)])")
      ok(len(w)==2 and w[0][0] and not w[1][0] and w[0][1]<w[1][1]*.7 and min(x[2] for x in w)>=44,t+f"the photo that is in is the smaller one, the one to post is the button {w}"); ok(not pg.errs,t+f"no page errors {pg.errs}"); cx.close()
    b.close()
finally: srv.terminate()
print("\n".join(notes+fails)); print("ALL PASS" if not fails else f"{len(fails)} FAILED"); sys.exit(bool(fails))
