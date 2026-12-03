from lib import *
def man(*a,**k): return dict(sh=(0,0),head=(0,0),hand=(300,900),hip=(0,0))
def woman(*a,**k): return None
def S1():
    g=G(); g.multigrad([(0,'#5d5f86'),(.35,'#8c7a96'),(.6,'#d4a58f'),(1,'#d4a58f')])
    g.cloud(160,170,260,38,'#cfc4cf',150); g.cloud(520,260,240,34,'#d9c2c0',140)
    g.rect(-10,430,390,930,'#a89a80'); g.rect(330,560,820,930,'#bcab8a')
    for r in range(4):
        for c in range(3): g.rect(40+c*105,480+r*105,100+c*105,540+r*105,'#8c8574')
    g.rect(555,640,625,730,'#e6c274'); g.rect(555,684,625,688,'#7c6b4c'); g.rect(587,640,591,730,'#7c6b4c')
    g.rect(690,630,720,780,'#1d2030')
    g.rect(-10,930,W+10,H,'#8d897f'); g.rect(-10,930,W+10,945,'#6f6c66')
    g.rect(0,1130,W,1136,'#a19d90',120)
    woman(g,615,1010,0.78,1); man(g,545,1010,0.78,1,lean=6,armF=(25,60),armB=(-5,5),jacket='#2c4f86',trou='#26262c',cap='#1c1c1e',stripe='#7f93c1',legF=(18,0),legB=(-15,0))
    man(g,190,1030,1.0,1,armF=(6,16),armB=(-4,6),head=0)
    return finish(g.out(),glow=(585,690,260,'#ffd98a',.5))
def S2():
    g=G(); g.rect(0,0,W,H,'#2d3a5c'); g.grad(0,H,'#2f3c60','#222a45')
    g.rect(0,980,W,H,'#222640')
    g.rect(470,170,670,420,'#2c4f9a'); g.rect(470,170,670,420,'#9fb6e8',40)
    g.line([(570,170),(570,420)],8,'#8f6a43'); g.line([(470,295),(670,295)],8,'#8f6a43'); g.d.rectangle([470*SS,170*SS,670*SS,420*SS],outline=hexc('#8f6a43')+(255,),width=10*SS)
    g.rect(55,260,125,640,'#6a4a33'); g.circ(90,320,32,'#e8e4d6'); g.line([(90,320),(90,298)],3,'#444444'); g.line([(90,320),(105,325)],3,'#444444')
    g.rect(78,520,102,620,'#b79a52'); g.circ(90,590,15,'#c5a95b')
    g.rect(120,900,720,1010,'#d9d9db'); g.rect(120,990,720,1050,'#3a3550'); g.ell(560,860,700,940,'#e8e8ea')
    man(g,330,1020,1.0,1,sit=True,lean=22,legF=(88,2),legB=(82,2),armF=(40,92),armB=(30,80),head=12,hip=(360,935))
    return finish(g.out(),glow=(570,290,340,'#7fa0ff',.35))
def S3():
    g=G(); g.multigrad([(0,'#3e4b6c'),(.55,'#5d6f93'),(1,'#5d6f93')])
    g.cloud(210,160,300,34,'#cfd0cc',190); g.cloud(500,255,330,34,'#cfd0cc',190)
    g.poly([(-10,880),(W+10,770),(W+10,H),(-10,H)],'#4f5750')
    for (px,py) in [(150,450),(250,420),(335,440),(410,390),(470,310),(560,290),(610,190),(665,125),(130,480),(380,470),(300,520)]:
        g.rect(px-15,py-15,px+15,py+15,'#ececea',230)
    man(g,300,985,1.0,1,lean=28,armF=(-25,-120),armB=(-70,-140),legF=(24,6),legB=(-14,-6),head=10,jacket='#1b2030')
    return finish(g.out())
def S4():
    g=G(); g.multigrad([(0,'#a7b0c0'),(.7,'#d8cbb8'),(1,'#d8cbb8')])
    g.mount([(0,880),(120,810),(250,880),(380,820),(520,880),(700,830),(730,880)],'#9aa0a8',200)
    g.rect(-10,900,W+10,H,'#8f9060'); g.rect(-10,900,W+10,915,'#5a5c3c')
    g.cloud(360,300,300,40,'#8c919b',230); g.cloud(180,420,200,30,'#e8e2d2',180)
    for (bx,by) in [(120,520),(570,610),(480,470)]: g.line([(bx,by),(bx+14,by-8),(bx+28,by)],3,'#3a3a36')
    man(g,360,1010,0.72,1,lean=10,armF=(6,12),armB=(-4,4),head=16)
    return finish(g.out())
def S5():
    g=G(); g.multigrad([(0,'#6a6f99'),(.45,'#cc9a88'),(.7,'#e3b283'),(1,'#e3b283')])
    g.cloud(150,300,230,30,'#e9d3c0',180); g.cloud(470,430,260,34,'#e9d3c0',170)
    g.rect(-10,860,W+10,H,'#7e8a48')
    g.rect(580,640,606,930,'#5b4332'); g.ell(470,360,760,700,'#5f7d3e'); g.ell(520,330,740,600,'#76954a',200)
    g.rect(40,1040,680,1068,'#8b4a2f'); 
    for x in (70,360,650): g.rect(x-10,1068,x+10,1190,'#6f3a25')
    man(g,170,1040,0.8,1,sit=True,lean=6,legF=(88,2),legB=(86,2),armF=(30,80),armB=(20,70),jacket='#23283a',hip=(185,970))
    man(g,430,1040,0.8,-1,sit=True,lean=0,legF=(88,2),legB=(86,2),armF=(20,70),jacket='#d4762f',trou='#4a4a52',cap='#eeeae0',hip=(445,970),stripe='#e9d3b0')
    man(g,560,1040,0.8,-1,sit=True,lean=0,legF=(88,2),legB=(86,2),armF=(20,70),jacket='#3a5f94',trou='#2a2a30',cap='#eeeae0',hip=(575,970),stripe='#9db3d6')
    g.ell(300,1010,350,1040,'#d9d4c4'); g.circ(268,1030,16,'#d7d2c2'); g.rect(255,1020,282,1040,'#e9e4d6')
    g.ell(335,1018,365,1040,'#c8a05a')
    g.circ(360,540,70,'#f2c27a',120)
    return finish(g.out(),glow=(360,560,380,'#ffbf70',.35))
def S6():
    g=G(); g.rect(0,0,W,H,'#1f2840'); g.grad(0,H,'#252f4d','#1a2036')
    g.rect(0,1000,W,H,'#171b2c')
    g.rect(250,300,540,700,'#26335a'); 
    import random; r=random.Random(5)
    for i in range(40):
        a,b=260+r.randint(0,270),520+r.randint(0,170); g.rect(a,b,a+3,b+4,'#f0d58f',200)
    g.d.rectangle([250*SS,300*SS,540*SS,700*SS],outline=hexc('#0e1220')+(255,),width=12*SS); g.line([(395,300),(395,700)],8,'#0e1220')
    for (wx,wy) in [(30,230),(620,200)]:
        g.rect(wx,wy,wx+80,wy+120,'#e6c27a'); g.rect(wx+34,wy,wx+40,wy+120,'#6a5a3a'); g.rect(wx,wy+56,wx+80,wy+62,'#6a5a3a')
        g.ell(wx+22,wy+58,wx+62,wy+120,'#2a2230')
    m=man(g,230,1060,1.0,1,lean=8,armF=(30,150),armB=(-4,6),head=8)
    return finish(g.out(),glow=(260,780,230,'#a8dcff',.28))
def S7():
    g=G(); g.multigrad([(0,'#a8b4c6'),(.7,'#d3cdbd'),(1,'#d3cdbd')])
    g.mount([(0,900),(140,800),(300,900),(480,820),(620,900),(720,860),(720,920),(0,920)],'#9aa3b0',180)
    g.rect(-10,900,W+10,H,'#8a8a58'); g.cloud(200,250,300,36,'#ebe6d8',200); g.cloud(560,380,220,30,'#ebe6d8',180)
    man(g,120,1040,1.0,1,lean=-2,armF=(6,14),armB=(-4,5),head=0)
    for x,sc in ((430,.7),(620,.62)):
        px,py=x+int(110*sc),1010-int(300*sc)
        g.line([(x+30,1010-int(330*sc)),(px,py)],3,'#4a3a2a'); g.line([(px,py),(px,py+36)],2,'#4a3a2a'); g.circ(px,py+52,17,'#d6a93a'); g.circ(px-4,py+48,6,'#f2d57a')
    return finish(g.out())
def S8():
    g=G(); g.grad(0,1010,'#8a6a4a','#b0925f'); g.rect(0,1010,W,H,'#5a4128')
    g.rect(0,1010,W,1022,'#3f2d1b')
    g.rect(300,300,670,1060,'#d9b45a'); g.rect(326,326,644,1034,'#a9c6d2'); g.poly([(326,326),(420,326),(326,520)],'#d6e8ee',120)
    man(g,520,1030,1.05,-1,lean=-8,armF=(-20,20),armB=(10,40),jacket='#a8302e',trou='#2b2223',cap='#d9b45a',stripe='#d9b45a',head=-4)
    man(g,130,1030,1.0,1,lean=6,armF=(8,22),armB=(-4,6),head=4)
    return finish(g.out(),glow=(480,640,300,'#cfeaf3',.2))
def S9():
    g=G(); g.grad(0,H,'#9c6a2f','#4a3220'); g.rect(0,1030,W,H,'#4b3320')
    g.rect(40,900,520,935,'#7a5030'); 
    for x in (70,490): g.rect(x-8,935,x+8,1100,'#5a3a22')
    g.ell(200,820,380,905,'#4a4a4c'); g.rect(205,780,375,850,'#58585a'); g.ell(205,760,375,800,'#e6c87a')
    for i in range(3): g.line([(260+i*40,760),(250+i*40,700),(275+i*40,640)],8,'#f3e6c4',70)
    for x in (60,100,140): g.ell(x,880,x+40,905,'#d9a85a')
    g.rect(400,845,490,900,'#4f7a9c'); g.rect(405,830,485,848,'#7aa05f'); g.rect(410,815,480,832,'#a24a3a')
    g.ell(70,860,170,900,'#cfd0cc'); g.circ(100,860,14,'#c0492e'); g.circ(130,858,14,'#d6a93a')
    man(g,610,1090,1.0,-1,lean=-4,armF=(-6,10),armB=(4,8),head=-6)
    g.circ(260,300,150,'#ffb860',70)
    return finish(g.out(),glow=(260,420,400,'#ffb860',.5))
def S10():
    g=G(); g.multigrad([(0,'#1c2342'),(.6,'#2d3a63'),(1,'#232a48')]); 
    import random; r=random.Random(9)
    for i in range(50): g.circ(r.randint(0,W),r.randint(0,500),r.randint(1,3),'#f0e8d0',200)
    g.circ(120,170,40,'#f2d89a'); 
    g.rect(0,980,W,H,'#262b45')
    g.rect(40,700,220,980,'#2b3250'); g.rect(70,740,190,880,'#3a4670'); g.rect(520,640,690,980,'#2b3250'); g.rect(540,700,670,800,'#33406b'); g.rect(235,860,360,980,'#2e3555')
    g.poly([(250,0),(470,0),(560,1010),(160,1010)],'#cfd8f0',48)
    g.poly([(150,1060),(570,1060),(600,1190),(120,1190)],'#2e7f8a'); g.poly([(150,1060),(570,1060),(560,1075),(160,1075)],'#53a3ae')
    man(g,360,1120,1.0,1,sit=True,lean=4,legF=(95,-8),legB=(80,-6),armF=(8,64),armB=(2,70),head=0,hip=(380,1050))
    return finish(g.out(),dark=0.95)
def S11():
    g=G(); g.multigrad([(0,'#5d5a86'),(.4,'#b88d8d'),(.65,'#e0a97d'),(1,'#e0a97d')])
    g.cloud(180,340,250,30,'#e8cdbd',170); g.cloud(540,240,220,28,'#d8bfc0',160)
    g.rect(-10,900,W+10,H,'#7b8548'); g.rect(500,560,530,920,'#4a3a2c'); g.ell(360,200,720,640,'#566f38'); g.ell(430,160,690,520,'#6f8d46',210)
    g.rect(40,1040,600,1065,'#7e4a2f')
    for x in (70,340,570): g.rect(x-9,1065,x+9,1180,'#5e3722')
    g.rect(110,1010,230,1040,'#3a3a3a'); g.rect(110,1040,230,1075,'#262626'); 
    for x in (140,180,215): g.rect(x,1048,x+16,1062,'#7a7a78')
    g.line([(280,1030),(420,1020)],3,'#8e8e88'); g.line([(290,1042),(430,1036)],3,'#8e8e88')
    man(g,420,1130,0.95,-1,lean=4,armF=(10,20),armB=(2,8),head=-6)
    return finish(g.out(),glow=(480,980,330,'#ffb070',.2))
def S12():
    g=G(); g.multigrad([(0,'#9aa7b9'),(.55,'#d8cfbf'),(1,'#d8cfbf')])
    g.cloud(200,260,280,34,'#ece6d8',200); g.cloud(540,150,220,28,'#ece6d8',180)
    g.rect(-10,930,W+10,H,'#8a8f5a')
    g.rect(20,560,300,930,'#c9b48c'); g.poly([(10,560),(160,470),(310,560)],'#8a5d46'); g.rect(60,660,140,760,'#e6c274'); g.rect(100,660,106,760,'#7a6a4a')
    g.rect(420,600,710,930,'#b9917f'); g.poly([(410,600),(565,510),(720,600)],'#6b4a3a'); g.rect(570,690,650,790,'#e6c274'); g.rect(607,690,613,790,'#7a6a4a')
    g.rect(340,720,372,1000,'#6a5a46'); 
    for x in range(332,380,12): g.rect(x,700,x+4,1010,'#54463a')
    man(g,200,1060,1.0,1,lean=3,armF=(6,12),armB=(-4,4),head=10)
    man(g,520,1060,1.0,1,lean=3,armF=(6,12),armB=(-4,4),head=0,jacket='#2c4f86',trou='#26262c',cap='#1c1c1e',stripe='#7f93c1')
    return finish(g.out())
def S13():
    g=G(); g.grad(0,1000,'#8f8a74','#a39d82'); g.rect(0,1000,W,H,'#4f4a3c'); g.rect(0,980,W,1000,'#6b6552')
    for x in (40,300,600): g.rect(x,420,x+110,990,'#6a4f38'); g.rect(x+85,700,x+95,720,'#d9b45a')
    g.rect(300,420,410,990,'#171512'); g.poly([(300,420),(210,470),(210,990),(300,990)],'#6a4f38')
    g.rect(0,0,W,110,'#6e6a58'); g.rect(280,60,440,90,'#d9c88a',200)
    g.poly([(300,420),(410,420),(410,990),(300,990)],'#e6c274',90)
    man(g,130,1080,1.0,1,lean=4,armF=(90,100),armB=(-4,5),head=4)
    man(g,520,1090,1.0,-1,lean=14,armF=(-10,8),armB=(6,14),head=-12,legF=(-18,2),legB=(12,0),jacket='#2c4f86',trou='#26262c',cap='#1c1c1e',stripe='#7f93c1')
    return finish(g.out(),glow=(360,700,260,'#ffd98a',.2))
def S14():
    g=G(); g.multigrad([(0,'#6d6a8d'),(.35,'#c59a8b'),(.6,'#d6ae8f'),(1,'#d6ae8f')])
    g.rect(40,150,680,980,'#b7a687'); import random; r=random.Random(2)
    for rr in range(7):
        for c in range(4):
            lit=r.random()<.22; x=90+c*145; y=200+rr*105
            g.rect(x,y,x+90,y+68,'#e6c274' if lit else '#7d7f8e'); g.rect(x,y+30,x+90,y+34,'#5c5648')
    g.rect(-10,980,W+10,H,'#8c887a')
    g.rect(110,1020,230,1110,'#a9855a'); g.rect(235,1050,330,1110,'#bb946a'); g.rect(130,950,215,1022,'#9a7650'); g.line([(110,1065),(230,1065)],4,'#6e5236')
    man(g,500,1080,1.0,-1,lean=-6,armF=(-4,10),armB=(5,12),head=-14)
    return finish(g.out())
def S15():
    g=G(); g.multigrad([(0,'#1a2040'),(.6,'#2d3a63'),(1,'#222846')])
    g.rect(380,220,720,1000,'#202744'); 
    for rr in range(5):
        for c in range(3):
            g.rect(405+c*105,260+rr*140,485+c*105,350+rr*140,'#2c3558')
    g.rect(510,540,590,630,'#e6c274'); g.rect(520,595,580,625,'#c9a45a'); g.ell(530,578,552,596,'#2a2230'); g.rect(550,584,578,606,'#8a5a5a')
    g.rect(-10,1010,W+10,H,'#141830'); g.rect(-10,985,W+10,1000,'#3a4060'); 
    for x in range(0,740,60): g.rect(x,985,x+6,1120,'#3a4060')
    man(g,200,1010,1.0,1,lean=14,armF=(70,92),armB=(60,88),head=14)
    return finish(g.out(),glow=(550,590,240,'#ffd98a',.3))
def S16(logo_big=False):
    g=G(); g.multigrad([(0,'#7c7d9d'),(.25,'#b69aa0'),(.55,'#e2b186'),(1,'#e6bf8a')])
    for (x,y,w) in [(100,190,240),(250,330,260),(220,470,230),(520,260,200)]: g.cloud(x,y,w,30,'#efdcc9',190)
    g.circ(560,1060,70,'#f2d78a',140); g.circ(560,1060,110,'#f2d78a',60)
    g.ell(-120,990,W+120,1500,'#7d8c4e'); g.rect(-10,985,W+10,1003,'#4b3a2e'); g.ell(-120,1000,W+120,1500,'#7d8c4e')
    man(g,255,1005,1.05 if not logo_big else 1.05,1,lean=0,armF=(70,92),armB=(60,88),head=6)
    return finish(g.out(),glow=(560,1000,420,'#ffd67a',.35))


from PIL import Image as _I
_cache={}
def spr(name):
    if name not in _cache:
        im=_I.open(f'/home/claude/b/spr/{name}.png').convert('RGBA')
        if name in ('blue','woman'):
            pass
        _cache[name]=im
    return _cache[name]
def _mk_split():
    p=_I.open('/home/claude/b/spr/pair.png').convert('RGBA'); w,h=p.size
    a=np.array(p)[...,3]; col=(a>0).sum(0)
    # find gap column nearest 45-55% with min coverage in upper body
    up=(a[:int(h*.5)]>0).sum(0); lo=int(w*.38); hi=int(w*.62); cut=lo+int(np.argmin(up[lo:hi]))
    _cache['blue']=p.crop((0,0,cut,h)); _cache['woman']=p.crop((cut,0,w,h))
_mk_split()
def place(img,name,x,fy,sc=1.0,flip=False):
    s=spr(name); w,h=s.size; s=s.resize((max(1,int(w*sc)),max(1,int(h*sc))),_I.LANCZOS)
    if flip: s=s.transpose(_I.FLIP_LEFT_RIGHT)
    base=_I.fromarray(img).convert('RGBA'); base.alpha_composite(s,(int(x-s.size[0]/2),int(fy-s.size[1]))); return np.array(base.convert('RGB'))
PL={S1:[('stand',190,1030,1.0,False),('pair',610,1030,.85,False)],
S2:[('bed',330,1070,1.35,False)],
S3:[('sack',320,990,1.0,False)],
S4:[('slump',360,1010,.9,False)],
S5:[('stand',150,1040,.9,False),('pair',500,1040,.9,False)],
S6:[('stand',230,1060,1.0,False)],
S7:[('stand',120,1040,1.0,False),('pair',430,1010,.7,False),('stand',620,1010,.62,False)],
S8:[('stand',130,1030,1.0,False),('red',480,1010,1.0,False)],
S9:[('stand',610,1090,1.0,True)],
S10:[('pray',360,1120,1.2,False)],
S11:[('stand',420,1130,.95,True)],
S12:[('stand',200,1060,1.0,False),('blue',520,1060,1.0,True)],
S13:[('stand',130,1080,1.0,False),('blue',520,1090,1.0,True)],
S14:[('stand',500,1080,1.0,True)],
S15:[('slump',200,1010,1.0,False)],
S16:[('stand',255,1005,1.15,False)]}
def _wrap(f):
    def g():
        img=f()
        for (n,x,y,sc,fl) in PL[f]: img=place(img,n,x,y,sc,fl)
        return img
    return g
SCENES=[_wrap(f) for f in (S1,S2,S3,S4,S5,S6,S7,S8,S9,S10,S11,S12,S13,S14,S15,S16)]
