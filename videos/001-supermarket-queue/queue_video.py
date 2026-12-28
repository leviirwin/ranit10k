"""Ran It 10,000 Times #1: is the other queue always faster?
Every number on screen comes from the simulations below."""
import random, subprocess, sys, math, wave, os
import numpy as np, cairocffi as C
W,H,FPS=1080,1920,30
BG=(.055,.065,.11);INK=(.96,.96,.93);DIM=(.60,.64,.74);YOU=(1,.78,.16);RED=(1,.36,.35);GRN=(.25,.85,.58);BLU=(.36,.55,.98)
N=10000
# sim 1: three equal queues, 4 people each (you are 4th), random serving times
r=random.Random(7)
races=[[[r.expovariate(1) for _ in range(4)] for _ in range(3)] for _ in range(N)]
win=np.cumsum([sum(x[1])==min(map(sum,x)) for x in races]);P=win[-1]/N
# sim 2: join-the-shortest of 3 queues vs one shared queue, same shoppers
def shop(seed,n=3):
    q=random.Random(seed);t=0;f=[0]*n;ends=[[] for _ in range(n)];a1=a2=c=0
    for i in range(400):
        t+=q.expovariate(.85*n);s=q.expovariate(1)
        L=[sum(e>t for e in z) for z in ends];m=min(L)
        k=q.choice([j for j in range(n) if L[j]==m])
        st=max(t,ends[k][-1] if ends[k] else 0);ends[k].append(st+s)
        j=f.index(min(f));s2=max(t,f[j]);f[j]=s2+s
        if i>=50: c+=1;a1+=st-t>5;a2+=s2-t>5
    return a1,a2,c
if os.path.exists('sim2.npy'):T=np.load('sim2.npy')
else:
    T=np.array([shop(s) for s in range(N)]).sum(0);np.save('sim2.npy',T)
LONG1=T[0]/T[2];LONG2=T[1]/T[2];CUT=1-LONG2/LONG1
print(f"your queue wins {P:.4f}; long waits {LONG1:.4f} -> {LONG2:.4f}; cut {CUT:.4f}")
# example race: a simulated one where you finish last
ex=next(x for x in races if sum(x[1])>1.4*sorted(map(sum,x))[1] and min(min(q) for q in x)>.15)

def ease(x): x=max(0,min(1,x)); return 1-(1-x)**3
def text(c,s,y,size,col=INK,bold=True,x=W/2,al='c',a=1):
    c.select_font_face('Poppins' if bold else 'Inter',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD if bold else C.FONT_WEIGHT_NORMAL)
    c.set_font_size(size);w=c.text_extents(s)[4]
    c.move_to(x-(w/2 if al=='c' else 0),y);c.set_source_rgba(*col,a);c.show_text(s)
def rr(c,x,y,w,h,q,col,a=1):
    if w<=0:return
    q=min(q,w/2,h/2);c.new_sub_path()
    for cx,cy,s in((x+w-q,y+q,-.5),(x+w-q,y+h-q,0),(x+q,y+h-q,.5),(x+q,y+q,1)):c.arc(cx,cy,q,s*math.pi,(s+.5)*math.pi)
    c.close_path();c.set_source_rgba(*col,a);c.fill()
def person(c,x,y,col,s=1):
    c.new_path();c.set_source_rgba(*col,1);c.arc(x,y-34*s,25*s,0,7);c.fill()
    rr(c,x-36*s,y-4*s,72*s,62*s,30*s,col)
XS=[250,540,830]
def till(c,x,y,col=(.2,.23,.34)):
    rr(c,x-95,y,190,84,18,col);rr(c,x-60,y+35,120,14,7,DIM,.6)
def race(c,t,data):
    done=[]
    for k,x in enumerate(XS):
        cum=np.cumsum(data[k]);done.append(t>=cum[-1])
        till(c,x,600,GRN if done[k] and k!=1 else (.2,.23,.34))
        for i in range(4):
            if t>=cum[i]:continue
            y=790+150*sum(1-ease((t-cum[j])/.25) if t>=cum[j] else 1 for j in range(i))
            me=k==1 and i==3
            person(c,x,y,YOU if me else BLU)
            if me:text(c,'YOU',y+20,34,YOU,x=x+88)
    return done
D=[3.0,6.0,6.0,5.5,3.0];S=np.cumsum([0]+D);TOTAL=S[-1]
rate=max(map(sum,ex))/5.8
def frame(t):
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s);c.set_source_rgb(*BG);c.paint()
    k=min(int(np.searchsorted(S,t,side='right'))-1,4);u=t-S[k]
    if k==0:
        text(c,'The other queue is',330,82);text(c,'ALWAYS faster.',440,104,YOU);race(c,0,ex)
        if u>1.2:text(c,'Is it, though?',1450,76,a=ease((u-1.2)/.3))
    elif k==1:
        text(c,'3 queues. 4 people each.',330,70);text(c,'You pick the middle one.',430,70,YOU)
        d=race(c,u*rate,ex)
        if d[0] or d[2]:text(c,'Of course.' if u>4 else 'Another queue wins',1450,76,RED)
    elif k==2:
        n=max(1,int(N*ease(u/4.2)));p=win[n-1]/n
        text(c,'So I ran it',320,72);text(c,f'{n:,} times',440,120,YOU)
        for y,lab,v,col in((640,'Your queue is fastest',p,YOU),(920,'Another queue is faster',1-p,RED)):
            text(c,lab,y,54,x=110,al='l');rr(c,110,y+40,860,120,26,(.13,.15,.23));rr(c,110,y+40,860*v,120,26,col)
            text(c,f'{v*100:.0f}%',y+128,76,BG,x=140,al='l')
        if u>4.2:
            a=ease((u-4.2)/.3);text(c,'You lose 2 times in 3.',1270,80,a=a);text(c,'There are just more of them.',1360,52,DIM,a=a)
    elif k==3:
        text(c,'The fix: one shared line',330,74);text(c,'Next free till takes the next person',420,48,DIM)
        for x in XS:till(c,x,500)
        step=u/.75;b=int(step);fr=ease((step-b)/.6)
        def spot(i):
            if i<0:return XS[b%3],690
            row,col=divmod(i,5);return (180+col*180 if row%2 else 900-col*180),860+row*150
        for i in range(9,-1,-1):
            (x0,y0),(x1,y1)=spot(i),spot(i-1);person(c,x0+(x1-x0)*fr,y0+(y1-y0)*fr,YOU if i+b==6 else BLU,.9)
        if u>1.6:
            a=ease((u-1.6)/.4);text(c,f'{CUT*100:.0f}% fewer',1240,130,GRN,a=a);text(c,'really long waits',1335,72,a=a)
            text(c,f'{LONG1*100:.1f}% of shoppers, down to {LONG2*100:.1f}%',1415,46,DIM,a=a)
    else:
        text(c,"You're not unlucky.",760,88);text(c,"You're outnumbered.",880,84,YOU)
        text(c,'What should I run next?',1120,64,a=ease((u-.8)/.4))
    note={1:'One example run from the simulation',2:'Assumes equal queues and random serving times',3:'Long = over 5x the average serving time. Tills 85% busy.'}.get(k)
    if note:text(c,note,1530,34,DIM,False)
    s.flush();return s
def raw(s):return np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[:,:,2::-1]
if sys.argv[1]=='stills':
    for i,t in enumerate((1.8,4.2,8.6,14.6,19.5,22.5)):frame(t).write_to_png(f's{i}.png')
else:
    SR=44100;a=np.zeros(int(TOTAL*SR)+SR)
    def hit(t,f,d=.12,v=.3):
        n=int(d*SR*4);x=np.arange(n)/SR;i=int(t*SR);z=np.sin(2*np.pi*f*x)*np.exp(-x/d)*v;m=min(n,len(a)-i);a[i:i+m]+=z[:m]
    for b in np.arange(0,TOTAL,.5):hit(b,58,.09,.35)
    for b in np.arange(.25,TOTAL,.5):hit(b,2400,.012,.05)
    for q in ex:
        for e in np.cumsum(q):hit(S[1]+e/rate,880,.08,.22)
    for i in range(42):hit(S[2]+i*.1,500+i*14,.03,.12)
    for f in(523,659,784):hit(S[2]+4.2,f,.3,.14);hit(S[3]+1.6,f*1.12,.3,.14)
    a=np.tanh(a[:int(TOTAL*SR)]);w=wave.open('a.wav','wb');w.setparams((1,2,SR,0,'NONE',''));w.writeframes((a*30000).astype('<i2').tobytes());w.close()
    p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -i a.wav -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart -shortest tmp.mp4'.split(),stdin=subprocess.PIPE)
    for i in range(int(TOTAL*FPS)):p.stdin.write(raw(frame(i/FPS)).tobytes())
    p.stdin.close();assert p.wait()==0
    os.replace('tmp.mp4','supermarket-queue.mp4')
