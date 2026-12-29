import sys,random;sys.path.insert(0,'../../lib')
from kit import *
# TEST: hand-drawn and silly. Paper, pen, wobble
r=random.Random(10);N=10000;res=[]
def wash():
    lost=set(r.sample(range(20),6));return lost,sum(2*i not in lost and 2*i+1 not in lost for i in range(10))
for _ in range(N):res.append(wash()[1])
P7=sum(x==7 for x in res)/N;P45=sum(x in(4,5) for x in res)/N;print('7 pairs',P7,'4 or 5',P45,'mean',sum(res)/N)
while True:
    LOST,k=wash()
    if k==5:break
PAPER=(.985,.97,.925);PEN=(.13,.15,.27);RP=(.85,.2,.2);HF='Patrick Hand';MF='Permanent Marker';J=random.Random()
CO=[(.93,.45,.42),(.35,.62,.88),(.98,.77,.3),(.45,.75,.5),(.72,.55,.88),(.95,.6,.3),(.4,.75,.75),(.9,.55,.72),(.62,.66,.72),(.65,.5,.38)]
def wob(c,pts,col=PEN,w=6,fill=None,close=False,j=1.5):
    q=[(x+J.uniform(-j,j),y+J.uniform(-j,j)) for x,y in pts];c.new_path();[c.line_to(*p) for p in q]
    if close:c.close_path()
    c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND)
    if fill:c.set_source_rgb(*fill);c.fill_preserve()
    c.set_source_rgb(*col);c.set_line_width(w);c.stroke()
SK=[(-22,-62),(22,-62),(23,-20),(25,14),(48,30),(62,48),(52,66),(20,66),(-8,56),(-22,32),(-23,-10)]
def sock(c,x,y,i,z=1,rot=0,flip=1,face=False):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(z*flip,z);wob(c,SK,fill=CO[i//2],close=True,j=1.0);wob(c,[(-22,-44),(22,-44)],w=4)
    if i//2%2:wob(c,[(-20,-12),(22,-12)],(1,1,1),5);wob(c,[(-20,10),(24,10)],(1,1,1),5)
    if face:dot(c,-7,-22,4,PEN);dot(c,10,-22,4,PEN);wob(c,[(-6,2),(2,-5),(11,2)],w=4,j=1)
    c.restore()
def home(i):p=i//2;return 160+(p%5)*180+(i%2)*62,690+(p//5)*215
def machine(c,x,y,t,shake):
    dx=6*math.sin(t*38)*shake;c.save();c.translate(x+dx,y);wob(c,[(-170,-200),(170,-200),(170,200),(-170,200)],fill=(1,1,1),close=True,w=8);wob(c,[(-170,-130),(170,-130)]);wob(c,[(-130,-165),(-60,-165)],w=8);dot(c,120,-165,14,RP)
    wob(c,[(112*math.cos(a/14*6.283),40+112*math.sin(a/14*6.283)) for a in range(14)],fill=(.75,.88,.96),close=True,w=8)
    for q in(-45,45):dot(c,q,10,11,PEN)
    wob(c,[(-45,70),(-15,92),(15,92),(45,70)] if not shake else [(-40,85),(-15,62),(15,62),(40,85)],w=8);c.restore()
def tt(c,s,y,z=92,col=PEN,f=HF,a=1):tf(c,s,540,y,z,col,f,a=a,fit=970)
def draw(c,t):
    J.seed(int(t*5));bg(c,PAPER)
    for y in range(200,1920,72):line(c,[(0,y),(1080,y)],(.80,.87,.93),2)
    line(c,[(75,0),(75,1920)],(.95,.72,.72),3);L=sorted(LOST)
    if t<3:
        tt(c,'I own 10 pairs of socks.',380,104)
        for i in range(20):
            if t>.15+i*.07:x,y=home(i);sock(c,x,y,i)
    elif t<8:
        u=t-3;tt(c,'The washing machine eats 6.',380,100);machine(c,540,1310,t,1 if u>1 else 0)
        for i in range(20):
            x,y=home(i)
            if i in LOST:
                q=max(0,min(1,(u-1-L.index(i)*.5)/.6))
                if q>=1:continue
                sock(c,x+(540-x)*q,y+(1340-y)*q-120*math.sin(q*3.14),i,1-.5*q,q*6)
            else:sock(c,x,y,i)
    elif t<13:
        u=t-8;tt(c,'So 7 pairs left... right?' if u<1.8 else f'Nope. {k}.',380,104 if u<1.8 else 150,PEN if u<1.8 else RP,HF if u<1.8 else MF)
        for i in range(20):
            if i not in LOST:
                x,y=home(i);odd=(i^1) in LOST;sock(c,x,y,i,1,.12*math.sin(t*9) if odd and u>1.8 else 0,1,odd and u>1.8)
                if odd and u>1.8:wob(c,[(x+72*math.cos(a/12*6.283)+8,y+88*math.sin(a/12*6.283)) for a in range(13)],RP,5)
        if u>2.4:tt(c,f'and {sum((i^1) in LOST and i not in LOST for i in range(20))} lonely ones',1190,92,RP)
    elif t<18.5:
        u=t-13;tt(c,'I washed them 10,000 times.',380,96)
        for i,(l,v,co) in enumerate((('Kept 7 full pairs',P7,CO[3]),('Left with 4 or 5',P45,CO[0]))):
            q=ease((u-.4-i*1.3)/.6)
            if u>.4+i*1.3:
                y=640+i*290;tf(c,l,130,y,76,PEN,HF,al='l');wob(c,[(130,y+30),(130+max(14,800*v*q),y+30),(130+max(14,800*v*q),y+140),(130,y+140)],fill=co,close=True);s=f'{v*100:.1f}%' if v<.01 else f'{v*100:.0f}%';tf(c,s,165 if v>.3 else 175+800*v,y+112,80,PEN,MF,al='l')
        if u>2.9:tt(c,'It nearly always splits up pairs.',1290,80)
        tf(c,'Assumes any sock is equally likely to vanish',540,1530,42,(.45,.47,.55),HF)
    else:
        tt(c,'Your odd sock drawer',430,104);tt(c,"isn't your fault.",560,104,RP);sock(c,430,900,L[0]^1 if (L[0]^1) not in LOST else 0,2.6,-.1,1,True);sock(c,700,900,next(i for i in range(20) if i not in LOST and (i^1) in LOST and i//2!=L[0]//2),2.6,.1,-1,True)
        if t>19.6:tt(c,'How many do YOU have?',1330,96)
go(draw,22,[(.15+i*.07,500+i*25,.03,.14) for i in range(20)]+[(4+i*.5+.5,190,.1,.3) for i in range(6)]+[(9.8,150,.35,.3),(13.4,440,.2,.2),(14.7,660,.3,.2),(18.5,523,.3,.18)]+[(4+i*.12,75,.05,.16) for i in range(33)],'x10-doodle-socks.mp4',(2,5.6,11.5,17.8),beat=None)
