"""Ajoute le champ k (nom français de l'espèce) aux cartes JA/zh/id/th via leur n° de Pokédex, pour retrouver « Dracaufeu » parmi les cartes japonaises. À lancer en dernier."""
import json,glob,os,collections
names=collections.defaultdict(list)
for f in glob.glob('data/raw/*.json'):
    d=json.load(open(f))
    dx=d.get('dexId') or []
    if len(dx)==1: names[dx[0]].append(d['name'])
sp={k:min(v,key=lambda s:(len(s),s)) for k,v in names.items()}
dirs=['raw_ja','raw_zh-tw','raw_zh-cn','raw_id','raw_th']
tot=0
for f in ['site/cards_ja.json','site/cards_more.json']:
    d=json.load(open(f));n=0
    for c in d['cards']:
        fn=c['i'].replace('/','_')+'.json'
        for dr in dirs:
            p=f'data/{dr}/{fn}'
            if os.path.exists(p):
                dx=(json.load(open(p)).get('dexId') or [])
                if dx and dx[0] in sp: c['k']=' '.join(dict.fromkeys(sp[x] for x in dx if x in sp)); n+=1
                break
    json.dump(d,open(f,'w'),ensure_ascii=False,separators=(',',':'))
    print(f,n,len(d['cards']));tot+=n
