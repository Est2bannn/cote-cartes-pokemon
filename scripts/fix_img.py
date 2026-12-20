"""À lancer en dernier : retire les images TCGdex introuvables (data/broken_img.json) et les remplace par pokemontcg.io si possible."""
import json
bad=set(json.load(open('data/broken_img.json'))); pt=json.load(open('data/ptcg_img.json')); n=m=0
for f in ['site/cards.json','site/cards_ja.json','site/cards_more.json']:
    d=json.load(open(f))
    for c in d['cards']:
        if c['i'] in bad and c.get('img'): del c['img']; n+=1
        if not(c.get('img') or c.get('ij') or c.get('ig')) and c['i'] in pt: c['ig']=pt[c['i']]; m+=1
    json.dump(d,open(f,'w'),ensure_ascii=False,separators=(',',':'))
print('retirées',n,'ajoutées ig',m)
