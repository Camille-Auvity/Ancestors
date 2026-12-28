"""Papiers Beaujard annotés (nuit du 28/12). Coordonnées en pixels de l'image du site (largeur 2000 sauf mention)."""
from pages import page,b,SI

def P(fe,titre,resume,cadre,passages,lignes,n=1,**k):
    page(fe,fe,SI+f'{fe}-{n}.jpg',titre,cadre,resume,passages,lignes,**k)

# ---------- les mères et les grands-mères : Ladet, Bord, Thomas, Bourdon, Aussanaire, Darquet, Gendreau
P('mariage-ladet-bord-1823','Barthélemy Ladet épouse Marie Bord',
 "Ils se marient à Boussac-Bourg le 10 février 1823. L'acte commence en bas à gauche et continue sur la page de droite.",[40,30,1930,1340],
 [('date','lieu','Le jour',"Le 10 février 1823, à neuf heures du matin, à Boussac-Bourg","",[b(392,1122,985,1136,18),b(355,1166,990,1180,18)]),
  ('mari','epoux','Le marié',"Barthélemy Ladet, domestique aux Chaumes, né le 21 thermidor an V (8 août 1797)","An V : la cinquième année du calendrier républicain.",[b(345,1224,950,1212,18),b(1330,228,1868,206,13),b(1255,268,1430,262,13)]),
  ('peremari','parent','Ses parents',"Jean Ladet, cultivateur au Montjouant (Nouzerines), et Gilberte Ladure, morte","La date de sa mort donnée dans l'acte, pluviôse an III, est impossible : son fils naît deux ans plus tard.",[b(1255,80,1860,66,15),b(1250,122,1865,108,15),b(1255,160,1865,138,15),b(1255,197,1877,170,15),b(1255,232,1325,229,13)]),
  ('femme','epoux','La mariée',"Marie Bord, née le 3 décembre 1805","Elle a dix-sept ans.",[b(1440,262,1855,246,14),b(1255,305,1413,298,14)]),
  ('perefemme','parent','Ses parents',"Jean Bord et Jeanne Savignat, colons à Fugères","Un colon cultive la terre d'un autre et partage la récolte avec lui.",[b(1420,298,1877,274,14),b(1255,343,1875,311,15),b(1255,387,1583,360,15)])],
 ["{date|L’an mil huit cent vingt trois et le dix février neuf heures du matin, devant nous maire officier de l’état civil de la commune de Boussac les Églises}, ont comparu {mari|Barthélemi Laddé, domestique au village des Chaumes}",
  "commune de Malleret, {peremari|fils de Jean Laddé ici présent et consentant, propriétaire cultivateur demeurant au village du Montjouant commune de Nouzerines, et de feue Gilberte Ladure}, {mari|ledit Barthelemi Laddé né le vingt un thermidor an cinq} d’une part ;",
  "et {femme|Marie Bord née le trois décembre mil huit cent cinq}, {perefemme|fille de Jean Bord et de Jeanne Savignat, ici présens et consentans, colons demeurant au village de Fugères en cette commune} d’autre part."],
 apports=[['Lu',"Les âges, les parents des deux mariés et leurs villages."],['Douteux',"La date de la mort de Gilberte Ladure."]])
P('mariage-thomas-bourdon-1772','Deux frères épousent deux sœurs',
 "Le 28 janvier 1772 à Nouzerines, Barthélemy Thomas et son frère Jean épousent Marie et Jeanne Bourdon. Le curé les marie tous les quatre dans le même acte.",[1025,640,2000,1070],
 [('date','lieu','Le jour',"Le 28 janvier 1772","C'est le premier acte du registre de l'année.",[b(1129,672,1830,687,15)]),
  ('jean','temoin','Le premier couple',"Jean Thomas, fils d'Antoine Thomas et de Jeanne Jannot, de La Chinaud","Jeanne Jannot est dite morte.",[b(1129,708,1857,712,14),b(1130,744,1863,738,14),b(1132,781,1520,773,14)]),
  ('jeanne','temoin','',"Jeanne Bourdon, fille de Joseph Bourdon et de Marguerite Du Carteron, du bourg de Malleret","",[b(1530,772,1866,763,14),b(1135,810,1876,791,14),b(1135,842,1400,836,13)]),
  ('barth','epoux','Le second couple',"Barthélemy Thomas, frère de Jean","Ce sont les ancêtres de Camille.",[b(1416,836,1850,823,13),b(1135,873,1620,857,13)]),
  ('marie','epoux','',"Marie Bourdon, sœur de Jeanne","",[b(1630,856,1876,845,13),b(1135,906,1645,890,14)])],
 ["{date|Le vingt huit janvier mil sept cens soixante douze} après les publications et les fiançailles de {jean|Jean Thomas laboureur fils d’Antoine Thomas et de défunte Jeanne Jannot du village de la Chinaud} de cette paroisse d’une part",
  "et de {jeanne|Jeanne Bourdon fille de défunt Joseph Bourdon et de Marguerite Du Carteron du bourg de Malleret} d’autre part ; et en outre de {barth|Barthélemy Thomas frère du susdit Jean Thomas} d’une part et de {marie|Marie Bourdon sœur de la susdite Jeanne Bourdon} d’autre part, […] j’ay procédé aux mariages des parties."],
 apports=[['Lu',"La double noce et les quatre filiations."],['Recoupé',"Le contrat du 16 janvier 1772, chez Me Peyrot : 200 livres de dot pour chacune des sœurs."]])
P('mariage-silvain-aussanaire-darquet-1829','Silvain Aussanaire épouse Élisabeth Darquet',
 "Le 6 octobre 1829 à Bétête, un couvreur de 34 ans épouse une jeune femme de Clugnat.",[1030,100,1960,710],
 [('date','lieu','Le jour',"Le 6 octobre 1829","",[b(1076,143,1867,110,10)]),
  ('mari','epoux','Le marié',"Silvain Aussanaire, couvreur aux Bracons, né le 12 nivôse an III (1er janvier 1795)","Le couvreur pose les toits, ici souvent en paille ou en tuiles.",[b(1290,172,1680,153,10),b(1076,199,1867,159,10)]),
  ('perem','parent','Ses parents',"Jean Aussanaire et Françoise Doizon","",[b(1322,205,1874,173,10)]),
  ('femme','epoux','La mariée',"Élisabeth Darquet, née à Clugnat le 22 pluviôse an XII (12 février 1804)","",[b(1064,249,1879,222,10),b(1067,267,1867,243,10),b(1067,286,1175,283,9)]),
  ('peref','parent','Ses parents',"Nicolas Darquet et Marie Bouchonnet, à La Faye (Nouzerines)","",[b(1185,283,1873,258,9),b(1064,301,1861,277,9),b(1064,320,1185,316,9)]),
  ('temoins','temoin','Les témoins',"Les deux pères, Silvain Tripier, parrain du marié, et Jean Cofin, beau-frère de la mariée, de Saint-Sauvier (Allier)","Jean Cofin est sans doute le mari d'une sœur d'Élisabeth.",[b(1560,478,1880,456,9),b(1050,518,1880,478,10),b(1050,540,1880,500,10),b(1050,561,1880,523,10),b(1050,581,1880,545,10),b(1050,598,1180,590,9)])],
 ["{date|L’an mil huit cent vingt neuf et le six octobre} à dix heures du matin […], sont comparus {mari|Silvain Aussanaire âgé de trente cinq ans né à Bétête le douze nivôse l’an trois de la république française, couvreur}, demeurant avec ses père et mère au lieu des Bracons, {perem|majeur fils de Jean Aussanaire et de Françoise Doizon},",
  "et {femme|Élisabeth Darquet âgée de vingt cinq ans, née à Clugnat le vingt deux pluviôse an douze}, demeurant avec ses père et mère au lieu de la Faye commune de Nouzerines, {peref|fille majeure de Nicolas Darquet et de Marie Bouchonnet}.",
  "En présence de {temoins|Jean Aussanaire père du futur, de Silvain Tripier, parrain du futur, de Nicolas Darquet père de la future et de Jean Cofin, beau-frère de la future, demeurant commune de Saint-Sauvier département de l’Allier}."],
 apports=[['Lu',"Les âges, les quatre parents et les villages."],['Lecture incertaine',"Les noms Tripier et Cofin."]])
P('deces-barthelemy-ladet-1848','La mort du maçon Barthélemy Ladet',
 "Barthélemy Ladet meurt au Montjoint le 8 mars 1848. Il a cinquante ans.",[30,960,1060,1340],
 [('date','lieu','La déclaration',"Le 9 mars 1848, à onze heures du matin","",[b(415,1013,1040,985,13),b(363,1037,520,1030,12)]),
  ('decl','temoin','Qui déclare',"Philippe Ladet, 52 ans, son frère, et un autre Philippe Ladet, 37 ans, son cousin","",[b(560,1070,1053,1044,11),b(363,1100,1046,1064,11),b(363,1126,1053,1085,11),b(363,1150,1053,1102,12),b(363,1170,620,1158,11)]),
  ('mort','epoux','Le défunt',"Barthélemy Ladet, 50 ans, maçon au Montjoint, mort le 8 mars","",[b(363,1188,1045,1146,11),b(363,1206,1053,1176,11)]),
  ('parents','parent','Ses parents et sa femme',"Fils de Jean Ladet et de Berthe Ladure, époux de Marie Bord","La mère est ici « Berthe » ; au mariage de 1823, « Gilberte ».",[b(363,1228,1053,1200,11),b(363,1249,520,1242,11)])],
 ["{date|L’an mil huit cent quarante huit, le neuf mars, à onze heures du matin}, {decl|sont comparus Philippe Ladet, âgé de cinquante deux ans, propriétaire cultivateur au Montaulard, frère au défunt, et autre Philippe Ladet, âgé de trente sept ans, cousin au défunt}, lesquels nous ont déclaré",
  "que le huit de ce mois à huit heures du matin, {mort|Barthélémy Ladet, âgé de cinquante ans, maçon, demeurant au lieu du Montjoint}, {parents|fils de feu Jean Ladet et de feue Berthe Ladure, époux de Marie Bord}, est décédé en sa maison."],
 apports=[['Lu',"La mort, le métier et les parents."]])
P('deces-marie-bord-1851','La mort de Marie Bord',
 "Trois ans après son mari, Marie Bord meurt au Montjoint. C'est son gendre Antoine Beaujard qui vient le déclarer.",[30,470,1040,880],
 [('date','lieu','La déclaration',"Le 9 juillet 1851, à quatre heures du soir","",[b(333,507,973,484,13),b(299,541,520,533,12)]),
  ('gendre','epoux','Le gendre',"Antoine Beaujard, 30 ans, cultivateur aux Guérins, et Mathieu Ladet, voisin","Antoine avait épousé Jeanne Ladet l'année d'avant.",[b(296,624,1040,587,13),b(296,655,1054,614,13),b(296,682,979,645,13),b(296,705,1000,672,13)]),
  ('mort','epoux','La défunte',"Marie Bord, 50 ans, sans profession, veuve de Barthélemy Ladet","Elle en a 45 d'après sa naissance.",[b(296,766,1020,726,13),b(296,790,1020,752,13)]),
  ('parents','parent','Ses parents',"Fille de feu Jean Bord et de feue Jeanne Savignat, née à Boussac-Bourg","",[b(296,816,1020,779,13),b(296,842,840,818,13)])],
 ["{date|L’an mil huit cent cinquante un, le neuf juillet à quatre heures du soir}, {gendre|sont comparus Antoine Beaujard, âgé de trente ans, cultivateur demeurant au lieu des Guérins, gendre à la défunte, et Mathieu Ladet, âgé de quarante ans, voisin},",
  "qui ont déclaré que le huit de ce mois à quatre heures du soir, {mort|Marie Bord, âgée de cinquante ans, sans profession, demeurant au lieu du Montjoint, veuve de Barthélemy Ladet}, {parents|fille de feu Jean Bord et de feue Jeanne Savignat, née en la commune de Boussac-Bourg}, est décédée en sa maison."],
 apports=[['Lu',"La mort, le gendre et les parents."]])
P('deces-pierre-cholin-1871','La mort de Pierre Cholin',
 "Pierre Cholin, père d'Anne, meurt aux Plats le 17 avril 1871, à 48 ans.",[1040,90,1960,540],
 [('date','lieu','La déclaration',"Le 18 avril 1871","",[b(1279,122,1834,120,12)]),
  ('decl','temoin','Qui déclare',"Jean Desbordes, 52 ans, son beau-frère, et Michel Cholin, 58 ans, son frère, de Saint-Silvain-Bas-le-Roc","Michel est un grand-oncle de Jacques : on ne le connaissait pas.",[b(1575,196,1905,190,11),b(1267,220,1905,212,11),b(1267,240,1905,232,11),b(1267,256,1905,250,10),b(1267,269,1520,264,9)]),
  ('mort','epoux','Le défunt',"Pierre Cholin, époux de Pétronille Desbordes, né à Saint-Marien, 48 ans, cultivateur aux Plats","",[b(1267,280,1885,276,11),b(1267,299,1885,294,11),b(1267,322,1885,318,12)]),
  ('parents','parent','Ses parents',"Fils de feu Ursin Cholin et de feue Anne Moizat (nom mal lisible)","",[b(1267,346,1885,342,12),b(1267,371,1620,367,12)])],
 ["{date|L’an mil huit cent soixante onze, le dix huit du mois d’avril} […] {decl|sont comparus Jean Desbordes, âgé de cinquante deux ans, cultivateur aux Plats, beau-frère au défunt, et Michel Cholin, âgé de cinquante huit ans, journalier commune de Saint-Silvain-Bas-le-Roc, frère au défunt},",
  "lesquels nous ont déclaré que {mort|Pierre Cholin, époux de Pétronille Desbordes, né à Saint-Marien, âgé de quarante huit ans, cultivateur, domicilié aux Plats}, {parents|fils de feu Ursin Cholin et de feue Anne Moizat}, est décédé le dix sept à dix heures du matin."],
 apports=[['Lu',"La mort, le frère et le beau-frère."],['Lecture incertaine',"Le nom de la mère."]])
P('deces-barthelemy-jannot-1910','La mort de Barthélemy Jannot',
 "Le père de Marie Honorine meurt à Bois-Chevron en septembre 1910. Ses deux gendres viennent le déclarer, et signent.",[110,510,970,940],
 [('date','lieu','La déclaration',"Le 6 septembre 1910, à six heures du soir","",[b(335,534,955,536,13)]),
  ('merot','temoin','Un gendre',"François Mérot, maçon à Bois-Chevron, 34 ans","Il a donc épousé une sœur de Marie Honorine.",[b(755,600,960,598,11),b(325,624,960,621,11)]),
  ('jacques','epoux','L’autre gendre',"Jacques Beaujard, cultivateur à Beaufonds, 33 ans","",[b(325,646,955,642,11),b(325,668,955,664,11)]),
  ('mort','epoux','Le défunt',"Barthélemy Jannot, 75 ans, fils d'Étienne Jannot et de Marie Thomas","Le registre écrit « veuf de Marie Aussannaire » : sa femme s'appelait Anne.",[b(325,696,955,693,11),b(325,716,955,712,11),b(325,738,955,735,11),b(325,758,955,755,11),b(325,780,955,776,11)]),
  ('signe','temoin','La signature',"« Beaujard », à côté de « Mérot »","Jacques sait signer, contrairement à son père et à son grand-père.",[[530,855,690,905]])],
 ["{date|L’an mil neuf cent dix, et le six du mois de septembre à six heures du soir}, […] sont comparus {merot|Mérot François, maçon, âgé de trente-quatre ans, demeurant au Boischevron, gendre du défunt}, et {jacques|Beaujard Jacques, cultivateur, âgé de trente-trois ans, demeurant à Beaufort, commune de Genouillac, aussi gendre du décédé},",
  "lesquels nous ont déclaré que {mort|Jannot Barthélemy, veuf de Aussannaire Marie, âgé de soixante-quinze ans, cultivateur, au Boischevron, fils des feus Jannot Étienne et Thomas Marie}, est décédé à son domicile. {signe|Signé : Mérot, Beaujard.}"],
 apports=[['Lu',"Les deux gendres et les parents du défunt."]])
P('deces-marie-honorine-jannot-1937','La mort de Marie Honorine Jannot',
 "La femme de Jacques meurt à Beaufonds le 13 décembre 1937. Il la suit quatre mois et demi plus tard.",[1040,60,1960,500],
 [('quand','lieu','Le jour',"Le 13 décembre 1937, à une heure, à Beaufonds","",[b(1280,106,1900,108,16),b(1150,136,1900,138,16)]),
  ('elle','epoux','Elle',"Marie Honorine Jannot, née à Nouzerines le 3 juillet 1879","Son acte de mariage disait le 2 juillet.",[b(1150,170,1900,170,16),b(1150,206,1640,206,16)]),
  ('parents','parent','Ses parents',"Barthélemy Jannot et Anne Aussanaire","",[b(1640,206,1958,206,16),b(1540,238,1955,238,15)]),
  ('mari','epoux','Son mari',"Épouse de Jacques Beaujard","",[b(1240,270,1900,270,16)]),
  ('decl','temoin','Le déclarant',"Jean Labetoulle, 54 ans, cultivateur à Beaufonds","Un voisin : la famille Labetoulle avait une maison au hameau.",[b(1640,346,1958,346,16),b(1110,382,1900,384,16)])],
 ["{quand|Le treize décembre mil neuf cent trente-sept, à une heure, est décédée à Beaufonds, commune de Genouillac}, {elle|Jannot Marie Honorine, née à Nouzerines Creuse le trois juillet mil huit cent soixante dix neuf}, {parents|fille de Jannot Barthélemy et de Aussanaire Anne, son épouse}, {mari|épouse de Beaujard Jacques}.",
  "Dressé le treize décembre, sur la déclaration de {decl|Labetoulle Jean, cultivateur à Beaufonds, âgé de cinquante quatre ans}."],
 apports=[['Lu',"La date, le lieu et les parents."]])
P('bapteme-louise-gendreau-1779','Le baptême de Louise Gendreau',
 "Louise naît le 4 mai 1779 à Bois-Chevron. C'est la maison où, 125 ans plus tard, la famille Beaujard sera propriétaire par les Jannot.",[1000,335,1900,505],
 [('date','lieu','Le jour',"Le 4 mai 1779","",[b(1030,375,1815,343,11)]),
  ('louise','epoux','L’enfant',"Louise","",[b(1027,404,1100,401,11)]),
  ('parents','parent','Ses parents',"Étienne Gendreau, laboureur, et Anne Rabillon (écrit Rebillon), à Bois-Chevron","",[b(1105,401,1800,374,11),b(1030,437,1290,426,11)]),
  ('marraine','temoin','Parrain et marraine',"Pierre Jannot et Louise Rebillon","La marraine donne son prénom à l'enfant.",[b(1455,421,1827,400,11),b(1030,470,1787,432,11)])],
 ["{date|Du quatre may mil sept cens soixante dix neuf} est née et a été baptisée {louise|Louise}, {parents|fille d’Étienne Gendreau laboureur et d’Anne Rebillon sa femme du village de Bois Chevron} de cette paroisse ; {marraine|le parrain a été Pierre Jannot, la marraine Louise Rebillon}, qui ont déclaré ne savoir signer."],
 apports=[['Lu',"Le baptême et les parents."]])

# ---------- Les tables décennales : un nom, une date
TD="La table décennale est l'index de la mairie : tous les dix ans, les noms par ordre de la première lettre, avec la date de l'acte."
TM=[['Table décennale',"La liste, sur dix ans, des naissances, mariages et décès d'une commune. Elle renvoie aux actes."]]
P('table-decenale-beaujard-bourdeau',"Table : Gabriel et sa sœur Marie, mariés le même jour",
 "Le 31 décembre 1814, Gabriel épouse Marie Bourdeau et sa sœur Marie épouse Clément Chatelin. La table les montre à quelques lignes d'écart.",[60,70,1740,1240],
 [('gabriel','epoux','Gabriel',"Beaujard Gabriel à Bourdeau Marie, 31 décembre 1814","",[[960,222,1580,268]]),
  ('marie','parent','Sa sœur',"Chatelain Clément à Baujard Marie, 31 décembre","C'est le même jour.",[[960,578,1580,628]])],
 ["{gabriel|Beaujard Gabriel à Bourdeau Marie : 31 décembre 1814.}","{marie|Chatelain Clément à Baujard Marie : 31 décembre 1814.}"],mots=TM,apports=[['Lu',"Les deux mariages et leur date."]])
P('table-decenale-beaujard-etienne',"Table : la mort d'Étienne, et celle d'un nourrisson",
 "La liste des décès donne Étienne en mai 1816 et un François Beaujard en mars 1817.",[60,60,1740,1210],
 [('etienne','epoux','Étienne',"Beaujard Étienne, 17 mai (1816)","C'est la date de l'acte ; il est mort la veille.",[[990,1100,1600,1140]]),
  ('francois','parent','Un autre Beaujard',"Beaujard François, 31 mars 1817","La table des naissances a un François né le 17 janvier 1817 : sans doute le même, mort à deux mois. Ses parents ne sont pas donnés.",[[990,1140,1600,1180]])],
 ["{etienne|Beaujard Étienne : 17 mai 1816.}","{francois|Beaujard François : 31 mars 1817.}"],mots=TM,apports=[['Lu',"Les deux noms et les dates."],['Non prouvé',"Que François soit un fils de Gabriel."]])
P('table-decenale-naissance-antoine-beaujard',"Table : la naissance d'Antoine",
 "La liste des naissances donne trois garçons Beaujard entre 1817 et 1822.",[60,40,900,1200],
 [('francois','parent','',"Beaujard François, 17 janvier 1817","Il meurt sans doute deux mois plus tard.",[[200,564,890,606]]),
  ('etienne','parent','',"Beaujard Étienne, 24 octobre 1818","Le frère d'Antoine, témoin à son mariage en 1850.",[[200,634,890,676]]),
  ('antoine','epoux','Antoine',"Beaujard Antoine, 25 avril 1822","Il est né le 24 avril.",[[200,918,890,956]])],
 ["{francois|Beaujard François : 17 janvier 1817.}","{etienne|Beaujard Étienne : 24 octobre 1818.}","{antoine|Beaujard Antoine : 25 avril 1822.}"],mots=TM,apports=[['Lu',"Les trois naissances."],['Probable',"Que les trois soient des fils de Gabriel : Étienne et Antoine le sont, pour François ce n'est pas prouvé."]])
P('table-decenale-mariage-beaujard-ladet',"Table : Antoine et Jeanne Ladet",
 "La liste des mariages de Nouzerines, à la lettre B.",[60,20,900,1220],
 [('mariage','epoux','Le mariage',"Beaujard Antoine à Jeanne Ladet, 25 juin 1850","",[[210,718,830,768]])],
 ["{mariage|Beaujard Antoine à Jeanne Ladet : 25 juin 1850.}"],mots=TM,apports=[['Lu',"Le mariage et sa date."]])
P('table-decenale-naissance-silvain-beaujard',"Table : Silvain, né à Tercillat",
 "Silvain naît à Tercillat, où ses parents vivent alors. La même liste donne d'autres Beaujard dans la commune.",[60,20,900,1200],
 [('silvain','epoux','Silvain',"Beaujard Silvain, 13 août 1854","L'ancêtre de Camille. La table donne le 13, l'acte est du 14.",[[200,410,870,448]]),
  ('autres','parent','Les autres',"Beaujard Silvain 1855, Gabriel 1858, et un enfant de 1861 sans prénom","La table ne dit pas leurs parents. Des frères de Silvain, peut-être : à vérifier sur les actes.",[[200,450,870,490],[200,588,870,628],[200,1004,870,1044]])],
 ["{silvain|Beaujard Silvain : 13 août 1854.}","{autres|Beaujard Silvain : 28 juillet 1855. Beaujard Gabriel : 16 août 1858. Beaujard (sans prénom) : 18 novembre 1861.}"],mots=TM,apports=[['Lu',"Les quatre naissances."],['Non prouvé',"Que ce soient les enfants d'Antoine."]])
P('table-decenale-mariage-cholin-beaujard',"Table : deux mariages d'enfants d'Antoine",
 "La même page donne le mariage de Silvain et, à gauche, celui de sa sœur Élisabeth avec Jacques Auxiètre.",[90,20,1720,1230],
 [('silvain','epoux','Silvain et Anne',"Beaujard Silvain à Cholin Anne, 28 février 1876","",[[950,500,1665,552]]),
  ('elisabeth','parent','Élisabeth',"Auxiètre Jacques à Beaujard Élisabeth, 22 septembre 1873","Jacques Auxiètre signe plus tard comme « beau-frère » de Silvain, et leur fils Silvain est témoin en 1899.",[[110,1110,890,1182]])],
 ["{silvain|Beaujard Silvain à Cholin Anne : 28 février 1876.}","{elisabeth|Auxiètre Jacques à Beaujard Élisabeth : 22 septembre 1873.}"],mots=TM,apports=[['Lu',"Les deux mariages."]])
P('table-decenale-deces-gabriel-beaujard',"Table : la mort de Gabriel",
 "La liste des décès de Nouzerines, à la lettre B. Gabriel a presque 84 ans.",[910,20,1760,1230],
 [('gabriel','epoux','Gabriel',"Beaujard Gabriel, 10 juillet 1878","Date de l'acte ; il est mort le 9.",[[940,880,1665,922]]),
  ('autres','parent','Deux autres',"Beaujard Élisabeth 1874 et Beaujard Silvaine 1881","La table ne dit pas qui elles sont.",[[940,618,1665,658],[940,1055,1665,1095]])],
 ["{autres|Beaujard Élisabeth : 28 mai 1874.}","{gabriel|Beaujard Gabriel : 10 juillet 1878.}","Beaujard Silvaine : 31 décembre 1881 (surlignée plus haut)."],mots=TM,apports=[['Lu',"Les trois décès."]])
P('table-decenale-mariage-beaujard-jannot',"Table : Jacques et Marie Honorine",
 "La liste des mariages de Nouzerines. Une autre Beaujard y apparaît, Victorine.",[920,100,1720,1240],
 [('jacques','epoux','Jacques et Marie Honorine',"Beaujard Jacques et Jannot Marie Honorine, 23 décembre 1899","",[[1040,790,1670,832]]),
  ('victorine','parent','Victorine',"Alalinarde Jean et Beaujard Victorine, 10 février 1894","En 1901, Jean Alalinarde vit avec Jacques à La Forge, comme « beau-frère ». Voilà sans doute d'où vient ce lien. Les parents de Victorine restent à trouver.",[[1040,452,1670,492]])],
 ["{victorine|Alalinarde Jean et Beaujard Victorine : 10 février 1894.}","{jacques|Beaujard Jacques et Jannot Marie Honorine : 23 décembre 1899.}"],mots=TM,apports=[['Lu',"Les deux mariages."],['Probable',"Que Victorine explique la présence des Alalinarde chez Jacques en 1901."]])
