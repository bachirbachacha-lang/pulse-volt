"""python3 boats2.py : train cars and karts, to look at"""
from bayprops import *
from train import traincar
from sport import kart
from kit import Kit
b=Kit(); b.box(-60,60,-4,-3.6,-60,60,'asphalt','Ground')
for i,e in((0,-1),(1,0),(2,1)):
    with b.at(0,0,-24+24*i): n=len(b.parts); traincar(b,e,('aqua','coral','aqua')[i]); print('car',len(b.parts)-n)
for i,c in enumerate(('paint_red','aqua','petal_yellow')):
    with b.at(14+8*i,-3.6,-28,turn=20): n=len(b.parts); kart(b,c,i+1); print('kart',len(b.parts)-n)
b.start=(0,-50); b.dump('out/boats2.json')
