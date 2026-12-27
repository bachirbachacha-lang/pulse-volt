"""python3 shop.py : one of every shop, school and street thing, to look at"""
from props import *
from kit import Kit
from common import P
b=Kit(); b.box(-70,70,-1,0,-40,40,'oak','Ground'); b.box(-70,70,0,13,8,8.6,'wall','Wall')
P(b,-60,7.9,'F',cafecounter); P(b,-46,-6,'F',ctable,2,'cognac','oakw',2.8,'black',0); P(b,-52,-6,'F',ctable,2,'teal','oakw',2.8,'black',1); P(b,-60,-6,'F',booth); P(b,-40,4,'F',gondola); P(b,-29,7.9,'F',vending); P(b,-34,-5,'F',rack); P(b,-28,-5,'F',mannequin,'red','navyp','mustard'); P(b,-40,-6,'F',lambda k:crate(k,0,0,'red'))
P(b,-20,7.9,'F',workdesk); P(b,-10,7.9,'F',board); P(b,-12,-2,'F',sdesk); P(b,-8,-2,'F',sdesk,'teal',1); P(b,-2,7.9,'F',locker); P(b,-1,-3,'F',labbench); P(b,8,7.9,'F',noticeboard); P(b,14,7.9,'F',ballrack); P(b,-20,-4,'F',globe)
P(b,22,0,'F',roundtable); P(b,31,0,'F',cake); P(b,38,4,'F',flowerarch); P(b,48,7,'F',busstop); P(b,48,-6,'F',parkbench); P(b,55,-6,'F',bin); P(b,60,6,'F',bbq); P(b,40,-4,'F',letterbox); P(b,63,-2,'F',firepit); P(b,58,0,'F',streetlamp)
b.start=(0,-30); b.dump('out/shop.json'); print(len(b.parts))
import collections; print(collections.Counter(p['path'].split('/')[0] for p in b.parts).most_common(60))
