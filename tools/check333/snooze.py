# Build 333 (Moody, 23 Dec 21:06: "I snoozed front license plate 5x and clicked next week and it's still there"). Run: python3 tools/check333/snooze.py [folder]
# Together on a trip, Us view, a shared task swiped left > Next week: gone from Today at once, still gone after a reload and another tab, back on its day. Then Undo, and every other choice.
import os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","check327","check327.py"); __file__=R; exec(open(R).read().split("\ntry:\n")[0])
NIGHT="2026-12-24T03:05:00+00:00"
SET="""([d,extra])=>{localStorage.setItem('us-w2-view-v1','us');const k='us-tasks-rewards-v1',s=JSON.parse(localStorage[k]),T=(id,t,o)=>Object.assign({id,title:t,assignedTo:'both',difficulty:'medium',status:'open',createdMonth:'2026-12',completedBy:null,completedAt:null,repeat:'none',listId:'list-todo',addedBy:'p1',createdAt:Date.now()-8e8,mtime:Date.now()-7e8},o||{});
 s.tasks=s.tasks.filter(t=>t.trip||t.tripStart).concat([T('plate','Front license plate',{dueDate:d}),T('apple','Apple Store',{dueDate:'2026-12-29'}),T('ret','Return the parcel',{dueDate:'2026-12-30'})],extra?[T('shelf','Hang the shelf')]:[]);localStorage[k]=JSON.stringify(s);localStorage.removeItem('us-snz-v1')}"""
SEE="(()=>{const c=document.querySelector('.b325-card[data-p=\"0\"]');return {card:c?c.innerText.replace(/\\s+/g,' '):'',deck:[...document.querySelectorAll('.b325-card[data-p]')].map(e=>e.innerText.replace(/\\s+/g,' ')),list:[...document.querySelectorAll('.b325-tile b')].map(e=>e.textContent),task:JSON.parse(localStorage['us-tasks-rewards-v1']).tasks.find(t=>t.id==='plate').dueDate}})()"
def on(v): return any("license" in x for x in v["deck"]+v["list"])
def go(pg): pg.goto(f"http://127.0.0.1:{PORT}/index.html"); pg.clock.run_for(7000); pg.wait_for_timeout(700)
def swipe(pg):
    pg.evaluate("scrollTo(0,250)"); step(pg,500); b=pg.query_selector('.b325-card[data-p="0"]').bounding_box(); y=b["y"]+40; c=pg.context.new_cdp_session(pg); X=b["x"]+300
    c.send("Input.dispatchTouchEvent",{"type":"touchStart","touchPoints":[{"x":X,"y":y}]})
    for i in range(1,9): c.send("Input.dispatchTouchEvent",{"type":"touchMove","touchPoints":[{"x":X-i*28,"y":y}]}); pg.wait_for_timeout(16)
    c.send("Input.dispatchTouchEvent",{"type":"touchEnd","touchPoints":[]}); step(pg,700)
def pin(pg): pg.evaluate("(()=>{const t=[...document.querySelectorAll('.b325-tile[data-id]')].find(e=>/license/.test(e.textContent));if(t)t.click()})()"); step(pg,700)
try:
  with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--no-sandbox'])
    for mode in ("light","dark"):
      for extra in ((0,1) if mode=="dark" else (0,)):
        cx,pg=open_(b,"day2",mode,NIGHT); pg.evaluate(SET,["2026-12-23",extra]); go(pg); t=f"[{mode}{', an undated task too' if extra else ''}] "; v=pg.evaluate(SEE); ok(on(v),t+f"it is on Today first {v['card']}")
        if "license" not in v["card"]: pin(pg)
        swipe(pg); q=pg.query_selector('.b325-card [data-w="next"]'); ok(bool(q),t+"a real left swipe asks when"); q and q.tap(); step(pg,1500); pg.wait_for_timeout(500); step(pg,900)
        v=pg.evaluate(SEE); ok(v["task"]=="2026-12-28" and not on(v),t+f"Next week: gone from the card and the list {v}"); pg.screenshot(path=OUT+f"/x333-{mode}-{extra}.png")
        ok("Monday" in pg.evaluate("document.getElementById('toast').textContent"),t+"it says when it's back")
        go(pg); pg.evaluate("document.getElementById('tab-tasks').click()"); step(pg,1500); has=pg.evaluate("/Front license plate/.test(document.getElementById('view-tasks').innerText)"); pg.evaluate("document.getElementById('tab-today').click()"); step(pg,1800); pg.wait_for_timeout(500); v=pg.evaluate(SEE); ok(not on(v),t+f"still gone after a reload and another tab {v['deck'][:1]} {v['list']}"); ok(has,t+"and still in Tasks"); ok(not pg.errs,t+f"no page errors {pg.errs}")
        st=pg.evaluate("localStorage['us-tasks-rewards-v1']"); cx.close()
        if not extra:
          cx,pg=open_(b,"normal",mode,"2026-12-28T17:00:00+00:00"); pg.evaluate("x=>{localStorage['us-tasks-rewards-v1']=x;localStorage.setItem('us-w2-view-v1','us')}",st); go(pg); v=pg.evaluate(SEE); ok(on(v),t+f"back on Monday {v['card']}"); cx.close()
    cx,pg=open_(b,"day2","dark",NIGHT); pg.evaluate(SET,["2026-12-23",0]); go(pg)
    if "license" not in pg.evaluate(SEE)["card"]: pin(pg)
    swipe(pg); q=pg.query_selector('.b325-card [data-w="next"]'); q and q.tap(); step(pg,900); pg.wait_for_timeout(300); u=pg.query_selector('.toast .undo-btn'); u and u.evaluate("e=>e.click()"); step(pg,1200); v=pg.evaluate(SEE); ok(on(v) and v["task"]=="2026-12-23","Undo brings it back today")
    for k in ("tomorrow","trip"):
      if "license" not in pg.evaluate(SEE)["card"]: pin(pg)
      swipe(pg); q=pg.query_selector(f'.b325-card [data-w="{k}"]'); q and q.tap(); step(pg,1500); v=pg.evaluate(SEE); ok(bool(q) and not on(v),f"{k}: gone ({v['task']})"); pg.evaluate("document.querySelector('.toast.show .undo-btn')&&document.querySelector('.toast.show .undo-btn').click()"); step(pg,1200)
    cx.close()
    # snoozed on the older build, before the mark existed
    cx,pg=open_(b,"day2","dark",NIGHT); pg.evaluate(SET,["2026-12-28",0]); pg.evaluate("()=>{const k='us-tasks-rewards-v1',s=JSON.parse(localStorage[k]);s.tasks.find(t=>t.id==='plate').mtime=Date.now()-6e5;localStorage[k]=JSON.stringify(s)}"); go(pg); v=pg.evaluate(SEE); ok(not on(v),f"already snoozed before the update: gone too {v['deck'][:1]} {v['list']}"); ok("Apple Store" in v["list"],"what is really coming up still shows"); cx.close(); b.close()
except Exception as e: fails.append("FAIL stopped: "+str(e)[:200])
finally: srv.terminate()
print("\n".join(notes+fails)); print("ALL PASS" if not fails else f"{len(fails)} FAILED"); sys.exit(bool(fails))
