"""Papiers Rapinat annotés (nuit du 28/12). Zones relevées sur des découpes affichées à 1568 px de large :
Z(x0,y0,largeur) les remet en pixels de l'image d'origine (x0,y0 = coin de la découpe, décalage de la règle : 46,22)."""
import re
from pages import page as _page,b,SI,montage,F,FE

def page(id,feuille,*a,**k):
    v=FE[feuille][8]      # page() ajoute déjà la vue à la cote : ne pas la répéter
    if v and k.get('cote'):k['cote']=re.sub(rf',\s*vue {v}(?!\d)','',k['cote'])
    _page(id,feuille,*a,**k)

def Z(x0,y0,larg,W=1568):
    s=W/larg
    return lambda *zs:[[int(x0+(a-46)/s),int(y0+(c-22)/s),int(x0+(d-46)/s),int(y0+(e-22)/s)] for a,c,d,e in zs]
def f(i,n=1,ext='jpg'):return SI+f'{i}-{n}.{ext}'
CR='Archives départementales de la Creuse, '

# ---------- Les décès
i='deces-pierre-rapinat-1883';z=Z(240,560,840)
page('deces-pierre-rapinat-1883',i,f(i),"Août 1883 : la mort d’un petit garçon",[245,555,1080,945],
 "Jean et Anne perdent leur premier-né à Villeveix. Il avait deux ans et huit mois.",
 [('date','lieu','La date','vingt-six du mois d’août, à six heures du matin','Le décès est déclaré le lendemain.',z([890,22,1420,50],[365,72,720,100])),
  ('decl','temoin','Les déclarants','Audoux Clair, cultivateur, trente-six ans, et Gibard Jules, charpentier, vingt-trois ans','Deux habitants du village, pas le père.',z([1130,140,1545,178],[365,185,1545,222],[365,225,1495,262],[365,265,520,292])),
  ('enfant','epoux','L’enfant','Rapinat Jean Baptiste, né à La Cellette, âgé de trois ans','C’est très probablement le petit Pierre né le 26 décembre 1880 : aucun autre Rapinat n’est né à La Cellette en 1879 ni en 1880.',z([718,285,1200,328],[1095,322,1295,355],[483,378,720,408])),
  ('parents','parent','Ses parents','fils de Rapinat Jean et de Guillot Anne','',z([995,420,1505,458],[368,470,520,495])),
  ('mort','lieu','Le jour de la mort','à Villeveix le vingt-cinq du présent mois, à dix heures du soir','',z([1070,462,1225,492],[365,515,580,548],[880,508,990,538],[1165,512,1250,538]))],
 ["L’an 1883 et le {date|vingt-six du mois d’août, à six heures du matin}, par-devant nous Gibard Antoine, maire, officier de l’état civil de La Cellette, sont comparus {decl|Audoux Clair, cultivateur, trente-six ans, et Gibard Jules, charpentier, vingt-trois ans}, lesquels nous ont déclaré que {enfant|Rapinat Jean Baptiste, né à La Cellette, âgé de trois ans}, {parents|fils de Rapinat Jean et de Guillot Anne}, est décédé {mort|à Villeveix le vingt-cinq du présent mois, à dix heures du soir}."],
 cote=CR+'La Cellette, 4E47/11, vue 196, acte n° 10',
 apports=[['Lu','La date, les parents et les témoins.'],['Très probable','Le prénom Jean Baptiste désigne l’enfant né Pierre en 1880.']])

i='deces-marie-rapinat-1893';z=Z(150,520,850)
page('deces-marie-rapinat-1893',i,f(i),"Janvier 1893 : la sœur de Silvestre",[155,525,1000,960],
 "Marie Rapinat, veuve Autixier, meurt à Châtelus. Elle était la sœur de Silvestre, et son fils porte son nom à elle.",
 [('decl','parent','Son fils','Rapinat Pierre, maçon, âgé de vingt-huit ans, fils de la décédée','Il porte le nom de sa mère, pas celui d’Autixier.',z([1235,207,1575,245],[440,245,1565,280],[440,285,1400,318])),
  ('marie','epoux','La défunte','Rapinat Marie, veuve de feu Autixier Jean Baptiste','Elle avait soixante-quatre ans.',z([795,385,1280,412],[440,425,985,455])),
  ('parents','parent','Ses parents','fille de feu Rapinat Pierre et de feue Guitard Marie','Ce sont aussi les parents de Silvestre : la preuve qu’ils sont frère et sœur.',z([1210,510,1565,545],[440,550,875,580])),
  ('signe','temoin','La signature de Pierre','P. Rapinat','Le fils sait écrire son nom.',z([885,720,1150,790]))],
 ["L’an 1893, le 29 janvier à dix heures du matin, par-devant Barrier Marie Eugène, maire de Châtelus, sont comparus : 1° {decl|Rapinat Pierre, maçon, âgé de vingt-huit ans, fils de la décédée}, et Finet Étienne Léonard, propriétaire, soixante-sept ans, lesquels ont déclaré que {marie|Rapinat Marie, veuve de feu Autixier Jean Baptiste}, née à Châtelus, âgée de soixante-quatre ans, {parents|fille de feu Rapinat Pierre et de feue Guitard Marie}, est décédée à Châtelus le vingt-huit du présent mois, à quatre heures du soir. Signé : Finet, {signe|P. Rapinat}."],
 cote=CR+'Châtelus-Malvaleix, 4E70/16, vue 3, acte n° 4',
 apports=[['Lu','La date, l’âge et les parents de Marie.'],['Lecture incertaine','Le nom de son mari, Autixier.']])

i='deces-anne-guillot-1919';z=Z(60,50,930)
page('deces-anne-guillot-1919',i,f(i),"Octobre 1919 : la mort d’Anne Guillot",[65,55,990,520],
 "Anne meurt à Puy-Maury, deux semaines avant ses soixante ans. Son frère et son beau-frère vont à la mairie.",
 [('anne','epoux','La défunte','Anne Guillot, née à Saint-Dizier-les-Domaines le vingt-cinq octobre mil huit cent cinquante-neuf','Elle est la mère d’Yvonne.',z([478,108,1600,152],[455,185,1110,212])),
  ('parents','parent','Ses parents','fille de Pierre Guillot, décédé, et de Anne Mazurier, décédée, épouse de Jean Rapinat','',z([545,228,1505,262],[455,285,825,320])),
  ('lieu','lieu','Le lieu','à Puy-Maury, en son domicile','',z([610,352,1085,385])),
  ('frere','parent','Son frère','Jean-Baptiste Guillot, soixante-huit ans, maçon, domicilié à Fromentaux, frère de la défunte','Un frère d’Anne, qui n’apparaît dans aucun autre papier de l’arbre.',z([690,465,1575,495],[455,515,1555,548])),
  ('beauf','parent','Son beau-frère','Antoine Fournier, soixante-dix ans, cultivateur à Puy-Maury, beau-frère de la défunte','Il a épousé une sœur d’Anne, ou Anne est la sœur de sa femme : l’acte ne dit pas laquelle.',z([1410,515,1575,545],[455,550,1545,580],[455,585,1015,612]))],
 ["Le sept octobre 1919, à cinq heures du soir, {anne|Anne Guillot, née à Saint-Dizier-les-Domaines le vingt-cinq octobre mil huit cent cinquante-neuf}, sans profession, {parents|fille de Pierre Guillot, décédé, et de Anne Mazurier, décédée, épouse de Jean Rapinat}, est décédée {lieu|à Puy-Maury, en son domicile}. Dressé le huit octobre sur la déclaration de {frere|Jean-Baptiste Guillot, soixante-huit ans, maçon, domicilié à Fromentaux, frère de la défunte}, et de {beauf|Antoine Fournier, soixante-dix ans, cultivateur à Puy-Maury, beau-frère de la défunte}."],
 cote=CR+'Saint-Dizier-les-Domaines, 4E209/16, vue 103, acte n° 15',
 apports=[['Lu','La date, les parents et les deux déclarants.'],['Nouveau','Anne avait un frère, Jean-Baptiste, et une sœur ou un beau-frère Fournier.']])

i='deces-jean-rapinat-1922';z=Z(1040,500,840)
page('deces-jean-rapinat-1922',i,f(i),"Octobre 1922 : Jean s’éteint chez sa fille",[1045,505,1875,945],
 "Trois ans après sa femme, Jean meurt à Pradelette, à Clugnat. C’est son gendre qui vient déclarer le décès.",
 [('jean','epoux','Le défunt','Jean Rapinat, né à Châtelus-Malvaleix le cinq septembre mil huit cent cinquante-quatre','',z([495,160,860,188],[380,212,1125,245])),
  ('parents','parent','Ses parents et sa femme','fils de feu Silvain Rapinat et de feue Catherine Mégret, veuf de Anne Guillot','Son père s’appelait Silvestre : « Silvain » est le nom que tout le monde lui donnait.',z([440,262,1610,292])),
  ('lieu','lieu','Le lieu','à Pradelette, en cette commune','Pradelette, commune de Clugnat.',z([575,450,985,478])),
  ('gendre','parent','Le gendre','Gabriel Danton, maçon, âgé de quarante-huit ans, gendre du décédé','Mari de Céline, la sœur aînée d’Yvonne.',z([680,565,1600,600],[390,605,1600,635]))],
 ["Le deux octobre 1922, à quatorze heures trente, {jean|Jean Rapinat, né à Châtelus-Malvaleix le cinq septembre mil huit cent cinquante-quatre}, sans profession, {parents|fils de feu Silvain Rapinat et de feue Catherine Mégret, veuf de Anne Guillot}, est décédé {lieu|à Pradelette, en cette commune}. Dressé le deux octobre sur la déclaration de {gendre|Gabriel Danton, maçon, âgé de quarante-huit ans, gendre du décédé}, et de Philippe Charteron, négociant, quarante-huit ans, ami du décédé."],
 cote=CR+'Clugnat, 4E77/22, vue 85, acte n° 25',
 apports=[['Lu','La date, le lieu et les déclarants.']])

i='jugement-deces-jean-rapinat-1921';z=Z(30,30,890)
page('jugement-deces-jean-rapinat-1921',i,f(i),"1921 : le jugement qui déclare la mort de Jean",[35,35,945,1345],
 "Jean disparaît au combat le 15 mai 1915. Il faut attendre six ans pour que le tribunal de Chambon le déclare mort. En bas de la même page, son oncle Jean-Baptiste Guillot, mort en septembre.",
 [('disparu','lieu','La disparition','Rapinat Jean, disparu le 15 mai 1915 à Ville-sur-Tourbe (Marne) au cours du combat','Ville-sur-Tourbe : trois mines allemandes ont explosé sous la première ligne ce soir-là.',z([425,235,1590,265])),
  ('sansnouvelle','temoin','Plus de deux ans sans nouvelle','plus de deux années se sont écoulées sans qu’on ait reçu aucune nouvelle de lui','Le tribunal en conclut qu’il a trouvé la mort dans ce combat.',z([425,270,1590,300])),
  ('identite','epoux','L’identité','soldat au 7e régiment d’infanterie coloniale, né à La Cellette le 4 juillet 1887, fils de Jean et de Guillot Jeanne, célibataire','Le greffier écrit « Jeanne » au lieu d’Anne.',z([425,345,1590,375],[425,380,1590,410])),
  ('mpf','epoux','Mort pour la France','mort pour la France le 15 mai 1915 à Ville-sur-Tourbe','',z([425,415,1125,445])),
  ('dernier','lieu','Son dernier domicile','commune de Saint-Dizier-les-Domaines (Creuse), dernier domicile','Le jugement est recopié là où il habitait.',z([425,450,1590,480])),
  ('oncle','parent','Sur la même page : son oncle','Jean Baptiste Guillot, né à Saint-Dizier le vingt-six septembre 1852, fils de Pierre Guillot et d’Anne Mazurier, veuf de Solange Marie Rapinat','Le frère d’Anne Guillot avait lui aussi épousé une Rapinat. Il meurt à Fromentaux le 2 septembre 1921.',[[260,955,940,1190]]),
  ('cousins','temoin','Les déclarants','Félix Guillot, quarante ans, fils du défunt, et Émile Chartron, trente-cinq ans, maçon, neveu du défunt','',[[260,1205,940,1292]])],
 ["Jugement du huit juillet 1921 du tribunal civil de Chambon (Creuse) : attendu qu’il est établi que {disparu|Rapinat Jean, disparu le 15 mai 1915 à Ville-sur-Tourbe (Marne) au cours du combat}, et que depuis cette époque {sansnouvelle|plus de deux années se sont écoulées sans qu’on ait reçu aucune nouvelle de lui}, […] déclare que Rapinat Jean, {identite|soldat au 7e régiment d’infanterie coloniale, né à La Cellette le 4 juillet 1887, fils de Jean et de Guillot Jeanne, célibataire}, est {mpf|mort pour la France le 15 mai 1915 à Ville-sur-Tourbe}. Il sera transcrit sur les registres de la {dernier|commune de Saint-Dizier-les-Domaines (Creuse), dernier domicile}.",
  "Acte n° 11 : le deux septembre 1921, {oncle|Jean Baptiste Guillot, né à Saint-Dizier-les-Domaines le vingt-six septembre mil huit cent cinquante-deux, cultivateur, fils de Pierre Guillot, décédé, et de Anne Mazurier, décédée, veuf de Solange Marie Rapinat}, est décédé à Fromentaux. Sur la déclaration de {cousins|Félix Guillot, quarante ans, cultivateur, fils du défunt, et de Emile Chartron, trente cinq ans, maçon, neveu du défunt}."],
 cote=CR+'Saint-Dizier-les-Domaines, 4E209/16, vue 110, actes n° 9 et 11',
 apports=[['Lu','La date du jugement, les faits et la filiation.'],['Écart','Le nom de la mère est écrit « Jeanne ».'],['Nouveau','Jean-Baptiste Guillot, frère d’Anne, était veuf de Solange Marie Rapinat et père de Félix.']])

# ---------- Les naissances des enfants de Jean et d'Anne
i='naissance-pierre-rapinat-1880';z=Z(1000,50,890)
page(i,i,f(i),"Décembre 1880 : le premier enfant",[1005,55,1880,470],
 "Jean et Anne se sont mariés en 1878. Leur premier enfant naît à Villeveix le lendemain de Noël.",
 [('date','lieu','La date','vingt-six du mois de décembre, à huit heures du matin','',z([935,62,1540,118],[490,115,880,150])),
  ('pere','parent','Le père','Rapinat Jean, cultivateur, âgé de vingt-six ans, demeurant à Villeveix','Il se dit cultivateur : le métier de maçon est celui qu’il prendra plus tard.',z([1270,210,1580,240],[480,245,1580,280])),
  ('ne','epoux','La naissance','né aujourd’hui à une heure du matin à Villeveix','',z([1005,292,1440,325],[480,340,1420,375])),
  ('mere','parent','La mère','Guillot Anne, sa femme, ménagère, âgée de vingt-deux ans','',z([510,385,1555,422],[480,420,850,455])),
  ('prenom','epoux','Le prénom','Pierre','Comme le grand-père Guillot. Il mourra en 1883 : l’acte de décès l’appellera Jean Baptiste.',z([1035,462,1175,495])),
  ('temoins','temoin','Les témoins','Merat Silvain, propriétaire, et Champeaux François, propriétaire','',z([1175,505,1580,535],[480,540,1580,570])),
  ('signe','temoin','Les signatures','Rapinat, Merat, Champeaux','Jean signe : il a appris à écrire son nom.',z([530,655,1540,760]))],
 ["L’an 1880 et le {date|vingt-six du mois de décembre, à huit heures du matin}, par-devant nous Gibard Antoine, maire de La Cellette, est comparu le sieur {pere|Rapinat Jean, cultivateur, âgé de vingt-six ans, demeurant à Villeveix}, lequel nous a présenté un enfant du sexe masculin, {ne|né aujourd’hui à une heure du matin à Villeveix}, fils de lui déclarant et de {mere|Guillot Anne, sa femme, ménagère, âgée de vingt-deux ans}, auquel il a déclaré donner le prénom de {prenom|Pierre}. En présence de {temoins|Merat Silvain, propriétaire, et Champeaux François, propriétaire}. {signe|Rapinat, Merat, Champeaux} (signatures)."],
 cote=CR+'La Cellette, 4E47/10, vue 45, acte n° 18',
 apports=[['Lu','La date, les parents et les témoins.'],['Recoupé','Jean a vingt-six ans, comme on l’attend d’un homme né en 1854.']])

i='naissance-antoinette-celine-rapinat-1883';z=Z(90,110,860)
page(i,i,f(i),"Février 1883 : Antoinette, que tous appelleront Céline",[95,115,955,515],
 "La première fille du couple. L’état civil écrit Antoinette, la famille l’appellera Céline toute sa vie.",
 [('date','lieu','La date','vingt du mois de février, à onze heures du matin','',z([915,58,1440,95],[400,100,780,138])),
  ('pere','parent','Le père','Rapinat Jean, cultivateur, âgé de vingt-huit ans, demeurant à Villeveix','',z([1200,190,1580,222],[395,228,1580,262])),
  ('ne','epoux','La naissance','née aujourd’hui à cinq heures du matin à Villeveix','',z([955,278,1400,310],[380,325,1340,358])),
  ('mere','parent','La mère','Guillot Anne, sa femme, ménagère, âgée de vingt-six ans','',z([410,368,1565,405],[375,405,1175,440])),
  ('prenom','epoux','Le prénom','Antoinette','Mentionnée ensuite « Céline » : au recensement, à la naissance d’Yvonne.',z([945,448,1160,478])),
  ('marge','doute','La mention dans la marge','Mariée le 19 janvier 1901 à Clugnat avec Danton Gabriel','Ajoutée après le mariage.',z([50,150,295,300])),
  ('temoins','temoin','Les témoins','Claude Auclair, rentier, soixante-treize ans, et Pennetier Gilbert, sabotier, quarante-sept ans','Aucun des trois n’a pu signer : ni le père ni les témoins.',z([1115,480,1580,515],[380,525,1580,558],[380,565,1550,595],[380,605,1290,640]))],
 ["L’an 1883 et le {date|vingt du mois de février, à onze heures du matin}, par-devant nous Gibard Antoine, maire de La Cellette, est comparu le sieur {pere|Rapinat Jean, cultivateur, âgé de vingt-huit ans, demeurant à Villeveix}, lequel nous a présenté un enfant du sexe féminin, {ne|née aujourd’hui à cinq heures du matin à Villeveix}, fille de lui déclarant et de {mere|Guillot Anne, sa femme, ménagère, âgée de vingt-six ans}, et auquel il a déclaré donner le prénom d’{prenom|Antoinette}. En présence de {temoins|Claude Auclair, rentier, soixante-treize ans, et Pennetier Gilbert, sabotier, quarante-sept ans}. Dans la marge : {marge|Mariée le 19 janvier 1901 à Clugnat avec Danton Gabriel}."],
 cote=CR+'La Cellette, 4E47/11, vue 4, acte n° 3',
 apports=[['Lu','La date, les parents et les témoins.'],['Lu','La mention du mariage de 1901.']])

i='naissance-felix-rapinat-1885';z=Z(95,530,880)
page(i,i,f(i),"Juin 1885 : Félix, le futur maçon de Vincennes",[100,535,975,955],
 "Le premier des trois fils qui feront la guerre. La marge raconte son mariage à Tours.",
 [('date','lieu','La date','vingt-sept du mois de juin, à six heures du matin','',z([965,30,1480,65],[495,68,860,98])),
  ('pere','parent','Le père','Rapinat Jean, cultivateur, âgé de trente ans, demeurant à Villeveix','',z([1370,145,1575,185],[440,180,1590,215],[440,215,750,245])),
  ('ne','epoux','La naissance','né aujourd’hui à trois heures du matin à Villeveix','',z([1025,255,1460,285],[440,290,1185,322])),
  ('mere','parent','La mère','Anne Guillot, son épouse, ménagère, âgée de vingt-cinq ans','',z([475,325,1575,358],[440,360,1575,392],[440,388,1550,415])),
  ('prenom','epoux','Le prénom','Félix','',z([1005,418,1280,455])),
  ('temoins','temoin','Les témoins','Forest Jacques, instituteur, et Auxiètre Jean, cantonnier','',z([1185,455,1575,490],[440,495,1575,530],[440,535,1575,568],[440,572,1575,602])),
  ('marge','doute','La mention dans la marge','Marié avec Perrot Antoinette Françoise, le 10 janvier 1914 à Tours','Félix est donc parti de la Creuse avant la guerre.',z([75,365,420,565]))],
 ["L’an 1885 et le {date|vingt-sept du mois de juin, à six heures du matin}, par-devant nous Auclair Jacques, maire de La Cellette, est comparu le sieur {pere|Rapinat Jean, cultivateur, âgé de trente ans, demeurant à Villeveix}, lequel nous a présenté un enfant du sexe masculin, {ne|né aujourd’hui à trois heures du matin à Villeveix}, fils de lui déclarant et d’{mere|Anne Guillot, son épouse, ménagère, âgée de vingt-cinq ans}, auquel il a déclaré donner le prénom de {prenom|Félix}. En présence de {temoins|Forest Jacques, instituteur, et Auxiètre Jean, cantonnier}. Dans la marge : {marge|Marié avec Perrot Antoinette Françoise, le 10 janvier 1914 à Tours}."],
 cote=CR+'La Cellette, 4E47/11, vue 18, acte n° 16',
 apports=[['Lu','La date, les parents et les témoins.'],['Lu','Le mariage à Tours en 1914, avec Antoinette Françoise Perrot.']])

i='naissance-jean-rapinat-1887';z=Z(95,505,880)
page(i,i,f(i),"Juillet 1887 : Jean, qui ne reviendra pas de la guerre",[100,510,975,940],
 "Le père déclare son deuxième fils. L’instituteur sert de témoin.",
 [('date','lieu','La date','cinq du mois de juillet, à dix heures du matin ; l’enfant est né « le jour d’hier »','La marge donne le 4 juillet.',z([1040,62,1570,100],[510,105,870,140])),
  ('pere','parent','Le père','Rapinat Jean, cultivateur, âgé de trente-trois ans, demeurant à Villeveix','',z([1215,178,1575,210],[510,215,1590,250],[510,248,800,278])),
  ('ne','epoux','La naissance','né le jour d’hier à deux heures du matin à Villeveix','',z([1005,285,1560,315],[510,320,1225,352])),
  ('mere','parent','La mère','Guillot Anne, son épouse, ménagère, âgée de vingt-huit ans','',z([550,355,1575,390],[510,390,1590,425])),
  ('prenom','epoux','Le prénom','Jean, comme son père','Il sera appelé Julien.',z([1070,445,1180,478])),
  ('temoins','temoin','Les témoins','Audoux Clair, cultivateur, quarante ans, et Filloux Maurice, instituteur, vingt-sept ans','Seul l’instituteur signe.',z([1230,480,1590,512],[505,515,1590,548],[505,548,1590,582],[505,585,840,615]))],
 ["L’an 1887 et le {date|cinq du mois de juillet, à dix heures du matin}, par-devant nous Auclair Jacques, maire de La Cellette, est comparu le sieur {pere|Rapinat Jean, cultivateur, âgé de trente-trois ans, demeurant à Villeveix}, lequel nous a présenté un enfant du sexe masculin, {ne|né le jour d’hier à deux heures du matin à Villeveix}, fils de lui déclarant et de {mere|Guillot Anne, son épouse, ménagère, âgée de vingt-huit ans}, auquel il a déclaré donner le prénom de {prenom|Jean}. En présence de {temoins|Audoux Clair, cultivateur, quarante ans, et Filloux Maurice, instituteur, vingt-sept ans}."],
 cote=CR+'La Cellette, 4E47/11, vue 29, acte n° 10',
 apports=[['Lu','La date, les parents et les témoins.'],['Recoupé','La date du 4 juillet 1887 concorde avec la fiche militaire et le jugement de 1921.']])

i='naissance-marie-melanie-rapinat-1889';z=Z(1000,520,920)
page(i,i,f(i),"Octobre 1889 : Marie, que la famille appellera Mélanie",[1005,525,1925,955],
 "Une fille naît à Villeveix. La marge a gardé trace de son mariage en 1913 et de sa mort en 1977.",
 [('date','lieu','La date','deux du mois d’octobre, à dix heures du matin ; l’enfant est née « hier »','',z([985,52,1540,95],[500,90,930,122])),
  ('pere','parent','Le père','Rapinat Jean, cultivateur, âgé de trente-six ans, demeurant à Villeveix','',z([1310,160,1570,195],[500,190,1590,228],[500,222,790,252])),
  ('mere','parent','La mère','Guillot Anne, son épouse, ménagère, âgée de trente ans','',z([545,315,1590,352],[500,350,1270,385])),
  ('prenom','epoux','Le prénom','Marie','Appelée Mélanie aux recensements de 1901, 1906 et 1911.',z([1035,385,1180,422])),
  ('marge','doute','Les mentions dans la marge','Mariée à Saint-Dizier le 5 avril 1913 à Pinet Jean Prosper ; décédée à Châtelus le 20 septembre 1977','Son mariage est aussi dans l’arbre.',z([95,610,420,745],[430,60,495,745])),
  ('temoins','temoin','Les témoins','Audoux Clair, cultivateur, quarante-deux ans, et Godard Silvain, cinquante-cinq ans','Lecture du deuxième nom probable.',z([1085,430,1590,465],[505,460,1590,495],[505,492,1590,522])),
  ('signe','temoin','La signature du père','Rapinat Jean','',z([1000,700,1320,745]))],
 ["L’an 1889 et le {date|deux du mois d’octobre, à dix heures du matin}, par-devant nous Auclair Jacques, maire de La Cellette, est comparu le sieur {pere|Rapinat Jean, cultivateur, âgé de trente-six ans, demeurant à Villeveix}, lequel nous a présenté un enfant du sexe féminin, née hier à six heures du soir à Villeveix, fille de lui déclarant et de {mere|Guillot Anne, son épouse, ménagère, âgée de trente ans}, auquel il a déclaré donner le prénom de {prenom|Marie}. En présence de {temoins|Audoux Clair et Godard Silvain}. {signe|Rapinat Jean} (signature). Dans la marge : {marge|mariée à Saint-Dizier avec Pinet Jean Prosper, décédée à Châtelus-Malvaleix}."],
 cote=CR+'La Cellette, 4E47/11, vue 41, acte n° 13',
 apports=[['Lu','La date, les parents et les mentions de mariage et de décès.']])

i='naissance-antoine-rapinat-1893';z=Z(90,940,900)
page(i,i,f(i),"Octobre 1893 : c’est la tante qui court à la mairie",[95,945,995,1360],
 "Antoine naît à Puy-Maury. Sa mère vient d’accoucher et son père est sans doute au loin sur un chantier : c’est Marie Guillot, la sœur d’Anne, qui fait la déclaration.",
 [('date','lieu','La date','onze du mois d’octobre, à cinq heures du soir','',z([955,108,1560,150],[430,142,800,178])),
  ('marie','parent','La tante','Guillot Marie, cultivatrice, âgée de trente-neuf ans, domiciliée à Puimaury, sœur de l’accouchée, présente au moment de l’accouchement','Une sœur d’Anne, qu’aucun autre papier de l’arbre ne nomme.',z([1275,238,1590,275],[405,262,1590,300],[405,292,880,325])),
  ('ne','epoux','La naissance','un enfant du sexe masculin né hier à neuf heures du matin à Puy-Maury','',z([1025,330,1560,362],[405,362,1340,395])),
  ('parents','parent','Les parents','Rapinat Jean, maçon, trente-neuf ans, et Guillot Anne, ménagère, trente-cinq ans','Jean est cette fois maçon, à Puy-Maury.',z([430,398,1590,432],[405,432,1590,468],[405,468,1125,500])),
  ('prenom','epoux','Le prénom','Antoine','Il sera Alphonse pour les siens.',z([1135,495,1310,532])),
  ('oncle','parent','L’oncle témoin','Fournier Antoine, maçon, quarante-quatre ans, domicilié à Puimaury, oncle du nouveau-né','C’est sans doute le mari de Marie, la tante : on les retrouve en 1919, où il est le « beau-frère » d’Anne.',z([1140,535,1590,572],[405,568,1590,602])),
  ('voisin','temoin','L’autre témoin','Jacquet Jean, maçon, cinquante-six ans, voisin du nouveau-né','',z([420,602,1590,640],[405,636,860,668]))],
 ["L’an 1893 et le {date|onze du mois d’octobre, à cinq heures du soir}, par-devant nous Fournier Silvain, maire de Saint-Dizier-les-Domaines, est comparue la nommée {marie|Guillot Marie, cultivatrice, âgée de trente-neuf ans, domiciliée à Puimaury, sœur de l’accouchée, présente au moment de l’accouchement}, laquelle nous a présenté {ne|un enfant du sexe masculin né hier à neuf heures du matin à Puy-Maury}, fils légitime de {parents|Rapinat Jean, maçon, trente-neuf ans, et de Guillot Anne, son épouse, ménagère, âgée de trente-cinq ans}, et au quel a déclaré donner le prénom de {prenom|Antoine}. En présence des sieurs {oncle|Fournier Antoine, maçon, quarante-quatre ans, domicilié à Puimaury, oncle du nouveau-né}, et {voisin|Jacquet Jean, maçon, cinquante-six ans, voisin du nouveau-né}."],
 cote=CR+'Saint-Dizier-les-Domaines, 4E209/14, vue 5, acte n° 11',
 apports=[['Lu','La date, les parents et les déclarants.'],['Nouveau','Anne avait une sœur, Marie Guillot, née vers 1854.'],['Très probable','Antoine Fournier est le mari de Marie Guillot.']])

# ---------- Les mariages des deux filles
i='mariage-danton-rapinat-1901';z=Z(1240,290,640,1200);w=Z(1240,830,660,1200)
page(i,i,f(i),"Janvier 1901 : Céline épouse Gabriel Danton",[1245,310,1890,1370],
 "Céline a dix-sept ans, Gabriel vingt-six. Tous deux demeurent chez leurs parents, lui à Pradelette, elle à Puy-Maury. Un oncle de la mariée vient de la commune de Roches.",
 [('date','lieu','La date','Du dix-neuf janvier mil neuf cent un, à une heure du soir','',z([95,88,810,140],[70,140,240,175])),
  ('mari','epoux','Le marié','Danton Jean Gabriel, maçon, âgé de vingt-six ans, né à Clugnat le 31 octobre 1874','Il est le fils de feu Jean Danton et de Marie Chénevat.',z([95,195,1190,270],[75,240,1190,285],[70,280,1185,320])),
  ('femme','epoux','La mariée','Rapinat Antoinette, sans profession, âgée de dix-sept ans, née à La Cellette le 20 février 1883','L’acte écrit « Rapina ».',z([95,395,1190,432],[75,438,1190,475])),
  ('parents','parent','Les parents de la mariée','Rapinat Jean et Guillot Anne, cultivateurs, ici présents et consentants, avec lesquels elle demeure à Puy-Maury','Jean signe ; la mère ne sait pas.',z([75,475,1190,515],[75,515,1190,550])),
  ('oncle','parent','L’oncle de la mariée','Faroche Gabriel, maçon, âgé de quarante ans, oncle de l’épouse, domicilié à Montagaud, commune de Roches','C’est très probablement Jean Gabriel Faroche, le mari de Marguerite Rapinat, sœur de Jean.',w([1140,615,1245,652],[75,655,1245,692],[75,690,520,722])),
  ('cousin','parent','Le cousin','Amathieu Jean, cultivateur, vingt-sept ans, cousin de l’épouse, demeurant à Noizat','Un cousin qu’aucun autre papier de l’arbre ne nomme.',w([650,587,1245,622],[75,620,1110,657])),
  ('amis','temoin','Les autres témoins','Chudet Jean, maçon, et Charteron Philippe, tailleur, amis de l’époux','',w([255,517,1245,552],[75,552,1245,587],[75,585,640,620])),
  ('signe','temoin','Les signatures','Danton, Rapinat','',w([140,775,340,835],[115,850,915,945]))],
 ["{date|Le dix-neuf janvier 1901, à une heure du soir}. Acte de mariage de {mari|Danton Jean Gabriel, maçon, âgé de vingt-six ans, né à Clugnat le 31 octobre 1874}, fils majeur et légitime de feu Jean Danton et de Marie Chénevat, et de {femme|Rapinat Antoinette, sans profession, âgée de dix-sept ans, née à La Cellette le 20 février 1883}, fille mineure de {parents|Rapinat Jean et de Guillot Anne, cultivateurs, ici présents et consentants, avec lesquels elle demeure à Puy-Maury}. En présence de {amis|Chudet Jean, maçon, et Charteron Philippe, tailleur, amis de l’époux}, {cousin|Amathieu Jean, cultivateur, vingt-sept ans, cousin de l’épouse}, et {oncle|Faroche Gabriel, maçon, quarante ans, oncle de l’épouse, domicilié à Montagaud, commune de Roches}. Signé : {signe|Danton, Rapinat}, Chénevat, Charteron, Chudet, Amathieu, Faroche."],
 cote=CR+'Clugnat, 4E77/18, vue 337, acte n° 1',
 apports=[['Lu','Les époux, leurs parents et les témoins.'],['Très probable','L’oncle Faroche est le mari de Marguerite Rapinat.']])

i='mariage-pinet-rapinat-1913';z=Z(380,50,590,1200);w=Z(380,1030,590,1200)
page(i,i,f(i),"Avril 1913 : Mélanie épouse Jean Prosper Pinet",[385,60,975,1400],
 "La dernière grande fête avant la guerre. Deux oncles de la mariée sont là : un Guillot et un Fournier.",
 [('date','lieu','La date','Du cinq avril mil neuf cent treize, à trois heures du soir','',z([130,85,700,135],[95,135,380,180])),
  ('mari','epoux','Le marié','Pinet Jean Prosper, cultivateur, âgé de vingt-cinq ans, né à Ladapeyre le 4 juillet 1887','',z([420,218,1215,268],[80,268,1215,308])),
  ('pinets','parent','Ses parents','Pinet François, cultivateur, et Turquet Anne, avec lesquels il est domicilié à la Vergne','',z([80,310,1215,350],[80,358,1215,398],[80,405,1215,448])),
  ('femme','epoux','La mariée','Rapinat Marie, domestique, âgée de vingt-trois ans, née à La Cellette le 1er octobre 1889','Elle travaille à Châtelus.',z([150,525,1215,568],[80,575,1215,620])),
  ('parents','parent','Les parents de la mariée','Rapinat Jean, maçon, cinquante-neuf ans, et Guillot Anne, domiciliés à Puy-Maury, ici présents et consentants','Anne ne sait pas signer.',z([80,625,1215,665],[80,670,1215,712],[80,718,1215,765],[80,765,540,800])),
  ('oncles','parent','Les deux oncles de la mariée','Guillot Jean-Baptiste, cultivateur à Fromentaux, et Fournier Antoine, cultivateur à Puy-Maury','Le frère d’Anne et le mari de sa sœur Marie.',w([1045,300,1240,340],[115,340,1240,385],[115,385,1240,422],[115,425,1240,465])),
  ('cousins','temoin','Les témoins du marié','Dufour Joseph, forgeron, son beau-frère, et Pinet François, maçon, son cousin germain','',w([320,222,1240,262],[115,262,1240,300],[115,300,1040,342])),
  ('signe','temoin','Les signatures','Rapinat, Guillot, Fournier, Pinet, Dufour','',w([46,640,1240,750]))],
 ["{date|Le cinq avril mil neuf cent treize, à trois heures du soir}, en mairie de Saint-Dizier-les-Domaines. Acte de mariage de {mari|Pinet Jean Prosper, cultivateur, âgé de vingt-cinq ans, né à Ladapeyre le 4 juillet 1887}, fils de {pinets|Pinet François, cultivateur, et de Turquet Anne, avec lesquels il est domicilié à la Vergne}, et de {femme|Rapinat Marie, domestique, âgée de vingt-trois ans, née à La Cellette le 1er octobre 1889}, fille de {parents|Rapinat Jean, maçon, cinquante-neuf ans, et de Guillot Anne, domiciliés à Puy-Maury, ici présents et consentants}. En présence de {cousins|Dufour Joseph, forgeron, beau-frère du futur, et Pinet François, maçon, cousin germain du futur}, {oncles|Guillot Jean-Baptiste, cultivateur à Fromentaux, et Fournier Antoine, cultivateur à Puy-Maury, tous deux oncles de la future}. {signe|Rapinat, Guillot, Fournier, Pinet, Dufour}."],
 cote=CR+'Saint-Dizier-les-Domaines, 4E209/16, vue 42, acte n° 2',
 apports=[['Lu','Les époux, leurs parents et les témoins.'],['Recoupé','Fournier est bien un oncle : Marie Guillot, la sœur d’Anne, est sa femme.']])

# ---------- Les Mazurier et les Guitard
i='deces-anne-mazurier-1851';z=Z(1040,60,810)
page(i,i,f(i),"Décembre 1851 : la tante restée fille",[1045,65,1855,485],
 "Anne Mazurier, sœur de Marie, meurt à Puymaury à soixante-six ans, sans mari ni enfant.",
 [('date','lieu','La date','vingt-sept du mois de décembre, à huit heures du matin','',z([935,78,1600,118],[455,135,830,165])),
  ('voisins','temoin','Les voisins','Lauzanne, cultivateur, trente-cinq ans, et Lacoste Jean, cultivateur, tous les deux voisins','',z([1240,220,1575,258],[455,255,1575,330])),
  ('anne','epoux','La défunte','Mazurier Anne, âgée de soixante-six ans, profession de fille','« Fille » veut dire qu’elle ne s’est jamais mariée.',z([760,362,1130,395],[1110,420,1530,455],[455,448,860,475],[1175,472,1400,500])),
  ('parents','parent','Ses parents','fille de feu Mazurier Jean et de la défunte Agathe Parisé','Son père est en réalité Léonard ; « Jean » est le prénom de son grand-père.',z([1065,520,1590,560],[470,530,860,565])),
  ('mort','lieu','La mort','le vingt-six de ce mois, à huit heures du soir, au lieu de Puimaury','',z([455,640,1320,690]))],
 ["L’an 1851 et le {date|vingt-sept du mois de décembre, à huit heures du matin}, par-devant nous Jean Duchez, maire de Saint-Dizier-les-Domaines, sont comparus les sieurs {voisins|Lauzanne et Lacoste Jean, cultivateurs, voisins de la décédée}, lesquels nous ont déclaré que {anne|Mazurier Anne, âgée de soixante-six ans, profession de fille}, domiciliée à Puimaury, {parents|fille de feu Mazurier Jean et de la défunte Agathe Parisé}, est décédée {mort|le vingt-six de ce mois, à huit heures du soir, au lieu de Puimaury}."],
 cote=CR+'Saint-Dizier-les-Domaines, 4E209/9, vue 199, acte n° 18',
 apports=[['Lu','La date, l’âge et les parents.'],['Écart','Le père est nommé « Jean » au lieu de Léonard.']])

i='deces-jean-baptiste-mazurier-1854';z=Z(1060,480,840)
page(i,i,f(i),"Février 1854 : le grand-oncle qui a déclaré la naissance d’Anne",[1065,485,1895,875],
 "Jean-Baptiste Mazurier, maçon devenu cultivateur, meurt au Theil. En 1828, c’est lui qui avait déclaré la naissance d’Anne, la fille de sa sœur.",
 [('date','lieu','La date','vingt-deux du mois de février, à neuf heures du matin','',z([955,60,1580,100],[455,115,800,150])),
  ('voisins','temoin','Les voisins','Philippon Jean Baptiste, quarante et un ans, et Vaury Silvain, cinquante-quatre ans, cultivateurs au Theil','',z([1225,195,1575,235],[455,232,1575,305])),
  ('jb','epoux','Le défunt','Mazurier Jean Baptiste, époux de feue Rapinat Marie, né à Puy-Maury, âgé de soixante-douze ans, cultivateur','Sa femme était une Rapinat : la famille Mazurier avait déjà croisé la famille Rapinat une génération plus tôt.',z([795,322,1575,358],[455,365,1575,410],[455,412,1570,450])),
  ('parents','parent','Ses parents','fils de feu Léonard Mazurier et de feue Guette Parisée','« Guette » est le diminutif d’Agathe.',z([1055,445,1590,478],[455,485,1040,525])),
  ('mort','lieu','La mort','au Theil, le vingt et un du présent mois, à huit heures du soir','',z([1210,495,1590,525],[455,540,900,575]))],
 ["L’an 1854, le {date|vingt-deux du mois de février, à neuf heures du matin}, par-devant Jean Duchez, maire de Saint-Dizier-les-Domaines, sont comparus les sieurs {voisins|Philippon Jean Baptiste et Vaury Silvain, cultivateurs au Theil}, lesquels ont déclaré que {jb|Mazurier Jean Baptiste, époux de feue Rapinat Marie, né à Puy-Maury, âgé de soixante-douze ans, cultivateur}, {parents|fils de feu Léonard Mazurier et de feue Guette Parisée}, est décédé {mort|au Theil, le vingt et un du présent mois, à huit heures du soir}."],
 cote=CR+'Saint-Dizier-les-Domaines, 4E209/10, vue 189, acte n° 1',
 apports=[['Lu','La date, l’âge, sa femme et ses parents.'],['Recoupé','Né en 1783 (baptême), il avait en réalité soixante-dix ans.']])

i='naissance-marie-mazurier-1799';z=Z(390,790,620)
page(i,i,f(i),"3 avril 1799 : la naissance de Marie Mazurier",[395,800,1010,1220],
 "Le 14 germinal an VII, un maçon de Puymaury présente sa fille à l’agent municipal. Personne ne sait signer.",
 [('date','lieu','La date','quatorze germinal, l’an sept de la République','C’est le 3 avril 1799.',z([525,95,1150,140],[1170,95,1460,135])),
  ('pere','parent','Le père','Léonard Mazurier, demeurant à Puimori','Le curé ou l’agent écrit « Mazurié ».',z([360,240,1000,285],[375,385,1000,440])),
  ('temoins','temoin','Les témoins','Jean Duché et Marie Larigaudie','',z([320,435,1350,475],[120,480,420,515])),
  ('enfant','epoux','L’enfant','un enfant femelle, né le quatorze germinal à huit heures du matin, nommé Marie Mazurié','Elle sera la mère d’Anne Mazurier, la mère d’Anne Guillot.',z([1105,520,1460,555],[120,560,1150,600],[120,600,940,640],[130,640,880,680])),
  ('parents','parent','Les parents','fille de Léonard Mazurié et d’Agathe Parisé','',z([950,640,1420,680],[120,690,1140,745]))],
 ["Aujourd’hui {date|quatorze germinal, l’an sept} de la République française, devant nous, agent municipal de Saint-Dizier-les-Domaines, est comparu {pere|Léonard Mazurier}, demeurant à Puimori, assisté de {temoins|Jean Duché et Marie Larigaudie}, qui nous a présenté {enfant|un enfant femelle né le quatorze germinal à huit heures du matin, nommé Marie Mazurié}, {parents|fille de Léonard Mazurié et d’Agathe Parisé}."],
 cote=CR+'Saint-Dizier-les-Domaines, 4E209/4, vue 33',
 apports=[['Très probable','C’est la Marie Mazurier qui sera la mère d’Anne : même hameau, et son frère Jean-Baptiste déclare la naissance d’Anne en 1828.']])

i='naissance-anne-mazurier-1828';z=Z(990,570,960)
page(i,i,f(i),"Mai 1828 : Anne, enfant naturelle",[995,575,1945,1135],
 "C’est le frère de la mère, Jean-Baptiste, qui va déclarer l’enfant. Le père est « inconnu ».",
 [('date','lieu','La date','le dixième jour du mois de mai 1828, à neuf heures du matin','',z([330,75,1540,130],[255,140,1015,185])),
  ('oncle','parent','Le déclarant','Jean-Baptiste Mazurier, âgé de quarante et un ans, maçon, demeurant au lieu du Theil','Le frère de Marie.',z([255,320,1540,370],[255,385,1540,430])),
  ('enfant','epoux','L’enfant','un enfant du sexe féminin, née le jour d’hier à trois heures du soir','',z([255,455,1540,505],[255,515,620,560])),
  ('mere','parent','La mère','de Marie Mazurier, demeurant à Puimaury, et d’un père inconnu','L’enfant portera le nom de sa mère.',z([300,520,1480,570],[255,575,950,625])),
  ('prenom','epoux','Le prénom','Anne','',z([255,638,370,690]))],
 ["L’an mil huit cent vingt-huit, {date|le dixième jour du mois de mai, à neuf heures du matin}, […] a comparu {oncle|Jean-Baptiste Mazurier, âgé de quarante et un ans, maçon, demeurant au lieu du Theil}, lequel nous a présenté {enfant|un enfant du sexe féminin, née le jour d’hier à trois heures du soir}, {mere|de Marie Mazurier, demeurant à Puimaury, et d’un père inconnu}, et auquel il a déclaré vouloir donner le prénom d’{prenom|Anne}."],
 cote=CR+'Saint-Dizier-les-Domaines, 4E209/7, vue 31, acte n° 6',
 apports=[['Lu','La date, la mère, le déclarant.'],['Inconnu','Le père d’Anne.']])

i='naissance-jean-baptiste-mazurier-1783';z=Z(1085,945,850)
page(i,i,f(i),"Décembre 1783 : le baptême de Jean-Baptiste",[1090,950,1935,1235],
 "Le curé écrit « Mazouvier ». La marraine est la grande-tante de l’enfant.",
 [('date','lieu','La date','le vingt-huit décembre mil sept cent quatre-vingt-trois','',z([330,40,1560,120])),
  ('enfant','epoux','L’enfant','Jean Baptiste, né au village de Puymaury et baptisé le lendemain','',z([200,100,1560,185])),
  ('parents','parent','Les parents','fils légitime de Léonard Mazouvier, maçon, et d’Agathe Parizé','C’est le même couple que dans l’acte de mariage de 1782.',z([330,215,1560,280],[360,290,700,330])),
  ('parrains','temoin','Parrain et marraine','parrain maître Jean Baptiste Boyron, écolier ; marraine Anne Janeton, sa grande tante','L’écolier signe ; la marraine ne sait pas.',z([360,360,1560,440],[360,430,1560,500]))],
 ["Baptême : {date|le vingt-huit décembre mil sept cent quatre-vingt-trois}, {enfant|Jean Baptiste, né au village de Puymaury et baptisé le lendemain}, {parents|fils légitime de Léonard Mazouvier, maçon, et d’Agathe Parizé}, dont le {parrains|parrain a été maître Jean Baptiste Boyron, écolier, et la marraine Anne Janeton, sa grande tante}, qui n’a su signer."],
 cote=CR+'Saint-Dizier-les-Domaines, 151Edépôt/GG4, vue 40',
 apports=[['Lu','La date et les parents.'],['Lecture incertaine','Le nom de la marraine, Janeton ou Jameton.']])

i='naissance-marie-guitard-1800';z=Z(1090,600,670)
page(i,i,f(i),"13 avril 1800 : la naissance de Marie Guitard",[1095,605,1765,1075],
 "Le 24 germinal an VIII, des voisins de Rizat vont déclarer la petite Marie à Ladapeyre.",
 [('date','lieu','La date','vingt-quatre germinal, l’an huit de la République ; née la veille à quatre heures du soir','',z([430,75,1040,125],[1180,95,1420,140],[740,495,900,545],[100,555,780,600])),
  ('lieu','lieu','Le village','au lieu de Rizat, commune de Ladapeyre','',z([1120,455,1555,510],[930,600,1140,640])),
  ('enfant','epoux','L’enfant','une fille, nommée Marie Guittard','',z([1110,535,1520,570],[380,625,790,675])),
  ('parents','parent','Les parents','fille de Jean Guittard et de Jeanne Simonet','En 1825, l’acte de mariage appellera le père « Pierre ».',z([980,640,1560,690],[100,700,500,750]))],
 ["Aujourd’hui {date|vingt-quatre germinal, l’an huit}, devant nous, agent municipal de Ladapeyre, sont comparus des cultivateurs de Rizat, qui nous ont présenté {enfant|une fille}, née la veille à quatre heures du soir {lieu|au lieu de Rizat, commune de Ladapeyre}, nommée Marie Guittard, {parents|fille de Jean Guittard et de Jeanne Simonet}."],
 cote=CR+'Ladapeyre, 4E122/3, vue 155',
 apports=[['Lu','La date, le village et les parents.'],['Écart','Le père est « Jean » ici et « Pierre » en 1825.']])

i='mariage-mazurier-parise-1782';z=Z(180,450,950,1400)
page(i,i,f(i,2),"Février 1782 : un maçon mineur épouse une fille de Puymaury",[185,455,1135,1300],
 "Léonard Mazurier, originaire du Bost à Genouillac, est mineur : son futur beau-père est aussi son curateur. L’acte donne quatre parents qu’aucun autre papier ne nommait.",
 [('date','lieu','La publication des bans','Semblables publications faites aussi régulièrement tant icy qu’à Genouilhac','La date est celle de l’acte qui précède : le 4 février 1782.',z([350,75,1375,122],[350,130,1375,175])),
  ('leonard','epoux','Le marié','Léonard Mazouvier, fils mineur de défunt Jean Mazouvier, manœuvre, et de défunte Françoise Robin, du village du Bost, paroisse de Genouillac','Orphelin de ses deux parents.',z([750,230,1375,272],[350,278,1375,322],[350,330,1375,372],[350,385,720,420])),
  ('curateur','parent','Son curateur','le dit futur procédant sous l’autorité de Silvain Parizé, son curateur','Un curateur représente un mineur orphelin : ici, le père de la mariée.',z([720,382,1375,422],[350,430,950,470])),
  ('agathe','epoux','La mariée','Agathe Parizé, fille de Silvain Parizé, aussi manœuvre, et de défunte Jeanne Janicot, du village de Puymory','',z([950,432,1375,470],[350,478,1375,520],[350,528,1375,565])),
  ('temoins','temoin','Les témoins','Jean et autre Jean de Lacoste, et les parents et amis des deux','Deux des témoins signent.',z([750,842,1375,890],[350,892,1375,948])),
  ('signe','temoin','Les signatures','De Lacoste, de Baibet','Les époux ne savent pas signer.',z([780,1035,1375,1080],[750,1125,1200,1170]))],
 ["[…] {date|Semblables publications faites aussi régulièrement tant icy qu’à Genouilhac}, ainsi que j’ai vu par le certificat du sieur vicaire, sur le mariage à contracter entre {leonard|Léonard Mazouvier, fils mineur de défunt Jean Mazouvier, manœuvre, et de défunte Françoise Robin, du village du Bost, paroisse de Genouillac}, {curateur|le dit futur procédant sous l’autorité de Silvain Parizé, son curateur}, avec {agathe|Agathe Parizé, fille de Silvain Parizé, aussi manœuvre, et de défunte Jeanne Janicot, du village de Puymory}. […] je les ai solennellement conjoints en mariage […] en présence de {temoins|Jean et autre Jean de Lacoste […] et de plusieurs autres parents et amis}. {signe|De Lacoste, de Baibet}."],
 cote=CR+'Saint-Dizier-les-Domaines, 151Edépôt/GG4, vues 24 et 25',
 apports=[['Lu','Les mariés, leurs quatre parents et le curateur.'],['Recoupé','Le couple a des enfants en 1783 (Jean-Baptiste) et 1799 (Marie).']])

# ---------- Puy-Maury : les recensements
_m,q1,q2=montage('Rapinat-recensement-1901-montage.jpg',[(f('recensement-1901-puy-maury-rapinat',1),(1060,1250,1930,1345)),(f('recensement-1901-puy-maury-rapinat',2),(140,250,1010,420))])
page('recensement-1901-puy-maury-rapinat','recensement-1901-puy-maury-rapinat',_m,"1901 : les Rapinat à Puy-Maury",[0,0,870,279],
 "Les deux premières lignes sont en bas d’une page, les quatre enfants en haut de la suivante. Les deux aînées sont parties : Antoinette s’est mariée en janvier.",
 [('parents','parent','Les parents','Rapinat Jean, 46 ans, chef de ménage, maçon ; Guillot Anne, 43 ans, sa femme','S. P. veut dire « sans profession ».',[q1(1270,1288,1870,1275,16),q1(1270,1325,1870,1312,16)]),
  ('enfants','epoux','Les quatre enfants au foyer','Félix 16 ans, maçon ; Julien 13 ans, maçon ; Mélanie 9 ans ; Antoine 7 ans','Deux garçons de moins de dix-sept ans sont déjà maçons.',[q2(345,285,900,278,16),q2(345,327,900,320,16),q2(345,368,900,361,16),q2(345,408,900,401,16)])],
 ["{parents|Rapinat Jean, 46 ans, maçon, chef de ménage, et Guillot Anne, 43 ans, sa femme}. {enfants|Rapinat Félix, 16 ans, fils, maçon ; Rapinat Julien, 13 ans, fils, maçon ; Rapinat Mélanie, 9 ans, fille ; Rapinat Antoine, 7 ans, fils}."],
 cote=CR+'Saint-Dizier-les-Domaines, recensement de 1901, 6 M 145-2, vues 203 et 204',
 apports=[['Lu','Les âges et les métiers de chacun.']],mots=[['S. P.','Sans profession.']])

page('recensement-1906-puy-maury-rapinat','recensement-1906-puy-maury-rapinat',f('recensement-1906-puy-maury-rapinat'),"1906 : la veille de la naissance d’Yvonne",[190,900,1000,1125],
 "Le recensement de 1906 note les années de naissance. Yvonne naîtra en juillet, après le passage de l’agent.",
 [('parents','parent','Les parents','Rapinat Jean, 1854, chef, maçon ; Guillot Annette, 1859, femme','',[[460,915,940,955],[460,958,940,995]]),
  ('enfants','epoux','Les quatre enfants','Félix 1885, maçon ; Julien 1887, maçon ; Antoine 1893 ; Mélanie 1889','',[[460,997,940,1035],[460,1032,940,1070],[460,1062,940,1100],[460,1095,940,1125]])],
 ["{parents|Rapinat Jean, né en 1854, chef, maçon ; Guillot Annette, née en 1859, femme}. {enfants|Rapinat Félix, 1885, fils, maçon ; Rapinat Julien, 1887, fils ; Rapinat Antoine, 1893, fils ; Rapinat Mélanie, 1889, fille}."],
 cote=CR+'Saint-Dizier-les-Domaines, recensement de 1906, 6 M 158-2, vue 224',
 apports=[['Lu','Les années de naissance, qui concordent avec les actes.']])

_m,q1,q2=montage('Rapinat-recensement-1911-montage.jpg',[(f('recensement-1911-puy-maury-rapinat',1),(1030,1150,1800,1200)),(f('recensement-1911-puy-maury-rapinat',2),(260,210,1000,445))])
page('recensement-1911-puy-maury-rapinat','recensement-1911-puy-maury-rapinat',_m,"1911 : huit à la maison",[0,0,770,299],
 "Le père est au bas de la page précédente. Yvonne a quatre ans, Céline est revenue au foyer.",
 [('pere','parent','Le père','Rapinat Jean, 1854, né à Châtelus, chef, néant','« Néant » : aucun métier n’est noté.',[q1(1240,1170,1750,1183,18)]),
  ('mere','parent','La mère','Rapinat Anne, 1856, née à Saint-Dizier, femme','L’agent lui donne le nom de son mari et se trompe de trois ans : Anne est née en 1859.',[q2(425,234,990,230,16)]),
  ('enfants','epoux','Les enfants','Félix 25 ans, Julien 23 ans, Mélanie 21 ans, Alphonse 17 ans, Yvonne, 1907','Antoine est noté « Alphonse », Yvonne née « 1907 » au lieu de 1906.',[q2(425,262,990,257,16),q2(425,293,990,289,16),q2(425,330,990,324,16),q2(425,360,990,355,16),q2(425,393,990,388,16)]),
  ('celine','doute','Céline','Danton Céline, 27 ans, « bru »','Céline est leur fille aînée, pas leur belle-fille.',[q2(425,425,990,420,16)])],
 ["{pere|Rapinat Jean, né en 1854 à Châtelus, chef}. {mere|Rapinat Anne, 1856, née à Saint-Dizier, femme}. {enfants|Rapinat Félix, 25 ans, maçon ; Rapinat Julien, 23 ans ; Rapinat Mélanie, 21 ans, fille ; Rapinat Alphonse, 17 ans, maçon ; Rapinat Yvonne, 1907, fille}. {celine|Danton Céline, 27 ans, notée « bru »}."],
 cote=CR+'Saint-Dizier-les-Domaines, recensement de 1911, 6 M 171-2, vues 216 et 217',
 apports=[['Lu','La composition du foyer.'],['Écart','Céline est notée « bru » et non « fille ».']])

# ---------- Le Batteix : les recensements
i='recensement-1872-le-batteix-rapinat';z=Z(1000,280,890,1400)
page(i,i,f(i),"1872 : la maison de Silvestre",[1005,285,1890,640],
 "Au recensement de 1872 (classé 1871), Silvestre, né à Bétête, est noté « émigrant » : un maçon qui part travailler au loin une partie de l’année.",
 [('voisin','temoin','Le voisin','Apert Jean, maçon, 60 ans, et son fils Étienne','Un témoin à la naissance du petit Jean, en 1854.',[[1140,296,1850,332],[1140,334,1850,368]]),
  ('pere','parent','Le père','Rapinat Sylvestre, maçon, chef de ménage, marié, 46 ans, né à Bétête, émigrant','',[[1140,433,1850,470]]),
  ('mere','parent','La mère','Mégret Catherine, sa femme, 46 ans, née à Châtelus','',[[1140,474,1850,508]]),
  ('enfants','epoux','Les enfants','Jean 18 ans, maçon ; Marguerite 16 ans ; Jean 14 ans','La suite du foyer est au bas de la page.',[[1140,513,1850,548],[1140,552,1850,585],[1140,589,1850,622]])],
 ["{voisin|Apert Jean, 60 ans, maçon, et son fils Étienne, 33 ans, maçon}. {pere|Rapinat Sylvestre, maçon, chef de ménage, 46 ans, né à Bétête, émigrant} ; {mere|Mégret Catherine, sa femme, 46 ans, née à Châtelus}. {enfants|Rapinat Jean, 18 ans, maçon ; Marguerite, 16 ans ; Jean, 14 ans}."],
 cote=CR+'Châtelus-Malvaleix, recensement de 1872 (classé 1871), 6 M 63-2, vue 54',
 apports=[['Lu','Le foyer de Silvestre.'],['Recoupé','Le même couple qu’en 1866, où le père est écrit « Sylvain ».']])

i='recensement-1876-le-batteix-rapinat';z=Z(190,1120,810,1400)
page(i,i,f(i),"1876 : les fils grandissent",[195,1125,1000,1430],
 "Quatre ans plus tard, Silvain (Silvestre) et Catherine ont encore quatre enfants à la maison. Deux fils s’appellent Jean.",
 [('pere','parent','Le père','Rapinat Silvain, maçon, chef de ménage','',[b(280,1130,880,1118,16)]),
  ('mere','parent','La mère','Mégret Catherine, sa femme, 50 ans, née à Châtelus','',[b(280,1165,900,1153,16)]),
  ('enfants','epoux','Les enfants','Jean 22 ans, Jean 18 ans, Pierre 14 ans, Marie 12 ans','',[b(280,1203,900,1190,16),b(280,1238,900,1225,16),b(280,1272,900,1259,16),b(280,1307,900,1294,16)])],
 ["{pere|Rapinat Silvain, maçon, chef de ménage} ; {mere|Mégret Catherine, sa femme, 50 ans, née à Châtelus}. {enfants|Rapinat Jean, leur fils, 22 ans ; Jean, 18 ans ; Pierre, 14 ans ; Marie, 12 ans, leur fille}."],
 cote=CR+'Châtelus-Malvaleix, recensement de 1876, 6 M 78-2, vue 61',
 apports=[['Lu','Les âges des enfants.']])

i='recensement-1886-le-batteix-faroche';z=Z(90,520,840,1400)
page(i,i,f(i),"1886 : Marguerite et Jean Faroche au Batteix",[95,590,900,790],
 "Silvestre est mort en 1882. Sa fille Marguerite vit au Batteix avec son mari, maçon, et leurs deux petits garçons.",
 [('mari','parent','Le mari','Faroche Jean, 28 ans, maçon, chef de ménage','Il sera l’oncle témoin au mariage de Céline, en 1901.',[b(355,645,830,610,17)]),
  ('femme','parent','Marguerite','Rapinat Marguerite, 29 ans, sa femme','La sœur de Jean, née vers 1856.',[b(355,686,830,652,17)]),
  ('enfants','epoux','Les deux garçons','Jean, 3 ans ; Silvain, 11 mois','',[b(355,725,830,690,17),b(355,765,830,730,17)])],
 ["{mari|Faroche Jean, 28 ans, maçon, chef de ménage}. {femme|Rapinat Marguerite, 29 ans, sa femme}. {enfants|Faroche Jean, 3 ans, fils ; Faroche Silvain, 11 mois, fils}."],
 cote=CR+'Châtelus-Malvaleix, recensement de 1886, 6 M 105-2, vue 61',
 apports=[['Lu','Le foyer de Marguerite Rapinat.']])

# ---------- Les fiches militaires
def T(k):return lambda *zs:[[int(a*k),int(c*k),int(d*k),int(e*k)] for a,c,d,e in zs]
i='registre-matricule-jean-rapinat-1854';t=T(1680/770)
page(i,i,f(i),"Classe 1874 : Jean Rapinat au conseil de révision",[390,1525,1550,2080],
 "La première page : son état civil et son portrait physique. Il n’y a ni photo ni dessin, mais les mots de l’agent donnent un visage.",
 [('nom','epoux','Jean Rapinat','Rapinat Jean, né le 5 septembre 1854 à Châtelus, fils de Silvain et de Mégret Catherine, maçon','L’agent écrit « Silvain » pour Silvestre, et le 6 septembre au lieu du 5.',t([180,695,400,740],[180,740,400,765],[180,765,400,830])),
  ('taille','lieu','La taille et le métier','1 m 59, maçon','Il était de petite taille.',t([405,740,470,760],[405,795,470,815])),
  ('portrait','doute','Le portrait','Cheveux et sourcils châtains, yeux roux, front ordinaire, nez et bouche moyens, menton rond, visage ovale','Degré d’instruction « 0 » : à vingt ans il ne savait pas lire. En 1880, il signe l’acte de naissance de son fils.',t([180,830,400,895],[405,840,470,860])),
  ('service','parent','La décision','Propre au service','',t([472,790,570,815]))],
 ["{nom|Rapinat Jean, né le 6 septembre 1854 à Châtelus, fils de Silvain et de Mégret Catherine}. {taille|1 m 59, maçon}. {portrait|Cheveux et sourcils châtains, yeux roux, front ordinaire, nez moyen, bouche moyenne, menton rond, visage ovale ; instruction : 0}. {service|Propre au service}."],
 cote=CR+'Guéret, registre matricule 1 R 369, matricule 424, vue 171',
 apports=[['Lu','Sa taille, sa description et son métier.'],['Écart','Naissance écrite au 6 septembre ; l’acte dit le 5.']])

i='registre-matricule-jean-rapinat-1887-frere-yvonne';t=T(1714/786)
page(i,i,f(i),"Jean Rapinat : la fiche s’arrête le 15 mai 1915",[195,0,1600,2150],
 "De son enrôlement en 1908 au jugement de 1921. La mention « Décédé » est ajoutée dans la case du régiment.",
 [('nom','epoux','Le soldat','Rapinat Jean, né le 4 juillet 1887 à La Cellette, fils de Jean et de Guillot Anne, maçon, numéro 354','',t([95,15,480,70],[95,70,480,110],[95,150,480,260])),
  ('portrait','doute','Le portrait','Cheveux et sourcils châtains, yeux bruns, front ordinaire, menton rond, visage ovale, taille 1 m 61','',t([490,150,715,270])),
  ('avant','lieu','Le service avant la guerre','Incorporé au 28e bataillon de chasseurs à pied le 8 octobre 1908 ; chasseur de 1re classe en 1910','',t([90,405,470,450],[90,450,470,485])),
  ('guerre','parent','La guerre','Rappelé le 1er août 1914, dirigé sur le 7e régiment d’infanterie coloniale','',t([90,485,470,530])),
  ('disparu','epoux','Le 15 mai 1915','Disparu le 15 mai 1915 à Ville-sur-Tourbe ; décès fixé par jugement du 8 juillet 1921, transcrit à Saint-Dizier le 21 juillet','',t([90,532,470,610])),
  ('domiciles','lieu','Ses derniers domiciles','Saint-Mandé, puis Montreuil-sous-Bois, 121 rue Marceau (1914)','Il travaillait comme maçon près de Paris.',t([478,660,720,750])),
  ('campagne','parent','La campagne','Contre l’Allemagne, du 4 août 1914 au 15 mai 1915','',t([90,800,275,850]))],
 ["{nom|Rapinat Jean, né le 4 juillet 1887 à La Cellette, fils de Jean et de Guillot Anne, maçon, matricule 354}. {portrait|Cheveux châtains, yeux bruns, taille 1 m 61}. {avant|Incorporé au 28e bataillon de chasseurs à pied le 8 octobre 1908, 1re classe en 1910}. {guerre|Rappelé en août 1914 et dirigé sur le 7e régiment d’infanterie coloniale}. {disparu|Disparu le 15 mai 1915 à Ville-sur-Tourbe ; décès fixé par jugement du 8 juillet 1921}. {domiciles|Saint-Mandé, puis Montreuil, 121 rue Marceau}. {campagne|Campagne contre l’Allemagne du 4 août 1914 au 15 mai 1915}."],
 cote=CR+'Guéret, registre matricule 1 R 527, matricule 354',
 apports=[['Lu','Le service, la disparition et les domiciles.'],['Nouveau','En 1914, il habitait 121 rue Marceau à Montreuil.']])

i='registre-matricule-felix-rapinat-frere-yvonne';t=T(1585/726)
page(i,i,f(i),"Félix Rapinat : une bronchite de guerre, une pension",[0,0,1585,2400],
 "Rappelé en 1914, évacué en 1915, réformé, puis repris dans l’industrie de guerre. La bande de papier collée raconte sa maladie.",
 [('nom','epoux','Le soldat','Rapinat Félix, né le 27 juin 1885 à La Cellette, fils de Jean et de Guillot Anne, maçon, matricule 936','',t([100,15,440,75],[65,70,440,130],[65,130,440,265])),
  ('service','lieu','Avant la guerre','Incorporé au 78e régiment d’infanterie le 9 octobre 1906 ; certificat de bonne conduite','Classé « soutien de famille ».',t([95,285,440,330],[95,355,440,470])),
  ('evacue','parent','1915 : la bronchite','Aux armées le 14 octobre 1914, évacué le 20 mars 1915 pour bronchite, réformé temporairement','',t([100,580,420,660])),
  ('atelier','temoin','Vincennes','Service auxiliaire en 1917, détaché à l’atelier de fabrication de Vincennes ; démobilisé le 11 mars 1919','',t([100,700,420,870])),
  ('pension','doute','La pension','Réformé n°1, puis pension de 30 % pour séquelles aux poumons, permanente en 1931','',t([100,870,420,960],[100,960,420,1010])),
  ('adresses','lieu','Ses adresses','22 rue Dupleix (1910), 10 rue Defrance à Vincennes (1912), 5 rue des Laitières (1914), Saint-Mandé, 196 rue de Fontenay (1917), Villiers, commune de Noiseau (1931)','La dernière adresse est écrite au crayon.',t([430,550,640,700],[430,700,640,770]))],
 ["{nom|Rapinat Félix, né le 27 juin 1885 à La Cellette, fils de Jean et de Guillot Anne, maçon}. {service|Au 78e régiment d’infanterie de 1906 à 1908, soutien de famille}. {evacue|Aux armées le 14 octobre 1914, évacué le 20 mars 1915 pour bronchite, réformé temporairement}. {atelier|Classé dans le service auxiliaire en 1917, à l’atelier de fabrication de Vincennes, démobilisé le 11 mars 1919}. {pension|Réformé n°1, pension pour les poumons, permanente en 1931}. {adresses|Domiciles successifs à Paris, Vincennes, Saint-Mandé, puis Noiseau}."],
 cote=CR+'Guéret, registre matricule 1 R 514, matricule 936',
 apports=[['Lu','Le service, la maladie et les adresses.'],['Nouveau','En 1931, il vivait à Villiers, commune de Noiseau (Seine-et-Oise).']])

i='registre-matricule-antoine-rapinat-frere-yvonne'
page(i,i,f(i),"Antoine Rapinat : la fiche d’un soldat de métier",[0,0,939,1360],
 "Ouverte à vingt ans, la fiche suit Antoine jusqu’à sa retraite militaire. Ici : l’état civil, le portrait et ses premières années. Ses blessures sont racontées dans les histoires.",
 [('nom','epoux','Le soldat','Rapinat Antoine, né le 10 octobre 1893 à Saint-Dizier-les-Domaines, fils de Jean et de Guillot Anne, matricule 801','Il se dit « résidant à Pecquigny », dans la Somme, et la profession de maçon est rayée.',[[55,50,560,100],[55,165,540,295]]),
  ('portrait','doute','Le portrait','Cheveux châtains, yeux marron clair, front moyen, nez moyen, visage ovale, taille 1 m 70','Onze centimètres de plus que son père.',[[550,173,850,330]]),
  ('soutien','lieu','Soutien de famille','Inscrit comme « soutien de famille » le 11 novembre 1913','La dispense aurait permis de le garder près des siens ; la guerre en décide autrement.',[[55,382,540,455]]),
  ('regiments','parent','Les régiments','Incorporé le 28 septembre 1913, passé au 121e d’infanterie, puis au 4e tirailleurs algériens','',[[42,506,540,556],[550,442,790,545]]),
  ('blessures','temoin','Les quatre blessures','Sarrebourg 1914, Ypres 1914, Aubérive 1917, Ambleny 1918','Racontées en détail dans les histoires.',[[40,1013,640,1340]])],
 ["{nom|Rapinat Antoine, né le 10 octobre 1893 à Saint-Dizier-les-Domaines, fils de Jean et de Guillot Anne ; matricule 801}. {portrait|Cheveux châtains, yeux marron clair, front et nez moyens, visage ovale, taille 1 m 70}. {soutien|Classé soutien de famille le 11 novembre 1913}. {regiments|Incorporé le 28 septembre 1913, passé au 121e régiment d’infanterie, puis au 4e tirailleurs algériens}. {blessures|Blessé à Sarrebourg, à Ypres, à Aubérive et à Ambleny}."],
 cote=CR+'Guéret, registre matricule 1 R 572, matricule 801',
 apports=[['Lu','L’état civil, le portrait, les régiments et les blessures.'],['Recoupé','Les blessures concordent avec son dossier de Légion d’honneur.']])

i='legion-honneur-antoine-rapinat-page13-lettre-grande-chancell';t=T(1154/878)
page(i,i,f(i),"Novembre 1961 : la lettre du Grand Chancelier",[0,0,1154,1445],
 "La grande chancellerie écrit à Antoine, qui a soixante-huit ans : sa réception dans la Légion d’honneur est enregistrée.",
 [('date','lieu','La date','Paris, le 18 novembre 1961','',t([510,115,720,140])),
  ('recu','epoux','La réception','Le procès-verbal attestant votre réception dans l’Ordre National vient de me parvenir','',t([270,380,790,410])),
  ('traitement','parent','Le traitement','Il doit rendre le livret de sa Médaille militaire : les deux traitements ne sont pas cumulables','Le décret date de 1852.',t([270,430,790,585])),
  ('nom','epoux','Le destinataire','M. Antoine Rapinat','Ajouté à la main.',t([55,935,310,975]))],
 ["{date|Paris, le 18 novembre 1961}. Monsieur, {recu|le procès-verbal attestant votre réception dans l’Ordre National vient de me parvenir}. {traitement|Afin de me permettre d’établir à votre nom un titre de paiement du traitement de Chevalier, je vous prie de m’adresser le livret à coupons de votre traitement de Médaillé Militaire : les deux traitements ne sont pas cumulables}. {nom|M. Antoine Rapinat}."],
 cote='Archives nationales, base Léonore, dossier de Légion d’honneur',
 apports=[['Lu','La date et le contenu de la lettre.']])

i='legion-honneur-antoine-rapinat-page09-renseignements';t=T(1154/878)
page(i,i,f(i),"Ses services résumés en quelques chiffres",[0,0,1154,1449],
 "Pour proposer Antoine à la Légion d’honneur, l’armée remplit un formulaire : il y a passé près de trente ans.",
 [('nom','epoux','Antoine Rapinat','Rapinat Antoine, né le 10 octobre 1893 à Saint-Dizier-les-Domaines (Creuse)','La date est écrite « 10.10.93 ».',t([230,308,780,358])),
  ('domicile','lieu','Il vit à Pons','Pons, Charente-Maritime','',t([280,372,620,390])),
  ('grade','parent','Son grade','Sergent, infanterie de marine, classe 1913, recrutement de Guéret','',t([260,430,640,485],[440,555,530,605])),
  ('duree','doute','Quarante ans de services et campagnes','Services 29 ans 8 mois ; campagnes 11 ans 2 mois 2 jours ; total 40 ans 10 mois 2 jours','Les campagnes comptent en plus : une année de guerre vaut davantage qu’une année de caserne.',t([415,710,620,730],[430,825,610,845],[365,885,620,905]))],
 ["{nom|Nom et prénoms : Rapinat Antoine, né le 10 octobre 1893 à Saint-Dizier-les-Domaines, Creuse}. {domicile|Domicile : Pons, Charente-Maritime}. {grade|Sergent, infanterie de marine, classe 1913, recrutement de Guéret}. {duree|Durée des services militaires : 29 ans 8 mois ; des campagnes : 11 ans 2 mois 2 jours ; total : 40 ans 10 mois 2 jours}."],
 cote='Archives nationales, base Léonore, dossier de Légion d’honneur',
 apports=[['Lu','Sa résidence et la durée de ses services.']])

i='legion-honneur-antoine-rapinat-page11-etat-nominatif';t=T(1154/878)
page(i,i,f(i),"1960 : le casier judiciaire du candidat",[0,0,1154,1449],
 "Avant de décorer un homme, le ministère demande au tribunal son casier. Le tampon répond « néant » : rien à signaler.",
 [('neant','epoux','Casier vierge','Bulletin n° 2 : néant','Le 20 décembre 1960.',t([540,200,800,235])),
  ('candidat','parent','La demande','Candidat à la Légion d’honneur, né le 10 octobre 1893 à Saint-Dizier-les-Domaines','',t([120,600,495,700],[495,590,660,695])),
  ('parents','parent','Ses parents','Jean et Guillot Anne','',t([660,590,800,645])),
  ('dates','lieu','Les tampons','Paris, 15 décembre 1960 ; retour de Guéret le 20 décembre 1960','',t([150,785,370,850],[470,815,800,850]))],
 ["{neant|Bulletin n° 2 : néant}. {candidat|Candidat à la Légion d’honneur : Rapinat Antoine, né le 10 octobre 1893 à Saint-Dizier-les-Domaines (Creuse)}, {parents|fils de Jean et d’Anne Guillot}. {dates|Envoyé le 15 décembre 1960, retourné de Guéret le 20 décembre}."],
 cote='Archives nationales, base Léonore, dossier de Légion d’honneur',
 apports=[['Lu','La demande et le résultat.']])

i='legion-honneur-antoine-rapinat-page03-extrait-acte-de-deces'
page(i,i,f(i),"1974 : la mort d’Antoine à Pons",[0,0,1154,952],
 "Dernière pièce de son dossier. Elle apprend un mariage qu’aucun autre document de l’arbre ne montre.",
 [('mort','lieu','La mort','Onze novembre mil neuf cent soixante-quatorze, à cinq heures, 60 rue Émile Combes à Pons','Il est mort un 11 novembre, anniversaire de l’armistice.',[[238,282,1070,385]]),
  ('antoine','epoux','Le défunt','Antoine Rapinat, retraité militaire, né à Saint-Dizier-les-Domaines le 10 octobre 1893','',[[238,362,1070,470]]),
  ('parents','parent','Ses parents','fils de Jean Rapinat et d’Anne Guillot, époux décédés','',[[238,580,900,605]]),
  ('femme','epoux','Sa femme','Veuf de Marie Louise Henriette Drouillard','Antoine s’était donc marié. L’acte de ce mariage reste à trouver.',[[265,620,910,645]])],
 ["{mort|Le 11 novembre 1974, à cinq heures, au n° 60 rue Émile Combes, Pons}, est décédé {antoine|Antoine Rapinat, retraité militaire, né à Saint-Dizier-les-Domaines le 10 octobre 1893}, {parents|fils de Jean Rapinat et d’Anne Guillot}, {femme|veuf de Marie Louise Henriette Drouillard}."],
 cote='Archives nationales, base Léonore, dossier de Légion d’honneur ; mairie de Pons, acte n° 40 de 1974',
 apports=[['Lu','La date, l’adresse et les parents.'],['Nouveau','Antoine était veuf de Marie Louise Henriette Drouillard.']])

i='certificat-deces-antoine-rapinat';t=T(1154/798)
page(i,i,f(i),"1975 : la Trésorerie clôt le traitement",[0,0,1154,1590],
 "La Trésorerie générale de la Charente-Maritime avertit la grande chancellerie : le traitement de chevalier s’arrête.",
 [('pension','parent','Le traitement','Traitement de chevalier de la Légion d’honneur, numéro d’inscription 4868','',t([190,365,710,400],[190,420,710,440])),
  ('nom','epoux','Antoine Rapinat','Rapinat Antoine, né le 10 octobre 1893 à Saint-Dizier-les-Domaines (Creuse)','',t([190,437,660,520])),
  ('mort','lieu','La mort','décédé à Pons (17) le 11 novembre 1974','',t([190,645,640,690]))],
 ["{pension|Pension : traitement de chevalier de la Légion d’honneur, numéro d’inscription 4868}, au nom de {nom|M. Rapinat Antoine, né le 10 octobre 1893 à Saint-Dizier-les-Domaines (Creuse)}. Le Trésorier-Payeur certifie que le titulaire est {mort|décédé à Pons (17) le 11 novembre 1974}."],
 cote='Archives nationales, base Léonore, dossier de Légion d’honneur',
 apports=[['Lu','La date et le lieu de la mort.']])

i='bulletin-naissance-antoine-rapinat'
page(i,i,f(i),"1961 : la mairie recopie sa naissance",[0,0,1154,777],
 "Pour son dossier, la mairie de Saint-Dizier recopie en 1961 l’acte de 1893.",
 [('naissance','epoux','L’enfant','Le dix octobre mil huit cent quatre-vingt-treize est né en cette commune Rapinat Antoine','',[[390,240,1070,345]]),
  ('parents','parent','Les parents','de Rapinat Jean, maçon, âgé de trente-neuf ans, et de Anne Guillot, son épouse, âgée de trente-cinq ans, domiciliés à Puy-Maury','',[[385,365,1100,475]]),
  ('delivre','lieu','La copie','En mairie, le vingt-neuf juillet mil neuf cent soixante et un','',[[430,515,1100,555]])],
 ["{naissance|Le dix octobre mil huit cent quatre-vingt-treize est né en cette commune Rapinat Antoine}, {parents|de Rapinat Jean, maçon, âgé de trente-neuf ans, et de Anne Guillot, son épouse, âgée de trente-cinq ans, domiciliés ensemble à Puy-Maury en cette commune}. {delivre|En mairie, le vingt-neuf juillet 1961}."],
 cote='Archives nationales, base Léonore, dossier de Légion d’honneur',
 apports=[['Lu','Sa naissance et ses parents.']])

i='dossier-legion-honneur-antoine-rapinat-autres-pages'
_m,q1,q2=montage('Rapinat-legion-dossier-montage.jpg',[(f(i,1),(0,50,1154,1480)),(f(i,3),(0,60,1154,1560))])
_p=lambda x0,y0,x1,y1:[x0,y0-50,x1,y1-50]            # couverture
_t=lambda x0,y0,x1,y1:[x0,y0+1384,x1,y1+1384]         # titre de traitement
page(i,i,_m,"1961 : la couverture du dossier et le titre de paiement",[0,0,1154,2944],
 "En haut, la couverture du dossier. En bas, le titre qui permet à Antoine de toucher son traitement à la perception de Pons. Il y signe lui-même, à 68 ans.",
 [('nom','epoux','Antoine Rapinat','Nom : Rapinat ; prénoms : Antoine ; né le 10 octobre 1893 à Saint-Dizier-les-Domaines (Creuse)','',[_p(390,125,1090,390)]),
  ('decret','parent','La Légion d’honneur','Chevalier : décret du 7 juillet 1961, Journal officiel du 11 ; ministère des Armées, 5 titres de guerre ; sergent d’infanterie de marine, à Pons','',[_p(200,495,1035,650)]),
  ('mort','lieu','La mort','DCD le 11-11-74','Ajouté en rouge après sa mort, pour fermer le dossier.',[_p(715,1305,1085,1375)]),
  ('signature','epoux','Sa signature','A. Rapinat','',[_t(620,420,1030,520)]),
  ('residence','lieu','Il habite Pons','Résidence : Pons (Charente-Maritime)','',[_t(185,410,420,515)]),
  ('somme','parent','Ce que cela rapporte','10 nouveaux francs par an à partir du 1er janvier 1962, puis 20 à partir de 1964','',[_t(430,825,1010,920)]),
  ('medaille','temoin','Il avait déjà la Médaille militaire','Était titulaire du traitement de M.M. n° 165.317','',[_t(185,1010,385,1200)])],
 ["Couverture : {nom|Rapinat Antoine, né le 10 octobre 1893 à Saint-Dizier-les-Domaines, Creuse}. {decret|Chevalier : décret du 7 juillet 1961 ; ministère des Armées, 5 titres de guerre ; sergent d’infanterie de marine, Pons, Charente-Maritime}. {mort|DCD le 11-11-74}.",
  "Titre de traitement : {signature|A. Rapinat}. {residence|Résidence : Pons, Charente-Maritime}. {somme|Somme annuelle : 10 NF ; 20,00 à compter du 1-1-64}. {medaille|Était titulaire du traitement de Médaille militaire n° 165.317}."],
 cote='Archives nationales, base Léonore, dossier de Légion d’honneur',
 apports=[['Lu','Sa signature, sa résidence et son numéro de Médaille militaire.']])

i='journal-7e-colonial-1915-05-16'
_m,q1,q2=montage('Rapinat-journal-7e-1915-montage.jpg',[(f(i,1),(1000,740,2000,1260)),(f(i,2),(0,130,1050,500))])
page(i,i,_m,"Le lendemain : ce que les mines ont fait",[0,0,1050,904],
 "Après la reprise des tranchées, le colonel refait le récit du 15 mai avec ce qu’il a appris des prisonniers et en inspectant les lieux.",
 [('mines','lieu','Trois mines','L’ennemi a fait exploser sous nos tranchées trois grands fourneaux de mines','Un « fourneau » est une charge posée au bout d’une galerie creusée sous les lignes.',[[180,150,990,370]]),
  ('effet','doute','Des sections ensevelies','Ces fourneaux ont recouvert les tranchées, chacun sur une cinquantaine de mètres de long, enterrant des sections entières','Jean disparaît ce jour-là. Il est peut-être resté sous ces terres, mais aucun document ne le dit.',[[180,375,990,520],[225,549,995,640]])],
 ["{mines|L’ennemi a fait exploser sous nos tranchées trois grands fourneaux de mines : l’un, le plus puissant, à peu près au centre de la face Nord, un plus à l’Est, entre le précédent et la route de Vouziers, le troisième à l’Ouest devant le pan coupé}.",
  "{effet|Ces fourneaux ont fait sauter nos tranchées ou les ont recouvertes, chacun sur une cinquantaine de mètres de long, enterrant sur ces étendues des sections entières que les travaux de déblaiement découvrent}."],
 cote='Service historique de la Défense, 26 N 864/13, journal du 7e régiment d’infanterie coloniale',
 apports=[['Lu','Comment les tranchées ont disparu ce soir-là.']])

i='cadastre-le-theil-plan'
page(i,i,f(i),"Le plan du Theil, où vivait Louis Guillot",[0,0,3000,1990],
 "Le géomètre a dessiné chaque bâtiment et chaque champ, avec un numéro. Ces numéros renvoient aux registres des propriétaires.",
 [('hameau','lieu','Le hameau du Theil','Le teil','Le nom est écrit à côté des maisons, en bas de la feuille.',[[1830,1445,1960,1665]]),
  ('maison','doute','La maison de Louis Guillot','N° A 204','Elle est dans le petit groupe de bâtiments au nord du hameau. À cette échelle, les chiffres se lisent mal.',[[1884,1552,1924,1582]])],
 ["{hameau|Le teil}, section A2 de la commune de Saint-Dizier. {maison|La maison de Louis Guillot porte le numéro A 204}."],
 cote=CR+'plan du cadastre de Saint-Dizier-les-Domaines, 3 P 1926',
 apports=[['Lu','L’emplacement du hameau.']])

i='cadastre-puy-maury-plan'
page(i,i,f(i),"Le plan de Puy-Maury, maison par maison",[0,0,3000,1980],
 "Le hameau où vivent les Guillot, puis les Rapinat. Il est dessiné deux fois : à sa place, et agrandi à droite.",
 [('village','lieu','Le hameau','puy maury à l’échelle d’un à 1250','',[[2560,1025,2830,1330]]),
  ('b88','epoux','Les numéros B 88 à B 90','88, 89, 90','Trois bâtiments mitoyens, ceux de la famille.',[[2710,1093,2766,1142]]),
  ('b106','parent','Le numéro B 106','106','Le premier bâtiment de la rangée du bas.',[[2604,1158,2630,1188]])],
 ["{village|puy maury à l’échelle d’un à 1250}. Les bâtiments de la famille : {b88|88, 89, 90} et {b106|106}."],
 cote=CR+'plan du cadastre de Saint-Dizier-les-Domaines, 3 P 1926',
 apports=[['Lu','L’emplacement exact des bâtiments.']])

i='cadastre-coulandon'
page(i,i,f(i),"La maison change de compte : le registre de Jean Coulandon",[0,0,2000,1541],
 "Le registre des propriétaires suit chaque parcelle. Une ligne barrée veut dire que le bien est passé à quelqu’un d’autre.",
 [('nom','parent','Le titulaire','Coulaudon Jean, à Puy-maury','Le nom est barré : le compte est clos.',[[300,140,720,205]]),
  ('maison','lieu','La maison de Puy-Maury','1850 — B 88 — Puy maury — Maison — tiré de 250','« Tiré de 250 » : la maison vient du compte n° 250, celui de Jeanne Maldant.',[[115,618,1000,655]]),
  ('sol','doute','Le sol','1850 — 88 — Puy maury — Sol — tiré de 250','',[[115,650,1000,690]])],
 ["{nom|M. Coulaudon Jean, à Puy-maury}. {maison|1850, B 88, Puy maury, Maison, tiré de 250}. {sol|1850, 88, Puy maury, Sol, tiré de 250}."],
 cote=CR+'registre des propriétaires de Saint-Dizier-les-Domaines, 3 P 1669, folio 416',
 apports=[['Lu','L’année où la maison change de propriétaire.']])

i='cadastre-jean-baptiste-mazurier'
page(i,i,f(i),"Jean-Baptiste Mazurier, propriétaire au Theil",[0,0,2000,1507],
 "Page de droite. Jean-Baptiste a une maison et des champs au Theil. Tout part à partir de 1864.",
 [('nom','epoux','Le titulaire','Mazurier (Jean Baptiste) au Teil','Très probablement le frère de Marie Mazurier.',[[1265,105,1745,142]]),
  ('suite','temoin','Celui qui reprend le compte','Robert Silvain, journalier, aux Chaumes','',[[1290,140,1785,175]]),
  ('maison','lieu','La maison et les terres','1864 à 1867 — A 214 — Le Teil — Maison et cour ; prés, terres, chènevière','',[[1085,305,1860,540]])],
 ["{nom|M. Mazurier (Jean Baptiste) au Teil}. {suite|Robert Silvain, journalier, aux Chaumes}. {maison|A 214, Le Teil, maison et cour ; 218, pré ; 219, terre ; B 399, terre ; 795, terre ; 797, chènevière ; vendus de 1864 à 1867}."],
 cote=CR+'registre des propriétaires de Saint-Dizier-les-Domaines, 3 P 1668, folio 259',
 apports=[['Lu','Ses biens au Theil et leur vente.']])

i='cadastre-maisons-silvestre-rapinat-1882'
page(i,i,f(i),"Les deux maisons de Silvestre au Batteix",[0,0,2000,1459],
 "Page de droite, case 237. Le registre des maisons compte les ouvertures, parce qu’on payait un impôt sur les portes et les fenêtres.",
 [('nom','epoux','Le propriétaire','Rapinat, Silvain à Batteix','Silvestre est ici appelé Silvain.',[[1140,292,1650,348]]),
  ('une','lieu','La maison de la parcelle 15','B 15 — Batteix — maison — 1 ouverture ; de 1882 à 1887','',[[1070,468,1890,515]]),
  ('deux','doute','La seconde maison','B 15 p — idem — maison ; de 1882','',[[1070,515,1890,558]])],
 ["{nom|M. Rapinat, Silvain à Batteix}. {une|B, 15, Batteix, maison, classe 5, revenu 1 franc, sortie en 1887}. {deux|B, 15 p, idem, maison, classe 8, revenu 1 franc}."],
 cote=CR+'Cadastre, 3 P 1640',
 apports=[['Lu','Une seule ouverture par maison.']])

i='cadastre-le-batteix-proprietaires-1836'
page(i,i,f(i),"1836 : qui possède Le Batteix ?",[0,0,2000,1333],
 "La liste des parcelles et de leurs propriétaires, vingt-cinq ans avant que Silvestre achète. Aucun Rapinat ni Mégret, mais un Lauzanne.",
 [('lauzanne','parent','Étienne Lauzanne','N° 8, 12 et 16 : Lauzanne Étienne, au Battey','C’est très probablement le père de Jeanne Lauzanne, donc le grand-père maternel de Catherine Mégret, la femme de Silvestre.',
    [[340,582,890,630],[340,772,890,820],[340,1005,890,1050]]),
  ('jean','temoin','Jean Lauzanne aîné','N° 19 et 20 : Lauzanne Jean aîné, au Battey — maison et jardin','Un autre Lauzanne, sans doute un parent. Le lien n’est pas établi.',[[1040,368,1495,450]]),
  ('quinze','lieu','La future maison','N° 15 : Denis Gilbert, à Saint-Dizier — grange et écurie, 36 mètres carrés','C’est sur cette parcelle 15 que Silvestre aura sa maison.',[[340,955,890,1005]])],
 ["{lauzanne|8 : Lauzanne Étienne au Battey, pâture. 12 : Lauzanne Étienne au Battey, jardin. 16 : Lauzanne Étienne au Battey, grange-écurie et cour}.",
  "{jean|19 : Lauzanne Jean aîné au Battey, maison. 20 : le même, derrière la maison, jardin}.",
  "{quinze|15 : Denis Gilbert à Saint-Dizier, grange-écurie, 36 centiares}."],
 cote=CR+'Cadastre, 3 P 1643',
 apports=[['Nouveau','Étienne Lauzanne possède trois parcelles au Batteix : la famille de Catherine y était déjà.']])

i='mariage-megret-lauzanne-1825'
_m,q1,q2=montage('Rapinat-mariage-megret-1825-montage.jpg',[(f(i,1),(1000,590,2000,1010)),(f(i,2),(250,170,1100,400))])
page(i,i,_m,"1825 : la mère de Silvain est une Rapinat",[0,0,1000,664],
 "Silvain Mégret, veuf, épouse Jeanne Lauzanne, qui vit au Batteix chez ses parents. Catherine, leur fille, épousera Silvestre Rapinat.",
 [('silvain','epoux','Le marié','Silvain Megret, né le vingt-quatre septembre 1782 à Châtelus, cultivateur','',[[140,145,900,212]]),
  ('parents','parent','Ses parents','fils de Jean, décédé le dix décembre 1812, et de Marie Rapinat, décédée le vingt-trois mars 1816','Silvain est donc un Rapinat par sa mère. Veuf de Marie Assimon depuis 1823.',[[140,212,900,310]]),
  ('jeanne','epoux','La mariée','Jeanne Lauzanne, née le seize novembre 1790 à Châtelus','',[[140,295,900,340]]),
  ('famille','parent','Au Batteix','fille d’Étienne Lauzanne et de Marguerite Nigron, demeurant au Batai','« Batai » est le Batteix. Le nom de sa mère se lit mal.',[[140,335,900,415]]),
  ('temoins','temoin','Les témoins','Rapinat Antoine, 27 ans, cultivateur ; Jean Faroche, 48 ans, maçon, parents de l’époux ; Étienne Lauzanne, 63 ans, père de l’épouse','Un Antoine Rapinat et un Faroche sont là pour le marié. Les Faroche épouseront plus tard une Rapinat.',[[40,440,840,664]])],
 ["{silvain|Silvain Megret, né le vingt quatre septembre mil sept cent quatre vingt deux à Châtelus et y demeurant, cultivateur}, {parents|majeur, fils de Jean décédé le dix décembre dix huit cent douze et de Marie Rapinat décédée le vingt trois mars dix huit cent seize, veuf de Marie Assimon décédée le quatre avril mil huit cent vingt trois}, et {jeanne|Jeanne Lauzanne née le seize novembre mil sept cent quatre vingt dix à Châtelus et y demeurant, fille majeure} {famille|d’Étienne Lauzanne ci présent et consentant, et de Marguerite Nigron, demeurant au Batai en cette commune}.",
  "{temoins|En présence de Rapinat Antoine âgé de vingt sept ans, cultivateur, de Jean Faroche âgé de quarante huit ans, maçon, parent de l’époux, d’Étienne Lauzanne âgé de soixante trois ans, cultivateur, demeurant au Batai, père de l’épouse, et de Jean Misouret âgé de soixante deux ans, cultivateur, ami de l’épouse}."],
 cote=CR+'Châtelus-Malvaleix, 4E70/7, acte n° 1, vues 112 et 113',
 apports=[['Lu','La mère de Silvain s’appelle Marie Rapinat.'],['Nouveau','Deux témoins sont des parents du marié : Antoine Rapinat et Jean Faroche.']])

i='emprunts-guillot-1790'
page(i,i,f(i),"1790 : deux emprunts et une quittance le même jour",[0,0,2000,1514],
 "Le « contrôle des actes » est un registre fiscal : chaque acte passé chez un notaire y est résumé en quelques lignes. Page de droite, articles 1, 2 et 4.",
 [('premier','epoux','Le premier emprunt','Obligation de deux cent vingt-cinq livres par Louis Simonet et Silvain Guillot, laboureur du Teil, à Jean Bergeron le jeune, voiturier','Silvain est le père de Louis Guillot. L’acte a été passé le 5 février chez le notaire de Châtelus.',[[1165,110,1790,258]]),
  ('second','parent','Le second','Obligation de cent livres par les mêmes à Pierre Jaquet, couvreur du Teil','',[[1165,262,1790,398]]),
  ('quittance','temoin','La quittance','Quittance de 355 livres par Jean Bergeron et Pierre Jaquet à Louis Simonet et Guillot, pour le contrat de mariage d’Antoine Vimont et Marguerite Combaud','Les deux voituriers reconnaissent avoir reçu 355 livres, une dette née d’un contrat de mariage. Le nom « Vimont » est une lecture probable, et son lien avec la famille n’est pas établi.',[[1165,528,1790,665]])],
 ["{premier|1. Du seize février 1790. Obligation de deux cent vingt-cinq livres pour prêt par Louis Simonet et Silvain Guillot, laboureur du Teil, paroisse de Saint-Dizier, à Jean Bergeron le jeune, voiturier}.",
  "{second|2. Du même jour, obligation de cent livres pour prêt par les dits Simonet et Guillot à Pierre Jaquet, couvreur du Teil, paroisse de Saint-Dizier}.",
  "{quittance|4. Du même jour, quittance finale et totale de trois cent cinquante-cinq livres par Jean Bergeron et Pierre Jaquet à Louis Simonet et Guillot, pour les causes en principal et accessoires du contrat de mariage d’Antoine Vimont et Marguerite Combaud}."],
 cote=CR+'contrôle des actes de Châtelus-Malvaleix, 2 C 23/58, vue 192',
 apports=[['Lu','Deux emprunts et une quittance le même jour.']])

# ---------- 1761-1763 : Saint-Dizier-les-Domaines (28/12)
R61=montage('Mariage-Rapinat-Capton-1761-montage.jpg',[(F+'rapinat/Mariage-Rapinat-Capton-1761-Saint-Dizier-vue120.jpg',(230,1150,1200,1670)),(F+'rapinat/Mariage-Rapinat-Capton-1761-Saint-Dizier-vue120.jpg',(1200,280,2170,430))])[0]
g=lambda *zs:[[a-230,c-1150,d-230,e-1150] for a,c,d,e in zs]     # bas de la page de gauche
h=lambda *zs:[[a-1200,c-280+534,d-1200,e-280+534] for a,c,d,e in zs]  # haut de la page de droite
page('rapinat-mariage-1761','mariage-rapinat-capton-1761',R61,"Février 1761 : Léonard épouse une veuve",[0,0,970,684],
 "Léonard Rapinat épouse Jeanne Capton à Saint-Dizier-les-Domaines. Cet acte nomme sa mère, Catherine Aufort, inconnue jusque-là.",
 [('date','lieu','La date',"Le second février mil sept cent soixante et un","Les bans ont été publiés trois fois à la messe.",g([465,1170,1160,1208])),
  ('leonard','epoux','Le marié',"Léonard Rapinat fils de Pierre Rapinat et de Catherine Aufort","Écrit « Rapina ». Ses parents apparaissent ici : une génération de plus.",g([455,1315,1150,1355],[455,1342,555,1378])),
  ('jeanne','epoux','La mariée',"Jeanne Capton, veuve de Jean Niaud","Elle a déjà été mariée. « Niaud » est une lecture probable.",g([630,1340,1140,1375],[455,1378,775,1413])),
  ('parents','parent','Trois Rapinat',"Pierre, autre Pierre et Léonard Rapinat, père et oncles du dit époux","Le père du marié est vivant, et deux oncles sont là.",g([760,1588,1140,1625],[455,1625,1140,1666])),
  ('autres','temoin','Les autres témoins',"Jean Bongerand, Jean Galand et plusieurs autres, qui n’ont su signer","En haut de la page de droite. Seul le curé Boyron signe.",h([1430,322,2025,358],[1430,360,2000,392]))],
 ["{date|Le second février mil sept cent soixante et un}, après les fiançailles et les trois publications des bans de mariage, ont contracté {leonard|Léonard Rapinat, fils de Pierre Rapinat et de Catherine Aufort}, et {jeanne|Jeanne Capton, veuve de Jean Niaud}, tous de cette paroisse. […] Ont assisté au dit mariage {parents|Pierre, autre Pierre et Léonard Rapinat, père et oncles du dit époux}, {autres|Jean Bongerand, Jean Galand et plusieurs autres, qui n’ont su signer}."],
 cote=CR+'Saint-Dizier-les-Domaines, 4E209/1, vue 120',
 apports=[['Lu','La date, les époux, les parents de Léonard et les témoins.'],['Nouveau','Catherine Aufort, femme de Pierre Rapinat, une ancêtre de plus.'],['Lecture probable','Niaud, le nom du premier mari de Jeanne.']])

page('rapinat-contrat-1761','contrat-mariage-rapinat-capton-1761',montage('Contrat-Rapinat-Capton-1761-montage.jpg',[(F+'rapinat/Contrat-Mariage-Rapinat-Capton-1761-Chatelus.jpg',(0,190,2200,800))])[0],"Janvier 1761 : le contrat avant la noce",[0,0,2200,610],
 "Deux semaines avant la noce, Léonard Rapinat et Jeanne Capton passent leur contrat chez un notaire de Châtelus. Le registre du contrôle des actes en garde le résumé.",
 [('date','lieu','L’enregistrement',"Du vingt-huit, a été contrôlé un contrat de mariage","Le 28 janvier 1761. Le mois est écrit dans la marge.",[b(462,180,1788,178,24)]),
  ('futurs','epoux','Les futurs époux',"de Léonard Rapinat laboureur et Jeanne Capton veuve","Le résumé ne nomme pas leurs parents.",[b(467,220,1815,210,22)]),
  ('paroisse','lieu','La paroisse',"consenti par tous deux de la paroisse de Saint-Dizier","Saint-Dizier-les-Domaines.",[b(460,272,1309,256,22)]),
  ('heritier','parent','L’héritage du marié',"le futur institué héritier […] jusqu’à trois cent soixante livres","Le passage est difficile à lire. La somme est une lecture incertaine.",[b(1331,258,1760,248,22),b(460,312,1771,292,20),b(460,356,1144,346,20)]),
  ('dot','epoux','La dot de Jeanne',"la future s’est constitué la dot argent et meubles, de valeur le tout de trois cents livres","Ce qu’elle apporte dans son nouveau ménage.",[b(1155,348,1780,338,20),b(460,398,1715,382,20),b(460,432,1150,418,20)]),
  ('notaire','temoin','Le notaire',"passé devant Aventurier, notaire à Châtelus, le dix-neuf","Le contrat date du 19 janvier. « Aventurier » est une lecture probable.",[b(460,478,1760,474,22)])],
 ["{date|Du vingt-huit, a été contrôlé un contrat de mariage} {futurs|de Léonard Rapinat, laboureur, et Jeanne Capton, veuve}, {paroisse|consenti par tous deux de la paroisse de Saint-Dizier}, {heritier|le futur institué héritier […] jusqu’à trois cent soixante livres}, {dot|la future s’est constitué la dot argent et meubles, de valeur le tout de trois cents livres}, {notaire|passé devant Aventurier, notaire à Châtelus, le dix-neuf}."],
 cote=CR+'contrôle des actes de Châtelus-Malvaleix, 2 C 23/39, vue 15',
 apports=[['Lu','Les deux noms, leur paroisse, la dot de Jeanne et la date du contrat.'],['Lecture incertaine','Le nom du notaire et le passage sur l’héritage.'],['Manque','Le résumé ne nomme pas les parents de Jeanne. Le contrat complet, chez le notaire, les nommerait sans doute.']])

page('rapinat-bapteme-1763','bapteme-leonard-rapinat-1763',F+'rapinat/Naissance-Leonard-Rapinat-1763-Saint-Dizier-vue140.jpg',"Juin 1763 : la naissance de Léonard",[240,1125,1220,1335],
 "Deux ans après le mariage, Jeanne Capton a un fils, Léonard. Il est baptisé le jour même, comme c’était l’usage.",
 [('date','lieu','La naissance',"Le quinze juin mil sept cent soixante-trois est né au village de la Rigauderie","Le nom du village est difficile à lire.",[b(375,1176,1160,1161,13),b(385,1199,1085,1186,13)]),
  ('enfant','epoux','L’enfant',"Léonard fils de Léonard Rapinat métayer et de Jeanne Capton sa femme","Il mourra à 29 ans, fin 1792. Son acte de décès dit 28.",[b(330,1224,1160,1210,13),b(330,1248,1180,1236,13)]),
  ('parrains','temoin','Le parrain et la marraine',"le parrain a été Léonard Rapinat son oncle et la marraine Marguerite Capton","Un oncle du côté Rapinat, une parente du côté Capton.",[b(360,1286,1125,1282,13)]),
  ('signe','temoin','Personne ne signe',"qui n’ont su signer de ce enquis","Le curé Boyron signe seul.",[b(330,1311,900,1320,13)])],
 ["{date|Le quinze juin mil sept cent soixante-trois est né au village de la Rigauderie} et le même jour a été baptisé par moi, curé soussigné, dans cette église paroissiale, {enfant|Léonard, fils de Léonard Rapinat, métayer, et de Jeanne Capton sa femme} ; {parrains|le parrain a été Léonard Rapinat son oncle et la marraine Marguerite Capton}, {signe|qui n’ont su signer de ce enquis}."],
 cote=CR+'Saint-Dizier-les-Domaines, 4E209/1, vue 140',
 apports=[['Lu','La date, les parents, le parrain et la marraine.'],['Lecture incertaine','Le village de naissance, la Rigauderie.']])
