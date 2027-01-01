# Build 350: draws the two strands (opening H) and the meeting line (opening I) with the app's own pen and writes them into index.html between the intro350 marks.
import json,math,subprocess,re,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..")
src=open(os.path.join(R,"tools/pen/pen.js")).read(); fn=src[src.index("function wedoPen"):]; fn=fn[:fn.index("\n}")+2]
# 351: one side is drawn and the other is its mirror image, so the two are the same weight at every height. Three equal loops, centred on the screen.
S=[[195-150*math.sin(math.pi*(y-167)/170),y] for y in (167+i*510/240 for i in range(241))]
Y=lambda d: 612+12*math.cos(d/195*2*math.pi)          # d: how far from the middle
RUN,MEET,EDGE=208,42,43                                 # the heart runs 208 and stops 42 from the middle; the line ends 43 behind it, outside the heart
L=[[195-(MEET+EDGE+RUN-i*RUN/80), Y(MEET+EDGE+RUN-i*RUN/80)] for i in range(81)]
J={"a":[S,8,0],"l":[L,6.5,math.pi/2]}
js=fn+";const J="+json.dumps(J)+";const o={};for(const k in J){o[k]=wedoPen(J[k][0],{w:J[k][1],lo:.42,nib:J[k][2],live:0,e0:.1,e1:k==='l'?.5:.1,t0:30,t1:30}).ink}console.log(JSON.stringify(o))"
ink=json.loads(subprocess.check_output(["node","-e",js]))
line=lambda P:"M"+"L".join(f"{round(x,1)} {round(y,1)}" for x,y in P[::4]+[P[-1]])
out={k:[ink[k],line(J[k][0])] for k in J}
# the hearts ride with their lines, stop apart, let go of their inner halves, close into one heart, and only then go up to the logo
e=lambda t:1-(1-t)**2.2
k=[(round(i*5.8,1),round(MEET+RUN-e(i/10)*RUN,1),round(Y(MEET+RUN-e(i/10)*RUN)-612,1)) for i in range(11)]
at=lambda s,d,y:f"translate(calc({round(s*d,1)}px * var(--k) + var(--hx)), calc(var(--hy) + {y}px * var(--k))) scale(.72)"
frames=lambda s,n:"@keyframes "+n+"{ "+" ".join(f"{p}%{{ transform:{at(s,d,y)}; }}" for p,d,y in k)+f" 66%{{ transform:{at(s,MEET,k[-1][2])}; animation-timing-function:cubic-bezier(.5,0,.2,1); }} 77%, 80%{{ transform:{at(s,0,k[-1][2])}; animation-timing-function:cubic-bezier(.5,0,.2,1); }} 100%{{ transform:none; }} }}"
css=frames(-1,"i9a")+" "+frames(1,"i9b")
dash="@keyframes i9d{ "+" ".join(f"{round(i*5.8,1)}%{{ stroke-dashoffset:{round(1-e(i/10),3)}; }}" for i in range(11))+" 100%{ stroke-dashoffset:0; } }"
p=os.path.join(R,"index.html"); s=open(p).read()
s=re.sub(r"/\*intro350css\*/.*?/\*/intro350css\*/",lambda m:"/*intro350css*/"+css+" "+dash+"/*/intro350css*/",s,flags=re.S)
s=re.sub(r"/\*intro350js\*/.*?/\*/intro350js\*/",lambda m:"/*intro350js*/"+json.dumps(out,separators=(",",":"))+"/*/intro350js*/",s,flags=re.S)
open(p,"w").write(s); print({k:len(v[0]) for k,v in out.items()})
