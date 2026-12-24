# stand-in "photos": two heads per frame, placed roughly where faces sit in a couple selfie
from PIL import Image, ImageDraw, ImageFilter
import base64, io, json, sys, os
OUT=sys.argv[1] if len(sys.argv)>1 else '.'
def mk(bg1, bg2, skin1, skin2, hair1, hair2, name):
    W,H=620,620
    im=Image.new("RGB",(W,H),bg1); d=ImageDraw.Draw(im)
    for y in range(H):
        t=y/H; d.line([(0,y),(W,y)],fill=tuple(int(bg1[i]*(1-t)+bg2[i]*t) for i in range(3)))
    for i in range(40):
        import random; random.seed(i*7+len(name)); x=random.randint(0,W); y=random.randint(0,300); r=random.randint(10,40)
        d.ellipse([x-r,y-r,x+r,y+r],fill=tuple(min(255,c+random.randint(-25,35)) for c in bg1))
    # head 1 (left, lower), head 2 (right, higher)
    d.ellipse([70,250,330,610],fill=hair1); d.ellipse([100,300,310,600],fill=skin1)
    d.ellipse([300,170,570,560],fill=hair2); d.ellipse([330,230,550,560],fill=skin2)
    for (x,y) in [(160,410),(250,410),(390,350),(490,350)]: d.ellipse([x-12,y-7,x+12,y+7],fill=(40,30,28))
    d.arc([170,470,250,530],20,160,fill=(120,50,50),width=5); d.arc([400,430,490,490],20,160,fill=(110,50,45),width=5)
    im=im.filter(ImageFilter.GaussianBlur(1.2))
    b=io.BytesIO(); im.save(b,"JPEG",quality=78); pass
    return "data:image/jpeg;base64,"+base64.b64encode(b.getvalue()).decode()
p={"am":mk((96,128,70),(180,150,110),(214,160,130),(170,120,90),(150,110,70),(30,24,22),"am"),
   "pm":mk((22,26,30),(40,56,60),(190,140,115),(150,104,80),(60,44,36),(18,14,14),"pm"),
   "d0a":mk((120,160,210),(230,200,150),(214,160,130),(170,120,90),(150,110,70),(30,24,22),"d0a"),
   "d0p":mk((60,30,70),(200,110,70),(214,160,130),(170,120,90),(150,110,70),(30,24,22),"d0p")}
json.dump(p,open(os.path.join(OUT,"photos.json"),"w"))
