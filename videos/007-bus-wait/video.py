import sys,random;sys.path.insert(0,'../../lib')
from kit import *
import bisect
r=random.Random(7);N=10000
def wait():
    t=0;at=r.uniform(300,600)
    while t<at:t+=r.expovariate(.1)
    return t-at
RND=sum(wait() for _ in range(N))/N;REG=sum(10-r.uniform(0,10) for _ in range(N))/N;print('random',RND,'regular',REG)
q=random.Random(11);B=[0]
while B[-1]<180:B.append(B[-1]+q.expovariate(.1))
P=[q.uniform(0,179) for _ in range(70)];P=[p for p in P if B[bisect.bisect(B,p)]<=B[-1]]
def xy(m):return 100+(m%60)*14.6,680+int(m//60)*270
def bus(c,x,y):rr(c,x-15,y-78,30,56,8,RED);rr(c,x-10,y-70,20,14,3,INK);
def draw(c,t):
    if t<3.2:
        head(c,'A bus every 10 minutes,','on average.')
        x=-150+t*330;rr(c,x,760,330,170,28,RED);[rr(c,x+25+i*74,790,58,56,8,INK) for i in range(4)];[dot(c,x+k,935,32,DIM) for k in(75,255)]
        if t>1.4:text(c,'So you wait 5... right?',1200,76,a=ease((t-1.4)/.3))
    elif t<11.5:
        u=t-3.2;n=min(len(P),int(u/6.5*len(P))+1);head(c,'Real buses bunch up','People turn up any time',s=72)
        for k in range(3):rr(c,100,680+k*270,876,8,4,DIM);text(c,f'hour {k+1}',735+k*270,30,DIM,False,x=100,al='l')
        for b in B:
            if b<180:bus(c,*xy(b))
        for i,p in enumerate(P[:n]):
            w=B[bisect.bisect(B,p)]-p;x,y=xy(p);dot(c,x,y+4,11,YOU if w>5 else BLU)
        late=sum(B[bisect.bisect(B,p)]-p>5 for p in P[:n]);text(c,'Yellow: waited over 5 minutes',1440,48,YOU);note(c,'One example, three hours of random buses')
    elif t<17:
        results(c,t-11.5,'10,000 people waiting','Average wait, same number of buses',[('Buses exactly 10 min apart',REG/RND,f'{REG:.0f} min',GRN,.4),('Buses at random',1,f'{RND:.0f} min',RED,1.5)],'Assumes buses and people arrive at random times')
        if t>14.6:text(c,'Double the wait.',1290,80,a=ease((t-14.6)/.3))
    else:end(c,t-17,'Long gaps catch','more people.','Which bus route is the worst?')
go(draw,20.5,[(3.2+i*6.5/len(P),500+(i%7)*50,.03,.13) for i in range(len(P))]+[(11.9,660,.3,.2),(13,440,.4,.22),(17,523,.4,.18)],'bus-wait.mp4',(2.2,10.5,16.5,19.5),beat=.55,bass=55)
