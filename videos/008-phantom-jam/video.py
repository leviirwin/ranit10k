import sys,random;sys.path.insert(0,'../../lib')
from kit import *
L,K,V=84,14,5
def step(x,v,p,g):
    gap=(np.roll(x,-1,-1)-x-1)%L;v=np.minimum(np.minimum(v+1,V),gap);v=np.where(g.random(v.shape)<p,np.maximum(v-1,0),v);return (x+v)%L,v
g=np.random.default_rng(8);x=np.tile(np.arange(K)*6,(10000,1));v=np.full_like(x,5);sp=[];stp=[]
for i in range(400):
    x,v=step(x,v,.25,g)
    if i>=100:sp.append(v.mean());stp.append((v<=1).mean())
SP=np.mean(sp);ST=np.mean(stp);print('speed',SP,'of 5, crawling share',ST)
g=np.random.default_rng(3);x=np.arange(K)*6;v=np.full(K,5);X=[x];VV=[v];RATE=4.5
for i in range(80):
    x,v=step(x,v,0 if i<18 else .25,g);X.append(X[-1]+v);VV.append(v)
def ring(c,t):
    k=min(int(t*RATE),79);f=t*RATE-k;c.new_path();c.arc(540,960,400,0,7);c.set_line_width(64);c.set_source_rgb(*OFF);c.stroke()
    for i in range(K):
        a=(X[k][i]+(X[k+1][i]-X[k][i])*f)/L*2*math.pi-math.pi/2;s=(VV[k][i]*(1-f)+VV[k+1][i]*f)/5
        dot(c,540+400*math.cos(a),960+400*math.sin(a),17,mix(RED,YOU,s*2) if s<.5 else mix(YOU,GRN,s*2-1))
def draw(c,t):
    if t<15:
        ring(c,t)
        if t<3:head(c,'No crash. No roadworks.','So why the jam?')
        elif t<4.1:head(c,'14 perfect drivers.','Everyone flows.',cb=GRN)
        else:
            head(c,'Now drivers ease off','for no reason, sometimes.',s=74)
            if t>7:text(c,'The jam',950,64,RED);text(c,'moves backwards',1030,54)
        note(c,'Green = full speed. Red = stopped')
    elif t<20:results(c,t-15,'10,000 road loops','Average speed, same cars, same road',[('Perfect drivers',1,'100%',GRN,.3),('Slightly human drivers',SP/5,f'{SP/5*100:.0f}%',RED,1.4)],'Each car has a 25% chance of easing off each step')
    else:end(c,t-20,'Nobody caused it.','Everybody did.','Worst road near you?')
go(draw,23.5,[(4.1,330,.3,.25),(7,220,.5,.25),(15.3,784,.3,.2),(16.4,392,.4,.22),(20,523,.4,.18)],'phantom-jam.mp4',(2,3.6,11,19),beat=.45,bass=50)
