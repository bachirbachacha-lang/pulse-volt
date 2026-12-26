"""python3 gates_view.py : all entrance gates in a row, to look at"""
from bayprops import *
from kit import Kit
import gates
b=Kit(); b.box(-150,150,-1,0,-40,60,'paving','Ground'); c=[len(b.parts)]
for x,f,k in((-120,gates.raceway,{}),(-84,gates.farmyard,{}),(-52,gates.splash,{}),(-16,gates.seaside,{}),(20,gates.funfair,{}),(56,gates.wildlife,{}),(90,gates.seaside,dict(w=17.6,h=9.6,text='ISLAND BOAT TOUR',c='coral',wheel=False))):
    with b.group(f.__name__),b.at(x,0,0): f(b,**k)
    c.append(len(b.parts))
b.start=(0,-30); b.dump('out/gatesview.json'); print([q-p for p,q in zip(c,c[1:])])
