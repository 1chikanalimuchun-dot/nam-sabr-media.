import math, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
W,H=720,1280; SS=2
def hexc(h):
    h=h.lstrip('#'); return tuple(int(h[i:i+2],16) for i in (0,2,4))
class G:
    def __init__(s):
        s.im=Image.new('RGB',(W*SS,H*SS)); s.d=ImageDraw.Draw(s.im,'RGBA')
    def P(s,pts): return [(x*SS,y*SS) for x,y in pts]
    def grad(s,y0,y1,c0,c1,x0=0,x1=W):
        c0=np.array(hexc(c0),float);c1=np.array(hexc(c1),float)
        n=int((y1-y0)*SS); a=np.linspace(0,1,n)[:,None]
        col=(c0*(1-a)+c1*a).astype(np.uint8)
        strip=np.repeat(col[:,None,:],int((x1-x0)*SS),1)
        s.im.paste(Image.fromarray(strip),(int(x0*SS),int(y0*SS)))
    def multigrad(s,stops,y0=0,y1=H):
        for i in range(len(stops)-1):
            (p0,c0),(p1,c1)=stops[i],stops[i+1]
            s.grad(y0+(y1-y0)*p0,y0+(y1-y0)*p1+1,c0,c1)
    def rect(s,x0,y0,x1,y1,c,a=255):
        s.d.rectangle([x0*SS,y0*SS,x1*SS,y1*SS],fill=hexc(c)+(a,))
    def poly(s,pts,c,a=255): s.d.polygon(s.P(pts),fill=hexc(c)+(a,))
    def ell(s,x0,y0,x1,y1,c,a=255): s.d.ellipse([x0*SS,y0*SS,x1*SS,y1*SS],fill=hexc(c)+(a,))
    def circ(s,x,y,r,c,a=255): s.ell(x-r,y-r,x+r,y+r,c,a)
    def line(s,pts,w,c,a=255):
        P=s.P(pts); col=hexc(c)+(a,)
        s.d.line(P,fill=col,width=int(w*SS),joint='curve')
        r=w*SS/2
        for p in (P[0],P[-1]): s.d.ellipse([p[0]-r,p[1]-r,p[0]+r,p[1]+r],fill=col)
    def cloud(s,x,y,w,h,c='#d6d4c6',a=200):
        rng=np.random.RandomState(int(x+y))
        for i in range(7):
            cx=x+rng.uniform(-.4,.4)*w; cy=y+rng.uniform(-.25,.25)*h
            s.ell(cx-w*.3,cy-h*.5,cx+w*.3,cy+h*.5,c,a//2)
        s.ell(x-w*.5,y-h*.4,x+w*.5,y+h*.4,c,a//2)
    def mount(s,pts,c,a=255): s.poly(pts,c,a)
    def out(s): return np.array(s.im.resize((W,H),Image.LANCZOS))

def man(g,x,y,s=1.0,f=1,lean=0,armF=(8,18),armB=(-6,5),legF=(2,0),legB=(-3,0),sit=False,
        head=0,hip=None,jacket='#1f2433',trou='#8a6538',skin='#b9805a',cap='#3b3a36',
        stripe='#c9a77a',beard='#2a211c',hand=True,capstyle='flat',up=False,handsF=True,shoe='#2a211c'):
    def v(a,L): a=math.radians(a); return (f*math.sin(a)*L*s, math.cos(a)*L*s)
    hipx,hipy=(x,y-(95 if sit else 207)*s) if hip is None else hip
    # legs
    def leg(a,b,col):
        k=(hipx+v(a,108)[0],hipy+v(a,108)[1]); ft=(k[0]+v(b,104)[0],k[1]+v(b,104)[1])
        g.line([(hipx,hipy),k,ft],30*s,col)
        g.poly([(ft[0]-f*6*s,ft[1]-8*s),(ft[0]+f*34*s,ft[1]-2*s),(ft[0]+f*34*s,ft[1]+8*s),(ft[0]-f*8*s,ft[1]+8*s)],shoe)
    leg(*legB,trou if True else trou); 
    # torso
    L=lean; dirx=f*math.sin(math.radians(L)); diry=-math.cos(math.radians(L))
    sh=(hipx+dirx*188*s,hipy+diry*188*s)
    nx,ny=-diry*f,dirx*f   # perpendicular, towards front
    nx,ny=(math.cos(math.radians(L))*f, math.sin(math.radians(L))*f)
    def back_arm():
        a,b=armB
        e=(sh[0]+v(a,84)[0],sh[1]+v(a,84)[1]);h=(e[0]+v(b,78)[0],e[1]+v(b,78)[1])
        g.line([sh,e,h],23*s,'#161a27'); 
        if hand: g.circ(h[0],h[1],9*s,skin)
    back_arm()
    leg(*legF,trou)
    ws,wh=27*s,29*s
    pts=[(sh[0]+nx*ws,sh[1]+ny*ws),(sh[0]-nx*ws,sh[1]-ny*ws),(hipx-nx*wh,hipy-ny*wh+ (6 if sit else 58)*s),(hipx+nx*wh,hipy+ny*wh+(6 if sit else 58)*s)]
    g.poly(pts,jacket)
    g.line([(sh[0]+nx*ws*.8,sh[1]+ny*ws*.8),(hipx+nx*wh*.8,hipy+ny*wh*.8+(6 if sit else 50)*s)],5*s,stripe)
    # head
    hx=sh[0]+dirx*30*s+f*head*0.3*s; hy=sh[1]+diry*30*s
    g.line([sh,(hx,hy+10*s)],16*s,skin)
    g.ell(hx-19*s,hy-24*s,hx+19*s,hy+24*s,skin)
    # beard
    g.poly([(hx-f*2*s,hy+2*s),(hx+f*22*s,hy+3*s),(hx+f*20*s,hy+20*s),(hx+f*6*s,hy+32*s),(hx-f*14*s,hy+22*s),(hx-f*17*s,hy+4*s)],beard)
    g.poly([(hx+f*17*s,hy-4*s),(hx+f*33*s,hy+6*s),(hx+f*17*s,hy+9*s)],skin)  # nose
    g.line([(hx+f*6*s,hy-6*s),(hx+f*16*s,hy-5*s)],2.2*s,'#2a211c')
    # cap
    g.ell(hx-21*s,hy-34*s,hx+21*s,hy-6*s,cap)
    g.poly([(hx+f*8*s,hy-15*s),(hx+f*30*s,hy-12*s),(hx+f*8*s,hy-8*s)],cap)
    # front arm
    a,b=armF
    e=(sh[0]+v(a,84)[0],sh[1]+v(a,84)[1]);h=(e[0]+v(b,78)[0],e[1]+v(b,78)[1])
    g.line([sh,e,h],23*s,jacket)
    if hand: g.circ(h[0],h[1],9.5*s,skin)
    return dict(sh=sh,head=(hx,hy),hand=h,hip=(hipx,hipy))

def woman(g,x,y,s=1.0,f=1,dress='#6a4f86',scarf='#3f8c8a'):
    g.poly([(x-18*s,y-300*s),(x+18*s,y-300*s),(x+34*s,y-10*s),(x-34*s,y-10*s)],dress)
    g.ell(x-18*s,y-370*s,x+18*s,y-322*s,'#b9805a'); g.ell(x-23*s,y-378*s,x+23*s,y-330*s,scarf)
    g.poly([(x-23*s,y-350*s),(x+23*s,y-350*s),(x+28*s,y-290*s),(x-28*s,y-290*s)],scarf)
    g.ell(x-14*s,y-362*s+f*0,x+22*s*f if f>0 else x+14*s,y-332*s,'#b9805a')
    g.line([(x,y-290*s),(x+f*20*s,y-215*s)],16*s,dress)
    g.line([(x-16*s,y-10*s),(x-16*s,y)],24*s,'#2a211c'); g.line([(x+16*s,y-10*s),(x+16*s,y)],24*s,'#2a211c')

def tex(h,w,seed):
    rng=np.random.RandomState(seed); n=np.zeros((h,w),np.float32)
    for sg,am in ((70,.5),(22,.35),(6,.25),(1.4,.22)):
        r=rng.randn(h,w).astype(np.float32); r=cv2.GaussianBlur(r,(0,0),sg); r/=r.std()+1e-6; n+=am*r
    return n
_T=tex(H,W,7)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
_V=1-0.42*(((xx-W/2)/(W/2))**2*0.7+((yy-H/2)/(H/2))**2*0.6)
def finish(img,glow=None,seed=0,dark=1.0):
    a=img.astype(np.float32)
    a=a*(1+0.075*_T[...,None])
    a=a*_V[...,None]*dark
    # slight desaturate / haze
    gr=a.mean(2,keepdims=True); a=gr*0.14+a*0.86
    if glow:
        cx,cy,r,col,k=glow
        d=np.sqrt((xx-cx)**2+(yy-cy)**2); m=np.clip(1-d/r,0,1)**2*k
        a=a+m[...,None]*np.array(hexc(col),np.float32)*0.6
    return np.clip(a,0,255).astype(np.uint8)

# logo (vector, coords from reference crop)
def logo(width,color='#f3eadb',dark='#bdb6a8',alpha=1.0):
    S=6; Wl,Hl=245,205
    im=Image.new('RGBA',(Wl*S,Hl*S),(0,0,0,0)); d=ImageDraw.Draw(im)
    ox,oy=210,143
    def P(pts): return [((x-ox)*S,(y-oy)*S) for x,y in pts]
    def ln(pts,w,c):
        pp=P(pts); d.line(pp,fill=hexc(c)+(255,),width=int(w*S),joint='curve')
        r=w*S/2
        for p in (pp[0],pp[-1]): d.ellipse([p[0]-r,p[1]-r,p[0]+r,p[1]+r],fill=hexc(c)+(255,))
    # legs first (back ones darker)
    for x,c in ((343,dark),(412,dark),(318,color),(390,color)): ln([(x,244),(x,336)],15,c)
    arc=[(382+38*math.cos(math.pi+i*math.pi/20),246+40*math.sin(math.pi+i*math.pi/20)) for i in range(21)]
    ln([(238,168),(262,156),(300,240),(330,243)],14,color)
    ln(arc,14,color)
    ln([(418,246),(436,262),(432,282)],14,color)
    ln([(243,182),(236,230),(228,318)],3,'#d9533a')
    d.ellipse([(222-ox)*S-6*S,(318-oy)*S-6*S,(222-ox)*S+6*S,(318-oy)*S+6*S],fill=hexc('#d9533a')+(255,))
    d.ellipse([(223-ox)*S-6*S,(333-oy)*S-6*S,(223-ox)*S+6*S,(333-oy)*S+6*S],fill=hexc('#d9533a')+(255,))
    h=int(width*Hl/Wl); im=im.resize((width,h),Image.LANCZOS)
    if alpha<1:
        a=np.array(im); a[...,3]=(a[...,3]*alpha).astype(np.uint8); im=Image.fromarray(a)
    return im

def badge(size,alpha=0.95):
    im=Image.open('/mnt/user-data/uploads/3e890af4-image.png').convert('RGBA')
    w,h=im.size; k=w/1080
    im=im.crop((int(110*k),int(110*k),int(970*k),int(970*k))).resize((size*2,size*2),Image.LANCZOS)
    m=Image.new('L',im.size,0); ImageDraw.Draw(m).rounded_rectangle([0,0,im.size[0]-1,im.size[1]-1],radius=int(size*0.2),fill=int(255*alpha))
    im.putalpha(m); return im.resize((size,size),Image.LANCZOS)
