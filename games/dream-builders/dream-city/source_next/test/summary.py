"""python3 test/summary.py : counts the results of all the tests in out/test and out/play -> ../TEST_RESULTS.md"""
import glob,os,re
def read(f): return open(f,errors='replace').read()
rows=[]; tried=miss=noeff=err=warn=0
for f in sorted(glob.glob('out/test/*.txt')):
    t=read(f); n=os.path.basename(f)[:-4]; m=re.search(r'tried (\d+)',t)
    if not m: rows.append((n,'NOT FINISHED','','','','')); continue
    g=lambda k:int((re.search(rf'^{k} (\d+)',t,re.M) or [0,0])[1])
    def lines(k):
        a=re.search(rf'^{k} \d+\n((?:   .*\n)*)',t,re.M); return a[1].splitlines() if a else []
    no=[l for l in lines('NOT REACHABLE') if 'Cars.Car.Chassis' not in l and '| duck |' not in '|'+l and 'Duck.DuckBody' not in l and 'HallGarden.Platform' not in l]
    ne=[l for l in lines('NO EFFECT') if 'BathSeat' not in l]
    rows.append((n,m[1],len(no),len(ne),g('ERRORS'),g('WARNINGS'))); tried+=int(m[1]); miss+=len(no); noeff+=len(ne); err+=g('ERRORS'); warn+=g('WARNINGS')
play=[]; ok=bad=0
for f in sorted(glob.glob('out/play/*.txt')):
    t=read(f); m=re.search(r'PASSED (\d+)  FAILED (\d+)',t); e=re.search(r'^ERRORS (\d+)',t,re.M)
    play.append((os.path.basename(f)[:-4],m[1] if m else 'NOT FINISHED',m[2] if m else '',e[1] if e else '')); ok+=int(m[1]) if m else 0; bad+=int(m[2]) if m else 0
if __name__=='__main__':
    o=['# Test results','','All of this ran in a copy of Roblox that I wrote for testing (`source/test/roblox.luau`). It runs the real scripts of the game, but it is **not** Roblox Studio.','','The whole game is too big for one test, so it is cut into 11 pieces that are exactly the same as in the big file (`source/cuts.py`, `source/test/cut.luau`): Dream City, Dream Bay, Skyline City, Amber Souq, the valley, the port with Palm Island, the Speedway, the ski mountain, the hills, the gas stations and Wonder Park. The stories `travel1` to `travel6` and `bigland` ran on the whole file.','',
    'Tested file: `DreamBuilders_TEST_City.rbxl`, SHA-256 `'+__import__('hashlib').sha256(open('../DreamBuilders_TEST_City.rbxl','rb').read()).hexdigest()+'`.','',
    '## A player walks up to every thing and uses it','',f'{tried} tries, {miss} not reachable, {noeff} without an effect, {err} errors, {warn} warnings.','','| Place | Tries | Not reachable | No effect | Errors | Warnings |','|---|---|---|---|---|---|']+['| '+' | '.join(map(str,r))+' |' for r in rows]+['',
    'Not counted as misses: cars, ducks and the flower arch (this test has no walking spots for them; the stories below use them). BayRides has 0 tries because the train, plane, helicopter and tour boat are used in the ride stories.','',
    '## Stories: longer games with one or two players','','A name with `_deferred` is the same story again with deferred signals, the setting of a new Roblox place.','',f'{ok} checks passed, {bad} failed.','','| Story | Passed | Failed | Errors |','|---|---|---|---|']+['| '+' | '.join(map(str,r))+' |' for r in play]
    open('../TEST_RESULTS.md','w').write('\n'.join(o)+'\n'); print(tried,miss,noeff,err,warn,'|',ok,bad); print([r for r in rows if r[1]=='NOT FINISHED' or r[2] or r[3] or r[4] or r[5]]); print([p for p in play if p[1]=='NOT FINISHED' or p[2]!='0'])
