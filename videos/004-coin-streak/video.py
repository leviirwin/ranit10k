import sys,random;sys.path.insert(0,'../../lib')
from kit import *
r=random.Random(4);N=10000;runs=[];best=[]
def longest(f):
    b=(1,0);s=0
    for i in range(1,101):
        if i==100 or f[i]!=f[s]:
            if i-s>b[0]:b=(i-s,s)
            s=i
    return b
for _ in range(N):
    f=[r.random()<.5 for _ in range(100)];runs.append(f);best.append(longest(f))
P6=sum(b[0]>=6 for b in best)/N;P10=sum(b[0]>=10 for b in best)/N;cnt=[sum(b[0]==k for b in best)/N for k in range(3,13)]
med=sorted(b[0] for b in best)[N//2];print('P6',P6,'P10',P10,'median',med,cnt)
ex,(L,S0)=next((f,b) for f,b in zip(runs,best) if b[0]==med and 25<b[1]<70)
# two real rows of flips scroll past as a tape
def draw(c,t):
    if t<3:
        text(c,'Flip a coin 100 times.',320,82);text(c,'Longest streak?',440,104,YOU)
        a=abs(math.cos(t*7));c.save();c.translate(540,860);c.scale(max(.05,a),1);dot(c,0,0,210,YOU);dot(c,0,0,175,mix(YOU,BG,.18));text(c,'H' if math.cos(t*7)>0 else 'T',75,220,INK,x=0);c.restore()
        if t>1.3:text(c,'3 in a row? 4?',1300,76,a=ease((t-1.3)/.3))
    elif t<12.5:
        u=(t-3)/7.5;n=min(100,int(u*100)+1);run=1
        while run<n and ex[n-1-run]==ex[n-1]:run+=1
        so=longest(ex[:n]+[None]*0+[not ex[n-1]]*(100-n))[0] if n<100 else L
        text(c,f'Flip {n}',330,110,YOU)
        end=t>10.7
        text(c,f'{L} in a row' if end else f'Streak now: {run}',450,72,GRN if end else INK)
        for i in range(n):
            row,col=divmod(i,8);x=163+(col if row%2==0 else 7-col)*108;y=600+row*68
            hot=end and S0<=i<S0+L
            dot(c,x,y,30,GRN if hot else YOU if ex[i] else BLU,.25 if end and not hot else 1);text(c,'H' if ex[i] else 'T',y+13,34,BG,x=x,a=.4 if end and not hot else 1)
        text(c,'One typical run',1530,34,DIM,False)
    elif t<18.5:
        u=t-12.5;text(c,'10,000 sets of 100 flips',320,74);text(c,'Longest streak in each set',410,50,DIM)
        for i,v in enumerate(cnt):
            k=i+3;q=ease((u-i*.12)/.5);h=v/max(cnt)*620*q;x=115+i*86;rr(c,x,1180-h,70,h,12,GRN if k>=6 else OFF);text(c,str(k),1240,42,INK if k>=6 else DIM,x=x+35)
        if u>2:a=ease((u-2)/.3);text(c,f'{P6*100:.0f}% had 6 or more in a row',1370,72,GRN,a=a)
        if u>3.4:text(c,f'{P10*100:.0f}% even hit 10 or more',1455,50,DIM,a=ease((u-3.4)/.3))
        note(c,'Fair coin. Heads or tails streaks. Chart shows 3 to 12')
    else:
        u=t-18.5;text(c,'Real luck looks rigged.',760,88,YOU);text(c,'What should I run next?',1060,64,a=ease((u-.8)/.4))
hits=[(3+i*.075,700 if ex[i] else 520,.025,.13) for i in range(100)]+[(10.7,f,.4,.14) for f in(587,740,880)]+[(12.5+i*.12,400+i*50,.06,.15) for i in range(10)]+[(14.5,880,.3,.18)]
go(draw,21.5,hits,'coin-streak.mp4',(2.2,7,11.7,17.5),beat=.45,bass=52)
