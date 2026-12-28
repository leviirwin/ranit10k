"""Shared drawing, sound and render helpers."""
import math,os,subprocess,sys,wave
import numpy as np, cairocffi as C
W,H,FPS=1080,1920,30
BG=(.055,.065,.11);INK=(.96,.96,.93);DIM=(.62,.66,.76);YOU=(1,.78,.16);RED=(1,.36,.35);GRN=(.25,.85,.58);BLU=(.36,.55,.98);OFF=(.15,.17,.26)
def ease(x): x=max(0,min(1,x)); return 1-(1-x)**3
def mix(a,b,t): return tuple(p+(q-p)*t for p,q in zip(a,b))
def text(c,s,y,size,col=INK,bold=True,x=W/2,al='c',a=1,fit=960):
    c.select_font_face('Poppins' if bold else 'Inter',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD if bold else C.FONT_WEIGHT_NORMAL)
    c.set_font_size(size);w=c.text_extents(s)[4]
    if w>fit: c.set_font_size(size*fit/w);w=fit
    c.move_to(x-(w/2 if al=='c' else w if al=='r' else 0),y);c.set_source_rgba(*col,a);c.show_text(s)
def rr(c,x,y,w,h,q,col,a=1):
    if w<=0 or h<=0:return
    q=min(q,w/2,h/2);c.new_sub_path()
    for cx,cy,s in((x+w-q,y+q,-.5),(x+w-q,y+h-q,0),(x+q,y+h-q,.5),(x+q,y+q,1)):c.arc(cx,cy,q,s*math.pi,(s+.5)*math.pi)
    c.close_path();c.set_source_rgba(*col,a);c.fill()
def dot(c,x,y,r,col,a=1): c.new_path();c.arc(x,y,r,0,7);c.set_source_rgba(*col,a);c.fill()
def note(c,s): text(c,s,1530,34,DIM,False)
def surface(draw,t):
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s);c.set_source_rgb(*BG);c.paint();draw(c,t);s.flush();return s
def go(draw,total,hits,out,stills,beat=.5,bass=58,extra=None):
    """hits: list of (time, frequency, decay, volume)"""
    if sys.argv[1:]==['stills']:
        for i,t in enumerate(stills): surface(draw,t).write_to_png(f's{i}.png')
        subprocess.run('ffmpeg -v error -y -i s%d.png -vf scale=360:-1,tile=4x1 -frames:v 1 sheet.png'.split(),check=True);return
    SR=44100;a=np.zeros(int(total*SR)+SR*2)
    def hit(t,f,d,v):
        n=int(d*SR*4);x=np.arange(n)/SR;i=int(t*SR);z=np.sin(2*np.pi*f*x)*np.exp(-x/d)*v;m=min(n,len(a)-i)
        if m>0:a[i:i+m]+=z[:m]
    if beat:
        for b in np.arange(0,total,beat):hit(b,bass,.09,.35)
        for b in np.arange(beat/2,total,beat):hit(b,2400,.012,.05)
    for h in hits:hit(*h)
    if extra is not None:m=min(len(a),len(extra));a[:m]+=extra[:m]
    a=np.tanh(a[:int(total*SR)]);w=wave.open('a.wav','wb');w.setparams((1,2,SR,0,'NONE',''));w.writeframes((a*30000).astype('<i2').tobytes());w.close()
    p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -i a.wav -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart -shortest tmp.mp4'.split(),stdin=subprocess.PIPE)
    for i in range(int(total*FPS)):
        s=surface(draw,i/FPS);p.stdin.write(np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[:,:,2::-1].tobytes())
    p.stdin.close();assert p.wait()==0
    os.replace('tmp.mp4',out)
def head(c,a,b,ca=INK,cb=YOU,s=84): text(c,a,320,s,ca);text(c,b,430,s,cb)
def results(c,u,title,sub,items,foot=None):
    """items: (label, bar 0..1, value text, colour, delay)"""
    text(c,title,320,78);text(c,sub,405,48,DIM)
    for i,(l,v,s,col,d) in enumerate(items):
        q=ease((u-d)/.7);y=600+i*280
        if u>d:
            text(c,l,y,56,x=110,al='l',fit=860);rr(c,110,y+40,860,130,26,OFF);rr(c,110,y+40,max(26,860*v*q),130,26,col)
            inside=860*v>330;text(c,s,y+130,80,BG if inside else INK,x=145 if inside else 145+max(0,860*v),al='l',a=q)
    if foot:note(c,foot)
def end(c,u,a,b,q,col=YOU):
    text(c,a,740,84);text(c,b,850,84,col);text(c,q,1080,64,a=ease((u-.8)/.4));text(c,'A new simulation every day',1200,42,DIM,a=ease((u-1.3)/.4))
def line(c,pts,col,w=6,a=1):
    c.new_path();[c.line_to(*p) for p in pts];c.set_line_width(w);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND);c.set_source_rgba(*col,a);c.stroke()

def tf(c,s,x,y,size,col=INK,font='Poppins',al='c',a=1,fit=None,bold=False):
    """text in any font"""
    c.select_font_face(font,C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD if bold else C.FONT_WEIGHT_NORMAL);c.set_font_size(size);w=c.text_extents(s)[4]
    if fit and w>fit:c.set_font_size(size*fit/w);w=fit
    c.move_to(x-(w/2 if al=='c' else w if al=='r' else 0),y);c.set_source_rgba(*col,a);c.show_text(s);return w
def bg(c,col):c.set_source_rgb(*col);c.paint()
def speak(lines,voice='bm_george',speed=1.1,gap=.18,start=.15):
    """offline voiceover (Kokoro). Returns audio at 44.1 kHz and (start,end) per line."""
    import os
    from kokoro_onnx import Kokoro
    d=os.path.expanduser('~/tts');k=Kokoro(f'{d}/kokoro-v1.0.int8.onnx',f'{d}/voices-v1.0.bin');out=np.zeros(44100*120);t=start;T=[]
    for l in lines:
        g=gap
        if isinstance(l,tuple):l,g=l
        a,sr=k.create(l,voice=voice,speed=speed,lang='en-gb');n=int(len(a)*44100/sr);a=np.interp(np.arange(n)*sr/44100,np.arange(len(a)),a)
        i=int(t*44100);out[i:i+n]+=a*1.15;T.append((t,t+n/44100));t+=n/44100+g
    return out[:int((t+.3)*44100)],T
