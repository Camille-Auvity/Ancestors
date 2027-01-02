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
# ---------- décès
def acte(fe,titre,resume,cadre,k,liste,texte,n=1,doc=None,apports=None,aide='',mots=None,fichier=None,date=''):
    """liste = [(clé, genre, libellé, lu, note, [zones sur l'agrandissement])]."""
    page(doc or fe,fe,fichier or SI+f'{fe}-{n}.jpg',titre,cadre,resume,[(c,g,l,q,no,Z(k,z)) for c,g,l,q,no,z in liste],texte,apports=apports or [],aide=aide,mots=mots or [],date=date)

acte('deces-jean-pierre-aime-1864','La mort de Jean Pierre Aimé, à Combe de Mars',"Jean Pierre Aimé meurt chez lui à 52 ans. Son beau-frère et un voisin vont à la mairie.",[60,150,980,1210],K(0,150,1.5),
 [('date','lieu','La déclaration',"le cinq du mois de juillet, à six heures du matin","",[(470,270,1440,255),(435,315,1420,305)]),
  ('temoins','temoin','Les témoins',"François Saurel, beau-frère, et Louis Descours, non parent","Ils ont tous deux 55 ans.",[(440,530,900,525),(440,625,1200,615),(440,668,900,660),(445,755,1200,745)]),
  ('mort','epoux','Le défunt',"Jean Pierre Aimé, âgé de cinquante deux ans, cultivateur à Combe de Mars","",[(930,800,1420,795),(850,838,1430,835),(450,892,1430,885)]),
  ('femme','temoin','Sa femme',"époux de Jeanne Chambonnet","L’acte de naissance d’Henri, en 1855, écrit « Chambon ».",[(450,940,1100,925)]),
  ('parents','parent','Ses parents',"fils de feu Jean Pierre Aimé et de feue Jeanne Berthiaud","Leur mariage de 1807 est aussi sur le site.",[(450,980,1150,965),(450,1070,1150,1052)]),
  ('heure','lieu','La mort',"le jour d’hier quatre juillet, à dix heures du matin, dans sa maison","",[(450,1148,1440,1140),(450,1198,1440,1188),(430,1245,1440,1232)])],
 ["L’an mil huit cent soixante quatre, {date|le cinq du mois de juillet, à six heures du matin}, à la mairie de Saint-Genest-Lachamp, sont comparus {temoins|François Saurel, cinquante cinq ans, beau-frère du défunt, et Louis Descours, cinquante cinq ans, non parent}, qui ont déclaré que {mort|Jean Pierre Aimé, âgé de cinquante deux ans, cultivateur demeurant à Combe de Mars}, {femme|époux de Jeanne Chambonnet}, {parents|fils de feu Jean Pierre Aimé et de feue Jeanne Berthiaud}, est décédé {heure|le jour d’hier quatre juillet, à dix heures du matin, dans sa maison au mas de Combe de Mars}. Les témoins ont dit ne savoir signer."],
 apports=[['Lu','La date et le lieu de la mort, les parents et la femme.']],date='5 juillet 1864')
acte('deces-jean-pierre-beydon-1887','La mort de Jean Pierre Beydon, l’ancien maire',"L’ancien maire de Mézilhac meurt à Pata en 1887. Ses deux fils déclarent le décès.",[800,80,1600,1000],K(800,80,1.875),
 [('date','lieu','La déclaration',"le quatre octobre, à cinq heures du soir","",[(300,300,1160,295),(270,335,1210,335)]),
  ('temoins','temoin','Les déclarants',"Gustave Beydon, cinquante ans, et un second fils, quarante ans","Le prénom du second se lit mal.",[(270,575,870,570),(270,615,1330,620),(270,700,710,695),(270,740,1330,740)]),
  ('mort','parent','Le défunt',"Jean Pierre Beydon, âgé de quatre vingt quatre ans, cultivateur","Né en janvier 1805, il avait en réalité 82 ans.",[(270,820,1340,822),(810,862,1340,865),(270,898,1340,898),(270,938,690,935)]),
  ('femme','temoin','Sa femme',"veuf de feu Hortense Valette","",[(270,975,1050,972)]),
  ('parents','parent','Ses parents',"fils de feu Jean Pierre Beydon et de défunte Suzanne Beydon","Son père et sa mère portaient le même nom.",[(270,1015,1120,1012),(270,1110,1130,1100)]),
  ('heure','lieu','La mort',"le quatre octobre à une heure du soir, dans sa maison à Pata","",[(270,1185,1190,1185),(270,1225,1330,1225),(300,1265,1100,1265),(270,1310,800,1310)])],
 ["L’an mil huit cent quatre vingt sept, {date|le quatre octobre, à cinq heures du soir}, sont comparus {temoins|Gustave Beydon, âgé de cinquante ans, et […] Beydon, âgé de quarante ans, cultivateurs à Pata, fils du défunt}, lesquels ont déclaré que {mort|Jean Pierre Beydon, âgé de quatre vingt quatre ans, cultivateur, né à Mézilhac}, {femme|veuf de feu Hortense Valette}, {parents|fils de feu Jean Pierre Beydon et de défunte Suzanne Beydon}, est décédé {heure|le quatre octobre à une heure du soir, dans sa maison d’habitation située à Pata, commune de Mézilhac}."],
 apports=[['Lu','La date, le lieu et les parents.'],['Lu','Un fils prénommé Gustave.']],date='4 octobre 1887')
acte('deces-henri-aime-1916','La mort d’Henri Aimé, en 1916',"Henri Aimé meurt à Combe de Mars à 60 ans. Le garde champêtre et un voisin déclarent le décès.",[100,130,1000,900],K(0,100,1.5),
 [('date','lieu','La mort',"le quinze avril mil neuf cent seize à huit heures du soir","",[(590,225,1490,210),(420,280,720,270)]),
  ('mort','epoux','Le défunt',"Aymé Henri, né à Saint-Genest-Lachamp le treize juin mil huit cent cinquante cinq","La date concorde avec son acte de naissance.",[(720,285,1140,275),(420,325,1490,320),(420,370,1420,365)]),
  ('parents','parent','Ses parents',"fils de feu Jean Pierre Aymé et de Jeanne Chambonnet","",[(420,420,1470,420),(420,462,700,460)]),
  ('lieu','lieu','La maison',"décédé en son domicile de Combe de Mars","La même maison que son père en 1864.",[(700,462,1490,460),(420,510,1000,505)]),
  ('temoins','temoin','Les déclarants',"Avenas Henri, garde champêtre, et Cholvy Louis, voisin","Le garde champêtre est l’agent de police de la commune.",[(590,645,1480,645),(420,690,1150,695),(610,750,1430,745),(510,800,1330,800)])],
 ["Le {date|quinze avril mil neuf cent seize à huit heures du soir}, {mort|Aymé Henri, né à Saint-Genest-Lachamp le treize juin mil huit cent cinquante cinq}, {parents|fils de feu Jean Pierre Aymé et de Jeanne Chambonnet}, est {lieu|décédé en son domicile de Combe de Mars}. Dressé le seize avril à cinq heures du soir, sur la déclaration de {temoins|Avenas Henri, garde champêtre, âgé de quarante huit ans, et de Cholvy Louis, âgé de vingt quatre ans, voisin du défunt}."],
 apports=[['Lu','La date et le lieu de sa mort.']],date='15 avril 1916')
# ---------- naissance de Jean Pierre Beydon, calendrier républicain
acte('naissance-jean-pierre-beydon-1805','Jean Pierre Beydon, né un 12 nivôse',"Le futur maire de Mézilhac naît au mas de Saint-Brint, sous le calendrier républicain.",[50,90,800,950],K(0,80,1.852),
 [('date','lieu','La date',"Du douze jour du mois de nivôse l’an treize","C’est le 2 janvier 1805.",[(310,420,1010,430),(310,478,900,478)]),
  ('enfant','parent','L’enfant',"Jean Pierre Beydon, né le même jour à dix heures du matin","",[(340,540,1070,525),(300,595,1100,590),(300,780,1000,780)]),
  ('parents','parent','Ses parents',"fils de Jean Pierre Beydon et de Sousanne Beydon","Les deux parents portent le même nom.",[(300,640,1330,635)]),
  ('lieu','lieu','La maison',"mariés au mas de Saint Brint","Il y vivra encore en 1847.",[(300,685,1350,690)]),
  ('temoins','temoin','Les témoins',"Jacques Bouges, cinquante ans, et Chambonnet, quarante six ans","",[(300,845,1000,830),(300,890,1150,885),(300,940,720,940),(300,1010,1140,990),(290,1050,1360,1045),(290,1110,720,1105)])],
 ["{date|Du douze jour du mois de nivôse l’an treize de la République française}. Acte de naissance de {enfant|Jean Pierre Beydon, né le même jour à dix heures du matin}, {parents|fils de Jean Pierre Beydon et de Sousanne Beydon}, {lieu|mariés au mas de Saint Brint, commune de Mézilhac}. {temoins|Premier témoin, le citoyen Jacques Bouges, âgé de cinquante ans ; second témoin, le citoyen […] Chambonnet, âgé de quarante six ans}, cultivateurs, qui ont déclaré ne savoir signer."],
 mots=[['Nivôse',"Le quatrième mois du calendrier républicain, de fin décembre à fin janvier."],['C.en',"Citoyen."]],apports=[['Lu','La date, la maison et les parents.']],date='2 janvier 1805')
# ---------- mariages
acte('mariage-jean-antoine-michel-souche-1803','Jean Antoine Michel se marie',"Le frère très probable de Jeanne Michel épouse Madeleine Souche, sa voisine du mas de Grange. Sa mère est Jeanne Volle.",[40,0,540,786],K(40,0,2),
 [('date','lieu','La date',"Du premier jour du mois de ventôse l’an onze","C’est le 20 février 1803.",[(105,438,830,445),(105,475,560,475)]),
  ('mari','epoux','Le marié',"Jean Antoine Michel, âgé de vingt neuf ans, cultivateur au mas de Grange","Il dit être né le 4 août 1773, ce que confirme son baptême.",[(135,535,860,535),(110,580,870,578),(110,618,900,620),(110,655,1000,665),(110,690,930,700)]),
  ('parents','parent','Ses parents',"fils à feu Jean Jacques Michel et de Jeanne Volle","Les parents de Jeanne Michel, la femme de Pierre Volle.",[(515,728,920,735),(545,798,840,800)]),
  ('mariee','temoin','La mariée',"Madeleine Souche, âgée de vingt un ans, née au mas de Grange","",[(130,855,940,858),(105,895,900,900),(100,935,990,930),(100,968,920,975)]),
  ('beaux','temoin','Ses parents à elle',"fille légitime de feu Jean Antoine Souche et de Marie […]","",[(100,1000,920,1000),(500,1075,850,1075)])],
 ["{date|Du premier jour du mois de ventôse l’an onze de la République française}. Acte de mariage de {mari|Jean Antoine Michel, âgé de vingt neuf ans, né au lieu de Mézilhac, le quatrième jour du mois d’août mil sept cent soixante treize, cultivateur au mas de Grange}, {parents|fils à feu Jean Jacques Michel et de Jeanne Volle}. Et de {mariee|Madeleine Souche, âgée de vingt un ans, née au mas de Grange}, {beaux|fille légitime de feu Jean Antoine Souche et de Marie […]}."],
 mots=[['Ventôse',"Sixième mois du calendrier républicain, fin février à fin mars."]],apports=[['Lu','Les parents du marié.'],['Très probable','Que ce soit le frère de Jeanne Michel.']],date='20 février 1803',aide='La première page de l’acte. La seconde porte les témoins.')
acte('mariage-chambonnet-collange-1805','Le mariage de Jean Pierre Chambonnet et Suzanne Collange',"Un mariage à Saint-Genest-Lachamp en janvier 1805, précédé d’un contrat chez un notaire du Cheylard.",[40,80,1000,1360],K(0,80,1.5),
 [('date','lieu','La date',"Du dix neuf jour du mois de nivôse l’an treize","C’est le 9 janvier 1805.",[(260,390,1370,410),(260,462,870,462)]),
  ('mari','temoin','Le marié',"Jean Pierre Chambonnet, majeur, âgé de vingt huit ans, cultivateur à Molines, commune d’Accons","",[(290,535,1410,532),(255,585,640,585),(245,752,1460,760)]),
  ('pm','temoin','Ses parents',"fils légitime de feu Jacques et de Anne Deylay","",[(245,860,620,862),(810,815,1220,815),(840,925,1180,925)]),
  ('femme','temoin','La mariée',"Suzanne Collange, âgée de vingt six ans, née à Saint-Genest-Lachamp","",[(275,995,1360,990),(240,1045,1340,1048),(240,1150,1280,1150)]),
  ('pf','temoin','Ses parents à elle',"fille légitime de Pierre Collange, cultivateur, et de Louise Molle","",[(240,1215,1460,1222),(240,1265,1000,1265),(240,1320,1210,1325)]),
  ('contrat','lieu','Le contrat de mariage',"promesses de mariage des dites parties passées devant le notaire du Cheylard le vingt trois frimaire dernier","Un contrat du 14 décembre 1804, chez un notaire dont le nom se lit mal.",[(240,1620,1490,1620),(240,1680,1350,1690)])],
 ["{date|Du dix neuf jour du mois de nivôse l’an treize de la République française}. Acte de mariage de {mari|Jean Pierre Chambonnet, majeur, âgé de vingt huit ans, cultivateur demeurant au lieu de Molines, commune d’Accons}, {pm|fils légitime de feu Jacques et de Anne Deylay}. Et de {femme|Suzanne Collange, âgée de vingt six ans, née à Saint-Genest-Lachamp}, {pf|fille légitime de Pierre Collange, cultivateur, et de Louise Molle}. (…) Vu {contrat|les promesses de mariage des dites parties passées devant un notaire du Cheylard le vingt trois frimaire dernier}."],
 mots=[['Promesses de mariage',"Le contrat signé chez le notaire avant la cérémonie."],['Frimaire',"Troisième mois du calendrier républicain."]],apports=[['Lu','Les parents des deux mariés et l’existence d’un contrat.'],['À faire','Demander le contrat aux Archives de l’Ardèche (minutes du notaire du Cheylard).']],date='9 janvier 1805')
acte('mariage-aime-berthiaud-1807','Le mariage de Jean Pierre Aimé et Jeanne Berthiaud',"Le père de Jean Pierre Aimé, mort en 1864, se marie à Gluiras en août 1807.",[40,100,1000,1310],K(0,100,1.5),
 [('date','lieu','La date',"L’an mil huit cent sept et le quatrième jour du mois d’août","",[(215,320,1370,315),(215,380,640,378)]),
  ('mari','temoin','Le marié',"Jean Pierre Aimé, âgé de vingt deux ans, cultivateur, natif de Saint-Genest-Lachamp, domicilié au lieu du Champ","",[(215,530,960,528),(215,585,1470,578),(215,635,1470,628)]),
  ('pm','temoin','Ses parents',"fils majeur de Joachim Aimé, décédé, et de Magdeleine Avons, vivante","Sa mère consent au mariage.",[(215,690,1140,685),(215,740,1400,730),(215,790,1280,785),(215,840,1450,830),(215,895,1420,890)]),
  ('femme','temoin','La mariée',"Jeanne Berthiaud, âgée de vingt six ans, native de Gluiras, domiciliée à La Croix","",[(250,1228,1290,1215),(215,1292,1430,1275),(215,1345,1390,1340)]),
  ('pf','temoin','Ses parents à elle',"fille majeure de feu Jean Pierre Berthiaud et de Marguerite Hillaire, vivante","",[(215,1395,1250,1390),(215,1445,880,1445),(215,1500,800,1500),(215,1548,1470,1535),(215,1600,1430,1595)])],
 ["{date|L’an mil huit cent sept et le quatrième jour du mois d’août}, par devant nous Jacques Marze, maire de Gluiras, sont comparus {mari|Jean Pierre Aimé, âgé de vingt deux ans, cultivateur, natif de la commune de Saint-Genest-Lachamp, domicilié au lieu du Champ, commune de Saint-Pierreville}, {pm|fils majeur de Joachim Aimé, décédé, et de Magdeleine Avons, vivante}. Et {femme|Jeanne Berthiaud, âgée de vingt six ans, native de la commune de Gluiras, domiciliée à La Croix}, {pf|fille majeure de feu Jean Pierre Berthiaud, cultivateur, et de vivante Marguerite Hillaire}."],
 apports=[['Lu','Les parents des deux mariés.']],date='4 août 1807')
acte('mariage-sanial-armandon-1810','Le mariage de Jean Sanial et Rose Armandon',"Les parents de Victoire Sanial se marient à Mézilhac en octobre 1810. Lui est tisserand à Sardige.",[840,90,1565,880],K(0,80,0.9375),
 [('date','lieu','La date',"L’an mil huit cent dix et le quatre jour du mois d’octobre","",[(795,130,1360,130),(795,165,900,165)]),
  ('mari','temoin','Le marié',"Jean Sanial, âgé de trente un ans, tisserand, natif de Sardige","",[(795,240,1080,237),(795,270,1440,266),(1060,294,1390,291)]),
  ('pm','temoin','Ses parents',"fils de Jean Pierre Sanial, tisserand, et de Marie Sara","Le nom de la mère se lit mal.",[(795,322,1090,320),(795,346,985,345),(795,370,1020,368),(795,397,1450,400)]),
  ('femme','temoin','La mariée',"Rose Armandon, âgée de trente cinq ans, native de Mézilhac","",[(810,575,1180,575),(795,600,1180,600),(795,626,1120,625)]),
  ('pf','temoin','Ses parents à elle',"fille de Jean Pierre Armandon, cultivateur, et de feue Marie Cial","",[(795,655,1220,655),(795,682,1290,680),(795,712,1240,712)])],
 ["{date|L’an mil huit cent dix et le quatre jour du mois d’octobre}, par devant nous Jacques Aulagnier, maire de Mézilhac, sont comparus {mari|Jean Sanial, âgé de trente un ans, tisserand, natif de Sardige, domicilié au lieu de Sardige}, {pm|fils de Jean Pierre Sanial, tisserand, et de Marie Sara}. Et {femme|Rose Armandon, âgée de trente cinq ans, native de Mézilhac, domiciliée au lieu de Sardige}, {pf|fille de Jean Pierre Armandon, cultivateur, et de feue Marie Cial}."],
 apports=[['Lu','Les parents des deux mariés.'],['Incertain','Les noms « Sara » et « Cial », d’une encre très pâle.']],date='4 octobre 1810',aide='La page de droite. L’encre est très pâle.')
acte('mariage-monteil-souteyrand-1823','Le mariage de Jacques Monteil et Marianne Souteyrand',"Un mariage à Marcols en février 1823, entre deux familles de propriétaires.",[1020,100,1900,1180],K(1000,80,1.667),
 [('date','lieu','La date',"L’an mille huit cent vingt trois, et le dixième jour du mois de février","",[(50,385,1150,372),(50,440,300,435)]),
  ('mari','temoin','Le marié',"Jacques Monteil, âgé de vingt quatre ans, cultivateur, natif de Marcols","",[(50,590,760,575),(50,640,1490,625),(50,688,1190,678)]),
  ('pm','temoin','Ses parents',"fils légitime de Pierre Monteil, propriétaire, et de Anne Lestrait","Ils consentent au mariage.",[(50,738,1130,728),(50,788,1310,778),(50,838,800,835),(50,888,1490,885)]),
  ('femme','temoin','La mariée',"Marianne Souteyrand, âgée de vingt quatre ans, native de Marcols","",[(75,1270,720,1262),(50,1328,1420,1315),(50,1378,640,1370)]),
  ('pf','temoin','Ses parents à elle',"fille légitime de Joseph Souteyrand, propriétaire, et de Suzanne Chasson","",[(50,1440,560,1430),(50,1488,1370,1478),(50,1540,500,1535),(50,1590,800,1580)])],
 ["{date|L’an mille huit cent vingt trois, et le dixième jour du mois de février}, par devant nous Adolphe de Lavalette, maire de Marcols, sont comparus {mari|Jacques Monteil, âgé de vingt quatre ans, cultivateur, natif de la commune de Marcols}, {pm|fils légitime de Pierre Monteil, propriétaire, et de Anne Lestrait}. Et {femme|Marianne Souteyrand, âgée de vingt quatre ans, native de la même commune}, {pf|fille légitime de Joseph Souteyrand, propriétaire, et de Suzanne Chasson}."],
 apports=[['Lu','Les parents des deux mariés.']],date='10 février 1823',aide='La première page de l’acte.')
acte('mariage-monteil-chaussabel-1856','Le mariage de Jacques Monteil et Henriette Chaussabel',"Le fils des mariés de 1823 épouse Henriette Chaussabel à Mézilhac.",[1000,120,1900,1300],K(850,80,1.4286),
 [('date','lieu','La date',"L’an mil huit cent cinquante six, le cinq du mois d’octobre","",[(450,430,1330,422),(415,470,1390,470)]),
  ('mari','temoin','Le marié',"Jacques Monteil, âgé de vingt sept ans, cultivateur, natif de Marcols, domicilié à Mézilhac","",[(415,682,1440,676),(415,724,1400,720),(415,766,1420,765)]),
  ('pm','temoin','Ses parents',"fils majeur de Jacques Monteil et de Marianne Souteyrand","Présents au mariage.",[(415,808,1440,806),(415,852,1410,850),(415,896,1440,892),(415,938,1390,938),(415,982,1460,980),(400,1024,1090,1024)]),
  ('femme','temoin','La mariée',"Henriette Chaussabel, âgée de vingt huit ans, native de Mézilhac","Très probablement Victoire Mélanie, née en 1830. Elle se fera appeler Victoire.",[(420,1310,1360,1310),(415,1360,1450,1360),(415,1404,1470,1404)]),
  ('pf','temoin','Ses parents à elle',"fille majeure de feu Pierre Chaussabel et de Françoise Fratier","La mère consent au mariage.",[(415,1448,1470,1448),(415,1492,1420,1490),(415,1535,1470,1535),(415,1578,1420,1578),(415,1622,1490,1620),(415,1665,800,1665)])],
 ["{date|L’an mil huit cent cinquante six, le cinq du mois d’octobre}, à trois heures du soir, par devant nous Jean Pierre Mathon, maire de Mézilhac, sont comparus {mari|Jacques Monteil, âgé de vingt sept ans, cultivateur, natif de Marcols, domicilié à Mézilhac}, {pm|fils majeur de Jacques Monteil, cultivateur, et de Marianne Souteyrand, ménagère}. {femme|Et Henriette Chaussabel, âgée de vingt huit ans, ménagère, native de Mézilhac}, {pf|fille majeure de feu Pierre Chaussabel et de Françoise Fratier, ménagère}."],
 apports=[['Lu','Les parents des deux mariés.']],date='5 octobre 1856',aide='La première page de l’acte.')
# ---------- baptêmes des années 1770 : lignes données par leurs deux bouts, sur un agrandissement
def lignes_(x0,y0,s,*bouts,h=16):
    """renvoie seg(n,a,b) : la part a..b (de 0 à 1) de la ligne n."""
    L=[(x0+p[0]/s,y0+p[1]/s,x0+p[2]/s,y0+p[3]/s) for p in bouts]
    def seg(n,a=0,b=1):
        X0,Y0,X1,Y1=L[n-1];f=lambda t:(X0+(X1-X0)*t,Y0+(Y1-Y0)*t)
        (u,v),(w,z)=f(a),f(b);return (int(u),int(v),int(w),int(z),h)
    return seg
def bapt(fe,titre,resume,cadre,liste,texte,date,apports,mots=[]):
    page(fe,fe,SI+f'{fe}-1.jpg',titre,cadre,resume,liste,texte,date=date,apports=apports,mots=mots)
S=lignes_(0,0,1,(383,338,1505,366),(392,380,1474,406),(392,416,1495,455),(396,460,1471,492),(396,507,1413,532),h=17)
bapt('naissance-jean-antoine-michel-1773','Jean Antoine Michel, fils de Jeanne Volle',"Un garçon de Jacques Michel et Jeanne Volle, très probablement le frère de Jeanne Michel, femme de Pierre Volle.",[150,300,1580,590],
 [('date','lieu','La date',"le quatrième aoust est né et baptisé le cinq","Né le 4 août 1773, baptisé le 5.",[S(1),S(2,0,.13)]),
  ('enfant','parent','L’enfant',"Jean Antoine Michel","",[S(2,.14,.37)]),
  ('parents','parent','Ses parents',"fils légitime de Jacques et de Jeanne Volle","Jeanne Volle est la fille de Vincent Volle.",[S(2,.38,1)]),
  ('lieu','lieu','La maison',"habitants au lieu des Ribes","",[S(3,0,.36)]),
  ('parrain','temoin','Le parrain',"son parrain a été Pierre Michel son oncle","",[S(3,.52,1),S(4,0,.17)]),
  ('marraine','temoin','La marraine',"Jeanne Vialle sa grand mère","Une grand-mère de plus : femme de Vincent Volle ou mère de Jacques Michel, l’acte ne le dit pas.",[S(4,.37,.79)])],
 ["{date|L’an mil sept cens soixante treize et le quatrième aoust est né et baptisé le cinq} {enfant|Jean Antoine Michel}, {parents|fils légitime de Jacques et de Jeanne Volle}, {lieu|habitants au lieu des Ribes}, parroisse de Mesillac. {parrain|Son parrain a été Pierre Michel son oncle} et {marraine|sa marraine Jeanne Vialle sa grand mère}. Présents Claude Lafont et Mathieu Chiroussel, illitérés."],
 '4 août 1773',[['Lu','La date, les parents, le parrain et la marraine.'],['Pas établi','De quel côté Jeanne Vialle est la grand-mère.']])
S=lignes_(150,240,1.111,(260,130,1420,100),(260,208,1490,130),(240,262,1340,188),(260,322,1490,235),(240,378,1490,285),(240,428,1420,340),h=17)
bapt('naissance-jacques-antoine-volle-1774','Jacques Antoine, né à Combechave',"Un fils de Jacques et de Suzanne, porté au baptême par son frère et sa sœur.",[150,300,1520,640],
 [('date','lieu','La date',"le quatorzième janvier","",[S(1)]),
  ('enfant','parent','L’enfant',"Jacques Antoine Volle","",[S(2,.21,.51)]),
  ('parents','parent','Ses parents',"fils légitime de Jacques et de Susanne Chambonnet","Les parents de Pierre.",[S(2,.52,1),S(3,0,.37)]),
  ('lieu','lieu','La maison',"habitants à la grange de Combechave","",[S(3,.38,1)]),
  ('parrain','temoin','Le parrain',"Jacques Volle son frère","Le frère né en 1754.",[S(4,.36,1)]),
  ('marraine','temoin','La marraine',"Marianne Volle sa sœur","La sœur née en 1758.",[S(5,0,.6)])],
 ["L’an mil sept cens soixante quatorze et {date|le quatorzième janvier} est né et baptisé {enfant|Jacques Antoine Volle}, {parents|fils légitime de Jacques et de Susanne Chambonnet}, {lieu|habitants à la grange de Combechave}, parroisse de Mezillac. Son parrain a été {parrain|Jacques Volle son frère} et sa marraine {marraine|Marianne Volle sa sœur}. Présents Claude Chasson et Jean Jacques Volle, illitérés."],
 '14 janvier 1774',[['Lu','La date, la maison et les parents.'],['Lu','Un frère de plus, Jean Jacques Volle.']])
S=lignes_(80,620,1.056,(270,180,1440,122),(265,235,1420,168),(260,282,1420,222),(265,332,1490,286),(265,378,1450,332),(265,428,1460,386),h=18)
bapt('naissance-jean-et-marie-volle-1775','Des jumeaux à Combechave',"Jean et Marie naissent le même jour de juin 1775. Leurs aînés sont leurs parrains et marraines.",[150,700,1520,1080],
 [('date','lieu','La date',"le dix septième juin sont nés et baptisés le dix huit","",[S(1,.33,1),S(2,0,.2)]),
  ('jumeaux','parent','Les jumeaux',"Jean Volle et Marie Volle jumeaux","",[S(2,.22,.83)]),
  ('parents','parent','Leurs parents',"de Jacques et de Susanne Chambonnet","",[S(3,0,.62)]),
  ('lieu','lieu','La maison',"habitants au mas de Combe Chave","",[S(3,.63,1),S(4,0,.18)]),
  ('pj','temoin','Pour Jean',"le parrain de Jean, Jean Jacques Volle son frère et sa marraine Marie Anne Volle sa sœur","",[S(4,.52,1),S(5,0,.62)]),
  ('pm','temoin','Pour Marie',"le parrain de Marie Jacques Volle son frère et sa marraine Susanne Chasson","",[S(5,.64,1),S(6,0,.75)])],
 ["L’an mil sept cens soixante quinze et {date|le dix septième juin sont nés et baptisés le dix huit} {jumeaux|Jean Volle et Marie Volle jumeaux}, enfants légitimes {parents|de Jacques et de Susanne Chambonnet}, {lieu|habitants au mas de Combe Chave}, parroisse de Mezillac. {pj|Le parrain de Jean, Jean Jacques Volle son frère, et sa marraine Marie Anne Volle sa sœur}. {pm|Le parrain de Marie, Jacques Volle son frère, et sa marraine Susanne Chasson}."],
 '17 juin 1775',[['Lu','La date, la maison et les parents.'],['Lu','Au moins deux frères, Jacques et Jean Jacques, et une sœur, Marianne.']])
# ---------- 1809 : Jeanne Michel témoin
acte('temoin-jeanne-michel-la-feuille-1809','Jeanne Michel, témoin à une naissance',"En février 1809, la femme de Pierre Volle est témoin de la naissance d’une fille d’Antoine Michel. Elle habite déjà La Feuille.",[1040,130,1920,1080],K(1000,100,1.5),
 [('date','lieu','La date',"L’an 1809, le cinq jour du mois de février","",[(140,330,1110,322),(140,382,1110,380)]),
  ('pere','parent','Le père',"Antoine Michel, âgé de trente six ans, voiturier","Très probablement Jean Antoine Michel, le frère de Jeanne.",[(140,590,760,585),(140,635,1010,632),(140,682,740,680)]),
  ('mere','parent','La mère',"Madeleine Souche, son épouse","La mariée de 1803.",[(140,835,1100,828),(140,882,640,878)]),
  ('enfant','parent','L’enfant',"Marianne","Née la veille, le 4 février.",[(140,940,1110,935)]),
  ('jeanne','epoux','Jeanne Michel',"Jeanne Michel, ménagère, âgée de quarante ans, au mas de La Feuille","Elle est le second témoin : une femme, ce qui est rare à la mairie.",[(430,1140,1110,1135),(140,1190,1240,1185),(140,1238,720,1232)])],
 ["{date|L’an 1809, le cinq jour du mois de février}, est comparu {pere|Antoine Michel, âgé de trente six ans, voiturier}, lequel nous a présenté un enfant du sexe féminin né le jour ci devant, de lui déclarant et de {mere|Madeleine Souche, son épouse}, et auquel il a déclaré donner le prénom de {enfant|Marianne}. En présence de Louis Souchon, âgé de vingt neuf ans, cultivateur, et de {jeanne|Jeanne Michel, ménagère, âgée de quarante ans, demeurant au mas de La Feuille}."],
 apports=[['Lu','Jeanne Michel habite La Feuille en 1809.'],['Très probable','Que Marianne soit sa nièce.']],date='5 février 1809',aide='La page de droite.')
# ---------- Recensements
def rang(y0,y1,x0,x1,h):return [(x0,y0,x1,y1,h)]
k=K(0,850,1.7647)
acte('recensement-1851-mezilhac','1851 : la maison du maire Beydon',"Jean Pierre Beydon est maire de Mézilhac. Sa fille Elisa épousera un fils Volle vingt-deux ans plus tard. Elle n’est pas sur cette page, qui s’arrête au septième de la maison.",[100,935,870,1215],k,
 [('pere','parent','Le maire',"Beydon Jean Pierre, propriétaire, maire, 46 ans","",[(460,222,1430,218,30)]),
  ('mere','parent','Sa femme',"Vallette femme Beydon Hortense, ménagère, 44 ans","Au recensement, la femme est encore inscrite sous son nom de naissance.",[(460,283,1430,278,30)]),
  ('fils','temoin','Les cinq fils',"André Célestin, 24 ans, Gustave, 18 ans, Jovitte, 15 ans, Aimé, 10 ans, Jules, 7 ans","Les frères d’Elisa.",[(460,345,1430,340,28),(460,408,1430,403,28),(460,470,1430,465,28),(460,532,1430,527,28),(460,595,1430,590,28)])],
 ["Saint-Bérent, mas. Maison 1, ménage 1.","{pere|1. Beydon Jean Pierre, propriétaire, maire, 46 ans.} {mere|2. Vallette femme Beydon Hortense, ménagère, 44 ans.} {fils|3. Beydon André Célestin, leur fils, 24 ans. 4. Gustave, 18 ans. 5. Jovitte, 15 ans. 6. Aimé, 10 ans. 7. Jules, 7 ans.}"],
 apports=[['Lu',"Jean Pierre Beydon est maire en 1851."],['Lecture incertaine',"Le prénom Jovitte."]],date='1851')
k=K(50,250,1.4294)
acte('recensement-1866-mezilhac','1866 : Jean Pierre Beydon, veuf, et sa fille Elisa',"Quinze ans après avoir été maire, Jean Pierre Beydon est veuf. Il vit avec deux de ses enfants et deux domestiques, dont un jeune Volle.",[150,250,900,1035],k,
 [('pere','parent','Le père',"Beydon Jean Pierre, cultivateur, chef de ménage, veuf, 60 ans","",[(425,878,1190,868,27)]),
  ('enfants','epoux','Les deux enfants',"Gustave, son fils, 30 ans ; Eliza, sa fille, 18 ans environ","Elisa épousera André Volle en 1873.",[(425,928,1190,918,27),(425,983,1190,975,27)]),
  ('brie','temoin','La servante',"Briende Rosalie, domestique, 30 ans","",[(425,1037,1190,1030,27)]),
  ('regis','temoin','Le jeune Volle',"Volle Régis, domestique, 16 ans","La table des naissances montre deux Régis Volle : Régis André (mars 1847, fils d’André) et un autre né début 1848. Lequel est ici, rien ne le dit.",[(425,1088,1190,1080,27)])],
 ["Mézilhac, village. Maison 37.","{pere|14. Beydon Jean Pierre, cultivateur, chef de ménage, veuf, 60 ans.} {enfants|15. Beydon Gustave, son fils, 30 ans. 16. Beydon Eliza, fille, 18 ans environ.} {brie|17. Briende Rosalie, domestique, 30 ans.} {regis|18. Volle Régis, domestique, 16 ans.}"],
 apports=[['Lu',"Jean Pierre Beydon est veuf en 1866."],['Lecture incertaine',"L’âge d’Eliza et le nom de la servante."],['À vérifier',"Qui est le jeune Régis Volle."]],date='1866')
k=K(0,0,1)
acte('recensement-mezilhac-1866-volle','1866 : l’auberge d’André Volle',"André, qui était tailleur d’habits à la naissance de ses filles, tient maintenant une auberge à Mézilhac. Deux de ses enfants vivent encore avec lui.",[420,1660,1650,2000],k,
 [('pere','parent','L’aubergiste',"Volle André, aubergiste, chef de ménage, 59 ans","Né en 1808, il en a plutôt 58.",[(712,1750,1590,1740,31)]),
  ('mere','parent','Sa femme',"Sanial Victoire, sa femme, 53 ans","",[(712,1812,1590,1803,31)]),
  ('rosalie','epoux','Rosalie',"Volle Rosalie, fille, 24 ans","La seconde Rosalie, née en 1841. Le prénom a été corrigé sur la ligne.",[(712,1876,1590,1868,31)]),
  ('andre','epoux','André',"Volle André, fils, 18 ans","Il se mariera avec Elisa Beydon en 1873.",[(712,1940,1590,1932,31)])],
 ["Mézilhac, village. Maison 6.","{pere|21. Volle André, aubergiste, chef de ménage, 59 ans.} {mere|22. Sanial Victoire, sa femme, 53 ans.} {rosalie|23. Volle Rosalie, fille, 24 ans.} {andre|24. Volle André, fils, 18 ans.}"],
 apports=[['Lu',"André est aubergiste en 1866."]],date='1866')
k=K(0,0,1)
acte('recensement-1886-saint-genest','1886 : les Aimé à Combe de Mars',"Henri Aimé, Julie Monteil et leurs quatre enfants. L’aînée, Julie, épousera Marius Volle. Plus haut sur la même page, les Curinier ont un bébé, Marie.",[120,480,1330,1860],k,
 [('curinier','temoin','La famille Curinier',"Curinier Louis, chef, 35 ans ; Courthial Victorine, sa femme, 27 ans ; leurs enfants Louis, Fanny et Marie","Marie, âgée de quelques mois, est très probablement la Marie Curinier qui vivra chez les Volle en 1926.",[(380,525,1190,520,24),(380,575,1190,570,24),(380,625,1190,620,24),(380,678,1190,673,24),(380,728,1190,723,24)]),
  ('henri','parent','Le père',"Aymé Henri, 34 ans, cultivateur, chef","",[(380,1550,1190,1544,25)]),
  ('mere','parent','La mère',"Monteil Julie, ménagère, femme","",[(380,1601,1190,1595,25)]),
  ('julie','epoux','La fille aînée',"Aymé Julie, 8 ans, fille","Elle a 8 ans. Elle se mariera avec Marius Volle en 1898.",[(380,1655,1190,1649,25)]),
  ('autres','parent','Les trois autres',"Marie, 6 ans, Henri, 3 ans, et « Emilie », un nourrisson","Le dernier est un garçon, Émile : le recenseur l’a écrit au féminin.",[(380,1706,1190,1700,25),(380,1757,1190,1751,25),(380,1808,1190,1802,25)])],
 ["Combe de Mars. {curinier|844 à 848. Curinier Louis, chef ; Courthial Victorine, femme ; Curinier Louis, fils ; Fanny, fille ; Marie, fille.}","Maison 19, ménage 19. {henri|865. Aymé Henri, chef.} {mere|866. Monteil Julie, femme.} {julie|867. Aymé Julie, fille.} {autres|868. Marie, fille. 869. Henri, fils. 870. Emilie, fille.}"],
 apports=[['Lu',"Les six personnes de la maison Aimé."],['Très probable',"Que le bébé Marie Curinier soit la future compagne ou femme d’André Eugène Volle."]],date='1886')
acte('recensement-mezilhac-1926-volle','1926 : trois générations autour d’Eugène Volle',"André, le fils de l’aubergiste, a 78 ans. Il vit avec son fils André Eugène, Marie Curinier et un jeune berger venu d’Alsace.",[150,0,2000,649],k,
 [('andre','parent','Le chef de ménage',"Volle André, 1848, chef de ménage, néant","Il est le premier de la maison. « Néant » : pas de métier.",[(485,374,1990,370,36)]),
  ('eugene','epoux','Le fils',"Volle Eugène, 1878, fils, cultivateur exploitant, patron","André Eugène, le frère de Marius.",[(485,452,1990,448,36)]),
  ('marie','epoux','La belle-fille',"Curinier Marie, 1885, née à Saint-Genest-Lachamp, belle-fille","Elle porte encore son nom de naissance, comme le font les recensements.",[(485,536,1990,532,36)]),
  ('riss','temoin','Le berger',"Riss André, 1911, né en Alsace, aide, berger chez Volle Eugène","Un adolescent d’une quinzaine d’années placé à la ferme.",[(485,618,1990,614,31)])],
 ["Maison 30, ménage 34. {andre|122. Volle André, 1848, chef de ménage.} {eugene|123. Volle Eugène, 1878, fils, cultivateur exploitant.} {marie|124. Curinier Marie, 1885, belle-fille.} {riss|125. Riss André, 1911, Alsace, aide, berger.}"],
 apports=[['Lu',"Les quatre personnes et leurs années de naissance."],['Déduit',"« Belle-fille » : Eugène et Marie sont mariés avant 1926."]],date='1926')
# ---------- Tables
def table(fe,titre,resume,cadre,liste,texte,apports,date):
    acte(fe,titre,resume,cadre,K(0,0,1),liste,texte,apports=apports,date=date,aide='Une table est l’index des registres : un nom, une date d’acte.')
table('tabledecenale-andrevolle-naissance','La table des naissances : André et ses frères et sœurs',"La liste alphabétique des naissances de Mézilhac. Trois enfants d’André le tailleur s’y suivent, au milieu des Vialle et d’autres Volle.",[0,90,1800,1320],
 [('andre','epoux','André',"Volle André, 17 août 1848","Le père de Marius.",[(1055,650,1700,645,22)]),
  ('phil','parent','Sa sœur Philippine',"Volle Philippine, 17 mai 1844","",[(170,204,875,196,22)]),
  ('regis','parent','Son frère Régis André',"Volle Régis André, 17 mars 1847","",[(170,1165,875,1152,22)]),
  ('autre','temoin','Un autre Régis Volle',"Volle Régis, 4 janvier 1848","D’un autre foyer. C’est peut-être le jeune Régis, domestique chez Beydon en 1866 : non prouvé.",[(1060,353,1700,346,22)])],
 ["{phil|Volle Philippine, 17 mai 1844.} {regis|Volle Régis André, 17 mars 1847.} {autre|Volle Régis, 4 janvier 1848.} {andre|Volle André, 17 août 1848.}"],
 [['Lu','Les dates des actes.']],'1844-1850')
table('tabledecenale-mariage-andre-volle-1873','La table des mariages : André Volle et Marie Henriette Beydon',"Dans la table, le mariage tient en trois lignes : les deux noms et la date.",[960,250,1800,800],
 [('epoux','epoux','Les mariés',"Volle André et Beydon Marie Henriette","La mariée est appelée Elisa dans d’autres papiers.",[(1055,483,1750,477,25),(1150,524,1750,514,22)])],
 ["{epoux|Volle André et Beydon Marie Henriette, 10 février 1873.}"],[['Lu','Les deux noms et la date.']],'10 février 1873')
table('tabledecenale-volle-marius-ernest-naissance','La table des naissances de 1875 : Marius',"La liste de l’année 1875, signée par le maire Mathon. Marius y est inscrit sous ses deux prénoms, dans l’autre ordre.",[150,60,1050,1180],
 [('marius','epoux','Marius',"Volle Ernest Marius, acte 28, 26 août","Le numéro permet de retrouver l’acte dans le registre.",[(245,892,985,884,22)])],
 ["Noms et prénoms des individus, numéro, date des actes. {marius|Volle Ernest Marius, 28, 26 août.}"],[['Lu','Le numéro et la date de l’acte.']],'26 août 1875')
table('tabledecenale-deces-andre-volle-1893','La table des décès : André Volle, le tailleur',"André, né en 1808, tailleur d’habits puis aubergiste, meurt en juin 1893.",[960,300,1750,820],
 [('andre','epoux','André',"Volle André, 10 juin 1893","La date est écrite « 10 juin » ; l’année est celle de la ligne du dessus.",[(975,514,1660,522,22)])],
 ["{andre|Volle André, 10 juin 1893.}"],[['Lu','La date de l’acte.'],['Très probable','Qu’il s’agisse du tailleur né en 1808.']],'10 juin 1893')
table('table-mariages-andre-auguste-volle-1904','1904 : André Auguste se marie',"Le frère aîné de Marius épouse Marie Philippine Chasson à Mézilhac.",[1060,80,1970,320],
 [('epoux','epoux','Les mariés',"Volle André Augustave et Chasson Marie Philippine, 4 avril 1904","La table écrit « Augustave » pour Auguste.",[(1095,153,1555,144,26),(1165,205,1930,188,26)])],
 ["{epoux|Volle André Augustave et Chasson Marie Philippine, 4 avril 1904.}"],[['Lu','Les deux noms et la date.']],'4 avril 1904')
table('table-deces-mezilhac-elisa-beydon-1924','1924 : la mort d’Elisa Beydon',"La femme d’André Volle meurt en janvier 1924. La table l’inscrit sous son nom de naissance.",[150,100,1050,720],
 [('elisa','epoux','Elisa',"Beydon Elisa, 28 janvier 1924","La mère de Marius, à environ 76 ans.",[(230,643,1000,640,25)])],
 ["Mézilhac, décès 1923-1932. {elisa|Beydon Elisa, 28 janvier 1924.}"],[['Lu','La date de l’acte.']],'28 janvier 1924')
# ---------- Fiches matricules
def L(*r,h=16):return [(x0,y,x1,y-3,h) for x0,x1,y in r]
def fiche(fe,titre,resume,cadre,liste,texte,apports,date,mots=None):
    acte(fe,titre,resume,cadre,K(0,0,1),liste,texte,apports=apports,date=date,mots=mots or [],aide='La fiche matricule suit un homme de ses 20 ans à la fin de ses obligations militaires.')
fiche('registre-matricule-marius-volle','Marius, le cantonnier : sa fiche militaire',"Des orteils en marteau le font verser dans le service auxiliaire. Pendant la Grande Guerre, il reste cantonnier aux chemins de fer de la Haute-Loire.",[100,150,1661,2250],
 [('naissance','parent','Sa naissance',"Né le 26 août 1875 à Mézilhac, fils d’André et de Beydon Eliza, cultivateur","",L((265,1068,345),(246,1068,455),(246,1068,490),(246,1068,522),h=18)),
  ('signal','epoux','Son portrait',"Cheveux et sourcils noirs, yeux bruns, front couvert, nez rond, bouche grande, menton rond, visage large, 1 m 58","C’est la seule description de lui que l’on ait.",L((1078,1546,352),(1078,1546,378),(1078,1546,404),(1078,1546,430),(1078,1546,456),h=13)),
  ('decision','temoin','La décision',"Service auxiliaire, orteils en marteau","Des orteils repliés, gênants pour la marche.",L((246,1063,735),h=38)),
  ('rail','lieu','Le rail',"Classé non affecté de la compagnie des chemins de fer départementaux de la Haute-Loire, comme cantonnier à Dunières, du 26 mars 1907 au 21 mai 1919","Le cantonnier entretient la voie.",L((298,979,1363),(298,979,1397),(298,979,1430),h=18)),
  ('fin','temoin','En 1919',"Démissionnaire le 21 mai 1919, affecté au 61e régiment d’infanterie le 11 juillet 1919","",L((298,974,1490),(298,974,1523),h=17)),
  ('domiciles','lieu','Ses domiciles',"Gluiras, Beauchastel, puis la Haute-Loire, Dunières en 1903, et Saint-Fortunat en 1922, au hameau du Pont","Son fils André Marius sera à son tour cantonnier à Saint-Fortunat.",L((1073,1531,1405),(1073,1531,1436),(1073,1531,1466),(1073,1531,1495),(1073,1531,1524),(1073,1531,1554),h=14)),
  ('libre','epoux','La libération',"Libéré du service militaire le 10 novembre 1924","",L((308,964,2078),h=20))],
 ["{naissance|Né le 26 août 1875 à Mézilhac, fils d’André et de Beydon Eliza, cultivateur.} {signal|Cheveux et sourcils noirs, yeux bruns, 1 m 58.}","{decision|Service auxiliaire, orteils en marteau.}","{rail|Cantonnier à Dunières pour les chemins de fer départementaux de la Haute-Loire, 1907-1919.} {fin|Démissionnaire le 21 mai 1919, affecté au 61e régiment d’infanterie.}","{domiciles|Gluiras, Beauchastel, Dunières, Saint-Fortunat.} {libre|Libéré le 10 novembre 1924.}"],
 [['Lu','Son signalement, son métier et ses domiciles.'],['Lecture incertaine','Les noms de lieux-dits de la liste des domiciles.']],'classe 1895',
 [['Service auxiliaire','Un soldat jugé apte aux travaux de l’arrière, pas au combat.']])
fiche('registre-matricule-andre-auguste-volle-frere-marius','André Auguste, le hussard',"Le frère aîné de Marius fait trois ans de cavalerie, puis s’installe à Lyon. Rappelé en 1914, il reste sous les drapeaux jusqu’en janvier 1919.",[100,150,1460,2300],
 [('naissance','parent','Sa naissance',"Né le 14 octobre 1873 à Mézilhac, fils d’André et de Beydon Marie Eliza","",L((138,923,405),(116,923,545),(116,923,578),h=18)),
  ('signal','epoux','Son portrait',"Sourcils bruns, yeux châtains, visage large, 1 m 62","",L((945,1402,402),(945,1402,428),(945,1402,451),(945,1402,473),(945,1402,499),h=13)),
  ('active','temoin','Son service',"Incorporé le 15 novembre 1894, chasseur de 2e classe, envoyé en congé le 19 septembre 1897. Certificat de bonne conduite accordé","Au 8e régiment de chasseurs à cheval.",L((175,923,948),(175,923,979),(175,923,1009),h=17)),
  ('lyon','lieu','Lyon',"Rue Cuvier, puis 6 rue Pasteur à partir de juin 1910","",L((945,1419,1430),(945,1419,1462),(945,1419,1492),(945,1419,1522),h=14)),
  ('demob','epoux','La démobilisation',"En congé illimité de démobilisation le 14 janvier 1919, se retire à Lyon, 6 rue Pasteur","",L((165,843,1410),(165,843,1441),(165,843,1470),(165,843,1498),h=16)),
  ('campagne','temoin','La guerre',"Campagne contre l’Allemagne du 6 au 21 août 1914, puis du 4 septembre 1914 au 14 janvier 1919","Il a 40 ans à la mobilisation.",L((175,843,1556),(175,843,1587),(175,843,1619),h=17)),
  ('rappel','temoin','Le rappel',"Arrivé au 11e Hussards le 6 août 1914, renvoyé chez lui le 21, rappelé le 4 septembre, passé au 8e Hussards le 8 novembre 1915, puis au 11e en septembre 1917","",L((186,843,1822),(186,843,1861),(186,843,1898),(186,843,1931),(186,843,1962),h=18))],
 ["{naissance|Né le 14 octobre 1873 à Mézilhac, fils d’André et de Beydon Marie Eliza.} {signal|Sourcils bruns, yeux châtains, 1 m 62.}","{active|Incorporé le 15 novembre 1894, certificat de bonne conduite.} {lyon|Domicilié à Lyon, rue Cuvier puis rue Pasteur.}","{rappel|Arrivé au 11e Hussards le 6 août 1914, rappelé le 4 septembre.} {campagne|Campagne contre l’Allemagne de 1914 à 1919.} {demob|Démobilisé le 14 janvier 1919, se retire à Lyon.}"],
 [['Lu','Son service, ses domiciles et ses campagnes.']],'classe 1893')
fiche('registre-matricule-andre-eugene-volle-frere-marius','André Eugène et les poudreries',"Exempté en 1899, repris en 1914, il passe une partie de la guerre dans deux poudreries, où l’on fabrique les explosifs.",[60,200,1460,2200],
 [('naissance','parent','Sa naissance',"Né le 10 janvier 1878 à Mézilhac, fils d’André et de Beydon Elisa Hortense, cultivateur","",L((171,951,378),(174,945,514),(174,945,546),h=18)),
  ('signal','epoux','Son portrait',"Cheveux, sourcils et yeux noirs, front haut, nez fort, visage ovale, 1 m 65","",L((967,1405,373),(967,1405,400),(967,1405,423),(967,1405,446),(967,1405,469),h=13)),
  ('exempt','temoin','En 1899',"Exempté en 1899","Le motif est flouté.",L((171,495,727),h=30)),
  ('appel','temoin','En 1914 et 1915',"Reconnu bon pour le service armé en 1914, incorporé au 24e bataillon de chasseurs à pied, arrivé le 15 mars 1915","",L((224,860,1764),(224,860,1796),(224,860,1826),h=16)),
  ('poudre','lieu','Les poudreries',"Détaché à la poudrerie de Saint-Chamas le 13 octobre 1915, puis à la poudrerie nationale de Saint-Fons le 21 janvier 1917","Saint-Chamas est dans les Bouches-du-Rhône, Saint-Fons près de Lyon.",L((246,860,1855),(246,860,1884),(246,860,1911),h=15)),
  ('fin','epoux','La fin',"Passé au 84e régiment d’artillerie lourde le 1er juillet 1917, réformé n° 2 le 25 mars 1918","« Réformé n° 2 » : renvoyé chez lui sans pension.",L((235,860,1938),(235,860,1967),(240,855,1999),(240,855,2028),h=15))],
 ["{naissance|Né le 10 janvier 1878 à Mézilhac, fils d’André et de Beydon Elisa Hortense.} {signal|Yeux noirs, 1 m 65.}","{exempt|Exempté en 1899.} {appel|Incorporé au 24e bataillon de chasseurs, arrivé le 15 mars 1915.}","{poudre|Poudrerie de Saint-Chamas en 1915, de Saint-Fons en 1917.} {fin|84e régiment d’artillerie lourde, réformé le 25 mars 1918.}"],
 [['Lu','Son service pendant la guerre.'],['Flouté','Les mentions médicales.']],'classe 1898',
 [['Poudrerie','Usine d’État qui fabrique poudres et explosifs.']])
# ---------- Plans
acte('cadastre-combe-de-mars-plan','Combe de Mars en 1840 : la maison B 351',"Le plan du cadastre dessine chaque parcelle avec son numéro. La maison des Aimé à Combe de Mars porte le numéro B 351.",[2300,480,2900,980],K(0,0,1),
 [('nom','lieu','Le quartier',"Combe Chaude et Combe de Mars","Le nom que le géomètre donne à ce coin de la commune.",[(2315,602,2735,594,13)]),
  ('maison','epoux','La maison',"B 351","Elle est teintée en rose, avec un petit bâtiment juste en dessous.",[(2754,780,2782,780,9)]),
  ('chemin','lieu','Le chemin',"Le chemin qui descend vers la maison","Il longe les parcelles 348 à 350.",[(2632,858,2670,878,7),(2670,878,2715,866,7),(2715,866,2790,775,7)])],
 ["{nom|Combe Chaude et Combe de Mars.} {maison|Maison B 351.} {chemin|Chemin d’accès.}"],
 apports=[['Lu','La place exacte de la parcelle sur le plan.']],date='1840',aide='Plan cadastral : la carte des parcelles de la commune, section par section.')
acte('cadastre-magnanoux-plan','Magnanoux en 1840 : trois groupes de maisons',"Le hameau des Aimé avant leur installation à Combe de Mars. Le plan écrit « les Manianoux » et montre trois petits groupes de bâtiments le long du chemin.",[1650,880,2200,1340],K(0,0,1),
 [('nom','lieu','Le nom',"Les Manianoux","L’orthographe du géomètre ; on écrit aujourd’hui Magnanoux.",[(1895,1284,2128,1284,22)]),
  ('nord','epoux','Le groupe du haut',"Les bâtiments du nord","",[(1987,928,2028,928,20)]),
  ('milieu','epoux','Le groupe du milieu',"Les bâtiments du milieu","",[(1922,1057,1956,1057,13),(1922,1078,1955,1082,9)]),
  ('sud','epoux','Le groupe du bas',"Les bâtiments du sud","Le plan seul ne dit pas lequel est celui des Aimé.",[(1945,1116,1972,1112,12),(1948,1140,1976,1140,14)])],
 ["{nom|Les Manianoux.}","{nord|Bâtiments du nord.} {milieu|Bâtiments du milieu.} {sud|Bâtiments du sud.}"],
 apports=[['Lu','La forme du hameau en 1840.']],date='1840',aide='Plan cadastral : la carte des parcelles de la commune, section par section.')

# ---------- Paul Félix Conrozier, mari de Jeanne Volle (28/12)
from pages import d,F
d('paul-conrozier-1912',F+'volle/fratries/Naissance-Paul-Felix-Conrozier-1912-Dompnac-acte-11-page.jpg',"La naissance de Paul Félix, et ce que la mairie ajoute en marge",'16 octobre 1912','Dompnac (Ardèche)','conrp germainc mroussel jeannev',[0,40,824,1240],
 "Paul Félix épouse Jeanne Volle en 1937 et meurt à la guerre en 1940. Son acte de naissance raconte les trois dates sur une seule page.",
 [('mort','lieu','Sa mort',"Décédé le 26-5-1940, région de Maubeuge, Mort pour la France","Ajouté par la mairie pendant ou après la guerre.",[b(372,100,630,97,13),b(458,126,760,120,13),b(482,154,765,151,13)]),
  ('date','lieu','La date',"le seize du mois d'octobre","Il est né la veille, le 15.",[b(232,276,600,274,12),b(195,297,720,292,12)]),
  ('pere','parent','Le père',"Germain Conrozier, trente-six ans, cultivateur, à Pourcharesse","Pourcharesse est un hameau de Dompnac.",[b(215,447,490,440,13),b(168,474,700,470,13),b(168,499,780,494,13)]),
  ('ne','epoux','La naissance',"né le quinze octobre à quatre heures du soir","",[b(200,548,730,542,13),b(166,571,760,565,13)]),
  ('mere','parent','La mère',"Marie Roussel, trente-trois ans, ménagère","",[b(245,637,625,630,13),b(166,661,772,654,13)]),
  ('prenom','epoux','Le prénom',"Paul Félix","",[b(215,699,385,695,16)]),
  ('temoins','temoin','Les témoins',"Louis Reboul, cultivateur, et Jean Coudeyre, instituteur","",[b(168,741,350,737,12),b(168,806,420,800,12)]),
  ('mariage','epoux','Son mariage',"Marié à Saint-Fortunat le 14 septembre 1937 avec Volle Jeanne Marie","Écrit de travers dans la marge, et reçu à Dompnac le 20 septembre.",[b(12,955,130,955,190)])],
 ["{date|L’an mil neuf cent douze, le seize du mois d’octobre}, à onze heures du matin, devant Théodore Jouve, maire de Dompnac, est comparu {pere|Germain Conrozier, âgé de trente-six ans, cultivateur, demeurant à Pourcharesse}, lequel nous a présenté un enfant du sexe masculin, {ne|né le quinze octobre à quatre heures du soir}, enfant légitime de lui et de {mere|Marie Roussel, son épouse, âgée de trente-trois ans, ménagère}, auquel enfant il a déclaré donner les prénoms de {prenom|Paul Félix}. En présence de {temoins|Louis Reboul, cultivateur, et de Jean Coudeyre, instituteur}.",
  "En marge : {mariage|Marié à Saint-Fortunat le 14 septembre 1937 avec Volle Jeanne Marie}.","En haut : {mort|Décédé le 26-5-1940, région de Maubeuge (Nord), Mort pour la France}."],
 'Archives départementales de l’Ardèche, Dompnac, naissances 1912, 4 E 2909 10, acte n° 11','https://archives.ardeche.fr/ark:/39673/1087991',
 apports=[['Lu',"La date, le lieu, les parents, le mariage et la mort."],['Supposé',"Qu’il ait été séparé de son régiment : le 26 mai, le 14e zouaves combattait près de Douai, loin de Maubeuge."]])

# ---------- Fiche matricule de Maurice Charles Volle, envoyée par les Archives de l'Ardèche (28/12)
from pages import page
_Z=lambda x0,y0,x1,y1:[[x0,y0,x1,y1]]
page('maurice-fiche','fiche-matricule-maurice-volle',F+'volle/Matricule-Maurice-Charles-Volle-1935-n269-FRAD007_1R327_0393.jpg',"La fiche militaire de Maurice, le frère d'Élise",[75,25,1400,1960],
 "Boulanger à Avignon, incorporé en 1936, rappelé en 1939. La fiche s'arrête au 10 septembre 1939.",
 [('nom','epoux','Maurice',"Volle, Maurice Charles, matricule 269","",_Z(130,35,650,170)),
  ('etat','lieu','Sa naissance',"Né le 4 mai 1915 à Saint-Fortunat","",_Z(140,232,835,258)),
  ('avignon','lieu','Avignon',"résidant à Avignon, rue des Teinturiers, 67, profession de boulanger","Son adresse vers 1935.",_Z(140,295,835,350)),
  ('parents','parent','Ses parents',"fils de feu Marius Ernest et d'Aimé Julie Mélanie, domiciliés à Saint-Fortunat","« Feu » : son père est déjà mort.",_Z(140,355,835,400)),
  ('portrait','temoin','Son signalement',"Cheveux noirs, yeux bleus, visage rond, 1 mètre 66","",_Z(840,240,1265,400)),
  ('corps','parent','Le bataillon',"Affecté au 27e bataillon de chasseurs à pied, arrivé au corps le 19 octobre 1936","C'est le bataillon d'Annecy.",_Z(140,702,735,745)),
  ('sante','temoin','Le service auxiliaire',"Classé service auxiliaire par la commission de réforme d'Annecy du 9 novembre 1936 pour « exostose […] gros orteil gauche. Insuffisance musculaire des membres inférieurs »","Une excroissance d'os au gros orteil et des jambes jugées faibles : il est écarté du service armé.",_Z(140,748,850,830)),
  ('conge','lieu','Le retour',"Envoyé en congé le 14 octobre 1938 (…) se retire à Saint-Fortunat","Certificat de bonne conduite accordé.",_Z(140,832,840,903)),
  ('rappel','parent','Le rappel',"Convoqué le 24 mars 1939 au 27e bataillon de chasseurs à pied","Cinq mois avant la guerre.",_Z(140,905,835,962)),
  ('mort','epoux','Sa mort',"Décédé accidentellement à Annecy le 10 septembre 1939","La fiche ne dit pas comment. La liste des morts de 1939-1945 dit : noyade, à Pringy, la commune voisine.",_Z(140,975,845,1033)),
  ('campagne','lieu','Une semaine de guerre',"Zone des armées du 2 au 10 septembre 1939","",_Z(140,1430,480,1478))],
 ["{nom|Volle, Maurice Charles}. {etat|Né le 4 mai 1915 à Saint-Fortunat}, {avignon|résidant à Avignon, rue des Teinturiers, 67, profession de boulanger}, {parents|fils de feu Marius Ernest et d'Aimé Julie Mélanie, domiciliés à Saint-Fortunat}. {portrait|Cheveux noirs, yeux bleus, visage rond, 1 m 66}.",
  "{corps|Affecté au 27e bataillon de chasseurs à pied, arrivé au corps le 19 octobre 1936}. {sante|Classé service auxiliaire le 9 novembre 1936 pour « exostose au niveau de l'articulation métacarpophalangienne gros orteil gauche. Insuffisance musculaire des membres inférieurs »}. {conge|Envoyé en congé le 14 octobre 1938, se retire à Saint-Fortunat}. {rappel|Convoqué le 24 mars 1939 au 27e bataillon de chasseurs à pied}.",
  "{mort|Décédé accidentellement à Annecy le 10 septembre 1939}. {campagne|Zone des armées du 2 au 10 septembre 1939}."],
 k=2058/1437,apports=[['Lu',"Son métier, son adresse à Avignon, son service et la date de sa mort."],['Recoupé',"Mémoire des hommes donne la même date, et précise la noyade."]])

# ---------- Mariage de Jean Antoine Volle, 1828 (les deux pages de l'acte mises côte à côte)
_q=lambda *z:[b(*[round(v*.601) for v in z[:4]],round((z[4] if len(z)>4 else 17)*.601))]
def _Q(*l):return [_q(*z)[0] for z in l]
d('volle-chastagnier-1828',F+'site/pieces/Mariage-Volle-Chastagnier-1828.jpg',"Le mariage qui redonne à Pierre son prénom",'2 février 1828','Mézilhac (Ardèche)','pierrev michel jeanantv chastag',[0,0,1202,866],
 "Jean Antoine Volle, fils de Pierre et de Jeanne Michel, épouse Henriette Chastagnier. Ses deux parents sont là. La mairie appelle son père Jean Pierre.",
 [('date','lieu','La date',"mil huit cent vingt huit, le second du mois de février","Le 2 février 1828, à dix heures du matin.",_Q((232,344,672,358),(228,381,478,380))),
  ('maire','temoin','Le maire',"Benoît Célestin Beydon","Un Beydon, comme la femme qu'épousera le neveu de Jean Antoine en 1873. Le lien entre les deux n'est pas cherché.",_Q((465,425,812,420),(525,455,640,448))),
  ('ja','epoux','Le marié',"Jean Antoine Volle, trente ans, cultivateur, au lieu de la Feuille","Le frère d'André, l'ancêtre de Camille. Il est donc né vers 1798.",_Q((262,520,690,532),(268,548,500,550),(640,568,880,570),(660,602,918,602))),
  ('jp','parent','Son père',"Jean Pierre Volle, cultivateur, domicilié à Mézilhac","C'est le Pierre Volle mort en 1831. Ce prénom double n'était dans aucun autre acte lu.",_Q((410,612,722,620),(640,645,795,640))),
  ('mere','parent','Sa mère',"Jeanne Marie Michel, au lieu de la Feuille","Elle est vivante et présente.",_Q((310,667,622,672),(625,698,912,712))),
  ('accord','parent',"L'accord des parents","son père et sa mère ici présents et acceptants","Les deux parents de Jean Antoine assistent au mariage.",_Q((755,732,912,748),(212,755,795,768))),
  ('hc','epoux','La mariée',"Henriette Chastagnier, vingt deux ans, ménagère","Sa famille habite la Mothe.",_Q((275,965,745,962),(268,998,430,998))),
  ('hp','parent','Les parents de la mariée',"Jacques Chastagnier, cultivateur, et feue Jeanne Saussac","La mère est morte avant le mariage.",_Q((400,1060,750,1062),(285,1118,575,1122))),
  ('unis','lieu','La déclaration',"jean antoine volle et henriette Chastagnier sont unis en mariage","",_Q((1385,520,1792,522),(1268,552,1682,552))),
  ('freres','temoin','Les témoins',"Jean Antoine et Jacques Chastagnier, frères de la future","Avec eux, Claude Chanut et Jean Chasson, des voisins.",_Q((1360,705,1645,705),(1360,803,1600,803),(1365,903,1735,903),(1355,1010,1645,1010),(1600,975,1975,978),(1600,1083,1960,1083)))],
 ["L'an {date|mil huit cent vingt huit, le second du mois de février} à dix heures du matin, par-devant nous {maire|Benoît Célestin Beydon}, officier de l'état civil de la commune de Mézilhac, canton d'Antraigues, sont comparus :",
  "1° {ja|jean antoine volle}, âgé de {ja|trente} ans, profession de cultivateur, natif de la commune de Mézilhac, domicilié {ja|au lieu de la Feuille}, fils majeur de {jp|jean pierre volle}, profession de cultivateur, domicilié à Mézilhac, et de {mere|jeane Marie Michel}, profession de ménagère, domiciliée {mere|au lieu de la Feuille}, ledit comparant ayant le consentement de {accord|son père et de sa mère ici présents et acceptants}.",
  "2° {hc|henriette Chastagnier}, âgée de {hc|vingt deux} ans, profession de ménagère, fille majeure de {hp|jaque Chastagnier}, cultivateur, et de {hp|feue jeanne Saussac}.",
  "{unis|jean antoine volle et henriette Chastagnier sont unis en mariage}. Témoins : Claude Chanut, jean Chasson, {freres|jean antoine et jaque Chastagnier, frères de la future}."],
 'Archives départementales de l’Ardèche, Mézilhac, mariages 1828, 4 E 158 6, acte n° 1','https://archives.ardeche.fr/ark:/39673/vta1ccb50ee1f177ac0',
 apports=[['Prouvé',"Pierre Volle et Jeanne Michel ont un autre fils, Jean Antoine, né vers 1798."],['Prouvé',"Pierre est aussi appelé Jean Pierre."],['Manque',"Son baptême et son mariage avec Jeanne Michel restent introuvables."]])

# ---------- Les Volle et les Chambonnet, 1672-1854 (dernière passe du 28/12)
def _L(x0,y0,x1,y1,h=12):
    """ligne penchée qui va de (x0,y0) à (x1,y1) ; renvoie le morceau entre les abscisses a et c."""
    y=lambda x:round(y0+(y1-y0)*(x-x0)/(x1-x0))
    return lambda a,c:b(a,y(a),c,y(c),h)
_AN=F+'volle/anciens/';_AD='Archives départementales de l’Ardèche, Mézilhac, ';_K='https://archives.ardeche.fr/ark:/39673/'
_R0=_AD+'registre paroissial 1670-1703, vue ';_L0=_K+'26e03d9c93865c8cd8aff86c40973d9d/daogrp/0/'
_R1=_AD+'registre paroissial 1703-1736, vue ';_L1=_K+'84166bf1d662c6787bd8ab134ebf5e61/daogrp/0/'
_B1=_K+'aefc59935fc7448516d9459e4ccf1992/daogrp/0/';_B2=_K+'dec1775fd17499ec7edff183b25fdd25/daogrp/0/'
_PR=['Présents illitérés',"Des témoins qui ne savent pas écrire."]
_FA=['Fille naelle et légitime',"« Naturelle et légitime » : née du couple marié."]

# 1672
l=[_L(114,365,627,363,10),_L(135,386,602,374,10),_L(139,409,602,392,10),_L(148,428,598,408,10),_L(148,447,602,426,10),_L(139,465,610,444,10),_L(141,482,618,457,10),_L(148,580,622,555,10)]
d('volle-mariage-1672',_AN+'Mariage-Jhean-Volle-x-Delphine-Chiraussel-1672-Mezilhac-vue37.jpg',"Le mariage de Jhean Volle et Delphine Chiraussel",'1er août 1672','Mézilhac (Ardèche)','jheanv chiraussel gabv1625 louysev achirau cfaure',[100,350,640,600],
 "C’est le plus ancien mariage Volle lu. Il nomme quatre parents, tous morts sauf peut-être la mère du marié.",
 [('date','lieu','La date',"le premier jour d'aoust","1672, sous Louis XIV.",[l[0](150,620)]),
  ('marie','epoux','Le marié',"Jhean Volle fils naturel et legitime a feu Gabriel et a Louyse","Son père Gabriel est mort. Le mot qui suit le prénom de sa mère est lu avec peine.",[l[2](145,598),l[3](150,220)]),
  ('lieu','lieu','Son métier',"habitant a Lanfraux, parroisse de Mezilhac, travailleur","Un travailleur vit du travail de ses bras, souvent à la journée.",[l[3](225,594)]),
  ('mariee','epoux','La mariée',"Delphine Chiraussel fille a feu Anthoyne et a feu Catherine Faure","Elle habite le Pré la Motte, et a environ vingt-cinq ans.",[l[4](380,598),l[5](145,600),l[6](145,300)]),
  ('temoins','temoin','Les témoins',"françois et Jhean Volle","D’autres Volle assistent au mariage.",[l[7](150,400)])],
 ["L'an mil six cens septante deux et {date|le premier jour d'aoust} (…) a esté beny le mariage d'entre {marie|Jhean Volle fils naturel et legitime a feu Gabriel et a Louyse […]}, {lieu|habitant a Lanfraux, parroisse de Mezilhac, travailleur}, agé de vingt sept ans d'une part, et de {mariee|Delphine Chiraussel legitime fille a feu Anthoyne et a feu Catherine Faure, habitante du Pré la Motte}, agée de vingt cinq ans d'autre (…). Présents {temoins|françois et Jhean Volle} (…), illitérés."],
 _R0+'37',_L0+'37',mots=[['Feu, feue',"Déjà mort, déjà morte."],['Illitéré',"Qui ne sait pas écrire."]],apports=[['Lu',"Les âges et les quatre parents."],['Lecture incertaine',"Le nom de la mère du marié et le hameau."]])

# 1678
l=[_L(101,376,637,354,9),_L(101,395,637,370,9),_L(87,413,637,385,9),_L(87,429,637,404,9),_L(87,445,637,420,9),_L(92,458,615,438,9)]
d('volle-bapteme-1678',_AN+'Bapteme-Gabriel-Volle-1678-Mezilhac-vue101.jpg',"Le baptême de Gabriel",'4 septembre 1678','Mézilhac (Ardèche)','gabv1678 jheanv chiraussel',[60,340,650,480],
 "Six ans après leur mariage, Jhean et Delphine font baptiser Gabriel. Il est né au Pré la Motte, la maison de sa mère.",
 [('date','lieu','La date',"Le quatriesme jour du mois de septembre annee 1678","",[l[0](105,480)]),
  ('gabriel','epoux','Gabriel',"Gabriel Volle fils","Né le 1er septembre.",[l[1](430,630)]),
  ('parents','parent','Ses parents',"a Jean et a Delphine Chiraussel maries","Le mariage de 1672 se retrouve ici.",[l[2](300,560)]),
  ('lieu','lieu','La maison',"au lieu de Pré la Motte","La famille y restera au moins jusqu’en 1747.",[l[3](90,330)]),
  ('parrains','temoin','Parrain et marraine',"Bertrand Volle, Jeanne Volle","Deux Volle qui habitent les Meynix.",[l[4](280,630),l[5](95,200)])],
 ["{date|Le quatriesme jour du mois de septembre annee 1678} a esté baptisé par moy Jean Reynaud, prestre et prieur de Mezilhac, {gabriel|Gabriel Volle fils} naturel et legitime {parents|a Jean et a Delphine Chiraussel maries} habitant {lieu|au lieu de Pré la Motte}, née le premier jour dud. mois. {parrains|Son parrain a esté Bertrand Volle, sa marraine Jeanne Volle}, habitant au lieu des Meynix (…), illitérés."],
 _R0+'101',_L0+'101',mots=[['Prieur',"Le prêtre qui dirige la paroisse."]],apports=[['Lu',"La naissance, les parents et la maison."]])

# 1702
l=[_L(53,584,668,548,9),_L(56,599,668,564,9),_L(56,616,676,578,9),_L(56,634,676,592,9),_L(56,655,676,606,9),_L(59,710,694,666,9),_L(59,728,530,696,9)]
d('volle-mariage-1702',_AN+'Mariage-Gabriel-Volle-x-Antoinette-Nury-1702-Mezilhac-vue284.jpg',"Le mariage de Gabriel Volle et Antoinette Nury",'29 novembre 1702','Mézilhac (Ardèche)','gabv1678 nury',[30,540,713,745],
 "Gabriel a vingt-quatre ans. Il épouse Antoinette Nury, de la Viole. Ils auront au moins deux filles et deux fils prénommés Jacques.",
 [('date','lieu','La date',"Le vinteneufviesme nouvembre de l'an mil sept cens deux","",[l[0](60,665)]),
  ('marie','epoux','Le marié',"quabriel Vole habitant au Pré la Mote","« Quabriel » : Gabriel, écrit comme on le disait.",[l[2](215,600)]),
  ('mariee','epoux','La mariée',"antoinete Nury de la Viole","",[l[3](150,450)]),
  ('temoins','temoin','Les témoins',"Jean Nury et Jaques Chasson, Jean et Simon Malartre","Aucun ne signe.",[l[5](300,690),l[6](62,330)])],
 ["{date|Le vinteneufviesme nouvembre de l'an mil sept cens deux}, apres les fiancailles faites et bans de mariage publiés (…) entre {marie|quabriel Vole habitant au Pré la Mote} d'une part, et {mariee|antoinete Nury de la Viole}, d'eux tous deux de cette parroisse, d'aultre (…), les ay mariés (…) en presence de {temoins|Jean Nury et Jaques Chasson, Jean Malartre et Simon Malartre}, illiteres. Teyssier, prieur."],
 _R0+'284',_L0+'284',mots=[['Bans',"L’annonce du mariage à l’église, plusieurs dimanches de suite."]],apports=[['Lu',"Les deux époux et leurs lieux."],['Non nommés',"Leurs parents. Le contrat du 9 novembre 1702 les donne."]])

# ---------- Les contrats chez les notaires de Marcols (31/12) : 1702 et 1753
_C53=_AN+'Contrat-mariage-Jacques-Volle-x-Suzanne-Chambonnet-1753-Lafont-2E9217-'
_C02=_AN+'Contrat-mariage-Gabriel-Volle-x-Antoinette-Nury-1702-Gerland-2E9209-'
_SL='Archives départementales de l’Ardèche, notaire Pierre Lafont, à Marcols, 2 E 9217, ';_KL=_K+'vtaf064c5bb62c42c87'
_SG='Archives départementales de l’Ardèche, notaire Jacques Gerland, à Marcols, 2 E 9209, ';_KG=_K+'vta49c1408f99dfe076'
l=[_L(250,337,1078,323),_L(250,384,1075,351),_L(250,426,1043,398),_L(253,467,1082,441),_L(250,509,1078,487),_L(250,548,1086,526),_L(250,590,1057,562),_L(250,630,1043,601),_L(246,665,1036,641),_L(246,708,1029,680),_L(246,737,993,723),_L(246,773,1043,759)]
m=[_L(243,1112,1060,1097),_L(243,1159,1000,1142),_L(243,1198,1071,1184),_L(243,1241,979,1234),_L(243,1284,1050,1266),_L(243,1326,1086,1309)]
d('volle-contrat-1753',_C53+'f140v.jpg',"Le contrat de Jacques et de Suzanne",'23 janvier 1753','Mézilhac (Ardèche)','jacquesvo chambonnet gabv1678 nury pchamb jville jacques1711 francoisech',[190,295,1110,1345],
 "La page qui manquait. Avant de se marier, Jacques et Suzanne passent devant le notaire, et le notaire nomme leurs parents. La date du 23 janvier est écrite en bas de la page précédente.",
 [('jacques','epoux','Le marié',"Jacques Volle fils legitime de feu gabriel et antoinete nury","Son père est mort. Il habite le mas de Pralamotte.",[l[2](545,1043),l[3](255,700)]),
  ('suzanne','epoux','La mariée',"Susanne Chambonnet fille legitime de feu pierre et Jeanne ville","Elle habite La Feuille. Son père est mort lui aussi.",[l[4](610,1078),l[5](250,900)]),
  ('frere','parent','Le frère',"de Jacques Volle son frere dud mas de pelamote","Le marié vient avec son frère aîné, qui s’appelle comme lui.",[l[8](250,1036)]),
  ('mere','parent','La mère et le futur beau-frère',"lad Ville sa mere, andre chassons, fiance de francoise Chambonnet","André Chasson doit épouser Françoise, la sœur de Suzanne.",[l[10](250,993),l[11](250,1043)]),
  ('dot','lieu','La part du marié',"la somme de trois cens trente livres","Le frère aîné donne à Jacques sa part de l’héritage de leur père.",[m[4](800,1050),m[5](245,520)])],
 ["Jour du mois de Janvier avant midy, pardevant nous notaire royal (…), establys en leurs personnes {jacques|Jacques Volle fils legitime de feu Gabriel et Antoinete Nury}, du mas de Prelamote, paroisse de Mesilhac, d’une part, et {suzanne|Susanne Chambonnet, aussy fille legitime de feu Pierre et Jeanne Ville}, du mas de la Feuille (…), procedant led. Volle de l’avis et conseil {frere|de Jacques Volle son frere dud. mas de Pelamote}, ici present, et lad. Chambonnet de celuy {mere|de lad. Ville sa mere, d’André Chassons (…), fiancé de Francoise Chambonnet, sœur de la susd.} (…)",
  "(…) led. Jacques Volle (…) a donné et constitué aud. Jacques Volle son frere, fiancé, pour ses droits de legitime paternelle ou interets d’iceux, {dot|la somme de trois cens trente livres} (…)."],
 _SL+'f° 140 v° (vue 283)',_KL,
 mots=[['Feu, feue',"Déjà mort, déjà morte."],['Mas',"Une ferme isolée ou un petit hameau."],['Légitime',"La part minimale de l’héritage des parents qui revient à chaque enfant."],['Livre',"La monnaie avant la Révolution."]],
 apports=[['Prouvé',"Les quatre parents, et que le mari de Suzanne est le Jacques né en 1725."],['Lu',"Le frère, la sœur et son fiancé."]])

n=[_L(144,904,940,880),_L(140,946,960,924),_L(152,988,984,956),_L(148,1032,1000,1000),_L(148,1072,1008,1040),_L(140,1116,992,1076),_L(140,1156,1008,1116)]
d('volle-contrat-1753-dot',_C53+'f141.jpg',"La dot de Suzanne",'23 janvier 1753','Mézilhac (Ardèche)','chambonnet pchamb jville francoisech',[90,860,1090,1280],
 "La page suivante. Du côté de Suzanne, ce sont sa mère et le fiancé de sa sœur qui paient, car sa sœur Françoise hérite du père.",
 [('payeurs','parent','Qui paie',"lad Ville et led andre chassons futur espoux de lad francoise chambonnet","La mère et le futur beau-frère.",[n[0](330,940),n[1](145,700)]),
  ('heritiere','parent','L’héritière',"heritiere […] du feu pierre chambonnet leur pere","Françoise reçoit les biens du père, à charge de payer la part de sa sœur.",[n[1](700,960),n[2](150,720)]),
  ('dot','lieu','La somme',"la somme de deux cens cinquante livres","La part de Suzanne sur les biens de son père, payée en trois fois jusqu’en 1754.",[n[5](150,740)])],
 ["(…) {payeurs|lad. Ville et led. André Chassons, futur espoux de lad. Françoise Chambonnet}, {heritiere|heritiere (…) dud. feu Pierre Chambonnet leur pere}, lesquels de leur bon gré ont donné et constitué a lad. Susanne Chambonnet fiancée, pour ses droits de legitime paternelle, {dot|la somme de deux cens cinquante livres}, laquelle led. André Chassons promet payer aud. Volle fiancé (…)."],
 _SL+'f° 141 (vue 284)',_KL,apports=[['Lu',"La somme, ceux qui la paient et les échéances."]])

c=[_L(300,1083,1104,1095),_L(308,1118,1108,1137),_L(308,1152,1108,1183),_L(308,1195,1100,1222),_L(312,1229,1108,1256),_L(315,1297,1100,1297),_L(319,1328,1120,1332),_L(315,1370,1100,1374),_L(315,1412,1100,1405)]
d('volle-contrat-1702',_C02+'f56v.jpg',"Le contrat de Gabriel et d’Antoinette",'9 novembre 1702','Marcols (Ardèche)','gabv1678 nury jheanv chiraussel jnury aulanier',[260,980,1125,1450],
 "Vingt jours avant leur mariage à l’église, Gabriel et Antoinette signent leur contrat chez le notaire. Il nomme leurs quatre parents.",
 [('gabriel','epoux','Le marié',"gabriel Volle fils naturel et legitime de feu Jean et delphine Chiraussel","Jhean est mort en 1701.",[c[2](640,1108),c[3](310,860)]),
  ('antoinette','epoux','La mariée',"antoinette nurit aussy fille legitime de Jacques et felix aulanier","Félix est ici un prénom de femme.",[c[4](660,1108),c[5](315,780)]),
  ('lieu','lieu','Leurs maisons',"du lieu du prelamotte … habitante de la grange de la Vialle","Le Pré la Motte pour lui, la grange de la Viole pour elle.",[c[3](870,1100),c[5](790,1100),c[6](320,560)]),
  ('oncle','temoin','L’oncle',"de lavis et permission de Jacques Chiraussel son oncle","Gabriel n’a plus son père : son oncle lui donne la permission.",[c[7](320,1100),c[8](315,620)])],
 ["Mariage de Gabriel Volle et Antoinette Nurit.","L’an mil sept cens deux et le neufviesme jour du mois de novembre apres midy (…), establys en leurs personnes {gabriel|Gabriel Volle fils naturel et legitime de feu Jean et Delphine Chiraussel}, du lieu du Prelamotte, paroisse de Mesilhac, d’une part, et {antoinette|Antoinette Nurit, aussy fille legitime de Jacques et Felix Aulanier}, {lieu|habitante de la grange de la Vialle} (…), {oncle|led. Gabriel Volle de l’avis et permission de Jacques Chiraussel son oncle} (…)."],
 _SG+'f° 56 v° (vue 265)',_KG,
 mots=[['Contrat de mariage',"L’accord sur les biens, signé chez le notaire avant la cérémonie."]],apports=[['Lu',"Les quatre parents, les deux maisons et l’oncle."]])

q=[_L(140,332,852,308),_L(192,372,860,340),_L(192,416,908,384),_L(192,464,908,428),_L(192,504,1032,472),_L(192,552,1036,512),_L(192,596,1036,564),_L(192,644,1028,608),_L(192,688,1028,652)]
d('aulanier-quittance-1702',_AN+'Quittance-Nury-Bonnefoy-succession-Aulanier-1702-Gerland-2E9209-f42v.jpg',"Une génération de plus : les Aulanier",'2 mars 1702','Marcols (Ardèche)','aulanier jnury paulan lgiraud',[90,170,1090,700],
 "Huit mois avant le mariage de sa fille, Jacques Nury vend la part d’héritage de sa femme. L’acte nomme les parents de Félix, déjà morts.",
 [('date','lieu','La date',"mil sept cens deux et le second jour du mois de mars","",[q[0](330,852),q[1](200,330)]),
  ('maris','epoux','Les deux maris',"Jacques nurit mary de felix aulanier et louis bonnefoy mary de louise aulanier","Ils agissent pour leurs femmes, deux sœurs.",[q[2](660,908),q[3](195,908)]),
  ('parents','parent','Les parents',"biens de feus pierre aulagnier et louise giraude leur pere et mere","Pierre Aulanier et Louise Giraud sont les plus anciens de cette branche.",[q[8](192,1028)])],
 ["L’an {date|mil sept cens deux et le second jour du mois de mars} avant midy (…), establis en leurs personnes {maris|Jacques Nurit mary de Felix Aulanier et Louis Bonnefoy mary de Louise Aulanier}, habitans de la paroisse de Mesilhac (…), ont remis, cedé et transporté a Estienne Chaudouard (…) les droitz de legitime appartenant ausd. Aulagniers leurs femmes sur les {parents|biens de feus Pierre Aulagnier et Louise Giraude, leur pere et mere} (…)."],
 _SG+'f° 42 v° (vue 250)',_KG,
 mots=[['Cession de droits',"Vendre à un autre la part qu’on attend d’un héritage."]],apports=[['Lu',"Les parents de Félix Aulanier et sa sœur Louise."],['Prix',"63 livres pour les deux sœurs."]])

# 1705
l=[_L(70,782,1050,768),_L(70,818,1055,800),_L(65,850,1050,832),_L(60,880,1000,862),_L(60,912,960,893),_L(140,1000,640,996),_L(140,1026,640,1022)]
d('volle-bapteme-1705',_AN+'Bapteme-AnneHelix-Volle-1705-Mezilhac-vue22-23.jpg',"Anne Hélix, la première fille de Gabriel",'23 août 1705','Mézilhac (Ardèche)','annehelix gabv1678 nury',[40,750,1100,1045],
 "Une fille qu’aucun papier de famille ne citait. L’acte se termine en haut de la page suivante, raccordée ici.",
 [('date','lieu','La date',"mil sept cens cinq et le vintetroisiesme aoust","",[l[0](280,940)]),
  ('fille','epoux','L’enfant',"ame helis Vole","Anne Hélix, née le 21 août.",[l[1](185,480)]),
  ('parents','parent','Ses parents',"legitime a quabriel et antoinete Nury","",[l[1](830,1050),l[2](70,335)]),
  ('lieu','lieu','La maison',"habitans au Pré la Motte","",[l[2](345,760)]),
  ('parrains','temoin','Parrain et marraine',"Pierre Nury, Anne Vole","Un Nury et une Vole, un de chaque côté.",[l[4](65,950)])],
 ["L'an {date|mil sept cens cinq et le vintetroisiesme aoust} a esté baptisée {fille|Ame Helis Vole}, fille naelle et {parents|legitime a quabriel et antoinete Nury}, {lieu|habitans au Pré la Motte} de cette parroisse de Mesilhac, née le vinteuniesme dud. mois et an. {parrains|Son parrain a esté Pierre Nury, sa marraine Anne Vole}, presents Jaques Nury et Jean […], illiteres."],
 _R1+'22-23',_L1+'22',mots=[_FA,_PR],apports=[['Lu',"Le prénom, la naissance et les parents."]])

# 1707
l=[_L(130,745,1110,718),_L(130,777,1100,750),_L(125,806,1110,780),_L(125,835,1110,808),_L(120,862,1110,840),_L(120,892,1110,868)]
d('volle-bapteme-1707',_AN+'Bapteme-Louise-Volle-1707-Mezilhac-vue39.jpg',"Louise, née au Pré la Motte",'6 novembre 1707','Mézilhac (Ardèche)','louise1707 gabv1678 nury',[100,695,1150,945],
 "Le curé Teyssier écrit, se trompe d’un mot, le barre, puis continue.",
 [('date','lieu','La date',"mil sept cens sept et le sixiesme nouvembre","",[l[0](240,1000)]),
  ('fille','epoux','L’enfant',"Louise Vole","Née le 2 novembre.",[l[1](135,260),l[1](525,600)]),
  ('parents','parent','Ses parents',"legitime a quabriel et antoinete Nuris","",[l[1](760,1095),l[2](130,370)]),
  ('lieu','lieu','La maison',"habitans au Pré la Mote","",[l[2](380,800)]),
  ('parrains','temoin','Parrain et marraine',"Jaques Chassons, Louise Vole","La marraine donne son prénom à l’enfant.",[l[4](125,800)])],
 ["L'an {date|mil sept cens sept et le sixiesme nouvembre} a esté baptisée {fille|Louise […] Vole}, fille naelle et {parents|legitime a quabriel et antoinete Nuris}, {lieu|habitans au Pré la Mote} de cette parroisse de Mesilhac, née le second dud. mois et an. {parrains|Son parrain a esté Jaques Chassons, sa marraine Louise Vole}, presents Andre Chassons et Antoine Teyssier."],
 _R1+'39',_L1+'39',mots=[_FA],apports=[['Lu',"Le prénom, la naissance et les parents."],['Pas établi',"Qu’elle soit la Louise mariée à Pierre Rieu en 1735 : ce mariage n’a pas été relu."]])

# 1711
l=[_L(180,812,1075,773,16),_L(170,858,1040,818,16),_L(170,905,1075,860,16),_L(170,945,1055,912,16),_L(170,995,1070,952,16),_L(180,1040,1090,1000,16)]
d('volle-bapteme-1711',_AN+'Bapteme-Jacques-Volle-aine-1711-Mezilhac-vue61.jpg',"Jacques, l’aîné des deux",'1er novembre 1711','Mézilhac (Ardèche)','jacques1711 gabv1678 nury',[140,755,1110,1060],
 "Voici le premier Jacques de Gabriel et Antoinette. Un second naîtra en 1725. C’est ce baptême qui permet de les séparer.",
 [('date','lieu','La date',"Le premier nouvembre (…) mil sept cens onse","La date est écrite au début, l’année à la fin.",[l[0](180,520),l[5](190,520)]),
  ('fils','epoux','Jacques',"Jacques Volle fils legitime","Né et baptisé le même jour.",[l[1](170,900)]),
  ('parents','parent','Ses parents',"a Gabriel et a antoinette Nury","",[l[2](175,820)]),
  ('lieu','lieu','La maison',"habt au Prat la Motte","Le Pré la Motte, écrit « Prat », comme en occitan.",[l[2](830,1070),l[3](170,340)]),
  ('parrains','temoin','Parrain et marraine',"Jacques Nury, Felix Aulanier","Le parrain donne son prénom.",[l[3](360,1050),l[4](170,700)])],
 ["{date|Le premier nouvembre} est né et le même jour baptisé {fils|Jacques Volle fils legitime} {parents|a Gabriel et a Antoinette Nury}, {lieu|habitans au Prat la Motte}. {parrains|Son parain a esté Jacques Nury, sa maraine Felix Aulanier}, tous illiteres. {date|Mil sept cens onse}. Deydier, prieur."],
 _R1+'61',_L1+'61',apports=[['Lu',"La date, les parents et la maison."],['Très probable',"Que ce soit lui qui épouse Marie Dumas en 1735 : en 1735, l’autre Jacques a dix ans."]])

# 1725
l=[_L(173,588,1040,558),_L(160,611,1047,575),_L(156,634,1043,590),_L(156,657,1030,610),_L(151,679,669,653)]
d('volle-bapteme-1725',_AN+'Bapteme-Jacques-Volle-1725-Mezilhac-vue185.jpg',"Jacques, le second, au Prat la Mounte",'5 mars 1725','Mézilhac (Ardèche)','jacquesvo gabv1678 nury',[130,540,1070,710],
 "Treize ans après l’aîné, Gabriel et Antoinette ont un autre Jacques. C’est l’ancêtre de Camille, marié à Suzanne Chambonnet.",
 [('date','lieu','La date',"le cinquiesme jour du mois de mars","1725.",[l[0](540,940)]),
  ('fils','epoux','Jacques',"Jacques Vole né le jour d'hyer","Il est donc né le 4 mars.",[l[1](290,610)]),
  ('parents','parent','Ses parents',"legitime de Gabriel et Anthoinette Nury","",[l[1](625,1045),l[2](160,280)]),
  ('lieu','lieu','La maison',"du lieu de Prat la Mounte","",[l[2](395,610)]),
  ('parrains','temoin','Parrain et marraine',"Jacques Brieude, Louise Nogier","",[l[3](165,650)])],
 ["L'an mille sept cent vingtcinq et {date|le cinquiesme jour du mois de mars} par moy soubsigné a été baptisé {fils|Jacques Vole né le jour d'hyer}, fils naturel et {parents|legitime de Gabriel et Anthoinette Nury}, mariés {lieu|du lieu de Prat la Mounte}, parroisse de Mesilhac. {parrains|Son parrain a été Jacques Brieude, sa marraine Louise Nogier}, presents Pierre Roche et Pierre Nury (…)."],
 _R1+'185',_L1+'185',apports=[['Lu',"La date, les parents et la maison."],['Prouvé',"Que ce soit le mari de Suzanne : leur contrat de 1753, et le frère aîné déjà marié en 1735."]])

# 1680 : baptême de Françoise Charreyre
l=[_L(215,858,1370,845,18),_L(300,945,1390,920,18),_L(230,985,1390,955,18),_L(190,1038,1390,1002,18),_L(200,1070,1350,1045,18),_L(175,1110,1360,1085,18)]
d('charreyre-bapteme-1680',_AN+'Bapteme-Francoise-Charreyre-1680-Mezilhac-vue110.jpg',"Le baptême de Françoise Charreyre",'7 janvier 1680','Mézilhac (Ardèche)','fcharreyre mcharr mcros',[150,820,1420,1135],
 "Françoise est baptisée à Mézilhac. Ses parents habitent La Feuille, le hameau où vit la Françoise Charreyre qui épouse Jacques Chambonnet en 1704 : c’est très probablement elle.",
 [('date','lieu','La date',"Le septiesme jour du mois de Janvier annee 1680","1680, sous Louis XIV.",[l[0](215,1370)]),
  ('fille','epoux','L’enfant',"Francoise Charreyre","",[l[1](300,720)]),
  ('parents','parent','Ses parents',"fille naturelle et legitime a Mathieu et a Marguerite Cros","C’est l’acte qui remonte d’une génération.",[l[1](720,1390),l[2](230,560)]),
  ('lieu','lieu','La maison',"du lieu de la Feuille, parroisse de Mezilhac","La Feuille.",[l[2](560,1390)]),
  ('naissance','epoux','Sa naissance',"nee le 5 (…) jour dud mois et an","Deux jours avant le baptême.",[l[3](190,800)]),
  ('parrain','temoin','Le parrain',"Laurens Duchamp du lieu du Crouzet","",[l[3](1000,1390),l[4](200,1000)]),
  ('marraine','temoin','La marraine',"Francoise Chanac dud lieu du Crouzet","Son nom de famille se lit avec doute.",[l[5](175,1360)])],
 ["{date|Le septiesme jour du mois de Janvier annee 1680} a esté baptisée par moy Jean Reynaud, prestre et prieur de Mezilhac, {fille|Francoise Charreyre} {parents|fille naturelle et legitime a Mathieu et a Marguerite Cros}, {lieu|du lieu de la Feuille, parroisse de Mezilhac}, {naissance|nee le 5 (…) jour dud mois et an}. {parrain|Son parrain a esté Laurens Duchamp du lieu du Crouzet}, {marraine|sa marraine Francoise Chanac dud lieu du Crouzet}."],
 _R0+'110',_L0+'110',mots=[['Naturelle et légitime',"Née du couple marié."]],apports=[['Lu',"La date, les parents et le hameau."],['Probable',"Que ce soit la femme de Jacques Chambonnet : même prénom, même hameau, et elle aurait 24 ans en 1704."],['Manque',"Le mariage de Mathieu Charreyre et Marguerite Cros."]])

# 1704
l=[_L(75,61,800,39,11),_L(70,83,815,61,11),_L(66,107,860,87,11),_L(63,130,830,110,11),_L(65,218,780,204,11),_L(68,241,720,230,11)]
d('chambonnet-mariage-1704',_AN+'Mariage-Jacques-Chambonnet-Francoise-Charreyre-1704-Mezilhac-vue11.jpg',"Jacques Chambonnet épouse Françoise Charreyre",'10 juin 1704','Mézilhac (Ardèche)','jacqch fcharreyre pchamb',[30,20,890,300],
 "Les parents de Pierre se marient à Mézilhac. Ils habitent tous deux La Feuille. L’acte ne nomme pas leurs parents.",
 [('date','lieu','La date',"le dixiesme juin de l’an mil sept cens quatre","",[l[0](75,800)]),
  ('marie','epoux','Le marié',"Jaques Chambonnet de la Feuille","",[l[2](140,610)]),
  ('mariee','epoux','La mariée',"francoise charreyre dud. lieu","Du même hameau.",[l[3](200,640)]),
  ('temoins','temoin','Les témoins',"pierre malartre, pierre brunel, andré chassons et pierre cuer","Aucun témoin ne porte le nom des mariés.",[l[4](65,780),l[5](68,200)])],
 ["Le {date|dixiesme juin de l’an mil sept cens quatre}, après les fiançailles faites et bans de mariage publiés et contrôllés entre {marie|Jaques Chambonnet de la Feuille} de cette parroisse de Mesilhac d’une part, et {mariee|Francoise Charreyre dud. lieu} et parroisse d’autre, sans aucun empêchement (…) les ay mariés (…) en présence de {temoins|Pierre Malartre, Pierre Brunel, André Chassons et Pierre Cuer}, illitérés aussi bien que les parties. Teyssier, prieur."],
 _R1+'11',_L1+'11',apports=[['Lu',"La date, les mariés et leur hameau."],['Non dit',"Les parents des mariés."]])

# 1705
l=[_L(128,243,862,260,11),_L(125,266,868,284,11),_L(120,296,860,312,11),_L(118,321,866,336,11),_L(116,343,866,357,11),_L(113,366,830,379,11)]
d('chambonnet-bapteme-1705',_AN+'Bapteme-Pierre-Chambonnet-1705-Mezilhac-vue18.jpg',"Pierre, le père de Suzanne, vient de naître",'22 mars 1705','Mézilhac (Ardèche)','pchamb jacqch fcharreyre',[60,215,900,400],
 "Neuf mois après le mariage, Jacques et Françoise font baptiser Pierre. Son parrain est Pierre Charreyre, sa marraine Claire Ribeyre. L’acte ne dit pas leur lien avec l’enfant.",
 [('date','lieu','La date',"le vinte deuxiesme mars","1705.",[l[0](480,860)]),
  ('fils','epoux','L’enfant',"pierre chambonnet (…) né le le vintiesme","Il est né le 20 mars.",[l[1](215,510),l[3](230,560)]),
  ('parents','parent','Ses parents',"legitime a Jaques et francoise charriere","Charriere et Charreyre sont le même nom.",[l[1](690,868),l[2](120,490)]),
  ('lieu','lieu','La maison',"habitans a la feuille","La Feuille.",[l[2](500,760)]),
  ('parrains','temoin','Parrain et marraine',"pierre charriere, claire ribeyre","L’acte ne dit pas leur lien avec l’enfant.",[l[4](135,790)])],
 ["L’an mil sept cens cinq et {date|le vinte deuxiesme mars} a esté baptisé {fils|Pierre Chambonnet} fils naturel et {parents|legitime a Jaques et Francoise Charriere}, {lieu|habitans a la Feuille} de cette parroisse, {fils|né le vintiesme} dudit mois. {parrains|Son parrain a esté Pierre Charriere, sa marraine Claire Ribeyre}, presens Mathieu et Claude Charreyre, tous illitérés. Teyssier, prieur."],
 _R1+'18',_L1+'18',apports=[['Lu',"La naissance, les parents et la maison."],['Pas établi',"Le lien du parrain et de la marraine avec l’enfant."]])

# 1727
l=[_L(250,382,1060,398),_L(130,412,1080,430),_L(250,455,1080,462),_L(250,492,1060,505),_L(180,668,1000,648),_L(170,708,1000,700),_L(180,750,1000,750),_L(180,795,960,800),_L(180,838,960,845)]
d('chambonnet-mariage-1727',_AN+'Mariage-Pierre-Chambonnet-x-Jeanne-Ville-1727-Mezilhac-vue199-200.jpg',"Les parents de Suzanne se marient",'8 juin 1727','Mézilhac (Ardèche)','pchamb jville jacqch fcharreyre evi chambonnet',[0,360,1155,890],
 "L’acte commence en bas d’une page et continue en haut de la suivante. Il donne les quatre parents des mariés.",
 [('date','lieu','La date',"mil sept cens vingt sept et le huitieme juin","",[l[0](330,860)]),
  ('marie','epoux','Le marié',"pierre chambonnet fils legitime a feu jaques et francoise charreyre","Son père Jacques est déjà mort.",[l[3](650,1050),l[4](190,860)]),
  ('mariee','epoux','La mariée',"jeanne ville fille legitime a Estienne et a feue […] marion","Sa mère, une Marion, est morte. Son prénom ne se lit pas.",[l[5](250,990),l[6](185,290)]),
  ('temoins','temoin','Les témoins',"mathieu chambonnet, Estienne ville, pierre chaze, louis charreyre","Les deux familles sont là.",[l[6](640,990),l[7](185,900)])],
 ["L'an {date|mil sept cens vingt sept et le huitieme juin} apres les trois publications (…) a été beni par moy soussigné le mariage contracté entre {marie|Pierre Chambonnet fils legitime a feu Jaques et Francoise Charreyre}, du lieu de la Feuille, et entre {mariee|Jeanne Ville fille legitime a Estienne et a feue […] Marion}, tous de la parroisse de Mesillac ; presents {temoins|Mathieu Chambonnet, Estienne Ville, Pierre Chaze et Louis Charreyre}. Crozier, prestre commis."],
 _R1+'199-200',_L1+'199',mots=[['Commis',"Un prêtre qui remplace le curé."]],apports=[['Lu',"Les époux et leurs quatre parents."],['Très probable',"Que ce soient les parents de la Suzanne de Jacques Volle."]])

# 1728
l=[_L(130,262,1060,192,13),_L(110,298,1110,225,13),_L(110,322,1110,255,13),_L(110,350,1100,285,13),_L(120,383,1100,315,13)]
d('chambonnet-bapteme-1728',_AN+'Bapteme-Francoise-Chambonnet-1728-Mezilhac-vue210.jpg',"Françoise, la sœur aînée de Suzanne",'25 décembre 1728','Mézilhac (Ardèche)','francoisech pchamb jville',[80,180,1150,420],
 "Née la veille de Noël à La Feuille. Trente ans plus tard, une Françoise Chambonnet est marraine chez les Volle.",
 [('date','lieu','La date',"le vingt cinquieme jour du mois de decembre","1728.",[l[0](560,1050),l[1](115,230)]),
  ('fille','epoux','L’enfant',"francoise chambonnet née le jour d'hyer","Elle est donc née le 24.",[l[1](560,1105)]),
  ('parents','parent','Ses parents',"fille de pierre et jeanne ville","",[l[2](115,420)]),
  ('lieu','lieu','Le mas',"du lieu de la feuille","La Feuille, où naîtra le fils aîné de Suzanne.",[l[2](560,860)]),
  ('parrains','temoin','Parrain et marraine',"estienne ville, francoise charreyre","Le grand-père maternel et, très probablement, la grand-mère paternelle.",[l[3](115,900)])],
 ["L'an mil sept cens vingt huit et {date|le vingt cinquieme jour du mois de decembre} par moy soubsigné a été baptisée {fille|Francoise Chambonnet née le jour d'hyer}, {parents|fille de Pierre et Jeanne Ville} mariés {lieu|du lieu de la Feuille} (…). {parrains|Son parrain a été Estienne Ville, la marraine Francoise Charreyre}, presents Mathieu Chambonnet et Jean Arnaud (…)."],
 _R1+'210',_L1+'210',apports=[['Lu',"La date, le lieu et les parents."]])

# 1732
l=[_L(130,1162,1100,1097,13),_L(120,1192,1140,1122,13),_L(120,1214,1145,1148,13),_L(120,1240,1135,1178,13),_L(125,1265,1135,1205,13)]
d('chambonnet-bapteme-1732',_AN+'Bapteme-Suzanne-Chambonnet-1732-Mezilhac-vue230.jpg',"Le baptême de Suzanne Chambonnet",'19 février 1732','Mézilhac (Ardèche)','chambonnet pchamb jville',[90,1070,1155,1300],
 "Suzanne, la femme de Jacques Volle, naît à La Feuille en 1732. Son contrat de mariage, en 1753, nomme les mêmes parents.",
 [('date','lieu','La date',"le dixneuvieme jour du mois de feuvrier","1732.",[l[0](600,1100)]),
  ('fille','epoux','Suzanne',"susanne chambonnet née le jour d'hyer","Née le 18 février.",[l[1](400,930)]),
  ('parents','parent','Ses parents',"legitime de pierre et jeanne ville","",[l[2](125,500)]),
  ('lieu','lieu','Le mas',"du lieu de la feuille","Son premier enfant connu naîtra au même endroit.",[l[2](640,890)]),
  ('parrains','temoin','Parrain et marraine',"mathieu chambonnet, susanne roche","La marraine donne son prénom.",[l[3](125,1000)])],
 ["L'an mil sept cens trentedeux et {date|le dixneuvieme jour du mois de feuvrier} par moy a été baptisée {fille|Susanne Chambonnet née le jour d'hyer}, fille naturelle et {parents|legitime de Pierre et Jeanne Ville}, mariés {lieu|du lieu de la Feuille}, parroisse de Mesilhac. {parrains|Son parrain a été Mathieu Chambonnet, la marraine Susanne Roche}, presents Anthoine Degouis et Pierre Roche (…)."],
 _R1+'230',_L1+'230',apports=[['Lu',"La date, le lieu et les parents."],['Recoupé',"C’est la femme de Jacques Volle : son contrat de 1753 nomme les mêmes parents, au même hameau."]])

# 1735
l=[_L(110,352,1110,295,10),_L(120,380,1120,318,10),_L(60,405,1130,332,10),_L(60,428,1030,362,10),_L(60,450,1000,395,10),_L(60,478,700,450,10)]
d('volle-mariage-1735',_AN+'Mariage-Jacques-Volle-aine-x-Marie-Dumas-1735-Mezilhac-vue255.jpg',"Jacques l’aîné épouse Marie Dumas",'9 août 1735','Mézilhac (Ardèche)','jacques1711 mdumas',[0,260,1155,500],
 "La page est très abîmée. On lit les époux, la date et les témoins, pas les parents.",
 [('date','lieu','La date',"mil sept cens trentecinq et le neufviesme jour du mois d'aoust","",[l[0](130,900)]),
  ('marie','epoux','Le marié',"Jacques Vole de […] la Motte","",[l[1](520,900)]),
  ('mariee','epoux','La mariée',"marie dumas","",[l[2](215,420)]),
  ('temoins','temoin','Les témoins',"anthoine chautinon, pierre rieu, Jacques nury, claude Duchan","Un Rieu et un Nury, des familles liées aux Volle.",[l[4](140,990)])],
 ["L'an mille sept cens {date|trentecinq et le neufviesme jour du mois d'aoust} (…) ay receu le mutuel consentement de {marie|Jacques Vole de […] la Motte} (…) et de {mariee|Marie Dumas} (…), les bans duement publiés (…) presents {temoins|Anthoine Chautinon, Pierre Rieu, Jacques Nury et Claude Duchan} (…)."],
 _R1+'255',_L1+'255',apports=[['Lu',"La date, les époux et les témoins."],['Lecture incertaine',"Plusieurs passages sont illisibles."],['Très probable',"Que le marié soit le Jacques né en 1711."]])

# 1747
l=[_L(42,253,650,218,9),_L(42,272,628,234,9),_L(36,294,628,253,9),_L(36,311,650,268,9),_L(39,330,650,281,9),_L(39,344,583,294,9)]
d('volle-deces-1747',_AN+'Deces-Gabriel-Volle-1747-Mezilhac-vue81.jpg',"La mort de Gabriel",'26 janvier 1747','Mézilhac (Ardèche)','gabv1678 nury',[25,205,660,375],
 "Gabriel meurt au Pré la Motte, où il était né. Il est enterré le lendemain à l’église de Mézilhac.",
 [('date','lieu','La date',"le vingtsixieme jour du mois de janvier","1747.",[l[0](390,645),l[1](45,120)]),
  ('gabriel','epoux','Gabriel',"est decedé Gabriel Vole","",[l[1](125,330)]),
  ('lieu','lieu','La maison',"de la grange du Prat la Mounte","",[l[1](335,620)]),
  ('age','parent','Son âge',"agé d'environ septante cinq ans","Le curé compte large : d’après son baptême, il a 68 ans.",[l[2](260,610)]),
  ('temoins','temoin','À l’enterrement',"francois chambonnet et gilles chiraussel","Un Chiraussel, le nom de sa mère.",[l[4](410,645),l[5](42,200)])],
 ["L'an mille sept cens quarante sept et {date|le vingtsixieme jour du mois de janvier} {gabriel|est decedé Gabriel Vole} {lieu|de la grange du Prat la Mounte}, parroisse de Mezilhac, {age|agé d'environ septante cinq ans}, et a été enterré (…) le vingt sept, ayant reçeu tous les sacrements ; presents a l'enterrement {temoins|Francois Chambonnet et Gilles Chiraussel} (…)."],
 _AD+'BMS 1737-1763, vue 81',_B1+'81',mots=[['Septante',"Soixante-dix."]],apports=[['Lu',"La date, la maison et l’âge approché."]])

# 1772
l=[_L(255,222,1085,188,13),_L(255,262,1095,222,13),_L(250,297,1115,250,13),_L(250,328,1110,285,13),_L(245,362,1110,318,13),_L(250,548,1110,495,13),_L(250,580,900,545,13)]
d('volle-mariage-1772',_AN+'Mariage-Andre-Volle-x-Marie-Anne-Chambonnet-1772-Mezilhac-vue152.jpg',"André, le cousin, épouse une autre Chambonnet",'3 mars 1772','Mézilhac (Ardèche)','jacques1711 mdumas',[100,170,1145,640],
 "D’anciennes recherches faisaient passer la lignée par ce mariage. L’acte est juste, mais c’est une branche cousine : André est le fils de l’aîné.",
 [('date','lieu','La date',"mil sept cens soixante douze et le troisieme mars","",[l[0](330,800)]),
  ('andre','epoux','Le marié',"andré volle fils legitime de jacques et de marie du mas du Pré la Mote","Jacques l’aîné et Marie Dumas.",[l[2](250,1100)]),
  ('mariee','epoux','La mariée',"marie anne chambonnet fille de francois et marie anne Saussac","Une Chambonnet de La Feuille, comme Suzanne, mais d’un autre père.",[l[3](640,1105),l[4](250,1000)]),
  ('temoins','temoin','Les témoins',"gabriel volle, francois chambonnet, jacques volle, andré dumas","",[l[5](440,1100),l[6](255,500)])],
 ["L'an {date|mil sept cens soixante douze et le troisieme mars} apres avoir publié pendant deux dimanches (…) les bans de mariage entre {andre|André Volle fils legitime de Jacques et de Marie, du mas du Pré la Mote} d'une part, et {mariee|Marie Anne Chambonnet fille aussi legitime de Francois et Marie Anne Saussac, du lieu de la Feuille} (…) en presence de {temoins|Gabriel Volle, Francois Chambonnet, Jacques Volle, André Dumas} (…). Michel, prieur."],
 _AD+'BMS 1764-1779, vue 152',_B2+'152',apports=[['Lu',"Les époux et leurs parents."],['Écarté',"Que Pierre Volle, mort en 1831, soit un fils d’André : son acte de décès nomme Jacques et Suzanne."]])

# 1760
l=[_L(90,147,835,152,13),_L(80,174,820,188,13),_L(80,210,835,224,13),_L(80,240,835,260,13),_L(80,267,835,285,13),_L(80,293,835,311,13),_L(80,321,830,341,13)]
d('volle-bapteme-1760',_AN+'Naissance-Jean-Jacques-Volle-1760-Mezilhac-vue190.jpg',"Jean Jacques, né à la grange de Combechave",'11 février 1760','Mézilhac (Ardèche)','jeanjacqvo jacquesvo chambonnet',[0,120,842,355],
 "Un fils de Jacques et de Suzanne qu’on ne connaissait pas. Le parrain est un Gabriel Volle, comme le père de Jacques.",
 [('date','lieu','La date',"le onziesme du mois de fevrier mil sept cens soixante","",[l[0](90,830)]),
  ('enfant','epoux','L’enfant',"jean jacques vole né le meme jour","",[l[2](80,520)]),
  ('parents','parent','Ses parents',"fils legitime de jacques vole et de Suzanne chambonnet","",[l[2](530,835),l[3](80,460)]),
  ('lieu','lieu','La maison',"a la grange de Combechave","La famille y loue la terre.",[l[3](480,835),l[4](80,330)]),
  ('parrains','temoin','Parrain et marraine',"gabriel vole, Isabeau chambonnet","Un Volle et une Chambonnet.",[l[4](520,835),l[5](80,520)])],
 ["Le {date|onziesme du mois de fevrier mil sept cens soixante} (…) a été baptisé {enfant|Jean Jacques Vole né le même jour}, {parents|fils legitime de Jacques Vole et de Suzanne Chambonnet}, demeurants pour rentiers {lieu|a la grange de Combechave}. {parrains|Son parrain a été Gabriel Vole et sa marraine Isabeau Chambonnet} (…). Courtial, prieur."],
 _AD+'BMS 1737-1763, vue 190',_B1+'190',mots=[['Rentiers',"Ceux qui tiennent une terre en payant une rente."]],apports=[['Lu',"La date, les parents, la maison, le parrain."]])

# 1762
l=[_L(80,166,835,193,13),_L(80,192,830,218,13),_L(80,218,800,242,13),_L(80,244,790,264,13),_L(75,270,825,292,13),_L(75,298,830,318,13),_L(80,322,815,343,13)]
d('volle-bapteme-1762',_AN+'Naissance-Jeanne-Marie-Volle-1762-Mezilhac-vue224.jpg',"Jeanne Marie Volle",'11 février 1762','Mézilhac (Ardèche)','jeannemarievo jacquesvo chambonnet',[0,135,842,440],
 "Encore une fille qu’on ne connaissait pas. Cette fois le parrain est un André Volle.",
 [('date','lieu','La date',"le onziesme jour du mois de fevrier mil sept cens soixante deux","Elle est née la veille, le 10.",[l[0](80,835),l[1](80,150)]),
  ('enfant','epoux','L’enfant',"jeanne marie volle","",[l[2](440,720)]),
  ('parents','parent','Ses parents',"fille legitime de jacques volle et de Suzanne chambonnet","",[l[3](320,790),l[4](75,370)]),
  ('lieu','lieu','La maison',"demeurants a combechave","",[l[4](390,825)]),
  ('parrains','temoin','Parrain et marraine',"andré volle, marianne ville","",[l[5](440,830),l[6](80,300)])],
 ["Le {date|onziesme jour du mois de fevrier mil sept cens soixante deux} (…) a été baptisée {enfant|Jeanne Marie Volle} née le jour precedent, {parents|fille legitime de Jacques Volle et de Suzanne Chambonnet}, {lieu|demeurants a Combechave} (…) {parrains|son parrain a été André Volle et sa marraine Marianne Ville} (…). Courtial, prieur."],
 _AD+'BMS 1737-1763, vue 224',_B1+'224',apports=[['Lu',"La date, les parents, la maison, le parrain."]])

# 1764
l=[_L(85,719,830,714,13),_L(80,745,830,742,13),_L(80,772,835,771,13),_L(80,800,835,800,13),_L(80,829,800,826,13),_L(95,860,825,855,13)]
d('volle-bapteme-1764',_AN+'Naissance-Jean-Pierre-Volle-1764-Mezilhac-vue8.jpg',"Un fils nommé Jean Pierre",'16 avril 1764','Mézilhac (Ardèche)','jeanpierrevo64 jacquesvo chambonnet',[0,690,842,940],
 "Est-ce Pierre, le mari de Jeanne Michel ? Le prénom colle, l’âge à sa mort ne colle pas. La question reste ouverte.",
 [('date','lieu','La date',"le seiziesme d’avril mil sept cens soixante quatre","",[l[0](130,830)]),
  ('enfant','epoux','L’enfant',"jean pierre volle né le meme jour","",[l[2](200,640)]),
  ('parents','parent','Ses parents',"de jacques et Suzanne chambonnet mariés","",[l[3](80,560)]),
  ('lieu','lieu','La maison',"a la grange de combechave","",[l[3](660,835),l[4](80,300)]),
  ('parrains','temoin','Parrain et marraine',"jean jacques chasson, louise volle","",[l[5](95,720)])],
 ["Le {date|seiziesme d’avril mil sept cens soixante quatre} (…) a été baptisé {enfant|Jean Pierre Volle né le même jour}, fils légitime {parents|de Jacques et Suzanne Chambonnet mariés}, demeurants {lieu|à la grange de Combechave} (…) {parrains|son parrain a été Jean Jacques Chasson et sa marraine Louise Volle} (…). Courtial, prieur."],
 _AD+'BMS 1764-1779, vue 8',_B2+'8',apports=[['Lu',"La date, les parents et la maison."],['Incertain',"Que ce soit Pierre : à sa mort en 1831 on lui donne 53 ans, il en aurait eu 67."]])

# 1773
l=[_L(135,547,700,545,11),_L(130,573,710,571,11),_L(130,600,720,596,11),_L(130,626,720,621,11),_L(130,651,715,648,11)]
d('volle-deces-francoise-1773',_AN+'Deces-Francoise-Volle-1773-Mezilhac-vue173.jpg',"La mort de Françoise, dix-huit ans",'4 juin 1773','Mézilhac (Ardèche)','francoisevo55 jacquesvo chambonnet',[40,525,745,690],
 "Une fille aînée inconnue jusqu’ici, née vers 1755. Cinq ans plus tard, une autre fille reçoit le même prénom.",
 [('date','lieu','La date',"le quatrieme juin","",[l[0](470,700)]),
  ('fille','epoux','Françoise',"francoise volle fille de jacques et de Suzanne chambonnet","",[l[1](130,710)]),
  ('lieu','lieu','La maison',"a combechave","",[l[2](130,330)]),
  ('age','parent','Son âge',"agée d’environ dix huit ans","",[l[2](420,720)]),
  ('temoins','temoin','À l’enterrement',"gabriel volle et de françois chambonnet","",[l[4](360,715)])],
 ["L’an mil sept cens soixante treize et {date|le quatrieme juin} est decedée {fille|Francoise Volle fille de Jacques et de Suzanne Chambonnet}, habitants {lieu|a Combechave}, {age|agée d’environ dix huit ans} (…) en presence de {temoins|Gabriel Volle et de François Chambonnet} (…). Michel, prieur."],
 _AD+'BMS 1764-1779, vue 173',_B2+'173',apports=[['Lu',"La date, les parents, l’âge approché."]])

l=[_L(150,345,720,338,11),_L(150,368,710,361,11),_L(150,391,720,384,11),_L(150,415,705,408,11),_L(150,438,690,431,11)]
d('volle-deces-1773',_AN+'Deces-Jacques-Volle-aine-1773-Mezilhac-vue174.jpg',"La mort du frère aîné",'28 juillet 1773','Mézilhac (Ardèche)','jacques1711',[40,320,745,455],
 "Jacques l’aîné meurt au Prat la Motte en 1773. Suzanne a encore une fille en 1778 : son mari n’est donc pas lui.",
 [('date','lieu','La date',"le vingt huit juillet","1773.",[l[0](430,630)]),
  ('jacques','epoux','Jacques',"est decedé jacques volle","",[l[0](630,720),l[1](150,240)]),
  ('lieu','lieu','La maison',"du mas du pré la mote","Là où il est né.",[l[1](240,470)]),
  ('age','parent','Son âge',"agé d’environ soixante trois ans","Né en 1711, il en a 61.",[l[1](500,710),l[2](150,330)])],
 ["L’an mil sept cens soixante treize et {date|le vingt huit juillet} {jacques|est decedé Jacques Volle} {lieu|du mas du Pré la Mote}, parroisse de Mezilhac, {age|agé d’environ soixante trois ans} (…) en presence de Jean Pierre Faure et Pierre Faure illiterés. Michel, prieur."],
 _AD+'BMS 1764-1779, vue 174',_B2+'174',apports=[['Lu',"La date, la maison et l’âge approché."],['Très probable',"Que ce soit le Jacques né en 1711."],['Écarté',"Que le mari de Suzanne soit l’aîné."]])

# 1793 : Marie, fille de Jacques et Suzanne
_V9='https://archives.ardeche.fr/ark:/39673/vta80abee52430a01b4/daogrp/0/'
l=[_L(132,246,772,290,15),_L(128,282,800,328,15),_L(128,318,795,362,15),_L(128,490,778,548,15),_L(128,524,768,582,15),_L(128,558,780,612,15),_L(130,594,790,660,15),_L(130,630,788,697,15),_L(132,668,758,733,15),_L(132,706,792,773,15),_L(132,746,778,810,15),_L(128,790,776,856,15)]
d('volle-deces-marie-1793',_AN+'Deces-Marie-Volle-1793-Mezilhac-vue273.jpg',"La mort de Marie, dix-huit ans",'13 octobre 1793','Mézilhac (Ardèche)','marievo jacquesvo chambonnet',[90,215,815,830],
 "En 1793, ce n’est plus le curé qui écrit mais un élu de la commune. Deux voisins viennent déclarer la mort de Marie, née en 1775 avec son jumeau Jean.",
 [('date','lieu','La déclaration',"quatorze jour du mois d’octobre mil sept cens quatre vingt treize","Elle est morte la veille, le 13.",[l[0](330,772),l[1](128,500)]),
  ('temoins','temoin','Les voisins',"Claude Chasson, voiturier, et François Chambonnet, cultivateur","François porte le nom de la mère de Marie.",[l[3](290,778),l[4](128,720)]),
  ('fille','epoux','Marie',"marie volle agée de dix huit ans","",[l[6](410,790),l[7](128,195)]),
  ('parents','parent','Ses parents',"fille de jacque volle et de suzanne chambonne","",[l[7](195,788)]),
  ('lieu','lieu','La maison',"au mas de la chave","À sept heures du soir.",[l[10](470,778),l[11](128,232)])],
 ["Aujourd’hui {date|quatorze jour du mois d’octobre mil sept cens quatre vingt treize}, l’an second de la République (…) sont comparus {temoins|Claude Chasson, voiturier, âgé de trente ans, et François Chambonnet, cultivateur, âgé de quarante cinq ans}, voisins de {fille|Marie Volle âgée de dix huit ans}, {parents|fille de Jacques Volle et de Suzanne Chambonnet}, lesquels m’ont déclaré que ladite Marie Volle est morte hier à sept heures du soir en son domicile {lieu|au mas de la Chave}."],
 _AD+'état civil 1793-1803, vue 273',_V9+'273',apports=[['Lu',"La date, l’âge, les parents et la maison."]])

# 1793 : la veuve de Jacques l’aîné
l=[_L(118,126,795,130,15),_L(118,158,785,160,15),_L(130,420,795,418,15),_L(130,456,795,455,15),_L(135,530,782,541,15),_L(135,565,790,580,15),_L(145,631,788,668,15),_L(148,668,780,710,15),_L(155,708,790,746,15)]
d('volle-deces-marie-dumas-1793',_AN+'Deces-Marie-Dumas-veuve-Volle-1793-Mezilhac-vue276.jpg',"La mort de Marie Dumas, veuve de Jacques",'1er décembre 1793','Mézilhac (Ardèche)','mdumas jacques1711',[90,90,815,750],
 "La femme de Jacques l’aîné meurt vingt ans après son mari, dans la même maison, au Pré la Motte.",
 [('date','lieu','La déclaration',"second jour du mois de dexambre mil sept cens quatre vingt trege","Elle est morte la veille.",[l[0](290,795),l[1](118,450)]),
  ('femme','epoux','Marie',"marie dumas agee de septante huit ans","",[l[4](290,782),l[5](135,285)]),
  ('mari','parent','Son mari',"espouse de feu jacque volle","« Feu » : il est déjà mort, en 1773.",[l[5](285,690)]),
  ('lieu','lieu','La maison',"au mas du pre lamotte","",[l[7](530,780),l[8](155,260)])],
 ["Aujourd’hui {date|second jour du mois de décembre mil sept cens quatre vingt treize} (…) sont comparus Jacques Michel, cultivateur, et Jacques Verne, chabotier, voisins de {femme|Marie Dumas âgée de septante huit ans}, {mari|épouse de feu Jacques Volle}, lesquels m’ont déclaré que ladite Marie Dumas est morte hier à une heure du soir en son domicile {lieu|au mas du Pré la Motte}."],
 _AD+'état civil 1793-1803, vue 276',_V9+'276',apports=[['Lu',"La date, l’âge, le veuvage et la maison."]])

# 1789 : Vincent, le grand-père de Jeanne Michel
_V8='https://archives.ardeche.fr/ark:/39673/39037d24b5267929bcc7099473e8aef3/daogrp/0/'
l=[_L(92,1026,822,1014,14),_L(94,1054,798,1045,14),_L(92,1090,816,1069,14),_L(92,1125,802,1103,14),_L(92,1160,782,1133,14)]
d('volle-deces-vincent-1789',_AN+'Deces-Vincent-Volle-1789-Mezilhac-vue157.jpg',"La mort de Vincent Volle",'13 décembre 1789','Mézilhac (Ardèche)','vincentv jeannevo',[30,980,850,1185],
 "Au bas d’une page du curé, le parrain de Jeanne Michel en 1767 : son grand-père, mort à environ 80 ans.",
 [('date','lieu','La date',"le trezieme decembre","1789.",[l[0](495,822)]),
  ('vincent','epoux','Vincent',"vincent volle","",[l[1](590,798)]),
  ('lieu','lieu','La maison',"au mas du sarraillé","",[l[1](185,440)]),
  ('age','parent','Son âge',"agé d’environ quatre vingts ans","Il serait né vers 1709.",[l[2](92,465)]),
  ('temoins','temoin','À l’enterrement',"jacques michel et jacques berton","Jacques Michel est très probablement son gendre, le père de Jeanne.",[l[4](92,450)])],
 ["L’an mil sept cens quatre vingts neuf et {date|le treizième décembre} est decedé {lieu|au mas du Sarraillé}, parroisse de Mezillac, {vincent|Vincent Volle}, {age|agé d’environ quatre vingts ans} (…) en presence de {temoins|Jacques Michel et Jacques Berton} illiterés. Michel, prieur."],
 _AD+'BMS 1780-1792, vue 157',_V8+'157',apports=[['Lu',"La date, la maison et l’âge approché."]])

# 1784
l=[_L(160,292,690,298,11),_L(165,316,800,323,11),_L(165,339,810,346,11),_L(165,362,790,370,11)]
d('volle-homonyme-1784',_AN+'Deces-Jacques-Volle-Sardiges-1784-autre-homme-Mezilhac-vue77.jpg',"Un troisième Jacques Volle, à Sardiges",'13 mars 1784','Mézilhac (Ardèche)','jacquesvo',[30,270,842,400],
 "Cet homme n’est pas le mari de Suzanne : on le voit à la page suivante, par sa fille. Il est montré pour ne pas les confondre.",
 [('date','lieu','La date',"le treize mars","1784.",[l[0](520,690)]),
  ('jacques','epoux','L’homme',"jacques volle agé d’environ cinquante cinq ans","",[l[1](165,510)]),
  ('lieu','lieu','Son lieu',"de Sardiges","Le mari de Suzanne vit à Combechave.",[l[2](165,290)])],
 ["L’an mil sept cens quatre vingt quatre et {date|le treize mars} est decedé {jacques|Jacques Volle agé d’environ cinquante cinq ans}, muni des sacrements, du lieu {lieu|de Sardiges} (…). Michel, prieur."],
 _AD+'BMS 1780-1792, vue 77',_K+'39037d24b5267929bcc7099473e8aef3/daogrp/0/77',apports=[['Lu',"La date, le lieu et l’âge."],['Écarté',"Que ce soit le mari de Suzanne Chambonnet."]])

l=[_L(190,421,690,412,12),_L(150,447,800,436,12),_L(150,473,800,460,12),_L(145,498,780,485,12),_L(145,523,800,511,12)]
d('volle-homonyme-1786',_AN+'Deces-Marie-Anne-Volle-fille-de-Anne-Maza-1786-Mezilhac-vue105.jpg',"Sa fille le distingue",'31 mai 1786','Mézilhac (Ardèche)','jacquesvo',[30,395,842,590],
 "La fille de ce Jacques de Sardiges a pour mère Anne Maza, et non Suzanne Chambonnet.",
 [('date','lieu','La date',"le trente unieme may","1786.",[l[0](580,690),l[1](150,290)]),
  ('fille','epoux','La fille',"marie anne volle","",[l[1](440,660)]),
  ('parents','parent','Ses parents',"fille de feu jacques et anne maza","C’est la preuve : une autre femme, donc un autre Jacques.",[l[1](670,800),l[2](150,380)]),
  ('lieu','lieu','Son lieu',"de Sardiges","",[l[3](145,290)])],
 ["L’an mil sept cens quatre vingt six et {date|le trente unieme may} est decedée {fille|Marie Anne Volle}, {parents|fille de feu Jacques et Anne Maza}, agée d’environ vingt ans, du lieu {lieu|de Sardiges} (…). Michel, prieur."],
 _AD+'BMS 1780-1792, vue 105',_K+'39037d24b5267929bcc7099473e8aef3/daogrp/0/105',apports=[['Lu',"La fille et ses parents."]])

# 1835
_V=lambda x0,y0,x1,y1:b(x0,y0,x1,y1,13)
d('volle-riou-1835',_AN+'Mariage-Magdeleine-Volle-x-Etienne-Riou-1835-Mezilhac-vue5.jpg',"Magdeleine épouse Étienne Riou",'27 février 1835','Mézilhac (Ardèche)','magdv pierrev michel',[0,0,1122,833],
 "Magdeleine est une fille de Pierre et de Jeanne Michel. Ses parents sont morts depuis quelques années.",
 [('date','lieu','La date',"mil huit cent trente cinq, le vingt sept du mois de février","À trois heures du soir.",[_V(215,180,550,180),_V(225,200,540,200)]),
  ('mari','epoux','Le marié',"Étienne Riou, trente un ans","Fils de feu Étienne Riou et de Suzanne Charreyre.",[_V(200,288,370,288),_V(195,306,300,306)]),
  ('mag','epoux','La mariée',"Magdelaine Volle, trente trois ans, ménagère, au mas de La Feuille","Elle vit toujours à La Feuille.",[_V(185,556,450,548),_V(195,580,500,578),_V(370,600,550,600)]),
  ('parents','parent','Ses parents',"fille légitime de feu Pierre Volle et de feue Jeanne Marie Michel","",[_V(230,622,450,622),_V(230,650,460,650)])],
 ["L'an {date|mil huit cent trente cinq, le vingt sept du mois de février} à trois heures du soir (…) sont comparus : {mari|Étienne Riou, de trente un ans}, (…) et {mag|Magdelaine Volle, de trente trois ans, ménagère, domiciliée au mas de La Feuille}, {parents|fille légitime de feu Pierre Volle et de feue Jeanne Marie Michel}."],
 _AD+'mariages 1835, NC 16795, acte n° 4',_K+'vta07129876e1c751db',apports=[['Lu',"Les époux et leurs parents."]])

# 1854
d('volle-deces-1854',_AN+'Deces-Jean-Antoine-Volle-1854-Mezilhac-n33.jpg',"La mort de Jean Antoine",'20 octobre 1854','Mézilhac (Ardèche)','jeanantv chastag pierrev michel',[548,150,1089,590],
 "La mairie l’appelle seulement Antoine. C’est Jean Antoine : sa femme et ses parents sont les mêmes.",
 [('qui','epoux','Le défunt',"Volle Antoine, âgé de cinquante sept ans, cultivateur à la Feuille","",[_V(740,377,900,377),_V(860,392,1020,392),_V(700,408,1010,406)]),
  ('femme','temoin','Sa femme',"époux de Henriette Chastanier","Mariés en 1828.",[_V(660,416,900,414)]),
  ('parents','parent','Ses parents',"fils de feu Volle Jean Pierre et de feue Marie Jeanne Michel","Le père est appelé Jean Pierre, comme en 1828.",[_V(700,433,900,431),_V(690,470,920,468)]),
  ('mort','lieu','La mort',"décédé le vingt du mois d'octobre (…) dans sa maison située à la Feuille","À quatre heures du matin.",[_V(700,512,1000,510),_V(660,532,1060,530),_V(650,548,760,548)])],
 ["(…) Lesquels nous ont déclaré que {qui|Volle Antoine, âgé de cinquante sept ans, cultivateur demeurant à la Feuille}, {femme|époux de Henriette Chastanier}, {parents|fils de feu Volle Jean Pierre et de feue Marie Jeanne Michel}, est {mort|décédé le vingt du mois d'octobre à quatre heures du matin dans sa maison située à la Feuille}."],
 _AD+'décès 1854, NC 17053, acte n° 33',_K+'vta283490902f13ae4a',apports=[['Lu',"L’âge, la femme, les parents et le lieu."]])

# ---------- 01/01/2027 : les Beydon de 1791, puis Henriette Chaussabel et sa mère
_BY=F+'volle/beydon/';_CH=F+'volle/chaussabel/';_KA='https://archives.ardeche.fr/ark:/39673/';_ADA='Archives départementales de l’Ardèche, Mézilhac, '
_bb=lambda *q:b(*q,22)
d('beydon-1791',_BY+'Mariage-Beydon-Jean-Pierre-Suzanne-1791.jpg',"Beydon épouse Beydon",'22 février 1791','Mézilhac (Ardèche)','jpbeydon0 subeydon jabeydon mbourret jebeydon mdamon',[60,820,1190,1700],
 "Le vicaire marie Jean Pierre Beydon et Suzanne Beydon. Les deux portent le même nom : il a fallu une permission de l’Église.",
 [('date','lieu','La date',"l’an mil sept cent quatre vingt onze et le vingt deuxième février","",[_bb(175,895,1105,815),_bb(175,940,500,915)]),
  ('dispense','parent','La dispense',"un empêchement de parenté au troisième degré","Troisième degré : les deux mariés avaient des arrière-grands-parents communs.",[_bb(375,1022,1120,955),_bb(175,1083,275,1074)]),
  ('mari','epoux','Le marié',"sieur Jean Pierre Beydon, fils de sieur Jean Antoine et de demoiselle Marie Bourret, du mas de St Berin","St Berin est très probablement Saint-Brint, la ferme où vivra leur fils.",[_bb(370,1066,750,1035),_bb(750,1035,1140,1004),_bb(180,1125,1140,1035),_bb(180,1170,640,1128)]),
  ('femme','epoux','La mariée',"demoiselle Suzanne Beydon, fille de sieur Jean Beydon et de feue demoiselle Marie Damon, de Mézilhac","Sa mère est déjà morte.",[_bb(870,1115,1170,1087),_bb(190,1215,1130,1130),_bb(185,1265,640,1222)]),
  ('temoins','temoin','Les témoins et les signatures',"Jean Ville, Jacques Antoine Arsac, Jean Antoine Fargier et Jean Beydon","Les Beydon signent leur nom.",[_bb(390,1497,1125,1432),_bb(190,1560,1150,1486),[200,1540,1115,1695]])],
 ["{date|L’an mil sept cent quatre vingt onze et le vingt deuxième février}, les bans de mariage publiés une fois à la messe du prône, ayant obtenu la dispense de deux autres et d’{dispense|un empêchement de parenté au troisième degré} entre {mari|sieur Jean Pierre Beydon, fils légitime de sieur Jean Antoine et demoiselle Marie Bourret, du mas de St Berin}, paroisse de Mézilhac, d’une part, et {femme|demoiselle Suzanne Beydon, aussi fille légitime de sieur Jean Beydon et feue demoiselle Marie Damon}, du lieu et paroisse de Mézilhac, d’autre part (…)",
  "(…) en présence de {temoins|Jean Ville, Jacques Antoine Arsac, Jean Antoine Fargier et Jean Beydon, signés avec les parties}."],
 _ADA+'registre paroissial 1780-1792, vue 222',_KA+'39037d24b5267929bcc7099473e8aef3/daogrp/0/222',
 mots=[['Dispense',"La permission de se marier malgré un empêchement, ici la parenté."],['Sieur, demoiselle',"Des titres de politesse, donnés aux familles qui ont un peu de bien."]],
 apports=[['Lu',"Les mariés, leurs quatre parents et la dispense."],['Déduit',"Les arrière-grands-parents communs, d’après le troisième degré."]])
d('chaussabel-1827',_CH+'Naissance-Henriette-Chaussabel-1827.jpg',"La naissance de la première Henriette",'3 avril 1827','Mézilhac (Ardèche)','henriettech pchauss ffratier',[1260,390,2390,1370],
 "Pierre Chaussabel vient déclarer sa fille à la mairie. Elle meurt à huit jours : ce n’est pas notre ancêtre, mais sa sœur aînée.",
 [('date','lieu','La déclaration',"mil huit cent vingt sept, le trois du mois d’avril","À onze heures du matin.",[[1305,410,2195,465],[1300,468,2280,508]]),
  ('pere','parent','Le père',"Pierre [Chaussabel], trente six ans, cultivateur au lieu de La Feuille","Cet âge le ferait naître vers 1791 ; les autres actes disent plutôt 1780.",[[1495,630,1920,678],[1300,680,2290,720],[1300,722,2370,765]]),
  ('ne','epoux','La naissance',"un enfant du sexe féminin, né au lieu de La Feuille, le deux du mois","La fin de la date se lit mal.",[[1300,768,2060,802],[1300,806,2140,848],[1300,852,2010,886]]),
  ('mere','parent','La mère',"Françoise Feratier, son épouse","",[[1300,890,2220,932]]),
  ('prenom','epoux','Le prénom',"Henriette Feratier","Le greffier ajoute le nom de la mère après le prénom.",[[1300,972,1935,1012]]),
  ('temoins','temoin','Les témoins',"[…] Vialle, trente ans, et Jean Louis Vialle, trente quatre ans, cultivateurs à La Feuille","Personne ne sait signer.",[[1300,1025,2200,1062],[1300,1150,1770,1182],[1300,1195,2350,1238],[1290,1290,2100,1362]])],
 ["L’an {date|mil huit cent vingt sept, le trois du mois d’avril}, est comparu {pere|Pierre Saussabel, âgé de trente six ans, cultivateur, demeurant au lieu de La Feuille}, lequel nous a présenté {ne|un enfant du sexe féminin, né au lieu de La Feuille, le deux du mois} (…), de lui déclarant et de {mere|Françoise Feratier, son épouse}, auquel il a déclaré vouloir donner les prénoms de {prenom|Henriette Feratier}.",
  "En présence de {temoins|[…] Vialle, âgé de trente ans, et de Jean Louis Vialle, âgé de trente quatre ans, cultivateurs à La Feuille. Le déclarant et les témoins ont dit ne savoir signer}."],
 _ADA+'naissances 1827, vue 8',_KA+'vta87a4c42834f21c6e/daogrp/0/8',apports=[['Lu',"Les parents, le lieu et les témoins."]])
d('chaussabel-1782',_CH+'Bapteme-Jean-Pierre-Chaussabel-1782-acte.jpg',"Le baptême de Jean Pierre Chaussabel",'8 avril 1782','Mézilhac (Ardèche)','pchauss pchauss0 fpeyronnet',[0,0,1211,450],
 "Très probablement le baptême de Pierre, au mas du Sarralier.",
 [('date','lieu','La naissance',"mil sept cents quatre vingts deux et le septieme avril","",[[125,8,1185,48]]),
  ('ne','epoux','L’enfant',"jean pierre Chaussabel fils legitime de pierre et de françoise peyronnet","Le décès de 1832 nomme les mêmes parents.",[[125,52,1185,94],[145,96,760,136]]),
  ('lieu','lieu','Le hameau',"habitants au mas du Sarralier","La lecture du nom du mas est incertaine.",[[750,96,975,136],[140,138,300,180]]),
  ('parrains','temoin','Parrain et marraine',"Charles Chaussabel et Marie Anne Peyronnet","Un de chaque côté de la famille.",[[420,140,1170,182],[140,184,660,228]])],
 ["L’an {date|mil sept cents quatre vingts deux et le septième avril} est né et baptisé le huit {ne|Jean Pierre Chaussabel, fils légitime de Pierre et de Françoise Peyronnet}, {lieu|habitants au mas du Sarralier}, paroisse de Mézilhac. Son {parrains|parrain Charles Chaussabel, sa marraine Marie Anne Peyronnet}."],
 _ADA+'registre paroissial 1780-1792, vue 45',_KA+'39037d24b5267929bcc7099473e8aef3/daogrp/0/45',apports=[['Lu',"La date, les parents et le hameau."],['Très probable',"Que cet enfant soit notre Pierre."]])
d('ferratier-1774',_CH+'Mariage-Ferratier-Fenouil-1774.jpg',"Les parents de Françoise se marient",'27 janvier 1774','Mézilhac (Ardèche)','francfen eferrat jferr mvernet74 ffenouil mpascal74',[0,0,1211,988],
 "Étienne Ferratier, du Crouzet, épouse Françoise Fenouil, venue d’Antraigues. L’acte nomme leurs quatre parents.",
 [('date','lieu','La date',"mil sept cens soixante et quatorze et [le] vingt septieme de janvier","",[[170,30,1130,68],[160,66,420,105]]),
  ('mari','epoux','Le marié',"Étienne Ferratier, fils de feu Jean et de Marie Vernet, du lieu du Crouzet","Son père est mort avant le mariage.",[[228,330,1180,385],[222,378,1211,430]]),
  ('femme','epoux','La mariée',"Françoise Fenouil, fille de François et de feue Marie, d’Antraigues","Le nom de sa mère se lit Pascal ou Pastel.",[[430,418,1150,470],[215,462,1160,522],[215,515,760,562]]),
  ('temoins','temoin','Les témoins',"François Fenouil, Étienne Fenouil, Jaques Chassons et Étienne Vernet, tous illettrés","Le père de la mariée est présent.",[[540,815,1211,868],[215,858,1170,922]])],
 ["L’an {date|mil sept cens soixante et quatorze et [le] vingt septieme de janvier}, après avoir publié deux dimanches consécutifs (…), {mari|mariage entre Étienne Ferratier, fils légitime de feu Jean et de Marie Vernet, du lieu du Crouzet, paroisse de Mézilhac}, d’une part, {femme|et Françoise Fenouil, fille aussi légitime de François et de feue Marie Pascal [lecture incertaine], du lieu de [Coulet] du Mas, paroisse d’Antraigues}, d’autre part (…), en présence de {temoins|François Fenouil, d’Étienne Fenouil, de Jaques Chassons et Étienne Vernet, illettrés}."],
 _ADA+'registre paroissial 1764-1779, vues 181 et 182',_KA+'dec1775fd17499ec7edff183b25fdd25/daogrp/0/182',apports=[['Lu',"Les époux et leurs quatre parents."],['Lecture incertaine',"Le nom de la mère de la mariée et le hameau d’Antraigues."]])
d('ferratier-1809',_CH+'Naissance-Marie-Ferratier-1809-Francoise-temoin.jpg',"Françoise à vingt ans",'26 octobre 1809','Mézilhac (Ardèche)','ffratier eferratj',[40,40,1180,1730],
 "Au Crouzet, Étienne Ferratier déclare une fille. Françoise Ferratier, vingt ans, servante, est témoin : c’est la première trace d’elle.",
 [('date','lieu','La date',"mil huit cent neuf, le vingt six du mois d’octobre","",[[190,345,1010,445]]),
  ('pere','parent','Le père de l’enfant',"Étienne Feratier, trente cinq ans, cultivateur au Crouzet","Son frère, né en avril 1775.",[[200,595,900,710]]),
  ('francoise','epoux','Françoise témoin',"Françoise Feratier, âgée de vingt ans, servante, demeurant au Crouzet","Elle serait donc née vers 1789.",[[370,1032,990,1084],[360,1085,1100,1140]])],
 ["L’an {date|mil huit cent neuf, le vingt six du mois d’octobre}, est comparu {pere|Étienne Feratier, âgé de trente cinq ans, cultivateur au lieu du Crouzet} (…). En présence de Bernard Feratier, vingt neuf ans, et de {francoise|Françoise Feratier, âgée de vingt ans, servante, demeurant au lieu du Crouzet}."],
 _ADA+'naissances 1809, vue 53',_KA+'vtaa9c8cd2fa0c84cb7/daogrp/0/53',apports=[['Lu',"Son âge et son hameau."],['Très probable',"Qu’il s’agit de notre Françoise."]])
d('chaussabel-mort-1827',_CH+'Deces-Henriette-Chaussabel-1827.jpg',"La mort de la première Henriette",'10 avril 1827','Mézilhac (Ardèche)','henriettech pchauss ffratier',[40,140,1180,1620],
 "Deux voisins viennent déclarer la mort d’une enfant de huit jours. C’est cet acte qui montre que notre ancêtre est une autre fille.",
 [('date','lieu','La déclaration',"mil huit cent vingt sept, le onze du mois d’avril","",[[130,345,1060,430]]),
  ('voisins','temoin','Les voisins',"Louis Volle, trente ans, et Pierre Volle, cinquante six ans, cultivateurs à La Feuille","Les Volle sont leurs voisins de hameau.",[[190,600,1200,760],[80,760,900,870]]),
  ('defunte','epoux','L’enfant',"Henriette Feratier, âgée de huit jours","",[[140,895,920,960],[140,1020,720,1090]]),
  ('parents','parent','Ses parents',"fille de Pierre Saussabel et de Françoise Feratier","",[[140,1115,760,1215]]),
  ('mort','lieu','La mort',"est décédée le dix du mois d’avril","",[[140,1235,1010,1345]])],
 ["L’an {date|mil huit cent vingt sept, le onze du mois d’avril}, sont comparus {voisins|Louis Volle, âgé de trente ans, et Pierre Volle, âgé de cinquante six ans, cultivateurs à La Feuille, voisins}, lesquels ont déclaré que {defunte|Henriette Feratier, âgée de huit jours}, {parents|fille de Pierre Saussabel et de Françoise Feratier}, {mort|est décédée le dix du mois d’avril} dans sa maison."],
 _ADA+'décès 1827, vue 8',_KA+'vtacbef3feed0e1ea41/daogrp/0/8',apports=[['Lu',"L’âge de l’enfant et ses parents."]])
d('chaussabel-1830',_CH+'Naissance-Victoire-Melanie-Chaussabel-1830.jpg',"La naissance de Victoire Mélanie",'23 avril 1830','Mézilhac (Ardèche)','vchaurs pchauss ffratier regisch',[10,200,1195,1640],
 "La dernière fille de Pierre et Françoise connue. C’est très probablement elle qui se marie en 1856 sous le nom d’Henriette.",
 [('date','lieu','La date',"dix huit cent trente, le vingt quatre du mois d’avril","À dix heures du matin.",[[300,325,1180,440]]),
  ('pere','parent','Le père',"Pierre Saussabel, cinquante ans, cultivateur à La Feuille","",[[295,612,1180,730]]),
  ('ne','epoux','La naissance',"un enfant du sexe féminin, né le jour précédent à La Feuille","Le 23 avril.",[[290,740,1185,860]]),
  ('mere','parent','La mère',"Françoise Feratier, son épouse, trente huit ans","",[[295,940,1185,1045]]),
  ('prenom','epoux','Les prénoms',"Victoire Bélonie","L’acte semble écrire Bélonie. La table décennale dit Mélanie, et sa fille portera ce prénom.",[[295,1058,1000,1115],[10,400,290,500]]),
  ('temoins','temoin','Les témoins',"Régis Saussabel, trente et un ans, et Étienne Chiraussel","Régis est le frère de Pierre.",[[295,1145,1185,1375]])],
 ["L’an {date|dix huit cent trente, le vingt quatre du mois d’avril}, est comparu {pere|Pierre Saussabel, âgé de cinquante ans, cultivateur à La Feuille}, lequel nous a présenté {ne|un enfant du sexe féminin, né le jour précédent à La Feuille}, de lui et de {mere|Françoise Feratier, son épouse, âgée de trente huit ans}, auquel il a déclaré donner les prénoms de {prenom|Victoire Bélonie}.",
  "En présence de {temoins|Régis Saussabel, âgé de trente et un ans, et d’Étienne Chiraussel}."],
 _ADA+'naissances 1830, acte n° 22, vue 14',_KA+'vtaf5707c71746f2c49/daogrp/0/14',apports=[['Lu',"La date et les parents."],['Très probable',"Qu’il s’agit de notre ancêtre."]])
d('chaussabel-pierre-1832',_CH+'Deces-Pierre-Chaussabel-1832.jpg',"La mort de Pierre",'19 octobre 1832','Mézilhac (Ardèche)','pchauss pchauss0 fpeyronnet ffratier',[20,240,1180,1640],
 "Pierre meurt à La Feuille, six semaines après sa fille Marianne. L’acte nomme ses parents, qu’on ne connaissait pas avec certitude.",
 [('date','lieu','La déclaration',"mil huit cent trente deux, le vingt du mois d’octobre","",[[280,395,1130,470]]),
  ('voisins','temoin','Les voisins',"Louis Vialle et Jean Antoine Volle","Jean Antoine Volle est de La Feuille.",[[270,625,1000,800]]),
  ('defunt','epoux','Le défunt',"Pierre Saussabel, mari de Françoise Ferratier, âgé de cinquante deux ans, cultivateur à La Feuille","",[[290,845,1180,940]]),
  ('parents','parent','Ses parents',"fils de feu Pierre Saussabel et de feue Françoise Peyronnet","Une génération de plus.",[[270,955,900,1012],[270,1030,960,1085]]),
  ('mort','lieu','La mort',"le dix neuf du mois d’octobre, dans sa maison","",[[270,1100,1180,1250]])],
 ["L’an {date|mil huit cent trente deux, le vingt du mois d’octobre}, sont comparus {voisins|Louis Vialle et Jean Antoine Volle, voisins}, lesquels ont déclaré que {defunt|Pierre Saussabel, mari de Françoise Ferratier, âgé de cinquante deux ans, cultivateur à La Feuille}, {parents|fils de feu Pierre Saussabel et de feue Françoise Peyronnet}, est décédé {mort|le dix neuf du mois d’octobre dans sa maison}."],
 _ADA+'décès 1832, acte n° 16, vue 10',_KA+'vtad7be924203e3ad89/daogrp/0/10',apports=[['Lu',"Sa mort, sa femme et ses parents."]])
d('souche-1836',_CH+'Mariage-Souche-Ferratier-1836.jpg',"Françoise se remarie",'21 août 1836','Mézilhac (Ardèche)','ffratier pchauss eferrat jbeydon',[0,380,2400,1680],
 "Veuve de Pierre Chaussabel, Françoise épouse à cinquante ans Henri Souche, qui en a trente deux.",
 [('date','lieu','La date',"mil huit cent trente six, le vingt un du mois d’août","À sept heures du soir.",[[265,430,935,466],[240,466,1070,500]]),
  ('mari','epoux','Le marié',"Henri Souche, trente deux ans, cultivateur au mas de La Feuille","",[[330,622,690,660],[290,656,1030,692],[620,692,1170,726]]),
  ('pmari','temoin','Ses parents',"André Souche et Marie Anne Chasson","",[[265,722,860,756],[310,784,880,818]]),
  ('femme','epoux','La mariée',"Françoise Ferratier, cinquante ans, ménagère, native de Mézilhac","Elle vit à La Feuille.",[[320,1140,860,1190],[240,1200,980,1236],[240,1240,1180,1290]]),
  ('parents','parent','Ses parents',"fille légitime de […] Étienne […] et de feue Françoise Fenouil","Après « Étienne », le nom ressemble à « Chanière » et non à Ferratier. Le mariage de 1774 confirme Étienne Ferratier et Françoise Fenouil.",[[500,1274,885,1308],[330,1340,930,1374]]),
  ('veuve','parent','Veuve',"se trouvant veuve de Pierre Chaussabel","Il est mort chez lui le 19 octobre 1832.",[[230,1438,1185,1496]]),
  ('beydon','temoin','Un témoin',"Jean Pierre Beydon, trente ans, cultivateur à Mézilhac","Très probablement le futur maire. Son petit-fils Marius épousera en 1898 l’arrière-petite-fille de Françoise.",[[1595,985,2075,1030],[1595,1030,2335,1064]])],
 ["L’an {date|mil huit cent trente six, le vingt un du mois d’août}, sont comparus {mari|Henri Souche, de trente deux ans, cultivateur, domicilié au mas de La Feuille}, fils légitime d’{pmari|André Souche et de Marie Anne Chasson}, et {femme|Françoise Ferratier, âgée de cinquante ans, ménagère, native de Mézilhac, domiciliée au mas de La Feuille}, {parents|fille légitime de […] Étienne […] et de feue Françoise Fenouil}, (…) {veuve|se trouvant veuve de Pierre Chaussabel}.",
  "En présence de (…) {beydon|Jean Pierre Beydon, de trente ans, cultivateur, domicilié à Mézilhac} (…)."],
 _ADA+'mariages 1836, acte n° 7, vues 8 et 9',_KA+'vta5b1e28e4a47e8671/daogrp/0/8',apports=[['Lu',"Les époux et le veuvage de Françoise."],['Lu',"Sa mère, Françoise Fenouil."],['Lecture incertaine',"Le nom écrit après Étienne."],['Très probable',"Que le témoin soit le futur maire."]])
d('ferratier-1869',_CH+'Deces-Francoise-Ferratier-1869.jpg',"La mort de Françoise",'24 avril 1869','Mézilhac (Ardèche)','ffratier eferrat pchauss25',[140,80,1180,1230],
 "Son fils Pierre Chaussabel, cordonnier à Aubenas, vient déclarer sa mort avec un voisin.",
 [('date','lieu','La déclaration',"mil huit cent soixante neuf, le vingt cinq du mois d’avril","",[[340,200,1110,240],[320,236,1000,270]]),
  ('fils','parent','Son fils',"Chaussabel Pierre, quarante quatre ans, cordonnier à Aubenas, fils de la défunte","Le frère de Victoire Mélanie.",[[330,440,1150,468],[330,470,1150,545]]),
  ('voisin','temoin','Le voisin',"Souche Louis, soixante ans, cultivateur à Mézilhac","",[[330,548,1150,580],[330,582,1150,652]]),
  ('defunte','epoux','La défunte',"Françoise Feratier, native de Mézilhac, âgée de quatre vingt ans, ménagère, épouse de Souche Henry","Quatre-vingts ans la feraient naître vers 1789.",[[360,656,1110,730],[330,732,1000,800]]),
  ('parents','parent','Ses parents',"fille de feux Étienne Feratier et de feux [en blanc]","Le nom de la mère n’est pas écrit.",[[330,794,800,830],[330,869,520,901]]),
  ('mort','lieu','La mort',"le vingt quatre du mois d’avril, à cinq heures du matin, dans sa maison","",[[330,937,1060,969],[330,971,880,1009]])],
 ["L’an {date|mil huit cent soixante neuf, le vingt cinq du mois d’avril}, sont comparus {fils|Chaussabel Pierre, de quarante quatre ans, cordonnier à Aubenas, fils de la défunte}, et {voisin|Souche Louis, de soixante ans, cultivateur à Mézilhac, voisin}, lesquels ont déclaré que {defunte|Françoise Feratier, native de Mézilhac, âgée de quatre vingt ans, ménagère, épouse de Souche Henry}, {parents|fille de feux Étienne Feratier et de feux […]}, est décédée {mort|le vingt quatre du mois d’avril, à cinq heures du matin, dans sa maison}."],
 _ADA+'décès 1869, acte n° 11, vue 8',_KA+'vtad9b7ad5e83913071/daogrp/0/8',apports=[['Lu',"Son âge, son mari, son père et son fils."]])
