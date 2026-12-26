"""Writes sourcemap.json, so the Luau checker knows where every script lives."""
import json,os
def mods(d,skip=()): return [dict(name=f.split('.')[0],className='ModuleScript',filePaths=[f'src/{d}/{f}']) for f in sorted(os.listdir(f'src/{d}')) if f.endswith('.luau') and f not in skip]
R=[dict(name=n,className='RemoteEvent') for n in('Move','Toast','Show','Fx','PoolPlay','Answer','GetUp','PoolShot','Ask','Car')]
tree=dict(name='DreamCity',className='DataModel',children=[
 dict(name='ReplicatedStorage',className='ReplicatedStorage',children=[dict(name='DreamCity',className='Folder',children=mods('shared')+[dict(name='Remotes',className='Folder',children=R)])]),
 dict(name='ServerScriptService',className='ServerScriptService',children=[dict(name='DreamCityServer',className='Script',filePaths=['src/server/Main.server.luau'],children=mods('server',('Main.server.luau',)))]),
 dict(name='StarterPlayer',className='StarterPlayer',children=[dict(name='StarterPlayerScripts',className='StarterPlayerScripts',children=[dict(name='DreamCityClient',className='LocalScript',filePaths=['src/client/Main.client.luau'],children=mods('client',('Main.client.luau',)))])])])
json.dump(tree,open('sourcemap.json','w'),indent=1); print('ok')
