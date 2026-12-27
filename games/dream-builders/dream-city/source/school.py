"""Sunrise School. Front looks along -Z. Two floors of 14, sports hall at the back right, playground and pitch behind."""
from common import *
W='oakw'
def classroom(b,x0,x1,z0,z1,c,subject,front='L',rows=3,cols=4,floor='ash',pupils=()):
    """board on the left (L) or right (R) wall, desks in rows"""
    s=1 if front=='L' else -1; xb=x0+E if s>0 else x1-E; cz=(z0+z1)/2; f='R' if s>0 else 'L'
    P(b,xb,cz,f,board,11,subject)
    with b.at(xb+s*4.6,0,cz-6,'L' if s>0 else 'R'): tdesk(b)
    n=0; far=x1 if s>0 else x0; x=xb+s*11.2
    for i in range(cols):
        for j in range(rows):
            zz=cz+(j-(rows-1)/2)*5.4+.6
            with b.at(x+s*i*4.6,0,zz,'L' if s>0 else 'R'): sdesk(b,c,n)
            n+=1
    for i,(nm,l) in enumerate(pupils): 
        k=(1,5,6,10)[i%4]; npc(b,x+s*(k//rows)*4.6+s*1.3,cz+(k%rows-(rows-1)/2)*5.4+.6,'L' if s>0 else 'R',nm,'Student',l,('#e76f51','#2a9d8f','#e9c46a','#8465b5')[i%4],'#2c3e5c','sit',1.45)
def school(b):
    b.start=(0,-52); b.course=False; R=random.Random(3)
    with b.group('SunriseSchool'):
        # ---------------------------------------- grounds
        with b.group('Grounds'):
            lot(b,-104,104,-60,-30.5,'paving'); lot(b,-104,-72.5,-30.5,132,'grass'); lot(b,72.5,104,-30.5,132,'grass'); lot(b,-72.5,-56,30.5,132,'grass'); lot(b,-56,10,30.5,62,'rubber_green'); lot(b,10,13.5,30.5,62,'paving'); lot(b,13.5,72.5,58.5,62,'paving'); lot(b,-56,72.5,62,132,'grass')
            for x in(-9,9): b.box(x-.2,x+.2,-.1,-.04,-60,-30.5,'yellow','PathLine',nc=1)
            for s in(-1,1):
                P(b,s*26,-42,'F',flowerbed,18,4,('petal_yellow','orange','petal_red')); P(b,s*52,-42,'F',flowerbed,18,4,('petal_yellow','petal_pink','petal_blue'))
                for x in(40,66,88): P(b,s*x,-51,'F',tree,15,1)
                P(b,s*17,-50,'F',parkbench); P(b,s*30,-52,'F',parkbench)
                with b.group('FlagPole'): b.cyl(s*20,12,-37,.4,24,'steel',name='Pole',nc=1); b.box(s*20.2,s*27,18.6,23.2,-37.06,-36.94,('orange','teal')[s>0],'Flag',nc=1); b.cyl(s*23.6,20.9,-37,2.4,.2,'petal_yellow','z','FlagSun',nc=1)
            with b.group('BikeRack'):
                for i in range(7): b.box(56+i*2.2,56.3+i*2.2,-.1,3,-36,-33,'steel','Hoop',nc=1)
            # playground
            P(b,-40,50,'F',swings,3); P(b,-22,54,'F',slide); P(b,-6,46,'F',roundabout); P(b,-24,37,'F',sandpit); P(b,-46,37,'F',seesaw); P(b,-2,57,'L',parkbench); P(b,-52,56,'F',climb)
            for i in range(8): b.box(2.6+(1.4 if i in(2,5) else 0)*-.7,5+(1.4 if i in(2,5) else 0)*.7,-.1,-.05,33+i*2.4,35.2+i*2.4,('red','yellow','blue','lime')[i%4],'Hopscotch',nc=1)
            # football pitch 112 x 58
            with b.group('Pitch'):
                b.box(-52,68,-.1,-.02,68,128,'turf','Turf')
                for i in range(6): b.box(-52+20*i,-42+20*i,-.02,.0,68,128,'grass','Stripe',nc=1)
                for r in((-50,66,70,70.4),(-50,66,125.6,126),(-50,-49.6,70.4,125.6),(65.6,66,70.4,125.6),(7.8,8.2,70.4,125.6),(-50,-36,82,82.4),(-50,-36,113.6,114),(-36.4,-36,82,114),(52,66,82,82.4),(52,66,113.6,114),(52,52.4,82,114)): b.box(r[0],r[1],.0,.04,r[2],r[3],'line','PitchLine',nc=1)
                b.cyl(8,.02,98,16,.05,'line',name='Circle',nc=1); b.cyl(8,.03,98,15.2,.06,'turf',name='Circle',nc=1)
                P(b,-50,98,'R',goal); P(b,66,98,'L',goal); b.ball(8,1.1,98,2.2,'whiteboard',name='Football',use='football')
                for x in(-30,8,46): P(b,x,130.6,'F',parkbench)
            for z in(80,104,126): P(b,-66,z,'F',tree,17,1.2); P(b,88,z,'F',tree,16,1.1)
            P(b,-88,20,'F',tree,18,1.3); P(b,88,20,'F',tree,17,1.2); P(b,-88,-10,'F',tree,16,1.1); P(b,88,-10,'F',tree,16,1.1); P(b,-88,60,'F',tree,16,1.2)
            npc(b,-14,-44,'F','Karim','Principal',['Welcome to Sunrise School!','The bell rings every few minutes.','Lunch is in the canteen, on your left.'],'#2c3e5c','#2f3237')
            npc(b,-14,42,'L','Leo','Student',['Race you to the slide!','I can swing the highest.'],'#ee8a3c','#3f7fc4')
        # ---------------------------------------- outside walls
        dbl=dict(st='orange')
        with b.group('Walls'):
            win=dict(sto='brick_white')
            lowF=wins(-72,-42,3,7.4)+wins(-42,-12,3,7.4)+[(-3.1,6,9,'glass',dict(hinge=-1)),(3.1,6,9,'glass',dict(hinge=1)),(-9.4,3.6,10.4,'win',dict(sill=.6,div=1)),(9.4,3.6,10.4,'win',dict(sill=.6,div=1))]+wins(12,32,2,7.4)+wins(32,72,4,7.4)
            b.ext('x',-30,-72.45,72.45,lowF,-1,**win); b.ext('x',30,-72.45,13.55,wins(-72,-24,4,8)+wins(-10,14,2,5,6,10.6,gl='frost')+[(-17,5,9,'door',dict(st='orange',hinge=1))],1,**win)
            b.ext('z',-72,-29.55,29.55,wins(-29,-6,2,8)+[(0,5,9,'door',dict(st='orange'))]+wins(6,29,2,8),-1,**win); b.ext('z',72,-29.55,4.6,wins(-29,-6,2,8),1,**win)
            with b.at(0,14):
                b.ext('x',-30,-72.45,72.45,wins(-72,-40,3,7.8)+wins(-40,-12,3,7)+wins(-12,30,4,8.4,2.4)+wins(30,72,4,7.8),-1,**win); b.ext('x',30,-72.45,13.55,wins(-72,-46,2,9)+wins(-46,-24,2,8)+[(-17,8,11,'win',dict(sill=2))],1,**win)
                b.ext('z',-72,-29.55,29.55,wins(-29,-6,2,8)+[(0,6,10.6,'win')]+wins(6,29,2,8),-1,**win); b.ext('z',72,-29.55,4.6,wins(-29,-6,2,8),1,**win)
            # sports hall
            b.ext('z',72,4.6,58.45,wins(8,57,4,9,15,24)+[(50,6,9,'door',dict(st='orange'))],1,y1=27,**win); b.ext('x',58,13.55,71.55,wins(14,72,5,9,15,24),1,y1=27,**win); b.ext('z',14,30.45,57.55,[(36,6,9,'door',dict(st='orange',swing=-1))]+wins(42,57,1,9,15,24),-1,y1=27,**win)
            for y in(12.96,26.96): 
                b.box(-73,73,y,y+1,-31.05,-30.45,'white','Band'); b.box(-73.05,-72.45,y,y+1,-30.45,31,'white','Band'); b.box(72.45,73.05,y,y+1,-30.45,4.6 if y<13 else 59,'white','Band'); b.box(-72.45,13 if y<13 else 13.5,y,y+1,30.45,31.05,'white','Band')
            for i,x in enumerate((-72,-62,-52,-42,-32,-22,22,32,42,52,62,72)): b.box(x-.47,x+.47,0,29.6,-31.9,-30.5,('yellow','orange','red','pink','purple','blue','blue','teal','green','lime','yellow','orange')[i],'SunFin')
        flatroof(b,-72.6,72.6,-30.6,30.6,28,'brick_white',holes=[(13.4,80,30,40)]); flatroof(b,13.4,72.6,30.6,58.6,28,'brick_white')
        with b.group('RoofThings'):
            for x in(-50,-30,40): P(b,x,10,'F',acunit,y=28)
        # ---------------------------------------- entrance and clock tower
        with b.group('Entrance'):
            for s in(-1,1): b.box(s*12,s*15,0,34,-35,-30.5,'orange','Tower'); b.cyl(s*7,5.6,-39,.7,11.2,'white',name='CanopyPost')
            b.box(-15,15,34,36,-35.4,-30,'white','TowerTop'); b.box(-11.9,11.9,11.2,12.4,-40.4,-30.5,'orange','Canopy'); b.box(-11.6,11.6,11.05,11.2,-40,-31,'neon_white','CanopyLight',nc=1,light=[22,.8]); b.box(-12,12,29.7,34,-33.6,-30.5,'white','ClockWall')
            [b.box(x-.15,x+.15,12.4,13,-39.8,-39.4,'white','SignPost',nc=1) for x in(-9,-3,3,9)]
            with b.at(0,0,-39.4): lightbox(b,22.4,3.6,'SUNRISE SCHOOL',14.8,'#fff3cf','red'); b.box(-11.4,11.4,12.94,13.08,-.42,.06,'white','SignEdge',nc=1); b.box(-11.4,11.4,16.52,16.66,-.42,.06,'white','SignEdge',nc=1); [b.box(x-.4,x+.4,16.66,16.86,-.9,-.3,'neon_white','SignLamp',nc=1) for x in(-8,0,8)]
            with b.at(0,0,-33.6): b.cyl(0,31.9,-.1,3.8,.2,'dark','z','ClockRim',nc=1); b.cyl(0,31.9,-.22,3.4,.06,'whiteboard','z','ClockFace',nc=1,use='clock',ua=dict(Size=3.6))
            for i in range(7): 
                a=math.radians(180/8*(i+1)); 
                with b.at(0,36,-32.6): b.add([5.2*math.cos(a),5.2*math.sin(a),0],[.6,3,.5],'petal_yellow','Block',[[math.sin(a),math.cos(a),0],[-math.cos(a),math.sin(a),0],[0,0,1]],'SunRay',nc=1)
            b.cyl(0,36,-32.6,6,.6,'yellow','z','Sun',nc=1)
        # ---------------------------------------- ground floor
        with b.group('GroundFloor'):
            b.room('Entrance hall',-12,12,-30,-5,'terrazzo'); b.room('Corridor',-72,72,-5,5,'terrazzo'); b.room('Maths room',-72,-42,-30,-5,'ash'); b.room('English room',-42,-12,-30,-5,'ash'); b.room('School office',12,32,-30,-5,'carpet_teal'); b.room('Art room',32,72,-30,-5,'terrazzo')
            b.room('Canteen',-72,-24,5,30,'ctile_check'); b.room('Stairs',-24,-10,5,30,'terrazzo'); b.room('Girls restroom',-10,2,5,30,'ctile_blue'); b.room('Boys restroom',2,14,5,30,'ctile_mint'); b.room('Sports hall',14,72,5,58,'gymfloor')
            D=lambda c,**k:dict(st=c,**k)
            b.wall('x',-5,-71.55,71.55,[(-46,4.6,9,'door',D('yellow')),(-16,4.6,9,'door',D('red',hinge=1)),(0,16,11),(26,4.6,9,'door',D('blue')),(38,4.6,9,'door',D('teal'))],st='wall_warm')
            b.wall('x',5,-71.55,71.55,[(-54,8,10),(-34,6,10),(-17,11,11),(-6.5,4.4,9,'door',D('pink',swing=-1)),(10.5,4.4,9,'door',D('blue',swing=-1,hinge=1)),(28,7,9,'glass'),(58,7,9,'glass')],st='wall_warm',y1=13)
            for x in(-42,-12,12,32): b.wall('z',x,-29.55,-5.3)
            for x in(-24,-10,2): b.wall('z',x,5.3,29.55)
            b.wall('z',14,5.3,30.45,y1=27)
            for x in(-60,-44,-28,-12,4,20,36,52,66): b.downlight(x,0)
            # corridor: lockers, notice boards, clock
            for x,c in((-64,'yellow'),(-29.5,'red'),(47,'teal'),(60,'orange')): P(b,x,-5+E,'B',locker,6 if x!=-29.5 else 8,c)
            P(b,-44,5-E,'F',noticeboard,8); P(b,43,5-E,'F',noticeboard,10,k=2); P(b,-64,5-E,'F',noticeboard,6,k=3); P(b,69.5,0,'L',plant,5.5); P(b,20,5-E,'F',cooler)
            with b.at(-70,0,3.5,'R'): npc(b,0,0,'F','Zayn','Student',['Which class do you have next?','My locker is stuck again.'],'#8465b5','#2f3237')
            # entrance hall
            P(b,-8.8,-14,'R',reception,9,'teal','white','HELLO'); npc(b,-9.8,-14,'R','Dana','Receptionist',['Good morning! Sign in, please.','Classrooms are on both floors.','The library is upstairs.'],'#ee8a3c')
            P(b,12-E,-18,'L',sofa,8,'mustard','teal'); P(b,8.4,-18,'L',coffee,3.6,2); P(b,10,-27.6,'F',plant,6); P(b,-10,-27.6,'F',plant,6); P(b,0,-17,'F',rug,12,12,'mustard','teal'); P(b,12-E,-9,'L',noticeboard,5,k=1); b.downlight(-6,-18); b.downlight(6,-18)
            with b.group('SchoolBell'): b.cyl(-9.4,11,-5.5,1.5,.3,'red','z','Bell',nc=1,use='bell'); b.cyl(-9.4,11,-5.7,.5,.2,'gold','z','BellCap',nc=1)
            with b.group('TrophyCase'), b.at(-12+E,0,-25.5,'R'):
                b.box(-3,3,0,7,-1.4,0,'walnut','Case'); b.box(-2.8,2.8,2,6.8,-1.45,-1.4,'glass','Glass',nc=1)
                for i in range(6): x=-2.2+(i%3)*2.2; y=2.2+2.3*(i//3); b.box(x-.35,x+.35,y,y+.3,-1.7,-1.42,'dark',nc=1); b.cyl(x,y+.7,-1.56,.4,.8,'gold',name='Cup',nc=1); b.ball(x,y+1.2,-1.56,.55,'gold',name='Cup',nc=1)
            # classrooms
            with b.group('MathsRoom'):
                classroom(b,-72,-42,-30,-5,'yellow','Maths','L',3,4,pupils=[('Ali',['Seven times eight is fifty-six!','I love numbers.']),('Noor',['Shh, the teacher is talking.']),('Emma',['Can I borrow a pencil?'])]); npc(b,-65.6,-14,'R','Yousef','Maths teacher',['Look at the board and pick an answer.','Good maths needs practice.','Who can solve this one?'],'#3f7fc4')
                P(b,-42-E,-24,'L',books,8,7,W); b.downlight(-64,-17.5); b.downlight(-50,-17.5); P(b,-71,-7,'F',plant,4.5); P(b,-54,-5-E,'F',clock,10)
            with b.group('EnglishRoom'):
                classroom(b,-42,-12,-30,-5,'red','English','L',3,4,pupils=[('Hana',['I am writing a story about a flying cat.']),('Rami',['My favourite word is "marvellous".'])]); npc(b,-35.6,-14,'R','Sara','English teacher',['Today we write stories.','Read one page every night.'],'#d9485a')
                P(b,-12-E,-24,'L',books,8,7,W); b.downlight(-34,-17.5); b.downlight(-20,-17.5); P(b,-24,-5-E,'F',clock,10); P(b,-41,-7,'F',plant,4.5)
            # office and nurse
            with b.group('SchoolOffice'):
                P(b,20,-8.5,'F',lambda k:(desk(k,6,'walnut'))); P(b,32-E,-24,'L',books,7,8); P(b,16,-29.2,'B',sofa,6,'navy','mustard'); P(b,29,-14,'L',armchair,'mustard'); P(b,22,-20,'F',rug,10,9,'navy','sand'); b.downlight(22,-18); P(b,13.6,-22,'F',plant,5); P(b,12+E,-10,'R',art,3,3)
            with b.group('ArtRoom'):
                for i,(x,z,f) in enumerate(((42,-24,'B'),(49,-24,'B'),(56,-24,'B'),(63,-24,'B'),(68.6,-17,'L'),(68.6,-11,'L'))): P(b,x,z,f,easel,i)
                for x in(46,57): 
                    P(b,x,-13.6,'F',lambda k:(k.box(-3.6,3.6,2.4,2.6,-2,2,'oakw','PaintTable'),[k.box(s*3-.2,s*3+.2,0,2.4,-1.6,1.6,'dark','Leg') for s in(-1,1)],[k.cyl(-2.6+i*.75,2.85,(i%2)*1.2-.6,.5,.5,('red','yellow','blue','green','purple','orange','pink','teal')[i],name='PaintPot',nc=1) for i in range(8)]))
                    for q in(-2.2,0,2.2): P(b,x+q,-10.6,'F',lambda k:(k.cyl(0,1,0,.3,2,'steel',nc=1),k.seat(-.6,.6,1.9,2.1,-.6,.6,'orange'))) 
                P(b,58,-5-E,'F',vanity,8,2,'oakw'); P(b,68.6,-5-E,'F',books,5,7,W); P(b,32+E,-22,'R',noticeboard,10,4.2,4.4,2); npc(b,38,-17,'R','Lina','Art teacher',['Pick an easel and paint something wild!','There are no mistakes in art.'],'#8465b5','#f4c542')
                for x in(42,54,66): b.downlight(x,-17)
            # canteen
            with b.group('Canteen'):
                P(b,-24-E,17.6,'L',servery,18,'Pasta|Salad bowl|Fruit cup','School lunch'); npc(b,-27.6,17.6,'L','Omar','Chef',['Pasta day is the best day!','Fruit is free, take some.'],'#fafafa','#2f3237')
                for i in range(3):
                    for j in range(2): P(b,-64+i*10.6,11.5+j*11.5,'F',canteen,('orange','lime','teal')[(i+j)%3])
                P(b,-71.5,17,'R',vending); P(b,-71,28,'F',plant,5)
                for x in(-62,-48,-34): b.downlight(x,17.5)
                npc(b,-64+2.4,11.5+2.3,'F','Mia','Student',['The chips are gone already!','Sit with us!'],'#ee9ab4','#3f7fc4','sit',1.4)
            # restrooms
            for x0,n in((-10,'g'),(2,'b')):
                with b.group('Restroom'):
                    for i in range(2):
                        x=x0+3+i*5.4
                        with b.group('Stall'): P(b,x,29.5,'F',toilet); b.box(x+2.5,x+2.7,.6,8,24.4,29.5,'teal' if n=='b' else 'pink','Partition') if i==0 else None; b.box(x-2.5,x-1.7,.6,8,24.2,24.4,'white','Partition'); b.box(x+1.7,x+2.5,.6,8,24.2,24.4,'white','Partition')
                    P(b,x0+E if n=='g' else x0+12-E,16,'R' if n=='g' else 'L',vanity,9,3); b.downlight(x0+6,12); b.downlight(x0+6,22,b=.6)
            b.sign(-6.5,10.2,4.7,3.6,1,'GIRLS',st='pink',color='#ffffff'); b.sign(10.5,10.2,4.7,3.4,1,'BOYS',st='blue',color='#ffffff'); b.sign(-44,11.9,4.7,8,1.2,'CANTEEN',st='orange',color='#ffffff'); b.sign(43,10.8,4.7,10,1.2,'SPORTS HALL',st='teal',color='#ffffff')
            for x,t,c in((-46,'MATHS','yellow'),(-16,'ENGLISH','red'),(26,'OFFICE','blue'),(38,'ART','teal')):
                with b.at(x,0,-4.7,'B'): b.sign(0,9.9,0,4.4,1,t,st=c,color='#ffffff' if c!='yellow' else '#3a2c10')
            # stairs up
            hole=switchback(b,-23.6,-10.4,8.2); b.downlight(-17,7,y=13)
        # ---------------------------------------- sports hall
        with b.group('SportsHall'):
            b.box(14.4,71.6,27-.4,27-.1,5.3,57.6,'ceiling','HallCeiling')
            for r in((18,68,12,12.3),(18,68,50.7,51),(18,18.3,12.3,50.7),(67.7,68,12.3,50.7),(42.85,43.15,12.3,50.7)): b.box(r[0],r[1],0,.03,r[2],r[3],'line','CourtLine',nc=1)
            b.cyl(43,.015,31.5,12,.04,'line',name='CourtCircle',nc=1); b.cyl(43,.02,31.5,11.4,.05,'teal',name='CourtCircle',nc=1)
            for x,f in((14.3,'R'),(71.55,'L')): P(b,x,31.5,f,hoop)
            P(b,24,5+E,'B',ballrack); P(b,40,5+E,'B',ballrack); b.box(15,24,0,.6,54,57,'blue','Mat'); b.box(15,24,.6,1.2,54.4,57,'red','Mat')
            for i in range(3):                                      # benches to watch from
                b.box(28,64,1.2*i,1.2*(i+1),51.8+2.6*i,57.5,'oakw','Stand')
                for k in range(6): b.seat(28.4+6*k,33.6+6*k,1.2*(i+1),1.2*(i+1)+.12,52+2.6*i+.4,52+2.6*i+2.2,('orange','teal','yellow')[i],'StandSeat')
            for x in(26,43,60):
                for z in(18,44): b.box(x-2.5,x+2.5,26.4,26.6,z-1,z+1,'neon_white','HallLight',nc=1,light=[46,.9])
            with b.at(43,0,57.5): b.sign(0,12.6,0,13,2.6,'HOME 0  :  0 GUESTS',st='dark',color='#ffd75e',name='ScoreBoard'); b.parts[-1].update(use='score')
            P(b,71.5,20,'L',lambda k:k.box(-7,7,0,16,-.3,0,'plaster_blue','ClimbWall')); [b.truss(70.2,15+i*5,0,14,'orange') for i in range(3)]
            npc(b,20,24,'R','Adam','Coach',['Grab a ball and shoot some hoops!','Drink water after training.'],'#cf4a3d','#2f3237')
        # ---------------------------------------- first floor
        with b.group('FirstFloor'), b.at(0,14,0):
            b.slab(-71.55,71.55,-29.55,5,[]); b.slab(-71.55,13.7,5,29.55,[hole])
            b.room('Upper corridor',-72,72,-5,5,'terrazzo'); b.room('Science lab',-72,-40,-30,-5,'ctile'); b.room('History room',-40,-12,-30,-5,'ash'); b.room('Library',-12,30,-30,-5,'carpet_green'); b.room('Music room',30,72,-30,-5,'walnut_floor'); b.room('Computer room',-72,-46,5,30,'carpet_teal'); b.room('Staff room',-46,-24,5,30,'walnut_floor'); b.room('Stairs',-24,-10,5,30,'terrazzo',holes=[hole],rec=False); b.room('Space room',-10,14,5,30,'carpet_navy')
            b.wall('x',-5,-71.55,71.55,[(-45,4.6,9,'door',dict(st='green')),(-17,4.6,9,'door',dict(st='orange',hinge=1)),(9,10,10),(36,4.6,9,'door',dict(st='purple'))],st='wall_warm')
            b.wall('x',5,-71.55,71.55,[(-51,4.6,9,'door',dict(st='blue')),(-29,4.6,9,'door',dict(st='teal')),(-17,11,11),(2,4.6,9,'door',dict(st='navyp'))],st='wall_warm')
            for x in(-40,-12,30): b.wall('z',x,-29.55,-5.3)
            for x in(-46,-24,-10): b.wall('z',x,5.3,29.55)
            for x in(-60,-44,-28,-12,4,20,36,52,66): b.downlight(x,0)
            for x,t,c in((-45,'SCIENCE','green'),(-17,'HISTORY','orange'),(36,'MUSIC','purple')):
                with b.at(x,0,-4.7,'B'): b.sign(0,9.9,0,4.6,1,t,st=c,color='#ffffff')
            for x,t,c in((-51,'COMPUTERS','blue'),(-29,'STAFF','teal'),(2,'SPACE','navyp')): b.sign(x,9.9,4.7,5.4,1,t,st=c,color='#ffffff')
            with b.at(9,0,-4.7,'B'): b.sign(0,11,0,9,1.3,'LIBRARY',st='green',color='#ffffff')
            for x,c in((-60,'green'),(-28,'orange'),(48,'purple'),(60,'blue')): P(b,x,-5+E,'B',locker,6,c)
            for x in(26,44,62): P(b,x,5-E,'F',noticeboard,9,4,4,x%5)
            P(b,70.6,0,'L',plant,5); P(b,18,2.6,'F',parkbench)
            with b.group('ScienceLab'):
                P(b,-72+E,-17.5,'R',board,11,'Science')
                for x in(-56,-47):
                    for z in(-23.6,-13.4): P(b,x,z,'F',labbench,2)
                P(b,-40-E,-22,'L',books,9,8,'white'); npc(b,-66,-12,'R','Hana','Science teacher',['Mix the colours and see what happens!','Goggles on, everyone.'],'#fafafa','#3a9a98')
                with b.group('Skeleton'), b.at(-69.4,0,-7.4,'F'): b.cyl(0,.15,0,1.6,.3,'dark',name='Stand'); b.box(-.08,.08,.3,5,-.06,.06,'whiteboard','Bone',nc=1); b.ball(0,5.4,0,.95,'whiteboard',name='Skull',nc=1); [b.box(-.55,.55,3.2+.32*i,3.36+.32*i,-.25,.2,'whiteboard','Rib',nc=1) for i in range(4)]; [b.box(s*.18,s*.32,.4,2.6,-.06,.06,'whiteboard','Bone',nc=1) for s in(-1,1)]; [b.box(s*.62,s*.75,2.2,4.4,-.06,.06,'whiteboard','Bone',nc=1) for s in(-1,1)]; b.box(-.45,.45,2.5,2.8,-.2,.2,'whiteboard','Bone',nc=1)
                b.downlight(-62,-17.5); b.downlight(-48,-17.5); P(b,-53,-5-E,'F',clock,10)
            with b.group('HistoryRoom'):
                classroom(b,-40,-12,-30,-5,'orange','History','L',3,3); P(b,-12-E,-12,'L',books,7,7,W); P(b,-13.6,-26,'L',lambda k:(k.cyl(0,1.2,0,1.8,2.4,'walnut'),globe(k,2.4))); b.downlight(-32,-17.5); b.downlight(-19,-17.5); npc(b,-33.6,-14,'R','Rami','History teacher',['Long ago, this city was a small village.','Every street has a story.'],'#7a5238')
            with b.group('Library'):
                for x in(-6,2.6):
                    for f in 'FB': P(b,x,-22,f,books,7,8,W)
                P(b,30-E,-24,'L',books,10,9,W); P(b,30-E,-12,'L',books,10,9,W); P(b,-12+E,-24,'R',books,10,9,W); P(b,12,-14,'F',dining,3,'sage','oakw','black'); P(b,22,-22,'F',rug,12,12,'mustard','sage'); P(b,24,-27.6,'B',armchair,'mustard'); P(b,18.6,-27.6,'B',armchair,'sage'); P(b,24,-17,'F',armchair,'clay'); P(b,-6,-9,'R',reception,8,'oakw','white'); npc(b,-7,-9,'R','Layla','Librarian',['Shhh! People are reading.','Try the story about the lonely lift.'],'#5aa469')
                P(b,12,-14,'F',pendant,3,2.6,4); 
                for x in(-6,8,22): b.downlight(x,-19)
            with b.group('MusicRoom'):
                P(b,38,-21,'R',piano); P(b,52,-26,'B',drums); P(b,60,-28,'B',xylophone); P(b,68,-28.6,'B',xylophone,8); P(b,72-.6,-14,'L',board,9,'Music')
                for i in range(6):
                    a=i*.42-1.05; x,z=53+7*math.sin(a),-15+3.4*math.cos(a)
                    with b.at(x,0,z): schair(b,'purple')
                P(b,33,-7,'F',plant,5); P(b,30+E,-12,'R',slats,9,10); npc(b,46,-20,'F','Noor','Music teacher',['Every key makes a note. Click them!','One, two, three, play!'],'#8465b5')
                for x in(40,52,64): b.downlight(x,-17)
            with b.group('ComputerRoom'):
                for z,f in((29.5,'F'),(5+E,'B')):
                    for i in range(4 if z>20 else 3): P(b,-68+i*5.9 if z>20 else -68.4+i*5.6,z,f,workdesk,'white','blue')
                P(b,-72+E,17.5,'R',board,10,'Computers'); b.downlight(-64,17.5); b.downlight(-52,17.5); P(b,-46-E,17.5,'L',noticeboard,8)
            with b.group('StaffRoom'):
                P(b,-24-E,19,'L',kitchen,11,'teal','white','oakw'); P(b,-39,29.5,'F',sofa,8,'cream','teal'); P(b,-39,23.8,'F',coffee); P(b,-38,12,'F',dining,2,'mustard','oakw','black'); P(b,-46+E,20,'R',tv,8); P(b,-32,28,'F',plant,5); b.downlight(-38,12); b.downlight(-36,24); npc(b,-31,24,'L','Emma','Teacher',['Is it break time yet?','The coffee here is actually good.'],'#c99a3f')
            with b.group('SpaceRoom'):
                b.box(-9.6,13.6,12.6,12.9,5.4,29.4,'navyp','NightCeiling'); 
                for i in range(46): b.ball(R.uniform(-9,13),12.5,R.uniform(6,29),R.uniform(.12,.3),'neon_white',name='Star',nc=1)
                P(b,2,16,'F',lambda k:globe(k,0,4)); 
                for i,(d,c,rr) in enumerate(((1.2,'orange',6),(1.8,'petal_red',7.4),(2.4,'bread',8.6),(1.5,'petal_blue',9.4))): a=i*1.7+.4; b.ball(2+rr*math.cos(a),8.6+i*.5,17+rr*math.sin(a),d,c,name='Planet',nc=1); b.box(2+rr*math.cos(a)-.02,2+rr*math.cos(a)+.02,8.6+i*.5,12.6,17+rr*math.sin(a)-.02,17+rr*math.sin(a)+.02,'steel','Wire',nc=1)
                P(b,2,29.4,'F',board,12,'Space'); [P(b,x,20.6,'B',schair,'blue') for x in(-6,-3,7,10)]; b.box(-9.6,13.6,.02,.1,5.4,5.6,'neon_blue','Glow',nc=1,light=[26,.8])
            b.downlight(-17,7)
if __name__=='__main__':
    b=Kit(); school(b); b.finish(); b.dump('out/school.json'); print(len(b.parts),b.warn)
