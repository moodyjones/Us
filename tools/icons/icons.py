# The WeDO icon set. Every icon is a centre line on a 24 grid, run through one broad nib held at the logo's angle. python3 tools/icons/icons.py writes set.json (filled shapes on a 256 grid) and sheet.html
import json,math,os,re
from shapely.geometry import LineString,Polygon,MultiPolygon
from shapely.affinity import affine_transform
from shapely.ops import unary_union
from svgpathtools import parse_path
HERE=os.path.dirname(os.path.abspath(__file__)); WIDE,THIN,ANG=2.5,1.55,math.radians(-41)
def C(x,y,r): return f"M{x-r} {y}A{r} {r} 0 1 1 {x+r} {y}A{r} {r} 0 1 1 {x-r} {y}Z"
def D(x,y,r=1.35): return "@"+C(x,y,r)     # a dot: filled, no nib
HEART="M12 20.2C12 20.2 3.5 15.4 3.5 9.5C3.5 6.5 5.7 4.6 8 4.6C9.9 4.6 11.4 5.8 12 7.5C12.6 5.8 14.1 4.6 16 4.6C18.3 4.6 20.5 6.5 20.5 9.5C20.5 15.4 12 20.2 12 20.2Z"
RAYS=["M12 2.5V4.3","M12 19.7V21.5","M2.5 12H4.3","M19.7 12H21.5","M5.3 5.3L6.5 6.5","M17.5 17.5L18.7 18.7","M5.3 18.7L6.5 17.5","M17.5 6.5L18.7 5.3"]
MARK="M6 3.8H18V20.2L12 15.8L6 20.2Z"
I={
"circle":[C(12,12,8.6)],
"gift":["M5 11.4V19.8H19V11.4","M3.4 7.8H20.6V11.4H3.4Z","M12 7.8V19.6","M12 7.6C8.6 7.6 6.4 6.6 7 4.6C7.7 2.7 10.9 3.6 12 7.6C13.1 3.6 16.3 2.7 17 4.6C17.6 6.6 15.4 7.6 12 7.6"],
"trophy":["M7.4 4H16.6V9.4C16.6 12.6 14.7 14.6 12 14.6C9.3 14.6 7.4 12.6 7.4 9.4Z","M7.2 6H4C4 9 5.2 10.8 7.8 11.2","M16.8 6H20C20 9 18.8 10.8 16.2 11.2","M12 14.6V20","M8 20.2H16"],
"mail":["M3.4 5.8H20.6V18.4H3.4Z","M3.8 6.4L12 13.2L20.2 6.4"],
"images":["M7.4 4H20.4V15.6","M3.6 7.8H16.6V20.2H3.6Z","M4 17.8L8 13.4L10.8 16.4L12.8 14.6L16.2 18"],
"calendar":["M4 5.8H20V20H4Z","M4.2 10.2H19.8","M8.2 3.4V7.4","M15.8 3.4V7.4"],
"plane":["M20.6 3.4C19.4 2.6 17.8 3.2 16.8 4.2L13.6 7.4L5 5.2L3.4 6.8L10.4 10.6L7 14L4.4 13.6L3 15L7.2 16.8L9 21L10.4 19.6L10 17L13.4 13.6L17.2 20.6L18.8 19L16.6 10.4L19.8 7.2C20.8 6.2 21.4 4.6 20.6 3.4Z"],
"ticket":["M3.4 6.8H20.6V10C18.5 10.3 18.5 13.7 20.6 14V17.2H3.4V14C5.5 13.7 5.5 10.3 3.4 10Z","M13.6 9.6V14.4"],
"cart":["M2.8 4.4H5.4L7.8 15.4H17.8L20.4 7.8H6.2",D(8.9,19.5,1.5),D(16.9,19.5,1.5)],
"list":["M9.2 6H20.4","M9.2 12H20.4","M9.2 18H17",D(4.6,6),D(4.6,12),D(4.6,18)],
"flame":["M12 21C8 21 5.4 18.3 5.4 14.8C5.4 11.4 7.5 10 8.6 7.2C9.7 8 10.2 9.2 10.4 10.4C12 8.6 12.5 6 11.8 3.2C15.7 5.2 18.6 9.4 18.6 14.6C18.6 18.4 15.9 21 12 21Z"],
"bulb":["M9 17C9 14.8 6 13.4 6 9.3C6 5.8 8.7 3.2 12 3.2C15.3 3.2 18 5.8 18 9.3C18 13.4 15 14.8 15 17Z","M9.8 20.6H14.2"],
"camera":["M3.2 7.8H7.2L9 5H15L16.8 7.8H20.8V19H3.2Z",C(12,13.1,3.3)],
"heart":[HEART],"heart-on":["#"+HEART],
"spark":["M12 3C12.8 8.6 15.4 11.2 21 12C15.4 12.8 12.8 15.4 12 21C11.2 15.4 8.6 12.8 3 12C8.6 11.2 11.2 8.6 12 3Z"],
"clock":[C(12,12,8.6),"M12 7V12.3L15.4 14.2"],
"bolt":["M13.4 3L5.2 13.6H11.2L10.4 21L18.8 10.2H12.6Z"],
"warn":["M12 3.8L21 19.6H3Z","M12 9.8V13.4",D(12,16.5,1.3)],
"x":["M5.8 5.8L18.2 18.2","M18.2 5.8L5.8 18.2"],
"lock":["M5.2 10.8H18.8V20.2H5.2Z","M8 10.8V7.6C8 5 9.7 3.4 12 3.4C14.3 3.4 16 5 16 7.6V10.8",D(12,15.5,1.5)],
"key":[C(7.9,15.9,4.4),"M11.2 12.6L19.8 4","M16 7.8L18.8 10.6"],
"link":["M9.6 14.4L14.4 9.6","M11.2 7L13.6 4.7C15.4 3 17.9 3.1 19.4 4.6C20.9 6.1 21 8.6 19.3 10.4L17 12.8","M12.8 17L10.4 19.3C8.6 21 6.1 20.9 4.6 19.4C3.1 17.9 3 15.4 4.7 13.6L7 11.2"],
"phone":["M6.8 3H17.2V21H6.8Z","M10.8 17.8H13.2"],
"save":["M12 3.4V14.4","M7.4 10.2L12 14.8L16.6 10.2","M4 16.8V20.4H20V16.8"],
"box":["M4 7.8L12 3.4L20 7.8V16.4L12 20.8L4 16.4Z","M4.4 8L12 12.2L19.6 8","M12 12.4V20.4"],
"pulse":["M2.8 12.6H7L9.6 5.2L14.2 19L16.8 12.6H21.2"],
"steps":["M7.8 3.6C10 3.6 11 6 10.6 8.8L10 11.8H6.2L5.2 8.8C4.5 5.8 5.6 3.6 7.8 3.6Z","M6.6 14.8H9.8","M16.2 7.6C18.4 7.6 19.5 9.8 18.8 12.8L17.8 15.8H14L13.4 12.8C13 10 14 7.6 16.2 7.6Z","M14.2 18.8H17.4"],
"moon":["M20 14.4C18.8 18.1 15.6 20.5 11.8 20.5C7.1 20.5 3.5 16.9 3.5 12.2C3.5 8.4 5.9 5.1 9.6 4C8.6 9.8 13.4 15.6 20 14.4Z"],
"sun":[C(12,12,4.1)]+RAYS,"sun-on":["#"+C(12,12,4.1)]+RAYS,
"crown":["M4.2 18.8L3 7.4L8.2 11.6L12 4.6L15.8 11.6L21 7.4L19.8 18.8Z"],
"chat":["M12 4C17 4 20.8 7 20.8 11.3C20.8 15.6 17 18.5 12 18.5C10.8 18.5 9.8 18.4 8.8 18.1L4.2 20.6L5.2 16C3.9 14.8 3.2 13.2 3.2 11.3C3.2 7 7 4 12 4Z"],
"users":[C(8.6,8.2,3.4),"M2.8 19.6C2.8 16.2 5.2 14.2 8.6 14.2C12 14.2 14.4 16.2 14.4 19.6","M15 4.9C17 4.9 18.5 6.4 18.5 8.3C18.5 10.1 17.2 11.4 15.6 11.6","M17.4 14.6C19.8 15.2 21.2 17 21.2 19.6"],
"ring":[C(12,12,8.7),C(12,12,3.7),"M5.9 5.9L9.3 9.3","M18.1 5.9L14.7 9.3","M5.9 18.1L9.3 14.7","M18.1 18.1L14.7 14.7"],
"target":[C(12,12,8.7),C(12,12,4.5),D(12,12,1.4)],
"bag":["M4.2 7.8H19.8V20H4.2Z","M8.8 7.8V4.2H15.2V7.8","M9 11.4V16.4","M15 11.4V16.4"],
"up":["M12 20V4.8","M5.6 10.8L12 4.4L18.4 10.8"],
"down":["M3.4 6.4L9.4 12.4L13 8.8L20.4 16.8","M20.6 11V17H14.6"],
"refresh":["M19.9 10.2C18.9 6.6 15.8 4.3 12 4.3C8.6 4.3 5.8 6.1 4.5 9","M4.2 4V9.2H9.4","M4.1 13.8C5.1 17.4 8.2 19.7 12 19.7C15.4 19.7 18.2 17.9 19.5 15","M19.8 20V14.8H14.6"],
"drop":["M12 3.2C12 3.2 18.7 10 18.7 14.4C18.7 18.2 15.8 20.9 12 20.9C8.2 20.9 5.3 18.2 5.3 14.4C5.3 10 12 3.2 12 3.2Z"],
"plant":["M12 20.8V11","M12 14C12 10 9 7.6 3.6 7.6C3.8 11.8 6.8 14.2 12 14Z","M12 10.4C12 6.2 15 3.6 20.6 3.6C20.4 8 17.4 10.6 12 10.4Z"],
"eye":["M2.6 12C4.8 7.7 8.2 5.5 12 5.5C15.8 5.5 19.2 7.7 21.4 12C19.2 16.3 15.8 18.5 12 18.5C8.2 18.5 4.8 16.3 2.6 12Z",C(12,12,2.9)],
"eye-off":["M2.8 9.4C5 13 8.2 14.8 12 14.8C15.8 14.8 19 13 21.2 9.4","M12 15V18.4","M6.4 13.6L4.6 16.6","M17.6 13.6L19.4 16.6"],
"edit":["M4 20L5 15.2L15.6 4.6C16.7 3.5 18.3 3.5 19.4 4.6C20.5 5.7 20.5 7.3 19.4 8.4L8.8 19Z","M13.4 7L17 10.6"],
"trash":["M3.8 6.6H20.2","M9 6.4V3.6H15V6.4","M5.8 6.8L7 20.4H17L18.2 6.8","M10.2 10.8V16.4","M13.8 10.8V16.4"],
"chevron":["M5 8.8L12 15.8L19 8.8"],"chev-right":["M8.8 5L15.8 12L8.8 19"],"chev-up":["M5 15.2L12 8.2L19 15.2"],"chev-left":["M15.2 5L8.2 12L15.2 19"],
"mic":["M12 3C13.9 3 15.2 4.4 15.2 6.4V11C15.2 13 13.9 14.4 12 14.4C10.1 14.4 8.8 13 8.8 11V6.4C8.8 4.4 10.1 3 12 3Z","M5.4 11C5.4 15.2 8 17.7 12 17.7C16 17.7 18.6 15.2 18.6 11","M12 17.8V21"],
"more":[D(5.2,12,1.75),D(12,12,1.75),D(18.8,12,1.75)],
"grip":[D(9,6,1.5),D(15,6,1.5),D(9,12,1.5),D(15,12,1.5),D(9,18,1.5),D(15,18,1.5)],
"search":[C(10.6,10.6,6.7),"M15.7 15.7L20.6 20.6"],
"bookmark":[MARK],"bookmark-on":["#"+MARK],
"play":["M7.4 4.6L19.2 12L7.4 19.4Z"],"play-on":["#M7.4 4.6L19.2 12L7.4 19.4Z"],"pause":["M8.4 5V19","M15.6 5V19"],
"music":["M9.2 17.6V5.8L19.6 3.4V15.4",C(6.5,17.8,2.7),C(16.9,15.6,2.7)],
"pin":["M12 21.2C12 21.2 4.7 15 4.7 9.8C4.7 5.7 8 3 12 3C16 3 19.3 5.7 19.3 9.8C19.3 15 12 21.2 12 21.2Z",C(12,9.8,2.5)],
"sound":["M3.8 9.4H7.4L12 5.4V18.6L7.4 14.6H3.8Z","M15.4 9C16.9 10.6 16.9 13.4 15.4 15","M18 6.4C20.9 9.6 20.9 14.4 18 17.6"],
"book":["M12 6C10 4.4 7 3.8 3.2 4V18.4C7 18.2 10 18.8 12 20.4C14 18.8 17 18.2 20.8 18.4V4C17 3.8 14 4.4 12 6Z","M12 6.2V20"],
"plus":["M12 4.4V19.6","M4.4 12H19.6"],
"arrow":["M4 12H19.4","M13.2 5.6L19.6 12L13.2 18.4"],"open":["M6.2 17.8L17.4 6.6","M8.4 6.2H17.8V15.6"],"share":["M12 15V3.8","M7.2 8.2L12 3.4L16.8 8.2","M7.6 11.6H4.8V20.4H19.2V11.6H16.4"],"swap":["M4 8H19.4","M15 3.6L19.6 8L15 12.2","M20 16H4.6","M9 11.8L4.4 16L9 20.4"],
"glass":["M7 3.6H17C17.7 9.2 15.8 12.6 12 12.6C8.2 12.6 6.3 9.2 7 3.6Z","M12 12.6V20","M8.2 20.3H15.8"],
"film":["M3.6 10H20.4V20H3.6Z","M3.8 9.6L19.6 4.6","M9 9.6L8 8","M14.4 9.6L13 6.6"],
"broom":["M20 3.4L13 10.6","M9.2 9.2L14.8 14.8","M9.2 9.2C6.8 11 5 14.6 3.6 20.4C9.4 19 13 17.2 14.8 14.8"],
"spa":["M12 4.6C14.5 7.6 15.5 10.8 15.2 14.6C14.7 17 13.7 18.5 12 19.6C10.3 18.5 9.3 17 8.8 14.6C8.5 10.8 9.5 7.6 12 4.6Z","M8 11.2C6.4 10.2 4.6 9.8 2.8 10C3.4 15.6 6.6 19.2 12 19.6C17.4 19.2 20.6 15.6 21.2 10C19.4 9.8 17.6 10.2 16 11.2"],
"bowl":["M3.2 11.4H20.8C20.8 16.6 17.5 20 12 20C6.5 20 3.2 16.6 3.2 11.4Z","M11.4 11L16.2 3.4","M15.2 11L20.2 4.6"],
"cake":["M4.2 12H19.8V20.2H4.2Z","M4.4 15.4C6.2 17.2 8 17.2 9.4 15.4C11 17.2 13 17.2 14.6 15.4C16 17.2 17.8 17.2 19.6 15.4","M12 11.8V8.2",D(12,4.9,1.5)],
"beach":["M3 12.4C3 7.4 7 3.8 12 3.8C17 3.8 21 7.4 21 12.4Z","M12 12.4V20.2","M7.2 20.4H16.8"],
"cards":["M8.4 3.6H20V16.8H8.4Z","M4.2 7.4V20.4H15.6"],
"headphones":["M4 14V12.4C4 7.6 7.4 4 12 4C16.6 4 20 7.6 20 12.4V14","M4 13.8H7.8V20H4Z","M16.2 13.8H20V20H16.2Z"],
"hourglass":["M5.8 3.6H18.2","M5.8 20.4H18.2","M7.4 3.8C7.4 8.6 11 9.8 12 12C13 9.8 16.6 8.6 16.6 3.8","M7.4 20.2C7.4 15.4 11 14.2 12 12C13 14.2 16.6 15.4 16.6 20.2"],
"wrench":["M20.4 7C21 10.4 17.8 12.8 14.8 11.6L7.4 19.6C6.4 20.6 5 20.5 4.2 19.8C3.5 19 3.4 17.6 4.4 16.6L12.4 9.2C11.2 6.2 13.6 3 17 3.6L14.4 6.4L17.6 9.6Z"],
"chart":["M3.8 20.2H20.2","M6.6 20V13.2","M12 20V4.6","M17.4 20V9.6"],
"home":["M3.2 11.8L12 4L20.8 11.8","M5.6 10V20H18.4V10","M10 19.8V14.2H14V19.8"],
"work":["M3.2 7.8H20.8V19.4H3.2Z","M8.8 7.8V4.4H15.2V7.8","M3.4 12.8H20.6"],
"gym":["M7.2 6V18","M16.8 6V18","M3.4 8.8V15.2","M20.6 8.8V15.2","M7.2 12H16.8"],
}
SHARP={"open","refresh","down","pulse"}
def soft(s,r=1.7):
    """a level line meeting an upright one turns with a small curve, as a hand does"""
    from svgpathtools import Line,QuadraticBezier,Path
    G=[g for g in s if g.length()>1e-6]; n=len(G); closed=abs(G[0].start-G[-1].end)<1e-6; ax=lambda g:type(g).__name__=="Line" and (abs(g.start.real-g.end.real)<1e-6 or abs(g.start.imag-g.end.imag)<1e-6)
    a=[g.start for g in G]; b=[g.end for g in G]; Q={}
    for i in range(n if closed else n-1):
        j=(i+1)%n; g,h=G[i],G[j]
        if ax(g) and ax(h) and abs(((g.end-g.start)*(h.end-h.start).conjugate()).real)<1e-6:
            q=min(r,g.length()/2.2,h.length()/2.2); m=g.end; b[i]=m-(g.end-g.start)/g.length()*q; a[j]=m+(h.end-h.start)/h.length()*q; Q[i]=m
    o=Path()
    for i,g in enumerate(G):
        o.append(Line(a[i],b[i]) if type(g).__name__=="Line" else g)
        if i in Q: o.append(QuadraticBezier(b[i],Q[i],a[(i+1)%n]))
    return o
def pts(d,sharp=False):
    out=[]
    for s in parse_path(d).continuous_subpaths():
        if not sharp: s=soft(s)
        q=[]
        for g in s:
            n=1 if type(g).__name__=="Line" else 22
            q+= [(g.point(k/n).real,g.point(k/n).imag) for k in range(0 if not q else 1,n+1)]
        out.append(q)
    return out
c,s=math.cos(ANG),math.sin(ANG); k=THIN/WIDE
F=[c,-s*k,s,c*k]                       # nib space to page: turn(ANG) after squash
det=F[0]*F[3]-F[1]*F[2]; B=[F[3]/det,-F[1]/det,-F[2]/det,F[0]/det]
def nib(q): return affine_transform(affine_transform(LineString(q),B+[0,0]).buffer(WIDE/2,quad_segs=10),F+[0,0])
def shape(L,sharp=False):
    g=[]
    for d in L:
        solid=d[0]=="#"; dot=d[0]=="@"; d=d.lstrip("#@")
        for q in pts(d,sharp):
            if dot or solid: g.append(Polygon(q).buffer(0))
            if not dot: g.append(nib(q))
    return unary_union(g)
def dstr(g,z=256/24):
    P=g.geoms if isinstance(g,MultiPolygon) else [g]; o=""
    for p in P:
        for r in [p.exterior]+list(p.interiors):
            r=[(x*z,y*z) for x,y in LineString(r.coords).simplify(.022).coords[:-1]]
            f=lambda v:("%.1f"%v).rstrip("0").rstrip(".")
            o+="M"+"L".join(f"{f(x)} {f(y)}" for x,y in r)+"Z"
    return o
if __name__=="__main__":
    S={n:dstr(shape(L,n in SHARP)) for n,L in I.items()}; json.dump(S,open(f"{HERE}/set.json","w"),separators=(",",":")); print(len(S),"icons",sum(map(len,S.values())),"bytes")
    cell=lambda n,z:f'<svg width="{z}" height="{z}" viewBox="0 0 256 256" fill="currentColor"><path fill-rule="evenodd" d="{S[n]}"/></svg>'
    H="".join(f"<div>{cell(n,44)}{cell(n,20)}<small>{n}</small></div>" for n in S)
    open(f"{HERE}/sheet.html","w").write(f'<style>body{{margin:0;font:12px sans-serif}}section{{display:grid;grid-template-columns:repeat(12,1fr);gap:16px 4px;padding:24px;text-align:center}}svg{{margin:0 4px}}small{{display:block}}.d{{background:#17110d;color:#FFF3DC}}.l{{background:#FBF4E8;color:#2B1D14}}</style><section class="l">{H}</section>')
