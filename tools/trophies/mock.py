from h import *
JS=r"""()=>{
const FN=__y340ui.trophy.toString();
const S={
glove:"M34 77V65C22 65 13 56 15 46C17 37 27 34 35 39C34 22 45 13 61 13C78 13 88 26 86 43C85 57 79 66 75 77ZM38 46C43 48 46 52 46 58L50 57C50 50 46 44 40 41ZM31 83H78V104H31Z",
sprout:"M46 104V66C30 68 16 58 14 36C32 34 45 42 49 56C51 36 64 22 88 20C88 46 75 60 55 62V104Z",
bowl:"M14 52H60L76 14L82 17L68 52H74L90 20L95 23L82 52H88C88 74 78 88 66 94V104H36V94C24 88 14 74 14 52Z",
sail:"M46 14V74H16C20 50 32 28 46 14ZM54 24C70 36 80 54 82 74H54ZM12 80H88C84 94 76 104 66 104H34C24 104 16 94 12 80Z",
note:"M36 22L80 14V78A15 13 0 1 1 69 65V38L47 42V88A15 13 0 1 1 36 75Z",
tent:"M44 16L50 26L56 16L62 20L56 32L92 104H8L44 32L38 20ZM50 54L32 104H68Z",
balloon:"M50 12C72 12 84 27 84 44C84 60 70 70 62 80H38C30 70 16 60 16 44C16 27 28 12 50 12ZM38 86H62V104H38Z",
vase:"M36 14H64V22L59 32C74 40 82 52 82 66C82 84 72 98 62 104H38C28 98 18 84 18 66C18 52 26 40 41 32L36 22Z",
heart2:"M50 100C34 86 12 70 12 46C12 30 23 20 35 20C42 20 47 24 50 30C53 24 58 20 65 20C77 20 88 30 88 46C88 70 66 86 50 100Z",
star:"M50 12L61 38L89 41L68 60L74 88L62 82V104H38V82L26 88L32 60L11 41L39 38Z"};
/* the app's own recipe with a new outline: draw its gem, swap the path */
const gem="M50 14l30 20v36l-30 34l-30-34V34z";
const T=(k,w,z)=>__y340ui.trophy("gem",w,z,1).split(gem).join(S[k]||gem);
const K=window.__pen,ink=(d,w)=>K.ink(d,"currentColor",{w:w||2.9,lo:.8});
const ic=d=>'<svg viewBox="0 0 24 24" width="34" height="34" style="overflow:visible">'+d.map(x=>ink(x,x.length<34?4.6:3)).join("")+"</svg>";
const C=(x,y,r)=>`M${x} ${y-r}C${x+r*1.35} ${y-r} ${x+r*1.35} ${y+r} ${x} ${y+r}S${x-r*1.35} ${y-r} ${x} ${y-r}`;
const I={Today:[C(12,12,4),"M12 2L12 4.6","M12 19.4L12 22","M2 12L4.6 12","M19.4 12L22 12","M5 5L6.8 6.8","M17.2 17.2L19 19","M19 5L17.2 6.8","M6.8 17.2L5 19"],Us:["M12 20C4 14 2.5 10 4 6.8C6 3.5 10.5 4 12 8","M12 20C20 14 21.5 10 20 6.8C18 3.5 13.5 4 12 8"],Saved:["M6 20.5L6 5C6 3.6 6.6 3.2 8 3.2L16 3.2C17.4 3.2 18 3.6 18 5L18 20.5","M18 20.5L12 15.6","M12 15.6L6 20.5"],Photo:["M3 8L7.5 7.6L9 5L15 5L16.5 7.6L21 8C21.4 12 21.4 16 21 19C15 19.5 9 19.5 3 19C2.6 16 2.6 12 3 8",C(12,13,3)],Trip:["M12 21.5C7 15.5 5 12.5 5 9.5C5 1 19 1 19 9.5C19 12.5 17 15.5 12 21.5",C(12,9.4,2)],Song:["M9 18L9 5L19 3.5L19 16",C(6.6,18,2.3),C(16.6,16,2.3)],Day:["M4 6C9 5.6 15 5.6 20 6L20 20C15 20.4 9 20.4 4 20L4 6","M4 10.5L20 10.5","M8 3L8 7","M16 3L16 7"],Trophy:["M7 4L17 4C17.4 10 16 14 12 14.5C8 14 6.6 10 7 4","M7 6C3 6 3 11 8 11.5","M17 6C21 6 21 11 16 11.5","M12 14.5L12 19.5","M8 20L16 20"],Speech:["M12 2.5C15.6 2.5 15.6 5 15.6 8S15.6 13.5 12 13.5S8.4 11 8.4 8S8.4 2.5 12 2.5","M5.5 10.5C5.5 18.6 18.5 18.6 18.5 10.5","M12 16.8L12 21.5"],Snooze:["M19.5 14.5C13 17 7 11.5 9.6 4.4C3 6.5 2 14 6.5 18C11 21.6 17.5 20 19.5 14.5"]};
const P=[["glove","Muay Thai class or other martial arts","December 14, 2026","Speech by Moody"],["sprout","Month of sobriety","December 8, 2026","Speech by Rae"],["bowl","Omakase at the counter","December 2, 2026","Speech by Moody"]];
const G=[["tent","Outdoors"],["sail","Water"],["balloon","Sky"],["note","Music"],["vase","Made it"],["heart2","Wellness"],["star","Milestone"],["bowl","Food"],["glove","Training"]];
const d=document.createElement("div");d.id="MK";d.innerHTML=`<style>#MK{position:fixed;inset:0;z-index:2147483640;overflow:hidden;background:linear-gradient(color-mix(in srgb,var(--b347-base) 74%,transparent),color-mix(in srgb,var(--b347-base) 80%,transparent)),var(--ph) center/100% 100%,var(--b347-base);color:var(--wg-ink);font:500 13px/1.4 var(--wg-ui);padding:34px 24px;--lilac:#A98BF2;--coral:#F2735A}#MK h1{font:400 34px/1.04 var(--wg-serif);margin:0 0 14px}#MK .r{display:flex;align-items:center;gap:18px;height:142px;position:relative}#MK .r.e{flex-direction:row-reverse;text-align:right}#MK .r b{display:block;font:400 26px/1.1 var(--wg-serif);margin-bottom:5px;text-wrap:balance}#MK .r small{display:block;font:500 13px/1.45 var(--wg-ui);color:var(--wg-ink2)}#MK .g{display:grid;grid-template-columns:repeat(3,1fr);gap:34px 6px;text-align:center;font-weight:650;margin-bottom:38px}#MK .g svg{display:block;margin:0 auto 6px}#MK .i{display:grid;grid-template-columns:repeat(5,1fr);gap:24px 6px;text-align:center;font-weight:650}#MK .i svg{display:block;margin:0 auto 8px}#MK .ln{position:absolute;left:0;top:0;overflow:visible;z-index:-1}#MK .pg{position:absolute;left:0;top:0;width:100%;height:100%;box-sizing:border-box;padding:34px 24px}#MK .pg[hidden]{display:none}#MK .hi{fill:none!important;stroke:#fff;stroke-width:1;opacity:.5}#MK .i .hi{display:none}</style><div class="pg a"><h1>Trophy case</h1><div style="position:relative;z-index:0">${P.map((p,i)=>`<div class="r${i%2?" e":""}" style="height:170px">${T(p[0],"both",104)}<span><b>${p[1]}</b><small>${p[2]}<br>${p[3]}</small></span></div>`).join("")}<svg class="ln" width="345" height="510">${K.ink("M56 120C56 190 290 150 290 210","#7ED321",{w:7})+K.ink("M290 296C290 360 56 320 56 380","#7ED321",{w:7})}</svg></div></div><div class="pg b"><h1>One trophy for each kind</h1><div class="g">${G.map(g=>`<div>${T(g[0],"both",76)}${g[1]}</div>`).join("")}</div></div>`;
document.body.appendChild(d);window.MV=n=>{d.querySelector(".a").hidden=!!n;d.querySelector(".b").hidden=!n}}"""
with S() as s:
  for m in("light","dark"):
    g=s.phone({"old":1},m); g.evaluate(JS); g.wait_for_timeout(1500)
    for n in(0,1): g.evaluate(f"MV({n})"); g.wait_for_timeout(300); g.screenshot(path=f"mk-{m}-{n}.png")
    print(g.errs)
from PIL import Image
o=Image.new("RGB",(786*4+60,1180),"#F7F1E8"); [o.paste(Image.open(f"mk-{m}-{n}.png").convert("RGB"),(k*806,0)) for k,(m,n) in enumerate([("light",0),("light",1),("dark",0),("dark",1)])]; o.save("WeDO trophies mock.jpg",quality=88)
