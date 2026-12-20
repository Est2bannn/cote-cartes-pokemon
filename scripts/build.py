import json, glob, os
sets=json.load(open('data/sets.json'))
enimg={c['id']:c.get('image') for c in json.load(open('data/en_cards.json'))}
ptcg=json.load(open('data/ptcg_img.json')) if os.path.exists('data/ptcg_img.json') else {}
sets.update(json.load(open('data/sets_en.json')))
r2=lambda x: round(x,2) if isinstance(x,(int,float)) and x>0 else None
rows=[]
for f in glob.glob('data/raw/*.json')+glob.glob('data/raw_en/*.json'):
    d=json.load(open(f)); p=d.get('pricing') or {}
    cm=p.get('cardmarket') or {}; tp=p.get('tcgplayer') or {}
    tv={k:r2(v.get('marketPrice') or v.get('midPrice')) for k,v in tp.items() if isinstance(v,dict)}
    tv={k:v for k,v in tv.items() if v}
    tpid=next((v.get('productId') for v in tp.values() if isinstance(v,dict) and v.get('productId')),None)
    s=d.get('set',{}); si=sets.get(s.get('id'),{})
    oc=(s.get('cardCount') or {}).get('official')
    if oc and s.get('id') in sets and not sets[s['id']].get('c'): sets[s['id']]['c']=oc
    rows.append({'i':d['id'],'n':d['name'],'s':s.get('id'),'l':d.get('localId'),'r':d.get('rarity') or '',
      't':(d.get('types') or [d.get('category','')])[0],'img':d.get('image') or enimg.get(d['id']),'ig':None if (d.get('image') or enimg.get(d['id'])) else ptcg.get(d['id']),
      'e':r2(cm.get('trend')) ,'a':r2(cm.get('avg')),'lo':r2(cm.get('low')),'a7':r2(cm.get('avg7')),'a30':r2(cm.get('avg30')),
      'eh':r2(cm.get('trend-holo')),'cm':cm.get('idProduct'),'u':tv or None,'tp':tpid})
import collections
cnt=collections.Counter(r['cm'] for r in rows if r.get('cm'))
for r in rows:
    if r.get('cm') and cnt[r['cm']]>1: r['x']=1
rows=[{k:v for k,v in r.items() if v not in (None,'',{})} for r in rows]
rows.sort(key=lambda r:(-(r.get('e') or 0)))
os.makedirs('site',exist_ok=True)
upd=max(((json.load(open(f)).get('pricing') or {}).get('cardmarket') or {}).get('updated','') for f in glob.glob('data/raw/*.json')[:400])
json.dump({'updated':upd,'sets':sets,'cards':rows}, open('site/cards.json','w'), ensure_ascii=False, separators=(',',':'))
print(len(rows), sum(1 for r in rows if 'e' in r or 'u' in r), os.path.getsize('site/cards.json'))
print(rows[:3])
