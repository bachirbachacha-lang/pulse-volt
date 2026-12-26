"""Dream Drive: a glass car showroom. Three show cars stand behind glass doors and can be driven straight out, next door is a paint box
(choose a colour) and a workshop. Origin: middle of the plot, x -46..46, z -41..41, the avenue is at the front (-Z)."""
from bayprops import *
from vehicles import car, wheel
from town import cone
G=-.1; H=15; ZF=-8; ZB=32
CLR=('paint_red','paint_blue','paint_green','paint_yellow','paint_white','paint_silver','paint_black','aqua','coral','purple','orange','petal_pink')
def disc(b,x,z,c): b.cyl(x,.012,z,19.4,.024,'navyp',name='ShowRing',nc=1); b.cyl(x,.02,z,18.6,.04,c,name='ShowRing',nc=1); b.cyl(x,.03,z,17.6,.06,'whiteboard',name='ShowRing',nc=1)
def card(b,name,l1,c):
    """stand with the name and the numbers of a car"""
    with b.group('CarCard'): b.box(-.12,.12,0,3.1,-.1,.1,'steel','CardPost'); b.box(-.9,.9,0,.12,-.7,.7,'steel','CardFoot'); b.box(-1.7,1.7,3.1,5.3,-.12,.06,c,'Card',nc=1); b.sign(0,4.7,-.12,3.2,.8,name,st=c,color='#ffffff',d=.04); b.sign(0,3.75,-.12,3.2,.9,l1,st=c,color='#ffffff',d=.04)
def hall(b):
    with b.group('DreamDrive'):
        doors=(-36.5,-21.5,2); bays=(20,36); D=11
        ops=[(x,13,D,'arch') for x in doors]+[(-12,3,D,'glass',dict(hinge=-1)),(-9,3,D,'glass',dict(hinge=1))]
        b.ext('x',ZF,-44.45,12,ops,-1,0,H-.1,sto='whiteboard',sti='wall',fr='dark'); b.ext('x',ZF,12,44.45,[(x,13,D,'arch') for x in bays],-1,0,H-.1,sto='navyp',sti='wall',fr='dark')
        b.ext('x',ZB,-44.45,44.45,[(-38,8,8,'win',dict(sill=4)),(36,8,10,'win',dict(sill=5))],1,0,H-.1,sto='whiteboard',sti='wall',fr='dark')
        b.ext('z',-44,ZF+.45,ZB-.45,[(2,14,11.4,'win',dict(sill=.8,div=4)),(19,14,11.4,'win',dict(sill=.8,div=4))],-1,0,H-.1,sto='whiteboard',sti='wall',fr='aqua'); b.ext('z',44,ZF+.45,ZB-.45,[(12,12,10,'win',dict(sill=5,div=3))],1,0,H-.1,sto='navyp',sti='wall',fr='dark')
        b.wall('z',12,ZF+.45,ZB-.45,[(26,5,9,'glass')],y1=H-.1)
        b.room('Showroom',-44,12,ZF,ZB,'terrazzo'); b.room('Paint box and workshop',12,44,ZF,ZB,'concrete')
        for x in doors:
            P(b,x,ZF,'F',roller,12.9,D-.05,'glass_ext'); b.box(x-6.8,x+6.8,D+.1,D+.7,ZF-.62,ZF-.46,'neon_teal','DoorGlow',nc=1)
        for x,c in zip(bays,('coral','aqua')): P(b,x,ZF,'F',roller,12.9,D-.05,c)
        b.sign(20,12.9,ZF-.46,12.4,2,'PAINT BOX',st='coral',color='#ffffff',d=.1); b.sign(36,12.9,ZF-.46,12.4,2,'WORKSHOP',st='aqua',color='#ffffff',d=.1)
        flatroof(b,-45.4,45.4,ZF-1.6,ZB+1.4,H,'whiteboard',h=1.4,cope='aqua')
        with b.group('NameTower'): b.box(-17,-4,H+1.4,H+7.4,ZF-2.2,ZF-1.2,'navyp','NameBoard'); b.sign(-10.5,H+4.4,ZF-2.2,12.4,4.6,'DREAM\nDRIVE',st='navyp',color='#7fe3c4',d=.2); [b.box(-10.5+s*5-.3,-10.5+s*5+.3,H+.9,H+3,ZF-1.2,ZF-.6,'steel','NameLeg') for s in(-1,1)]
        # the show cars look at the street, so they roll straight out
        for x,k,p,s,c in((-36.5,'sports','paint_red','cream','coral'),(-21.5,'saloon','paint_blue','cognac','aqua'),(2,'suv','paint_silver','char','petal_yellow')):
            disc(b,x,6,c); 
            with b.at(x,0,6): car(b,k,p,s)
        for x,z,f,n,l,c in((-29,1,'F','SANDFOX SPORT','Top speed 120','coral'),(-14.5,1,'F','CITY SALOON','Room for four','aqua'),(9.6,1,'F','FAMILY CAMEL','Room for five','orange')): P(b,x,z,f,card,n,l,c)
        b.downlight(-36.5,6,H-.2,30,1.2); b.downlight(-21.5,6,H-.2,30,1.2); b.downlight(2,6,H-.2,30,1.2); b.downlight(-30,24,H-.2,28,1); b.downlight(-6,24,H-.2,28,1)
        for x in(-36.5,-21.5,2): b.box(x-5,x+5,H-.25,H-.05,5.7,6.3,'neon_white','LightLine',nc=1,light=[34,1.3]); b.box(x-.3,x+.3,H-.25,H-.06,1,11,'neon_white','LightLine',nc=1)
        P(b,-8,26,'F',reception,12,'walnut','marble','DREAM DRIVE'); npc(b,-8,27.4,'F','Rakan','Car helper',['Sit in any car. The glass doors roll up and off you go!','Want a new colour? Drive into the Paint Box.','The Sandfox is the fastest, the Camel has the most room.'],'#1f8a99'); npc(b,-27,14,'R','Lulu','Visitor',['Red. Definitely the red one.'],'#cf4a3d')
        P(b,-20,ZB-E-.2,'F',lambda k:tv(k,9)); P(b,-20,25,'B',sofa,8,'coral','cream'); P(b,-20,28.4,'F',coffee,3.6,2); P(b,-20,27.4,'F',rug,11,7,'sand','coral')
        P(b,4,ZB-E,'F',vending,'Coffee|Water|Snack bar'); P(b,8.4,ZB-E,'F',plant,6); P(b,-43,28,'R',plant,6); P(b,11.4,16,'L',arcade,2); P(b,11.4,12.6,'L',arcade,1)
        with b.group('ColourWall'),b.at(-38,0,ZB-.5,'F'):
            b.box(-5.4,5.4,1.4,3.6,-.2,0,'navyp','ColourBoard',nc=1); [b.cyl(-4.5+i%6*1.8,2.95-(i//6)*.95,-.26,.8,.14,c,'z','ColourDot',nc=1) for i,c in enumerate(CLR)]
        with b.group('WheelWall'):
            for i in range(4): b.cyl(-43.35,2.2+2.9*(i%2),27.2-3*(i//2),2.5,.5,'tyre','x','WallWheel',nc=1); b.cyl(-43.05,2.2+2.9*(i%2),27.2-3*(i//2),1.6,.12,('paint_silver','brass','aqua','coral')[i],'x','WallHub',nc=1)
def paintbox(b):
    """drive in, choose a colour at the post"""
    x=20
    with b.group('PaintBox'):
        for i,c in enumerate(('petal_red','orange','petal_yellow','leaf2','blue','purple')): b.box(x-6.4+i*2.14,x-6.4+i*2.14+2.1,0,.03,ZF+.6,ZF+4,c,'FloorStripe',nc=1)
        b.box(x-6.4,x+6.4,0,.025,-3.8,21.6,'tile','PaintFloor',nc=1)
        for z in(1,8,15):
            for s in(-1,1): b.box(x+s*5.9-.35,x+s*5.9+.35,0,10.4,z-.35,z+.35,'whiteboard','PaintArch'); [b.ball(x+s*5.4,y,z,.5,'neon_teal',name='PaintNozzle',nc=1) for y in(2.4,5,7.6)]
            b.box(x-6.25,x+6.25,10.4,11.2,z-.35,z+.35,'whiteboard','PaintArch',nc=1); [b.ball(x+q*2.6,10.1,z,.5,'neon_teal',name='PaintNozzle',nc=1) for q in(-1,0,1)]
        b.box(x-3,x+3,.03,.05,17.8,18.6,'coral','StopLine',nc=1)
        with b.at(x-7.1,0,4.6,'R'):
            b.box(-.35,.35,0,3.2,-.3,.3,'steel','PaintPost'); b.box(-1.5,1.5,3.2,5.6,-.35,.35,'navyp','PaintPanel',use='paintcar',ua=dict(What='Paint box',Do='Choose a colour',Reach=11)); [b.cyl(-1+.5*(i%5),4.9-.6*(i//5),-.4,.4,.1,c,'z','ColourDot',nc=1) for i,c in enumerate(CLR[:10])]; b.sign(0,3.62,-.35,2.6,.5,'COLOURS',st='navyp',color='#ffffff',d=.04)
        b.spot(x-.5,x+.5,0,.4,7.5,8.5,'PaintSpot',tag='DreamPaintSpot')
        for i in range(5): z=24.4+1.3*i; b.cyl(26.4,.9,z,1.1,1.8,CLR[i*2],name='PaintTin'); b.cyl(26.4,1.84,z,1.14,.1,'steel',name='PaintLid',nc=1)
        npc(b,14.4,23,'F','Pablo','Painter',['Drive in, stop on the line, pick a colour.','You can paint your car as often as you like.'],'#8465b5')
def workshop(b):
    x=36
    with b.group('Workshop'):
        with b.at(x,0,7): car(b,'hatch','paint_yellow','char')
        for s in(-1,1): b.box(x+s*5.9-.5,x+s*5.9+.5,0,10,6.5,7.5,'yellow','LiftPost'); b.box(x+s*6.2-.9,x+s*6.2+.9,0,.3,5.6,8.4,'dark','LiftFoot')
        b.box(x-6.4,x+6.4,10,10.7,6.5,7.5,'yellow','LiftBeam',nc=1)
        with b.at(x,0,ZB-.5,'F'):
            b.box(-5,5,2.8,3.1,-2.2,0,'oakw','Workbench'); [b.box(s*4.7-.2,s*4.7+.2,0,2.8,-2,-.2,'dark','BenchLeg') for s in(-1,1)]; b.box(-4.5,4.5,.5,.7,-1.95,-.25,'oakw','BenchShelf',nc=1); [b.box(-4.2+2.2*i,-2.8+2.2*i,.7,1.9,-1.7,-.4,('red','aqua','mustard','grey')[i],'ToolBox',nc=1) for i in range(4)]; b.box(-4.4,-2.2,3.1,4.3,-1.6,-.5,'red','ToolBox',nc=1); b.box(.6,1.4,3.1,3.8,-1.4,-.8,'steel','Vice',nc=1)
        with b.at(43.5,0,20,'L'):
            for y in(.4,3.8,7.2): [b.box(-5,5,y,y+.15,q-.08,q+.08,'steel','TyreRack',nc=1) for q in(-1.9,-.5)]; [b.cyl(-4.2+1.2*i,y+1.4,-1.2,2.6,.95,'tyre','x','RackTyre',nc=1) for i in range(8)]
            [b.box(s*5.1-.12,s*5.1+.12,0,10,-2,-.3,'steel','TyreRack') for s in(-1,1)]
        with b.at(30.6,0,18): b.box(-1.5,1.5,.6,3.6,-1,1,'red','ToolTrolley'); [b.box(-1.35,1.35,1+.85*i,1.6+.85*i,-1.06,-1,'dark','Drawer',nc=1) for i in range(3)]; [b.cyl(q*1.1,.3,z,.6,.3,'dark','x','Castor',nc=1) for q in(-1,1) for z in(-.7,.7)]
        for q in((29.6,24),(30.4,26.4)): P(b,q[0],q[1],'F',cone)
        npc(b,40.6,16,'L','Maya','Mechanic',['Tyres pumped, lights checked. This Sparrow is ready!','Drive slowly near the school, please.'],'#2c5c8a')
        for x0 in(20,36): b.downlight(x0,4,H-.2,30,1.1); b.downlight(x0,22,H-.2,28,1)
        for x0 in(20,36): b.box(x0-.35,x0+.35,H-.3,H-.1,4,20,'neon_white','LightLine',nc=1,light=[36,1.3])
def showroom(b):
    b.start=(-10.5,-39); b.ceil=H; b.box(-46,46,-1.1,G,-70,-41,'paving','TestGround')
    with b.group('Forecourt'):
        lanes=[(x-6.5,x+6.5,-41,ZF) for x in(-36.5,-21.5,2,20,36)]
        lot(b,-46,46,-41,ZF,'paving',lanes+[(-14,-7,-41,ZF)],'Forecourt'); [lot(b,*l,'asphalt',(),'DriveOut') for l in lanes]; lot(b,-14,-7,-41,ZF,'aqua',(),'WelcomePath')
        lot(b,-46,46,ZB+.45,41,'grass',(),'Lawn'); [lot(b,a,c,ZF,ZB+.45,'paving',(),'SidePath') for a,c in((-46,-44.45),(44.45,46))]
        for x in(-29,28): P(b,x,-26,'F',palm2,15,1,y=G); P(b,x,-15,'F',bush,1.2,'petal_pink',y=G)
        for x,c in((-44.6,'coral'),(-29,'aqua'),(-5.75,'petal_yellow'),(11,'coral'),(28,'aqua'),(44.6,'petal_yellow')):
            z=-37; b.cyl(x,8,z,.3,16,'steel',name='FlagPole'); b.box(x+.15,x+2.6,9.4,15.6,z-.05,z+.05,c,'Banner',nc=1); b.box(x+.15,x+2.6,8.6,9.4,z-.05,z+.05,'whiteboard','Banner',nc=1)
        for x in(-15,-6): P(b,x,-11.6,'F',planter,1.8,1.8,1.6,y=G)
        P(b,11,-24,'F',parkbench,y=G); P(b,11,-16,'F',bin,y=G)
        for x in(-34,-12,12,34): P(b,x,37,'F',tree,13,1,y=G)
        npc(b,-6,-30,'L','Zaid','Greeter',['Welcome to Dream Drive! Every car here is free to drive.'],'#f0806a',y=G)
    hall(b); paintbox(b); workshop(b)
