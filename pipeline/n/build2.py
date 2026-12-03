import sys,subprocess,os
sys.path.insert(0,'/home/claude/b')
from scenes import *
import scenes as SC
from PIL import Image as _I
from lib import badge
FPS=30; END=30.0
starts=[0,5.4,9.0,13.2,17.0,20.4,25.0,26.6]
C=[(1.8,5.3,"Ajoyib yil bo'ldi-a,",0,[1.8,2.4,2.8]),(5.4,8.9,"poyoniga yetmagan havaslar,",2,[5.4,6.2,6.8]),
(9.0,13.1,"behudaga berilgan qadr-qimmatlar,",2,[9.0,9.8,10.6]),(13.2,16.9,"asl qiyofasini ko'rsatgan yuzlar,",3,[13.2,13.8,14.6,15.4]),
(17.0,20.3,"cheksiz ko'z yoshlar,",1,[17.0,18.0,18.5]),(20.4,22.6,"muzlagan hissiyotlar.",0,[20.4,21.0]),(25.0,26.5,"Dekabrga xush kelibsiz.",0,[25.0,25.6,25.85])]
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
CARDS=[]
for (a,b,t,kw,tt) in C:
    pos=layout(t)
    CARDS.append(dict(a=a,b=b,pos=pos,kw=kw,tt=tt))
def subtitle(t):
    cd=None
    for c in CARDS:
        if c['a']<=t<c['b']+0.05: cd=c
    if cd is None: return None
    ov=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
    fade=min(1,(t-cd['a'])/0.15+0.001)
    for i,(w,x,y) in enumerate(cd['pos']):
        on=t>=cd['tt'][i]; key=(i==cd['kw'])
        col=(233,169,41) if key else (246,238,222); al=int(255*fade) if on else int(95*fade)
        d.text((x+2,y+3),w,font=FONT,fill=(0,0,0,int(al*.55)),anchor='lm'); d.text((x,y),w,font=FONT,fill=col+(al,),anchor='lm')
    return ov
def tplace(img,name,x,fy,sc=1.0,flip=False,tint=(1,1,1)):
    s=spr(name).copy(); a=np.array(s).astype(np.float32); a[...,:3]*=np.array(tint,np.float32); s=_I.fromarray(np.clip(a,0,255).astype(np.uint8))
    w,h=s.size; s=s.resize((int(w*sc),int(h*sc)),_I.LANCZOS)
    if flip: s=s.transpose(_I.FLIP_LEFT_RIGHT)
    base=_I.fromarray(img).convert('RGBA'); base.alpha_composite(s,(int(x-s.size[0]/2),int(fy-s.size[1]))); return np.array(base.convert('RGB'))
import random
def SA():
    g=G(); g.multigrad([(0,'#4d5878'),(.6,'#7d82a0'),(1,'#7d82a0')])
    g.rect(-10,1000,W+10,H,'#3a3a4a'); g.rect(-10,985,W+10,1000,'#262633')
    g.rect(330,430,640,900,'#eee6d4'); g.rect(330,430,640,530,'#a8453a'); g.rect(330,430,640,436,'#7a2c24')
    for i in (370,430,500,570,610): g.circ(i,425,9,'#2a2a30')
    f=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf',150*SS)
    g.d.text((485*SS,485*SS),"2026",font=f,fill=(246,238,222,255),anchor='mm')
    for r in range(4):
        for c in range(7): g.rect(350+c*40,560+r*60,376+c*40,598+r*60,'#d9cfb8')
    g.rect(350+5*40,560+3*60,376+5*40,598+3*60,'#a8453a')
    r=random.Random(4)
    for (x,y) in [(250,620),(300,720),(260,840),(420,950),(560,980),(190,760),(620,950)]:
        g.poly([(x,y),(x+44,y+8),(x+38,y+52),(x-6,y+44)],'#eee6d4',235)
    img=finish(g.out(),glow=(480,670,360,'#ffe2a8',.18))
    return tplace(img,'stand',190,1040,1.0)
def SB():
    g=G(); g.multigrad([(0,'#8d93b3'),(.35,'#d3b2ac'),(.6,'#ecd2b4'),(1,'#ecd2b4')])
    g.cloud(160,230,260,30,'#f1e4d6',170); g.cloud(540,360,240,28,'#f1e4d6',160)
    g.mount([(0,900),(110,800),(240,900),(360,830),(480,900),(600,790),(720,880),(720,930),(0,930)],'#a6a3b3',190)
    g.rect(-10,915,300,H,'#7a6244'); g.rect(660,915,W+10,H,'#7a6244'); g.rect(300,930,660,H,'#27324e')
    g.rect(-10,900,470,916,'#7a5636')
    for x in range(480,650,34): g.line([(x,903),(x+22,903)],4,'#fff7e8',150)
    g.line([(470,908),(650,908)],2,'#fff7e8',110)
    g.rect(300,940,660,H,'#1e2840',60)
    img=finish(g.out(),glow=(560,900,340,'#ffd9a0',.25))
    return tplace(img,'stand',385,902,1.0)
def SC_():
    g=G(); g.multigrad([(0,'#7b7a92'),(.45,'#c7a99b'),(.7,'#dcc09a'),(1,'#dcc09a')])
    g.cloud(190,300,260,30,'#e6d6c6',160); g.cloud(540,200,220,28,'#e6d6c6',150)
    g.rect(-10,930,W+10,H,'#7e8650')
    r=random.Random(11)
    for i in range(46):
        x=r.randint(20,700); y=r.randint(980,1230); s=10+(y-980)/20
        g.ell(x-s,y-s*.45,x+s,y+s*.45,'#c9992f'); g.ell(x-s*.7,y-s*.35,x+s*.7,y+s*.3,'#e8c25a')
    for i in range(9):
        x=r.randint(40,680); y=r.randint(300,800); g.circ(x,y,9,'#e8c25a',200)
    for i in range(7):
        x=r.randint(40,680); y=r.randint(1000,1220); g.rect(x,y,x+34,y+22,'#e8e4d6',220)
    img=finish(g.out(),glow=(360,1050,320,'#ffd98a',.18))
    return tplace(img,'slump',360,1030,0.95)
def SE():
    g=G(); g.multigrad([(0,'#141a2c'),(.5,'#232c47'),(1,'#232c47')])
    g.cloud(220,190,420,70,'#2c344e',230); g.cloud(520,300,380,60,'#323b57',230)
    g.rect(-10,960,W+10,H,'#232838'); g.ell(120,1120,640,1230,'#4a5778',170); g.ell(190,1140,570,1200,'#6a7aa0',120)
    img=finish(g.out())
    return tplace(img,'slump',360,1040,0.95,tint=(.85,.9,1.05))
def SF():
    g=G(); g.multigrad([(0,'#aebccd'),(.5,'#d7e0ea'),(1,'#e8eef4')])
    g.cloud(190,250,300,34,'#f3f6fa',200); g.cloud(540,380,240,30,'#f3f6fa',190)
    g.mount([(0,900),(120,780),(260,900),(390,820),(520,900),(640,770),(720,880),(720,930),(0,930)],'#b7c3d3',210)
    g.mount([(100,800),(120,780),(150,810)],'#ffffff'); g.mount([(600,792),(640,770),(670,800)],'#ffffff')
    g.rect(-10,925,W+10,H,'#dfe7ef'); g.rect(-10,925,W+10,940,'#c3cfdc')
    g.rect(560,560,576,930,'#4d4a50'); g.line([(568,700),(500,620),(470,560)],8,'#4d4a50'); g.line([(568,690),(640,600),(670,540)],8,'#4d4a50'); g.line([(568,620),(530,520)],6,'#4d4a50'); g.line([(500,620),(460,640)],5,'#4d4a50'); g.line([(640,600),(690,610)],5,'#4d4a50')
    img=finish(g.out(),dark=1.0)
    return tplace(img,'stand',280,1040,1.0,tint=(.82,.93,1.12))
def SG():
    g=G(); g.multigrad([(0,'#6f6d93'),(.3,'#b79aa4'),(.6,'#e3b79a'),(1,'#e3b79a')])
    for (x,y,w) in [(120,200,240),(300,360,260),(560,260,210)]: g.cloud(x,y,w,30,'#f0dccf',190)
    g.circ(560,1050,70,'#f2d9a0',130)
    g.ell(-160,985,W+160,1500,'#e8e2ea'); g.ell(-160,1010,W+160,1500,'#f1edf1')
    g.rect(520,880,640,990,'#b9917f'); g.poly([(510,880),(580,830),(650,880)],'#6b4a3a'); g.rect(545,915,585,955,'#f0c878'); g.rect(610,830,628,880,'#6b4a3a')
    for i in range(4): g.circ(619+i*8,810-i*30,10+i*5,'#d8d2d8',110-i*20)
    img=finish(g.out(),glow=(560,950,420,'#ffd0a0',.3))
    return tplace(img,'stand',255,1005,1.1,tint=(.95,.95,1.0))
def SD():
    img=SC.S8(); img=SC.place(img,'stand',130,1030,1.0,False); return SC.place(img,'red',480,1010,1.0,False)
SCN=[SA,SB,SC_,SD,SE,SF,SG]
def turtle(width):
    im=Image.open('/mnt/user-data/uploads/3e890af4-image.png').convert('RGB'); a=np.array(im).astype(np.float32)
    bg=np.array([237,229,217],np.float32); d=np.linalg.norm(a-bg,axis=2)
    al=np.clip(d/70,0,1)[...,None]
    col=np.clip((a-(1-al)*bg)/np.maximum(al,1e-3),0,255)
    rgba=np.dstack([col,al[...,0]*255]).astype(np.uint8)
    ys,xs=np.where(rgba[...,3]>8); rgba=rgba[ys.min():ys.max()+1,xs.min():xs.max()+1]
    t=Image.fromarray(rgba); h=int(width*t.size[1]/t.size[0]); t=t.resize((width,h),Image.LANCZOS)
    pad=18; canvas=Image.new('RGBA',(width+2*pad,h+2*pad),(0,0,0,0)); canvas.alpha_composite(t,(pad,pad))
    A=np.array(canvas)[...,3]; halo=cv2.GaussianBlur(cv2.dilate(A,np.ones((5,5),np.uint8)),(0,0),5)
    hl=np.zeros_like(np.array(canvas)); hl[...]=(237,229,217,0); hl[...,3]=(halo*0.55).astype(np.uint8)
    H_=Image.fromarray(hl); H_.alpha_composite(canvas); return H_
BAD=turtle(120); BIG=turtle(250)
def snow(f,t,n,speed,sz):
    ov=np.zeros_like(f)
    for k in range(n):
        x=int((k*131+ t*speed*0.2*(1+(k%3))+ 30*np.sin(t+k))%W); y=int((k*197+t*speed*(1+(k%4)*.3))%H)
        cv2.circle(ov,(x,y),sz+(k%3),(235,240,250),-1,cv2.LINE_AA)
    return cv2.addWeighted(f,1,ov,0.8,0)
def rain(f,t,n,L):
    ov=np.zeros_like(f)
    for k in range(n):
        x=(k*97+int(t*60))%W; y=(k*211+int(t*900))%H; cv2.line(ov,(x,y),(x-5,y+L),(150,165,190),1,cv2.LINE_AA)
    return cv2.add(f,(ov*0.6).astype(np.uint8))
def anim(f,i,t):
    if i==4: return rain(f,t,160,46)
    if i==5: return snow(f,t,120,90,2)
    if i==6 or i==7: return snow(f,t,50,55,2)
    return f
def render_frame(imgs,t):
    n=len(starts)
    si=max(i for i,s in enumerate(starts) if s<=t)
    def get(i):
        a=starts[i]; b=starts[i+1] if i+1<n else END
        z=1+0.05*min(1,max(0,(t-a)/(b-a)))
        M=cv2.getRotationMatrix2D((360,820),0,z); M[0,2]+=-4*(t-a)/(b-a)
        return anim(cv2.warpAffine(imgs[min(i,n-2)],M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT),i,t)
    f=get(si)
    if si+1<n and starts[si+1]-t<0.5:
        al=1-(starts[si+1]-t)/0.5; f=cv2.addWeighted(f,1-al,get(si+1),al,0)
    im=Image.fromarray(f).convert('RGBA')
    tl=starts[-1]
    la=1.0 if t<tl else max(0,1-(t-tl)/0.6)
    if la>0:
        b=BAD.copy()
        if la<1: a=np.array(b); a[...,3]=(a[...,3]*la).astype(np.uint8); b=Image.fromarray(a)
        im.alpha_composite(b,(360-b.size[0]//2,60))
    if t>=tl+0.2:
        k=min(1,(t-tl-0.2)/0.9); b=BIG.copy(); a=np.array(b); a[...,3]=(a[...,3]*k).astype(np.uint8); b=Image.fromarray(a); im.alpha_composite(b,(360-b.size[0]//2,200))
    else:
        ov=subtitle(t)
        if ov is not None: im.alpha_composite(ov)
    return np.array(im.convert('RGB'))
if __name__=='__main__':
    imgs=[f() for f in SCN]
    if len(sys.argv)>1:
        ts=[float(x) for x in sys.argv[1:]]; fr=[render_frame(imgs,t) for t in ts]
        Image.fromarray(np.hstack(fr)).resize((len(ts)*360,640)).save('prev.png'); sys.exit()
    tmp='/home/claude/n/out_tmp.mp4'
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-movflags','+faststart',tmp],stdin=subprocess.PIPE)
    for k in range(int(END*FPS)): p.stdin.write(render_frame(imgs,k/FPS).tobytes())
    p.stdin.close()
    if p.wait()==0:
        t2='/home/claude/n/mux_tmp.mp4'
        r=subprocess.run(['ffmpeg','-v','error','-y','-i',tmp,'-i','/mnt/user-data/uploads/bb2d6298-4965.mp4','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','160k','-shortest',t2])
        if r.returncode==0: os.rename(t2,'/home/claude/n/sardoba_dekabr_ovozli.mp4')
