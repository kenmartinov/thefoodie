"""Ingredients, chosen products and recipes for thefoodie.nl.
Products are matched by exact name in the checkjebon price file.
Tuple: (exact product name, price when chosen, pack grams[, note])."""
ING=[
("aardappelen","Aardappelen (kruimig)",88,{"ahr":("AH Iets kruimige aardappel",3.99,3000),"ahb":("AH Biologisch Iets kruimige aardappelen",4.99,3000),"jr":("Jumbo Aardappelen Kruimig 3 kg",3.99,3000),"jb":("Jumbo Biologisch Aardappelen Kruimig 2,5 kg",4.65,2500)}),
("krieltjes","Krieltjes",88,{"ahr":("AH Krieltjes",1.09,500),"ahb":("AH Biologisch Krieltjes vastkokend",1.99,500),"jr":("Jumbo Krieltjes 500 g",1.09,500)}),
("winterpeen","Winterpeen / wortelen",34,{"ahr":("AH Winterpeen",1.05,1000),"ahb":("AH Biologisch Winterpeen",1.15,750),"jr":("Jumbo Wortelen 1 kg",1.39,1000),"jb":("Jumbo Biologische Wortelen 750 g",1.39,750)}),
("uien","Gele uien",37,{"ahr":("AH Gele uien",0.99,1000),"ahb":("AH Biologisch Gele uien",1.19,500),"jr":("Jumbo Gele Uien van Goede Aarde 1 kg",0.89,1000),"jb":("Jumbo Gele Uien Biologisch 500 g",0.89,500)}),
("runderlappen","Sukadelappen / braadlappen (for klapstuk)",135,{"ahr":("AH Sukadelap",11.89,700),"jr":("Jumbo Rund Magere Braadlappen 2 Stuks ca. 350 g",7.31,350)}),
("boter","Roomboter",737,{"ahr":("AH Roomboter ongezouten",2.99,250),"ahb":("AH Biologisch Roomboter ongezouten",3.59,250),"jr":("Jumbo Gezouten Roomboter 250 g",2.69,250),"jb":("Jumbo Biologisch Roomboter Gezouten 250 g",2.79,250)}),
("boerenkool","Boerenkool",33,{"ahr":("AH Boerenkool grootverpakking",2.19,500),"ahb":("AH Biologisch Boerenkool deelblokjes",1.25,450,"diepvries"),"jr":("Jumbo Boerenkool 450 g",1.09,450),"jb":("Jumbo Biologisch Boerenkool 450 g",1.29,450)}),
("rookworst","Rookworst",304,{"ahr":("AH Rookworst Gelders",1.35,275),"ahb":("AH Biologisch Rookworst",3.99,250),"jr":("Jumbo Gelderse Rookworst 375 g",3.95,375),"jb":("Jumbo Biologische Varkens Rookworst 250 g",3.99,250)}),
("melk","Halfvolle melk",45,{"ahr":("AH Halfvolle melk",1.79,1500),"ahb":("AH Biologisch Halfvolle melk",1.39,1000),"jr":("Halfvolle Melk 1 L",0.73,1000),"jb":("Jumbo Biologisch Halfvolle Melk 1 L",1.39,1000)}),
("spekjes","Spekblokjes / spekreepjes",325,{"ahr":("AH Mager spekblokjes",4.59,250),"ahb":("AH Biologisch Spekreepjes gerookt",4.99,200),"jr":("Spekreepjes Gerookt 300 g",3.29,300)}),
("spaghetti","Spaghetti",356,{"ahr":("AH Spaghetti vlugkokend",0.99,500),"ahb":("AH Biologisch Spaghetti",0.99,500),"jr":("Jumbo Spaghetti Vlugkokend 500 g",0.32,500,"waarschijnlijk aanbieding"),"jb":("Jumbo's Biologisch Half Volkoren Spaghetti 500 g",1.19,500,"half volkoren")}),
("rundergehakt","Rundergehakt",225,{"ahr":("AH Rundergehakt",6.49,500),"ahb":("AH Biologisch Rundergehakt",8.99,500),"jr":("Jumbo Rundergehakt 300 g",4.15,300),"jb":("Jumbo Biologisch Rundergehakt 300 g",5.99,300)}),
("tomatenblokjes","Tomatenblokjes (blik)",24,{"ahr":("AH Tomatenblokjes",0.59,400),"ahb":("AH Biologisch Tomatenblokjes",0.65,400),"jr":("Jumbo Tomatenblokjes 400 g",0.33,400),"jb":("Jumbo Biologisch Tomatenblokjes 400 g",0.59,400)}),
("knoflook","Knoflook",158,{"ahr":("AH Knoflook",1.29,100,"2 bollen, ca. 100 g"),"ahb":("AH Biologisch Knoflook",1.39,100),"jr":("Jumbo Knoflook 100 g",1.19,100),"jb":("Jumbo Biologische Knoflook 2 Stuks",1.49,100,"2 bollen, ca. 100 g")}),
("parmigiano","Parmigiano Reggiano",404,{"ahr":("AH Parmigiano reggiano",6.39,165),"ahb":("AH Biologisch Parmigiano reggiano",6.45,145),"jr":("Jumbo Parmigiano Reggiano Flakes 125 g",3.49,125),"jb":("Jumbo Biologisch Parmigiano Reggiano 125 g",3.99,125)}),
("rijst","Witte rijst",352,{"ahr":("AH Langgraan rijst",1.19,1000),"ahb":("AH Biologisch Witte rijst",1.09,500),"jr":("Jumbo Basmati Rijst Voordeelverpakking 1 kg",1.69,1000,"basmati"),"jb":("Jumbo Biologisch Zilvervliesrijst 400 g",1.05,400,"zilvervlies")}),
("kipfilet","Kipfilet",109,{"ahr":("AH Scharrel kipfilet 3 stuks",7.99,600),"ahb":("AH Biologisch Kipfilet 2 stuks",8.99,320),"jr":("Jumbo Kipfiletblokjes 600 g",7.91,600),"jb":("Jumbo Biologisch Kipfilet ca. 400g",11.80,400)}),
("eieren","Eieren (1 egg = 60 g)",132,{"ahr":("AH Scharreleieren",3.19,720),"ahb":("AH Biologisch Eieren S M L",4.39,600),"jr":("Scharreleieren 12 Stuks",3.39,720),"jb":("Jumbo Biologisch Witte Eieren 6 Stuks",2.79,360)}),
("wokgroente","Nasi- / wokgroente",29,{"ahr":("AH Nasi groente",1.79,450),"jr":("Jumbo Wokgroenten Chinees 400 g",2.39,400)}),
("ketjap","Ketjap manis",234,{"ahr":("AH Ketjap manis",1.49,500),"jr":("Jumbo Manis Ketjap 250 ml",0.99,250)}),
("macaroni","Macaroni",356,{"ahr":("AH Macaroni",0.55,500),"ahb":("AH Biologisch Macaroni grande",0.85,500),"jr":("Jumbo Macaroni Vlugkokend 500 g",0.39,500),"jb":("Jumbo Biologisch Naturel Macaroni 500 g",0.99,500)}),
("hamblokjes","Hamblokjes",134,{"ahr":("AH Hamblokjes",3.99,250),"ahb":("AH Biologisch Achterham",3.39,100,"plakken, zelf snijden"),"jr":("Jumbo Gekookte Hamblokjes 2 x 125 g",3.95,250),"jb":("Jumbo Biologisch Gegrilde Slagers Achterham ca. 100 g",3.55,100,"plakken, zelf snijden")}),
("geraspte kaas","Geraspte kaas (Goudse)",370,{"ahr":("De Zaanse Hoeve Mild 45+ geraspt",2.39,200),"ahb":("AH Biologisch Belegen 50+ stuk",7.93,405,"stuk, zelf raspen"),"jr":("Jumbo Geraspte Kaas Jong 48+ 175 g",3.39,175),"jb":("Jumbo Biologisch Kaas 50+ Jong ca. 450 g",7.51,450,"stuk, zelf raspen")}),
("tomatenpuree","Tomatenpuree",87,{"ahr":("AH Tomatenpuree",0.65,140),"ahb":("AH Biologisch Tomatenpuree",0.69,140),"jr":("Jumbo Tomatenpuree 4 x 140 g",2.15,560),"jb":("Jumbo Biologisch Tomatenpuree 140 g",0.69,140)}),
("paprika","Rode paprika (1 = 170 g, guess)",25,{"ahr":("AH Paprika rood",0.79,170),"ahb":("AH Biologisch Paprika rood",1.29,170),"jr":("Jumbo Paprika Rood",1.29,170),"jb":("Jumbo Rode Paprika Biologisch",1.49,170)}),
("spliterwten","Spliterwten (groen)",359,{"ahr":("Valle del sole Groene spliterwten",2.49,900),"jr":("Jumbo Gedroogde Spliterwten 500 g",1.99,500)}),
("prei","Prei (1 = 250 g, guess)",28,{"ahr":("AH Prei",0.55,250),"ahb":("AH Biologisch Prei",0.99,250),"jr":("Jumbo Prei",0.59,250),"jb":("Jumbo Biologisch Prei 1 Stuk",0.99,250)}),
("knolselderij","Knolselderij (1 = 700 g, guess)",38,{"ahr":("AH Knolselderij",1.49,700),"jb":("Jumbo Biologische Knolselderij 1ST",1.69,700)}),
("kokosmelk","Kokosmelk",173,{"ahr":("Valle del sole Romige kokosmelk",3.69,1000),"ahb":("AH Biologisch Kokosmelk",3.09,500),"jr":("Jumbo Kokosmelk 18% Vet 400 ml",2.35,400),"jb":("Jumbo Biologisch Romige Kokosmelk 400ML",2.45,400)}),
("kerrie","Kerriepoeder",370,{"ahr":("AH Kerrie gemalen",0.75,49),"jr":("Jumbo Kerrie Kruidig & Mild 32 g",1.99,32)}),
("bloem","Tarwebloem",345,{"ahr":("AH Tarwebloem",0.85,1000),"ahb":("AH Biologisch Tarwebloem",1.29,1000),"jr":("Tarwebloem 1 kg",0.85,1000),"jb":("Jumbo Biologisch Tarwebloem 1 kg",1.39,1000)}),
("stroop","Schenkstroop",288,{"ahr":("Van Gilse Schenkstroop",1.99,600),"jr":("Van Gilse de Originele Schenkstroop 600 g",1.99,600)}),
("kidneybonen","Kidneybonen (blik)",116,{"ahr":("AH Terra Kidneybonen",0.65,400),"ahb":("AH Terra Biologisch kidneybonen",0.99,360),"jr":("Hak Kidney Bonen 380 g",1.35,380)}),
("mais","Maiskorrels",91,{"ahr":("AH Maiskorrels fris en knapperig",1.19,340),"ahb":("AH Biologisch Maïskorrels",1.39,340),"jr":("Hak Mais 390 g",1.89,390),"jb":("Jumbo Biologische Maïs Korrels 400 g",1.49,400)}),
("zalmfilet","Zalmfilet",179,{"ahr":("AH Zalmfilet",4.59,250),"ahb":("AH Biologisch Zalmfilet",9.49,275),"jr":("Jumbo Zalmfilet met Huid 2 x 125 g",4.49,250),"jb":("Jumbo Biologische Zalmfilet met Huid 175 g",5.99,175)}),
("broccoli","Broccoli (1 = 500 g)",27,{"ahr":("AH Broccoli",1.05,500),"ahb":("AH Biologisch Broccoli",2.78,500),"jr":("Jumbo Broccoli 500 g",1.35,500),"jb":("Jumbo Biologische Broccoli",2.59,500)}),
("zuurkool","Zuurkool",13,{"ahb":("AH Biologisch Zuurkool naturel",0.74,520),"jr":("Jumbo Verse Zuurkool 500 g",1.79,500),"jb":("Jumbo Biologisch Zuurkool Naturel 520 g",1.09,520)}),
("andijvie","Andijvie (gesneden)",16,{"ahr":("AH Andijvie gesneden",1.79,400),"jr":("Jumbo Gesneden Andijvie 400 g",1.89,400)}),
("hoh gehakt","Half-om-half gehakt",233,{"ahr":("AH Half-om-half gehakt",5.29,500),"ahb":("AH Biologisch Half-om-half gehakt",4.59,300),"jr":("Jumbo Half-om-Half Gehakt Varken-Rund 500 g",4.59,500)}),
("sperziebonen","Sperziebonen",25,{"ahr":("AH Sperziebonen",2.25,500),"ahb":("AH Biologisch Sperziebonen",1.29,450),"jr":("Jumbo Gebroken Sperziebonen 200 g",0.99,200),"jb":("Jumbo Biologisch Hele Sperziebonen 450g",1.35,450)}),
("slavink","Slavink",280,{"ahr":("AH Slavink",2.49,200),"ahb":("AH Biologisch Slavink",3.99,200,"2 stuks, ca. 200 g"),"jr":("Jumbo Ambachtelijke Slavinken 2 Stuks",2.49,220),"jb":("Jumbo Slavink Biologisch 2 Stuks",3.99,200)}),
("mie","Mie nestjes",356,{"ahr":("AH Mie nestjes",1.19,500),"ahb":("AH Biologisch Mienestjes volkoren",1.39,450,"volkoren"),"jr":("Jumbo Original Mie Nestjes 500 g",1.19,500)}),
("bamigroente","Bamigroente",27,{"ahr":("AH Bami groente",1.79,450),"jr":("Jumbo Wokgroenten Chinees 400 g",2.39,400)}),
("soepgroente","Soepgroente",32,{"ahr":("AH Basis soepgroente",1.25,400),"jr":("Jumbo Soepgroente Basis 400 g",1.29,400)}),
("soepballetjes","Soepballetjes",189,{"ahr":("AH Rundersoepballetjes",3.75,250),"ahb":("AH Biologisch Rundersoepballetjes",4.49,250),"jr":("Jumbo Soepballetjes 200 g",1.19,200)}),
("bouillon","Groentebouillon (blokjes)",273,{"ahr":("AH Bouillon groente",0.59,120),"jr":("Jumbo groentebouillon blokjes 3 x 8 stuks",1.17,240,"24 blokjes, ca. 240 g"),"jb":("Jumbo Biologisch Groentebouillon 6 Stuks",0.59,60)}),
("stokbrood","Stokbrood",270,{"ahr":("AH Stokbrood bruin",1.39,300,"ca. 300 g"),"ahb":("AH Biologisch Robuust wit stokbrood",1.99,250),"jr":("Jumbo Frans Stokbrood Wit 220 g",1.39,220)}),
("creme fraiche","Crème fraîche",293,{"ahr":("AH Creme fraiche 30% vet",1.79,200),"ahb":("AH Biologisch Creme fraiche",1.65,125),"jr":("Crème Fraîche 200 g",0.95,200)}),
("kibbeling","Kibbeling",210,{"ahr":("AH Kibbeling",2.99,350),"jr":("Jumbo Kibbeling Krokant 300 g",2.82,300)}),
("friet","Ovenfriet",146,{"ahr":("AH Krokante friet",1.69,1000),"jr":("Jumbo Patat Frites 1kg",1.48,1000)}),
("ijsbergsla","IJsbergsla",14,{"ahr":("AH IJsbergsla",1.09,200),"jr":("Jumbo Gesneden IJsbergsla 200 g",1.19,200)}),
("rode linzen","Rode linzen",306,{"ahb":("AH Terra Biologisch rode linzen",1.99,500),"jr":("Jumbo Gedroogde Rode Linzen 500 g",1.59,500)}),
("spinazie","Bladspinazie (diepvries)",20,{"ahr":("AH Bladspinazie grof gesneden",1.15,450),"ahb":("AH Biologisch Bladspinazie deelblokjes",1.39,450),"jr":("Jumbo Bladspinazie 450 g",1.25,450)}),
("wraps","Tortilla wraps",298,{"ahr":("AH Tortilla naturel wraps medium 8 stuks",0.95,320)}),
("lasagne","Lasagnebladen",356,{"ahr":("AH Lasagne ei",1.59,250),"ahb":("AH Biologisch Lasagne volkoren",1.49,250),"jr":("Jumbo's Verse Eierpasta Lasagnebladen 250 g",2.49,250),"jb":("Jumbo's Volkoren Lasagnebladen Biologisch 500 g",2.49,500),"lr":("Lasagnebladen 500g",1.59,500)}),
("rode kool","Rode kool met appel (pot)",58,{"ahr":("AH Rode kool met appel",0.65,660),"ahb":("AH Biologisch Rode kool met appeltjes",1.27,520),"jr":("Jumbo Rode Kool met Appel 680 g",0.27,680),"jb":("Jumbo Biologische Rode Kool met Appel 340 g",0.89,340),"lr":("Rode kool met appel",0.23,680,"pot 720 ml, gewicht geschat"),"lb":("Bio rode kool met ap",1.49,350,"gewicht geschat")}),
("witlof","Witlof",19,{"ahr":("AH Witlof los",1.30,500),"ahb":("AH Biologisch Witlof",2.99,500),"jr":("Jumbo Witlof - 2-3 Personen - 500g",1.49,500),"lr":("Witlof",1.15,500)}),
("doperwten","Doperwten (pot)",94,{"ahr":("AH Doperwten",0.85,350),"ahb":("AH Biologisch Doperwten",1.59,350),"jr":("Jumbo Doperwten 680 g",0.79,680),"lr":("Doperwten",0.37,230)}),
("drumsticks","Kipdrumsticks",147,{"ahr":("AH Scharrel kipdrumsticks",3.99,600),"ahb":("AH Biologisch Kipdrumsticks",4.69,550),"jr":("Jumbo Kip Drumsticks ca. 1 Kg",6.67,1000),"jb":("Jumbo Biologische Kipdrumsticks ca. 450 g",4.00,450),"lr":("Kipdrumsticks",6.69,1000)}),
("appelmoes","Appelmoes",76,{"ahr":("AH Appelmoes",0.65,710),"ahb":("AH Biologisch Appelmoes 0% suiker toegevoegd",1.29,400),"jr":("Jumbo Appelmoes 710 g",0.35,710),"jb":("Jumbo Biologisch Appelmoes 4 Cups 4 x 100 g",1.29,400),"lr":("Appelmoes",0.23,720),"lb":("Bio appelmoes",0.79,355)}),
("risottorijst","Risottorijst",352,{"ahr":("AH Risotto rijst",2.59,500),"jr":("Jumbo Risotto rijst Arborio 500 g",1.95,500),"lr":("Risotto rijst arbori",1.86,500)}),
("champignons","Champignons",18,{"ahr":("AH Witte champignons",1.69,400),"ahb":("AH Biologisch Kastanjechampignons",2.19,250),"jr":("Jumbo Kastanjechampignons 250 g",1.95,250),"jb":("Jumbo Biologisch Kastanjechampignons 250 g",2.19,250),"lr":("Champignons",1.05,250),"lb":("Biologische kastanje champignons",1.99,250)}),
("satesaus","Satésaus (kant-en-klaar)",247,{"ahr":("AH Satésaus kant & klaar.",1.75,500),"jr":("Jumbo Milde Satésaus 500 g",1.18,500),"lr":("Satésaus kant-en-klaar",1.85,500)}),
("penne","Penne",356,{"ahr":("AH Penne",0.85,500),"ahb":("AH Biologisch Penne",0.89,500),"jr":("Jumbo Penne Durum Tarwe 500 g",0.63,500),"lr":("Penne Rigate",0.59,500)}),
("couscous","Couscous",363,{"ahr":("AH Couscous",1.29,400),"ahb":("AH Biologisch Couscous",1.39,400),"jr":("Jumbo Durum Couscous 400 g",1.49,400),"jb":("Jumbo Biologisch Couscous 400 g",1.49,400)}),
("courgette","Courgette (1 = 300 g)",18,{"ahr":("AH Courgette",0.65,300,"1 stuk, ca. 300 g"),"ahb":("AH Biologisch Courgette",1.19,300,"1 stuk, ca. 300 g"),"jr":("Jumbo Courgette",0.75,300,"1 stuk, ca. 300 g"),"jb":("Jumbo Biologische Courgette 1 Stuk",1.29,300,"1 stuk, ca. 300 g"),"lr":("Courgette",0.72,300,"1 stuk, gewicht geschat"),"lb":("Biologische courgette",0.99,300,"1 stuk, gewicht geschat")}),
("bloemkool","Bloemkool (1 = 600 g roosjes)",25,{"ahr":("AH Bloemkool",1.69,600,"1 stuk, ca. 600 g roosjes"),"ahb":("AH Biologisch Bloemkool",2.29,600,"1 stuk, ca. 600 g roosjes"),"jr":("Jumbo Bloemkool",1.79,600,"1 stuk, ca. 600 g roosjes"),"jb":("Jumbo Biologische Bloemkool 1 Stuk",2.99,600,"1 stuk, ca. 600 g roosjes"),"lr":("Bloemkool",1.79,600,"1 stuk, gewicht geschat")}),
("vissticks","Vissticks",194,{"ahr":("AH Vissticks",1.45,450),"jr":("Jumbo Vissticks Krokant 15 Stuks",1.75,450),"lr":("Vissticks",1.65,450)}),
("pesto","Groene pesto",444,{"ahr":("AH Groene pesto",1.15,190),"ahb":("AH Biologisch Groene pesto",2.49,135),"jr":("Jumbo Pesto alla Genovese 190 g",1.13,190),"jb":("Jumbo Biologische Groene Pesto Basilicum 140 g",1.99,140),"lr":("Pesto alla Genovese",1.12,190)}),
("kapucijners","Kapucijners (pot)",108,{"ahr":("Hak Kapucijners",3.15,715),"jr":("Hak Kapucijners 715 g",3.15,715),"lr":("Kapucijners",1.55,420)}),
# 2026-12-15: more everyday ingredients (picked from the checkjebon price list, names checked)
("tomaten","Tomaten",25,{"ahr":("AH Tomaten",1.55,500),"ahb":("AH Biologisch Trostomaten",2.75,500),"jr":("Jumbo Tomaten 500g",1.99,500),"jb":("Jumbo Biologische Trostomaten 500 g",3.29,500),"lr":("Tomaten net 1kg",0.99,1000),"lb":("Biologische trostomaten",2.69,500)}),
("cherrytomaten","Cherrytomaten",30,{"ahr":("AH Cherrytomaten",1.05,250),"ahb":("AH Biologisch Cherrytomaten",2.69,250),"jb":("Jumbo Biologisch Snoeptomaten 400 g",3.99,400),"lr":("Cherrytomaten",0.92,250),"lb":("Bio snoeptomaten",1.85,250)}),
("komkommer","Komkommer",13,{"ahr":("AH Komkommer",0.85,400,"1 stuk, ca. 400 g"),"ahb":("AH Biologisch Komkommer",1.45,400,"1 stuk, ca. 400 g"),"jr":("Jumbo Komkommer",0.79,400,"1 stuk, ca. 400 g"),"jb":("Jumbo Biologische Komkommer",1.55,400,"1 stuk, ca. 400 g"),"lr":("Komkommer",0.75,400,"1 stuk, gewicht geschat"),"lb":("Biologische komkommer",1.39,400,"1 stuk, gewicht geschat")}),
("rucola","Rucola",22,{"ahr":("AH Rucola",1.09,85),"ahb":("AH Biologisch Rucola",1.39,40),"jr":("Jumbo Rucola 150 g",1.79,150),"jb":("Jumbo Biologisch Rucola 40 g",1.39,40),"lr":("Rucola sla",0.98,85)}),
("verse spinazie","Verse spinazie",26,{"ahr":("AH Babyspinazie",1.29,100),"lr":("Baby spinazie",0.69,100)}),
("rode ui","Rode uien",37,{"ahr":("AH Rode uien",1.09,1000),"ahb":("AH Biologisch Rode uien",1.19,500),"jr":("Jumbo Rode Uien van Goede Aarde 500 g",1.09,500),"jb":("Jumbo Biologische Rode Uien 500 g",1.09,500),"lr":("Rode uien",0.89,750)}),
("sjalotten","Sjalotten",72,{"ahr":("AH Sjalotten",1.39,500),"ahb":("AH Biologisch Sjalotten",1.29,250),"jr":("Jumbo Sjalot Echalongue 400 g",1.99,400),"jb":("Jumbo Biologische Sjalotten 250 g",1.49,250),"lr":("Sjalotten",1.09,500)}),
("aubergine","Aubergine",20,{"ahr":("AH Aubergine",0.59,350,"1 stuk, ca. 350 g"),"ahb":("AH Biologisch Aubergine",1.35,350,"1 stuk, ca. 350 g"),"jb":("Jumbo Biologisch Aubergine 1 Stuk",1.69,350,"1 stuk, ca. 350 g")}),
("pompoen","Pompoen",14,{"ahb":("AH Biologisch Flespompoen",2.78,1000,"1 stuk, gewicht geschat"),"jb":("Jumbo Biologische Pompoen",2.49,1000,"1 stuk, gewicht geschat"),"lb":("Bio flespompoen",1.99,1000,"1 stuk, gewicht geschat")}),
("zoete aardappel","Zoete aardappelen",91,{"ahr":("AH Oranje zoete aardappel",3.29,1000),"jb":("Jumbo Biologisch Zoete Aardappel 750 g",2.89,750)}),
("bleekselderij","Bleekselderij",14,{"ahr":("AH Bleekselderij",1.25,400,"1 stuk, ca. 400 g"),"ahb":("AH Biologisch Bleekselderij",1.79,400,"1 stuk, ca. 400 g"),"jb":("Jumbo Biologische Bleekselderij 1 Stuk",1.99,400,"1 stuk, ca. 400 g"),"lr":("Bleekselderij",1.29,500)}),
("venkel","Venkel",17,{"ahr":("AH Venkel",0.89,300,"1 stuk, ca. 300 g"),"jr":("Jumbo Venkel",1.29,300,"1 stuk, gewicht geschat"),"lr":("Venkel",0.99,300,"1 stuk, gewicht geschat")}),
("spruitjes","Spruitjes",46,{"ahr":("AH Spruitjes",1.05,450),"jr":("Jumbo Spruiten 450 g",1.25,450),"lr":("Spruiten",0.99,500)}),
("rode bieten","Rode bieten (gekookt)",30,{"ahr":("AH Rode bieten",1.79,340),"ahb":("AH Biologisch Rode bieten gekookt",1.45,500),"jb":("Jumbo Gekookte Bietjes Biologisch 500 g",1.49,500),"lr":("Rode bieten",1.29,500),"lb":("Biologische rode bieten",1.25,500)}),
("peultjes","Peultjes / sugarsnaps",33,{"ahr":("AH Sugar snaps",2.75,250),"jr":("Jumbo Sugarsnaps 250 g",2.99,250)}),
("tauge","Taugé",25,{"ahr":("AH Taugé",1.09,125),"ahb":("AH Biologisch Taugé",1.19,100),"jr":("Jumbo Taugé 125 g",1.09,125),"lr":("Taugé",0.99,125)}),
("paksoi","Paksoi",14,{"ahr":("AH Paksoi",1.29,200,"1 stuk, gewicht geschat"),"jr":("Jumbo Paksoi 1 Stuk",1.59,200,"1 stuk, gewicht geschat"),"lr":("Paksoi",1.25,200,"1 stuk, gewicht geschat")}),
("spitskool","Spitskool",42,{"ahr":("AH Spitskool",1.65,800,"1 stuk, ca. 800 g"),"ahb":("AH Biologisch Spitskool",2.19,800,"1 stuk, ca. 800 g"),"jr":("Jumbo Spitskool 2-3 Personen",1.99,800,"1 stuk, gewicht geschat"),"jb":("Jumbo Biologisch Spitskool",2.19,800,"1 stuk, gewicht geschat"),"lr":("Spitskool",1.69,800,"1 stuk, gewicht geschat")}),
("avocado","Avocado",186,{"ahr":("AH Avocado",1.35,170,"1 stuk, gewicht geschat"),"jr":("Jumbo Avocado",1.39,170,"1 stuk, gewicht geschat"),"jb":("Jumbo Biologische Avocado 650 g",3.19,650),"lr":("Avocado's in net",2.79,700),"lb":("Bio avocado",2.29,340,"2 stuks, gewicht geschat")}),
("lente-ui","Lente-uitjes",37,{"ahr":("AH Bosui",0.85,100,"1 bosje, gewicht geschat"),"jr":("Jumbo Bosui",0.99,100,"1 bosje, gewicht geschat"),"lr":("Lente ui",0.89,100,"1 bosje, gewicht geschat")}),
("gember","Verse gember",81,{"ahb":("AH Biologisch Gember",2.19,150),"jb":("Jumbo Biologische Verse Gember",2.19,150,"gewicht geschat"),"lb":("Bio gember",1.99,200)}),
("rode peper","Rode pepers",30,{"ahb":("AH Biologisch Rode peper",0.49,15,"1 stuk, gewicht geschat"),"jr":("Jumbo Rode Peper Mild 2 Stuks",1.09,30,"gewicht geschat"),"lr":("Rode peper",0.99,50,"gewicht geschat")}),
("citroen","Citroenen",36,{"ahr":("AH Citroen",0.69,120,"1 stuk, ca. 120 g"),"ahb":("AH Biologisch Citroenen",1.99,300),"jr":("Jumbo Citroenen 500 g",1.65,500),"lr":("Citroenen",1.49,500)}),
("limoen","Limoenen",41,{"ahr":("AH Limoen",0.69,70,"1 stuk, ca. 70 g"),"ahb":("AH Biologisch Limoenen",2.09,210),"jr":("Jumbo Limoenen 3 Stuks",0.99,210),"lr":("Limoen",0.99,400,"gewicht geschat")}),
("verse kruiden","Verse kruiden (peterselie/koriander)",37,{"ahr":("AH Platte peterselie",1.19,15),"jr":("Jumbo Platte Peterselie 20 g",1.35,20),"lr":("Peterselie plat",0.99,25,"gewicht geschat")}),
("appels","Appels",56,{"ahr":("AH Elstar zak",2.89,1500),"ahb":("AH Biologisch Elstar schaal",2.99,720),"jr":("Jumbo Jonagold Appels 1,5 kg",1.99,1500),"jb":("Jumbo Biologische Appels 1 kg",4.79,1000),"lb":("Bio appels",3.99,1000)}),
("diepvries groente","Diepvries erwtjes & worteltjes",58,{"ahr":("AH Doperwten en wortelen",0.55,680),"jr":("Jumbo Erwten & Wortelen 450 g",0.99,450),"lr":("Doperwten en wortelen",0.33,720)}),
("fusilli","Fusilli",356,{"ahr":("AH Fusilli",1.19,500),"ahb":("AH Biologisch Fusilli",1.29,500),"jr":("Jumbo Fusilli 500 g",1.14,500),"lr":("Fusilli HWG",1.09,500)}),
("tagliatelle","Tagliatelle",356,{"ahr":("AH Tagliatelle all' uovo",3.69,500),"jr":("Jumbo's Tagliatelle 500 g",3.89,500),"jb":("Jumbo Biologisch Naturel Tagliatelle 500 g",1.99,500),"lr":("Tagliatelle",1.89,500)}),
("volkoren pasta","Volkoren pasta",344,{"ahb":("AH Biologisch Volkoren penne",0.89,500),"jb":("Jumbo's Biologisch Volkoren Penne Rigate 500 g",1.29,500),"lb":("Bio volkoren spaghetti",1.49,250,"gewicht geschat")}),
("zilvervliesrijst","Zilvervliesrijst",357,{"ahr":("AH Zilvervliesrijst",1.09,1000),"ahb":("AH Biologisch Zilvervliesrijst",1.49,500),"jr":("Lassie Zilvervliesrijst 400 g",1.29,400),"jb":("Jumbo Biologisch Zilvervliesrijst 400 g",1.05,400)}),
("basmatirijst","Basmatirijst",352,{"ahr":("AH Basmatirijst",1.49,1000),"ahb":("AH Biologisch Basmati rijst",1.59,400),"jr":("Jumbo Basmati Rijst Voordeelverpakking 1 kg",1.69,1000),"lr":("Basmati rijst",2.49,1000)}),
("bulgur","Bulgur",340,{"ahr":("Duru Bulgur grof",2.89,1000),"ahb":("AH Biologisch Volkoren bulgur",1.59,400),"jr":("Jumbo Bulgur 300 g",1.35,300),"jb":("Lassie Bio Bulgur 275 g",1.85,275)}),
("quinoa","Quinoa",354,{"ahr":("AH Quinoa",2.79,400),"ahb":("AH Biologisch Drie kleuren quinoa",2.99,400),"jb":("Jumbo Biologisch Quinoa 275 g",2.06,275),"lr":("Quinoa",2.49,400)}),
("havermout","Havermout",366,{"ahr":("AH Volkoren havermout fijne vlokken",0.75,500),"ahb":("AH Biologisch Havermout fijne vlokken",1.19,500),"jr":("Jumbo Havermout Fijne Vlokken Volkoren 500 g",0.75,500),"lr":("Havermout grove vlokken",0.74,500),"lb":("Biologisch havermout",1.08,500)}),
("rijstnoedels","Rijstnoedels",352,{"ahr":("AH Mihoen",1.49,250),"jr":("Jumbo Mihoen 250 g",1.69,250),"lr":("Rijstnoedels",1.19,200)}),
("gnocchi","Gnocchi",174,{"ahr":("AH Gnocchi",1.49,500),"jr":("Grand'Italia Gnocchi di Patate 500 g",2.39,500),"lr":("Gnocchi",1.69,500)}),
("tortellini","Tortellini (gevuld)",270,{"ahr":("AH Verse ravioli 5 formaggio",2.39,250),"jr":("Jumbo Tortellini Kaas 250 g",1.69,250),"lr":("Tortellini",1.65,250)}),
("bladerdeeg","Bladerdeeg",390,{"ahr":("AH Bladerdeeg",1.19,450,"10 plakjes"),"jr":("Jumbo Bladerdeeg 10 Plakjes",1.18,450,"10 plakjes"),"lr":("Margarine bladerdeeg",1.17,450,"10 plakjes")}),
("paneermeel","Paneermeel",357,{"ahr":("AH Paneermeel naturel broodkruim",0.75,400),"jr":("Jumbo Paneermeel Beschuit Naturel 150 g",0.69,150),"lr":("Paneermeel",0.74,400)}),
("maizena","Maizena (maïszetmeel)",354,{"ahr":("Duryea Maizena",0.79,250),"jr":("Duryea Bindmiddel Maizena 250 g",0.85,250)}),
("suiker","Suiker",400,{"ahr":("AH Kristalsuiker",0.95,1000),"ahb":("AH Biologisch Kristalsuiker",1.99,750),"jr":("Van Gilse Natuurlijke Kristalsuiker 1 kg",0.79,1000)}),
("pita","Pitabroodjes",245,{"ahr":("AH Witte pita's",0.85,350,"5 stuks"),"jr":("Jumbo - Pita Broodjes - 10 Stuks",0.75,500,"10 stuks, gewicht geschat"),"lr":("Pitabroodjes",0.83,400)}),
("naan","Naan",290,{"ahr":("AH Naan naturel",1.75,250,"2 stuks"),"jr":("Jumbo Naan Naturel 2 Stuks 260 g",1.76,260),"lr":("Naanbrood",1.76,260)}),
("hamburgerbroodjes","Hamburgerbroodjes",262,{"ahr":("AH Hamburger broodjes",1.99,360,"6 stuks, gewicht geschat"),"jr":("Jumbo - Hamburger Broodjes - 4 Stuks",0.9,240,"4 stuks, gewicht geschat"),"lr":("Hamburgerbroodjes",1.39,300)}),
("tortillachips","Tortillachips (nacho's)",480,{"ahr":("AH Tortilla chips naturel",0.79,200),"ahb":("AH Biologisch Tortilla chips naturel",0.99,150),"jr":("Jumbo Tortilla Chips Naturel 300 g",1.09,300),"lr":("Tortilla chips",1.04,300)}),
("taco schelpen","Tacoschelpen",480,{"ahr":("AH Taco schelpen",2.45,158),"jr":("Jumbo's Taco Schelpen 12 Stuks",1.99,135),"lr":("Taco schelpen",1.99,150)}),
("kookroom","Kookroom",212,{"ahr":("AH Kookroom",0.99,250),"jr":("Jumbo Kookroom 20% Vet 250 ml",0.99,250),"lr":("Kookroom",0.97,250)}),
("slagroom","Slagroom",339,{"ahr":("AH Slagroom",1.35,250,"250 ml"),"ahb":("AH Biologisch Verse slagroom",1.49,250),"jr":("Jumbo Verse Ongeklopte Slagroom 250 ML",1.35,250),"jb":("Jumbo Verse Ongeklopte Slagroom Biologisch 250 ML",1.49,250),"lr":("Slagroom 30% XXL",1.99,500)}),
("griekse yoghurt","Griekse yoghurt",122,{"ahr":("AH Yoghurt Griekse stijl 5% vet",1.59,500),"ahb":("AH Biologisch Yoghurt Griekse stijl 2%",2.89,1000),"jr":("Jumbo Yoghurt Griekse Stijl 0,1% Vet 1 kg",1.79,1000),"lr":("Yoghurt Griekse stijl",1.49,1000),"lb":("Bio Griekse yoghurt",1.99,600)}),
("kwark","Kwark (mager)",51,{"ahr":("AH Magere kwark",1.49,1000),"ahb":("AH Biologisch Magere kwark",1.65,500),"jr":("Öing Magere Kwark 500 g",0.99,500),"jb":("Jumbo Biologisch Magere Kwark 500 g",1.65,500),"lr":("Magere kwark 1kg",1.55,1000)}),
("roomkaas","Roomkaas",316,{"ahr":("Philadelphia original",2.19,200),"jr":("MonChou Zacht & Luchtig 200 g",2.99,200),"lr":("Roomkaas",0.99,200)}),
("mozzarella","Mozzarella",253,{"ahr":("AH Mozzarella",0.99,200),"ahb":("AH Biologisch Italiaanse mozzarella",2.59,317,"bevat vocht"),"jr":("Galbani Mozzarella 125 g",1.75,125),"lr":("Galbani mozzarella",1.65,125),"lb":("Bio mozzarella",1.49,125,"gewicht geschat")}),
("feta","Feta",274,{"ahr":("AH Griekse feta",2.35,200),"ahb":("AH Biologisch Griekse feta",2.79,150),"jr":("Jumbo Feta Kaas 43+ Plak 200 g",1.79,200),"jb":("Jumbo Biologisch Feta Plak 150 g",2.59,150),"lr":("Feta kaas",1.59,200),"lb":("Bio feta",3.4,200)}),
("halloumi","Halloumi",297,{"ahr":("AH Grillkaas voor grillen of bakken",2.49,225),"lr":("Halloumi",2.39,225)}),
("goudse kaas","Goudse kaas (plakken/stuk)",370,{"ahr":("De Zaanse Hoeve Jong belegen 48+ stuk",4.26,440),"jr":("Jumbo Jong Belegen Kaas 48+ Voordeelverpakking 930 g",11.49,930),"lb":("Biologische jong belegen kaasplakken",2.99,175)}),
("yoghurt","Yoghurt (halfvol)",50,{"ahr":("De Zaanse Hoeve Halfvolle yoghurt",1.19,1000),"ahb":("AH Biologisch Halfvolle yoghurt",1.69,1000),"jr":("Halfvolle Yoghurt 1 L",0.85,1000),"jb":("Jumbo Biologische Halfvolle Yoghurt 1 L",1.65,1000),"lr":("Halfvolle yoghurt",0.83,1000),"lb":("Biologische magere yoghurt",1.39,1000,"mager")}),
("kippendijen","Kippendijfilet",139,{"ahr":("AH Scharrel kipdijfilet",6.24,480),"ahb":("AH Biologisch Kipdijfilet",9.29,390),"jr":("Jumbo Kipdijfilet ca. 380g",4.71,380),"jb":("Jumbo Biologische Kipdijfilet ca. 235 g",5.71,235),"lr":("Kipdijfilet BL",4.89,400)}),
("kipshoarma","Kipshoarma",139,{"ahr":("Cucina Kipshoarma",5.99,400),"jr":("Jumbo Scharrelkip Kipshoarma 300 g",4.35,300),"lr":("Kip gyros",4.49,330,"gyros")}),
("kipgehakt","Kipgehakt",147,{"ahr":("AH Scharrel kipgehakt",3.75,300),"ahb":("AH Biologisch Kipgehakt",5.99,250),"jr":("Jumbo Kipgehakt 500 g",6.49,500)}),
("speklappen","Speklappen",320,{"ahr":("AH Speklap",3.19,250),"ahb":("AH Biologisch Speklap",4.78,250),"jr":("Jumbo Speklappen Zonder Zwoerd 2 Stuks",2.61,250),"lr":("Speklap kleinverp.",1.99,200)}),
("varkenshaas","Varkenshaas",105,{"ahr":("AH Varkenshaas culinair naturel",4.2,325),"jr":("Jumbo Varkenshaas ca. 310 g",4.65,310),"lr":("Mini varkenshaas",2.99,150)}),
("karbonade","Karbonades",186,{"ahr":("AH Schouderkarbonade",3.74,427),"ahb":("AH Biologisch Schouderkarbonade",7.07,360),"jr":("Jumbo Varken Schouderkarbonade 2 Stuks",3.78,360),"lr":("Schouderkarbonade",4.49,450)}),
("braadworst","Braadworst",226,{"ahr":("AH Braadworst 4 stuks",3.49,400),"ahb":("AH Biologisch Varkensbraadworst",3.89,200),"jr":("Jumbo Braadworst Varken 390 g",2.65,390),"jb":("Jumbo Varkenssaucijs Biologisch 2 Stuks",3.99,200),"lr":("Thüringse braadworst",3.49,500)}),
("hamplakjes","Ham (plakjes)",134,{"ahr":("AH Achterham",1.99,150),"ahb":("AH Biologisch Achterham",3.39,100),"jr":("Jumbo Achterham 140 g",2.79,140),"lr":("Achterham",1.79,150),"lb":("Bio achterham",2.49,100,"gewicht geschat")}),
("chorizo","Chorizo",358,{"ahr":("AH Chorizo",1.69,100),"jr":("Jumbo Pittige Chorizo Droge Worst 250 g",2.99,250),"lr":("Chorizo plakjes",1.49,150)}),
("hamburgers","Hamburgers (rund)",239,{"ahr":("AH Runder hamburger 4 stuks",5.49,400),"ahb":("AH Biologisch Ultimate beefburger",3.49,150),"jr":("Jumbo Angus Burger Premium Rundvlees 2 Stuks",4.39,200),"lr":("Rundvlees hamburgers",4.65,400)}),
("biefstuk","Biefstuk",108,{"ahr":("AH Kogelbiefstuk",7.51,260),"ahb":("AH Biologisch Biefstuk",9.99,260),"jr":("Jumbo Rund Biefstuk 1 Stuk ca. 150 g",5.06,150),"lr":("Kogelbiefstuk",8.39,350)}),
("kalkoenfilet","Kalkoenfilet",110,{"ahr":("AH Kalkoenfilet",2.99,150),"ahb":("AH Biologisch Kalkoenfilet",3.39,100),"jr":("Jumbo Kalkoenfilet ca. 250 g",5.49,250),"lr":("Kalkoenfilet",2.86,125)}),
("kabeljauw","Kabeljauwfilet",75,{"ahr":("AH Kabeljauw",5.79,400),"jr":("Jumbo Kabeljauwfilet Naturel 2 Stuks ca. 260 g",9.35,260),"lr":("Kabeljauwfilet XXL",9.99,520)}),
("witvis","Witvis (koolvis/pangasius)",72,{"ahr":("AH Koolvisfilet",2.69,400),"jr":("Jumbo Pangasiusfilet 270 g",1.79,270),"lr":("Blue planet pangasiusfilet",2.69,540)}),
("tonijn blik","Tonijn (blik)",109,{"jr":("Jumbo Tonijnstukken in Water 160 g",2.09,112,"160 g, uitgelekt ca. 112 g"),"lr":("Tonijn naturel MSC",1.79,105,"150 g, uitgelekt gewicht geschat")}),
("garnalen","Garnalen (gepeld)",94,{"ahr":("AH Garnalen",5.49,200),"ahb":("AH Biologisch Garnalen rauw en gepeld",6.49,225),"jr":("Jumbo Garnalen 225 g",5.19,225),"jb":("Jumbo Biologisch Garnalen 90 g",3.19,90),"lr":("Garnalen ASC",4.99,200,"gewicht geschat")}),
("gerookte zalm","Gerookte zalm",188,{"ahr":("AH Gerookte zalm",7.99,200),"ahb":("AH Biologisch Gerookte zalm",5.09,100),"jr":("Jumbo Gerookte Zalm 200 g",5.95,200),"lr":("Gerookte zalm GGN",5.95,200),"lb":("Biologische gerookte zalm",4.79,100)}),
("bacon","Bacon / ontbijtspek",312,{"ahr":("AH Gerookt ontbijtspek",2.29,200),"ahb":("AH Biologisch Ontbijtspek",2.99,100),"jr":("Bacon Gerookt 150 g",1.99,150),"jb":("Jumbo Biologisch Ontbijtspek ca. 100 g",2.85,100),"lr":("Ontbijtspek",2.55,150),"lb":("Bio ontbijtspek",2.49,125,"gewicht geschat")}),
("tofu","Tofu",119,{"ahr":("Vivera Stevige tofu a la minute",3.19,400),"ahb":("AH Terra Biologische tofu",1.35,325),"jr":("Vivera Stevige Tofu 280 g",2.19,280),"lr":("Tofu",1.3,360),"lb":("Bio PL tofu",1.89,250)}),
("tempeh","Tempeh",128,{"ahr":("AH Terra Tempeh",1.59,250),"lr":("Tempeh-blokjes",1.85,180)}),
("kikkererwten","Kikkererwten",140,{"ahr":("AH Terra Kikkererwten",0.99,400,"uitgelekt gewicht geschat"),"ahb":("AH Terra Biologisch kikkererwten",1.39,350),"jr":("Boon Kikkererwt 380 g",1.19,380),"lr":("Kikkererwten",0.62,400)}),
("zwarte bonen","Zwarte bonen",113,{"ahr":("AH Terra Zwarte bonen",0.99,400),"ahb":("AH Terra Biologisch zwarte bonen",2.79,360),"jr":("HAK Zwarte Bonen 380g",1.49,380),"lr":("Zwarte bonen",0.62,240)}),
("witte bonen","Witte bonen",105,{"ahr":("AH Terra Witte bonen",1.59,800),"ahb":("AH Terra Biologisch witte bonen",1.59,360),"jr":("Jumbo Hollandse Bruine Bonen 680 g",0.95,680,"bruine bonen"),"jb":("Jumbo Biologische Witte Bonen 205 g",0.89,205),"lr":("Bruine bonen",0.91,465,"bruine bonen")}),
("bonen in tomatensaus","Bonen in tomatensaus",101,{"ahr":("AH Terra Witte bonen in tomatensaus",0.85,400),"jr":("Jumbo Witte Bonen in Tomatensaus 340 g",0.65,340),"jb":("Jumbo Biologisch Witte Bonen in Tomatensaus 360 g",1.19,360),"lr":("Baked beans",0.99,400)}),
("vegagehakt","Vegetarisch gehakt",110,{"ahr":("AH Terra Plantaardig rulgehakt",1.59,200),"jr":("Vivera Plantaardig Kruim Gehakt 375 g",4.99,375),"lr":("Plantaardig rulgehakt",1.48,200)}),
("groene linzen","Linzen (bruin/groen, pot)",112,{"ahr":("AH Terra Linzen",1.09,400),"jb":("Jumbo Biologische Bruine Linzen 205 g",0.99,205),"lr":("Linzen",0.89,400)}),
("olijfolie","Olijfolie",900,{"ahr":("AH Olijfolie extra vierge",2.84,1000),"ahb":("AH Biologisch Olijfolie extra vierge",6.39,500),"jr":("Jumbo Olijfolie Mild 1 L",7.99,1000),"jb":("Jumbo Biologische Olijfolie Extra Vierge 1L",10.59,1000),"lr":("Olijfolie extra vierge",4.49,750),"lb":("Biologische olijfolie extra",5.99,500)}),
("zonnebloemolie","Zonnebloemolie / bakolie",897,{"ahr":("AH Zonnebloemolie",1.79,1000),"ahb":("AH Biologisch Zonnebloemolie",2.35,1000),"jr":("Jumbo Zonnebloemolie 1 L",1.3,1000),"lr":("Zonnebloemolie",1.15,1000),"lb":("Bio zonnebloemolie",1.99,500)}),
("sojasaus","Sojasaus",40,{"ahr":("AH Sojasaus",1.89,250),"ahb":("Fairtrade Original Biologische sojasaus",3.19,200),"jr":("Jumbo Sojasaus 150 ml",1.49,150),"lr":("Sojasaus",1.87,250),"lb":("FTO Bio sojasaus",2.49,200)}),
("sambal","Sambal",36,{"ahr":("AH Sambal oelek",0.85,280),"jr":("Jumbo Sambal Oelek 280 g",1.09,280),"lr":("Sambal Oelek",1.99,560)}),
("mosterd","Mosterd",129,{"ahr":("AH Mosterd mild",0.85,250),"jr":("Jumbo Milde Mosterd 255 g",0.75,255),"lr":("Mosterd",0.71,250)}),
("mayonaise","Mayonaise",664,{"ahr":("AH Mayonaise zacht en romig",1.29,360),"jr":("Jumbo Mayonaise Romig 350 ML",0.39,350),"jb":("Jumbo Biologisch Mayonaise Zacht en Romig 250 ml",1.99,250),"lr":("Mayonaise",0.64,650)}),
("ketchup","Tomatenketchup",77,{"ahr":("AH Tomatenketchup",0.55,500),"jr":("Jumbo Tomatenketchup 500ML",0.46,560),"jb":("Heinz Tomato Ketchup Biologisch 500 ml",4.29,500),"lr":("Tomatenketchup",0.46,500)}),
("honing","Honing",321,{"ahr":("AH Honing",1.75,350),"ahb":("AH Biologisch Bloemenhoning vloeibaar",2.75,350),"jb":("Jumbo Biologisch Honing Vloeibaar 350 g",2.75,350),"lr":("Bloemenhoning vloeib",1.63,350),"lb":("Bio bloemenhoning",2.42,340)}),
("passata","Passata (gezeefde tomaten)",39,{"ahr":("AH Tomaten passata gezeefd",0.79,500),"ahb":("AH Biologisch Tomaten passata gezeefd",1.99,690),"jr":("Jumbo Tomaten Gezeefd Passata 500 g",0.58,500),"jb":("Jumbo Biologisch Tomaten Passata 680 g",1.99,680),"lr":("Gezeefde tomaten",0.54,500)}),
("pastasaus","Pastasaus (pot)",68,{"ahr":("AH Pastasaus klassiek",1.09,500),"ahb":("AH Biologisch Pastasaus tradizionale",2.89,400),"jr":("Jumbo Pastasaus Traditioneel 510 g",0.79,510),"jb":("Jumbo's Biologische Tradizionale Pastasaus 350 g",2.79,350),"lr":("Pastasaus Napoli",0.66,500)}),
("currypasta","Currypasta (rood/groen)",306,{"ahr":("Koh Thai Rode currypasta",3.49,225),"jr":("Koh Thai Rode Curry Pasta 225g",3.49,225),"lr":("Curry pasta",0.99,70,"soort niet vermeld")}),
("pindakaas","Pindakaas",654,{"ahr":("AH Smeuïge pindakaas",3.69,600),"ahb":("AH Terra Plantaardig biologisch 100% pindakaas",2.89,350),"jr":("Jumbo Pindakaas Naturel 600 g",1.35,600),"jb":("Jumbo's 100% Biologische Pindakaas Naturel 350 g",2.89,350),"lr":("Pindakaas",1.23,600)}),
("pijnboompitten","Pijnboompitten",675,{"ahr":("AH Pijnboompitten",5.29,80),"ahb":("AH Biologisch Pijnboompitten",5.49,100),"jr":("Jumbo Pijnboompitten Ongeroosterd 100 g",4.99,100),"jb":("Jumbo Biologisch Pijnboompitten 100 g",5.49,100),"lr":("Pijnboompitten",1.99,50)}),
("cashewnoten","Cashewnoten",615,{"ahr":("AH Cashewnoten ongezouten",3.19,250),"ahb":("AH Biologisch Cashewnoten ongebrand",6.99,400),"jr":("Jumbo Cashewnoten Ongezouten 200 g",3.19,200),"lr":("Cashewnoten",2.19,200)}),
("walnoten","Walnoten",706,{"ahr":("AH Terra Walnoten ongebrand",2.99,200),"ahb":("AH Biologisch Walnoten ongebrand",3.99,200),"jr":("Jumbo Ongebrande Walnoten 200 g",2.49,200),"lr":("Walnoten XXL",3.99,500),"lb":("Bio walnoten",2.69,150)}),
("kippenbouillon","Kippenbouillon (blokjes)",273,{"ahr":("AH Bouillon kip",0.59,120,"12 blokjes"),"jr":("Knorr Bouillon Kip 8 Stuks",1.29,80),"lr":("Kippenbouillonblok",0.54,120,"12 blokjes, gewicht geschat")}),
("runderbouillon","Runderbouillon (blokjes)",273,{"ahr":("AH Bouillon rund",0.59,120,"12 blokjes"),"jr":("Knorr Bouillonblokje Bouillon Rundvlees 8 stuks",1.29,80),"lr":("Runderbouillonblokjes",0.59,120)}),
("paprikapoeder","Paprikapoeder",359,{"ahr":("AH Paprika mild gemalen",0.79,48),"jr":("Verstegen Paprikapoeder Mild 38 g",2.99,38),"lr":("Paprikapoeder",0.76,50)}),
("komijn","Komijn (gemalen)",427,{"ahr":("AH Komijn gemalen",1.29,45),"jr":("Jumbo Komijnzaad Gemalen 35 g",2.09,35),"lr":("Komijn gemalen",0.69,45)}),
("italiaanse kruiden","Italiaanse kruiden",360,{"ahr":("AH Italiaanse kruidenmix",1.69,20),"jr":("Jumbo Italiaanse Kruidenmix 20 g",1.89,20),"lr":("Italiaanse kruidenmix",0.66,18)}),
("kaneel","Kaneel",316,{"ahr":("AH Kaneel gemalen",0.85,45),"jr":("Jumbo Kaneel 29 g",1.99,29),"lr":("Kaneel gemalen",0.59,40)}),
("tacokruiden","Taco-/fajitakruiden",373,{"ahr":("AH Fajita seasoning mix",0.59,30),"lr":("Mexicaanse kruidenmix",0.5,25)}),
("olijven","Olijven",122,{"ahr":("AH Zwarte olijven zonder pit",0.95,235,"uitgelekt gewicht geschat"),"ahb":("AH Biologisch Groene olijven zonder pit",1.59,240),"jb":("Jumbo Biologische Groene Olijven Zonder Pit 300 g",1.69,300),"lr":("Olijven zonder pit",1.49,370)}),
("augurken","Augurken",27,{"ahr":("AH Augurken zoetzuur",1.19,670,"pot, met vocht"),"ahb":("AH Biologisch Augurken zoetzuur",2.19,330),"jr":("Jumbo Zoetzuur Fijne Augurk 670 g",1.09,670,"pot, met vocht"),"lr":("Augurken",0.88,360)}),
("azijn","Azijn (wit/wijn)",22,{"ahr":("AH Natuurazijn wit",0.65,1250),"ahb":("AH Biologisch Natuurazijn",0.99,1000),"jr":("Jumbo Witte Natuurazijn 1,5L",0.99,1500),"jb":("Jumbo Biologisch Natuurazijn Wit 1 L",1.19,1000),"lr":("Azijn",0.77,1500)}),
("tomatensoep","Tomatensoep (kant-en-klaar)",47,{"ahr":("AH Rijkgevulde tomatensoep",1.79,800),"ahb":("AH Biologisch Tomatensoep",2.65,570),"jr":("Jumbo Rijkgevulde Tomatensoep 570ML",2.49,570),"jb":("Jumbo Biologisch Romige Tomatensoep 570ML",2.89,570),"lr":("Tomatensoep in blik",1.47,800),"lb":("Biologische tomatensoep in zak",2.45,570)}),
("sesamzaad","Sesamzaad",632,{"ahr":("Smaakt Sesamzaad gepeld",3.55,250),"jr":("Verstegen Sesamzaad 44 g",2.79,44)}),
# breakfast and lunch products (day planner, 2026-12-23). Fruit weights are without peel, so they are estimates.
("volkorenbrood","Volkorenbrood",235,{"ahr":("AH Extra lang lekker volkoren heel",0.95,800,"gewicht geschat"),"ahb":("AH Biologisch Bakkersbrood volkoren swirl half",1.29,400,"gewicht geschat"),"jr":("Jumbo - Fijn Volkoren - Half",0.99,400,"gewicht geschat"),"lr":("Fijn volkoren, heel",0.93,800,"gewicht geschat")}),
("muesli","Muesli (volkoren)",341,{"ahr":("AH Volkoren muesli naturel",2.79,1000),"ahb":("AH Biologisch Muesli volkoren",1.89,475),"jr":("Jumbo Muesli Fruit 1 kg",3.19,1000),"jb":("Jumbo Biologisch Volkoren Muesli met Rozijnen 500 g",2.39,500),"lr":("Basis muesli 6-granen",1.87,375),"lb":("Bio basis muesli",2.39,500)}),
("banaan","Bananen",92,{"ahr":("AH Bananen tros",1.35,600,"gewicht zonder schil geschat"),"ahb":("AH Biologisch Fairtrade bananen",2.25,600,"5 stuks, gewicht zonder schil geschat"),"jr":("Jumbo Dole Bananen 5 Stuks",1.99,600,"gewicht zonder schil geschat"),"jb":("Jumbo Fairtrade Bio Bananen 850 g",1.99,550,"gewicht zonder schil geschat"),"lr":("Bananen",0.99,600,"gewicht zonder schil geschat")}),
("blauwe bessen","Blauwe bessen",52,{"ahr":("AH Blauwe bessen",6.79,500),"ahb":("AH Biologisch Blauwe bessen",4.49,200),"jr":("Jumbo Blauwe Bessen 500 g",7.29,500),"jb":("Jumbo Biologisch Blauwe Bessen 250 g",3.29,250),"lr":("Blauwe bessen 400g",3.49,400),"lb":("Bio blauwe bessen",2.49,125)}),
("mandarijn","Mandarijnen",46,{"ahr":("AH Mandarijnen",2.39,750,"gewicht zonder schil geschat"),"ahb":("AH Biologisch Mandarijnen",3.19,560,"gewicht zonder schil geschat"),"jr":("Jumbo Mandarijnen 1 kg",2.19,750,"gewicht zonder schil geschat"),"jb":("Jumbo Biologisch Mandarijnen 750g",3.29,560,"gewicht zonder schil geschat"),"lr":("Mandarijnen",1.99,750,"gewicht zonder schil geschat"),"lb":("Bio mandarijnen",2.49,560,"gewicht zonder schil geschat")}),
("peer","Peren",55,{"ahr":("AH Conference bak",2.09,1000),"ahb":("AH Biologisch Conference schaal",3.15,700,"4 stuks, gewicht geschat"),"jr":("Jumbo Conference Peren 1 kg",1.89,1000),"jb":("Jumbo Biologische Peren 4 Stuks",2.99,700,"gewicht geschat"),"lr":("Conference peren",1.79,1000),"lb":("Bio peren",2.89,700,"gewicht geschat")}),
("cottage cheese","Cottage cheese (hüttenkäse)",92,{"ahr":("AH Cottage cheese",1.79,400),"ahb":("AH Biologisch Cottage cheese",1.29,200),"jr":("Jumbo cottage cheese 2 x 200g",1.78,400),"lr":("Cottage cheese",1.49,400),"lb":("Biologische cottage cheese",1.39,200)}),
("knackebrod","Knäckebröd (volkoren)",363,{"ahr":("AH Knäckebröd volkoren",1.25,375),"ahb":("AH Biologisch Knäckebröd sesam",1.55,225),"jr":("Jumbo Knäckebröd Volkoren 5 x 5 Stuks",1.19,375),"lr":("Volkoren knäckebrod",1.19,250),"lb":("Bio knäckebröd",1.79,250)}),
("hummus","Hummus",320,{"ahr":("AH Terra Plantaardige hummus naturel",1.39,200),"ahb":("AH Terra Plantaardig biologische hummus naturel",2.89,175),"jr":("Jumbo Houmous Naturel 200 g",1.28,200),"lr":("Hummus",1.27,200)}),
# 100+ recipes round (2026-12-24)
("sinaasappel","Sinaasappels",48,{"ahr":("AH Handsinaasappelen",3.29,1450,"gewicht zonder schil geschat"),"ahb":("AH Biologisch Handsinaasappelen",3.69,580,"4 stuks, gewicht zonder schil geschat"),"jr":("Jumbo Handsinaasappelen 2 kg",2.99,1450,"gewicht zonder schil geschat"),"jb":("Jumbo Biologische Perssinaasappel 1 kg",3.49,720,"perssinaasappel, gewicht zonder schil geschat"),"lr":("Handsinaasappels",2.89,1450,"gewicht zonder schil geschat"),"lb":("Bio handsinaasappels",2.49,720,"gewicht zonder schil geschat")}),
("kiwi","Kiwi's",62,{"ahr":("AH Groene kiwi's",4.99,870,"gewicht zonder schil geschat"),"ahb":("Zespri Sungold kiwi bio",4.99,350,"gele kiwi, 4 stuks, gewicht geschat"),"jr":("Jumbo Kiwi Groen 1 kg",4.99,870,"gewicht zonder schil geschat"),"jb":("Zespri Kiwifruit Biologisch Green 4 Stuks",4.39,350,"4 stuks, gewicht geschat"),"lr":("Kiwi groen schaal",3.99,870,"gewicht zonder schil geschat")}),
("druiven","Druiven",78,{"ahr":("AH Witte druiven pitloos",2.49,500),"jr":("Jumbo Pitloze Druiven Wit 500 g",2.65,500),"lr":("Druiven mix",2.49,500)}),
("aardbeien","Aardbeien",29,{"ahr":("AH Zakje met aardbeien",4.65,1000,"diepvries"),"jr":("Jumbo Vriesverse Aardbeien 250 g",1.99,250,"diepvries"),"lr":("Aardbeien DV",3.49,750,"diepvries"),"lb":("Bio aardbeien",2.99,200)}),
("frambozen","Frambozen",37,{"ahr":("AH Zakje met frambozen",4.89,750,"diepvries"),"jr":("Jumbo Frambozen 250 g",4.39,250),"lr":("DV Frambozen",3.57,500,"diepvries")}),
("dadels","Dadels (gedroogd)",305,{"ahr":("AH Dadels",1.89,250),"ahb":("AH Biologisch Medjoul dadels",3.69,225),"jr":("Jumbo Dadels Zonder Pit 225 g",2.39,225),"lr":("Dadels zonder pit",1.49,250),"lb":("Bio dadels deglet nour",1.79,250)}),
("rozijnen","Rozijnen",325,{"ahr":("AH Rozijnen",1.69,250),"ahb":("AH Biologisch Rozijnen",1.89,250),"jr":("Jumbo Zongedroogde Sultana Rozijnen 250g",1.69,250),"jb":("Jumbo Zongedroogde Sultana Rozijnen Biologisch 250g",2.39,250),"lr":("Rozijnen",0.79,250),"lb":("Biologische rozijnen",1.89,200)}),
("amandelen","Amandelen (ongebrand)",622,{"ahr":("AH Terra Ongebrande amandelen",2.29,200),"ahb":("AH Terra Biologisch amandelen ongebrand",7.99,400),"jr":("Jumbo Ongebrande Amandelen 200 g",2.49,200),"lr":("Amandelen",2.49,200)}),
("chiazaad","Chiazaad",443,{"ahb":("AH Biologisch Chiazaad",3.99,275)}),
("sojadrink","Sojadrink (ongezoet)",34,{"ahr":("AH Terra Plantaardige sojadrink ongezoet",0.89,1000),"jr":("Jumbo Sojadrink Ongezoet 1 L",0.85,1000),"lr":("Soja drink ongezoet",0.88,1000),"lb":("Bio sojadrink ongez.",0.83,1000)}),
("sojayoghurt","Sojayoghurt (naturel)",39,{"ahr":("AH Terra Plantaardig alternatief voor yoghurt",0.99,500),"jr":("Alpro Plantaardige Variatie Op Yoghurt Naturel Zonder Suiker 500g",2.49,500),"lr":("Plantaardig alternatief voor yoghurt",0.76,500)}),
("edamame","Edamame (sojabonen)",123,{"ahr":("AH Terra Gepelde edamame boontjes",2.39,450,"diepvries, gepeld"),"jr":("Jumbo Edamame Boontjes Gepeld 450 g",2.49,450,"diepvries, gepeld"),"lr":("Edamame sojabonen",1.49,400)}),
("roggebrood","Roggebrood",193,{"ahr":("Van Dijk Roggebrood",1.29,500),"jr":("Van Dijk's Ambachtelijk Fries Roggebrood 10 Plakjes 500 g",1.45,500),"lr":("Fries roggebrood",1.39,500)}),
("rijstwafels","Rijstwafels",390,{"ahr":("AH Rijstwafels naturel",0.55,130),"ahb":("AH Biologisch Rijstwafels naturel",0.75,100,"13 stuks, gewicht geschat"),"jr":("Jumbo Rijstwafels Naturel 130 g",0.62,130),"jb":("Jumbo Biologisch Rijstwafels Zeezout 130 g",0.97,130),"lr":("Ongezouten rijstwafels",0.55,130),"lb":("Bio rijstwafels",1.95,100)}),
("witte bollen","Zachte witte bollen",250,{"ahr":("AH Witte bollen",1.35,500,"10 stuks, gewicht geschat"),"jr":("Jumbo - Witte Puntjes - 6 Stuks",1.59,300,"6 stuks, gewicht geschat"),"lr":("Witte bollen 10x50g",1.28,500)}),
("haring","Zoute haring",172,{"ahr":("AH Zoute haringen",1.69,175,"gewicht zonder vocht en graat geschat"),"jr":("Jumbo Maatjesharing met Uitjes 1 Stuk",1.75,75,"1 stuk, gewicht geschat"),"lr":("Maatjesharing XXL",2.99,350)}),
("mosselen","Mosselen",67,{"ahr":("AH Verse mosselen",8.99,500,"2 kg met schelp, gewicht zonder schelp geschat"),"jr":("Jumbo Mosselen Super 2kg",9.99,500,"2 kg met schelp, gewicht zonder schelp geschat"),"lr":("Mosselen MSC",8.99,500,"2 kg met schelp, gewicht zonder schelp geschat")}),
("geitenkaas","Zachte geitenkaas",207,{"ahr":("AH Geitenkaas ongesneden",1.99,180),"ahb":("AH Biologisch Geitenkaas naturel 48+",2.99,122),"jr":("Chabichou Zachte Geitenkaas 45+ 150 g",4.99,150),"jb":("Jumbo Biologisch Geitenkaas 48+ ca. 125 g",2.49,125),"lr":("Geitenkaasrol",2.29,180)}),
("radijs","Radijs",22,{"ahr":("AH Radijs",0.79,200),"jr":("Jumbo Radijs 200 g",0.85,200),"lr":("Snackradijs",0.89,250)}),
("pompoenpitten","Pompoenpitten",574,{"ahr":("AH Pompoenpitten",3.29,100),"ahb":("AH Biologisch Pompoenpitten",6.39,500),"jr":("Jumbo Pompoenpitten Ongeroosterd 125 g",3.49,125),"jb":("Jumbo Pompoenpitten Biologisch 500 g",6.39,500),"lr":("Pompoenpitten",1.99,200)}),
("kappertjes","Kappertjes",43,{"ahr":("AH Kappertjes",0.79,60,"uitgelekt gewicht geschat"),"ahb":("AH Biologisch Kappertjes",0.85,60,"uitgelekt gewicht geschat"),"jr":("Jumbo Kappertjes in Azijn 100 g",0.49,60,"uitgelekt gewicht geschat"),"lr":("Kappertjes",0.45,60,"uitgelekt gewicht geschat")}),
# dishes from other kitchens (2026-12-24)
("boemboe rendang","Boemboe rendang (kruidenpasta)",306,{"ahr":("AH Boemboe rendang",0.99,95)}),
("rotivellen","Rotivellen",307,{"ahr":("Faja Lobi Surinaamse sandhia's roti",3.09,200),"jr":("Faja Lobi Sandhia's Roti 4 Stuks 280 g",3.29,280),"lr":("Roti wraps",1.49,370)}),
("ras el hanout","Ras el hanout",300,{"ahr":("Euroma Ras el hanout by Jonnie Boer",3.29,49),"jr":("Verstegen World Spice Blend Ras El Hanout 34g",2.99,34)}),
]
REC=[
("Hutspot met klapstuk",[("aardappelen",250),("winterpeen",150),("uien",75),("runderlappen",125),("boter",10),("melk",30)]),
("Boerenkool met rookworst",[("aardappelen",250),("boerenkool",150),("rookworst",90),("melk",50),("boter",10),("spekjes",25)]),
("Spaghetti bolognese",[("spaghetti",100),("rundergehakt",125),("tomatenblokjes",200),("uien",50),("knoflook",5),("winterpeen",50),("parmigiano",10)]),
("Nasi goreng",[("rijst",75),("kipfilet",100),("eieren",60),("wokgroente",150),("ketjap",15),("uien",25)]),
("Macaroni met ham en kaas",[("macaroni",100),("hamblokjes",50),("geraspte kaas",40),("tomatenpuree",20),("paprika",75),("uien",50)]),
("Erwtensoep",[("spliterwten",75),("rookworst",50),("winterpeen",50),("prei",50),("knolselderij",50),("aardappelen",50),("spekjes",25),("uien",25)]),
("Kip kerrie met rijst",[("rijst",75),("kipfilet",125),("kokosmelk",100),("kerrie",3),("uien",50),("paprika",75)]),
("Pannenkoeken",[("bloem",60),("melk",125),("eieren",30),("boter",10),("stroop",20)]),
("Chili con carne",[("rundergehakt",100),("kidneybonen",100),("tomatenblokjes",150),("uien",50),("paprika",75),("rijst",75),("mais",50),("knoflook",3)]),
("Zalm met broccoli en krieltjes",[("zalmfilet",125),("broccoli",200),("krieltjes",200),("boter",10)]),
("Zuurkoolstamppot met spek",[("aardappelen",250),("zuurkool",150),("spekjes",50),("melk",30),("boter",10)]),
("Andijviestamppot met gehaktbal",[("aardappelen",250),("andijvie",125),("hoh gehakt",125),("melk",30),("boter",15),("spekjes",25)]),
("Aardappelen, sperziebonen en slavink",[("aardappelen",250),("sperziebonen",200),("slavink",110),("boter",10)]),
("Bami goreng",[("mie",75),("kipfilet",100),("bamigroente",150),("ketjap",15),("uien",25)]),
("Wraps met kip",[("wraps",80),("kipfilet",125),("paprika",75),("ijsbergsla",40),("creme fraiche",30),("uien",25),("geraspte kaas",20)]),
("Ovenschotel met gehakt en aardappel",[("aardappelen",250),("hoh gehakt",125),("uien",50),("tomatenblokjes",100),("geraspte kaas",30)]),
("Groentesoep met balletjes",[("soepgroente",150),("soepballetjes",60),("bouillon",10),("uien",25),("stokbrood",75)]),
("Tomatensoep met brood",[("tomatenblokjes",300),("uien",50),("bouillon",5),("creme fraiche",25),("stokbrood",100),("boter",10)]),
("Kibbeling met friet",[("kibbeling",150),("friet",200),("ijsbergsla",50)]),
("Linzencurry",[("rode linzen",75),("kokosmelk",100),("tomatenblokjes",100),("uien",50),("spinazie",100),("rijst",75),("kerrie",3),("knoflook",3)]),
("Lasagne",[("lasagne",60),("rundergehakt",100),("tomatenblokjes",150),("uien",50),("knoflook",3),("melk",150),("bloem",15),("boter",15),("geraspte kaas",30)]),
("Hachee met rode kool",[("runderlappen",150),("uien",150),("bloem",10),("boter",15),("aardappelen",250),("rode kool",150)]),
("Witlofschotel met ham en kaas",[("witlof",200),("hamblokjes",50),("geraspte kaas",40),("aardappelen",250),("melk",100),("bloem",10),("boter",15)]),
("Gehaktballen met doperwten",[("hoh gehakt",125),("eieren",15),("aardappelen",250),("doperwten",150),("boter",15)]),
("Kippenpootjes met appelmoes en friet",[("drumsticks",250),("friet",200),("appelmoes",100)]),
("Shakshuka",[("eieren",120),("tomatenblokjes",200),("paprika",85),("uien",50),("knoflook",3),("stokbrood",75)]),
("Boerenomelet",[("eieren",120),("aardappelen",150),("spekjes",30),("uien",40),("paprika",50),("prei",50),("boter",10)]),
("Risotto met champignons",[("risottorijst",80),("champignons",150),("uien",40),("bouillon",5),("parmigiano",15),("boter",15)]),
("Pasta carbonara",[("spaghetti",100),("spekjes",60),("eieren",60),("parmigiano",20)]),
("Prei-ovenschotel met kaas",[("aardappelen",250),("prei",200),("geraspte kaas",40),("melk",100),("bloem",10),("boter",10)]),
("Kipsaté met rijst",[("kipfilet",125),("satesaus",60),("rijst",75),("ketjap",10),("ijsbergsla",40)]),
("Pasta met zalm en rucola",[("fusilli",100),("zalmfilet",100),("rucola",50),("creme fraiche",50),("knoflook",3),("pijnboompitten",8),("citroen",10)]),
("Kip met sperziebonen en krieltjes",[("kipfilet",125),("sperziebonen",200),("krieltjes",200),("boter",15)]),
("Gevulde paprika",[("paprika",170),("hoh gehakt",100),("rijst",40),("tomatenpuree",15),("uien",40),("geraspte kaas",25)]),
("Couscous met kip en groente",[("couscous",75),("kipfilet",100),("courgette",150),("paprika",85),("uien",40),("knoflook",3)]),
("Broccoli-aardappelgratin met garnalen",[("aardappelen",200),("broccoli",200),("garnalen",80),("creme fraiche",50),("melk",50),("geraspte kaas",30)]),
("Bloemkool met kaassaus en gehaktbal",[("bloemkool",250),("aardappelen",250),("hoh gehakt",100),("melk",100),("bloem",10),("boter",20),("geraspte kaas",30)]),
("Vissticks met puree en spinazie",[("vissticks",120),("aardappelen",250),("spinazie",150),("melk",50),("boter",10)]),
("Pasta pesto met kip en courgette",[("penne",100),("pesto",40),("kipfilet",100),("courgette",100)]),
("Kapucijners met spek en ui",[("kapucijners",180),("spekjes",50),("uien",75),("aardappelen",200)]),
# vegan dinners (2026-12-23)
("Chili sin carne",[("kidneybonen",100),("zwarte bonen",60),("tomatenblokjes",200),("paprika",85),("mais",40),("uien",50),("knoflook",3),("komijn",2),("rijst",50)]),
("Kikkererwtencurry met bloemkool",[("kikkererwten",120),("bloemkool",150),("kokosmelk",75),("tomatenblokjes",100),("uien",50),("knoflook",3),("kerrie",3),("rijst",50)]),
("Tofu uit de wok met broccoli",[("tofu",125),("broccoli",200),("paprika",85),("sojasaus",15),("gember",5),("knoflook",3),("zonnebloemolie",10),("zilvervliesrijst",40)]),
("Pasta met rode linzensaus",[("fusilli",90),("rode linzen",60),("tomatenblokjes",200),("winterpeen",50),("uien",50),("knoflook",3),("italiaanse kruiden",1),("olijfolie",8),("tauge",20)]),
("Boerenkoolstamppot met tempeh",[("aardappelen",250),("boerenkool",150),("tempeh",90),("uien",50),("mosterd",10),("olijfolie",15)]),
("Couscous met geroosterde groente",[("couscous",60),("kikkererwten",100),("courgette",150),("paprika",85),("rode ui",50),("olijfolie",12),("citroen",15),("komijn",2)]),
("Erwtensoep zonder vlees",[("spliterwten",70),("knolselderij",100),("winterpeen",75),("prei",75),("uien",25),("bouillon",5)]),
("Wraps met zwarte bonen en hummus",[("wraps",80),("zwarte bonen",100),("kikkererwten",80),("zoete aardappel",150),("verse spinazie",30),("tomaten",60),("citroen",10),("knoflook",3),("olijfolie",10),("tacokruiden",3)]),
("Quiche met spinazie en feta",[("bloem",45),("boter",22),("verse spinazie",150),("eieren",90),("kookroom",50),("feta",40),("uien",40),("olijfolie",5)]),
("Pompoensoep met kokosmelk",[("pompoen",300),("winterpeen",75),("uien",50),("knoflook",3),("gember",5),("bouillon",4),("kokosmelk",50),("olijfolie",5),("pompoenpitten",10),("stokbrood",75)]),
("Moussaka",[("aubergine",200),("aardappelen",150),("rundergehakt",100),("tomatenblokjes",150),("uien",50),("knoflook",3),("griekse yoghurt",75),("eieren",30),("feta",20),("olijfolie",10),("kaneel",0.5)]),
("Ratatouille met brood",[("aubergine",120),("courgette",120),("paprika",100),("tomatenblokjes",150),("uien",60),("knoflook",4),("olijfolie",12),("italiaanse kruiden",1),("stokbrood",120)]),
("Mosselen met friet",[("mosselen",250),("friet",200),("prei",75),("winterpeen",50),("uien",50),("bleekselderij",30),("boter",8),("mayonaise",15)]),
("Pad thai met garnalen",[("rijstnoedels",80),("garnalen",100),("eieren",60),("tauge",100),("lente-ui",25),("winterpeen",50),("knoflook",3),("limoen",20),("sojasaus",15),("suiker",6),("pindakaas",15),("zonnebloemolie",10)]),
("Goulash met aardappel",[("runderlappen",125),("uien",100),("paprika",100),("tomatenblokjes",100),("aardappelen",200),("paprikapoeder",4),("knoflook",3),("runderbouillon",3),("zonnebloemolie",8),("creme fraiche",15)]),
("Hamburger met friet",[("hamburgers",100),("hamburgerbroodjes",60),("goudse kaas",20),("ijsbergsla",30),("tomaten",60),("rode ui",20),("augurken",20),("ketchup",15),("friet",150),("zonnebloemolie",4)]),
("Groene curry met kip",[("kipfilet",110),("kokosmelk",100),("currypasta",15),("sperziebonen",100),("paprika",80),("basmatirijst",70),("limoen",10),("zonnebloemolie",5)]),
("Gnocchi met tomaat en mozzarella",[("gnocchi",175),("passata",150),("cherrytomaten",100),("mozzarella",50),("uien",40),("knoflook",3),("olijfolie",8),("verse kruiden",3)]),
("Salade met gebakken halloumi",[("halloumi",100),("komkommer",100),("cherrytomaten",120),("winterpeen",60),("rucola",50),("rode ui",25),("olijven",20),("citroen",15),("olijfolie",12),("pompoenpitten",10)]),
("Aubergine uit de oven met mozzarella",[("aubergine",300),("passata",200),("mozzarella",90),("knoflook",4),("uien",40),("olijfolie",15),("italiaanse kruiden",1)]),
("Broccolisoep met roomkaas",[("broccoli",250),("aardappelen",75),("uien",50),("knoflook",3),("bouillon",4),("roomkaas",30),("olijfolie",5),("stokbrood",75)]),
# meat only (2026-12-24)
("Biefstuk uit de grillpan",[("biefstuk",200),("boter",10),("knoflook",2)]),
("Karbonade uit de pan",[("karbonade",200),("boter",15),("mosterd",5)]),
("Krokante speklappen uit de oven",[("speklappen",150),("paprikapoeder",1)]),
("Kippendijen uit de oven",[("kippendijen",200),("olijfolie",5),("paprikapoeder",2),("knoflook",3)]),
("Drumsticks uit de oven",[("drumsticks",300),("olijfolie",5),("paprikapoeder",2),("knoflook",3)]),
("Varkenshaas met mosterdboter",[("varkenshaas",200),("boter",15),("mosterd",10)]),
("Hamburgers zonder broodje",[("hamburgers",200),("boter",5),("mosterd",10)]),
("Braadworst uit de pan",[("braadworst",200),("boter",10),("mosterd",10)]),
("Gehaktballetjes met mosterd",[("hoh gehakt",150),("eieren",15),("mosterd",10),("boter",15)]),
# dishes from other kitchens (2026-12-24)
("Gado-gado",[("krieltjes",150),("sperziebonen",100),("spitskool",75),("tauge",60),("winterpeen",50),("eieren",60),("satesaus",75)]),
("Soto ajam",[("kipfilet",100),("rijstnoedels",50),("tauge",75),("eieren",60),("prei",60),("winterpeen",50),("uien",40),("gember",5),("knoflook",4),("kerrie",2),("bouillon",5),("limoen",15),("zonnebloemolie",5)]),
("Rendang met rijst",[("runderlappen",125),("boemboe rendang",25),("kokosmelk",100),("uien",60),("knoflook",4),("basmatirijst",75),("sperziebonen",125),("zonnebloemolie",5)]),
("Roti met kip en sperziebonen",[("rotivellen",70),("kippendijen",110),("aardappelen",150),("sperziebonen",125),("eieren",60),("tomaten",50),("uien",50),("knoflook",4),("kerrie",5),("bouillon",3),("zonnebloemolie",8)]),
("Kapsalon",[("friet",200),("kipshoarma",100),("geraspte kaas",30),("ijsbergsla",50),("tomaten",75),("komkommer",75),("yoghurt",30),("mayonaise",10),("knoflook",2),("sambal",5),("zonnebloemolie",4)]),
("Kofte met bulgur en yoghurt",[("rundergehakt",110),("bulgur",70),("tomaten",100),("komkommer",75),("paprika",60),("uien",40),("rode ui",15),("knoflook",3),("komijn",1),("paprikapoeder",1),("tomatenpuree",10),("yoghurt",60),("verse kruiden",4),("citroen",15),("olijfolie",10)]),
("Cevapcici met ajvar en brood",[("rundergehakt",125),("pita",80),("paprika",150),("aubergine",80),("rode ui",30),("tomaten",75),("knoflook",5),("paprikapoeder",1),("azijn",3),("olijfolie",10)]),
("Sarma met aardappelpuree",[("spitskool",200),("rundergehakt",100),("rijst",20),("tomatenblokjes",150),("uien",50),("knoflook",3),("paprikapoeder",2),("bouillon",3),("aardappelen",200),("melk",30),("boter",5),("zonnebloemolie",5),("creme fraiche",15)]),
("Borsjt met roggebrood",[("rode bieten",175),("spitskool",75),("aardappelen",100),("winterpeen",60),("uien",50),("witte bonen",60),("tomatenpuree",15),("knoflook",4),("bouillon",5),("azijn",5),("zonnebloemolie",7),("creme fraiche",25),("roggebrood",50)]),
("Biefstuk stroganoff met rijst",[("biefstuk",110),("champignons",125),("uien",60),("creme fraiche",40),("mosterd",5),("paprikapoeder",2),("bouillon",3),("tomatenpuree",8),("rijst",75),("boter",10),("augurken",25)]),
("Mac and cheese met broccoli",[("macaroni",85),("geraspte kaas",60),("melk",150),("bloem",10),("boter",10),("mosterd",4),("broccoli",150),("paneermeel",8)]),
("Cottage pie",[("rundergehakt",110),("aardappelen",250),("winterpeen",75),("uien",60),("bleekselderij",40),("diepvries groente",60),("tomatenpuree",15),("bouillon",4),("bloem",4),("melk",35),("boter",10),("zonnebloemolie",4)]),
("Tajine met kip, citroen en olijven",[("kippendijen",110),("couscous",70),("winterpeen",100),("courgette",100),("uien",60),("kikkererwten",50),("olijven",25),("citroen",20),("ras el hanout",2),("knoflook",4),("bouillon",3),("olijfolie",8),("verse kruiden",3)]),
("Harira met brood",[("groene linzen",60),("kikkererwten",60),("tomatenblokjes",150),("bleekselderij",50),("winterpeen",50),("uien",60),("tomatenpuree",10),("ras el hanout",2),("gember",3),("bouillon",5),("verse kruiden",4),("citroen",15),("olijfolie",8),("stokbrood",75)]),
]

BLURB={
"Quiche met spinazie en feta":"Spinazie, ei en feta op een bodem van deeg. Knijp de spinazie goed uit, anders eet je soep.",
"Pompoensoep met kokosmelk":"Pompoen, wortel en kokosmelk, met brood erbij. De pompoen snijden is meteen je sport.",
"Moussaka":"Aubergine, aardappel en gehakt onder een laag yoghurt. Veel pannen, weinig spijt.",
"Ratatouille met brood":"Aubergine, courgette, paprika en tomaat, met brood. De rat uit de film doe ik er niet bij.",
"Mosselen met friet":"Mosselen met prei en wortel, friet erbij. De eerste lege schelp is je vork.",
"Pad thai met garnalen":"Rijstnoedels met garnalen, ei, taugé en limoen. Leg alles klaar, want de wok wacht niet.",
"Goulash met aardappel":"Rundvlees, paprika en aardappel, lang gestoofd. Jij doet een half uur, de pan de rest.",
"Hamburger met friet":"Burger met kaas, sla en tomaat, friet erbij. Netjes eten lukt niet, dus begin er niet aan.",
"Groene curry met kip":"Kip, sperziebonen en paprika in groene kokossaus. Proef de currypasta eerst, die meent het.",
"Gnocchi met tomaat en mozzarella":"Gnocchi in tomatensaus met gesmolten mozzarella. Drijven ze, dan zijn ze klaar. Makkelijker wordt het niet.",
"Salade met gebakken halloumi":"Gebakken halloumi op rucola, komkommer en tomaat. De kaas piept als je kauwt, dat hoort zo.",
"Aubergine uit de oven met mozzarella":"Aubergine, tomatensaus en mozzarella in laagjes. Lasagne die de pasta vergeten is.",
"Broccolisoep met roomkaas":"Broccoli, aardappel en roomkaas, met brood erbij. Groener wordt je dinsdag niet.",
"Zuurkoolstamppot met spek":"Zuurkool door de puree, met krokante spekjes. Je houdt ervan of je bent nog niet zover.",
"Andijviestamppot met gehaktbal":"Rauwe andijvie door de puree, met een zelfgedraaide gehaktbal. Laat een kuiltje voor de jus.",
"Aardappelen, sperziebonen en slavink":"Aardappel, groente, vlees. Zo at je oma ook, en die had gelijk.",
"Bami goreng":"Mie met kip, groente en ketjap. Klaar terwijl jij nog twijfelt over de afhaal.",
"Wraps met kip":"Kip, paprika en sla in een wrap. Iedereen vult zelf, en altijd te vol.",
"Ovenschotel met gehakt en aardappel":"Gehakt en aardappel met gesmolten kaas. De oven doet het werk, jij krijgt de complimenten.",
"Groentesoep met balletjes":"Heldere soep met balletjes en stokbrood. Iedereen telt stiekem de balletjes.",
"Tomatensoep met brood":"Zelfgemaakt en romig met crème fraîche. Het blik mag in de kast blijven.",
"Kibbeling met friet":"Vis en friet uit de oven. Smaakt naar de kraam, zonder de meeuwen.",
"Linzencurry":"Vegan en romig, met rode linzen en spinazie. Kost weinig, vult veel.",
"Hutspot met klapstuk":"Peen, ui en aardappel door elkaar gestampt, met zacht stoofvlees. Mooi is het niet, lekker wel.",
"Boerenkool met rookworst":"Met spekjes en een flinke rookworst. Smaakt het best als het buiten rotweer is.",
"Spaghetti bolognese":"Rundergehakt, tomaat en geduld. Trek geen wit shirt aan.",
"Nasi goreng":"Gebakken rijst met kip, groente en een ei erop. Het ei is niet onderhandelbaar.",
"Macaroni met ham en kaas":"Ham, kaas, paprika en klaar in 25 minuten. Niemand is hier te oud voor.",
"Erwtensoep":"Dikke snert met rookworst en spek. Blijft de lepel staan, dan is hij goed.",
"Kip kerrie met rijst":"Romig, met kokosmelk en paprika. Niet authentiek, wel lekker.",
"Pannenkoeken":"Bloem, melk, ei en stroop. De eerste mislukt altijd, dat hoort zo.",
"Chili con carne":"Gehakt, bonen en mais, met rijst. Morgen is hij nog beter.",
"Zalm met broccoli en krieltjes":"Zalm, broccoli en gebakken krieltjes. Ziet er duur uit, en eerlijk: goedkoop is zalm ook niet.",
"Lasagne":"Pasta, gehaktsaus, witte saus, kaas. En dan nog een keer. Het is werk, ik ga niet liegen.",
"Hachee met rode kool":"Rundvlees en veel ui, lang gestoofd. Je huis ruikt er morgen nog naar, en dat is een pluspunt.",
"Witlofschotel met ham en kaas":"Witlof, ham en kaassaus uit de oven. Een beetje bitter, net als sommige gasten.",
"Gehaktballen met doperwten":"Gehaktbal, aardappelen en doperwten. De helft van de erwten rolt van je vork.",
"Kippenpootjes met appelmoes en friet":"Krokante pootjes uit de oven, met friet en appelmoes. Bestek is optioneel.",
"Shakshuka":"Eieren gepocheerd in tomaat en paprika, met brood om te dippen. Moeilijke naam, makkelijk gerecht.",
"Boerenomelet":"Ei met aardappel, spek en groente. Redt elke avond waarop je geen plan had.",
"Risotto met champignons":"Romige rijst met champignons en Parmezaan. Je moet blijven roeren, dus leg je telefoon weg.",
"Pasta carbonara":"Spek, ei en kaas door de spaghetti. Geen room, anders belt Italië.",
"Prei-ovenschotel met kaas":"Zachte prei in kaassaus over aardappelpuree. Prei klinkt saai, tot er kaas op ligt.",
"Kipsaté met rijst":"Kip met satésaus, rijst en frisse sla. We weten allemaal dat het om de saus gaat.",
"Pasta met zalm en rucola":"Romige pasta met zalm, rucola en pijnboompitten in 25 minuten. Doet duurder dan het koken is.",
"Kip met sperziebonen en krieltjes":"Kip, boontjes en gebakken krieltjes. Niet spannend, wel gewoon goed.",
"Gevulde paprika":"Paprika met gehakt en rijst, kaas erover. Je mag je bord opeten.",
"Couscous met kip en groente":"Couscous met kip, courgette en paprika. De couscous kookt zichzelf, bijna dan.",
"Broccoli-aardappelgratin met garnalen":"Aardappel, broccoli en garnalen onder een kaaskorst. Om het korstje wordt gevochten.",
"Bloemkool met kaassaus en gehaktbal":"Bloemkool, aardappelen en een gehaktbal. De kaassaus doet het praatwerk.",
"Vissticks met puree en spinazie":"Vissticks, puree en spinazie. Doe niet alsof het alleen voor de kinderen is.",
"Pasta pesto met kip en courgette":"Groene pesto, kip en courgette in 20 minuten. Geen smoesjes dus.",
"Kapucijners met spek en ui":"Kapucijners met spek, ui en aardappelen. Ouderwets, en daar is niets mis mee.",
"Chili sin carne":"Twee soorten bonen, mais en paprika. Zonder vlees, en je hoeft het niemand te vertellen.",
"Kikkererwtencurry met bloemkool":"Milde curry met kokosmelk, bloemkool en kikkererwten. Pittiger mag, dat is jouw feestje.",
"Tofu uit de wok met broccoli":"Krokante tofu met broccoli, paprika en een beetje rijst. Tofu smaakt naar niets, tot je hem goed bakt.",
"Pasta met rode linzensaus":"Fusilli met een dikke tomatensaus van rode linzen, met taugé erop. Die taugé is raar, maar werkt.",
"Boerenkoolstamppot met tempeh":"Stamppot met gebakken tempeh, ui en mosterd. Zonder worst, en de boerenkool klaagt niet.",
"Couscous met geroosterde groente":"Groente uit de oven met kikkererwten, citroen en komijn. Snijden, schuiven, wachten.",
"Erwtensoep zonder vlees":"Dikke snert met veel groente, zonder worst en spek. De lepel blijft ook hier staan.",
"Wraps met zwarte bonen en hummus":"Zelfgemaakte hummus, zwarte bonen en zoete aardappel in een wrap. Servetten klaarleggen.",
"Biefstuk uit de grillpan":"Rosé biefstuk met strepen van de grillpan. Vijf minuten laten rusten, en ja, dat duurt lang.",
"Karbonade uit de pan":"Schouderkarbonade, bruin gebakken in boter, met mosterdjus. Meer staat er niet op het bord, en dat klopt.",
"Krokante speklappen uit de oven":"Speklappen met zout en paprikapoeder, krokant uit de oven. Je hoort jezelf kauwen.",
"Kippendijen uit de oven":"Kippendijen met paprikapoeder en knoflook, uit de oven. De kipfilet is jaloers.",
"Drumsticks uit de oven":"Kippenpootjes met paprikapoeder en een krokant velletje. Het handvat zit er al aan.",
"Varkenshaas met mosterdboter":"Varkenshaas in plakken, met boter en mosterd. Klinkt als zondag, kan op dinsdag.",
"Hamburgers zonder broodje":"Twee hamburgers uit de pan, met mosterd. Het broodje is niet vergeten, het was niet uitgenodigd.",
"Braadworst uit de pan":"Braadworst uit de pan, met mosterd. Doe de deksel erop, dan blijft je fornuis ook te redden.",
"Gehaktballetjes met mosterd":"Kleine gehaktballetjes zonder paneermeel, gebakken in boter. Tel ze vooraf, anders klopt het straks niet.",
# dishes from other kitchens (2026-12-24)
"Gado-gado":"Aardappel, groente en ei onder een warme pindasaus. Letterlijk 'mengelmoes', en dat bedoelen ze goed.",
"Soto ajam":"Gele kippensoep met noedels, taugé en ei. Indonesische kippensoep, dus ook goed als je níét ziek bent.",
"Rendang met rijst":"Rundvlees, uren gestoofd in kokosmelk en kruiden, met rijst en boontjes. Haast is hier het enige verkeerde ingrediënt.",
"Roti met kip en sperziebonen":"Surinaamse roti met kerriekip, aardappel, boontjes en ei. Bestek mag blijven liggen, je roti ís het bestek.",
"Kapsalon":"Friet, shoarma, gesmolten kaas en sla. Bedacht door een Rotterdamse kapper, en nee, hij knipte er niets af.",
"Kofte met bulgur en yoghurt":"Turkse gehaktballetjes met tomatenbulgur, salade en yoghurt. De neef van je gehaktbal, maar dan bereisd.",
"Cevapcici met ajvar en brood":"Gegrilde gehaktrolletjes van de Balkan, met zelfgemaakte paprikasaus, brood en rauwe ui. Plan geen date erna.",
"Sarma met aardappelpuree":"Koolrolletjes van de Balkan met gehakt en rijst in tomatensaus, puree erbij. Inpakken kun je al, het was net Sinterklaas.",
"Borsjt met roggebrood":"Bietensoep uit Oekraïne, geliefd in heel Oost-Europa, met kool, bonen en roggebrood. Draag vandaag geen wit.",
"Biefstuk stroganoff met rijst":"Reepjes biefstuk en champignons in romige mosterdsaus, met rijst. Russische adel op een doordeweekse dinsdag.",
"Mac and cheese met broccoli":"Amerikaanse macaroni in kaassaus uit de oven. De broccoli is mijn idee, de Amerikanen kun je hier niets verwijten.",
"Cottage pie":"Engelse ovenschotel van gehakt en groente onder een dak van puree. Een pie zonder deeg, en niemand die klaagt.",
"Tajine met kip, citroen en olijven":"Marokkaanse stoof met kip, groente, citroen en olijven, met couscous. Geen tajine in huis? Een pan met een deksel houdt ook zijn mond.",
"Harira met brood":"Marokkaanse soep met linzen, kikkererwten en tomaat, met brood. Bekend van de ramadan, maar ook op een natte maandag prima.",
}
# Lidl is off the site since December 2026: it publishes no normal prices and the second-hand list stood still. How to bring it back: README, "Lidl".
SHOPS={"ah":"Albert Heijn","jumbo":"Jumbo","aldi":"Aldi"}
KEYS={"ah":("ahr","ahb"),"jumbo":("jr","jb"),"aldi":("ar","ab")}
# The size text of the shop, for products where our grams are not the size on the pack (drained, peeled, per piece)
# and the name alone does not say which pack. Without a line here, fetch_prices.py wants a pack of our grams (3% either way).
PACK={("knoflook","ah","r"):"2 stuks",("eieren","ah","b"):"10 stuks",("eieren","jumbo","b"):"258 g",("prei","ah","r"):"per stuk",("prei","jumbo","b"):"100 g",
 ("kidneybonen","ah","r"):"400 g",("kidneybonen","ah","b"):"360 g",("kikkererwten","ah","r"):"400 g",("zwarte bonen","ah","r"):"400 g",("groene linzen","ah","r"):"400 g",
 ("avocado","ah","r"):"per stuk",("citroen","ah","r"):"per stuk",("mozzarella","jumbo","r"):"225 g",("kiwi","aldi","r"):"1 kg",("witte bollen","aldi","r"):"12 stuks"}

# Affiliate links. Leave empty until the sign-up is approved; the buttons then show "binnenkort".
AFF={"picnic":"","ah":""}

# Accounts (Supabase). URL and publishable key are public by design; NEVER put the secret key here.
# Login stays hidden on the site until url, key and CONTACT are filled in.
# OWNER may stay empty: the privacy page then says 'a small, independent project' (Ken's choice, 2026-12-15).
SUPA={"url":"https://ygapreloczkwntseaepu.supabase.co","key":"sb_publishable_zjtTn8zO6iWzOQsYrxTT_Q_Ry3FeBVF",
 "google":"586309122188-rf1svo04uo6f52cquktictsc482t9ism.apps.googleusercontent.com"} # public client id, the same one as in Supabase
# Shown on the privacy page: who runs the site and how to reach them.
OWNER=""
CONTACT="privacy@thefoodie.nl"
# Feedback on prices, recipes and the site (footer, dish page, recipe form). Needs mail forwarding, like privacy@.
FEEDBACK="feedback@thefoodie.nl"

# Cooking steps, written for thefoodie.nl, matched to the ingredient lists above.
# name: (minutes, [steps])
STEPS={
"Quiche met spinazie en feta":(70,[
"Verwarm de oven voor op 200 °C. Kneed de bloem, koude boter, een snufje zout en een scheutje koud water tot een deeg. Rol het uit, bekleed er een ingevette taartvorm mee en prik gaatjes in de bodem.",
"Snijd de ui fijn en bak hem 5 minuten in de olie. Laat de spinazie in delen slinken en knijp het vocht er goed uit.",
"Klop de eieren los met de room en wat peper. Schep de spinazie, ui en verkruimelde feta erdoor.",
"Giet de vulling in de vorm en bak de quiche 35 minuten, tot het ei gestold is en de rand goudbruin is. Laat 5 minuten staan voor je snijdt."]),
"Pompoensoep met kokosmelk":(35,[
"Snijd de pompoen, wortel en ui in stukken. Een flespompoen moet je schillen, een oranje pompoen niet.",
"Fruit de ui met de fijngehakte knoflook en gember 3 minuten in de olie.",
"Voeg pompoen en wortel toe met 250 ml water per persoon en het bouillonblokje. Kook in 20 minuten gaar.",
"Pureer de soep glad met de kokosmelk. Rooster de pompoenpitten kort in een droge pan, strooi ze erover en eet er brood bij."]),
"Moussaka":(80,[
"Verwarm de oven voor op 200 °C. Snijd aubergine en aardappel in plakken van een halve centimeter. Kook de aardappel 5 minuten voor.",
"Bestrijk de aubergine met de helft van de olie en rooster de plakken 20 minuten in de oven.",
"Bak de gesneden ui, knoflook en het gehakt in de rest van de olie. Voeg de tomaat en kaneel toe en laat 15 minuten inkoken.",
"Leg de aardappel, het gehakt en de aubergine in lagen in een ovenschaal.",
"Klop de yoghurt met het ei en de verkruimelde feta, giet over de schotel en bak 30 minuten tot de bovenkant goudbruin is."]),
"Ratatouille met brood":(50,[
"Snijd de aubergine, courgette, paprika en ui in blokjes van 2 centimeter.",
"Bak de aubergine 6 minuten in twee derde van de olie op hoog vuur. Schep hem uit de pan.",
"Bak de ui, paprika en knoflook 5 minuten in de rest van de olie. Voeg de courgette toe en bak nog 3 minuten.",
"Doe de aubergine terug, voeg de tomaat en kruiden toe en laat 20 minuten zacht stoven. Breng op smaak met zout en peper en eet er brood bij."]),
"Mosselen met friet":(35,[
"Bak de friet in de oven volgens de verpakking.",
"Spoel de mosselen onder koud water. Gooi kapotte mosselen weg, en ook open mosselen die niet dichtgaan als je erop tikt.",
"Snijd prei, wortel, ui en selderij klein en bak ze 4 minuten in de boter in een grote pan. Voeg een scheut water en peper toe.",
"Doe de mosselen erbij, deksel erop, en kook ze 6 tot 8 minuten op hoog vuur. Schud de pan halverwege om.",
"Eet geen mosselen die dicht zijn gebleven. Serveer met de friet en mayonaise."]),
"Pad thai met garnalen":(25,[
"Week de noedels in heet water volgens de verpakking en giet ze af.",
"Roer de sojasaus, suiker, pindakaas, het sap van de helft van de limoen en een scheut heet water tot een saus.",
"Bak de garnalen en knoflook 3 minuten in de olie op hoog vuur. Schuif ze opzij, breek het ei in de pan en roer tot het stolt.",
"Voeg de wortel in reepjes, noedels en saus toe en wok 2 minuten. Schep de taugé en lente-ui er kort door.",
"Serveer met de rest van de limoen in partjes."]),
"Goulash met aardappel":(150,[
"Snijd het vlees in blokjes en bak het in de olie rondom bruin in een braadpan.",
"Voeg de gesneden ui en knoflook toe en bak 5 minuten mee. Roer het paprikapoeder er kort door.",
"Doe de tomaat, het bouillonblokje en 150 ml water per persoon erbij. Laat met het deksel op de pan 1,5 uur zacht stoven.",
"Voeg de aardappel en paprika in blokjes toe en stoof nog 30 minuten, tot het vlees en de aardappel zacht zijn.",
"Serveer met een lepel crème fraîche."]),
"Hamburger met friet":(30,[
"Bak de friet in de oven volgens de verpakking.",
"Snijd de tomaat, ui en augurk in plakjes en scheur de sla.",
"Bak de burgers in de olie in 8 tot 10 minuten door en door gaar. Leg de laatste minuut de kaas erop.",
"Rooster de broodjes kort. Beleg ze met sla, tomaat, burger, ui, augurk en ketchup."]),
"Groene curry met kip":(30,[
"Kook de rijst volgens de verpakking.",
"Bak de currypasta 1 minuut in de olie. Voeg de kip in reepjes toe en bak 4 minuten.",
"Schenk de kokosmelk en een scheut water erbij. Voeg de boontjes toe en laat 8 minuten zacht koken.",
"Doe de paprika in reepjes erbij en kook nog 4 minuten, tot de kip gaar is. Maak af met limoensap en serveer met de rijst."]),
"Gnocchi met tomaat en mozzarella":(25,[
"Snijd de ui en knoflook fijn en bak ze 4 minuten in de olie. Voeg de gehalveerde tomaatjes toe en bak 3 minuten mee.",
"Schenk de gezeefde tomaten erbij en laat de saus 8 minuten zacht koken met zout en peper.",
"Kook de gnocchi volgens de verpakking, meestal tot ze bovendrijven. Giet af en schep door de saus.",
"Verdeel de mozzarella in stukjes erover, leg het deksel op de pan en laat 2 minuten smelten. Strooi de kruiden erover."]),
"Salade met gebakken halloumi":(20,[
"Snijd de komkommer, tomaatjes en ui klein en rasp de wortel. Meng met de rucola en olijven in een kom.",
"Klop twee derde van de olie met het citroensap en wat peper. Schep door de salade.",
"Snijd de halloumi in plakken en bak ze in de rest van de olie 2 minuten per kant goudbruin.",
"Leg de warme kaas op de salade en strooi de pompoenpitten erover. Eet meteen, dan is de kaas nog zacht."]),
"Aubergine uit de oven met mozzarella":(65,[
"Verwarm de oven voor op 200 °C. Snijd de aubergine in plakken van een centimeter, bestrijk met twee derde van de olie en rooster 25 minuten.",
"Bak de fijngesneden ui en knoflook in de rest van de olie. Voeg de gezeefde tomaten en kruiden toe en laat 10 minuten zacht koken.",
"Leg om en om aubergine, saus en mozzarella in een ovenschaal. Eindig met saus en mozzarella.",
"Bak 20 minuten, tot de kaas goudbruin is en de saus bubbelt. Laat 5 minuten rusten."]),
"Broccolisoep met roomkaas":(25,[
"Snijd de ui, aardappel en broccoli klein. Gebruik ook de steel van de broccoli.",
"Bak de ui en knoflook 3 minuten in de olie. Voeg de aardappel, 250 ml water per persoon en het bouillonblokje toe en kook 5 minuten.",
"Doe de broccoli erbij en kook nog 8 minuten, tot alles zacht is.",
"Pureer de soep met de roomkaas en breng op smaak met peper. Eet er brood bij."]),
"Hutspot met klapstuk":(150,[
"Bak het vlees rondom bruin in een klontje boter in een braadpan. Voeg een snufje zout en peper toe.",
"Zet het vlees net onder water en laat het met de deksel op de pan 2 tot 2,5 uur zachtjes stoven, tot het uit elkaar valt.",
"Schil de aardappelen, de peen en de uien en snijd ze in stukken.",
"Kook aardappelen, peen en ui samen in 20 tot 25 minuten gaar. Giet af en bewaar een kopje kookvocht.",
"Stamp alles grof met de rest van de boter en de melk. Breng op smaak met zout en peper.",
"Trek het vlees in stukken en serveer het op de hutspot, met wat stoofvocht als jus."]),
"Boerenkool met rookworst":(40,[
"Schil de aardappelen, snijd ze in stukken en kook ze met de boerenkool erbovenop in ongeveer 20 minuten gaar.",
"Verwarm de rookworst 15 minuten in heet, niet kokend water.",
"Bak de spekjes uit in een droge koekenpan tot ze krokant zijn.",
"Giet de aardappelen en kool af. Stamp ze met de boter en warme melk tot een smeuïge stamppot.",
"Roer de spekjes erdoor, breng op smaak met peper en zout en serveer met plakken rookworst."]),
"Spaghetti bolognese":(40,[
"Snipper de ui, hak de knoflook fijn en rasp of snijd de peen heel fijn.",
"Bak het gehakt rul in een hapjespan. Voeg ui, knoflook en peen toe en bak 5 minuten mee.",
"Voeg de tomatenblokjes toe, breng op smaak met zout, peper en eventueel Italiaanse kruiden en laat 20 minuten zachtjes pruttelen.",
"Kook intussen de spaghetti volgens de verpakking.",
"Schep de saus over de spaghetti en rasp de Parmigiano erover."]),
"Nasi goreng":(30,[
"Kook de rijst, het liefst een uur van tevoren of de dag ervoor, en laat hem afkoelen.",
"Snijd de kip in blokjes en snipper de ui.",
"Bak de kip goudbruin in een wok met een scheutje olie. Voeg de ui en de groente toe en roerbak 4 minuten.",
"Voeg de koude rijst toe en roerbak op hoog vuur tot alles heet is. Schenk de ketjap erover.",
"Bak de eieren als spiegelei en leg er één op elk bord."]),
"Macaroni met ham en kaas":(25,[
"Kook de macaroni volgens de verpakking.",
"Snipper de ui en snijd de paprika in blokjes.",
"Bak ui en paprika 5 minuten in een hapjespan. Voeg de hamblokjes en de tomatenpuree toe en bak 2 minuten mee.",
"Schep de afgegoten macaroni erdoor met een scheutje kookwater.",
"Strooi de geraspte kaas erover, doe de deksel op de pan en laat de kaas smelten."]),
"Erwtensoep":(150,[
"Spoel de spliterwten en zet ze op met 1,25 liter water per 4 personen. Breng aan de kook en schep het schuim eraf.",
"Laat 1 uur zachtjes koken en roer af en toe om aanbranden te voorkomen.",
"Snijd peen, prei, knolselderij, aardappel en ui klein en voeg ze met de spekjes toe.",
"Laat nog 45 tot 60 minuten trekken, tot de soep dik is. Voeg zo nodig wat water toe.",
"Verwarm de rookworst de laatste 10 minuten in de soep. Snijd hem in plakjes en breng op smaak met zout en peper.",
"Erwtensoep wordt de volgende dag nog lekkerder, dus maak gerust een grote pan."]),
"Kip kerrie met rijst":(30,[
"Kook de rijst volgens de verpakking.",
"Snijd de kip in blokjes, snipper de ui en snijd de paprika in reepjes.",
"Bak de kip bruin in een hapjespan. Voeg de ui toe en bak 3 minuten mee.",
"Strooi de kerrie erover en bak 1 minuut mee, zodat de kruiden gaan geuren.",
"Voeg de paprika en de kokosmelk toe en laat 10 minuten zachtjes koken. Breng op smaak met zout.",
"Serveer de kip kerrie met de rijst."]),
"Pannenkoeken":(35,[
"Doe de bloem in een kom met een snufje zout en maak een kuiltje in het midden.",
"Doe de eieren in het kuiltje en klop met een garde de melk er beetje bij beetje door, tot een glad beslag.",
"Laat het beslag 15 minuten rusten.",
"Smelt een klontje boter in een koekenpan, schenk een laagje beslag erin en draai de pan rond.",
"Bak de pannenkoek tot de bovenkant droog is, keer hem om en bak de andere kant kort.",
"Serveer met stroop. Ook lekker met appel of kaas erin."]),
"Chili con carne":(40,[
"Kook de rijst volgens de verpakking.",
"Snipper de ui, hak de knoflook fijn en snijd de paprika in blokjes.",
"Bak het gehakt rul. Voeg ui, knoflook en paprika toe en bak 5 minuten mee.",
"Voeg tomatenblokjes, uitgelekte kidneybonen en mais toe. Breng op smaak met chilipoeder, komijn, zout en peper.",
"Laat 15 tot 20 minuten zachtjes pruttelen en serveer met de rijst."]),
"Zalm met broccoli en krieltjes":(30,[
"Halveer de krieltjes en bak ze in 20 minuten goudbruin in een koekenpan met wat olie of in de airfryer.",
"Snijd de broccoli in roosjes en kook of stoom ze in 5 minuten beetgaar.",
"Bestrooi de zalm met zout en peper. Bak hem met het vel naar beneden 4 minuten in een klontje boter, keer om en bak nog 2 minuten.",
"Serveer zalm, broccoli en krieltjes samen, met een partje citroen als je dat hebt."]),
"Zuurkoolstamppot met spek":(35,[
"Schil de aardappelen en snijd ze in stukken. Leg ze in een pan, met de zuurkool erbovenop, en zet net onder water.",
"Kook in 20 minuten gaar.",
"Bak intussen de spekjes krokant in een droge koekenpan.",
"Giet af en stamp met de boter en warme melk.",
"Roer de spekjes erdoor en breng op smaak met peper."]),
"Andijviestamppot met gehaktbal":(45,[
"Kneed het gehakt met zout, peper en eventueel wat paneermeel en een ei. Draai er ballen van, één per persoon.",
"Bak de gehaktballen rondom bruin in een klontje boter. Voeg een scheutje water toe en laat ze 20 minuten met de deksel op de pan garen.",
"Kook de aardappelen gaar. Bak de spekjes krokant.",
"Giet de aardappelen af en stamp met de rest van de boter en warme melk.",
"Roer de rauwe andijvie en de spekjes er pas op het laatst door, zodat de andijvie fris blijft.",
"Serveer met de gehaktbal en de jus uit de pan."]),
"Aardappelen, sperziebonen en slavink":(30,[
"Schil de aardappelen en kook ze in 20 minuten gaar.",
"Haal de punten van de sperziebonen en kook ze in 8 minuten beetgaar.",
"Bak de slavinken in een klontje boter in 15 tot 20 minuten rondom bruin en gaar, op middelhoog vuur.",
"Schenk een scheutje water in de pan voor de jus en serveer alles samen."]),
"Bami goreng":(25,[
"Kook de mie volgens de verpakking, spoel af met koud water en laat uitlekken.",
"Snijd de kip in reepjes en snipper de ui.",
"Bak de kip goudbruin in een wok met een scheutje olie. Voeg ui en groente toe en roerbak 4 minuten.",
"Voeg de mie toe en roerbak op hoog vuur tot alles heet is.",
"Schenk de ketjap erover, schep goed om en serveer direct."]),
"Wraps met kip":(20,[
"Snijd de kip in reepjes, de paprika in repen en de ui in halve ringen.",
"Bak de kip goudbruin. Voeg ui en paprika toe en bak 5 minuten mee. Breng op smaak met paprikapoeder, zout en peper.",
"Verwarm de wraps een paar seconden per kant in een droge koekenpan.",
"Zet alles op tafel: wraps, kipmengsel, sla, crème fraîche en geraspte kaas. Iedereen vult en rolt zijn eigen wrap."]),
"Ovenschotel met gehakt en aardappel":(55,[
"Verwarm de oven voor op 200 °C. Schil de aardappelen, snijd ze in dunne plakjes en kook ze 8 minuten voor.",
"Bak het gehakt rul met de gesnipperde ui. Voeg de tomatenblokjes toe en breng op smaak met zout, peper en kruiden.",
"Leg in een ovenschaal een laag aardappel, dan het gehakt, dan de rest van de aardappel.",
"Strooi de geraspte kaas erover en bak de schotel 25 minuten in de oven, tot de kaas goudbruin is."]),
"Groentesoep met balletjes":(35,[
"Breng 400 ml water per persoon aan de kook en los de bouillonblokjes erin op.",
"Snipper de ui en voeg hem met de soepgroente toe. Laat 15 minuten zachtjes koken.",
"Voeg de soepballetjes toe en laat ze nog 8 minuten meetrekken.",
"Breng op smaak met peper en serveer met stokbrood."]),
"Tomatensoep met brood":(30,[
"Snipper de ui en fruit hem in een klontje boter in een soeppan.",
"Voeg de tomatenblokjes, 200 ml water per persoon en het bouillonblokje toe. Laat 15 minuten zachtjes koken.",
"Pureer de soep glad met een staafmixer.",
"Roer de crème fraîche erdoor en breng op smaak met peper, zout en eventueel een snufje suiker.",
"Serveer met stokbrood en boter."]),
"Kibbeling met friet":(30,[
"Verwarm de oven of airfryer voor volgens de verpakking van de friet.",
"Bak de friet in 20 tot 25 minuten goudbruin en krokant. Keer halverwege.",
"Bak de kibbeling de laatste 10 tot 12 minuten mee, of in een koekenpan met wat olie.",
"Serveer met sla en een saus naar keuze, zoals ravigotte of knoflooksaus."]),
"Linzencurry":(35,[
"Kook de rijst volgens de verpakking.",
"Snipper de ui en hak de knoflook fijn. Fruit ze 3 minuten in een pan met wat olie.",
"Voeg de kerrie toe en bak 1 minuut mee.",
"Voeg de gespoelde rode linzen, de tomatenblokjes, de kokosmelk en 150 ml water per persoon toe. Laat 15 minuten zachtjes koken tot de linzen zacht zijn.",
"Roer de spinazie erdoor tot die geslonken is en breng op smaak met zout.",
"Serveer met de rijst."]),
"Lasagne":(70,[
"Verwarm de oven voor op 200 °C. Snipper de ui en de knoflook.",
"Bak het gehakt rul in een hapjespan. Bak ui en knoflook kort mee, voeg de tomatenblokjes toe en laat 10 minuten pruttelen. Breng op smaak met zout, peper en Italiaanse kruiden.",
"Witte saus: smelt de boter, roer de bloem erdoor en bak 1 minuut. Giet beetje bij beetje de melk erbij en blijf roeren tot een dikke saus. Breng op smaak met zout, peper en nootmuskaat.",
"Maak laagjes in een ovenschaal: gehaktsaus, lasagnebladen, witte saus. Herhaal tot alles op is en eindig met witte saus.",
"Strooi de kaas erover en bak de lasagne 35 tot 40 minuten in de oven, tot de bladen zacht zijn en de kaas goudbruin is."]),
"Hachee met rode kool":(150,[
"Snijd het vlees in grote blokken en bestrooi met zout, peper en de bloem.",
"Bak het vlees rondom bruin in de boter in een braadpan. Haal eruit.",
"Snijd de uien in halve ringen en bak ze in dezelfde pan in 10 minuten zacht en bruin.",
"Doe het vlees terug, zet het net onder water en voeg eventueel een laurierblad, een kruidnagel en een scheutje azijn toe. Laat met de deksel op de pan 2 tot 2,5 uur zachtjes stoven.",
"Kook de laatste 25 minuten de aardappelen gaar en warm de rode kool op. Serveer de hachee met de aardappelen en de rode kool."]),
"Witlofschotel met ham en kaas":(60,[
"Verwarm de oven voor op 200 °C. Schil de aardappelen en kook ze in 20 minuten gaar. Stamp ze tot puree met een scheutje van de melk.",
"Snijd de onderkant van de witlof af en haal het bittere kegeltje eruit. Kook de stronken 8 minuten en laat ze goed uitlekken.",
"Kaassaus: smelt de boter, roer de bloem erdoor, giet de rest van de melk erbij en roer tot een gladde saus. Roer de helft van de kaas erdoor.",
"Leg de puree in een ovenschaal, leg de witlof erop en strooi de ham erover. Giet de saus eroverheen en strooi de rest van de kaas erop.",
"Bak 20 minuten in de oven tot de bovenkant goudbruin is."]),
"Gehaktballen met doperwten":(45,[
"Meng het gehakt met het ei, een snufje zout, peper en nootmuskaat. Draai er stevige ballen van.",
"Bak de ballen rondom bruin in de boter. Giet er een flinke scheut water bij en laat ze met de deksel op de pan 20 minuten zachtjes garen. Zo heb je meteen jus.",
"Schil de aardappelen en kook ze in 20 minuten gaar.",
"Warm de doperwten op in een pannetje. Serveer alles samen, met de jus over de aardappelen."]),
"Kippenpootjes met appelmoes en friet":(50,[
"Verwarm de oven voor op 200 °C. Bestrooi de kippenpootjes met zout, peper en paprikapoeder en wrijf ze in met een beetje olie.",
"Leg ze op een bakplaat en bak ze 40 tot 45 minuten, tot het vel krokant is en het vlees bij het bot niet meer roze is.",
"Bak de laatste 20 minuten de friet in de oven of de airfryer, volgens de verpakking.",
"Serveer de pootjes met de friet en een flinke schep appelmoes."]),
"Shakshuka":(30,[
"Snipper de ui, snijd de paprika in reepjes en hak de knoflook fijn.",
"Bak ui en paprika 8 minuten zacht in een beetje olie in een koekenpan. Bak de knoflook en een theelepel komijn of paprikapoeder kort mee.",
"Voeg de tomatenblokjes toe, breng op smaak met zout en peper en laat 10 minuten inkoken tot een dikke saus.",
"Maak kuiltjes in de saus en breek in elk kuiltje een ei. Zet de deksel op de pan en laat de eieren 6 tot 8 minuten garen, tot het wit gestold is.",
"Serveer uit de pan met stokbrood om te dippen."]),
"Boerenomelet":(30,[
"Kook de aardappelen in de schil in 15 minuten bijna gaar. Laat ze afkoelen en snijd ze in plakjes.",
"Bak de spekjes uit in een grote koekenpan. Bak de ui, paprika en prei in ringetjes 5 minuten mee.",
"Doe de boter en de aardappelplakjes erbij en bak alles goudbruin.",
"Klop de eieren los met zout en peper en giet ze over de groente. Laat met de deksel op de pan op laag vuur 8 tot 10 minuten stollen.",
"Snijd de omelet in punten en serveer meteen."]),
"Risotto met champignons":(35,[
"Los de bouillon op in ongeveer 300 ml heet water per persoon. Snipper de ui en snijd de champignons in plakjes.",
"Bak de champignons in de helft van de boter goudbruin. Haal ze uit de pan.",
"Fruit de ui in de rest van de boter, voeg de rijst toe en bak 1 minuut tot de korrels glazig zijn.",
"Giet steeds een scheut bouillon bij de rijst en roer tot het vocht is opgenomen. Herhaal 18 tot 20 minuten, tot de rijst romig en net gaar is.",
"Roer de champignons en de Parmezaanse kaas erdoor. Breng op smaak met zout en peper."]),
"Pasta carbonara":(20,[
"Kook de spaghetti in ruim water met zout. Bewaar voor het afgieten een kopje kookwater.",
"Bak ondertussen de spekjes knapperig in een droge koekenpan.",
"Klop de eieren los met de geraspte kaas en flink wat zwarte peper.",
"Haal de pan van het vuur. Doe de spaghetti bij de spekjes, giet het eimengsel erover en schep snel om. Voeg een scheutje kookwater toe tot het romig is. Het ei mag niet gaan stollen.",
"Serveer meteen met extra peper."]),
"Prei-ovenschotel met kaas":(50,[
"Verwarm de oven voor op 200 °C. Schil de aardappelen, kook ze gaar en stamp ze met een scheutje van de melk.",
"Snijd de prei in ringen en bak 5 minuten in de helft van de boter.",
"Kaassaus: smelt de rest van de boter, roer de bloem erdoor, giet de melk erbij en roer tot een gladde saus. Roer de helft van de kaas erdoor en breng op smaak met zout, peper en nootmuskaat.",
"Leg de puree in een ovenschaal met de prei erop. Giet de saus erover en strooi de rest van de kaas erop.",
"Bak 20 minuten in de oven tot de bovenkant goudbruin is."]),
"Kipsaté met rijst":(30,[
"Snijd de kipfilet in blokjes en meng ze met de ketjap. Laat 10 minuten staan. Rijg ze eventueel aan spiesjes.",
"Kook de rijst volgens de verpakking.",
"Bak de kip in een beetje olie in 8 tot 10 minuten rondom bruin en gaar.",
"Warm de satésaus op met een scheutje water.",
"Serveer de kip met rijst, satésaus erover en de sla ernaast."]),
"Pasta met zalm en rucola":(25,[
"Kook de fusilli volgens de verpakking.",
"Rooster de pijnboompitten 2 minuten in een droge koekenpan tot ze goudbruin zijn. Zet apart.",
"Bak de zalm 3 minuten per kant in een beetje olie. Haal uit de pan en trek in stukjes.",
"Bak de fijngehakte knoflook kort, roer de crème fraîche en het citroensap erdoor en breng op smaak met zout en peper.",
"Schep de pasta door de saus en daarna de rucola, zodat die net slinkt. Verdeel de zalm en pijnboompitten erover en serveer meteen."]),
"Kip met sperziebonen en krieltjes":(30,[
"Was de krieltjes en bak ze in de helft van de boter in een koekenpan met deksel in 20 tot 25 minuten goudbruin en gaar. Schud de pan af en toe.",
"Haal de puntjes van de sperziebonen en kook ze in 8 minuten beetgaar.",
"Bestrooi de kip met zout, peper en paprikapoeder en bak in de rest van de boter 5 tot 6 minuten per kant gaar.",
"Snijd de kip in plakken en serveer met de boontjes en de krieltjes."]),
"Gevulde paprika":(50,[
"Verwarm de oven voor op 200 °C. Kook de rijst volgens de verpakking.",
"Bak de gesnipperde ui en het gehakt rul. Roer de tomatenpuree erdoor en bak 2 minuten mee. Breng op smaak met zout, peper en paprikapoeder.",
"Meng het gehakt met de rijst.",
"Snijd de paprika's in de lengte doormidden en haal de zaadjes eruit. Vul ze met het gehaktmengsel en strooi de kaas erover.",
"Bak de paprika's 25 tot 30 minuten in de oven, tot ze zacht zijn en de kaas gesmolten is."]),
"Couscous met kip en groente":(25,[
"Snijd de kip in reepjes en de courgette, paprika en ui in blokjes. Hak de knoflook fijn.",
"Bak de kip met een beetje olie, zout, peper en een theelepel komijn of ras el hanout in 6 minuten gaar. Haal uit de pan.",
"Bak de groente 6 tot 8 minuten in dezelfde pan. Bak de knoflook kort mee.",
"Giet kokend water over de couscous (evenveel als couscous, met een snufje zout), dek af en laat 5 minuten wellen. Maak los met een vork.",
"Schep de kip en de groente door de couscous."]),
"Broccoli-aardappelgratin met garnalen":(45,[
"Verwarm de oven voor op 200 °C. Schil de aardappelen, snijd ze in dunne plakjes en kook ze 5 minuten. Kook de broccoliroosjes 3 minuten. Laat alles uitlekken.",
"Meng de crème fraîche met de melk, zout, peper en een snufje nootmuskaat.",
"Leg de aardappel, broccoli en garnalen in een ovenschaal en giet het roommengsel erover.",
"Strooi de kaas erover en bak 25 minuten in de oven tot de bovenkant goudbruin is."]),
"Bloemkool met kaassaus en gehaktbal":(45,[
"Draai van het gehakt, zout en peper een bal per persoon. Bak ze rondom bruin in de helft van de boter, giet er water bij en laat 20 minuten garen.",
"Schil de aardappelen en kook ze in 20 minuten gaar.",
"Snijd de bloemkool in roosjes en kook ze in 8 minuten beetgaar.",
"Kaassaus: smelt de rest van de boter, roer de bloem erdoor, giet de melk erbij en roer tot een gladde saus. Roer de kaas erdoor tot hij gesmolten is.",
"Serveer de bloemkool met de kaassaus erover, met de aardappelen en de gehaktbal met jus."]),
"Vissticks met puree en spinazie":(30,[
"Schil de aardappelen en kook ze in 20 minuten gaar. Stamp ze tot puree met de melk, de boter en een snufje nootmuskaat.",
"Laat de spinazie ontdooien en warm hem op in een pan. Laat het vocht verdampen en breng op smaak met zout en peper.",
"Bak de vissticks in de oven, de airfryer of de koekenpan volgens de verpakking.",
"Serveer met de puree en de spinazie, en eventueel een partje citroen."]),
"Pasta pesto met kip en courgette":(20,[
"Kook de penne volgens de verpakking.",
"Snijd de kip in reepjes en de courgette in halve plakjes.",
"Bak de kip in een beetje olie met zout en peper in 6 minuten gaar. Bak de courgette 4 minuten mee.",
"Schep de pasta en de pesto door de kip en de courgette en serveer meteen."]),
"Kapucijners met spek en ui":(30,[
"Schil de aardappelen en kook ze in 20 minuten gaar.",
"Bak de spekjes uit in een koekenpan. Snijd de ui in ringen en bak 8 minuten mee tot hij bruin en zacht is.",
"Laat de kapucijners uitlekken en warm ze op in een pannetje.",
"Serveer de kapucijners met de spek en ui erover en de aardappelen ernaast. Lekker met een augurk of wat piccalilly."]),
"Chili sin carne":(30,[
"Kook de rijst volgens de verpakking.",
"Snipper de ui, hak de knoflook fijn en snijd de paprika in blokjes. Bak alles 5 minuten in een pan met wat olie.",
"Voeg de komijn toe en bak 1 minuut mee.",
"Voeg de tomatenblokjes en de uitgelekte bonen en mais toe. Laat 15 minuten zachtjes pruttelen.",
"Breng op smaak met zout, peper en eventueel wat chilipoeder. Serveer met de rijst."]),
"Kikkererwtencurry met bloemkool":(30,[
"Kook de rijst volgens de verpakking.",
"Snijd de bloemkool in kleine roosjes. Snipper de ui en hak de knoflook fijn.",
"Fruit de ui en knoflook 3 minuten in wat olie. Voeg de kerrie toe en bak 1 minuut mee.",
"Voeg de bloemkool, de tomatenblokjes, de kokosmelk en een scheut water toe. Laat 12 minuten met de deksel op de pan koken.",
"Roer de uitgelekte kikkererwten erdoor en warm 3 minuten mee. Breng op smaak met zout en serveer met de rijst."]),
"Tofu uit de wok met broccoli":(25,[
"Kook de rijst volgens de verpakking.",
"Dep de tofu droog en snijd hem in blokjes. Snijd de broccoli in kleine roosjes en de paprika in reepjes.",
"Bak de tofu in de helft van de olie in 8 minuten rondom krokant. Haal hem uit de wok.",
"Roerbak de broccoli en paprika 5 minuten in de rest van de olie. Voeg de fijngehakte knoflook en geraspte gember toe en bak 1 minuut mee.",
"Doe de tofu en de sojasaus erbij, schep om en serveer met de rijst."]),
"Pasta met rode linzensaus":(30,[
"Snipper de ui, hak de knoflook fijn en rasp de peen grof.",
"Bak de ui en peen 5 minuten zacht in de olie. Voeg de knoflook toe en bak 1 minuut mee.",
"Spoel de rode linzen af. Voeg ze toe met de tomatenblokjes, de Italiaanse kruiden en 150 ml water per persoon. Laat 15 tot 20 minuten zachtjes koken tot de linzen uit elkaar vallen. Roer af en toe.",
"Kook intussen de fusilli volgens de verpakking.",
"Breng de saus op smaak met zout en peper, schep door de pasta en leg de taugé erop."]),
"Boerenkoolstamppot met tempeh":(35,[
"Schil de aardappelen en snijd ze in stukken. Doe ze in een pan met water en leg de boerenkool erop. Kook alles in 20 minuten gaar.",
"Snijd de tempeh in blokjes en de ui in ringen.",
"Bak de tempeh en ui in de helft van de olie in 8 minuten bruin. Bestrooi met zout en peper.",
"Giet de aardappelen en boerenkool af en bewaar een kopje kookvocht.",
"Stamp met de rest van de olie, de mosterd en een scheut kookvocht. Schep de tempeh en ui erop."]),
"Couscous met geroosterde groente":(35,[
"Verwarm de oven voor op 200 graden.",
"Snijd de courgette en paprika in stukken en de rode ui in parten. Meng op een bakplaat met de uitgelekte kikkererwten, de olie, de komijn, zout en peper.",
"Rooster alles 25 minuten in de oven en schep halverwege om.",
"Bereid de couscous volgens de verpakking en roer los met een vork.",
"Schep de groente door de couscous en besprenkel met citroensap."]),
"Erwtensoep zonder vlees":(75,[
"Spoel de spliterwten af. Breng ze met 500 ml water per persoon en het bouillonblokje aan de kook. Schep het schuim eraf.",
"Snijd de knolselderij en peen in blokjes, de prei in ringen en snipper de ui.",
"Laat de erwten 30 minuten zachtjes koken en roer af en toe.",
"Voeg alle groente toe en kook nog 30 minuten, tot de soep dik is en de erwten uit elkaar vallen.",
"Breng op smaak met zout en peper. Te dik? Doe er een scheut water bij."]),
"Wraps met zwarte bonen en hummus":(35,[
"Verwarm de oven voor op 200 °C. Schil de zoete aardappel, snijd in blokjes, hussel om met de helft van de olie, zout en peper en rooster 25 minuten.",
"Hummus: pureer de uitgelekte kikkererwten met de knoflook, het citroensap, de rest van de olie, zout en 2 tot 3 eetlepels water tot een smeuïge massa.",
"Verwarm de uitgelekte zwarte bonen 5 minuten in een pan met de tacokruiden en een scheutje water. Snijd de tomaten in blokjes.",
"Verwarm de wraps kort in een droge koekenpan. Besmeer ze met hummus en verdeel de bonen, zoete aardappel, spinazie en tomaat erover. Rol op en serveer."]),
"Biefstuk uit de grillpan":(15,[
"Haal de biefstuk een half uur van tevoren uit de koelkast en dep hem droog.",
"Smelt de boter met de geperste knoflook en bestrijk het vlees ermee.",
"Maak een grillpan goed heet. Bak de biefstuk 2 tot 3 minuten per kant voor rosé.",
"Laat het vlees 5 minuten rusten onder folie. Bestrooi met zout en peper."]),
"Karbonade uit de pan":(25,[
"Dep de karbonade droog en bestrooi met peper en zout.",
"Verhit de boter en bak de karbonade in 3 minuten per kant bruin.",
"Zet het vuur laag en bak het vlees in 10 tot 12 minuten gaar. Keer halverwege.",
"Roer de mosterd met een scheutje water door het bakvet en schep de jus over het vlees."]),
"Krokante speklappen uit de oven":(45,[
"Verwarm de oven voor op 200 graden. Dep de speklappen goed droog.",
"Wrijf ze in met zout, peper en paprikapoeder en leg ze op een rooster boven een bakplaat.",
"Bak ze in 35 tot 40 minuten krokant. Keer ze halverwege.",
"Laat de speklappen kort uitlekken op keukenpapier."]),
"Kippendijen uit de oven":(35,[
"Verwarm de oven voor op 200 graden.",
"Meng de olie met het paprikapoeder, de geperste knoflook, peper en zout. Wrijf de kip ermee in.",
"Leg de kip in een ovenschaal en bak in 25 tot 30 minuten gaar. Het vlees mag vanbinnen niet meer roze zijn.",
"Schep het bakvocht uit de schaal over de kip."]),
"Drumsticks uit de oven":(50,[
"Verwarm de oven voor op 200 graden. Dep de drumsticks droog.",
"Meng de olie met het paprikapoeder, de geperste knoflook, peper en zout en wrijf de drumsticks ermee in.",
"Leg ze op een bakplaat en bak ze in 40 tot 45 minuten bruin en gaar. Keer ze halverwege.",
"Prik in het dikste deel: het vocht moet helder zijn."]),
"Varkenshaas met mosterdboter":(30,[
"Dep de varkenshaas droog en bestrooi met peper en zout.",
"Verhit de boter in een pan en bak het vlees in 5 minuten rondom bruin.",
"Zet het vuur laag, doe de deksel schuin op de pan en bak het vlees in 10 tot 12 minuten gaar. Keer af en toe.",
"Laat het vlees 5 minuten rusten en snijd het in plakken. Roer de mosterd met een scheutje water door de boter en schep dat erover."]),
"Hamburgers zonder broodje":(15,[
"Verhit de boter in een pan.",
"Bak de hamburgers in 4 tot 5 minuten per kant bruin en door en door gaar. Druk ze niet plat, dan blijven ze sappig.",
"Bestrooi met peper en serveer met de mosterd."]),
"Braadworst uit de pan":(25,[
"Verhit de boter in een pan en bak de braadworst rondom bruin.",
"Voeg een scheutje water toe, doe de deksel op de pan en laat 15 minuten zachtjes garen. Keer af en toe.",
"Haal de deksel eraf en laat het vocht verdampen, tot de worst weer mooi bruin is.",
"Serveer met de mosterd."]),
"Gehaktballetjes met mosterd":(25,[
"Kneed het gehakt met het losgeklopte ei, de helft van de mosterd, peper en zout. Draai er kleine balletjes van.",
"Verhit de boter en bak de balletjes in 5 minuten rondom bruin.",
"Zet het vuur lager en bak ze in 8 tot 10 minuten door en door gaar. Schud de pan af en toe.",
"Serveer met de rest van de mosterd."]),
# dishes from other kitchens (2026-12-24)
"Gado-gado":(35,[
"Kook de krieltjes in 15 minuten gaar. Kook de eieren 8 minuten en laat ze schrikken onder koud water.",
"Snijd de spitskool en wortel in reepjes. Kook de sperziebonen 8 minuten en doe de laatste 2 minuten de spitskool en wortel erbij.",
"Overgiet de taugé in een vergiet met kokend water. Laat alle groente goed uitlekken.",
"Warm de satésaus op met een scheutje water. Verdeel groente, krieltjes en gehalveerde eieren over de borden en schenk de saus erover."]),
"Soto ajam":(45,[
"Snijd ui, knoflook en gember fijn en bak ze 3 minuten in de olie. Roer de kerrie er kort door.",
"Voeg per persoon 400 ml water en het bouillonblokje toe. Leg de kipfilet erin en laat 20 minuten zacht koken.",
"Kook de eieren 8 minuten. Week de noedels volgens de verpakking.",
"Haal de kip eruit en trek hem met twee vorken uit elkaar. Kook de prei in ringen en de wortel in reepjes 5 minuten mee in de soep.",
"Verdeel noedels, taugé, kip en een half ei over diepe kommen. Schenk de kokendhete soep erover en knijp er limoen boven uit."]),
"Rendang met rijst":(180,[
"Snijd het vlees in blokjes en bak het bruin in de olie. Voeg de gesneden ui en knoflook toe en bak 3 minuten mee.",
"Roer de boemboe erdoor en bak 1 minuut. Voeg de kokosmelk en 100 ml water per persoon toe.",
"Laat 2,5 uur zacht stoven met het deksel schuin op de pan. Roer af en toe en voeg water toe als het droog kookt.",
"Haal het deksel eraf als het vlees zacht is en laat de saus indikken tot hij aan het vlees plakt.",
"Kook de rijst volgens de verpakking en de sperziebonen in 8 tot 10 minuten gaar. Eet ze erbij."]),
"Roti met kip en sperziebonen":(60,[
"Snijd de kip in stukken. Bak de helft van de ui met de knoflook in de helft van de olie, voeg de kip en de kerrie toe en bak 5 minuten.",
"Voeg de aardappel in stukken, het bouillonblokje en 150 ml water per persoon toe. Laat 25 minuten stoven met het deksel op de pan.",
"Kook de eieren 8 minuten, pel ze en leg ze de laatste 10 minuten bij de kip.",
"Bak de rest van de ui in de rest van de olie. Voeg de boontjes, de tomaat en een scheut water toe en stoof 12 minuten.",
"Verwarm de rotivellen volgens de verpakking. Scheur er stukken af en schep daar alles mee op."]),
"Kapsalon":(35,[
"Bak de friet in de oven volgens de verpakking.",
"Roer de yoghurt, mayonaise en geperste knoflook tot een saus.",
"Bak de shoarma in de olie in 6 tot 8 minuten gaar.",
"Leg de friet in een ovenschaal, schep de shoarma erop en strooi de kaas erover. Zet 4 minuten onder de hete grill, tot de kaas gesmolten is.",
"Verdeel de gesneden sla, tomaat en komkommer erover. Maak af met knoflooksaus en sambal."]),
"Kofte met bulgur en yoghurt":(35,[
"Fruit de helft van de fijngesneden ui met de paprika in blokjes in een derde van de olie. Roer de tomatenpuree en bulgur erdoor.",
"Voeg 150 ml water per persoon en wat zout toe. Laat 12 minuten zacht koken met het deksel op de pan en dan 5 minuten rusten.",
"Kneed het gehakt met de rest van de ui, de knoflook, komijn, paprikapoeder, zout en peper. Vorm er platte, langwerpige balletjes van.",
"Bak ze in een derde van de olie in 10 minuten rondom bruin en gaar.",
"Snijd de tomaat, komkommer en rode ui klein en meng met de kruiden, het citroensap en de rest van de olie. Serveer met de yoghurt."]),
"Cevapcici met ajvar en brood":(50,[
"Verwarm de oven voor op 220 °C. Halveer de paprika en aubergine en rooster ze 30 minuten met het vel naar boven, tot het vel zwarte plekken heeft.",
"Kneed het gehakt met de helft van de knoflook, het paprikapoeder, zout en peper. Rol er vingerdikke worstjes van en leg ze tot het bakken in de koelkast.",
"Trek het vel van de paprika en schep de aubergine uit de schil. Prak of pureer met de rest van de knoflook, de azijn en twee derde van de olie: dat is je ajvar.",
"Bak de rolletjes in de rest van de olie in 10 minuten rondom bruin en gaar.",
"Warm het brood op. Serveer met de ajvar, tomaat en gesnipperde rode ui."]),
"Sarma met aardappelpuree":(100,[
"Haal 2 of 3 grote bladeren per persoon van de spitskool, kook ze 4 minuten en laat ze uitlekken. Snijd de rest van de kool in reepjes.",
"Fruit de gesneden ui en knoflook 4 minuten in de olie. Meng de helft met het gehakt, de ongekookte rijst, het paprikapoeder, zout en peper.",
"Leg op elk blad een schep vulling, vouw de zijkanten naar binnen en rol op.",
"Doe de koolreepjes, tomaat, het bouillonblokje en 100 ml water per persoon bij de rest van de ui. Leg de rolletjes erop en laat met het deksel op de pan 1 uur zacht stoven.",
"Kook de aardappelen in 20 minuten gaar en stamp ze met de melk en boter. Serveer met crème fraîche."]),
"Borsjt met roggebrood":(50,[
"Snijd de ui fijn en rasp de wortel. Bak ze 5 minuten in de olie. Roer de tomatenpuree en knoflook erdoor en bak 1 minuut mee.",
"Voeg de aardappel in blokjes, het bouillonblokje en 350 ml water per persoon toe. Kook 10 minuten.",
"Doe de spitskool in reepjes erbij en kook nog 10 minuten.",
"Rasp de bieten of snijd ze in reepjes. Voeg ze met de bonen en azijn toe en warm 5 minuten zacht door, dan blijft de soep mooi rood.",
"Schep er een lepel crème fraîche op en eet er roggebrood bij."]),
"Biefstuk stroganoff met rijst":(30,[
"Kook de rijst volgens de verpakking.",
"Snijd de biefstuk in reepjes. Bak ze in de helft van de boter 2 minuten op hoog vuur en haal ze uit de pan.",
"Bak de ui in ringen en de champignons in plakjes 8 minuten in de rest van de boter.",
"Roer het paprikapoeder en de tomatenpuree erdoor. Voeg het bouillonblokje en 75 ml water per persoon toe en laat 4 minuten koken.",
"Zet het vuur laag, roer de crème fraîche en mosterd erdoor en warm het vlees 1 minuut mee. Serveer met rijst en augurk."]),
"Mac and cheese met broccoli":(40,[
"Verwarm de oven voor op 200 °C. Kook de macaroni 2 minuten korter dan op de verpakking staat. Kook de broccoliroosjes de laatste 3 minuten mee.",
"Smelt de boter in een pan, roer de bloem erdoor en bak 1 minuut. Voeg beetje bij beetje de melk toe en blijf roeren tot de saus dik is.",
"Haal de pan van het vuur. Roer driekwart van de kaas, de mosterd en wat peper erdoor.",
"Meng de macaroni en broccoli met de saus in een ovenschaal. Strooi het paneermeel en de rest van de kaas erover en bak 15 minuten goudbruin."]),
"Cottage pie":(70,[
"Verwarm de oven voor op 200 °C. Kook de aardappelen in 20 minuten gaar en stamp ze met de melk en de boter.",
"Bak het gehakt rul in de olie. Voeg de ui, wortel en selderij in kleine blokjes toe en bak 8 minuten.",
"Roer de tomatenpuree en bloem erdoor. Voeg het bouillonblokje en 100 ml water per persoon toe en laat 10 minuten zacht koken. Roer de erwtjes en worteltjes erdoor.",
"Schep het gehakt in een ovenschaal en verdeel de puree erover. Trek er met een vork ribbels in, die worden knapperig. Bak 25 minuten."]),
"Tajine met kip, citroen en olijven":(60,[
"Snijd de ui in ringen en bak ze met de knoflook 4 minuten in de olie. Voeg de kip in grote stukken en de ras el hanout toe en bak 4 minuten.",
"Voeg de wortel in dikke repen, het bouillonblokje en 150 ml water per persoon toe. Laat 20 minuten zacht stoven met het deksel op de pan.",
"Doe de courgette in stukken, de olijven, een paar schijven citroen en de uitgelekte kikkererwten erbij en stoof nog 12 minuten, tot de kip gaar is.",
"Wel de couscous volgens de verpakking. Serveer met de kruiden en de rest van het citroensap over de stoof."]),
"Harira met brood":(50,[
"Snijd ui, wortel, selderij en gember klein en bak ze 6 minuten in de olie. Roer de ras el hanout en tomatenpuree erdoor.",
"Voeg de tomaat, het bouillonblokje en 350 ml water per persoon toe en kook 20 minuten.",
"Laat de linzen en kikkererwten uitlekken, doe ze erbij en warm 8 minuten door.",
"Roer de fijngesneden kruiden en het citroensap erdoor en eet er brood bij."]),
}

# Lidl picks: not used now (no "lidl" in KEYS), kept for when there is a good price source. The numbers in the old links are Lidl's own product numbers.
LIDL={'aardappelen': {'lr': ('Aardappel vastkokend', 1.09, 1000), 'lb': ('Bio aardappel kruim', 2.95, 2000)}, 'krieltjes': {'lr': ('Mini-krieltjes', 0.99, 500)}, 'winterpeen': {'lr': ('Wortels', 1.29, 1000), 'lb': ('Biologische wortelen', 1.69, 1000)}, 'uien': {'lr': ('Uien geel 1kg', 0.89, 1000), 'lb': ('Biologische uien', 0.79, 500)}, 'runderlappen': {'lr': ('Sukadelappen', 11.07, 700)}, 'boter': {'lr': ('Roomboter gezouten', 2.15, 250), 'lb': ('Biologische roomboter', 3.19, 250)}, 'boerenkool': {'lr': ('Boerenkool', 1.99, 500)}, 'rookworst': {'lr': ('Gelderse rookworst', 1.33, 275)}, 'melk': {'lr': ('Verse halfvolle melk', 1.57, 2000), 'lb': ('Verse biologische halfvolle melk', 1.35, 1000)}, 'spekjes': {'lr': ('Magere spekblokjes', 2.89, 250), 'lb': ('Bio ontbijtspek', 2.49, 125, 'ontbijtspek, gewicht geschat')}, 'spaghetti': {'lr': ('Spaghetti HWG', 0.74, 1000), 'lb': ('Bio spaghetti', 0.97, 500)}, 'rundergehakt': {'lr': ('Rundergehakt 15%', 5.89, 500), 'lb': ('Biologisch rundergehakt', 3.95, 300)}, 'tomatenblokjes': {'lr': ('Tomatenblokjes', 0.65, 400, 'gewicht geschat'), 'lb': ('Bio tomatenblokjes', 0.58, 400)}, 'knoflook': {'lr': ('Knoflook', 1.49, 200), 'lb': ('Biologische knoflook', 1.39, 150)}, 'parmigiano': {'lr': ('Grana Padano', 3.39, 200, 'Grana Padano'), 'lb': ('Bio Parmigiano Regg.', 2.99, 125)}, 'rijst': {'lr': ('Rijst wit 1kg', 0.45, 1000), 'lb': ('Bio rijst XXL', 2.49, 1000, 'gewicht geschat')}, 'kipfilet': {'lr': ('Kipfilet', 8.99, 1000)}, 'eieren': {'lr': ('Scharreleieren 6 st', 1.59, 360), 'lb': ('Bio eieren 15stk XXL', 4.29, 900)}, 'wokgroente': {'lr': ('Nasi/bami groenten', 1.65, 450)}, 'ketjap': {'lr': ('Aziatische ketjap ma', 1.47, 500, 'gewicht geschat')}, 'macaroni': {'lr': ('Macaroni', 0.45, 500)}, 'hamblokjes': {'lr': ('Hamblokjes', 2.22, 300), 'lb': ('Bio achterham', 2.49, 100, 'plakken, gewicht geschat')}, 'geraspte kaas': {'lr': ('Geraspte kaas', 2.49, 200), 'lb': ('Bio geraspte kaas', 1.99, 150)}, 'tomatenpuree': {'lr': ('Tomatenpuree gecon.', 0.55, 140, 'gewicht geschat')}, 'paprika': {'lr': ('Paprika rood', 0.99, 170), 'lb': ('Bio paprika rood', 1.25, 170)}, 'spliterwten': {'lr': ('Groene spliterwten', 2.19, 900)}, 'prei': {'lr': ('Prei', 0.55, 250), 'lb': ('Bio prei', 0.89, 250)}, 'knolselderij': {'lr': ('Knolselderij', 1.29, 700), 'lb': ('Bio knolselderij', 1.59, 700)}, 'kokosmelk': {'lr': ('Kokosmelk', 2.19, 400), 'lb': ('Bio kokosmelk', 2.29, 425)}, 'kerrie': {'lr': ('Kerriekruiden', 0.53, 45)}, 'bloem': {'lr': ('Tarwebloem', 0.8, 1000, 'gewicht geschat'), 'lb': ('Biologische meel', 1.39, 1000)}, 'stroop': {'lr': ('Schenkstroop', 1.58, 500)}, 'kidneybonen': {'lr': ('Kidneybonen', 0.62, 390), 'lb': ('Bio kidneybonen', 0.94, 400, 'gewicht geschat')}, 'mais': {'lr': ('Mais extra zoet', 1.05, 299), 'lb': ('Bio maïs', 1.39, 340, 'gewicht geschat')}, 'zalmfilet': {'lr': ('Zalmfilet met huid', 5.79, 250), 'lb': ('Bio zalmflt met huid', 6.79, 250, 'gewicht geschat')}, 'broccoli': {'lr': ('Broccoliroosjes', 2.05, 400)}, 'zuurkool': {'lr': ('Naturel zuurkool', 0.51, 520), 'lb': ('Bio naturel zuurkool', 0.94, 520)}, 'andijvie': {'lr': ('Andijvie', 1.65, 400)}, 'hoh gehakt': {'lr': ('Gehakt half-om-half', 4.59, 500)}, 'sperziebonen': {'lr': ('Sperziebonen', 1.89, 500), 'lb': ('Bio sperziebonen', 1.99, 350)}, 'slavink': {'lr': ('Slavinken', 3.79, 400)}, 'mie': {'lr': ('Mienestjes', 1.17, 500)}, 'bamigroente': {'lr': ('Nasi/bami groenten', 1.65, 450)}, 'soepgroente': {'lr': ('Soepgroenten', 1.12, 250)}, 'soepballetjes': {'lr': ('Soepballetjes', 3.35, 250, 'gewicht geschat')}, 'bouillon': {'lr': ('Groentebouillonblokjes', 0.59, 120)}, 'stokbrood': {'lr': ('Frans stokbrood', 0.99, 400)}, 'creme fraiche': {'lr': ('Crème fraîche 30%', 0.94, 200)}, 'kibbeling': {'lr': ('Kibbeling MSC', 2.69, 300)}, 'friet': {'lr': ('Ovenfriet', 1.47, 1000)}, 'ijsbergsla': {'lr': ('IJsbergsla', 0.99, 346)}, 'rode linzen': {'lr': ('Rode linzen', 1.49, 500, 'gewicht geschat')}, 'spinazie': {'lr': ('Diepvriesspinazie', 1.09, 800), 'lb': ('Iglo bio spinazie', 1.99, 450)}, 'wraps': {'lr': ('Wraps naturel', 0.91, 320)}}
for _iid,_nm,_k,_picks in ING:
    _picks.update(LIDL.get(_iid,{}))

# Aldi picks (prices read from aldi.nl by aldi_prices.py). Same format as LIDL:
# ingredient id -> {"ar": regular, "ab": organic}, each (exact name, price, pack grams[, note])
ALDI={'aardappelen': {'ar': ('Kruimige aardappelen', 1.09, 1000), 'ab': ('Biologische vastkokende aardappelen', 2.95, 2000, 'vastkokend')}, 'krieltjes': {'ar': ('Mini krieltjes', 1.29, 700)}, 'winterpeen': {'ar': ('Wortels', 1.29, 1000)}, 'uien': {'ar': ('Gele uien', 0.89, 1000), 'ab': ('Biologische uien', 0.79, 500)}, 'runderlappen': {'ar': ('Sukadelappen', 7.19, 500, 'aanbieding')}, 'boter': {'ar': ('Roomboter', 0.99, 250), 'ab': ('Biologische roomboter', 2.59, 250)}, 'boerenkool': {'ar': ('Boerenkool fijn', 1.99, 500)}, 'rookworst': {'ar': ('Gelderse rookworst', 1.33, 275)}, 'melk': {'ar': ('Verse halfvolle melk', 1.55, 2000), 'ab': ('Biologisch houdbare halfvolle melk', 1.26, 1000, 'houdbaar')}, 'spekjes': {'ar': ('Spekreepjes', 2.13, 200)}, 'spaghetti': {'ar': ('Spaghetti', 0.39, 500)}, 'rundergehakt': {'ar': ('Rundergehakt', 10.45, 1000), 'ab': ('Biologisch rundergehakt', 5.69, 400)}, 'tomatenblokjes': {'ar': ('Tomatenblokjes', 0.39, 400)}, 'knoflook': {'ar': ('Knoflook', 0.99, 100, '2 bollen, gewicht geschat')}, 'parmigiano': {'ar': ('Parmigiano Reggiano', 2.89, 125)}, 'rijst': {'ar': ('Witte snelkook rijst', 0.59, 1000)}, 'kipfilet': {'ar': ('Scharrelkipfilet', 9.19, 800)}, 'eieren': {'ar': ('Scharreleieren', 3.29, 720, '12 stuks, gewicht geschat'), 'ab': ('Biologisch eieren', 2.31, 360, '6 stuks, gewicht geschat')}, 'wokgroente': {'ar': ('Nasi-bamigroenten', 1.79, 450)}, 'ketjap': {'ar': ('Ketjap manis', 1.48, 500)}, 'macaroni': {'ar': ('Macaroni', 0.65, 1000)}, 'hamblokjes': {'ar': ('Hamblokjes', 2.29, 300)}, 'geraspte kaas': {'ar': ('Goudse kaas mild 48+ geraspt', 1.99, 200)}, 'tomatenpuree': {'ar': ('4-pack tomatenpuree', 1.19, 280)}, 'paprika': {'ar': ('Rode paprika', 0.99, 170, 'gewicht geschat'), 'ab': ("Biologische paprika's", 2.49, 340, '2 stuks, gewicht geschat')}, 'spliterwten': {'ab': ('Biologische spliterwten', 1.99, 500)}, 'prei': {'ar': ('Prei', 0.55, 250, 'gewicht geschat')}, 'knolselderij': {'ar': ('Knolselderij', 1.49, 700, 'gewicht geschat')}, 'kokosmelk': {'ar': ('Kokosmelk', 1.29, 200)}, 'kerrie': {'ar': ('Kerrie', 0.59, 50)}, 'bloem': {'ar': ('Fijngemalen patentbloem', 0.8, 1000)}, 'stroop': {'ar': ('Schenkstroop', 1.58, 500)}, 'kidneybonen': {'ar': ('Rode kidneybonen', 0.66, 410)}, 'mais': {'ar': ('3-pack maïskorrels', 2.05, 450)}, 'zalmfilet': {'ar': ('Wilde zalmfilets', 5.29, 500, 'wilde zalm')}, 'broccoli': {'ar': ('Broccoli', 1.15, 500), 'ab': ('Biologische broccoli', 4.25, 750)}, 'zuurkool': {'ar': ('Zuurkool naturel', 0.51, 520)}, 'andijvie': {'ar': ('Gesneden andijvie', 1.79, 400)}, 'hoh gehakt': {'ar': ('Half om half gehakt ongekruid', 2.49, 300)}, 'sperziebonen': {'ar': ('Sperziebonen', 1.99, 500)}, 'slavink': {'ar': ('Slavinken', 3.65, 400)}, 'mie': {'ar': ('Mie nestjes', 1.18, 500)}, 'bamigroente': {'ar': ('Nasi-bamigroenten', 1.79, 450)}, 'soepgroente': {'ar': ('Soepgroenten basis', 1.15, 400)}, 'soepballetjes': {'ar': ('Soepballetjes', 3.39, 250)}, 'bouillon': {'ar': ('Bouillonblokjes groente', 0.54, 120)}, 'stokbrood': {'ar': ('Stokbrood', 0.99, 300, 'gewicht geschat')}, 'creme fraiche': {'ar': ('Crème fraîche', 0.95, 200)}, 'kibbeling': {'ar': ('Voorgebakken kibbeling', 4.27, 500)}, 'friet': {'ar': ('Oven en airfryer friet', 1.59, 1000)}, 'ijsbergsla': {'ar': ('IJsbergsla', 1.19, 200)}, 'rode linzen': {'ar': ('Linzen', 0.99, 400, 'soort niet vermeld')}, 'spinazie': {'ar': ('Spinazie', 1.19, 800), 'ab': ('Biologische gesneden bladspinazie', 2.29, 750)}, 'wraps': {'ar': ('Tortilla wraps naturel', 0.95, 370, '6 stuks')}, 'lasagne': {'ar': ('Lasagnebladen', 1.65, 500)}, 'rode kool': {'ar': ('Rode kool met appel', 0.39, 720)}, 'witlof': {'ar': ('Witlof', 1.19, 500)}, 'doperwten': {'ar': ('Doperwten', 0.37, 370, 'pot')}, 'drumsticks': {'ar': ('Scharrelkipdrumsticks', 6.69, 1000)}, 'appelmoes': {'ar': ('Appelmoes', 0.39, 710)}, 'risottorijst': {'ar': ('Risotto', 1.94, 500, 'Arborio')}, 'champignons': {'ar': ('Grove champignons', 1.55, 400)}, 'satesaus': {'ar': ('Satésaus kant & klaar', 1.19, 500)}, 'penne': {'ar': ('Penne', 0.69, 500)}, 'couscous': {'ar': ('Couscous', 2.95, 1000)}, 'courgette': {'ar': ('Courgette', 0.72, 300, 'gewicht geschat'), 'ab': ('Biologische courgette', 1.19, 300, 'gewicht geschat')}, 'bloemkool': {'ar': ('Bloemkool', 1.85, 600, 'gewicht geschat')}, 'vissticks': {'ar': ('Krokante vissticks', 1.69, 450, '15 stuks, gewicht geschat')}, 'pesto': {'ar': ('Pesto alla genovese', 1.19, 190)}, 'kapucijners': {'ar': ('Jonge kapucijners', 1.55, 720, 'pot')}, 'tomaten': {'ar': ('Ronde tomaten', 1.69, 500), 'ab': ('Biologische trostomaten', 2.49, 500)}, 'cherrytomaten': {'ar': ('Cherrytomaten', 0.95, 250)}, 'komkommer': {'ar': ('Komkommer', 0.79, 400, '1 stuk, ca. 400 g'), 'ab': ('Biologische komkommer', 1.49, 400, '1 stuk, ca. 400 g')}, 'rucola': {'ar': ('Rucola', 0.98, 85)}, 'verse spinazie': {'ar': ('Babyspinazie', 0.99, 100)}, 'rode ui': {'ar': ('Rode uien', 0.89, 750)}, 'aubergine': {'ar': ('Aubergine', 0.79, 350, '1 stuk, gewicht geschat')}, 'pompoen': {'ar': ('Flespompoen', 1.99, 1000, '1 stuk, gewicht geschat')}, 'zoete aardappel': {'ar': ('Zoete aardappelen', 2.29, 750)}, 'bleekselderij': {'ar': ('Bleekselderij', 1.29, 400, '1 stuk, gewicht geschat')}, 'spruitjes': {'ar': ('Spruiten', 1.99, 350)}, 'rode bieten': {'ab': ('Biologische rode bieten', 1.25, 500)}, 'tauge': {'ar': ('Taugé', 0.99, 125)}, 'spitskool': {'ar': ('Spitskool', 1.69, 800, '1 stuk, gewicht geschat')}, 'avocado': {'ar': ("Avocado's", 2.79, 700)}, 'lente-ui': {'ar': ('Bosui', 0.89, 120)}, 'rode peper': {'ar': ('2-pack pepers', 0.89, 30, '2 stuks, gewicht geschat')}, 'citroen': {'ar': ('Citroenen', 1.49, 500)}, 'limoen': {'ar': ('Limoenen', 0.99, 250)}, 'verse kruiden': {'ar': ('Verse kruiden', 0.79, 30, '20-40 g, soort wisselt')}, 'appels': {'ar': ('Hollandse Jonagold appels', 1.89, 1500)}, 'diepvries groente': {'ar': ('Doperwten en wortelen', 0.58, 720, 'pot')}, 'fusilli': {'ar': ('Fusilli', 1.09, 500)}, 'tagliatelle': {'ar': ('Tagliatelle of gnocchi', 1.79, 600, 'tagliatelle of gnocchi')}, 'volkoren pasta': {'ar': ('Penne volkoren', 0.79, 500)}, 'zilvervliesrijst': {'ar': ('Zilvervliesrijst', 0.94, 1000)}, 'basmatirijst': {'ar': ('Basmatirijst', 1.59, 1000)}, 'havermout': {'ar': ('Fijne volkoren havermout', 0.75, 500)}, 'gnocchi': {'ar': ('Tagliatelle of gnocchi', 1.79, 600, 'tagliatelle of gnocchi')}, 'tortellini': {'ar': ('Verse gevulde tortelloni', 2.6, 400)}, 'bladerdeeg': {'ar': ('Margarinebladerdeeg', 1.17, 450)}, 'paneermeel': {'ar': ('Paneermeel', 0.74, 400)}, 'maizena': {'ar': ('Maïszetmeel', 1.39, 400)}, 'suiker': {'ar': ('Kristalsuiker', 0.59, 1000)}, 'pita': {'ar': ('Pitabroodjes', 0.75, 500, '10 stuks')}, 'naan': {'ar': ('Naanbrood', 1.76, 260, '2 stuks')}, 'hamburgerbroodjes': {'ar': ('Hamburgerbroodjes', 1.39, 300, '4-6 stuks, gewicht geschat')}, 'tortillachips': {'ar': ('Tortillachips', 1.09, 300)}, 'kookroom': {'ar': ('Kookroom', 0.98, 250)}, 'slagroom': {'ar': ('Verse slagroom', 1.34, 250)}, 'griekse yoghurt': {'ar': ('Griekse stijl yoghurt 10% vet', 1.55, 1000)}, 'kwark': {'ar': ('Magere kwark', 0.99, 500)}, 'roomkaas': {'ar': ('Roomkaas', 1.79, 300)}, 'mozzarella': {'ar': ('Mozzarella', 0.89, 125)}, 'feta': {'ar': ('Feta', 1.65, 200)}, 'goudse kaas': {'ar': ('Gouda jong belegen 48+ stuk', 4.29, 450)}, 'yoghurt': {'ar': ('Halfvolle yoghurt', 0.95, 1000), 'ab': ('Biologische magere yoghurt', 1.39, 1000, 'mager')}, 'kippendijen': {'ar': ('Scharrelkipdijfilet', 4.99, 400)}, 'kipshoarma': {'ar': ('Kipshoarma of -gyros', 5.29, 400)}, 'kipgehakt': {'ar': ('Kipgehakt', 4.99, 400)}, 'speklappen': {'ar': ('Speklappen', 4.31, 400)}, 'varkenshaas': {'ar': ('Varkenshaas', 6.0, 500, 'ca. 500 g')}, 'karbonade': {'ar': ('Schouderkarbonade', 5.57, 700)}, 'braadworst': {'ar': ('Braadworsten', 3.59, 500)}, 'hamplakjes': {'ar': ('Achterham', 2.19, 200)}, 'chorizo': {'ar': ('Chorizo', 1.58, 100)}, 'hamburgers': {'ar': ('Rundvleeshamburgers', 9.99, 900, '12 stuks')}, 'biefstuk': {'ar': ('Kogelbiefstuk', 5.99, 250)}, 'kabeljauw': {'ar': ('Kabeljauwfilet', 9.99, 540)}, 'witvis': {'ar': ('Alaska koolvisfilets', 2.79, 400)}, 'tonijn blik': {'ar': ('Tonijnfilets in eigen vocht', 1.79, 140, 'uitlekgewicht geschat')}, 'garnalen': {'ar': ('Roerbakgarnalen naturel', 6.39, 400)}, 'gerookte zalm': {'ar': ('Gerookte Noorse zalm', 5.95, 200)}, 'bacon': {'ar': ('Ontbijtspek', 1.57, 150)}, 'tofu': {'ab': ('Biologische tofu', 1.86, 500)}, 'tempeh': {'ar': ('Tempeh blokjes', 1.85, 180)}, 'kikkererwten': {'ar': ('Kikkererwten', 0.99, 400)}, 'zwarte bonen': {'ar': ('Zwarte bonen', 0.99, 400)}, 'witte bonen': {'ar': ('Bruine bonen', 0.64, 340, 'bruine bonen')}, 'bonen in tomatensaus': {'ar': ('Witte bonen in tomatensaus', 0.59, 370)}, 'vegagehakt': {'ar': ('Plantaardig rulgehakt', 1.3, 175)}, 'groene linzen': {'ar': ('Linzen', 0.99, 400, 'soort niet vermeld')}, 'olijfolie': {'ar': ('Olijfolie', 4.99, 500), 'ab': ('Biologische olijfolie extra virgin', 5.99, 500)}, 'zonnebloemolie': {'ar': ('Zonnebloemolie', 1.29, 1000)}, 'sojasaus': {'ar': ('Sojasaus', 1.87, 250)}, 'sambal': {'ar': ('Sambal', 1.95, 550)}, 'mosterd': {'ar': ('Mosterd', 0.71, 250)}, 'mayonaise': {'ar': ('Mayonaise', 0.99, 650)}, 'ketchup': {'ar': ('Tomatenketchup', 0.99, 500)}, 'honing': {'ar': ('Vloeibare bloemenhoning', 2.13, 500), 'ab': ('Biologisch honing knijpfles', 2.42, 340)}, 'passata': {'ar': ('Gezeefde tomaten', 0.58, 500)}, 'pastasaus': {'ar': ('Pastasaus', 1.32, 420)}, 'pindakaas': {'ar': ('Pindakaas extra smeuïg', 1.79, 600)}, 'pijnboompitten': {'ar': ('Pijnboompitten', 1.99, 50)}, 'cashewnoten': {'ar': ('Cashewnoten ongezouten', 3.19, 170)}, 'walnoten': {'ar': ('Walnoten ongebrand', 2.55, 200)}, 'kippenbouillon': {'ar': ('Bouillonblokjes kip', 0.54, 120)}, 'runderbouillon': {'ar': ('Bouillonblokjes rundvlees', 0.42, 120)}, 'paprikapoeder': {'ar': ('Paprikapoeder', 0.79, 50)}, 'italiaanse kruiden': {'ar': ('Italiaanse kruiden', 0.66, 18)}, 'kaneel': {'ar': ('Kaneel', 0.59, 40)}, 'tacokruiden': {'ar': ('Taco of fajita specerijenmix', 0.39, 28)}, 'olijven': {'ar': ('Spaanse olijven', 1.59, 320)}, 'augurken': {'ar': ('Augurken', 1.09, 670)}, 'azijn': {'ar': ('Natuurazijn', 0.89, 1500)}, 'tomatensoep': {'ar': ('Rijkgevulde tomatensoep', 1.48, 800)}}
# 100+ recipes round (2026-12-24)
ALDI.update({
"sinaasappel":{"ar":('Handsinaasappels', 2.89, 1450, 'gewicht zonder schil geschat')},
"kiwi":{"ar":("Groene kiwi's", 3.79, 870, 'gewicht zonder schil geschat')},
"druiven":{"ar":('Pitloze witte druiven', 2.39, 500)},
"aardbeien":{"ar":('Aardbeien', 3.39, 750)},
"frambozen":{"ar":('Frambozen', 5.36, 750)},
"dadels":{"ar":('Zongedroogde dadels', 1.99, 250)},
"rozijnen":{"ar":('Rozijnen', 2.49, 500)},
"amandelen":{"ar":('Ongebrande amandelen', 2.49, 200)},
"sojadrink":{"ar":('Sojadrink ongezoet', 0.83, 1000)},
"sojayoghurt":{"ar":('Sojagurt', 0.76, 500)},
"rijstwafels":{"ar":('Rijstwafels met zeezout', 0.63, 130)},
"witte bollen":{"ar":('Witte bollen', 1.89, 600, '12 stuks, gewicht geschat')},
"haring":{"ar":('Hollandse Nieuwe haring', 2.29, 130)},
"geitenkaas":{"ar":('Geitenkaas gerijpt', 1.99, 125)},
"radijs":{"ar":('Radijs', 0.89, 250)},
"kappertjes":{"ar":('Kappertjes', 0.48, 60, 'uitgelekt gewicht geschat')},
"gember":{"ar":('Gember', 5.98, 1000)},
"hummus":{"ar":('Hummus naturel', 1.27, 200)},
"muesli":{"ar":('Volkoren muesli', 3.15, 1000)},
"banaan":{"ar":('Bananen', 1.19, 650, 'prijs per kg, gewicht zonder schil geschat')},
"blauwe bessen":{"ar":('Blauwe bessen', 4.49, 750)},
"peer":{"ar":('Conference peren', 1.79, 1000)},
"cottage cheese":{"ar":('Cottage cheese', 1.29, 200)},
"knackebrod":{"ar":('Knäckebröd volkoren', 1.15, 375)},
"volkorenbrood":{"ar":('Extra vezelrijk volkorenbrood half', 1.09, 400, 'gewicht geschat')},
})
for _iid,_nm,_k,_picks in ING:
    _picks.update(ALDI.get(_iid,{}))

# Photos per dinner (free licences from Wikimedia Commons). Files live in site/img/.
# name: {"file": "img/<slug>.jpg", "author": "...", "license": "CC BY-SA 4.0", "url": "<Commons file page>"}
IMG={
"Gado-gado": {"file": "img/gado-gado.jpg", "author": "Takeaway", "license": "CC BY-SA 4.0", "url": "https://commons.wikimedia.org/wiki/File:2016_0421_Gado_gado_NL.jpg"},
"Soto ajam": {"file": "img/soto-ajam.jpg", "author": "Takeaway", "license": "CC BY-SA 4.0", "url": "https://commons.wikimedia.org/wiki/File:2016_0421_Soto_ayam_lontong_NL.jpg"},
"Rendang met rijst": {"file": "img/rendang-met-rijst.jpg", "author": "ZhengZhou", "license": "CC BY-SA 4.0", "url": "https://commons.wikimedia.org/wiki/File:Rendang_Beef_curry_served_with_coconut_milk_braised_vegetables_and_rice.jpg"},
"Roti met kip en sperziebonen": {"file": "img/roti-met-kip-en-sperziebonen.jpg", "author": "Laig", "license": "CC BY-SA 3.0", "url": "https://commons.wikimedia.org/wiki/File:Roti_Masala_Trafasie.JPG"},
"Kapsalon": {"file": "img/kapsalon.jpg", "author": "Donald Trung Quoc Don", "license": "CC BY-SA 4.0", "url": "https://commons.wikimedia.org/wiki/File:Plaza_Het_Station_Kapsalon,_Deventer_(2023)_01_(cropped).jpg"},
"Kofte met bulgur en yoghurt": {"file": "img/kofte-met-bulgur-en-yoghurt.jpg", "author": "E4024", "license": "CC BY-SA 4.0", "url": "https://commons.wikimedia.org/wiki/File:Izgara_k%C3%B6fte.jpg"},
"Cevapcici met ajvar en brood": {"file": "img/cevapcici-met-ajvar-en-brood.jpg", "author": "Raffaello", "license": "CC BY-SA 3.0", "url": "https://commons.wikimedia.org/wiki/File:Original_Bosnian_Cevapcici.JPG"},
"Sarma met aardappelpuree": {"file": "img/sarma-met-aardappelpuree.jpg", "author": "Bdx", "license": "CC0", "url": "https://commons.wikimedia.org/wiki/File:Lithuanian_baland%C4%97liai_with_mashed_potatoes.jpg"},
"Borsjt met roggebrood": {"file": "img/borsjt-met-roggebrood.jpg", "author": "liz west from Boxborough, MA", "license": "CC BY 2.0", "url": "https://commons.wikimedia.org/wiki/File:Borscht_served.jpg"},
"Biefstuk stroganoff met rijst": {"file": "img/biefstuk-stroganoff-met-rijst.jpg", "author": "sherrymain", "license": "CC BY-SA 2.0", "url": "https://commons.wikimedia.org/wiki/File:Beef_Stroganoff_Pyramid_Restaurant,_Moscow.jpg"},
"Mac and cheese met broccoli": {"file": "img/mac-and-cheese-met-broccoli.jpg", "author": "Karen and Brad Emerson", "license": "CC BY 2.0", "url": "https://commons.wikimedia.org/wiki/File:Mac_and_cheese_(3498405296).jpg"},
"Cottage pie": {"file": "img/cottage-pie.jpg", "author": "Simon Speed", "license": "CC0", "url": "https://commons.wikimedia.org/wiki/File:ShepherdsPieAndPeas.JPG"},
"Tajine met kip, citroen en olijven": {"file": "img/tajine-met-kip-citroen-en-olijven.jpg", "author": "Solima arizo", "license": "CC BY-SA 4.0", "url": "https://commons.wikimedia.org/wiki/File:Tajine_de_poulet_et_olives.jpg"},
"Harira met brood": {"file": "img/harira-met-brood.jpg", "author": "Miansari66", "license": "CC0", "url": "https://commons.wikimedia.org/wiki/File:Harira..JPG"},
"Quiche met spinazie en feta": {"file": "img/quiche-met-spinazie-en-feta.jpg", "author": "E4024", "license": "CC BY-SA 4.0", "url": "https://commons.wikimedia.org/wiki/File:Chard_quiche.jpg"},
"Pompoensoep met kokosmelk": {"file": "img/pompoensoep-met-kokosmelk.jpg", "author": "Schnobby", "license": "CC BY-SA 4.0", "url": "https://commons.wikimedia.org/wiki/File:K%C3%BCrbissuppe.jpg"},
"Moussaka": {"file": "img/moussaka.jpg", "author": "Willis Lam", "license": "CC BY-SA 2.0", "url": "https://commons.wikimedia.org/wiki/File:Lamb_Moussaka_(20610440690).jpg"},
"Ratatouille met brood": {"file": "img/ratatouille-met-brood.jpg", "author": "Schnobby", "license": "CC BY-SA 4.0", "url": "https://commons.wikimedia.org/wiki/File:Ratatouille_2.jpg"},
"Mosselen met friet": {"file": "img/mosselen-met-friet.jpg", "author": "Daderot", "license": "CC0", "url": "https://commons.wikimedia.org/wiki/File:Moules-frites_-_Boston,_MA.jpg"},
"Pad thai met garnalen": {"file": "img/pad-thai-met-garnalen.jpg", "author": "Kgbo", "license": "CC BY-SA 4.0", "url": "https://commons.wikimedia.org/wiki/File:Dish_at_Yim_Thai_Yeronga,_2020,_03.jpg"},
"Goulash met aardappel": {"file": "img/goulash-met-aardappel.jpg", "author": "RitaE", "license": "CC0", "url": "https://commons.wikimedia.org/wiki/File:Goulash_hungarian.jpg"},
"Hamburger met friet": {"file": "img/hamburger-met-friet.jpg", "author": "Horacio Cambeiro", "license": "CC BY-SA 3.0", "url": "https://commons.wikimedia.org/wiki/File:Homemade_Argentine_hamburger_with_fried_potatoes.jpg"},
"Groene curry met kip": {"file": "img/groene-curry-met-kip.jpg", "author": "Chainwit.", "license": "CC BY-SA 4.0", "url": "https://commons.wikimedia.org/wiki/File:Rongros_-_Thai_green_curry.jpg"},
"Gnocchi met tomaat en mozzarella": {"file": "img/gnocchi-met-tomaat-en-mozzarella.jpg", "author": "Davide Zambelli", "license": "CC BY 3.0", "url": "https://commons.wikimedia.org/wiki/File:Gnocchi_alla_sorrentina.jpg"},
"Salade met gebakken halloumi": {"file": "img/salade-met-gebakken-halloumi.jpg", "author": "Khaled", "license": "CC BY-SA 4.0", "url": "https://commons.wikimedia.org/wiki/File:DSC04493edtrftu.jpg"},
"Aubergine uit de oven met mozzarella": {"file": "img/aubergine-uit-de-oven-met-mozzarella.jpg", "author": "Schellenberg", "license": "CC BY-SA 4.0", "url": "https://commons.wikimedia.org/wiki/File:Parmigiana_di_melanzane.jpg"},
"Broccolisoep met roomkaas": {"file": "img/broccolisoep-met-roomkaas.jpg", "author": "ParentingPatch", "license": "CC BY-SA 3.0", "url": "https://commons.wikimedia.org/wiki/File:Broccoli_Soup.JPG"},
"Boerenomelet": {
"file": "img/boerenomelet.jpg",
"author": "Kobako",
"license": "CC BY-SA 2.5",
"url": "https://commons.wikimedia.org/wiki/File:Bauernfr%C3%BChst%C3%BCck.jpg"
},
"Pasta met zalm en rucola": {
"file": "img/pasta-met-zalm-en-rucola.jpg",
"author": "Jw2c",
"license": "Publiek domein",
"url": "https://commons.wikimedia.org/wiki/File:Pasta_met_zalm_en_rucola.jpg"
},
"Pasta met rode linzensaus": {
"file": "img/pasta-met-rode-linzensaus.jpg",
"author": "Katrin Gilger",
"license": "CC BY-SA 2.0",
"url": "https://commons.wikimedia.org/wiki/File:Pasta,_Tomato_Sauce,_Red_Lentils_%26_Sprouts_(4368525956).jpg"
},
"Kapucijners met spek en ui": {
"file": "img/kapucijners-met-spek-en-ui.jpg",
"author": "JIP",
"license": "CC BY-SA 4.0",
"url": "https://commons.wikimedia.org/wiki/File:Grey_peas_at_restaurant_Milda_in_Riga.jpg"
},
"Boerenkoolstamppot met tempeh": {
"file": "img/boerenkoolstamppot-met-tempeh.jpg",
"author": "VegaTeam",
"license": "CC BY 2.0",
"url": "https://commons.wikimedia.org/wiki/File:Colcannon_(5532418361).jpg"
},
"Wraps met zwarte bonen en hummus": {
"file": "img/wraps-met-zwarte-bonen-en-hummus.jpg",
"author": "Nitsan Simantov",
"license": "CC BY-SA 4.0",
"url": "https://commons.wikimedia.org/wiki/File:Vegan_meal,_tortilla_wrap,_plant_based.jpg"
},
"Prei-ovenschotel met kaas": {
"file": "img/prei-ovenschotel-met-kaas.jpg",
"author": "Lablascovegmenu from London",
"license": "CC BY 2.0",
"url": "https://commons.wikimedia.org/wiki/File:Vegan_leek_au_gratin_-_Puerros_gratinados_veganos_(5960472609).jpg"
},
"Chili sin carne": {
"file": "img/chili-sin-carne.jpg",
"author": "Benreis",
"license": "CC BY-SA 4.0",
"url": "https://commons.wikimedia.org/wiki/File:Chilli_sine_carne_Zur_Tanne_Harsdorf.jpg"
},
"Kikkererwtencurry met bloemkool": {
"file": "img/kikkererwtencurry-met-bloemkool.jpg",
"author": "Jim Reynolds from Cleveland, USA",
"license": "CC BY 2.0",
"url": "https://commons.wikimedia.org/wiki/File:Curried_cauliflower_and_chickpea_stew.jpg"
},
"Tofu uit de wok met broccoli": {
"file": "img/tofu-uit-de-wok-met-broccoli.jpg",
"author": "Miscellaneous contributor",
"license": "CC BY-SA 4.0",
"url": "https://commons.wikimedia.org/wiki/File:Baked_Tofu_with_Broccoli_and_Rice.jpg"
},
"Couscous met geroosterde groente": {
"file": "img/couscous-met-geroosterde-groente.jpg",
"author": "Karen and Brad Emerson",
"license": "CC BY 2.0",
"url": "https://commons.wikimedia.org/wiki/File:Grilled_veggies_with_couscous_(3756130734).jpg"
},
"Erwtensoep zonder vlees": {
"file": "img/erwtensoep-zonder-vlees.jpg",
"author": "J Doll",
"license": "CC BY 3.0",
"url": "https://commons.wikimedia.org/wiki/File:Pea_Soup_(140491801).jpeg"
},
"Broccoli-aardappelgratin met garnalen": {
"file": "img/broccoli-aardappelgratin-met-garnalen.jpg",
"author": "pelican from Tokyo, Japan",
"license": "CC BY-SA 2.0",
"url": "https://commons.wikimedia.org/wiki/File:Potato_gratin_with_shrimp_and_broccoli_(379175770).jpg"
},
"Hachee met rode kool": {
"file": "img/hachee-met-rode-kool.jpg",
"author": "Flanamsterdam",
"license": "CC0",
"url": "https://commons.wikimedia.org/wiki/File:Hachee_met_rode_kool_en_aardappelpuree.jpg"
},
"Gehaktballen met doperwten": {
"file": "img/gehaktballen-met-doperwten.jpg",
"author": "Silar",
"license": "CC BY-SA 4.0",
"url": "https://commons.wikimedia.org/wiki/File:02023_0181_meatballs_and_potatoes_with_peas_and_carrots_stew.jpg"
},
"Kip met sperziebonen en krieltjes": {
"file": "img/kip-met-sperziebonen-en-krieltjes.jpg",
"author": "Daderot",
"license": "CC0",
"url": "https://commons.wikimedia.org/wiki/File:Potatoes,_chicken_breast,_and_green_beans,_peas,_and_asparagus_-_Boston,_MA.jpg"
},
"Hutspot met klapstuk": {
"file": "img/hutspot-met-klapstuk.jpg",
"author": "Takeaway",
"license": "CC BY-SA 4.0",
"url": "https://commons.wikimedia.org/wiki/File:2015_0330_Hutspot_karbonade.jpg"
},
"Boerenkool met rookworst": {
"file": "img/boerenkool-met-rookworst.jpg",
"author": "Amin",
"license": "CC BY-SA 4.0",
"url": "https://commons.wikimedia.org/wiki/File:Boerenkool_met_worst.jpg"
},
"Spaghetti bolognese": {
"file": "img/spaghetti-bolognese.jpg",
"author": "Superbass",
"license": "CC BY-SA 3.0",
"url": "https://commons.wikimedia.org/wiki/File:Spaghetti_Bolognese_Lokal_K.jpg"
},
"Nasi goreng": {
"file": "img/nasi-goreng.jpg",
"author": "Andy Li",
"license": "CC0",
"url": "https://commons.wikimedia.org/wiki/File:Nasi_Goreng_(with_added_egg)_-_Roti_King_2026-02-21.jpg"
},
"Macaroni met ham en kaas": {
"file": "img/macaroni-met-ham-en-kaas.jpg",
"author": "Irove",
"license": "Publiek domein",
"url": "https://commons.wikimedia.org/wiki/File:Baked-maccaroni.JPG"
},
"Erwtensoep": {
"file": "img/erwtensoep.jpg",
"author": "Takeaway",
"license": "CC BY-SA 3.0",
"url": "https://commons.wikimedia.org/wiki/File:Erwtensoep_roggebrood_katenspek.jpg"
},
"Kip kerrie met rijst": {
"file": "img/kip-kerrie-met-rijst.jpg",
"author": "Infrogmation of New Orleans",
"license": "CC BY-SA 4.0",
"url": "https://commons.wikimedia.org/wiki/File:Friday_dinner_-_Curry_chicken_with_bell_peppers_and_rice_-_01.jpg"
},
"Pannenkoeken": {
"file": "img/pannenkoeken.jpg",
"author": "Takeaway",
"license": "CC BY-SA 4.0",
"url": "https://commons.wikimedia.org/wiki/File:2015_01_Spekpannenkoek.jpg"
},
"Chili con carne": {
"file": "img/chili-con-carne.jpg",
"author": "Carstor",
"license": "CC BY-SA 2.5",
"url": "https://commons.wikimedia.org/wiki/File:Bowl_of_chili.jpg"
},
"Zalm met broccoli en krieltjes": {
"file": "img/zalm-met-broccoli-en-krieltjes.jpg",
"author": "Ella Olsson",
"license": "CC BY 2.0",
"url": "https://commons.wikimedia.org/wiki/File:Salmon_%2B_Veggies_(44493005854).jpg"
},
"Zuurkoolstamppot met spek": {
"file": "img/zuurkoolstamppot-met-spek.jpg",
"author": "Ellywa",
"license": "CC BY-SA 3.0",
"url": "https://commons.wikimedia.org/wiki/File:Zuurkool_op_bord.jpg"
},
"Andijviestamppot met gehaktbal": {
"file": "img/andijviestamppot-met-gehaktbal.jpg",
"author": "Takeaway",
"license": "CC BY-SA 3.0",
"url": "https://commons.wikimedia.org/wiki/File:Gehaktbal_met_andijviestamppot.jpg"
},
"Aardappelen, sperziebonen en slavink": {
"file": "img/aardappelen-sperziebonen-en-slavink.jpg",
"author": "Ward van Wanrooij",
"license": "CC BY-SA 2.0",
"url": "https://commons.wikimedia.org/wiki/File:Slavink_with_potatoes_and_sweet_pepper_sauce.jpg"
},
"Bami goreng": {
"file": "img/bami-goreng.jpg",
"author": "Muhranoff",
"license": "CC0",
"url": "https://commons.wikimedia.org/wiki/File:Mie_Goreng_(Solok,_Indonesia).jpg"
},
"Wraps met kip": {
"file": "img/wraps-met-kip.jpg",
"author": "HutheMeow",
"license": "CC BY-SA 4.0",
"url": "https://commons.wikimedia.org/wiki/File:Chicken_wrap_2.jpg"
},
"Ovenschotel met gehakt en aardappel": {
"file": "img/ovenschotel-met-gehakt-en-aardappel.jpg",
"author": "Andy Li",
"license": "CC0",
"url": "https://commons.wikimedia.org/wiki/File:Shepherds_pie_-_The_Kew_Greenhouse_Cafe_2025-05-14.jpg"
},
"Groentesoep met balletjes": {
"file": "img/groentesoep-met-balletjes.jpg",
"author": "jeffreyw",
"license": "CC BY 2.0",
"url": "https://commons.wikimedia.org/wiki/File:Mmm..._meatball_soup_(6170168515).jpg"
},
"Tomatensoep met brood": {
"file": "img/tomatensoep-met-brood.jpg",
"author": "Matti Blume",
"license": "CC BY-SA 4.0",
"url": "https://commons.wikimedia.org/wiki/File:Tomato_soup,_Berlin_(2014-05-05).jpg"
},
"Kibbeling met friet": {
"file": "img/kibbeling-met-friet.jpg",
"author": "Benreis",
"license": "CC BY 3.0",
"url": "https://commons.wikimedia.org/wiki/File:Kibbeling_Pommes_Remoulade.JPG"
},
"Linzencurry": {
"file": "img/linzencurry.jpg",
"author": "Miansari66",
"license": "CC0",
"url": "https://commons.wikimedia.org/wiki/File:Lal_Masoor_Dal_and_Palak.JPG"
},
"Lasagne": {
"file": "img/lasagne.jpg",
"author": "Michael Wittwer",
"license": "CC BY-SA 4.0",
"url": "https://commons.wikimedia.org/wiki/File:Lasagne_2021.jpg"
},
"Witlofschotel met ham en kaas": {
"file": "img/witlofschotel-met-ham-en-kaas.jpg",
"author": "Vincent van Zeijst",
"license": "CC BY-SA 4.0",
"url": "https://commons.wikimedia.org/wiki/File:Chicory_(witlof),_oven_dish_with_ham_and_cheese.jpg"
},
"Kippenpootjes met appelmoes en friet": {
"file": "img/kippenpootjes-met-appelmoes-en-friet.jpg",
"author": "Andrepoiy",
"license": "CC BY-SA 4.0",
"url": "https://commons.wikimedia.org/wiki/File:Benny%26Co_Chicken_Leg_with_Fries_Meal.jpg"
},
"Shakshuka": {
"file": "img/shakshuka.jpg",
"author": "Jarosław Ceborski",
"license": "CC0",
"url": "https://commons.wikimedia.org/wiki/File:Shakshuka_(Unsplash).jpg"
},
"Risotto met champignons": {
"file": "img/risotto-met-champignons.jpg",
"author": "PixelBrûlé",
"license": "CC BY-SA 4.0",
"url": "https://commons.wikimedia.org/wiki/File:Risotto_Champignons.jpg"
},
"Pasta carbonara": {
"file": "img/pasta-carbonara.jpg",
"author": "Javier Somoza",
"license": "CC BY-SA 4.0",
"url": "https://commons.wikimedia.org/wiki/File:Espaguetis_carbonara.jpg"
},
"Kipsaté met rijst": {
"file": "img/kipsat-met-rijst.jpg",
"author": "Paul Goyette",
"license": "CC BY-SA 2.0",
"url": "https://commons.wikimedia.org/wiki/File:Chicken_satay.jpg"
},
"Gevulde paprika": {
"file": "img/gevulde-paprika.jpg",
"author": "BiHVolim",
"license": "CC BY-SA 4.0",
"url": "https://commons.wikimedia.org/wiki/File:Stuffed_paprikas_(Hercegovacke_Punjene_paprike).JPG"
},
"Couscous met kip en groente": {
"file": "img/couscous-met-kip-en-groente.jpg",
"author": "Viktorija N. Ivanov",
"license": "CC BY-SA 4.0",
"url": "https://commons.wikimedia.org/wiki/File:%D0%9A%D1%83%D1%81_%D0%9A%D1%83%D1%81_%D1%81%D0%BE_%D0%BF%D0%B8%D0%BB%D0%B5%D1%88%D0%BA%D0%BE.jpg"
},
"Bloemkool met kaassaus en gehaktbal": {
"file": "img/bloemkool-met-kaassaus-en-gehaktbal.jpg",
"author": "Andrew Fogg",
"license": "CC BY 2.0",
"url": "https://commons.wikimedia.org/wiki/File:Cauliflower-cheese.jpg"
},
"Vissticks met puree en spinazie": {
"file": "img/vissticks-met-puree-en-spinazie.jpg",
"author": "Mateusz Giełczyński",
"license": "CC BY-SA 3.0",
"url": "https://commons.wikimedia.org/wiki/File:Fish_sticks_dinner.JPG"
},
"Pasta pesto met kip en courgette": {
"file": "img/pasta-pesto-met-kip-en-courgette.jpg",
"author": "Shreya13jain",
"license": "CC BY-SA 4.0",
"url": "https://commons.wikimedia.org/wiki/File:Basil_pesto_pasta.jpg"
},
"Biefstuk uit de grillpan": {
"file": "img/biefstuk-uit-de-grillpan.jpg",
"author": "jules / stonesoup",
"license": "CC BY 2.0",
"url": "https://commons.wikimedia.org/wiki/File:BBQ_steak_-_stonesoup.jpg"
},
"Karbonade uit de pan": {
"file": "img/karbonade-uit-de-pan.jpg",
"author": "penny from Oakland, California, USA",
"license": "CC BY 2.0",
"url": "https://commons.wikimedia.org/wiki/File:Pork_chops_167541218.jpg"
},
"Krokante speklappen uit de oven": {
"file": "img/krokante-speklappen-uit-de-oven.jpg",
"author": "Thogru",
"license": "CC BY-SA 3.0",
"url": "https://commons.wikimedia.org/wiki/File:Schweinebauch_gegrillt.jpg"
},
"Kippendijen uit de oven": {
"file": "img/kippendijen-uit-de-oven.jpg",
"author": "gran",
"license": "CC BY 3.0",
"url": "https://commons.wikimedia.org/wiki/File:Teriyaki_chicken_thighs.jpg"
},
"Drumsticks uit de oven": {
"file": "img/drumsticks-uit-de-oven.jpg",
"author": "Mousa Alhaddad",
"license": "CC BY-SA 4.0",
"url": "https://commons.wikimedia.org/wiki/File:6_cooked_chicken_legs.jpg"
},
"Varkenshaas met mosterdboter": {
"file": "img/varkenshaas-met-mosterdboter.jpg",
"author": "Taylorderek",
"license": "CC BY 4.0",
"url": "https://commons.wikimedia.org/wiki/File:Pork_Tenderloin_on_cutting_board.jpg"
},
"Hamburgers zonder broodje": {
"file": "img/hamburgers-zonder-broodje.jpg",
"author": "Horacio Cambeiro",
"license": "CC BY-SA 3.0",
"url": "https://commons.wikimedia.org/wiki/File:Cuatro_hamburguesas_argentinas_cocin%C3%A1ndose_en_una_sart%C3%A9n.jpg"
},
"Braadworst uit de pan": {
"file": "img/braadworst-uit-de-pan.jpg",
"author": "IgorCalzone1",
"license": "CC BY-SA 4.0",
"url": "https://commons.wikimedia.org/wiki/File:Bratw%C3%BCrste_in_Pfanne.jpg"
},
"Gehaktballetjes met mosterd": {
"file": "img/gehaktballetjes-met-mosterd.jpg",
"author": "EUGASTRONOMES",
"license": "CC BY-SA 4.0",
"url": "https://commons.wikimedia.org/wiki/File:KEFTEDES.jpg"
}
}

# Allergens per ingredient (EU list, Dutch names), based on the usual recipe of the product.
# Brands differ, so the site always says: check the label. When unsure, we list the allergen.
ALLERGENS={
"boter":["melk"],"melk":["melk"],"parmigiano":["melk"],"geraspte kaas":["melk"],"creme fraiche":["melk"],
"eieren":["ei"],"spaghetti":["gluten"],"macaroni":["gluten"],"penne":["gluten"],"couscous":["gluten"],
"lasagne":["gluten","ei"],"mie":["gluten","ei"],"bloem":["gluten"],"stokbrood":["gluten"],"wraps":["gluten"],
"soepballetjes":["gluten"],"slavink":["gluten"],"ketjap":["soja","gluten"],"satesaus":["pinda","soja"],
"pesto":["melk","noten"],"zalmfilet":["vis"],"kibbeling":["vis","gluten"],"vissticks":["vis","gluten"],
"knolselderij":["selderij"],"soepgroente":["selderij"],"bouillon":["selderij"],"kerrie":["mosterd","selderij"],
"rookworst":["mosterd"],
}

# Allergens in optional extras that only the cooking steps mention (dinner id -> allergens)
STEP_ALLERGENS={"andijviestamppot-met-gehaktbal":["gluten","ei"],"kibbeling-met-friet":["ei"]}

# Kitchen units per ingredient: unit -> grams. Used by the recipe form (people type "2 eggs", not "120 g")
# and to show "about 2 pieces" next to the grams on every dinner. Grams ("g") are always allowed too.
# Units: st = piece, teen = clove, el = tablespoon, tl = teaspoon, blik = tin, pot = jar, ml = millilitre.
UNITS={
"aardappelen":{"st":125},"winterpeen":{"st":100},"uien":{"st":125},"boter":{"el":15,"tl":5},
"rookworst":{"st":275},"melk":{"ml":1.03},"tomatenblokjes":{"blik":400},"knoflook":{"teen":5},
"parmigiano":{"el":7},"kipfilet":{"st":150},"eieren":{"st":60},"ketjap":{"el":18,"tl":6},
"tomatenpuree":{"el":16},"paprika":{"st":170},"prei":{"st":250},"knolselderij":{"st":700},
"kokosmelk":{"blik":400,"ml":1},"kerrie":{"tl":3,"el":8},"bloem":{"el":10},"stroop":{"el":20},
"kidneybonen":{"blik":240},"mais":{"blik":300},"zalmfilet":{"st":125},"broccoli":{"st":500},
"slavink":{"st":100},"mie":{"st":62},"bouillon":{"st":10},"stokbrood":{"st":300},
"creme fraiche":{"el":15},"wraps":{"st":40},"rode kool":{"pot":680},"witlof":{"st":125},
"doperwten":{"pot":350},"drumsticks":{"st":110},"appelmoes":{"el":20},"champignons":{"st":15},
"satesaus":{"el":20},"courgette":{"st":300},"bloemkool":{"st":600},"vissticks":{"st":28},
"pesto":{"el":15},"kapucijners":{"pot":700},"geraspte kaas":{"el":8},"soepballetjes":{"st":8},
}

# Units and allergens for the 2026-12-15 ingredients
UNITS.update({"tomaten": {"st": 100}, "cherrytomaten": {"st": 15}, "komkommer": {"st": 400}, "rode ui": {"st": 125}, "sjalotten": {"st": 30}, "aubergine": {"st": 350}, "pompoen": {"st": 1000}, "zoete aardappel": {"st": 300}, "bleekselderij": {"st": 400}, "venkel": {"st": 300}, "rode bieten": {"st": 100}, "paksoi": {"st": 200}, "spitskool": {"st": 800}, "avocado": {"st": 170}, "lente-ui": {"st": 15}, "gember": {"tl": 5, "el": 15}, "rode peper": {"st": 15}, "citroen": {"st": 120}, "limoen": {"st": 70}, "verse kruiden": {"bos": 25, "el": 3}, "appels": {"st": 180}, "havermout": {"el": 10}, "bladerdeeg": {"st": 45}, "paneermeel": {"el": 8}, "maizena": {"el": 8, "tl": 3}, "suiker": {"el": 12, "tl": 4}, "pita": {"st": 70}, "naan": {"st": 125}, "hamburgerbroodjes": {"st": 60}, "taco schelpen": {"st": 14}, "kookroom": {"ml": 1, "el": 15}, "slagroom": {"ml": 1, "el": 15}, "griekse yoghurt": {"el": 20}, "kwark": {"el": 20}, "roomkaas": {"el": 20}, "mozzarella": {"st": 125}, "goudse kaas": {"st": 20}, "yoghurt": {"el": 20, "ml": 1}, "kippendijen": {"st": 120}, "speklappen": {"st": 125}, "karbonade": {"st": 180}, "braadworst": {"st": 100}, "hamplakjes": {"st": 20}, "hamburgers": {"st": 100}, "biefstuk": {"st": 130}, "kabeljauw": {"st": 125}, "witvis": {"st": 125}, "tonijn blik": {"blik": 120}, "bacon": {"st": 12}, "kikkererwten": {"blik": 240}, "zwarte bonen": {"blik": 240}, "witte bonen": {"blik": 240}, "bonen in tomatensaus": {"blik": 415}, "groene linzen": {"blik": 240}, "olijfolie": {"el": 13, "tl": 4.5}, "zonnebloemolie": {"el": 13, "tl": 4.5}, "sojasaus": {"el": 16, "tl": 5}, "sambal": {"tl": 5}, "mosterd": {"tl": 5, "el": 15}, "mayonaise": {"el": 15}, "ketchup": {"el": 15}, "honing": {"el": 20, "tl": 7}, "passata": {"ml": 1}, "pastasaus": {"ml": 1}, "currypasta": {"el": 15, "tl": 5}, "pindakaas": {"el": 15}, "pijnboompitten": {"el": 10}, "cashewnoten": {"el": 10}, "walnoten": {"el": 8}, "kippenbouillon": {"st": 10}, "runderbouillon": {"st": 10}, "paprikapoeder": {"tl": 2.5, "el": 7}, "komijn": {"tl": 2.5}, "italiaanse kruiden": {"tl": 1, "el": 3}, "kaneel": {"tl": 2.5}, "tacokruiden": {"tl": 3, "el": 8}, "olijven": {"el": 10}, "augurken": {"st": 15}, "azijn": {"el": 15, "tl": 5}, "tomatensoep": {"ml": 1}, "sesamzaad": {"el": 8, "tl": 3}})
ALLERGENS.update({"bleekselderij": ["selderij"], "fusilli": ["gluten"], "tagliatelle": ["gluten", "ei"], "volkoren pasta": ["gluten"], "bulgur": ["gluten"], "havermout": ["gluten"], "gnocchi": ["gluten"], "tortellini": ["gluten", "ei", "melk"], "bladerdeeg": ["gluten"], "paneermeel": ["gluten"], "pita": ["gluten"], "naan": ["gluten", "melk"], "hamburgerbroodjes": ["gluten"], "kookroom": ["melk"], "slagroom": ["melk"], "griekse yoghurt": ["melk"], "kwark": ["melk"], "roomkaas": ["melk"], "mozzarella": ["melk"], "feta": ["melk"], "halloumi": ["melk"], "goudse kaas": ["melk"], "yoghurt": ["melk"], "kabeljauw": ["vis"], "witvis": ["vis"], "tonijn blik": ["vis"], "garnalen": ["schaaldieren"], "gerookte zalm": ["vis"], "tofu": ["soja"], "tempeh": ["soja"], "vegagehakt": ["soja"], "sojasaus": ["soja", "gluten"], "mosterd": ["mosterd"], "mayonaise": ["ei", "mosterd"], "pindakaas": ["pinda"], "pijnboompitten": ["noten"], "cashewnoten": ["noten"], "walnoten": ["noten"], "kippenbouillon": ["selderij"], "runderbouillon": ["selderij"], "tomatensoep": ["selderij"], "sesamzaad": ["sesam"]})

UNITS.update({"volkorenbrood":{"st":35},"banaan":{"st":120},"mandarijn":{"st":65},"peer":{"st":175},"knackebrod":{"st":13},"muesli":{"el":10},"cottage cheese":{"el":25},"hummus":{"el":20}})
ALLERGENS.update({"volkorenbrood":["gluten"],"muesli":["gluten","noten"],"cottage cheese":["melk"],"knackebrod":["gluten","sesam"],"hummus":["sesam"]})

UNITS.update({"sinaasappel":{"st":150},"kiwi":{"st":75},"dadels":{"st":8},"chiazaad":{"el":12},"sojadrink":{"ml":1.03},"sojayoghurt":{"el":20},"rozijnen":{"el":12},"roggebrood":{"st":50},"rijstwafels":{"st":8},"witte bollen":{"st":50},"haring":{"st":75},"pompoenpitten":{"el":10},"kappertjes":{"el":10}})
ALLERGENS.update({"amandelen":["noten"],"sojadrink":["soja"],"sojayoghurt":["soja"],"edamame":["soja"],"roggebrood":["gluten"],"witte bollen":["gluten"],"haring":["vis"],"mosselen":["weekdieren"],"geitenkaas":["melk"]})
# dishes from other kitchens (2026-12-24)
UNITS.update({"boemboe rendang":{"el":18},"rotivellen":{"st":70},"ras el hanout":{"tl":3}})
ALLERGENS.update({"boemboe rendang":["soja"],"rotivellen":["gluten"]})

# Food groups for the balance check (veg grams, main protein). Vegetables as the Voedingscentrum counts them; potatoes, pulses and fruit are not veg.
VEG=["andijvie","aubergine","bamigroente","bleekselderij","bloemkool","boerenkool","broccoli","champignons","cherrytomaten","courgette","diepvries groente","doperwten","ijsbergsla","knolselderij","komkommer","lente-ui","mais","paksoi","paprika","passata","peultjes","pompoen","prei","radijs","rode bieten","rode kool","rode ui","rucola","sjalotten","soepgroente","sperziebonen","spinazie","spitskool","spruitjes","tauge","tomaten","tomatenblokjes","uien","venkel","verse spinazie","winterpeen","witlof","wokgroente","zuurkool"]
FRUIT=["aardbeien","appels","banaan","druiven","frambozen","kiwi","sinaasappel","blauwe bessen","mandarijn","peer"]
# No meat or fish, but not vegetarian either: animal rennet or meat stock
NOTVEGA=["parmigiano","pesto","kippenbouillon","runderbouillon","tortellini"]
FISH=["garnalen","gerookte zalm","haring","kabeljauw","kibbeling","mosselen","tonijn blik","vissticks","witvis","zalmfilet"]
MEAT=["bacon","biefstuk","braadworst","chorizo","drumsticks","hamblokjes","hamburgers","hamplakjes","hoh gehakt","kalkoenfilet","karbonade","kipfilet","kipgehakt","kippendijen","kipshoarma","rookworst","rundergehakt","runderlappen","slavink","soepballetjes","spekjes","speklappen","varkenshaas"]
# "Meat only": besides meat, a dish may hold just egg, fat, herbs and seasoning
# halal choice: a dish with one of these is left out (pork, half-pork mince, and everything in NOTVEGA)
NOTHALAL=["bacon","braadworst","chorizo","hamblokjes","hamplakjes","hoh gehakt","karbonade","rookworst","slavink","spekjes","speklappen","varkenshaas"]
# every other meat: the product from the shop's own halal range, used in place of the regular one. {} = none found, so "ask the halal butcher".
# (product name in the price file, price, grams, note)
HALAL={
"kipfilet":{"ah":("Wahid Halal kipfilet blokjes",6.49,400),"jumbo":("Lezziz Kipfiletblokjes Halal 350 g",5.66,350)},
"kippendijen":{"ah":("Wahid Halal kipdijfilet",5.39,400),"jumbo":("Lezziz Kipdijfilet Halal 750 g",8.62,750)},
"drumsticks":{"jumbo":("Lezziz Kipdrumsticks Halal 4 Stuks",3.47,480,"gewicht geschat")},
"rundergehakt":{"ah":("Marhaba Rundvlees gehakt",7.69,500)},
"kipgehakt":{"ah":("Wahid Kip gehakt",4.39,300)},
"kipshoarma":{"ah":("Cucina Kipshoarma",5.99,400)},
"hamburgers":{"ah":("Wahid Hamburgers",5.99,360)},
"biefstuk":{},"kalkoenfilet":{},"runderlappen":{},"soepballetjes":{},
}
WITHMEAT=["boter","citroen","eieren","knoflook","komijn","mosterd","olijfolie","paprikapoeder","verse kruiden","zonnebloemolie"]
PLANT=["bonen in tomatensaus","edamame","groene linzen","kapucijners","kidneybonen","kikkererwten","rode linzen","spliterwten","tempeh","tofu","vegagehakt","witte bonen","zwarte bonen"]

# Tinned pulses: the shops list the weight with liquid, the recipes use drained weight. About 60% is beans (240 g in a 400 g tin).
DRAINED=["kidneybonen","kikkererwten","zwarte bonen","groene linzen"]
for _i,_n,_k,_p in ING:
    if _i in DRAINED:
        for _s,_v in list(_p.items()):
            if _v[2]>=300: _p[_s]=(_v[0],_v[1],round(_v[2]*0.6),"uitlekgewicht geschat")

# What to do with the rest of an open pack. EAT_SOON = fresh, keeps a few days; FREEZE = goes in the freezer if you do not use it soon.
# Everything else keeps for weeks or is frozen already. The week planner tries hardest to use up EAT_SOON, then FREEZE.
EAT_SOON=["andijvie", "appelmoes", "aubergine", "avocado", "bamigroente", "banaan", "blauwe bessen", "bleekselderij", "bloemkool", "boerenkool", "bonen in tomatensaus", "broccoli", "champignons", "cherrytomaten", "cottage cheese", "courgette", "creme fraiche", "doperwten", "feta", "gerookte zalm", "gnocchi", "griekse yoghurt", "groene linzen", "halloumi", "hamplakjes", "hummus", "ijsbergsla", "kapucijners", "kidneybonen", "kikkererwten", "komkommer", "kookroom", "kwark", "lente-ui", "mais", "mandarijn", "melk", "mozzarella", "olijven", "paksoi", "paprika", "peer", "pesto", "peultjes", "prei", "rode bieten", "rode kool", "rode peper", "roomkaas", "rucola", "slagroom", "soepgroente", "sperziebonen", "spitskool", "spruitjes", "tauge", "tofu", "tomaten", "tomatensoep", "tonijn blik", "tortellini", "venkel", "verse kruiden", "verse spinazie", "witlof", "witte bonen", "wokgroente", "yoghurt", "zuurkool", "zwarte bonen", "druiven", "geitenkaas", "haring", "kiwi", "mosselen", "radijs", "sojadrink", "sojayoghurt"]
FREEZE=["rotivellen", "bacon", "biefstuk", "boter", "braadworst", "chorizo", "currypasta", "drumsticks", "garnalen", "geraspte kaas", "hamblokjes", "hamburgerbroodjes", "hamburgers", "hoh gehakt", "kabeljauw", "kalkoenfilet", "karbonade", "kibbeling", "kipfilet", "kipgehakt", "kippendijen", "kipshoarma", "kokosmelk", "naan", "passata", "pastasaus", "pita", "rookworst", "rundergehakt", "runderlappen", "slavink", "soepballetjes", "spekjes", "speklappen", "stokbrood", "tempeh", "tomatenblokjes", "tomatenpuree", "varkenshaas", "vegagehakt", "volkorenbrood", "witvis", "wraps", "zalmfilet", "roggebrood", "witte bollen"]
# Where an ingredient is in the shop, in walking order (most Dutch shops start with vegetables and end with frozen).
# Used by the list for in the shop (#winkel). A product with "diepvries" in its name goes to frozen by itself.
# Every ingredient belongs in exactly one aisle; the build stops if one is missing.
AISLE={
 "veg":["aardappelen", "krieltjes", "winterpeen", "uien", "boerenkool", "knoflook", "wokgroente", "paprika", "prei", "knolselderij", "broccoli", "andijvie", "sperziebonen", "bamigroente", "soepgroente", "ijsbergsla", "witlof", "champignons", "courgette", "bloemkool", "tomaten", "cherrytomaten", "komkommer", "rucola", "verse spinazie", "rode ui", "sjalotten", "aubergine", "pompoen", "zoete aardappel", "bleekselderij", "venkel", "spruitjes", "rode bieten", "peultjes", "tauge", "paksoi", "spitskool", "avocado", "lente-ui", "gember", "rode peper", "citroen", "limoen", "verse kruiden", "appels", "zuurkool", "banaan", "blauwe bessen", "mandarijn", "peer", "sinaasappel", "kiwi", "druiven", "radijs"],
 "bread":["rotivellen", "stokbrood", "wraps", "pita", "naan", "hamburgerbroodjes", "volkorenbrood", "knackebrod", "roggebrood", "witte bollen", "rijstwafels"],
 "meat":["runderlappen", "rookworst", "spekjes", "rundergehakt", "kipfilet", "hamblokjes", "zalmfilet", "hoh gehakt", "slavink", "soepballetjes", "kibbeling", "drumsticks", "kippendijen", "kipshoarma", "kipgehakt", "speklappen", "varkenshaas", "karbonade", "braadworst", "hamplakjes", "chorizo", "hamburgers", "biefstuk", "kalkoenfilet", "kabeljauw", "witvis", "garnalen", "gerookte zalm", "bacon", "tofu", "tempeh", "vegagehakt", "haring", "mosselen"],
 "chill":["boter", "melk", "parmigiano", "eieren", "geraspte kaas", "creme fraiche", "kookroom", "slagroom", "griekse yoghurt", "kwark", "roomkaas", "mozzarella", "feta", "halloumi", "goudse kaas", "yoghurt", "cottage cheese", "gnocchi", "tortellini", "hummus", "geitenkaas", "sojayoghurt"],
 "dry":["spaghetti", "tomatenblokjes", "rijst", "macaroni", "tomatenpuree", "spliterwten", "kokosmelk", "kidneybonen", "mais", "mie", "rode linzen", "lasagne", "rode kool", "doperwten", "appelmoes", "risottorijst", "penne", "couscous", "pesto", "kapucijners", "fusilli", "tagliatelle", "volkoren pasta", "zilvervliesrijst", "basmatirijst", "bulgur", "quinoa", "rijstnoedels", "tortillachips", "taco schelpen", "tonijn blik", "kikkererwten", "zwarte bonen", "witte bonen", "bonen in tomatensaus", "groene linzen", "passata", "pastasaus", "olijven", "augurken", "tomatensoep", "sojadrink", "dadels", "rozijnen"],
 "jar":["ras el hanout", "boemboe rendang", "ketjap", "kerrie", "bloem", "stroop", "bouillon", "satesaus", "paneermeel", "maizena", "suiker", "olijfolie", "zonnebloemolie", "sojasaus", "sambal", "mosterd", "mayonaise", "ketchup", "honing", "currypasta", "pindakaas", "pijnboompitten", "cashewnoten", "walnoten", "kippenbouillon", "runderbouillon", "paprikapoeder", "komijn", "italiaanse kruiden", "kaneel", "tacokruiden", "azijn", "sesamzaad", "havermout", "muesli", "amandelen", "chiazaad", "pompoenpitten", "kappertjes"],
 "frozen":["spinazie", "friet", "vissticks", "diepvries groente", "bladerdeeg", "aardbeien", "frambozen", "edamame"],
}
# "Can't find it" in the shop: what else works in the same dish, best first. Same amount. The page itself leaves out what clashes
# with the person's diet or allergies, and warns when a swap adds an allergen. Never put pork, meat or fish as a swap for something without it:
# the build stops on that.
PORK=["rookworst","spekjes","hoh gehakt","hamblokjes","slavink","soepballetjes","speklappen","varkenshaas","karbonade","braadworst","hamplakjes","chorizo","bacon"]
ALT={
 "aardappelen":["krieltjes", "zoete aardappel"],
 "krieltjes":["aardappelen", "zoete aardappel"],
 "winterpeen":["pompoen", "knolselderij"],
 "uien":["rode ui", "sjalotten", "prei"],
 "rode ui":["uien", "sjalotten", "lente-ui"],
 "sjalotten":["uien", "rode ui"],
 "lente-ui":["prei", "rode ui"],
 "prei":["uien", "lente-ui"],
 "boerenkool":["spitskool", "andijvie"],
 "andijvie":["verse spinazie", "spitskool"],
 "verse spinazie":["spinazie", "andijvie", "paksoi"],
 "spinazie":["verse spinazie", "andijvie"],
 "wokgroente":["bamigroente", "spitskool", "paprika"],
 "bamigroente":["wokgroente", "spitskool"],
 "soepgroente":["prei", "winterpeen", "bleekselderij"],
 "paprika":["courgette", "tomaten"],
 "knolselderij":["bleekselderij", "winterpeen"],
 "bleekselderij":["knolselderij", "venkel"],
 "broccoli":["bloemkool", "sperziebonen"],
 "bloemkool":["broccoli", "spitskool"],
 "sperziebonen":["peultjes", "broccoli"],
 "peultjes":["sperziebonen", "edamame"],
 "edamame":["doperwten", "peultjes"],
 "ijsbergsla":["rucola", "komkommer"],
 "rucola":["verse spinazie", "ijsbergsla"],
 "witlof":["andijvie", "venkel"],
 "venkel":["bleekselderij", "witlof"],
 "champignons":["courgette", "aubergine"],
 "courgette":["aubergine", "paprika"],
 "aubergine":["courgette", "champignons"],
 "tomaten":["cherrytomaten", "tomatenblokjes"],
 "cherrytomaten":["tomaten"],
 "komkommer":["radijs", "ijsbergsla"],
 "radijs":["komkommer"],
 "pompoen":["zoete aardappel", "winterpeen"],
 "zoete aardappel":["pompoen", "aardappelen"],
 "spruitjes":["spitskool", "broccoli"],
 "spitskool":["paksoi", "boerenkool"],
 "paksoi":["spitskool", "verse spinazie"],
 "tauge":["spitskool", "peultjes"],
 "citroen":["limoen"],
 "limoen":["citroen"],
 "appels":["peer"],
 "peer":["appels"],
 "banaan":["peer", "appels"],
 "mandarijn":["sinaasappel", "kiwi"],
 "sinaasappel":["mandarijn", "kiwi"],
 "kiwi":["sinaasappel", "mandarijn"],
 "druiven":["appels", "mandarijn"],
 "blauwe bessen":["frambozen", "aardbeien"],
 "frambozen":["aardbeien", "blauwe bessen"],
 "aardbeien":["frambozen", "blauwe bessen"],
 "diepvries groente":["doperwten"],
 "doperwten":["diepvries groente", "edamame"],
 "stokbrood":["witte bollen", "pita"],
 "wraps":["pita", "naan"],
 "pita":["naan", "wraps"],
 "naan":["pita", "wraps"],
 "hamburgerbroodjes":["witte bollen", "pita"],
 "witte bollen":["hamburgerbroodjes", "stokbrood"],
 "volkorenbrood":["roggebrood", "knackebrod"],
 "roggebrood":["volkorenbrood", "knackebrod"],
 "knackebrod":["roggebrood", "rijstwafels"],
 "rijstwafels":["knackebrod"],
 "runderlappen":["rundergehakt"],
 "rundergehakt":["kipgehakt", "vegagehakt"],
 "hoh gehakt":["rundergehakt", "kipgehakt", "vegagehakt"],
 "kipgehakt":["rundergehakt", "vegagehakt"],
 "vegagehakt":["tempeh", "tofu"],
 "kipfilet":["kippendijen", "kalkoenfilet", "tofu"],
 "kippendijen":["kipfilet", "kalkoenfilet"],
 "kalkoenfilet":["kipfilet", "kippendijen"],
 "kipshoarma":["kippendijen", "kipfilet"],
 "drumsticks":["kippendijen", "kipfilet"],
 "spekjes":["hamblokjes", "bacon"],
 "bacon":["spekjes", "hamplakjes"],
 "hamblokjes":["hamplakjes", "spekjes"],
 "hamplakjes":["hamblokjes", "bacon"],
 "speklappen":["karbonade", "varkenshaas"],
 "karbonade":["speklappen", "varkenshaas"],
 "varkenshaas":["karbonade", "kipfilet"],
 "slavink":["braadworst", "hamburgers"],
 "braadworst":["slavink", "rookworst"],
 "rookworst":["braadworst"],
 "chorizo":["spekjes"],
 "hamburgers":["rundergehakt"],
 "biefstuk":["hamburgers"],
 "zalmfilet":["kabeljauw", "witvis"],
 "kabeljauw":["witvis", "zalmfilet"],
 "witvis":["kabeljauw", "zalmfilet"],
 "gerookte zalm":["haring"],
 "kibbeling":["vissticks", "witvis"],
 "vissticks":["kibbeling", "witvis"],
 "garnalen":["witvis", "kabeljauw"],
 "tofu":["tempeh", "kikkererwten"],
 "tempeh":["tofu", "vegagehakt"],
 "melk":["sojadrink"],
 "sojadrink":["melk"],
 "parmigiano":["goudse kaas", "geraspte kaas"],
 "geraspte kaas":["goudse kaas", "mozzarella"],
 "goudse kaas":["geraspte kaas"],
 "creme fraiche":["griekse yoghurt", "kookroom"],
 "kookroom":["creme fraiche", "slagroom"],
 "slagroom":["kookroom"],
 "griekse yoghurt":["yoghurt", "kwark"],
 "yoghurt":["griekse yoghurt", "kwark", "sojayoghurt"],
 "sojayoghurt":["yoghurt"],
 "kwark":["griekse yoghurt", "yoghurt"],
 "roomkaas":["creme fraiche", "geitenkaas"],
 "cottage cheese":["kwark", "roomkaas"],
 "mozzarella":["geraspte kaas", "goudse kaas"],
 "feta":["geitenkaas", "halloumi"],
 "geitenkaas":["feta", "roomkaas"],
 "halloumi":["feta", "tofu"],
 "gnocchi":["krieltjes", "penne"],
 "spaghetti":["tagliatelle", "volkoren pasta"],
 "tagliatelle":["spaghetti", "penne"],
 "penne":["fusilli", "macaroni"],
 "fusilli":["penne", "macaroni"],
 "macaroni":["penne", "fusilli"],
 "volkoren pasta":["penne", "spaghetti"],
 "rijst":["basmatirijst", "zilvervliesrijst"],
 "basmatirijst":["rijst", "zilvervliesrijst"],
 "zilvervliesrijst":["basmatirijst", "rijst"],
 "mie":["rijstnoedels", "spaghetti"],
 "rijstnoedels":["mie"],
 "couscous":["bulgur", "quinoa"],
 "bulgur":["couscous", "quinoa"],
 "quinoa":["couscous", "bulgur"],
 "tomatenblokjes":["passata", "tomaten"],
 "passata":["tomatenblokjes", "pastasaus"],
 "pastasaus":["passata", "tomatenblokjes"],
 "tomatenpuree":["passata"],
 "kidneybonen":["zwarte bonen", "witte bonen"],
 "zwarte bonen":["kidneybonen"],
 "witte bonen":["kikkererwten", "kidneybonen"],
 "kapucijners":["witte bonen", "kidneybonen"],
 "kikkererwten":["witte bonen", "groene linzen"],
 "rode linzen":["groene linzen"],
 "groene linzen":["rode linzen", "kikkererwten"],
 "mais":["doperwten"],
 "rode kool":["rode bieten"],
 "kappertjes":["olijven"],
 "olijven":["kappertjes"],
 "taco schelpen":["wraps", "tortillachips"],
 "tortillachips":["taco schelpen"],
 "hummus":["kikkererwten"],
 "kippenbouillon":["bouillon"],
 "runderbouillon":["bouillon"],
 "olijfolie":["zonnebloemolie"],
 "zonnebloemolie":["olijfolie"],
 "ketjap":["sojasaus"],
 "sojasaus":["ketjap"],
 "honing":["stroop"],
 "stroop":["honing"],
 "pijnboompitten":["cashewnoten", "walnoten"],
 "cashewnoten":["walnoten", "amandelen"],
 "walnoten":["amandelen", "cashewnoten"],
 "amandelen":["walnoten", "cashewnoten"],
 "pompoenpitten":["sesamzaad"],
 "muesli":["havermout"],
 "havermout":["muesli"],
 "dadels":["rozijnen"],
 "rozijnen":["dadels"],
}
