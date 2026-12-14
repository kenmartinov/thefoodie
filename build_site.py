"""Build the site: python3 build_site.py data.json template.html site/index.html"""
import sys,json
d=json.load(open(sys.argv[1]))
from foodie_data import AFF
d['aff']=AFF
s=json.dumps(d,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
open(sys.argv[3],'w').write(open(sys.argv[2]).read().replace('__DATA__',s))
print('built',sys.argv[3])
