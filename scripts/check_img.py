"""Vérifie que chaque image TCGdex existe vraiment (HEAD) ; écrit data/broken_img.json (ids dont l'image est introuvable)."""
import json, urllib.request, concurrent.futures as cf, sys
cards=[]
for f in ['site/cards.json','site/cards_ja.json','site/cards_more.json']:
    cards+= [c for c in json.load(open(f))['cards'] if c.get('img')]
def chk(c):
    for a in range(3):
        try:
            r=urllib.request.urlopen(urllib.request.Request(c['img']+'/low.webp',method='HEAD'),timeout=30)
            return c['i'],r.status==200
        except urllib.error.HTTPError as e:
            if e.code==404: return c['i'],False
        except Exception: pass
    return c['i'],None
bad=[];unk=0
with cf.ThreadPoolExecutor(24) as ex:
    for n,(i,ok) in enumerate(ex.map(chk,cards)):
        if ok is False: bad.append(i)
        elif ok is None: unk+=1
        if n%2000==0: print(n,len(bad),unk,flush=True)
json.dump(bad,open('data/broken_img.json','w'))
print('done',len(cards),len(bad),unk)
