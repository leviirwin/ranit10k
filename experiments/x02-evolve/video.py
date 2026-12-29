import sys,random;sys.path.insert(0,'../../lib')
from kit import *
# TEST: "watch it learn" format. No statistic, just progress
g=np.random.default_rng(5);P,S=250,230;st=np.array([540.,1430.]);goal=np.array([540.,560.])
WALL=[(0,1130,690,34),(390,870,690,34)]
def sim(D):
    x=np.tile(st,(P,1));v=np.zeros((P,2));al=np.ones(P,bool);hit=np.full(P,S);H=[x.copy()];best=np.full(P,9e9)
    for i in range(S):
        v=np.clip(v+D[:,i],-9.5,9.5);x=np.where(al[:,None],x+v,x);d=np.hypot(*(x-goal).T)
        dead=(x[:,0]<40)|(x[:,0]>1040)|(x[:,1]<500)|(x[:,1]>1500)
        for a,b,w,h in WALL:dead|=(x[:,0]>a-8)&(x[:,0]<a+w+8)&(x[:,1]>b-8)&(x[:,1]<b+h+8)
        w=al&(d<38);hit[w]=i;x[w]=goal;al&=~(dead|w);H.append(x.copy())
        # progress along the route: right gap, left gap, goal
        y=x[:,1];leg=np.where(y>1130,np.hypot(x[:,0]-860,y-1110)+520+600,np.where(y>870,np.hypot(x[:,0]-230,y-850)+430,d));best=np.minimum(best,leg)
    return np.array(H),hit,best
D=g.normal(0,1.1,(P,S,2));gens={};SHOW=[1,8,14,24,150]
for n in range(1,151):
    H,hit,best=sim(D);win=hit<S
    if n in SHOW:gens[n]=(H,win.mean());print('gen',n,'reached',win.mean())
    rk=np.where(win,hit-1e4,best);o=np.argsort(rk);w8=np.zeros(P);w8[o]=np.exp(-np.arange(P)/12);p=w8/w8.sum()
    pa=D[g.choice(P,P,p=p)];mask=g.random((P,S,1))<(.005 if n<35 else .0012);D2=np.where(mask,pa+g.normal(0,.9,(P,S,2)),pa);D2[:12]=D[o[:12]];D=D2
DUR=[3.4,3.2,3.2,3.4,4.0];B=np.cumsum([1.2]+DUR);TOTAL=B[-1]+1.6
def world(c):
    for a,b,w,h in WALL:rr(c,a,b,w,h,6,(.32,.36,.5))
    for q in(60,42,24):dot(c,*goal,q,GRN,.25 if q>24 else 1)
def draw(c,t):
    if t<1.2:text(c,'250 dots.',300,96);text(c,'Nobody told them the way.',420,72,YOU);world(c);dot(c,*st,16,INK);return
    k=min(int(np.searchsorted(B,t,side='right'))-1,4);n=SHOW[k];H,w=gens[n];f=min(1,(t-B[k])/(DUR[k]-.45));z=min(S-1e-6,f*S);i=int(z);m=z-i;Z=H[i]+(H[i+1]-H[i])*m;world(c)
    text(c,f'Attempt {n}',300,110);pc=np.mean(np.hypot(*(H[i+1 if i>=S-1 else i]-goal).T)<40)
    text(c,f'{pc*100:.0f}% made it',420,76,GRN if pc else DIM)
    for q in range(P):
        if i>1 and q%3==0:line(c,[tuple(o) for o in H[max(0,i-14):i+1,q]]+[tuple(Z[q])],YOU,3,.35)
    for q in range(P):dot(c,*Z[q],9,YOU,.85)
    if t>B[-1]:rr(c,60,900,960,190,30,BG,.93);text(c,'Should I build a harder one?',1018,62)
go(draw,TOTAL,[(b,330+60*i,.2,.22) for i,b in enumerate(B[:-1])]+[(B[-1]-1.2,f,.5,.12) for f in(523,659,784)],'x02-evolve.mp4',(.5,3.6,9.6,16.8),beat=.375,bass=50)
