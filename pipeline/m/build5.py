import sys,math,os,subprocess
sys.path.insert(0,'/home/claude/m')
import numpy as np, cv2
import build3 as B3
from build3 import *
B3.NAT['woman']=-1
HIP={'stand':0.655,'blue':0.70,'woman':0.52}
SHOE=(42,33,28)
_wp={}
def parts(name,sc,flip):
    k=(name,sc,flip)
    if k not in _wp:
        sp=sprite(name,sc,flip); h,w=sp.shape[:2]; hy=int(h*HIP[name])
        up=sp.copy(); up[hy+6:]=0; lg=sp.copy(); lg[:hy-2]=0
        a=sp[...,3]>128; cols=np.where(a[hy:].any(0))[0]; cx=(cols.min()+cols.max())/2 if len(cols) else w/2
        if name=='woman': col=None
        else:
            reg=sp[int(h*(HIP[name]+0.06)):int(h*0.93)]; m=reg[...,3]>200
            px=reg[...,:3][m]/np.maximum(reg[...,3][m][:,None]/255.0,1e-3); col=tuple(int(v) for v in np.median(px,axis=0))
        _wp[k]=(up,lg,hy,cx,col)
    return _wp[k]
def comp(f,wr):
    a=wr[...,3:4]/255.0
    f[:]=np.clip(f.astype(np.float32)*(1-a)+wr[...,:3],0,255).astype(np.uint8)
def draw_walker(f,name,x,fy,sc,flip,vx,t,mv):
    up,lg,hy,cx,col=parts(name,sc,flip); h,w=up.shape[:2]; x0=x-w/2; y0=fy-h
    sg=1 if vx>0 else -1; sp=abs(vx)
    freq=min(1.5,max(0.45,sp/50.0)); A=min(22.0,10+sp/8.0)*mv
    ph=2*math.pi*freq*t
    shoe_h=0.025*h; Ltot=(h-hy)-shoe_h; th=Ltot*0.5
    hipx=x0+cx; hip0=y0+hy
    bob=-2.5*abs(math.cos(ph))*mv; tw=1.5*mv*math.sin(ph+1.2); lean=0.035*sg*mv
    legs=[]
    for k,sh in ((0,0.80),(1,1.0)):
        p=ph+k*math.pi; a=A*math.sin(p); bend=38.0*max(0,math.cos(p))*mv
        b=a-bend
        legs.append((a,b,sh))
    # ground contact offset
    def ank(a,b): return th*math.cos(math.radians(a))+th*math.cos(math.radians(b))
    off=Ltot-max(ank(a,b) for a,b,_ in legs)
    hipy=hip0+off+bob
    if name=='woman':
        R=cv2.getRotationMatrix2D((cx,hy),5.0*math.sin(ph)*mv,1.0)
        M=np.float32([[R[0,0],R[0,1],R[0,2]+x0],[R[1,0],R[1,1],R[1,2]+y0+bob]]); comp(f,cv2.warpAffine(lg,M,(W,H),flags=cv2.INTER_LINEAR))
    else:
        wd=int(round(28*sc)); 
        for a,b,sh in legs:
            kx=hipx+sg*math.sin(math.radians(a))*th; ky=hipy+math.cos(math.radians(a))*th
            ax=kx+sg*math.sin(math.radians(b))*th; ay=ky+math.cos(math.radians(b))*th
            c=tuple(int(v*sh) for v in col)
            pts=np.int32([[hipx,hipy],[kx,ky],[ax,ay]])
            cv2.polylines(f,[pts],False,c,wd,cv2.LINE_AA)
            for q in pts: cv2.circle(f,tuple(int(v) for v in q),wd//2,c,-1,cv2.LINE_AA)
            sh_pts=np.int32([[ax-sg*6*sc,ay-8*sc],[ax+sg*32*sc,ay-1*sc],[ax+sg*32*sc,ay+shoe_h],[ax-sg*8*sc,ay+shoe_h]])
            cv2.fillConvexPoly(f,sh_pts,tuple(int(v*sh) for v in SHOE),cv2.LINE_AA)
    R=cv2.getRotationMatrix2D((cx,hy),tw,1.0)
    M=np.float32([[R[0,0],R[0,1]-lean,R[0,2]+x0+lean*hy],[R[1,0],R[1,1],R[1,2]+y0+off+bob]])
    comp(f,cv2.warpAffine(up,M,(W,H),flags=cv2.INTER_LINEAR))
_old=B3.draw_sprite
def draw_sprite2(f,name,x,fy,sc,flip,mode,args,t):
    if name in HIP and mode in('walk','walkto'):
        vx=args[0]; ts=args[1] if mode=='walkto' else 1e9
        tm=min(t,ts); dx=vx*tm; mv=1.0 if t<ts else max(0.0,1-(t-ts)/0.5)
        if mv>0: draw_walker(f,name,x+dx,fy,sc,flip,vx,t if t<ts else ts+(t-ts)*0.0+ (t-ts),mv); return dx,0
        return _old(f,name,x+dx,fy,sc,flip,'idle',(0,),t)
    return _old(f,name,x,fy,sc,flip,mode,args,t)
B3.draw_sprite=draw_sprite2
P=B3.PLS
P[0]=[('blue',742,1030,.85,False,'walkto',(-130,5.6)),('woman',822,1030,.85,False,'walkto',(-130,5.6)),('stand',140,1030,1.0,True,'walk',(24,))]
P[1]=[('stand',150,1045,1.0,True,'walk',(24,))]
P[3]=[('stand',150,1010,.9,True,'walk',(32,))]
P[4]=[('stand',130,1040,.9,True,'walkto',(40,2.5)),('blue',790,1040,.9,False,'walkto',(-110,3.0)),('woman',860,1040,.9,False,'walkto',(-110,3.0))]
P[5]=[('stand',330,1060,1.0,False,'walk',(-20,))]
P[6]=[('stand',90,1040,1.0,True,'walk',(16,)),('blue',360,1010,.7,True,'walk',(40,)),('stand',560,1010,.62,True,'walk',(36,))]
P[7]=[('stand',90,1030,1.0,True,'walk',(17,)),('red',480,1010,1.0,False,'idle',(math.pi,))]
P[8]=[('stand',610,1090,1.0,False,'walk',(-18,))]
P[10]=[('stand',300,1130,.95,True,'walkto',(26,3.6))]
P[11]=[('stand',200,1060,1.0,True,'walk',(22,)),('blue',520,1060,1.0,True,'idle',(2,))]
P[12]=[('stand',130,1080,1.0,True,'walk',(30,)),('blue',440,1090,1.0,True,'walkto',(60,2.6))]
P[13]=[('stand',540,1080,1.0,False,'walk',(-20,))]
P[14]=[('stand',150,1010,1.0,True,'walk',(18,))]
P[15]=[('stand',255,1005,1.15,True,'walk',(14,))]
if __name__=='__main__':
    fns=[getattr(SC,f'S{k}') for k in range(1,17)]
    scs=[build_scene(fn) for fn in fns]
    if len(sys.argv)>1:
        ts=[float(x) for x in sys.argv[1:]]; fr=[B3.render_frame(scs,t) for t in ts]
        Image.fromarray(np.hstack(fr)).resize((len(ts)*360,640)).save('prev.png'); sys.exit()
    tmp='/home/claude/m/out3_tmp.mp4'
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','-movflags','+faststart',tmp],stdin=subprocess.PIPE)
    for k in range(int(END*FPS)): p.stdin.write(B3.render_frame(scs,k/FPS).tobytes())
    p.stdin.close()
    if p.wait()==0: os.rename(tmp,'/home/claude/m/sardoba_yuradi2.mp4')
