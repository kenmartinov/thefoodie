"""Build the site in five languages.
Usage: python3 build_site.py data.json template.html site/index.html
Writes site/index.html (Dutch) and site/de/, site/en/, site/fr/, site/tr/ index.html next to it."""
import sys,json,os,copy,datetime,html,hashlib,subprocess
from foodie_data import AFF,SHOPS,LAND,SUPA,OWNER,CONTACT,FEEDBACK,UNITS,VEG,FISH,MEAT,PLANT,NOTVEGA,WITHMEAT,NOTHALAL,HALAL,STEP_ALLERGENS,FRUIT,EAT_SOON,FREEZE,AISLE,ALT,PORK
from day_data import MEALS
from i18n_ui import UI,LANGS,LABEL,NOTE,date_txt
import i18n_de,i18n_en,i18n_fr,i18n_tr
from sides import SIDES,FIT,DEFAULT
import price_drop
import thermomix
TR={"de":i18n_de,"en":i18n_en,"fr":i18n_fr,"tr":i18n_tr}
SITE="https://thefoodie.nl/"
base=json.load(open(sys.argv[1]))
tpl=open(sys.argv[2]).read()
out_nl=sys.argv[3]; root=os.path.dirname(out_nl)
# shops that have their own prices (same rule as the page)
own=[k for k in SHOPS if any(i.get(k) and ((i[k].get('r') and not i[k]['r'].get('est')) or i[k].get('b')) for i in base['ing'].values())]
PREV=price_drop.same_weights(price_drop.previous(base['date']),base)
lands=[l for l in dict.fromkeys(LAND.values()) if any(LAND[k]==l for k in own)] # countries with shops, the Netherlands first
own_in=lambda l:[k for k in own if LAND[k]==l]
assert all(f"{k}:'{l}'" in tpl.split('const LANDOF={')[1].split('}')[0] for k,l in LAND.items()),'LANDOF in template.html differs from LAND in foodie_data.py'
# best prices are compared within a country; the page shows the ones of the visitor's shops
DROP=price_drop.drops(base,own_in('nl'),prev=PREV)
for l in lands[1:]: DROP['list']+=price_drop.drops(base,own_in(l),prev=PREV)['list']
HIST=price_drop.history(base,own)
# shops read on an earlier day than the rest (Vomar and Spar are read once a week)
READ={k:v for k,v in base.get('read',{}).items() if k in own and v!=base['date'] and not HIST['shops'][k]['frozen']}
# a shop whose source stands still gets no "same price as last week": we do not know
PREVP=price_drop.prices(PREV,[k for k in own if not HIST['shops'][k]['frozen']])
# protein, fat, carbs, sugar, fibre per 100 g from NEVO-online 2025/9.0 (RIVM, CC BY 4.0), via nevo/map.csv
import csv
def _num(v):
    try: return float(v.replace(',','.'))
    except Exception: return None
try:
    _rows=list(csv.reader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'nevo','NEVO2025_v9.0.csv'),encoding='utf-8',errors='replace'),delimiter='|'))
    _h=_rows[0]; _ix=[_h.index(c) for c in ('PROT (g)','FAT (g)','CHO (g)','SUGAR (g)','FIBT (g)')]
    _nv={r[_h.index('NEVO-code')]:[_num(r[i]) for i in _ix] for r in _rows[1:]}
    for _r in csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'nevo','map.csv'))):
        v=_nv.get(_r['nevo_code'])
        if v and None not in v and _r['ingredient_id'] in base['ing']: base['ing'][_r['ingredient_id']]['nv']=[round(x,1) for x in v]
except FileNotFoundError: pass
thermomix.check(base['dinners'])
assert not set(NOTHALAL)&set(HALAL) and set(NOTHALAL)|set(HALAL)==set(MEAT),('every meat belongs in NOTHALAL or HALAL',set(MEAT)^(set(NOTHALAL)|set(HALAL)))
assert not set(EAT_SOON)&set(FREEZE) and set(EAT_SOON)|set(FREEZE)<=set(base['ing']),'EAT_SOON and FREEZE: unknown or double ingredient'
_ai=[i for a in AISLE.values() for i in a]
assert sorted(_ai)==sorted(base['ing']),('AISLE: missing, unknown or double',set(base['ing'])^set(_ai),{i for i in _ai if _ai.count(i)>1})
for _k,_v in ALT.items():
    assert {_k,*_v}<=set(base['ing']) and _k not in _v,('ALT: unknown ingredient',_k,_v)
    for _s,_n in ((PORK,'pork'),(MEAT,'meat'),(set(MEAT)|set(FISH)|set(NOTVEGA),'not vegetarian')):
        assert _k in _s or not set(_v)&set(_s),('ALT: swap is '+_n,_k,_v)
# which shops are near each postcode (shops_near.py)
NEAR=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'near.json')))
assert set(NEAR['shops'])>=set(own_in('nl')),('run shops_near.py for the new shop',set(own_in('nl'))-set(NEAR['shops']))
for lang in LANGS:
    u={k:v[lang] for k,v in UI.items()}
    d=copy.deepcopy(base); d['aff']=AFF; d['lang']=lang; d['t']=u; d['units']=UNITS;d['veg']=VEG;d['fish']=FISH;d['meat']=MEAT;d['plant']=PLANT;d['notvega']=NOTVEGA;d['withmeat']=WITHMEAT;d['nothalal']=NOTHALAL+NOTVEGA;d['halal']=sorted(HALAL);d['fruit']=FRUIT;d['keep']={'f':EAT_SOON,'z':FREEZE};d['aisle']=AISLE;d['alt']=ALT
    for x in d['ing'].values(): # remarks at the German and Belgian shops, in the visitor's language; "gs" = the weight is an estimate
        for k in SHOPS:
            if LAND[k]!='nl':
                for pr in x.get(k,{}).values():
                    if pr.get('note'):
                        if 'geschat' in pr['note']: pr['gs']=1
                        pr['note']=NOTE[pr['note']][lang]
    d['meals']=[dict(m,name=m['name'][lang],how=m['how'][lang],img=dict(m['img'],file=('' if lang=='nl' else '../')+m['img']['file']) if m['img'] and os.path.exists(os.path.join('site',m['img']['file'])) else None) for m in MEALS]
    d['sides']={k:{'parts':v['parts'],'min':v['min'],'name':v[lang][0],'step':v[lang][1]} for k,v in SIDES.items()}; d['fit']=FIT; d['fit0']=DEFAULT
    d['drop']=dict(DROP,prev_txt=date_txt(lang,DROP['prev']) if DROP['prev'] else '',next_txt=date_txt(lang,DROP['next']))
    if PREVP: d['prev']=dict(PREVP,txt=date_txt(lang,PREVP['date']))
    d['date_txt']=date_txt(lang,base['date']); d['old_txt']={k:date_txt(lang,v['frozen']) for k,v in HIST['shops'].items() if v['frozen']}
    d['day_txt']={k:date_txt(lang,v) for k,v in READ.items()}
    d['near']=NEAR
    d['hist']=dict(HIST,base=PREV['date'] if PREV else None)
    d['feedback']=FEEDBACK
    if SUPA.get('url') and SUPA.get('key') and CONTACT: d['supa']=SUPA
    for iid,i in d['ing'].items():
        i['name']=(i18n_tr.pick(i18n_tr.ING,iid,i18n_en.ING[iid]) if lang=='tr' else TR[lang].ING[iid]) if lang!='nl' else i['name'].split(' (')[0]
    for x in d['dinners']:
        tm=thermomix.build(x['id'],lang)
        if tm: x['tm']=tm
        if x['id'] in STEP_ALLERGENS: x['al']=STEP_ALLERGENS[x['id']]
        if lang!='nl':
            n,b,s=i18n_tr.pick(i18n_tr.DISH,x['name'],i18n_en.DISH[x['name']]) if lang=='tr' else TR[lang].DISH[x['name']]
            x['name'],x['blurb'],x['steps']=n,b,s
            if x.get('img'): x['img']['file']='../'+x['img']['file']
    date=date_txt(lang,d['date'])
    NM={k:u.get('shop_'+k,v) for k,v in SHOPS.items()} # Aldi Belgium has a name per language
    join=lambda ks:', '.join(ks[:-1])+u['and']+ks[-1] if len(ks)>1 else ks[0]
    # one date when every shop is fresh, else a date per group; same rule as priceTxt() on the page
    def price_dates(ks):
        old={}
        for k in ks:
            if HIST['shops'][k]['frozen']: old.setdefault(HIST['shops'][k]['frozen'],[]).append(NM[k])
        new={}
        for k in ks:
            if not HIST['shops'][k]['frozen']: new.setdefault(READ.get(k,d['date']),[]).append(NM[k])
        if old or len(new)>1: return '; '.join([u['pd_new'].replace('{shops}',join(v)).replace('{date}',date_txt(lang,f)) for f,v in sorted(new.items(),reverse=True)]+[u['pd_old'].replace('{shops}',join(v)).replace('{date}',date_txt(lang,f)) for f,v in sorted(old.items())])
        return u['prices_of'].replace('{date}',date_txt(lang,next(iter(new))))
    lead=lambda p,l='nl':u.get('all_lead_'+l,u['all_lead']).replace('{prices}',p[0].lower()+p[1:] if lang in('nl','en','fr') and p.startswith(u['prices_of'].split(' ')[0]) else p)
    shops,prices=join([SHOPS[k] for k in own_in('nl')]),price_dates(own_in('nl'))
    # the same texts for the other countries with shops; the page puts them in place when the visitor picks that country
    d['lt']={}
    for l in lands[1:]:
        p=price_dates(own_in(l))
        d['lt'][l]={'hero_p':u['hero_p'].replace('{shops}',join([NM[k] for k in own_in(l)])),'prices':p,'all_lead':lead(p,l),'sources':u['sources_'+l],'cost_note':u['cost_note_'+l],
            'next_txt':date_txt(lang,(datetime.date.fromisoformat(base['date'])+datetime.timedelta(days=7)).isoformat())}
    fill={k:html.escape(v,quote=True) for k,v in u.items()}
    for k in u:
        if k.startswith('hs_'): fill[k]=u[k] # these have <b> around button names
    fill['hs_i1']=u['hs_i1'].replace('</b>','</b> <svg class="ic" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 9.5H5.5v11h13v-11H16"/><path class="rp" d="M12 14.5V3.2M8.4 6.6L12 3l3.6 3.6"/></svg>',1) # the share icon, next to its name
    fill['hero_p']=html.escape(u['hero_p']).replace('{shops}',shops)
    fill['prices_of']=html.escape(prices)
    fill['all_lead']=html.escape(lead(prices))
    fill['sources']=html.escape(u['sources']).replace('{link}','<a href="https://github.com/supermarkt/checkjebon">checkjebon</a>').replace('{date}',date)
    fill['lang']=lang
    fill['root']='' if lang=='nl' else '../'
    pb=u['privacy_body']
    rest=pb[pb.index('</p>')+4:]
    if OWNER and CONTACT: pb=pb.replace('{owner}',html.escape(OWNER)).replace('{contact}',html.escape(CONTACT))
    elif CONTACT: pb=u['privacy_anon'].replace('{contact}',html.escape(CONTACT))+rest
    else: pb=rest
    fill['privacy_body']=pb
    # the umbrella site speaks English, Dutch and Turkish; the other languages get its English version
    vp=f'<a href="https://vollepanza.nl/?lang={lang if lang in ("nl","tr") else "en"}" target="_blank" rel="noopener">Volle Panza</a>'
    fb=f'<a href="mailto:{FEEDBACK}">{FEEDBACK}</a>'
    for k in ('vp','who1','who3'): fill[k]=html.escape(u[k]).replace('{vp}',vp).replace('{fb}',fb)
    fill['lang_options']=''.join(f'<option value="{l}"{" selected" if l==lang else ""}>{LABEL[l]}</option>' for l in LANGS)
    fill['hreflang']='\n'.join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{"" if l=="nl" else l+"/"}">' for l in LANGS)+f'\n<link rel="alternate" hreflang="x-default" href="{SITE}">'
    # preview of shared links: apps need full addresses; ?v= changes with the picture so they fetch the new one
    fill['og_locale']=u['locale'].replace('-','_')
    fill['page_url']=SITE+('' if lang=='nl' else lang+'/')
    share=f'share-{lang}.jpg'
    fill['share_img']=f"{SITE}{share}?v={hashlib.md5(open(os.path.join(root,share),'rb').read()).hexdigest()[:8]}"
    page=tpl
    for k,v in fill.items(): page=page.replace('{{'+k+'}}',v)
    assert '{{' not in page.split('<script id="data"')[0], [l for l in page.splitlines() if '{{' in l][:3]
    s=json.dumps(d,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
    page=page.replace('__DATA__',s)
    out=out_nl if lang=='nl' else os.path.join(root,lang,'index.html')
    os.makedirs(os.path.dirname(out),exist_ok=True)
    open(out,'w').write(page)
    # the shortcut on a phone or computer (see "shortcut on the home screen" in template.html); starts in the language it was made in
    icon=lambda n,p='any':{"src":f"/icon-{n}{'-round' if p=='maskable' else ''}.png","sizes":f"{n}x{n}","type":"image/png","purpose":p}
    json.dump({"id":"/","name":"thefoodie.nl","short_name":"thefoodie","description":u['meta_desc'],"lang":lang,"start_url":"./","scope":"/",
      "display":"standalone","background_color":"#F7F3EA","theme_color":"#2F5D3A","icons":[icon(192),icon(512),icon(512,'maskable')],
      "shortcuts":[{"name":u['sm_week'],"url":"./#week"},{"name":u['sm_go'],"url":"./#winkel"}]},
      open(os.path.join(os.path.dirname(out),'app.webmanifest'),'w'),ensure_ascii=False,indent=1)
    print('built',out,date,shops)
if i18n_tr.MISSING: print('Turkish missing, English shown (add to i18n_tr.py):',', '.join(i18n_tr.MISSING))
# The weekly run that first pulls Turkish still has the old update.sh in memory, which does not add site/tr.
# Left unstaged, that page would block the next week's git pull. Can go once update.sh has run once with site/tr in it.
if os.path.exists('supermarkets.json'): subprocess.run(['git','add',os.path.join(root,'tr','index.html')],check=False)
