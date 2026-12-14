import json,os,re,sys,collections
root='/tmp/gm'; g=json.load(open(f'{root}/merged.json'))
repos={'gold-shop-app':'دار دهب (القالب الأساسي)','gold-hub':'قاعدة البيانات'}
srv={'gold-shop-app':'shop','gold-hub':'hub'}
nodes={x['id']:x for x in g['nodes']}
filenode={}
for x in g['nodes']:
    sf=x.get('source_file','')
    if sf and x['label']==os.path.basename(sf): filenode[(x['repo'],sf)]=x['id']
def fnode(repo,sf):
    k=(repo,sf)
    if k not in filenode:
        nid=f'{repo}::file::{sf}'
        nodes[nid]={'id':nid,'label':os.path.basename(sf),'repo':repo,'source_file':sf,'file_type':'code','_origin':'serverlayer'}
        filenode[k]=nid
    return filenode[k]
links=g['links']
def edge(s,t,rel,sf,loc=''):
    links.append({'source':s,'target':t,'relation':rel,'confidence':'EXTRACTED','confidence_score':1.0,'_origin':'serverlayer','source_file':sf,'source_location':loc,'weight':1.0})
# definitions from SQL
D=collections.defaultdict(set)   # (kind,name)->{server}
defs=[]
pat_fn=re.compile(r'create\s+(?:or\s+replace\s+)?function\s+(?:public\.)?"?([a-z_0-9]+)"?\s*\(',re.I)
pat_tb=re.compile(r'create\s+table\s+(?:if\s+not\s+exists\s+)?(?:public\.)?"?([a-z_0-9]+)"?',re.I)
pat_vw=re.compile(r'create\s+(?:or\s+replace\s+)?view\s+(?:public\.)?"?([a-z_0-9]+)"?',re.I)
for repo in repos:
    for dp,_,fs in os.walk(f'{root}/{repo}'):
        if 'graphify-out' in dp: continue
        for f in fs:
            p=os.path.join(dp,f); rel=os.path.relpath(p,f'{root}/{repo}')
            if f.endswith('.sql'):
                t=open(p,errors='ignore').read()
                for kind,pt in (('rpc',pat_fn),('table',pat_tb),('table',pat_vw)):
                    for m in pt.finditer(t):
                        D[(kind,m.group(1).lower())].add(srv[repo]); defs.append((repo,rel,kind,m.group(1).lower(),t.count('\n',0,m.start())+1))
            if rel.startswith('supabase/functions/') and f=='index.ts':
                name=rel.split('/')[2]; D[('fn',name)].add(srv[repo]); defs.append((repo,rel,'fn',name,1))
# uses
uses=[]
pu=[(re.compile(r"\.from\(\s*['\"]([a-z_0-9]+)['\"]"),'table'),(re.compile(r"\.rpc\(\s*['\"]([a-z_0-9]+)['\"]"),'rpc'),(re.compile(r"functions\.invoke\(\s*['\"]([a-z_0-9-]+)['\"]"),'fn'),(re.compile(r"/functions/v1/([a-z_0-9-]+)"),'fn')]
for repo in repos:
    for dp,_,fs in os.walk(f'{root}/{repo}'):
        if 'graphify-out' in dp or '/.dart_tool' in dp: continue
        for f in fs:
            if not f.endswith(('.dart','.ts','.sql','.py','.yml')): continue
            p=os.path.join(dp,f); rel=os.path.relpath(p,f'{root}/{repo}'); t=open(p,errors='ignore').read()
            for pt,kind in pu:
                for m in pt.finditer(t): uses.append((repo,rel,kind,m.group(1).lower(),t.count('\n',0,m.start())+1))
KN={'table':'جدول','rpc':'دالة','fn':'وظيفة سيرفر'}
def snode(kind,name,repo_hint):
    where=D.get((kind,name)) or ({'shop'} if repo_hint=='gold-shop-app' else set())
    s='+'.join(sorted(where)) or 'unknown'
    nid=f'server::{s}::{kind}::{name}'
    if nid not in nodes:
        nodes[nid]={'id':nid,'label':f'{name}','repo':'server','server':s,'server_kind':kind,'file_type':'server','norm_label':name,'_origin':'serverlayer','description':f'{KN[kind]} على سيرفر {s}'}
    return nid
for repo,rel,kind,name,ln in defs:
    if repo=='gold-shop-app' and kind!='fn' or True:
        edge(fnode(repo,rel),snode(kind,name,repo),'defines_server',rel,f'L{ln}')
seen=set()
for repo,rel,kind,name,ln in uses:
    if kind=='rpc' and (kind,name) not in D and ('table',name) in D: kind='table'
    k=(repo,rel,kind,name)
    if k in seen: continue
    seen.add(k); edge(fnode(repo,rel),snode(kind,name,repo),'uses_server',rel,f'L{ln}')
# hub-level anchor nodes
for repo,lab in repos.items():
    nid=f'app::{repo}'; nodes[nid]={'id':nid,'label':lab,'repo':repo,'file_type':'app','_origin':'serverlayer'}
    for (r,sf),fid in list(filenode.items()):
        if r==repo and sf.startswith('lib/') and sf.count('/')<=2: edge(nid,fid,'contains',sf)
for s in ('shop','hub'):
    nid=f'server::{s}'; nodes[nid]={'id':nid,'label':{'shop':'سيرفر المحل (Supabase دار دهب)','hub':'سيرفر القاعدة (Supabase)'}[s],'repo':'server','file_type':'server','_origin':'serverlayer'}
for nid,x in list(nodes.items()):
    if nid.startswith('server::') and x.get('server_kind'):
        for s in x['server'].split('+'):
            if s in ('shop','hub'): edge(f'server::{s}',nid,'contains','')
g['nodes']=list(nodes.values()); g['links']=links
json.dump(g,open(f'{root}/all.json','w'),ensure_ascii=False)
# stats
sv=[x for x in g['nodes'] if x.get('server_kind')]
both=collections.defaultdict(set)
for repo,rel,kind,name,ln in uses: both[name].add(repo)
cross=sorted(n for n,r in both.items() if len(r)>1)
print('server objects',len(sv),collections.Counter(x['server'] for x in sv))
print('used by both apps',len(cross),cross[:40])
hubshop=sorted({name for repo,rel,kind,name,ln in uses if repo=='gold-hub' and 'shop' in (D.get((kind,name)) or set())})
print('hub->shop server',len(hubshop),hubshop[:60])
unk=sorted({x['label'] for x in sv if x['server']=='unknown'}); print('unknown',len(unk),unk[:40])
json.dump({'cross':cross,'hubshop':hubshop,'unknown':unk},open(f'{root}/stats.json','w'))
