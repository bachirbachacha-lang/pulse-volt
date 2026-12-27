"""python3 zoo.py : one of every animal, to look at"""
from beasts import *
from common import *
from kit import Kit
import collections
b=Kit(); b.box(-40,60,-1.1,-.02,-30,40,'turf','Ground')
L=[(giraffe,-20,8),(elephant,-9,8),(lambda k:elephant(k,'Bo',.5),-2,6),(zebra,4,6),(lambda k:zebra(k,'Caramel',2,11,'fur_brown','fur_black','Pony'),9,6),(lion,15,6),(lambda k:lion(k,'Lara',False),21,6),(lambda k:lion(k,'Nala',False,.55),25,6),(cow,31,6),(camel,38,6),
 (penguin,-22,-6),(flamingo,-18,-6),(monkey,-14,-6),(sheep,-9,-6),(lambda k:sheep(k,'M',st='fur_black'),-5,-6),(goat,-1,-6),(rabbit,3,-6),(lambda k:rabbit(k,'C','fur_brown'),5,-6),(chicken,7.4,-6),(lambda k:chicken(k,'K',2,'fur_brown'),9.4,-6),(tortoise,12.4,-6),(puppy,16,-6),(lambda k:puppy(k,'P','fur_black','fur_grey'),18,-6),(lambda k:puppy(k,'Luna','fur_grey','fur_white',kind='Kitten'),20,-6),(lambda k:puppy(k,'Simsim','orange','fur_white',kind='Kitten'),22,-6),(parrot,24,-6),(lambda k:parrot(k,'Sky','aqua'),25.6,-6),(lambda k:swimmer(k,0),29,-6)]
for f,x,z in L:
    n=len(b.parts); b.lite=0
    with b.at(x,0 if f!=L[-1][0] else 1.5,z,turn=20): f(b)
    print(getattr(f,'__name__','?'),len(b.parts)-n,end='  ')
b.start=(0,-20); b.dump('out/zoo.json'); print(len(b.parts))
