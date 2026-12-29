import sys,random;sys.path.insert(0,'../../lib')
from kit import *
# TEST: pick a colour and stay to the finish. Real physics, camera follows
COL=[RED,BLU,GRN,YOU,(.75,.45,.98)];NAME=['RED','BLUE','GREEN','YELLOW','PURPLE'];FIN=7600;MR=30
def course(seed):
    r=random.Random(seed);pg=[];sg=[];y=500
    for b in range(5):
        if b%2==0:
            for row in range(5):
                for i in range(6):pg.append((130+i*164+(82 if row%2 else 0),y+row*135,20))
            y+=5*135+60
        else:
            for q in range(3):
                left=(q+b//2)%2;sg.append(((40,y+q*230),(690+r.randint(-40,60),y+q*230+150)) if left else ((1040,y+q*230),(390-r.randint(-40,60),y+q*230+150)))
            y+=3*230+150
    return pg,sg,y
PG,SG,Y=course(1);FIN=Y+150;PA=np.array(PG,float)
def race(seed):
    r=random.Random(seed);x=np.array([[250+i*145+r.uniform(-8,8),330+r.uniform(-10,10)] for i in range(5)]);v=np.zeros((5,2));F=[];hit=[];done=[];n=12;dt=1/30/n
    for f in range(30*45):
        for s in range(n):
            v[:,1]+=1900*dt;v*=(1-.12*dt);x+=v*dt
            for i in range(5):
                if x[i,1]>FIN+400:v[i]=0;x[i,1]=FIN+400;continue
                if x[i,0]<40+MR:x[i,0]=40+MR;v[i,0]=abs(v[i,0])*.6
                if x[i,0]>1040-MR:x[i,0]=1040-MR;v[i,0]=-abs(v[i,0])*.6
                d=x[i]-PA[:,:2];q=np.hypot(d[:,0],d[:,1]);j=q.argmin()
                if q[j]<MR+20:
                    nn=d[j]/q[j];x[i]=PA[j,:2]+nn*(MR+20);w=v[i]@nn
                    if w<0:
                        v[i]-=1.55*w*nn;v[i,0]+=r.uniform(-30,30)
                        if w<-160:hit.append((f/30,i))
                for a,b in SG:
                    ax,ay=a;bx,by=b;L2=(bx-ax)**2+(by-ay)**2;u=max(0,min(1,((x[i,0]-ax)*(bx-ax)+(x[i,1]-ay)*(by-ay))/L2));dx=x[i,0]-ax-u*(bx-ax);dy=x[i,1]-ay-u*(by-ay);z=math.hypot(dx,dy)
                    if z<MR+9 and z>0:
                        nn=np.array((dx/z,dy/z));x[i]+=nn*(MR+9-z);w=v[i]@nn
                        if w<0:v[i]-=1.35*w*nn
            for i in range(5):
                for j in range(i):
                    d=x[i]-x[j];z=math.hypot(*d)
                    if 0<z<2*MR:
                        nn=d/z;x[i]+=nn*(2*MR-z)/2;x[j]-=nn*(2*MR-z)/2;w=(v[i]-v[j])@nn
                        if w<0:v[i]-=.85*w*nn;v[j]+=.85*w*nn
        for i in range(5):
            if x[i,1]>=FIN and i not in done:done.append(i)
        F.append(x.copy())
        if len(done)>=1 and f/30>TW(F,done):break
    return F,hit,done
def TW(F,done):
    TW.t=getattr(TW,'t',None) if len(done)>1 or getattr(TW,'n',0)==id(F) else None
    if getattr(TW,'n',0)!=id(F):TW.n=id(F);TW.t=len(F)/30+1.5
    return TW.t
best=None
for s in range(14):
    F,h,d=race(s);n=len(F)/30
    if not d:continue
    A=np.array(F)[:,:,1];sw=(np.diff(A[30:].argmax(1))!=0).sum();print(s,round(n,1),NAME[d[0]],'lead changes',sw)
    if 12<n<24 and (best is None or sw>best[0]):best=(sw,F,h,d)
sw,F,HT,DN=best;I=1.8;TOTAL=I+len(F)/30+1.6;A=np.array(F)
cam=[];y0=0
for f in range(len(F)):
    tgt=min(max(0,A[f,:,1].max()-1080),FIN-1250);y0+=(tgt-y0)*.09;cam.append(y0)
def draw(c,t):
    z=min(len(F)-1.001,max(0,t-I)*30);f=int(z);m=z-f;AF=A[f]+(A[f+1]-A[f])*m;o=cam[f]+(cam[f+1]-cam[f])*m;e=A[f,:,1].max()>=FIN
    for a in(28,1040):rr(c,a,470 if o<470 else 0,12,1920,4,OFF)
    for x,y,q in PG:
        if -40<y-o<1960:dot(c,x,y-o,q,(.36,.41,.56))
    for a,b in SG:
        if -200<a[1]-o<1960:line(c,[(a[0],a[1]-o),(b[0],b[1]-o)],(.36,.41,.56),18)
    if FIN-o<1960:
        for i in range(26):
            for j in range(2):rr(c,40+i*38.5,FIN-o+j*30,38.5,30,0,INK if (i+j)%2 else (.1,.1,.14))
    for i in range(5):
        x,y=AF[i];y-=o
        if y<230 and t>I:y=226;line(c,[(x-14,250),(x,234),(x+14,250)],COL[i],6)
        else:dot(c,x,y,MR,COL[i]);dot(c,x-9,y-10,8,INK,.6)
    c.rectangle(0,0,1080,215);c.set_source_rgba(*BG,.93);c.fill()
    if t<I:text(c,'Pick a colour. No switching.',150,72,INK)
    elif e:w=DN[0];text(c,f'{NAME[w]} WINS',160,110,COL[w])
    else:l=A[f,:,1].argmax();text(c,f'{NAME[l]} leads',155,88,COL[l])
go(draw,TOTAL,[(I+t,500+i*90,.03,.12) for t,i in HT]+[(I+len(F)/30-1.5,f,.5,.15) for f in(523,659,784)],'x04-marble-race.mp4',(.8,6,13,TOTAL-1),beat=.35,bass=55)
