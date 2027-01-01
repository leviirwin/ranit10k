"""Daily scoreboard. Usage: dashboard.py [data_dir] [out.png] [--sample] [--note=text shown at the foot] [--alert=headline|detail, replaces the verdict when posting is blocked]
daily.csv holds running totals; leave a cell empty when a number wasn't checked (never write 0 for unknown)."""
import csv,sys,os,datetime as D
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../lib'))
from kit import text,rr,dot,INK,DIM,OFF,BG
import cairocffi as C
args=[a for a in sys.argv[1:] if not a.startswith('--')];NOTE=[a[7:] for a in sys.argv[1:] if a.startswith('--note=')];ALERT=[a[8:] for a in sys.argv[1:] if a.startswith('--alert=')];SAMPLE='--sample' in sys.argv
src=args[0] if args else 'data';out=args[1] if len(args)>1 else 'dashboard.png'
num=lambda s:float(s) if s not in('',None) else None
rows=[{k:(v if k=='date' else num(v)) for k,v in r.items()} for r in csv.DictReader(open(f'{src}/daily.csv'))]
vids=list(csv.DictReader(open(f'{src}/videos.csv')))
for r in rows:r['d']=D.date.fromisoformat(r['date'])
W,H=1080,1790;GOAL=10000;END=D.date(2027,12,31);CARD=(.086,.10,.155)
YT=(.851,.349,.149);IG=(.224,.529,.898);S=[('yt','YouTube',YT),('ig','Instagram',IG)]
GOOD=(.25,.85,.58);WARN=(1,.78,.16);BAD=(1,.36,.35)
s=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s);c.set_source_rgb(*BG);c.paint()
def fmt(v):return '–' if v is None else f'{v:,.0f}' if v<100000 else f'{v/1000:,.0f}k'
def series(k):return [(r['d'],r[k]) for r in rows if r[k] is not None]
def last(k):z=series(k);return z[-1] if z else (None,None)
def change(k):z=series(k);return (z[-1][1]-z[-2][1],(z[-1][0]-z[-2][0]).days) if len(z)>1 else (None,None)
def nice(m):
    for e in range(0,9):
        for b in(1,2,5):
            if b*10**e>=m/4 and b*10**e>=1:return b*10**e
def card(y,h,t):rr(c,40,y,1000,h,28,CARD);text(c,t,y+56,36,x=76,al='l')
def key(y,x=1004):
    for k,n,col in S[::-1]:
        c.select_font_face('Inter');c.set_font_size(28);w=c.text_extents(n)[4];text(c,n,y,28,DIM,False,x=x,al='r');rr(c,x-w-34,y-20,22,22,6,col);x-=w+66
today=rows[-1]['d'];day=(today-rows[0]['d']).days+1
text(c,'Ran It 10,000 Times',92,46,x=40,al='l');text(c,f'{today:%a} {today.day} {today:%b} · day {day}',92,32,DIM,False,x=1040,al='r')
# verdict: last 7 days' growth on the leading platform, carried forward to the deadline
lead=max(S,key=lambda q:last(q[0]+'_followers')[1] or 0);z=series(lead[0]+'_followers');now=z[-1][1]
old=[p for p in z if (z[-1][0]-p[0]).days>=7]
if day<15 or not old:col,v,sub=DIM,'Too early to call','A fair verdict needs about two weeks of posts'
else:
    a=old[-1];rate=(now-a[1])/(z[-1][0]-a[0]).days;proj=now+rate*(END-z[-1][0]).days
    if now>=GOAL:col,v,sub=GOOD,'Goal reached',f'{fmt(now)} followers on {lead[1]}'
    else:
        col,v=(GOOD,'On track') if proj>=GOAL else (WARN,'Growing, but behind pace') if rate>0 else (BAD,'Not growing')
        sub=f'At this week\'s rate: about {fmt(max(0,proj))} on {lead[1]} by 2028'
if ALERT:col=BAD;v,_,sub=ALERT[0].partition('|')
rr(c,40,128,1000,130,28,CARD);dot(c,96,193,22,col);text(c,v,190,48,x=144,al='l',fit=860);text(c,sub,234,30,DIM,False,x=144,al='l',fit=860)
# followers
for i,(k,n,col) in enumerate(S):
    x=40+i*510;rr(c,x,282,490,232,28,CARD);rr(c,x+36,318,24,24,6,col);text(c,f'{n} followers',341,30,DIM,False,x=x+74,al='l')
    d,v=last(k+'_followers');text(c,fmt(v),430,86,x=x+36,al='l');g,n2=change(k+'_followers')
    t='first reading' if g is None else f'{"+" if g>=0 else "−"}{fmt(abs(g))} {"since yesterday" if n2==1 else f"in {n2} days"}'
    if d and d!=today:t=f'last checked {d.day} {d:%b}'
    text(c,t,485,30,DIM,False,x=x+36,al='l')
card(538,130,f'{fmt(now)} of 10,000 on {lead[1]}');text(c,f'{now/GOAL*100:.1f}%',594,36,x=1004,al='r')
rr(c,76,618,928,26,13,OFF);rr(c,76,618,max(26,928*min(1,now/GOAL)) if now else 0,26,13,lead[2])
def axes(y0,y1,m,st):
    for j in range(int(m/st)+1):
        y=y1-(y1-y0)*j*st/m;c.new_path();c.move_to(150,y);c.line_to(1004,y);c.set_line_width(1.5);c.set_source_rgb(*OFF);c.stroke();text(c,fmt(j*st),y+9,26,DIM,False,x=136,al='r')
# follower lines, last 30 days
card(692,330,'Followers, last 30 days');key(748);n=min(30,max(7,day));x0=today-D.timedelta(n-1);X=lambda d:165+(d-x0).days/(n-1)*770
pts={k:[p for p in series(k+'_followers') if p[0]>=x0] for k,_,_ in S};m=max([p[1] for q in pts.values() for p in q]+[4]);st=nice(m);m=-(-m//st)*st;axes(780,960,m,st)
for k,_,col in S:
    c.new_path();[c.line_to(X(d),960-180*v/m) for d,v in pts[k]];c.set_line_width(5);c.set_line_join(C.LINE_JOIN_ROUND);c.set_source_rgb(*col);c.stroke()
    if pts[k]:d,v=pts[k][-1];dot(c,X(d),960-180*v/m,12,CARD);dot(c,X(d),960-180*v/m,9,col)
text(c,f'{x0.day} {x0:%b}',1000,26,DIM,False,x=150,al='l');text(c,'today',1000,26,DIM,False,x=X(today))
# new views per day; days between readings share the average
card(1046,320,'New views per day');key(1102);v={};gap=False
for k,_,_ in S:
    z=series(k+'_views_total')
    for a,b in zip(z,z[1:]):
        n=(b[0]-a[0]).days
        for i in range(n):v[b[0]-D.timedelta(i),k]=max(0,b[1]-a[1])/n;gap=gap or n>1
days=[today-D.timedelta(13-i) for i in range(14)];m=max([v.get((d,k),0) for d in days for k,_,_ in S]+[4]);st=nice(m);m=-(-m//st)*st;axes(1134,1305,m,st)
for i,d in enumerate(days):
    x=165+i*60.5
    for j,(k,_,col) in enumerate(S):
        h=171*v.get((d,k),0)/m
        if h>0:rr(c,x+j*23,1305-h,21,h,4,col)
    if i%3==1:text(c,'today' if d==today else f'{d.day} {d:%b}',1343,26,DIM,False,x=x+22)
if not v:text(c,'Starts with tomorrow\'s reading',1230,32,DIM,False)
# videos
card(1390,360,'Total views by format');key(1446);L=vids[-4:][::-1];m=max([num(q[k+'_views']) or 0 for q in L for k,_,_ in S]+[1])
for i,q in enumerate(L):
    y=1480+i*64;text(c,q['video'],y+18,26,x=76,al='l',bold=False,fit=290);text(c,q.get('format') or '',y+43,22,DIM,False,x=76,al='l',fit=290)
    for j,(k,_,col) in enumerate(S):
        w=num(q[k+'_views']);b=0 if w is None else 520*w/m;rr(c,390,y+j*21,b,18,4,col);text(c,fmt(w),y+j*21+17,21,DIM,False,x=398+b,al='l')
if SAMPLE:
    c.save();c.translate(540,860);c.rotate(-.5);text(c,'SAMPLE DATA',0,130,INK,x=0,a=.2);c.restore()
stale=[f'{n} views last checked {last(k+"_views_total")[0].day} {last(k+"_views_total")[0]:%b}' for k,n,_ in S if last(k+'_views_total')[0] not in (None,today)]
foot=' · '.join(stale+NOTE+(['days between checks are averaged'] if gap else [])) or 'Followers are what count. Views show what to make more of.'
text(c,foot,1774,24,DIM,False,fit=1000)
s.write_to_png(out);print(v and 'ok','verdict:',sub)
