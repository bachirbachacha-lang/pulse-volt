"""python3 things2.py : the playground, sport, music and office things, to look at"""
from props import *
from kit import Kit
from common import P
import collections
b=Kit(); b.box(-90,90,-1,0,-40,40,'oak','Ground'); b.box(-90,90,0,13,8,8.6,'wall','Wall')
P(b,-80,2,'F',swings,3); P(b,-62,4,'F',slide); P(b,-48,0,'F',roundabout); P(b,-34,1,'F',climb); P(b,-12,0,'F',sandpit); P(b,0,0,'F',seesaw)
P(b,10,7.9,'F',hoop); P(b,18,4,'F',hoop,9.4,False); P(b,30,4,'F',goal)
P(b,42,4,'F',easel,1); P(b,46,4,'F',easel,2); P(b,52,4,'F',drums); P(b,58,4,'F',xylophone); P(b,64,7.9,'F',aquarium); P(b,74,7.9,'F',servery)
P(b,-80,-24,'F',cooler); P(b,-76,-24,'F',printer); P(b,-68,-24,'B',reception,10,'walnut','marble','WELCOME'); P(b,-52,-24,'F',dj); P(b,-34,-24,'F',dancefloor); P(b,-18,-24,'F',signpost,[('PARK',20),('SCHOOL',-30),('BEACH',80)])
for i,(n,k) in enumerate((('tdesk',tdesk),('canteen',canteen))): P(b,-8+10*i,-24,'F',k)
b.start=(0,-30); b.dump('out/things2.json'); print(len(b.parts)); print(collections.Counter(p['path'].split('/')[0] for p in b.parts).most_common(60))
