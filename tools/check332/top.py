#!/usr/bin/env python3
"""THE TOP EDGE (Build 332). Moody, 23 Dec 2026: "the photos don't bleed till the edge", after the strip under the clock came back
from his phone for the fifth time (313, 317, 321, 329). The page now draws under the clock itself.

Fails if, with an iPhone's clock and home-bar insets imitated (top 62, bottom 34), day or night:
  - on Today a posted photo does not reach the very top of the screen, or is veiled there
  - any other tab, or the opening screen, shows a band of a different colour under the clock
  - anything else sits somewhere other than where it sits with no insets, moved down by the clock's height
    (Today in three states and the other tabs, at the top and scrolled)
  - the logo's ink does not follow what is behind each half in day mode
  - the old strip code (b321, the 317 root colour) is back, or the viewport line lost viewport-fit=cover
What it cannot see: the real status bar. Only a phone, from the Home Screen icon, shows that.
Run: python3 tools/check332/top.py   (sample data, drawn photos, every outside address blocked; about 6 minutes)"""
import asyncio, datetime, io, json, os, pathlib, subprocess, sys, time
from PIL import Image
from playwright.async_api import async_playwright
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]
W, H, TOP, BOT, PORT = 402, 874, 62, 34, 8397
DOWN = TOP + 10   # Build 337: things start 10px below the clock, clear of iPhone's own blur there
OUT = pathlib.Path(os.environ.get("OUT", "/tmp/check332")); OUT.mkdir(parents=True, exist_ok=True)
subprocess.run([sys.executable, str(HERE / "photos.py"), str(OUT)], check=True)
P = json.loads((OUT / "photos.json").read_text()); SEED = (HERE / "seed.js").read_text(); RECTS = (HERE / "rects.js").read_text()
bad = []
def ck(ok, what, info=""):
    print("PASS" if ok else "FAIL", what, "" if ok else str(info)[:400]); sys.stdout.flush()
    if not ok: bad.append(what)
def tab(t): return "document.querySelector('#w2Dock [data-place=\"%s\"]').click()" % t
async def step(pg, ms=1200): await pg.clock.run_for(ms); await pg.wait_for_timeout(250)
async def boot(b, state, mode, phone, settle=9000):
    c = await b.new_context(viewport={"width": W, "height": H if phone else H - DOWN - BOT}, device_scale_factor=1, is_mobile=True, has_touch=True, timezone_id="America/Mexico_City", color_scheme=mode)
    await c.route("**/*", lambda r: r.continue_() if "127.0.0.1" in r.request.url else r.abort())
    pg = await c.new_page(); pg.errs = []; pg.on("pageerror", lambda e: pg.errs.append(str(e)[:200]))
    cdp = await c.new_cdp_session(pg)
    await cdp.send("Emulation.setEmulatedMedia", {"features": [{"name": "display-mode", "value": "standalone"}, {"name": "hover", "value": "none"}, {"name": "prefers-color-scheme", "value": mode}]})
    if phone: await cdp.send("Emulation.setSafeAreaInsetsOverride", {"insets": {"top": TOP, "bottom": BOT, "left": 0, "right": 0}})
    await pg.clock.install(time=datetime.datetime.fromisoformat("2026-12-24T00:06:00+00:00"))
    await pg.add_init_script("addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.textContent='#b310Card,.b310-card{display:none!important}';document.head.appendChild(s)})")
    u = f"http://127.0.0.1:{PORT}/index.html"
    await pg.goto(u); await pg.clock.run_for(2500); await pg.wait_for_timeout(400)
    await pg.evaluate("([P,STATE,mode])=>{" + SEED + "}", [P, state, mode])
    await pg.add_init_script("try{localStorage.setItem('us-o5-v1','done')}catch(e){}")   # as in check327
    if not settle: await pg.evaluate("sessionStorage.removeItem('us-splash-v1')")
    await pg.goto(u)
    if settle: await pg.clock.run_for(settle); await pg.wait_for_timeout(600); await pg.evaluate("document.querySelectorAll('.wn,.b303-tour').forEach(e=>e.remove())")
    pg.ctx = c; return pg
def px(im, x, y): return im.getpixel((min(im.width - 1, x), min(im.height - 1, y)))[:3]
def far(a, b): return max(abs(a[i] - b[i]) for i in range(3))
def moved(a, b):
    """parts that are not where they were, moved down by the clock. Backgrounds may grow into the strip or the home bar's zone."""
    A = {r[0]: r for r in a}; B = {r[0]: r for r in b}; out = []
    for k, ra in A.items():
        if ra[2] + ra[4] < 0 or ra[2] > H - DOWN - BOT: continue
        rb = B.get(k)
        if not rb: out.append(("gone", k[:70])); continue
        dy, dx, dw, dh = rb[2] - (ra[2] + DOWN), rb[1] - ra[1], rb[3] - ra[3], rb[4] - ra[4]
        if max(abs(dy), abs(dx), abs(dw), abs(dh)) <= 1: continue
        if ("hb>" in k or "hb-in>" in k) and dy == TOP - DOWN and max(abs(dx), abs(dw), abs(dh)) <= 1: continue   # the scrolled top bar has its own 24px below the clock already
        if any(x in k for x in ("w2Dock", "w2-bar>", "w2-add")) and dy == min(16, BOT) and max(abs(dx), abs(dw), abs(dh)) <= 1: continue   # 344: the dock sits 16px into the home bar's strip, clear of the bar itself
        grows = dh >= 0 and abs(dx) <= 1 and abs(dw) <= 2
        if "n9pop" in k or "w2-di>" in k: continue                                          # the dock icon's pop, mid-animation
        if ra[5] == "fixed" and dh >= 0 and abs(dx) <= 24 and abs(dw) <= 40 and (rb[2] <= 0 or abs(dy) <= 1): continue   # grounds, the drifting glow, scrims, the top bar's box
        if ("duo-slot" in k or "duo-frame>img" in k) and grows and rb[2] <= 0 and abs((rb[2] + rb[4]) - (ra[2] + ra[4] + DOWN)) <= 3: continue   # the cover: up to the top, same foot
        out.append((f"dy{dy:+} dx{dx:+} dw{dw:+} dh{dh:+}", k[:70]))
    return out
async def main():
    src = (ROOT / "index.html").read_text(encoding="utf-8")
    ck("viewport-fit=cover" in src.split("</head>")[0], "the viewport line has viewport-fit=cover")
    ck("b321-top" not in src and "b321Bar" not in src and 'html.b300[data-view="today"]{ background:#0D0806' not in src, "the old strip code is gone")
    ck(src.count('<style id="top-edge">') == 1 and src.count('<script id="top-edge-js">') == 1, "one top-edge block")
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ.get("CHROME") or None, args=["--no-sandbox"])
        for mode in ("light", "dark"):
            cream = (252, 240, 216)
            # ---- Today, three states
            # day2half: both halves posted (Build 331's full cover: its own shade, light logo). half: one posted, one empty. empty: none.
            for state, want in (("day2half", "full"), ("half", "dl"), ("empty", None)):
                flat = await boot(b, state, mode, False); ra = await flat.evaluate(RECTS)
                ph = await boot(b, state, mode, True); rb = await ph.evaluate(RECTS)
                m = moved(ra, rb); ck(not m and not ph.errs and not flat.errs, f"{mode} Today {state}: everything where it was, below the clock", m[:6] + ph.errs)
                im = Image.open(io.BytesIO(await ph.screenshot())).convert("RGB"); im.save(OUT / f"today-{state}-{mode}.png")
                tops = await ph.evaluate("[...document.querySelectorAll('#duoRow .duo-slot')].map(s=>{const i=s.querySelector('.duo-frame img');return i&&i.getClientRects().length?Math.round(i.getBoundingClientRect().top):null})")
                for side, x in (("left", 60), ("right", W - 60)):
                    t = tops[0 if side == "left" else 1] if len(tops) == 2 else None
                    if t is None: continue
                    ck(t <= 0, f"{mode} Today {state}: the {side} photo starts at the top of the screen", t)
                    strip, below = px(im, x, 8), px(im, x, TOP + 150)
                    if mode == "light": ck(far(strip, cream) > 40, f"{mode} Today {state}: no cream over the {side} photo under the clock", strip)
                    ck(far(px(im, x, 3), px(im, x, TOP - 3)) < 70 and far(px(im, x, TOP - 3), px(im, x, TOP + 3)) < 40, f"{mode} Today {state}: no band across the {side} photo at the clock's edge", [px(im, x, 3), px(im, x, TOP - 3), px(im, x, TOP + 3)])
                top = await ph.evaluate("document.documentElement.getAttribute('data-top')")
                if mode == "light":
                    f = await ph.evaluate("[...document.querySelectorAll('header .wm-head .wm-i')].map(e=>getComputedStyle(e).fill)")
                    ink = {"d": "rgb(255, 243, 220)", "l": "rgb(43, 29, 20)"}
                    if want == "full": ck(top is None and len(f) == 3 and all(x == ink["d"] for x in f), f"{mode} Today {state}: full cover keeps 331's light logo", [top, f])
                    else: ck(top == want, f"{mode} Today {state}: logo ink follows the photos ({want})", top)
                    if want and want != "full": ck(len(f) == 3 and "teW" in f[0] and f[1] == ink[want[1]] and f[2] == ink[want[0]], f"{mode} Today {state}: W in both inks, E right, D left", f)
                else: ck(top is None, f"{mode} Today {state}: night logo untouched", top)
                await ph.evaluate("scrollTo(0,40)"); await step(ph, 500)
                ck(not await ph.evaluate("document.documentElement.classList.contains('te-cap')"), f"{mode} Today {state}: no cap over the photo")
                await flat.ctx.close(); await ph.ctx.close()
            # ---- the other tabs, top and scrolled
            flat = await boot(b, "day2half", mode, False); ph = await boot(b, "day2half", mode, True)
            for t in ("tasks", "us", "keep"):
                for pg in (flat, ph): await pg.evaluate(tab(t)); await step(pg, 2400)
                for y in (0, 300):
                    for pg in (flat, ph): await pg.evaluate(f"scrollTo(0,{y})"); await step(pg, 900)
                    m = moved(await flat.evaluate(RECTS), await ph.evaluate(RECTS))
                    if m:   # the top bar fades in over a few frames: look once more before calling it
                        for pg in (flat, ph): await step(pg, 1600)
                        m = moved(await flat.evaluate(RECTS), await ph.evaluate(RECTS))
                    ck(not m, f"{mode} {t} at {y}: everything where it was, below the clock", m[:6])
                    im = Image.open(io.BytesIO(await ph.screenshot())).convert("RGB"); im.save(OUT / f"{t}-{y}-{mode}.png")
                    if y == 0:
                        edge = [far(px(im, x, TOP - 3), px(im, x, TOP + 3)) for x in (6, W // 3, W - 6)] + [far(px(im, x, 2), px(im, x, 8)) for x in (6, W - 6)]
                        ck(max(edge) < 9 and far(px(im, 6, 6), px(im, 6, TOP + 6)) < 30, f"{mode} {t}: no band under the clock", [edge, px(im, 6, 6), px(im, 6, TOP + 6)])
                await ph.evaluate("scrollTo(0,40)"); await step(ph, 500)
                ck(await ph.evaluate("document.documentElement.classList.contains('te-cap') && getComputedStyle(document.getElementById('teCap')).opacity==='1' && document.getElementById('teCap').offsetHeight>=%d" % TOP), f"{mode} {t}: the cap keeps words off the clock after a small scroll")
                await ph.evaluate("scrollTo(0,0)"); await step(ph, 500)
                ck(not await ph.evaluate("document.documentElement.classList.contains('te-cap')"), f"{mode} {t}: no cap at the top of the page")
            ck(not ph.errs and not flat.errs, f"{mode} tabs: no page errors", ph.errs + flat.errs)
            await flat.ctx.close(); await ph.ctx.close()
            # ---- the opening screen
            for turn, name in ((3, "hearts"), (7, "line"), (12, "tiles"), (1, "today"), (2, "glass")):   # turns of Build 350's SEQ
                sp = await boot(b, "day2half", mode, True, settle=0)
                await sp.evaluate("t=>{sessionStorage.removeItem('us-splash-v1');['us-w2-throw-next','us-w2-ach-next'].forEach(k=>localStorage.removeItem(k));localStorage['us-w2-open-v3']=String(t);localStorage['us-w2-big']=new Date().toLocaleDateString('en-CA')}", turn)
                await sp.add_init_script("new MutationObserver((m,o)=>{const e=document.getElementById('splash');if(e&&e.hasAttribute('data-y')){o.disconnect();const f=()=>{e.getAnimations({subtree:true}).forEach(a=>{try{a.pause();a.currentTime=1200}catch(x){}})};f();[60,200,500].forEach(t=>window.__si?__si(f,t):setTimeout(f,t));window.__held=f}}).observe(document,{childList:true,subtree:true,attributes:true})")
                await sp.reload(); await sp.evaluate("window.__held&&__held()"); await sp.wait_for_timeout(500)
                im = Image.open(io.BytesIO(await sp.screenshot())).convert("RGB"); im.save(OUT / f"open-{name}-{mode}.png")
                on = await sp.evaluate("(()=>{const s=document.querySelector('.splash');return !!s&&s.getClientRects().length>0&&+getComputedStyle(s).opacity>.9})()")
                # a strip is a sharp edge at the clock's height right across the screen; the opener's moving ring only crosses it at a point or two
                edge = [far(px(im, x, TOP - 2), px(im, x, TOP + 2)) for x in (6, 70, 134, 201, 268, 332, W - 6)]
                ck(on and sum(1 for e in edge if e > 8) <= 2, f"{mode} opening ({name}): no strip under the clock", [on, edge])
                if name != "glass": await sp.ctx.close()
            await sp.ctx.close()
        await b.close()
srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--bind", "127.0.0.1"], cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
try: asyncio.run(main())
finally: srv.terminate()
print("ALL PASS" if not bad else f"{len(bad)} FAILED"); sys.exit(1 if bad else 0)
