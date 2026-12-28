import sys,random;sys.path.insert(0,'../../lib')
from kit import *
# TEST: 7 seconds, one fact, loops with no visible join
FELT=(.04,.24,.17);r=random.Random(52);o0=list(range(52));o1=o0[:];r.shuffle(o1);TOTAL=7.0
def pos(i):return 132+(i%8)*117,640+(i//8)*140
def card(c,n,x,y,rot=0,z=1):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(z,z);rr(c,-48,-62,96,124,12,(.97,.97,.95));s,v=divmod(n,13);col=(.82,.13,.16) if s in(1,2) else (.1,.1,.13)
    tf(c,['A','2','3','4','5','6','7','8','9','10','J','Q','K'][v],0,-4,50,col,bold=True);tf(c,'♠♥♦♣'[s],0,46,48,col,'DejaVu Sans');c.restore()
def draw(c,t):
    bg(c,FELT);A=[0]*52;B=[0]*52
    for i,n in enumerate(o0):A[n]=i
    for i,n in enumerate(o1):B[n]=i
    def mv(p,q,u,n):
        d=(n*37%52)/52*.5;e=max(0,min(1,(u-d)/.6));e=e*e*(3-2*e);(x0,y0),(x1,y1)=pos(p),pos(q);h=math.sin(e*math.pi);return x0+(x1-x0)*e+h*90*math.sin(n),y0+(y1-y0)*e-h*120*math.cos(n*2),h*(n%5-2)*.5,1+h*.35
    if t<.9:P=[(*pos(A[n]),0,1) for n in range(52)]
    elif t<2.4:P=[mv(A[n],B[n],(t-.9)/1.3,n) for n in range(52)]
    elif t<5.7:P=[(*pos(B[n]),0,1) for n in range(52)]
    else:P=[mv(B[n],A[n],(t-5.7)/1.17,n) for n in range(52)]
    for n in sorted(range(52),key=lambda n:P[n][3]):card(c,n,*P[n])
    if t<2.4:text(c,'Shuffle a deck of cards.',390,80)
    elif t<4.4:text(c,'That exact order has',340,76);text(c,'never existed before.',445,88,YOU)
    elif t<5.9:text(c,'Almost certainly',340,76);text(c,'in all of history.',445,88,YOU)
    else:text(c,'So do it again.',390,92)
go(draw,TOTAL,[(.9+i*.03,900+(i*131%700),.012,.13) for i in range(44)]+[(5.7+i*.025,900+(i*131%700),.012,.13) for i in range(44)]+[(2.4,440,.35,.2),(4.4,587,.35,.2)],'x05-seven-second-loop.mp4',(.4,1.6,3.2,5),beat=.875,bass=58)
