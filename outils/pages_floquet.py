"""Papiers Floquet annotés (nuit du 28/12). Coordonnées lues sur un agrandissement : (x0,y0,échelle) les ramène à l'image."""
from PIL import Image
from pages import page,b,SI,montage

class R(tuple):
    """Un rectangle (plan, bloc), et non une ligne penchée."""

def lire(fe,titre,resume,cadre,vue,passages,lignes,n=1,apports=None,aide='',mots=None,fichier=None,doc=None,qui='',h=22):
    """vue = (x0,y0,échelle) de l'agrandissement ; passages = (id,clé,étiquette,texte,note,[lignes (x0,y0,x1,y1[,h]) lues sur l'agrandissement])."""
    x0,y0,s=vue
    def z(l):
        if isinstance(l,R): return [int(x0+l[0]/s),int(y0+l[1]/s),int(x0+l[2]/s),int(y0+l[3]/s)]     # rectangle
        a,c,d,e=l[:4];hh=l[4] if len(l)>4 else h
        return (int(x0+a/s),int(y0+c/s),int(x0+d/s),int(y0+e/s),max(8,int(hh/s)))
    page(doc or fe,fe,fichier or SI+f'{fe}-{n}.jpg',titre,cadre,resume,
         [(i,c,e,t,no,[z(l) for l in ls]) for i,c,e,t,no,ls in passages],lignes,
         apports=apports or [['Lu',"Les noms, la date et le lieu."]],aide=aide,mots=mots or [],qui=qui)

# ---------- décès
lire('deces-jean-furet-1829',"La mort de Jean Furet à La Roche",
 "Jean Furet meurt chez lui, à La Roche, le 12 mars 1829. Deux voisins vont le dire au maire le lendemain.",
 [90,80,1010,560],(90,80,1.5217),
 [('date','lieu','La date de l’acte',"treize mars, à dix heure du matin","L’année 1829 est imprimée.",[(575,152,900,148),(150,188,780,180)]),
  ('decl','temoin','Les deux voisins',"Antoine Ménager, cultivateur, 70 ans, et Jean Bonneaud, cultivateur, 28 ans","Deux voisins du village de La Roche.",[(965,292,1350,294),(135,328,1385,330),(135,366,1250,376)]),
  ('mort','lieu','Le moment de la mort',"hier douze de ce mois, à onze heure du matin","",[(465,422,840,418),(190,462,640,458)]),
  ('jean','epoux','Le défunt',"le nommé Jean Furet, journalier, âgé de soixante ans","L’acte de 1840 et la naissance lue ailleurs donnent 1772 : il aurait 56 ou 57 ans.",[(875,462,1335,464),(155,508,420,510)]),
  ('brody','parent','Sa femme',"époux de Marie Brody","Elle vit encore à La Roche en 1840.",[(425,508,875,512)])],
 ["Le {date|treize mars, à dix heure du matin}, devant Martin Aucouturier, maire de Saint-Silvain-Bas-le-Roc, sont comparus {decl|Antoine Ménager, cultivateur, âgé de soixante dix ans, et Jean Bonneaud, cultivateur, âgé de vingt huit ans}, tous deux voisins du défunt au village de La Roche,",
  "lesquels nous ont déclaré que {mort|hier douze de ce mois, à onze heure du matin}, est décédé en sa maison {jean|le nommé Jean Furet, journalier, âgé de soixante ans}, {brody|époux de Marie Brody}."],
 apports=[['Lu',"La date, le lieu, l’âge et le nom de sa femme."],['Lecture incertaine',"Le nom Ménager et celui du maire."]])

lire('deces-michel-floquet',"La mort de Michel aux Coussières",
 "Michel Floquet, l’ancêtre né à Clugnat en 1775, meurt aux Coussières, à Saint-Marien, le 24 septembre 1842. Deux voisins le déclarent.",
 [1020,520,1965,885],(1020,520,1.4894),
 [('date','lieu','La date de l’acte',"le vingt cinquième jour du mois de septembre","1842. La mort est de la veille.",[(590,58,1240,68),(245,95,330,97)]),
  ('decl','temoin','Les deux voisins',"Charles Dalot, colon, 58 ans, et Michel Cheminaud, colon, 40 ans","L’un aux Coussières, l’autre à La Forge-au-Picard, à Bussière-Saint-Georges. Un Nicolas Floquet a épousé une Cheminaud.",[(245,168,1090,180),(245,212,1380,218),(245,255,620,258)]),
  ('michel','epoux','Le défunt',"Floquet Michel, colon, âgé de soixante huit ans","Un colon est un métayer : il cultive la terre d’un autre et partage la récolte.",[(1280,298,1395,298),(245,342,740,345)]),
  ('femme','parent','Sa femme',"époux de Françoise Chaumeliat, âgée de soixante quatorze ans","L’acte écrit deux âges à la suite. Le second est sans doute celui d’Anne Françoise Chaumillat, qui serait née vers 1768.",[(745,345,1345,345),(245,385,640,385)]),
  ('parents','parent','Ses parents',"fils de feu François Floquet et de feue Berthe Savigniat","Ce sont les mariés de 1768 à Clugnat.",[(645,385,1340,388),(245,425,420,425)]),
  ('lieu','lieu','Le lieu',"est décédé au lieu des Coussières","Les Coussières, à Saint-Marien : la maison où son petit-fils Pierre est né l’année d’avant.",[(440,428,1000,428)])],
 ["Commune de Saint-Marien, {date|le vingt cinquième jour du mois de septembre} mil huit cent quarante deux, sont comparus {decl|Charles Dalot, colon demeurant à La Garenne des Coussières, âgé de cinquante huit ans, et Michel Cheminaud, aussi colon, âgé de quarante ans, demeurant à La Forge au Picard},",
  "lesquels nous ont déclaré que hier vingt quatre septembre, une heure du soir, {michel|Floquet Michel, colon, âgé de soixante huit ans}, {femme|époux de Françoise Chaumeliat, âgée de soixante quatorze ans}, {parents|fils de feu François Floquet et de feue Berthe Savigniat}, {lieu|est décédé au lieu des Coussières}."],
 apports=[['Lu',"Sa mort, son métier, sa femme et ses parents."],['À vérifier',"L’âge de sa femme, mal placé dans la phrase."]],
 mots=[['Colon',"Métayer : il partage la récolte avec le propriétaire."]])

lire('deces-jean-dumery-1849',"Jean Dumery meurt au Petit Bougniat",
 "Jean Dumery, le père de Madeleine, meurt à 43 ans. Madeleine n’a que six ans.",
 [1040,930,1985,1310],(1040,920,1.4894),
 [('date','lieu','La date',"dix sept du mois de mai, à quatre heures du soir","1849. Il est mort le matin même.",[(665,55,790,55),(295,90,570,90)]),
  ('decl','temoin','Les voisins',"Pinot François, 42 ans, et Aubergat François, 38 ans, cultivateurs","",[(910,170,1320,185),(295,215,1290,215)]),
  ('jean','epoux','Le défunt',"Dumery Jean, époux de Trompat Gilberte","",[(565,268,1080,265)]),
  ('age','epoux','Son âge et sa naissance',"âgé de quarante trois ans, né en la commune de Lavaufranche, cultivateur","La table dit 1807, l’acte lui donne 43 ans. L’écart est d’un an ou deux.",[(375,330,600,330),(875,295,1230,295),(790,332,930,332)]),
  ('parents','parent','Ses parents',"fils de feu Dumery Jean et de feue Muchon Élisabeth","Le nom de la mère se lit « Muchon » ou « Michon ».",[(800,362,1320,375)]),
  ('mort','lieu','La mort',"le dix sept mai à dix heures du matin, au village du Petit Bougniat","",[(385,440,520,440),(295,480,650,482)])],
 ["L’an mil huit cent quarante neuf, et le {date|dix sept du mois de mai, à quatre heures du soir}, sont comparus {decl|Pinot François, âgé de quarante deux ans, et Aubergat François, âgé de trente huit ans, cultivateurs},",
  "lesquels nous ont déclaré que {jean|Dumery Jean, époux de Trompat Gilberte}, {age|âgé de quarante trois ans, né en la commune de Lavaufranche, cultivateur} domicilié au village du Petit Bougniat, {parents|fils de feu Dumery Jean et de feue Muchon Élisabeth}, est décédé {mort|le dix sept mai à dix heures du matin, au village du Petit Bougniat}."],
 apports=[['Lu',"Sa mort, sa femme, ses parents et son métier."],['Lecture incertaine',"Le nom de sa mère et celui du village."]],h=20)

lire('deces-gilberte-vernaudon-1858',"La mort de Gilberte au Courtioux",
 "Gilberte Vernaudon, la mère de Léonarde Berthomier, meurt le 6 juin 1858 au Courtioux.",
 [1030,70,1970,490],(1030,70,1.4894),
 [('date','lieu','La date',"sept juin, à cinq heures du soir","1858.",[(760,45,890,45),(1000,75,1150,52),(340,82,650,70)]),
  ('decl','temoin','Les voisins',"Louis Chapt, 37 ans, et Jean Lafond, 36 ans, cultivateurs au Courtioux","",[(945,160,1270,156),(335,200,1300,190),(335,238,730,232)]),
  ('gilberte','epoux','La défunte',"Gilberthe Vernaudon, épouse de Jean Berthomier","Son mari est vivant.",[(610,292,1290,290),(360,325,620,325)]),
  ('nee','lieu','Sa naissance',"née au Lhuit, commune de Malleret, âgée de soixante six ans","Née en 1794, elle avait 63 ans.",[(345,360,720,350),(875,342,1310,336)]),
  ('parents','parent','Ses parents',"fille de feu Jean, et de feue Marie Aupetit","",[(740,405,1280,420),(375,432,500,430)]),
  ('mort','lieu','La mort',"au Courtioux, commune de Clugnat, le six, à trois heures du soir","",[(845,448,1190,448),(380,472,440,470),(745,472,810,470)])],
 ["L’an mil huit cent cinquante huit, et le {date|sept juin, à cinq heures du soir}, devant Denis Piquant, adjoint délégué, sont comparus {decl|Louis Chapt, âgé de trente sept ans, et Jean Lafond, âgé de trente six ans, voisins, cultivateurs au Courtioux},",
  "lesquels nous ont déclaré que {gilberte|Gilberthe Vernaudon, épouse de Jean Berthomier}, {nee|née au Lhuit, commune de Malleret, âgée de soixante six ans}, {parents|fille de feu Jean et de feue Marie Aupetit}, est décédée {mort|au Courtioux, commune de Clugnat, le six, à trois heures du soir}."],
 apports=[['Lu',"Sa mort et ses parents."],['À vérifier',"Son lieu de naissance, lu « Lhuit » à Malleret."]],h=18)

lire('deces-clement-berthomier-1860',"Clément, le maçon devenu rentier",
 "Clément Berthomier meurt au Courtioux à 79 ans. Deux de ses neveux vont à la mairie.",
 [100,90,1020,500],(100,90,1.5217),
 [('date','lieu','La date',"quinze mars, à six heures du soir","1860.",[(750,50,850,45),(1090,38,1200,32),(370,85,660,78)]),
  ('decl','temoin','Les neveux',"Louis Chapt, 39 ans, et Jean Berthomier, 46 ans, neveux du défunt, cultivateurs","",[(1000,140,1280,132),(380,190,1320,188),(380,230,1110,225)]),
  ('clement','epoux','Le défunt',"Clément Barthomier, veuf de Anne Brunet, né à Clugnat","",[(670,285,1300,280),(395,325,530,325),(995,300,1180,300)]),
  ('rentier','epoux','Son âge et sa condition',"âgé de quatre vingt ans, profession de rentier","Un « rentier » vit de ses terres ou de ce qu’il a mis de côté. Il avait 79 ans.",[(480,365,660,362),(1000,365,1110,362)]),
  ('parents','parent','Ses parents',"fils de feu Jean Berthomier et de feue Jeanne Galland","",[(815,398,1280,395),(395,432,720,425)]),
  ('mort','lieu','La mort',"au Courtioux, le quatorze, à six heures du soir","",[(890,435,1310,432),(395,465,560,465)])],
 ["L’an mil huit cent soixante, et le {date|quinze mars, à six heures du soir}, sont comparus {decl|Louis Chapt, âgé de trente neuf ans, et Jean Berthomier, âgé de quarante six ans, neveux du décédé, cultivateurs au Courtioux},",
  "lesquels nous ont déclaré que {clement|Clément Barthomier, veuf de Anne Brunet, né à Clugnat}, {rentier|âgé de quatre vingt ans, profession de rentier}, {parents|fils de feu Jean Berthomier et de feue Jeanne Galland}, est décédé {mort|au Courtioux, le quatorze, à six heures du soir}."],
 apports=[['Lu',"Sa mort, sa femme et ses parents."],['Déduit',"Il est né en 1781 : l’acte se trompe d’un an."]],h=20)

lire('deces-charles-geoffroy-1880',"Charles Geoffroy meurt à La Faye-Chapon",
 "Charles, le maçon devenu cultivateur, meurt à 65 ans. Son beau-frère et un cousin le déclarent.",
 [100,900,1020,1360],(100,900,1.5217),
 [('date','lieu','La date',"vingt deux avril, à dix heures du matin","1880.",[(850,45,1090,40),(1235,50,1360,40),(490,85,790,80)]),
  ('decl','temoin','Les déclarants',"Demaison Étienne, maçon, 50 ans, beau-frère, et Turquet Pierre, cultivateur, 39 ans, cousin","Turquet habite Pradelette, à Clugnat.",[(1090,150,1350,150),(470,185,1390,180),(470,220,1390,215),(470,230,1390,235)]),
  ('charles','epoux','Le défunt',"Geoffroy Charles, époux de Demaison Jeanne","",[(740,265,1360,265)]),
  ('age','epoux','Son âge',"soixante cinq ans, cultivateur, né à Clugnat","",[(560,328,810,325),(1010,328,1190,325)]),
  ('parents','parent','Ses parents',"fils de feu Geoffroy Pierre et de feue Adenis Catherine","C’est la preuve que Catherine Adenis est morte avant 1880.",[(995,370,1360,368),(470,398,800,392)]),
  ('mort','lieu','La mort',"à La Faye-Chapon, le vingt un, à trois heures du soir","",[(995,398,1345,398),(470,432,620,432)])],
 ["L’an mil huit cent quatre-vingt, et le {date|vingt deux avril, à dix heures du matin}, devant Peyrot Ernest, maire, sont comparus {decl|Demaison Étienne, maçon, âgé de cinquante ans, beau-frère du décédé, et Turquet Pierre, cultivateur, âgé de trente neuf ans, cousin},",
  "lesquels nous ont déclaré que {charles|Geoffroy Charles, époux de Demaison Jeanne}, âgé de {age|soixante cinq ans, cultivateur, né à Clugnat}, {parents|fils de feu Geoffroy Pierre et de feue Adenis Catherine}, est décédé {mort|à La Faye-Chapon, le vingt un, à trois heures du soir}."],
 apports=[['Lu',"Sa mort, ses parents et ses deux proches."]],h=18)

lire('deces-sebastien-berthomier-1886',"Sébastien meurt à minuit au Courtioux",
 "Sébastien Berthomier meurt à 65 ans. Deux Jamet, un voisin et un neveu, vont le déclarer.",
 [1020,900,1860,1340],(1020,900,1.6667),
 [('date','lieu','La date',"trente un janvier, à dix heures du matin","1886.",[(825,50,1050,45),(1170,50,1320,45),(415,82,640,82)]),
  ('decl','temoin','Les Jamet',"Clément Jamet, cultivateur, 64 ans, voisin, et Jamet Charles, maçon, 37 ans, neveu","Les Jamet sont sans doute la famille de Jeanne Jannet, grand-mère de Sébastien.",[(1060,150,1330,142),(380,188,1340,185),(380,225,1330,212),(380,265,1340,258)]),
  ('seb','epoux','Le défunt',"Berthomier Sébastien, époux de Berthomier Léonarde","Sa femme porte le même nom que lui : ils sont cousins germains.",[(675,298,1360,292),(385,330,940,330)]),
  ('age','epoux','Son âge',"soixante cinq ans, cultivateur, né à Clugnat","",[(520,372,800,370),(1020,362,1240,360)]),
  ('parents','parent','Ses parents',"fils de feu Berthomier Clément et de feue Brunet Anne","",[(930,388,1360,385),(385,432,720,430)]),
  ('mort','lieu','La mort',"au Courtioux, le trente, à l’heure de minuit","",[(900,420,1340,418),(395,465,590,465),(850,465,1210,455)])],
 ["L’an mil huit cent quatre-vingt-six, et le {date|trente un janvier, à dix heures du matin}, devant Annet Gallemard, maire, sont comparus {decl|Clément Jamet, cultivateur, âgé de soixante quatre ans, voisin du décédé, et Jamet Charles, maçon, âgé de trente sept ans, neveu du décédé},",
  "lesquels nous ont déclaré que {seb|Berthomier Sébastien, époux de Berthomier Léonarde}, âgé de {age|soixante cinq ans, cultivateur, né à Clugnat}, {parents|fils de feu Berthomier Clément et de feue Brunet Anne}, est décédé {mort|au Courtioux, le trente, à l’heure de minuit}."],
 apports=[['Lu',"Sa mort, ses parents et les deux déclarants."]],h=18)

lire('deces-jeanne-demaison-1896',"Jeanne meurt là où elle est née",
 "Jeanne Demaison, veuve de Charles Geoffroy, meurt le 15 août 1896 à La Faye-Chapon, son village de naissance.",
 [1030,1030,1900,1450],(1030,1030,1.6092),
 [('date','lieu','La date',"quinze du mois d’août, à cinq heures du soir","1896.",[(790,40,920,40),(1125,45,1255,40),(345,68,650,65)]),
  ('decl','temoin','Les déclarants',"Jannet Jean, carrier, 76 ans, et Jouandin Émile, sabotier, 26 ans","Un carrier extrait la pierre.",[(1025,140,1395,155),(360,180,1395,180),(360,215,1370,215),(360,255,1030,245)]),
  ('jeanne','epoux','La défunte',"Démaison Jeanne, veuve Geoffroy Charles, née à La Faye-Chapon","",[(650,300,1395,288),(940,340,1400,325)]),
  ('age','epoux','Son âge',"soixante treize ans, cultivatrice","",[(440,365,800,360),(930,372,1130,362)]),
  ('parents','parent','Ses parents',"fille de Démaison Charles et de Nadaud Françoise","",[(915,405,1340,398),(345,425,630,420)]),
  ('mort','lieu','La mort',"à La Faye-Chapon, le quinze, à trois heures du soir","",[(850,440,1330,428),(360,470,475,465),(850,470,1170,468)])],
 ["L’an mil huit cent quatre-vingt-seize, et le {date|quinze du mois d’août, à cinq heures du soir}, devant Annet Gallemard, maire, sont comparus {decl|Jannet Jean, carrier, âgé de soixante seize ans, demeurant à La Faye-Chapon, et Jouandin Émile, sabotier, âgé de vingt six ans, demeurant au bourg de Clugnat},",
  "lesquels nous ont déclaré que {jeanne|Démaison Jeanne, veuve Geoffroy Charles, née à La Faye-Chapon}, âgée de {age|soixante treize ans, cultivatrice}, {parents|fille de Démaison Charles et de Nadaud Françoise}, est décédée {mort|à La Faye-Chapon, le quinze, à trois heures du soir}."],
 apports=[['Lu',"Sa mort, ses parents et les deux déclarants."]],h=18)

lire('deces-pierre-floquet-1914',"Pierre meurt à Chereix, l’été 1914",
 "Pierre Floquet, l’arrière-grand-père d’Ernestine par son père, meurt le 20 juin 1914, six semaines avant la guerre.",
 [1030,500,1960,940],(1030,500,1.5054),
 [('date','lieu','La date',"vingt juin, neuf heures trente du matin","1914.",[(415,45,590,35),(985,45,1325,42)]),
  ('pierre','epoux','Le défunt',"Pierre Floquet, né à Saint-Marien le vingt-six mars mil huit cent quarante et un, cultivateur","",[(360,95,640,88),(705,95,990,90),(1070,100,1380,95),(325,145,900,135)]),
  ('parents','parent','Ses parents',"fils de Jean Floquet décédé et de Marie Furet décédée","Jean et Marie se sont mariés en 1840.",[(1045,145,1385,140),(555,198,880,192)]),
  ('epouse','parent','Sa femme',"époux de Madeleine Dumery","Elle lui survit neuf ans.",[(940,195,1345,185)]),
  ('mort','lieu','La mort',"à Chereix, commune de Châtelus, son domicile","La ferme de la famille depuis 1912 environ.",[(850,245,1360,235)]),
  ('fils','temoin','Le déclarant',"Pierre Floquet, cultivateur, fils du décédé","Le père d’Ernestine. Il signe.",[(515,350,730,345),(1005,348,1180,340),(610,400,810,395)]),
  ('ami','temoin','Le second témoin',"Auguste Brunet, trente-sept ans, peintre, ami du décédé","Il signe aussi l’acte de Madeleine en 1923.",[(955,400,1365,390),(560,447,640,445),(968,445,1220,440)])],
 ["Le {date|vingt juin, neuf heures trente du matin}, mil neuf cent quatorze, {pierre|Pierre Floquet, né à Saint-Marien le vingt-six mars mil huit cent quarante et un, cultivateur}, {parents|fils de Jean Floquet décédé et de Marie Furet décédée}, {epouse|époux de Madeleine Dumery}, est décédé {mort|à Chereix, commune de Châtelus, son domicile}.",
  "Dressé le même jour sur la déclaration de {fils|Pierre Floquet, cultivateur, fils du décédé}, et d’{ami|Auguste Brunet, trente-sept ans, peintre, ami du décédé}."],
 apports=[['Lu',"Sa naissance, ses parents, sa femme et sa mort."]],h=20)

lire('deces-leonarde-berthomier-1916',"Léonarde meurt au Courtioux à 85 ans",
 "La grand-mère maternelle de Zélie meurt en octobre 1916. Son gendre Antoine Janicot la déclare.",
 [100,510,1010,960],(100,510,1.5385),
 [('date','lieu','La date',"vingt-six octobre, à cinq heures du soir","1916. La mort est de ce jour.",[(440,45,740,40),(1050,55,1370,55)]),
  ('leonarde','epoux','La défunte',"Berthomier Léonarde, née à Malleret le neuf juillet mil huit cent trente-un, sans profession","",[(400,100,760,97),(930,100,1115,95),(385,150,890,150),(1025,155,1110,155)]),
  ('parents','parent','Ses parents',"fille de Berthomier Jean et de Vernaudon Gilberte, tous deux décédés","",[(455,195,1370,195)]),
  ('mari','parent','Son mari',"épouse de feu Berthomier Sébastien","Il est mort en 1886.",[(385,248,1010,248)]),
  ('lieu','lieu','Le lieu',"au Courtioux, commune de Clugnat, son domicile","",[(520,300,1240,300)]),
  ('decl','temoin','Le gendre',"Janicot Antoine, cultivateur, 56 ans, gendre de la décédée","Le nom est écrit très lisiblement : Janicot.",[(600,405,1340,410),(375,445,1340,445),(375,470,460,470)]),
  ('t2','temoin','L’instituteur',"Jouannet Gustave, instituteur-adjoint, 32 ans, ami","",[(590,470,1190,475),(375,500,1180,500)])],
 ["Le {date|vingt-six octobre, à cinq heures du soir}, mil neuf cent seize, {leonarde|Berthomier Léonarde, née à Malleret le neuf juillet mil huit cent trente-un, sans profession}, {parents|fille de Berthomier Jean et de Vernaudon Gilberte, tous deux décédés}, {mari|épouse de feu Berthomier Sébastien}, est décédée {lieu|au Courtioux, commune de Clugnat, son domicile}.",
  "Dressé le 27 sur la déclaration de {decl|Janicot Antoine, cultivateur, âgé de cinquante-six ans, gendre de la décédée}, et de {t2|Jouannet Gustave, instituteur-adjoint, âgé de trente-deux ans, ami}."],
 apports=[['Lu',"Sa naissance, ses parents, son mari et un gendre."],['Nouveau',"Une fille de Léonarde a épousé Antoine Janicot."]],h=20)

lire('deces-marie-berthomier-1916',"Marie, la mère de Zélie, meurt avant sa mère",
 "Marie Berthomier meurt à La Faye-Chapon en mars 1916, à 64 ans. Sa mère, Léonarde, vit encore.",
 [90,500,1010,940],(90,500,1.5217),
 [('date','lieu','La date',"trois mars, à cinq heures","1916.",[(430,45,640,45),(1040,55,1110,55)]),
  ('marie','epoux','La défunte',"Marie Berthomier, née à Clugnat le deux septembre mil huit cent cinquante un, cultivatrice","",[(355,105,690,100),(920,100,1080,98),(360,155,860,158),(1010,162,1215,158)]),
  ('parents','parent','Ses parents',"fille de feu Sébastien Berthomier et de vivante Léonarde Berthomier","Sa mère vit encore : elle mourra sept mois plus tard.",[(440,200,1355,210)]),
  ('mari','parent','Son mari',"épouse de Étienne Geoffroy","",[(360,245,810,250)]),
  ('mort','lieu','Le lieu',"à La Faye-Chapon, son domicile","",[(500,300,940,305)]),
  ('frere','temoin','Son frère',"Jean Berthomier, frère de la décédée, cinquante quatre ans","Il est né vers 1862.",[(580,405,1360,410),(350,440,420,440)]),
  ('beau','temoin','Son beau-frère',"Antoine Janicot, beau-frère, cinquante six ans, cultivateurs au Courtioux","",[(430,440,1350,450),(350,478,1340,478),(355,502,560,502)])],
 ["Le {date|trois mars, à cinq heures}, mil neuf cent seize, {marie|Marie Berthomier, née à Clugnat le deux septembre mil huit cent cinquante un, cultivatrice}, {parents|fille de feu Sébastien Berthomier et de vivante Léonarde Berthomier}, {mari|épouse de Étienne Geoffroy}, est décédée {mort|à La Faye-Chapon, son domicile}.",
  "Dressé sur la déclaration de {frere|Jean Berthomier, frère de la décédée, cinquante quatre ans}, et d’{beau|Antoine Janicot, beau-frère de la décédée, cinquante six ans, cultivateurs, au Courtioux}."],
 apports=[['Lu',"Sa naissance, ses parents, son mari, son frère et son beau-frère."],['Nouveau',"Elle avait un frère Jean (né vers 1862) et une sœur mariée à Antoine Janicot."]],h=20)

lire('deces-madeleine-dumery-1923',"Madeleine meurt chez elle, à Chereix",
 "Madeleine Dumery, veuve de Pierre Floquet, meurt à 80 ans. Lucien Aumaréchal, le maréchal-ferrant de Chereix, va le déclarer.",
 [90,110,1000,560],(90,110,1.5385),
 [('date','lieu','La date',"Vingt Sept Février, dix neuf heures","1923.",[(345,55,690,55),(1025,65,1140,65)]),
  ('mad','epoux','La défunte',"Madeleine Dumery, née le douze octobre mil huit cent quarante deux à Lavaufranche, de néant","« De néant » : sans profession.",[(310,100,665,100),(870,105,1400,105),(345,150,740,150),(1075,150,1245,150)]),
  ('parents','parent','Ses parents',"fille de Jean Dumery décédé et de Gilberte Trompat décédée","",[(400,195,1315,192)]),
  ('veuve','parent','Son mari',"Veuve de Pierre Floquet","",[(300,238,760,235)]),
  ('lieu','lieu','Le lieu',"au dit lieu de Chereix, en son domicile","",[(390,332,1150,330),(720,282,1370,280)]),
  ('decl','temoin','Les témoins',"Lucien Aumaréchal, maréchal ferrant à Chereix, et Auguste Brunet, peintre","Lucien est le mari d’Eugénie, petite-fille de Madeleine.",[(520,418,1370,420),(295,455,1375,450),(305,495,860,495)])],
 ["Le {date|Vingt Sept Février, dix neuf heures}, mil neuf cent vingt-trois, {mad|Madeleine Dumery, née le douze octobre mil huit cent quarante deux à Lavaufranche, sans profession}, {parents|fille de Jean Dumery décédé et de Gilberte Trompat décédée}, {veuve|Veuve de Pierre Floquet}, domiciliée à Chereix, est décédée {lieu|au dit lieu de Chereix, en son domicile}.",
  "Dressé le 28 sur la déclaration de {decl|Lucien Aumaréchal, maréchal ferrant, domicilié à Chereix, et Auguste Brunet, peintre, domicilié à Châtelus}."],
 apports=[['Lu',"Sa naissance, ses parents, son mari et le lieu de sa mort."],['À noter',"Elle est née le 12 octobre 1842."]],h=20)

lire('deces-etienne-geoffroy-1927',"Étienne, le père de Zélie",
 "Étienne Geoffroy meurt veuf à La Faye-Chapon en novembre 1927, à 83 ans.",
 [40,960,960,1400],(40,960,1.5217),
 [('date','lieu','La date',"vingt-neuf novembre, à quatre heures","1927.",[(385,55,670,50),(1165,55,1245,55)]),
  ('etienne','epoux','Le défunt',"Étienne Geoffroy, cultivateur à la Faye-Chapon, né à Clugnat","",[(700,100,1375,100),(995,150,1125,150)]),
  ('ne','epoux','Sa naissance',"le dix huit avril mil huit cent quarante quatre","",[(310,205,950,205)]),
  ('parents','parent','Ses parents',"fils de feu Charles et de feue Jeanne Dénoyer","Le scribe écrit « Dénoyer » : c’est Jeanne Demaison.",[(1180,205,1350,205),(890,255,1175,260)]),
  ('veuf','parent','Sa femme',"veuf de Marie Berthomier","Elle est morte en 1916.",[(325,308,675,310)]),
  ('decl','temoin','Le voisin',"Jean Jannet, maçon à la Faye-Chapon, quarante-cinq ans, voisin du décédé","",[(1070,412,1340,415),(320,465,700,465),(910,465,1355,465)])],
 ["Le {date|vingt-neuf novembre, à quatre heures}, mil neuf cent vingt-sept, est décédé {etienne|Étienne Geoffroy, cultivateur à la Faye-Chapon, né à Clugnat}, {ne|le dix huit avril mil huit cent quarante quatre}, {parents|fils de feu Charles et de feue Jeanne Dénoyer}, {veuf|veuf de Marie Berthomier}.",
  "Dressé le même jour sur la déclaration de {decl|Jean Jannet, maçon, domicilié à la Faye-Chapon, âgé de quarante-cinq ans, voisin du décédé}."],
 apports=[['Lu',"Sa mort, sa naissance, sa femme."],['Erreur de l’acte',"Sa mère s’appelait Demaison, pas Dénoyer."]],h=20)

# ---------- mariages (l'ordonnée des lignes du bas est décalée de la hauteur du premier agrandissement)
def B(d,ls): return [(a,c+d,e,f+d) for a,c,e,f in ls]

lire('mariage-furet-brody-1802',"Jean Furet épouse Marie Brody, brumaire an XI",
 "Les parents de Marie Furet se marient à Saint-Silvain-Bas-le-Roc le 4 brumaire an XI. Personne ne sait signer.",
 [285,45,1020,1150],(280,40,1.8421),
 [('date','lieu','La date',"Du quatrième jour du mois de Brumaire, l’an onze","Le 26 octobre 1802.",[(120,85,620,80),(640,85,1000,90)]),
  ('jean','epoux','Le marié',"Jean Furet, âgé de trente ans, né à Saint-Silvain-Bas-le-Roc le vingt neuf mars 1772, cultivateur à La Roche","",[(385,160,1100,150),(80,200,700,185),(80,240,1250,240),(80,285,620,280),(80,310,420,310),(380,315,1330,300)]),
  ('pj','parent','Les parents du marié',"fils de Jean et de Jeanne Bouresse, ses père et mère","Les grands-parents Furet, vivants en 1802, demeurent aussi à La Roche. Leur acte de 1769 écrit « Bourseaud » pour la grand-mère.",[(555,345,1340,345),(555,385,1340,370),(340,415,770,410)]),
  ('marie','epoux','La mariée',"Marie Brody, fille majeure, âgée de vingt cinq ans, née à La Roussille le vingt neuf avril 1778","",[(775,430,1340,430),(95,480,480,475),(620,480,880,470),(80,520,590,515),(80,550,890,550),(80,590,520,590),(640,590,1100,585),(80,630,370,620),(540,630,900,615)]),
  ('pm','parent','Les parents de la mariée',"fille majeure de François Brody et de défunte Marie Capillon","Marie Capillon est morte avant 1802.",[(440,655,1300,660),(360,690,640,690)]),
  ('pub','lieu','Les bans',"à Saint-Silvain-Bas-le-Roc, le vingt cinq vendémiaire an onze","Les publications précèdent le mariage.",B(0,[(200,810,1260,830),(80,860,560,860)])),
  ('pere','temoin','Le père de la mariée',"François Brody, père de la future, à La Roussille, cultivateur, âgé de soixante et douze ans","Il est donc né vers 1730.",B(1032,[(95,565,800,558),(230,600,1000,600),(620,635,1100,630),(80,668,600,665)])),
  ('temoins','temoin','Les autres témoins',"René […] cousin du futur, tisserand ; Marie de Coudaise, cousine du futur ; Jean Villatte, parrain de la future, journalier maçon de 45 ans","Deux noms se lisent mal.",B(1032,[(100,268,1010,280),(100,425,960,418),(190,1005,860,1000),(80,1040,1190,1040),(80,825,520,825)]))],
 ["{date|Du quatrième jour du mois de Brumaire, l’an onze} de la République française. Acte de mariage de {jean|Jean Furet, âgé de trente ans, né à Saint-Silvain-Bas-le-Roc le vingt neuf mars 1772, cultivateur, demeurant à La Roche}, {pj|fils de Jean et de Jeanne Bouresse ses père et mère}, demeurant à La Roche,",
  "et de {marie|Marie Brody, âgée de vingt cinq ans, née à La Roussille le vingt neuf avril 1778}, {pm|fille majeure de François Brody et de défunte Marie Capillon}. Les publications ont été faites {pub|à Saint-Silvain-Bas-le-Roc le vingt cinq vendémiaire an onze}.",
  "En présence de {pere|François Brody, père de la future, demeurant à La Roussille, cultivateur, âgé de soixante et douze ans}, et de {temoins|René […], cousin du futur, Marie de Coudaise, cousine du futur, et Jean Villatte, parrain de la future}."],
 apports=[['Lu',"Les naissances des deux mariés, leurs parents, le grand-père Brody."],['À vérifier',"Le jour exact de brumaire et deux noms de témoins."]],h=20,
 mots=[['Brumaire',"Deuxième mois du calendrier républicain."],['Tisserand',"Il fabrique la toile."]])

lire('mariage-charles-demaison-nadaud-1821',"Charles Demaison épouse Françoise Nadaud",
 "À Clugnat, le mariage des parents de Jeanne. Charles est de La Faye-Chapon, Françoise de Rimondeix.",
 [1140,590,1905,1340],(1140,590,1.8421),
 [('date','lieu','La date',"Aujourd’hui sixième jour du mois de mars mil huit cent vingt un","Écrit en toutes lettres au début de l’acte.",[(45,45,700,40),(700,45,1060,45)]),
  ('charles','epoux','Le marié',"Charles Desmaison, propriétaire, né au village de la Faye-Chapon le vingt un brumaire an sept","Brumaire an VII : novembre 1798.",[(1060,130,1340,135),(30,180,1340,195),(30,235,500,235)]),
  ('pc','parent','Ses parents',"fils majeur d’Étienne Desmaison et de Catherine Portet, cultivateurs","Il y avait aussi des Portet dans l’autre branche de la famille.",[(505,235,1340,240),(40,285,900,285)]),
  ('fr','epoux','La mariée',"Françoise Nadaud, née à La Santarie, commune de Rimondeix, le premier floréal an sept","Floréal an VII : avril 1799.",[(700,305,1340,305),(30,345,880,345)]),
  ('pn','parent','Ses parents',"fille de Jean Baptiste Nadaud, cultivateur, et de défunte Marie Aujourd’hui","La mère est morte à La Santarie le 20 septembre 1806.",[(880,345,1340,350),(30,390,1330,385),(30,440,780,440)]),
  ('oncle','temoin','L’oncle du marié',"Antoine Desmaison, cultivateur, âgé de cinquante trois ans, oncle du contractant","",B(644,[(380,490,1330,495),(20,525,300,525)])),
  ('beauf','temoin','Le beau-frère du marié',"Jean Denoyer, cultivateur, âgé de trente huit ans, beau-frère du contractant","Ils demeurent à La Faye-Chapon.",B(644,[(40,545,1330,540),(30,575,1240,575)]))],
 ["{date|Aujourd’hui sixième jour du mois de mars mil huit cent vingt un}, devant Antoine Counet, maire de Clugnat, sont comparus {charles|Charles Desmaison, propriétaire, né au village de la Faye-Chapon le vingt un brumaire an sept}, {pc|fils majeur d’Étienne Desmaison et de Catherine Portet}, cultivateurs demeurant au dit village,",
  "et {fr|Françoise Nadaud, née à La Santarie, commune de Rimondeix, le premier floréal an sept}, {pn|fille mineure de Jean Baptiste Nadaud, cultivateur, et de défunte Marie Aujourd’hui}.",
  "Témoins : {oncle|Antoine Desmaison, cultivateur, âgé de cinquante trois ans, oncle du contractant}, et {beauf|Jean Denoyer, cultivateur, âgé de trente huit ans, beau-frère du contractant}."],
 apports=[['Lu',"Les naissances des mariés, leurs parents et deux témoins."],['Nouveau',"Un oncle, Antoine Demaison, né vers 1768, et un beau-frère Denoyer."]],h=20,
 mots=[['An sept',"L’année du calendrier républicain qui commence en septembre 1798."]])

lire('mariage-charles-geoffroy-demaison-1843',"Charles Geoffroy, maçon, épouse Jeanne Demaison",
 "Les parents d’Étienne se marient à Clugnat le 20 mars 1843. Le père de Charles est mort dans le Cher, celui de Jeanne à Clugnat. Les deux mères consentent.",
 [270,690,1010,1310],(270,690,1.8919),
 [('date','lieu','La date',"l’an mil huit cent quarante trois, le vingt mars, à onze heures du matin","",[(45,62,1280,60)]),
  ('charles','epoux','Le marié',"Geoffroy Charles, maçon, âgé de vingt huit ans, né à Clugnat le vingt six novembre mil huit cent quatorze","",[(20,188,1260,175),(20,230,100,230)]),
  ('pc','parent','Ses parents',"fils majeur de feu Geoffroy Pierre, décédé à Saulzais-le-Potier le onze juin mil huit cent seize, et d’Adenis Catherine","Le père, maçon, est mort dans le Cher. La mère est là et consent.",[(110,230,1260,215),(20,275,1280,265),(20,318,880,305)]),
  ('jeanne','epoux','La mariée',"Demaison Jeanne, sans profession, âgée de dix neuf ans, née à Clugnat le vingt neuf août mil huit cent vingt trois","",[(70,345,1260,330),(20,390,100,390)]),
  ('pj','parent','Ses parents',"fille mineure de feu Demaison Charles, décédé à Clugnat le seize mars mil huit cent trente neuf, et de Nadaud Françoise","La mère autorise le mariage.",[(110,390,1260,375),(20,435,1270,420),(20,480,100,480)]),
  ('oncle','temoin','Les témoins',"Jouandin Charles père, 70 ans, et Jouandin Charles fils, 22 ans, cultivateurs ; Demaison Jean, maçon, 48 ans, oncle de la mariée ; Talbot Pierre, maçon, 36 ans","Demaison Jean est un autre maçon de la famille.",B(568,[(20,268,1260,238),(20,312,1260,282),(20,352,1260,325),(20,398,1150,370)]))],
 ["{date|L’an mil huit cent quarante trois, le vingt mars, à onze heures du matin} […], sont comparus {charles|Geoffroy Charles, maçon, âgé de vingt huit ans, né à Clugnat le vingt six novembre mil huit cent quatorze}, {pc|fils majeur de feu Geoffroy Pierre, décédé à Saulzais-le-Potier le onze juin mil huit cent seize, et d’Adenis Catherine}, présente et consentante, demeurant avec son fils à La Faye-Chapon,",
  "et {jeanne|Demaison Jeanne, sans profession, âgée de dix neuf ans, née à Clugnat le vingt neuf août mil huit cent vingt trois}, {pj|fille mineure de feu Demaison Charles, décédé à Clugnat le seize mars mil huit cent trente neuf, et de Nadaud Françoise}.",
  "Témoins : {oncle|Jouandin Charles père, âgé de soixante dix ans, Jouandin Charles fils, âgé de vingt deux ans, Demaison Jean, maçon, âgé de quarante huit ans, oncle de la mariée, et Talbot Pierre, maçon, âgé de trente six ans}. Les comparants et leurs mères ont dit ne savoir signer."],
 apports=[['Lu',"Les naissances des mariés, la mort des deux pères et les témoins."],['Nouveau',"Demaison Jean, né vers 1795, frère de Charles, maçon."]],h=20)

# ---------- fiches matricules (coordonnées lues sur une vue de 1100 px de large)
V1=(0,0,0.6471);V2=(0,0,0.6344)
def fiche(fe,titre,resume,passages,lignes,vue,cadre=None,apports=None,mots=None,h=14):
    lire(fe,titre,resume,cadre or [0,0,*Image.open(SI+fe+'-1.jpg').size],vue,passages,lignes,apports=apports,mots=mots,h=h)

fiche('registre-matricule-francois-floquet-1879-frere-pierre',"François, le frère condamné puis réhabilité",
 "La fiche militaire de François, frère de Pierre. Elle raconte une condamnation à 16 ans, deux ans et demi d’Algérie, une réhabilitation et la poste.",
 [('nom','epoux','Le soldat',"Floquet François, matricule 934","",[(190,125,560,125,40),(190,150,300,150)]),
  ('ne','epoux','Sa naissance',"Né le 15 juin 1879 à Boussac-Bourg, résidant à La Cellette, cultivateur","",[(105,235,590,235),(110,258,590,258),(105,282,590,282),(105,305,400,305)]),
  ('parents','parent','Ses parents',"fils de Pierre et de Dumery Madeleine","Le frère de Pierre, le père d’Ernestine.",[(100,328,590,328)]),
  ('corps','temoin','Son physique',"1 m 62, cheveux et yeux châtain foncé, menton à fossette, visage ovale","",[(670,235,1000,235),(670,255,1000,255),(670,278,1000,278),(670,303,900,303)]),
  ('peine','doute','La condamnation',"Condamné le 27 octobre 1895 par la cour d’assises de la Creuse à un an de prison pour vol, admis à la libération conditionnelle","Il avait 16 ans.",[(125,600,650,600),(125,623,640,623),(125,645,660,645),(125,668,660,668),(125,690,450,690)]),
  ('algerie','lieu','Le service en Algérie',"Incorporé au 1er bataillon d’infanterie légère d’Afrique le 7 décembre 1900 ; campagne en Algérie jusqu’au 19 janvier 1903","Les « bataillons d’Afrique » recevaient les jeunes gens déjà condamnés.",[(125,708,540,708),(135,750,620,750),(135,772,625,772),(135,793,630,793),(125,815,650,815),(125,833,650,833)]),
  ('rehab','temoin','La réhabilitation',"Réhabilité par la cour d’appel d’Agen le 4 novembre 1903","La condamnation est effacée. Agen, sans doute parce que le 7e de ligne était en garnison à Cahors.",[(185,916,620,916),(115,938,625,938),(150,962,600,962),(150,983,560,983)]),
  ('postes','lieu','La poste',"Facteur à Bétête ; affecté au Trésor et postes aux armées en 1917 ; libéré le 10 novembre 1928","",[(120,1018,580,1018),(130,1195,560,1195),(130,1222,560,1222),(130,1245,560,1245),(130,1265,560,1265),(130,1286,560,1286),(320,1390,470,1390)])],
 ["{nom|Floquet François, matricule 934}. {ne|Né le 15 juin 1879 à Boussac-Bourg, résidant à La Cellette, cultivateur}, {parents|fils de Pierre et de Dumery Madeleine}. {corps|1 m 62, cheveux et yeux châtain foncé, menton à fossette, visage ovale}.",
  "{peine|Condamné le 27 octobre 1895 par la cour d’assises de la Creuse à un an de prison pour vol (libération conditionnelle)}. {algerie|Incorporé au 1er bataillon d’infanterie légère d’Afrique le 7 décembre 1900, puis au 7e de ligne, en congé le 19 septembre 1903}.",
  "{rehab|Réhabilité par la cour d’appel d’Agen le 4 novembre 1903}. {postes|Affecté au Trésor et postes aux armées, puis facteur à Bétête jusqu’en 1925 ; libéré le 10 novembre 1928}."],V1,
 apports=[['Lu',"Ses services, sa peine et sa réhabilitation."],['À noter',"Certificat de bonne conduite à la fin de son service."]],
 mots=[['Cour d’assises',"Elle juge les crimes."],['Réhabilitation',"Elle efface la condamnation."]])

fiche('registre-matricule-michel-floquet-1874-frere-pierre',"Michel, père de six enfants",
 "La fiche de Michel, frère de Pierre. Il fait son service de 1895 à 1898, puis la guerre à l’arrière, au train et à la pyrotechnie de Bourges.",
 [('nom','epoux','Le soldat',"Floquet Michel, matricule 710","",[(190,95,500,95,35),(190,122,300,122)]),
  ('ne','epoux','Sa naissance',"Né le 24 février 1874 à Boussac-Bourg, résidant à Tercillat, cultivateur","",[(105,210,590,210),(105,233,590,233),(105,255,590,255),(105,278,400,278)]),
  ('parents','parent','Ses parents',"fils de Pierre et de Dumery Madeleine","",[(100,300,590,300)]),
  ('active','lieu','Le service',"Au 107e d’infanterie du 14 novembre 1895 au 17 septembre 1898 ; soldat de 1re classe","",[(130,575,650,575),(130,598,650,598),(130,620,650,620),(130,642,640,642),(130,665,630,665),(130,687,560,687),(250,715,630,715)]),
  ('periodes','temoin','Les périodes d’exercice',"Deux périodes au 78e, en 1901 et 1904","",[(135,1048,570,1048),(135,1070,570,1070),(135,1092,570,1092),(280,1112,570,1112)]),
  ('guerre','lieu','La guerre',"91e territorial en août 1914, train en janvier 1916, pyrotechnie de Bourges en avril 1916, puis artillerie","Il a 40 ans à la mobilisation.",[(130,1195,570,1195),(115,1222,580,1222),(115,1246,580,1246),(115,1270,580,1270),(115,1292,570,1292)]),
  ('fin','parent','Le retour',"Détaché agricole à Bétête en 1917, père de six enfants ; démobilisé le 2 décembre 1918, il se retire à Tercillat","",[(115,1313,590,1313),(115,1333,590,1333),(115,1355,590,1355),(150,1378,560,1378),(115,1420,420,1420),(115,1440,420,1440)])],
 ["{nom|Floquet Michel, matricule 710}. {ne|Né le 24 février 1874 à Boussac-Bourg, résidant à Tercillat, cultivateur}, {parents|fils de Pierre et de Dumery Madeleine}.",
  "{active|Au 107e d’infanterie de 1895 à 1898, soldat de 1re classe}. {periodes|Deux périodes d’exercice au 78e en 1901 et 1904}.",
  "{guerre|Rappelé en août 1914 au 91e territorial, passé au train puis détaché à la pyrotechnie de Bourges, puis à l’artillerie}. {fin|Détaché agricole à Bétête en 1917, père de six enfants ; démobilisé le 2 décembre 1918, il se retire à Tercillat}."],V1,
 apports=[['Lu',"Ses affectations et ses six enfants."],['À chercher',"Les noms de ses six enfants."]],
 mots=[['Territorial',"Régiment des hommes les plus âgés."]])

fiche('registre-matricule-michel-floquet-1893-frere-ernestine',"Michel, prisonnier à Verdun",
 "La fiche du frère aîné d’Ernestine : disparu à Bras, près de Verdun, le 9 avril 1916, prisonnier à Gardelegen, rentré en janvier 1919.",
 [('nom','epoux','Le soldat',"Floquet Michel, matricule 756","",[(190,90,420,90,35),(175,113,300,113)]),
  ('ne','epoux','Sa naissance',"Né le 18 février 1893 à Tercillat, cultivateur à Châtelus-Malvaleix","",[(105,183,590,183),(105,205,590,205),(105,225,590,225),(105,245,590,245)]),
  ('parents','parent','Ses parents',"fils de Pierre et de Geoffroy Zélie","C’est bien notre famille : le frère d’Ernestine.",[(105,267,590,267)]),
  ('corps','temoin','Son physique',"1 m 75, cheveux bruns, yeux marron, visage ovale","",[(665,200,990,200),(665,218,990,218),(665,235,990,235),(665,283,900,283)]),
  ('soutien','temoin','Soutien de famille',"Classé soutien de famille le 11 novembre 1913","L’armée reconnaît que sa famille a besoin de lui.",[(105,438,660,438,16)]),
  ('corps1','lieu','Au 78e',"Incorporé le 28 novembre 1913 au 78e d’infanterie, caporal le 8 octobre 1915","",[(100,547,640,547),(100,567,400,567)]),
  ('bras','doute','La capture',"Disparu le 9 avril 1916 au combat de Bras (Meuse) ; prisonnier à Gardelegen","",[(400,567,650,567),(110,585,650,585),(110,607,640,607),(110,628,300,628)]),
  ('retour','lieu','Le retour',"Rapatrié le 20 janvier 1919 ; service auxiliaire pour des varices ; démobilisé à Châtelus","",[(110,643,630,643),(110,662,640,662),(110,680,330,680),(110,728,610,728),(110,748,610,748),(110,766,610,766),(110,800,650,800),(110,830,480,830)]),
  ('apres','parent','Ensuite',"Père de deux enfants en 1923 ; à Genouillac, village de Fromenteau, en 1925","",[(110,875,600,875),(645,950,990,950),(645,967,990,967)])],
 ["{nom|Floquet Michel, matricule 756}. {ne|Né le 18 février 1893 à Tercillat, cultivateur à Châtelus-Malvaleix}, {parents|fils de Pierre et de Geoffroy Zélie}. {corps|1 m 75, cheveux bruns, yeux marron, visage ovale}. {soutien|Classé soutien de famille le 11 novembre 1913}.",
  "{corps1|Incorporé au 78e d’infanterie le 28 novembre 1913, caporal le 8 octobre 1915}. {bras|Disparu le 9 avril 1916 au combat de Bras (Meuse), prisonnier à Gardelegen}.",
  "{retour|Rapatrié le 20 janvier 1919, classé au service auxiliaire pour des varices, démobilisé le 2 septembre 1919, il se retire à Châtelus-Malvaleix}. {apres|Père de deux enfants en 1923 ; à Genouillac, village de Fromenteau, en 1925}."],V2,
 apports=[['Lu',"Ses services et sa captivité."],['Non dit',"Sa compagnie : le journal du 78e ne le nomme pas."]],
 mots=[['Rapatrié',"Ramené d’Allemagne après l’armistice."]])

fiche('registre-matricule-pierre-floquet',"Pierre, exempté pour son pied",
 "La fiche du père d’Ernestine. Un pied gauche déformé le tient loin du service et, en 1914, à l’arrière.",
 [('nom','epoux','Le soldat',"Floquet Pierre, matricule 1606","",[(190,95,480,95,40),(190,150,320,150)]),
  ('ne','epoux','Sa naissance',"Né le 27 août 1868 à Préveranges, résidant à Boussac-Bourg, cultivateur","",[(110,230,590,230),(110,253,590,253),(110,276,590,276),(110,298,590,298)]),
  ('parents','parent','Ses parents',"fils de Pierre et de Dumery Madeleine","",[(110,322,590,322)]),
  ('corps','temoin','Son physique',"1 m 74, cheveux châtains, yeux bruns, nez fort, visage ovale","",[(665,228,960,228),(665,248,960,248),(665,268,960,268),(665,290,960,290)]),
  ('exempt','doute','Exempté',"Exempté en 1888 pour « déformation du pied gauche »","",[(115,475,640,475)]),
  ('aux','lieu','En 1914',"Classé service auxiliaire le 22 décembre 1914 pour « déformation légère du pied gauche »","Il a 46 ans. Il ne part pas au front.",[(150,1155,560,1155),(150,1175,560,1175),(150,1197,560,1197),(150,1218,500,1218)]),
  ('liberation','lieu','Libéré',"Libéré du service le 30 novembre 1918","",[(310,1332,540,1332)])],
 ["{nom|Floquet Pierre, matricule 1606}. {ne|Né le 27 août 1868 à Préveranges, résidant à Boussac-Bourg, cultivateur}, {parents|fils de Pierre et de Dumery Madeleine}. {corps|1 m 74, cheveux châtains, yeux bruns, nez fort, visage ovale}.",
  "{exempt|Exempté en 1888 pour « déformation du pied gauche »}. {aux|Classé service auxiliaire le 22 décembre 1914 pour « déformation légère du pied gauche »}. {liberation|Libéré le 30 novembre 1918}."],V2,
 apports=[['Lu',"Son physique, son exemption et la date de sa libération."],['Aucun service noté',"La fiche ne porte aucune unité."]])

fiche('registre-matricule-pierre-gabriel-floquet-1876-frere-pierre',"Pierre Gabriel, le coude raide",
 "Le frère cadet de Pierre est exempté en 1897 à cause d’un coude, puis repris au service auxiliaire en 1917.",
 [('nom','epoux','Le soldat',"Floquet Pierre Gabriel, matricule 1856","",[(130,75,480,75,35),(135,132,360,132)]),
  ('ne','epoux','Sa naissance',"Né le 18 novembre 1876 à Boussac-Bourg, résidant à Tercillat, cultivateur","",[(100,215,560,215),(100,240,560,240),(100,262,560,262),(100,286,560,286)]),
  ('parents','parent','Ses parents',"fils de Pierre et de Dumery Madeleine","",[(100,310,560,310)]),
  ('exempt','doute','Exempté',"Exempté en 1897 pour « arthrite chronique du coude droit et pointe de hernie à droite »","",[(100,462,620,462),(100,485,580,485)]),
  ('aux','lieu','Repris en 1917',"Classé service auxiliaire le 27 mars 1917 pour « ankylose incomplète du coude droit » ; incorporé au 112e d’artillerie","",[(105,1173,555,1173),(105,1192,555,1192),(105,1210,555,1210),(105,1228,555,1228),(105,1248,555,1248)]),
  ('agri','lieu','À la ferme',"Détaché agricole à La Cellette le 1er décembre 1917 ; démobilisé le 7 février 1919","",[(105,1268,555,1268),(105,1290,555,1290),(105,1308,555,1308),(105,1328,555,1328),(105,1348,300,1348)]),
  ('medaille','temoin','La médaille',"Certificat de bonne conduite et médaille commémorative","",[(115,1372,560,1372),(115,1434,520,1434)])],
 ["{nom|Floquet Pierre Gabriel, matricule 1856}. {ne|Né le 18 novembre 1876 à Boussac-Bourg, résidant à Tercillat, cultivateur}, {parents|fils de Pierre et de Dumery Madeleine}.",
  "{exempt|Exempté en 1897 pour une arthrite du coude droit et une hernie}. {aux|Classé service auxiliaire le 27 mars 1917, incorporé au 112e d’artillerie}. {agri|Détaché agricole à La Cellette le 1er décembre 1917, démobilisé le 7 février 1919}. {medaille|Certificat de bonne conduite, médaille commémorative}."],V2,
 apports=[['Lu',"Son exemption, son service et sa démobilisation."]])

# ---------- baptêmes et naissances (coordonnées de l'image d'origine)
O=(0,0,1)
lire('bapteme-jeanne-floquet-1676-vijon',"Jeanne, fille de Silvain (1676)",
 "Le baptême de Jeanne, en novembre 1676 à Vijon. Ses deux parents sont nommés, et mariés.",
 [1045,995,1925,1280],O,
 [('date','lieu','La date',"Le 9 novembre 1676 a été baptisée Jeanne","",[(1115,1088,1875,1055,14)]),
  ('parents','parent','Les parents',"fille de Silvain Floquet et de Marguerite Desbordes, sa femme","Le même couple que les parents de Jean, l’ancêtre direct.",[(1115,1116,1880,1072,14)]),
  ('marraine','temoin','La marraine',"Parrain (nom mal lisible) et marraine, Jeanne Desbordes (lecture probable)","Sans doute une parente de la mère.",[(1117,1140,1750,1093,13)]),
  ('cure','temoin','Le curé',"fait par moi, curé soussigné ; le parrain et la marraine ne savent pas signer","",[(1120,1164,1868,1114,13),(1120,1188,1720,1153,13)])],
 ["{date|Le 9 novembre 1676 a été baptisée Jeanne}, {parents|fille de Silvain Floquet et de Marguerite Desbordes, sa femme}. {marraine|Son parrain … et sa marraine Jeanne Desbordes}. {cure|Fait par moi, curé de Vijon ; le parrain et la marraine ont dit ne savoir signer}."],
 apports=[['Lu',"Les prénoms, les parents et la date."],['Lecture probable',"Le nom de la marraine."]],
 mots=[['Marguillier',"Celui qui tient les comptes de l’église."]])

lire('bapteme-jeanne-floquet-1680-vijon',"Une autre Jeanne (1680)",
 "En mars 1680, Silvain et Marguerite font baptiser une autre fille appelée Jeanne. Le curé a laissé en blanc le nom de la mère.",
 [1045,590,1825,800],O,
 [('date','lieu','La date',"Le treizième de mars 1680 a été baptisée Jeanne","",[(1085,650,1755,616,14)]),
  ('parents','parent','Les parents',"fille de Silvain Floquet et de Marguerite … sa femme","Le nom de famille de la mère est resté en blanc : un trait le remplace.",[(1078,676,1785,636,14)]),
  ('cure','temoin','Le curé',"Signé par le curé ; les parrain et marraine ne savent pas signer","",[(1078,701,1780,663,13),(1078,722,1760,683,13),(1078,742,1760,705,13)])],
 ["{date|Le 13 mars 1680 a été baptisée Jeanne}, {parents|fille de Silvain Floquet et de Marguerite …, sa femme}. {cure|Fait par moi, curé ; le parrain et la marraine ont dit ne savoir signer}."],
 apports=[['Lu',"Les prénoms, le père et la date."],['Non écrit',"Le nom de famille de la mère."]])

def Z(h,*ls): return [(a,b_,c,d,h) for a,b_,c,d in ls]

lire('naissance-leonard-floquet-1769',"Léonard, fils de François et de Berthe (1769)",
 "Le baptême de Léonard à Clugnat. Son père est métayer, son parrain est son grand-père Savignat.",
 [415,772,1110,1032],O,
 [('date','lieu','La date',"Le 6 janvier 1769 est né et a été baptisé","",Z(14,(438,803,1056,787),(435,840,1042,821))),
  ('parents','parent','Les parents',"Léonard, fils de François Floquet et de Gilberthe Savignat, sa femme, métayer","Au mariage de 1768, sa mère est appelée Berthe.",Z(14,(433,877,1093,848))),
  ('lieu','lieu','La métairie',"au domaine de Bussière, en cette paroisse","",Z(14,(438,914,720,903))),
  ('parrain','temoin','Le parrain et la marraine',"Léonard Savignat, son grand-père, et Anne Grandjean, sa tante par alliance, qui ne savent signer","Anne Grandjean s’est mariée le même jour que Berthe, avec René Savignat.",Z(14,(730,903,1078,890),(433,951,1067,930),(433,985,1083,959),(430,1019,620,1012)))],
 ["{date|Le 6 janvier 1769 est né et a été baptisé} {parents|Léonard, fils de François Floquet et de Gilberthe Savignat sa femme, métayer} {lieu|au domaine de Bussière en cette paroisse}. {parrain|A été parrain Léonard Savignat son grand-père, et marraine Anne Grandjean sa tante par alliance, lesquels n’ont su signer}."],
 apports=[['Lu',"Les parents, le lieu et le parrain."],['Confirme',"Le mariage de 1768 : le grand-père est bien Léonard Savignat."]],
 mots=[['Métayer',"Il cultive la terre d’un autre et partage la récolte."]])

lire('naissance-michel-floquet-frere-ernestine',"Michel, le frère aîné d’Ernestine",
 "L’acte de naissance de Michel en 1893. En marge, son mariage de 1919 et son décès de 1965.",
 [20,90,1040,530],O,
 [('date','lieu','La date',"Le 18 février 1893, à 2 heures du matin, au domicile de son père à Viviers","",Z(12,(337,108,1005,112),(337,190,1005,197),(337,206,720,210),(337,247,760,250))),
  ('parents','parent','Les parents',"de Pierre Floquet, cultivateur, 24 ans, et de Zélie Geoffroy, son épouse, 19 ans","",Z(12,(337,268,1005,278),(337,294,800,298))),
  ('prenom','epoux','L’enfant',"prénom de Michel","",Z(12,(337,325,720,328))),
  ('grandpere','temoin','Le grand-père témoin',"Floquet Pierre, fermier, 52 ans, à Viviers, grand-père paternel ; il ne sait pas signer","",Z(12,(337,347,1005,352),(337,369,1005,374),(337,389,620,393),(337,478,1000,490))),
  ('mariage','epoux','En marge : le mariage',"Marié à Châtelus le 2 décembre 1919 avec Marie Germaine Gendraux","Une épouse que l’arbre ne connaissait pas encore.",Z(11,(97,284,172,246),(86,333,260,236),(86,371,292,246),(94,390,247,317))),
  ('deces','parent','En marge : le décès',"Décédé à Genouillac le 23 juin 1965","",Z(11,(127,446,322,386),(146,480,315,423)))],
 ["{date|Le 18 février 1893, deux heures du matin, à Viviers}, {parents|de lui déclarant, Pierre Floquet, cultivateur, et de Zélie Geoffroy son épouse, 19 ans}, a été déclaré {prenom|Michel}.",
  "{grandpere|En présence de Floquet Pierre, fermier, 52 ans, grand-père paternel, qui a dit ne savoir signer}. {mariage|En marge : marié à Châtelus le 2 décembre 1919 avec Marie Germaine Gendraux}. {deces|Décédé à Genouillac le 23 juin 1965}."],
 apports=[['Nouveau',"Sa femme et la date de sa mort."],['Lu',"L’adresse de la famille en 1893 : Viviers, à Tercillat."]])

lire('naissance-zelie-geoffroy',"La naissance de Zélie (1873)",
 "L’acte de Marie-Zélie Geoffroy, née à Clugnat en 1873. La marge donne sa mort en 1966.",
 [30,885,940,1310],O,
 [('date','lieu','La date et le lieu',"Déclarée le 6 septembre 1873 ; née le jour même à 7 heures du matin, au Courtioux","",Z(11,(309,923,919,923),(309,1045,919,1047),(287,1067,900,1068))),
  ('pere','parent','Le père',"Étienne Geoffroy, maçon, 28 ans, au Courtioux","",Z(11,(706,997,926,997),(287,1021,925,1022))),
  ('mere','parent','La mère',"Marie Berthomier, 22 ans, sa femme","",Z(11,(296,1093,935,1095),(287,1117,720,1118))),
  ('prenom','epoux','L’enfant',"prénoms de Marie-Zélie","",Z(11,(300,1140,880,1142))),
  ('temoins','temoin','Les témoins',"Louis Brunet, instituteur, et Claude Cousset, limonadier","",Z(11,(290,1165,925,1167),(287,1188,925,1190))),
  ('deces','parent','En marge',"Décédée à Châtelus-Malvaleix le 19 mai 1966","Cela concorde avec la table des successions.",Z(11,(68,1064,240,1064),(68,1088,240,1088),(68,1113,278,1113))),
  ('signe','temoin','La signature',"Geoffroy","Étienne signe.",Z(16,(322,1292,440,1292)))],
 ["{date|Le 6 septembre 1873, née le jour même au Courtioux}. {pere|Comparant Étienne Geoffroy, maçon, 28 ans}, {mere|et Marie Berthomier sa femme, 22 ans}. {prenom|Prénoms : Marie-Zélie}. {temoins|Témoins : Louis Brunet, instituteur, et Claude Cousset, limonadier}. {signe|Signé Geoffroy}. {deces|En marge : décédée à Châtelus-Malvaleix le 19 mai 1966}."],
 apports=[['Lu',"Ses parents, son village et la date de sa mort."]])

_m,m1,m2=montage('Furet-naissance-1813-montage.jpg',[(SI+'naissance-marie-furet-1813-1.jpg',(1180,1180,1970,1400)),(SI+'naissance-marie-furet-1813-2.jpg',(60,20,960,400))])
page('naissance-marie-furet-1813','naissance-marie-furet-1813',_m,"La naissance de Marie Furet (1813)",[0,0,900,614],
 "L’acte commence au bas d’une page et se termine en haut de la suivante. Les deux bandes sont mises bout à bout.",
 [('date','lieu','La date',"Le 26 octobre 1813, à 10 heures, à Saint-Silvain-Bas-le-Roc","",[m1(1222,1208,1942,1200,14),m1(1220,1251,1947,1236,14),m1(1220,1284,1945,1270,14)]),
  ('pere','parent','Le père',"Jean Furet, 40 ans, cultivateur à La Roche","",[m1(1222,1318,1950,1304,14),m1(1220,1349,1914,1335,14)]),
  ('enfant','epoux','L’enfant',"une fille née le jour même à 4 heures du matin","",[m1(1222,1375,1942,1361,12),m2(291,68,921,55,14)]),
  ('mere','parent','La mère',"Marie Brody, son épouse","",[m2(278,104,921,94,14)]),
  ('prenom','epoux','Le prénom',"Marie Furet","Son acte de mariage la dit née en 1816 ; c’est celui-ci qui a raison.",[m2(285,139,928,129,14),m2(89,145,246,180,16)]),
  ('temoins','temoin','Les témoins',"Antoine Bonneaud, 40 ans, cultivateur, et Gilbert Chambreaud, 50 ans, tisserand à La Roche ; personne ne signe","",[m2(288,171,934,161,14),m2(288,206,953,190,14),m2(288,235,895,226,14),m2(288,264,953,251,14),m2(288,300,895,283,14)])],
 ["{date|Le vingt-six octobre 1813, devant le maire de Saint-Silvain-Bas-le-Roc}, {pere|a comparu Jean Furet, quarante ans, cultivateur à La Roche}, {enfant|qui a présenté une enfant du sexe féminin née à quatre heures du matin}, {mere|de Marie Brody son épouse}, {prenom|prénommée Marie Furet}. {temoins|Témoins : Antoine Bonneaud et Gilbert Chambreaud ; le père et les témoins ne savent signer}."],
 apports=[['Lu',"La date exacte et les parents."]])

# ---------- tables décennales
lire('table-decenale-mariage-floquet-dumery',"Table des mariages : Floquet et Dumery",
 "La liste des mariages de Préveranges sur dix ans. Deux Floquet s’y marient : Pierre en 1868, et une Marie en 1869.",
 [960,60,1730,960],O,
 [('pierre','epoux','Le mariage de 1868',"Floquet, Pierre et Dumery, Madeleine, 10 août 1868","Les grands-parents d’Ernestine.",Z(17,(980,934,1712,917))),
  ('marie','temoin','Une Marie Floquet',"Dumontet, Jacques et Floquet, Marie, 15 novembre 1869","Le lien avec Pierre n’est pas établi.",Z(17,(980,748,1712,731)))],
 ["{marie|Dumontet, Jacques et Floquet, Marie : 15 novembre 1869}.","{pierre|Floquet, Pierre et Dumery, Madeleine : 10 août 1868}."],
 apports=[['Lu',"Les noms et la date."],['À chercher',"Qui était cette Marie Floquet."]],
 mots=[['Table décennale',"La liste, sur dix ans, des naissances, mariages et décès d’une commune."]])

lire('table-decenale-naissance-pierre-floquet',"Table des naissances : Pierre Floquet",
 "La liste des naissances de Préveranges. Pierre y est, avec d’autres Floquet nés ces années-là.",
 [215,795,810,980],O,
 [('pierre','epoux','Pierre',"Floquet Pierre, 27 août 1868","Le père d’Ernestine. Il est né dix-sept jours après le mariage de ses parents.",Z(14,(322,948,775,944))),
  ('autres','temoin','D’autres Floquet',"Joseph, 25 août 1868 ; Solange Madeleine, 12 novembre 1864 ; Marie, 10 juin 1872 ; Marie, 29 mai 1872","Plusieurs familles Floquet vivent à Préveranges ; aucun lien n’est établi ici.",Z(14,(322,822,775,820),(322,855,780,852),(322,886,775,884),(322,917,775,914)))],
 ["{autres|Floquet Joseph, 25 août 1868. Floquet Solange Madeleine, 12 novembre 1864. Floquet Marie, 10 juin 1872. Floquet Marie, 29 mai 1872.}","{pierre|Floquet Pierre, 27 août 1868.}"],
 apports=[['Lu',"Les noms et les dates."],['Non dit',"La table ne nomme pas les parents."]])

lire('tabledecenale-naissance-floquet-ernestine',"Table des naissances : Ernestine et Jean André",
 "La liste des naissances de La Cellette. Sous Ernestine, un Jean André né en 1902 que l’arbre ne connaissait pas.",
 [945,255,1610,430],O,
 [('ernestine','epoux','Ernestine',"Floquet Angèle Ernestine, 22 septembre 1900","",Z(13,(1000,367,1545,367))),
  ('jean','temoin','Jean André',"Floquet Jean André, 12 mars 1902","Un frère, ou un cousin : la table ne nomme pas les parents.",Z(13,(1000,396,1198,394),(1385,396,1540,394)))],
 ["{ernestine|Floquet Angèle Ernestine : 22 septembre 1900}.","{jean|Floquet Jean André : 12 mars 1902}."],
 apports=[['Lu',"Les deux noms et les dates."],['Nouveau',"Un Jean André Floquet, né deux ans après Ernestine dans la même commune."]])

# ---------- cadastre : états de section, plans et matrices
ET=[['État de section',"La liste, dressée avec le plan, de chaque parcelle et de son propriétaire."],['Mn et cour',"Maison et cour."]]
def cad(fe,titre,resume,cadre,passages,lignes,apports,mots=ET,n=1):
    lire(fe,titre,resume,cadre,O,passages,lignes,n=n,apports=apports,mots=mots)

cad('cadastre-faye-chapon-parcelles-1',"La Faye-Chapon : les Demaison","La liste des parcelles du hameau, avec leur propriétaire. Jean et Charles Demaison y ont des jardins et une part de maison.",
 [390,180,1010,1130],
 [('jardin','parent','Le jardin de Jean',"Desmaisons Jean, n° 1173, jardin","",Z(14,(407,482,999,478))),
  ('indivis','parent','Un jardin à deux',"Jean et Charles Desmaisons, n° 1174, jardin","Chacun en a la moitié.",[R((405,512,999,590))]),
  ('maison','epoux','La maison',"Jean et Charles Desmaisons et Jean Desnoyers, n° 1175, maison","La maison est partagée à trois.",[R((405,605,999,708))]),
  ('geoffroy','temoin','Un autre Geoffroy',"Geoffroid Gilbert, n° 1176, maison","Parenté avec Charles non établie.",Z(14,(407,741,999,737)))],
 ["{jardin|Desmaisons Jean, aîné, n° 1173, jardin.} {indivis|Desmaisons Jean et Desmaisons Charles, n° 1174, jardin.}","{maison|Desmaisons Jean, Desmaisons Charles et Desnoyers Jean, n° 1175, maison.} {geoffroy|Geoffroid Gilbert, n° 1176, maison.}"],
 [['Lu',"Les noms et les numéros."],['À voir',"La même maison sur le plan du cadastre."]])

cad('cadastre-faye-chapon-parcelles-2',"La Faye-Chapon : les terres de Charles Demaison","La suite de la liste. La maison de Charles Geoffroy (n° 1198) est alors à la famille Jouandin ; il l’achète en 1858.",
 [390,180,1700,1160],
 [('charles','parent','Le jardin de Charles',"Desmaisons Charles à La Faye-Chapon, n° 1196, jardin","",Z(15,(418,321,998,314))),
  ('future','lieu','La future maison Geoffroy',"n° 1198, maison, grange et cour : propriétaire Jouandin Charles (lecture)","Charles Geoffroy la détient à partir de 1858.",Z(16,(418,400,998,398))),
  ('chataig','parent','Deux châtaigneraies',"Desmaisons Charles, n° 1211, et Desmaisons Jean, n° 1212, châtaigneraies","",Z(14,(418,999,998,999),(418,1041,998,1041))),
  ('terres','parent','Deux terres',"Desmaisons Charles, n° 1229, terre ; Desmaisons Jean, n° 1230","",Z(14,(1026,1074,1597,1072),(1026,1116,1597,1114)))],
 ["{charles|Desmaisons Charles à la Faye Chapon, n° 1196, jardin.} {future|Jouandin Charles, n° 1198, maison, grange et cour.}","{chataig|Desmaisons Charles, n° 1211, châtaigneraie. Desmaisons Jean, n° 1212, châtaigneraie.} {terres|Desmaisons Charles, n° 1229, terre. Desmaisons Jean, n° 1230.}"],
 [['Lu',"Les noms et les numéros."],['Lecture probable',"Le nom Jouandin."]])

cad('cadastre-courtiaux-parcelles-1',"Les Courtiaux : les Berthomier","La liste des parcelles des Courtiaux. Jean Berthomier le père et Jean le fils y ont chacun une maison.",
 [1030,180,1620,1160],
 [('cheneviere','parent','La chènevière',"Barthomier Jean père, aîné, n° 269, chènevière","Une chènevière est un champ de chanvre.",Z(16,(1046,396,1610,396))),
  ('fils','epoux','La maison du fils',"Barthomier Jean fils, aîné, n° 277, maison et cour","Notée démolie en 1879.",Z(18,(1046,773,1610,773))),
  ('pere','epoux','Le père',"Barthomier Jean père, n° 281, jardin, et n° 282, maison et cour","",Z(18,(1046,1025,1610,1025),(1046,1064,1610,1064)))],
 ["{cheneviere|Barthomier Jean père, n° 269, chènevière.}","{fils|Barthomier Jean fils, aîné, au Courtioux, n° 277, maison et cour.} {pere|Barthomier Jean père, n° 281, jardin ; n° 282, maison et cour.}"],
 [['Lu',"Les trois numéros de la famille."]],mots=ET+[['Chènevière',"Un petit champ de chanvre près de la maison."]])

cad('cadastre-courtiaux-parcelles-2',"Les Courtiaux : Clément Berthomier","La suite de la liste : Clément, frère de Jean, a sa maison au n° 388 et plusieurs terres.",
 [390,180,1660,1160],
 [('t354','parent','Des terres',"Barthomier Clément, aîné, n° 354, terre, et n° 356, bruyère","",Z(14,(406,388,990,386),(406,466,990,462),(406,486,700,484))),
  ('pature','parent','Une pâture',"Barthomier Clément, aîné, n° 374, pâture","",Z(16,(1047,400,1649,400))),
  ('maison','epoux','La maison',"Barthomier Clément, aîné, au Courtioux, n° 388, maison, grange et cour","Elle passe à son fils Sébastien, qui la vend en 1856.",Z(20,(1047,1028,1649,1024))),
  ('jardin','parent','Le jardin',"n° 389, jardin","",Z(14,(1047,1108,1649,1106)))],
 ["{t354|Barthomier Clément, n° 354, terre, et n° 356, bruyère.} {pature|N° 374, pâture.}","{maison|Barthomier Clément aîné, au Courtioux, n° 388, maison, grange et cour.} {jardin|N° 389, jardin.}"],
 [['Lu',"Les numéros et la maison."]])

cad('cadastre-faye-chapon-plan',"Le plan de La Faye-Chapon","Le plan du cadastre : le médaillon agrandit le hameau, maison par maison.",
 [2400,340,2950,680],
 [('g','epoux','La maison de Charles Geoffroy',"le bâtiment n° 1198","C’est là qu’il meurt en 1880, puis Jeanne Demaison en 1896.",[R((2708,369,2766,406))]),
  ('d','parent','La maison des Demaison',"le bâtiment n° 1175","",[R((2638,563,2663,589))])],
 ["{g|N° 1198 : la maison de Charles Geoffroy.}","{d|N° 1175 : la maison des Demaison.}"],
 [['Lu',"Les numéros sur le plan."],['Aujourd’hui',"Le bâtiment n° 1198 est toujours là."]],mots=[['Médaillon',"Un hameau redessiné à plus grande échelle dans un coin du plan."]])

cad('cadastre-courtiaux-plan',"Le plan des Courtiaux","Le médaillon du hameau montre les trois maisons des Berthomier.",
 [60,1390,780,1860],
 [('clement','epoux','La maison de Clément',"le bâtiment n° 388","",[R((295,1522,339,1568))]),
  ('fils','epoux','La maison de Jean fils',"le n° 277","Notée démolie en 1879.",[R((600,1708,625,1731))]),
  ('pere','epoux','La maison de Jean père',"le n° 282","",[R((694,1661,737,1706))])],
 ["{clement|N° 388 : la maison de Clément.}","{fils|N° 277 : la maison de Jean fils.} {pere|N° 282 : la maison de Jean père.}"],
 [['Lu',"Les trois numéros sur le plan."]],mots=[['Médaillon',"Un hameau redessiné à plus grande échelle dans un coin du plan."]])

cad('cadastre-heritiers-geoffroy',"Les héritiers de Charles Geoffroy","La page du propriétaire : le nom barré est celui des héritiers de Charles Geoffroy, le grand-père. Leurs neuf parcelles sont vendues en 1846.",
 [1000,40,1950,760],
 [('nom','epoux','Le propriétaire barré',"Geoffroy, les héritiers de Charles, à La Faye-Chapon","Charles l’aîné est mort en 1807.",Z(18,(1160,104,1612,106))),
  ('parcelles','lieu','Les neuf parcelles',"Bruyère, terres, pâture et pré, sections E","",[R((1081,322,1580,560))]),
  ('total','doute','Le total',"3 hectares 43 ares 20 centiares","",Z(16,(1482,322,1545,322))),
  ('vente','parent','La vente',"1846 : les parcelles passent à d’autres folios","",[R((1040,318,1078,560))])],
 ["{nom|Geoffroy, les héritiers de Charles, à La Faye-Chapon.}","{parcelles|E 457, 458, 1047, 1658, 1066, 1067, 1084, 1118, 1819 : bruyère, terres, pâture, pré.} {total|Total : 3 hectares 43 ares 20 centiares.} {vente|Vendu en 1846.}"],
 [['Lu',"Le nom, les parcelles et la surface."]],mots=[['Folio',"La page d’un propriétaire dans le registre."],['Are',"Cent mètres carrés."]])

cad('cadastre-dumery-chazeix-registre',"Les terres de Jean Dumery le jeune","La page de Jean Dumery « jeune », à Chazeix : sa maison, ses prés et ses terres. Tout est vendu en 1846 et 1850.",
 [0,0,1211,1798],
 [('nom','epoux','Le propriétaire',"Dumery Jean jeune, à Chazeix","« Jeune » pour le distinguer de son demi-frère.",[R((139,236,290,345))]),
  ('maison','epoux','La maison',"B 676, Chazeix, maison, et sa cour","",Z(14,(415,448,942,448),(415,482,942,482))),
  ('terres','parent','Les terres et les prés',"Des pâtures, des prés et des terres, de Las Poulles à la Grange","",[R((309,250,942,420)),R((309,500,942,720))]),
  ('vente','doute','La vente',"Années de la vente : 1846 et 1850","",[R((345,250,385,720))])],
 ["{nom|Dumery Jean jeune, à Chazeix.}","{terres|B 675 à B 678 et les pâtures, prés et terres voisins.} {maison|B 676, Chazeix, maison et cour.} {vente|Vendus en 1846 et 1850.}"],
 [['Lu',"Le nom, la maison n° 676 et les années de vente."]],mots=[['Matrice',"Le registre qui suit les terres de chaque propriétaire au fil des ventes."]])

cad('cadastre-chazeix-plan',"Le plan de Chazeix (1829)","Le hameau de Chazeix, à Lavaufranche. Les deux Dumery y ont chacun leur maison.",
 [200,200,880,600],
 [('jeune','epoux','La maison de Jean jeune',"le bâtiment n° 676","",[R((752,297,772,318))]),
  ('frere','parent','La maison du demi-frère',"le bâtiment n° 738","",[R((772,456,813,481))])],
 ["{jeune|N° 676 : la maison de Jean Dumery le jeune.}","{frere|N° 738 : la maison de son demi-frère.}"],
 [['Lu',"Les numéros sur le plan."],['Voir aussi',"La feuille entière, avec Chazeix au milieu."]],mots=[['Plan',"La première carte à la parcelle, levée sous Charles X."]])

cad('cadastre-dumery-maillerie-registre',"La maillerie à drap de Jean Dumery","La page de « Demery Jean jeune, à Chazeix » à Boussac-Bourg. Il a une maillerie à drap, un moulin à fouler le tissu.",
 [0,0,1194,1816],
 [('nom','epoux','Le propriétaire',"Demery Jean jeune, à Chazeix","",[R((131,240,280,348))]),
  ('pres','parent','Les trois prés',"E 349, 351, 408, 418 : pré, terre et jardin","",[R((293,240,1150,372))]),
  ('moulin','lieu','La maillerie',"E 425, Coulauroux, maillerie à drap","Le moulin à fouler les draps.",Z(16,(293,404,1150,404),(293,444,1150,444))),
  ('dates','doute','Acquis et vendu',"Acquis en 1835, cédé en 1837","",[R((293,240,382,455))])],
 ["{nom|Demery Jean jeune, à Chazeix.}","{pres|E 349 à E 418 : un pré, une terre, un jardin.} {moulin|E 425, maillerie à drap.} {dates|Acquis en 1835 et cédé en 1837.}"],
 [['Lu',"La maillerie et les deux dates."]],mots=[['Maillerie',"Un moulin qui foule les draps avec des maillets."]])

# ---------- les quatre mariages de Clugnat (1767-1785), lus le 28/12
lire('mariage-geoffroy-aupetit-1767',"Charles et Jeanne, le 2 mars 1767",
 "Charles Geoffroy, de La Faye-Chapon, épouse Jeanne Aupetit, de la Riberolle. L’acte nomme leurs quatre parents : une génération de plus.",
 [1000,330,1960,760],(1000,280,1.2),
 [('date','lieu','La date',"le deux mars mil sept cent soixante sept","Juste avant le Carême, à l’église de Clugnat.",[(235,145,1070,132)]),
  ('charles','epoux','Le marié',"Charles Geoffroy, fils majeur","Il est majeur et orphelin.",[(600,228,1105,212)]),
  ('pg','parent','Ses parents',"de défunt Clément Geoffroy et de défunte Jeanne Freton","Deux ancêtres de plus. Martial et Jean Freton, cousins, sont témoins à la page suivante.",[(245,278,1055,256)]),
  ('lieu','lieu','Son village',"du village de la Faye Chapon en cette paroisse","La Faye-Chapon, où Charles vit encore en 1790.",[(250,328,1100,304)]),
  ('jeanne','epoux','La mariée',"Jeanne Aupetit, fille de Pierre Aupetit et de défunte Marie Desmaisons","Son père vit encore. Son oncle maternel Étienne Desmaisons est témoin.",[(235,375,1110,350),(245,415,330,412)]),
  ('rib','lieu','Son village',"du village de la Riberolle aussi en cette paroisse","",[(400,412,1100,390)])],
 ["Le {date|deux mars mil sept cent soixante sept}, en l’église paroissiale de Clugnat, après les fiançailles et la publication des bans de mariage entre {charles|Charles Geoffroy, fils majeur de}",
  "{pg|défunt Clément Geoffroy et de défunte Jeanne Freton}, {lieu|du village de la Faye Chapon en cette paroisse}, d’une part, et {jeanne|Jeanne Aupetit, fille de Pierre Aupetit et de défunte Marie Desmaisons}, {rib|du village de la Riberolle aussi en cette paroisse}, d’autre part."],
 apports=[['Lu',"La date, les villages et les quatre parents."],['À savoir',"Le nom Freton est confirmé par le baptême de Charles en 1743."]])

MB=montage('Mariage-Berthomier-Galland-1776-montage.jpg',[(SI+'mariage-berthomier-galland-1776-1.jpg',(40,950,1040,1250)),(SI+'mariage-berthomier-galland-1776-1.jpg',(980,30,1980,540))])
def D2(l): return [(a,c+377,d,e+377) for a,c,d,e in l]
lire('mariage-berthomier-galland-1776',"Jean Berthomier épouse une veuve",
 "Le 15 février 1776, Jean Berthomier, mineur et orphelin, épouse Jeanne Galland, veuve. Son oncle est son tuteur.",
 [0,0,1000,824],(0,0,1.2),
 [('date','lieu','La date',"le quinze février mil sept cent soixante seize","Quelques jours avant le Carême.",[(270,166,1110,158)]),
  ('jb','epoux','Le marié',"Jean Berthomier, fils mineur de défunt Jean Berthomier, laboureur, et de défunte Jeanne Vernaudon","Mineur : il a moins de 25 ans. Ses deux parents sont morts.",[(250,318,1110,300)]+D2([(200,105,970,85)])),
  ('tut','parent','Son tuteur',"Jean Berthomier, son oncle et tuteur, du village du Courtioux","L’oncle porte le même prénom que le père.",D2([(200,138,900,140),(200,178,1060,195)])),
  ('jg','epoux','La mariée',"Jeanne Galland, veuve de Jean Jamet, laboureur","Deux fois ancêtre de Camille, comme son mari, par leurs fils Clément et Jean.",D2([(800,238,1060,246),(200,286,1080,286)])),
  ('tem','temoin','Les témoins',"Jean Berthomier, oncle et tuteur, François Jamet, Simon Galand, frère de l’épouse, Jean Desfossés, cousin","Personne ne signe, sauf le chanoine.",D2([(195,468,1120,470),(200,510,1130,500),(200,553,1000,535)]))],
 ["Le {date|quinze février mil sept cent soixante seize}, après les fiançailles et la publication des bans, entre {jb|Jean Berthomier, fils mineur de défunt Jean Berthomier, laboureur, et de défunte Jeanne Vernaudon}, ses père et mère,",
  "procédant sous l’autorité de {tut|Jean Berthomier, son oncle et tuteur, du village du Courtioux} en cette paroisse, d’une part, et {jg|Jeanne Galland, veuve de Jean Jamet, laboureur}, d’autre part…",
  "… la bénédiction nuptiale en présence de {tem|Jean Berthomier, oncle et tuteur de l’époux, François Jamet, Simon Galand, frère de l’épouse, Jean Desfossés, cousin germain de l’épouse}."],
 apports=[['Lu',"La date, les parents du marié, son tuteur et le premier mariage de la mariée."],['Lecture incertaine',"Le village de Jeanne et le nom Desfossés."]],fichier=MB[0])

lire('mariage-adenis-portet-1782',"Trois frères, trois sœurs, un seul acte",
 "Le 11 février 1782, les trois fils de Silvain Adenis épousent les trois filles d’Antoine Portet. Camille descend de Jean et de Marie.",
 [1000,270,1940,1010],(1000,260,1.2766),
 [('date','lieu','La date',"le onze février mil sept cent quatre vingt deux","Juste avant le Carême.",[(175,72,1100,100)]),
  ('jean','epoux','Le premier couple',"Jean Adenis, fils de Silvain Adenis, laboureur, et de défunte Marie Bambrie","La mère des trois frères n’était nommée nulle part avant.",[(700,165,1050,180),(170,195,1055,218)]),
  ('lieu','lieu','Leur village',"du village de la Faye Chapon en cette paroisse","",[(170,234,620,238)]),
  ('marie','epoux','La mariée',"Marie Portet, fille majeure de défunt Antoine Portet et de défunte Marie Cambret","Veuve en 1789, elle épousera Charles Geoffroy.",[(640,240,1040,246),(175,272,1045,290)]),
  ('claude','temoin','Le deuxième couple',"Claude Adenis et Anne Portet","",[(170,350,1090,372),(170,390,1000,405)]),
  ('marg','temoin','Le troisième couple',"Jean Adenis, aussi fils de Silvain, et Marguerite Portet","Deux frères s’appellent Jean.",[(170,480,1025,490),(170,520,1090,530)]),
  ('tem','temoin','Les témoins',"Silvain Adenis, père des époux, Jean Bambrie, oncle, Antoine Jamet, tuteur des épouses","",[(165,780,1090,780),(180,822,1110,822),(175,865,1115,855)])],
 ["Le {date|onze février mil sept cent quatre vingt deux}, entre {jean|Jean Adenis, fils de Silvain Adenis, laboureur, et de défunte Marie Bambrie}, {lieu|du village de la Faye Chapon}, et {marie|Marie Portet, fille majeure de défunt Antoine Portet et de défunte Marie Cambret} ;",
  "plus entre {claude|Claude Adenis, fils dudit Silvain, et Anne Portet, fille mineure dudit défunt Antoine} ; plus entre {marg|Jean Adenis, aussi fils dudit Silvain, et Marguerite Portet}…",
  "… en présence de {tem|Silvain Adenis, père des époux, Jean Bambrie, autre oncle des époux, Antoine Jamet, tuteur des épouses}."],
 apports=[['Lu',"Les trois couples et leurs parents."],['Lecture incertaine',"Les noms Bambrie et Cambret."]],h=18)

lire('mariage-brunet-jamet-1785',"Pierre et Jeanne, des Courtiaux",
 "Le 18 janvier 1785, Pierre Brunet, orphelin, épouse Jeanne Jamet. L’acte donne leurs quatre parents.",
 [230,780,1070,1200],(230,780,1.4286),
 [('date','lieu','La date',"Le même jour et an que dessus","C’est le 18 janvier 1785, écrit sur la page d’avant.",[(215,62,1100,102)]),
  ('pb','epoux','Le marié',"Pierre Brunet, fils de défunt Blaise Brunet","La fin de « Brunet » ressemble à « Bonnet » ; le contrat et l’acte de 1810 disent Brunet.",[(780,115,1115,140),(215,155,900,185)]),
  ('mere','parent','Sa mère',"et de défunte Léonarde Landuret, du village de Poussanges","",[(910,180,1100,175),(215,200,1060,235)]),
  ('jj','epoux','La mariée',"Jeanne Jamet, fille de Gilbert Jamet et de feue Catherine Tallot","Son père vit. L’acte de 1810 l’appelle Jannet.",[(220,246,1120,248),(215,288,520,295)]),
  ('lieu','lieu','Son village',"du village des Courtiaux, tous de cette paroisse","Leur fille Anne y naîtra en 1790.",[(540,295,1085,310),(215,335,370,335)])],
 ["{date|Le même jour et an que dessus}, après les fiançailles et la publication des bans de mariage entre {pb|Pierre Brunet, fils de défunt Blaise Brunet} {mere|et de défunte Léonarde Landuret, du village de Poussanges}, d’une part,",
  "et {jj|Jeanne Jamet, fille de Gilbert Jamet et de feue Catherine Tallot} {lieu|du village des Courtiaux, tous de cette paroisse}, d’autre part…"],
 apports=[['Lu',"Les quatre parents et les deux villages."],['Lecture incertaine',"Les noms Brunet et Landuret."]])

# ---------- une génération de plus à Clugnat (1751-1761), lus le 28/12
lire('mariage-portet-cambret-1751',"Antoine et Marie, le 22 février 1751",
 "Antoine Portet, du village du Teix, épouse Marie Cambret, du bourg de Clugnat. L’acte nomme leurs quatre parents.",
 [1080,935,1945,1310],(1000,830,1.4583),
 [('date','lieu','La date',"Le vingt deux febvrier mil sept cent cinquante un","Le même jour, son frère Jean Porté épouse Marie Janet.",[(280,212,1012,174)]),
  ('ant','epoux','Le marié',"Antoine Porté","Le nom s’écrit plus tard Portet.",[(1100,298,1305,286)]),
  ('pp','parent','Ses parents',"fils d’André Porté et de défunte Marguerite Gauvat","Deux ancêtres de plus. Sa mère est déjà morte.",[(280,357,930,325)]),
  ('teix','lieu','Son village',"du village du Teix, paroisse de Rouziers","",[(940,328,1290,310),(275,390,540,378)]),
  ('marie','epoux','La mariée',"Marie Cambret","",[(605,380,775,368)]),
  ('cp','parent','Ses parents',"fille d’Estienne Cambret et de Jeane Philippon","Deux ancêtres de plus.",[(770,368,1280,344),(280,430,530,416)]),
  ('bourg','lieu','Son village',"du bourg dudit Clugnac","",[(548,414,785,396)]),
  ('tem','temoin','Les témoins',"André Porté, Pacquet Juniat et Jean Vaury, beaux-frères du marié","Les deux pères sont là.",[(535,458,860,440),(285,502,1265,455)]),
  ('sign','temoin','Une signature',"Cambret","Étienne Cambret est le seul de la noce à signer.",[R((465,592,730,702))])],
 ["{date|Le vingt deux febvrier mil sept cent cinquante un}, après les fiançailles et les trois publications des bans, je prieur curé de Clugnac ay conjoint en mariage {ant|Antoine Porté}",
  "{pp|fils d’André Porté et de défunte Marguerite Gauvat} {teix|du village du Teix paroisse de Rouziers}, et {marie|Marie Cambret} {cp|fille d’Estienne Cambret et de Jeane Philippon} {bourg|du bourg dudit Clugnac},",
  "en présence {tem|dudit André Porté, de Pacquet Juniat son beau-frère, de Jean Vaury aussi son beau-frère}, qui avec les susdits mariés n’ont sçu signer, à l’exception dudit Estienne {sign|Cambret}."],
 apports=[['Lu',"La date, les villages et les quatre parents."],['Lecture incertaine',"Le village du Teix et la paroisse de Rouziers."]])

MJ=montage('Mariage-Jamet-Tallot-1756-montage.jpg',[(SI+'mariage-jamet-tallot-1756-1.jpg',(130,182,1000,250)),(SI+'mariage-jamet-tallot-1756-1.jpg',(130,612,1000,742)),(SI+'mariage-jamet-tallot-1756-1.jpg',(130,742,1000,862))])
lire('mariage-jamet-tallot-1756',"Gilbert et Catherine, des Courtiaux",
 "En février 1756, Gilbert Jamet épouse Catherine Tallot. Le même jour, le frère de la mariée épouse la sœur du marié.",
 [0,0,870,346],(0,0,1.6092),
 [('date','lieu','La date',"Le vingt quatre février mil sept cent cinquante six","La date est donnée une fois, en tête de la page ; les mariages suivants disent « item » (de même).",[(200,45,1050,36)]),
  ('gj','epoux','Le marié',"Gilbert Jamet","",[(400,160,660,162)]),
  ('gp','parent','Ses parents',"fils de Michel Jamet et de défunte Françoise Desnoyers","Deux ancêtres de plus.",[(670,162,1330,165),(200,212,325,214)]),
  ('lieu','lieu','Son village',"du village du Courtioux en cette paroisse","Les Courtiaux : leur fille Jeanne y vit encore à son mariage.",[(612,218,1190,230)]),
  ('ct','epoux','La mariée',"Catherine Tallot","",[(228,265,575,275)]),
  ('tp','parent','Ses parents',"fille de René Tallot et de Marie Raganaud","Deux ancêtres de plus.",[(580,275,1290,288)]),
  ('cl','temoin','La double noce',"Clément Tallot, fils de René, et Berthe Jamet, fille de Michel","Le frère et la sœur de nos mariés se marient ensemble.",[(195,398,1320,424),(195,510,1355,520)])],
 ["{date|Le vingt quatre février mil sept cent cinquante six}… Item entre {gj|Gilbert Jamet} {gp|fils de Michel Jamet et de défunte Françoise Desnoyers} ses père et mère {lieu|du village du Courtioux en cette paroisse} d’une part",
  "et {ct|Catherine Tallot} {tp|fille de René Tallot et de Marie Raganaud} ses père et mère du même village d’autre part.",
  "Item entre {cl|Clément Tallot fils de René Tallot et de Marie Raganaud… et Berthe Jamet fille de Michel Jamet et de défunte Françoise Desnoyers}…"],
 apports=[['Lu',"Les quatre parents et le village."],['À savoir',"L’acte est un enregistrement court, sans témoins."]],fichier=MJ[0])

lire('mariage-adenis-bambrie-1758',"Silvain et Marie, le 7 février 1758",
 "Silvain Adenis, de La Faye-Chapon, épouse Marie Bambrie, de la Riberolle. L’acte nomme leurs quatre parents.",
 [300,400,1000,610],(300,400,2.0),
 [('date','lieu','La date',"Le sept février mil sept cent cinquante huit","Le même jour, Jean Bambrie, frère de la mariée, épouse Léonarde Adenis, sœur du marié.",[(72,92,790,55)]),
  ('sa','epoux','Le marié',"Silvain Adeny, fils majeur","Le nom s’écrit Adenis plus tard.",[(850,140,1370,120),(72,214,290,208)]),
  ('sp','parent','Ses parents',"de défunt Charles Adeny et de Marguerite Tabouvin","Deux ancêtres de plus. Son père est mort.",[(295,206,1385,170)]),
  ('faye','lieu','Son village',"du village de la Faye Chapon","",[(232,258,900,232)]),
  ('mb','epoux','La mariée',"Marie Bambier","On lit aussi Bambrie, la forme retenue dans l’arbre.",[(170,298,448,286)]),
  ('bp','parent','Ses parents',"fille de Sébastien Bambier et de Jeanne Alapique","Deux ancêtres de plus.",[(458,285,1390,256),(82,352,262,345)]),
  ('rib','lieu','Son village',"du village de la Riberolle","",[(560,336,1180,314)])],
 ["{date|Le sept février mil sept cent cinquante huit}, après les fiançailles et la publication des bans, entre {sa|Silvain Adeny fils majeur} {sp|de défunt Charles Adeny et de Marguerite Tabouvin} {faye|du village de la Faye Chapon} d’une part,",
  "et {mb|Marie Bambier} {bp|fille de Sébastien Bambier et de Jeanne Alapique} {rib|du village de la Riberolle} aussi en cette paroisse d’autre part."],
 apports=[['Lu',"La date, les villages et les quatre parents."],['Lecture incertaine',"Les noms Tabourin et Alapique."]])

MG=montage('Mariage-Rapin-Galland-1761-montage.jpg',[(SI+'mariage-rapin-galland-1761-1.jpg',(1000,100,1870,174)),(SI+'mariage-rapin-galland-1761-1.jpg',(1000,1172,1870,1322)),(SI+'mariage-rapin-galland-1761-2.jpg',(200,92,1070,162)),(SI+'mariage-rapin-galland-1761-2.jpg',(200,530,1070,634))])
lire('mariage-rapin-galland-1761',"Jeanne Galland, d’Étables, en 1761",
 "En février 1761, une Jeanne Galland, fille de feu Sébastien Galland et d’Anne Tranchant, épouse François Rapin. Son frère Simon est témoin, comme au mariage de 1776.",
 [0,0,870,440],(0,0,1.6092),
 [('date','lieu','La date',"le deux février mil sept cent soixante et un","Une seule date pour toute une série de mariages.",[(90,40,900,30)]),
  ('fr','temoin','Le marié',"François Rapin fils de Pierre Rapin et de Jeanne Jupillat","Du Chassin, à Bétête. Il n’est pas dans l’arbre.",[(62,170,1255,218),(82,202,300,208)]),
  ('jg','epoux','La mariée',"Jeanne Galland fille mineure","Elle ou une sœur du même prénom est la Jeanne Galland de l’arbre.",[(385,252,1150,296)]),
  ('par','parent','Ses parents',"de défunt Sébastien Galland et d’Anne Tranchant","Sébastien est mort avant 1761.",[(1160,296,1300,312),(132,294,600,318)]),
  ('lieu','lieu','Son village',"du village d’Étables","",[(900,345,1262,362)]),
  ('tut','parent','Sa tutrice',"sous l’authorité et du consentement de la d. Tranchant sa mère et tutrice","Anne Tranchant gère les biens de ses enfants mineurs.",[(540,434,1280,462),(148,470,620,482)]),
  ('simon','temoin','Le frère',"de Simon Galland frère","Le même Simon Galland est témoin de Jeanne Galland en 1776.",[(800,627,1265,640)])],
 ["{date|Le deux février mil sept cent soixante et un}, après les fiançailles et la publication des bans… Item entre {fr|François Rapin fils de Pierre Rapin et de Jeanne Jupillat} du village du Chassin paroisse de Bétête, d’une part, et {jg|Jeanne Galland fille mineure}",
  "{par|de défunt Sébastien Galland et d’Anne Tranchant} ses père et mère {lieu|du village d’Étables} en cette paroisse, icelle Galland procédant {tut|sous l’authorité et du consentement de la d. Tranchant sa mère et tutrice}…",
  "… en présence… {simon|de Simon Galland frère}…"],
 apports=[['Lu',"Les parents de cette Jeanne Galland et son frère."],['À vérifier',"Qu’il s’agisse bien de la Jeanne Galland veuve de 1776, et non d’une sœur."]],fichier=MG[0])

# ---------- Clugnat 1723-1764, lus le 28/12 : encore une génération
def ligne(*l): return [tuple(x) for x in l]

lire('mariage-bambrie-alapique-1723',"Sébastien et Jeanne, le 8 février 1723",
 "Sébastien Bambrie, de la Riberolle, épouse Jeanne Alapique, de Doulon. L’acte nomme leurs quatre parents : une génération de plus.",
 [0,0,1264,720],(0,0,1),
 [('date','lieu','La date',"l’an de grâce mil sept cent vingt trois, le huitième février","Le même jour, le frère du marié et sa sœur se marient aussi avec des Alapique.",[(258,16,1140,42)]),
  ('seb','epoux','Le marié',"Sébastien Bambieix, fils de Jean Bambieix","Le nom s’écrit plus tard Bambier ou Bambrie.",[(470,262,1150,250)]),
  ('pp','parent','Ses parents',"et de défunte Catherine Dorsseaux, du village de la Riberolle","Deux ancêtres de plus.",[(265,286,1170,290),(262,318,465,318)]),
  ('jea','epoux','La mariée',"Jeanne à la pique","C’est Jeanne Alapique.",[(490,318,850,318)]),
  ('pm','parent','Ses parents',"fille de défunt Jean à la pique et de Marie Bonnin, du village de Doulon","Deux ancêtres de plus.",[(870,318,1180,316),(262,352,1150,345)]),
  ('tem','temoin','Les témoins',"en présence de Jean Bambier père, Antoine Bambier, Louis Robert, Jean Lamy","Personne ne sait signer.",[(262,478,1150,492),(265,512,900,520),(265,545,640,545),(330,588,520,585)])],
 ["{date|L’an de grâce mil sept cent vingt trois, le huitième février}… ay conjoint en mariage {seb|Sébastien Bambieix fils de Jean Bambieix} {pp|et de défunte Catherine Dorsseaux, du village de la Riberolle}, avec {jea|Jeanne à la pique} {pm|fille de défunt Jean à la pique et de Marie Bonnin, du village de Doulon} en cette paroisse…",
  "{tem|en présence de Jean Bambier père dudit, Antoine Bambier, Louis Robert, Jean Lamy}, qui ont déclaré ne savoir signer."],
 apports=[['Lu',"La date, les villages et les quatre parents."],['Lecture incertaine',"Les noms Dorsseaux et Bonnin."]],h=15)

lire('mariage-alapique-bambrie-1723',"Le même jour, Marguerite Bambrie",
 "Marguerite Bambrie, sœur de Sébastien, épouse un Jean Alapique le même 8 février 1723.",
 [0,0,1264,720],(0,0,1),
 [('date','lieu','La date',"mil sept cent vingt trois, le huitième février","",[(330,72,900,68)]),
  ('ja','temoin','Le marié',"Jean à la pique, veuf","Son lien avec Jeanne Alapique n’est pas dit.",[(1090,287,1248,280),(175,312,760,303)]),
  ('mb','epoux','La mariée',"Marguerite Bambieix, fille de Jean Bambier","Sœur de Sébastien.",[(225,345,780,345)]),
  ('par','parent','Ses parents',"et de défunte Catherine Dorsseaux, du village de la Riberolle","Les mêmes parents que Sébastien : cela confirme sa filiation.",[(790,345,1150,343),(230,385,760,378)])],
 ["L’an {date|mil sept cent vingt trois, le huitième février}… ay conjoint en mariage {ja|Jean à la pique, veuf}, du village de Doulon, avec {mb|Marguerite Bambieix, fille de Jean Bambier} {par|et de défunte Catherine Dorsseaux, du village de la Riberolle}…"],
 apports=[['Lu',"La sœur de Sébastien et leurs parents."],['Lecture incertaine',"Le nom de la première femme du marié, laissé de côté."]],h=17)

lire('mariage-jamet-drouillon-1729',"Les Jamet du Courtioux en 1729",
 "Martial Jamet épouse Jeanne Drouillon. Son frère Michel, notre ancêtre probable, est témoin avec leur mère.",
 [0,0,1264,740],(0,0,1),
 [('date','lieu','La date',"Le quinze février mil sept cent vingt neuf","",[(372,128,1000,160)]),
  ('mar','temoin','Le marié',"Martial Jamet, fils de défunt autre Martial Jamet","« Autre » : le père portait le même prénom.",[(1190,212,1255,218),(362,197,840,218)]),
  ('mere','parent','Sa mère',"et de Gilberte Raganaud, du village du Courtioux","Probablement aussi la mère de Michel.",[(850,218,1250,248),(355,238,480,243)]),
  ('frere','parent','Son frère Michel',"de Michel Jamet son frère","C’est cette mention qui fait remonter Michel d’une génération.",[(595,492,860,504)]),
  ('sign','temoin','Les signatures',"Gilbert Drouillon","Le père de la mariée sait signer.",[(845,690,1110,712)])],
 ["{date|Le quinze février mil sept cent vingt neuf}… du mariage proposé entre {mar|Martial Jamet, fils de défunt autre Martial Jamet} {mere|et de Gilberte Raganaud, du village du Courtioux}, avec Jeanne Drouillon, fille de Gilbert Drouillon et de Claire Faroche, du village de Ligondeix…",
  "en présence de la dite Gilberte Raganaud mère du dit Martial Jamet, {frere|de Michel Jamet son frère}… {sign|Gilbert Drouillon}."],
 apports=[['Lu',"Martial, sa mère Gilberte Raganaud et son frère Michel."],['Probable',"Que ce Michel soit le père de Gilbert et de Jean Jamet : même village, mais aucun acte ne le dit."]],h=15)

lire('mariage-tallot-raganaud-1729',"René et Marie, février 1729",
 "Le curé de Clugnat envoie à celui de Domeyrot le « congé » pour marier René Tallot et Marie Raganaud. L’acte nomme leurs quatre parents.",
 [0,200,1264,599],(0,0,1),
 [('date','lieu','La date',"vingt huit février mil sept cent vingt neuf, congé a été délivré","Un congé autorise le mariage dans l’autre paroisse, ici celle de la mariée.",[(410,392,1150,404)]),
  ('rene','epoux','Le marié',"René Thalot, fils de Martial","",[(895,434,1250,436),(312,462,390,463)]),
  ('pp','parent','Ses parents',"Martial et de défunte Jeanne Jouandin, du village du Courtioux","Deux ancêtres de plus.",[(312,462,1010,470)]),
  ('marie','epoux','La mariée',"Marie Raganaud","",[(385,495,570,494)]),
  ('pm','parent','Ses parents',"fille de Antoine et de défunte Louise Doutaud","Deux ancêtres de plus.",[(578,496,1150,505)]),
  ('lieu','lieu','Son village',"du village de Louvignat, paroisse de Domeyrot","",[(312,525,830,536)])],
 ["Ce jourd’hui {date|vingt huit février mil sept cent vingt neuf, congé a été délivré} et adressé à monsieur le prieur de Domeyrot du mariage proposé entre {rene|René Thalot, fils de} {pp|Martial et de défunte Jeanne Jouandin, du village du Courtioux} en cette paroisse,",
  "avec {marie|Marie Raganaud} {pm|fille de Antoine et de défunte Louise Doutaud}, {lieu|du village de Louvignat, paroisse de Domeyrot}."],
 apports=[['Lu',"Les quatre parents et les deux villages."],['Lecture incertaine',"Les noms Doutaud et Louvignat."]],h=15)

lire('deces-gilbert-tallot-1741',"Gilbert Tallot, un mois",
 "En janvier 1741, René et Marie Tallot enterrent un fils d’un mois.",
 [0,0,1264,400],(0,0,1),
 [('date','lieu','La date',"le vingtième janvier mil sept cent quarante un","",[(225,30,1070,16)]),
  ('enf','epoux','L’enfant',"Gilbert Thalot, fils de René Thalot, laboureur","Frère de Catherine et de Marguerite.",[(215,78,1130,46)]),
  ('mere','parent','Sa mère',"et de Marie Raganaud","",[(235,116,520,108)]),
  ('lieu','lieu','Le lieu',"au village du Courtioux, âgé d’environ un mois","",[(720,135,1120,118),(225,188,640,175)]),
  ('cim','lieu','L’enterrement',"dans le cimetière de Saint-Martial de Clugnac","",[(1000,200,1130,192),(230,258,890,235)])],
 ["{date|Le vingtième janvier mil sept cent quarante un}, {enf|Gilbert Thalot, fils de René Thalot, laboureur} {mere|et de Marie Raganaud}, est décédé {lieu|au village du Courtioux, âgé d’environ un mois},","et a été inhumé le lendemain {cim|dans le cimetière de Saint-Martial de Clugnac}."],
 apports=[['Lu',"Un enfant de plus et le métier du père : laboureur."]],h=17)

lire('naissance-charles-geoffroy-1743',"Charles naît à La Faye-Chapon",
 "Charles Geoffroy, l’ancêtre marié en 1767, naît le 19 mars 1743. Son baptême corrige le nom de sa mère : Freton.",
 [0,100,1264,420],(0,0,1),
 [('date','lieu','La date',"le dix neuf mars mil sept cent quarante trois","",[(190,192,830,170)]),
  ('ch','epoux','L’enfant',"Charle, fils de Clément Geofroy, maçon","Son père est maçon.",[(190,252,800,235)]),
  ('mere','parent','Sa mère',"et de Jeanne Freton sa femme","L’acte de 1767 avait été lu « Soeton ».",[(805,235,1100,226),(190,285,290,283)]),
  ('lieu','lieu','Le village',"du village de la Faye Chappon","",[(330,282,790,268)]),
  ('par','temoin','Parrain et marraine',"Charles Geoffroy son cousin et Léonarde Thalot","",[(190,322,1100,297)])],
 ["{date|Le dix neuf mars mil sept cent quarante trois} est né et a été baptisé {ch|Charle, fils de Clément Geofroy, maçon}, {mere|et de Jeanne Freton sa femme}, {lieu|du village de la Faye Chappon} ; le parrain a été {par|Charles Geofroy son cousin, la marraine Léonarde Thalot}."],
 apports=[['Lu',"Sa naissance, le métier de son père et le nom de sa mère."]],h=16)

lire('mariage-jamet-picaud-1744',"Le premier mariage de Gilbert",
 "Douze ans avant d’épouser Catherine Tallot, Gilbert Jamet, maçon, épouse Françoise Picaud. Nous descendons du second mariage.",
 [0,0,1264,660],(0,0,1),
 [('date','lieu','La date',"le dix huit février mil sept cent quarante quatre","",[(285,128,850,114)]),
  ('gil','epoux','Le marié',"Gilbert Jamet, fils de Michel Jamet","",[(1060,142,1150,138),(285,202,640,192)]),
  ('pp','parent','Sa mère',"et de défunte Françoise Desnoyers, maçon, du village du Courtioux","Elle est donc morte avant 1744.",[(650,190,1145,175),(285,238,560,232)]),
  ('fr','temoin','La mariée',"Françoise Picaud, fille de défunt Martial Picaud et de défunte Jeanne Landaret","Du village de Poussangettes.",[(740,224,1150,210),(285,278,800,262)]),
  ('tem','temoin','La sœur de Gilbert',"Jeanne Jamet sa sœur","",[(870,492,1140,480),(285,555,370,552)])],
 ["{date|Le dix huit février mil sept cent quarante quatre}… du mariage proposé entre {gil|Gilbert Jamet, fils de Michel Jamet} {pp|et de défunte Françoise Desnoyers, maçon, du village du Courtioux}, avec {fr|Françoise Picaud, fille de défunt Martial Picaud et de défunte Jeanne Landaret}…",
  "en présence du dit Michel Jamet père, de {tem|Jeanne Jamet sa sœur}…"],
 apports=[['Lu',"Un premier mariage, le métier de Gilbert et une sœur."]],h=15)

lire('mariage-aupetit-desmaisons-1746',"Pierre et Marie, le 8 février 1746",
 "Pierre Aupetit, venu de Blaudeix, épouse Marie Desmaisons, de la Riberolle. L’acte nomme leurs quatre parents : une génération de plus.",
 [0,0,1264,713],(0,0,1),
 [('date','lieu','La date',"le huit février mil sept cens quarante six","",[(255,48,940,26)]),
  ('pi','epoux','Le marié',"Pierre Aupetit","",[(1050,58,1200,50),(250,120,370,117)]),
  ('pp','parent','Ses parents',"fils de défunt Silvain Aupetit et de défunte Anne Blondet","Deux ancêtres de plus.",[(375,116,1210,88),(250,155,380,151)]),
  ('cot','lieu','Son village',"du village de la Coterie, paroisse de Blaudeix","",[(385,150,1080,122)]),
  ('ma','epoux','La mariée',"Marie Desmaison","",[(440,180,790,168)]),
  ('pm','parent','Ses parents',"fille de Jacques Desmaisons et de Jeanne Chalot","Deux ancêtres de plus, vivants et présents.",[(800,168,1210,152),(250,228,540,218)]),
  ('rib','lieu','Son village',"du village de la Riberolle, paroisse de Clugnac","",[(550,217,1200,188),(250,260,500,252)]),
  ('tem','temoin','Les témoins',"Silvain Aupetit son frère, Silvain Poirier son cousin germain, les parents de la mariée et Jean Desmaisons son oncle","Personne ne signe.",[(500,458,1180,437),(255,508,1180,470),(255,540,1180,498),(255,575,1180,532),(255,605,480,595)])],
 ["{date|Le huit février mil sept cens quarante six}… entre {pi|Pierre Aupetit} {pp|fils de défunt Silvain Aupetit et de défunte Anne Blondet}, {cot|du village de la Coterie, paroisse de Blaudeix}, d’une part,",
  "et entre {ma|Marie Desmaison} {pm|fille de Jacques Desmaisons et de Jeanne Chalot}, {rib|du village de la Riberolle, paroisse de Clugnac}, d’autre part…",
  "en présence de {tem|Silvain Aupetit frère du dit Pierre, de Silvain Poirier son cousin germain, des dits Jacques Desmaisons et Jeanne Chalot, et de Jean Desmaisons son oncle}."],
 apports=[['Lu',"La date, les villages, les quatre parents et un frère."]],h=16)

lire('mariage-bambrie-brunet-1747',"Jean, fils de Sébastien et de Jeanne",
 "En février 1747, Jean Bambrie, frère de Marie, épouse Jeanne Brunet. Ses parents sont là.",
 [0,0,1203,420],(0,0,1),
 [('jb','epoux','Le marié',"Jean Bambier, fils de Sébastien Bambier","Frère de notre ancêtre Marie.",[(640,100,1190,76)]),
  ('mere','parent','Sa mère',"et de Jeanne Lapique, du village de la Riberolle","Jeanne Alapique est vivante en 1747.",[(255,148,850,120)]),
  ('jbr','temoin','La mariée',"Jeanne Brunet, fille de défunt Gilbert Brunet et de Marie Michaud","Du village de Poussanges.",[(1075,128,1185,122),(258,182,1000,148)]),
  ('tem','temoin','Les témoins',"Sébastien Bambier père, Jeanne Lapique sa mère, Jacques Desmaisons son voisin","Le voisin est sans doute le père de Marie Desmaisons.",[(260,248,560,234),(560,235,1170,208),(260,282,1000,246)])],
 ["… ay solennellement conjoint en mariage {jb|Jean Bambier, fils de Sébastien Bambier} {mere|et de Jeanne Lapique, du village de la Riberolle}, et {jbr|Jeanne Brunet, fille de défunt Gilbert Brunet et de Marie Michaud}…",
  "en présence {tem|du dit Sébastien Bambier père, de Jeanne Lapique sa mère, de Jacques Desmaisons son voisin}…"],
 apports=[['Lu',"Un frère de Marie Bambrie et son mariage."]],h=15)

lire('mariage-guillemet-cambret-1747',"Louise Cambret, du bourg",
 "Louise Cambret, sœur de Marie, épouse Jean Guillemet le 13 février 1747.",
 [0,0,1264,540],(0,0,1),
 [('date','lieu','La date',"Le treize février mil sept cent quarante sept","",[(325,118,860,103)]),
  ('jg','temoin','Le marié',"Jean Guillemet, fils de défunt Antoine Guillemet et de Jeanne Despradeux","",[(315,208,1110,172)]),
  ('lc','epoux','La mariée',"Louise Cambret, fille d’Étienne Cambret et de Jeanne Felippon","Mêmes parents que Marie, mariée en 1751.",[(1118,172,1175,169),(312,236,1150,195)]),
  ('sign','temoin','Les signatures',"Guillemet, Cambret","Étienne Cambret signe, comme en 1751.",[(805,432,1195,418)])],
 ["{date|Le treize février mil sept cent quarante sept}… {jg|Jean Guillemet, fils de défunt Antoine Guillemet et de Jeanne Despradeux}, et {lc|Louise Cambret, fille d’Étienne Cambret et de Jeanne Felippon}, de ce bourg… {sign|Guillemet, Cambret}."],
 apports=[['Lu',"Une sœur de Marie Cambret."]],h=16)

lire('naissance-jeanne-aupetit-1748',"Jeanne naît à la Riberolle",
 "Le 18 février 1748 naît Jeanne Aupetit, la fille de Pierre qui épousera Charles Geoffroy en 1767.",
 [0,60,1264,300],(0,0,1),
 [('date','lieu','La date',"Le dix huit février mil sept cent quarante huit","",[(100,108,890,118)]),
  ('pe','parent','Son père',"Jeanne, fille de Pierre Aupetit","",[(940,170,1115,178),(150,168,400,170)]),
  ('me','doute','Sa mère',"et de Jeanne Desmaisons sa femme","Le mariage de 1746 dit Marie. Le prénom de l’enfant a sans doute été répété par erreur.",[(410,170,720,178)]),
  ('lieu','lieu','Le village',"de la Riberolle","",[(95,200,300,204)])],
 ["{date|Le dix huit février mil sept cent quarante huit} est née et a été baptisée {pe|Jeanne, fille de Pierre Aupetit} {me|et de Jeanne Desmaisons sa femme}, du village {lieu|de la Riberolle}."],
 apports=[['Lu',"La date et le village."],['Très probable',"Que ce soit notre Jeanne, malgré le prénom de la mère."]],h=16)

lire('mariage-jamet-tallot-1748',"Jean Jamet et Marguerite Tallot",
 "En 1748, Jean Jamet, frère de Gilbert, épouse Marguerite Tallot, sœur de Catherine. Huit ans avant l’autre double noce.",
 [0,200,1264,640],(0,0,1),
 [('date','lieu','La date',"Le vingt sept février mil sept cent quarante huit","",[(190,268,870,250)]),
  ('jj','epoux','Le marié',"Jean Jamet, fils de Michel Jamet","",[(690,354,1100,342)]),
  ('me','parent','Sa mère',"de Françoise Desnoyers, du village du Courtioux","",[(440,394,1000,380)]),
  ('mt','epoux','La mariée',"Marguerite Thallot, fille de René et de Marie Raganaud","",[(280,434,1120,408)]),
  ('oncle','parent','L’oncle',"de René Jamet oncle dudit Jean","René serait donc un frère de Michel.",[(290,496,700,486)])],
 ["{date|Le vingt sept février mil sept cent quarante huit}… {jj|Jean Jamet, fils de Michel Jamet} et {me|de Françoise Desnoyers, du village du Courtioux} en cette paroisse, et {mt|Marguerite Thallot, fille de René et de Marie Raganaud} du dit village…",
  "en présence du dit Michel Jamet, {oncle|de René Jamet oncle dudit Jean}, et des parents de la mariée."],
 apports=[['Lu',"Les parents des deux mariés et un oncle."]],h=15)

lire('deces-sebastien-bambrie-1764',"La mort de Sébastien Bambrie",
 "Sébastien Bambrie meurt le 22 décembre 1764, à environ 68 ans. Ses deux fils Jean sont là.",
 [0,0,1264,340],(0,0,1),
 [('date','lieu','La date',"le vingt deux décembre mil sept cent soixante quatre","",[(255,28,1020,28)]),
  ('seb','epoux','Le défunt',"Sébastien Bambier, âgé d’entour soixante huit ans","Il serait né vers 1696.",[(857,128,1196,118),(245,178,600,170)]),
  ('femme','parent','Sa femme',"marié de Jeanne Alapique","Elle lui survit sans doute : il n’est pas dit veuf.",[(630,170,1069,162)]),
  ('fils','temoin','Les deux fils',"Jean et autre Jean Bambier ses fils","Deux frères du même prénom.",[(250,212,925,200)]),
  ('lieu','lieu','Le village',"du village de la Riberolle","",[(250,258,600,248)])],
 ["{date|Le vingt deux décembre mil sept cent soixante quatre} est décédé… {seb|Sébastien Bambier, âgé d’entour soixante huit ans}, {femme|marié de Jeanne Alapique} ; ont été présents {fils|Jean et autre Jean Bambier ses fils}, tous habitants {lieu|du village de la Riberolle}."],
 apports=[['Lu',"Sa mort, son âge et ses deux fils."]],h=17)
