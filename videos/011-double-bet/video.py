import sys,random;sys.path.insert(0,'../../lib')
from kit import *
r=random.Random(12);N=10000;S=200
def play():
    m=1000;b=10;o=[m]
    for _ in range(S):
        if b>m:break
        if r.random()<18/37:m+=b;b=10
        else:m-=b;b*=2
        o.append(m)
    return o,b>m
R=[play() for _ in range(N)];BUST=sum(b for _,b in R)/N;AV=sum(o[-1] for o,_ in R)/N;print('bust',BUST,'average',AV,'max',max(max(o) for o,_ in R))
G=R[:40];Y=lambda m:1330-m/2400*720;Xx=lambda i:130+i*4.2
def draw(c,t):
    if t<3.4:
        head(c,'Lose? Double your bet.','You can\'t lose... right?',s=76)
        for i,b in enumerate((10,20,40,80,160,320)):
            if t>.3+i*.35:rr(c,540-(50+i*62),620+i*125,100+i*124,100,24,mix(YOU,RED,i/5));text(c,f'£{b}',692+i*125,60,BG)
    elif t<12.5:
        u=t-3.4;k=min(S,int(u/7.8*S)+1);al=sum(len(o)>k or not b for o,b in G);head(c,'40 gamblers, £1,000 each',f'Still going: {al}',s=74)
        for m in(0,1000,2000):line(c,[(130,Y(m)),(970,Y(m))],OFF,2);text(c,f'£{m:,}',Y(m)-10,30,DIM,False,x=130,al='l')
        for o,b in G:
            e=min(k+1,len(o));dead=b and len(o)<=k;line(c,[(Xx(i),Y(o[i])) for i in range(e)],RED if dead else GRN,3,.35 if dead else .8)
            if dead:dot(c,Xx(len(o)-1),Y(o[-1]),8,RED)
        text(c,f'Spin {k} of {S}',1430,44,DIM);note(c,'Red = can\'t afford the next bet')
    elif t<18:
        results(c,t-12.5,'10,000 gamblers','Doubling system, up to 200 spins',[('Couldn\'t afford the next bet',BUST,f'{BUST*100:.0f}%',RED,.3),('Money left, on average',AV/1000,f'£{AV:,.0f} of £1,000',BLU,1.8)],'Red or black, one green zero, £10 first bet')
    else:end(c,t-18,'It works every time.','Until it doesn\'t.','Know anyone with a "system"?',RED)
go(draw,21.5,[(.3+i*.35,300+i*70,.1,.22) for i in range(6)]+[(3.4+(len(o)-1)/S*7.8,180+i%5*20,.08,.16) for i,(o,b) in enumerate(G) if b]+[(12.8,220,.4,.2),(14.3,330,.4,.2),(18,523,.4,.18)],'double-bet.mp4',(2.6,7,12,17.3),beat=.4,bass=54)
