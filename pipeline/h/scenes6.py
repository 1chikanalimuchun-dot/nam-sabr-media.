import sys,math,random
sys.path.insert(0,'/home/claude/b'); sys.path.insert(0,'/home/claude/m')
import numpy as np
from lib import G,W,H,SS,hexc
import build3 as B3
def fin(g,**k): return B3.finish2(g.out(),**k)
def house(g,x0,x1,top,base,wall,roof,win='#9fb6c8',lit=False,door=True,roofh=100):
    g.rect(x0,top,x1,base,wall); g.poly([(x0-20,top),((x0+x1)/2,top-roofh),(x1+20,top)],roof)
    g.rect(x0,base-14,x1,base,'#000000',40)
    wc='#f0c878' if lit else win
    for fx in (0.18,0.62):
        wx=x0+(x1-x0)*fx; g.rect(wx,top+70,wx+62,top+150,wc); g.rect(wx+29,top+70,wx+33,top+150,'#6a5a46'); g.rect(wx,top+106,wx+62,top+110,'#6a5a46')
    if door: dx=x0+(x1-x0)*0.42; g.rect(dx,base-190,dx+78,base,'#6a4f38'); g.circ(dx+66,base-90,5,'#d9b45a')
def tree(g,x,base,h=300,crown='#5f8a44',tr='#5b4332'):
    g.rect(x-14,base-h,x+14,base,tr); g.ell(x-110,base-h-150,x+110,base-h+90,crown); g.ell(x-70,base-h-170,x+120,base-h+20,'#79a050',200)
def T1():
    g=G(); g.multigrad([(0,'#98b6d4'),(.4,'#d5dfe4'),(.65,'#f1e0c6'),(1,'#f1e0c6')])
    g.cloud(160,210,260,30,'#fbf6ec',190); g.cloud(520,330,230,28,'#fbf6ec',180)
    g.mount([(0,900),(120,840),(260,900),(400,850),(560,905),(720,860),(720,950),(0,950)],'#a9bccb',170)
    g.rect(-10,950,W+10,H,'#8a9a58'); g.poly([(-10,1280),(250,950),(420,950),(300,1280)],'#c9b48c',180)
    house(g,440,720,570,950,'#cdb892','#8a5d46'); tree(g,70,950,300)
    g.rect(300,900,420,922,'#7a5030'); 
    for x in (312,408): g.rect(x-5,922,x+5,1010,'#5e3a22')
    r=random.Random(3)
    for i in range(5): g.rect(318+i*18,884-r.randint(0,6),332+i*18,900,'#f0ece0')
    return fin(g,glow=(560,300,420,'#ffe3b0',.2))
def T3b():
    g=G(); g.multigrad([(0,'#9bb8d6'),(.5,'#dfe3e4'),(1,'#f0dfc4')]); g.cloud(200,240,260,30,'#fbf6ec',190); g.cloud(560,380,220,28,'#fbf6ec',180)
    g.rect(-10,960,W+10,H,'#8a9a58'); g.rect(340,950,700,985,'#9a8a7a')
    for x in (350,520,690): g.rect(x-4,520,x+4,950,'#7a5a3a')
    for y in (600,720,840): g.rect(345,y,695,y+6,'#7a5a3a')
    for i in range(6): g.rect(60+i*24,935-(i%2)*14,60+i*24+22,955-(i%2)*14,'#b4573a')
    return fin(g,glow=(500,300,400,'#ffe3b0',.15))
def T3c():
    g=G(); g.multigrad([(0,'#8aa6c8'),(.4,'#e8cfa8'),(.7,'#f0c890'),(1,'#f0c890')]); g.cloud(180,240,260,30,'#fbeedd',190)
    g.rect(-10,960,W+10,H,'#7e9250'); g.rect(-10,1010,W+10,1280,'#b9a77e',90)
    house(g,330,700,560,960,'#ddc9a2','#8f3a32',lit=True,roofh=110); tree(g,90,960,280)
    g.rect(300,985,720,1000,'#a99a7a')
    return fin(g,glow=(520,700,380,'#ffcf80',.25))
def T4():
    g=G(); g.multigrad([(0,'#5d5f86'),(.35,'#9a86a0'),(.62,'#e0aa8c'),(1,'#e0aa8c')])
    g.cloud(170,220,250,30,'#d8bfc8',170); g.cloud(540,340,230,28,'#e8c8bc',160)
    g.rect(-10,960,W+10,H,'#74804c'); g.poly([(-10,1280),(250,960),(420,960),(300,1280)],'#b59f78',160)
    house(g,420,720,560,960,'#b9a284','#6d3a34',lit=True,roofh=110); tree(g,70,960,300,crown='#4f7440')
    return fin(g,glow=(560,720,380,'#ffbd70',.3))
def T5():
    g=G(); g.grad(0,1010,'#6b8590','#52707c'); g.rect(0,1010,W,H,'#4a3a2a'); g.rect(0,1000,W,1012,'#2e241a')
    g.rect(0,260,170,1010,'#1c2432'); g.rect(170,250,184,1010,'#c9b48c')
    g.rect(300,880,700,1010,'#8a4a3a'); g.rect(300,820,700,900,'#9c5a48'); g.rect(320,850,420,910,'#b06a56'); g.rect(580,850,680,910,'#b06a56')
    g.rect(470,420,640,620,'#9fb6c8'); g.line([(555,420),(555,620)],6,'#6a5a46'); g.line([(470,520),(640,520)],6,'#6a5a46')
    g.rect(215,400,224,1000,'#4a3a2a'); g.ell(190,370,250,430,'#f0d890')
    return fin(g,glow=(220,400,320,'#ffd890',.35))
def T6():
    g=G(); g.multigrad([(0,'#141a30'),(.5,'#222c4e'),(1,'#222c4e')])
    r=random.Random(7)
    for i in range(45): g.circ(r.randint(0,W),r.randint(0,420),r.randint(1,3),'#f0e8d0',200)
    g.rect(-10,980,W+10,H,'#262b3c'); g.rect(200,480,560,980,'#4a4a58'); g.poly([(180,480),(380,370),(580,480)],'#2e2e3a')
    g.rect(290,560,470,980,'#e8c27a'); g.rect(290,560,470,980,'#fff0c0',50)
    g.poly([(290,980),(470,980),(560,1280),(200,1280)],'#e8c27a',90)
    return fin(g,glow=(380,780,420,'#ffd890',.3))
def T7():
    g=G(); g.grad(0,1010,'#7a5a3a','#4a3320'); g.rect(0,1010,W,H,'#33261a')
    g.circ(580,520,60,'#ffe0a0',90); g.rect(572,520,588,940,'#3a2a1a'); g.ell(540,470,620,540,'#f6d890')
    return fin(g,glow=(580,540,520,'#ffc870',.45))
def T8():
    g=G(); g.grad(0,1010,'#2a3a5a','#202c48'); g.rect(0,1010,W,H,'#1b2238')
    g.rect(470,300,660,640,'#1d2a52'); g.circ(560,420,34,'#f2e0a8'); g.circ(572,412,30,'#1d2a52')
    r=random.Random(5)
    for i in range(14): g.circ(480+r.randint(0,170),310+r.randint(0,320),2,'#f0e8d0',210)
    g.d.rectangle([470*SS,300*SS,660*SS,640*SS],outline=hexc('#7a5636')+(255,),width=10*SS); g.line([(565,300),(565,640)],7,'#7a5636')
    g.rect(60,330,150,1010,'#7a5636'); g.rect(75,345,135,1010,'#2a3a5a')
    return fin(g,glow=(560,430,300,'#a8c0ff',.25))
def T9():
    g=G(); g.grad(0,1010,'#8a6a4a','#5a4128'); g.rect(0,1010,W,H,'#3f2d1b')
    g.circ(360,560,205,'#4a2e1a'); g.circ(360,560,185,'#efe6d0')
    from PIL import ImageFont
    CF=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf',44*SS)
    for i in range(1,13):
        a=i*math.pi/6
        g.d.text(((360+138*math.sin(a))*SS,(560-138*math.cos(a))*SS),str(i),font=CF,fill=hexc('#2a2a30')+(255,),anchor='mm')
    for i in range(60):
        if i%5==0: continue
        a=i*math.pi/30; g.line([(360+172*math.sin(a),560-172*math.cos(a)),(360+180*math.sin(a),560-180*math.cos(a))],2,'#6a6a70')
    g.line([(360,560),(360+85*math.sin(math.radians(300)),560-85*math.cos(math.radians(300)))],9,'#2a2a30')
    g.line([(360,560),(360+120*math.sin(math.radians(60)),560-120*math.cos(math.radians(60)))],6,'#2a2a30')
    g.circ(360,560,10,'#2a2a30')
    return fin(g,glow=(360,560,380,'#ffd890',.2))
def T10():
    g=G(); g.grad(0,1010,'#d2bd96','#a58a5e'); g.rect(0,1010,W,H,'#6a4f30')
    g.rect(420,260,640,640,'#bfe0f2'); g.line([(530,260),(530,640)],7,'#8a6a43'); g.line([(420,450),(640,450)],7,'#8a6a43')
    g.poly([(420,640),(640,640),(560,1010),(260,1010)],'#fff0c0',60)
    g.rect(30,900,300,930,'#7a5030'); g.rect(40,930,56,1040,'#5e3a22'); g.rect(274,930,290,1040,'#5e3a22')
    return fin(g,glow=(530,420,380,'#fff0c0',.3))
def T11():
    g=G(); g.multigrad([(0,'#a8c4de'),(.4,'#f2dcc0'),(.7,'#f6d9a0'),(1,'#f6d9a0')])
    g.cloud(170,230,250,30,'#fffaf0',200); g.cloud(540,340,230,28,'#fffaf0',190)
    g.circ(600,330,70,'#fff0b8',140)
    g.mount([(0,900),(120,850),(260,900),(400,855),(560,905),(720,865),(720,950),(0,950)],'#b9c8d4',150)
    g.rect(-10,950,W+10,H,'#8aa058'); g.poly([(-10,1280),(250,950),(420,950),(300,1280)],'#cdb88e',170)
    house(g,440,720,570,950,'#d8c49c','#8a5d46',door=False); tree(g,70,950,300)
    g.rect(560,760,640,950,'#2a1e16')
    return fin(g,glow=(600,330,520,'#fff0b0',.3))
SCN=[T1,T1,T1,T3b,T3c,T4,T5,T6,T7,T8,T9,T10,T11]
