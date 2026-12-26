"""A raised beach house: white boards, a high roof, a wide sea deck with hot tub and hammock, a sand garden with a surfboard rack.
Origin: middle of the front of the plot (street is -Z), 72 wide and 100 deep, the sea is at the back (+Z)."""
from bayprops import *
from houses import number,bedroom,hammock,beanbag
from town import bear
G=-.1; Y=4
BP=[dict(out='plaster_blue',trim='white',roof='roof_blue',door='coral',floor='ash',sofa='linen',acc='coral',wood='oakw',feat='sky',rug='sand',kit='white',bed='sky',board='coral'),
    dict(out='plaster_yellow',trim='white',roof='roof_tile',door='aqua',floor='oak',sofa='cream',acc='aqua',wood='oakw',feat='wall_sage',rug='cream',kit='mint',bed='mint',board='aqua')]
def steps(b,x0,x1,za,zb,ya,yb,n,st='deck'):
    """solid steps from height ya to yb, any direction in z"""
    for i in range(n):
        u,v=za+(zb-za)*i/n,za+(zb-za)*(i+1)/n; b.box(x0,x1,ya,ya+(yb-ya)*(i+1)/n,min(u,v),max(u,v),st,'Step')
def beachhouse(b,p=BP[0],num=1):
    b.start=(0,4); b.ceil=11; w=p['wood']; f=p['floor']; t=p['trim']
    with b.group('BeachHouse'):
        with b.group('Garden'):
            path=(-3,3,0,18); drive=(20,32,0,30); sand=(-35.2,35.2,66,99.2)
            for r,st,n in((path,'deck','Path'),(drive,'paving','Driveway'),(sand,'beach_sand','SandGarden')): lot(b,*r,st,[],n)
            lot(b,-36,36,0,100,'grass',[path,drive,sand,(-19.4,19.4,30.4,59.6)],'Lawn')
            for a,c in((-36,-3.4),(3.4,19.6),(32.4,36)): P(b,0,.6,'F',fence,a,c,3)
            for s in(-1,1): b.box(s*35.2,s*36,G,4.2,1,64,'leaf','Hedge')
            for s in(-1,1):
                for i in range(6): b.cyl(s*35.6,1.3,66+6.4*i,.5,2.8,'trunk',name='RopePost')
                for i in range(5): b.box(s*35.6-.07,s*35.6+.07,2.1,2.25,66+6.4*i,72.4+6.4*i,'rope','Rope',nc=1)
            for x,z,h in((-28,12,16),(14,8,14),(-30,70,17),(30,72,15),(28,94,16)): P(b,x,z,'F',palm2,h,1,y=G)
            for x,c in((-12,'petal_pink'),(10,'petal_yellow')): P(b,x,27.4,'F',flowerbed,12 if x<0 else 9,2.4,(c,'petal_white'),y=G)
            P(b,6,1.6,'F',letterbox,p['door']); P(b,-16,88,'F',firepit,y=G)
            for a in(200,250,300): 
                with b.at(-16,G,88,turn=a): P(b,0,-6.4,'B',beanbag,(p['acc'],'mustard','coral')[a//50-4])
            with b.group('BoardRack'),b.at(22,G,64.6,'L'):
                for z in(-2.4,0,2.4): b.box(-.2,.2,0,7.6,z-.2,z+.2,'oakw','RackPost')
                b.box(-.6,.6,1,1.3,-2.6,2.6,'oakw','RackBar',nc=1); b.box(-.3,.3,5.4,5.7,-2.6,2.6,'oakw','RackBar',nc=1)
                for i,c in enumerate((p['board'],'petal_yellow','sky','coral')): b.cyl(-.72,4.2,-1.9+1.25*i,1.15,5.8,c,name='Surfboard',nc=1,**(dict(use='take',ua=dict(Item='Surfboard')) if i==0 else {}))
            with b.group('OutdoorShower'),b.at(-24,G,62): b.box(-2,2,0,.25,-2,2,'deck','ShowerDeck'); b.box(-.2,.2,.25,8,1.6,1.9,'oakw','ShowerPost'); b.box(-.12,.12,7.6,7.8,0,1.7,'steel','ShowerArm',nc=1); b.cyl(0,7.55,0,1,.2,'steel',name='ShowerHead',nc=1,use='shower'); [b.box(s*2-.12,s*2+.12,.25,5.4,-1.4,2,'plaster_white','ShowerScreen') for s in(-1,1)]
        with b.group('Stilts'):
            b.box(-19.4,19.4,G,Y-.7,30.4,30.8,t,'BaseBoard'); b.box(-19.4,19.4,G,Y-.7,59.2,59.6,t,'BaseBoard'); [b.box(s*19-.4,s*19+.4,G,Y-.7,30.8,59.2,t,'BaseBoard') for s in(-1,1)]
            for i in range(9): b.box(-19.4+4.85*i-.14,-19.4+4.85*i+.14,G,Y-.7,30.2,30.4,p['out'],'BaseSlat',nc=1)
        with b.at(0,Y,0):
            b.room('Living room and kitchen',-20,20,44,60,f); b.room('Hall',-4,4,30,44,f); b.room('Bedroom',-20,-4,30,44,'carpet_cream'); b.room('Kids room',4,14,30,44,'carpet_cream'); b.room('Bathroom',14,20,30,44,'ctile_blue')
            W=dict(sto=p['out'],sti='wall',fr=t)
            with b.group('Walls'):
                b.shell(-20,20,30,60,F=[(-12,7,9.4,'win',dict(sill=2.8)),(0,5,9,'door',dict(st=p['door'])),(9,5,9.4,'win',dict(sill=2.8)),(17,2.6,9.4,'win',dict(sill=6,div=1,gl='frost'))],B=[(-10,14,9.8,'slide'),(9,14,9.8,'slide')],L=[(37,6,9.4,'win',dict(sill=2.8)),(52,8,9.4,'win',dict(sill=2.4))],R=[(52,6,9.4,'win',dict(sill=3.8))],**W)
            b.wall('x',44,-19.55,19.55,[(0,6,9.4),(-12,4,8.5,'door',dict(st=w)),(9,4,8.5,'door',dict(st=w)),(16.2,3.4,8.5,'door',dict(st=w))]); b.wall('z',-4,30.45,43.7); b.wall('z',4,30.45,43.7); b.wall('z',14,30.45,43.7)
            # living, kitchen
            P(b,-19.5,51,'R',tv,7,w,p['feat']); P(b,-8.4,51.4,'L',sofa,8,p['sofa'],p['acc']); P(b,-13.4,51.4,'R',coffee); P(b,-13,51.4,'F',rug,10,11,p['rug'],p['acc']); P(b,-17.8,57.4,'F',plant,5)
            P(b,19.5,51,'L',kitchen,10,p['kit'],'marble',w); P(b,5.4,51.6,'F',dining,2,p['sofa'],'oakw',w); P(b,5.4,51.6,'F',pendant,1,2,3); b.downlight(-13,48); b.downlight(-2,56); b.downlight(13,50); P(b,12.7,44+E,'B',art,2.2,3,('sky','aqua','sand'))
            # hall
            P(b,-4+E,37,'R',console,4,w); P(b,0,37,'F',rug,4,9,p['rug'],p['acc']); b.downlight(0,37); P(b,3.7,38,'L',art,3,3,(p['acc'],'sky','linen'))
            bedroom(b,-19.5,37.6,'R',p,5.6); P(b,-6.4,30.5,'B',lambda k:plant(k,4.6)); P(b,-4-E,39,'L',wardrobe,6,w); P(b,-13,37,'F',rug,8,9,'cream',p['rug']); P(b,-12,30.6,'B',curtain,8,p['rug']); b.downlight(-12,37)
            bedroom(b,4.5,35.4,'R',dict(p,bed=p['acc'],acc='mustard'),4,-1); P(b,13.6,33,'L',desk,4,w); P(b,10,38.6,'F',rug,5,6,'sky','mustard'); P(b,5.6,42.4,'F',bear,'fur_brown',1) ; b.downlight(9,37)
            P(b,17,30.45+E,'B',shower,5,3.6); P(b,19.5,36.4,'L',toilet); P(b,19.5,40.4,'L',vanity,3,1,w); P(b,14+E,36.6,'R',towel); b.downlight(17,38)
            with b.group('SeaDeck'):
                b.box(-20,20,-.7,-.02,60.45,82,'deck','Deck'); [b.box(x-.4,x+.4,-4.1,-.7,z-.4,z+.4,'oakw','DeckPost') for x in(-19.4,-6.6,6.6,19.4) for z in(66,81.4)]
                b.rail('z',-19.8,60.6,82); b.rail('z',19.8,60.6,82); b.rail('x',81.8,-19.7,-4.1); b.rail('x',81.8,4.1,19.7)
                P(b,-14.6,75.6,'F',hottub,y=0); P(b,13,72,'F',hammock,y=-.02); [P(b,x,76.8,'B',lounger,p['acc']) for x in(-7.4,7)]; P(b,-1.4,66.2,'F',ctable,2,p['acc'],w,3,'steel'); P(b,17.6,63,'L',bbq)
                b.box(-20,20,10.6,10.9,60.5,67.4,'linen','SunSail',nc=1); [b.box(x-.2,x+.2,0,10.6,67,67.4,t,'SailPost') for x in(-19.4,-2.4,19.4)]
                P(b,-19,60.4,'B',lantern,8,'steel'); P(b,1.8,60.4,'B',lantern,8,'steel')
        with b.group('Steps'):
            steps(b,-3,3,17.6,23.4,G,Y,5); b.box(-7,7,Y-.7,Y-.02,23.4,29.55,'deck','Porch'); [b.box(x-.3,x+.3,G,Y-.7,z-.3,z+.3,'oakw','PorchPost') for x in(-6.6,6.6) for z in(23.8,)]
            for a,c in((-6.3,-3.1),(3.1,6.3)): b.rail('x',23.6,a,c,y=Y)
            for s in(-1,1): b.rail('z',s*6.8,24.3,29.5,y=Y); b.box(s*6.6-.25,s*6.6+.25,Y,Y+10,23.7,24.2,t,'PorchPost')
            b.slope(-7.8,7.8,22.6,Y+9.8,30,Y+11.4,.35,p['roof'],'PorchRoof')
            steps(b,-4,4,87.8,82,G,Y-.02,5)
            P(b,-3.3,29.5,'F',number,num,y=Y); P(b,3.6,29.5,'F',lantern,y=Y); P(b,-5.2,28.6,'F',planter,1.6,1.6,1.6,y=Y); P(b,5.2,28.6,'F',planter,1.6,1.6,1.6,y=Y)
        with b.group('Roofs'),b.at(0,Y,0):
            b.slab(-19.55,19.55,30.45,59.55,top=12); b.gable(-20.4,20.4,30,60,11.2,11,p['roof'],p['out'],1.6)
            for q in(-1,1): b.cyl(q*20.62,16.4,45,3.4,.2,'glass_ext','x',name='RoundWindow',nc=1); b.cyl(q*20.52,16.4,45,4.2,.2,t,'x',name='RoundFrame',nc=1)
