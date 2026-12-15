"""Build the site: python3 build_site.py data.json template.html site/index.html"""
import sys,json
d=json.load(open(sys.argv[1]))
from foodie_data import AFF,SHOPS
d['aff']=AFF
# date and shop list are written into the page itself, so they show even without scripts
MONTHS=['januari','februari','maart','april','mei','juni','juli','augustus','september','oktober','november','december']
y,m,dd=map(int,d['date'].split('-'))
date=f"{dd} {MONTHS[m-1]} {y}"
own=[k for k in SHOPS if any(i.get(k) and ((i[k].get('r') and not i[k]['r'].get('est')) or i[k].get('b')) for i in d['ing'].values())]
names=[SHOPS[k] for k in own]
shops=names[0] if len(names)==1 else ', '.join(names[:-1])+' en '+names[-1]
s=json.dumps(d,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
html=open(sys.argv[2]).read().replace('__DATA__',s).replace('__DATE__',date).replace('__SHOPS__',shops)
open(sys.argv[3],'w').write(html)
print('built',sys.argv[3],date,shops)
