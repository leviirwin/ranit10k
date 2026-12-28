import sys,random;sys.path.insert(0,'../../lib')
from kit import *
r=random.Random(6);N=10000;st=[];sw=[];a=b=0
for i in range(N):
    p,k=r.randrange(3),r.randrange(3);h=r.choice([d for d in range(3) if d not in(p,k)]);o=3-k-h;a+=p==k;b+=p==o;st.append(a/(i+1));sw.append(b/(i+1))
print('stay',st[-1],'switch',sw[-1])
def doors(c,op,hl):
    for i in range(3):
        x=100+i*305;rr(c,x,620,270,520,24,YOU if i==hl else (.25,.29,.42));rr(c,x+12,632,246,508,18,(.17,.2,.31))
        if i==2 and op>0:
            rr(c,x+12,632,246,508,18,(.03,.03,.05),op);text(c,'empty',900,60,DIM,x=x+135,a=op)
        else:text(c,str(i+1),925,150,YOU if i==hl else INK,x=x+135);dot(c,x+225,900,11,DIM)
def draw(c,t):
    if t<3.2:head(c,'3 doors. 1 prize.','You pick door 1.');doors(c,0,0 if t>.9 else -1);text(c,'Prize could be behind any',1300,52,DIM)
    elif t<8.5:
        u=t-3.2;head(c,'The host opens an','empty door.');doors(c,ease(u/.5),0)
        if u>1.6:text(c,'Stay with 1?',1300,76,a=ease((u-1.6)/.3))
        if u>2.5:text(c,'Or switch to 2?',1410,76,GRN,a=ease((u-2.5)/.3))
    elif t<15.5:
        u=t-8.5;n=max(1,int(N*ease(u/4)));results(c,9,f'{n:,} games','Same doors, both choices',[('Stayed: won',st[n-1],f'{st[n-1]*100:.0f}%',RED,0),('Switched: won',sw[n-1],f'{sw[n-1]*100:.0f}%',GRN,0)],'The host knows, and always opens an empty door')
        if u>4.2:text(c,'Switching doubles your chance.',1290,66,a=ease((u-4.2)/.3))
    else:end(c,t-15.5,'Your first pick was','probably wrong.','Would you have switched?')
go(draw,19,[(.9,520,.1,.2),(3.2,300,.3,.25),(4.8,520,.1,.2),(5.7,660,.1,.2)]+[(8.5+i*.1,400+i*12,.03,.12) for i in range(38)]+[(12.7,784,.4,.2),(15.5,523,.4,.18)],'three-doors.mp4',(2,7,14.5,18),beat=.5,bass=60)
