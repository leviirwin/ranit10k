import sys,random;sys.path.insert(0,'../../lib')
from kit import *
r=random.Random(2);N=10000;runs=[]
for _ in range(N):
    got=set();n=0;at=[]
    while len(got)<100:
        n+=1;s=r.randrange(100)
        if s not in got:got.add(s);at.append((n,s))
    runs.append(at)
AVG=sum(x[-1][0] for x in runs)/N;HALF=sum(x[49][0] for x in runs)/N;LAST=sum(x[99][0]-x[98][0] for x in runs)/N
print(f'avg {AVG:.1f} half {HALF:.1f} last {LAST:.1f}')
ex=min(runs,key=lambda x:abs(x[-1][0]-AVG)+abs(x[99][0]-x[98][0]-LAST));T=ex[-1][0]
def grid(c,n):
    k=0;got={s:a for a,s in ex if a<=n}
    for i in range(100):
        x=135+(i%10)*82;y=560+(i//10)*82
        if i in got:
            q=ease((n-got[i])/6);rr(c,x+35-35*q,y+35-35*q,70*q,70*q,14,[YOU,RED,GRN,BLU][(i*7)%4])
            text(c,str(i+1),y+46,28,BG,x=x+35,a=q)
        else:rr(c,x,y,70,70,14,OFF)
    return len(got)
def draw(c,t):
    if t<2.8:
        text(c,'100 stickers in the album.',320,74);text(c,'How many must you buy?',430,84,YOU);grid(c,0)
        if t>1.2:text(c,'It is not close to 100.',1480,62,a=ease((t-1.2)/.3))
    elif t<12.5:
        n=min(T,(t-2.8)/9*T);g=grid(c,n)
        text(c,f'Bought: {int(n)}',330,110,YOU);text(c,f'Found: {g} of 100',440,64)
        if g==99:text(c,'ONE sticker left...',1480,72,RED)
        elif g==100:text(c,'Finally.',1480,72,GRN)
        else:text(c,'One typical run, bought one at a time',1480,36,DIM,False)
    elif t<18:
        u=t-12.5;text(c,'I filled 10,000 albums',330,76);text(c,f'{AVG:.0f} stickers',500,140,YOU);text(c,'on average, to fill one',580,54,DIM)
        for y,l,v,col,d in((760,'The whole first half',HALF,GRN,.8),(1030,'Just the very last sticker',LAST,RED,1.8)):
            q=ease((u-d)/.7)
            if q>0:text(c,l,y,54,x=110,al='l');rr(c,110,y+40,860*v/LAST*q,120,26,col);text(c,f'{v*q:.0f}',y+128,76,BG,x=145,al='l',a=q)
        note(c,'Assumes every sticker is equally common, no swaps')
    else:
        u=t-18;text(c,'The last sticker costs more',720,72);text(c,'than the first 50.',820,88,YOU);text(c,'This is why you swap.',1080,72,a=ease((u-.9)/.4))
hits=[(2.8+a/T*9,520+i*5,.04,.16) for i,(a,s) in enumerate(ex)]+[(12.5,523,.3,.15),(13.3,659,.3,.15),(14.3,784,.3,.15),(18,392,.4,.18)]
go(draw,21.5,hits,'sticker-album.mp4',(1.8,6,11,16.5))
