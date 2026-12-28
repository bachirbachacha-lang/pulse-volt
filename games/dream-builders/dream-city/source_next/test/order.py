"""python3 test/order.py : puts the list of tests in an order that uses the memory well: the one very big test starts first, stories before things"""
L=[l.rstrip() for l in open('out/pieces.txt') if l.strip()]
def key(l):
    k=l.split(); big=k[0]=='city' and k[1]=='play' and k[2]=='two'
    return (0 if big else 1 if k[1]=='play' and k[0] not in('city','bay') else 2 if k[1]=='play' else 3 if k[1]=='late' else 4 if k[0] not in('city','bay') else 5)
L.sort(key=key); open('out/pieces.txt','w').write('\n'.join(L)+'\n')
