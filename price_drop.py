"""Which dinners got cheaper since last week's prices.
Finds the newest data.json in git history whose price date is at least 6 days
older than the current one, and compares the organic price per portion at the
shop the site shows for each dinner (same rules as the page's bioBest)."""
import json,subprocess,datetime
SHOP_ORDER=['ah','jumbo','aldi','vomar','spar','dekamarkt','hit','globus']

# On 28 Dec 2026 update.sh skipped the reading of these shops and old prices from the public price file came in instead.
# Their prices of that day are replaced by our own reading of the day before, or the site would report price changes that never happened.
WRONG={'2026-12-28':('vomar','spar','dekamarkt')}
def _snapshots():
    """every data.json in git, newest first, with the WRONG days put right"""
    held=[]
    for s in _raw():
        if s.get('date') in WRONG: held.append(s); continue
        for h in held:
            for iid,i in h['ing'].items():
                for k in WRONG[h['date']]:
                    good=(s['ing'].get(iid) or {}).get(k)
                    if good: i[k]=good
                    else: i.pop(k,None)
            yield h
        held=[]
        yield s

def _raw():
    try:
        hs=subprocess.run(['git','log','--format=%H','--','data.json'],capture_output=True,text=True,timeout=30).stdout.split()
    except Exception: return
    for h in hs:
        try:
            yield json.loads(subprocess.run(['git','show',h+':data.json'],capture_output=True,text=True,timeout=30).stdout)
        except Exception: continue

def previous(cur_date):
    d0=datetime.date.fromisoformat(cur_date)
    for s in _snapshots():
        try:
            if (d0-datetime.date.fromisoformat(s['date'])).days>=6: return s
        except Exception: continue
    return None

def _same(a,b):
    """the same product and pack? Shops sell several sizes under one name, the link tells them apart"""
    return a.get('n')==b.get('n') and (not a.get('u') or not b.get('u') or a['u']==b['u'])

def same_weights(prev,cur):
    """Only a shop changing its price may look like a price change. Pack weights are set by hand: if we corrected one, use it for last week too.
    Another product, or a price that was or is borrowed from another shop, counts as unchanged."""
    for iid,i in (prev or {}).get('ing',{}).items():
        for k in SHOP_ORDER:
            for t in ('r','b'):
                a=(i.get(k) or {}).get(t); c=((cur['ing'].get(iid) or {}).get(k) or {}).get(t)
                if not a or not c: continue
                if not _same(a,c) or a.get('est') or c.get('est'): a.update(p=c['p'],g=c.get('g'))
                elif c.get('g'): a['g']=c['g']
    return prev

def _full_bio(data,dish,shop):
    """cost and organic share when every line that has an organic product uses it"""
    cost=bio=tot=0
    for iid,g in dish['lines']:
        s=(data['ing'].get(iid) or {}).get(shop)
        if not s: return None
        p=s.get('b') or s.get('r')
        if not p or not p.get('g'): return None
        cost+=p['p']/p['g']*g; tot+=g
        if s.get('b'): bio+=g
    return cost,(bio/tot if tot else 0)

def _cheap_reg(data,dish,shops):
    """lowest regular cost per portion over all shops (organic only where no regular exists)"""
    best=None
    for k in shops:
        cost=0
        for iid,g in dish['lines']:
            s=(data['ing'].get(iid) or {}).get(k)
            p=s and (s.get('r') or s.get('b'))
            if not p or not p.get('g'): cost=None;break
            cost+=p['p']/p['g']*g
        if cost is not None and (best is None or cost<best): best=cost
    return best

def best_shop(data,dish,shops):
    opts=[(k,_full_bio(data,dish,k)) for k in shops]
    opts=[(k,v) for k,v in opts if v]
    if not opts: return None
    return sorted(opts,key=lambda kv:(-kv[1][1],kv[1][0]))[0][0]

def prices(prev,shops):
    """last week's pack prices, trimmed for the page: {ingredient: {shop: [reg price, reg grams, bio price, bio grams]}}"""
    if not prev: return None
    out={}
    for iid,i in prev.get('ing',{}).items():
        row={}
        for k in shops:
            s=i.get(k) or {}
            r,b=s.get('r') or {},s.get('b') or {}
            v=[r.get('p'),r.get('g'),b.get('p'),b.get('g')]
            if any(x is not None for x in v): row[k]=v
        if row: out[iid]=row
    return {'date':prev['date'],'ing':out}

def _pack(data,iid,shop,t,now):
    """the shop's own price of this product in a data.json, or None"""
    p=((data['ing'].get(iid) or {}).get(shop) or {}).get(t)
    return p['p'] if p and _same(p,now) and not p.get('est') else None

FROZEN_DAYS,FROZEN_MIN=7,50
def history(cur,shops,keep=26):
    """for the prices page (#prijzen): every price date we have (the newest `keep`), and per shop
    ix     what 100 euros of the same products on the first date cost on each date. Each step compares only products known on both dates.
    n      number of products in the last step
    frozen date since which not one price moved, when that is so long that the source must be standing still (no shop does that), else None
    items  the products that changed: [ingredient, 'r' or 'b', price on each date (None = unknown)]"""
    by={cur['date']:cur}
    for s in _snapshots():
        if s.get('date','9')<cur['date']: by.setdefault(s['date'],s)
    dates=sorted(by)[-keep:]; snaps=[by[d] for d in dates]; out={'dates':dates,'shops':{}}
    for k in shops:
        rows={}
        for iid,i in cur['ing'].items():
            for t in ('r','b'):
                p=(i.get(k) or {}).get(t)
                if p and not p.get('est') and p['n'] not in rows: rows[p['n']]=[iid,t,[_pack(s,iid,k,t,p) for s in snaps]]
        ix,n,since=[100.0],0,dates[0]
        for j in range(1,len(dates)):
            both=[(v[j-1],v[j]) for _,_,v in rows.values() if v[j-1] is not None and v[j] is not None]
            n=len(both); a,b=sum(x for x,_ in both),sum(y for _,y in both)
            ix.append(ix[-1]*b/a if a else ix[-1])
            if any(x!=y for x,y in both): since=dates[j]
        # a shop that came later has stood still since its own first date at most
        first=next((dates[j] for j in range(len(dates)) if any(v[j] is not None for _,_,v in rows.values())),dates[-1]); since=max(since,first)
        days=(datetime.date.fromisoformat(dates[-1])-datetime.date.fromisoformat(since)).days
        out['shops'][k]={'ix':[round(x,2) for x in ix],'n':n,'frozen':since if days>=FROZEN_DAYS and n>=FROZEN_MIN else None,
            'items':[r for r in rows.values() if len({x for x in r[2] if x is not None})>1]}
    return out

def drops(cur,shops,min_pct=3,min_eur=0.05,prev=False):
    if prev is False: prev=previous(cur['date'])
    nxt=datetime.date.fromisoformat(cur['date'])
    nxt+=datetime.timedelta(days=(5-nxt.weekday())%7 or 7)  # next Saturday
    out={'prev':prev['date'] if prev else None,'next':nxt.isoformat(),'list':[]}
    if not prev: return out
    pd={x['id']:x for x in prev['dinners']}
    for x in cur['dinners']:
        k=best_shop(cur,x,shops)
        if not k or x['id'] not in pd: continue
        now=_full_bio(cur,x,k); was=_full_bio(prev,x,k)
        if not now or not was: continue
        diff=was[0]-now[0]
        rn=_cheap_reg(cur,x,shops); rw=_cheap_reg(prev,x,shops)
        if diff>=min_eur and diff/was[0]*100>=min_pct and rn and rw:
            out['list'].append({'id':x['id'],'was':round(was[0],2),'now':round(now[0],2),'shop':k,
                'gap_was':round(was[0]-rw,2),'gap_now':round(now[0]-rn,2)})
    out['list'].sort(key=lambda r:(r['now']-r['was'])/r['was'])
    out['list']=out['list'][:8]
    return out

if __name__=='__main__':
    import sys
    cur=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'data.json'))
    print(json.dumps(drops(cur,SHOP_ORDER),indent=1))
