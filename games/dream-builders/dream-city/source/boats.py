"""python3 boats.py : one of every boat and flying thing, to look at"""
from bayprops import *
from craft import *
from kit import Kit
b=Kit(); b.box(-80,80,-1.2,-1,-60,80,'water_deep','Water'); b.box(-80,80,-6,-5,-60,80,'asphalt','Ground')
P(b,-60,0,'F',boat); P(b,-45,0,'F',boat,'speed','paint_blue','whiteboard','leather'); P(b,-28,0,'F',boat,'fish','paint_white','aqua'); P(b,-14,0,'F',boat,'jet','coral','paint_white'); P(b,-8,0,'F',boat,'jet','aqua','paint_white'); P(b,60,0,'F',tourboat)
P(b,0,40,'F',plane); P(b,62,55,'F',heli); P(b,8,0,'F',dolphin,0); 
with b.at(14,4,0): gull(b,0)
with b.at(20,0,0): crewman(b,0,0,0)
b.start=(0,-30); b.dump('out/boats.json'); import collections; print(len(b.parts),collections.Counter(p['path'].split('/')[0] for p in b.parts))
