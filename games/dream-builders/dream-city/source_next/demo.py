from props import *
def demo(b):
    b.start=(0,-40)
    with b.group('Demo'):
        b.box(-90,90,-1,0,-50,50,'grass','Ground')
        L=[lambda:sdesk(b),lambda:tdesk(b),lambda:board(b),lambda:locker(b),lambda:canteen(b),lambda:labbench(b),lambda:easel(b),lambda:drums(b),lambda:xylophone(b),lambda:globe(b),lambda:aquarium(b),lambda:hoop(b,wall=False),lambda:ballrack(b),lambda:swings(b),lambda:roundabout(b),lambda:seesaw(b),lambda:sandpit(b),lambda:ctable(b,3),lambda:booth(b),lambda:gondola(b),lambda:rack(b),lambda:mannequin(b,hat='mustard'),lambda:vending(b),lambda:cooler(b),lambda:workdesk(b),lambda:printer(b),lambda:reception(b,name='HELLO'),lambda:roundtable(b),lambda:flowerarch(b),lambda:cake(b),lambda:dj(b),lambda:streetlamp(b),lambda:parkbench(b),lambda:palm(b),lambda:cypress(b),lambda:bush(b,1.4,'petal_red'),lambda:flowerbed(b),lambda:fountain(b),lambda:busstop(b),lambda:signpost(b,[('SCHOOL',0),('PARK',90)]),lambda:letterbox(b),lambda:arcade(b,1),lambda:hottub_demo(b)]
        for i,f in enumerate(L[:-1]):
            with b.at(-80+(i%9)*20,0,-34+(i//9)*17): f()
        with b.at(-50,0,46): slide(b)
        with b.at(-20,0,44): climb(b)
        with b.at(30,0,48): cafecounter(b)
        with b.at(66,0,48): servery(b)
