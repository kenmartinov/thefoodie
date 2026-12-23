"""Which dinners got cheaper since last week's prices.
Finds the newest data.json in git history whose price date is at least 6 days
older than the current one, and compares the organic price per portion at the
shop the site shows for each dinner (same rules as the page's bioBest)."""
import json,subprocess,datetime
SHOP_ORDER=['ah','jumbo','lidl','aldi']

def _snapshots():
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

def same_weights(prev,cur):
    """Pack weights are set by hand. If we corrected one, use it for last week too, so a correction never looks like a price change."""
    for iid,i in (prev or {}).get('ing',{}).items():
        for k in SHOP_ORDER:
            for t in ('r','b'):
                a=(i.get(k) or {}).get(t); c=((cur['ing'].get(iid) or {}).get(k) or {}).get(t)
                if a and c and a.get('n')==c.get('n') and c.get('g'): a['g']=c['g']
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
