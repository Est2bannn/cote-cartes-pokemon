"""Télécharge les cartes japonaises (TCGdex, langue ja) : prix et extensions."""
import json, ssl, os, sys, urllib.request, urllib.parse, concurrent.futures as cf, time
ctx = ssl.create_default_context(cafile=os.path.expanduser('~/.ccr/ca-bundle.crt'))
def get(u):
    for a in range(4):
        try: return json.load(urllib.request.urlopen(u, context=ctx, timeout=40))
        except Exception as e: err=e; time.sleep(2*(a+1))
    print('FAIL', u, err, file=sys.stderr)
B='https://api.tcgdex.net/v2/ja/'
ja=json.load(open('data/ja_cards.json'))
known={x['i'] for x in json.load(open('site/cards.json'))['cards']}
ids=[c['id'] for c in ja if c['id'] not in known]
os.makedirs('data/raw_ja', exist_ok=True)
def one(i):
    p=f"data/raw_ja/{i.replace('/','_')}.json"
    if os.path.exists(p): return
    d=get(B+'cards/'+urllib.parse.quote(i, safe=''))
    if d: json.dump(d, open(p,'w'), ensure_ascii=False)
with cf.ThreadPoolExecutor(14) as ex:
    for k,_ in enumerate(ex.map(one, ids)):
        if k%2000==0: print(k, flush=True)
sets={}
for s in get(B+'sets'):
    d=get(B+'sets/'+s['id'])
    if d: sets[s['id']]={'n':d['name'],'s':d.get('serie',{}).get('name',''),'d':d.get('releaseDate',''),'c':(d.get('cardCount') or {}).get('official')}
json.dump(sets, open('data/sets_ja.json','w'), ensure_ascii=False)
print('done', len(sets))
