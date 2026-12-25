"""Daily price update for thefoodie.nl.
Usage: python3 fetch_prices.py <checkjebon supermarkets.json> <data.json to write> [previous data.json]
Looks up every chosen product by exact name. If a product is gone, keeps the last known price and marks it 'stale'."""
import json,sys,datetime,re
from foodie_data import ING,REC,BLURB,KEYS,STEPS,IMG,ALLERGENS,HALAL
src={s['n']:s for s in json.load(open(sys.argv[1]))}
prev={}
if len(sys.argv)>3:
    try: prev=json.load(open(sys.argv[3]))['ing']
    except Exception: prev={}
def find(shop,name,price):
    """Exact name match. Several hits with the same name (common at Lidl):
    prefer the one at last week's price, else the one closest to it."""
    s=src[shop]; hits=[p for p in s['d'] if p['n']==name]
    if not hits: return (None,None)
    return (min(hits,key=lambda p:abs(p['p']-price)),s['u'])
def slug(t): return re.sub(r'[^a-z0-9]+','-',t.lower()).strip('-')
ing={};stale=[]
for iid,nm,kcal,picks in ING:
    e={"name":nm,"kcal":kcal,"al":ALLERGENS.get(iid,[])}
    for shop,(kr,kb) in KEYS.items():
        e[shop]={}
        for kind,key in (("r",kr),("b",kb)):
            if key not in picks: continue
            pk=picks[key]; name,price,g=pk[:3]
            last=prev.get(iid,{}).get(shop,{}).get(kind,{}).get("p",price)
            p,base=find(shop,name,last)
            if p: item={"n":name,"p":p['p'],"g":g,"u":base+p['l']}
            else:
                old=prev.get(iid,{}).get(shop,{}).get(kind)
                item=dict(old or {"n":name,"p":price,"g":g,"u":""}); item["stale"]=True; stale.append(f"{shop} {name}")
            if len(pk)>3: item["note"]=pk[3]
            e[shop][kind]=item
    for shop in KEYS:
        if not e[shop]:
            for other in KEYS:
                if other!=shop and e[other]:
                    src_item=e[other].get("r") or e[other].get("b")
                    e[shop]["r"]={"n":src_item["n"],"p":src_item["p"],"g":src_item["g"],"u":"","est":other}
                    break
    # products from the shop's halal range, used on the site when someone chooses halal
    for shop,pk in HALAL.get(iid,{}).items():
        old=prev.get(iid,{}).get("h",{}).get(shop); p,base=find(shop,pk[0],(old or {}).get("p",pk[1]))
        if p: item={"n":pk[0],"p":p['p'],"g":pk[2],"u":base+p['l']}
        else: item=dict(old or {"n":pk[0],"p":pk[1],"g":pk[2],"u":""}); item["stale"]=True; stale.append(f"{shop} {pk[0]}")
        if len(pk)>3: item["note"]=pk[3]
        e.setdefault("h",{})[shop]=item
    ing[iid]=e
dinners=[{"id":slug(n),"name":n,"blurb":BLURB.get(n,""),"lines":[[i,g] for i,g in lines],"min":STEPS.get(n,(0,[]))[0],"steps":STEPS.get(n,(0,[]))[1],"img":IMG.get(n)} for n,lines in REC]
out={"date":datetime.date.today().isoformat(),"ing":ing,"dinners":dinners}
json.dump(out,open(sys.argv[2],'w'),ensure_ascii=False,indent=1)
print(f"wrote {sys.argv[2]}: {len(ing)} ingredients, {len(dinners)} dinners, {len(stale)} stale")
for s in stale: print("  stale:",s)
