"""12 actes Beaujard (Vijon, Pérassay, Préveranges, 1690-1830). Photos de sites de particuliers (36240, 36156, 180187.free.fr) :
publiées à la demande de Camille (28/12/2026), avec le site d'origine indiqué sur chaque page.
Coordonnées en pixels de l'image d'origine (1830 : montage des trois pages)."""
from pages import page,b,FE

A='/mnt/project-files/actes-beaujard/pages-entieres/'
M=A+'1665-Martin-BEAUJARD/';J=A+'1700-Jean-BEAUJARD/'
MONTAGE='/mnt/project-files/actes-beaujard/montages/mariage-beaujard-bebon-1830-montage.jpg'
VIJON='Vijon (Indre)';PERASSAY='Pérassay (Indre)'

def montage_1830():
    from PIL import Image
    import os
    if os.path.exists(MONTAGE):return
    os.makedirs(os.path.dirname(MONTAGE),exist_ok=True)
    g=A+'1794-Gabriel-BEAUJARD/Mariage-Beaujard-Bebon-1830-Part{}.jpg'
    c=Image.new('RGB',(1133,2190),'white')
    for i,(y0,y1,y) in enumerate([(960,1500,0),(40,1460,540),(30,260,1960)],1):
        c.paste(Image.open(g.format(i)).convert('RGB').crop((0,y0,1133,y1)),(0,y))
    c.save(MONTAGE,quality=92)

def C(fe,f,titre,resume,cadre,lieu,passages,lignes,**k):
    co,lien=FE[fe][7],FE[fe][9]
    page(fe,fe,f,titre,cadre,resume,passages,lignes,lieu=lieu,cote=f"{co} · photo : site {lien.split('/')[2]}",**k)

# ---------- Vijon : le frère de Martin, sa veuve et leurs enfants
C('mariage-jean-beaujard-beraud-1690-frere-martin',M+'Mariage-Jean-Beaujard-Beraud-1690(frere-Martin).jpg',
 'Jean, le frère de Martin, se marie',"À Vijon, le 30 mai 1690. Cinq lignes : les bans, les témoins et rien sur les parents.",[180,510,1080,720],VIJON,
 [('date','lieu','Le jour',"Le 30 mai 1690","Le curé écrit « an que dessus » : l'année est sur l'acte du dessus.",[b(215,545,1020,543,13)]),
  ('mari','epoux','Le marié',"Jean Beaujard","Frère de Martin, l'ancêtre de Camille.",[b(299,579,462,575,13)]),
  ('femme','epoux','La mariée',"Marie Brau, sans doute veuve","Les actes suivants écrivent Beraud.",[b(472,575,720,572,13)]),
  ('temoins','temoin','Les témoins',"Michel Pradat, sacristain, et un laboureur prénommé Jean","Aucun ne sait signer.",[b(520,634,1045,625,12),b(215,671,900,653,12)])],
 ["{date|Le trentiesme jour de may an que dessus a esté celebré le mariage}",
  "d’entre {mari|Jean Beaujard}, et {femme|marie brau vefve} appres y avoir observés les choses nessessaires, et les ceremonies de nostre mere ste eglise par moy curé soubsigné",
  "{temoins|en presance de michel pradat sacristain, et de Jean […] laboureur qui ont declaré ne sçavoir signer} de ce enquis."],
 apports=[['Lu',"La date et les deux noms."],['Lecture incertaine',"Le nom de la mariée et le mot « vefve » (veuve)."]])

C('naissance-martin-beaujard-1696-neveu-martin-parrain-martin',M+'Naissance-Martin-Beaujard-1696(neveu-Martin,parrain-Martin).jpg',
 "L'ancêtre Martin parrain de son neveu","Le 18 août 1696, Jean et Marie font baptiser un fils. Le parrain, qui lui donne son prénom, est Martin Beaujard.",[220,300,1080,490],VIJON,
 [('date','lieu','Le jour',"Le 18 août 1696","Le mois est donné par l'acte du dessus.",[b(235,330,940,335,13)]),
  ('enfant','epoux','Le baptisé',"Martin, fils de Jean Beaujard et de Marie Brau (ou Briau)","Le curé écrit « Beaughar » : le gh se prononce j.",[b(955,335,1066,338,13),b(235,359,1066,368,13)]),
  ('parrain','parent','Le parrain',"Martin Beaujard, laboureur, de Bussière","L'ancêtre de Camille.",[b(553,393,1066,405,13),b(235,400,500,408,12)]),
  ('marraine','temoin','La marraine',"Jeanne de Bordes, femme de Pierre La Chaume","",[b(690,425,1040,441,13),b(235,448,600,455,12)])],
 ["{date|Le dixhuictiesme jour du susdit mois audit an} a esté baptisé {enfant|Martin Beaughar fils legitime de Jean Beaughar et de marie brau}, par moy curé soubsigné.",
  "Son parrain a esté {parrain|Martin Beaughar, laboureur, habitant de la paroisse de Bussière}, marraine {marraine|Jeanne de Bordes femme de pierre La Chaume}, qui n’ont sceu signer."],
 apports=[['Lu',"Le baptême et le parrain."],['Recoupé',"À sa mort en 1719, Martin a environ 22 ans : cela colle."],['Lecture incertaine',"Le nom de la mère et la paroisse du parrain."]])

C('naissance-jeanne-beaujard-1701-fille-gabriel-frere-martin',M+'Naissance-Jeanne-Beaujard-1701(fille-Gabriel-frere-Martin).jpg',
 'Jeanne, fille de Gabriel',"Le 24 septembre 1701, un autre frère de Martin vient de Bussière faire baptiser sa fille à Vijon.",[90,700,1050,1000],VIJON,
 [('date','lieu','Le jour',"Le 24 septembre 1701","",[b(245,752,1040,733,14),b(245,795,375,792,13)]),
  ('enfant','epoux','La baptisée',"Jeanne Beaujard","",[b(623,781,843,775,14)]),
  ('parents','parent','Ses parents',"Gabriel Beaujard et Jeanne Perrot, de Bussière-Saint-Georges","Gabriel est un frère de Martin (mariage de 1721 : « oncles paternels »).",[b(229,835,520,826,14),b(520,826,745,818,14),b(229,872,525,865,14)]),
  ('parrains','temoin','Le parrain et la marraine',"Étienne Beaujard et Jeanne Martin, de Bussière","",[b(229,904,1018,888,14),b(229,940,780,930,13)])],
 ["{date|L’an mil sept cens et un et le vingt quatriesme jour de septembre} a esté baptisée {enfant|Jeanne beaughar} fille legitime {parents|de gabriel beaughar et de Jeanne perrot habitans de la parroisse de Buxiere st george},",
  "par moy curé de Vijon soubsigné. {parrains|Son parrein a esté estienne beaughar, sa marreine Jeanne martin habitans de ladite parroisse de buxiere} qui ont declaré ne sçavoir signer enquis."],
 apports=[['Lu',"Tout l'acte."]])

C('deces-martin-beaujard-1719-neveu-martin',M+'Deces-Martin-Beaujard-1719(neveu-Martin).jpg',
 'Martin meurt à vingt-deux ans',"Le filleul de 1696 est enterré à Vijon le 16 avril 1719. L'acte nomme sa mère et un oncle de chaque côté.",[110,780,1055,1090],VIJON,
 [('date','lieu','Le jour',"Le 16 avril 1719","",[b(150,825,1040,789,16)]),
  ('mort','epoux','Le défunt',"Martin Beaujard, environ 22 ans","Fils de Jean, filleul de l'ancêtre Martin.",[b(394,860,689,850,17),b(150,910,330,906,16)]),
  ('mere','parent','Sa mère',"Marie Beraud","La mariée de 1690.",[b(922,925,1035,920,16),b(150,998,315,990,17)]),
  ('oncle1','temoin','Ses oncles',"Gabriel Beraud du côté maternel, Étienne Beaujard du côté paternel","Étienne est donc un frère de Jean et de Martin.",[b(382,990,1035,955,17),b(151,1029,676,1010,17)])],
 ["{date|L’an mil sept cens dixneuf et le seiziesme avril} a esté inhumé {mort|martin Beaujard aagé d’entour vingt deux ans}, dans le cemetiere de cette parroisse où nous avons conduit son corps,",
  "en presance de {mere|marie Beraud sa mere}, de {oncle1|gabriel Beraud son oncle maternel, d’estienne beaujard son oncle paternel}, et de plusieurs autres, qui ont declaré ne sçavoir signer enquis."],
 apports=[['Lu',"Tout l'acte."],['Recoupé',"L'âge colle avec le baptême de 1696."]])

C('mariage-agathe-beaujard-floquet-1721-niece-martin',M+'Mariage-Agathe-Beaujard-Floquet-1721(niece-Martin).jpg',
 'Agathe Beaujard épouse un Floquet',"Le 18 février 1721, la fille de Jean épouse François Floquet, veuf. Trois oncles l'accompagnent, dont l'ancêtre Martin.",[110,840,1055,1050],VIJON,
 [('date','lieu','Le jour',"Le 18 février 1721","La ligne du dessus est un faux départ du curé.",[b(120,860,900,864,13)]),
  ('mari','epoux','Le marié',"François Floquet, veuf de Sevère Bourlaud, du Vigoulant","Un Floquet : le lien avec la branche Floquet de Camille n'est pas établi.",[b(905,864,1045,866,13),b(120,893,720,887,13)]),
  ('femme','epoux','La mariée',"Agathe Beaujard","",[b(120,929,322,927,13)]),
  ('parents','parent','Ses parents',"Jean Beaujard, mort, et Marie Beraud, présente","",[b(330,927,1045,918,13),b(120,965,800,958,13)]),
  ('oncles','temoin','Ses oncles',"Gabriel, Martin et Antoine Beaujard, frères de son père","La preuve que Jean, Martin, Gabriel et Antoine sont frères.",[b(920,956,1045,954,13),b(120,1004,760,993,13)])],
 ["{date|Et le dixhuitiesme fevrier a esté celebré le mariage} d’entre {mari|francois floquet veuf de severe bourlaud, parroisse du Vigoulant}, avec {femme|agathe Beaujard} {parents|fille de deffunt Jean Beaujard et de marie Beraud de cette parroisse, en presance de ladite marie Beraud sa mere},",
  "de {oncles|gabriel martin et antoine Beaujards ses oncles paternels} et autres qui ont declaré ne sçavoir signer enquis."],
 apports=[['Lu',"Le mariage, les parents et les trois oncles."],['Lecture incertaine',"Le nom de la première femme de François."]])

# ---------- les enfants de Martin (frères et sœurs de Jean)
C('naissance-etienne-beaujard-1710-frere-jean',J+'Naissance-Etienne-Beaujard-1710(frere-Jean).jpg',
 'Le curé de Bussière est malade',"Le 28 janvier 1710, Martin fait baptiser son fils Étienne à Vijon. L'acte commence en bas à gauche et finit en haut à droite.",[100,120,1960,1450],VIJON,
 [('date','lieu','Le jour',"Le 28 janvier 1710","Le mois et l'année sont donnés par les actes du dessus.",[b(150,1320,930,1330,19)]),
  ('enfant','epoux','Le baptisé',"Étienne Beaujard","",[b(563,1365,842,1376,18)]),
  ('parents','parent','Ses parents',"Martin Beaujard et Jeanne Andraud, du village de La Brosse","Les ancêtres de Camille.",[b(850,1376,990,1382,18),b(160,1403,900,1424,19)]),
  ('maladie','lieu','Pourquoi à Vijon',"Le curé de Bussière-Saint-Georges était malade","Un détail rare dans un registre.",[b(1150,165,1760,232,18),b(1150,200,1810,265,18),b(1150,228,1300,245,16)]),
  ('parrains','temoin','Le parrain et la marraine',"Étienne Beaujard et Anne Demery","",[b(1320,245,1800,292,18),b(1150,260,1600,295,18)])],
 ["{date|Le vingt huictiesme du susdit mois a esté baptisé} par moy curé soubsigné {enfant|estienne beaujard} {parents|fils de martin beaujar et de Jeanne Andraud habitans du village de la brosse} parroisse de buxiere st george,",
  "{maladie|qui a esté apporté icy à cause de la maladie du sieur curé dudit buxieres}. {parrains|Son parrein a esté estienne beaujar, sa marreine anne demery} qui ont declaré ne sçavoir signer enquis."],
 apports=[['Lu',"Le baptême, les parents, le village et la maladie du curé."],['Lecture incertaine',"Le nom de la marraine."]])

C('naissance-martin-beaujard-1722-frere-rene',A+'1734-Rene-BEAUJARD/Naissance-Martin-Beaujard-1722(frere-Rene).jpg',
 'Martin, premier petit-fils connu',"Le 26 septembre 1722, Jean et Françoise Merot font baptiser Martin à Vijon, le curé de Bussière étant absent.",[1150,455,1935,630],VIJON,
 [('date','lieu','Le jour',"Le 26 septembre 1722","",[b(1180,482,1865,504,13)]),
  ('enfant','epoux','Le baptisé',"Martin Beaujard, frère aîné de René","",[b(1185,510,1465,518,13)]),
  ('parents','parent','Ses parents',"Jean Beaujard et Françoise Merot, de Bussière","Les ancêtres de Camille.",[b(1475,518,1915,530,13),b(1180,537,1645,549,13)]),
  ('parrains','temoin','Le parrain et la marraine',"Martin Beaujard et Silvaine Beaujard","Sans doute le grand-père et une tante de l'enfant.",[b(1420,572,1880,586,13),b(1180,593,1470,597,13)])],
 ["{date|L’an mil sept cens vingt deux et le vingt six septembre} a esté {enfant|baptisé Martin Beaujar} {parents|fils legitime de Jean Beaujar et de francoise merot habitans de la parroisse de Buxiere}, en l’absance du sieur curé,",
  "par moy curé de Vijon soubsigné. {parrains|Son parrein a esté Martin Beaujar et sa marreine Silvine Beaujar}, qui ont declaré ne sçavoir signer enquis."],
 apports=[['Lu',"Le baptême et les parents."]])

C('mariage-gilbert-beaujard-riviere-1726-frere-jean',J+'Mariage-Gilbert-Beaujard-Riviere-1726(frere-Jean).jpg',
 'Gilbert se marie à Pérassay',"Le 25 novembre 1726, le curé de Pérassay marie trois couples le même jour. Gilbert est le troisième.",[90,1130,1095,1455],PERASSAY,
 [('date','lieu','Le jour',"Le 25 novembre 1726","« Le mesme jour » : la date est sur le premier mariage de la page.",[b(200,1161,720,1152,13)]),
  ('mari','epoux','Le marié',"Gilbert Beaujard, frère de Jean","",[b(980,1150,1060,1147,13),b(200,1192,300,1189,13)]),
  ('parents','parent','Ses parents',"Martin Beaujard et une « Jeanne Ricrot », de Bussière-Saint-Georges","Ailleurs la femme de Martin est Jeanne Andraud ou Gendraud.",[b(305,1189,745,1178,13)]),
  ('femme','epoux','La mariée',"Marie Rivière, fille de Blaise Rivière et de Jeanne Desbondans, morts","",[b(720,1204,1070,1190,13),b(200,1244,800,1225,13)]),
  ('temoins','temoin','Les témoins',"Silvain Boutet et Jean Jallerat, qui signent","",[b(200,1296,840,1269,13),b(400,1425,900,1400,25)])],
 ["{date|Et encore le mesme jour et an que dessus} a aussi esté celebré le mariage d’entre {mari|gilbert baujard} {parents|fils de martin baujard et de jeanne ricrot de la paroisse de buxieres saint george} diocese de limoges,",
  "avec {femme|marie rivieres fille de feu blaise rivieres et de feu jeanne desbondans} de cette paroisse de peyrassay, {temoins|en presence de silvain bouttet et jean jallerat qui ont signé}."],
 apports=[['Lu',"Le mariage et les parents des mariés."],['Douteux',"Le nom de la mère de Gilbert, lu « Ricrot »."]])

C('mariage-silvaine-beaujard-aclement-1727-soeur-jean',J+'Mariage-Silvaine-Beaujard-Aclement-1727(soeur-Jean).jpg',
 'Silvaine épouse Silvain Aclement',"En février 1727, la sœur de Jean se marie à son tour à Pérassay.",[30,40,1050,440],PERASSAY,
 [('date','lieu','Le jour',"Le 17 février 1727","La date est reprise de l'acte précédent, sur la page d'avant.",[b(100,96,500,82,13)]),
  ('mari','epoux','Le marié',"Silvain Aclement, fils de Pierre Aclement et de Marguerite Bertier, de Pérassay","",[b(500,113,1010,95,13),b(100,155,1010,130,13)]),
  ('femme','epoux','La mariée',"Silvaine Beaujard","",[b(90,188,350,180,13)]),
  ('parents','parent','Ses parents',"Martin Beaujard et Jeanne Andraud","Les ancêtres de Camille.",[b(360,180,1019,160,13)]),
  ('conge','temoin','La permission',"Le curé de Bussière a donné son accord le 16","La mariée dépend d'une autre paroisse : il faut ce « congé ».",[b(100,305,975,272,13),b(100,338,1000,305,13)])],
 ["{date|Et le mesme jour et an que dessus} apres les publications de bans et fiancailles faites a esté celebré le mariage d’entre {mari|silvain aclement fils de pierre aclement et de marguerite depuis bertier de la paroisse de peyrassay} d’une part",
  "avec {femme|silvaine baujard} {parents|fille de martin baujard et de jeanne andraud} de la paroisse de buxieres saint georges diocese de limoges d’autre part, […]",
  "{conge|veu le congé de monsieur le curé de buxieres saint georges signé Devallois en datte du seize du courant}."],
 apports=[['Lu',"Le mariage et les quatre parents."],['Lecture incertaine',"Le nom de la mère du marié."]])

C('mariage-magdeleine-beaujard-boubet-1738-soeur-jean',J+'Mariage-Magdeleine-Beaujard-Boubet-1738(soeur-Jean).jpg',
 'Magdeleine épouse un veuf',"Le 11 février 1738, Magdeleine Beaujard épouse Mathieu Boubet. Ses frères Jean, l'ancêtre, et Gilbert sont là.",[60,780,1080,1190],PERASSAY,
 [('date','lieu','Le jour',"Le 11 février 1738","",[b(130,800,1010,822,13)]),
  ('mari','epoux','Le marié',"Mathieu Boubet, laboureur à Garetz, veuf de Catherine Pasquet","",[b(520,864,1010,886,13),b(110,874,780,900,13)]),
  ('femme','epoux','La mariée',"Magdeleine Beaujard","",[b(305,898,511,906,13)]),
  ('parents','parent','Ses parents',"Martin Beaujard et Jeanne Andraud, au village de La Brosse","Les ancêtres de Camille.",[b(520,906,1010,927,13),b(110,926,800,956,13)]),
  ('boubet','temoin','Du côté du marié',"Claude Boubet son frère et Mathieu Fromentin son oncle","",[b(387,988,1000,1015,13),b(120,1004,800,1035,13)]),
  ('freres','temoin','Les deux frères',"Jean et Gilbert Beaujard, laboureurs à La Brosse","Jean est l'ancêtre de Camille.",[b(415,1045,950,1065,13),b(120,1062,900,1100,13),b(120,1089,330,1096,13)])],
 ["{date|L’an mil sept cent trente huit onze fevrier} apres les fiancailles et publications de bans faites en cette eglise paroissiale de puyrassay et en celle de buxieres saint georges a esté celebré le mariage de {mari|matthieu boubet laboureur veuf de deffunte catherine pasquet demeurant au village de garetz}",
  "et de {femme|magdeleine baujard} {parents|fille de martin baujard et de jeanne andraud aussi laboureur demeurant au village de la brosse}, […] en presence de {boubet|claude boubet frere dudit matthieu boubet et de matthieu fromentin oncle maternel dudit boubet},",
  "{freres|et de jean et gilbert baujard demeurans au village de la brosse freres de laditte magdeleine baujard} tous laboureurs."],
 apports=[['Lu',"Le mariage, les parents et les deux frères."],['Recoupé',"La Brosse, déjà au baptême d'Étienne en 1710."]])

C('deces-etienne-beaujard-1757-frere-jean',J+'Deces-Etienne-Beaujard-1757(frere-Jean).jpg',
 'La mort d’Étienne à Préveranges',"Le 22 janvier 1757, on enterre Étienne Beaujard. La page est pâle : plusieurs mots ne se lisent pas.",[1100,230,1950,445],'Préveranges (Cher)',
 [('date','lieu','Le jour',"Le 22 janvier 1757, mort la veille","",[b(1220,255,1880,272,13)]),
  ('mort','epoux','Le défunt',"Étienne Beaujard, environ 55 ans","",[b(1250,279,1455,283,12),b(1190,300,1350,304,12)]),
  ('femme','parent','Sa femme',"Françoise Chabridon","",[b(1360,306,1900,324,12)]),
  ('temoins','temoin','Les présents',"La veuve, Jean Beaujard, domestique, et un laboureur","",[b(1190,357,1900,376,13),b(1190,387,1900,400,13)])],
 ["{date|L’an mil sept cent cinquante sept le vingt deux janvier} le corps d’{mort|Étienne Beaujard […], décédé d’hier au village de […], âgé d’environ cinquante cinq ans}, {femme|époux de Françoise Chabridon}, a été inhumé au cimetière par moy curé soussigné",
  "en présence de {temoins|ladite Chabridon, de Jean Beaujard domestique […], d’Antoine […] laboureur de cette paroisse} qui ont déclaré ne savoir signer."],
 apports=[['Lu',"La date, les noms du défunt et de sa femme."],['Douteux',"À 55 ans, il serait né vers 1702 et non en 1710 : âge faux, ou un autre Étienne."],['Lecture incertaine',"Le village et les témoins."]])

# ---------- Gabriel se remarie (montage des trois pages)
montage_1830()
def p1(x0,l,x1,r,h=16): return b(x0,l-960,x1,r-960,h)
def p2(x0,l,x1,r,h=17): return b(x0-1133,l+500,x1-1133,r+500,h)
def p3(x0,l,x1,r,h=17): return b(x0-2266,l+1930,x1-2266,r+1930,h)
C('mariage-beaujard-bebon-1830',MONTAGE,
 'Gabriel se remarie',"Le 14 juin 1830 à Vijon, Gabriel Beaujard, veuf, épouse Anne Bebon. Les trois pages de l'acte sont mises bout à bout.",[0,0,1133,2190],VIJON,
 [('date','lieu','Le jour',"Le 14 juin 1830, à dix heures du matin","",[p1(360,985,1085,988),p1(360,1029,1085,1019)]),
  ('mari','epoux','Le marié',"Gabriel Beaujard, laboureur au Puy (Nouzerines), né à Bussière-Saint-Georges le 12 thermidor an II","Il est dit âgé de 39 ans ; né le 30 juillet 1794, il en a 35.",[p1(360,1139,1085,1119),p1(360,1180,1085,1155),p1(360,1208,1085,1183),p1(360,1248,1085,1229)]),
  ('parents','parent','Ses parents',"Étienne Beaujard et Marguerite Dussout, morts à Nouzerines","Les ancêtres de Camille.",[p1(700,1272,1085,1253),p1(360,1320,1085,1284)]),
  ('veuf','parent','Son premier mariage',"Veuf de Marie Bourdeau, morte à Nouzerines le 5 juillet 1825","Camille descend de ce premier lit, par Antoine.",[p1(700,1338,1085,1316),p1(360,1381,1085,1345),p1(360,1412,900,1388)]),
  ('femme','epoux','La mariée',"Anne Bebon, née à Saint-Priest (Cher) le 22 février 1792, domestique","",[p1(360,1439,1085,1410),p2(1460,129,2140,88),p2(1450,181,1900,135),p2(1900,150,2150,135)]),
  ('peref','parent','Ses parents',"Jean Bebon, présent, et Barbe Auclert, morte","",[p2(1440,260,2160,222),p2(1440,294,2150,253),p2(1440,336,2170,281)]),
  ('temoins','temoin','Les témoins',"Claude Paquet, beau-frère du marié, François Paquet, son neveu, Jean et Antoine Bebon, neveux de la mariée","Claude est le mari de Silvaine, sœur de Gabriel. François se marie le même matin avec une autre Anne Bebon.",[p2(1456,1250,2145,1243),p2(1456,1288,2145,1274),p2(1456,1329,2145,1312),p2(1456,1360,2145,1350),p2(1456,1377,2145,1374),p2(1456,1408,2145,1408),p3(2595,101,3300,87)])],
 ["{date|L’an mil huit cent trente le quatorzième jour du mois de juin à dix heures du matin}, pardevant nous maire de la commune de Vijon, sont comparus {mari|Gabriel Beaujard âgé de trente neuf ans né en la commune de Bussière Saint George (Creuze) le douze thermidor an deux de la République, laboureur demeurant au lieu du Puy commune de Nouzerines},",
  "{parents|fils des deffunts Étienne Beaujard et de Marguerite Dussout les deux décédés en ladite commune de Nouzerines}, {veuf|le veuf de feue Marie Bourdeaux décédée en ladite commune de Nouzerines le cinq juillet mil huit cent vingt cinq}, d’une part,",
  "et {femme|Anne Bebon âgée de trente huit ans née en la commune de Saint Priest département du Cher le vingt deux février mil sept cent quatre vingt douze, domestique} demeurant en la commune de Bussière Saint Georges, {peref|fille de Jean Bebon laboureur ci présent et consentant et de deffunte Barbe Auclert} d’autre part.",
  "En présence de {temoins|Claude Paquet laboureur âgé de quarante neuf ans beau frère du futur, de François Paquet âgé de vingt neuf ans neveu, de Jean et Antoine Bebon, l’un âgé de vingt six ans et l’autre de vingt deux ans, les deux neveux de la future}."],
 apports=[['Lu',"Tout l'acte, les dates de naissance et la date de la mort de Marie Bourdeau."],['Recoupé',"La naissance de 1794."],['Douteux',"L'âge de 39 ans."]])
