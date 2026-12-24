"""Six kinds of homes. Origin: middle of the front of the plot, street is -Z. Plots are 72 wide and 100 deep."""
from common import *
def bedroom(b,x,z,f,p,w=6.4,night2=True):
    """bed with night stands; x,z = middle of the headboard on the wall. night2: True = both sides, False = one side, -1 = only the other side"""
    P(b,x,z,f,bed,w,p['bed'],p['acc'],p['wood'])
    for s in((-1,1) if night2 is True else (-1,) if night2==-1 else (1,)):
        dx,dz={'F':(1,0),'B':(-1,0),'L':(0,-1),'R':(0,1)}[f]; o=s*(w/2+1.5); P(b,x+dx*o,z+dz*o,f,night,p['wood'],s>0 or night2==-1)
def garden(b,x0=-36,x1=36,z0=0,z1=100,holes=(),drive=None,path=None,terrace=None):
    H=list(holes)
    for r,st,n in((drive,'paving','Driveway'),(path,'cobble','Path'),(terrace,'paving','Terrace')):
        if r: lot(b,*r,st,H,n)
    lot(b,x0,x1,z0,z1,'grass',H+[r for r in(drive,path,terrace) if r],'Lawn')
def number(b,n): b.sign(0,7.2,0,1.6,1.1,str(n),st='dark',color='#ffe3b5',d=.1)
VP=[dict(floor='oak',sofa='cream',acc='teal',wood='walnut',feat='wall_sage',rug='sand',kit='wall_sage',bed='sage',out='plaster_white',base='stone_dark',slat='walnut',door='walnut',car='paint_white'),
    dict(floor='walnut_floor',sofa='char',acc='mustard',wood='oakw',feat='wall_navy',rug='cream',kit='wall_navy',bed='navy',out='plaster_sand',base='sandstone',slat='oakw',door='teal',car='paint_black')]
def villa(b,p=VP[0],num=1):
    """modern flat-roof villa with a real pool"""
    b.start=(-3,4); b.ceil=11; w=p['wood']; f=p['floor']
    with b.group('PalmVilla'):
        with b.group('Garden'):
            hole=groundpool(b,-24,-4,72,88)
            garden(b,holes=[hole],drive=(13,31,0,28),path=(-7,1,0,24),terrace=(-34,34,60,96))
            for x in(-31,-19): P(b,x,10,'F',palm,17 if x<-25 else 14)
            P(b,-20,21.6,'F',flowerbed,12,3,('petal_pink','petal_white')); P(b,9,5,'F',cypress,13); P(b,34,8,'F',cypress,12); P(b,33.6,20,'F',cypress,12)
            with b.group('FrontWall'): 
                for a,c in((-36,-8),(2,12),(32,36)): b.box(a,c,-.1,3,0,.9,p['out'],'GardenWall'); b.box(a-.1,c+.1,3,3.3,-.1,1,'stone','WallTop')
            for s in(-1,1): b.box(s*35.2,s*36,-.1,5,.9,99.2,'leaf','Hedge'); 
            b.box(-36,36,-.1,5,99.2,100,'leaf','Hedge'); P(b,5,1,'F',letterbox,'teal')
            for x in(4,9.4,14.8): P(b,x,86,'R',lounger)
            P(b,1.6,93,'F',parasol); P(b,24,92,'F',bbq); P(b,24,80,'F',dining,2,'linen','oakw','black'); P(b,-31,92,'F',palm,16); P(b,31.6,68,'F',palm,15); P(b,-29.6,66,'F',hottub); 
        b.room('Living room',-28,-8,24,44,f); b.room('Entrance hall',-8,2,24,44,'marble'); b.room('Stair hall',2,14,24,44,'marble'); b.room('Kitchen and dining',-28,-2,44,60,f); b.room('Bathroom',-2,14,44,52,'terrazzo'); b.room('Laundry',-2,14,52,60,'tile'); b.room('Garage',14,30,28,50,'concrete')
        W=dict(sto=p['out'],sti='wall',fr='black',t=.9)
        with b.group('Walls'):
            b.ext('x',24,-28.45,14.45,[(-18,16,10,'win',dict(sill=.5,div=4)),(-3,5,9,'door',dict(st=p['door'])),(8,4,10,'win',dict(sill=.5,div=1))],-1,**W); b.ext('x',60,-28.45,14.45,[(-20,11,9.4,'slide'),(-7.6,8,9.4,'win',dict(sill=3.6)),(9.6,4.6,9,'door',dict(st='white',hinge=1))],1,**W)
            b.ext('z',-28,24.45,59.55,[(34,12,9.4,'win',dict(sill=2)),(52,8,9.4,'win',dict(sill=3.6))],-1,**W); b.ext('z',14,24.45,59.55,[(37,4,8.5,'door',dict(st=w))],1,**W)
            b.ext('x',28,14.45,30.45,[(22.4,11,9.4,'arch')],-1,**W); P(b,22.4,28,'F',roller,10.9,9.35,'lightgrey'); b.ext('x',50,14.45,30.45,[],1,**W); b.ext('z',30,28.45,49.55,wins(32,46,1,7,5),1,**W)
            b.box(-28.6,-25.6,0,10.9,23.2,23.54,p['base'],'StoneCladding'); b.box(-10,-6.2,0,10.9,23.1,23.54,p['base'],'StoneCladding')
            for i in range(8): b.box(2.4+.45*i,2.62+.45*i,.2,10.8,23.1,23.54,p['slat'],'Slat',nc=1)
        b.wall('z',-8,24.45,43.7,[(39,8,9.4)]); b.wall('x',44,-27.55,13.55,[(-18,12,9.4),(-5,5,9.4),(8,4,8.5,'door',dict(st=w))]); b.wall('z',-2,44.3,59.55,[(56,4,8.5,'door',dict(st=w,hinge=1))]); b.wall('x',52,-1.7,13.55)
        P(b,-.2,23.5,'F',number,num); P(b,-6,23.1,'F',lantern)
        # living
        P(b,-28+.5,30.6,'R',tv,8,wood=w,panel=p['feat']); P(b,-12,34,'L',lsofa,11,8,p['sofa'],p['acc']); P(b,-19.6,33.4,'R',coffee); P(b,-19.5,33,'F',rug,11,12,p['rug'],p['acc']); P(b,-26.2,42,'F',plant,5.5); P(b,-18,24.6,'B',curtain,18,p['rug']); b.downlight(-18,30); b.downlight(-18,39)
        # hall and stairs
        P(b,-8+E,28,'R',console,4,w); P(b,-3,30,'F',rug,5,9,p['rug'],p['acc']); P(b,-3,36,'F',pendant,1,2,2); b.downlight(-3,28); b.downlight(10.6,34); P(b,12.2,26.4,'F',plant,5.5); P(b,13.5,31,'L',art,3.4,3.4)
        with b.at(2.6,0,28.2): b.stairs(5,12,1.4,1,f,'LR')
        # kitchen, dining
        P(b,-2-E,50.4,'L',kitchen,11,p['kit'],'marble',w); P(b,-9.6,51,'L',island,6,3,'marble',w,p['sofa']); P(b,-9.6,51,'L',pendant,3,2,3.2); P(b,-20.6,51.6,'F',dining,3,p['sofa'],'marble',w); P(b,-20.6,51.6,'F',pendant,1,2,3.4); b.downlight(-24,47); b.downlight(-6,56.4)
        # bathroom, laundry, garage
        P(b,3,52-E,'F',vanity,4,1,w); P(b,.2,44+E,'B',toilet); P(b,11.6,52-E,'F',shower,3.6,4,True,False); P(b,6.6,52-E,'F',towel); b.downlight(6,48)
        P(b,2.6,52+E,'B',washer,2); P(b,8,52+E,'B',wardrobe,5,'white','white'); b.downlight(5,56)
        P(b,29.5,43,'L',lambda k:(k.box(-4,4,2.6,2.8,-2,0,'oakw','Workbench'),[k.box(s*3.7,s*4,0,2.6,-1.8,-.2,'dark','Leg') for s in(-1,1)],k.box(-4,4,4.4,7.4,-.14,0,'cork','ToolBoard',nc=1),[k.box(-3+i*1.5,-2.8+i*1.5,4.8,6.6,-.24,-.14,'steel','Tool',nc=1) for i in range(5)])); b.downlight(22,40); P(b,17,49.5,'F',lambda k:[k.box(-2,2,y,y+.2,-1.6,0,'steel','Shelf') for y in(1,3.4,5.8)]+[k.box(-1.6+1.3*i,-.6+1.3*i,1.2+2.4*(i%3),2.3+2.4*(i%3),-1.4,-.3,('card','red','blue')[i],'Box',nc=1) for i in range(3)])
        # ---- upstairs
        with b.group('Upstairs'), b.at(0,12,0):
            hole=(2.4,8,27.8,45.1); b.slab(-27.55,13.55,24.45,59.55,[hole]); b.box(-28.8,14.8,-1.1,0,23.2,23.55,'stone','Band'); b.box(-28.8,14.8,-1.1,0,60.45,60.8,'stone','Band'); b.box(-28.8,-28.45,-1.1,0,23.55,60.45,'stone','Band'); b.box(14.45,14.8,-1.1,0,23.55,60.45,'stone','Band')
            b.room('Master bedroom',-28,-8,24,44,'carpet_cream'); b.room('Ensuite',-8,2,24,43,'marble'); b.room('Reading nook',2,14,24,44,f,holes=[hole]); b.room('Landing',-28,14,44,48.6,f,holes=[hole]); b.room('Bedroom 2',-28,-12,48.6,60,'carpet_cream'); b.room('Bedroom 3',-12,2,48.6,60,'carpet_cream'); b.room('Family bathroom',2,14,48.6,60,'terrazzo')
            with b.group('Walls'):
                b.ext('x',24,-28.45,14.45,[(-18,14,10,'slide'),(-3,6,9.4,'win',dict(sill=5.4,gl='frost')),(8,9,10,'win',dict(sill=.6,div=3))],-1,**W); b.ext('x',60,-28.45,14.45,[(-20,9,9.4,'win'),(-5,8,9.4,'win'),(8,5,9.4,'win',dict(sill=5.4,gl='frost'))],1,**W)
                b.ext('z',-28,24.45,59.55,[(34,10,9.4,'win'),(54,5,9.4,'win')],-1,**W); b.ext('z',14,24.45,59.55,[(34,10,9.4,'win'),(54,4,9.4,'win',dict(sill=5.4,gl='frost',div=1))],1,**W)
            b.wall('z',-8,24.45,43.7,[(33,4,8.5,'door',dict(st=w))]); b.wall('z',2,24.45,43.7); b.wall('x',44,-27.55,2.3,[(-14,4,8.5,'door',dict(st=w,swing=-1))]); b.wall('x',48.6,-27.55,13.55,[(-15,4,8.5,'door',dict(st=w)),(-8,4,8.5,'door',dict(st=w)),(8,4,8.5,'door',dict(st=w))]); b.wall('z',-12,48.9,59.55); b.wall('z',2,48.9,59.55)
            b.rail('z',8.16,27.6,45); b.rail('x',27.64,2.4,8.1); b.box(-28.45,-7.4,-.9,-.02,18,23.2,'stone','BalconyFloor'); b.rail('x',18.2,-28.3,-7.6); b.rail('z',-28.3,18.2,23.2); b.rail('z',-7.6,18.2,23.2)
            for x in(-27.6,-8.2): b.box(x-.3,x+.3,-12.1,-.9,18.2,18.8,'black','Post')
            for x in(-22,-13): P(b,x,22.6,'F',armchair,p['sofa'])
            bedroom(b,-27.5,36,'R',p,7); P(b,-22.6,43.7,'F',wardrobe,8,w); P(b,-20,34,'F',rug,14,10,'cream',p['rug']); P(b,-8-E,39.2,'L',art,4,3,(p['acc'],'brass','linen')); P(b,-18,24.6,'B',curtain,17,p['rug']); P(b,-18,34,'F',pendant,1,1,2.6); b.downlight(-18,41); P(b,-10.2,27.5,'F',plant,5)
            P(b,-4.8,28,'R',tub,5.8); P(b,2-E,30,'L',vanity,6,2,w); P(b,-3,43.7,'F',shower,4,4); P(b,-6.6,43.7,'F',toilet); P(b,1.7,37,'L',towel); b.downlight(-3,34)
            P(b,13.5,30,'L',books,8,8,w); P(b,11,38,'L',armchair,p['acc']); P(b,10.6,34,'F',lambda k:lamp(k)); b.downlight(11,34); b.downlight(-3,46.3); b.downlight(-20,46.3); P(b,-27.5,46.3,'R',console,3,w)
            bedroom(b,-27.5,55,'R',dict(p,bed='blush',acc='mustard'),4.6,False); P(b,-12-E,55.4,'L',wardrobe,6,w); P(b,-17.6,59.5,'F',desk,4.6,w); P(b,-20,53.4,'F',rug,8,7,'blush','sand'); b.downlight(-20,54.5)
            bedroom(b,2-E,55,'L',dict(p,bed='sage',acc='clay'),4.6,False); P(b,-11.6,54.6,'R',books,6,6,w); P(b,-5.4,53,'F',rug,8,7,'sage','sand'); b.downlight(-5,54.5)
            P(b,8,57,'F',tub,5.8); P(b,2+E,54,'R',toilet); P(b,13.5,53,'L',vanity,5,1,w); b.downlight(8,54)
        with b.group('Top'): 
            flatroof(b,-29.6,15.6,22.4,61.6,24,p['out'],h=1,cope='stone'); b.box(14.45,31.2,11,12,26.8,51.2,'stone','GarageRoof')
            P(b,-4,46,'F',acunit,y=24); P(b,6,46,'F',acunit,y=24)
            for i in range(4): b.slope(-26+5*i,-21.6+5*i,30,24.6,38,27.4,.2,'navyp','SolarPanel',nc=1)

FP=[dict(floor='oak',sofa='cream',acc='clay',wood='oakw',feat='wall_warm',rug='sand',kit='wall_sage',bed='cream',out='brick',trim='white',roof='roof_dark',door='red'),
    dict(floor='walnut_floor',sofa='sage',acc='mustard',wood='walnut',feat='wall_sage',rug='cream',kit='white',bed='sage',out='plaster_blue',trim='white',roof='roof_brown',door='yellow'),
    dict(floor='ash',sofa='char',acc='blush',wood='oakw',feat='wall_dark',rug='cream',kit='wall_navy',bed='blush',out='brick_white',trim='black',roof='roof_blue',door='teal')]
def family(b,p=FP[0],num=2):
    """brick family house, pitched roof, porch, garage, trampoline"""
    b.start=(1,4); b.ceil=11; w=p['wood']; f=p['floor']; t=p['trim']
    with b.group('MapleHouse'):
        with b.group('Garden'):
            garden(b,drive=(23,35,0,30),path=(-2,4,0,17),terrace=(-20,20,60.4,72))
            for a,c in((-36,-2.4),(4.4,22.6)): P(b,0,.6,'F',fence,a,c,3.2)
            P(b,-26,9,'F',tree,16,1.2); P(b,14,9,'F',tree,13,.9); P(b,6.6,1.6,'F',letterbox,'red'); P(b,-13,21.8,'F',flowerbed,13,2.6,('petal_red','petal_yellow')); P(b,15,21.8,'F',flowerbed,12,2.6,('petal_white','petal_pink'))
            for s in(-1,1): b.box(s*35.2,s*36,-.1,4.6,1,99.2,'leaf','Hedge')
            b.box(-36,36,-.1,4.6,99.2,100,'leaf','Hedge'); P(b,-22,86,'F',trampoline); P(b,18,90,'F',swings,2); P(b,0,84,'F',sandpit,10,8); P(b,-12,66,'F',dining,2,'linen','oakw','black'); P(b,14,71,'F',bbq); P(b,28,76,'F',tree,15,1.1); P(b,-30,66,'F',bush,1.3,'petal_pink')
        b.room('Hall',-5,7.4,24,44,f); b.room('Living room',-22,-5,24,44,f); b.room('Dining room',7.4,22,24,38,f); b.room('Kitchen',7.4,22,38,60,'ctile_check'); b.room('Back hall',-7,7.4,44,49.4,f); b.room('Play room',-22,-7,44,60,'carpet_cream'); b.room('Bathroom',-7,0,49.4,60,'ctile_blue'); b.room('Utility room',0,7.4,49.4,60,'ctile'); b.room('Garage',22,35,30,52,'concrete')
        W=dict(sto=p['out'],sti='wall',fr=t); D=dict(st=w)
        with b.group('Walls'):
            b.ext('x',24,-22.45,22.45,[(-13.5,11,9.4,'win',dict(sill=2,div=3)),(1,5,9,'door',dict(st=p['door'])),(15,9,9.4,'win',dict(sill=2.6,div=3))],-1,**W); b.ext('x',60,-22.45,22.45,[(-14.5,7,9.4,'win'),(-3.6,3,9.4,'win',dict(sill=5.6,div=1,gl='frost')),(3.7,4.4,9,'door',dict(st='white')),(14.6,9,9.4,'slide')],1,**W)
            b.ext('z',-22,24.45,59.55,[(29,4,9.4,'win',dict(div=1)),(39,4,9.4,'win',dict(div=1)),(52,7,9.4,'win')],-1,**W); b.ext('z',22,24.45,59.55,[(41,4,8.5,'door',D)],1,**W)
            b.ext('x',30,22.45,35.45,[(28.8,10,9.4,'arch')],-1,**W); P(b,28.8,30,'F',roller,9.9,9.35,'whiteboard'); b.ext('x',52,22.45,35.45,[],1,**W); b.ext('z',35,30.45,51.55,wins(34,48,1,6,5),1,**W)
        b.wall('z',-5,24.45,43.7,[(38,6,9.4)]); b.wall('z',7.4,24.45,59.55,[(30,6,9.4),(46.8,4.4,9.4)]); b.wall('x',38,7.7,21.55,[(14,7,9.4)]); b.wall('x',44,-21.55,7.1,[(-2,4.6,9.4)]); b.wall('z',-7,44.3,59.55,[(46.7,4,8.5,'door',D)]); b.wall('x',49.4,-6.7,7.1,[(-3.6,3.6,8.5,'door',D),(3.6,3.8,8.5,'door',D)]); b.wall('z',0,49.7,59.55)
        with b.group('Porch'):
            b.box(-6,8.6,-.1,0,17,23.55,'oakw','PorchFloor')
            for x in(-5.4,8): b.box(x-.35,x+.35,0,9.3,17.3,18,t,'Post')
            b.slope(-7,9.6,16.2,9.4,23.55,11.6,.4,p['roof'],'PorchRoof'); b.box(-5.8,8.4,9,9.4,17.4,17.9,t,'Beam'); P(b,-3.6,23.2,'F',parkbench,'oakw'); P(b,4.6,23.5,'F',lantern); P(b,6.6,23.5,'F',number,num); P(b,7,22,'F',bush,.8,'petal_red')
        # ground floor
        P(b,-21.5,34,'R',fireplace,8,11); P(b,-9.6,33.5,'L',sofa,9,p['sofa'],p['acc']); P(b,-14.6,33.5,'R',coffee,3.8,2.2); P(b,-14.4,33.5,'F',rug,10,12,p['rug'],p['acc']); P(b,-14,43.6,'F',tv,7,w,p['feat']); P(b,-19.6,26.4,'F',plant,5); P(b,-13.5,24.6,'B',curtain,13,p['rug']); b.downlight(-13,29); b.downlight(-13,39)
        with b.at(1.8,0,28.2): b.stairs(5,12,1.4,1,f,'LR')
        P(b,-5+E,28,'R',console,3.6,w); P(b,-1.6,34,'F',rug,4.4,11,p['acc'],p['rug']); b.downlight(-1.6,28); b.downlight(-1.6,40)
        P(b,15.2,31,'F',dining,2,p['sofa'],'oakw',w); P(b,15.2,31,'F',pendant,1,2,3.2); P(b,22-.5,27,'L',plant,5); P(b,15.4,24.6,'B',curtain,11,p['rug'])
        P(b,21.5,51,'L',kitchen,12,p['kit'],'marble',w); P(b,14,50,'L',island,6,2,'marble',w,p['acc']); P(b,14,50,'L',pendant,2,2.4,3.2); b.downlight(18,43); b.downlight(12,56)
        P(b,-21.5,49,'R',tv,6,w,p['feat']); P(b,-11,57.6,'F',lambda k:[k.box(-1+i*1.2,.2+i*1.2,0,1.2,-1.2,0,c,'ToyBlock') for i,c in enumerate(('red','blue','yellow'))]); P(b,-14,52,'F',rug,9,9,'mustard','teal'); P(b,-9,55,'L',beanbag,'orange'); P(b,-15,57,'F',beanbag,'teal'); b.downlight(-14.5,52)
        P(b,-6.6,55,'R',toilet); P(b,-.4,54.4,'L',vanity,3.6,1,w); P(b,-4.6,59.5,'F',lambda k:shower(k,3.4,3)); b.downlight(-3.5,54.5)
        P(b,.4,54.6,'R',washer,2); P(b,7,52.6,'L',wardrobe,3.6,'white','white'); b.downlight(3.7,54.5); b.downlight(0,46.7); b.downlight(28.6,41); P(b,25,51.4,'F',lambda k:[k.box(-2,2,y,y+.2,-1.6,0,'steel','Shelf') for y in(1,3.4,5.8)])
        with b.group('Upstairs'), b.at(0,12,0):
            hole=(1.6,7.25,27.8,45.1); b.slab(-21.55,21.55,24.45,59.55,[hole]); b.slab(-21.55,21.55,24.45,59.55,top=12)
            for r in((-22.8,22.8,23.2,23.55),(-22.8,22.8,60.45,60.8)): b.box(r[0],r[1],-1.1,-.4,r[2],r[3],t,'Band')
            filler(b,-22,22,24,60,-1,0,p['out'])
            b.room('Master bedroom',-22,-5,24,44,'carpet_cream'); b.room('Stair gallery',-5,7.4,24,44,f,holes=[hole]); b.room('Bedroom 2',7.4,22,24,44,'carpet_cream'); b.room('Landing',-22,22,44,48.6,f,holes=[hole]); b.room('Bedroom 3',-22,-6,48.6,60,'carpet_cream'); b.room('Family bathroom',-6,6,48.6,60,'ctile'); b.room('Bedroom 4',6,22,48.6,60,'carpet_cream')
            with b.group('Walls'):
                b.ext('x',24,-22.45,22.45,[(-13.5,10,9.4,'win'),(1,6,9.4,'win'),(15,8,9.4,'win')],-1,**W); b.ext('x',60,-22.45,22.45,[(-14,7,9.4,'win'),(0,4,9.4,'win',dict(sill=5.6,gl='frost',div=1)),(14,7,9.4,'win')],1,**W); b.ext('z',-22,24.45,59.55,[(38,5,9.4,'win'),(54,5,9.4,'win')],-1,**W); b.ext('z',22,24.45,59.55,[(34,7,9.4,'win'),(54,5,9.4,'win')],1,**W)
            b.wall('z',-5,24.45,43.7); b.wall('z',7.4,24.45,45.1); b.wall('x',44,-21.55,-4.7,[(-9,4,8.5,'door',dict(D,swing=-1))]); b.wall('x',44,7.7,21.55,[(12,4,8.5,'door',dict(D,swing=-1))]); b.wall('x',48.6,-21.55,21.55,[(-10,4,8.5,'door',D),(-1,4,8.5,'door',D),(10,4,8.5,'door',D)]); b.wall('z',-6,48.9,59.55); b.wall('z',6,48.9,59.55)
            b.rail('z',1.44,27.6,45); b.rail('x',27.64,1.6,7.2)
            bedroom(b,-21.5,34,'R',p); P(b,-5-E,30,'L',wardrobe,9,w); P(b,-13.4,34,'F',rug,12,10,'cream',p['rug']); P(b,-13.5,24.6,'B',curtain,12,p['rug']); P(b,-19.8,42.4,'F',plant,4.6); P(b,-14,43.7,'F',art,3.6,3); b.downlight(-13,34)
            P(b,-4.6,37,'R',books,7,7,w); P(b,-1.8,27,'B',armchair,p['acc']); b.downlight(-1.6,34)
            bedroom(b,21.5,29.6,'L',dict(p,bed='navy',acc='mustard'),4.6,False); P(b,21.5,39.4,'L',desk,4.6,w); P(b,7.4+E,35,'R',wardrobe,6,w); P(b,15,33,'F',rug,8,9,'navy','mustard'); b.downlight(15,34)
            bedroom(b,-21.5,54.6,'R',dict(p,bed='blush',acc='clay'),4.6,False); P(b,-6-E,55,'L',wardrobe,6,w); P(b,-13.4,55,'F',rug,8,7,'blush','sand'); b.downlight(-14,54.5)
            bedroom(b,21.5,54.6,'L',dict(p,bed='sage',acc='cognac'),4.6,False); P(b,6+E,56,'R',desk,4.6,w); P(b,13.6,55,'F',rug,8,7,'sage','sand'); b.downlight(14,54.5)
            P(b,0,57,'F',tub,5.8); P(b,-6+E,54,'R',toilet); P(b,6-E,53.4,'L',vanity,4.6,1,w); b.downlight(0,53.5); b.downlight(-14,46.3); b.downlight(-1.8,46.3); b.downlight(16,46.3); P(b,21.5,46.3,'L',console,3,w)
        with b.group('Roofs'):
            b.gable(-22.4,22.4,24,60,23.2,11,p['roof'],p['out'],1.6)
            with b.at(-13.5,0,0,'L'): b.gable(-38,-22.6,-7,7,23.2,6.4,p['roof'],p['out'],1.1)
            b.gable(22.6,35.4,30,52,11.2,5.6,p['roof'],p['out'],1.2); b.slab(22.45,34.55,30.45,51.55,top=12)
            b.box(-24.6,-22.5,0,38,32,36,p['out'],'Chimney'); b.box(-24.9,-22.2,38,38.8,31.7,36.3,'stone','ChimneyTop'); b.cyl(-13.5,26.6,22.2,2.6,.2,t,'z','RoundWindow',nc=1); b.cyl(-13.5,26.6,22.1,2,.2,'glass_ext','z','RoundWindow',nc=1)
def beanbag(b,c='orange'):
    with b.group('BeanBag'): b.ball(0,.75,-1.3,2.9,c,name='Bag'); b.seat(-.8,.8,1.35,1.6,-2.1,-.6,c); b.ball(0,1.8,-.5,1.9,c,name='Bag',nc=1)
def cottage(b,p=FP[0],num=3):
    """small first home: living room with kitchen, bedroom, bathroom, vegetable patch"""
    b.start=(-5,4); b.ceil=11; w=p['wood']
    with b.group('LittleCottage'):
        with b.group('Garden'):
            garden(b,path=(-8,-2,0,25),drive=(20,32,0,34),terrace=(-14,6,52.4,62))
            for a,c in((-36,-8.4),(-1.6,19.6),(32.4,36)): P(b,0,.6,'F',fence,a,c,3.2)
            for x,q in((-13,'petal_red'),(3,'petal_yellow'),(11,'petal_pink')): P(b,x,24,'F',flowerbed,6,2.4,(q,'petal_white'))
            P(b,-26,14,'F',tree,17,1.3); P(b,14,12,'F',bush,1.4,'petal_blue'); P(b,.4,1.6,'F',letterbox,'yellow'); P(b,-26,40,'F',tree,14,1.0); P(b,26,60,'F',tree,16,1.2); P(b,-4,58,'F',dining,1,'linen','oakw','black'); P(b,28,80,'F',swings,1)
            for s in(-1,1): b.box(s*35.2,s*36,-.1,4.4,1,99.2,'leaf','Hedge')
            b.box(-36,36,-.1,4.4,99.2,100,'leaf','Hedge')
            with b.group('VegetablePatch'):
                for i in range(4): 
                    z=72+i*5; b.box(-26,-4,-.1,.5,z-1.4,z+1.4,'soil','Bed')
                    for k in range(8): x=-24.5+k*2.75; (b.ball(x,.9,z,1,('leaf2','leaf3')[k%2],name='Plant',nc=1), b.ball(x+.2,1.1,z-.35,.5,('petal_red','orange','petal_yellow','purple')[i],name='Fruit',nc=1,**(dict(use='take',ua=dict(Item=('Tomato','Carrot','Corn','Grapes')[i])) if k==4 else {})))
                P(b,4,76,'L',lambda k:(k.box(-4,4,0,8,-7,0,'oakw','Shed'),k.box(-1.6,1.6,0,6.6,-7.1,-7,'charwood','ShedDoor',nc=1),k.gable(-4,4,-7,0,8,2.6,p['roof'],'oakw',.7,.35)))
        b.room('Living room and kitchen',-16,4,26,52,p['floor']); b.room('Bedroom',4,16,26,41,'carpet_cream'); b.room('Bathroom',4,16,41,52,'ctile_mint')
        W=dict(sto=p['out'],sti='wall',fr=p['trim'])
        with b.group('Walls'):
            b.shell(-16,16,26,52,F=[(-12.4,4.6,9.4,'win',dict(sill=2.6)),(-5,4.6,9,'door',dict(st=p['door'])),(1,3.6,9.4,'win',dict(sill=2.6,div=1)),(10,7,9.4,'win')],B=[(-10,7,9.4,'win',dict(sill=3.8)),(-1.6,4.6,9,'door',dict(st='white')),(10,3.6,9.4,'win',dict(sill=5.6,div=1,gl='frost'))],L=[(33,5,9.4,'win'),(45,5,9.4,'win',dict(sill=3.8))],R=[(33,5,9.4,'win')],**W)
        b.wall('z',4,26.45,51.55,[(37.6,4,8.5,'door',dict(st=w)),(44,4,8.5,'door',dict(st=w,hinge=1))]); b.wall('x',41,4.3,15.55)
        P(b,-15.5,33,'R',tv,6,w,p['feat']); P(b,-6.6,33,'L',sofa,8,p['sofa'],p['acc']); P(b,-11,33,'R',coffee,3.6,2); P(b,-10.8,33,'F',rug,8,10,p['rug'],p['acc']); P(b,3.7,31.6,'L',books,6,7,w); P(b,1.6,28,'F',plant,4.8)
        P(b,-15.5,46,'R',kitchen,10,p['kit'],'marble',w); P(b,-5.4,46.4,'F',ctable,4,p['acc'],w,3.4); P(b,-5.4,46.4,'F',pendant,1,2,3); b.downlight(-8,31); b.downlight(-11,42); b.downlight(0,40)
        bedroom(b,15.5,31.4,'L',p,5.6,-1); P(b,4+E,30.8,'R',wardrobe,7,w); P(b,10,33.4,'F',rug,8,10,'cream',p['rug']); P(b,10,26.6,'B',curtain,8,p['rug']); b.downlight(9,34)
        P(b,11,49,'F',tub,5.8); P(b,15.5,44,'L',toilet); P(b,9.6,41+E,'B',vanity,4,1,w); b.downlight(9,46)
        P(b,-1.8,25.5,'F',number,num); P(b,-8.4,25.5,'F',lantern)
        with b.group('Roofs'):
            b.slab(-15.55,15.55,26.45,51.55,top=12); b.gable(-16.4,16.4,26,52,11.2,9.6,p['roof'],p['out'],1.6); b.box(10,12.4,12,23.6,44,46.6,p['out'],'Chimney'); b.box(9.7,12.7,23.6,24.3,43.7,46.9,'stone','ChimneyTop')
            b.box(-8.2,-1.8,9.6,10,22,25.5,p['roof'],'DoorCanopy'); [b.slope(x-.15,x+.15,22.4,9.6,25.5,7.4,.3,p['trim'],'Bracket',nc=1) for x in(-7.8,-2.2)]

def shurfat(b,x0,x1,y=0,step=3.2,st='plaster_white'):
    """row of little triangles on top of a wall, the old Najdi way"""
    n=max(1,round((x1-x0)/step)); u=(x1-x0)/n
    for i in range(n):
        c=x0+u*(i+.5); b.wedge(c-.8,c,y,y+1.5,-.25,.25,st,'R','Shurfa',nc=1); b.wedge(c,c+.8,y,y+1.5,-.25,.25,st,'L','Shurfa',nc=1)
def floorsofa(b,w=12,c='carpet_red',a='mustard'):
    """low majlis seating along a wall"""
    with b.group('MajlisSeat'):
        b.box(-w/2,w/2,0,.7,-3,0,'cream','Base'); n=max(1,round(w/4)); u=w/n
        for i in range(n): x=-w/2+u*i; b.seat(x+.5,x+u-.5,.7,1.25,-3,-.8,c); b.box(x+.45,x+u-.45,1.0,3,-.8,-.1,c,'Back'); b.box(x+.8,x+u-.8,1.3,2.6,-1.05,-.8,a,'Cushion',nc=1)
        for i in range(n+1): x=-w/2+u*i; x=min(max(x,-w/2+.45),w/2-.45); b.box(x-.42,x+.42,.7,2,-2.9,-.14,a,'ArmRest',nc=1)
def coffeetray(b):
    with b.group('CoffeeTray'):
        b.cyl(0,.6,0,3.4,1.2,'walnut',name='Table'); b.cyl(0,1.24,0,2.9,.1,'brass',name='Tray',nc=1); b.cyl(-.5,1.7,0,.7,.8,'brass',name='CoffeePot',nc=1,use='order',ua=dict(Items='Arabic coffee|Dates|Mint tea',What='Arabic coffee')); b.ball(-.5,2.2,0,.62,'brass',name='CoffeePot',nc=1); b.cyl(-.5,2.6,0,.12,.4,'brass',name='CoffeePot',nc=1); b.slope(-.58,-.42,-.3,1.8,-.75,2.25,.14,'brass','Spout',nc=1)
        for i in range(5): a=math.radians(-20+i*42); b.cyl(1*math.cos(a)+.1,1.45,1*math.sin(a),.3,.3,'whiteboard',name='Cup',nc=1)
        b.cyl(.5,1.4,-.6,1,.16,'cobble',name='Plate',nc=1); [b.ball(.3+.22*i,1.55,-.7+.2*(i%2),.26,'choc',name='Dates',nc=1) for i in range(3)]
def tent(b,w=20,d=12):
    """goat-hair style garden tent, open at the front (-Z)"""
    with b.group('GardenTent'):
        b.box(-w/2,w/2,0,.12,-d,0,'carpet_red','TentCarpet')
        for x in(-w/2,0,w/2): b.cyl(x,3.6,-d,.35,7.2,'oakw',name='TentPole'); b.cyl(x,4.6,-d/2,.35,9.2,'oakw',name='TentPole') if x else None
        for s in(-1,1): b.box(s*w/2-.08,s*w/2+.08,.03,6.6,-d+.2,0,'charwood','TentSide')
        b.box(-w/2,w/2,.03,6.6,-.1,.06,'charwood','TentBack')
        b.slope(-w/2-.6,w/2+.6,-d-1,6.9,-d/2,9.3,.16,'charwood','TentRoof'); b.slope(-w/2-.6,w/2+.6,.6,6.3,-d/2,9.3,.16,'charwood','TentRoof')
        for i in range(4): b.box(-w/2-.7,w/2+.7,6.62+.0*i,7.0,-d-1.12+.0*i,-d-1.0,'cream','TentTrim',nc=1) if i==0 else b.box(-w/2+.1,w/2-.1,1.4*i-.2,1.4*i+.1,-.16,-.1,('red','cream','mustard')[i-1],'TentStripe',nc=1)
        P(b,0,-.2,'F',floorsofa,w-1,'carpet_red','navy',y=.12); P(b,0,-6.6,'F',coffeetray,y=.12); b.box(-.5,.5,7.4,8.2,-d/2-.5,-d/2+.5,'neon',name='Shade',nc=1,light=[20,.8],use='lamp')
def courtyard(b,p=None,num=4):
    """house in the old Najdi style, rooms around an open courtyard with a fountain, roof terrace"""
    b.start=(0,4); b.ceil=11; f='sandstone'; w='walnut'; ps='plaster_sand'
    p=p or dict(bed='clay',acc='mustard',wood='walnut',rug='cream',sofa='cream')
    with b.group('CourtyardHouse'):
        with b.group('Garden'):
            garden(b,holes=[(-10,10,40,56)],drive=(20,33,0,18),path=(-4,4,0,19.5),terrace=(-26,26,76.5,98)); 
            for x in(-29,-12,12.4): P(b,x,10,'F',palm,18 if x<-20 else 15)
            for x in(-20,-10): P(b,x,17,'F',flowerbed,7,2.6,('petal_red','orange'),'sandstone')
            for a,c in((-36,-4.6),(4.6,19.4),(33.6,36)): b.box(a,c,-.1,5.4,.2,1.1,ps,'GardenWall')
            for s in(-1,1): b.box(s*4.6,s*6.4,-.1,8.4,-.1,1.5,ps,'GatePost'); b.box(s*4.4,s*6.6,8.4,8.8,-.3,1.7,'plaster_white','GateCap'); b.box(s*35.1,s*36,-.1,5.4,1.1,99.2,ps,'GardenWall')
            b.box(-36,36,-.1,5.4,99.2,100,ps,'GardenWall'); P(b,-31,60,'F',palm,16); P(b,31,60,'F',palm,17); P(b,31,88,'F',palm,15); P(b,-31,88,'F',palm,15)
            P(b,0,96,'F',tent,22,12); P(b,-17,84,'F',firepit); [P(b,-17+5*math.sin(a),84+5*math.cos(a),'F',lambda k:k.cyl(0,.7,0,1.8,1.4,'trunk',name='LogSeat')) for a in(1.2,2.4,3.9,5.2)]; P(b,18,86,'F',lambda k:dining(k,2,'mustard','oakw','walnut'))
        b.room('Entrance hall',-6,6,20,36,f); b.room('Majlis',-26,-6,20,36,'carpet_red'); b.room('Dining room',6,26,20,36,f); b.room('Gallery',-14,14,36,60,f,holes=[(-10,10,40,56)]); b.room('Family room',-26,-14,36,60,'carpet_cream'); b.room('Kitchen',14,26,36,54,'ctile_check'); b.room('Stair hall',14,20,54,60,f); b.box(20,26,-.1,0,54,76,f,'Stair hall floor'); b.room('Master bedroom',-26,-8,60,76,'carpet_cream'); b.room('Bathroom',-8,2,60,76,'ctile_mint'); b.room('Bedroom 2',2,20,60,76,'carpet_cream')
        slit=lambda x,**k:(x,2.8,8.2,'win',dict(sill=1.8,div=1,**k)); D=dict(st=w)
        with b.group('Walls'):
            b.shell(-26,26,20,76,F=[slit(-22),slit(-16),slit(-10),(0,5.4,9.6,'door',dict(st='teal')),slit(10),slit(16),slit(22)],B=[slit(-21),slit(-13),(-3,3,9.4,'win',dict(sill=5.8,div=1,gl='frost')),slit(8),slit(14)],L=[slit(28),slit(42),slit(48),slit(54),slit(68)],R=[slit(28),slit(40),slit(49.6)],sto=ps,sti='wall_warm',fr='walnut')
            for x in(-22,-16,-10,10,16,22): b.wedge(x-1.4,x,8.9,10.3,19.4,19.56,'plaster_white','R','WhiteTriangle',nc=1); b.wedge(x,x+1.4,8.9,10.3,19.4,19.56,'plaster_white','L','WhiteTriangle',nc=1)
            for i in range(12): x=-23.4+i*4.25; b.box(x-.22,x+.22,10.9,11.35,18.5,19.6,'walnut','Beam',nc=1)
            [b.box(s*3.1,s*4.3,0,11.2,18.9,19.56,'plaster_white','Portal') for s in(-1,1)]+[b.box(-4.3,4.3,11.2,12.6,18.9,19.56,'plaster_white','Portal')]
        P(b,3.7,18.9,'F',number,num); P(b,-3.7,18.9,'F',lantern)
        b.wall('x',36,-25.55,25.55,[(0,7,9.6),(20,5,9.4)]); b.wall('z',-6,20.45,35.7,[(28,6,9.4)]); b.wall('z',6,20.45,35.7,[(28,6,9.4)]); b.wall('z',-14,36.3,59.7,[(48,6,9.4)]); b.wall('z',14,36.3,59.7,[(45,6,9.4),(57,4.4,9.4)]); b.wall('x',54,14.3,25.55)
        b.wall('x',60,-25.55,19.7,[(-11,4.4,9,'door',D),(-3,4,9,'door',D),(8,4.4,9,'door',D)]); b.wall('z',-8,60.3,75.55); b.wall('z',2,60.3,75.55); b.wall('z',20,59.7,75.55)
        with b.group('Courtyard'):
            b.box(-10,10,-1.1,-.1,40,56,'sandstone','CourtyardFloor'); P(b,0,48,'F',fountain,7.4,4)
            for x in(-10,-3.4,3.4,10):
                for z in(40,45.4,50.6,56):
                    if abs(x)<9 and 41<z<55: continue
                    b.box(x-.55,x+.55,-.1,8.4,z-.55,z+.55,ps,'Column')
            for z in(40,56): b.box(-10.55,10.55,8.4,11,z-.55,z+.55,ps,'Arcade')
            for x in(-10,10): b.box(x-.55,x+.55,8.4,11,40.55,55.45,ps,'Arcade')
            for z in(40,56):
                for x in(-6.7,0,6.7): b.wedge(x-2.85,x-1.2,6.4,8.4,z-.5,z+.5,ps,'R','Corbel',True,nc=1); b.wedge(x+1.2,x+2.85,6.4,8.4,z-.5,z+.5,ps,'L','Corbel',True,nc=1)
            for x in(-10,10):
                for z in(42.7,48,53.3): b.wedge(x-.5,x+.5,6.4,8.4,z-2.15,z-.9,ps,'B','Corbel',True,nc=1); b.wedge(x-.5,x+.5,6.4,8.4,z+.9,z+2.15,ps,'F','Corbel',True,nc=1)
            for x in(-7.4,7.4):
                for z in(42.4,53.6): P(b,x,z,'F',lambda k:(k.box(-1,1,-.1,1.2,-1,1,'sandstone','Planter'),k.box(-.85,.85,1.2,1.3,-.85,.85,'soil','Soil',nc=1),k.cyl(0,3,0,.4,3.6,'trunk',name='Trunk',nc=1),[k.ball(q*.7,4.8+.3*q,.3*q,2.2,'leaf2',name='Leaves',nc=1) for q in(-1,0,1)]))
            P(b,-13.7,52.6,'R',parkbench,'walnut'); P(b,13.7,51.2,'L',parkbench,'walnut')
        # majlis, dining, family room, kitchen
        P(b,-16,35.7,'F',floorsofa,16); P(b,-25.55,28,'R',floorsofa,12); P(b,-16,20.45,'B',floorsofa,14); P(b,-15,28,'F',coffeetray); P(b,-15,28,'F',rug,9,6,'mustard','navy'); P(b,-15,28,'F',pendant,1,1,2.6); b.downlight(-20,24); b.downlight(-11,32)
        P(b,-6-E,23,'L',lambda k:(k.box(-1,1,0,2.4,-1.4,0,'walnut','Stand'),k.cyl(0,2.8,-.7,.8,.8,'brass',name='Incense',nc=1),k.ball(0,3.4,-.7,.5,'neon_amber',name='Ember',nc=1,use='fire')))
        P(b,16,28,'F',dining,3,'mustard','walnut','walnut'); P(b,16,28,'F',pendant,3,2.6,3.2); b.downlight(10,23); b.downlight(22,33); P(b,25.4,23.5,'L',plant,5.5)
        P(b,-5.7,32,'R',console,4,w); P(b,0,27,'F',rug,6,10,'carpet_red','mustard'); b.downlight(0,24); b.downlight(0,32); P(b,4.6,34.4,'F',plant,5)
        for x,z in((-12,38),(12,38),(-12,58),(12,58),(0,58)): b.downlight(x,z)
        P(b,-25.5,46,'R',tv,8,w,'wall_clay'); P(b,-16.4,40.4,'L',armchair,'clay'); P(b,-20,59.6,'F',sofa,8,'cream','clay'); P(b,-20,53.6,'F',coffee,3.8,2.2); P(b,-20,52,'F',rug,9,12,'cream','clay'); P(b,-20,36.3,'B',books,7,8,w); b.downlight(-20,42); b.downlight(-20,54)
        P(b,25.5,45,'L',kitchen,12,'mustard','marble',w); P(b,18,46,'L',island,6,2,'marble',w,'clay'); P(b,18,46,'L',pendant,2,2.4,3.4); b.downlight(20,39); b.downlight(20,51)
        with b.at(20.5,0,57.4): b.stairs(4.9,12,1.3,1,f,'L')
        b.downlight(17,57)
        bedroom(b,-25.5,68,'R',p,7); P(b,-17,75.5,'F',wardrobe,8,w); P(b,-19,68,'F',rug,12,10,'cream','clay'); P(b,-8-E,70,'L',tv,6,w,'wall_clay'); b.downlight(-17,65); b.downlight(-17,72); P(b,-9.4,74,'F',plant,5)
        P(b,-4.8,73.4,'F',tub,5.8); P(b,2-E,66.6,'L',vanity,6,2,w); P(b,-7.7,64.6,'R',toilet); P(b,1.6,72.6,'L',towel); b.downlight(-3,66)
        bedroom(b,19.7,69,'L',dict(p,bed='sage',acc='cream'),5.4,False); P(b,2+E,68,'R',wardrobe,7,w); P(b,14.6,60+E,'B',desk,5,w); P(b,11,69,'F',rug,9,10,'sage','sand'); b.downlight(11,68)
        with b.group('RoofTerrace'):
            hole=(20.35,25.55,57.35,73.0); flatroof(b,-26.45,26.45,19.55,76.45,12,ps,'plaster_white',h=2.4,cope='plaster_white',holes=[(-10,10,40,56),hole])
            for z in(39.7,56.3): b.box(-10.6,10.6,12,14.4,z-.3,z+.3,ps,'CourtyardWall')
            for x in(-10.3,10.3): b.box(x-.3,x+.3,12,14.4,40,56,ps,'CourtyardWall')
            with b.at(0,14.7,0):
                P(b,0,19.85,'F',shurfat,-26,26); P(b,0,76.15,'F',shurfat,-26,19)
                for x in(-26.15,26.15): 
                    with b.at(x,0,0,'L'): b_=(-76,-20) if x<0 else (-56,-20); shurfat(b,*b_)
            with b.at(0,12,0),b.group('StairTower'):
                b.shell(19.9,26.04,56.9,76.04,L=[(74,3,8.6,'arch')],F=[],B=[(23,2,8,'win',dict(sill=4,div=1))],R=[(62,1.8,8,'win',dict(sill=4,div=1)),(68,1.8,8,'win',dict(sill=4,div=1))],sto=ps,sti='wall_warm',fr='walnut',y1=10)
                b.box(19.25,26.65,10,11,56.25,76.65,'plaster_white','TowerRoof')
                with b.at(0,11,0): P(b,0,56.6,'F',shurfat,19.4,26.5,0,2.3); P(b,0,76.3,'F',shurfat,19.4,26.5,0,2.3)
                b.downlight(23,74.4,10)
            with b.at(0,12,0):
                b.box(-24,-12.6,0,.1,24,54,'carpet_red','RoofCarpet'); P(b,-18,22,'B',floorsofa,11,'carpet_teal','cream'); P(b,-25.4,34,'R',floorsofa,12,'carpet_teal','cream'); P(b,-18,31,'F',coffeetray); P(b,-18,66,'F',dining,2,'mustard','oakw','walnut'); P(b,16,30,'F',lounger); P(b,21,30,'F',lounger); P(b,12,24,'F',plant,5); P(b,-24.6,72,'F',plant,5.5)
                for x,z in((-24.8,56),(-11.6,37),(11.6,37),(16,56)): b.box(x-.3,x+.3,0,.2,z-.3,z+.3,'brass','LanternBase',nc=1); b.box(x-.28,x+.28,.2,1.2,z-.28,z+.28,'neon',name='Shade',nc=1,light=[12,.6],use='lamp'); b.box(x-.34,x+.34,1.2,1.35,z-.34,z+.34,'brass','LanternTop',nc=1)
def townhouse(b,i,c,door,num,bedc,k):
    """one of three joined houses, 20 wide. local x -10..10, street side z 16"""
    L=i==0; R=i==2; a0=-10.45 if L else -10+.45; a1=10.45 if R else 10-.45; w='oakw' if k%2 else 'walnut'; f=('oak','ash','walnut_floor')[k]; D=dict(st=w); acc=('clay','teal','mustard')[k]
    W=dict(sto=c,sti='wall',fr='white')
    with b.group('TownHouse'):
        b.room('Hall',3.6,10,16,20.4,f); b.room('Living room',-10,3.6,16,38,f); b.box(3.6,10,-.1,0,20.4,38,f,'Hall floor'); b.room('Kitchen',-10,10,38,50,('ctile_check','ctile','ctile_mint')[k])
        with b.group('Walls'):
            b.ext('x',16,a0,a1,[(-4.4,8,9.4,'win',dict(sill=2,div=3)),(6.7,4.4,9,'door',dict(st=door))],-1,**W); b.ext('x',50,a0,a1,[(-4.4,8,9.2,'slide'),(5.4,5,9.4,'win',dict(sill=3.8))],1,**W)
            b.box(a0,a1,10.9,11.5,15.2,15.56,'white','Band')
        b.wall('x',38,-9.55,9.55,[(-4.4,5,9.4)]); b.wall('z',3.6,16.45,37.7,[(18.5,3.4,9.4)])
        with b.at(4.4,0,20.6): b.stairs(5,12,1.4,1,f,'')
        P(b,-9.5,28,'R',(fireplace if k!=1 else tv),*((7,11) if k!=1 else (8,w,'wall_navy'))); P(b,-1.4,28,'L',sofa,8,('cream','char','sage')[k],acc); P(b,-5.4,28,'R',coffee,3.6,2); P(b,-5.2,28,'F',rug,8,11,'cream',acc); P(b,3.3,34.6,'L',books,4,8,w); P(b,-8.4,18,'F',plant,5); P(b,-4.4,16.5,'B',curtain,10,'sand'); b.downlight(-4,22); b.downlight(-4,34); b.downlight(6.7,18.4)
        P(b,9.5,44,'L',kitchen,10,('wall_sage','wall_navy','white')[k],'marble',w); P(b,-4,43.4,'F',dining,1,('cream','mustard','clay')[k],'oakw',w); P(b,-4,43.4,'F',pendant,1,2,3.4); b.downlight(3,44)
        P(b,3.6,15.5,'F',number,num); P(b,9.4,15.5,'F',lantern)
        with b.group('Upstairs'), b.at(0,12,0):
            hole=(4.2,9.55,20.4,37.4); b.slab(-9.55,9.55,16.45,49.55,[hole]); b.box(a0,a1,-1,0,15.55,16.45,c,'FloorEdge'); b.box(a0,a1,-1,0,49.55,50.45,c,'FloorEdge')
            b.room('Front bedroom',-10,3.9,16,37,'carpet_cream'); b.box(3.9,10,-.1,0,16,20.1,'carpet_cream','Front bedroom floor'); b.room('Landing',-2,10,37,41.4,f,holes=[hole]); b.room('Bathroom',-10,-2,37,50,'ctile'); b.room('Back bedroom',-2,10,41.4,50,'carpet_cream')
            with b.group('Walls'):
                b.ext('x',16,a0,a1,[(-4.4,6,9.4,'win'),(6.7,3.6,9.4,'win',dict(div=1))],-1,y1=12,**W); b.ext('x',50,a0,a1,[(-6,3.4,9.4,'win',dict(sill=5.8,div=1,gl='frost')),(4,6,9.4,'win')],1,y1=12,**W)
            b.wall('x',37,-9.55,3.9,[(1,3.8,8.5,'door',D)]); b.wall('z',3.9,20.1,36.7); b.wall('x',20.1,4.2,9.55); b.wall('x',41.4,-1.7,9.55,[(4,3.8,8.5,'door',D)]); b.wall('z',-2,37.3,49.55,[(39.3,3.4,8.5,'door',D)])
            q=dict(bed=bedc,acc=acc,wood=w); bedroom(b,-9.5,27,'R',q,6); P(b,3.6,30,'L',wardrobe,8,w); P(b,-3,27,'F',rug,8,11,'cream',acc); P(b,-4.4,16.5,'B',curtain,8,'sand'); P(b,9.5,18.2,'L',armchair,acc); b.downlight(-3,24); b.downlight(-3,33); b.downlight(6.6,18)
            P(b,-6,47.6,'F',tub,5.8); P(b,-9.5,42.4,'R',toilet); P(b,-2-E,44,'L',vanity,3.6,1,w); b.downlight(-6,42); b.downlight(4,39.4)
            bedroom(b,9.5,46.4,'L',dict(q,bed='sage' if bedc!='sage' else 'blush'),4.4,False); P(b,-1.7,47.4,'R',books,3.4,6.4,w); b.downlight(2,45.6)
            b.slab(-9.55,9.55,16.45,49.55,top=12)
        with b.at(0,0,0,'L'): b.gable(-50,-16,-10,10,24,9,('roof_tile','roof_dark','roof_brown')[k],c,over=0,ends=1)
        b.cyl(0,28,15.62,2.2,.2,'white','z','RoundWindow',nc=1); b.cyl(0,28,15.5,1.7,.2,'glass_ext','z','RoundWindow',nc=1)
def townrow(b,p=None,num=5):
    """three joined town houses"""
    b.start=(-13,4); b.ceil=11
    with b.group('TownHouses'):
        H=[('plaster_pink','teal','blush'),('plaster_yellow','navyp','navy'),('plaster_blue','red','sage')]
        paths=[(-15.5,-11,0,15.5),(4.5,9,0,15.5),(24.5,29,0,15.5)]
        with b.group('Garden'):
            hs=paths+[(-30,30,50.5,60)]; [lot(b,*r,'cobble',(),'Path') for r in paths]; lot(b,-30,30,50.5,60,'paving',(),'Terrace'); lot(b,-36,36,0,100,'grass',hs,'Lawn')
            for i,x in enumerate((-20,0,20)):
                P(b,x-3,2,'F',lambda k:hedge(k,-6.2,5.4,3,1.2)); P(b,x-4.6,9,'F',tree,11,.75); P(b,x-4,14,'F',flowerbed,8,2,('petal_white',('petal_red','petal_blue','petal_yellow')[i])); P(b,x+3.2,1.4,'F',letterbox,('teal','blue','red')[i]); P(b,x-4,56,'F',lambda k:dining(k,1,'linen','oakw','black')); P(b,x+5,60+20,'F',tree,13,.9)
            for x in(-10,10): b.box(x-.15,x+.15,-.1,5,50.5,99.2,'oakw','GardenFence')
            for s in(-1,1): b.box(s*35.2,s*36,-.1,4.6,1,99.2,'leaf','Hedge')
            b.box(-35.2,35.2,-.1,4.6,99.2,100,'leaf','Hedge'); P(b,-20,84,'F',trampoline,10); P(b,0,86,'F',firepit); P(b,20,88,'F',swings,1)
        for i,x in enumerate((-20,0,20)):
            with b.at(x,0,0): townhouse(b,i,*H[i][:2],num+i,H[i][2],i)
        with b.group('PartyWalls'):
            for x,ends in((-30,1),(-10,0),(10,0),(30,1)):
                if ends: b.ext('z',x,16.45,49.55,[(28,3.4,9.4,'win',dict(sill=4,div=1))] if x<0 else [],-1 if x<0 else 1,y1=24,sto=H[0 if x<0 else 2][0])
                else: b.box(x-.45,x+.45,0,24,15.55,50.45,'brick_white','PartyWall'); b.box(x-.55,x+.55,24,25.6,15.3,50.7,'brick_white','PartyWallTop'); b.box(x-.7,x+.7,25.6,25.9,15.1,50.9,'stone','PartyWallCap')
def cabin(b,p=None,num=8):
    """log cabin with a stone fireplace, porch and fire pit"""
    b.start=(0,4); b.ceil=11; w='oakw'; o='walnut_floor'
    with b.group('LakeCabin'):
        with b.group('Garden'):
            garden(b,path=(-3,3,0,17),drive=(20,31,0,28))
            for x,z,h in((-28,14,20),(-22,30,17),(29,40,19),(-29,60,18),(24,66,21),(-14,84,17),(10,88,19),(30,90,17),(-31,92,20)): P(b,x,z,'F',pine,h)
            P(b,0,66,'F',firepit); 
            for a in range(6):
                with b.at(0,0,66,turn=60*a+30): b.cyl(0,.75,-6,1.5,4.6,'trunk','x','LogSeat'); b.seat(-1.6,1.6,1.4,1.55,-6.5,-5.5,'oakw')
            P(b,16,74,'F',lambda k:[k.cyl(x+(.6 if y>1 else 0),y,0,1.1,4,'trunk','z','LogPile') for y,xs in((.55,(-2.4,-1.2,0,1.2)),(1.55,(-2.4,-1.2,0))) for x in xs]); P(b,-20,72,'F',lambda k:hammock(k)); P(b,7,2,'F',letterbox,'green')
        b.room('Great room',-14,5,24,46,o); b.room('Bedroom',5,16,24,36,'carpet_green'); b.room('Bathroom',5,16,36,46,'tile_dark')
        with b.group('Walls'):
            b.shell(-14,16,24,46,F=[(-8.6,6,9.4,'win',dict(sill=2.2)),(0,5,9,'door',dict(st='green')),(10.4,5,9.4,'win')],B=[(-5,8,9.4,'slide'),(10.4,3,9.4,'win',dict(sill=5.8,div=1,gl='frost'))],L=[(28,4,9.4,'win',dict(div=1)),(42,4,9.4,'win',dict(div=1))],R=[(30,5,9.4,'win')],sto=o,sti='oak',fr='charwood')
            for sx in(-14.2,16.2):
                for z in(24,46):
                    b.box(sx-.6,sx+.6,-.08,11.2,z-.8,z+.8,'trunk','CornerPost')
        with b.group('Porch'):
            b.box(-14.6,16.6,-.6,0,17,23.55,'oak','PorchFloor')
            for x in(-14,-5,6,16): b.cyl(x,4.7,17.6,.8,9.4,'trunk',name='PorchPost')
            b.box(-14.6,16.6,9.2,9.8,17.2,18,'trunk','Beam'); b.slope(-16,18,15.6,9.6,24.4,11.7,.4,'roof_brown','PorchRoof'); [P(b,x,17.6,'F',lambda k:(k.box(-4.3,4.3,2.6,2.9,-.12,.12,'oakw','PorchRail'),[k.box(-4+i*1.0-.06,-4+i*1.0+.06,0,2.6,-.06,.06,'oakw','PorchRail',nc=1) for i in range(9)])) for x in(-9.5,11)]
            P(b,-8.4,23.2,'F',parkbench,'oakw'); P(b,11,23,'F',armchair,'cognac'); P(b,3.4,23.5,'F',lantern); P(b,-3.6,23.5,'F',number,num)
        P(b,-13.5,35,'R',lambda k:(fireplace(k,8,11),[k.box(-3.7+1.5*i+.2*j,-2.5+1.5*i+.2*j,y,y+1,-1.9,-1.8,'cobble','Stone',nc=1) for j,y in enumerate((5.65,7.25,8.85)) for i in range(5)])); P(b,-5,35,'L',sofa,8,'cognac','sage'); P(b,-9,35,'R',coffee,3.6,2.2); P(b,-8.6,35,'F',rug,9,10,'sage','cognac'); P(b,-12.6,26,'F',plant,5)
        P(b,4.7,40.6,'L',kitchen,9,'wall_sage','stone_dark',w); P(b,-2.2,28.6,'F',ctable,4,'green',w,3.2); P(b,-2.2,28.6,'F',pendant,1,2,3); b.downlight(-9,29); b.downlight(-2,41); b.downlight(-9,42)
        b.wall('z',5,24.45,45.55,[(33.4,3.8,8.5,'door',dict(st=w))],st='oak'); b.wall('x',36,5.3,15.55,[(7.6,3.8,8.5,'door',dict(st=w))],st='oak')
        bedroom(b,15.5,30,'L',dict(bed='sage',acc='cognac',wood=w),5.4,False); P(b,10.2,24.5,'B',curtain,5.6,'sand'); b.downlight(8,29)
        P(b,13.6,45.5,'F',shower,3.6,3.6,True,False); P(b,15.5,39.4,'L',vanity,4,1,w); P(b,7.4,45.5,'F',toilet); b.downlight(9,40)
        b.slab(-13.55,15.55,24.45,45.55,top=12,st='oak'); b.gable(-14.4,16.4,24,46,11.2,10,'roof_brown',o,1.8); b.box(-16.6,-14.5,0,27,32.6,37.4,'cobble','Chimney'); b.box(-16.9,-14.2,27,27.7,32.3,37.7,'stone_dark','ChimneyTop')
def pine(b,h=18,s=1):
    """fir tree: skirts of tilted branches"""
    with b.group('Pine'):
        b.cyl(0,h*.4,0,.8,h*.8,'trunk',name='Trunk')
        for i,(y,r,t) in enumerate(((.2,.27,.3),(.42,.2,.27),(.62,.13,.25))):
            for q in range(5):
                with b.at(turn=72*q+36*i): R=h*r*s; b.slope(-R*.74,R*.74,-R,h*y,-.1,h*(y+t),.5,('leaf','leaf2')[(q+i)%2],'Branches',nc=1)
        b.ball(0,h*.86,0,h*.06,'leaf',name='Top',nc=1)
def hammock(b):
    with b.group('Hammock'):
        for s in(-1,1): b.cyl(s*5,2.4,0,.5,4.8,'trunk',name='Post')
        for i in range(8):
            x0=-4+i; y=lambda x:1.6+1.5*(x/4)**2
            with b.at(x0+.5,(y(x0)+y(x0+1))/2,0): b.add([0,0,0],[1.06,.12,2.4],('cream','clay')[i%2],'Block',[[math.cos(q:=math.atan(y(x0+1)-y(x0))),-math.sin(q),0],[math.sin(q),math.cos(q),0],[0,0,1]],'Cloth',nc=1)
        b.seat(-1.2,1.2,1.62,1.8,-.8,.8,'cream',tr=1); b.parts[-1]['nc']=1
        for s in(-1,1): b.add([s*4.5,3.75,0],[1.6,.08,.08],'cream','Block',[[math.cos(.75),-s*math.sin(.75),0],[s*math.sin(.75),math.cos(.75),0],[0,0,1]],'Rope',nc=1)
