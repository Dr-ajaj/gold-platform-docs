# Regenerates maps/all/CONNECTIONS.md from the combined map (run after serverlayer.py).
# Usage: python3 maps/tools/connections.py /tmp/gm/all.json maps/all/CONNECTIONS.md
import json,sys,collections
src,out=sys.argv[1],sys.argv[2]
g=json.load(open(src)); nodes={x['id']:x for x in g['nodes']}
uses=collections.defaultdict(lambda:collections.defaultdict(set)); defs=collections.defaultdict(lambda:collections.defaultdict(set))
for e in g['links']:
    if e.get('_origin')!='serverlayer' or e['relation'] not in ('uses_server','defines_server'): continue
    f=nodes[e['source']]; s=e['target']
    (uses if e['relation']=='uses_server' else defs)[s][f['repo']].add(f['source_file'])
KIND={'fn':'وظيفة','rpc':'دالة','table':'جدول'}
SRV={'hub+shop':'الاتنين','shop':'سيرفر المحل','hub':'سيرفر القاعدة'}
rows=[]
for sid,x in nodes.items():
    if not x.get('server_kind') or 'shop' not in x['server'].split('+'): continue
    if not uses[sid].get('gold-hub'): continue
    rows.append(((x['server']!='hub+shop',{'fn':0,'table':1,'rpc':2}[x['server_kind']] if x['server']=='hub+shop' else {'fn':0,'rpc':1,'table':2}[x['server_kind']],x['label']),sid,x))
rows.sort()
cell=lambda s:'<br>'.join(f'`{p}`' for p in sorted(s)) or '—'
L=['# الخريطة المجمّعة: كيف القاعدة ودار دهب مربوطين','',
'هالملف مولّد تلقائي مع `maps/all/graph.json` (بـ `maps/tools/connections.py`). كل سطر شي على السيرفر (جدول، دالة، أو وظيفة) بينستعمل من **القاعدة** وبيوصل لـ**دار دهب**، مع الملفات يلي بتستعملو بكل طرف ووين انعرّف.','',
'| الشي | نوعو | على أي سيرفر | ملفات القاعدة | ملفات دار دهب | وين انعرّف |','|---|---|---|---|---|---|']
for _,sid,x in rows:
    d=defs[sid]; where='<br>'.join([f'القاعدة: `{p}`' for p in sorted(d.get('gold-hub',()))]+[f'دار دهب: `{p}`' for p in sorted(d.get('gold-shop-app',()))]) or '—'
    L.append(f"| `{x['label']}` | {KIND[x['server_kind']]} | {SRV[x['server']]} | {cell(uses[sid].get('gold-hub',set()))} | {cell(uses[sid].get('gold-shop-app',set()))} | {where} |")
open(out,'w').write('\n'.join(L)+'\n'); print(len(rows),'rows')
