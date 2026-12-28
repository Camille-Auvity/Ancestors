"""Papiers Desjardins annotés (28/12) : les enfants de Théophile et d'Adolphine. Images au double : k=2."""
from pages import page,b,SI

def P(fe,doc,n,titre,cadre,resume,liste,lignes,apports,aide='',k=2):
    page(doc,fe,SI+f'{fe}-{n}.jpg',titre,cadre,resume,liste,lignes,k=k,apports=apports,aide=aide)

P('naissance-georges-desjardins-1886','georges-naissance-1886',1,'La naissance de Georges, à Celles',[95,35,1030,650],
 "Le 16 avril 1886, Théophile vient déclarer un fils. L’acte commence en bas de la page de gauche et finit en haut de celle de droite.",
 [('date','lieu','La date',"Le seizième jour du mois d’avril 1886, à sept heures du matin","",[b(230,345,550,347,11),b(230,372,500,368,11)]),
  ('pere','parent','Le père',"Théophile Desjardins, âgé de quarante-trois ans, manouvrier","Un manouvrier loue ses bras à la journée.",[b(232,487,545,492,11),b(232,508,480,507,11)]),
  ('ne','epoux','La naissance',"Un enfant du sexe masculin né audit Celles hier à dix heures du matin","Georges est donc né le 15 avril.",[b(205,540,545,535,11),b(205,562,520,558,11)]),
  ('mere','parent','La mère',"Adolphine Leblanc, âgée de trente-neuf ans, manouvrière, son épouse","",[b(210,585,548,585,11),b(215,605,500,606,11)]),
  ('prenom','epoux','Le prénom',"Georges","",[b(680,66,1015,66,11),b(680,87,800,88,11)]),
  ('temoins','temoin','Les témoins',"Gustave Lemoine, épicier, et Emmanuel Lemoine, vigneron","Théophile signe « Desjardins » avec eux.",[b(680,108,1015,106,11),b(680,128,1015,126,11),b(680,147,1015,146,11)]),
  ('marge','lieu','Dans la marge',"Marié à Marie Philomène Telle (mention de 1909)","Ajoutée vingt-trois ans plus tard.",[b(105,520,200,520,12),b(105,570,200,570,12)])],
 ["{date|Le seizième jour du mois d’avril 1886, à sept heures du matin}, devant Adolphe Doffémont, maire de Celles-sur-Aisne, est comparu {pere|Théophile Desjardins, âgé de quarante-trois ans, manouvrier}, qui a présenté {ne|un enfant du sexe masculin né audit Celles hier à dix heures du matin}, de lui et de {mere|Adolphine Leblanc, âgée de trente-neuf ans, manouvrière, son épouse}, auquel il a été donné le prénom de {prenom|Georges}. En présence de {temoins|Gustave Lemoine, épicier, et d’Emmanuel Lemoine, vigneron}.","Dans la marge : {marge|marié à Marie Philomène Telle}."],
 [['Prouvé',"Georges est né à Celles-sur-Aisne le 15 avril 1886."]])

P('naissance-lucie-jeanne-desjardins-1888','lucie-jeanne-1888',1,'Lucie Jeanne, treize jours',[95,150,1015,665],
 "Une petite fille naît le 8 mars 1888 et meurt le 21. Sa naissance est sur la page de gauche, sa mort sur celle de droite.",
 [('date','lieu','La déclaration',"Le neuvième jour du mois de mars 1888, à onze heures et demie du matin","",[b(228,208,545,214,11),b(228,230,520,232,11)]),
  ('ne','epoux','La naissance',"Un enfant du sexe féminin, né audit Celles hier à deux heures du soir","Lucie Jeanne est donc née le 8 mars.",[b(228,400,550,400,11),b(228,420,540,420,11)]),
  ('parents','parent','Les parents',"Théophile Desjardins, quarante-cinq ans, et Adolphine Leblanc, quarante ans","",[b(230,348,545,346,11),b(230,365,540,368,11),b(230,445,545,447,11)]),
  ('prenom','epoux','Les prénoms',"Lucie-Jeanne","Le même prénom que sa grand-mère Lucie Adélaïde Simon.",[b(230,540,545,545,11)]),
  ('mort','inconnu','La mort',"Lucie-Jeanne Desjardins, âgée de treize jours, […] est décédée en sa demeure","Déclarée le 21 mars par son père et un voisin vigneron.",[b(665,405,990,398,11),b(665,525,990,525,11),b(665,565,960,562,11),b(665,587,940,585,11)])],
 ["{date|Le neuvième jour du mois de mars 1888, à onze heures et demie du matin}, devant le maire de Celles, est comparu Théophile Desjardins, qui a présenté {ne|un enfant du sexe féminin, né hier à deux heures du soir}, de lui et d’Adolphine Leblanc : {parents|Théophile, quarante-cinq ans, et Adolphine, quarante ans}, auquel enfant il a donné les prénoms de {prenom|Lucie-Jeanne}.","Le 21 mars, à huit heures du soir : {mort|Lucie-Jeanne, âgée de treize jours, est décédée en sa demeure à quatre heures du soir}."],
 [['Prouvé',"Lucie Jeanne, sœur de Georges, a vécu treize jours."]])

P('naissance-marie-therese-desjardins-1889','marie-therese-1889',1,'Marie-Thérèse, la dernière',[570,250,1035,720],
 "La dernière fille de Théophile et d’Adolphine. La marge raconte la suite : un mariage à Paris et une mort à Mitry-Mory en 1972.",
 [('date','lieu','La date',"Le vingt-quatrième jour du mois de novembre 1889, à une heure et demie du soir","",[b(712,292,1010,300,11),b(712,312,1010,314,11),b(712,330,1010,333,11)]),
  ('pere','parent','Le père',"Théophile Desjardins, âgé de quarante-sept ans, manouvrier","",[b(700,440,990,436,11),b(700,462,1010,465,11)]),
  ('ne','epoux','La naissance',"Féminin né audit Celles hier à trois heures du soir","",[b(700,518,1020,515,11)]),
  ('mere','parent','La mère',"Adolphine Leblanc, âgée de quarante et un ans, sans profession","",[b(700,562,1010,556,11),b(700,582,1000,580,11)]),
  ('prenom','epoux','Les prénoms',"Marie-Thérèse","",[b(700,645,1010,648,11)]),
  ('mariage','lieu','Le mariage, en marge',"Mariée à Paris XIe le 26 août 1922 avec Pierre Goursault ou Gourdault","Le nom se lit mal.",[b(587,525,690,525,13),b(587,552,690,548,13)]),
  ('deces','inconnu','La mort, en marge',"Décédée à Mitry-Mory (Seine-et-Marne) le 15 décembre 1972","",[b(580,655,690,655,12),b(580,675,700,675,12),b(580,695,700,693,12)])],
 ["{date|Le vingt-quatrième jour de novembre 1889}, devant Abel Guillaume, maire de Celles, est comparu {pere|Théophile Desjardins, âgé de quarante-sept ans, manouvrier}, qui a présenté un enfant {ne|féminin né hier à trois heures du soir}, de lui et de {mere|Adolphine Leblanc, âgée de quarante et un ans}, auquel il a donné les prénoms de {prenom|Marie-Thérèse}.","En marge : {mariage|mariée à Paris XIe le 26 août 1922}. {deces|Décédée à Mitry-Mory le 15 décembre 1972}."],
 [['Prouvé',"Marie-Thérèse est la sœur de Georges ; elle est morte à 83 ans."]])

P('mariage-armand-franjus-1892','armand-mariage-1892',1,'Armand épouse Marie Franjus',[590,60,1035,690],
 "Armand, l’aîné, né avant le mariage de ses parents, se marie à son tour, à Celles, le 12 novembre 1892.",
 [('date','lieu','La date',"Le douzième jour du mois de novembre 1892, à onze heures du matin","",[b(690,82,940,90,11),b(690,103,975,112,11),b(690,125,1000,132,11)]),
  ('armand','epoux','Le marié',"Armand-Théophile Desjardins, domestique de labour, vingt-quatre ans et dix mois, né à Hordain le 15 janvier 1868","",[b(697,268,1010,282,11),b(697,292,990,304,11),b(697,315,1000,327,11),b(697,337,985,348,11),b(697,358,940,367,11)]),
  ('parents','parent','Ses parents',"Théophile Desjardins, quarante-neuf ans, manouvrier, et Adolphine Leblanc, quarante-cinq ans","Tous deux sont présents et consentent.",[b(690,418,1000,425,11),b(690,440,1000,446,11),b(690,462,995,468,11),b(690,483,960,487,11)]),
  ('marie','epoux','La mariée',"Marie-Constance Angélina Franjus, manouvrière, vingt et un ans et demi, née à Sancy le 12 mai 1871","",[b(697,553,1020,560,11),b(697,575,1005,585,11),b(690,598,990,606,11),b(690,620,975,626,11),b(690,643,995,648,11)])],
 ["{date|Le douzième jour du mois de novembre 1892, à onze heures du matin}, ont comparu {armand|Armand-Théophile Desjardins, domestique de labour, né à Hordain le quinze janvier 1868}, fils majeur de {parents|Théophile Desjardins, âgé de quarante-neuf ans, manouvrier, et d’Adolphine Leblanc, âgée de quarante-cinq ans}, et {marie|Marie-Constance Angélina Franjus, manouvrière, née à Sancy le 12 mai 1871}."],
 [['Prouvé',"Armand a épousé Marie Constance Angélina Franjus à Celles en 1892."]])

P('mariage-armand-franjus-1892','armand-temoins-1892',2,'Le grand-père, témoin',[590,55,1040,700],
 "La fin de l’acte d’Armand. Un des témoins est son grand-père Leblanc, tailleur de pierres, venu lui aussi vivre à Celles.",
 [('leblanc','temoin','Le grand-père',"Leblanc (François), âgé de soixante-neuf ans, tailleur de pierres, aïeul maternel de l’époux","Aïeul veut dire grand-père. Il s’agit de Victor Leblanc, père d’Adolphine, né en 1822 à Hordain.",[b(850,387,990,394,11),b(690,407,995,410,11),b(690,427,940,432,11)]),
  ('frere','temoin','Le frère de la mariée',"Franjus (Eugène-Constant), trente-deux ans, scieur de long","",[b(690,505,1000,512,11),b(690,526,1005,530,11)]),
  ('signe','temoin','Les signatures',"Desjardins, Franjus, Leblanc","",[b(700,633,1000,638,18),b(690,662,890,668,18)])],
 ["En présence de Clément Terlet, ami de l’époux, de {leblanc|Leblanc (François), âgé de soixante-neuf ans, tailleur de pierres, aïeul maternel de l’époux}, d’Auguste Lebrun, oncle par alliance de la mariée, et de {frere|Franjus (Eugène-Constant), scieur de long, frère de la mariée}.","Signé : {signe|Desjardins, Franjus, Leblanc}."],
 [['Lu',"Victor Leblanc vivait encore à Celles en novembre 1892."]],
 aide="L’acte l’appelle François ; son acte de naissance le prénomme Victor. C’est le même homme : il est dit grand-père maternel.")

P('naissance-maurice-desjardins-1896','maurice-1896',1,'Maurice, le fils d’Armand',[90,50,570,600],
 "Le 14 juin 1896, Armand déclare son fils. Maurice est un cousin germain d’Yvette.",
 [('date','lieu','La date',"Le quatorzième jour du mois de juin 1896","",[b(262,80,550,86,11),b(262,102,540,106,11)]),
  ('pere','parent','Le père',"Desjardins, Armand, âgé de vingt-huit ans, domestique","",[b(262,224,550,222,11),b(262,244,550,240,11)]),
  ('ne','epoux','La naissance',"Né audit Celles hier, treize courant, à cinq heures du soir","",[b(262,280,540,280,11),b(262,300,550,303,11)]),
  ('mere','parent','La mère',"Franjus Angélina, âgée de vingt-cinq ans, manouvrière","",[b(262,325,550,322,11),b(262,343,550,343,11)]),
  ('prenom','epoux','Le prénom',"Maurice","",[b(262,398,540,398,11),b(262,418,420,418,11)]),
  ('marge','lieu','Dans la marge',"Décédé à Élincourt (Nord) le 24 août 1980","La marge note aussi un mariage en 1922.",[b(105,538,230,540,12),b(105,560,200,560,12)])],
 ["{date|Le quatorzième jour du mois de juin 1896} est comparu {pere|Desjardins, Armand, âgé de vingt-huit ans, domestique}, qui a présenté un enfant {ne|né hier, treize courant, à cinq heures du soir}, de lui et de {mere|Franjus Angélina, âgée de vingt-cinq ans}, auquel il a donné {prenom|le prénom de Maurice}.","En marge : {marge|décédé à Élincourt le 24 août 1980}."],
 [['Prouvé',"Maurice, fils d’Armand, est né à Celles en 1896 et mort en 1980."]])

P('matricule-leon-desjardins-1896','leon-fiche-1896',1,'La fiche militaire de Léon',[40,90,985,870],
 "La fiche de Léon, classe 1896 : qui il est, à quoi il ressemble, et ses trois ans au 45e régiment d’infanterie. Des lignes barrées sont masquées.",
 [('ne','epoux','L’état civil',"Né le 19 avril 1876 à Hordain, résidant à Celles-sur-Aisne, domestique de labour","",[b(55,285,640,270,12),b(50,335,645,330,12),b(55,362,645,355,12)]),
  ('parents','parent','Les parents',"Fils de Théophile et de Leblanc Adolphine","",[b(50,388,645,383,12)]),
  ('corps','temoin','Son visage',"Cheveux et yeux châtains, nez petit, menton rond, visage ovale, taille 1 m 61","",[[665,268,975,362]]),
  ('service','lieu','Le service',"Incorporé au 45e régiment d’infanterie le 16 novembre 1897, clairon le 18 septembre 1898","Il rentre en septembre 1900 avec un certificat de bonne conduite.",[b(100,752,660,747,11),b(100,773,660,768,11),b(100,795,660,790,11),b(100,815,660,810,11),b(100,838,660,833,11)])],
 ["{ne|Né le 19 avril 1876 à Hordain, résidant à Celles-sur-Aisne, domestique de labour}, {parents|fils de Théophile et de Leblanc Adolphine}.","{corps|Cheveux et yeux châtains, nez petit, bouche petite, menton rond, visage ovale, taille 1 mètre 61}.","{service|Incorporé au 45e régiment d’infanterie à compter du 16 novembre 1897. Clairon le 18 septembre 1898. Envoyé dans la disponibilité le 22 septembre 1900, a reçu un certificat de bonne conduite}."],
 [['Prouvé',"Léon est un frère de Georges, né à Hordain en 1876."]])

P('matricule-leon-desjardins-1896','leon-captif-1914',2,'Léon, quatre ans prisonnier',[40,105,985,660],
 "En août 1914, Léon est rappelé. Cinq semaines plus tard, il est prisonnier. Il ne rentre qu’en décembre 1918.",
 [('rappel','temoin','Le rappel',"Rappelé à l’activité au 2e régiment territorial d’infanterie par décret du 1er août 1914. Arrivé au corps le 3 août","Il a 38 ans : c’est pourquoi il est dans la territoriale.",[b(100,182,590,170,12),b(100,205,590,195,12),b(100,232,590,220,12),b(120,255,590,245,12)]),
  ('pris','inconnu','La capture',"Fait prisonnier à Maubeuge le 7 septembre 1914","La place forte de Maubeuge se rend ce jour-là.",[b(120,278,590,268,12)]),
  ('camp','lieu','Le camp',"Interné à Friedrichsfeld. Rapatrié le 3 décembre 1918","Un camp de prisonniers en Allemagne, près de Wesel.",[b(110,300,590,292,12),b(110,322,590,314,12)]),
  ('retour','epoux','Le retour',"Envoyé en congé illimité de démobilisation le 7 février 1919 à Rœulx (Nord)","",[b(110,348,590,340,12),b(110,370,590,362,12),b(110,395,590,385,12),b(110,418,320,414,12)]),
  ('logis','lieu','Où il habite',"Lourches (1901), Rœulx rue du Calvaire (1902, 1904), Lourches 76 coron Cartigny (1910)","Il est revenu dans le Nord, près de Hordain.",[b(665,195,975,190,11),b(665,217,975,212,11),b(665,238,975,233,11),b(665,260,975,255,11)])],
 ["{rappel|Rappelé à l’activité au 2e régiment territorial d’infanterie par décret du 1er août 1914, arrivé au corps le 3 août 1914}. {pris|Fait prisonnier à Maubeuge le 7 septembre 1914}. {camp|Interné à Friedrichsfeld, rapatrié le 3 décembre 1918}. {retour|Envoyé en congé illimité de démobilisation le 7 février 1919 à Rœulx}.","Domiciles : {logis|Lourches, Rœulx rue du Calvaire, Lourches 76 coron Cartigny}."],
 [['Prouvé',"Léon a passé toute la guerre prisonnier en Allemagne."],['Lu',"Il habite à Rœulx et à Lourches, où son frère Victor vient le rejoindre."]])

P('matricule-victor-desjardins-1902','victor-fiche-1902',1,'La fiche militaire de Victor',[40,0,985,625],
 "Victor François, classe 1902. Au bas de la page, la fiche passe d’un coup des années de caserne à la maladie et à la mort.",
 [('ne','epoux','L’état civil',"Né le 18 janvier 1882 à Vailly, résidant à Celles-sur-Aisne, domestique de labour","Il est le seul des enfants connus né à Vailly.",[b(95,42,560,38,11),b(75,85,580,80,11),b(75,108,580,103,11)]),
  ('parents','parent','Les parents',"Fils de Théophile et de Leblanc Adolphine","",[b(75,132,580,125,11),b(75,155,560,148,11)]),
  ('corps','temoin','Son visage',"Yeux gris, nez petit, menton rond, taille 1 m 57","",[[590,30,880,112]]),
  ('service','lieu','Le service',"Incorporé au 45e régiment d’infanterie le 15 novembre 1903, renvoyé en septembre 1906","",[b(105,385,575,378,11),b(105,405,575,398,11),b(105,425,575,418,11),b(105,445,540,437,11),b(105,465,555,458,11)]),
  ('reforme','inconnu','La maladie',"Réformé définitivement […] pension permanente 100 % […] infiltration du sommet droit et induration du sommet gauche. Dyspnée d’effort","Les deux sommets des poumons sont atteints : cela évoque une tuberculose.",[b(105,558,590,548,11),b(105,575,590,566,11),b(105,592,590,583,11)]),
  ('deces','epoux','La mort',"Décédé le 17 décembre 1921 à Saint-Denis (Seine)","",[b(105,612,480,605,11)])],
 ["{ne|Né le 18 janvier 1882 à Vailly, résidant à Celles-sur-Aisne, domestique de labour}, {parents|fils de Théophile et de Leblanc Adolphine}. {corps|Yeux gris, taille 1 mètre 57}.","{service|Incorporé au 45e régiment d’infanterie le 15 novembre 1903. Envoyé dans la disponibilité le 18 septembre 1906, avec un certificat de bonne conduite}.","{reforme|Réformé définitivement, proposé pour pension permanente 100 % le 11 janvier 1921 : infiltration du sommet droit et induration du sommet gauche, dyspnée d’effort}. {deces|Décédé le 17 décembre 1921 à Saint-Denis}."],
 [['Prouvé',"Victor François est un frère de Georges."]])

P('matricule-victor-desjardins-1902','victor-mort-1921',2,'« Mort pour la France »',[60,0,400,330],
 "La suite de la fiche : la guerre de Victor, ses réformes, et la mention que la mairie a fait ajouter en 1923.",
 [('mort','inconnu','La mention',"Avis de la mairie du 24 janvier 1923 : Mort pour la France","Il est mort trois ans après la guerre, de la maladie contractée au service.",[b(95,52,360,48,10)]),
  ('rappel','temoin','La mobilisation',"Rappelé au 67e régiment d’infanterie, arrivé le 12 août 1914. Passé au 9e régiment du génie le 1er octobre 1915","",[b(80,70,360,62,10),b(80,90,360,83,10),b(80,105,360,98,10),b(80,122,360,115,10)]),
  ('reforme','epoux','Réformé',"Réformé temporairement […] le 25 mai 1916 pour bronchite emphysémateuse persistante","Il est renvoyé chez lui le 29 mai 1916.",[b(80,152,360,148,10),b(80,168,360,164,10),b(80,182,250,178,10)]),
  ('retour','lieu','Rappelé malgré tout',"Classé service auxiliaire le 17 avril 1917 ; rappelé à la 20e section de secrétaires d’état-major","",[b(80,285,360,282,10),b(80,300,360,297,10),b(80,315,360,312,10)])],
 ["{mort|Mort pour la France} (avis de la mairie du 24 janvier 1923).","{rappel|Rappelé au 67e régiment d’infanterie, arrivé au corps le 12 août 1914, passé au 9e régiment du génie le 1er octobre 1915}. {reforme|Réformé temporairement le 25 mai 1916 pour bronchite emphysémateuse persistante}.","{retour|Classé service auxiliaire le 17 avril 1917, rappelé à la 20e section de secrétaires d’état-major}. Une feuille collée ajoute qu’il se retire à Paris, 27 rue Gassendi, dans le 14e."],
 [['Prouvé',"Victor est « mort pour la France » : sa fiche le dit."]])

P('matricule-victor-desjardins-1902','victor-tramways-1917',3,'Aux tramways de Paris',[225,455,620,710],
 "Une petite feuille collée sur la fiche. De 1917 à 1918, Victor est laissé à son travail aux tramways de Paris, puis repris par l’armée.",
 [('sursis','lieu','Le sursis',"Placé en sursis d’appel […] au titre de la Compagnie générale parisienne de tramways","Un sursis : l’armée le laisse à un travail jugé nécessaire.",[b(232,516,600,510,12),b(232,535,600,530,12)]),
  ('fin','inconnu','Le rappel',"Sursis annulé […] rentré au corps le 22 avril 1918, passé au 13e groupe de cavaliers de remonte","La remonte fournit les chevaux à l’armée.",[b(232,612,600,606,12),b(232,632,600,628,12),b(232,652,600,648,12)]),
  ('demob','temoin','La démobilisation',"Envoyé en congé de démobilisation le 8 mars 1919","",[b(232,668,600,664,12),b(232,688,520,684,12)])],
 ["1917. {sursis|Placé en sursis d’appel jusqu’au 31 août 1917 au titre de la Compagnie générale parisienne de tramways}. Sursis prolongé jusqu’au 31 mai 1918.","{fin|Sursis annulé le 29 mars 1918 ; rentré au corps le 22 avril 1918, passé au 13e groupe de cavaliers de remonte}. {demob|Envoyé en congé de démobilisation le 8 mars 1919}."],
 [['Lu',"Victor a travaillé aux tramways de Paris pendant la guerre."]])

P('matricule-victor-desjardins-1902','victor-domiciles',4,'Les adresses de Victor',[270,20,710,285],
 "La colonne des domiciles suit Victor d’une ville à l’autre, de 1906 à 1919.",
 [('paris','lieu','Paris, 1906',"24, rue Daguerre","",[b(278,96,660,88,12)]),
  ('celles','lieu','Celles, 1907',"Celles-sur-Aisne","",[b(278,122,520,116,12)]),
  ('lourches','lieu','Lourches, 1908',"Coron Cartigny, 76","La même adresse que son frère Léon en 1910.",[b(278,148,520,142,12),b(390,160,500,157,9)]),
  ('lievin','lieu','Liévin, 1912',"212, rue Berlioz","",[b(278,174,520,170,12),b(390,188,520,185,9)]),
  ('boulets','lieu','Paris, 1916',"30, rue des Boulets (11e)","",[b(282,224,660,218,12)]),
  ('denis','lieu','Saint-Denis, 1919',"4, rue d’Enfer-Rochereau","C’est là qu’il meurt, ou tout près.",[b(280,254,520,250,12),b(390,272,535,270,10)])],
 ["{paris|21 novembre 1906, 24 rue Daguerre, Paris}. {celles|5 août 1907, Celles-sur-Aisne}. {lourches|24 décembre 1908, Lourches, coron Cartigny 76}.","{lievin|21 octobre 1912, Liévin, 212 rue Berlioz}. {boulets|1er mai 1916, Paris, 30 rue des Boulets}. {denis|21 septembre 1919, Saint-Denis, 4 rue d’Enfer-Rochereau}."],
 [['Lu',"Victor passe par Paris, Celles, le Nord, le Pas-de-Calais puis Saint-Denis."]])

P('registre-matricule-armand-theophile-desjardins-frere-georges','armand-fiche-1888',1,'La fiche d’Armand : neuf enfants vivants',[30,30,1340,1900],
 "La fiche militaire d’Armand, classe 1888. Une phrase compte pour toute la famille : en 1890, ils sont neuf enfants vivants.",
 [('ne','epoux','L’état civil',"Né le 15 janvier 1868 à Hordain, résidant à Celles-sur-Aisne","",[b(180,305,840,300,14),b(180,380,840,372,14)]),
  ('corps','temoin','Son visage',"Yeux bleus, taille 1 m 57","",[[860,300,1240,415]]),
  ('service','lieu','Le service',"Incorporé au 54e régiment d’infanterie le 13 novembre 1889","",[b(215,765,840,760,14),b(215,790,840,785,14),b(215,815,840,810,14)]),
  ('neuf','parent','Neuf enfants',"Envoyé en congé le 14 novembre 1890 […] aîné des fils d’une famille de neuf enfants vivants","Il est libéré plus tôt parce qu’il est l’aîné d’une grande famille.",[b(215,840,840,835,14),b(215,862,840,855,14),b(215,885,840,880,14),b(215,908,500,905,14)]),
  ('voies','inconnu','Août 1914',"Appelé à la garde des voies de communication du 1er au 31 août 1914","À 46 ans, il garde les voies ferrées pendant un mois.",[b(215,1492,760,1495,14)])],
 ["{ne|Né le 15 janvier 1868 à Hordain, résidant à Celles-sur-Aisne}. {corps|Yeux bleus, taille 1 mètre 57}.","{service|Incorporé au 54e régiment d’infanterie à compter du 13 novembre 1889}. {neuf|Envoyé en congé le 14 novembre 1890 en attendant son passage dans la réserve, aîné des fils d’une famille de neuf enfants vivants}.","{voies|Appelé à la garde des voies de communication du 1er au 31 août 1914}."],
 [['Lu',"En novembre 1890, neuf enfants de Théophile et d’Adolphine sont vivants."]],k=1.2)

P('table-deces-celles-1923-1932','table-deces-franjus-1932',1,'Celles, les morts de 1923 à 1932',[60,60,480,600],
 "Une table récapitulative. Deux noms de la famille : André, frère d’Yvette, et la femme d’Armand.",
 [('andre','epoux','André',"Desjardins André Georges, 3 février 1932","Le frère d’Yvette, mort à 18 ans.",[b(85,400,435,398,11)]),
  ('franjus','epoux','La femme d’Armand',"Franjus Marie Constance Angélina, 19 août 1932","",[b(85,527,435,524,11)])],
 ["Décès : {andre|Desjardins André Georges, 3 février 1932}.","{franjus|Franjus Marie Constance Angélina, 19 août 1932}."],
 [['Prouvé',"Marie Franjus, femme d’Armand, est morte à Celles en 1932."]])

# Tables annuelles et décennales (28/12) : coordonnées prises sur une image large de 1000.
def T(fe,doc,titre,cadre,resume,liste,lignes,apports,W,aide=''):
    P(fe,doc,1,titre,cadre,resume,liste,lignes,apports,aide=aide,k=W/1000)

T('tabledecenale-theophilearmand-desjardins-naissance-frere-de','table-armand-mariage-1892','Armand dans la table des mariages',[150,210,515,520],
 "Une table récapitule les actes par ordre alphabétique. À la lettre D, le mariage d’Armand Desjardins avec Marie Franjus.",
 [('armand','epoux','Les mariés',"Desjardins Armand Théophile et Franjus Marie Constance Angélina, 12 novembre 1892","",[b(165,466,500,466,11),b(165,489,500,489,11)])],
 ["Dans la liste des mariages : {armand|Desjardins Armand Théophile et Franjus Marie Constance Angélina, 12 novembre 1892}."],
 [['Prouvé',"La table confirme la date du mariage d’Armand."]],2000)

T('tabledecenale-mariage-desjardins-neve','table-desjardins-neve-1812','Le mariage de 1812 dans la table',[125,290,515,470],
 "La table de 1812 à Hordain. Six couples se sont mariés cette année-là ; le dernier est le nôtre.",
 [('couple','epoux','Les mariés',"Desjardins Jean-Baptiste et Nève Albertine Joseph, le 30 décembre","La mairie écrit ici « Dejardin ».",[b(132,448,505,447,11)])],
 ["Dans la liste des personnes mariées : {couple|Desjardins Jean-Baptiste et Nève Albertine Joseph, le 30 décembre}."],
 [['Prouvé',"Jean-Baptiste et Albertine se marient le 30 décembre 1812."]],1800)

T('tabledecenale-naissance-desjardins-jeanbaptiste1813','table-jean-baptiste-1813','Jean-Baptiste dans la table de 1813',[520,30,950,440],
 "La table alphabétique des naissances de Hordain pour 1813. Un an après le mariage, le premier fils du couple.",
 [('titre','lieu','Le titre',"Table alphabétique des naissances, mariages et décès de la commune de Hordain pour l’an 1813","",[b(555,57,940,55,12),b(555,78,930,77,12),b(555,100,800,100,12)]),
  ('ne','epoux','Sa ligne',"Desjardins Jean-Baptiste, le 24 novembre","",[b(562,302,880,292,11)])],
 ["{titre|Table des naissances de la commune de Hordain pour l’an 1813}.","{ne|Desjardins Jean-Baptiste, le 24 novembre}."],
 [['Prouvé',"Jean-Baptiste Desjardins naît le 24 novembre 1813 à Hordain."]],1800)

T('tabledecenale-theophile-desjardins-naissance','table-theophile-1844','Neuf Desjardins en sept ans',[230,155,965,1130],
 "La table des naissances de Hordain pour 1843-1850. Théophile y est, au milieu d’autres enfants Desjardins.",
 [('theo','epoux','Théophile',"Desjardin, Théophile, 6 mars 1844","",[b(248,840,950,842,15)]),
  ('autres','inconnu','Les autres Desjardins',"Louis Henry Hubert (1843), Léon Auguste et Marie Rose (1846), Charles Henry (1846), Marguerite (1847), Jacques Albert et Pierre Joseph (1848), Jean-Baptiste (1850)","Frères, sœurs ou cousins : la table ne dit pas les parents.",[b(248,800,950,802,15),[245,860,965,1132]])],
 ["{theo|Desjardin, Théophile, 6 mars 1844}.","Autour de lui : {autres|les autres naissances Desjardins de 1843 à 1850}."],
 [['Prouvé',"Théophile naît à Hordain le 6 mars 1844."],['Lu',"Plusieurs foyers Desjardins ont des enfants à Hordain dans ces années."]],1632)

T('tabledecenale-mariage-desjardins-leblanc','table-theophile-mariage-1871','Théophile et Adolphine dans la table',[120,300,450,525],
 "La table de 1871 à Hordain. Le sixième mariage de l’année.",
 [('couple','epoux','Les mariés',"Desjardins Théophile et Leblanc Marie Adolphine, acte 63, 10 juillet","",[b(155,476,440,478,10),b(165,495,440,497,10)])],
 ["Sixième ligne des mariages : {couple|Desjardins Théophile et Leblanc Marie Adolphine, acte n° 63, le 10 juillet}."],
 [['Prouvé',"Théophile et Adolphine se marient le 10 juillet 1871."]],1800)

T('tabledecenale-naissance-george-desjardins','table-georges-1886','Trois enfants dans la table de Celles',[150,240,500,370],
 "La table de Celles-sur-Aisne. À la lettre D, trois enfants de Théophile à la suite.",
 [('soeurs','parent','Ses sœurs',"Lucie Jeanne, 8 mars 1888 ; Marie-Thérèse, 23 novembre 1889","",[b(162,298,495,298,9),b(162,317,495,317,9)]),
  ('georges','epoux','Georges',"Desjardins Georges, 15 avril 1886","",[b(162,336,495,335,9)])],
 ["{soeurs|Desjardins Lucie Jeanne, 8 mars 1888 ; Desjardins Marie-Thérèse, 23 novembre 1889}.","{georges|Desjardins Georges, 15 avril 1886}."],
 [['Prouvé',"Georges, Lucie Jeanne et Marie-Thérèse naissent à Celles entre 1886 et 1889."]],1800)

T('table-decenale-jean-baptiste1-deces','table-jean-baptiste-deces-1890','La mort de Jean-Baptiste, 1890',[215,210,530,420],
 "La table de Hordain, à la partie des décès.",
 [('mort','epoux','Sa ligne',"9. Desjardins Jean-Baptiste, acte 50, 19 septembre","L’année est celle de la table.",[b(225,394,495,396,11)])],
 ["Parmi les décès : {mort|Desjardins Jean-Baptiste, acte n° 50, le 19 septembre}."],
 [['Lu',"Jean-Baptiste Desjardins meurt à Hordain le 19 septembre 1890."]],1800)

T('tabledecenale-mariage-desjardins-telle','table-georges-mariage-1909','Georges et Marie dans la table',[95,95,500,345],
 "La table de Celles-sur-Aisne, à la partie des mariages.",
 [('couple','epoux','Les mariés',"Desjardins Georges et Telle Marie Philomène, 3 novembre 1909","",[b(195,305,495,305,11),b(195,326,495,327,11)])],
 ["{couple|Desjardins Georges et Telle Marie Philomène, le 3 novembre 1909}."],
 [['Prouvé',"Georges et Marie Philomène se marient à Celles le 3 novembre 1909."]],1800)

T('table-decennale-deces-1923-1932-celles-sur-aisne-andre-georg','table-andre-deces-1932','Deux deuils en 1932',[60,40,500,600],
 "La table des décès de Celles pour 1923-1932. La même année, la famille perd André puis la femme d’Armand.",
 [('andre','epoux','André',"Desjardins André Georges, 3 février 1932","Le frère d’Yvette, mort à dix-huit ans.",[b(100,441,475,440,11)]),
  ('franjus','temoin','Sa tante par alliance',"Franjus Marie Constance Angélina, 19 août 1932","La femme d’Armand.",[b(100,576,465,578,11)])],
 ["{andre|Desjardins André Georges, le 3 février 1932}.","{franjus|Franjus Marie Constance Angélina, le 19 août 1932}."],
 [['Prouvé',"André, frère d’Yvette, meurt le 3 février 1932."]],2000)

# Dossiers militaires de Georges et de Victor Barry (28/12).
def T2(fe,doc,n,titre,cadre,resume,liste,lignes,apports,W,aide=''):
    P(fe,doc,n,titre,cadre,resume,liste,lignes,apports,aide=aide,k=W/1000)

T2('carte-du-combattant-georges-desjardins-numero-16941-aisne','carte-combattant-georges',1,'La carte du combattant de Georges',[90,110,975,480],
 "Le bulletin rempli pour obtenir la carte d’ancien combattant. Presque tout est resté vide : seuls le numéro, le nom, la naissance et l’adresse sont portés.",
 [('numero','date','Le numéro',"Carte n° 16941","",[b(103,268,365,262,18)]),
  ('nom','epoux','Le titulaire',"Desjardins Georges","",[b(103,340,905,338,20)]),
  ('ne','lieu','La naissance',"Né à Celles-sur-Aisne, département de l’Aisne, le 15 avril 1886","",[b(103,420,970,418,17)]),
  ('adresse','lieu','L’adresse',"Celles-sur-Aisne, département de l’Aisne","Celle qu’il donne au moment de la délivrance.",[b(103,460,830,460,15)])],
 ["Carte {numero|n° 16941}. {nom|Desjardins Georges}.","{ne|Né à Celles-sur-Aisne le 15 avril 1886}. {adresse|Celles-sur-Aisne}."],
 [['Prouvé',"Georges a demandé la carte du combattant et habite alors Celles."]],1211)

T2('registre-matricule-georges-desjardins','georges-matricule-1',1,'La fiche militaire de Georges',[80,40,880,1240],
 "La page du registre matricule ouverte à 20 ans et complétée jusqu’à sa mort. Elle donne son portrait, ses régiments et la guerre.",
 [('nom','epoux','Le soldat',"Desjardins Georges, numéro matricule 905, classe 1906","",[b(95,95,560,95,42),b(585,115,855,115,18)]),
  ('ne','lieu','La naissance',"Né le 15 avril 1886 à Celles-sur-Aisne, domestique de culture","",[b(92,226,570,226,12),b(92,290,560,290,10)]),
  ('parents','parent','Les parents',"Fils de Théophile et de Leblanc Adolphine, domiciliés à Celles","",[b(92,308,570,308,10),b(92,330,560,330,10)]),
  ('portrait','inconnu','Son portrait',"Cheveux et sourcils châtain foncé, yeux noirs, front ordinaire, nez moyen, bouche petite, menton rond, visage ovale, 1 m 63","La fiche donne aussi un degré d’instruction : 3.",[[580,208,862,340]]),
  ('service','temoin','Le service',"Incorporé au 54e régiment d’infanterie le 8 octobre 1907, renvoyé le 25 septembre 1909 avec un certificat de bonne conduite","",[[80,545,572,645]]),
  ('guerre','date','La guerre',"Rappelé au 54e RI, arrivé le 4 août 1914 ; 287e RI le 11 juin 1916 ; 124e territorial le 24 décembre 1917 ; 1re classe le 14 juillet 1918 ; 5e génie le 5 novembre 1918 ; démobilisé le 4 février 1919","Il rentre à Nanteuil-sur-Marne.",[[80,648,575,798]]),
  ('domiciles','lieu','Les domiciles',"Vailly (1909), Celles (1910), Ham rue Marchande (1910), Celles (1911), Nanteuil-sur-Marne (1919), Celles","",[[580,868,850,1000]]),
  ('croix','temoin','La récompense',"Belle attitude au feu le 16 avril 1917. Blessé le 26 septembre 1914 (balle dans la mâchoire). Croix de guerre","Le 16 avril 1917 est le premier jour de l’offensive du Chemin des Dames.",[[318,1072,572,1170]])],
 ["{nom|Desjardins Georges, matricule 905, classe 1906}.","{ne|Né le 15 avril 1886 à Celles, domestique de culture}, {parents|fils de Théophile et d’Adolphine Leblanc}.","{portrait|Châtain foncé, yeux noirs, 1 m 63}.","{service|54e régiment d’infanterie de 1907 à 1909}.","{guerre|Mobilisé du 4 août 1914 au 4 février 1919}.","{domiciles|Vailly, Celles, Ham, Nanteuil-sur-Marne, Celles}.","{croix|Belle attitude au feu le 16 avril 1917, blessé par balle à la mâchoire, croix de guerre}."],
 [['Lu',"Portrait, régiments, adresses et croix de guerre."],['Prouvé',"Georges vit à Ham rue Marchande en 1910, un an après la naissance de Marcelle."]],1634)

T2('registre-matricule-georges-desjardins','georges-matricule-2',2,'La blessure et les campagnes',[80,800,850,1300],
 "La même page, avec d’autres papiers collés relevés : on lit la blessure, l’hôpital et le décompte des campagnes.",
 [('pere','parent','Père de six enfants',"Passé le 1er octobre 1923 à la plus ancienne classe de la 2e réserve comme père de six enfants","",[[80,806,575,845]]),
  ('blessure','date','La blessure',"Évacué sur l’intérieur pour blessure le 16 septembre 1914 ; à l’hôpital à Saint-Maurice (Vincennes) du 16 septembre au 5 octobre 1914","Le premier chiffre est surchargé. Plus bas, la fiche écrit « blessé le 26 septembre », ce qui ne colle pas avec l’hôpital dès le 16.",[[80,858,575,925]]),
  ('maladie','date','La maladie de 1917',"Évacué le 27 septembre 1917 pour un phlegmon au bras gauche, hôpital complémentaire n° 45 à Troyes","",[[80,928,575,975]]),
  ('campagnes','temoin','Les campagnes',"Aux armées du 4 août au 16 septembre 1914, puis du 18 octobre 1914 au 3 octobre 1918 ; intérieur jusqu’au 4 février 1919","Les périodes aux armées et de blessure comptent double pour la pension.",[[82,1075,322,1302]])],
 ["{pere|Six enfants en 1923}.","{blessure|Blessé en septembre 1914, hospitalisé à Saint-Maurice près de Vincennes}.","{maladie|Phlegmon au bras gauche en septembre 1917}.","{campagnes|Plus de quatre ans aux armées}."],
 [['Lu',"Hôpital de Saint-Maurice après la blessure de 1914, puis Troyes en 1917."],['À vérifier',"La date exacte de la blessure : la fiche se contredit (16 ou 26 septembre)."]],1631,aide='Les feuillets collés ont été relevés l’un après l’autre.')

T2('registre-matricule-georges-desjardins','georges-matricule-3',3,'Sept enfants et la mort à Soissons',[80,940,850,1160],
 "Le dernier état de la fiche, avec les ajouts d’après-guerre.",
 [('retour','date','Le retour au dépôt',"Rejoint son corps aux armées le 8 novembre 1917, rentré au dépôt le 3 octobre 1918","",[[80,955,575,1000]]),
  ('sept','parent','Sept enfants',"Libéré de toutes obligations militaires en application de l’article 58 de la loi du 31 mars 1928 (père de sept enfants) le 18 octobre 1928","",[[80,1030,565,1092]]),
  ('mort','date','La mort',"Décédé le 28 décembre 1934 à Soissons (Aisne), avis de la mairie du 28 décembre 1934","",[[80,1100,545,1150]])],
 ["{retour|Dernier retour au dépôt en octobre 1918}.","{sept|Père de sept enfants, libéré de toute obligation en 1928}.","{mort|Mort à Soissons le 28 décembre 1934}."],
 [['Prouvé',"Georges meurt à Soissons le 28 décembre 1934."],['Lu',"Sept enfants en 1928."]],1631)

T2('registre-matricule-victor-auguste-barry-mari-marcelle-classe','victor-barry-matricule',1,'Victor Barry, le mari de Marcelle',[80,60,900,1170],
 "La fiche militaire du mari de la sœur aînée de la famille : postier, sapeur en Rhénanie, rappelé en 1939.",
 [('nom','epoux','Le soldat',"Barry Victor Auguste, numéro matricule 603, classe 1922","",[b(90,125,520,125,35),b(590,125,860,125,20)]),
  ('ne','lieu','La naissance',"Né le 18 juin 1902 à Essômes-sur-Marne, résidant à Château-Thierry, employé des Postes","",[[88,200,578,283]]),
  ('parents','parent','Les parents',"Fils de Célestin Auguste et de Gervais Marthe Léontine","Le nom de la mère est une lecture probable.",[[88,286,578,312]]),
  ('metier','temoin','Métier et famille',"Profession en 1938 : chauffeur de camions ; père de deux enfants","",[[88,316,578,348]]),
  ('portrait','inconnu','Son portrait',"Cheveux châtain foncé, yeux gris, front ordinaire, nez moyen, visage ovale, 1 m 67","",[[585,196,862,340]]),
  ('rhin','date','Le service',"Incorporé le 12 mai 1922, sapeur ; renvoyé dans ses foyers le 30 mai 1923. Campagne : armée française du Rhin du 13 mai 1922 au 30 mai 1923","",[[88,532,578,650],[92,1042,325,1098]]),
  ('rappel','date','1939',"Rappelé à l’activité le 5 septembre 1939, affecté à la 502e compagnie auto","La fiche s’arrête là.",[[88,695,578,752]]),
  ('domicile','lieu','Le domicile',"30 mai 1931 : Brasles, près de Château-Thierry, avenue","",[[585,878,880,922]])],
 ["{nom|Barry Victor Auguste, matricule 603, classe 1922}.","{ne|Né en 1902 à Essômes-sur-Marne, postier}, {parents|fils de Célestin et de Marthe Léontine}.","{portrait|1 m 67, yeux gris}. {metier|Chauffeur de camions en 1938, deux enfants}.","{rhin|Sapeur dans l’armée du Rhin en 1922-1923}.","{rappel|Rappelé en septembre 1939}.","{domicile|Brasles en 1931}."],
 [['Lu',"Service en Rhénanie et rappel de 1939."]],1211)

# Dossier de Légion d’honneur de Géry (28/12). Coordonnées en pixels de l’image.
T2('legion-honneur-gery-francois-desjardins-page7-proces-verbal','gery-proces-verbal',1,'Géry, chevalier de la Légion d’honneur',[90,280,1100,1450],
 "Sous la Restauration, chaque membre de la Légion d’honneur est réinscrit sur de nouveaux registres. Le 16 février 1817, à Metz, Géry vient le faire.",
 [('jour','date','Le jour',"Seize février mil huit cent dix-sept","",[b(505,320,905,320,16)]),
  ('corps','temoin','Son corps',"L’escadron du train d’artillerie de Metz","Le train transporte les canons et les munitions.",[b(635,344,1050,344,14),b(352,370,460,370,14)]),
  ('nom','epoux','Le soldat',"Desjardins Géry François, maréchal des logis","Sous-officier, l’équivalent de sergent dans les armes à cheval.",[b(375,405,1108,408,18)]),
  ('grade','date','La décoration',"Nommé chevalier de l’ordre royal de la Légion d’honneur le vingt-cinq septembre 1814","",[b(730,470,860,470,16),b(628,498,975,498,16)]),
  ('brevet','temoin','Le brevet',"Brevet daté du 13 octobre 1814, envoyé à la grande chancellerie le 31 mars 1815","",[b(455,585,1108,578,15),b(455,605,1010,605,14)]),
  ('identite','inconnu','Ce que l’on vérifie',"Le brevet le désigne exactement sous les nom et prénoms Desjardins Géry François","",[b(515,855,1068,880,14),b(352,910,520,912,14)]),
  ('fait','lieu','Fait à Metz',"Fait à Metz le seize février 1817","",[b(375,1375,1010,1380,22)]),
  ('signature','epoux','Sa signature',"Desjardins","Géry signe de sa main.",[[118,1405,292,1458]])],
 ["{jour|Le seize février 1817}, devant le conseil d’administration de {corps|l’escadron du train d’artillerie de Metz}, comparaît {nom|Géry François Desjardins, maréchal des logis}, {grade|chevalier de la Légion d’honneur depuis le 25 septembre 1814}.","{brevet|Son brevet, daté du 13 octobre 1814, a été envoyé à la chancellerie en 1815}. {identite|Il y est désigné exactement}. {fait|Fait à Metz}. Signé : {signature|Desjardins}."],
 [['Prouvé',"Géry est chevalier de la Légion d’honneur depuis le 25 septembre 1814 et sous-officier à Metz en 1817."],['Prouvé',"Il sait signer."]],1000)

T2('legion-honneur-gery-francois-desjardins-page2-acte-de-baptem','gery-bapteme',1,'Le baptême de Géry, recopié en 1817',[60,240,1110,1100],
 "Pour son dossier, Géry fait venir de Hordain la copie de son baptême. Le maire la certifie le 23 février 1817.",
 [('date','date','Le baptême',"L’an mil sept cent septante-neuf, le vingt-huit de février, a été baptisé, né le même jour à trois heures après midi","« Septante-neuf » : soixante-dix-neuf, comme on disait dans le Nord.",[b(300,455,975,462,18),b(290,505,975,510,16),b(290,550,700,550,16)]),
  ('enfant','epoux','L’enfant',"Géry François Desjardins","",[b(540,512,810,515,18)]),
  ('pere','parent','Le père',"Fils légitime de Jean-Baptiste Desjardins, carrier de son état","La lecture du métier est probable.",[b(520,555,1090,558,16),b(290,598,460,598,14)]),
  ('mere','parent','La mère',"Et de Marie Françoise Avet, son épouse, de cette paroisse","",[b(470,598,1100,600,16)]),
  ('parrains','temoin','Parrain et marraine',"Parrain Géry Lefebvre, garçon, qui ne sait pas écrire ; marraine Pétronille Rassin, jeune fille. Le père est absent","",[b(290,645,1100,648,16),b(290,690,1000,692,15),b(290,730,870,732,15)]),
  ('cure','temoin','Le curé',"Sous-signés : Pétronille Rassin, J. B. Debrun, curé","",[b(300,815,1085,820,18)]),
  ('maire','temoin','Le maire',"Délivré à Hordain le 23 février 1817. Fardel, maire","",[b(300,918,1040,922,20),b(300,955,900,958,18),[705,1010,895,1108]])],
 ["{date|Le 28 février 1779, baptisé, né le même jour à trois heures de l’après-midi} : {enfant|Géry François Desjardins}, {pere|fils de Jean-Baptiste Desjardins}, {mere|et de Marie Françoise Avet}.","{parrains|Parrain Géry Lefebvre, marraine Pétronille Rassin}. {cure|Debrun, curé}. {maire|Copie certifiée par le maire Fardel en 1817}."],
 [['Prouvé',"Géry naît à Hordain le 28 février 1779, fils de Jean-Baptiste Desjardins et de Marie Françoise Avet."]],1000)

# Naissances (28/12).
T2('naissance-albertine-neve-1784','albertine-bapteme-1784',1,'Le baptême d’Albertine Nève',[60,40,1140,760],
 "L’acte commence en bas de la page de gauche et se termine en haut de celle de droite. Au-dessus, sur la même page, un oncle d’Albertine venait de se marier.",
 [('oncle','temoin','Un oncle se marie',"… Barbotin, jeune homme âgé de vingt-trois ans, fils de Lambert Barbotin, ménager, et de Marie Joseph Latargez … et Jeanne Thérèse Fiévez, âgée de dix-neuf ans","Le prénom du marié est à la page précédente. Sa sœur Florentine est la mère d’Albertine.",[b(160,80,575,80,12),b(160,102,560,102,12),b(160,124,560,124,12),b(160,145,580,145,12)]),
  ('date','date','La date',"L’an mil sept cent quatre-vingt-quatre, le vingt-neuf de novembre, a été baptisée","",[b(95,668,578,668,12),b(95,690,578,690,12)]),
  ('enfant','epoux','L’enfant',"Albertine Joseph Nève, née le même jour à sept heures du matin","",[b(95,712,560,712,12)]),
  ('pere','parent','Le père',"Fille légitime de Jean Mathieu Nève, ménager","Un ménager est un petit cultivateur qui tient sa maison.",[b(95,733,585,733,12),b(690,93,780,93,12)]),
  ('mere','parent','La mère',"Et de Florentine Joseph Barbotin, son épouse, de cette paroisse","",[b(780,93,1100,93,12),b(690,116,860,116,12)]),
  ('parrains','temoin','Parrain et marraine',"Parrain Pierre Joseph François, jeune homme ; marraine Albertine Joseph Barbotin, tante maternelle. Ils ne savent pas écrire","La marraine a donné son prénom à l’enfant.",[b(862,116,1090,116,12),b(690,140,1100,140,12),b(690,164,1100,164,12),b(690,188,1100,188,12)]),
  ('cure','temoin','Le père et le curé',"Le père absent. J. B. Debrun, curé","",[b(700,213,975,213,12)])],
 ["{oncle|Sur la même page, le mariage d’un fils de Lambert Barbotin et de Marie Joseph Latargez}.","{date|Le 29 novembre 1784, baptisée} : {enfant|Albertine Joseph Nève, née le même jour}, {pere|fille de Jean Mathieu Nève}, {mere|et de Florentine Joseph Barbotin}.","{parrains|Parrain Pierre Joseph François, marraine sa tante Albertine Joseph Barbotin}. {cure|Debrun, curé}."],
 [['Prouvé',"Albertine naît à Hordain le 29 novembre 1784."],['Lu',"Une tante maternelle, Albertine Joseph Barbotin."]],1393.33)

T2('naissance-felicite-caplier-1819','felicite-naissance-1819',1,'La naissance de Félicité Caplier à Iwuy',[660,390,1120,790],
 "En bas de la page de droite. Le père, vingt-deux ans, vient à la mairie le jour même.",
 [('date','date','La déclaration',"L’an dix huit cent dix neuf, le quinze de mars, à trois heures après midi, devant Jacques Albert Desvignes, maire d’Iwuy","",[b(690,410,1065,410,10),b(690,430,1070,430,10),b(690,450,1070,450,10)]),
  ('pere','parent','Le père',"Pierre Joseph Caplier, âgé de vingt-deux ans, domicilié à Iwuy","",[b(685,470,1070,470,11),b(685,488,800,488,11)]),
  ('enfant','epoux','L’enfant',"Un enfant du sexe féminin né le quinze du présent mois à dix heures du matin","",[b(800,490,1070,490,11),b(685,510,1070,510,11),b(685,530,800,530,11)]),
  ('mere','parent','La mère',"De lui déclarant et de Félicité Locquet son épouse","",[b(800,532,1070,532,11),b(685,550,790,550,11)]),
  ('prenoms','epoux','Les prénoms',"Félicité Joseph Caplier","",[b(800,570,1060,570,12),b(680,588,780,588,12)]),
  ('temoins','temoin','Les témoins',"Pierre Philippe Wiart, vingt-neuf ans, instituteur ; Jean Baptiste Sauvage, trente-huit ans, faiseur de lin","Le lin se travaillait beaucoup dans le Cambrésis.",[b(680,610,1075,610,11),b(680,632,1075,632,11),b(680,652,900,652,11)]),
  ('signe','epoux','La signature',"Pierre Joseph Caplier","Le père signe.",[[668,752,900,780]])],
 ["{date|Le 15 mars 1819 à trois heures de l’après-midi}, {pere|Pierre Joseph Caplier, 22 ans} présente {enfant|sa fille née le matin même}, {mere|de Félicité Locquet son épouse}. Prénoms : {prenoms|Félicité Joseph}.","{temoins|Témoins : un instituteur et un faiseur de lin}. {signe|Le père signe}."],
 [['Prouvé',"Félicité Caplier naît à Iwuy le 15 mars 1819, fille de Pierre Joseph Caplier et de Félicité Locquet."]],1666.67)
