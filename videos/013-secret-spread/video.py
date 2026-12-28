import sys,random;sys.path.insert(0,'../../lib')
from kit import *
r=random.Random(13);N=10000;P=1000
g=np.random.default_rng(13);kn=np.zeros((N,P),bool);kn[:,0]=1;day=np.zeros(N,int);half=np.zeros(N,int)
for d in range(1,60):
    w,_=np.nonzero(kn);kn[w,g.integers(0,P,len(w))]=1;s=kn.sum(1);day[(s==P)&(day==0)]=d;half[(s>=500)&(half==0)]=d
    if (day>0).all():break
M=day.mean();HF=half.mean();print('all',M,'half',HF,'range',day.min(),day.max())
while True:
    k={r.randrange(P)};H=[set(k)]
    while len(k)<P:k|={r.randrange(P) for _ in range(len(k))};H.append(set(k))
    if len(H)-1==round(M):break
T=len(H)-1;SD=8/T;when={}
for i,h in enumerate(H):
    for q in h:when.setdefault(q,i)
def crowd(c,u):
    for i in range(P):
        x=111+(i%40)*22;y=560+(i//40)*34;w=when[i]*SD;q=ease((u-w-(i*37%100)/100*SD*.6)/.15) if when[i] else 1;dot(c,x,y,8+3*q*(1 if q<1 else .6),mix((.25,.29,.42),YOU,q))
def draw(c,t):
    if t<3.2:
        head(c,'You tell ONE person a day.','So does everyone who knows.',s=68);crowd(c,-1)
        if t>1.5:text(c,'How long until all 1,000 know?',1490,60,a=ease((t-1.5)/.3))
    elif t<12.4:
        u=t-3.2;d=min(T,int(u/SD));head(c,f'Day {d}',f'{len(H[d]):,} know',s=100);crowd(c,u);note(c,'One typical town. People can be told twice')
    elif t<18:results(c,t-12.4,'10,000 towns','Days until the secret is out',[('Half the town knows',HF/M,f'{HF:.0f} days',YOU,.3),('Every single person',1,f'{M:.0f} days',RED,1.6)],'Each person who knows tells 1 random person a day')
    else:end(c,t-18,'Tell one person,','tell the town.','Who can\'t keep a secret?')
go(draw,21.5,[(3.2+i*SD,300*1.06**i,.12,.22) for i in range(T+1)]+[(12.7,587,.3,.2),(14,784,.3,.2),(18,523,.4,.18)],'secret-spread.mp4',(2.4,7.6,12,17.2),beat=.5,bass=62)
