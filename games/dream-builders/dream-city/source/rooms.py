"""python3 rooms.py : one of every piece of furniture, to look at"""
from props import *
from kit import Kit
from common import P
b=Kit(); b.box(-60,60,-1,0,-40,40,'walnut_floor','Ground'); b.box(-60,60,0,13,8,8.6,'wall','Wall')
P(b,-50,7.9,'F',sofa); P(b,-37,7.9,'F',lsofa); P(b,-26,7.9,'F',armchair); P(b,-36,0,'F',coffee); P(b,-14,7.9,'F',tv); P(b,0,7.9,'F',bed); P(b,5.4,7.9,'F',night); P(b,13,7.9,'F',wardrobe); P(b,24,7.9,'F',kitchen); P(b,24,-1,'F',island); P(b,36,7.9,'F',vanity); P(b,41,7.9,'F',toilet); P(b,45,7.9,'F',shower); P(b,53,3,'F',tub)
P(b,-50,-4,'F',desk); P(b,-36,-8,'F',dining); P(b,-20,-6,'F',chair); P(b,-14,-4,'F',books); P(b,-6,-4,'F',washer); P(b,1,-4,'F',console); P(b,10,-4,'F',fireplace,9,9); P(b,36,-4,'F',lounger); P(b,42,-6,'F',parasol); P(b,-26,-3,'F',lamp); [P(b,-50+5*i,7.95,'F',art,4,3,y=2) for i in range(6)]
b.start=(0,-30); b.dump('out/rooms.json'); print(len(b.parts))
import collections; print(collections.Counter(p['path'].split('/')[0] for p in b.parts).most_common(60))
