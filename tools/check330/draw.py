import cairocffi as C, random, math
from PIL import Image
def scene(W,H,seed,sky,sea,sand,name,cx=.5):
    random.seed(seed); s=C.ImageSurface(C.FORMAT_RGB24,W,H); x=C.Context(s); u=min(W,H)/1000
    def lg(y0,y1,a,b): g=C.LinearGradient(0,y0,0,y1); g.add_color_stop_rgb(0,*a); g.add_color_stop_rgb(1,*b); return g
    hz=H*.46
    x.set_source(lg(0,hz,*sky)); x.rectangle(0,0,W,hz); x.fill()
    g=C.RadialGradient(W*.7,hz*.8,0,W*.7,hz*.8,H*.4); g.add_color_stop_rgba(0,1,.93,.72,.9); g.add_color_stop_rgba(.12,1,.85,.6,.55); g.add_color_stop_rgba(1,1,.8,.5,0); x.set_source(g); x.paint()
    x.set_source(lg(hz,H*.66,*sea)); x.rectangle(0,hz,W,H*.21); x.fill()
    for i in range(2600):
        y=hz+(H*.2)*random.random()**1.3; w=(8+60*(y-hz)/(H*.2))*u*random.random(); x.set_source_rgba(1,1,1,.05+.35*random.random()); x.set_line_width(1.6*u*(1+(y-hz)/(H*.2))); X=random.random()*W; x.move_to(X,y); x.line_to(X+w,y+random.uniform(-1,1)*u); x.stroke()
    x.set_source(lg(H*.62,H,*sand)); x.move_to(0,H*.67)
    for i in range(41): x.line_to(W*i/40,H*.655+math.sin(i*.6+seed)*9*u)
    x.line_to(W,H); x.line_to(0,H); x.fill()
    for i in range(16000):
        y=H*.67+H*.33*random.random(); d=random.random(); x.set_source_rgba(.35 if d<.5 else 1,.25 if d<.5 else .95,.15 if d<.5 else .8,.35); x.arc(random.random()*W,y,random.uniform(.5,2.2)*u,0,7); x.fill()
    def palm(px,py,h,l):
        x.set_source_rgb(.23,.16,.12); x.set_line_width(20*u); x.set_line_cap(C.LINE_CAP_ROUND); x.move_to(px,py); tx,ty=px+l*h*.22,py-h; x.curve_to(px+l*10*u,py-h*.4,px+l*h*.1,py-h*.7,tx,ty); x.stroke()
        for k in range(11):
            a=math.pi*(k/10)*1.25+math.pi*.87; L=h*random.uniform(.36,.48); ex,ey=tx+math.cos(a)*L,ty+math.sin(a)*L*.6+L*.35; mx,my=(tx+ex)/2,(ty+ey)/2-L*.32
            for t in range(46):
                q=t/45; bx=(1-q)**2*tx+2*q*(1-q)*mx+q*q*ex; by=(1-q)**2*ty+2*q*(1-q)*my+q*q*ey; n=L*.2*math.sin(math.pi*min(1,q+.12)); x.set_source_rgb(.08+.1*random.random(),.25+.16*random.random(),.14); x.set_line_width(2.6*u)
                for sg in (-1,1): x.move_to(bx,by); x.line_to(bx+math.cos(a+sg*1.1)*n,by+abs(math.sin(a+sg*1.1))*n*.7+n*.3); x.stroke()
    palm(W*.06,H*.74,H*.52,1); palm(W*.97,H*.72,H*.44,-1)
    def person(px,skin,hair,shirt,longh):
        b=H*1.02; hd=78*u; hy=H*.5
        x.set_source_rgb(*hair)
        if longh: x.move_to(px-hd*1.05,hy); x.curve_to(px-hd*1.5,hy+hd*2.8,px-hd*1.2,hy+hd*3.4,px-hd*.7,hy+hd*3.5); x.line_to(px+hd*.8,hy+hd*3.4); x.curve_to(px+hd*1.4,hy+hd*2.8,px+hd*1.3,hy+hd,px+hd*1.05,hy); x.fill()
        x.set_source_rgb(*[c*.86 for c in skin]); x.rectangle(px-hd*.38,hy+hd*.7,hd*.76,hd*.9); x.fill()
        x.set_source_rgb(*shirt); x.move_to(px-hd*2.2,b); x.curve_to(px-hd*2.2,hy+hd*2,px-hd*1.6,hy+hd*1.6,px-hd*.4,hy+hd*1.35); x.curve_to(px,hy+hd*1.7,px,hy+hd*1.7,px+hd*.4,hy+hd*1.35); x.curve_to(px+hd*1.6,hy+hd*1.6,px+hd*2.2,hy+hd*2,px+hd*2.2,b); x.fill()
        x.save(); x.rectangle(px-hd*2,hy+hd*1.9,hd*4,b); x.clip(); x.set_line_width(2*u)
        for i in range(60): x.set_source_rgba(1,1,1,.16); yy=hy+hd*2+i*hd*.12; x.move_to(px-hd*2.1,yy); x.line_to(px+hd*2.1,yy); x.stroke()
        x.restore()
        x.save(); x.translate(px,hy); x.scale(.84,1.05); x.set_source_rgb(*skin); x.arc(0,0,hd,0,7); x.fill(); x.restore()
        x.set_source_rgb(*hair); x.arc(px,hy-hd*.32,hd*.93,math.pi*1.02,math.pi*1.98); x.curve_to(px+hd*.5,hy-hd*.72,px-hd*.4,hy-hd*.76,px-hd*.9,hy-hd*.3); x.fill()
        for i in range(150): x.set_source_rgba(1,.9,.7,.14); x.set_line_width(1.2*u); a=random.uniform(3.4,6); x.move_to(px+math.cos(a)*hd*.6,hy+math.sin(a)*hd*.7); x.line_to(px+math.cos(a)*hd*.95,hy+math.sin(a)*hd*1.05-hd*.05); x.stroke()
        x.set_source_rgb(.1,.07,.06); x.set_line_width(7*u)
        for sg in (-1,1): x.save(); x.translate(px+sg*hd*.36,hy-hd*.02); x.scale(1,.72); x.arc(0,0,hd*.27,0,7); x.restore(); x.fill()
        x.move_to(px-hd*.1,hy-hd*.06); x.line_to(px+hd*.1,hy-hd*.06); x.stroke()
        x.set_source_rgb(.72,.3,.27); x.set_line_width(8*u); x.arc(px,hy+hd*.36,hd*.3,.25,math.pi-.25); x.stroke()
    person(W*cx-120*u,(.55,.38,.27),(.09,.07,.06),(.42,.33,.68),False); person(W*cx+95*u,(.86,.65,.5),(.3,.17,.1),(.93,.5,.38),True)
    im=Image.frombuffer('RGB',(W,H),bytes(s.get_data()),'raw','BGRX',0,1); im.save(name,quality=92); print(name,im.size)
scene(3024,4032,3,((.36,.6,.86),(.99,.83,.66)),((.1,.42,.55),(.25,.68,.7)),((.93,.82,.63),(.8,.64,.44)),'am.jpg')
scene(3024,4032,8,((.24,.2,.44),(.98,.56,.36)),((.35,.24,.42),(.8,.46,.38)),((.66,.47,.38),(.42,.28,.25)),'pm.jpg')
scene(4032,3024,5,((.3,.62,.88),(.92,.93,.86)),((.07,.45,.6),(.2,.72,.72)),((.95,.86,.7),(.84,.7,.5)),'wide.jpg')
