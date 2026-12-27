"""a flag pole with a coloured flag (no real country)"""
def flagpole(b,c='teal',h=20):
    with b.group('Flag'): b.cyl(0,h/2,0,.35,h,'whiteboard',name='FlagPole'); b.box(.2,6.4,h-4.4,h-.4,-.06,.06,c,'FlagCloth',nc=1,mat='Fabric'); b.box(.25,6.35,h-2.9,h-1.9,-.09,.09,'whiteboard','FlagCloth',nc=1,mat='Fabric'); b.ball(0,h+.2,0,.7,'gold',name='FlagTop',nc=1)
