import sys,subprocess,os
sys.path.insert(0,'/home/claude/b')
from scenes import *
from lib import badge
FPS=30; END=74.5
starts=[0,5.6,10.2,16.8,19.0,22.2,28.6,31.0,39.8,46.0,51.5,56.5,58.5,61.8,65.0,67.4,70.8]
# (start,end,text,keyword index)
C=[(0.2,2.2,"Odamlar yashamayapti,",1),(2.2,3.7,"umuman yashamayapti.",1),(3.8,5.5,"Qanaqadir g'unk yashayapmiz.",1),
(5.8,7.3,"Odamlar umuman baxtli emas.",2),(7.4,10.1,"Faqat soxta baxt, kredit,",3),(10.2,13.3,"kerak emas bitovoylar,",2),
(13.4,16.7,"hamma narsa pokazuxa uchun yashayapti.",2),(17.0,18.9,"Umuman baxt yo'q.",2),
(19.0,21.2,"Oldin qo'shnilarimiz ham kelib boradi,",1),(21.2,22.2,"haftalab qolib ketadi.",0),
(22.2,25.3,"Telefon bo'lmasa ham, uyma-uy kelardi,",3),(25.4,27.0,"hozir esa xabar olishga",2),(27.0,28.5,"kelmayapti odamlar bir-biriga.",0),
(28.8,31.0,"Hamma nimadir orqasidan quvadi-ya.",1),(31.2,33.8,"Soxta baxt, qanaqadir g'unk,",3),
(33.8,36.4,"bir-biridan o'tay,",1),(34.6,0,"",0),(36.4,38.3,"bir-biridan zo'r bo'lay,",2),(38.3,39.7,"anavi yaxshiroq yashay,",2)]
# rebuild cleanly (avoid placeholder)
C=[c for c in C if c[2]]
C=[(33.8,35.6,"bir-biridan o'tay,",1) if c[2]=="bir-biridan o'tay," else c for c in C]
C=[(35.6,37.4,"bir-biridan zo'r bo'lay,",2) if c[2]=="bir-biridan zo'r bo'lay," else c for c in C]
C=[(37.4,38.9,"anavi yaxshiroq yashay,",2) if c[2]=="anavi yaxshiroq yashay," else c for c in C]
C+=[(38.9,39.9,"qimmat kiyim olay.",1),(40.2,41.3,"Nima yetmayapti?",1),(41.4,43.0,"Och qolmayapmiz.",1),
(43.1,46.0,"Kiyimimiz bor, yeyishimiz bor.",1),(46.2,47.5,"Nima yetmayapti?",1),
(47.6,50.8,"Hamma narsa bor, lekin yashashni unutib qo'yibdi.",5),(52.0,54.2,"Oqibat, yig'ilishni ham yo'q,",2),
(54.3,56.4,"hamma shashlik qilishni yo'q.",3),(56.6,58.5,"Qo'shni qo'shni bilan oqibati yo'q.",3),
(58.6,61.7,"Salomlashish yo'q, kirib ketadi, to'xtamaydi.",3),(62.0,63.9,"Yoningdagi qo'shningiz kimligini bilmaydi,",2),
(63.9,65.0,"kim ko'chganini bilmaydi.",2),(65.1,67.3,"Qo'shningiz kasalligini bilmaydi.",1),(67.6,70.6,"Odamlar yashashni unutib qo'yibdi.",1)]
C.sort()
FONT=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf',50)
def layout(text):
    ws=text.upper().split(); lines=[[]]; 
    def wd(l): return sum(FONT.getlength(w+' ') for w in l)
    for i,w in enumerate(ws):
        if wd(lines[-1]+[w])>600 and lines[-1]: lines.append([])
        lines[-1].append(w)
    pos=[];k=0
    n=len(lines)
    for li,l in enumerate(lines):
        tot=wd(l)-FONT.getlength(' '); x=360-tot/2; y=300+(li-(n-1)/2)*66
        for w in l: pos.append((w,x,y)); x+=FONT.getlength(w+' ')
    return pos
CARDS=[]
for (a,b,t,kw) in C:
    pos=layout(t); n=len(pos); span=max(0.5,(b-a)*0.7)
    CARDS.append(dict(a=a,b=b,pos=pos,kw=kw,tt=[a+span*i/n for i in range(n)]))
def subtitle(frame,t):
    cd=None
    for c in CARDS:
        if c['a']<=t<c['b']+0.05: cd=c
    if cd is None: return frame
    ov=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
    fade=min(1,(t-cd['a'])/0.15+0.001)
    for i,(w,x,y) in enumerate(cd['pos']):
        on=t>=cd['tt'][i]; key=(i==cd['kw'])
        col=(233,169,41) if key else (246,238,222); al=int(255*fade) if on else int(95*fade)
        d.text((x+2,y+3),w,font=FONT,fill=(0,0,0,int(al*.55)),anchor='lm'); d.text((x,y),w,font=FONT,fill=col+(al,),anchor='lm')
    return ov
BAD=badge(130); BIG=badge(400)
def overlay(frame,ov,xy=None):
    pass
def render_frame(imgs,t,rain):
    # find scene
    si=max(i for i,s in enumerate(starts) if s<=t) if t<END else len(starts)-1
    def get(i):
        a=starts[i]; b=starts[i+1] if i+1<len(starts) else END
        z=1+0.05*min(1,max(0,(t-a)/(b-a))); 
        if i==16: z=1.0+0.03*min(1,max(0,(t-a)/(b-a)))
        M=cv2.getRotationMatrix2D((360,820),0,z); M[0,2]+=-4*(t-a)/(b-a)
        return cv2.warpAffine(imgs[min(i,15)],M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    f=get(si)
    if si+1<len(starts) and starts[si+1]-t<0.5:
        al=1-(starts[si+1]-t)/0.5; f=cv2.addWeighted(f,1-al,get(si+1),al,0); 
    if rain and (si==2 or (si==1 and starts[2]-t<0.5)):
        ov=np.zeros_like(f); 
        for k in range(70):
            x=(k*97+int(t*60))%W; y=(k*211+int(t*700))%H; cv2.line(ov,(x,y),(x-4,y+34),(150,160,178),1,cv2.LINE_AA)
        f=cv2.add(f,(ov*0.6).astype(np.uint8))
    im=Image.fromarray(f).convert('RGBA')
    # logo
    la=1.0
    if t>=70.4: la=max(0,1-(t-70.4)/0.6)
    if la>0:
        b=BAD.copy(); 
        if la<1: a=np.array(b); a[...,3]=(a[...,3]*la).astype(np.uint8); b=Image.fromarray(a)
        im.alpha_composite(b,(360-65,55))
    if t>=70.6:
        k=min(1,(t-70.6)/0.9); b=BIG.copy(); a=np.array(b); a[...,3]=(a[...,3]*k).astype(np.uint8); b=Image.fromarray(a)
        im.alpha_composite(b,(360-200,130))
    else:
        ov=subtitle(f,t)
        if not isinstance(ov,np.ndarray): im.alpha_composite(ov)
    return np.array(im.convert('RGB'))
if __name__=='__main__':
    imgs=[f() for f in SCENES]
    if len(sys.argv)>1:
        ts=[float(x) for x in sys.argv[1:]]
        fr=[render_frame(imgs,t,True) for t in ts]
        Image.fromarray(np.hstack(fr)).resize((len(ts)*360,640)).save('prev.png'); sys.exit()
    tmp='/home/claude/b/out_tmp.mp4'
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-movflags','+faststart',tmp],stdin=subprocess.PIPE)
    for n in range(int(END*FPS)):
        p.stdin.write(render_frame(imgs,n/FPS,True).tobytes())
    p.stdin.close(); 
    if p.wait()==0: os.rename(tmp,'/home/claude/b/sardoba_video.mp4')
