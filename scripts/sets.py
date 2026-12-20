import json, ssl, os, urllib.request, concurrent.futures as cf
ctx = ssl.create_default_context(cafile=os.path.expanduser('~/.ccr/ca-bundle.crt'))
g=lambda u: json.load(urllib.request.urlopen(u, context=ctx, timeout=30))
sets = g("https://api.tcgdex.net/v2/fr/sets")
def one(s):
    d=g(f"https://api.tcgdex.net/v2/fr/sets/{s['id']}")
    return s['id'], {'n':d['name'],'s':d.get('serie',{}).get('name',''),'d':d.get('releaseDate','')}
with cf.ThreadPoolExecutor(8) as ex: r=dict(ex.map(one, sets))
json.dump(r, open('data/sets.json','w'), ensure_ascii=False)
print(len(r))
