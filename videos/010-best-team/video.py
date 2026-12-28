import sys,random;sys.path.insert(0,'../../lib')
from kit import *
r=random.Random(10);N=10000
def cup(p):
    t=list(range(16));R=[t]
    while len(t)>1:
        t=[(a if r.random()<(p if a==5 else 1-p if b==5 else .5) else b) for a,b in zip(t[::2],t[1::2])];R.append(t)
    return R
W6=sum(cup(.6)[-1][0]==5 for _ in range(N))/N;W8=sum(cup(.8)[-1][0]==5 for _ in range(N))/N;print('60%',W6,'80%',W8)
while True:
    ex=cup(.6)
    if 5 in ex[2] and 5 not in ex[3]:break
def draw(c,t):
    if t<11:
        rnd=-1 if t<3.2 else min(3,int((t-3.2)/1.7))
        if t<3.2:head(c,'The best team wins','60% of its matches.',s=80)
        elif 5 in ex[min(4,rnd+1)]:head(c,'16 teams. Knockout.','Still in...',s=80)
        else:head(c,'16 teams. Knockout.','And they\'re out.',cb=RED,s=80)
        pos=lambda k,i:(100+k*205,560+(i+.5)*56*2**k)
        for k in range(rnd+2):
            q=1 if k<rnd+1 or t<3.2 else ease((t-3.2-rnd*1.7)/.5)
            for i,m in enumerate(ex[k]):
                x,y=pos(k,i);b=m==5
                if k:
                    j=ex[k-1].index(m);x0,y0=pos(k-1,j);line(c,[(x0+30,y0),(x0+30+(x-x0-30)*q,y0+(y-y0)*q)],YOU if b else (.3,.34,.46),6 if b else 3)
        for k in range(rnd+2):
            for i,m in enumerate(ex[k]):
                x,y=pos(k,i);b=m==5;q=1 if k<rnd+1 or t<3.2 else ease((t-3.5-rnd*1.7)/.3);dot(c,x,y,(26 if b else 20)*q,YOU if b else BLU)
        note(c,'Yellow = the best team. One example cup')
        if t<3.2 and t>1.4:text(c,'Do they win the cup?',900,64,x=640,fit=640,a=ease((t-1.4)/.3))
    elif t<17:results(c,t-11,'10,000 cups','How often the best team lifts it',[('Wins 60% of its matches',W6,f'{W6*100:.0f}%',YOU,.3),('Even if it won 80%',W8,f'{W8*100:.0f}%',GRN,1.8)],'Four knockout rounds. All other matches are 50/50')
    else:end(c,t-17,'Cups don\'t find','the best team.','Biggest shock you\'ve seen?')
go(draw,20.5,[(3.2+i*1.7,392*1.12**i,.2,.22) for i in range(4)]+[(8.3,196,.5,.25),(11.3,587,.3,.2),(12.8,784,.3,.2),(17,523,.4,.18)],'best-team.mp4',(2.3,6,10.5,16),beat=.42,bass=56)
