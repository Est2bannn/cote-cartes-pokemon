"""Complète les données françaises avec l'anglais : images manquantes et cartes/extensions absentes du français."""
import json, ssl, os, sys, urllib.request, urllib.parse, concurrent.futures as cf, time
ctx = ssl.create_default_context(cafile=os.path.expanduser('~/.ccr/ca-bundle.crt'))
def get(u):
    for a in range(4):
        try: return json.load(urllib.request.urlopen(u, context=ctx, timeout=40))
        except Exception as e: err=e; time.sleep(2*(a+1))
    print('FAIL', u, err, file=sys.stderr)
B='https://api.tcgdex.net/v2/en/'
en=get(B+'cards'); json.dump(en, open('data/en_cards.json','w'), ensure_ascii=False)
fr={os.path.basename(f)[:-5] for f in os.listdir('data/raw')}
os.makedirs('data/raw_en', exist_ok=True)
only=[c['id'] for c in en if c['id'].replace('/','_') not in fr]
print('EN seulement', len(only), flush=True)
def one(i):
    p=f"data/raw_en/{i.replace('/','_')}.json"
    if os.path.exists(p): return
    d=get(B+'cards/'+urllib.parse.quote(i, safe=''))
    if d: json.dump(d, open(p,'w'), ensure_ascii=False)
with cf.ThreadPoolExecutor(12) as ex: list(ex.map(one, only))
sets=json.load(open('data/sets.json')); new={}
for sid in sorted({i.rsplit('-',1)[0] for i in only}):
    if sid in sets: continue
    d=get(B+'sets/'+sid)
    if d: new[sid]={'n':d['name'],'s':d.get('serie',{}).get('name',''),'d':d.get('releaseDate',''),'c':(d.get('cardCount') or {}).get('official')}
json.dump(new, open('data/sets_en.json','w'), ensure_ascii=False)
print('nouvelles extensions', len(new))
