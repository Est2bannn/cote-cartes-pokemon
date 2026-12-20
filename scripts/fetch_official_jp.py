"""Liste des cartes du site officiel japonais (pokemon-card.com), page par page et sans se presser."""
import json, subprocess, time, sys, os
URL='https://www.pokemon-card.com/card-search/resultAPI.php?keyword=&se_ta=&regulation_sidebar_form=all&pg=&illust=&sm_and_keyword=true&page='
out='data/official_jp.json'
cards=json.load(open(out)) if os.path.exists(out) else {}
page=1; maxp=607
while page<=maxp:
    for a in range(5):
        r=subprocess.run(['curl','-s','-m','40','-f',URL+str(page)],capture_output=True,text=True)
        if r.returncode==0:
            try: d=json.loads(r.stdout); break
            except Exception: pass
        time.sleep(3*(a+1))
    else:
        print('FAIL page',page,file=sys.stderr); page+=1; continue
    maxp=d.get('maxPage',maxp)
    for c in d['cardList']: cards[c['cardID']]={'f':c['cardThumbFile'],'n':c['cardNameAltText']}
    if page%25==0: json.dump(cards,open(out,'w'),ensure_ascii=False); print(page,len(cards),flush=True)
    page+=1; time.sleep(0.5)
json.dump(cards,open(out,'w'),ensure_ascii=False); print('done',len(cards))
