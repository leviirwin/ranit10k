import sys,random,datetime;sys.path.insert(0,'../../lib')
from kit import *
r=random.Random(3);N=10000;first=[];runs=[]
for _ in range(N):
    seen=[]
    while True:
        d=r.randrange(365)
        if d in seen:seen.append(d);break
        seen.append(d)
    first.append(len(seen));runs.append(seen)
P=[sum(f<=n for f in first)/N for n in range(61)]
print('P23',P[23],'P50',P[50],'median',sorted(first)[N//2])
ex=next(x for x in runs if len(x)==23 and 3<x.index(x[-1])<18)
lab=lambda d:(datetime.date(2025,1,1)+datetime.timedelta(d)).strftime('%-d %b')
pos=[(170+(i%5)*185,600+(i//5)*175) for i in range(23)];m=ex.index(ex[-1])
def draw(c,t):
    if t<3:
        text(c,'How many people until',320,78);text(c,'two share a birthday?',425,84,YOU)
        text(c,'365 days',800,150,a=ease(t/.3));text(c,'so... about 183?',920,72,DIM,a=ease((t-.9)/.3))
        if t>1.9:text(c,'Way fewer.',1160,120,RED,a=ease((t-1.9)/.25))
    elif t<12.5:
        n=min(23,int((t-3)/.33)+1);done=t>3+23*.33+.2
        text(c,f'{n} {"person" if n==1 else "people"}',350,130,YOU);text(c,'A match!' if done else 'No match yet',460,64,GRN if done else DIM)
        if done:
            q=ease((t-10.8)/.5);(x0,y0),(x1,y1)=pos[m],pos[22];c.new_path();c.move_to(x0,y0);c.line_to(x0+(x1-x0)*q,y0+(y1-y0)*q);c.set_line_width(12);c.set_source_rgb(*GRN);c.stroke()
        for i in range(n):
            q=ease((t-3-i*.33)/.2);x,y=pos[i];on=done and i in(m,22);dot(c,x,y,62*q,GRN if on else BLU,1 if on or not done else .35)
            text(c,lab(ex[i]),y+10,28,BG if on else INK,x=x,a=q,fit=110)
        note(c,'One example room. Random birthdays, no leap years')
    elif t<18.5:
        u=t-12.5;text(c,'10,000 random rooms',320,76);text(c,'Chance of a shared birthday',410,50,DIM)
        X=lambda n:130+n*14;Y=lambda p:1330-p*760
        for p in(0,.5,1):
            c.new_path();c.move_to(130,Y(p));c.line_to(970,Y(p));c.set_line_width(2);c.set_source_rgb(*OFF);c.stroke();text(c,f'{p*100:.0f}%',Y(p)-12,32,DIM,False,x=130,al='l')
        k=60*ease(u/1.8);c.new_path()
        for n in range(1,int(k)+1):c.line_to(X(n),Y(P[n]))
        c.set_line_width(12);c.set_source_rgb(*BLU);c.stroke()
        for n in(0,20,40,60):text(c,str(n),1385,34,DIM,False,x=X(n))
        text(c,'people in the room',1440,38,DIM,False)
        if u>1.8:
            a=ease((u-1.8)/.3);dot(c,X(23),Y(P[23]),20*a,YOU);text(c,f'23 people: {P[23]*100:.0f}%',Y(P[23])+80,60,YOU,x=X(23)+30,al='l',a=a)
        if u>3.2:
            a=ease((u-3.2)/.3);dot(c,X(50),Y(P[50]),20*a,GRN);text(c,f'50 people: {P[50]*100:.0f}%',Y(P[50])+235,50,GRN,x=975,al='r',a=a)
        note(c,'Assumes birthdays are spread evenly through the year')
    else:
        u=t-18.5;text(c,'Everyone gets compared',720,80);text(c,'with everyone, not just you.',820,72,YOU);text(c,'23 people = 253 pairs',1080,76,a=ease((u-.8)/.4))
hits=[(3+i*.33,440+i*18,.05,.2) for i in range(23)]+[(10.8,f,.4,.14) for f in(659,831,988)]+[(14.3,784,.3,.18),(15.7,988,.3,.18),(18.5,523,.4,.16)]
go(draw,22,hits,'shared-birthday.mp4',(2.5,8,11.6,17.5),beat=.66,bass=65)
