import sys,math,os,subprocess,random
sys.path.insert(0,'/home/claude/h'); sys.path.insert(0,'/home/claude/m'); sys.path.insert(0,'/home/claude/n')
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
import build3 as B3, build5 as B5
from build3 import W,H,sprite,build_scene,with_clouds
import build2 as B2
import scenes6 as S6
import scenes7 as S7
import arms as AR
import json
STORY=json.load(open(sys.argv[1]))
FPS=30
WORDS=[tuple(w) for w in STORY['words']]
CH=[tuple(c) for c in STORY['chunks']]
TE=WORDS[-1][1]+0.6; END=TE+3.5
MUS=STORY.get('music')
FONT=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf',50)
def layout(text):
    ws=text.upper().split(); lines=[[]]
    def wd(l): return sum(FONT.getlength(w+' ') for w in l)
    for w in ws:
        if wd(lines[-1]+[w])>600 and lines[-1]: lines.append([])
        lines[-1].append(w)
    pos=[]; n=len(lines)
    for li,l in enumerate(lines):
        tot=wd(l)-FONT.getlength(' '); x=360-tot/2; y=300+(li-(n-1)/2)*66
        for w in l: pos.append((w,x,y)); x+=FONT.getlength(w+' ')
    return pos
def layout(text):
    ws=text.upper().split(); lines=[[]]
    def wd(l): return sum(FONT.getlength(w+' ') for w in l)
    for w in ws:
        if wd(lines[-1]+[w])>600 and lines[-1]: lines.append([])
        lines[-1].append(w)
    pos=[]; n=len(lines)
    for li,l in enumerate(lines):
        tot=wd(l)-FONT.getlength(' '); x=360-tot/2; y=300+(li-(n-1)/2)*66
        for w in l: pos.append((w,x,y)); x+=FONT.getlength(w+' ')
    return pos
CARDS=[]; wi=0
for k,(t,kw) in enumerate(CH):
    n=len(t.split()); ws=WORDS[wi:wi+n]; wi+=n
    nxt=WORDS[wi][0] if wi<len(WORDS) else ws[-1][1]+0.6
    ca=ws[0][0]; cb=min(ws[-1][1]+0.35,nxt)
    CARDS.append(dict(a=ca,b=cb,pos=layout(t),kw=kw,tt=[w[0] for w in ws]))
assert wi==len(WORDS),wi
starts=[0.0]+[CARDS[sc['chunk']]['a'] for sc in STORY['scenes'][1:]]
def subtitle(t):
    cd=None
    for c in CARDS:
        if c['a']<=t<c['b']+0.04: cd=c
    if cd is None: return None
    ov=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov); fade=min(1,(t-cd['a'])/0.15+0.001)
    for i,(w,x,y) in enumerate(cd['pos']):
        on=t>=cd['tt'][i]; key=(w.lower().strip('"\'.,:?!').replace('\u2019',"'")==cd['kw'].upper().lower() or w.lower().strip('"').startswith(cd['kw'])); col=(233,169,41) if key else (246,238,222); al=int(255*fade) if on else int(95*fade)
        d.text((x+2,y+3),w,font=FONT,fill=(0,0,0,int(al*.55)),anchor='lm'); d.text((x,y),w,font=FONT,fill=col+(al,),anchor='lm')
    return ov
# ---------- sprite drawing ----------
def warp_sprite(f,sp,x,fy,s,sy,bob,dx=0):
    h,w=sp.shape[:2]; x0=x-w/2; y0=fy-h
    M=np.float32([[1,-s,x0+dx+s*h],[0,sy,y0+h-sy*h+bob]])
    wr=cv2.warpAffine(sp,M,(W,H),flags=cv2.INTER_LINEAR); a=wr[...,3:4]/255.0
    f[:]=np.clip(f.astype(np.float32)*(1-a)+wr[...,:3],0,255).astype(np.uint8)
def draw_simple(f,n,x,fy,sc,flip,tl,lean=0.0,amp=1.0,ph=0.0):
    sc=round(sc/0.02)*0.02; sp=sprite(n,sc,flip)
    s=lean+0.011*amp*math.sin(2*math.pi*tl/3.6+ph); sy=1+0.007*amp*math.sin(2*math.pi*tl/2.7+ph*1.7)
    warp_sprite(f,sp,x,fy,s,sy,0)
def draw_simple(f,n,x,fy,sc,flip,tl,lean=0.0,amp=1.0,ph=0.0):
    sc=round(sc/0.02)*0.02
    s=lean+0.011*amp*math.sin(2*math.pi*tl/3.6+ph); sy=1+0.007*amp*math.sin(2*math.pi*tl/2.7+ph*1.7)
    if n in('stand','blue'): AR.idle(f,n,x,fy,sc,flip,tl,s,sy); return
    sp=sprite(n,sc,flip); warp_sprite(f,sp,x,fy,s,sy,0)
def draw_spec(f,sp,tl):
    win=sp.get('win')
    if win and not(win[0]<=tl<win[1]): return
    n=sp['n']; sc=sp['sc'](tl) if callable(sp['sc']) else sp['sc']
    mode=sp.get('mode','idle'); x=sp['x']; fy=sp['fy']; fl=sp['flip']
    if mode=='idle': draw_simple(f,n,x,fy,sc,fl,tl,sp.get('lean',0),sp.get('amp',1),sp.get('ph',0)); return
    vx=sp['vx']; t0=sp.get('t0',0.0); t1=sp.get('t1',1e9)
    tm=min(max(tl,t0),t1); dx=vx*(tm-t0)
    mv=0.0 if tl<t0 else (1.0 if tl<t1 else max(0.0,1-(tl-t1)/0.5))
    if mv>0:
        if n in B5.HIP: B5.draw_walker(f,n,x+dx,fy,sc,fl,vx,tl-t0,mv)
        else: B5._old(f,n,x,fy,sc,fl,'walk',(vx,),tl-t0)
    else: draw_simple(f,n,x+dx,fy,sc,fl,tl,sp.get('lean',0),sp.get('amp',1))
def P(n,x,fy,sc,fl,**k): d=dict(n=n,x=x,fy=fy,sc=sc,flip=fl); d.update(k); return d
def _mk(sc):
    out=[]
    for n,x,fy,scl,fl,kw in sc['chars']: out.append(P(n,x,fy,scl,bool(fl),**kw))
    return out
SPECS=[_mk(sc) for sc in STORY['scenes']]
def obg(i,f,tl): return f
def ofg(i,f,tl): return f
# ---------- render ----------
BAD=B2.turtle(120); BIG=B2.turtle(250)
def compose(i,sc,t):
    tl=t-starts[i]; f=with_clouds(sc,t).copy(); f=obg(i,f,tl)
    for sp in SPECS[i]: draw_spec(f,sp,tl)
    return ofg(i,f,tl)
def render_frame(scs,t):
    n=len(starts); si=max(i for i,s in enumerate(starts) if s<=t)
    def get(i):
        a=starts[i]; b=starts[i+1] if i+1<n else END
        f=compose(i,scs[i],t); z=1+0.035*min(1,max(0,(t-a)/(b-a)))
        M=cv2.getRotationMatrix2D((360,820),0,z); M[0,2]+=-3*(t-a)/(b-a)
        return cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    f=get(si)
    if si+1<n and starts[si+1]-t<0.45:
        al=1-(starts[si+1]-t)/0.45; f=cv2.addWeighted(f,1-al,get(si+1),al,0)
    im=Image.fromarray(f).convert('RGBA'); tE=TE
    la=1.0 if t<tE else max(0,1-(t-tE)/0.6)
    if la>0:
        b=BAD.copy()
        if la<1: a=np.array(b); a[...,3]=(a[...,3]*la).astype(np.uint8); b=Image.fromarray(a)
        im.alpha_composite(b,(360-b.size[0]//2,60))
    if t>=tE+0.2:
        k=min(1,(t-tE-0.2)/0.9); b=BIG.copy(); a=np.array(b); a[...,3]=(a[...,3]*k).astype(np.uint8); b=Image.fromarray(a); im.alpha_composite(b,(360-b.size[0]//2,200))
    else:
        ov=subtitle(t)
        if ov is not None: im.alpha_composite(ov)
    return np.array(im.convert('RGB'))
NEWSCN=[S7.SCN7[sc['scene']] if sc['scene'] in S7.SCN7 else getattr(S6,sc['scene']) for sc in STORY['scenes']]
def make_cover(scs,path):
    f=compose(0,scs[0],0.3); im=Image.fromarray(f).convert('RGBA')
    g=np.zeros((H,W,4),np.uint8)
    for y in range(H):
        a=max(0,(y-600)/680); g[y,:,3]=int(190*a**1.1); g[y,:,:3]=(30,26,22)
    im.alpha_composite(Image.fromarray(g)); d=ImageDraw.Draw(im)
    F=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf',STORY.get('cover_size',88))
    y=790
    for t,c in zip(STORY['cover'],[(246,238,222),(233,169,41),(246,238,222)]):
        d.text((362,y+4),t,font=F,fill=(0,0,0,140),anchor='mm'); d.text((360,y),t,font=F,fill=c,anchor='mm'); y+=104
    b=B2.turtle(175); im.alpha_composite(b,(360-b.size[0]//2,1030))
    im.convert('RGB').save(path,quality=92)
if __name__=='__main__':
    out=sys.argv[2]; os.makedirs(out,exist_ok=True)
    scs=[build_scene(fn) for fn in NEWSCN]
    if len(sys.argv)>3 and sys.argv[3]=='preview':
        ts=[starts[i]+0.8 for i in range(len(starts))]; fr=[render_frame(scs,t) for t in ts]
        Image.fromarray(np.hstack(fr)).resize((len(ts)*240,427)).save(out+'/preview.png'); make_cover(scs,out+'/cover.jpg'); sys.exit()
    make_cover(scs,out+'/cover.jpg')
    tmp=out+'/silent_tmp.mp4'
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p',tmp],stdin=subprocess.PIPE)
    for k in range(int(END*FPS)): p.stdin.write(render_frame(scs,k/FPS).tobytes())
    p.stdin.close()
    if p.wait()!=0: sys.exit(1)
    nar=STORY['audio']; fin=out+'/video.mp4'
    if MUS and os.path.exists(MUS):
        fc=f'[1:a]apad,volume=1.25[n];[2:a]volume=0.22,afade=t=in:st=0:d=1.5,afade=t=out:st={END-3.5}:d=3.5[m];[n][m]amix=inputs=2:duration=longest:normalize=0[a]'
        cmd=['ffmpeg','-v','error','-y','-i',tmp,'-i',nar,'-i',MUS,'-filter_complex',fc,'-map','0:v','-map','[a]']
    else:
        cmd=['ffmpeg','-v','error','-y','-i',tmp,'-i',nar,'-filter_complex','[1:a]apad,volume=1.25[a]','-map','0:v','-map','[a]']
    r=subprocess.run(cmd+['-c:v','copy','-c:a','aac','-b:a','192k','-t',str(END),fin]); print('final',r.returncode,fin)
