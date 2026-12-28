import sys,random;sys.path.insert(0,'../../lib')
from kit import *
r=random.Random(15);N=10000;f=[]
for _ in range(N):
    n=1
    while r.randrange(6)!=5:n+=1
    f.append(n)
P=lambda k:sum(x<=k for x in f)/N;K90=next(k for k in range(1,60) if P(k)>=.9);print('6 rolls',P(6),'90% at',K90,P(K90))
while True:
    G=[[r.randrange(1,7) for _ in range(6)] for _ in range(9)]
    if sum(6 in g for g in G)==6:break
PIP={1:[(0,0)],2:[(-1,-1),(1,1)],3:[(-1,-1),(0,0),(1,1)],4:[(-1,-1),(1,1),(-1,1),(1,-1)],5:[(-1,-1),(1,1),(-1,1),(1,-1),(0,0)],6:[(-1,-1),(1,1),(-1,1),(1,-1),(-1,0),(1,0)]}
def die(c,x,y,s,n,col=INK,a=1):
    rr(c,x-s/2,y-s/2,s,s,s*.2,col,a);[dot(c,x+p*s*.26,y+q*s*.26,s*.09,BG,a) for p,q in PIP[n]]
def draw(c,t):
    if t<3.2:
        head(c,'Roll a dice 6 times.','You\'ll get a six... right?',s=76);n=1+int(t*7)*5%6 if t<1.8 else 6
        c.save();c.translate(540,900);c.rotate(math.sin(t*9)*.25*max(0,1.8-t));die(c,0,0,380,n,YOU if t>1.8 else INK);c.restore()
    elif t<12.5:
        u=t-3.2;k=int(u/.13);head(c,'9 people, 6 rolls each','Who gets a six?',s=74)
        for i,g in enumerate(G):
            for q in range(6):
                if i*6+q<k:
                    s=g[q]==6;out=k>=54 and 6 not in g;die(c,250+q*116,550+i*98,82,g[q],YOU if s else RED if out else INK,1 if s or out else .55)
            if k>=(i+1)*6:text(c,'yes' if 6 in g else 'no',565+i*98,44,GRN if 6 in g else RED,x=130)
        if k>=54:text(c,'3 of 9 never saw one',1470,64,RED)
        else:note(c,'One example group')
    elif t<18:
        results(c,t-12.5,'10,000 people','6 rolls each',[('Got at least one six',P(6),f'{P(6)*100:.0f}%',GRN,.3),('Never saw a six',1-P(6),f'{(1-P(6))*100:.0f}%',RED,1.4)],'A fair six-sided dice')
        if t>15.3:text(c,f'To be 90% sure: {K90} rolls',1290,70,a=ease((t-15.3)/.3))
    else:end(c,t-18,'"1 in 6" isn\'t','a promise.','Longest you waited for a six?')
go(draw,21.5,[(3.2+i*.13,880 if G[i//6][i%6]==6 else 420,.03 if G[i//6][i%6]!=6 else .12,.15) for i in range(54)]+[(10.3,196,.4,.22),(12.8,784,.3,.2),(13.9,392,.3,.2),(18,523,.4,.18)],'six-rolls.mp4',(2.5,8,12,17.3),beat=.52,bass=59)
