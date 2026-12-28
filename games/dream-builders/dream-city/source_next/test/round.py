"""python3 test/round.py : one full round of all tests on exactly one file. Four at a time, but never more memory than the computer has:
the tests that need the whole file and the story `two` are big, so only small ones run next to them.
Results: out/test (things), out/play (stories), log in out/pieces.log. Tests that already have a result are left out, so it can go on after a stop."""
import os,re,subprocess,time,sys,hashlib
L='/tmp/claude-0/s/049003155446/scratchpad/lune'; SLOTS=int(os.environ.get('JOBS','4')); LIMIT=float(os.environ.get('GB','13.4')); os.makedirs('out/test',exist_ok=True); os.makedirs('out/play',exist_ok=True)
rows=[('whole','play',s,'') for s in('bigland','travel1','travel2','travel3','travel4','travel5','travel6')]
rows+=[tuple((l.rstrip().split()+[''])[:4]) for l in subprocess.run([sys.executable,'test/pieces.py'],capture_output=True,text=True,check=True).stdout.splitlines() if l.strip()]
def gb(r): return 8. if r[0]=='whole' else 6.6 if r[2]=='two' else 2.4 if r[0] in('city','bay') else 1.7
def result(r): return f'out/test/{re.sub("[:/]","-",r[2])}.txt' if r[1]=='use' else f'out/play/{r[2]}_deferred.txt' if r[1]=='late' else f'out/play/{r[2]}{"_"+r[3] if r[3] else ""}.txt'
def done(r):
    f=result(r); return os.path.exists(f) and re.search(r'^WARNINGS',open(f,errors='replace').read(),re.M) is not None
def order(r): return (0 if r[0]=='whole' else 1 if r[2]=='two' else 2 if r[1]=='play' and r[0] not in('city','bay') else 3 if r[1]=='play' else 4 if r[0] not in('city','bay') else 5)
rows.sort(key=order); todo=[r for r in rows if not done(r)]; run=[]
def log(t): open('out/pieces.log','a').write(t+'\n')
log(hashlib.sha256(open('../DreamBuilders_TEST_City.rbxl','rb').read()).hexdigest()+'  ../DreamBuilders_TEST_City.rbxl'); log(f'{len(rows)} tests, {len(todo)} to do')
while todo or run:
    for q in run[:]:
        p,r,f=q
        if p.poll() is not None:
            f.close(); run.remove(q); t=open(result(r),errors='replace').read(); w=sorted(set(re.findall(r'^(?:PASSED|ERRORS|WARNINGS|NOT REACHABLE|NO EFFECT|tried).*',t,re.M))); log(f'{time.strftime("%H:%M:%S")} {r[0]} {r[1]} {r[2]} '+(' '.join(w)[:160] if w else f'STOPPED {p.returncode}'))
    used=sum(gb(r) for _,r,_ in run)
    for r in todo:
        if len(run)>=SLOTS: break
        if used+gb(r)<=LIMIT:
            env=dict(os.environ,MALLOC_ARENA_MAX='1')
            if r[0]!='whole': env['PLACE']=f'out/cut/{r[0]}.rbxl'
            a=r[2].replace(':',' ',1).split() if r[1]=='use' else (['deferred'] if r[1]=='late' else [])+[r[2]]
            f=open(result(r),'w'); run.append((subprocess.Popen(['timeout','1800',L,'run','test/things' if r[1]=='use' else 'test/play',*a],stdout=f,stderr=subprocess.STDOUT,env=env),r,f)); used+=gb(r); todo=[q for q in todo if q is not r]; break
    time.sleep(.4)
log('all done '+time.strftime('%H:%M:%S'))
