# More backgrounds so every video can have a setting that fits its theme.
import sys,math,random
sys.path.insert(0,'/home/claude/b'); sys.path.insert(0,'/home/claude/m'); sys.path.insert(0,'/home/claude/h')
from lib import G,W,H,SS,hexc
from scenes6 import fin,house,tree
def S_school():   # T12 classroom: blackboard, desks, window
    g=G(); g.grad(0,1010,'#c9b78e','#b09c72'); g.rect(0,1010,W,H,'#6e5234'); g.rect(0,1000,W,1012,'#4a3622')
    g.rect(60,300,480,620,'#2f4a3e'); g.rect(50,290,490,300,'#7a5030'); g.rect(50,620,490,632,'#7a5030')
    g.line([(110,380),(250,380)],5,'#e8e4d8',200); g.line([(110,430),(330,430)],5,'#e8e4d8',200); g.line([(110,480),(210,480)],5,'#e8e4d8',200)
    g.rect(540,330,690,600,'#bfe0f2'); g.line([(615,330),(615,600)],6,'#8a6a43'); g.line([(540,465),(690,465)],6,'#8a6a43')
    for x in (60,300,520):
        g.rect(x,880,x+170,905,'#8a5a34'); g.rect(x+10,905,x+22,1010,'#5e3a22'); g.rect(x+148,905,x+160,1010,'#5e3a22')
    return fin(g,glow=(615,450,380,'#fff0c0',.3))
def S_bazaar():   # T13 market street with striped awnings
    g=G(); g.multigrad([(0,'#9fc0dc'),(.35,'#e9e2cf'),(1,'#f0dcb8')]); g.cloud(180,230,250,30,'#fbf6ec',190)
    g.rect(0,930,W,H,'#b79f74'); g.rect(0,925,W,940,'#8a7650')
    for i,(x0,c) in enumerate([(0,'#b4573a'),(250,'#d9a441'),(500,'#3f8c8a')]):
        g.rect(x0+20,640,x0+210,930,'#6a4f38'); 
        for k in range(5): g.poly([(x0+k*40,560),(x0+k*40+40,560),(x0+k*40+40,640),(x0+k*40,640)],c if k%2==0 else '#f3eadb')
        for k in range(4): g.circ(x0+55+k*42,800,20,['#c0392b','#e8a33d','#7aa04a','#d96a3a'][(k+i)%4])
        g.rect(x0+20,840,x0+210,860,'#8a5a34')
    return fin(g,glow=(360,500,500,'#ffe3b0',.2))
def S_field():    # T14 golden wheat field at harvest
    g=G(); g.multigrad([(0,'#7fa3c8'),(.35,'#f0d9a8'),(.62,'#f4c870'),(1,'#f4c870')]); g.circ(520,520,80,'#fff0b8',200)
    g.mount([(0,860),(150,800),(300,850),(480,790),(720,850),(720,940),(0,940)],'#b7a98a',150)
    g.rect(-10,930,W+10,H,'#d9b24e')
    r=random.Random(11)
    for i in range(160):
        x=r.randint(0,W); y=r.randint(940,1270); g.line([(x,y),(x+r.randint(-6,6),y-r.randint(40,90))],3,'#b98a2a',220)
    tree(g,620,930,260,crown='#6a8a44')
    return fin(g,glow=(520,520,520,'#ffd890',.35))
def S_river():    # T15 river and wooden bridge, evening
    g=G(); g.multigrad([(0,'#6e7fb0'),(.4,'#e6a98c'),(.62,'#f4cf98'),(1,'#f4cf98')]); g.circ(360,640,90,'#fff0c0',220)
    g.mount([(0,820),(200,740),(380,820),(560,760),(720,830),(720,900),(0,900)],'#8a8aa8',170)
    g.rect(0,900,W,H,'#4f7a98'); 
    for y in range(930,1280,34): g.line([(40,y),(250,y)],3,'#a9cfe6',140); g.line([(380,y+14),(640,y+14)],3,'#a9cfe6',140)
    g.rect(0,1010,W,1040,'#7a5030'); 
    for x in range(0,W,60): g.rect(x,1040,x+10,1110,'#5e3a22')
    g.rect(0,980,W,992,'#5e3a22')
    return fin(g,glow=(360,640,500,'#ffcf80',.35))
def S_mahalla():  # T16 dusk, mosque dome and minaret silhouette
    g=G(); g.multigrad([(0,'#3e4a7a'),(.4,'#a07a8e'),(.65,'#f0b88a'),(1,'#f0b88a')])
    r=random.Random(2)
    for i in range(18): g.circ(r.randint(0,W),r.randint(0,300),2,'#f0e8d0',200)
    g.circ(560,260,34,'#f6e8b8'); g.circ(572,252,30,'#5a5a88')
    g.rect(-10,980,W+10,H,'#6a6048')
    g.rect(120,680,420,980,'#d8c8a4'); g.ell(150,520,390,760,'#3f8c8a'); g.rect(255,470,255,520,'#d9b45a'); g.circ(255,470,10,'#d9b45a')
    g.rect(470,420,520,980,'#d8c8a4'); g.poly([(460,420),(495,330),(530,420)],'#3f8c8a'); g.rect(494,280,496,330,'#d9b45a')
    g.poly([(200,980),(200,820),(260,760),(320,820),(320,980)],'#7a5a3a')
    return fin(g,glow=(300,820,420,'#ffcf80',.25))
def S_kitchen():  # T17 home interior: table, bread, teapot, window
    g=G(); g.grad(0,1010,'#c8aa7e','#a98a5e'); g.rect(0,1010,W,H,'#5a4128'); g.rect(0,1000,W,1012,'#3a2a1a')
    g.rect(450,300,660,560,'#bfe0f2'); g.line([(555,300),(555,560)],6,'#7a5a3a'); g.line([(450,430),(660,430)],6,'#7a5a3a')
    g.rect(40,300,300,340,'#7a5030'); g.rect(40,500,300,540,'#7a5030')
    for i in range(5): g.rect(60+i*46,250,90+i*46,300,['#b4573a','#d9a441','#3f8c8a','#b4573a','#d9a441'][i])
    g.rect(330,860,700,890,'#8a5a34'); g.rect(350,890,368,1010,'#5e3a22'); g.rect(662,890,680,1010,'#5e3a22')
    g.ell(380,825,480,865,'#e0b060'); g.ell(400,812,460,832,'#f0d090')   # bread
    g.rect(540,800,620,862,'#3f8c8a'); g.rect(555,780,605,800,'#3f8c8a'); g.rect(620,815,650,825,'#3f8c8a')  # teapot
    return fin(g,glow=(555,430,420,'#fff0c0',.3))
def S_rain():     # T18 rainy street, wet ground, lamp
    g=G(); g.multigrad([(0,'#46526a'),(.5,'#7a8698'),(1,'#7a8698')]); g.cloud(180,200,300,40,'#5a6478',210); g.cloud(540,300,260,36,'#5a6478',200)
    g.rect(-10,960,W+10,H,'#3f4652'); g.rect(-10,960,W+10,975,'#5a6070')
    house(g,420,720,560,960,'#8c8478','#4a3a3a',lit=True,roofh=100)
    g.rect(120,520,132,960,'#2a2a30'); g.circ(126,505,26,'#f0d890'); 
    r=random.Random(9)
    for i in range(160):
        x=r.randint(0,W); y=r.randint(0,1250); g.line([(x,y),(x-10,y+34)],2,'#cfe0f0',150)
    return fin(g,glow=(126,505,380,'#ffd890',.3),dark=0.95)
def S_snow():     # T19 snowy village
    g=G(); g.multigrad([(0,'#aebfd4'),(.45,'#dde6ee'),(1,'#eef2f6')]); g.cloud(200,230,260,30,'#ffffff',200)
    g.mount([(0,880),(140,800),(290,870),(470,790),(720,870),(720,950),(0,950)],'#cfd9e6',200)
    g.rect(-10,950,W+10,H,'#f4f7fa'); g.rect(-10,1060,W+10,1280,'#e0e8f0',120)
    house(g,420,720,570,950,'#d8c8a8','#e8eef4',lit=True,roofh=100); tree(g,80,950,280,crown='#9fb4a6',tr='#5b4332')
    r=random.Random(4)
    for i in range(90): g.circ(r.randint(0,W),r.randint(0,1250),r.randint(2,4),'#ffffff',230)
    return fin(g,glow=(560,720,380,'#ffe0a0',.2))
def S_mountain(): # T20 mountain path, climbing (sabr)
    g=G(); g.multigrad([(0,'#7a9cc8'),(.4,'#cfd9e4'),(.7,'#f0e2c8'),(1,'#f0e2c8')]); g.cloud(160,220,250,30,'#ffffff',200); g.cloud(560,380,230,28,'#ffffff',190)
    g.poly([(-10,950),(180,560),(300,720),(470,420),(740,900),(740,950)],'#8794ab'); g.poly([(470,420),(420,520),(470,500),(520,540),(560,500)],'#f4f6fa')
    g.poly([(180,560),(150,620),(190,610),(220,640)],'#f4f6fa')
    g.rect(-10,950,W+10,H,'#7e8a58'); g.poly([(-10,1280),(300,950),(420,950),(260,1280)],'#bba884',170)
    return fin(g,glow=(470,420,500,'#fff0c0',.2))
def S_hospital(): # T21 simple clinic corridor/room: bed, window, soft light
    g=G(); g.grad(0,1010,'#dfe6e4','#c3cfcc'); g.rect(0,1010,W,H,'#8a9a98'); g.rect(0,1000,W,1012,'#6e7e7c')
    g.rect(430,300,650,600,'#bfe0f2'); g.line([(540,300),(540,600)],6,'#8a9a98'); g.line([(430,450),(650,450)],6,'#8a9a98')
    g.rect(40,860,330,900,'#f4f6f6'); g.rect(40,900,330,930,'#7aa0b8'); g.rect(48,930,60,1010,'#6e7e7c'); g.rect(310,930,322,1010,'#6e7e7c'); g.rect(40,800,90,860,'#f4f6f6')
    return fin(g,glow=(540,450,420,'#ffffff',.3))
SCN7=dict(T12=S_school,T13=S_bazaar,T14=S_field,T15=S_river,T16=S_mahalla,T17=S_kitchen,T18=S_rain,T19=S_snow,T20=S_mountain,T21=S_hospital)
