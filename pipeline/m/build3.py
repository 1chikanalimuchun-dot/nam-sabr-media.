import sys,os,math,subprocess
sys.path.insert(0,'/home/claude/b'); sys.path.insert(0,'/home/claude/m'); sys.path.insert(0,'/home/claude/n')
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
import lib
from lib import G, W, H, SS, hexc, _T, _V, xx, yy
import scenes_m as SC
import build as B            # captions (C, starts, END, subtitle)
import build2 as B2          # turtle logo
starts=B.starts; END=B.END; FPS=30
# ---------- clearer finish ----------
def finish2(img,glow=None,seed=0,dark=1.0):
    a=img.astype(np.float32)
    a=a*(1+0.03*_T[...,None])
    V=1-0.16*(((xx-W/2)/(W/2))**2*0.7+((yy-H/2)/(H/2))**2*0.6)
    a=a*V[...,None]*dark
    gr=a.mean(2,keepdims=True); a=gr*0.03+a*1.0
    a=(a-120)*1.08+124
    if glow:
        cx,cy,r,col,k=glow
        d=np.sqrt((xx-cx)**2+(yy-cy)**2); m=np.clip(1-d/r,0,1)**2*k
        a=a+m[...,None]*np.array(hexc(col),np.float32)*0.55
    a=np.clip(a,0,255).astype(np.uint8)
    bl=cv2.GaussianBlur(a,(0,0),1.4); a=cv2.addWeighted(a,1.5,bl,-0.5,0)
    return a
SC.finish=finish2
# ---------- G patches: record clouds, 'sky' mode ----------
MODE={'m':'full'}; LASTG=[]
_orig={n:getattr(G,n) for n in ('rect','poly','ell','line','mount')}
def _mk(n):
    def f(self,*a,**k):
        if MODE['m']=='sky': return
        return _orig[n](self,*a,**k)
    return f
for n in _orig: setattr(G,n,_mk(n))
def _cloud(self,x,y,w,h,c='#d6d4c6',a=200):
    self.__dict__.setdefault('clouds',[]).append((x,y,w,h,c,a))
G.cloud=_cloud
_oi=G.__init__
def _init(self): _oi(self); LASTG.append(self)
G.__init__=_init
def cloud_layer(clouds):
    S=2; L=Image.new('RGBA',(3*W*S,H*S),(0,0,0,0)); d=ImageDraw.Draw(L,'RGBA')
    for tile in (0,1,2):
        for (x,y,w,h,c,a) in clouds:
            rng=np.random.RandomState(int(x+y)); col=hexc(c)+(int(a*0.62),); ox=x+tile*W-0
            for i in range(7):
                cx=ox+rng.uniform(-.4,.4)*w; cy=y+rng.uniform(-.25,.25)*h
                d.ellipse([(cx-w*.3)*S,(cy-h*.5)*S,(cx+w*.3)*S,(cy+h*.5)*S],fill=col)
            d.ellipse([(ox-w*.5)*S,(y-h*.4)*S,(ox+w*.5)*S,(y+h*.4)*S],fill=col)
    L=L.resize((3*W,H),Image.LANCZOS); a=np.array(L).astype(np.float32)
    a[...,3]=cv2.GaussianBlur(a[...,3],(0,0),1.5)
    return a
def build_scene(fn):
    MODE['m']='full'; LASTG.clear(); full=fn(); cl=getattr(LASTG[-1],'clouds',None)
    if not cl: return dict(img=full,cl=None)
    MODE['m']='sky'; sky=fn(); MODE['m']='full'
    obj=(np.abs(full.astype(int)-sky.astype(int)).max(2)>8).astype(np.uint8)
    obj=cv2.dilate(obj,np.ones((3,3),np.uint8)); free=(1-obj).astype(np.float32)
    return dict(img=full,cl=cloud_layer(cl),free=free)
def with_clouds(sc,t):
    img=sc['img']
    if sc['cl'] is None: return img
    dx=int((t*7)%W); L=sc['cl'][:,W-dx:2*W-dx]
    al=L[...,3:4]/255.0*sc['free'][...,None]
    col=L[...,:3]*(1+0.03*_T[...,None])*(1-0.16*(((xx-W/2)/(W/2))**2*0.7+((yy-H/2)/(H/2))**2*0.6))[...,None]
    out=img.astype(np.float32)*(1-al)+col*al
    return np.clip(out,0,255).astype(np.uint8)
# ---------- sprites ----------
_sc={}
def load_spr(name):
    if name in _sc: return _sc[name]
    if name in ('blue','woman'):
        p=Image.open('/home/claude/b/spr/pair.png').convert('RGBA'); w,h=p.size
        a=np.array(p)[...,3]; up=(a[:int(h*.5)]>0).sum(0); lo=int(w*.38); hi=int(w*.62); cut=lo+int(np.argmin(up[lo:hi]))
        _sc['blue']=p.crop((0,0,cut,h)); _sc['woman']=p.crop((cut,0,w,h))
    else: _sc[name]=Image.open(f'/home/claude/b/spr/{name}.png').convert('RGBA')
    return _sc[name]
NAT={'stand':-1,'pair':-1,'blue':-1,'slump':-1,'sack':1,'bed':1,'red':1,'pray':1}
_sp={}
def sprite(name,sc,flip):
    k=(name,sc,flip)
    if k not in _sp:
        im=load_spr(name).copy(); w,h=im.size; im=im.resize((max(1,int(w*sc)),max(1,int(h*sc))),Image.LANCZOS)
        if flip: im=im.transpose(Image.FLIP_LEFT_RIGHT)
        a=np.array(im).astype(np.float32); rgb=a[...,:3]; bl=cv2.GaussianBlur(rgb,(0,0),1.3); rgb=np.clip(rgb*1.45-bl*0.45,0,255)
        al=a[...,3:4]/255.0; _sp[k]=np.dstack([rgb*al,al*255]).astype(np.float32)
    return _sp[k]
def motion(mode,args,t,sign):
    if mode=='idle':
        ph=args[0] if args else 0; amp=args[1] if len(args)>1 else 1.0
        return 0,0,0.011*amp*math.sin(2*math.pi*t/3.6+ph),1+0.007*amp*math.sin(2*math.pi*t/2.7+ph*1.7)
    if mode in('walk','walkto'):
        vx=args[0]; ts=args[1] if mode=='walkto' else 1e9
        tm=min(t,ts); dx=vx*tm; mv=1.0 if t<ts else max(0,1-(t-ts)/0.5)
        wp=2*math.pi*1.7*tm; sg=1 if vx>0 else -1
        bob=-5.5*abs(math.sin(wp))*mv; s=(0.05*sg+0.025*math.sin(wp))*mv+0.01*math.sin(2*math.pi*t/3.6)*(1-mv)
        return dx,bob,s,1+0.012*abs(math.sin(wp))*mv
    if mode=='bow':
        P=args[0]; u=0.5-0.5*math.cos(2*math.pi*t/P)
        return 0,0,sign*0.30*u,1-0.07*u
    return 0,0,0,1
def draw_sprite(f,name,x,fy,sc,flip,mode,args,t):
    sp=sprite(name,sc,flip); h,w=sp.shape[:2]; sign=NAT[name]*(-1 if flip else 1)
    dx,bob,s,sy=motion(mode,args,t,sign)
    x0=x-w/2; y0=fy-h
    M=np.float32([[1,-s,x0+dx+s*h],[0,sy,y0+h-sy*h+bob]])
    wr=cv2.warpAffine(sp,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
    a=wr[...,3:4]/255.0
    f[:]=np.clip(f.astype(np.float32)*(1-a)+wr[...,:3],0,255).astype(np.uint8)
    return dx,bob
# placements: (name,x,fy,sc,flip,mode,args)
Z=lambda *a:a
PLS=[
 [('pair',780,1030,.85,False,'walkto',(-130,5.6)),('stand',190,1030,1.0,False,'idle',(0,))],
 [('slump',230,1045,1.0,False,'idle',(0,1.6))],
 [('sack',230,990,1.0,False,'walk',(17,))],
 [('slump',360,1010,.9,False,'idle',(0,1.6))],
 [('stand',150,1040,.9,False,'idle',(0,)),('pair',800,1040,.9,False,'walkto',(-110,3.0))],
 [('stand',230,1060,1.0,False,'idle',(0.5,))],
 [('stand',120,1040,1.0,False,'idle',(1,)),('pair',360,1010,.7,True,'walk',(40,)),('stand',560,1010,.62,True,'walk',(36,))],
 [('stand',130,1030,1.0,False,'idle',(0,)),('red',480,1010,1.0,False,'idle',(math.pi,))],
 [('stand',610,1090,1.0,True,'idle',(0,))],
 [('pray',360,1120,1.2,False,'bow',(4.2,))],
 [('stand',420,1130,.95,True,'idle',(0,))],
 [('stand',200,1060,1.0,False,'idle',(0,)),('blue',520,1060,1.0,True,'idle',(2,))],
 [('stand',130,1080,1.0,False,'idle',(0,)),('blue',440,1090,1.0,True,'walkto',(60,2.6))],
 [('stand',500,1080,1.0,True,'idle',(0,))],
 [('slump',200,1010,1.0,False,'idle',(0,1.4))],
 [('stand',255,1005,1.15,False,'idle',(0,))],
]
# ---------- overlays ----------
def blend_poly(f,pts,col,al):
    ov=f.copy(); cv2.fillConvexPoly(ov,np.int32(pts),col,cv2.LINE_AA); return cv2.addWeighted(ov,al,f,1-al,0)
def rain(f,t,n,L):
    ov=np.zeros_like(f)
    for k in range(n):
        x=(k*97+int(t*60))%W; y=(k*211+int(t*900))%H; cv2.line(ov,(x,y),(x-5,y+L),(170,185,210),1,cv2.LINE_AA)
    return cv2.add(f,(ov*0.6).astype(np.uint8))
def snow(f,t,n,sp,sz):
    ov=np.zeros_like(f)
    for k in range(n):
        x=int((k*131+t*sp*0.2*(1+(k%3))+30*np.sin(t+k))%W); y=int((k*197+t*sp*(1+(k%4)*.3))%H)
        cv2.circle(ov,(x,y),sz+(k%3),(238,242,250),-1,cv2.LINE_AA)
    return cv2.addWeighted(f,1,ov,0.8,0)
def birds(f,t,y0,n=3,col=(52,52,58)):
    for k in range(n):
        x=(k*260+t*48)%(W+120)-60; y=y0+46*k+12*math.sin(t*1.3+k); w=math.sin(t*10+k)
        cv2.polylines(f,[np.int32([[x-13,y-7*w],[x,y],[x+13,y-7*w]])],False,col,2,cv2.LINE_AA)
    return f
def overlays(f,i,t,tl):
    if i==1:
        th=0.32*math.sin(2*math.pi*tl/2.2); bx,by=90+130*math.sin(th),470+130*math.cos(th)
        cv2.line(f,(90,470),(int(bx),int(by)),(120,100,60),3,cv2.LINE_AA); cv2.circle(f,(int(bx),int(by)),15,(190,160,80),-1,cv2.LINE_AA); cv2.circle(f,(int(bx)-4,int(by)-4),5,(235,215,140),-1,cv2.LINE_AA)
    if i==2:
        f=rain(f,t,70,34)
        for k in range(14):
            u=((tl*0.45+k/14.0)%1.0); x=270+17*tl+360*u+22*math.sin(6*u+k); y=520-500*u+140*u*u
            r=u*14+3; ang=tl*3+k; c,s=math.cos(ang),math.sin(ang); R=15
            pts=[(x+R*(c*a-s*b),y+R*(s*a+c*b)) for a,b in((-1,-.8),(1,-.8),(1,.8),(-1,.8))]
            f=blend_poly(f,pts,(236,236,232),max(0,1-u**3))
    if i==3: f=birds(f,t,420)
    if i==4: f=snow(f,t,35,50,2) if False else f
    if i==6:
        for (x0,sc,vx) in ((360,.7,40),(560,.62,36)):
            wp=2*math.pi*1.7*tl; x=x0+vx*tl; px=int(x+110*sc); py=int(1010-300*sc-5.5*abs(math.sin(wp)))
            cv2.line(f,(int(x+30),int(1010-330*sc)),(px,py),(74,58,42),3,cv2.LINE_AA); cv2.line(f,(px,py),(px,py+36),(74,58,42),2,cv2.LINE_AA)
            cy=py+52+int(4*math.sin(tl*4+x0)); cv2.circle(f,(px,cy),17,(58,169,214)[::-1],-1,cv2.LINE_AA); cv2.circle(f,(px-4,cy-4),6,(122,213,242)[::-1],-1,cv2.LINE_AA)
        f=birds(f,t,300,2)
    if i==8:
        for k in range(3):
            for j in range(26):
                y=765-j*9; x=260+k*40+9*math.sin(0.4*j-tl*2.2+k*2); al=max(0,0.34*(1-j/26.0)); r=int(4+j*0.45)
                ov=f.copy(); cv2.circle(ov,(int(x),int(y)),r,(243,230,196),-1,cv2.LINE_AA); f=cv2.addWeighted(ov,al,f,1-al,0)
    if i==11: f=birds(f,t,260,2)
    return f
# ---------- logos / render ----------
BAD=B2.turtle(120); BIG=B2.turtle(250)
def compose(i,sc,t):
    tl=t-starts[i]
    f=with_clouds(sc,t).copy()
    for (n,x,fy,s,fl,m,a) in PLS[i]: draw_sprite(f,n,x,fy,s,fl,m,a,tl)
    return overlays(f,i,t,tl)
def render_frame(scs,t):
    n=len(starts); si=max(i for i,s in enumerate(starts) if s<=t)
    def get(i):
        a=starts[i]; b=starts[i+1] if i+1<n else END
        f=compose(min(i,15),scs[min(i,15)],t)
        z=1+0.035*min(1,max(0,(t-a)/(b-a)))
        M=cv2.getRotationMatrix2D((360,820),0,z); M[0,2]+=-3*(t-a)/(b-a)
        return cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    f=get(si)
    if si+1<n and starts[si+1]-t<0.5:
        al=1-(starts[si+1]-t)/0.5; f=cv2.addWeighted(f,1-al,get(si+1),al,0)
    im=Image.fromarray(f).convert('RGBA'); tl_=starts[-1]
    la=1.0 if t<tl_ else max(0,1-(t-tl_)/0.6)
    if la>0:
        b=BAD.copy()
        if la<1: a=np.array(b); a[...,3]=(a[...,3]*la).astype(np.uint8); b=Image.fromarray(a)
        im.alpha_composite(b,(360-b.size[0]//2,60))
    if t>=tl_+0.2:
        k=min(1,(t-tl_-0.2)/0.9); b=BIG.copy(); a=np.array(b); a[...,3]=(a[...,3]*k).astype(np.uint8); b=Image.fromarray(a); im.alpha_composite(b,(360-b.size[0]//2,200))
    else:
        ov=B.subtitle(f,t)
        if not isinstance(ov,np.ndarray): im.alpha_composite(ov)
    return np.array(im.convert('RGB'))
if __name__=='__main__':
    fns=[getattr(SC,f'S{k}') for k in range(1,17)]
    scs=[build_scene(fn) for fn in fns]
    if len(sys.argv)>1:
        ts=[float(x) for x in sys.argv[1:]]; fr=[render_frame(scs,t) for t in ts]
        Image.fromarray(np.hstack(fr)).resize((len(ts)*360,640)).save('prev.png'); sys.exit()
    tmp='/home/claude/m/out_tmp.mp4'
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','-movflags','+faststart',tmp],stdin=subprocess.PIPE)
    for k in range(int(END*FPS)): p.stdin.write(render_frame(scs,k/FPS).tobytes())
    p.stdin.close()
    if p.wait()==0: os.rename(tmp,'/home/claude/m/sardoba_harakatli.mp4')
