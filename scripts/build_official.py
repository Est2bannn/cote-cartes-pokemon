"""Associe les images du site officiel japonais aux cartes japonaises sans image (par extension, numéro et nom)."""
import json, re, unicodedata, collections
import html
nm=lambda s: re.sub(r'[\s・･·\-ー〜~]','',unicodedata.normalize('NFKC',html.unescape(s))).lower()
off=json.load(open('data/official_jp.json'))
bys=collections.defaultdict(list)
for cid,v in off.items():
    m=re.search(r'/large/([^/]+)/',v['f'])
    if m: bys[m.group(1)].append((int(cid),v))
for k in bys: bys[k].sort()
ja=json.load(open('site/cards_ja.json'))
stats=[]; done=0
for sid in ja['sets']:
    base=sid[3:] if sid.startswith('ja-') else sid
    L=bys.get(base)
    if not L: continue
    cards=[c for c in ja['cards'] if c['s']==sid and str(c['l']).isdigit()]
    if not cards: continue
    best=(0,0)
    for d in range(-6,7):
        ok=sum(1 for c in cards if 0<=int(c['l'])-1+d<len(L) and nm(L[int(c['l'])-1+d][1]['n'])==nm(c['n']))
        if ok>best[0]: best=(ok,d)
    ok,d=best
    if ok<max(3,0.3*len(cards)): stats.append((sid,len(cards),ok,'rejeté')); continue
    n=0
    for c in cards:
        i=int(c['l'])-1+d
        if 'img' in c: continue
        j=None
        if 0<=i<len(L) and nm(L[i][1]['n'])==nm(c['n']): j=i
        else:
            w=[k for k in range(max(0,i-3),min(len(L),i+4)) if nm(L[k][1]['n'])==nm(c['n'])]
            if len(w)==1: j=w[0]
        if j is not None:
            c['ij']='https://www.pokemon-card.com'+L[j][1]['f']; n+=1
    done+=n; stats.append((sid,len(cards),ok,n))
dup=collections.Counter(c['ij'] for c in ja['cards'] if 'ij' in c)
for c in ja['cards']:
    if 'ij' in c and dup[c['ij']]>1: del c['ij']; done-=1
json.dump(ja,open('site/cards_ja.json','w'),ensure_ascii=False,separators=(',',':'))
print('images ajoutées',done,'| sets traités',len(stats))
for s in stats[:15]: print(s)
