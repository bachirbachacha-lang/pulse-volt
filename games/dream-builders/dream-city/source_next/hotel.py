"""Sea Breeze Hotel: lobby, breakfast room, 30 rooms with bath, spa, Royal Suite, roof with pool. Origin: middle of the front (-Z), which looks at Beach Road. In the world it stands at x 804, z -256, 'L'."""
from bayprops import *
from offices import officecore,restrooms
from grand import *
NL=6; BANK='Hotel'; W=60; D=46; TOP=70
CITY=(-50,-30,-10,10,30,50); SEAR=(-49.5,-28.5,28.5,49.5)
PAL=(dict(f='oak',b='sand',a='aqua',w='wall_warm'),dict(f='ash',b='cream',a='coral',w='wall'),dict(f='oak',b='linen',a='mustard',w='wall_sage'))
def hroom(b,w,d,num,p,sea=False):
    """hotel room. origin: middle of the corridor wall; the window is at -Z"""
    h=w/2; e=-d+.45
    with b.group(f'Room{num}'):
        b.room(f'Room {num}',-h+.3,h-.3,e,-.3,p['f'],holes=[(-h,-h+8.4,-8,0)]); b.room(f'Bath {num}',-h+.3,-h+8.4,-8,-.3,'ctile_blue')
        b.wall('x',0,-h,h,[(4,4,8.5,'door',dict(st='oakw',hinge=1,swing=-1))],st='wall_warm'); b.wall('x',-8,-h+.3,-h+8.7,st=p['w']); b.wall('z',-h+8.4,-7.7,-.3,[(-3.2,3.6,8.5,'door',dict(st='white',hinge=1,swing=-1))])
        P(b,-h+.35,-1.9,'R',toilet); P(b,-h+5.7,-.35,'F',vanity,3.4); P(b,-h+2.2,-7.65,'B',shower,3.6,3.4,False,True); P(b,-h+6.4,-7.65,'B',towel,p['a']); b.downlight(-h+4.4,-4,r=12,b=.7)
        P(b,-h+.35,-9.4,'R',night); P(b,-h+.35,-13.8,'R',bed,6.4,p['b'],p['a']); P(b,-h+.33,-13.8,'R',art,5,2.8,(p['a'],'cream','navy')); P(b,0,-13.22,'F',rug,8,7,'cream',p['a'])
        with b.at(-h+.35,0,-9.4,'R'): b.box(.2,.8,1.7,1.95,-1.4,-.9,'dark','Phone',nc=1,use='order',ua=dict(Items='Burger|Pasta|Fruit cup|Cake|Hot chocolate',What='Room service'))
        P(b,h-.35,-13.6,'L',tv,6.4); P(b,h-.35,-3.6,'L',wardrobe,4.4); P(b,0,e,'B',curtain,16 if not sea else 15,p['a'])
        if not sea: P(b,3.4,e+1.2,'B',armchair,p['a'])
        b.downlight(3,-4,r=12,b=.6); b.downlight(1,-12.6,r=18,b=.8)
        with b.at(7,0,.32,'B'): b.box(-1.1,1.1,5,6.6,-.1,0,'navyp','RoomSign',nc=1,text=str(num),tc='#ffd75e',ua=dict(Room=num,Hotel=True))
def balcony(b,x,w):
    with b.at(x,0,D+.45),b.group('Balcony'):
        b.box(-w/2,w/2,-1,-.1,0,6.4,'white','BalconyFloor'); b.rail('x',6.2,-w/2+.2,w/2-.2,3.3,top='white'); [b.rail('z',s*(w/2-.2),.1,6,3.3,top='white') for s in(-1,1)]; P(b,-w/2+2.4,3,'R',chair,'aqua','white'); P(b,-w/2+2.6,5.2,'F',lambda k:(k.cyl(0,1.5,-.2,1.4,.12,'whiteboard',name='BalconyTable',nc=1),k.cyl(0,.7,-.2,.2,1.5,'whiteboard',name='BalconyTable',nc=1)))
def level(b,l,**k):
    """slab, outer walls and stairs of floor l"""
    b.slab(-W+.45,W-.45,.45,D-.45,[(-10,9.7,35.2,45.7)],t=.9)
def facade(b,F,B,L,R): b.shell(-W,W,0,D,F,B,L,R,sto='white',sti='wall',fr='white')
def lobby(b):
    with b.group('L1_Lobby'):
        b.box(-W,W,-1.1,-.1,0,D,'concrete','Base'); g=lambda x,w=12:(x,w,11.4,'win',dict(sill=.6,div=3))
        b.ext('x',0,-W-.45,W+.45,[g(x) for x in(-52,-37,-22,22,37,52)]+[(-3.55,7,9.6,'glass',dict(hinge=-1)),(3.55,7,9.6,'glass',dict(hinge=1))],-1,sto='white',fr='white'); b.ext('x',D,-W-.45,-18.3,[g(-52,10),(-39,7,9.6,'glass',dict(hinge=1)),g(-26,10)],1,sto='white',fr='white'); b.ext('x',D,18.3,W+.45,[],1,sto='white',fr='white'); [b.ext('z',s*W,.45,D-.45,[g(12),g(36)] if s<0 else [],s,sto='white',fr='white') for s in(-1,1)]
        b.room('Hotel lobby',-W,W,0,26,'marble'); 
        with b.at(0,0,22): officecore(b,1,NL,BANK,'marble_dark')
        b.wall('x',26,-W+.45,-18.3,[(-39,14,10)],st='wall_warm'); b.wall('x',26,18.3,W-.45,restrooms(b,18.3,38,26,D-.45)+[(49,5,9,'door',dict(st='oakw'))],st='wall_warm'); b.wall('z',38,26.3,D-.45)
        # reception
        P(b,50,13,'L',reception,16,'walnut','marble','SEA BREEZE HOTEL','neon_teal'); P(b,W-.8,13,'L',slats,22,11.4); npc(b,51.4,9,'L','Leila','Receptionist',['Welcome to the Sea Breeze Hotel!','Ring the bell and I give you a room with a view.','Breakfast is next to the lifts.'],'#1f8a99'); npc(b,51.4,17,'L','Idris','Receptionist',['Your key opens a dream.','The pool on the roof is my favourite.'],'#1f8a99')
        with b.at(48.3,0,10): b.cyl(0,3.75,0,.9,.3,'gold',name='DeskBell',nc=1,use='hotel',ua=dict(What='Reception',Do='Get a room')); b.ball(0,4,0,.3,'gold',name='DeskBell',nc=1)
        with b.group('LuggageCart'),b.at(38,0,20,turn=20): b.box(-2,2,.5,.8,-1.3,1.3,'carpet_red','CartFloor'); [b.cyl(x,.25,z,.5,.2,'dark','x','CartWheel',nc=1) for x in(-1.7,1.7) for z in(-1,1)]; [b.cyl(x,3.6,0,.16,5.8,'gold',name='CartPost',nc=1) for x in(-1.9,1.9)]; b.box(-1.9,1.9,6.4,6.6,-.1,.1,'gold','CartTop',nc=1); [b.box(-1.6+1.3*i,-.5+1.3*i,.8,2.4+.4*i,-.9,.9,('coral','navy','mustard')[i],'Case',nc=1,**(dict(use='take',ua=dict(Item='Suitcase')) if i==1 else {})) for i in range(3)]
        # lounge
        P(b,-20,11,'F',rug,20,15,'aqua','cream'); P(b,-20,18.6,'F',sofa,11,'cream','aqua'); P(b,-20,12,'F',coffee,5,3); P(b,-28.6,11,'R',armchair,'coral'); P(b,-11.4,11,'L',armchair,'coral'); P(b,-20,3.6,'B',armchair,'coral'); P(b,-38,8,'R',piano); P(b,-59,12,'R',cafecounter,16,'Latte|Mint tea|Mango juice|Iced tea','Croissant|Cookie|Muffin','teal','marble','LOBBY BAR',None,('Rami','Barista',['A mint tea after your trip?','The cookies are still warm.'],'#3f7fc4'))
        P(b,-46,21,'F',ctable,2,'cognac'); P(b,-46,4.6,'F',ctable,2,'cognac'); P(b,42,3,'F',plant,7); P(b,-14.6,24,'F',plant,7); P(b,-53,25.6,'F',aquarium,10,4.4); P(b,28,2,'B',lambda k:sofa(k,9,'navy','aqua')); P(b,28,7.6,'F',coffee)
        b.sign(0,10.8,25.66,12,1.2,'ROOMS   SPA   POOL',st='navyp'); P(b,0,13,'F',rug,9,24,'aqua','whiteboard')
        for x in(-50,-28,-8,8,28,50):
            for z in(6,19): b.downlight(x,z)
        # the grand things: columns, chandelier, flowers, the wave, curtains
        with b.group('GrandHall'):
            for x in(-9.6,9.6):
                for z in(4.2,20.2): P(b,x,z,'F',column)
            P(b,33.5,13,'F',column); P(b,0,12,'F',chandelier); P(b,0,12,'F',flowertable); cove(b,-8,8,4,20,13); cove(b,-31,-13,5,17,13); cove(b,16,31,5,17,13); P(b,-22,11,'F',chandelier,13,1.7,4.6,(22,.8)); P(b,23.6,13.4,'F',chandelier,13,1.7,4.6,(22,.8))
            P(b,22.6,16.4,'F',wave); ropeline(b,[(43.6,6.4),(43.6,11),(43.6,15.4),(43.6,19.8)]); P(b,36.4,1,'B',leaflets); [P(b,x,-(-.45),'B',longcurtain,1.7,11.6,'linen') for x in(-59.2,-44.5,-29.4,-14.8,-8.6,8.6,14.8,29.4,44.5,59.0)]; P(b,-14.4,18.6,'F',side_table); P(b,34,3,'B',side_table)
            [b.box(a,c,0,.04,z-.12,z+.12,'marble_dark','FloorInlay',nc=1,noq=1) for a,c,z in((-59,59,1.6),(-59,59,24.6))]
        # breakfast
        with b.group('Breakfast'):
            b.room('Breakfast room',-W,-18.3,26.3,D,'oak'); P(b,-W+.8,36,'R',servery,14,'Pancakes|Omelette|Fruit cup|Croissant','Breakfast'); P(b,-23,27.4,'B',lambda k:(k.box(-4,4,0,3,-2,0,'oakw','DrinkBar'),k.box(-4.1,4.1,3,3.15,-2.1,0,'marble','DrinkTop'),juicer(k,'Orange juice|Mango juice|Milk',3.15))); [P(b,x,z,'F',ctable,4,('aqua','coral')[i%2],'oakw',4.2) for i,(x,z) in enumerate(((-46,33),(-46,41),(-33,41),(-24,37)))]; npc(b,-55,40,'R','Chef Aya','Breakfast chef',['Pancakes with a sea view!','Eat well, swim later.'],'#fafafa'); b.downlight(-48,37); b.downlight(-29,37)
        with b.group('BagRoom'): b.room('Bag room',38.3,W,26.3,D,'carpet_navy'); [b.box(40+4*i,43+4*i,1.6+2.8*j,1.8+2.8*j,D-3,D-.6,'steel','BagShelf') for i in range(5) for j in range(2)]; [b.box(40.4+4*i,42.4+4*i,1.8+2.8*j,3.6+2.8*j,D-2.6,D-1,('coral','aqua','mustard','purple','oakw')[(i+2*j)%5],'Case',nc=1) for i in range(5) for j in range(2) if (i+j)%3]; b.downlight(49,36); P(b,W-.8,33,'L',washer,2)
def rooms_(b,l):
    p=PAL[(l-2)%3]; b.lite=.42; b.cornice=False
    with b.at(0,(l-1)*14,0),b.group(f'L{l}_Rooms'):
        level(b,l); facade(b,[(x,12,10.8,'win',dict(sill=1,div=3)) for x in CITY],[(x-2,8,9.4,'slide',{}) for x in SEAR]+[(x+6.4,5,9.4,'win',dict(sill=1,div=1)) for x in SEAR],[(22,5,10,'win',dict(sill=2,div=1))],[(22,5,10,'win',dict(sill=2,div=1))])
        with b.at(0,0,22): officecore(b,l,NL,BANK,'wall_warm')
        b.room('Corridor',-W,W,18,26,'carpet_teal'); b.box(-W+.6,W-.6,0,.03,18.6,19,'mustard','CarpetLine',nc=1); b.box(-W+.6,W-.6,0,.03,25,25.4,'mustard','CarpetLine',nc=1)
        for i,x in enumerate(CITY):
            with b.at(x,0,18): hroom(b,20,18,l*100+i+1,p)
        for i,x in enumerate(SEAR):
            with b.at(x,0,26,'B'): hroom(b,20.9,20,l*100+7+i,p,True)
            balcony(b,x,18)
        for x in(-40,-20,0,20,40): b.wall('z',x,.45,17.7)
        for s in(-1,1): b.wall('z',s*39,26.3,D-.45)
        [b.downlight(x,22,r=16,b=.7) for x in(-52,-35,-18,0,18,35,52)]; b.sign(-13.8,10.4,25.66,6,1,f'{l}01 - {l}10',st='navyp',color='#ffd75e')
def spa(b):
    l=5                                                                        # the roof pool hangs 2 studs into this floor
    with b.at(0,(l-1)*14,0),b.group('L5_Spa'):
        g=lambda x,w=13:(x,w,11,'win',dict(sill=.8,div=3))
        level(b,l); facade(b,[g(x) for x in(-50,-32,-9,9,30,50)],[g(-49,14),g(-28,12),(28,8,9.6,'slide',{}),g(48,16)],[g(12),g(36)],[g(12),g(36)])
        with b.at(0,0,22): officecore(b,l,NL,BANK,'marble_dark')
        b.room('Lift lounge',-18,18,0,26,'marble'); b.wall('z',-18,.45,25.7,[(20,6,9.6,'glass')],st='wall_sage'); b.wall('z',18,.45,25.7,[(20,4.4,9,'door',dict(st='walnut'))],st='wall_warm'); P(b,0,3,'B',lambda k:sofa(k,10,'cream','aqua')); P(b,0,9,'F',coffee); P(b,0,8,'F',rug,14,12,'aqua','cream'); P(b,-15,3,'F',plant,6); P(b,15,3,'F',plant,6); b.downlight(-9,8); b.downlight(9,8); b.downlight(0,20)
        with b.at(-17.7,0,20,'R'): b.sign(0,11,0,8,1.4,'BLUE SPA',st='aqua',color='#ffffff',d=.08)
        with b.at(17.7,0,20,'L'): b.sign(0,10.6,0,8,1.4,'ROYAL SUITE',st='gold',color='#3a2a14',d=.08)
        with b.group('Spa'):
            b.room('Blue Spa',-W,-18.3,0,D,'ctile_blue'); P(b,-24,9,'L',reception,8,'aqua','marble','SPA'); npc(b,-22.8,9,'L','Serena','Spa helper',['Breathe in... and out.','The hot tub is perfect today.'],'#7fc8b8','#fafafa')
            P(b,-51,38,'F',hottub); b.wall('x',26,-W+.45,-44,st='wall_sage',y1=10.95); b.wall('x',26,-36,-18.3,st='wall_sage',y1=10.95)
            with b.group('Sauna'),b.at(-26,0,45.5): 
                [b.box(*a,'slat','SaunaWall') for a in((-7.4,7.4,0,9,-.4,0),(-7.4,-7,0,9,-10,-.4),(7,7.4,0,9,-10,-.4),(-7,-2.4,0,9,-10,-9.6),(2.4,7,0,9,-10,-9.6),(-2.4,2.4,8,9,-10,-9.6))]; b.box(-7.4,7.4,9,9.4,-10,0,'slat','SaunaRoof',nc=1); b.box(-7,7,0,1.6,-3,-.4,'oakw','SaunaBench'); [b.seat(-6.6+4.6*i,-2.8+4.6*i,1.6,1.8,-2.8,-.6,'oakw') for i in range(3)]; b.box(4.4,6.8,0,2.4,-9.4,-7.2,'steel','SaunaStove'); [b.ball(4.9+.7*(i%3),2.6,-8.9+.7*(i//3),.8,'rock',name='HotStone',nc=1,**(dict(light=[10,.8],use='fire') if i==4 else {})) for i in range(9)]
            for i in range(3): P(b,-55+12*i,14,'F',lambda k:(k.box(-1.6,1.6,0,2,-6.8,-.4,'white','MassageBed'),k.box(-1.6,1.6,2,2.4,-7,-.2,'aqua','Mattress',use='bed',ua=dict(Wide=False)),k.box(-1,1,2.4,2.8,-1.6,-.5,'linen','Pillow',nc=1),k.cyl(2.6,.8,-1.4,1,1.6,'oakw',name='OilTable',nc=1),k.cyl(2.6,1.9,-1.4,.3,.6,'aqua',name='Oil',nc=1)))
            [b.box(x-.15,x+.15,0,8,5.4,15,'frost','SpaScreen',nc=1) for x in(-49,-37)]; [P(b,-42+5*i,25.5,'F',lounger,'aqua') for i in(-3,-2,)]; P(b,-58.4,20,'R',plant,6); P(b,-W+.9,3,'R',shower,3.6,3.4); [b.downlight(x,z,10.95) for x in(-50,-30) for z in(9,20,35.6)]
        with b.group('RoyalSuite'):
            b.room('Suite living',18.3,W,0,26,'walnut_floor'); b.room('Suite bedroom',18.3,44,26.3,D-.45,'carpet_cream'); b.room('Suite bath',44.3,W,26.3,D-.45,'marble'); b.wall('x',26,18.3,W-.45,[(26,6,9.6),(52,4,8.8,'door',dict(st='walnut'))],st='wall_warm'); b.wall('z',44,26.3,D-.45)
            P(b,38,12,'F',rug,18,14,'cream','gold'); P(b,38,20,'F',lsofa); P(b,37,11,'F',coffee,5,3); P(b,W-.8,13,'L',tv,12); P(b,27,8,'F',dining,2,'cream','marble','gold'); P(b,27,8,'F',pendant,2,2.4); P(b,W-.8,24,'L',plant,6)
            P(b,18.8,36,'R',bed,7.4,'cream','mustard'); P(b,18.8,41.4,'R',night); P(b,18.8,30.6,'R',night); P(b,43.5,38,'L',tv,8); P(b,43.5,29.6,'L',wardrobe,5); P(b,30,36,'F',rug,12,10,'cream','gold')
            P(b,52,40,'F',tub,6.6,3.2); P(b,W-.8,31,'L',vanity,6,2); P(b,44.6,42.6,'R',toilet); P(b,45,31,'R',shower,3.6,3.4); [b.downlight(x,z) for x,z in((28,8),(46,8),(38,18),(31,36),(52,34))]
        balcony(b,28,16)
def roof(b):
    y=(NL-1)*14
    with b.at(0,y,0),b.group('L6_Roof'):
        b.slab(-W-.4,W+.4,-.4,D+.4,[(-10,9.7,35.2,45.7),(-53,-27,7,37)],t=.9); b.room('Roof garden',-W+.5,W-.5,.5,D-.5,'deck',holes=[(-18,18,26,D),(-53,-27,7,37)])
        with b.at(0,0,22): officecore(b,NL,NL,BANK,'wall_warm')
        b.box(-19,19,13,14,25,47,'white','CoreRoof'); 
        for a in(('x',-.1,-W,W),('x',D+.1,-W,-18.4),('x',D+.1,18.4,W),('z',-W-.1,.1,D-.1),('z',W+.1,.1,D-.1)): b.rail(*a,3.4,top='white')
        with b.group('RoofPool'):                                                  # raised pool: water 4 deep, steps up to its edge
            x0,x1,z0,z1=-52,-28,8,36                                              # world height 68..72, so it fits the water grid
            b.box(x0-1,x1+1,-3,-2,z0-1,z1+1,'ctile_blue','PoolFloor')
            for a in((x0-1,x1+1,z0-1,z0),(x0-1,x1+1,z1,z1+1),(x0-1,x0,z0,z1),(x1,x1+1,z0,z1)): b.box(a[0],a[1],-2,1.9,a[2],a[3],'ctile_blue','PoolWall'); b.box(a[0]-.1,a[1]+.1,1.9,2.2,a[2]-.1,a[3]+.1,'marble','PoolRim')
            b.water(x0,x1,-2,2,z0,z1); b.box(x1+1.1,x1+9,0,2.1,z0,z1,'deck','SunDeck'); b.box(x1+9,x1+10.6,0,1.05,14,30,'deck','DeckStep'); [P(b,x1+5,z0+5+9*i,'R',lambda k:lounger(k,'aqua'),y=2.1) for i in(0,2)]; b.box(x0,x0+.1,-.4,.2,18,26,'neon_blue','PoolLight',nc=1,light=[20,.8])
            [b.box(x1-1.6*(i+1),x1-1.6*i,-2,1.1-1.2*i,20,26,'ctile_blue','PoolStepsIn') for i in range(3)]
        with b.group('SkyBar'):
            P(b,W-1,13,'L',juicebar,14,5); b.box(W-13,W-.6,11,11.5,3,23,'white','BarRoof'); [b.cyl(x,5.5,z,.5,11,'white',name='BarPost') for x in(W-12.4,W-1.2) for z in(3.6,22.4)]
            with b.at(W-13,0,13,'L'): b.sign(0,12.8,0,16,2.4,'SKY BAR',st='coral',color='#ffffff',d=.2)
            npc(b,W-4,18,'L','Zeke','Juice maker',['Highest juice in town!','Look, the lighthouse is winking.'],'#f0806a'); [P(b,x,z,'F',ctable,4,c,'oakw',4) for x,z,c in((26,8,'aqua'),(37,8,'coral'),(26,19,'coral'),(37,19,'aqua'))]; [P(b,x,z,'F',parasol) for x,z in((26,8),(37,19))]
            P(b,38,34,'F',firepit); [P(b,38+6*c,34+6*s,f,lambda k:beanbag_(k,('aqua','coral','mustard','lime')[i])) for i,(c,s,f) in enumerate(((-1,0,'R'),(1,0,'L'),(0,1,'F'),(0,-1,'B')))]; P(b,26,42,'B',telescope,'The sea'); P(b,54,42,'B',telescope,'The lighthouse'); P(b,-56,42,'B',telescope,'The beach'); [P(b,x,z,'F',palm2,11,.8) for x,z in((21,3),(56,28),(-57,3),(-22,42))]; bulbs(b,(20,11,6),(W-13,11,6),11); bulbs(b,(20,11,20),(W-13,11,20),11)
        with b.group('HotelSign'):
            for f,z in(('F',25),('B',47)): P(b,0,z,f,lambda k:k.sign(0,19,0,36,6,'SEA BREEZE',st='aqua',color='#ffffff',d=.3))
            b.box(-18,18,14,22.2,25.4,26,'whiteboard','SignBack'); b.box(-18,18,14,22.2,46,46.6,'whiteboard','SignBack')
from houses import beanbag as beanbag_
from streets import bulbs
def fins(b):
    with b.group('HotelFins'):
        for x in(-60,-40,-20,0,20,40,60):
            if x: b.box(x-.5,x+.5,14 if abs(x)<30 else 0,TOP+3.4,-1.8,-.45,'aqua' if abs(x)==20 else 'whiteboard','Fin')
        for l in range(2,NL+1): b.box(-W-.6,W+.6,14*(l-1)-1.05,14*(l-1)-.05,-1.2,-.45,'coral','FloorBand'); b.box(-W-.6,W+.6,14*(l-1)-1.05,14*(l-1)-.05,D+.45,D+.9,'coral','FloorBand')
        for s in(-1,1): [b.box(s*(W+.45),s*(W+.9),14*(l-1)-1.05,14*(l-1)-.05,-.45,D+.45,'coral','FloorBand') for l in range(2,NL+1)]
    for l in range(2,NL+1): filler(b,-W,W,0,D,14*(l-1)-1.02,14*(l-1)-.02,'white')
    with b.group('SunMural'):                                                      # big sunset on the blank wall between the balconies
        z=D+.9; b.box(-15,15,16,68,z,z+.3,'sky','Mural',nc=1); b.cyl(0,44,z+.45,20,.3,'petal_yellow','z','MuralSun',nc=1); b.cyl(0,44,z+.55,15,.3,'coral','z','MuralSun',nc=1)
        for i,(y,c) in enumerate(((38,'aqua'),(32,'teal'),(26,'aqua'),(20,'teal'))): b.box(-15,15,y-6 if i<3 else 16,y,z+.3,z+.8+.12*i,c,'MuralSea',nc=1); [b.ball(-12+6*k+3*(i%2),y,z+.62+.12*i,2.2,'whiteboard',name='MuralFoam',nc=1) for k in range(5 if i%2==0 else 4)]
    with b.group('Entrance'):
        b.box(-13,13,11.6,12.8,-12.4,-.45,'aqua','Canopy'); b.box(-12.4,12.4,11.45,11.6,-12,-1,'neon_white','CanopyLight',nc=1,light=[26,1]); [b.cyl(s*11.4,5.75,-11,1,11.5,'whiteboard',name='CanopyPost') for s in(-1,1)]; b.sign(0,14.4,-12.2,24,2.8,'SEA BREEZE HOTEL',st='aqua',color='#ffffff',d=.3); b.box(-4,4,-.1,-.04,-13.4,-.6,'carpet_red','RedCarpet',nc=1)
def garden_(b):
    x0,x1,z0,z1=-28,28,56,72
    with b.group('PoolGarden'):
        hole=groundpool(b,x0,x1,z0,z1,'sandstone','F'); fr=(-W-.45,W+.45,-.45,D+.45); path=(-40,40,D+.45,86)
        lot(b,-76,74,-14,86,'grass',[fr,path,(-76,74,-14,-.45)],name='HotelGarden'); lot(b,*path,'sandstone',[hole],name='PoolDeck'); lot(b,-76,74,-14,-.45,'paving',name='Forecourt')
        for i in range(5): P(b,-22+11*i,82.6,'F',sunset,('coral','aqua')[i%2],y=-.1) if i!=3 else None
        for s in(-1,1): P(b,s*36,64,'L' if s>0 else 'R',sunset,'mustard',y=-.1)
        P(b,-56,64,'R',hut,12,8,'POOL BAR','Coconut juice|Slush|Fries|Ice cream','Pool bar','coral',('Nalu','Juice maker',['Swim first, then slush!'],'#f0806a'),y=-.1)
        for x,z in((-68,54),(-68,78),(68,54),(56,66),(68,78),(46,52),(-46,52),(-46,80),(46,80)): P(b,x,z,'F',palm2,15,1,y=-.1)
        for u,v in((-74,-51),(-41,7),(17,74)): b.box(u,v,-.1,3.4,85,86,'leaf','Hedge')
        for s in(-1,1): b.box(s*73,s*74,-.1,3.4,D,85,'leaf','Hedge'); P(b,s*24,-9,'F',palm2,14,1,y=-.1); P(b,s*44,-8,'F',flowerbed,16,4,('petal_pink','petal_white','petal_red'),y=-.1); P(b,s*34,-6.7,'F',parkbench,y=-.1)
        npc(b,22,75,'F','Coach Mira','Swim teacher',['Kick, kick, breathe!','The pool is two of you deep.'],'#59c3cf',y=-.1); [P(b,56,58+8*i,'F',flowerbed,8,3,('petal_yellow','petal_blue'),y=-.1) for i in(0,2)]
def hotel(b):
    b.start=(0,-12); b.bank=BANK; garden_(b)
    with b.group('SeaBreezeHotel'):
        lobby(b); [rooms_(b,l) for l in range(2,5)]; b.lite=0; b.cornice=True; spa(b); roof(b); fins(b)
