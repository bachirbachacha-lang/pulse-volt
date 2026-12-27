P={'villa':('houses','villa'),'family':('houses','family'),'cottage':('houses','cottage'),'courtyard':('houses','courtyard'),'townrow':('houses','townrow'),'cabin':('houses','cabin'),
'office':('offices','office')}
for _n in('coffeeshop','bakery','pizzeria','bookshop','clothes','toyshop','florist','icecream'): P[_n]=('town',_n)
for _n in('rosehall','cinema','supermarket','drivethrough','clinic','firestation','patrol'): P[_n]=('civic',_n)
P['vehicles']=('vehicles','show')
P['tower']=('tower','tower')
P['streets']=('streets','streets')
P['bay']=('bay','bay')
P['train']=('train','train')
P['bayrides']=('bayrides','rides')
P['lighthouse']=('pier','lighthouse')
P['pier']=('pier','thepier')
P['island']=('pier','island')
P['airport']=('airport','airport')
P['mall']=('mall','mall')
P['hotel']=('hotel','hotel')
P['stadium']=('sport','stadium')
P['karts']=('sport','karts')
P['waterpark']=('waterpark','waterpark')
P['animalpark']=('animals','animalpark')
P['camp']=('camp','camp')
P['highway']=('highway','highway')
P['horizon']=('highway','edge')
for n_,f_ in dict(crystal='crystal',spiral='spiral',garden='garden',gate='gate',pearl='pearl',net='net',gold='goldtower',blocks='blocks',wave='wavehouse',sail='sail').items(): P['sk_'+n_]=('skyline',f_)
P['skycity']=('skycity','city')
for i in range(1,7): P['sk_row%d'%i]=('skycity','row%d'%i)
for n_,f_ in dict(souk='ground',so_tea='teahouse',so_carpet='carpethall',so_inn='inn',so_museum='museum',so_r1='r1',so_r2='r2',so_r3='r3',so_r4='r4',so_homes='homes',so_homes2='homes2').items(): P[n_]=('souk',f_)
for n_,f_ in dict(village='ground',vi_hall='hall',vi_inn='inn',vi_mill='mill',vi_r1='r1',vi_r2='r2',vi_r3='r3',farm='farm',fa_barn='barn',fa_house='farmhouse',fa_green='greenhouse').items(): P[n_]=('valley',f_)
P['needle']=('skyneedle','needle')
P['showroom']=('showroom','showroom')
P['beachhouse']=('beachhouse','beachhouse'); P['beachhouse2']=('places','beachhouse2'); P['bayvilla']=('places','bayvilla'); P['bayfamily']=('places','bayfamily'); P['baycourt']=('places','baycourt')
P['villa2']=('places','villa2'); P['family2']=('places','family2')
def villa2(b):
    import houses; houses.villa(b,houses.VP[1],8)
def family2(b):
    import houses; houses.family(b,houses.FP[1],14)
def beachhouse2(b):
    import beachhouse as h; h.beachhouse(b,h.BP[1],21)
def bayvilla(b):
    import houses; houses.villa(b,dict(floor='ash',sofa='linen',acc='coral',wood='oakw',feat='sky',rug='sand',kit='white',bed='aqua',out='plaster_white',base='sandstone',slat='aqua',door='coral',car='paint_white'),31)
def bayfamily(b):
    import houses; houses.family(b,houses.FP[2],33)
def baycourt(b):
    import houses; houses.courtyard(b,dict(bed='teal',acc='mustard',wood='walnut',rug='cream',sofa='sand'),35)
