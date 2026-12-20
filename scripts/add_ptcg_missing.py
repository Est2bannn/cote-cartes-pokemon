"""Ajoute (sans prix) les cartes de pokemontcg.io absentes de cards.json, pour les extensions où il en manque. À lancer après build.py."""
import json,re,unicodedata,subprocess,time
n=lambda s:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',s.lower()))
def get(u):
    for a in range(5):
        r=subprocess.run(['curl','-s','-m','90','-f',u],capture_output=True,text=True)
        if r.returncode==0:
            try: return json.loads(r.stdout)
            except Exception: pass
        time.sleep(3*(a+1))
d=json.load(open('site/cards.json'));cs=d['cards']
have={}
for c in cs: have.setdefault(c['s'],set()).add(str(c['l']).lower().lstrip('0'))
en={n(s['name']):s['id'] for s in json.load(open('/tmp/en.json'))}
add=0
for s in get('https://api.pokemontcg.io/v2/sets?select=id,name,total,series,releaseDate')['data']:
    k=en.get(n(s['name']))
    if k is None: continue
    if len(have.get(k,()))>=s['total']: continue
    page=1
    while True:
        r=get(f"https://api.pokemontcg.io/v2/cards?q=set.id:{s['id']}&pageSize=250&page={page}&select=id,name,number,rarity,types,images,tcgplayer,cardmarket")
        if not r: break
        for x in r['data']:
            if x['number'].lower().lstrip('0') in have.get(k,()): continue
            sm=x['images']['small']
            ig=sm.rsplit('/',1)[0] if 'scrydex' in sm else sm.rsplit('.',1)[0]
            c={'i':f"{k}-{x['number']}",'n':x['name'],'s':k,'l':x['number'],'r':x.get('rarity') or '','t':(x.get('types') or [''])[0],'ig':ig}
            cm=((x.get('cardmarket') or {}).get('prices') or {})
            if cm.get('trendPrice'): c.update(e=cm['trendPrice'],a=cm.get('averageSellPrice'),lo=cm.get('lowPrice'),a7=cm.get('avg7'),a30=cm.get('avg30'))
            tp={v:q['market'] for v,q in (((x.get('tcgplayer') or {}).get('prices')) or {}).items() if q.get('market')}
            if tp: c['u']=tp
            cs.append(c);add+=1
        if page*250>=r.get('totalCount',0): break
        page+=1
    if k not in d['sets']: d['sets'][k]={'n':s['name'],'s':s.get('series',''),'d':s.get('releaseDate','').replace('/','-'),'c':s['total']}
    print(s['id'],k,flush=True)
json.dump(d,open('site/cards.json','w'),ensure_ascii=False,separators=(',',':'))
print('ajoutées',add)
