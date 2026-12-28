import sys,random;sys.path.insert(0,'../../lib')
from kit import *
# TEST: slow, quiet and personal instead of fast and clever
MO=(80-18)*12;H=lambda h:h/(365.25*24/12);yr=62
S=round(MO/3);WK=round(H(49*47*40));CH=round(MO*4.5/24);PH=round(MO*4/24);LEFT=MO-S-WK-CH-PH;print('months',MO,'sleep',S,'work',WK,'chores',CH,'phone',PH,'left',LEFT,'years left',LEFT/12)
PAPER=(.07,.065,.075);WARM=(.96,.92,.85);C0=(.86,.8,.72);SEG=[(S,(.27,.31,.45),'Sleep','8 hours a night'),(WK,(.45,.42,.42),'Work','40 hours a week until 67'),(CH,(.36,.45,.40),'Cooking, cleaning, washing, travel','4.5 hours a day'),(PH,(.78,.30,.27),'Your phone','4 hours a day')]
T0=[6.2,8.9,11.6,14.3];LT=17.6;TOTAL=26.0;F='DejaVu Serif'
def draw(c,t):
    bg(c,PAPER);e=0
    sq=[]
    for (n,col,_,_),s in zip(SEG,T0):sq+=[(col,s+.2+1.5*i/n) for i in range(n)]
    for i in range(MO):
        x=156+(i%24)*32;y=560+(i//24)*32;ap=ease((t-.3-i/MO*2.6)/.3)
        if ap<=0:continue
        col=C0;gl=0
        if i<len(sq):
            q=ease((t-sq[i][1])/.35);col=mix(C0,sq[i][0],q)
            if t>LT:col=mix(col,PAPER,.72*ease((t-LT)/1.5))
        elif t>LT:col=mix(C0,(1,.83,.45),ease((t-LT)/1.2))
        rr(c,x,y,26,26,5,col,ap)
    def say(a,b,s,z=62):
        q=ease((t-s)/.7);tf(c,a,540,350,z,WARM,F,a=q,fit=960)
        if b:tf(c,b,540,440,42,(.62,.58,.55),F,a=q,fit=960)
    if t<3.4:say('Every square is one month.',None,.2)
    elif t<T0[0]:say('Your life from 18 to 80.',f'{MO} months',3.4)
    elif t<LT:
        k=max(i for i in range(4) if t>=T0[i]);say(SEG[k][2],SEG[k][3],T0[k],66)
    elif t<22.4:say('This is what\'s left.',f'{LEFT} months. About {LEFT/12:.0f} years.',LT,72)
    else:say('What are you doing with yours?','Tag someone you\'d spend one with.',22.4,60)
    tf(c,'A rough average, not a prediction. Your hours will differ.',540,1625,28,(.45,.42,.41),'Inter')
P=[]
for i,ch in enumerate([(131,196,247),(110,165,262),(131,196,330),(98,147,247),(110,165,262),(131,196,330)]):
    for j,f in enumerate(ch):P+=[(i*4.35+j*.35,f,1.6,.10),(i*4.35+j*.35,f*2.002,1.1,.035)]
go(draw,TOTAL,P+[(LT,392,2,.12),(LT+.3,494,2,.1)],'x08-months-left.mp4',(4.5,10.2,16.5,20.5),beat=None)
