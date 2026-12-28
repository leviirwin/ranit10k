import sys,random;sys.path.insert(0,'../../lib')
from kit import *
# TEST: a human-sounding voice, a topic about YOU, karaoke captions
r=random.Random(1)
def net(n,m=2):
    adj=[set() for _ in range(n)];pool=[0,1,2]*2;
    for a,b in((0,1),(1,2),(0,2)):adj[a].add(b);adj[b].add(a)
    for v in range(3,n):
        t=set()
        while len(t)<m:t.add(r.choice(pool))
        for u in t:adj[v].add(u);adj[u].add(v);pool+=[u,v]
    return adj
N=10000;fewer=0
for _ in range(N):
    A=net(100);fewer+=sum(sum(len(A[u]) for u in A[v])/len(A[v])>len(A[v]) for v in range(100))
S=fewer/N;print('share with fewer than their friends',S);PC=round(S)
A=net(60);deg=[len(a) for a in A];g=np.random.default_rng(4);X=g.normal(size=(60,2))*200
for it in range(500):
    d=X[:,None]-X[None];q=(d**2).sum(-1)+60;F=(d/q[...,None]).sum(1)*5200
    for v in range(60):
        for u in A[v]:F[v]-=(X[v]-X[u])*.06
    X+=np.clip(F-X*.03,-12,12)*.6
X-=X.mean(0);X*=np.minimum(420/np.abs(X[:,0]).max(),440/np.abs(X[:,1]).max());X+=(540,960)
hub=max(range(60),key=lambda v:deg[v]);you=next(v for v in range(20,60) if deg[v]==2 and hub in A[v])
L=[("Your friends have more friends than you do.",.35),("That's not an insult. It's maths.",.35),"Here are sixty people. Every line is a friendship.","This is you, with two friends.",("And this is one of your friends. They have %d."%deg[hub],.3),"Popular people sit in lots of friend lists, so they get counted again, and again, and again.",("I built ten thousand groups like this. %d percent of people had fewer friends than their friends did."%PC,.35),("So if everyone seems more popular than you,",.1),"you're completely normal."]
wav,T=speak(L);TOTAL=T[-1][1]+.7;L=[l[0] if isinstance(l,tuple) else l for l in L]
def cap(c,t):
    i=max([k for k,(a,b) in enumerate(T) if t>=a-.05],default=0);w=L[i].split();a,b=T[i];n=[len(x)+2 for x in w];cum=np.cumsum([0]+n)/sum(n)*(b-a)+a
    k=min(int(np.searchsorted(cum,t,side='right'))-1,len(w)-1);k=max(k,0);ch=[w[j:j+4] for j in range(0,len(w),4)];
    if len(ch)>1 and len(ch[-1])==1:ch[-2]+=ch.pop()
    s=0
    for q in ch:
        if k<s+len(q):break
        s+=len(q)
    c.select_font_face('Poppins',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);z=86;c.set_font_size(z);W0=sum(c.text_extents(x+' ')[4] for x in q)
    if W0>980:z*=980/W0;c.set_font_size(z);W0=980
    x=540-W0/2
    for j,o in enumerate(q):
        c.move_to(x,410);c.set_source_rgb(*(YOU if s+j==k else INK));c.show_text(o);x+=c.text_extents(o+' ')[4]
def draw(c,t):
    p=lambda i:ease((t-T[i][0])/.6)
    grow=ease((t-T[2][0])/1.6) if t>=T[2][0] else 0;show=1 if t<T[2][0] else grow
    f3=t>=T[3][0];f4=t>=T[4][0];f5=t>=T[5][0];f6=t>=T[6][0]
    for v in range(60):
        for u in A[v]:
            if u>v:
                hot=(f3 and not f5 and you in(u,v)) or (f4 and not f6 and hub in(u,v));line(c,[tuple(X[v]),tuple(X[u])],(YOU if you in(u,v) and f3 else RED) if hot else (.35,.4,.55),5 if hot else 2.5,.9 if hot else .45*show)
    for v in range(60):
        less=sum(deg[u] for u in A[v])/deg[v]>deg[v];col=BLU
        if f6:col=RED if less else GRN
        if v==you and f3:col=YOU
        if v==hub and f4 and not f6:col=RED
        dot(c,*X[v],(11+deg[v]*2.2)*(1 if t>T[2][0]+v*.02 or t<T[2][0] else 0),col)
    if f3:tf(c,'YOU',X[you][0],X[you][1]-30,40,YOU,bold=True)
    if f4 and not f6:rr(c,X[hub][0]-125,X[hub][1]-104,250,58,16,BG,.9);tf(c,f'{deg[hub]} friends',X[hub][0],X[hub][1]-62,44,RED,bold=True)
    if f6:tf(c,'Red = fewer friends than their friends',540,1500,40,DIM)
    if f6:tf(c,'Assumes popular people attract more friends',540,1550,32,DIM,'Inter')
    cap(c,t)
go(draw,TOTAL,[(T[4][0],220,.2,.12),(T[6][0],440,.3,.1)],'x01-voice-friends.mp4',(1,T[3][1],T[4][1],T[6][1]),beat=None,extra=wav)
