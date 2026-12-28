"""Weekly price update for thefoodie.nl.
Usage: python3 fetch_prices.py <checkjebon supermarkets.json> <data.json to write> [previous data.json]
Looks up every chosen product by exact name and pack size. If a product is gone, keeps last week's price and marks it 'stale'."""
import json,sys,datetime,re
from foodie_data import ING,REC,BLURB,KEYS,LAND,STEPS,IMG,ALLERGENS,HALAL,PACK
src={s['n']:s for s in json.load(open(sys.argv[1]))}
prev={};pread={}
if len(sys.argv)>3:
    try: _p=json.load(open(sys.argv[3])); prev=_p['ing']; pread=_p.get('read',{})
    except Exception: prev={}
def size(s):
    """pack size in grams or millilitres from a shop's size text ("1,5 l", "ca. 165 g", "3x150 g"), or None"""
    m=re.search(r'(?:(\d+)\s*x\s*)?(\d+(?:[.,]\d+)?)\s*(kilogram|kilo|kg|gram|gr|g|milliliter|ml|liter|cl|l)\b',(s or '').lower())
    if not m: return None
    return int(m[1] or 1)*float(m[2].replace(',','.'))*{'kilogram':1000,'kilo':1000,'kg':1000,'liter':1000,'l':1000,'cl':10}.get(m[3],1)
def find(shop,name,price,g,pack=None,note=None):
    """The product with this exact name and the pack we count with. Shops sell several sizes under one name,
    so the name alone is not enough (Albert Heijn's 175 g of mince once counted as 500 g).
    pack = the shop's own size text, from PACK, where our grams are not the size on the pack (drained, peeled, per piece).
    Two packs of the same size: the one closest to last week's price."""
    s=src.get(shop) or {'d':[],'u':''}; hits=[p for p in s['d'] if p['n']==name]
    if pack: hits=[p for p in hits if (p.get('s') or '').strip().lower()==pack.lower()]
    else:
        same=[p for p in hits if size(p.get('s')) and abs(size(p['s'])-g)<=.03*g]
        # one product whose size we cannot compare (no size given, or our grams are an estimate) is fine; a choice we cannot make is not
        if same: hits=same
        elif len(hits)>1 or (hits and size(hits[0].get('s')) and not note): hits=[]
    if not hits: return (None,None)
    return (min(hits,key=lambda p:abs(p['p']-price)),s['u'])
def kept(shop,item,old,p):
    """German and Belgian shops often hide the normal price of a product that is on offer (the reader marks it "o"). Then the last normal price we know stays,
    with its date in "since"; when we never saw one, the offer price counts and is marked. A price that is gone also keeps its date."""
    if LAND[shop]=='nl': return item
    known=old and old.get('n')==item['n'] and old.get('g')==item['g'] and not old.get('offer')
    if p and p.get('o'):
        if known: item['p']=old['p']; item['since']=old.get('since') or pread.get(shop) or _p['date']
        else: item['offer']=1
    elif not p and old and not old.get('since') and pread.get(shop): item['since']=pread[shop]
    return item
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
            p,base=find(shop,name,last,g,PACK.get((iid,shop,kind)),pk[3] if len(pk)>3 else None)
            if p: item={"n":name,"p":p['p'],"g":g,"u":base+p['l']}
            else:
                old=prev.get(iid,{}).get(shop,{}).get(kind)
                item=dict(old or {"n":name,"p":price,"g":g,"u":""}); item["stale"]=True; stale.append(f"{shop} {name}")
            item=kept(shop,item,prev.get(iid,{}).get(shop,{}).get(kind),p)
            if len(pk)>3: item["note"]=pk[3]
            e[shop][kind]=item
    for shop in KEYS:
        if not e[shop]:
            # another shop in the same country first; a Dutch price for a German or Belgian shop only when no shop there has the product (the page says so)
            # Aldi Belgium asks Aldi in the Netherlands first
            for other in sorted((k for k in KEYS if LAND[k] in (LAND[shop],'nl')),key=lambda k:(LAND[k]!=LAND[shop],shop=='aldibe' and not e[k].get("r"),shop=='aldibe' and k!='aldi')):
                if other!=shop and e[other] and not (LAND[shop]!='nl' and (e[other].get("r") or {}).get("est")):
                    src_item=e[other].get("r") or e[other].get("b")
                    e[shop]["r"]={"n":src_item["n"],"p":src_item["p"],"g":src_item["g"],"u":"","est":other}
                    break
    # products from the shop's halal range, used on the site when someone chooses halal
    for shop,pk in HALAL.get(iid,{}).items():
        old=prev.get(iid,{}).get("h",{}).get(shop); p,base=find(shop,pk[0],(old or {}).get("p",pk[1]),pk[2],PACK.get((iid,shop,'h')),pk[3] if len(pk)>3 else None)
        if p: item={"n":pk[0],"p":p['p'],"g":pk[2],"u":base+p['l']}
        else: item=dict(old or {"n":pk[0],"p":pk[1],"g":pk[2],"u":""}); item["stale"]=True; stale.append(f"{shop} {pk[0]}")
        if len(pk)>3: item["note"]=pk[3]
        e.setdefault("h",{})[shop]=item
    ing[iid]=e
dinners=[{"id":slug(n),"name":n,"blurb":BLURB.get(n,""),"lines":[[i,g] for i,g in lines],"min":STEPS.get(n,(0,[]))[0],"steps":STEPS.get(n,(0,[]))[1],"img":IMG.get(n)} for n,lines in REC]
# shops that are read once a week (vomar_spar.py, german_shops.py, aldi_be.py): the day of the last reading
read={k:src[k].get("read") or pread.get(k) for k in ("vomar","spar","dekamarkt","hit","globus","aldibe") if k in src}
out={"date":datetime.date.today().isoformat(),"read":{k:v for k,v in read.items() if v},"ing":ing,"dinners":dinners}
json.dump(out,open(sys.argv[2],'w'),ensure_ascii=False,indent=1)
print(f"wrote {sys.argv[2]}: {len(ing)} ingredients, {len(dinners)} dinners, {len(stale)} stale")
for s in stale: print("  stale:",s)
