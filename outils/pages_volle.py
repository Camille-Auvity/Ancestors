"""Papiers Volle annotés (nuit du 28/12). Coordonnées lues sur un agrandissement : K(x0,y0,échelle) les ramène à l'image."""
from pages import page,b,SI,montage

def K(x0,y0,s):
    """ligne lue sur l'agrandissement -> ligne de l'image ; h = demi-hauteur sur l'agrandissement."""
    return lambda a,c,d,e,h=24:(int(x0+a/s),int(y0+c/s),int(x0+d/s),int(y0+e/s),max(8,int(h/s)))
def Z(k,l):return [k(*z) for z in l]

def naiss(fe,titre,resume,cadre,k,zones,textes,apports=None,aide='',n=1,doc=None,mots=None,extra=None):
    """Acte de naissance imprimé, rempli à la main. textes = (date, père, naissance, mère, prénom, témoins, notes, suite)."""
    date,pere,ne,mere,prenom,temoins,notes,fin=textes
    page(doc or fe,fe,SI+f'{fe}-{n}.jpg',titre,cadre,resume,
     [('date','lieu','La date',date,notes.get('date',''),Z(k,zones['date'])),
      ('pere','parent','Le père',pere,notes.get('pere',''),Z(k,zones['pere'])),
      ('ne','epoux','La naissance',ne,notes.get('ne',''),Z(k,zones['ne'])),
      ('mere','parent','La mère',mere,notes.get('mere',''),Z(k,zones['mere'])),
      ('prenom','epoux','Le prénom',prenom,notes.get('prenom',''),Z(k,zones['prenom'])),
      ('temoins','temoin','Les témoins',temoins,notes.get('temoins',''),Z(k,zones['temoins']))]+([extra(k)] if extra else []),
     [f'{{date|{date}}} devant l’officier de l’état civil de Mézilhac, canton d’Antraigues, est comparu {{pere|{pere}}}, lequel nous a présenté un enfant {{ne|{ne}}}, enfant légitime de lui et de {{mere|{mere}}}, auquel enfant il a déclaré donner {{prenom|{prenom}}}. En présence de {{temoins|{temoins}}}. {fin}']+([f'Dans la marge : {{marge|{extra(k)[3]}}}.'] if extra else []),
     apports=apports or [['Lu','La date, les parents et les témoins.']],aide=aide,mots=mots or [])

KIDS='André, le tailleur d’habits, et Victoire Sanial'
naiss('naissance-victoire-volle-1838','Victoire, la première fille d’André',"Victoire naît à Mézilhac, chez André Volle, tailleur d’habits, et Victoire Sanial.",[50,200,990,1265],K(50,200,1.613),
 {'date':[(440,325,1470,318),(400,375,1470,370)],'pere':[(405,597,830,590),(405,645,1480,635),(405,692,860,690)],'ne':[(400,745,1460,735),(400,800,1440,795),(400,845,1490,835)],
  'mere':[(400,975,920,965),(380,1040,1500,1030)],'prenom':[(405,1118,820,1115)],'temoins':[(405,1210,960,1200),(405,1262,1370,1250),(405,1350,1000,1345),(405,1405,1320,1390)]},
 ("L’an mil huit cent trente huit, le quatre du mois de mai, à cinq heures du soir,","André Volle, âgé de trente […] ans, profession de tailleur d’habits, demeurant à Mézilhac","du sexe féminin, née le même jour à deux heures du matin à Mézilhac","Victoire Sanial, son épouse, ménagère, âgée de vingt six ans","les prénoms de Victoire Volle",
  "Jean Pierre Chirossel, âgé de quarante trois ans, cultivateur, et de François Chirossel, âgé de trente cinq ans, cultivateur, demeurant à Mézilhac",{'pere':"Un tailleur d’habits fabrique les vêtements."},"Le comparant et les témoins ont dit ne savoir signer."))
naiss('naissance-rosalie-volle-1839','Rosalie, la première du nom',"La deuxième fille d’André naît en février 1839. Une autre Rosalie naîtra en 1841 : la première est sans doute morte entre-temps.",[1040,230,1960,1265],K(1040,230,1.630),
 {'date':[(330,240,1400,235),(290,292,1430,285)],'pere':[(290,537,830,530),(290,590,1500,578),(290,635,860,632)],'ne':[(290,690,1410,670),(285,737,1420,728),(285,782,1290,770)],
  'mere':[(290,928,780,915),(230,990,1500,970)],'prenom':[(290,1070,750,1075)],'temoins':[(290,1165,745,1155),(290,1215,1250,1190),(290,1312,910,1295),(290,1362,1190,1345)]},
 ("L’an mil huit cent trente neuf, le quatorze du mois de février, à onze heures du matin,","André Volle, âgé de trente un ans, profession de tailleur d’habits, demeurant à Mézilhac","du sexe féminin, née le douze de ce mois à huit heures du matin à Mézilhac","Victoire Sanial, son épouse, ménagère, âgée de vingt cinq ans","les prénoms de Rosalie Volle",
  "Baptiste Ville, âgé de quarante quatre ans, propriétaire, et de Célestin Taussac, âgé de trente cinq ans, voiturier, demeurant à Mézilhac",{'temoins':"Un voiturier transporte des marchandises avec une charrette."},"Seul Baptiste Ville a signé."))
naiss('naissance-rosalie-volle-1841','La seconde Rosalie',"André et Victoire redonnent le prénom de Rosalie à leur fille née en mai 1841.",[100,250,1000,1255],K(100,250,1.667),
 {'date':[(380,172,1115,175),(340,235,1440,225)],'pere':[(380,460,780,465),(335,522,1450,505),(335,568,985,570)],'ne':[(335,622,1430,610),(335,665,880,655),(330,712,1470,700)],
  'mere':[(330,862,1050,855),(300,915,1190,925)],'prenom':[(330,1008,800,1012)],'temoins':[(330,1112,900,1115),(330,1168,1330,1150),(330,1260,1080,1262),(325,1312,1290,1295)]},
 ("L’an mil huit cent quarante un, le six du mois de mai, à dix heures du matin,","André Volle, âgé de trente cinq ans, profession de tailleur d’habits, demeurant à Mézilhac","du sexe féminin, née le jour précédent à deux heures du soir à Mézilhac","Victoire Sanial, son épouse, ménagère, âgée de vingt sept ans","le prénom de Rosalie",
  "Célestin Taussac, âgé de quarante ans, voiturier, et de Jacques Souche, âgé de vingt neuf ans, voiturier, demeurant à Mézilhac",{},"Tous ont dit ne savoir signer."))
naiss('naissance-philippine-volle-1844','Philippine, et les Sanial de Sardiges',"À la naissance de Philippine, les deux témoins sont le père et le frère de Victoire Sanial. Le maire est Jean Pierre Beydon, dont la fille épousera un fils d’André.",[80,230,980,1255],K(80,230,1.667),
 {'date':[(330,195,1300,150),(295,248,1400,195)],'pere':[(300,465,670,440),(300,525,1500,470),(300,575,800,545)],'ne':[(300,618,1380,575),(305,665,1420,620),(310,720,1420,660)],
  'mere':[(315,858,850,810),(315,900,1120,852)],'prenom':[(320,1000,680,975)],'temoins':[(340,1085,640,1065),(325,1140,1400,1085),(325,1190,1470,1130),(335,1235,800,1215),(335,1285,1460,1225),(340,1330,1280,1295)]},
 ("L’an mil huit cent quarante quatre, le dix sept du mois de mai, à huit heures du matin,","André Volle, âgé de trente six ans, profession de tailleur d’habits, demeurant à Mézilhac","du sexe féminin, née le jour précédent à dix heures du soir à Mézilhac","Victoire Sanial, son épouse, ménagère, âgée de trente ans","le prénom de Philipine",
  "Jean Sanial, âgé de soixante quatre ans, cultivateur à Sardiges, père de la mère, et de Pierre Sanial, âgé de trente deux ans, cultivateur à Sardiges, frère de la mère",{'temoins':"Jean Sanial serait donc né vers 1780."},"Le déclarant ne sait signer ; les témoins ont signé."),
 apports=[['Lu','Le lien entre les deux témoins et la mère.'],['Lu','Jean Pierre Beydon est maire de Mézilhac.']])
naiss('naissance-regis-andre-volle-1847','Régis André',"Un garçon chez le tailleur d’habits, déclaré au maire Jean Pierre Beydon.",[1030,230,1920,1255],K(1030,230,1.685),
 {'date':[(295,193,1400,185),(255,245,1390,240)],'pere':[(255,468,590,462),(250,525,1420,505),(250,568,1000,560)],'ne':[(250,615,1390,600),(250,662,1420,650),(250,712,1300,700)],
  'mere':[(250,850,790,835),(245,888,1440,905)],'prenom':[(245,988,670,980)],'temoins':[(280,1075,730,1070),(245,1135,1240,1130),(245,1185,1240,1180),(245,1225,730,1222),(240,1270,1180,1270),(240,1322,1220,1320)]},
 ("L’an mil huit cent quarante sept, le dix sept du mois de mars, à quatre heures du soir,","André Volle, âgé de quarante ans, profession de tailleur d’habits, demeurant au chef-lieu de Mézilhac","du sexe masculin, né le jour précédent à deux heures du matin au chef-lieu de Mézilhac","Victoire Sagnial, son épouse, ménagère, âgée de trente quatre ans","les prénoms de Régis André",
  "Jean Pierre Chirossel, âgé de quarante huit ans, cultivateur, voisin, et de Jacques Souche, âgé de trente cinq ans, voiturier, voisin",{'mere':"Sagnial : autre façon d’écrire Sanial."},"Tous ont déclaré ne savoir signer."))
def marge(k,z,texte,note):return ('marge','lieu','Dans la marge',texte,note,[k(*z)])

naiss('naissance-andre-auguste-volle-1873','La naissance d’André Auguste',"Le premier fils d’André Volle et d’Eliza Beydon. La marge donne la date et le lieu de sa mort, ajoutés 84 ans plus tard.",[0,200,920,1255],K(0,200,1.667),
 {'date':[(565,250,1500,245),(530,295,1500,290)],'pere':[(530,578,880,570),(530,628,1500,620),(530,672,1500,662)],'ne':[(530,722,1500,720),(530,770,1500,765),(530,822,1500,815)],
  'mere':[(525,968,1190,950),(525,1002,1500,995)],'prenom':[(530,1110,1050,1100)],'temoins':[(530,1185,900,1190),(530,1250,1500,1245),(530,1298,1500,1290),(525,1340,1050,1335),(525,1390,1500,1380),(525,1440,1500,1435)]},
 ("L’an mil huit cent soixante treize, le quatorze du mois d’octobre, à cinq heures du soir,","André Volle, âgé de vingt cinq ans, profession de cultivateur, demeurant au chef-lieu de la commune de Mézilhac","du sexe masculin, né le même jour à sept heures du matin au chef-lieu de la commune","Marie Elizat Beydon, son épouse, âgée de vingt cinq ans, ménagère","les prénoms d’André Augustave",
  "Louis Mathon, âgé de trente huit ans, cultivateur à Maurines, et de Victor Mathon, âgé de quarante trois ans, cultivateur à Crouzet",{'pere':"André signe l’acte de son nom : Volle."},"Le déclarant et les témoins ont signé avec le maire."),extra=lambda k:marge(k,(260,1460,385,1460,225),"Décédé à Antraigues le 31-5-57, le greffier","Le greffier l’a ajouté après la mort, en 1957."))
naiss('naissance-andre-eugene-volle-1878','La naissance d’André Eugène',"Un garçon de plus au chef-lieu. La marge donne la date de sa mort, à Aubenas.",[975,180,1980,1250],K(1100,180,1.705),
 {'date':[(185,300,1100,290),(145,350,1330,345)],'pere':[(150,650,490,640),(150,700,1150,685),(150,750,1320,735)],'ne':[(150,800,1310,795),(150,858,1380,850),(150,905,1400,895)],
  'mere':[(150,1055,900,1055),(150,1100,1180,1110)],'prenom':[(150,1210,600,1210)],'temoins':[(150,1305,550,1300),(150,1355,1230,1345),(150,1415,1480,1400),(150,1465,750,1450),(150,1510,1250,1500),(150,1565,1200,1560)]},
 ("L’an mil huit cent soixante dix huit, le onze du mois de janvier, à dix heures du matin,","André Volle, âgé de vingt neuf ans, profession de cultivateur, demeurant au chef-lieu de la commune de Mézilhac","du sexe masculin, né le jour avant à onze heures du soir au chef-lieu de la commune","Eliza Hortense Beydon, son épouse, âgée de trente ans, ménagère domiciliée avec son mari","les prénoms d’André Eugène",
  "Jacques Vialle, âgé de cinquante cinq ans, cultivateur, et de Jacques Vialle fils, âgé de vingt quatre ans, cultivateur, voisins du comparant",{},"Le comparant a signé ; les témoins ont dit ne savoir signer."),extra=lambda k:marge(k,(-190,1560,130,1560,200),"Décédé à Aubenas le 4-2-1960, le greffier","Ajoutée après sa mort, en 1960."))
naiss('naissance-andre-volle-1880','André, né en janvier 1880',"Un troisième fils prénommé André. Il meurt à la fin du même mois.",[0,180,925,1250],K(0,180,1.630),
 {'date':[(430,222,1340,230),(395,272,1500,270)],'pere':[(400,562,820,555),(400,605,1440,595),(400,655,1480,645)],'ne':[(400,700,1500,710),(400,748,1480,745),(400,795,1380,795)],
  'mere':[(400,920,1100,915),(400,960,1500,970)],'prenom':[(400,1055,650,1050)],'temoins':[(430,1150,800,1135),(400,1190,1420,1180),(400,1240,1480,1225),(400,1280,850,1272),(400,1322,1350,1325),(400,1365,1480,1365)]},
 ("L’an mil huit cent quatre vingt, le seize du mois de janvier, à trois heures du matin,","André Volle, âgé de trente un ans, profession de cultivateur, demeurant au chef-lieu de la commune de Mézilhac","du sexe masculin, né le jour avant à onze heures du matin au chef-lieu de la commune","Henriette Eliza Beydon, son épouse, âgée de trente deux ans, ménagère domiciliée avec son mari","le prénom d’André",
  "Régis Chirossel, âgé de quarante six ans, cultivateur, et de Jacques Boyer, âgé de soixante ans, cultivateur, voisins de l’enfant",{},"Le comparant a signé ; les témoins ont dit ne savoir signer."))
naiss('naissance-ayme-volle-1881','Aymé, né en 1881',"Un premier fils appelé Aymé. On ne trouve plus trace de lui ensuite ; un autre Aymé naîtra en 1888.",[1000,180,1920,1250],K(1000,180,1.630),
 {'date':[(330,270,1220,265),(300,312,1390,305)],'pere':[(300,520,620,515),(295,575,1240,570),(295,625,1280,622)],'ne':[(295,668,1410,665),(295,718,1400,712),(295,762,1240,755)],
  'mere':[(295,890,950,885),(295,930,1350,935)],'prenom':[(295,1025,550,1020)],'temoins':[(320,1112,800,1105),(290,1160,1300,1150),(290,1200,1380,1195),(290,1248,940,1245),(290,1290,1220,1285),(290,1335,1340,1328)]},
 ("L’an mil huit cent quatre vingt un, le dix neuf du mois de janvier, à deux heures du soir,","André Volle, âgé de trente deux ans, profession de cultivateur, demeurant au chef-lieu de la commune de Mézilhac","du sexe masculin, né le jour avant à dix heures du soir au chef-lieu de la commune","Henriette Eliza Beydon, son épouse, âgée de trente quatre ans, ménagère domiciliée avec son mari","le prénom d’Aymé",
  "Jean Firmin Baconnier, âgé de trente deux ans, garde forestier, et de Jean Pierre Henry Mathon, âgé de vingt trois ans, cultivateur",{'temoins':"Un garde forestier surveille les bois de l’État et des communes."},"Le comparant et les témoins ont signé avec le maire."))
naiss('naissance-andre-ayme-volle-1882','André-Aymé',"Un an après Aymé, André-Aymé. On ne trouve plus trace de lui ensuite.",[0,180,930,1300],K(0,180,1.630),
 {'date':[(450,295,1500,290),(415,340,1500,345)],'pere':[(415,605,900,600),(415,650,1500,652),(415,695,1400,690)],'ne':[(415,742,1500,745),(415,790,1500,790),(415,838,1470,835)],
  'mere':[(415,965,1150,965),(410,1010,1500,1015)],'prenom':[(415,1105,1150,1100)],'temoins':[(440,1195,950,1195),(415,1240,1500,1245),(415,1285,1500,1280),(415,1330,1500,1330),(415,1375,1500,1372),(415,1415,1500,1420)]},
 ("L’an mil huit cent quatre vingt deux, le dix sept du mois d’avril, à cinq heures du soir,","André Volle, âgé de trente trois ans, profession de cultivateur, demeurant au chef-lieu de Mézilhac","du sexe masculin, né le même jour à deux heures du matin à Mézilhac","Eliza Beydon, son épouse, âgée de trente cinq ans, ménagère domiciliée avec son mari","les prénoms d’André-Aymé",
  "Régis Chirossel, âgé de cinquante trois ans, cultivateur, voisin des parents, et de Jean-Firmin Baconnier, âgé de trente trois ans, garde forestier",{},"Tous ont signé, sauf le premier témoin."))
naiss('naissance-elisa-volle-1884','La naissance d’Elisa',"Une fille, enfin : Elisa Célestine Henriette, née au chef-lieu de Mézilhac.",[1040,180,1980,1300],K(1040,180,1.596),
 {'date':[(305,245,1270,232),(275,292,1340,278)],'pere':[(280,555,700,550),(280,598,1400,592),(280,640,920,632)],'ne':[(280,685,1410,672),(285,735,1420,718),(285,778,1390,760)],
  'mere':[(285,895,840,880),(285,940,1480,930)],'prenom':[(285,1025,1140,1018)],'temoins':[(310,1108,850,1095),(290,1150,1340,1140),(290,1195,1340,1180),(290,1235,1350,1225),(290,1285,1400,1275),(290,1325,1180,1315)]},
 ("L’an mil huit cent quatre vingt quatre, le vingt sept du mois de janvier, à trois heures du soir,","André Volle, âgé de trente sept ans, profession de cultivateur, demeurant à Mézilhac","du sexe féminin, née le même jour à trois heures du matin à Mézilhac","Elisa Beydon, son épouse, âgée de trente cinq ans, ménagère domiciliée avec son mari","les prénoms d’Elisa Célestine Henriette",
  "Ernest Laffont, âgé de trente huit ans, aubergiste, voisin, et de Jean Firmin Baconnier, âgé de trente cinq ans, garde forestier",{},"Le déclarant et les témoins ont signé avec le maire."))
naiss('naissance-prosper-emile-volle-1885','Prosper Émile',"Un garçon né en octobre 1885. Il meurt sans doute l’année suivante.",[0,180,930,1300],K(0,180,1.630),
 {'date':[(480,285,1450,262),(450,335,1480,318)],'pere':[(455,605,1050,590),(455,648,1470,625),(455,692,1060,680)],'ne':[(455,742,1500,722),(455,780,1500,765),(455,835,1400,815)],
  'mere':[(455,962,1090,945),(450,990,1480,975)],'prenom':[(465,1090,1220,1078)],'temoins':[(450,1185,1180,1162),(465,1228,1500,1210),(465,1272,1250,1250),(465,1312,1150,1300),(465,1360,1500,1345),(465,1400,1400,1380)]},
 ("L’an mil huit cent quatre vingt cinq, le vingt trois du mois d’octobre, à dix heures du soir,","André Volle, âgé de trente huit ans, profession de cultivateur, demeurant à Mézilhac","du sexe masculin, né le même jour à cinq heures du soir à Mézilhac","Elisa Beydon, son épouse, âgée de trente neuf ans, ménagère","les prénoms de Prospert Emile",
  "Jean Baptiste Loffont, âgé de vingt huit ans, garde forestier, voisin, et de Régis Chirossel, âgé de cinquante […] ans, buraliste, voisin",{'temoins':"Le buraliste tient le bureau de tabac."},"Le déclarant et les témoins ont signé."))
naiss('naissance-ayme-volle-1888','Aymé, le futur boulanger',"Le dernier fils connu d’André et d’Eliza. Il sera boulanger à Mézilhac et reviendra de la guerre avec la croix de guerre.",[1040,180,1970,1300],K(1040,180,1.613),
 {'date':[(330,250,1240,235),(295,300,1400,290)],'pere':[(320,565,790,560),(305,610,1380,605),(305,662,1470,650)],'ne':[(305,700,1400,695),(305,745,1370,735),(305,795,1430,780)],
  'mere':[(310,918,940,905),(300,972,1490,950)],'prenom':[(315,1050,550,1045)],'temoins':[(335,1140,800,1125),(320,1182,1420,1175),(320,1222,1330,1212),(320,1270,1240,1265),(325,1312,1450,1310),(325,1355,1200,1352)]},
 ("L’an mil huit cent quatre vingt huit, le dix huit du mois de mars, à l’heure du midi,","Volle André, âgé de quarante ans, profession de cultivateur, demeurant au chef-lieu de la commune de Mézilhac","du sexe masculin, né le dix sept mars à six heures du soir au chef-lieu de la commune","Elize Beydon, son épouse, âgée de quarante deux ans, ménagère à Mézilhac","le prénom d’Ayme",
  "Régis Chirossel, âgé de cinquante ans, cultivateur, voisin, et d’Antoine Chastagner, âgé de quarante ans, cultivateur, voisin",{},"L’acte dit que le déclarant et les témoins ne savent signer, alors qu’André signait les années précédentes."),
 apports=[['Lu','La date, les parents et les témoins.'],['À noter','La mention « ne savoir signer » est sans doute une formule recopiée.']])
naiss('naissance-henri-aime-1855','La naissance d’Henri Aimé',"Henri naît à Magnanoux, hameau de Saint-Genest-Lachamp. Le premier témoin est le domestique de son père.",[80,200,1000,1270],K(80,200,1.630),
 {'date':[(350,265,1380,258),(315,312,1390,320)],'pere':[(320,540,900,535),(305,585,1330,575),(310,632,1370,622)],'ne':[(310,675,1375,670),(310,722,1410,718),(310,765,1450,765)],
  'mere':[(310,905,1130,900),(310,955,1440,962)],'prenom':[(315,1042,650,1045)],'temoins':[(315,1130,590,1130),(310,1180,1310,1175),(310,1225,1480,1215),(310,1270,990,1268),(310,1312,1300,1318),(310,1358,1420,1355)]},
 ("L’an mil huit cent cinquante cinq, le treize du mois de juin, à six heures du matin,","Jean-Pierre Aimé, âgé de quarante trois ans, profession de cultivateur, demeurant au lieu de Magnanoux","du sexe masculin, né aujourd’hui à deux heures du matin au dit lieu de Magnanoux","Jeanne Chambon, son épouse, âgée de trente cinq ans, ménagère à Magnanoux","le prénom d’Henri",
  "Louis Sabys, âgé de trente quatre ans, cultivateur, domestique du déclarant, et de Jean Pierre Sarret, âgé de vingt quatre ans, cultivateur",{'temoins':"Domestique : un ouvrier de la ferme, logé chez le maître."},"Le déclarant et les témoins ont dit ne savoir signer."))
# Elisa Beydon, 1847 : son père est le maire, il déclare lui-même.
_k=K(0,80,1.875)
page('naissance-elisa-beydon-1847','naissance-elisa-beydon-1847',SI+'naissance-elisa-beydon-1847-1.jpg','Le maire déclare sa propre fille',[0,80,790,1100],
 "Le père d’Elisa est le maire de Mézilhac. Il ne peut pas recevoir sa propre déclaration : un conseiller municipal le remplace.",
 [('date','lieu','La date',"L’an mil huit cent quarante sept, le dix du mois de mars, à deux heures du soir","",Z(_k,[(440,410,1360,380),(410,450,1360,420)])),
  ('maire','temoin','Le remplaçant',"Jean Pierre Laffont premier conseiller, en l’absence de l’adjoint, le maire empêché","Le maire est « empêché » parce que c’est lui qui déclare.",Z(_k,[(410,505,970,480),(410,535,940,520)])),
  ('pere','parent','Le père',"Sieur Jean Pierre Beydon maire, âgé de quarante deux ans, cultivateur, au mas de Saint-Brint","",Z(_k,[(410,660,1090,640),(415,700,1345,670),(415,745,900,730)])),
  ('ne','epoux','La naissance',"du sexe féminin, née le jour précédent à quatre heures du matin","Elle est donc née le 9 mars et déclarée le 10.",Z(_k,[(415,790,1300,760),(420,835,1470,800),(420,880,1390,850)])),
  ('mere','parent','La mère',"Marie Hortense Valette, ménagère, âgée de quarante ans","",Z(_k,[(425,1005,1300,955),(430,1040,1400,1010)])),
  ('prenom','epoux','Les prénoms',"Marie Henriette Elizat","Elle signera plus tard Elisa ou Eliza.",Z(_k,[(435,1125,1065,1095)])),
  ('temoins','temoin','Les témoins',"Nicolas Florenge, garde forestier, et Jean Pierre Bonnaud, instituteur","",Z(_k,[(460,1195,950,1180),(440,1250,1420,1220),(440,1295,1300,1270),(440,1335,950,1320),(440,1385,1200,1350),(440,1420,1060,1390)]))],
 ["{date|L’an mil huit cent quarante sept, le dix du mois de mars, à deux heures du soir}, par devant nous {maire|Jean Pierre Laffont premier conseiller en l’absence de l’adjoint, le maire empêché}, est comparu le {pere|Sieur Jean Pierre Beydon maire, âgé de quarante deux ans, cultivateur, demeurant au mas de Saint-Brint}, lequel nous a présenté un enfant {ne|du sexe féminin, née le jour précédent à quatre heures du matin} au mas de Saint-Brint, de lui déclarant et de {mere|Marie Hortense Valette, ménagère, âgée de quarante ans}, auquel enfant il a déclaré donner les prénoms de {prenom|Marie Henriette Elizat}. En présence de {temoins|Nicolas Florenge, garde forestier, et de Jean Pierre Bonnaud, instituteur}. Le déclarant et les témoins ont signé."],
 apports=[['Lu','La naissance est du 9 mars, déclarée le 10.'],['Lu','Jean Pierre Beydon est maire et cultivateur à Saint-Brint.']],date='10 mars 1847')
