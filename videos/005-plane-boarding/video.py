import sys;sys.path.insert(0,'../../lib')
from kit import *
subprocess.run('gcc -O3 -march=native board.c -o board'.split(),check=True)
o=subprocess.run('./board',capture_output=True,text=True).stdout.split('\n');runs=[list(map(int,o[i].split())) for i in(0,2,4)];M=[float(o[i].split()[1]) for i in(1,3,5)]
print('means back/random/window',M,'random vs back',1-M[1]/M[0],'window vs back',1-M[2]/M[0])
seed=min(range(300),key=lambda i:sum(abs(runs[m][i]-M[m]) for m in range(3)))+1
tr=[]
for m in range(3):
    A={};S=[]
    for l in subprocess.run(['./board',str(m),str(seed)],capture_output=True,text=True).stdout.splitlines():
        z=l.split()
        if z[0]=='A':A[int(z[1])]=list(map(int,z[2:]))
        else:S.append(tuple(map(int,z[1:])))
    tr.append((A,S,max(A)))
NAMES=['Back rows first','Random order','Windows first'];COL=[RED,BLU,GRN];CX=[205,540,875];END=max(x[2] for x in tr);RACE=9.5
rank=sorted(range(3),key=lambda m:M[m])
def plane(c,m,k):
    A,S,T=tr[m];x=CX[m];rr(c,x-138,520,276,930,110,(.10,.12,.19));fin=k>=T
    text(c,NAMES[m],490,40,COL[m],x=x,fit=290)
    st={(r,q) for t,r,q in S if t<=k};X=[-112,-76,-40,40,76,112]
    for r in range(20):
        for q in range(6):rr(c,x+X[q]-15,560+r*42,30,32,8,COL[m] if(r,q) in st else (.2,.23,.34))
        v=0 if fin or k<1 else A[int(k)][r]
        if v:dot(c,x,576+r*42,13,INK if v==1 else YOU)
    if fin:rr(c,x-110,900,220,110,28,BG,.92);text(c,'Seated!',972,46,COL[m],x=x)
def draw(c,t):
    if t<2.8:
        text(c,'Fastest way to board a plane?',320,84);text(c,'Pick one now.',410,64,YOU)
        for m in range(3):plane(c,m,0)
    elif t<2.8+RACE+1:
        k=min(END,(t-2.8)/RACE*END);text(c,'Same plane, 3 ways to board',320,70);text(c,'Yellow = blocking the aisle',400,48,YOU)
        for m in range(3):plane(c,m,k)
        note(c,'One typical run. 20 rows, 120 passengers')
    elif t<18.8:
        u=t-13.3;text(c,'Each one, 10,000 times',320,78);text(c,'Average boarding time',410,50,DIM)
        for i,m in enumerate(rank[::-1]):
            y=560+i*260;q=ease((u-.3-i*.8)/.6)
            if q>0:
                text(c,NAMES[m],y,58,x=110,al='l');rr(c,110,y+36,860*M[m]/max(M)*q,120,26,COL[m]);d=1-M[m]/max(M)
                text(c,'slowest' if m==rank[2] else f'{d*100:.0f}% less time',y+118,60,BG,x=145,al='l',a=q)
        note(c,'Assumes random bag times, and shuffling past seated people')
    else:
        u=t-18.8;text(c,f'{NAMES[rank[0]]} wins.',760,96,GRN)
        text(c,'Back rows first? Slower than random.' if M[0]>M[1] else 'Random order came last.',890,60);text(c,'Which did you pick?',1120,68,YOU,a=ease((u-.8)/.4))
hits=[(2.8+t/END*RACE,300+m*220+r*6,.02,.05) for m in range(3) for t,r,q in tr[m][1]]+[(2.8+tr[m][2]/END*RACE,700+m*120,.3,.2) for m in range(3)]+[(13.6+i*.8,440*1.25**i,.3,.2) for i in range(3)]
go(draw,22,hits,'plane-boarding.mp4',(1.8,7,11,17.8),beat=.4,bass=55)
