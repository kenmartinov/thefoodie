"""Match thefoodie ingredients to NEVO-online 2025/9.0 foods and write nevo/map.csv.
Usage (from the repo root): python3 nevo/make_map.py [--apply]
--apply also writes the NEVO kcal into ING in foodie_data.py.
Source: Dutch Food Composition Database, NEVO-online version 2025/9.0,
National Institute for Public Health and the Environment (RIVM). License: CC BY 4.0."""
import csv,re,sys
sys.path.insert(0,'.')
import foodie_data as f
# ingredient id: (NEVO code, note). A note marks a doubtful match. None = no NEVO food fits, kcal kept.
M={
'aardappelen':(1,''),'krieltjes':(2,''),'winterpeen':(2728,''),'uien':(63,''),'runderlappen':(1414,''),
'boter':(310,''),'boerenkool':(959,''),'rookworst':(324,''),'melk':(286,''),
'spekjes':(3025,'NEVO has no spekblokjes; mager rookspek used'),'spaghetti':(4,''),'rundergehakt':(1405,''),
'tomatenblokjes':(2293,''),'knoflook':(830,''),'parmigiano':(718,''),'rijst':(5,''),'kipfilet':(1634,''),
'eieren':(2769,''),'wokgroente':(5270,'roerbakmix oosterse'),'ketjap':(1215,''),'macaroni':(4,''),
'hamblokjes':(784,'achterham used for hamblokjes'),'geraspte kaas':(2757,''),'tomatenpuree':(141,''),
'paprika':(884,''),'spliterwten':(686,''),'prei':(562,''),'knolselderij':(558,''),'kokosmelk':(2290,''),
'kerrie':(1223,'Kerrie djawa is the only curry powder in NEVO'),'bloem':(220,''),'stroop':(3242,''),
'kidneybonen':(3184,''),'mais':(2900,''),'zalmfilet':(1587,'farmed salmon'),'broccoli':(921,''),
'zuurkool':(73,''),'andijvie':(7,''),'hoh gehakt':(1434,''),'sperziebonen':(50,''),'slavink':None,
'mie':(4,'NEVO has no dry egg noodles; dry white pasta used'),'bamigroente':(5263,''),'soepgroente':(75,''),
'soepballetjes':(908,'tinned soup balls'),'bouillon':(429,''),'stokbrood':(2793,''),'creme fraiche':(1808,''),
'kibbeling':(818,'NEVO has no kibbeling; fried lekkerbekje used'),'friet':(1456,''),'ijsbergsla':(1399,''),
'rode linzen':(120,'NEVO has no dry red lentils; dry green/brown used'),'spinazie':(1146,''),'wraps':(2359,''),
'lasagne':(4,'dry white pasta'),'rode kool':(2710,''),'witlof':(67,''),'doperwten':(134,''),'drumsticks':(2090,''),
'appelmoes':(179,''),'risottorijst':(5,'white rice used for risotto rice'),'champignons':(19,''),'satesaus':(616,''),
'penne':(4,''),'couscous':(1889,''),'courgette':(922,''),'bloemkool':(14,''),'vissticks':(815,''),'pesto':(2178,''),
'kapucijners':(196,''),
'tomaten':(2734,''),'cherrytomaten':(2731,''),'komkommer':(2739,''),'rucola':(2736,''),'verse spinazie':(51,''),
'rode ui':(5459,''),'sjalotten':None,'aubergine':(10,''),'pompoen':(682,''),'zoete aardappel':(671,''),
'bleekselderij':(557,''),'venkel':(849,''),'spruitjes':(564,''),'rode bieten':(958,''),'peultjes':(35,''),
'tauge':(58,''),'paksoi':(1892,''),'spitskool':(53,''),'avocado':(689,''),'lente-ui':(63,'NEVO has no spring onion; raw onion used'),'gember':(832,''),
'rode peper':(2524,''),'citroen':(158,''),'limoen':(691,''),'verse kruiden':(128,'peterselie'),'appels':(875,''),
'diepvries groente':(1139,''),'fusilli':(4,''),'tagliatelle':(4,'egg pasta; dry white pasta used'),
'volkoren pasta':(811,''),'zilvervliesrijst':(712,''),'basmatirijst':(5,'white rice'),'bulgur':(1015,''),
'quinoa':(3153,''),'havermout':(213,''),'rijstnoedels':(5,'NEVO has only boiled rice noodles; dry white rice used'),'gnocchi':(5418,''),'tortellini':None,
'bladerdeeg':None,'paneermeel':(1013,''),'maizena':(215,''),'suiker':(377,''),'pita':(2790,''),'naan':None,
'hamburgerbroodjes':(230,'soft white roll'),'tortillachips':(1937,''),
'taco schelpen':(1937,'NEVO has no taco shells; tortilla chips used'),'kookroom':(2275,''),'slagroom':(299,''),
'griekse yoghurt':(2503,''),'kwark':(305,''),'roomkaas':(719,'Mon Chou'),'mozzarella':(1955,''),'feta':(3362,''),
'halloumi':(3045,'NEVO has no halloumi; Turkish sheep/goat cheese used'),'goudse kaas':(2757,''),'yoghurt':(1502,''),
'kippendijen':(1305,'NEVO has no thigh fillet; chicken without skin used'),
'kipshoarma':(1305,'NEVO has only pork shoarma; chicken without skin used'),'kipgehakt':(3139,''),
'speklappen':(1432,''),'varkenshaas':(1422,''),'karbonade':(1425,''),'braadworst':(1417,''),'hamplakjes':(784,''),
'chorizo':(2996,''),'hamburgers':(1435,''),'biefstuk':(1400,''),'kalkoenfilet':(1936,''),'kabeljauw':(820,''),
'witvis':(3318,'Alaska koolvis'),'tonijn blik':(1590,''),'garnalen':(348,''),'gerookte zalm':(1096,''),
'bacon':(639,''),'tofu':(5519,''),'tempeh':(5573,''),'kikkererwten':(3185,''),'zwarte bonen':(5176,''),
'witte bonen':(3049,''),'bonen in tomatensaus':(197,''),'vegagehakt':(5561,''),'groene linzen':(5169,''),
'olijfolie':(601,''),'zonnebloemolie':(317,''),'sojasaus':(5470,''),'sambal':(1232,''),'mosterd':(824,''),
'mayonaise':(451,''),'ketchup':(462,''),'honing':(443,''),'passata':(2498,''),'pastasaus':(1524,''),
'currypasta':(2473,'NEVO has no Thai curry paste; kruidenpasta/boemboe used'),'pindakaas':(455,''),
'pijnboompitten':(2176,''),'cashewnoten':(199,''),'walnoten':(206,''),'kippenbouillon':(429,''),
'runderbouillon':(429,''),'paprikapoeder':(1229,''),'komijn':(827,''),
'italiaanse kruiden':(1228,'dried oregano used for the herb mix'),'kaneel':(826,''),
'tacokruiden':(1221,'chilipoeder used for the spice mix'),'olijven':(3336,''),'augurken':(132,''),
'azijn':(2615,''),'tomatensoep':(800,'vegetable soup, ready made'),'sesamzaad':(838,''),
'volkorenbrood':(246,''),'muesli':(2809,''),'banaan':(151,''),'blauwe bessen':(152,''),'mandarijn':(165,''),'peer':(2748,''),
'cottage cheese':(654,''),'knackebrod':(1779,''),'hummus':(3207,''),
'sinaasappel':(171,''),'kiwi':(1056,''),'druiven':(160,''),'aardbeien':(148,''),'frambozen':(161,''),'dadels':(181,''),
'rozijnen':(33,''),'amandelen':(5049,''),'chiazaad':(3447,''),'sojadrink':(3180,''),'sojayoghurt':(5247,'some shops sell a sweetened one'),
'edamame':(971,'cooked soya beans'),'roggebrood':(242,''),'rijstwafels':(3325,''),'witte bollen':(2351,'white bread used'),'haring':(350,''),
'mosselen':(5326,''),'geitenkaas':(1650,''),'radijs':(124,''),'pompoenpitten':(2806,''),'kappertjes':(2402,''),
'boemboe rendang':(2473, 'kruidenpasta/boemboe'),'rotivellen':(2312, 'sada roti'),'ras el hanout':None,
}
N={int(r['nevo_code']):r for r in csv.DictReader(open('nevo/nevo.csv',encoding='utf-8'))}
ids=[i[0] for i in f.ING];old={i[0]:i[2] for i in f.ING}
assert set(ids)==set(M),(set(ids)^set(M))
w=csv.writer(open('nevo/map.csv','w',newline='',encoding='utf-8'))
w.writerow(['ingredient_id','nevo_code','nevo_name','kcal_100g','old_kcal','doubtful'])
new={}
for i in ids:
    m=M[i]
    if m is None: w.writerow([i,'','',old[i],old[i],'no NEVO match; old kcal kept']);continue
    r=N[m[0]];k=round(float(r['kcal_100g']));new[i]=k
    w.writerow([i,m[0],r['dutch_name'],k,old[i],m[1]])
print(len(new),'matched,',sum(1 for v in M.values() if v and v[1]),'doubtful,',sum(1 for v in M.values() if v is None),'no match')
if '--apply' in sys.argv:
    s=open('foodie_data.py',encoding='utf-8').read();n=0
    for i,k in new.items():
        pat=re.compile(r'^(\("'+re.escape(i)+r'","[^"]*",)(\d+(?:\.\d+)?)(,)',re.M)
        s,c=pat.subn(lambda m:m.group(1)+str(k)+m.group(3),s);assert c==1,(i,c);n+=c
    open('foodie_data.py','w',encoding='utf-8').write(s);print('kcal updated for',n)
