"""python3 things3.py : seaside, mall and school things, to look at"""
from bayprops import *
from kit import Kit
import collections
b=Kit(); b.box(-90,90,-1,0,-40,60,'paving','Ground'); b.box(-90,90,0,14,8,8.6,'wall','Wall')
P(b,-80,0,'F',sunset); P(b,-64,2,'F',hut,12,8,'COCO HUT','Coconut juice|Mango juice|Ice cream','Beach hut','teal',('Kai','Juice maker',['Hi!'],'#5a3826','#e8b84a')); P(b,-48,7.9,'F',stall); P(b,-32,0,'F',telescope); P(b,-26,0,'F',lifebuoy); P(b,-14,0,'F',lambda k:rail2(k,'x',0,-8,8))
P(b,4,0,'F',escalator,5,12); P(b,20,7.9,'F',lift,1,5,'Test'); P(b,36,0,'F',canteen); P(b,46,0,'F',tdesk); P(b,46,-14,'F',canteen); P(b,60,0,'F',parasol)
b.start=(0,-30); b.dump('out/things3.json'); print(len(b.parts)); print(collections.Counter(p['path'].split('/')[0] for p in b.parts).most_common(60))
