import sys,random;sys.path.insert(0,'../../lib')
from kit import *
r=random.Random(14);N=10000;W=[0]*100
for _ in range(N):
    v=[r.random() for _ in range(100)];b=v.index(max(v))
    if b==0:W[0]+=1;continue
    m=v.index(max(v[:b]))
    for k in range(m+1,b+1):W[k]+=1
P=[w/N for w in W];top=max(range(100),key=lambda k:P[k]);print('37:',P[37],'best k',top,P[top],'k=0',P[0])
while True:
    v=[r.random() for _ in range(100)];m=max(v[:37]);j=next((i for i in range(37,100) if v[i]>m),None)
    if j and v[j]==max(v) and 60<j<85:break
def draw(c,t):
    if t<4:
        head(c,'100 flats to view.','One at a time. No going back.',s=72)
        for i in range(12):
            q=ease((t-i*.12)/.3);x=150+(i%4)*205;y=600+(i//4)*230;rr(c,x,y+(1-q)*60,165,180,16,(.25,.29,.42),q);[rr(c,x+25+a*65,y+30+b*70+(1-q)*60,50,45,6,YOU if (i*3+a+b)%4==0 else OFF,q) for a in(0,1) for b in(0,1)]
        if t>1.8:text(c,'When do you say yes?',1430,80,YOU,a=ease((t-1.8)/.3))
    elif t<13:
        k=min(j+1,int((t-4)/7*(j+1))+1);head(c,'Look at 37. Take none.' if k<=37 else 'Now take the first one','' if k<=37 else 'that beats them all',s=72)
        if k<=37:text(c,'Just learn what good looks like',430,56,DIM)
        for i in range(k):
            h=60+v[i]*640;rr(c,95+i*8.95,1330-h,7,h,3,GRN if i==j else (.35,.4,.55) if i<37 else BLU)
        if k>=37:line(c,[(95,1330-60-m*640),(985,1330-60-m*640)],YOU,3,.8)
        text(c,f'Flat {k}'+(': the best of all 100!' if k==j+1 else ''),1430,60,GRN if k==j+1 else INK);note(c,'Taller = better. One example where the rule works')
    elif t<19:
        results(c,t-13,'10,000 searches','How often you get the very best one',[('Pick one at random',.01,'1%',RED,.3),('Look at 37, then choose',P[37],f'{P[37]*100:.0f}%',GRN,1.6)],'Flats come in random order. Rejected ones are gone')
        if t>16.5:text(c,'Looking longer does worse:',1290,56,a=ease((t-16.5)/.3));text(c,f'after 70 it drops to {P[70]*100:.0f}%',1370,56,DIM,a=ease((t-16.5)/.3))
    else:end(c,t-19,'Look at a third.','Then trust yourself.','Flats, jobs... or dates?')
go(draw,22.5,[(4+i*7/(j+1),300+v[i]*500,.03,.13) for i in range(j)]+[(11,988,.5,.22),(13.3,220,.3,.2),(14.6,784,.3,.2),(19,523,.4,.18)],'when-to-stop.mp4',(2.8,7,12.4,18.3),beat=.5,bass=57)
