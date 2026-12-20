import json, glob, os, collections
r2=lambda x: round(x,2) if isinstance(x,(int,float)) and x>0 else None
main=json.load(open('site/cards.json')); ja=json.load(open('site/cards_ja.json'))
taken=set(main['sets'])|set(ja['sets'])
LG={'zh-tw':'tw','zh-cn':'cn','id':'id','th':'th'}
sets_out={}; rows=[]
for lg,code in LG.items():
    sets=json.load(open(f'data/sets_{lg}.json'))
    ren={k:f'{code}-{k}' for k in sets if k in taken}
    for k,v in sets.items(): sets_out[ren.get(k,k)]={**v,'lg':code}
    for f in glob.glob(f'data/raw_{lg}/*.json'):
        d=json.load(open(f)); p=d.get('pricing') or {}
        cm=p.get('cardmarket') or {}; tp=p.get('tcgplayer') or {}
        tv={k:r2(v.get('marketPrice') or v.get('midPrice')) for k,v in tp.items() if isinstance(v,dict)}
        tv={k:v for k,v in tv.items() if v}
        tpid=next((v.get('productId') for v in tp.values() if isinstance(v,dict) and v.get('productId')),None)
        sid=(d.get('set') or {}).get('id'); sid=ren.get(sid,sid)
        if sid not in sets_out: continue
        rows.append({'i':d['id'],'n':d['name'],'s':sid,'l':d.get('localId'),'r':d.get('rarity') or '','lg':code,
          't':(d.get('types') or [d.get('category','')])[0],'img':d.get('image'),
          'e':r2(cm.get('trend')),'a':r2(cm.get('avg')),'lo':r2(cm.get('low')),'a7':r2(cm.get('avg7')),'a30':r2(cm.get('avg30')),
          'eh':r2(cm.get('trend-holo')),'cm':cm.get('idProduct'),'u':tv or None,'tp':tpid})
best={}
for r in rows:
    k=r['i']; sc=(1 if r.get('img') else 0, 1 if (r.get('e') or r.get('u')) else 0)
    if k not in best or sc>best[k][0]: best[k]=(sc,r)
print('doublons entre langues', len(rows)-len(best))
rows=[v[1] for v in best.values()]
cnt=collections.Counter(r['cm'] for r in rows if r.get('cm'))
for r in rows:
    if r.get('cm') and cnt[r['cm']]>1: r['x']=1
rows=[{k:v for k,v in r.items() if v not in (None,'',{})} for r in rows]
used={r['s'] for r in rows}; sets_out={k:v for k,v in sets_out.items() if k in used}
json.dump({'sets':sets_out,'cards':rows},open('site/cards_more.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(rows),len(sets_out),sum(1 for r in rows if 'img' in r),sum(1 for r in rows if 'e' in r or 'u' in r),os.path.getsize('site/cards_more.json'))
