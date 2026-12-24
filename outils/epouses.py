"""Actes des familles des épouses (décembre 2026). Même format que floquet.py, rangés dans la famille du mari.
W(x0,y0,largeur) remet en pixels de l'image entière des zones lues sur une découpe agrandie à 1650 px de large.
Une zone = [x début, y de la ligne d'écriture au début, x fin, y à la fin], ou une liste de points. Les images de la Somme ne doivent JAMAIS entrer ici."""
from floquet import MARIAGE,NAISS,DECES,AD
EP={}
def acte(famille,**k):EP.setdefault(famille,[]).append({'dossier':'/mnt/project-files/epouses/','personne':-1,'numeros':False,'strip':0,**k})
def W(x0,y0,larg):
    s=1650/larg
    q=lambda a,b:[round(x0+a/s),round(y0+b/s)]
    return lambda *zs:[[q(*p) for p in z] if isinstance(z[0],list) else q(z[0],z[1])+q(z[2],z[3]) for z in zs]
CHER="Archives départementales du Cher, Préveranges, "
COMPOSE='/mnt/project-files/site/outils/images-composees/'

# ---------- Auvity : Jean Dagois et Marie Rupon, parents de Catherine
a,b,c=W(1290,40,1210),W(1290,600,1210),W(1290,1100,1210)
acte('Auvity',id="dagois-rupon-1839",fichier="Mariage-Dagois-Rupon-1839",h=(23,8),cles=MARIAGE,nomEcrit="jean",
titre="Mariage de Jean Dagois et Marie Rupon",date="11 février 1839",lieu="Préveranges (Cher)",cadre=[1290,40,2480,1520],
resume="Ce sont les parents de Catherine Dagois, la mère des six frères Auvity. Marie est encore mineure, et elle a perdu ses deux parents : une assemblée de famille a dû l’autoriser à se marier.",
passages=[
("date","lieu","La date","L’an mil huit cent trente neuf le onze fevrier","Le 11 février 1839, à dix heures du matin.",a([255,35,1000,28])),
("jean","epoux","Le marié","Jean Dagois tisserand né en cette commune le onze Juillet mil huit cent quatorze","Jean Dagois, tisserand, 24 ans.",a([285,150,1480,132],[285,180,385,178])),
("pjean","parent","Ses parents","Charles Dagois propriétaire cultivateur et de Catherine Duplaix","Charles Dagois et Catherine Duplaix sont là, et ils sont d’accord. Le nom Duplaix reste à confirmer.",a([290,232,1290,222])),
("buze","lieu","Où ils vivent","au lieu de Buzé","Buzé, à Préveranges (lecture probable).",a([885,252,1190,250])),
("marie","epoux","La mariée","Marie Ripon sans profession demeurant à la brande de Saint Marien","Marie Rupon. Son nom est écrit Ripon ici, et Rupon à sa mort.",a([320,340,1455,330],[240,375,400,375])),
("michel","parent","Son père","défunt Michel Ripon vivant journalier","Michel Rupon, qui louait ses bras à la journée. Il est mort le 8 décembre 1838, deux mois avant le mariage.",a([1255,368,1500,365],[230,412,705,410])),
("retat","parent","Sa mère","défunte Marie Reytat","Marie Rétat, morte le 8 mars 1833. Marie Rupon avait environ 12 ans.",a([1290,440,1405,438],[230,480,500,480])),
("cotineau","temoin","Son curateur","assistée et autorisée de gilbert cotineau propriétaire cultivateur","Gilbert Cotineau parle au nom de la famille. Le conseil de famille l’a nommé quatre jours plus tôt, devant le juge de paix de Boussac.",a([385,585,1510,585],[235,615,560,618])),
("unis","lieu","Le oui","sont unis par le mariage","",b([560,555,1100,548])),
("pierre","temoin","L’oncle du marié","Pierre Dagois propriétaire cultivateur agé de cinquante ans","",b([345,665,1510,655])),
("louis","temoin","Le cousin de la mariée","Louis Ripon maçon agé de trente cinq ans","Cousin germain de Marie.",c([320,145,1200,135])),
("signer","doute","Personne ne signe","ont déclaré ne savoir signer","Seul le maire, Chambraud, signe l’acte.",c([270,425,1060,430]))],
lignes=["{date|L’an mil huit cent trente neuf le onze fevrier} à dix heures du matin, Pardevant nous françois auguste Chambraud maire officier de l’état civil de la commune de Préveranges département du Cher Sont comparus à la mairie de cette Commune",
"1° {jean|Jean Dagois tisserand né en cette commune le onze Juillet mil huit cent quatorze} (…) fils majeur de {pjean|Charles Dagois propriétaire cultivateur et de Catherine Duplaix} ici présents et consentants avec lesquels il demeure {buze|au lieu de Buzé} dite commune de Préveranges d’une part.",
"2° {marie|Marie Ripon sans profession demeurant à la brande de Saint Marien} commune du même nom (Creuse) fille mineure de {michel|défunt Michel Ripon vivant journalier} décédé en la dite commune de Saint Marien le huit décembre mil huit cent trente huit et de {retat|défunte Marie Reytat} décédée en la même Commune le huit mars mil huit cent trente trois (…)",
"la dite Marie Ripon {cotineau|assistée et autorisée de gilbert cotineau propriétaire cultivateur} (…) son curateur ad hoc nommé par délibération du conseil de famille (…) sous la présidence de Monsieur le juge de paix du canton de Boussac (Creuse) (…)",
"déclarons au nom de la loi que Jean Dagois et Marie Ripon {unis|sont unis par le mariage}",
"1° {pierre|Pierre Dagois propriétaire Cultivateur agé de Cinquante ans} (…) oncle de l’époux 2° Blaize Morand (…) ami des parties. 3° {louis|Louis Ripon maçon agé de trente cinq ans} (…) cousin Germain de l’Epouse 4° Pierre Lecoq maçon (…) voisin de l’Epouse.",
"Lecture faite du présent acte les parties et témoins {signer|ont déclaré ne savoir signer}."],
moderne="",
mots=[["Mineure","Avant 21 ans, une femme ne pouvait pas se marier sans accord."],["Conseil de famille","Des parents réunis devant un juge pour décider à la place des parents morts."],["Curateur ad hoc","La personne choisie pour une seule tâche : ici, donner l’accord au mariage."]],
apports=[["Prouvé","Les parents de Jean Dagois et ceux de Marie Rupon."],["Prouvé","Les dates de mort des deux parents de Marie."],["Probable","Les lectures « Buzé » et « Duplaix »."]],
source=CHER+"3E 3320, vue 256, acte 8.",lien="https://www.archives18.fr/ark:41383/s00512b7c736c158/512b7c73c4a35")

a=W(1290,650,1150)
acte('Auvity',id="marie-rupon-1873",fichier="Deces-Marie-Rupon-1873",h=(28,9),cles=DECES,nomEcrit="marie",
titre="Décès de Marie Rupon",date="20 juillet 1873",lieu="Préveranges (Cher)",cadre=[1290,650,2400,1580],
resume="Marie Rupon est la mère de Catherine Dagois. Elle meurt à 52 ans, un soir de juillet, à Villeneuve. L’acte redonne les noms de ses parents : c’est ce qui confirme son mariage de 1839.",
passages=[
("marie","epoux","La défunte","Rupon Marie née a St Marien (creuse)","",a([765,668,1550,660],[270,725,425,722])),
("parents","parent","Ses parents","fille des défunts Michel Rupon et Marie Rétat","Les mêmes noms qu’à son mariage, trente-quatre ans plus tôt.",a([460,728,1465,730],[300,795,500,795])),
("mari","parent","Son mari","épouse de Jean Dagois","",a([540,800,1130,800])),
("age","epoux","Son âge et son métier","cinquante deux ans, profession de cultivatrice","",a([425,858,750,856],[860,858,1310,856])),
("mort","lieu","Le moment","est décédé à Villeneuve le vingt du mois de juillet (…) à onze heures du soir","",a([290,942,1465,940],[290,985,480,985],[1190,985,1465,985],[290,1027,445,1027])),
("cousin","temoin","Un cousin","Dagois Jean cousin de la décédée","Un autre Jean Dagois, maçon, 58 ans.",a([330,410,1190,395])),
("beau","temoin","Un beau-frère","Aubrun Jean beau frère de la décédée","Tisserand, 49 ans, à Épiranges.",a([370,540,1250,528]))],
lignes=["L’AN MIL HUIT CENT SOIXANTE-TREIZE, le vingt deux du mois de juillet à onze heures du matin par-devant Nous, Jean Baptiste Ruchon Maire Officier de l’État Civil de la commune de préveranges (…)",
"1° {cousin|Dagois Jean cousin de la décédée} âgé de cinquante huit ans, profession de maçon (…) 2° {beau|Aubrun Jean beau frère de la décédée} âgé de quarante neuf ans, profession de tisserand demeurant à Epiranges en cette commune",
"Lesquels nous ont déclaré que {marie|Rupon Marie née a St Marien (creuse)} {parents|fille des défunts Michel Rupon et Marie Rétat} {mari|épouse de Jean Dagois} âgé de {age|cinquante deux ans, profession de cultivatrice} demeurant à Villeneuve en cette commune",
"{mort|est décédé à Villeneuve le vingt du mois de juillet mil huit cent soixante-treize, à onze heures du soir} (…) Et ont, lesdits témoins, après lecture à eux faite du présent acte, déclaré ne savoir signer."],
mots=[["Défunts","Déjà morts."]],apports=[["Prouvé","Marie Rupon est la fille de Michel Rupon et de Marie Rétat."]],
source=CHER+"3E 4513, vue 45, acte 22.",lien="https://www.archives18.fr/ark:41383/s00512b7c79764c9/512b7c7981a6d")

# ---------- Floquet : Étienne Geoffroy et Marie Berthomier, parents de Zélie
a,b=W(1390,130,1370),W(1390,1080,1370)
acte('Floquet',id="geoffroy-berthomier-1873",fichier="Mariage-Geoffroy-Berthomier-1873",h=(30,9),cles=MARIAGE,nomEcrit="etienne",
titre="Mariage d’Étienne Geoffroy et Marie Berthomier",date="15 avril 1873",lieu="Clugnat (Creuse)",cadre=[1395,130,2690,1975],
resume="Ce sont les parents de Zélie Geoffroy, la mère d’Ernestine et de Michel Floquet. Zélie naît cinq mois après la noce.",
passages=[
("date","lieu","La date","L’an mil huit cent soixante-treize et le quinze du mois d’Avril","Le 15 avril 1873, à midi.",a([410,92,1395,94])),
("etienne","epoux","Le marié","Etienne Géoffroy, maçon, agé de vingt huit ans","Né à Clugnat le 18 avril 1844. Il aura 29 ans trois jours plus tard.",a([828,250,1525,240],[383,292,430,291])),
("petienne","parent","Ses parents","Charles Géoffroy et de Jeanne Démaison","Charles Geoffroy et Jeanne Demaison, cultivateurs, présents à la noce.",a([668,362,1425,350])),
("lafaye","lieu","Leur village","a Lafaye chapon, commune de Clugnat","La Faye-Chapon.",a([380,442,1115,432])),
("marie","epoux","La mariée","Marie Berthomier, sans profession, agée de vingt deux ans","Née à Clugnat le 2 septembre 1851. Elle a en fait 21 ans : l’adjoint compte l’année commencée.",a([525,485,1535,455],[375,527,425,526])),
("pmarie","parent","Ses parents","Sebastien Berthomier, et de Léonarde Berthomier","Les deux parents portent le même nom. L’acte ne dit pas s’ils étaient cousins.",a([905,592,1310,588],[360,645,800,640])),
("courtioux","lieu","Leur village","au Courtioux, commune de Clugnat","Lecture probable.",a([790,678,1465,672])),
("contrat","temoin","Pas de contrat","qu’il n’a pas été fait de contrat de mariage","",b([510,295,1320,290])),
("oncle","temoin","L’oncle du marié","Démaison Etienne maçon, agé de quarante deux ans","Sans doute le frère de Jeanne Demaison. Le marié porte son prénom.",b([455,575,1395,560])),
("signe","epoux","Il sait écrire","geoffroy","",b([410,945,570,925]))],
lignes=["{date|L’an mil huit cent soixante-treize et le quinze du mois d’Avril} à l’heure du Midi par-devant nous Simon Jacquet Adjoint Délégué Officier de l’état civil de la commune de Clugnat (…) sont comparus",
"{etienne|Etienne Géoffroy, maçon, agé de Vingt huit ans}, né à Clugnat, le dix huit Avril mil huit cent quarante quatre (…) fils majeur de {petienne|Charles Géoffroy et de Jeanne Démaison} cultivateurs, ici présents et consentant demeurant ensemble {lafaye|a Lafaye chapon, commune de Clugnat} D’une part",
"Et {marie|Marie Berthomier, sans profession, agée de vingt deux ans}, née à Clugnat, le deux septembre mil huit cent cinquante un (…) fille majeure de {pmarie|Sebastien Berthomier, et de Léonarde Berthomier} cultivateurs, ici présents et consentant demeurant ensemble {courtioux|au Courtioux, Commune de Clugnat} D’autre part (…)",
"desquelles il résulte {contrat|qu’il n’a pas été fait de contrat de mariage} (…)",
"en présence des sieurs Jannet Jean, carrier, agé de cinquante deux ans, {oncle|Démaison Etienne maçon, agé de quarante deux ans}, demeurant séparément à Lafaye chapon (…) le premier cousin le second oncle de l’époux. Jamet Charles maçon, agé de vingt six ans, Vernaudon Jean, cultivateur (…)"],
signatures="{signe|geoffroy}, jannet, jamet, Vernaudon, Jacquet",
mots=[["Carrier","Il extrait la pierre."]],
apports=[["Prouvé","Les quatre grands-parents de Zélie Geoffroy."],["Prouvé","Étienne est maçon et sait signer."]],
source="Archives départementales de la Creuse, Clugnat, 4E77/15, vue 124, acte 17.",lien="https://archives.creuse.fr/ark:22575/s005b3667cd0ff15/5b3667cd434be")

# ---------- Rapinat : Pierre Guillot et Anne Mazurier, parents d'Anne Guillot
a,b=W(1400,140,1360),W(1400,980,1360)
acte('Rapinat',id="guillot-mazurier-1851",fichier="Mariage-Guillot-Mazurier-1851",h=(28,9),cles=MARIAGE,nomEcrit="pierre",
titre="Mariage de Pierre Guillot et Anne Mazurier",date="3 mars 1851",lieu="Saint-Dizier-les-Domaines (Creuse)",cadre=[1400,140,2670,1850],
resume="Ce sont les grands-parents maternels d’Yvonne Rapinat. Pierre est maçon, et orphelin. Anne n’a que sa mère : l’acte dit « de père inconnu ».",
passages=[
("date","lieu","La date","L’an mil huit cent cinquante-un, et le troisième jours, du mois de Mars","Le 3 mars 1851, à dix heures du matin.",a([405,102,1320,108])),
("pierre","epoux","Le marié","Guillot pierre maçon agé de vingt trois ans","Né le 16 juillet 1827. Il mourra en 1870 à Tantonville, en Lorraine, loin de chez lui.",a([800,262,1440,262])),
("louis","parent","Son père","feu Guillot Louis, cultivateur décédé le sept février Mil huit cent quarante neuf","Mort deux ans plus tôt.",a([715,378,1470,380],[355,418,775,420])),
("jeanne","parent","Sa mère","défunt Desjobert jeanne sa femme, décédé le deux avril Mil huit cent trente deux","Pierre avait 4 ans quand elle est morte.",a([1055,472,1475,480],[345,500,1145,520])),
("anne","epoux","La mariée","Mazuirier anne sans profession, agé de vingt deux ans","Née le 9 mai 1828.",a([410,600,1175,622])),
("marie","parent","Sa mère, seule","de père, inconnu et de Mazuirier Marie ici présente","Marie Mazurier a élevé sa fille sans mari. Elle est là, et elle donne son accord.",a([775,700,1505,735])),
("puimaury","lieu","Leur hameau","au même lieu de puimaury","Puimaury (lecture probable). Les mariés sont voisins.",a([970,758,1330,770])),
("contrat","temoin","Un contrat","un contrat de mariage (…) le quinze février dernier","Signé chez maître Gallard, notaire à Châtelus.",b([1010,235,1395,220],[820,262,1100,255])),
("oncle","temoin","Un oncle du marié","coulaudon jean cultivateur agé de trente neuf ans, oncle du côté maternelle","",b([775,450,1480,465],[390,490,725,496])),
("signe","doute","Pierre ne signe pas","à l’exception du sieur coulaudon et du future époux","Les autres témoins savent écrire, pas lui.",b([405,765,1235,785]))],
lignes=["{date|L’an mil huit cent cinquante-un, et le troisième jours, du mois de Mars}, à dix heures du Matin par-devant nous Jean Duchez, Maire (…)",
"sont comparus {pierre|Guillot pierre maçon agé de vingt trois ans} né en cette commune de St Diziers les Domaines, le seize juillet Mil huit cent vingt sept (…) fils majeur de {louis|feu Guillot Louis, cultivateur décédé le sept février Mil huit cent quarante neuf} (…) et de {jeanne|défunt Desjobert jeanne, sa femme, décédé le deux avril Mil huit cent trente deux} (…) d’une part,",
"et {anne|Mazuirier anne sans profession, agé de vingt deux ans}, né le neuf Mai Mil huit cent vingt huit (…) fille majeur {marie|de père, inconnu et de Mazuirier Marie ici présente} et consantante audit Mariage demeurant tous {puimaury|au même lieu de puimaury}, en cette même commune (…)",
"les parties et futurs époux, ont déclaré (…) qu’il a été passé {contrat|un contrat de mariage} entre les futurs époux, devant le notaire susnommé, {contrat|le quinze février dernier} (…)",
"en présence des sieurs Lauzanne Guillaume, cultivateur (…) voisin et ami de l’époux, et {oncle|coulaudon jean cultivateur agé de trente neuf ans, oncle du côté maternelle} de l’époux, et Jean Baptiste Lacoste (…) et Bouchonnet, maçon (…)",
"tous les témoins, {signe|à l’exception du sieur coulaudon et du future époux}, ont déclaré savoir signer"],
signatures="Bouchonnet, Lauzanne, Lacoste, Duchez",
mots=[["Feu, défunt","Déjà mort."],["De père inconnu","L’enfant est né hors mariage, et aucun homme ne l’a reconnu."]],
apports=[["Prouvé","Les parents de Pierre, et la mère d’Anne."],["Prouvé","Le métier de Pierre : maçon."],["Fin de piste","Le père d’Anne ne sera sans doute jamais connu par les registres."]],
source="Archives départementales de la Creuse, Saint-Dizier-les-Domaines, 4E209/9, vue 140, acte 5.",lien="https://archives.creuse.fr/_recherche-images/show/10336/image/100477/139/full/full/0/default.jpg")

# ---------- Beaujard : Barthélemy Jannot et Anne Aussanaire, parents de Marie Honorine
a,b=W(1380,110,1360),W(1380,1000,1360)
acte('Beaujard',id="jannot-aussanaire-1864",fichier="Mariage-Jannot-Aussanaire-1864",h=(27,8),cles=MARIAGE,nomEcrit="barth",
titre="Mariage de Barthélemy Jannot et Anne Aussanaire",date="25 avril 1864",lieu="Nouzerines (Creuse)",cadre=[1385,110,2650,1870],
resume="Ce sont les parents de Marie Honorine Jannot, la femme de Jacques Beaujard. Trois des quatre parents des mariés sont déjà morts : l’acte donne la date de chaque décès.",
passages=[
("date","lieu","La date","L’an mil huit cent soixante-quatre et le vingt cinq du mois d’avril","Le 25 avril 1864, à neuf heures du matin.",a([362,75,1280,62])),
("barth","epoux","Le marié","Barthélemy Jannot, né en cette commune le quatre juin mil huit cent trente cinq, propriétaire cultivateur","Il a 28 ans et cultive sa propre terre.",a([345,280,1475,265],[338,318,1285,300])),
("bois","lieu","Son hameau","Boischevron","Lecture probable.",a([575,355,830,345])),
("etienne","parent","Son père","feu étienne Jannot, décédé en cette commune le cinq octobre, mil huit cent cinquante huit","",a([335,402,1450,356],[333,440,1075,408])),
("thomas","parent","Sa mère","feue marie thomas, aussi décédée en cette commune le vingt quatre juillet mil huit cent quarante neuf","Barthélemy avait 14 ans.",a([1210,403,1465,390],[330,488,1495,420],[328,520,885,486])),
("anne","epoux","La mariée","anne aussannaire, sans profession, née en la commune de Bétête le douze juillet mil huit cent quarante","Anne Aussanaire, 23 ans.",a([960,480,1460,455],[325,555,1455,490],[325,592,755,558])),
("silvain","parent","Son père","feu silvain aussannaire, décédé en la commune de Bétête le dix septembre, mil huit cent cinquante","",a([545,632,1480,575],[315,682,1190,612])),
("darquet","parent","Sa mère","élisabeth Darquet, cultivatrice","La seule des quatre parents encore en vie. Elle est présente.",a([690,707,1170,685])),
("bracons","lieu","Leur hameau","au lieu des Bracons, commune de Bétête","",a([320,755,1035,722])),
("frere","temoin","Le frère du marié","Jean Baptiste Jannot, (…) frère à l’époux","Cultivateur, 33 ans.",b([785,525,1175,510],[870,582,1100,569])),
("oncle","temoin","L’oncle de la mariée","Jean Darques, (…) oncle à l’épouse","Le maire écrit « Darques », mais lui signe « Darquet ». C’est le seul témoin qui sait écrire.",b([945,652,1185,642],[735,725,1010,712])),
("signe","temoin","Sa signature","Darquet","",b([1045,1000,1180,995]))],
lignes=["{date|L’an mil huit cent soixante-quatre et le vingt cinq du mois d’avril} à neuf heures du matin par-devant nous pierre antoine Beaufils, maire Officier de l’état civil de la commune de nouzerines, canton de Boussac (…) sont comparus en notre maison commune",
"{barth|Barthélemy Jannot, né en cette commune le quatre juin, mil huit cent trente cinq, propriétaire cultivateur} demeurant au lieu du {bois|Boischevron}, en cette commune, fils majeur de {etienne|feu étienne Jannot, décédé en cette commune le cinq octobre, mil huit cent cinquante huit} et de {thomas|feue marie thomas, aussi décédée en cette commune le vingt quatre juillet, mil huit cent quarante neuf},",
"et {anne|anne aussannaire, sans profession, née en la commune de Bétête le douze juillet mil huit cent quarante} (…) fille majeure de {silvain|feu silvain aussannaire, décédé en la commune de Bétête le dix septembre, mil huit cent cinquante} (…) et de {darquet|élisabeth Darquet, cultivatrice} demeurant ensemble, {bracons|au lieu des Bracons, commune de Bétête}, et ici présente et consentante ; (…)",
"en présence des sieurs {frere|Jean Baptiste Jannot}, agé de trente trois ans (…) {frere|frère à l’époux} et de silvain gendreau, agé de soixante douze ans (…) oncle à l’époux et en présence de {oncle|Jean Darques}, agé de cinquante un ans (…) {oncle|oncle à l’épouse} et de françois Larigauderie (…) ami à l’épouse ;",
"ils ont déclaré ne savoir signer, excepté Jean Darques, qui a signé avec nous."],
signatures="{signe|Darquet}, Beaufils maire",
mots=[["Feu, feue","Déjà mort, déjà morte."]],
apports=[["Prouvé","Les quatre grands-parents de Marie Honorine Jannot, et la date de mort de trois d’entre eux."],["Probable","L’orthographe « Darquet », d’après la signature de l’oncle."]],
source="Archives départementales de la Creuse, Nouzerines, 4E170/9, vue 81, acte 7.",lien="https://archives.creuse.fr/_recherche-images/show/9714/image/99836/80/full/full/0/default.jpg")

# ---------- Volle : Henri Aimé et Julie Monteil, parents de Julie ; image assemblée (deux pages)
a,b,c,e=W(0,0,2020),W(0,1300,2020),W(2050,0,1960),W(2050,1300,1960)
ARD="Archives départementales de l’Ardèche, "
acte('Volle',id="aime-monteil-1877",dossier=COMPOSE,fichier="Mariage-Aime-Monteil-1877",h=(52,16),cles=MARIAGE,nomEcrit="henri",
titre="Mariage d’Henri Aimé et Julie Monteil",date="5 février 1877",lieu="Marcols (Ardèche)",cadre=[0,60,1950,2640],
resume="Ce sont les parents de Julie Aimé, la femme de Marius Volle. La mariée travaille la soie. Le jour de ses noces, on s’aperçoit que sa naissance n’a jamais été inscrite à la mairie : il a fallu un jugement.",
passages=[
("date","lieu","La date","L’an mil huit cent soixante-dix-sept, le cinq du mois de février à cinq heures du soir","Le 5 février 1877.",a([255,240,1115,250],[225,290,670,285],[740,297,1330,303])),
("henri","epoux","Le marié","Henri Aimé, profession de cultivateur, né le 13 juin 1855","Né à Saint-Genest-Lachamp. Il a 21 ans.",a([285,590,825,588],[210,640,765,632],[955,658,1460,660])),
("jean","parent","Son père","feu jean Pierre Aimé","Mort le 4 juillet 1864. Henri avait 9 ans.",a([710,755,1430,765])),
("jeanne","parent","Sa mère","Jeanne Chambonnet, profession de ménagère","Elle est là et donne son accord.",a([310,845,1270,850],[205,897,810,905])),
("julie","epoux","La mariée","Julie Victoire Monteil, profession de ouvrière en soie, née le 2 février 1857","Elle vient d’avoir 20 ans. Née à La Roche (lecture probable), à Mézilhac.",b([455,185,1240,198],[200,225,755,240],[945,238,1515,245])),
("jacques","parent","Son père","Jacques Monteil, profession de cultivateur","",b([810,345,1510,348],[200,378,825,385])),
("victoire","parent","Sa mère","Victoire Chaursabel","L’orthographe reste à confirmer.",b([335,430,1200,450])),
("oubli","doute","Une naissance oubliée","La future n’étant pas portée sur les registres de l’état civil, elle nous a fourni un jugement","Personne n’avait déclaré sa naissance. Le tribunal de Privas l’a établie par un jugement.",b([635,585,1500,612],[180,635,1470,662],[180,695,825,695])),
("contrat","temoin","Un contrat","Me Emile Blanchenay, notaire à St Pierreville, le 15 janvier 1877","Trois semaines avant la noce. Le nom du notaire est difficile à lire.",c([885,592,1390,590],[265,625,1220,630])),
("joseph","temoin","L’oncle de la mariée","Joseph Monteil (…) voiturier (…) oncle de l’épouse","Il conduit des attelages. Il a 52 ans.",e([370,212,965,215],[915,262,1335,262],[905,310,1475,305])),
("anselme","temoin","L’instituteur","Anselme Chambonnet, instituteur","Il porte le nom de la mère du marié, mais l’acte précise « non parent ».",e([430,365,1260,365],[925,418,1315,415])),
("signe","temoin","La signature de l’oncle","Monteil","De grosses lettres hésitantes, d’un homme qui écrivait rarement.",e([1100,690,1560,655]))],
lignes=["{date|L’an mil huit cent soixante-dix-sept, le cinq du mois de février à cinq heures du soir} par-devant nous soussigné Léon Salomon Colombier maire et Officier de l’état civil de la commune de Marcols (…) sont comparus publiquement et dans la maison commune :",
"1° {henri|Henri Aimé, profession de cultivateur, né le 13 juin 1855} à St Genest la Champ, domicilié à Marcols, fils majeur et légitime de {jean|feu jean Pierre Aimé} et de {jeanne|Jeanne Chambonnet, profession de ménagère} domiciliée à Marcols, ledit comparant ayant le consentement de sa mère ici présente, son père étant décédé à St Genest la Champ le quatre juillet mil huit cent soixante quatre (…)",
"2° Et {julie|Julie Victoire Monteil, profession de ouvrière en soie, née le 2 février 1857} à la Roche [?] commune de Mézilhac, domiciliée à Marcols, fille mineure et légitime de {jacques|Jacques Monteil, profession de cultivateur} domicilié à Marcols et de {victoire|Victoire Chaursabel} profession de ménagère (…)",
"{oubli|La future n’étant pas portée sur les registres de l’état civil, elle nous a fourni un jugement} sur requête extrait des minutes du greffe du tribunal civil de première instance séant à Privas (Ardèche) (…)",
"leur contrat a été reçu par {contrat|Me Emile Blanchenay [?], notaire à St Pierreville, le 15 janvier 1877} (…)",
"en présence des témoins ci-après : Louis Serre, (…) expert géomètre (…) Emmanuel Serre, (…) chapelier (…) {joseph|Joseph Monteil} âgé de cinquante deux ans, profession de {joseph|voiturier} domicilié à Marcols, {joseph|oncle de l’épouse}, et de {anselme|Anselme Chambonnet} âgé de vingt deux ans, profession d’{anselme|instituteur} domicilié à Marcols, non parent.",
"les témoins ont signé avec nous, à l’exception des parties qui ont déclaré ne savoir signer."],
signatures="Serre, E. Serre, {signe|Monteil}, Chambonnet, Salomon Colombier maire",
mots=[["Voiturier","Il transporte des marchandises avec une charrette."],["Jugement sur requête","Une décision du tribunal qui remplace l’acte manquant."],["Ménagère","Elle tient la maison."]],
apports=[["Prouvé","Les quatre grands-parents de Julie Aimé."],["Incertain","L’orthographe de « Chaursabel »."]],
source=ARD+"Marcols, NC 17102, vues 5 et 6, acte 3. Les deux pages sont mises côte à côte.",lien="https://archives.ardeche.fr/ark:/39673/vta3079af179e6069c4/daogrp/0/5")

a,b=W(2130,0,2040),W(2130,1400,2040)
acte('Volle',id="julie-aime-1878",fichier="Naissance-Julie-Aime-1878",h=(50,16),cles=NAISS,nomEcrit="julie",
titre="Naissance de Julie Aimé",date="11 mai 1878",lieu="Saint-Genest-Lachamp (Ardèche)",cadre=[2130,30,4090,2830],
resume="Julie est la femme de Marius Volle et la mère d’Élise. Elle naît dans un mas de montagne. Son mariage est ajouté en travers de la page, vingt ans plus tard.",
passages=[
("henri","parent","Le père","Aimé henri, âgé de vingt trois ans, profession de cultivateur","Henri Aimé vient lui-même à la mairie avec le bébé.",a([285,985,700,980],[245,1032,1245,1022])),
("mas","lieu","Où ils habitent","mas de Combe de mars commune de St Genest la champ","Lecture probable.",a([445,1080,1495,1070])),
("jour","lieu","La naissance","le jour précédent à cinq heures du soir","L’acte est du 12 mai, Julie est donc née le 11.",b([400,50,750,50],[960,42,1410,30])),
("mere","parent","La mère","Monteil julie victoire Mélanie (…) agée de vingt ans, ménagère","Vingt et un ans, en fait.",b([370,250,1255,240],[285,300,1300,285])),
("julie","epoux","L’enfant","julie Mélanie victoire","Les trois prénoms de sa mère, dans un autre ordre.",b([345,395,945,388])),
("mariage","lieu","Ajouté en marge","mariage à St Genest la champ le dix septembre 1898 avec Volle Marius Ernest","",a([[180,610],[700,30],[790,75],[330,600]])),
("signe","parent","La signature du père","aimé","L’année d’avant, à son mariage, l’acte disait qu’il ne savait pas signer.",b([400,970,630,945]))],
lignes=["L’an mil huit cent soixante-dix huit, le douze du mois de mai, à cinq heures du soir Par devant nous soussigné Soullier Ladreyt maire Officier de l’état civil de la commune de St Genest la champ (…) est comparu :",
"{henri|Aimé henri, âgé de vingt trois ans, profession de cultivateur} demeurant à {mas|mas de Combe de mars commune de St Genest la champ} lequel nous a présenté un enfant du sexe féminin né {jour|le jour précédent à cinq heures du soir} à dit mas de Combe de mars (…) enfant légitime de lui déclarant et de {mere|Monteil julie victoire Mélanie son épouse agée de vingt ans ménagère} à Combe de mars",
"auquel enfant le dit comparant a déclaré donner les prénoms de {julie|julie Mélanie victoire}",
"en présence de Carle [?] jean Pierre (…) cultivateur (…) et de Duplan jean Louis (…) cultivateur (…) le déclarant a signé avec nous et les témoins ont déclaré ne savoir signer.",
"En marge : La dénommée ci-contre a contracté {mariage|mariage à St Genest la champ le dix septembre 1898 avec Volle Marius Ernest}."],
signatures="{signe|aimé}, Soullier maire",
mots=[["Mas","Une ferme isolée, dans le sud de la France."]],
apports=[["Prouvé","Julie est la fille d’Henri Aimé et de Julie Monteil."]],
source=ARD+"Saint-Genest-Lachamp, NC 17103, vue 8, acte 14.",lien="https://archives.ardeche.fr/ark:/39673/vtaa8166bc2827f249b/daogrp/0/8")

# ---------- Velay : Marie Joséphine Pourchy
a=W(100,770,1130)
acte('Velay',id="marie-josephine-pourchy-1875",fichier="Naissance-Marie-Josephine-Pourchy-1875",h=(26,9),cles=NAISS,nomEcrit="mj",
titre="Naissance de Marie Joséphine Pourchy",date="24 août 1875",lieu="Veynes (Hautes-Alpes)",cadre=[100,770,1230,1690],
resume="Marie Joséphine est la femme de Jules Velay et la mère d’Auguste, de Paul et de Marius. Son père travaille au chemin de fer, comme plus tard son mari et son fils Auguste.",
passages=[
("date","lieu","La date de l’acte","L’an mil huit Cent Soixante quinze et le vingt cinq Août","L’acte est écrit le lendemain de la naissance.",a([430,128,1585,128],[410,170,535,170])),
("pere","parent","Le père","Pourchy Jean Auguste agé de trente quatre ans employé au chemin de fer","Jean Auguste Pourchy vient déclarer sa fille à la mairie.",a([895,325,1605,325],[415,380,1415,380])),
("ne","lieu","La naissance","né hier à une heure du matin dans sa maison située à Veynes","Le 24 août 1875.",a([1092,472,1620,472],[410,525,1255,525])),
("mere","parent","La mère","Thercide Uzel agée de vingt huit ans ménagère","Thercide Uzet. Son nom est écrit Uzel ici.",a([540,578,1620,578])),
("mj","epoux","L’enfant","Marie Joséphine","",a([1130,685,1535,685])),
("signe","parent","La signature du père","Pourchi","Il signe avec un i, l’acte l’écrit avec un y.",a([1255,1030,1490,1030]))],
lignes=["{date|L’an mil huit Cent Soixante quinze et le vingt cinq Août} à huit heures du matin par devant nous Casimir Bernard Maire (…) de Veynes (…) est comparu {pere|Pourchy Jean Auguste agé de trente quatre ans employé au chemin de fer} domicilié à Veynes,",
"lequel nous a présenté un enfant du sexe féminin qu’il nous a déclaré être {ne|né hier à une heure du matin dans sa maison située à Veynes}, de lui déclarant et de {mere|Thercide Uzel agée de vingt huit ans ménagère} domiciliée à Veynes, son épouse",
"auquel enfant il a déclaré donner les prénoms de {mj|Marie Joséphine}.",
"Les dites présentation et déclaration faites en présence des sieurs Pierre Platel agé de quarante trois ans et Auguste Court agé de trente sept ans tous les deux négociants domiciliés à Veynes. Et ont les témoins et le père de l’enfant signé avec nous (…)"],
signatures="{signe|Pourchi}, P. Platel, A. Court",
mots=[["Ménagère","Elle tient la maison."],["Négociant","Il fait du commerce."]],
apports=[["Prouvé","Marie Joséphine est la fille de Jean Auguste Pourchy et de Thercide Uzet."],["À chercher","Le mariage de ses parents, introuvable à Veynes de 1863 à 1882."]],
source="Archives départementales des Hautes-Alpes, Veynes, 2 E 184/16, vue 16, acte 51.",lien="https://archives.hautes-alpes.fr/ark:/23599/vtad0df56560f6f127a/daogrp/0/16")

# ---------- Lepreux : Angèle Lhermitte
a,b=W(0,1050,2070),W(2100,0,2000)
acte('Lepreux',id="angele-lhermitte-1886",dossier=COMPOSE,fichier="Naissance-Angele-Lhermitte-1886",h=(56,18),cles=NAISS,nomEcrit="angele",
titre="Naissance d’Angèle Lhermitte",date="14 janvier 1886",lieu="Vichel-Nanteuil (Aisne)",cadre=[0,0,2070,2950],
resume="Angèle est la femme de Louis Lepreux. Elle naît chez ses parents, dans un hameau de l’Aisne. Son mariage est ajouté dans la marge, vingt-deux ans plus tard.",
passages=[
("date","lieu","La date de l’acte","L’an mil huit cent quatre-vingt six, le quinzième jour du mois de janvier","Le 15 janvier 1886, le lendemain de la naissance.",a([650,190,1635,190],[500,260,1640,260])),
("pere","parent","Le père","Emile-Victor Lhermitte, âgé de quarante-sept ans, domestique","Émile Victor Lhermitte, qui travaille au service de quelqu’un d’autre.",a([810,755,1605,755],[500,830,1450,830])),
("ne","lieu","La naissance","né audit Vichel, hier quatorze janvier, à une heure du soir","Le 14 janvier 1886, à une heure de l’après-midi.",a([635,1045,1580,1045],[470,1110,1300,1110])),
("mere","parent","La mère","Angélique Prévost, âgée de quarante deux ans, sans profession","",a([640,1190,1650,1190],[485,1255,1170,1255])),
("angele","epoux","L’enfant","Angèle-Lucie","",a([1085,1395,1555,1395])),
("mariage","lieu","Ajouté en marge","20 janvier 1908 (…) Lepreux Louis Théodore","Son mariage avec Louis Lepreux, à Vichel-Nanteuil, écrit en travers de la page.",a([[64,845],[102,845],[102,1190],[64,1190]],[[180,570],[214,570],[214,1070],[180,1070]])),
("boivin","temoin","Un voisin","François Boivin, âgé de cinquante-quatre ans, manouvrier","",b([450,270,905,270])),
("guery","temoin","Un autre voisin","Florent Guéry, âgé de quarante-huit ans, cabaretier","Il tient le café du village.",b([1060,340,1475,340])),
("signe","parent","La signature du père","Lhermitte","",b([745,855,1040,855]))],
lignes=["{date|L’an mil huit cent quatre-vingt six, le quinzième jour du mois de janvier} à onze heures du matin. Pardevant nous Jean-Clovis Lorget, Maire et officier de l’état civil de la Commune de Nanteuil-sur-Ourcq et Vichel (…)",
"A comparu {pere|Emile-Victor Lhermitte, âgé de quarante-sept ans, domestique}, domicilié à Vichel, de cette commune, lequel nous a présenté un enfant du sexe féminin, {ne|né audit Vichel, hier quatorze janvier, à une heure du soir},",
"de lui (Déclarant) et de {mere|Angélique Prévost, âgée de quarante deux ans, sans profession}, son épouse, en sa demeure, auquel enfant il a été donné les prénoms de {angele|Angèle-Lucie}.",
"Le présent acte a été rédigé en présence de {boivin|François Boivin}, âgé de cinquante-quatre ans, manouvrier, et {guery|Florent Guéry}, âgé de quarante-huit ans, cabaretier, tous deux (…) voisins du père de l’enfant, et ont les témoins et le comparant signé (…)",
"En marge : mariage à Vichel-Nanteuil le {mariage|20 janvier 1908 (…) Lepreux Louis Théodore}."],
signatures="{signe|Lhermitte}",
mots=[["Domestique","Il est employé dans une ferme ou une maison."],["Manouvrier","Il loue ses bras à la journée."],["Cabaretier","Il tient un café."]],
apports=[["Prouvé","Angèle est la fille d’Émile Victor Lhermitte et d’Angélique Prévost."],["Prouvé","La date et le lieu de son mariage avec Louis Lepreux."]],
source="Archives départementales de l’Aisne, Vichel, 1 E 881/2, vues 250 et 251, acte 1. Les deux pages sont mises côte à côte.",lien="https://archives.aisne.fr/ark:/63271/1809184.1880698/daogrp/0/250")

# ---------- Desjardins : la mère et les grands-parents de Marie Philomène Telle
a=W(500,1150,1400)
acte('Desjardins',id="marie-louise-philomene-1846",fichier="Naissance-Marie-Louise-Philomene-Thibauville-1846",h=(34,11),cles=NAISS,nomEcrit="mlp",
titre="Naissance de Marie Louise Philomène",date="26 avril 1846",lieu="Saint-Quentin (Aisne)",cadre=[500,1150,1900,2130],
resume="C’est très probablement la mère de Marie Philomène Telle. Elle naît à l’hôpital, avant le mariage de ses parents, et porte d’abord le nom de sa mère.",
passages=[
("date","lieu","La date de l’acte","vingt sept avril mil huit cent quarante six","Le lendemain de la naissance.",a([500,109,1505,130])),
("mere","parent","La mère","Marie Louise Franceline Thibeauville, festonneuse, agée de vingt un ans, née à Ham","Marie Louise Franceline Thibauville. Elle brode des bords de tissu. Elle a 20 ans en fait.",a([1010,418,1520,430],[285,458,1470,490])),
("rue","lieu","Où elle vit","demeurant à Saint Quentin, rue du Colombier","Le marié de septembre donnera la même rue.",a([275,512,1090,535])),
("ne","lieu","La naissance","à l’hôtel dieu de cette ville, hier à dix heures et demie du matin","L’hôtel-Dieu est l’hôpital de la ville.",a([275,573,1510,610],[280,630,410,632])),
("mlp","epoux","L’enfant","Marie Louise Philomène","",a([520,762,1235,780])),
("marge","doute","Pas de père nommé","Enfant nl","« Enfant naturel » : ses parents ne sont pas mariés. Ils se marient cinq mois plus tard.",a([20,285,240,288]))],
lignes=["Cejourd’hui {date|vingt sept avril mil huit cent quarante six}, à une heure après midi, pardevant nous Charles Lemaire, premier membre du conseil municipal (…) faisant les fonctions de maire de la ville de Saint Quentin, est comparu Antoine Victor Edouard Delanchy [?], préposé de l’hospice, agé de trente trois ans,",
"lequel nous a déclaré que {mere|Marie Louise Franceline Thibeauville, festonneuse, agée de vingt un ans, née à Ham}, {rue|demeurant à Saint Quentin, rue du Colombier}, est accouchée {ne|à l’hôtel dieu de cette ville, hier à dix heures et demie du matin}, d’un enfant qu’il nous a présenté (…) du sexe féminin,",
"auquel enfant il a donné pour prénoms ceux de {mlp|Marie Louise Philomène}. (…) en présence des sieurs César hyacinthe Cens [?], portier, agé de cinquante neuf ans, et Jean baptiste françois Joseph Gaudefroy (…) agé de soixante quatre ans (…)",
"En marge : Marie Louise Philomène Thibeauville, {marge|Enfant nl} [naturel]."],
mots=[["Festonneuse","Elle brode les bords des tissus, en petites vagues."],["Enfant naturel","Né de parents qui ne sont pas mariés."],["Hôtel-Dieu","L’ancien nom de l’hôpital."]],
apports=[["Prouvé","Une Marie Louise Philomène est née à Saint-Quentin en 1846, de Marie Louise Franceline Thibauville."],["Probable","C’est bien elle, et non sa sœur Marie Louise née à Ham en 1843, qui est la mère de Marie Philomène Telle. Les parents sont les mêmes."]],
source="Archives départementales de l’Aisne, Saint-Quentin, 5Mi1264, vue 75, acte 284.",lien="https://archives.aisne.fr/ark:/63271/vtaa07985379b5d3dba/daogrp/0/75")

a,b,c,d,e=W(0,0,1540),W(0,1050,1540),W(1570,0,1390),W(1570,1050,1390),W(2990,0,1530)
acte('Desjardins',id="telle-thibauville-1846",dossier=COMPOSE,fichier="Mariage-Telle-Thibauville-1846",h=(33,11),cles=MARIAGE,nomEcrit="pierre",
titre="Mariage de Pierre François Telle et Marie Louise Thibauville",date="15 septembre 1846",lieu="Saint-Quentin (Aisne)",cadre=[0,0,1530,2150],
resume="Un seul acte, et dix ancêtres d’un coup : les mariés, leurs parents et les quatre grands-parents du marié. Le couple en profite pour donner son nom à une petite fille de trois ans, née avant le mariage.",
passages=[
("date","lieu","La date","Aujourdhui quinze septembre mil huit cent quarante six","Le 15 septembre 1846, à dix heures du matin.",a([365,97,1530,128])),
("pierre","epoux","Le marié","pierre françois Telle, charetier, agé de vingt trois ans deux mois, né à fins","Il conduit une charrette. Il est né à Fins, dans la Somme, le 6 juillet 1823.",a([690,380,1475,398],[325,415,1480,452])),
("pere","parent","Son père","défunt pierre françois Telle décédé à Sorel (Somme) le cinq novembre mil huit cent trente deux","Son père portait les mêmes prénoms. Le marié avait 9 ans à sa mort.",a([605,643,1505,672],[300,690,1530,735],[280,748,410,752])),
("mere","parent","Sa mère","Josephine cunégonde Cazé sa femme décédée à Saint quentin, le trois octobre mil huit cent trente huit","Morte quand il avait 15 ans. Ailleurs dans l’acte, elle est appelée Philippine Cunégonde.",a([1065,770,1480,785],[285,803,1510,838],[285,852,820,868])),
("gparents","parent","Ses grands-parents Telle","françois Telle et Geneviève Solem","Morts à Fins en 1826 et en 1823.",a([780,918,1510,950])),
("cazes","parent","Ses grands-parents Cazé","fidel Cazé et marie magdeleine Robert","Morts à Sorel en 1825 et en 1832.",b([545,125,1415,160])),
("marie","epoux","La mariée","marie Louise Thibauville, festonneuse, agée de vingt un ans née à ham, le onze septembre mil huit cent vingt cinq","Elle a eu 21 ans quatre jours plus tôt.",b([530,335,1500,378],[270,372,1495,430],[270,428,360,432])),
("pthib","parent","Son père","pierre françois Thibauville décédé à ham le quatre juillet mil huit cent trente neuf","",b([985,575,1490,595],[260,605,1450,650])),
("herbaud","parent","Sa mère","marie augustine herbaud","Elle a 57 ans. Elle est là et donne son accord.",b([880,683,1390,705])),
("unis","lieu","Le oui","sont unis en mariage","",c([600,752,1225,752])),
("erreurs","doute","Des prénoms à corriger","c’est à tort et par erreur","Les vieux actes se trompaient sur les prénoms de ses parents. La famille et les témoins les corrigent.",c([1190,870,1645,872])),
("enfant","epoux","Leur petite fille","reconnaissent pour leur enfant (…) Marie Louise née à ham le premier Juillet mil huit cent quarante trois","Elle a trois ans. En se mariant, ses parents font d’elle leur fille légitime. L’acte ne dit rien de sa petite sœur, née cinq mois plus tôt.",d([365,832,1340,842],[1090,960,1550,962],[395,1015,1645,1025],[385,1075,1540,1082])),
("julien","temoin","Le frère du marié","sieur Julien Telle charretier âgé de vingt trois ans","Le même métier que son frère.",e([1215,287,1545,300],[330,312,1080,340])),
("signe","epoux","La signature de la mariée","Thibauville","Elle sait signer. Son mari et sa mère, non.",c([65,490,320,495]))],
lignes=["{date|Aujourdhui quinze septembre mil huit cent quarante six}, dix heures du matin, en l’hôtel de la mairie. Pardevant nous auguste quentin frédéric Gaved [?], avocat, second membre du Conseil municipal (…) faisant les fonctions de maire de la ville de Saint quentin (…)",
"Sont comparus, {pierre|pierre françois Telle, charetier, agé de vingt trois ans deux mois, né à fins} (Somme) le six Juillet mil huit cent vingt trois (…) domicilié à Saint quentin rue du Colombier",
"fils majeur de {pere|défunt pierre françois Telle décédé à Sorel (Somme) le cinq novembre mil huit cent trente deux} (…) et {mere|Josephine cunégonde Cazé sa femme décédée à Saint quentin, le trois octobre mil huit cent trente huit} (…)",
"petit fils de défunts {gparents|françois Telle et Geneviève Solem} sa femme, ses ayeux paternels, décédés au dit fins, les vingt un Janvier mil huit cent vingt six, et trois Janvier mil huit cent vingt trois (…)",
"et de défunts {cazes|fidel Cazé et marie magdeleine Robert}, sa femme, ses ayeux maternels, décédés à Sorel, les dix neuf août mil huit cent vingt cinq, et seize mai mil huit cent trente deux (…) d’une part,",
"et {marie|marie Louise Thibauville, festonneuse, agée de vingt un ans née à ham, le onze septembre mil huit cent vingt cinq} (…) résidant à Saint quentin, rue du Colombier, fille mineure de défunt {pthib|pierre françois Thibauville décédé à ham le quatre Juillet mil huit cent trente neuf} (…) et de {herbaud|marie augustine herbaud}, sa femme demeurant au dit ham agée de cinquante sept ans présente, et consentante, d’autre part (…)",
"déclarons au nom de la loi et publiquement, que le dit pierre françois Telle, et la dite marie Louise Thibauville, {unis|sont unis en mariage}.",
"les Epoux, la mère de l’épouse, et les témoins (…) nous ont déclaré, que {erreurs|c’est à tort et par erreur} (…) [suivent les prénoms corrigés, d’après le mariage des parents de l’époux] en date à Sorel, du dix sept février mil huit cent treize (…)",
"à l’instant les Epoux nous ont déclaré (…) qu’ils {enfant|reconnaissent pour leur enfant} procréé de leur fait, et entendent les légitimer par le présent {enfant|Marie Louise née à ham le premier Juillet mil huit cent quarante trois} (…)",
"en présence (…) du {julien|sieur Julien Telle charretier âgé de vingt trois ans} (…) son frère, et du sieur Jean Baptiste Commont, manouvrier (…) son ami. Et du côté de l’Epouse du sieur françois Besse, manouvrier (…) et du sieur (…) Drouard, couvreur (…) ses amis (…)",
"Et ont les Comparants et témoins (…) signé avec nous, à l’exception de l’Epoux, de la mère de l’Epouse et des témoins Telle et Besse qui ont déclaré ne le savoir (…)"],
signatures="{signe|Thibauville}, Commont, Drouard, Gaved [?]",
mots=[["Charretier","Il conduit une charrette tirée par des chevaux."],["Festonneuse","Elle brode les bords des tissus, en petites vagues."],["Légitimer","Donner à un enfant né avant le mariage les mêmes droits que les autres."]],
apports=[["Prouvé","Les parents de Pierre François Telle et ses quatre grands-parents."],["Prouvé","Les parents de Marie Louise Thibauville."],["Prouvé","Le mariage des parents Telle, le 17 février 1813 à Sorel."]],
source="Archives départementales de l’Aisne, Saint-Quentin, 5Mi1269, vues 149 et 150, acte 152. Les pages sont mises côte à côte.",lien="https://archives.aisne.fr/ark:/63271/vtad6eea1ca2567daaf/daogrp/0/149")
