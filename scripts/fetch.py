import json, ssl, os, sys, urllib.request, concurrent.futures as cf, time
ctx = ssl.create_default_context(cafile=os.path.expanduser('~/.ccr/ca-bundle.crt'))
out = '/home/user/data/raw'
os.makedirs(out, exist_ok=True)
ids = [c['id'] for c in json.load(open('/tmp/fr_cards.json'))]
def get(i):
    p = f"{out}/{i.replace('/','_')}.json"
    if os.path.exists(p): return 0
    for a in range(4):
        try:
            with urllib.request.urlopen(f"https://api.tcgdex.net/v2/fr/cards/{urllib.parse.quote(i, safe='')}", context=ctx, timeout=30) as r:
                open(p,'wb').write(r.read()); return 1
        except Exception as e:
            err = e; time.sleep(2*(a+1))
    print('FAIL', i, err, file=sys.stderr); return 0
import urllib.parse
with cf.ThreadPoolExecutor(12) as ex:
    n=0
    for k,_ in enumerate(ex.map(get, ids)):
        if k%2000==0: print(k, flush=True)
print('done')
