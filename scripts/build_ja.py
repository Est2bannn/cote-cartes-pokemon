import json, glob, os, collections
r2=lambda x: round(x,2) if isinstance(x,(int,float)) and x>0 else None
sets=json.load(open('data/sets_ja.json'))
main=json.load(open('site/cards.json'))
ren={k:'ja-'+k for k in sets if k in main['sets']}
sets={ren.get(k,k):v for k,v in sets.items()}
rows=[]
for f in glob.glob('data/raw_ja/*.json'):
    d=json.load(open(f)); p=d.get('pricing') or {}
    cm=p.get('cardmarket') or {}; tp=p.get('tcgplayer') or {}
    tv={k:r2(v.get('marketPrice') or v.get('midPrice')) for k,v in tp.items() if isinstance(v,dict)}
    tv={k:v for k,v in tv.items() if v}
    tpid=next((v.get('productId') for v in tp.values() if isinstance(v,dict) and v.get('productId')),None)
    s=d.get('set') or {}
    sid=ren.get(s.get('id'),s.get('id'))
    if sid not in sets: continue
    rows.append({'i':d['id'],'n':d['name'],'s':sid,'l':d.get('localId'),'r':d.get('rarity') or '',
      't':(d.get('types') or [d.get('category','')])[0],'img':d.get('image'),
      'e':r2(cm.get('trend')),'a':r2(cm.get('avg')),'lo':r2(cm.get('low')),'a7':r2(cm.get('avg7')),'a30':r2(cm.get('avg30')),
      'eh':r2(cm.get('trend-holo')),'cm':cm.get('idProduct'),'u':tv or None,'tp':tpid})
cnt=collections.Counter(r['cm'] for r in rows if r.get('cm'))
for r in rows:
    if r.get('cm') and cnt[r['cm']]>1: r['x']=1
rows=[{k:v for k,v in r.items() if v not in (None,'',{})} for r in rows]
used={r['s'] for r in rows}
sets={k:v for k,v in sets.items() if k in used}
json.dump({'sets':sets,'cards':rows}, open('site/cards_ja.json','w'), ensure_ascii=False, separators=(',',':'))
print(len(rows), len(sets), sum(1 for r in rows if 'img' in r), sum(1 for r in rows if 'e' in r or 'u' in r), os.path.getsize('site/cards_ja.json'))
