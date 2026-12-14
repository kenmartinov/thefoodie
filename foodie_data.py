"""Ingredients, chosen products and recipes for thefoodie.nl.
Products are matched by exact name in the checkjebon price file.
Tuple: (exact product name, price when chosen, pack grams[, note])."""
ING=[
("aardappelen","Aardappelen (kruimig)",80,{"ahr":("AH Iets kruimige aardappel",3.99,3000),"ahb":("AH Biologisch Iets kruimige aardappelen",4.99,3000),"jr":("Jumbo Aardappelen Kruimig 3 kg",3.99,3000),"jb":("Jumbo Biologisch Aardappelen Kruimig 2,5 kg",4.65,2500)}),
("krieltjes","Krieltjes",80,{"ahr":("AH Krieltjes",1.09,500),"ahb":("AH Biologisch Krieltjes vastkokend",1.99,500),"jr":("Jumbo Krieltjes 500 g",1.09,500)}),
("winterpeen","Winterpeen / wortelen",38,{"ahr":("AH Winterpeen",1.05,1000),"ahb":("AH Biologisch Winterpeen",1.15,750),"jr":("Jumbo Wortelen 1 kg",1.39,1000),"jb":("Jumbo Biologische Wortelen 750 g",1.39,750)}),
("uien","Gele uien",36,{"ahr":("AH Gele uien",0.99,1000),"ahb":("AH Biologisch Gele uien",1.19,500),"jr":("Jumbo Gele Uien van Goede Aarde 1 kg",0.89,1000),"jb":("Jumbo Gele Uien Biologisch 500 g",0.89,500)}),
("runderlappen","Sukadelappen / braadlappen (for klapstuk)",150,{"ahr":("AH Sukadelap",11.89,700),"jr":("Jumbo Rund Magere Braadlappen 2 Stuks ca. 350 g",7.31,350)}),
("boter","Roomboter",740,{"ahr":("AH Roomboter ongezouten",2.99,250),"ahb":("AH Biologisch Roomboter ongezouten",3.59,250),"jr":("Jumbo Gezouten Roomboter 250 g",2.69,250),"jb":("Jumbo Biologisch Roomboter Gezouten 250 g",2.79,250)}),
("boerenkool","Boerenkool",42,{"ahr":("AH Boerenkool grootverpakking",2.19,500),"ahb":("AH Biologisch Boerenkool deelblokjes",1.25,450,"diepvries"),"jr":("Jumbo Boerenkool 450 g",1.09,450),"jb":("Jumbo Biologisch Boerenkool 450 g",1.29,450)}),
("rookworst","Rookworst",290,{"ahr":("AH Rookworst Gelders",1.35,275),"ahb":("AH Biologisch Rookworst",3.99,250),"jr":("Jumbo Gelderse Rookworst 375 g",3.95,375),"jb":("Jumbo Biologische Varkens Rookworst 250 g",3.99,250)}),
("melk","Halfvolle melk",46,{"ahr":("AH Halfvolle melk",1.79,1500),"ahb":("AH Biologisch Halfvolle melk",1.39,1000),"jr":("Halfvolle Melk 1 L",0.73,1000),"jb":("Jumbo Biologisch Halfvolle Melk 1 L",1.39,1000)}),
("spekjes","Spekblokjes / spekreepjes",300,{"ahr":("AH Mager spekblokjes",4.59,250),"ahb":("AH Biologisch Spekreepjes gerookt",4.99,200),"jr":("Spekreepjes Gerookt 300 g",3.29,300)}),
("spaghetti","Spaghetti",355,{"ahr":("AH Spaghetti vlugkokend",0.99,500),"ahb":("AH Biologisch Spaghetti",0.99,500),"jr":("Jumbo Spaghetti Vlugkokend 500 g",0.32,500,"waarschijnlijk aanbieding"),"jb":("Jumbo's Biologisch Half Volkoren Spaghetti 500 g",1.19,500,"half volkoren")}),
("rundergehakt","Rundergehakt",230,{"ahr":("AH Rundergehakt",6.49,500),"ahb":("AH Biologisch Rundergehakt",8.99,500),"jr":("Jumbo Rundergehakt 300 g",4.15,300),"jb":("Jumbo Biologisch Rundergehakt 300 g",5.99,300)}),
("tomatenblokjes","Tomatenblokjes (blik)",22,{"ahr":("AH Tomatenblokjes",0.59,400),"ahb":("AH Biologisch Tomatenblokjes",0.65,400),"jr":("Jumbo Tomatenblokjes 400 g",0.33,400),"jb":("Jumbo Biologisch Tomatenblokjes 400 g",0.59,400)}),
("knoflook","Knoflook",130,{"ahr":("AH Knoflook",1.29,100,"2 bollen, ca. 100 g"),"ahb":("AH Biologisch Knoflook",1.39,100),"jr":("Jumbo Knoflook 100 g",1.19,100),"jb":("Jumbo Biologische Knoflook 2 Stuks",1.49,100,"2 bollen, ca. 100 g")}),
("parmigiano","Parmigiano Reggiano",400,{"ahr":("AH Parmigiano reggiano",6.39,165),"ahb":("AH Biologisch Parmigiano reggiano",6.45,145),"jr":("Jumbo Parmigiano Reggiano Flakes 125 g",3.49,125),"jb":("Jumbo Biologisch Parmigiano Reggiano 125 g",3.99,125)}),
("rijst","Witte rijst",350,{"ahr":("AH Langgraan rijst",1.19,1000),"ahb":("AH Biologisch Witte rijst",1.09,500),"jr":("Jumbo Basmati Rijst Voordeelverpakking 1 kg",1.69,1000,"basmati"),"jb":("Jumbo Biologisch Zilvervliesrijst 400 g",1.05,400,"zilvervlies")}),
("kipfilet","Kipfilet",105,{"ahr":("AH Scharrel kipfilet 3 stuks",7.99,600),"ahb":("AH Biologisch Kipfilet 2 stuks",8.99,320),"jr":("Jumbo Kipfiletblokjes 600 g",7.91,600),"jb":("Jumbo Biologisch Kipfilet ca. 400g",11.80,400)}),
("eieren","Eieren (1 egg = 60 g)",135,{"ahr":("AH Scharreleieren",3.19,720),"ahb":("AH Biologisch Eieren S M L",4.39,600),"jr":("Scharreleieren 12 Stuks",3.39,720),"jb":("Jumbo Biologisch Witte Eieren 6 Stuks",2.79,360)}),
("wokgroente","Nasi- / wokgroente",30,{"ahr":("AH Nasi groente",1.79,450),"jr":("Jumbo Wokgroenten Chinees 400 g",2.39,400)}),
("ketjap","Ketjap manis",270,{"ahr":("AH Ketjap manis",1.49,500),"jr":("Jumbo Manis Ketjap 250 ml",0.99,250)}),
("macaroni","Macaroni",355,{"ahr":("AH Macaroni",0.55,500),"ahb":("AH Biologisch Macaroni grande",0.85,500),"jr":("Jumbo Macaroni Vlugkokend 500 g",0.39,500),"jb":("Jumbo Biologisch Naturel Macaroni 500 g",0.99,500)}),
("hamblokjes","Hamblokjes",115,{"ahr":("AH Hamblokjes",3.99,250),"ahb":("AH Biologisch Achterham",3.39,100,"plakken, zelf snijden"),"jr":("Jumbo Gekookte Hamblokjes 2 x 125 g",3.95,250),"jb":("Jumbo Biologisch Gegrilde Slagers Achterham ca. 100 g",3.55,100,"plakken, zelf snijden")}),
("geraspte kaas","Geraspte kaas (Goudse)",365,{"ahr":("De Zaanse Hoeve Mild 45+ geraspt",2.39,200),"ahb":("AH Biologisch Belegen 50+ stuk",7.93,405,"stuk, zelf raspen"),"jr":("Jumbo Geraspte Kaas Jong 48+ 175 g",3.39,175),"jb":("Jumbo Biologisch Kaas 50+ Jong ca. 450 g",7.51,450,"stuk, zelf raspen")}),
("tomatenpuree","Tomatenpuree",85,{"ahr":("AH Tomatenpuree",0.65,140),"ahb":("AH Biologisch Tomatenpuree",0.69,140),"jr":("Jumbo Tomatenpuree 4 x 140 g",2.15,560),"jb":("Jumbo Biologisch Tomatenpuree 140 g",0.69,140)}),
("paprika","Rode paprika (1 = 170 g, guess)",30,{"ahr":("AH Paprika rood",0.79,170),"ahb":("AH Biologisch Paprika rood",1.29,170),"jr":("Jumbo Paprika Rood",1.29,170),"jb":("Jumbo Rode Paprika Biologisch",1.49,170)}),
("spliterwten","Spliterwten (groen)",340,{"ahr":("Valle del sole Groene spliterwten",2.49,900),"jr":("Jumbo Gedroogde Spliterwten 500 g",1.99,500)}),
("prei","Prei (1 = 250 g, guess)",30,{"ahr":("AH Prei",0.55,250),"ahb":("AH Biologisch Prei",0.99,250),"jr":("Jumbo Prei",0.59,250),"jb":("Jumbo Biologisch Prei 1 Stuk",0.99,250)}),
("knolselderij","Knolselderij (1 = 700 g, guess)",25,{"ahr":("AH Knolselderij",1.49,700),"jb":("Jumbo Biologische Knolselderij 1ST",1.69,700)}),
("kokosmelk","Kokosmelk",190,{"ahr":("Valle del sole Romige kokosmelk",3.69,1000),"ahb":("AH Biologisch Kokosmelk",3.09,500),"jr":("Jumbo Kokosmelk 18% Vet 400 ml",2.35,400),"jb":("Jumbo Biologisch Romige Kokosmelk 400ML",2.45,400)}),
("kerrie","Kerriepoeder",330,{"ahr":("AH Kerrie gemalen",0.75,49),"jr":("Jumbo Kerrie Kruidig & Mild 32 g",1.99,32)}),
("bloem","Tarwebloem",345,{"ahr":("AH Tarwebloem",0.85,1000),"ahb":("AH Biologisch Tarwebloem",1.29,1000),"jr":("Tarwebloem 1 kg",0.85,1000),"jb":("Jumbo Biologisch Tarwebloem 1 kg",1.39,1000)}),
("stroop","Schenkstroop",300,{"ahr":("Van Gilse Schenkstroop",1.99,600),"jr":("Van Gilse de Originele Schenkstroop 600 g",1.99,600)}),
("kidneybonen","Kidneybonen (blik)",100,{"ahr":("AH Terra Kidneybonen",0.65,400),"ahb":("AH Terra Biologisch kidneybonen",0.99,360),"jr":("Hak Kidney Bonen 380 g",1.35,380)}),
("mais","Maiskorrels",80,{"ahr":("AH Maiskorrels fris en knapperig",1.19,340),"ahb":("AH Biologisch Maïskorrels",1.39,340),"jr":("Hak Mais 390 g",1.89,390),"jb":("Jumbo Biologische Maïs Korrels 400 g",1.49,400)}),
("zalmfilet","Zalmfilet",205,{"ahr":("AH Zalmfilet",4.59,250),"ahb":("AH Biologisch Zalmfilet",9.49,275),"jr":("Jumbo Zalmfilet met Huid 2 x 125 g",4.49,250),"jb":("Jumbo Biologische Zalmfilet met Huid 175 g",5.99,175)}),
("broccoli","Broccoli (1 = 500 g)",35,{"ahr":("AH Broccoli",1.05,500),"ahb":("AH Biologisch Broccoli",2.78,500),"jr":("Jumbo Broccoli 500 g",1.35,500),"jb":("Jumbo Biologische Broccoli",2.59,500)}),
("zuurkool","Zuurkool",20,{"ahb":("AH Biologisch Zuurkool naturel",0.74,520),"jr":("Jumbo Verse Zuurkool 500 g",1.79,500),"jb":("Jumbo Biologisch Zuurkool Naturel 520 g",1.09,520)}),
("andijvie","Andijvie (gesneden)",17,{"ahr":("AH Andijvie gesneden",1.79,400),"jr":("Jumbo Gesneden Andijvie 400 g",1.89,400)}),
("hoh gehakt","Half-om-half gehakt",250,{"ahr":("AH Half-om-half gehakt",5.29,500),"ahb":("AH Biologisch Half-om-half gehakt",4.59,300),"jr":("Jumbo Half-om-Half Gehakt Varken-Rund 500 g",4.59,500)}),
("sperziebonen","Sperziebonen",30,{"ahr":("AH Sperziebonen",2.25,500),"ahb":("AH Biologisch Sperziebonen",1.29,450),"jr":("Jumbo Gebroken Sperziebonen 200 g",0.99,200),"jb":("Jumbo Biologisch Hele Sperziebonen 450g",1.35,450)}),
("slavink","Slavink",280,{"ahr":("AH Slavink",2.49,200),"ahb":("AH Biologisch Slavink",3.99,200,"2 stuks, ca. 200 g"),"jr":("Jumbo Ambachtelijke Slavinken 2 Stuks",2.49,220),"jb":("Jumbo Slavink Biologisch 2 Stuks",3.99,200)}),
("mie","Mie nestjes",370,{"ahr":("AH Mie nestjes",1.19,500),"ahb":("AH Biologisch Mienestjes volkoren",1.39,450,"volkoren"),"jr":("Jumbo Original Mie Nestjes 500 g",1.19,500)}),
("bamigroente","Bamigroente",30,{"ahr":("AH Bami groente",1.79,450),"jr":("Jumbo Wokgroenten Chinees 400 g",2.39,400)}),
("soepgroente","Soepgroente",30,{"ahr":("AH Basis soepgroente",1.25,400),"jr":("Jumbo Soepgroente Basis 400 g",1.29,400)}),
("soepballetjes","Soepballetjes",220,{"ahr":("AH Rundersoepballetjes",3.75,250),"ahb":("AH Biologisch Rundersoepballetjes",4.49,250),"jr":("Jumbo Soepballetjes 200 g",1.19,200)}),
("bouillon","Groentebouillon (blokjes)",200,{"ahr":("AH Bouillon groente",0.59,120),"jr":("Jumbo groentebouillon blokjes 3 x 8 stuks",1.17,240,"24 blokjes, ca. 240 g"),"jb":("Jumbo Biologisch Groentebouillon 6 Stuks",0.59,60)}),
("stokbrood","Stokbrood",260,{"ahr":("AH Stokbrood bruin",1.39,300,"ca. 300 g"),"ahb":("AH Biologisch Robuust wit stokbrood",1.99,250),"jr":("Jumbo Frans Stokbrood Wit 220 g",1.39,220)}),
("creme fraiche","Crème fraîche",300,{"ahr":("AH Creme fraiche 30% vet",1.79,200),"ahb":("AH Biologisch Creme fraiche",1.65,125),"jr":("Crème Fraîche 200 g",0.95,200)}),
("kibbeling","Kibbeling",230,{"ahr":("AH Kibbeling",2.99,350),"jr":("Jumbo Kibbeling Krokant 300 g",2.82,300)}),
("friet","Ovenfriet",150,{"ahr":("AH Krokante friet",1.69,1000),"jr":("Jumbo Patat Frites 1kg",1.48,1000)}),
("ijsbergsla","IJsbergsla",14,{"ahr":("AH IJsbergsla",1.09,200),"jr":("Jumbo Gesneden IJsbergsla 200 g",1.19,200)}),
("rode linzen","Rode linzen",340,{"ahb":("AH Terra Biologisch rode linzen",1.99,500),"jr":("Jumbo Gedroogde Rode Linzen 500 g",1.59,500)}),
("spinazie","Bladspinazie (diepvries)",23,{"ahr":("AH Bladspinazie grof gesneden",1.15,450),"ahb":("AH Biologisch Bladspinazie deelblokjes",1.39,450),"jr":("Jumbo Bladspinazie 450 g",1.25,450)}),
("wraps","Tortilla wraps",300,{"ahr":("AH Tortilla naturel wraps medium 8 stuks",0.95,320)}),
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
]

BLURB={
"Zuurkoolstamppot met spek":"Zuur en hartig, met krokante spekjes.",
"Andijviestamppot met gehaktbal":"Frisse andijvie door de puree, met een zelfgedraaide gehaktbal.",
"Aardappelen, sperziebonen en slavink":"Het ouderwetse bord: aardappel, groente, vlees.",
"Bami goreng":"Mie met kip, groente en ketjap. Snel klaar.",
"Wraps met kip":"Kip, paprika en sla in een wrap. Iedereen vult zelf.",
"Ovenschotel met gehakt en aardappel":"In de oven en klaar. Met gesmolten kaas erover.",
"Groentesoep met balletjes":"Heldere soep met balletjes en stokbrood erbij.",
"Tomatensoep met brood":"Zelfgemaakte tomatensoep, romig met crème fraîche.",
"Kibbeling met friet":"Vrijdagavond, maar dan uit de oven.",
"Linzencurry":"Vegetarisch, romig en vullend, met rode linzen en spinazie.",
"Hutspot met klapstuk":"Peen, ui en aardappel gestampt, met mals gestoofd rundvlees.",
"Boerenkool met rookworst":"De wintertopper, met spekjes en een flinke rookworst.",
"Spaghetti bolognese":"Doordeweekse klassieker met rundergehakt en tomaat.",
"Nasi goreng":"Gebakken rijst met kip, groente en een gebakken ei.",
"Macaroni met ham en kaas":"Kindvriendelijk, snel en altijd op.",
"Erwtensoep":"Dikke snert met rookworst en spek. Als maaltijd.",
"Kip kerrie met rijst":"Romige kerrie met kokosmelk en paprika.",
"Pannenkoeken":"Goedkoopste avondeten van Nederland, met stroop.",
"Chili con carne":"Gehakt, bonen en mais, met rijst.",
"Zalm met broccoli en krieltjes":"Vis op tafel, met groente en gebakken krieltjes.",
}
SHOPS={"ah":"Albert Heijn","jumbo":"Jumbo","lidl":"Lidl","aldi":"Aldi"}
KEYS={"ah":("ahr","ahb"),"jumbo":("jr","jb"),"lidl":("lr","lb"),"aldi":("ar","ab")}

# Affiliate links. Leave empty until the sign-up is approved; the buttons then show "binnenkort".
AFF={"picnic":"","ah":""}

# Cooking steps, written for thefoodie.nl, matched to the ingredient lists above.
# name: (minutes, [steps])
STEPS={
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
"Serveer met stroop. Ook lekker met spekjes, appel of kaas erin."]),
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
}

# Lidl picks (prices via boodschaapje.nl in the checkjebon file). Merged into ING picks below.
LIDL={'aardappelen': {'lr': ('Aardappel vastkokend', 1.09, 1000), 'lb': ('Bio aardappel kruim', 2.95, 2000)}, 'krieltjes': {'lr': ('Mini-krieltjes', 0.99, 500)}, 'winterpeen': {'lr': ('Wortels', 1.29, 1000), 'lb': ('Biologische wortelen', 1.69, 1000)}, 'uien': {'lr': ('Uien geel 1kg', 0.89, 1000), 'lb': ('Biologische uien', 0.79, 500)}, 'runderlappen': {'lr': ('Sukadelappen', 11.07, 700)}, 'boter': {'lr': ('Roomboter gezouten', 2.15, 250), 'lb': ('Biologische roomboter', 3.19, 250)}, 'boerenkool': {'lr': ('Boerenkool', 1.99, 500)}, 'rookworst': {'lr': ('Gelderse rookworst', 1.33, 275)}, 'melk': {'lr': ('Verse halfvolle melk', 1.57, 2000), 'lb': ('Verse biologische halfvolle melk', 1.35, 1000)}, 'spekjes': {'lr': ('Magere spekblokjes', 2.89, 250), 'lb': ('Bio ontbijtspek', 2.49, 125, 'ontbijtspek, gewicht geschat')}, 'spaghetti': {'lr': ('Spaghetti HWG', 0.74, 1000), 'lb': ('Bio spaghetti', 0.97, 500)}, 'rundergehakt': {'lr': ('Rundergehakt 15%', 5.89, 500), 'lb': ('Biologisch rundergehakt', 3.95, 300)}, 'tomatenblokjes': {'lr': ('Tomatenblokjes', 0.65, 400, 'gewicht geschat'), 'lb': ('Bio tomatenblokjes', 0.58, 400)}, 'knoflook': {'lr': ('Knoflook', 1.49, 200), 'lb': ('Biologische knoflook', 1.39, 150)}, 'parmigiano': {'lr': ('Grana Padano', 3.39, 200, 'Grana Padano'), 'lb': ('Bio Parmigiano Regg.', 2.99, 125)}, 'rijst': {'lr': ('Rijst wit 1kg', 0.45, 1000), 'lb': ('Bio rijst XXL', 2.49, 1000, 'gewicht geschat')}, 'kipfilet': {'lr': ('Kipfilet', 8.99, 1000)}, 'eieren': {'lr': ('Scharreleieren 6 st', 1.59, 360), 'lb': ('Bio eieren 15stk XXL', 4.29, 900)}, 'wokgroente': {'lr': ('Nasi/bami groenten', 1.65, 450)}, 'ketjap': {'lr': ('Aziatische ketjap ma', 1.47, 500, 'gewicht geschat')}, 'macaroni': {'lr': ('Macaroni', 0.45, 500)}, 'hamblokjes': {'lr': ('Hamblokjes', 2.22, 300), 'lb': ('Bio achterham', 2.49, 100, 'plakken, gewicht geschat')}, 'geraspte kaas': {'lr': ('Geraspte kaas', 2.49, 200), 'lb': ('Bio geraspte kaas', 1.99, 150)}, 'tomatenpuree': {'lr': ('Tomatenpuree gecon.', 0.55, 140, 'gewicht geschat')}, 'paprika': {'lr': ('Paprika rood', 0.99, 170), 'lb': ('Bio paprika rood', 1.25, 170)}, 'spliterwten': {'lr': ('Groene spliterwten', 2.19, 900)}, 'prei': {'lr': ('Prei', 0.55, 250), 'lb': ('Bio prei', 0.89, 250)}, 'knolselderij': {'lr': ('Knolselderij', 1.29, 700), 'lb': ('Bio knolselderij', 1.59, 700)}, 'kokosmelk': {'lr': ('Kokosmelk', 2.19, 400), 'lb': ('Bio kokosmelk', 2.29, 425)}, 'kerrie': {'lr': ('Kerriekruiden', 0.53, 45)}, 'bloem': {'lr': ('Tarwebloem', 0.8, 1000, 'gewicht geschat'), 'lb': ('Biologische meel', 1.39, 1000)}, 'stroop': {'lr': ('Schenkstroop', 1.58, 500)}, 'kidneybonen': {'lr': ('Kidneybonen', 0.62, 390), 'lb': ('Bio kidneybonen', 0.94, 400, 'gewicht geschat')}, 'mais': {'lr': ('Mais extra zoet', 1.05, 299), 'lb': ('Bio maïs', 1.39, 340, 'gewicht geschat')}, 'zalmfilet': {'lr': ('Zalmfilet met huid', 5.79, 250), 'lb': ('Bio zalmflt met huid', 6.79, 250, 'gewicht geschat')}, 'broccoli': {'lr': ('Broccoliroosjes', 2.05, 400)}, 'zuurkool': {'lr': ('Naturel zuurkool', 0.51, 520), 'lb': ('Bio naturel zuurkool', 0.94, 520)}, 'andijvie': {'lr': ('Andijvie', 1.65, 400)}, 'hoh gehakt': {'lr': ('Gehakt half-om-half', 4.59, 500)}, 'sperziebonen': {'lr': ('Sperziebonen', 1.89, 500), 'lb': ('Bio sperziebonen', 1.99, 350)}, 'slavink': {'lr': ('Slavinken', 3.79, 400)}, 'mie': {'lr': ('Mienestjes', 1.17, 500)}, 'bamigroente': {'lr': ('Nasi/bami groenten', 1.65, 450)}, 'soepgroente': {'lr': ('Soepgroenten', 1.12, 250)}, 'soepballetjes': {'lr': ('Soepballetjes', 3.35, 250, 'gewicht geschat')}, 'bouillon': {'lr': ('Groentebouillonblokjes', 0.59, 120)}, 'stokbrood': {'lr': ('Frans stokbrood', 0.99, 400)}, 'creme fraiche': {'lr': ('Crème fraîche 30%', 0.94, 200)}, 'kibbeling': {'lr': ('Kibbeling MSC', 2.69, 300)}, 'friet': {'lr': ('Ovenfriet', 1.47, 1000)}, 'ijsbergsla': {'lr': ('IJsbergsla', 0.99, 346)}, 'rode linzen': {'lr': ('Rode linzen', 1.49, 500, 'gewicht geschat')}, 'spinazie': {'lr': ('Diepvriesspinazie', 1.09, 800), 'lb': ('Iglo bio spinazie', 1.99, 450)}, 'wraps': {'lr': ('Wraps naturel', 0.91, 320)}}
for _iid,_nm,_k,_picks in ING:
    _picks.update(LIDL.get(_iid,{}))

# Aldi picks (prices read from aldi.nl by aldi_prices.py). Same format as LIDL:
# ingredient id -> {"ar": regular, "ab": organic}, each (exact name, price, pack grams[, note])
ALDI={'aardappelen': {'ar': ('Kruimige aardappelen', 1.09, 1000), 'ab': ('Biologische vastkokende aardappelen', 2.95, 2000, 'vastkokend')}, 'krieltjes': {'ar': ('Mini krieltjes', 1.29, 700)}, 'winterpeen': {'ar': ('Wortels', 1.29, 1000)}, 'uien': {'ar': ('Gele uien', 0.89, 1000), 'ab': ('Biologische uien', 0.79, 500)}, 'runderlappen': {'ar': ('Sukadelappen', 7.19, 500, 'aanbieding')}, 'boter': {'ar': ('Roomboter', 0.99, 250), 'ab': ('Biologische roomboter', 2.59, 250)}, 'boerenkool': {'ar': ('Boerenkool fijn', 1.99, 500)}, 'rookworst': {'ar': ('Gelderse rookworst', 1.33, 275)}, 'melk': {'ar': ('Verse halfvolle melk', 1.55, 2000), 'ab': ('Biologisch houdbare halfvolle melk', 1.26, 1000, 'houdbaar')}, 'spekjes': {'ar': ('Spekreepjes', 2.13, 200)}, 'spaghetti': {'ar': ('Spaghetti', 0.39, 500)}, 'rundergehakt': {'ar': ('Rundergehakt', 10.45, 1000), 'ab': ('Biologisch rundergehakt', 5.69, 400)}, 'tomatenblokjes': {'ar': ('Tomatenblokjes', 0.39, 400)}, 'knoflook': {'ar': ('Knoflook', 0.99, 100, '2 bollen, gewicht geschat')}, 'parmigiano': {'ar': ('Parmigiano Reggiano', 2.89, 125)}, 'rijst': {'ar': ('Witte snelkook rijst', 0.59, 1000)}, 'kipfilet': {'ar': ('Scharrelkipfilet', 9.19, 800)}, 'eieren': {'ar': ('Scharreleieren', 3.29, 720, '12 stuks, gewicht geschat'), 'ab': ('Biologisch eieren', 2.31, 360, '6 stuks, gewicht geschat')}, 'wokgroente': {'ar': ('Nasi-bamigroenten', 1.79, 450)}, 'ketjap': {'ar': ('Ketjap manis', 1.48, 500)}, 'macaroni': {'ar': ('Macaroni', 0.65, 1000)}, 'hamblokjes': {'ar': ('Hamblokjes', 2.29, 300)}, 'geraspte kaas': {'ar': ('Goudse kaas mild 48+ geraspt', 1.99, 200)}, 'tomatenpuree': {'ar': ('4-pack tomatenpuree', 1.19, 280)}, 'paprika': {'ar': ('Rode paprika', 0.99, 170, 'gewicht geschat'), 'ab': ("Biologische paprika's", 2.49, 340, '2 stuks, gewicht geschat')}, 'spliterwten': {'ab': ('Biologische spliterwten', 1.99, 500)}, 'prei': {'ar': ('Prei', 0.55, 250, 'gewicht geschat')}, 'knolselderij': {'ar': ('Knolselderij', 1.49, 700, 'gewicht geschat')}, 'kokosmelk': {'ar': ('Kokosmelk', 1.29, 200)}, 'kerrie': {'ar': ('Kerrie', 0.59, 50)}, 'bloem': {'ar': ('Fijngemalen patentbloem', 0.8, 1000)}, 'stroop': {'ar': ('Schenkstroop', 1.58, 500)}, 'kidneybonen': {'ar': ('Rode kidneybonen', 0.66, 410)}, 'mais': {'ar': ('3-pack maïskorrels', 2.05, 450)}, 'zalmfilet': {'ar': ('Wilde zalmfilets', 5.29, 500, 'wilde zalm')}, 'broccoli': {'ar': ('Broccoli', 1.15, 500), 'ab': ('Biologische broccoli', 4.25, 750)}, 'zuurkool': {'ar': ('Zuurkool naturel', 0.51, 520)}, 'andijvie': {'ar': ('Gesneden andijvie', 1.79, 400)}, 'hoh gehakt': {'ar': ('Half om half gehakt ongekruid', 2.49, 300)}, 'sperziebonen': {'ar': ('Sperziebonen', 1.99, 500)}, 'slavink': {'ar': ('Slavinken', 3.65, 400)}, 'mie': {'ar': ('Mie nestjes', 1.18, 500)}, 'bamigroente': {'ar': ('Nasi-bamigroenten', 1.79, 450)}, 'soepgroente': {'ar': ('Soepgroenten basis', 1.15, 400)}, 'soepballetjes': {'ar': ('Soepballetjes', 3.39, 250)}, 'bouillon': {'ar': ('Bouillonblokjes groente', 0.54, 120)}, 'stokbrood': {'ar': ('Stokbrood', 0.99, 300, 'gewicht geschat')}, 'creme fraiche': {'ar': ('Crème fraîche', 0.95, 200)}, 'kibbeling': {'ar': ('Voorgebakken kibbeling', 4.27, 500)}, 'friet': {'ar': ('Oven en airfryer friet', 1.59, 1000)}, 'ijsbergsla': {'ar': ('IJsbergsla', 1.19, 200)}, 'rode linzen': {'ar': ('Linzen', 0.99, 400, 'soort niet vermeld')}, 'spinazie': {'ar': ('Spinazie', 1.19, 800), 'ab': ('Biologische gesneden bladspinazie', 2.29, 750)}, 'wraps': {'ar': ('Tortilla wraps naturel', 0.95, 370, '6 stuks')}}
for _iid,_nm,_k,_picks in ING:
    _picks.update(ALDI.get(_iid,{}))

# Photos per dinner (free licences from Wikimedia Commons). Files live in site/img/.
# name: {"file": "img/<slug>.jpg", "author": "...", "license": "CC BY-SA 4.0", "url": "<Commons file page>"}
IMG={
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
}
}
