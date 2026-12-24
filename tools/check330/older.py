# Build 330: a photo kept the way older photos are kept ("ref:<id>", bytes in IndexedDB) must open in the viewer, from the album and from the cover.
# Run: python3 tools/check330/older.py [folder with index.html]   Uses check327's sample trip and drawn photos.
import os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","check327","check327.py"); __file__=R; exec(open(R).read().split("\ntry:\n")[0])
MOVE="""async()=>{const mix=s=>{let h=2166136261;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,16777619)}h^=h>>>15;h=Math.imul(h,2246822507);h^=h>>>13;h=Math.imul(h,3266489909);h^=h>>>16;return h>>>0};
 const k='us-tasks-rewards-v1',s=JSON.parse(localStorage[k]),m={};for(const d in s.tripPhotos){const u=s.tripPhotos[d].photo;if(!u.startsWith('data:'))continue;const id=mix(u).toString(16)+'-'+u.length.toString(36);m[id]=u;s.tripPhotos[d].photo='ref:'+id}
 await new Promise((ok,no)=>{const r=indexedDB.open('wedo-photos',1);r.onupgradeneeded=()=>r.result.createObjectStore('p');r.onerror=no;r.onsuccess=()=>{const t=r.result.transaction('p','readwrite');for(const i in m)t.objectStore('p').put(m[i],i);t.oncomplete=()=>{r.result.close();ok()}}});return [Object.keys(m).length,JSON.stringify(s)]}"""
SHOWN="(()=>{const i=document.getElementById('photoViewImg');return [i.naturalWidth,i.src.slice(0,22)]})()"
try:
  with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--no-sandbox'])
    for mode in ("light","dark"):
      cx,pg=open_(b,"day2",mode,"2026-12-23T17:31:00+00:00"); n,st=pg.evaluate(MOVE);   # n is 0 when the app has already moved them itself
      pg.add_init_script("if(!sessionStorage.o330){sessionStorage.o330=1;localStorage['us-tasks-rewards-v1']="+json.dumps(st)+"}"); pg.reload(); pg.clock.run_for(7000); pg.wait_for_timeout(900)
      ok(pg.evaluate("Object.values(JSON.parse(localStorage['us-tasks-rewards-v1']).tripPhotos).every(x=>x.photo.startsWith('ref:'))"),f"[{mode}] they are kept as older photos")
      pg.click("#duoRow .trip-banner"); step(pg,800); pg.click("#albumGrid .album-cell >> nth=0"); step(pg,900); v=pg.evaluate(SHOWN); ok(v[0]>100,f"[{mode}] an older photo opens from the album {v}"); pg.screenshot(path=OUT+f"/older-{mode}.png")
      pg.click("#photoViewClose"); step(pg,500); pg.evaluate("document.getElementById('albumBg').classList.remove('show')"); step(pg,400)
      pg.click("#duoRow .trip-pair .duo-slot[data-side='right']",position={"x":90,"y":300}); step(pg,900); v=pg.evaluate(SHOWN); ok(v[0]>100,f"[{mode}] and from the cover {v}"); ok(not pg.errs,f"[{mode}] no page errors {pg.errs}"); cx.close()
    b.close()
finally: srv.terminate()
print("\n".join(notes+fails)); print("ALL PASS" if not fails else f"{len(fails)} FAILED"); sys.exit(bool(fails))
