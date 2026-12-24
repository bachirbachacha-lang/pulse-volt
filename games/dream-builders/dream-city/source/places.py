P={'villa':('houses','villa'),'family':('houses','family'),'cottage':('houses','cottage'),'courtyard':('houses','courtyard'),'townrow':('houses','townrow'),'cabin':('houses','cabin'),
'office':('offices','office')}
for _n in('coffeeshop','bakery','pizzeria','bookshop','clothes','toyshop','florist','icecream'): P[_n]=('town',_n)
for _n in('rosehall','cinema','supermarket','drivethrough','clinic','firestation','patrol'): P[_n]=('civic',_n)
P['vehicles']=('vehicles','show')
P['tower']=('tower','tower')
P['streets']=('streets','streets')
P['villa2']=('places','villa2'); P['family2']=('places','family2')
def villa2(b):
    import houses; houses.villa(b,houses.VP[1],8)
def family2(b):
    import houses; houses.family(b,houses.FP[1],14)
