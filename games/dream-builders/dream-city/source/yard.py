"""python3 yard.py : a yard with one of everything new, to look at"""
from houses import *
from bayprops import *
from kit import Kit
b=Kit(); b.box(-60,60,-1,0,-40,40,'grass','Ground')
for i,k in enumerate(('round','wide','tall','round')): P(b,-50+13*i,12,'F',tree,(15,16,18,14)[i],1+.1*i,None,k)
P(b,4,14,'F',palm,16,1); P(b,18,14,'F',palm2,16,1); P(b,31,14,'F',cypress,12); P(b,43,14,'F',pine,18)
for i,c in enumerate((None,'petal_pink','petal_yellow')): P(b,-48+7*i,-3,'F',bush,1.2,c)
P(b,-22,-4,'F',flowerbed,10,3.4); P(b,-6,-4,'F',lambda k:hedge(k,-6,6,4,1.6)); P(b,8,-4,'F',planter,7)
for i,k in enumerate(('big','palm','sword','fern')): P(b,16+4*i,-4,'F',plant,4.5+i*.5,'marble',k)
P(b,38,-3,'F',boulder,7); [tuft(b,30+2*i,0,-8,1.2) for i in range(4)]; reeds(b,48,0,-4)
b.start=(0,-30); b.dump('out/yard.json'); print(len(b.parts))
