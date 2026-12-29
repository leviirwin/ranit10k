import sys,random;sys.path.insert(0,'../../lib')
from kit import *
# TEST: live battle, pick a side, no maths at all
AR=(60,520,960,960);R0=27
def battle(seed):
    g=np.random.default_rng(seed);n=40;k=np.repeat([0,1,2],n);x=np.empty((3*n,2))
    for q,(a,b) in enumerate([(300,760),(780,760),(540,1240)]):x[k==q]=g.normal((a,b),75,(n,2))
    v=np.zeros_like(x);F=[];ev=[]
    for f in range(30*40):
        d=x[None]-x[:,None];r=np.hypot(d[...,0],d[...,1])+np.eye(len(x))*1e6;prey=k[None]==((k[:,None]+2)%3);pred=k[None]==((k[:,None]+1)%3)
        rp=np.where(prey,r,1e6);j=rp.argmin(1);to=np.where((rp.min(1)<1e5)[:,None],d[np.arange(len(x)),j]/rp.min(1)[:,None],0)
        rq=np.where(pred,r,1e6);m=rq.argmin(1);aw=np.where((rq.min(1)<130)[:,None],-d[np.arange(len(x)),m]/rq.min(1)[:,None],0)
        sep=(-d/r[...,None]*np.clip((50-r)/50,0,1)[...,None]).sum(1)
        v=v*.86+to*.42+aw*.36+sep*.9+g.normal(0,.55,x.shape);s=np.hypot(*v.T)[:,None];v=np.where(s>5.2,v/s*5.2,v);x=x+v
        x[:,0]=x[:,0].clip(AR[0]+R0,AR[0]+AR[2]-R0);x[:,1]=x[:,1].clip(AR[1]+R0,AR[1]+AR[3]-R0)
        c0=(r<44)&pred
        for a in np.where(c0.any(1))[0]:
            if k[a]==(k[c0[a].argmax()]+2)%3:k[a]=(k[a]+1)%3;ev.append(f)
        F.append((x.copy(),k.copy()))
        if len(set(k))==1:return F,ev
    return F,ev
best=None
for s in range(40):
    F,ev=battle(s)
    if len(set(F[-1][1]))==1 and 30*15<len(F)<30*21:
        c3=np.array([np.bincount(k,minlength=3) for _,k in F]);lead=c3.argmax(1);sw=(np.diff(lead)!=0).sum();w=F[-1][1][0];low=c3[:,w].min()
        if best is None or low<best[0]:best=(low,s,F,ev,c3)
low,s,F,ev,CT=best;WIN=F[-1][1][0];NM=['ROCK','PAPER','SCISSORS'];CL=[(.72,.74,.8),YOU,RED];print('seed',s,'len',len(F)/30,'winner',NM[WIN],'lowest point of winner',low)
def icon(c,k,x,y,z=1):
    if k==0:dot(c,x,y,24*z,(.55,.57,.64));dot(c,x-6*z,y-7*z,9*z,(.78,.8,.86))
    elif k==1:
        rr(c,x-19*z,y-24*z,38*z,48*z,5*z,YOU)
        for i in range(3):rr(c,x-12*z,y+(-13+i*11)*z,24*z,4*z,2*z,(.55,.4,.05))
    else:
        line(c,[(x-13*z,y+10*z),(x+10*z,y-24*z)],INK,6*z);line(c,[(x+13*z,y+10*z),(x-10*z,y-24*z)],INK,6*z)
        for q in(-1,1):c.new_path();c.arc(x+q*13*z,y+16*z,8*z,0,7);c.set_line_width(6*z);c.set_source_rgb(*RED);c.stroke()
I=1.6;TOTAL=I+len(F)/30+2.4
def draw(c,t):
    rr(c,*AR,30,(.09,.105,.165));z=max(0,t-I)*30;f=int(z);e=f>=len(F);x,k=F[min(f,len(F)-1)];x=x+(F[min(f+1,len(F)-1)][0]-x)*(z-f)
    if t<I:text(c,'Pick one. Now.',290,110,YOU)
    elif not e:text(c,'Who survives?',290,96)
    else:text(c,f'{NM[WIN]} WINS',290,120,CL[WIN])
    ct=np.bincount(k,minlength=3)
    for q in range(3):icon(c,q,170+q*300,420,1.2);text(c,str(ct[q]),440,72,CL[q],x=270+q*300)
    for a in range(len(k)):icon(c,k[a],x[a,0],x[a,1],1)
    if e:rr(c,140,900,800,210,34,BG,.94);text(c,'Did you call it?',985,76);text(c,'Want a rematch?',1070,56,DIM)
hits=[(I+f/30,[180,420,900][(i*7)%3],.03,.13) for i,f in enumerate(ev)]+[(I+len(F)/30,f,.5,.16) for f in(392,494,587)]
go(draw,TOTAL,hits,'x03-rps-battle.mp4',(.6,5,11,TOTAL-1),beat=.33,bass=60)
