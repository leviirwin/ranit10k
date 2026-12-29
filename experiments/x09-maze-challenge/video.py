import sys,random;sys.path.insert(0,'../../lib')
from kit import *
# TEST: a challenge to do with your eyes, then an oddly satisfying reveal
import colorsys
from collections import deque
CW,RH,Z=21,23,45;X0=(1080-CW*Z)/2;Y0=520
def make(seed):
    r=random.Random(seed);op=set();seen={(CW//2,RH//2)};st=[(CW//2,RH//2)]
    while st:
        x,y=st[-1];n=[(x+a,y+b) for a,b in((1,0),(-1,0),(0,1),(0,-1)) if 0<=x+a<CW and 0<=y+b<RH and (x+a,y+b) not in seen]
        if not n:st.pop();continue
        m=r.choice(n);op.add(frozenset(((x,y),m)));seen.add(m);st.append(m)
    for _ in range(18):
        x,y=r.randrange(1,CW-1),r.randrange(1,RH-1);a,b=r.choice(((1,0),(0,1)));op.add(frozenset(((x,y),(x+a,y+b))))
    return op
def solve(op):
    s,g=(0,0),(CW-1,RH-1);D={s:0};pv={};q=deque([s])
    while q:
        x,y=q.popleft()
        for a,b in((1,0),(-1,0),(0,1),(0,-1)):
            m=(x+a,y+b)
            if frozenset(((x,y),m)) in op and m not in D:D[m]=D[(x,y)]+1;pv[m]=(x,y);q.append(m)
    p=[g]
    while p[-1]!=s:p.append(pv[p[-1]])
    return D,p[::-1]
bs=max(range(60),key=lambda s:(lambda D,p:len(p)*(110<len(p)<190)*(D[(CW-1,RH-1)]>.75*max(D.values())))(*solve(make(s))));OP=make(bs);D,PT=solve(OP);G=D[(CW-1,RH-1)];print('path',G,'of max',max(D.values()))
ct=lambda p:(X0+p[0]*Z+Z/2,Y0+p[1]*Z+Z/2);HS=7.0;FL=8.0;TOTAL=HS+FL+4.6
def draw(c,t):
    bg(c,(.02,.02,.04));f=max(0,min(1,(t-HS)/FL))*G
    if t>=HS:
        for y in range(RH):
            for x in range(CW):
                d=D[(x,y)]
                if d<=f+1:
                    h=colorsys.hsv_to_rgb((d/G*.85+.5)%1,.75,1);a=1 if t<HS+FL else 1-.72*ease((t-HS-FL)/.5);fr=max(0,min(1,1-(f-d)/3));gr=min(1,max(0,(f+1-d)/2)) if t<HS+FL else 1
                    rr(c,X0+x*Z,Y0+y*Z,Z+1,Z+1,0,mix(h,(1,1,1),fr*.8),a*.9*gr)
    if t>=HS+FL:n=max(2,int(ease((t-HS-FL)/1.3)*len(PT)));line(c,[ct(p) for p in PT[:n]],(1,1,1),15)
    c.new_path()
    for y in range(RH):
        for x in range(CW):
            a,b=X0+x*Z,Y0+y*Z
            if x<CW-1 and frozenset(((x,y),(x+1,y))) not in OP:c.move_to(a+Z,b);c.line_to(a+Z,b+Z)
            if y<RH-1 and frozenset(((x,y),(x,y+1))) not in OP:c.move_to(a,b+Z);c.line_to(a+Z,b+Z)
    c.rectangle(X0,Y0,CW*Z,RH*Z);c.set_line_width(5);c.set_line_cap(C.LINE_CAP_ROUND);c.set_source_rgb(.8,.84,1);c.stroke()
    dot(c,*ct((0,0)),15,GRN);dot(c,*ct((CW-1,RH-1)),15,RED)
    if t<HS:
        text(c,'Find the way out',290,96);text(c,f'before the flood: {math.ceil(HS-t)}',400,72,YOU);tf(c,'Start',X0,500,34,GRN,al='l',bold=True);tf(c,'Exit',X0+CW*Z,1600,34,RED,al='r',bold=True)
    elif t<HS+FL:text(c,'Too late.' if t>HS+.1 else '',290,110,RED);text(c,f'{sum(d<=f for d in D.values())/len(D)*100:.0f}% flooded',400,64,DIM)
    else:text(c,'That was the way.',290,96);text(c,'Did you beat it?',400,80,YOU)
go(draw,TOTAL,[(i,880,.05,.2) for i in range(7)]+[(HS+i*FL/90,180+i*9,.05,.09) for i in range(90)]+[(HS+FL+i*.05,600+i*30,.05,.1) for i in range(26)],'x09-maze-challenge.mp4',(2,HS+4,HS+FL-.3,TOTAL-1),beat=.5,bass=48)
