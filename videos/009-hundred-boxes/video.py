import sys,random;sys.path.insert(0,'../../lib')
from kit import *
r=random.Random(9);N=10000;ok=0;rnd=0;ex=None
def loops(p):
    seen=[0]*100;o=[]
    for i in range(100):
        if not seen[i]:
            q=[];j=i
            while not seen[j]:seen[j]=1;q.append(j);j=p[j]
            o.append(q)
    return o
for _ in range(N):
    p=list(range(100));r.shuffle(p);l=loops(p);m=max(map(len,l));ok+=m<=50;rnd+=all(r.random()<.5 for _ in range(100))
    if ex is None and m<=50 and 16<=len(l[0])<=20:ex=(p,l[0])
print('loops',ok/N,'guess',rnd/N);p,LP=ex;n=len(LP)
def xy(i):return 135+(i%10)*82,560+(i//10)*82
def draw(c,t):
    if t<4.5:
        head(c,'100 people. 100 boxes.','Find your own number.',s=74)
        for i in range(100):rr(c,*xy(i),70,70,12,(.25,.29,.42));text(c,str(i+1),xy(i)[1]+46,28,INK,x=xy(i)[0]+35)
        if t>1.5:text(c,'Each may open only 50.',1470,64,a=ease((t-1.5)/.3))
        if t>2.7:text(c,'If ONE person fails, all lose.',1545,46,RED,a=ease((t-2.7)/.3))
    elif t<13:
        u=t-4.5;k=min(n,int(u/.36)+1);head(c,'The trick: start at your number,','then go where the box tells you',s=66)
        for i in range(100):
            x,y=xy(i);on=i in LP[:k];rr(c,x,y,70,70,12,YOU if on else OFF);text(c,str((p[i] if on else i)+1),y+46,28,BG if on else DIM,x=x+35)
        c3=[(xy(i)[0]+35,xy(i)[1]+35) for i in LP[:k]];line(c,c3,INK,4,.55)
        if k==n:x,y=xy(LP[-1]);rr(c,x-6,y-6,82,82,16,GRN);text(c,'1',y+46,30,BG,x=x+35);text(c,f'Found it in {n} boxes',1480,68,GRN)
        else:text(c,f'Person 1, box {k}',1480,60)
    elif t<18.5:results(c,t-13,'10,000 tries each','How often all 100 people win',[('Everyone guesses',0.004,f'{rnd} wins',RED,.3),('Everyone follows the loop',ok/N,f'{ok/N*100:.0f}%',GRN,1.5)],'Numbers shuffled at random. No talking once it starts')
    else:end(c,t-18.5,'Same boxes.','Better plan.','Would you trust 99 strangers?')
go(draw,22,[(4.5+i*.36,440+i*22,.05,.2) for i in range(n)]+[(4.5+n*.36,988,.4,.2),(13.3,220,.4,.2),(14.5,784,.4,.2),(18.5,523,.4,.18)],'hundred-boxes.mp4',(3.4,8,12.5,17.5),beat=.6,bass=58)
