import json
D='/home/user/dream-city/source/out/'
d=json.load(open(D+'zoo.json')); d['parts']=json.load(open(D+'folk_parts.json')); json.dump(d,open(D+'folk.json','w'))
