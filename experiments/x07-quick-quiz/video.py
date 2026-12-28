import sys,random;sys.path.insert(0,'../../lib')
from kit import *
# TEST: beat the clock. Bright colours, three questions, a score to comment
r=random.Random(7);N=10000
a1=sum(len({r.randrange(365) for _ in range(30)})<30 for _ in range(N))/N
def lg():
    b=s=1;p=r.random()<.5
    for _ in range(99):q=r.random()<.5;s=s+1 if q==p else 1;p=q;b=max(b,s)
    return b
z=sorted(lg() for _ in range(N));a2=z[N//2];a3=sum(all(r.randrange(6) for _ in range(6)) for _ in range(N))/N;print(a1,a2,a3)
Q=[((.36,.2,.78),['30 people in a room.','Chance two share a','birthday?'],['30%','50%','70%'],2,f'{a1*100:.0f}% in 10,000 rooms'),((.05,.45,.62),['Flip a coin 100 times.','Usual longest streak','of the same side?'],['3 in a row','7 in a row','15 in a row'],1,f'{a2} was the middle result'),((.85,.27,.3),['Roll a dice 6 times.','Chance you never','see a six?'],['1 in 3','1 in 10','1 in 36'],0,f'{a3*100:.0f}% never saw one')]
assert round(a1*10)==7 and a2==7 and round(a3*3)==1
I=1.2;TH=3.6;RV=1.9;D=TH+RV;TOTAL=I+3*D+2.6;W1=(1,1,1);DK=(.09,.07,.16)
def draw(c,t):
    if t<I:bg(c,YOU);tf(c,'3 questions.',540,760,120,DK,bold=True);tf(c,'Most people get 1.' if False else 'Beat the clock.',540,900,96,DK,bold=True);return
    k=int((t-I)//D);u=(t-I)-k*D
    if k>2:
        bg(c,YOU);u=t-I-3*D;tf(c,'Your score?',540,640,130,DK,bold=True)
        for i,l in enumerate(('0  =  very human','1  =  lucky','2  =  suspicious','3  =  you simulated it')):
            if u>.25*i+.2:tf(c,l,230,820+i*105,66,DK,al='l',bold=True)
        tf(c,'Comment it. Be honest.',540,1330,62,DK,bold=True);return
    col,q,op,ans,fact=Q[k];bg(c,col);e=ease(u/.25);tf(c,f'{k+1} / 3',540,250,54,W1,a=.8,bold=True)
    for i,l in enumerate(q):tf(c,l,540,375+i*98,84,W1,bold=True,a=e,fit=960)
    rv=u>TH
    for i,o in enumerate(op):
        y=700+i*170;good=rv and i==ans;rr(c,130,y,820,138,40,W1 if not rv or good else mix(col,W1,.25));tf(c,o,540,y+92,72,(.08,.55,.3) if good else col if not rv else mix(col,W1,.55),bold=True)
        if good:line(c,[(190,y+72),(215,y+98),(262,y+42)],(.08,.55,.3),13)
    if not rv:
        f=1-u/TH;c.new_path();c.arc(540,1375,95,-math.pi/2,-math.pi/2+2*math.pi*f);c.set_line_width(24);c.set_line_cap(C.LINE_CAP_ROUND);c.set_source_rgb(*W1);c.stroke();tf(c,str(math.ceil(f*3)),540,1410,100,W1,bold=True)
    else:tf(c,fact,540,1400,64,W1,bold=True,a=ease((u-TH)/.2))
h=[]
for k in range(3):
    b=I+k*D;h+=[(b,392,.12,.25)]+[(b+i*.3,1500 if i%2 else 1200,.015,.2) for i in range(12)]+[(b+TH,784,.35,.22),(b+TH+.08,988,.35,.22)]
go(draw,TOTAL,h+[(I+3*D,523,.4,.2)],'x07-quick-quiz.mp4',(2.6,I+D+TH+.8,I+2*D+1.5,TOTAL-.8),beat=.3,bass=70)
