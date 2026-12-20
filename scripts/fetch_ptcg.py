"""Images manquantes : récupère celles de l'API publique Pokémon TCG (pokemontcg.io) par extension et numéro."""
import json, re, os, sys, time, subprocess
def get(u):
    for a in range(5):
        r=subprocess.run(['curl','-s','-m','60','-f',u],capture_output=True,text=True)
        if r.returncode==0:
            try: return json.loads(r.stdout)
            except Exception: pass
        time.sleep(3*(a+1))
    print('FAIL',u,file=sys.stderr)
norm=lambda s: re.sub(r'[^a-z0-9]','',s.lower())
d=json.load(open('site/cards.json'))
need={}
for c in d['cards']:
    if 'img' not in c: need.setdefault(c['s'],[]).append(c)
ps={norm(s['id']):s['id'] for s in get('https://api.pokemontcg.io/v2/sets?select=id')['data']}
out={}
ALIAS={'30th-c':'me55c','cel25cc':'cel25c','hgssp':'hsp','exu':'ex10','2016xy':'xyp','swsh12.5gg':'swsh12pt5gg','swsh12.5':'swsh12pt5','2018sm-fr':'mcd18','2019sm-fr':'mcd19','2018sm':'mcd18','2019sm':'mcd19','swsh45':'swsh45','swsh4.5':'swsh45'}
for sid,cards in need.items():
    pid=ALIAS.get(sid) or ps.get(norm(sid))
    if not pid: continue
    page=1; byn={}
    while True:
        r=get(f'https://api.pokemontcg.io/v2/cards?q=set.id:{pid}&pageSize=250&page={page}&select=id,number,images')
        if not r: break
        for x in r['data']: byn[x['number'].lower().lstrip('0')]=(x['images']['small'].rsplit('/',1)[0] if 'scrydex' in x['images']['small'] else x['images']['small'].rsplit('.',1)[0])
        if page*250>=r.get('totalCount',0): break
        page+=1
    for c in cards:
        k=str(c['l']).lower().lstrip('0')
        if k in byn: out[c['i']]=byn[k]
    print(sid,pid,len(cards),sum(1 for c in cards if c['i'] in out),flush=True)
json.dump(out,open('data/ptcg_img.json','w'))
print('total',len(out))
