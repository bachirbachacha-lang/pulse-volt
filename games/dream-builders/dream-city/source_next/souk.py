"""Amber Souq: the old market town. Narrow lanes under wooden beams and cloth, little shops with arches, a square with a fountain, a tea house, a carpet hall, a courtyard inn, a bath house, wind towers, palms.
One set for the streets, one for each group of buildings. World coordinates, floor height 4."""
from towns import *
from houses import coffeetray,floorsofa,shurfat
from grand import ropeline
from streets import cart
from vehicles import car
from kit import sty,tint,STY
from bayrides import start
from bits import ticket,getoff
import random
sty('spice_red','#a8341f','Sand'); sty('spice_yellow','#d99a25','Sand'); sty('spice_green','#7d8a3a','Sand'); sty('spice_brown','#6d4327','Sand'); sty('spice_orange','#c9651f','Sand'); sty('mudbrick','#c9a36f','Plaster'); sty('mudbrick2','#d7b583','Plaster'); sty('mudbrick3','#b98f5d','Plaster')
Y=4; PAD=(-460,200,770,1270,4); N=dict(nc=1,noq=1); TOWN='AmberSouq'
SP=('spice_red','spice_yellow','spice_green','spice_brown','spice_orange')
def arch(b,x0,x1,y0,y1,z0,z1,st,n=4,rim='sandstone'):
    """fills the two corners above a pointed arch: the opening goes from x0 to x1, it is straight up to y0 and y1 high in the middle"""
    w=(x1-x0)/2; u=w/n
    for i in range(n):
        t=(i+.5)/n; h=y0+(y1-y0)*math.sin(math.acos(1-t))**.9
        for s in(-1,1): a=x0+u*i if s<0 else x1-u*i-u; b.box(a,a+u,h,y1,z0,z1,st,'ArchWall')
    f=lambda t:(w*(1-t),y0+(y1-y0)*math.sin(math.acos(1-t))**.9); c=(x0+x1)/2; L=[f(i/6) for i in range(7)]
    for p,q in zip(L,L[1:]):
        for s in(-1,1): b.beam((c+s*p[0],p[1],z0-.06),(c+s*q[0],q[1],z0-.06),.32,.5,rim,'ArchRim',up=(0,0,1),**N)
def merlons(b,x0,x1,z,y,st='mudbrick2',step=2.6,ax='x'):
    n=max(1,round((x1-x0)/step)); u=(x1-x0)/n
    for i in range(n):
        a=x0+u*(i+.5)
        (b.box(a-u*.3,a+u*.3,y,y+1.,z-.3,z+.3,st,'Merlon',nc=1),b.box(a-u*.14,a+u*.14,y+1.,y+1.6,z-.28,z+.28,st,'Merlon',nc=1)) if ax=='x' else (b.box(z-.3,z+.3,y,y+1.,a-u*.3,a+u*.3,st,'Merlon',nc=1),b.box(z-.28,z+.28,y+1.,y+1.6,a-u*.14,a+u*.14,st,'Merlon',nc=1))
def lampion(b,x,y,z,c='neon_amber',s=1.,light=True):
    """a pierced brass lantern on a chain"""
    b.cyl(x,y+1.7*s,z,.06,2.4*s,'brass',name='LampChain',**N); b.cyl(x,y+.62*s,z,.5*s,.5*s,'brass',name='LampCap',**N); b.ball(x,y,z,1.25*s,c,name='LanternGlow',nc=1,tag='DreamNight',**(dict(light=[16,.7]) if light else {})); [b.cyl(x,y+h*s,z,1.32*s*math.sqrt(max(.1,1-(h/.62)**2)),.09*s,'brass',name='LampRing',**N) for h in(-.36,0,.36)]; b.cyl(x,y-.75*s,z,.2*s,.3*s,'brass',name='LampTip',**N)
def spices(b,x,z,n=4,w=2.2):
    for i in range(n): a=x-(n-1)*w/2+w*i; b.cyl(a,.95,z,w*.92,1.9,'sand',name='SpiceSack',nc=1,mat='Fabric'); b.cyl(a,1.9,z,w*.96,.3,'sand',name='SackRim',nc=1,mat='Fabric',hx='#cbb48a'); b.oval(a,1.95,z,w*.8,1.5,w*.8,SP[i%5],'Spice',noq=1)
def back(b,w,d,c,items,what,who,lines,shirt,counter='oakw'):
    """counter with a seller in front of the back wall"""
    b.box(-w/2+2.6,w/2-2.6,0,3.1,d-5.2,d-4,counter,'Counter'); b.box(-w/2+2.4,w/2-2.4,3.1,3.3,d-5.5,d-3.8,c,'CounterTop'); npc(b,0,d-2.4,'F',who[0],who[1],lines,shirt); b.box(-.7,.7,3.3,4.3,d-4.9,d-4.6,'dark','Menu',nc=1,use='order',ua=dict(Items=items,What=what))
def k_spice(b,w,d):
    spices(b,-w/2+5,2.4,3); spices(b,w/2-5,2.4,3); spices(b,-w/2+5,5.2,3); back(b,w,d,'brass','Dates|Mint tea|Olives','Spice shop',('Zaki','Spice seller'),['Smell this! Cinnamon, and a secret.','Red is hot. Orange is hotter.'],'#a8341f'); [b.box(-w/2+1,w/2-1,5.4+2.2*i,5.55+2.2*i,d-1.6,d-.5,'oakw','Shelf',nc=1) for i in range(2)]; [b.cyl(-w/2+1.8+1.45*i,6.2+2.2*(i%2),d-1.05,.95,1.3,SP[i%5],name='SpiceJar',**N) for i in range(int((w-3)/1.45))]
def k_gold(b,w,d):
    for s in(-1,1): b.box(s*(w/2-3.6)-2,s*(w/2-3.6)+2,0,3,2,4.6,'walnut','GoldCase'); b.box(s*(w/2-3.6)-1.95,s*(w/2-3.6)+1.95,3,4.3,2.05,4.55,'glass','GoldGlass',nc=1); [b.cyl(s*(w/2-3.6)-1.4+.7*i,3.25,3.3,.42,.12,'gold',name='Ring',**N) for i in range(5)]
    back(b,w,d,'marble','Arabic coffee|Dates','Gold shop',('Warda','Goldsmith'),['All that glitters here IS gold.','Coffee while you look?'],'#c9a35a','walnut'); b.box(-w/2+1,w/2-1,4.2,10,d-.7,d-.5,'navyp','GoldWall',nc=1); [b.cyl(-w/2+2.4+1.9*i,8.6-.5*(i%2),d-.85,1.5,.1,'gold','z','Necklace',**N) for i in range(int((w-3.6)/1.9))]; [b.cyl(-w/2+2.4+1.9*i,8.6-.5*(i%2),d-.9,1.15,.1,'navyp','z','NecklaceHole',**N) for i in range(int((w-3.6)/1.9))]
def k_carpet(b,w,d):
    C=(('carpet_red','mustard'),('carpet_teal','cream'),('navy','mustard'),('clay','cream'),('carpet_green','mustard'))
    for i in range(3): c=C[i]; b.box(-w/2+1.2+i*(w-2)/3,-w/2+.8+(i+1)*(w-2)/3,2.2,10,d-.75,d-.55,c[0],'HungCarpet',nc=1); b.box(-w/2+1.7+i*(w-2)/3,-w/2+.3+(i+1)*(w-2)/3,2.7,9.5,d-.8,d-.7,c[1],'CarpetBand',**N); b.box(-w/2+2.1+i*(w-2)/3,-w/2-.1+(i+1)*(w-2)/3,3.1,9.1,d-.85,d-.75,c[0],'CarpetHeart',**N)
    for i in range(5): b.cyl(-w/2+1.4,.55+1.05*(i%3),4+1.1*(i//3)+.5*(i%3),1.05,5.6,C[i][0],'x' if False else 'z','CarpetRoll',nc=1,mat='Fabric')
    b.box(-3,w/2-2,.0,.1,2,d-5,C[1][0],'Carpet',nc=1); b.box(-2.4,w/2-2.6,.05,.14,2.6,d-5.6,C[1][1],'CarpetBand',**N); b.box(-2,w/2-3,.08,.17,3,d-6,C[1][0],'CarpetHeart',**N); P(b,w/2-.6,7,'L',floorsofa,8,'carpet_red','mustard'); npc(b,1,d-3,'F','Sharif','Carpet seller',['This one? It flew once. Only once.','Sit down, have tea, then we talk.'],'#b03a3a')
def k_lamp(b,w,d):
    for i in range(9): lampion(b,-w/2+2.2+(w-4.4)*(i%3)/2,8.2-1.1*(i//3)+.5*(i%2),3.2+3.4*(i//3),('neon_amber','neon_teal','neon_pink','neon','neon_red')[i%5],.8+.2*(i%3),light=i%4==0)
    back(b,w,d,'brass','Mint tea','Lantern shop',('Nour','Lantern maker'),['Every hole is made by hand. Count them if you like.','Come back at night!'],'#d99a25')
def k_pot(b,w,d):
    r=random.Random(3)
    for i in range(11): x=-w/2+2+(w-4)*(i%6)/5; z=2.4 if i<6 else 5; h=r.uniform(1.4,2.8); c=('clay','ctile_blue','mudbrick3','teal','sandstone')[i%5]; b.oval(x,h*.5,z,h*.8,h,h*.8,c,'Pot'); b.cyl(x,h*1.02,z,h*.38,.35,c,name='PotNeck',**N)
    P(b,w/2-4,d-6,'F',easel,1); back(b,w,d,'ctile_blue','Water','Pottery',('Basma','Potter'),['Please do not juggle the pots.','You broke it? You painted it? You own it!'],'#59c3cf')
def k_sweet(b,w,d):
    for s in(-1,1):
        b.box(s*(w/2-3.8)-2.4,s*(w/2-3.8)+2.4,0,2.8,1.8,4.4,'oakw','SweetTable')
        for i in range(3): b.cyl(s*(w/2-3.8)-1.5+1.5*i,2.9,3.1,1.35,.14,'brass',name='Tray',**N); [b.box(s*(w/2-3.8)-1.8+1.5*i+.3*j,s*(w/2-3.8)-1.58+1.5*i+.3*j,2.96,3.25,2.8+.3*k,3.02+.3*k,('mustard','bread','lime')[i],'Baklava',**N) for j in range(3) for k in range(2)]
    back(b,w,d,'ctile','Baklava|Dates|Cookie','Sweets',('Umm Dalal','Sweet maker'),['One tray for you, one for your mother.','Honey fixes everything.'],'#c86a7a')
def k_cloth(b,w,d):
    for i in range(8): b.cyl(-w/2+1.6,1+1.*(i%4),3+1.3*(i//4)+.3*(i%4),.95,5.4,('purple','teal','mustard','clay','navy','coral','lime','pink')[i],'z','ClothRoll',nc=1,mat='Fabric')
    [b.box(-w/2+3.6+2.1*i,-w/2+5.3+2.1*i,3.4,10.4,d-.8,d-.6,('coral','teal','mustard','purple','navy')[i%5],'HungCloth',nc=1,mat='Fabric') for i in range(int((w-5)/2.1))]; P(b,w/2-.5,6,'L',wardrobe,6,'oakw','oakw'); P(b,2,5,'F',mannequin,'mustard','dark'); npc(b,-1,d-3,'F','Idris','Tailor',['Arms up! I need to measure you.','Purple. Trust me. Purple.'],'#8465b5')
def k_bread(b,w,d):
    b.cyl(w/2-4.6,2,d-5,6.6,4,'mudbrick3',name='ClayOven'); b.cyl(w/2-4.6,4.05,d-5,3,.2,'dark',name='OvenHole',**N); b.cyl(w/2-4.6,3.9,d-5,2.6,.4,'neon_amber',name='Flame',**N); [b.cyl(-w/2+3+1.5*(i%5),3.15+.12*(i//5),3,1.3,.12,'bread',name='FlatBread',**N) for i in range(10)]; b.box(-w/2+1.8,-w/2+10.4,0,3.05,2,4,'oakw','BreadTable'); b.box(-.7,.7,3.1,4.1,2.3,2.6,'dark','Menu',nc=1,use='order',ua=dict(Items='Flat bread|Falafel wrap|Lemonade',What='Bakery')); npc(b,-3,6.4,'F','Baba Joud','Baker',['Hot bread! Hot bread!','The oven is older than my grandfather.'],'#d99a25')
def k_scent(b,w,d):
    back(b,w,d,'marble','Mint tea|Fruit cup','Perfume shop',('Rayan','Perfume maker'),['Rose, amber, or library?','One drop. ONE drop. Oh no.'],'#8465b5','walnut'); r=random.Random(4)
    for i in range(3): b.box(-w/2+1,w/2-1,4.8+1.9*i,4.95+1.9*i,d-1.5,d-.5,'walnut','Shelf',nc=1); [b.cyl(-w/2+1.7+1.25*j,5.4+1.9*i,d-1,.55,r.uniform(.7,1.1),('petal_pink','aqua','mustard','purple','lime')[(i+j)%5],name='Bottle',mat='Glass',tr=.25,**N) for j in range(int((w-3)/1.25))]
def k_music(b,w,d):
    P(b,-w/2+5.4,5.6,'R',drums); P(b,w/2-3,6,'L',xylophone); npc(b,0,d-3,'F','Samir','Drum maker',['Boom, tak, boom, tak!','Every drum here has a name.'],'#2d6aa8'); [b.cyl(-w/2+3+3.*i,8.4,d-.8,2.2,.5,('clay','mustard','teal')[i%3],'z','HandDrum',**N) for i in range(int((w-3)/3))]
KIND=dict(spice=k_spice,gold=k_gold,carpet=k_carpet,lamp=k_lamp,pot=k_pot,sweet=k_sweet,cloth=k_cloth,bread=k_bread,scent=k_scent,music=k_music)
def shops(b,L,w=19.,d=19.,up=True,seed=1,shade=True):
    """a row of little shops with arches. L: (kind, name, colour). origin: the middle of the front line, front to -Z"""
    n=len(L); W=n*w; r=random.Random(seed); H=12.6
    for i,(k,name,c) in enumerate(L):
        x=-W/2+w*(i+.5); st=('mudbrick','mudbrick2','plaster_sand','mudbrick3')[(i+seed)%4]; h2=(11,7,9,12)[(i*3+seed)%4] if up else 0
        with b.group('SoukShop'),b.at(x,0,0):
            b.room(name.title(),-w/2,w/2,0,d,('terrazzo','ctile','tile','sandstone')[i%4]); b.box(-w/2,w/2,H-.7,H,0,d,'charwood','ShopRoof'); [b.box(-w/2+w*(j+.5)/5-.22,-w/2+w*(j+.5)/5+.22,H-1.3,H-.7,.5,d-.5,'charwood','RoofBeam',**N) for j in range(5)]
            b.box(-w/2,-w/2+.8,0,H-.7,.0,d,st,'OuterWall'); b.box(-w/2+.8,w/2,0,H-.7,d-.8,d,st,'OuterWall')
            if i==n-1: b.box(w/2-.8,w/2,0,H-.7,.0,d-.8,st,'OuterWall')
            a=w/2-2.4; [b.box(*sorted((s*a,s*w/2)),0,H,-.5,.6,st,'ShopPier') for s in(-1,1)]; b.box(-a,a,10.6,H,-.5,.6,st,'ShopLintel'); arch(b,-a,a,6.6,10.6,-.5,.6,st); [b.box(*sorted((s*a,s*w/2)),0,2.4,-.6,-.5,'ctile_blue','TileFoot',nc=1) for s in(-1,1)]
            b.sign(0,11.65,-.56,w-6,1.5,name,st='charwood',color='#ffd79a',d=.1); lampion(b,-a+1.2,7.6,-1.4,'neon_amber',.8,light=i%2==0)
            KIND[k](b,w-1.6,d)
            # upstairs: a wall with wooden bay windows
            if h2:
                b.box(-w/2,w/2,H,H+h2,.2,1.2,st,'UpperWall'); b.box(-w/2,w/2,H,H+h2,d-1,d,st,'UpperWall'); [b.box(*sorted((s*w/2,s*(w/2-1))),H,H+h2,1.2,d-1,st,'UpperWall') for s in(-1,1)]; b.box(-w/2+1,w/2-1,H+h2-1.9,H+h2-1.2,1.2,d-1,'mudbrick3','RoofDeck'); merlons(b,-w/2,w/2,.6,H+h2,st)
                if i%2==0:                                               # mashrabiya: a bay of wooden lattice
                    b.box(-3.6,3.6,H+1.4,H+1.8,-1.9,.2,'charwood','BayFloor'); b.box(-3.4,3.4,H+1.8,H+6.4,-1.7,.2,'charwood','BayBox',hx='#4a3324'); [b.box(-3.3+.6*j,-3.05+.6*j,H+2,H+6.2,-1.82,-1.7,'oakw','Lattice',**N) for j in range(12)]; [b.box(-3.4,3.4,H+2.2+1.*j,H+2.4+1.*j,-1.86,-1.7,'oakw','Lattice',**N) for j in range(4)]; b.box(-3.8,3.8,H+6.4,H+6.8,-2.1,.2,'charwood','BayRoof'); b.box(-2.8,2.8,H+2.4,H+5.8,-1.69,-1.6,'neon','BayGlow',tag='DreamNight',hx='#ffcf8a',**N)
                else:
                    for q in(-4,4): b.box(q-1.3,q+1.3,H+2,H+6,.02,.2,'charwood','Shutter',nc=1); b.box(q-1.,q+1.,H+2.3,H+5.7,-.04,.04,'glass_dark' if 'glass_dark' in STY else 'black','ShutterGlass',nc=1); b.box(q-1.6,q+1.6,H+1.7,H+2,-.2,.2,'sandstone','Sill',nc=1)
            if shade and i%2==1: [b.slope(-w/2+1.5+4*j,-w/2+5.4+4*j,.1,10.4,-6,8.4,.1,(c,'cream')[j%2],'ClothShade',nc=1,mat='Fabric') for j in range(4)]; [b.rod((x_,8.4,-6),(x_,0,-6),.22,'charwood','ShadePost') for x_ in(-w/2+1.6,w/2-1.6)]
def lane(b,ax,c,a0,a1,w=20,y=15,step=9,seed=1):
    """beams and cloth over a lane, with lanterns"""
    r=random.Random(seed); n=int((a1-a0)/step)
    with b.group('LaneRoof'),(b.at(0,0,c) if ax=='x' else b.at(c,0,0,turn=-90)):
        for i in range(n):
            a=a0+step*(i+.5) if ax=='x' else a0+step*(i+.5)
            b.box(a-.3,a+.3,y,y+.8,-w/2-.6,w/2+.6,'charwood','LaneBeam',nc=1)
            if i<n-1 and i%4!=3: sag=r.uniform(.6,1.2); C=('cream','clay','mustard','sand','teal')[r.randrange(5)]; b.quad((a+.3,y+.4,-w/2),(a+step/2,y+.4-sag,-w/2),(a+step/2,y+.4-sag,w/2),(a+.3,y+.4,w/2),C,.08,'LaneCloth',mat='Fabric',**N); b.quad((a+step/2,y+.4-sag,-w/2),(a+step-.3,y+.4,-w/2),(a+step-.3,y+.4,w/2),(a+step/2,y+.4-sag,w/2),C,.08,'LaneCloth',mat='Fabric',**N)
            if i%2==0: lampion(b,a,y-3.2,0,('neon_amber','neon','neon_teal')[i//2%3],1.3,light=True)
def windtower(b,h=44,w=12):
    """a barjeel: the tower that catches the wind and cools the house"""
    b.box(-w/2,w/2,0,h-13,-w/2,w/2,'mudbrick2','TowerWall'); [b.box(sx*(w/2-1)-1,sx*(w/2-1)+1,h-13,h,sz*(w/2-1)-1,sz*(w/2-1)+1,'mudbrick2','TowerPost') for sx in(-1,1) for sz in(-1,1)]; b.box(-w/2,w/2,h,h+1.2,-w/2,w/2,'mudbrick2','TowerTop'); merlons(b,-w/2,w/2,-w/2+.3,h+1.2); merlons(b,-w/2,w/2,w/2-.3,h+1.2)
    for t in range(4):
        with b.at(turn=90*t): [b.box(x-.35,x+.35,h-13,h,-w/2+.1,-w/2+.9,'mudbrick2','TowerRib',nc=1) for x in(-2,0,2)]; b.box(-w/2,w/2,h-13.6,h-12.8,-w/2-.4,-w/2+.2,'sandstone','TowerBand',nc=1); [b.rod((x,h-15,-w/2-1.4),(x,h-15,-w/2+.4),.4,'charwood','TowerPole',**N) for x in(-4,0,4)]
    b.box(-w/2+1.2,w/2-1.2,h-13,h-.2,-.3,.3,'mudbrick3','WindWall',nc=1); b.box(-.3,.3,h-13,h-.2,-w/2+1.2,w/2-1.2,'mudbrick3','WindWall',nc=1)
def oldhouse(b,w=40,d=36,seed=1,tower=False,name='Old house',up=0,door='charwood',light=False):
    """a house around one room, thick walls, a roof to sit on, stairs outside"""
    r=random.Random(seed); st=('mudbrick','mudbrick2','plaster_sand','mudbrick3')[seed%4]; H=13
    with b.group('OldHouse'):
        b.shell(-w/2,w/2,0,d,[(-w/4,5,9,'door',dict(st=door)),(w/5,4,9,'win',dict(sill=3.4,div=2))],[(0,4,9,'win',dict(sill=3.4,div=2))],[(d*.4,4,9,'win',dict(sill=3.4,div=2))],[(d*.6,4,9,'win',dict(sill=3.4,div=2))],sto=st,sti='plaster_sand',fr='charwood'); b.room(name,-w/2+.4,w/2-.4,.4,d-.4,'ctile'); flatroof(b,-w/2-.4,w/2+.4,-.4,d+.4,H+1+up,st,'mudbrick3',2.2,'sandstone'); [b.box(-w/2+.4,w/2-.4,H-1,H-.2,z-.3,z+.3,'charwood','RoofBeam',nc=1) for z in range(5,int(d)-2,6)]; merlons(b,-w/2-.4,w/2+.4,0,H+3.5+up,st); upstairs(b,w,d,H,up,st,seed) if up else None
        P(b,w/2-.6,d*.35,'L',floorsofa,12,('carpet_red','carpet_teal','navy')[seed%3],'mustard'); P(b,4,d-.6,'F',floorsofa,16,('carpet_red','carpet_teal','navy')[seed%3],'mustard'); P(b,5,d*.5,'F',rug,14,10,('carpet_red','navy','clay')[seed%3],'mustard'); P(b,5,d*.5,'F',coffeetray); lampion(b,5,9,d*.5,'neon_amber',1.4); P(b,-w/2+.5,d-8,'R',kitchen,11,'oakw','marble','charwood') if not light else P(b,-w/2+4.6,d-6,'F',(loom,pottery,studydesk)[seed%3]); P(b,-w/2+3.4,4,'F',plant,5); b.downlight(-w/4,d*.6)
        with b.at(-w/2-.9,0,d-2,'L'): pass
        if tower:
            with b.at(w/2-7,0,d-7): windtower(b,38,11)
def upstairs(b,w,d,H,up,st,seed):
    """the closed floor above: walls, wooden bay windows with light in the evening, a line with washing"""
    y=H+1; b.box(-w/2-.4,w/2+.4,y-1,y+up-1,-.4,.7,st,'UpperWall'); b.box(-w/2-.4,w/2+.4,y-1,y+up-1,d-.7,d+.4,st,'UpperWall'); [b.box(*sorted((s*(w/2+.4),s*(w/2-.7))),y-1,y+up-1,.7,d-.7,st,'UpperWall') for s in(-1,1)]; b.box(-w/2-.7,w/2+.7,y-1.2,y-.6,-.7,.2,'sandstone','WallBand',nc=1)
    for i,x in enumerate((-w/4,w/5)):
        if (i+seed)%2: b.box(x-3.4,x+3.4,y+.8,y+6.4,-1.9,-.4,'charwood','BayBox',nc=1,hx='#4a3324'); [b.box(x-3.3+.75*j,x-3.0+.75*j,y+1,y+6.2,-2.02,-1.9,'oakw','Lattice',**N) for j in range(9)]; [b.box(x-3.4,x+3.4,y+1.4+1.2*j,y+1.6+1.2*j,-2.06,-1.9,'oakw','Lattice',**N) for j in range(4)]; b.box(x-3.8,x+3.8,y+6.4,y+6.8,-2.3,-.4,'charwood','BayRoof',nc=1); b.box(x-2.8,x+2.8,y+1.4,y+5.8,-1.94,-1.88,'neon','BayGlow',tag='DreamNight',hx='#ffcf8a',**N)
        else: b.box(x-1.5,x+1.5,y+1,y+5.6,-.55,-.3,'charwood','Shutter',nc=1); b.box(x-1.9,x+1.9,y+.6,y+1,-1,-.3,'sandstone','Sill',nc=1); b.oval(x,y+1.5,-.8,3,1.2,1,'petal_pink','SillFlowers',hx=('#d9534a','#c25aa0','#f0c24a')[seed%3],noq=1)
    z=d*.55; [b.box(q*(w/2-3)-.15,q*(w/2-3)+.15,y+up,y+up+5,z-.15,z+.15,'charwood','LinePost',nc=1) for q in(-1,1)]; b.rod((-w/2+3,y+up+4.8,z),(w/2-3,y+up+4.8,z),.08,'cream','WashLine',**N)
    for i in range(6): x=-w/2+6+(w-12)*i/5; b.box(x-1.1,x+1.1,y+up+4.8-(2.2,1.6,2.6)[i%3],y+up+4.8,z-.05,z+.05,('cream','carpet_teal','mustard','carpet_red','petal_white','navy')[(i+seed)%6],'Washing',mat='Fabric',**N)
def loom(b):
    """a weaving frame with half a carpet on it and balls of wool"""
    with b.group('Loom'): [b.box(s*3-.2,s*3+.2,0,7,-.2,.2,'oakw','LoomPost') for s in(-1,1)]; [b.box(-3.2,3.2,y,y+.4,-.25,.25,'oakw','LoomBar',nc=1) for y in(.8,6.6)]; b.box(-2.6,2.6,1.2,6.6,-.05,.05,'cream','LoomThreads',tr=.35,mat='Fabric',**N); [b.box(-2.6,2.6,1.2+.55*i,1.75+.55*i,-.1,.1,c,'LoomCloth',mat='Fabric',**N) for i,c in enumerate(('carpet_red','mustard','carpet_red','navy','carpet_red'))]; b.box(-1.6,1.6,0,1.2,-3.4,-2.2,'oakw','LoomBench'); b.seat(-1.2,1.2,1.2,1.35,-3.3,-2.3,'carpet_red'); [b.ball(2.2+.7*(i%2),.5,-2.6+.7*(i//2),.95,c,name='Wool',nc=1) for i,c in enumerate(('red','teal','mustard','navy'))]
def pottery(b):
    """a potter's wheel and a shelf with bowls"""
    with b.group('Pottery'): b.cyl(0,1.2,-2,2.6,2.4,'oakw',name='WheelTable'); b.cyl(0,2.6,-2,1.8,.3,'stone_dark',name='PotterWheel'); b.oval(0,3.4,-2,1.5,1.5,1.5,'clay','WetPot'); b.box(-4,4,0,.3,-.6,.6,'oakw','Shelf'); [b.box(-4,4,y,y+.25,-.6,.6,'oakw','Shelf') for y in(3,5.6)]; [b.box(s*4-.15,s*4+.15,0,7.4,-.6,.6,'oakw','ShelfSide') for s in(-1,1)]; [b.oval(-3+1.5*i,y+.85,0,1.2,(1.1,1.5)[i%2],1.2,('clay','ctile_blue','mustard','cream','teal')[(i+k)%5],'Pot') for k,y in enumerate((3.2,5.8)) for i in range(5)]
def studydesk(b):
    """a low desk with an open book, more books behind"""
    with b.group('StudyDesk'): b.box(-3,3,1.6,1.9,-2.6,-.8,'oakw','Table'); [b.box(x-.2,x+.2,0,1.6,z-.2,z+.2,'oakw','Leg') for x in(-2.7,2.7) for z in(-2.4,-1)]; b.box(-.9,.9,1.9,2.05,-2.2,-1.2,'cream','Book',nc=1,use='read'); b.box(-1.3,1.3,.0,.5,-4.4,-3.2,'carpet_red','Cushion',mat='Fabric'); b.seat(-1.1,1.1,.5,.6,-4.3,-3.3,'carpet_red'); [b.box(-2.6+.5*i,-2.2+.5*i,1.9,3.0+.2*(i%3),-.95,-.82,('red','teal','navy','mustard','green')[i%5],'Books',**N) for i in range(4)]
def baths(b):
    """the Amber Baths: a domed hall with a warm pool to swim in, a hot stone, washing bowls"""
    b.start=(0,-8); w,d=52,56; S_=dict(sto='mudbrick2',sti='ctile_blue',fr='charwood'); sx0,sx1,sz0,sz1=-12,12,16,40
    with b.group('AmberBaths'):
        b.shell(-w/2,w/2,0,d,[(0,8,10,'arch'),(-17,4,9,'win',dict(sill=5)),(17,4,9,'win',dict(sill=5))],(),[(28,5,9.6,'win',dict(sill=5))],[(28,5,9.6,'win',dict(sill=5))],**S_); b.room('Bath hall',-w/2+.4,w/2-.4,.4,d-.4,'ctile',holes=[(sx0,sx1,sz0,sz1)]); arch(b,-4,4,7,10,-.5,.5,'mudbrick2'); b.sign(0,12,-.6,20,1.7,'AMBER BATHS',st='charwood',color='#ffd79a',d=.12)
        b.water(sx0,sx1,-4,0,sz0,sz1); [b.box(*q,'ctile_blue','PoolSide') for q in((sx0-1,sx0,-4.2,.25,sz0-1,sz1+1),(sx1,sx1+1,-4.2,.25,sz0-1,sz1+1),(sx0,sx1,-4.2,.25,sz0-1,sz0),(sx0,sx1,-4.2,.25,sz1,sz1+1))]; b.box(sx0-1,sx1+1,-4.4,-4.2,sz0-1,sz1+1,'ctile_blue','PoolFloor'); [b.box(-4,4,-4.2,-1.2-1*i,sz0+1.6*i,sz0+1.6*(i+1),'ctile_blue','PoolStep') for i in range(3)]
        flatroof(b,-w/2-.4,w/2+.4,-.4,d+.4,14,'mudbrick2','mudbrick3',2.2,'sandstone',holes=[(-13,13,15,41)]); merlons(b,-w/2-.4,w/2+.4,0,16.5,'mudbrick2')
        for k in range(5):                                                        # a stepped dome with round holes of light
            a0,a1=math.radians(18*k),math.radians(18*(k+1)); r0,r1=18.4*math.cos(a0),18.4*math.cos(a1); y0,y1=14+15*math.sin(a0),14+15*math.sin(a1); m=12
            for i in range(m):
                t=2*math.pi*(i+.5)/m; b.quad(*[(rr*math.cos(t+s*math.pi/m),yy,28+rr*math.sin(t+s*math.pi/m)) for rr,yy,s in((r0,y0,-1),(r0,y0,1),(r1,y1,1),(r1,y1,-1))],'ctile_blue' if k%2 else 'mudbrick2',.7,'Dome') if k<4 else b.tri((r0*math.cos(t-math.pi/m),y0,28+r0*math.sin(t-math.pi/m)),(r0*math.cos(t+math.pi/m),y0,28+r0*math.sin(t+math.pi/m)),(0,29.4,28),'ctile_blue',.7,'Dome')
        [b.cyl(x,6.9,z,1.7,13.8,'sandstone',name='Column') for x in(-14.6,14.6) for z in(13.4,28,42.6)]; [lampion(b,x,9,z,c,1.3) for x,z,c in((-14.6,20.6,'neon_amber'),(14.6,20.6,'neon_amber'),(-14.6,35.4,'neon_amber'),(14.6,35.4,'neon_amber'))]; b.rod((0,28.8,28),(0,17,28),.12,'brass','LampChain',**N); lampion(b,0,16,28,'neon_amber',2.6)
        b.cyl(0,.9,48.6,8,1.8,'marble',name='HotStone'); [b.seat(3*math.cos(a)-1,3*math.cos(a)+1,1.8,1.95,48.6+2.4*math.sin(a)-1,48.6+2.4*math.sin(a)+1,'marble') for a in(0,1.57,3.14,4.71)]
        for s in(-1,1):
            for z in(20,28,36): b.cyl(s*(w/2-2),1.3,z,2.6,2.6,'marble',name='WashBowl'); b.cyl(s*(w/2-2),2.55,z,2.1,.12,'water',name='BowlWater',**N); b.rod((s*(w/2-.4),4.4,z),(s*(w/2-1.8),4.1,z),.24,'brass','Spout',nc=1); b.box(*sorted((s*(w/2-6),s*(w/2-4.6))),0,1.3,z-1.4,z+1.4,'oakw','WashStool')
            b.box(*sorted((s*(w/2-4.6),s*(w/2-.4))),0,1.6,4,12,'oakw','TowelBench'); [b.box(*sorted((s*(w/2-3.6),s*(w/2-1.4))),1.6+.45*k,2+.45*k,q-.9,q+.9,('cream','carpet_teal','mustard')[k%3],'Towel',nc=1,mat='Fabric') for q in(5.6,8,10.4) for k in range(3)]
        npc(b,-8,8,'F','Aunt Salma','Bath keeper',['Shoes off, worries off.','The pool is as warm as soup.'],'#59a3a8'); b.downlight(-20,10); b.downlight(20,10); b.downlight(-20,46); b.downlight(20,46)
def square_(b):
    """the fountain square: a tiled star basin, palms, tea carpets, a story teller"""
    b.cyl(0,.45,0,34,.9,'sandstone',name='FountainStep'); b.cyl(0,1.2,0,28,1.4,'ctile_blue',name='FountainWall'); b.cyl(0,1.95,0,28.6,.24,'sandstone',name='FountainRim'); b.cyl(0,1.85,0,26,.3,'water',name='FountainWater',nc=1,use='fountain'); b.cyl(0,3,0,5,3.4,'sandstone',name='FountainPost'); b.cyl(0,4.9,0,11,.7,'ctile_blue',name='FountainBowl'); b.cyl(0,5.3,0,10,.2,'water',name='FountainRing',**N); b.cyl(0,6.6,0,1.6,2.6,'sandstone',name='FountainPost',nc=1); b.oval(0,8.2,0,2,2,2,'brass','FountainTip')
    [b.rod((5*math.cos(a),5.2,5*math.sin(a)),(10*math.cos(a),2,10*math.sin(a)),.3,'water_clear','Jet',**N) for a in[i*math.pi/4 for i in range(8)]]; [b.add([15.6*math.cos(a),1.0,15.6*math.sin(a)],[3.4,1.1,3.4],'ctile_blue',R=turn3(0,45-math.degrees(a),0),name='StarTile',nc=1) for a in[i*math.pi/4 for i in range(8)]]
# ---------------------------------------------------------------- the big houses
def teahouse(b):
    b.start=(0,-8); w,d=64,44
    with b.group('TeaHouse'):
        b.shell(-w/2,w/2,0,d,[(-20,9,9.6,'arch'),(-8,9,9.6,'arch'),(8,9,9.6,'arch'),(20,9,9.6,'arch')],[(-16,6,9,'win',dict(sill=3,div=2)),(16,6,9,'win',dict(sill=3,div=2))],[(14,6,9,'win',dict(sill=3,div=2)),(30,6,9,'win',dict(sill=3,div=2))],[(14,6,9,'win',dict(sill=3,div=2)),(30,6,9,'win',dict(sill=3,div=2))],sto='mudbrick2',sti='plaster_sand',fr='charwood'); b.room('Tea house',-w/2+.4,w/2-.4,.4,d-.4,'ctile_check')
        for x in(-20,-8,8,20): arch(b,x-4.5,x+4.5,6.4,9.6,-.5,-.38,'mudbrick2')
        flatroof(b,-w/2-.4,w/2+.4,-.4,d+.4,14,'mudbrick2','mudbrick3',2.4,'sandstone',gaps=((w/2-1,w/2+1.2,27.8,31.8),)); merlons(b,-w/2,w/2,-.1,16.7); [b.box(-w/2+.4,w/2-.4,12,12.8,z-.3,z+.3,'charwood','RoofBeam',nc=1) for z in range(6,42,7)]; b.sign(0,12.2,-.6,24,1.8,'THE GOLDEN TEAPOT',st='charwood',color='#ffd79a',d=.12)
        P(b,0,d-.6,'F',cafecounter,20,'Mint tea|Arabic coffee|Lemonade','Baklava|Dates|Flat bread','teal','oakw','TEA HOUSE',None,('Abu Layth','Tea master',['Seven leaves of mint. Not six. Not eight.','Stories are free with every tea.'],'#2f7f80'))
        for s,c in((-1,'carpet_red'),(1,'carpet_teal')): P(b,s*(w/2-.6),14,'R' if s<0 else 'L',floorsofa,16,c,'mustard'); P(b,s*(w/2-6.4),14,'F',coffeetray); P(b,s*(w/2-6),14,'R',rug,14,8,c,'mustard'); P(b,s*(w/2-.6),32,'R' if s<0 else 'L',floorsofa,12,c,'mustard'); P(b,s*(w/2-6.4),32,'F',coffeetray)
        for x,z in((-8,12),(8,12),(-8,24),(8,24)): P(b,x,z,'F',ctable,4,'mustard','walnut',3.2,'brass',1)
        for i,(x,z) in enumerate(((-18,12),(0,18),(18,12),(-18,30),(18,30),(0,7))): lampion(b,x,9.2,z,('neon_amber','neon','neon_teal')[i%3],1.6)
        [b.downlight(x,z,r=30) for x in(-22,0,22) for z in(9.5,23.5,37.5)]; npc(b,14,30,'F','Grandpa Faris','Story teller',['Once upon a time there was a camel who was afraid of sand.','Where was I? Ah yes. The pirate.'],'#d9cdb6'); P(b,w/2-9,38,'F',hourglass)
        with b.at(0,14,0):                                                 # the roof: cushions under a cloth
            P(b,-18,30,'F',floorsofa,14,'carpet_red','mustard',y=0); [b.rod((x,0,z),(x,9,z),.3,'charwood','ShadePost') for x in(-27,-9) for z in(14,32)]; b.slope(-28,-8,13,9,33,9.4,.1,'cream','ClothShade',nc=1,mat='Fabric'); P(b,-18,23,'F',coffeetray); [lampion(b,x,6.6,z,'neon_amber',1.,light=x<-20) for x in(-26,-10) for z in(15,31)]
        with b.at(w/2+.6,0,8,'F'): stairsup(b,14)
def hourglass(b): b.cyl(0,.2,0,3,.4,'walnut',name='Foot'); b.cyl(0,6.2,0,3,.4,'walnut',name='Foot',nc=1); [b.rod((1.2*math.cos(a),.3,1.2*math.sin(a)),(1.2*math.cos(a),6.1,1.2*math.sin(a)),.18,'brass','Post',**N) for a in(0,2.1,4.2)]; b.oval(0,1.9,0,2.2,3,2.2,'glass','SandGlass'); b.oval(0,4.7,0,2.2,3,2.2,'glass','SandGlass'); b.oval(0,1.3,0,1.6,1.4,1.6,'spice_yellow','SandHeap')
def stairsup(b,h,w=4.6,st='mudbrick3'):
    """stairs outside along a wall, up to the roof"""
    n=h; [b.box(0,w,max(0,i-.0),i+1,1.4*i,1.4*(i+1),st,'Step') for i in range(n)]
    for i in range(n//2): b.box(w,w+.5,0,2*i+5,2.8*i,2.8*(i+1),st,'StairWall')
    e=1.4*n; b.box(-.2,w,0,h,e,e+4.4,st,'StairLanding'); b.box(w,w+.5,0,h+3.2,e,e+4.9,st,'StairWall'); b.box(-.2,w,0,h+3.2,e+4.4,e+4.9,st,'StairWall')
def carpethall(b):
    b.start=(0,-8); w,d=52,48
    with b.group('CarpetHall'):
        b.shell(-w/2,w/2,0,d,[(0,12,10,'arch'),(-17,8,9,'win',dict(sill=2,div=3)),(17,8,9,'win',dict(sill=2,div=3))],(),[(24,8,9,'win',dict(sill=3,div=2))],[(24,8,9,'win',dict(sill=3,div=2))],sto='plaster_sand',sti='wall_warm',fr='charwood'); arch(b,-6,6,6.4,10,-.5,-.38,'plaster_sand'); b.room('Carpet hall',-w/2+.4,w/2-.4,.4,d-.4,'oak'); flatroof(b,-w/2-.4,w/2+.4,-.4,d+.4,14,'plaster_sand','mudbrick3',2.4,'sandstone'); merlons(b,-w/2,w/2,-.1,16.7,'plaster_sand'); b.sign(0,12.2,-.6,22,1.8,'THE FLYING CARPET',st='charwood',color='#ffd79a',d=.12)
        C=(('carpet_red','mustard'),('carpet_teal','cream'),('navy','mustard'),('clay','cream'),('carpet_green','mustard'),('purple','mustard'))
        for i in range(6): x=-w/2+5.2+8.3*i; c=C[i]; b.box(x-3.4,x+3.4,1.4,11,d-.75,d-.55,c[0],'HungCarpet',nc=1,mat='Fabric'); b.box(x-2.9,x+2.9,1.9,10.5,d-.82,d-.72,c[1],'CarpetBand',**N,mat='Fabric'); b.box(x-2.4,x+2.4,2.4,10,d-.89,d-.79,c[0],'CarpetHeart',**N,mat='Fabric'); b.add([x,6.2,d-.92],[2.6,2.6,.1],c[1],R=turn3(0,0,45),name='CarpetStar',mat='Fabric',**N); b.add([x,6.2,d-.96],[1.4,1.4,.1],c[0],R=turn3(0,0,45),name='CarpetStar',mat='Fabric',**N)
        for i in range(3): x=-15+15*i; b.box(x-5.6,x+5.6,0,.1+.0*i,20,34,C[i][0],'Carpet',nc=1,mat='Fabric'); b.box(x-4.9,x+4.9,.05,.14,20.7,33.3,C[i][1],'CarpetBand',**N,mat='Fabric'); b.box(x-4.3,x+4.3,.08,.17,21.3,32.7,C[i][0],'CarpetHeart',**N,mat='Fabric')
        for i in range(8): b.cyl(-w/2+2.2+1.1*(i//4),.6+1.05*(i%4),12,1.05,9,C[i%6][0],'z','CarpetRoll',nc=1,mat='Fabric')
        P(b,w/2-.6,12,'L',floorsofa,12,'carpet_red','mustard'); P(b,w/2-6.4,12,'F',coffeetray); [b.downlight(x,z,r=32,b=.9) for x in(-16,0,16) for z in(9,26,41)]; npc(b,0,38,'F','Madame Zaina','Carpet keeper',['The red one is the fast one.','Press the red button outside. Then sit very still.'],'#8465b5'); [lampion(b,x,9.2,z,'neon_amber',1.5) for x in(-14,14) for z in(12,30)]
def inn(b):
    """an inn around a courtyard with a pool and orange trees; four rooms"""
    b.start=(0,-8); w,d=76,76; S=dict(sto='mudbrick',sti='plaster_sand',fr='charwood')
    with b.group('CourtyardInn'):
        b.shell(-w/2,w/2,0,d,[(0,10,10,'arch'),(-24,5,9,'win',dict(sill=3,div=2)),(24,5,9,'win',dict(sill=3,div=2))],[(-24,5,9,'win',dict(sill=3,div=2)),(0,5,9,'win',dict(sill=3,div=2)),(24,5,9,'win',dict(sill=3,div=2))],[(20,5,9,'win',dict(sill=3,div=2)),(56,5,9,'win',dict(sill=3,div=2))],[(20,5,9,'win',dict(sill=3,div=2)),(56,5,9,'win',dict(sill=3,div=2))],**S); arch(b,-5,5,6.4,10,-.5,-.38,'mudbrick')
        for ax,p,a0,a1,o in(('x',20,-19,19,[(0,10,10,'arch')]),('x',56,-19,19,[(-8,4.4,8.6,'door',dict(st='charwood'))]),('z',-19,20,56,[(28,4.4,8.6,'door',dict(st='charwood')),(46,4.4,8.6,'door',dict(st='charwood'))]),('z',19,20,56,[(28,4.4,8.6,'door',dict(st='charwood')),(46,4.4,8.6,'door',dict(st='charwood'))])): b.wall(ax,p,a0,a1,o,t=.9,st='plaster_sand')
        for s in(-1,1): b.wall('x',37.6,*sorted((s*19.4,s*(w/2-.4)))); b.wall('x',20,*sorted((s*19.4,s*(w/2-.4)))); b.wall('x',56,*sorted((s*19.4,s*(w/2-.4))))
        b.room('Inn hall',-w/2+.4,w/2-.4,.4,19.6,'ctile_check'); b.room('Courtyard',-18.6,18.6,20.4,55.6,'sandstone',holes=[(-6,6,32,46)]); [b.room('Guest room %d'%k,*q,'ctile') for k,q in enumerate(((-w/2+.4,-19.4,20.3,37.3),(-w/2+.4,-19.4,37.9,55.7),(19.4,w/2-.4,20.3,37.3),(19.4,w/2-.4,37.9,55.7)),1)]; b.room('Hammam',-w/2+.4,w/2-.4,56.3,d-.4,'ctile_blue')
        hole=(-18.6,18.6,20.4,55.6); flatroof(b,-w/2-.4,w/2+.4,-.4,d+.4,14,'mudbrick','mudbrick3',2.4,'sandstone',holes=[hole]); [b.box(*q,13,16.4,*z,'mudbrick','CourtWall') for q,z in(((-19.4,19.4),(19.6,20.4)),((-19.4,19.4),(55.6,56.4)),((-19.4,-18.6),(20.4,55.6)),((18.6,19.4),(20.4,55.6)))]; merlons(b,-w/2,w/2,-.1,16.7,'mudbrick'); b.sign(0,12.2,-.6,20,1.8,'COURTYARD INN',st='charwood',color='#ffd79a',d=.12)
        b.box(-6,6,-1.1,-1,32,46,'ctile_blue','PoolFloor'); [b.box(*q,-1.1,.5,*z,'ctile_blue','PoolRim') for q,z in(((-6.8,6.8),(31.2,32)),((-6.8,6.8),(46,46.8)),((-6.8,-6),(32,46)),((6,6.8),(32,46)))]; b.box(-6,6,-1,.2,32,46,'water','PoolWater',nc=1); [P(b,x,z,'F',orange) for x in(-13,13) for z in(27,50)]
        for x in(-17,17): P(b,x,39,'R' if x<0 else 'L',floorsofa,10,'carpet_teal','mustard')
        P(b,-10,14,'F',reception,10,'charwood','marble','INN'); npc(b,-10,15.4,'F','Sitt Amina','Inn keeper',['Room three has the best bed. Do not tell room two.','Breakfast is when you wake up.'],'#c86a7a'); P(b,22,18.4,'F',floorsofa,16,'carpet_red','mustard'); P(b,22,12.4,'F',coffeetray); lampion(b,0,9,9,'neon_amber',2.); [lampion(b,x,9.4,38,'neon_amber',1.2,light=False) for x in(-15,15)]
        for k,(x,z,s) in enumerate(((-w/2+.6,29,1),(-w/2+.6,46.6,1),(w/2-.6,29,-1),(w/2-.6,46.6,-1))): f='R' if s>0 else 'L'; c=('carpet_red','carpet_teal','navy','clay')[k]; P(b,x,z,f,bed,6.4,'sand',c,'charwood'); P(b,x,z-5,f,night,'charwood'); P(b,x+s*11,z,f,rug,7,8,c,'mustard'); b.downlight(x+s*9,z); P(b,x+s*4,z+(8 if k%2 else -7.6),'F' if k%2 else 'B',wardrobe,5,'charwood','oakw')
        [b.box(*q,0,2.4,*z,'ctile_blue','BathWall') for q,z in(((8,32),(59,60)),((8,32),(72,73)),((8,9),(60,72)),((31,32),(60,72)))]; b.box(9,31,0,.1,60,72,'pool_tile','PoolFloor'); warmbath(b); b.box(4,8,0,1.2,63,69,'ctile_blue','BathStep'); [P(b,x,73,'F',parkbench,'walnut') for x in(-30,-20,-10)]; [lampion(b,x,9.4,66,'neon_teal',1.4) for x in(-22,0,20)]
def warmbath(b):
    """the warm basin of the inn: six places to sit, bubbles and lights from the panel on the rim"""
    with b.group('WarmBath'):
        b.box(9,31,.1,1.9,60,72,'water','HotTubWater',nc=1,light=[18,1]); b.box(8.2,8.8,2.4,2.6,60.8,62.6,'steel','TubPanel',nc=1,use='hottub'); b.box(9,10.6,.1,1.2,63,69,'ctile_blue','BathStep')
        for z,f in((70.9,'F'),(61.1,'B')):
            for x in(14,20,26):
                with b.at(x,0,z,f): b.box(-1.7,1.7,.1,1.0,-.9,1.1,'ctile_blue','Bench'); b.seat(-.9,.9,1.0,1.1,-.9,.9,'ctile_blue','TubSeat',notouch=1)
def orange(b):
    """an orange tree in a pot"""
    b.cyl(0,1,0,3.4,2,'ctile_blue',name='TreePot'); b.cyl(0,2.02,0,3,.1,'soil',name='PotSoil',**N); b.cyl(0,4.4,0,.5,5,'trunk',name='Trunk',nc=1); r=random.Random(2); [b.oval(r.uniform(-1.4,1.4),7.4+r.uniform(-1,1.4),r.uniform(-1.4,1.4),3.4,2.8,3.4,'leaf','Leaves',hx=('#3f7a3a','#4f8a42','#457f3c')[i%3],noq=1) for i in range(6)]; [b.ball(2.3*math.cos(i*1.3),7.2+.8*math.sin(i*2.1),2.3*math.sin(i*1.3),.6,'orange',name='Orange',**N) for i in range(8)]
def museum(b):
    """old things of the town: a boat, pots, maps, a room of stars"""
    b.start=(0,-8); w,d=64,46
    with b.group('OldMuseum'):
        b.shell(-w/2,w/2,0,d,[(0,10,10,'arch'),(-20,6,9,'win',dict(sill=3,div=2)),(20,6,9,'win',dict(sill=3,div=2))],(),[(14,6,9,'win',dict(sill=3,div=2))],[(14,6,9,'win',dict(sill=3,div=2))],sto='mudbrick3',sti='wall_warm',fr='charwood'); arch(b,-5,5,6.4,10,-.5,-.38,'mudbrick3'); b.room('Museum of old things',-w/2+.4,w/2-.4,.4,d-.4,'terrazzo'); flatroof(b,-w/2-.4,w/2+.4,-.4,d+.4,14,'mudbrick3','mudbrick3',2.4,'sandstone'); merlons(b,-w/2,w/2,-.1,16.7,'mudbrick3'); b.sign(0,12.2,-.6,24,1.8,'MUSEUM OF OLD THINGS',st='charwood',color='#ffd79a',d=.12)
        with b.at(-14,0,24): b.box(-9,9,0,1,-4,4,'stone_dark','BoatStand'); T=9; [b.quad((-T+1.8*i,1.6+.05*(i-5)**2,s*(2.6-.09*(i-5)**2)),(-T+1.8*(i+1),1.6+.05*(i-4)**2,s*(2.6-.09*(i-4)**2)),(-T+1.8*(i+1),4.2+.09*(i-4)**2,s*(3.3-.11*(i-4)**2)),(-T+1.8*i,4.2+.09*(i-5)**2,s*(3.3-.11*(i-5)**2)),'oakw',.24,'DhowSide') for s in(-1,1) for i in range(10)]; b.box(-7,7,1,2,-1.6,1.6,'walnut','DhowFloor'); b.rod((0,2,0),(-1,11.6,0),.4,'oakw','DhowMast',nc=1); b.tri((-1,11,0),(6.4,5,0),(-4.6,4.6,0),'cream',.1,'DhowSail',mat='Fabric',**N)
        for i,(x,z) in enumerate(((12,14),(20,14),(28,14),(12,32),(20,32),(28,32))): b.box(x-2,x+2,0,3,z-2,z+2,'walnut','Case'); b.box(x-1.9,x+1.9,3,6,z-1.9,z+1.9,'glass','CaseGlass',nc=1); (b.oval(x,4.2,z,1.8,2.2,1.8,('clay','ctile_blue','brass')[i%3],'OldPot'),b.cyl(x,5.3,z,.8,.4,('clay','ctile_blue','brass')[i%3],name='PotNeck',**N)) if i%2==0 else [b.cyl(x-.8+.8*j,3.2,z,.7,.12,('gold','brass','steel')[j],name='Coin',**N) for j in range(3)]
        P(b,24,d-.5,'F',tv,11,'walnut','wall_dark'); P(b,-26,d-6,'F',globe); [b.downlight(x,z,r=30) for x in(-20,0,20) for z in(10,24,38)]; npc(b,4,20,'F','Doctor Salem','Museum keeper',['This boat carried pearls. And one very seasick goat.','Look, do not touch. All right, touch a little.'],'#77543f'); P(b,-w/2+.5,30,'R',art,8,5,('clay','mustard','cream')); [lampion(b,x,9.2,z,'neon',1.4) for x in(-20,0,20) for z in(12,34)]
# ---------------------------------------------------------------- streets
CARPET=[(-276,4.62,866,0,14),(-276,6,878,6),(-276,18,908,12),(-284,36,950,16),(-300,46,1010,20),(-330,52,1090,24),(-280,56,1190,26),(-150,58,1230,28),(-10,60,1190,28),(90,64,1080,28),(110,66,950,28),(20,68,840,28),(-110,64,800,26),(-220,56,786,22),(-274,38,802,16),(-277,18,832,11),(-276,6,856,6)]   # world heights: the floor of the town lies at 4
def ground(b):
    b.start=(-130,784); T=Town(b,TOWN,PAD,seed=9,road='cobble',pave='sandstone'); r=T.r
    T.street('z',-130,30,770,1270,lines=False); T.street('x',1010,22,-115,180,lines=False,walk=8)
    LN=lambda *q:T.square(*q,'sandstone','SoukStreet')
    LN(-448,-157,782,1258)                                               # the whole market quarter is paved with sandstone
    for q in((-60,120,865,875),(-60,120,1145,1155),(20,30,875,1000),(20,30,1022,1145)): T.square(*q,'sandstone','ParkPath2')
    T.yard(-108,-60,1180,1240); T.lawn(-104,200,770,1270) 
    T.keep=[(-160,-100,1170,1250)]; T.holes.append((-396,-364,836,868,-.8,0))      # room for the pool of the baths
    T.build(trees=48,lamps=48,signals=False,zebras=False,tree=('Palm1','Palm2'),lampfn=soukpost)
    with b.group('SquareThings'):
        with b.at(-300,-.1,1010): square_(b)
        for x,z in((-338,972),(-262,972),(-338,1048),(-262,1048)): T.plant('Palm%d'%(1+int(x)%2),x,z,y=-.1); P(b,x,z,'F',palmbed,y=-.1)
        P(b,-330,1024,'R',cart,'mustard','Mango juice|Lemonade|Water','Food cart','FRESH JUICE',y=-.1); npc(b,-329,1019,'R','Tarek','Juice seller',['Mango! Sweet as a song!'],'#d99a25',y=-.1); P(b,-270,1036,'L',cart,'teal','Falafel wrap|Flat bread|Olives','Food cart','HOT FALAFEL',y=-.1); npc(b,-271,1041,'L','Hadi','Cook',['Crunchy outside, green inside!'],'#2f7f80',y=-.1)
        for x,z,f in((-322,992,'R'),(-278,994,'L'),(-300,1036,'B')): P(b,x,z,f,parkbench,y=-.1)
    lane(b,'x',1010,-255,-160,20,15,9,3); lane(b,'x',1010,-440,-345,20,15,9,4); lane(b,'z',-300,806,960,20,15,9,5); lane(b,'z',-300,1060,1238,20,15,9,6)
    with b.group('Gates'):
        for z,f in((781,'F'),(1259,'B')): P(b,-130,z,f,towngate,y=-.1)
    with b.group('PalmGarden'):
        for i in range(26): x,z=r.uniform(-92,190),r.choice((r.uniform(782,850),r.uniform(1165,1258))); T.plant('Palm%d'%(1+i%2),x,z); T.plant(('Flowers1','Bush1','Bush2')[i%3],x+7,z+5)
        for x in(-40,10,60,110): P(b,x,877.6,'B',parkbench,y=-.1); P(b,x+14,1142.4,'F',parkbench,y=-.1)
    with b.group('Cars'):
        for i,(x,k,p) in enumerate(((-100,'pickup','paint_white'),(-84,'suv','paint_silver'),(-68,'hatch','paint_red'))):
            with b.at(x,-.6,1210,turn=180*(i%2)): car(b,k,p,'cream')
    with b.group('People'):
        for x,z,f,n,ro,l,c in((-296,900,'F','Leila','Shopper',['I came for one lamp. I have nine now.'],'#c86a7a'),(-304,1130,'B','Omar the Tall','Porter',['Careful, careful, big basket coming!'],'#5b7fb0'),(-200,1012,'L','Two Sisters','Tourists',['Which way is out? We do not want to go out.'],'#f4c542'),(-400,1008,'R','Yunus','Cat friend',['The orange cat owns this lane.'],'#ee8a3c'),(-60,872,'F','Nana Huda','Gardener',['These palms remember my wedding.'],'#7c9a76'),(24,1080,'F','Khalid','Boy with a kite',['Higher! Higher!'],'#59c3cf')): npc(b,x,z,f,n,ro,l,c,y=-.1)
        from beasts import puppy
        for x,z,c in((-380,1014,'orange'),(-292,860,'fur_grey')): P(b,x,z,'F',puppy,'Souq cat',c,'fur_white','pet','Kitten',y=-.1)
    with b.group('FlyingCarpet'):                                        # a ride: the carpet flies over the town
        with b.at(-276,-.1,866): b.box(-6.4,6.4,0,.5,-8,8,'sandstone','CarpetStep'); b.box(-5.6,5.6,.5,.62,-7.2,7.2,'ctile_blue','CarpetStepTop',nc=1)
        with b.at(-268.6,-.1,858,'L'): ticket(b,'FlyingCarpet',1,'Flying Carpet','Fly','clay',16)
    with b.group('Signs'): P(b,-152,1240,'R',signpost,(('Dream Port',0),('Green Valley',-90)),y=-.1); P(b,-108,800,'L',signpost,(('Dream City',180),('Souq lanes',90)),y=-.1)
    T.places=[('Fountain Square','SQUARE',-300,980,(-345,-255,965,1055),'#8fe0ea'),('Palm Garden','PALMS',24,884,(-60,120,782,862),'#8fce7a')]; T.routes=[]; T.save()
def palmbed(b): b.cyl(0,.5,0,7,1,'ctile_blue',name='PalmBed'); b.cyl(0,1.02,0,6.2,.1,'soil',name='BedSoil',**N)
def soukpost(b): b.box(-.7,.7,0,1.2,-.7,.7,'sandstone','PostFoot'); b.cyl(0,6.6,0,.4,11,'charwood',name='LampPost'); b.beam((0,11.6,.2),(0,11.9,-3.2),.3,.3,'charwood','LampArm',nc=1); lampion(b,0,9.4,-2.9,'neon_amber',1.2)
def towngate(b,w=34,h=30):
    """the big arch over the street at both ends of the town"""
    a=w/2+2
    with b.group('TownGate'):
        for s in(-1,1): b.box(*sorted((s*a,s*(a+12))),0,h,-6,6,'mudbrick2','GateTower'); b.box(*sorted((s*(a-.5),s*(a+12.5))),0,2.4,-6.5,6.5,'sandstone','GateFoot'); [b.box(s*(a+6)-1.2,s*(a+6)+1.2,y,y+4.6,-6.12,-6,'charwood','GateWindow',nc=1) for y in(9,19)]; merlons(b,*sorted((s*a,s*(a+12))),-5.6,h); merlons(b,*sorted((s*a,s*(a+12))),5.6,h); b.box(*sorted((s*(a-.3),s*(a+12.3))),h-3,h-2.2,-6.3,6.3,'ctile_blue','GateBand',nc=1); lampion(b,s*(a+2),13,-7.4,'neon_amber',1.6)
        b.box(-a,a,h-9,h-2,-4,4,'mudbrick2','GateTop'); arch(b,-a,a,11,h-9,-4,4,'mudbrick2',7); merlons(b,-a,a,-3.6,h-2); b.sign(0,h-5.4,-4.1,26,3.6,'AMBER SOUQ',st='charwood',color='#ffd79a',d=.16)
def flyingcarpet(b):
    """a carpet with four seats and a fringe"""
    with b.group('TripCar'): b.box(-3.4,3.4,-.15,.1,-5,5,'carpet_red','TripBase',nc=1,mat='Fabric'); b.box(-3,3,.1,.16,-4.6,4.6,'mustard','CarpetBand',mat='Fabric',**N); b.box(-2.6,2.6,.14,.2,-4.2,4.2,'carpet_red','CarpetHeart',mat='Fabric',**N); [b.seat(s*1.4-1,s*1.4+1,.2,.8,z-1,z+1,('teal','mustard')[z>0],'TripSeat') for s in(-1,1) for z in(-1.8,1.8)]; [b.box(-3.3+.6*i,-3.0+.6*i,-.1,.05,z,z+.7,'mustard','Fringe',mat='Fabric',**N) for i in range(12) for z in(-5.7,5)]
R1=[('spice','SEVEN SPICES','clay'),('gold','GOLDEN MOON','navy'),('lamp','THOUSAND LIGHTS','mustard'),('sweet','HONEY CORNER','clay')]
R2=[('pot','THE BLUE POT','teal'),('cloth','SILK ROAD CLOTH','purple'),('scent','AMBER AND ROSE','clay'),('music','DRUM LANE','teal')]
R3=[('bread','JOUD THE BAKER','mustard'),('spice','RED PEPPER','clay'),('lamp','LITTLE SUNS','teal'),('gold','STAR OF GOLD','navy'),('cloth','THREADS','mustard'),('carpet','SOFT STEPS','clay')]
R4=[('sweet','SUGAR DATE','teal'),('pot','CLAY AND FIRE','clay'),('scent','NIGHT FLOWER','purple'),('carpet','KNOT BY KNOT','navy'),('music','THE OLD DRUM','mustard'),('bread','WARM BREAD','clay')]
def r1(b): b.start=(0,-6); shops(b,R1,seed=1)
def r2(b): b.start=(0,-6); shops(b,R2,seed=2)
def r3(b): b.start=(0,-6); shops(b,R3,seed=3,shade=False)
def r4(b): b.start=(0,-6); shops(b,R4,seed=4,shade=False)
def homes(b):
    b.start=(0,-8)
    for i,(x,z,f) in enumerate(((-52,0,'F'),(0,0,'F'),(52,0,'F'))): P(b,x,z,f,oldhouse,40,36,i+1,i==1,'Old house %d'%(i+1))
def homes2(b):
    b.start=(0,-8)
    for i,(x,z,f) in enumerate(((-52,0,'F'),(0,0,'F'),(52,0,'F'))): P(b,x,z,f,oldhouse,40,36,i+4,i==0,'Old house %d'%(i+4))
def oldrow(L):
    """houses side by side. L: (width, upper floor, door colour, tower)"""
    def f(b):
        b.start=(0,-6); W=sum(q[0] for q in L); a=-W/2
        for i,(w,up,door,tower) in enumerate(L):
            with b.at(a+w/2,0,0): oldhouse(b,w-.9,34,i*2+int(w)+len(L),tower,'House with the %s door'%dict(teal='blue',green='green',charwood='dark',mustard='yellow',clay='red')[door],up,door,True)
            a+=w
    return f
q1=oldrow([(38,10,'teal',False),(34,0,'clay',False),(40,10,'green',False)]); q2=oldrow([(34,0,'mustard',False),(40,10,'teal',False),(38,0,'green',True)]); q3=oldrow([(44,10,'green',False),(40,0,'teal',False)]); q4=oldrow([(42,0,'clay',False),(46,10,'teal',False)]); q5=oldrow([(40,10,'teal',False),(42,10,'green',False)])
REGION=dict(name='Amber Souq',edge=PAD[:4],y=4,colour='#f0cf96',ground='#e6d2a4')
SETS=[('souk','Souq Streets',0,0,'F',4),('so_tea','Golden Teapot',-215,960,'B',4),('so_carpet','Carpet Hall',-262,862,'L',4),('so_inn','Courtyard Inn',-215,1062,'F',4),('so_museum','Old Museum',-390,962,'B',4),('so_r1','Spice Lane',-390,1022,'F',4),('so_r2','Blue Pot Lane',-312,862,'R',4),('so_r3','Bakers Lane',-312,1148,'R',4),('so_r4','Sugar Lane',-288,1148,'L',4),('so_homes','Palm Houses',30,1022+8,'F',4),('so_homes2','Wind Tower Houses',30,990+0,'B',4),('so_q1','Weavers Lane',-394,1146,'R',4),('so_q2','Potters Lane',-380,1146,'L',4),('so_q3','Gate Houses',-159,843,'R',4),('so_q4','Harbour Houses',-159,1194,'R',4),('so_q5','Cat Alley',-232,1196,'R',4),('so_baths','Amber Baths',-352,852,'R',4)]
SHORT={'Golden Teapot':'TEA','Carpet Hall':'CARPETS','Courtyard Inn':'INN','Old Museum':'MUSEUM','Spice Lane':'SPICES','Blue Pot Lane':'POTS','Bakers Lane':'BAKERS','Sugar Lane':'SUGAR','Palm Houses':'HOUSES','Wind Tower Houses':'HOUSES','Weavers Lane':'WEAVERS','Potters Lane':'POTTERS','Gate Houses':'HOUSES','Harbour Houses':'HOUSES','Cat Alley':'CATS','Amber Baths':'BATHS'}
COLOUR={'Golden Teapot':'#f0c060','Carpet Hall':'#e08a75','Courtyard Inn':'#8fd0d0','Old Museum':'#d9b88a','Spice Lane':'#f0a060','Sugar Lane':'#f7b6c8','Amber Baths':'#8fe0ea'}
