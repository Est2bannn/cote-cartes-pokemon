"""Cartes présentes seulement en chinois (traditionnel/simplifié), indonésien et thaï : détails, prix et extensions."""
import json, ssl, os, sys, urllib.request, urllib.parse, concurrent.futures as cf, time
ctx = ssl.create_default_context(cafile=os.path.expanduser('~/.ccr/ca-bundle.crt'))
def get(u):
    for a in range(4):
        try: return json.load(urllib.request.urlopen(u, context=ctx, timeout=40))
        except Exception as e: err=e; time.sleep(2*(a+1))
    print('FAIL', u, err, file=sys.stderr)
LANGS=['zh-tw','zh-cn','id','th']
for lg in LANGS:
    ids=[c['id'] for c in json.load(open(f'data/new_{lg}.json'))]
    os.makedirs(f'data/raw_{lg}', exist_ok=True)
    def one(i):
        p=f"data/raw_{lg}/{i.replace('/','_')}.json"
        if os.path.exists(p): return
        d=get(f'https://api.tcgdex.net/v2/{lg}/cards/'+urllib.parse.quote(i, safe=''))
        if d: json.dump(d, open(p,'w'), ensure_ascii=False)
    with cf.ThreadPoolExecutor(14) as ex: list(ex.map(one, ids))
    sets={}
    for sid in sorted({i.rsplit('-',1)[0] for i in ids}):
        d=get(f'https://api.tcgdex.net/v2/{lg}/sets/'+sid)
        if d: sets[sid]={'n':d['name'],'s':d.get('serie',{}).get('name',''),'d':d.get('releaseDate',''),'c':(d.get('cardCount') or {}).get('official')}
    json.dump(sets, open(f'data/sets_{lg}.json','w'), ensure_ascii=False)
    print(lg, len(ids), len(sets), flush=True)
