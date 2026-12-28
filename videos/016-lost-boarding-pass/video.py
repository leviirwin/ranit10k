"""100 seats, passenger 1 lost their boarding pass and sits anywhere. You board last. Do you get your seat?"""
import sys,random;sys.path.insert(0,'../../lib')
from kit import *
r=random.Random(16);N=10000
def flight():
    # passenger i owns seat i (0..99); you are passenger 99
    free=set(range(100));log=[]
    for p in range(100):
        s=r.choice(sorted(free)) if p==0 or p not in free else p
        free.remove(s);log.append(s)
    return log
R=[flight() for _ in range(N)]
assert all(f[99] in (0,99) for f in R)      # last seat is always yours or passenger 1's
k=0;run=[]
for i,f in enumerate(R):k+=f[99]==99;run.append(k/(i+1))
P=run[-1];MOVED=sum(sum(f[p]!=p for p in range(1,100)) for f in R)/N
print('your seat',P,'others moved on average',MOVED)
ex=next(f for f in R if f[99]==0 and sum(f[p]!=p for p in range(1,99))==4 and 15<f[0]<40)
mv=[p for p in range(1,99) if ex[p]!=p];print('displaced',[p+1 for p in mv])
place=list(range(100));random.Random(5).shuffle(place)   # where each numbered seat is on the plane
def xy(s):
    q=place[s];row,col=divmod(q,5);return 238+col*108+(64 if col>1 else 0),575+row*42
def seat(c,s,col,out=None):
    x,y=xy(s)
    if out:rr(c,x-5,y-5,102,44,12,out)
    if out and col==OFF:rr(c,x,y,92,34,9,BG)
    rr(c,x,y,92,34,9,col)
T0,T1=4.6,10.6
when=[3.4]+[T0+(p-1)/97*(T1-T0) for p in range(1,99)]+[12.1]
def plane(c,t):
    rr(c,205,535,670,905,120,(.09,.105,.165))
    for s in range(100):
        p=ex.index(s);on=t>=when[p]
        col=OFF if not on else YOU if p==99 else RED if p==0 or ex[p]!=p else BLU
        seat(c,s,col,YOU if s==99 else None)
        x,y=xy(s)
        if s==99:text(c,'YOURS' if not on else 'TAKEN',y+25,24,YOU if not on else BG,x=x+46)
        if on and p==0:text(c,'1',y+26,26,BG,x=x+46)
        if on and p==99:text(c,'YOU',y+26,26,BG,x=x+46)
def draw(c,t):
    if t<14.2:
        if t<3:text(c,'100 seats. One lost boarding pass.',320,76);text(c,'Do YOU get your seat?',430,88,YOU)
        elif t<T0:text(c,'Passenger 1 lost their pass',320,74);text(c,'and sits anywhere.',420,80,RED)
        elif t<11:text(c,'Everyone else takes their own seat',320,66);text(c,'If it\'s taken, they pick another',420,64,RED)
        elif t<12.1:text(c,'You board last.',320,90);text(c,'One seat left...',430,84,YOU)
        else:text(c,'Not your seat.',320,96,RED);text(c,'It was passenger 1\'s.',430,74)
        plane(c,t);n=sum(w<=t for w in when)
        if 3.4<=t<11:
            z=[p for p in mv if when[p]<=t<when[p]+1.0]
            if z:text(c,f'Passenger {z[-1]+1}: seat taken!',1500,52,RED)
            else:text(c,f'{n} on board',1500,48,DIM)
        elif t<3:text(c,'You board last',1500,52,DIM)
        note2='One example flight. Red = not in their own seat'
        if t>=3:text(c,note2,1560,32,DIM,False)
    elif t<19.5:
        u=t-14.2;n=max(1,int(N*ease(u/3.2)));q=run[n-1]
        text(c,f'{n:,} flights',330,110);text(c,'Did you get your own seat?',430,58,DIM)
        a=860*q;rr(c,110,640,860,300,34,RED);rr(c,110,640,a,300,34,GRN);c.rectangle(110+a-40,640,40,300);c.set_source_rgb(*GRN);c.fill()
        text(c,'Yes',745,60,BG,x=110+a/2);text(c,f'{q*100:.0f}%',865,110,BG,x=110+a/2)
        text(c,'No',745,60,BG,x=110+a+(860-a)/2);text(c,f'{(1-q)*100:.0f}%',865,110,BG,x=110+a+(860-a)/2)
        if u>3.4:
            b=ease((u-3.4)/.3);text(c,'A coin flip.',1110,100,YOU,a=b);text(c,'The last seat is always yours',1240,56,a=b);text(c,'or passenger 1\'s. Nobody else\'s.',1320,56,a=b)
        note(c,'Passenger 1 and anyone displaced choose at random')
    else:
        u=t-19.5;text(c,'99 people board before you',700,78);text(c,'and it\'s still 50/50.',805,84,YOU)
        q=ease((u-.7)/.35)
        if q>0:rr(c,540-430*q,1010,860*q,150,40,GRN);text(c,'Follow for a new simulation',1075,50,BG,a=q);text(c,'every day',1135,50,BG,a=q)
hits=[(3.4,196,.35,.28)]+[(w,170 if p in mv else 480+(p%5)*30,.2 if p in mv else .02,.24 if p in mv else .1) for p,w in enumerate(when[:99]) if p]+[(11,660,.12,.2),(12.1,185,.5,.28)]+[(14.2+i*.1,420+i*13,.03,.11) for i in range(32)]+[(17.6,784,.4,.2),(19.5,523,.4,.18),(20.2,784,.4,.18)]
go(draw,23,hits,'lost-boarding-pass.mp4',(0,5.9,12.8,18.6),beat=.5,bass=56)
