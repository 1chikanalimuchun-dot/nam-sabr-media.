import sys,math
sys.path.insert(0,'/home/claude/m'); sys.path.insert(0,'/home/claude/b')
import numpy as np, cv2
import build3 as B3, build5 as B5
from build3 import W,H,sprite

_split={}
def split(name,sc,flip):
    """returns body(float32 premult RGBA), arm layer or None, pivot (x,y) in flipped sprite coords, sleeve colour"""
    k=(name,sc,flip)
    if k in _split: return _split[k]
    sp=sprite(name,sc,False).copy(); h,w=sp.shape[:2]
    ys,xs=np.mgrid[0:h,0:w]; X=xs/sc; Y=ys/sc
    arm=None
    if name=='stand':
        m=(Y>=58)&(Y<=205)&(X<np.where(Y<150,32,38))
        arm=np.zeros_like(sp); arm[m]=sp[m]; sp[m]=0
        piv=(26*sc,66*sc); col=None
    else:
        reg=sp[int(150*sc):int(172*sc),int(30*sc):int(46*sc)]; a=reg[...,3]>200
        c=np.median(reg[...,:3][a]/np.maximum(reg[...,3][a][:,None]/255.0,1e-3),axis=0) if a.any() else np.array([66,96,150.])
        m=(Y>=182)&(Y<=203)&(X>=24)&(X<=56)&(sp[...,3]>0)
        al=sp[...,3:4]/255.0
        sp[m]=(np.dstack([c[0]*al[...,0],c[1]*al[...,0],c[2]*al[...,0],sp[...,3]]))[m]
        piv=(36*sc,104*sc); col=tuple(float(v) for v in c)
    if flip:
        sp=sp[:,::-1].copy()
        if arm is not None: arm=arm[:,::-1].copy()
        piv=(w-piv[0],piv[1])
    _split[k]=(sp,arm,piv,col); return _split[k]

def comp(f,wr):
    a=wr[...,3:4]/255.0
    f[:]=np.clip(f.astype(np.float32)*(1-a)+wr[...,:3],0,255).astype(np.uint8)

def draw_arm(f,name,sc,flip,M,piv,arm,col,fwd,ang):
    """M: 2x3 affine mapping sprite coords to screen; ang degrees, positive = hand swings toward +x"""
    if name=='stand':
        R=cv2.getRotationMatrix2D(piv,ang,1.0)
        M3=np.vstack([M,[0,0,1]])@np.vstack([R,[0,0,1]])
        comp(f,cv2.warpAffine(arm,M3[:2].astype(np.float32),(W,H),flags=cv2.INTER_LINEAR))
    else:
        px,py=M@np.array([piv[0],piv[1],1.0])
        th=math.radians(ang); L1=40*sc; L2=42*sc
        ex=px+L1*math.sin(th); ey=py+L1*math.cos(th)
        bend=math.radians(8+max(0,ang*fwd)*0.9)*fwd
        th2=th+bend
        hx=ex+L2*math.sin(th2); hy=ey+L2*math.cos(th2)
        c=tuple(int(v*0.92) for v in col); wd=max(2,int(round(13*sc)))
        pts=np.int32([[px,py],[ex,ey],[hx,hy]])
        cv2.polylines(f,[pts],False,c,wd,cv2.LINE_AA)
        for q in pts: cv2.circle(f,(int(q[0]),int(q[1])),wd//2,c,-1,cv2.LINE_AA)
        cv2.circle(f,(int(hx),int(hy)),max(3,int(round(6.5*sc))),(214,166,128),-1,cv2.LINE_AA)

# ---- patch walker parts: body without arm ----
_orig_parts=B5.parts
_pc={}
def parts(name,sc,flip):
    k=(name,sc,flip)
    if k not in _pc:
        up,lg,hy,cx,col=_orig_parts(name,sc,flip)
        if name in('stand','blue'):
            body=split(name,sc,flip)[0].copy(); body[hy+6:]=0; up=body
        _pc[k]=(up,lg,hy,cx,col)
    return _pc[k]
B5.parts=parts

_orig_walker=B5.draw_walker
def draw_walker(f,name,x,fy,sc,flip,vx,t,mv):
    _orig_walker(f,name,x,fy,sc,flip,vx,t,mv)
    if name not in('stand','blue'): return
    up,lg,hy,cx,col=B5.parts(name,sc,flip); h,w=up.shape[:2]; x0=x-w/2; y0=fy-h
    sg=1 if vx>0 else -1; sp=abs(vx)
    freq=min(1.5,max(0.45,sp/50.0)); A=min(22.0,10+sp/8.0)*mv
    ph=2*math.pi*freq*t
    shoe_h=0.025*h; Ltot=(h-hy)-shoe_h; th=Ltot*0.5
    bob=-2.5*abs(math.cos(ph))*mv; tw=1.5*mv*math.sin(ph+1.2); lean=0.035*sg*mv
    def ank(a,b): return th*math.cos(math.radians(a))+th*math.cos(math.radians(b))
    mx=-1e9
    for k in (0,1):
        p=ph+k*math.pi; a=A*math.sin(p); b=a-38.0*max(0,math.cos(p))*mv; mx=max(mx,ank(a,b))
    off=Ltot-mx
    R=cv2.getRotationMatrix2D((cx,hy),tw,1.0)
    M=np.float32([[R[0,0],R[0,1]-lean,R[0,2]+x0+lean*hy],[R[1,0],R[1,1],R[1,2]+y0+off+bob]])
    _,arm,piv,c=split(name,sc,flip)
    ang=sg*(24.0*mv)*math.sin(ph)
    draw_arm(f,name,sc,flip,M,piv,arm,c,sg,ang)
B5.draw_walker=draw_walker

def idle(f,name,x,fy,sc,flip,tl,s,sy):
    body,arm,piv,c=split(name,sc,flip); h,w=body.shape[:2]; x0=x-w/2; y0=fy-h
    M=np.float32([[1,-s,x0+s*h],[0,sy,y0+h-sy*h]])
    comp(f,cv2.warpAffine(body,M,(W,H),flags=cv2.INTER_LINEAR))
    fwd=1 if flip else -1
    ang=fwd*(2.0+3.0*math.sin(2*math.pi*tl/3.4))
    draw_arm(f,name,sc,flip,M,piv,arm,c,fwd,ang)
