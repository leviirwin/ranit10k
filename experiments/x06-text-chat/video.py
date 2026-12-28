import sys,random;sys.path.insert(0,'../../lib')
from kit import *
# TEST: a story told as a text chat, light theme, a joke at the end
r=random.Random(6);N=10000;ODDS=math.comb(59,6);w1=w2=0;SAM=frozenset((7,14,23,31,42,55))
for _ in range(N):
    d=frozenset(r.sample(range(1,60),6));w1+=d==frozenset(range(1,7));w2+=d==SAM
YR=ODDS/104;print('wins',w1,w2,'odds 1 in',ODDS,'years',YR);YS=f'{round(YR,-3):,.0f}'
PG=(.955,.95,.965);INK2=(.13,.12,.17);ME=(.42,.28,.86);TH=(.87,.865,.895)
M=[(0.0,'s',['what lottery numbers','should I get']),(1.3,'m',['1 2 3 4 5 6']),(2.6,'s',['lol that will NEVER','come up']),(4.0,'m',['same odds as yours']),(5.2,'s',['prove it']),(6.2,'m',['simulating 10,000 draws']),(7.2,'A',330),(10.6,'s',['so its a draw']),(11.8,'m',['want me to keep going','til one of us wins?']),(13.4,'s',['go on then']),(14.4,'B',330),(17.6,'s',['see you then x'])]
TOTAL=20.5
def ht(m):return m[2]+26 if m[1] in 'AB' else 58*len(m[2])+66
def draw(c,t):
    bg(c,PG);on=[m for m in M if m[0]<=t];y=330;tot=0
    for m in on:tot+=ht(m)*ease((t-m[0]+.12)/.25)
    y=330-max(0,tot-1130)
    for m in on:
        q=ease((t-m[0]+.12)/.25);h=ht(m)
        if m[1] in 'AB':
            c.save();rr(c,60,y,960,m[2],30,BG,q)
            if m[1]=='A':
                n=int(N*ease((t-m[0])/2.4));tf(c,f'{n:,} draws',540,y+82,60,INK,bold=True)
                for i,(l,v) in enumerate((('1 2 3 4 5 6',w1),('Sam: 7 14 23 31 42 55',w2))):tf(c,l,110,y+165+i*70,44,INK,al='l');tf(c,f'{v} wins',970,y+165+i*70,48,RED,al='r',bold=True)
                tf(c,'6 numbers from 59',540,y+300,28,DIM,'Inter')
            else:
                tf(c,'Average wait for a jackpot',540,y+75,46,DIM);n=float(YS.replace(',',''))*ease((t-m[0])/1.5);tf(c,f'{round(n,-3):,.0f} years',540,y+195,110,YOU,bold=True,fit=860);tf(c,'One ticket each draw, 2 draws a week',540,y+285,30,DIM,'Inter')
            c.restore()
        else:
            c.select_font_face('Inter');c.set_font_size(50);w=max(c.text_extents(l)[4] for l in m[2])+76;me=m[1]=='m';x=1020-w if me else 60
            rr(c,x,y,w*max(.3,q),h-24,38,ME if me else TH,q)
            if q>.6:
                for i,l in enumerate(m[2]):tf(c,l,x+38,y+62+i*58,50,(1,1,1) if me else INK2,'Inter',al='l')
        y+=h*q
    nx=next((m for m in M if t<m[0]),None)
    if nx and nx[1]=='s' and nx[0]-t<.75:
        rr(c,60,y,150,76,38,TH);[dot(c,100+i*36,y+38+6*math.sin(t*12-i),9,(.55,.53,.62)) for i in range(3)]
    c.rectangle(0,0,1080,300);c.set_source_rgb(*PG);c.fill();dot(c,540,165,58,(.95,.62,.35));tf(c,'S',540,187,62,(1,1,1),bold=True);tf(c,'Sam',540,272,42,INK2,bold=True);line(c,[(0,300),(1080,300)],TH,3)
    if t>18.7:q=ease((t-18.7)/.3);rr(c,90,1560,900,110,55,ME,q);tf(c,'Send this to your lottery friend',540,1634,48,(1,1,1),a=q,bold=True)
go(draw,TOTAL,[(m[0],760 if m[1]=='s' else 980 if m[1]=='m' else 440,.05,.25) for m in M]+[(7.2+i*.08,500+i*12,.02,.08) for i in range(29)]+[(15.9,659,.4,.2)],'x06-text-chat.mp4',(3.2,9.8,16.3,19.5),beat=None)
