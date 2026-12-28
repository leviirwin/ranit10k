import sys,random;sys.path.insert(0,'../../lib')
from kit import *
g=np.random.default_rng(12);D=np.array([(1,0),(-1,0),(0,1),(0,-1)])
E=np.zeros((10000,2));
for _ in range(1000):E+=D[g.integers(0,4,10000)]
d=np.hypot(E[:,0],E[:,1]);M=d.mean();F=(d>100).mean();print('mean',M,'over100',F,'p90',np.quantile(d,.9))
PT=[np.vstack([(0,0),D[g.integers(0,4,1000)].cumsum(0)]) for _ in range(6)];CO=[YOU,RED,GRN,BLU,(.8,.5,.95),INK];Z=8.8
def paths(c,k):
    for p,co in zip(PT,CO):
        line(c,[(540+x*Z,950+y*Z) for x,y in p[:k+1]],co,3.5,.85)
    for p,co in zip(PT,CO):dot(c,540+p[k][0]*Z,950+p[k][1]*Z,15,co)
def draw(c,t):
    if t<3:
        head(c,'1,000 steps, each in a','random direction.',s=78);paths(c,int(t*8))
        if t>1.3:text(c,'How far do you get?',1400,76,a=ease((t-1.3)/.3))
    elif t<12:
        k=min(1000,24+int((t-3)/8*976));head(c,f'Step {k:,}','6 lost walkers',cb=DIM,s=84);paths(c,k)
        if k==1000:
            c.new_path();c.arc(540,950,M*Z,0,7);c.set_line_width(6);c.set_source_rgb(*INK);c.stroke()
            text(c,'White ring = average distance',1450,46)
    elif t<17.5:
        results(c,t-12,'10,000 walkers','Distance from the start',[('Steps taken',1,'1,000',BLU,.3),('Distance gained, on average',M/1000,f'{M:.0f} steps',YOU,1.5)],'Steps go up, down, left or right, equally likely')
        if t>15:text(c,'97% of the effort, wasted.' if round((1-M/1000)*100)==97 else '',1290,66,a=ease((t-15)/.3))
    else:end(c,t-17.5,'Lost? Pick a direction','and stick to it.','What should I run next?')
go(draw,21,[(3+i*.2,260+(i*7%12)*40,.06,.12) for i in range(40)]+[(11,784,.4,.2),(12.3,440,.3,.2),(13.5,660,.3,.2),(17.5,523,.4,.18)],'random-walk.mp4',(2.3,7,11.6,16.8),beat=.55,bass=49)
