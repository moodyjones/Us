# Build 350: draws the two strands (opening H) and the meeting line (opening I) with the app's own pen and writes them into index.html between the intro350 marks.
import json,math,subprocess,re,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..")
src=open(os.path.join(R,"tools/pen/pen.js")).read(); fn=src[src.index("function wedoPen"):]; fn=fn[:fn.index("\n}")+2]
def strand(s):
    return [[195-s*163*math.sin(math.pi*(y-110)/170),y] for y in (-58+i*678/240 for i in range(241))]
Y=lambda x: 612+15*math.cos((x-195)/195*2*math.pi)
half=lambda s:[[195+s*(215-i*(215-64)/60), Y(195+s*(215-i*(215-64)/60))] for i in range(61)]
J={"a":[strand(-1),5.5,1],"b":[strand(1),5.5,4],"l":[half(-1),5,2],"r":[half(1),5,5]}
js=fn+";const J="+json.dumps(J)+";const o={};for(const k in J){o[k]=wedoPen(J[k][0],{w:J[k][1]+3,lo:.4,seed:J[k][2]}).ink}console.log(JSON.stringify(o))"
ink=json.loads(subprocess.check_output(["node","-e",js]))
line=lambda P:"M"+"L".join(f"{round(x,1)} {round(y,1)}" for x,y in P[::4]+[P[-1]])
out={k:[ink[k],line(J[k][0])] for k in J}
# hearts ride the line: x eases in, y follows it
e=lambda t:1-(1-t)**2.2
k=[];
for i in range(0,11):
    t=i/10; d=215-e(t)*(215-29); k.append((round(t*66,1),round(d,1),round(Y(195+d)-612,1)))
frames=lambda s,n:"@keyframes "+n+"{ "+" ".join(f"{p}%{{ transform:translate(calc({s*d}px * var(--k) + var(--hx)), calc(var(--hy) + {y}px * var(--k))) scale(.72); }}" for p,d,y in k)+f" 76%{{ transform:translate(calc({s*29}px * var(--k) + var(--hx)), calc(var(--hy) + 15px * var(--k))) scale(.72); animation-timing-function:cubic-bezier(.6,0,.2,1.08); }} 100%{{ transform:none; }} }}"
css=frames(-1,"i9a")+" "+frames(1,"i9b")
dash="@keyframes i9d{ "+" ".join(f"{round(i*10*.66,1)}%{{ stroke-dashoffset:{round(1-e(i/10),3)}; }}" for i in range(11))+" 100%{ stroke-dashoffset:0; } }"
p=os.path.join(R,"index.html"); s=open(p).read()
s=re.sub(r"/\*intro350css\*/.*?/\*/intro350css\*/",lambda m:"/*intro350css*/"+css+" "+dash+"/*/intro350css*/",s,flags=re.S)
s=re.sub(r"/\*intro350js\*/.*?/\*/intro350js\*/",lambda m:"/*intro350js*/"+json.dumps(out,separators=(",",":"))+"/*/intro350js*/",s,flags=re.S)
open(p,"w").write(s); print({k:len(v[0]) for k,v in out.items()})
