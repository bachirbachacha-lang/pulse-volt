"""camera positions per building: eye, target, lens, clip box, mode"""
S={}
S['props']={'a':((-60,26,-62),(-45,0,-14),28,None,'day'),'b':((40,26,-62),(45,0,-14),28,None,'day'),'c':((-50,24,-10),(-45,2,34),26,None,'day'),'d':((45,24,-10),(48,2,40),26,None,'day')}
S['school']={'front':((-78,30,-92),(8,10,-10),26,None,'day'),'back':((-96,40,24),(24,2,84),22,None,'day'),
 'class':((-43.5,9.5,-6.5),(-66,4,-22),15,(-73,-41,-1,13.9,-31,-4),'in'),'lab':((-41.5,24,-6.5),(-64,18,-24),15,(-73,-39,13,27.9,-31,-4),'in'),
 'library':((-10.5,24,-6.5),(20,17,-26),15,(-13,31,13,27.9,-31,-4),'in'),'hall':((16.5,14,55),(56,5,16),15,(13,73,-1,27.2,4,59),'in'),
 'canteen':((-70,10,7),(-36,3,24),15,(-73,-23,-1,13.9,4,31),'in'),'music':((32,24,-6.5),(58,17,-27),15,(29,73,13,27.9,-31,-4),'in'),
 'art':((34,10,-6.5),(58,3,-26),15,(31,73,-1,13.9,-31,-4),'in'),'space':((-8.5,24,6.5),(6,18,28),15,(-11,15,13,27.9,4,31),'in'),'entry':((10.5,10,-28),(-8,4,-6),15,(-13,13,-1,13.9,-31,6),'in')}
S['villa']={'front':((-38,20,-34),(2,8,34),26,None,'day'),'back':((38,24,112),(-6,3,60),24,None,'day'),'living':((-9.5,8.6,42),(-24,3.4,28),15,(-29,-1,-1,11.9,23,62),'in'),'kitchen':((-3.4,8.6,58),(-22,3,47),15,(-29,-1,-1,11.9,43,61),'in'),'master':((-9.4,20.6,42.6),(-24,15,28),15,(-29,3,11,23.9,17,45),'in')}
S['family']={'front':((-34,20,-32),(2,10,34),27,None,'day'),'back':((40,26,112),(-2,6,56),24,None,'day'),'living':((-6,8.6,42.6),(-20,3,27),15,(-23,8,-1,11.9,23,61),'in'),'kitchen':((8.4,8.8,58.6),(20,3,41),15,(6,23,-1,11.9,23,61),'in')}
S['cottage']={'front':((-32,16,-26),(0,7,34),27,None,'day'),'back':((-34,24,104),(2,4,56),24,None,'day'),'living':((2.6,8.8,50.6),(-13,3,30),15,(-17,17,-1,11.9,25,53),'in')}
S['courtyard']={'front':((-40,26,-36),(2,6,44),26,None,'day'),'top':((36,58,-14),(-2,2,50),24,None,'day'),'yard':((8.6,9,41),(-8,3,58),15,(-27,27,-1,11.0,19,77),'day'),'majlis':((-7.4,8.8,34.6),(-22,2,24),15,(-27,7,-1,11.0,19,37),'in')}
S['townrow']={'front':((-36,18,-30),(4,11,30),26,None,'day'),'living':((3,9,36.6),(-9,3,20),15,(-10.4,10.4,-1,10.99,15,51),'in')}
S['cabin']={'front':((-34,16,-24),(2,8,34),26,None,'day'),'living':((4.4,9,26),(-12,3,42),15,(-15,17,-1,11.05,23,47),'in')}
S['office']={'front':((-92,44,-120),(0,44,-8),26,None,'day'),'lobby':((34,11,-30.5),(-12,3,-8),16,(-37,37,-1,13.0,-33,5),'in'),'games':((33.5,24.5,-8.6),(1,15.5,-25.5),16,(-37,37,13,27.0,-33,5),'in'),'news':((-34,38,-30),(-16,31,-4),16,(-37,37,27,41.0,-33,5),'in'),'hq':((34,66.6,2),(-6,58,-20),16,(-37,37,55,69.0,-33,5),'in'),'board':((-9,80.6,-4.4),(-28,73,-26),16,(-37,37,69,83.0,-33,5),'in'),'roof':((44,112,-50),(0,86,-8),22,None,'day'),'arch':((34,52.6,2),(-8,44,-18),16,(-37,37,41,55.0,-33,5),'in')}

for _n,_w,_d in(('coffeeshop',30,40),('bakery',26,36),('pizzeria',28,38),('bookshop',26,36),('clothes',28,38),('toyshop',26,36),('florist',26,36),('icecream',26,36)):
    _h=_w/2; S[_n]={'front':((-24,15,-36),(0,12,4),26,None,'day'),'in':((_h-1.4,10,1.4),(-_h*.62,2.6,_d*.62),14,(-_h-.4,_h+.4,-1,13.0,-.4,_d+.4),'in'),'up':((_h-1.4,24.5,1.4),(-_h*.7,17,_d*.6),14,(-_h-.4,_h+.4,13,27.0,-.4,_d+.4),'in'),'roof':((26,36,-22),(-3,14,20),24,None,'day')}

S['rosehall']={'front':((-44,18,-52),(0,9,6),24,None,'day'),'in':((33,14,17),(-14,3,46),14,(-37,37,-1,17.9,-.5,57),'in'),'garden':((-26,16,60),(4,4,112),20,(-60,60,-2,60,57,150),'day')}
S['cinema']={'front':((-40,14,-52),(0,14,0),24,None,'dusk'),'in':((-2,20,27),(-20,5,62),15,(-37,37,-1,25.8,22.6,66),'day'),'lobby':((33,11,2),(-8,4,20),15,(-37,37,-1,13.0,-.5,23),'in')}
S['supermarket']={'front':((-44,16,-40),(0,8,8),24,None,'day'),'in':((28,13,2),(-12,2,30),15,(-31,31,-1,14.9,-.5,53),'in')}
S['drivethrough']={'front':((38,20,-34),(-1,8,12),24,None,'day'),'in':((-14.6,10.6,1.6),(6,3,28),15,(-17,17,-1,13.0,-.5,35),'in')}
S['clinic']={'front':((-40,16,-34),(0,7,8),24,None,'day'),'in':((28.6,10.6,1.4),(-10,3,14),15,(-31,31,-1,13.0,-.5,45),'in'),'ward':((28.6,10.6,23),(8,2,42),15,(-31,31,-1,13.0,21,45),'in')}
S['firestation']={'front':((-46,18,-44),(-4,9,6),24,None,'day'),'in':((-1.6,12.6,42),(-18,3,8),15,(-31,0.4,-1,14.0,-.5,45),'in'),'gear':((2,10.6,23.4),(20,2,40),15,(-1,31,-1,13.0,21,45),'in')}
S['patrol']={'front':((-34,14,-34),(0,7,6),24,None,'day'),'in':((22,10.6,1.6),(-8,3,14),15,(-25,25,-1,13.0,-.5,39),'in')}
S['vehicles']={'a':((-40,13,-46),(-20,1,-14),30,None,'day'),'b':((44,14,-46),(24,1,-14),30,None,'day'),'c':((-30,16,-14),(0,3,20),26,None,'day'),'d':((34,14,46),(10,3,16),26,None,'day')}

S['city']={'all':((-430,380,-860),(10,0,-130),26,None,'day'),'north':((330,190,-60),(-40,10,170),24,None,'day'),'square':((0,26,-88),(0,6,-190),22,None,'day'),'square_eve':((-40,9,-120),(14,8,-214),20,None,'dusk'),
 'park':((-130,46,118),(-226,0,210),22,None,'day'),'fair':((112,40,110),(226,16,216),22,None,'day'),'avenue':((-150,16,-92),(20,14,-86),22,None,'day'),'suburb':((-134,60,-560),(40,0,-450),22,None,'day'),
 'west':((-104,60,-300),(-216,6,-190),22,None,'day'),'east':((112,54,-330),(196,6,-190),22,None,'day'),'top':((4,1150,-146),(4,0,-144),34,None,'day'),'hall':((120,40,-70),(230,6,20),22,None,'day')}

# pictures for the owner: the same rooms with their ceilings on, bright enough to see everything
for _n,_q in S.items():
    for _k in list(_q):
        _e,_t,_l,_c,_m=_q[_k]
        if _m=='in' and _c:
            _f=round((_c[2]+1)/14)*14 if _n not in('rosehall','supermarket') else 0
            _q['r_'+_k]=(_e,_t,_l,(_c[0],_c[1],_c[2],{'rosehall':19,'supermarket':17,'courtyard':12.6}.get(_n,_f+14.45),_c[4],_c[5]),'room')
S['cinema']['r_in']=((27.5,15.2,26.2),(16.2,8.2,62),18,(-37,37,-1,27.5,22.6,66),'film')
S['firestation']['r_in']=((-1.6,12.6,42),(-18,3,8),15,(-31,0.4,-1,16.5,-.5,45),'room')
S['school']['r_hall']=((16.5,14,55),(56,5,16),15,(13,73,-1,29.5,4,59),'room')
S['tower']={'film':((33,120.6,-32),(54,117,-20),16,(29,57,111,126,-37,-11),'room'),'pool':((-34,137,-33),(-46,126,22),15,(-70,70,100,152,-40,40),'day'),'front':((-150,34,-205),(4,74,0),27,None,'day')}

S['city']['eve1']=((3,12.5,-218),(0,22,-112),17,None,'dusk'); S['city']['eve2']=((-30,15,-212),(6,24,-100),17,None,'dusk')

# the picture sheet: building, shot, words under the picture
SHEET=[('city','all','The whole city'),('city','square','Old Town'),('city','eve1','Old Town in the evening'),('city','fair','Sunny Fair'),
 ('city','park','Sunset Park'),('school','front','Sunrise School'),('school','r_class','Classroom with quiz board'),('school','r_lab','Science lab'),
 ('school','r_hall','Sports hall'),('office','front','Skyline Offices'),('office','r_news','TV news studio'),('office','r_games','Game studio'),
 ('coffeeshop','r_in','Bean and Dream coffee shop'),('bakery','r_in','Golden Crumb bakery'),('toyshop','r_in','Toy Rocket toy shop'),('supermarket','r_in','Fresh Basket supermarket'),
 ('villa','back','Palm Villa'),('villa','r_living','Villa living room'),('courtyard','front','Courtyard House'),('courtyard','r_majlis','Majlis'),
 ('family','front','Family House'),('townrow','front','Town Houses'),('cabin','front','Pine Cabin'),('rosehall','r_in','Rose Hall: parties'),
 ('rosehall','garden','Rose Hall garden'),('cinema','front','Starlight Cinema'),('cinema','r_in','Cinema with a real film'),('firestation','r_gear','Fire station with pole'),
 ('vehicles','b','21 cars to drive'),('tower','pool','Dream Tower: real pool'),('screens','tv','10 TV shows, and computers'),('screens','games','3 arcade games')]
