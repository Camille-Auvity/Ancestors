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
  ('parents','parent','Les parents',"Fils de Célestin Auguste et de Nervais Marthe Léontine","Même nom sur l’acte de mariage de 1923.",[[88,286,578,312]]),
  ('metier','temoin','Métier et famille',"Profession en 1938 : chauffeur de camions ; père de deux enfants","",[[88,316,578,348]]),
  ('portrait','inconnu','Son portrait',"Cheveux châtain foncé, yeux gris, front ordinaire, nez moyen, visage ovale, 1 m 67","",[[585,196,862,340]]),
  ('rhin','date','Le service',"Incorporé le 12 mai 1922, sapeur ; renvoyé dans ses foyers le 30 mai 1923. Campagne : armée française du Rhin du 13 mai 1922 au 30 mai 1923","",[[88,532,578,650],[92,1042,325,1098]]),
  ('rappel','date','1939',"Rappelé à l’activité le 5 septembre 1939, affecté à la 502e compagnie auto","La fiche s’arrête là.",[[88,695,578,752]]),
  ('domicile','lieu','Le domicile',"30 mai 1931 : Brasles, près de Château-Thierry, avenue","",[[585,878,880,922]])],
 ["{nom|Barry Victor Auguste, matricule 603, classe 1922}.","{ne|Né en 1902 à Essômes-sur-Marne, postier}, {parents|fils de Célestin et de Marthe Léontine Nervais}.","{portrait|1 m 67, yeux gris}. {metier|Chauffeur de camions en 1938, deux enfants}.","{rhin|Sapeur dans l’armée du Rhin en 1922-1923}.","{rappel|Rappelé en septembre 1939}.","{domicile|Brasles en 1931}."],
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
 [('oncle','temoin','Un oncle se marie',"… Barbotin, jeune homme âgé de vingt-trois ans, fils de Lambert Barbotin, ménager, et de Marie Joseph Latargez … et Jeanne Thérèse Fiévez, âgée de dix-neuf ans","Le prénom du marié est à la page précédente. Sa sœur Florentine est la mère d’Albertine.",[b(160,80,575,80,12),b(160,102,560,102,12),b(160,124,560,124,12),b(160,146,580,146,12),b(160,168,580,168,12),b(160,190,580,190,12)]),
  ('date','date','La date',"L’an mil sept cent quatre-vingt-quatre, le vingt-neuf de novembre, a été baptisée","",[b(95,551,578,551,12),b(95,574,578,574,12)]),
  ('enfant','epoux','L’enfant',"Albertine Joseph Nève, née le même jour à sept heures du matin","",[b(95,598,560,598,12)]),
  ('pere','parent','Le père',"Fille légitime de Jean Mathieu Nève, ménager","Un ménager est un petit cultivateur qui tient sa maison.",[b(95,621,585,621,12),b(690,93,780,93,12)]),
  ('mere','parent','La mère',"Et de Florentine Joseph Barbotin, son épouse, de cette paroisse","",[b(780,93,1100,93,12),b(690,116,860,116,12)]),
  ('parrains','temoin','Parrain et marraine',"Parrain Pierre Joseph François, jeune homme ; marraine Albertine Joseph Barbotin, tante maternelle. Ils ne savent pas écrire","La marraine a donné son prénom à l’enfant.",[b(862,116,1090,116,12),b(690,140,1100,140,12),b(690,164,1100,164,12),b(690,188,1100,188,12)]),
  ('cure','temoin','Le père et le curé',"Le père absent. J. B. Debrun, curé","",[b(700,213,975,213,12)])],
 ["{oncle|Sur la même page, le mariage d’un fils de Lambert Barbotin et de Marie Joseph Latargez}.","{date|Le 29 novembre 1784, baptisée} : {enfant|Albertine Joseph Nève, née le même jour}, {pere|fille de Jean Mathieu Nève}, {mere|et de Florentine Joseph Barbotin}.","{parrains|Parrain Pierre Joseph François, marraine sa tante Albertine Joseph Barbotin}. {cure|Debrun, curé}."],
 [['Prouvé',"Albertine naît à Hordain le 29 novembre 1784."],['Lu',"Une tante maternelle, Albertine Joseph Barbotin."]],1393.33)

T2('naissance-felicite-caplier-1819','felicite-naissance-1819',1,'La naissance de Félicité Caplier à Iwuy',[660,390,1120,790],
 "En bas de la page de droite. Le père, vingt-deux ans, vient à la mairie le jour même.",
 [('date','date','La déclaration',"L’an dix huit cent dix neuf, le quinze de mars, à trois heures après midi, devant Jacques Albert Desvignes, maire d’Iwuy","",[b(690,420,1095,420,9),b(690,436,1095,436,9),b(690,453,1095,453,9)]),
  ('pere','parent','Le père',"Pierre Joseph Caplier, âgé de vingt-deux ans, domicilié à Iwuy","",[b(675,473,1095,473,10),b(675,493,790,493,10)]),
  ('enfant','epoux','L’enfant',"Un enfant du sexe féminin né le quinze du présent mois à dix heures du matin","",[b(795,493,1095,493,10),b(675,512,1095,512,10)]),
  ('mere','parent','La mère',"De lui déclarant et de Félicité Locquet son épouse","",[b(675,529,1095,529,10)]),
  ('prenoms','epoux','Les prénoms',"Félicité Joseph Caplier","",[b(880,547,1095,547,10),b(675,567,740,567,10)]),
  ('temoins','temoin','Les témoins',"Pierre Philippe Wiart, vingt-neuf ans, instituteur ; Jean Baptiste Sauvage, trente-huit ans, faiseur de lin","Le lin se travaillait beaucoup dans le Cambrésis.",[b(675,588,1095,588,10),b(675,608,1070,608,10),b(675,628,900,628,10)]),
  ('signe','epoux','La signature',"Pierre Joseph Caplier","Le père signe.",[[668,752,900,780]])],
 ["{date|Le 15 mars 1819 à trois heures de l’après-midi}, {pere|Pierre Joseph Caplier, 22 ans} présente {enfant|sa fille née le matin même}, {mere|de Félicité Locquet son épouse}. Prénoms : {prenoms|Félicité Joseph}.","{temoins|Témoins : un instituteur et un faiseur de lin}. {signe|Le père signe}."],
 [['Prouvé',"Félicité Caplier naît à Iwuy le 15 mars 1819, fille de Pierre Joseph Caplier et de Félicité Locquet."]],1666.67)

T2('naissance-marie-zea-desjardins-1870','zea-1870-debut',1,'La naissance de Marie Zéa, le début',[620,660,1180,780],
 "L’acte n° 48 commence tout en bas de la page de droite. La suite est à la page suivante.",
 [('date','date','La date',"L’an mil huit cent soixante-dix, le quatorze du mois de juillet, à quatre heures du soir","",[b(712,704,1145,708,11),b(712,724,1145,728,11)]),
  ('maire','temoin','Le maire',"Alexandre Philippe Adrien Caudmont, maire, officier de l’état civil de la commune de Hordain","",[b(712,746,1145,752,11)]),
  ('marge','marge','La marge',"N° 48. Naissance de Desjardins Marie Zéa, 14 juillet","",[[600,718,708,790]])],
 ["{marge|N° 48, naissance de Marie Zéa Desjardins}. {date|Le 14 juillet 1870 à quatre heures du soir}, devant {maire|Alexandre Caudmont, maire de Hordain}…"],
 [['Prouvé',"L’acte est dressé à Hordain le 14 juillet 1870."]],1666.67)

T2('naissance-marie-zea-desjardins-1870','zea-1870-suite',2,'Théophile reconnaît sa fille',[140,80,600,380],
 "La suite de l’acte, en haut de la page de gauche. Les parents ne sont pas mariés : Théophile reconnaît l’enfant. Il épousera Adolphine un an plus tard.",
 [('pere','parent','Le père',"A comparu Théophile Desjardins, âgé de vingt-six ans, journalier, domicilié en cette commune, célibataire","",[b(165,142,590,136,9),b(165,160,590,154,9)]),
  ('reconnait','parent','La reconnaissance',"Il nous a présenté un enfant du sexe féminin dont il nous a déclaré se reconnaître le père","",[b(165,178,590,173,9)]),
  ('mere','parent','La mère',"Né de Adolphine Leblanc, âgée de vingt-trois ans, ménagère, célibataire","",[b(165,197,590,192,9),b(165,215,330,212,9)]),
  ('lieu','lieu','L’heure et le lieu',"Ce jour à trois heures du matin, dans sa maison d’habitation, au lieudit centre du village","Au centre de Hordain.",[b(335,213,590,210,9),b(165,236,590,230,9)]),
  ('prenom','epoux','Le prénom',"Marie Zéa","",[b(165,257,590,251,10)]),
  ('temoins','temoin','Les témoins',"Placide Cauchy, trente-sept ans, tisseur ; Désiré Huin, vingt-six ans, instituteur","",[b(165,277,590,270,9),b(165,297,590,290,9)]),
  ('signe','epoux','Il signe',"Desjardins","Théophile sait écrire son nom.",[[300,346,370,370]])],
 ["{pere|Théophile Desjardins, 26 ans, journalier, célibataire}, présente une fille et {reconnait|déclare s’en reconnaître le père}, {mere|née d’Adolphine Leblanc, 23 ans}, {lieu|au centre du village}.","Prénoms : {prenom|Marie Zéa}. {temoins|Témoins : un tisseur et un instituteur}. {signe|Théophile signe}."],
 [['Prouvé',"Marie Zéa est la fille de Théophile et d’Adolphine, née à Hordain en 1870, avant leur mariage."]],1666.67)

T2('naissance-laure-marie-desjardins-1872','laure-1872',1,'La naissance de Laure',[610,320,1100,570],
 "Acte n° 75, au milieu de la page de droite. À gauche, un cousin se marie le même mois.",
 [('cousin','temoin','Un cousin musicien',"Jacques Albert Desjardins, vingt-trois ans, né le 16 octobre 1848, musicien, épouse Marie Rosalie Dubiecquet ; petit-fils de Jacques Desjardins et de Virginie Simon","Son grand-père Jacques Philippe est un frère de Jean-Baptiste, l’aïeul de Théophile.",[[235,212,602,262]]),
  ('date','date','La déclaration',"Le treize septembre 1872 à dix heures du matin, devant Alexandre Philippe Adrien Caudmont, maire de Hordain","",[b(712,333,1088,340,8),b(712,349,1088,356,8),b(712,365,1088,372,8)]),
  ('pere','parent','Le père',"Théophile Desjardins, âgé de vingt-huit ans, journalier","",[b(712,394,1088,402,8)]),
  ('mere','parent','La mère',"Qu’hier à cinq heures du soir, Marie Adolphine Leblanc son épouse, âgée de vingt-cinq ans, ménagère, est accouchée dans son domicile","Laure est donc née le 12 septembre.",[b(712,410,1088,418,8),b(712,425,1088,433,8),b(712,441,1088,449,8)]),
  ('prenom','epoux','Le prénom',"Laure Marie","",[b(712,469,1088,474,10)]),
  ('temoins','temoin','Les témoins',"Ernest Boda, trente-six ans, tisseur ; Rémy Carcel, cinquante-six ans, épicier","",[b(712,484,1088,492,8),b(712,499,1088,507,8),b(712,514,1088,521,8)]),
  ('signe','epoux','La signature',"Desjardins","Théophile signe.",[[715,548,800,568]])],
 ["{date|Le 13 septembre 1872}, {pere|Théophile Desjardins, 28 ans}, déclare que {mere|sa femme Adolphine a accouché la veille au soir}. Prénoms : {prenom|Laure Marie}.","{temoins|Témoins : un tisseur et un épicier}. {signe|Théophile signe}.","À gauche : {cousin|le mariage d’un cousin, musicien, petit-fils de Jacques Desjardins et de Virginie Simon}."],
 [['Prouvé',"Laure naît le 12 septembre 1872, fille de Théophile et d’Adolphine."],['Lu',"Un cousin, Jacques Albert, né en 1848, est musicien."]],1666.67)

T2('naissance-marguerite-therese-desjardins-1910-celles-sur-aisn','marguerite-1910',1,'La naissance de Marguerite Thérèse',[40,130,600,800],
 "Acte n° 11 de Celles, sur la page de gauche. C’est la deuxième fille de Georges et de Marie Philomène, après le mariage.",
 [('date','date','La date',"L’an mil neuf cent dix, le deuxième jour du mois d’août, à cinq heures du soir","",[b(188,160,595,160,11),b(188,185,595,185,11)]),
  ('maire','temoin','Le maire',"Terlet Clément, chevalier du Mérite agricole, maire et officier de l’état civil de Celles-sur-Aisne","",[b(188,210,595,210,11),b(188,237,595,237,11),b(188,262,595,262,11)]),
  ('pere','parent','Le père',"Desjardins Georges, âgé de vingt-quatre ans, manouvrier, domicilié en cette commune","",[b(188,315,595,315,11),b(188,340,595,340,11),b(188,362,300,362,11)]),
  ('mere','parent','La mère',"Telle Marie Philomène, âgée de vingt-trois ans, sans profession, son épouse","La fille est née le matin même à trois heures, à Celles.",[b(188,440,595,440,11),b(188,467,595,467,11)]),
  ('prenom','epoux','Les prénoms',"Marguerite Thérèse","",[b(188,520,595,520,12)]),
  ('temoins','temoin','Les témoins',"Delaplace Élie Julien, trente-deux ans, et Danard Bénoni Auguste, trente ans, manouvriers, voisins du déclarant","",[b(188,545,595,545,11),b(188,570,595,570,11),b(188,595,595,595,11),b(188,620,595,620,11),b(188,646,595,646,11)]),
  ('signe','epoux','La signature',"Desjardins","Georges signe.",[[305,766,410,790]])],
 ["{date|Le 2 août 1910 à cinq heures du soir}, devant {maire|le maire Terlet}, {pere|Georges Desjardins, 24 ans, manouvrier}, présente une fille née le matin de {mere|Marie Philomène Telle}. Prénoms : {prenom|Marguerite Thérèse}.","{temoins|Deux voisins servent de témoins}. {signe|Georges signe}."],
 [['Prouvé',"Marguerite Thérèse naît à Celles le 2 août 1910."],['Lu',"Deux voisins de la famille : Delaplace et Danard."]],1666.67)

T2('deces-jacques-paul-tison-1776','tison-deces-1776',1,'La mort de Jacques Paul Tison, 1776',[85,80,1130,690],
 "Le curé Debrun note, en bas de la page de gauche, la mort d’un homme de soixante-dix ans. En haut à droite, une jeune femme dont Mathias Bara est l’oncle.",
 [('date','date','La date',"L’an mil sept cent septante-six, le vingt-quatre de décembre, est décédé à sept heures du matin","",[b(95,434,565,430,11),b(95,457,565,453,11)]),
  ('mort','epoux','Le défunt',"Jacques Paul Tison, âgé de septante ans","Septante : soixante-dix.",[b(95,479,565,475,11)]),
  ('femme','parent','Sa femme',"Époux de Catherine Carrain, de cette paroisse","Marie Thérèse, mariée en 1757, est fille de Marie Antoinette Cheval : Catherine Carrain est très probablement une seconde femme.",[b(95,500,565,497,11)]),
  ('enterre','lieu','L’enterrement',"Inhumé le vingt-cinq au cimetière de l’église","",[b(95,523,565,519,11),b(95,546,565,542,11)]),
  ('fils','parent','Son fils',"Jacques Tison, son fils, ouvrier","",[b(95,568,565,565,11)]),
  ('beaufils','parent','Le gendre',"Mathias Bara, son beau-fils, ouvrier","« Beau-fils » veut dire ici le mari de sa fille. Mathias a épousé Marie Thérèse Tison en 1757.",[b(95,590,565,588,11)]),
  ('signatures','inconnu','Ils ne signent pas',"Ont déclaré ne savoir écrire ni signer","",[b(95,612,565,610,11),b(95,635,565,633,11)]),
  ('nieces','temoin','Une nièce de Mathias',"Le 25 décembre, Marie Françoise Poras, vingt-deux ans, femme de Théodore Lépine, meurt ; Mathias Bara, son oncle, est présent","",[[670,85,1110,235]])],
 ["{date|Le 24 décembre 1776 au matin} meurt {mort|Jacques Paul Tison, 70 ans}, {femme|époux de Catherine Carrain}. {enterre|Il est enterré le lendemain au cimetière}, en présence de {fils|son fils Jacques} et de {beaufils|Mathias Bara, mari de sa fille}. {signatures|Aucun ne signe}.","À droite : {nieces|une nièce de Mathias meurt le lendemain}."],
 [['Lu',"Jacques Paul Tison a environ soixante-dix ans en 1776."],['Recoupé',"Mathias Bara, gendre, a épousé Marie Thérèse Tison en 1757."]],1380)

T2('deces-mathias-bara-1777','bara-deces-1777',1,'La mort de Mathias Bara, 1777',[85,70,1130,640],
 "Cinq semaines plus tard, c’est au tour de Mathias. L’acte est en bas de la page de gauche.",
 [('date','date','La date',"L’an mil sept cent septante-sept, le vingt-huit de janvier, est décédé à trois heures du matin","",[b(180,415,575,410,11),b(180,437,575,432,11)]),
  ('mort','epoux','Le défunt',"Mathias Bara, âgé de soixante ans","",[b(180,459,575,455,11)]),
  ('femme','parent','Sa femme',"Époux de Marie Thérèse Tison","",[b(180,481,575,477,11)]),
  ('enterre','lieu','L’enterrement',"Inhumé le vingt-neuf au cimetière de l’église de la paroisse","",[b(180,503,575,499,11),b(180,525,575,521,11)]),
  ('fils','parent','Son fils',"Louis Bara, son fils","",[b(180,525,575,521,11)]),
  ('beaufrere','parent','Son beau-frère',"Jacques Tison, son beau-frère, ouvrier","Il était à l’enterrement de son père en décembre.",[b(180,548,575,544,11)]),
  ('signatures','inconnu','Ils ne signent pas',"Ont déclaré ne savoir écrire ni signer","",[b(180,570,575,567,11),b(180,592,575,589,11)]),
  ('cure','temoin','Le curé',"J. B. Debrun, curé","",[b(300,617,535,614,12)])],
 ["{date|Le 28 janvier 1777} meurt {mort|Mathias Bara, 60 ans}, {femme|époux de Marie Thérèse Tison}. {enterre|Il est enterré le lendemain}, avec {fils|son fils Louis} et {beaufrere|son beau-frère Jacques Tison}. {signatures|Aucun ne signe}. {cure|Debrun, curé}."],
 [['Prouvé',"Mathias Bara meurt à Hordain le 28 janvier 1777, à soixante ans."]],1366.67)

# Mariages anciens de Hordain (28/12). Largeur passée : largeur d’image * 1000 / largeur de l’aperçu lu.
T2('mariage-neve-barbotin-1776','neve-barbotin-1776',1,'Le mariage Nève et Barbotin, avec dispense',[80,90,1310,830],
 "Le 5 novembre 1776, à Hordain, les parents d’Albertine se marient. Les familles sont parentes : il leur a fallu une dispense.",
 [('date','date','La date',"L’an mil sept cent septante-six, le cinq de novembre, après la publication de trois bans","",[b(160,428,690,428,15),b(160,458,690,458,15)]),
  ('dispense','temoin','La dispense',"Ayant obtenu dispense du quatrième degré de consanguinité, accordée et signée de M. Duhamel, vicaire général, le dix-sept octobre","Quatrième degré : des arrière-grands-parents communs, au moins d’un côté.",[b(160,564,690,564,16),b(160,598,690,598,16),b(160,632,690,632,16),b(160,666,690,666,16)]),
  ('mari','epoux','Le marié',"Jean Mathieu Nève, jeune homme, âgé de vingt-huit ans, ouvrier","",[b(850,142,1285,142,14),b(780,175,1285,175,14)]),
  ('parentsm','parent','Ses parents',"Fils de Géry Nève et de Jeanne Marie Taine, demeurant à Hordain","Les mots « d’Antoine Lambert » ont été barrés : le curé avait commencé par le père de la mariée.",[b(780,208,1285,208,14),b(780,240,1285,240,14)]),
  ('femme','epoux','La mariée',"Marie Florentine Joseph Barbotin, âgée de vingt-trois ans","",[b(1060,272,1285,272,14),b(780,306,1285,306,14)]),
  ('parentsf','parent','Ses parents',"Fille d’Antoine Lambert Barbotin, ouvrier, et de Marie Joseph Latargez","",[b(780,340,1285,340,14),b(780,373,1285,373,14)]),
  ('temoins','temoin','Les témoins',"Sébastien Joseph Dufour ; Jacques Joseph Barbotin et Martin Barbotin, frères de la mariée ; Joseph Bara, cousin du marié","",[b(780,437,1285,437,14),b(780,470,1285,470,14),b(780,500,1285,500,14),b(780,532,1285,532,14)]),
  ('signe','inconnu','Les signatures',"Les témoins signent ; les époux ne savent pas écrire","",[[780,565,1290,720]])],
 ["{date|Le 5 novembre 1776}, après les bans, {dispense|avec dispense de consanguinité}, sont mariés {mari|Jean Mathieu Nève, 28 ans}, {parentsm|fils de Géry Nève et de Jeanne Marie Taine}, et {femme|Marie Florentine Barbotin, 23 ans}, {parentsf|fille de Lambert Barbotin et de Marie Joseph Latargez}.","{temoins|Deux frères de la mariée et un cousin du marié, Joseph Bara, sont témoins}. {signe|Les époux ne signent pas}."],
 [['Prouvé',"Jean Mathieu Nève est fils de Géry Nève et de Jeanne Marie Taine."],['Prouvé',"Marie Florentine est fille de Lambert Barbotin et de Marie Joseph Latargez."]],1171.43)

T2('mariage-simon-bara-1782','simon-bara-1782',1,'Séraphin Simon épouse Catherine Bara',[80,60,1320,830],
 "Le 14 mai 1782. L’acte commence en bas de la page de gauche et finit en haut à droite. Il rattache les Simon et les Bara aux couples des années 1750.",
 [('date','date','La date',"L’an mil sept cent quatre-vingt-deux, le quatorze de mai, après la publication de trois bans","",[b(155,380,690,380,14),b(155,410,690,410,14),b(155,440,690,440,14)]),
  ('mari','epoux','Le marié',"Séraphin Simon, jeune homme, âgé de vingt-deux ans","",[b(400,662,690,662,14),b(155,692,690,692,14)]),
  ('parentsm','parent','Ses parents',"Fils de Pierre Simon, charretier de son métier, et de Marie Marguerite George, demeurant à Hordain","« Chartier » : celui qui mène les attelages.",[b(155,722,690,722,14),b(155,752,690,752,14),b(155,782,690,782,14)]),
  ('femme','epoux','La mariée',"Catherine Joseph Bara, jeune fille, âgée de vingt-trois ans","",[b(770,120,1280,120,14),b(770,150,900,150,14)]),
  ('parentsf','parent','Ses parents',"Fille de feu Mathias Bara, en son vivant ouvrier, et de Marie Thérèse Tison","Mathias est mort en 1777.",[b(900,150,1280,150,14),b(770,180,1280,180,14)]),
  ('temoins','temoin','Les témoins',"Nicolas Joseph François ; Jacques François Barbotin ; Albert Poras, cousin germain de la mariée ; Jean-Baptiste Tison","",[b(770,242,1280,242,14),b(770,272,1280,272,14),b(770,302,1280,302,14),b(770,332,1280,332,14)]),
  ('signe','inconnu','Les signatures',"Les trois premiers témoins signent ; les époux ne savent pas écrire","",[[770,400,1290,500]])],
 ["{date|Le 14 mai 1782} sont mariés {mari|Séraphin Simon, 22 ans}, {parentsm|fils de Pierre Simon, charretier, et de Marie Marguerite George}, et {femme|Catherine Bara, 23 ans}, {parentsf|fille de Mathias Bara et de Marie Thérèse Tison}.","{temoins|Parmi les témoins, un cousin germain de la mariée, Albert Poras}. {signe|Les époux ne signent pas}."],
 [['Prouvé',"Séraphin Simon est fils de Pierre Simon et de Marie Marguerite George."],['Prouvé',"Catherine Bara est fille de Mathias Bara et de Marie Thérèse Tison."]],1171.43)

T2('mariage-bara-francois-1784','bara-francois-1784',1,'Hubert Bara épouse Marie Louise François',[80,60,1320,780],
 "Le 20 janvier 1784, à Hordain. La mariée a une sœur, Jeanne Françoise, qui épousera un Desjardins : Théophile et Adolphine descendent tous deux du même Ambroise François.",
 [('date','date','La date',"L’an mil sept cent quatre-vingt-quatre, le vingt de janvier, après la publication de trois bans","",[b(185,216,710,216,15),b(185,248,710,248,15)]),
  ('mari','epoux','Le marié',"Hubert François Bara, jeune homme, âgé de vingt-huit ans","",[b(400,479,710,479,15),b(185,510,710,510,15)]),
  ('parentsm','parent','Ses parents',"Fils de Joseph Bara, ouvrier, et de feu Jeanne Marguerite Dobie","Jeanne Marguerite est morte en 1757 : il avait un an.",[b(185,542,710,542,15),b(185,574,710,574,15)]),
  ('femme','epoux','La mariée',"Marie Louise François, jeune fille, âgée de vingt-cinq ans","",[b(185,608,710,608,15),b(185,640,710,640,15),b(185,672,300,672,15)]),
  ('parentsf','parent','Ses parents',"Fille d’Ambroise François, ouvrier, et de Marie Marguerite Dupas","",[b(300,672,710,672,15),b(185,705,710,705,15)]),
  ('temoins','temoin','Les témoins',"Jean François Dupas, oncle de l’épouse ; Théodore Latargez, oncle de l’épouse ; François Joseph Poras, cousin germain de l’époux ; Pierre Joseph François, cousin germain de l’épouse","",[b(185,768,710,768,15),b(780,108,1310,108,15),b(780,138,1310,138,15),b(780,168,1310,168,15),b(780,198,1310,198,15)]),
  ('signe','inconnu','Les signatures',"Les témoins signent ; les époux ne savent pas écrire","",[[780,270,1310,400]])],
 ["{date|Le 20 janvier 1784} sont mariés {mari|Hubert François Bara, 28 ans}, {parentsm|fils de Joseph Bara et de feu Jeanne Marguerite Dobie}, et {femme|Marie Louise François, 25 ans}, {parentsf|fille d’Ambroise François et de Marie Marguerite Dupas}.","{temoins|Des oncles et des cousins des deux familles sont témoins}. {signe|Les époux ne signent pas}."],
 [['Prouvé',"Hubert Bara est fils de Joseph Bara et de Jeanne Marguerite Dobie."],['Prouvé',"Marie Louise est fille d’Ambroise François et de Marie Marguerite Dupas."]],1194.29)

T2('mariage-simon-bara-1807','simon-bara-1807',1,'Jean-Baptiste Simon épouse Marguerite Bara',[80,540,1330,850],
 "Le 20 du mois, à Hordain, sous l’Empire : c’est maintenant le maire qui marie. L’acte commence en bas de la page de gauche.",
 [('date','date','La date',"L’an dix-huit cent sept, le vingt du mois, devant le maire de Hordain","Le titre du registre et les publications indiquent novembre.",[b(130,566,690,566,13),b(130,592,690,592,13)]),
  ('mari','epoux','Le marié',"Jean-Baptiste Simon, âgé de vingt-cinq ans, né à Hordain, journalier","",[b(130,620,690,620,13),b(130,648,420,648,13)]),
  ('parentsm','parent','Ses parents',"Fils de feu Séraphin Simon et de dame Catherine Bara, présente et consentante","",[b(420,648,690,648,13),b(130,676,400,676,13)]),
  ('femme','epoux','La mariée',"Demoiselle Marguerite Bara, âgée de vingt-trois ans","",[b(400,676,690,676,13),b(130,704,330,704,13)]),
  ('parentsf','parent','Ses parents',"Fille majeure de Hubert Bara, journalier, et de Marie Louise François","L’acte écrit seulement « Françoise Louise ».",[b(330,704,690,704,13),b(130,732,300,732,13)]),
  ('mariage','date','Le mariage est prononcé',"Au nom de la loi que Simon Jean-Baptiste et la demoiselle Bara Marguerite sont unis par le mariage","",[b(770,212,1310,212,14),b(770,238,1310,238,14),b(770,264,1000,264,14)]),
  ('temoins','temoin','Les témoins',"Alexandre Testart, beau-oncle de l’épouse ; Géry Legrand, cousin germain de l’épouse ; Charles Legrand et Jacques Poras, cultivateurs","",[b(1000,264,1310,264,14),b(770,290,1310,290,14),b(770,316,1310,316,14),b(770,342,1310,342,14),b(770,368,1310,368,14),b(770,394,1310,394,14)]),
  ('autre','inconnu','Sur la même page',"Le 24 novembre, Jacques Albert Hazet, mulquinier, épouse Jeanne Catherine Desjardins, fileuse, vingt-sept ans","Son lien avec nos Desjardins n’est pas établi.",[[770,676,1310,865]])],
 ["{date|Le 20 novembre 1807} comparaissent {mari|Jean-Baptiste Simon, 25 ans}, {parentsm|fils de Séraphin Simon et de Catherine Bara}, et {femme|Marguerite Bara, 23 ans}, {parentsf|fille de Hubert Bara et de Marie Louise François}. {mariage|Le maire les unit par le mariage}.","{temoins|Des parents de la mariée sont témoins}.","{autre|Au-dessous, une Jeanne Catherine Desjardins se marie à son tour}."],
 [['Prouvé',"Jean-Baptiste Simon est fils de Séraphin Simon et de Catherine Bara."],['Prouvé',"Marguerite Bara est fille de Hubert Bara et de Marie Louise François."],['À vérifier',"Jeanne Catherine Desjardins, née vers 1780, est peut-être une sœur de Géry."]],1428.57)

T2('mariage-caplier-locquet-1818','caplier-locquet-1818',1,'Pierre Joseph Caplier épouse Félicité Locquet',[40,440,1340,880],
 "Le 4 août 1818 à Iwuy. L’acte commence en bas de la page de gauche et finit en haut à droite.",
 [('date','date','La date',"L’an dix-huit cent dix-huit, le quatre du mois d’août, à dix heures du matin, devant Jacques Albert Desvignes, maire d’Iwuy","",[b(150,458,660,458,13),b(150,482,660,482,13),b(150,507,660,507,13)]),
  ('mari','epoux','Le marié',"Pierre Joseph Caplier, âgé de vingt et un ans et six mois, tisserand, né et domicilié à Iwuy","",[b(150,532,660,532,13),b(150,557,660,557,13)]),
  ('parentsm','parent','Ses parents',"Fils majeur d’Isidore Caplier, décédé à Iwuy le deux pluviôse an douze, et de Marie Louise Merelle, présente et consentante","Pluviôse an XII : janvier 1804.",[b(150,582,660,582,13),b(150,607,660,607,13),b(150,632,300,632,13)]),
  ('femme','epoux','La mariée',"Félicité Locquet, âgée de vingt et un ans, fileuse, née et domiciliée à Iwuy","",[b(300,632,660,632,13),b(150,657,660,657,13),b(150,680,300,680,13)]),
  ('parentsf','parent','Ses parents',"Fille majeure de François Joseph Locquet, cultivateur, et de Marie Anne Joseph Dienne, présents et consentants","",[b(300,680,660,680,13),b(150,706,660,706,13)]),
  ('mariage','date','Le mariage est prononcé',"Au nom de la loi que Pierre Joseph Caplier et Félicité Locquet sont unis par le mariage","",[b(770,110,1270,110,14),b(770,135,1270,135,14),b(770,160,1270,160,14)]),
  ('temoins','temoin','Les témoins',"Jean-Baptiste Salez, meunier, beau-frère ; Jean Joseph Fassiaux, menuisier ; Pierre Joseph Marlière, mulquinier ; Pierre Philippe Wiart, instituteur","Le mulquinier tisse le lin fin.",[b(770,188,1270,188,14),b(770,212,1270,212,14),b(770,236,1270,236,14),b(770,262,1270,262,14),b(770,286,1270,286,14)]),
  ('signe','epoux','Il signe',"Pierre Joseph Caplier","Félicité ne sait pas écrire.",[[770,405,1000,450]])],
 ["{date|Le 4 août 1818} sont mariés {mari|Pierre Joseph Caplier, 21 ans, tisserand}, {parentsm|fils de feu Isidore Caplier et de Marie Louise Merelle}, et {femme|Félicité Locquet, 21 ans, fileuse}, {parentsf|fille de François Joseph Locquet et de Marie Anne Joseph Dienne}.","{mariage|Le maire les unit}. {temoins|Quatre témoins, dont l’instituteur d’Iwuy}. {signe|Le marié signe}."],
 [['Prouvé',"Pierre Joseph Caplier est fils d’Isidore Caplier (mort en 1804) et de Marie Louise Merelle."],['Prouvé',"Félicité Locquet est fille de François Joseph Locquet et de Marie Anne Joseph Dienne."]],1428.57)

T2('mariage-leblanc-tison-1821','leblanc-tison-1821',1,'Charles Henri Leblanc épouse Rosalie Tison',[40,60,700,800],
 "Le 26 novembre 1821, à Hordain : les parents de Victor Leblanc se marient. L’acte occupe la page de gauche.",
 [('date','date','La date',"L’an dix-huit cent vingt et un, le vingt-six du mois de novembre, à neuf heures du matin, devant Fardel, maire","",[b(180,150,690,152,11),b(180,175,690,177,11),b(180,197,690,199,11)]),
  ('mari','epoux','Le marié',"Charles Henri Leblanc, âgé de vingt-deux ans, carrier, né et domicilié à Hordain","Le carrier taille la pierre dans les carrières.",[b(180,217,690,221,11),b(180,242,600,246,11)]),
  ('parentsm','parent','Ses parents',"Fils mineur de François Leblanc et d’Albertine Tison ; le père est présent et consentant","",[b(600,246,690,246,11),b(180,265,690,269,11),b(180,290,420,294,11)]),
  ('femme','epoux','La mariée',"Rosalie Tison, âgée de vingt-cinq ans, fileuse, née et domiciliée à Hordain","",[b(420,294,690,294,11),b(180,312,690,316,11)]),
  ('parentsf','parent','Ses parents',"Fille majeure de François Tison et de Désirée Déo, présente et consentante","",[b(180,335,690,339,11)]),
  ('mariage','date','Le mariage est prononcé',"Au nom de la loi que Leblanc Charles Henri et Rosalie Tison sont unis par le mariage","",[b(180,582,690,590,11),b(180,605,500,612,11)]),
  ('temoins','temoin','Les témoins',"Charles Henri Nève, journalier ; Jean Noël Simon, carrier ; Alexandre Testart et Jean Philippe Plume, mulquiniers","",[b(500,606,690,610,11),b(180,628,690,635,11),b(180,650,690,656,11),b(180,672,690,678,11),b(180,695,690,700,11)]),
  ('signe','inconnu','Les signatures',"Testart et Plume signent ; les mariés ne savent pas écrire","",[[180,735,600,800]])],
 ["{date|Le 26 novembre 1821} comparaissent {mari|Charles Henri Leblanc, 22 ans, carrier}, {parentsm|fils de François Leblanc et d’Albertine Tison}, et {femme|Rosalie Tison, 25 ans, fileuse}, {parentsf|fille de François Tison et de Désirée Déo}.","{mariage|Le maire les unit}. {temoins|Quatre témoins du village}. {signe|Les mariés ne signent pas}."],
 [['Prouvé',"Charles Henri Leblanc est fils de François Leblanc et d’Albertine Tison."],['Prouvé',"Rosalie Tison est fille de François Tison et de Désirée Déo."]],1428.57)

T2('mariage-desjardins-caplier-1841','desjardins-caplier-1841',1,'Jean-Baptiste Desjardins épouse Félicité Caplier',[60,150,1340,860],
 "Le 24 novembre 1841, à Iwuy. Le marié vient de Hordain, la mariée d’Iwuy. C’est une copie soignée du registre.",
 [('date','date','La date',"L’an dix-huit cent quarante et un, le vingt-quatre novembre, à onze heures du matin, devant Charles Joseph Fiévet, adjoint d’Iwuy","",[b(175,170,680,175,11),b(175,192,680,197,11),b(175,213,680,218,11)]),
  ('mari','epoux','Le marié',"Jean-Baptiste Desjardin, âgé de vingt-cinq ans, journalier, né et domicilié à Hordain","Né en 1813, il a en réalité vingt-huit ans : l’acte se trompe.",[b(175,272,680,278,11),b(175,292,680,298,11),b(175,314,420,319,11)]),
  ('parentsm','parent','Ses parents',"Fils majeur de Jean-Baptiste, cultivateur, et d’Albertine Nève, présents et consentants","",[b(420,318,680,322,11),b(175,337,680,343,11),b(175,358,300,361,11)]),
  ('femme','epoux','La mariée',"Félicité Josèphe Capliez, âgée de vingt-deux ans et demi, journalière, née et domiciliée à Iwuy","",[b(300,361,680,365,11),b(175,378,680,384,11),b(175,398,680,404,11)]),
  ('parentsf','parent','Ses parents',"Fille majeure de Pierre Joseph, tisserand, et de Félicité Locquet","",[b(175,420,680,426,11),b(175,441,680,447,11)]),
  ('mariage','date','Le mariage est prononcé',"Au nom de la loi que Jean-Baptiste Desjardin et Félicité Josèphe Capliez sont unis par le mariage","",[b(175,720,680,726,11),b(175,740,680,746,11)]),
  ('temoins','temoin','Les témoins',"Rémi Desjardin, jardinier, oncle ; Charles Henri Desjardin, cousin ; Henri Locquet ; Casimir Grésillon, instituteur","Rémi est un frère du grand-père de Théophile.",[b(175,781,680,787,11),b(175,802,680,808,11),b(175,822,680,828,11),b(835,75,1330,80,11),b(835,98,1330,103,11),b(835,118,1330,123,11)]),
  ('signe','inconnu','Les signatures',"Signé : Desjardin, Desjardin, Desjardin, Fiévet","Henri Locquet et la mariée ne savent pas écrire.",[[880,135,1280,215]])],
 ["{date|Le 24 novembre 1841} comparaissent {mari|Jean-Baptiste Desjardin, journalier à Hordain}, {parentsm|fils de Jean-Baptiste et d’Albertine Nève}, et {femme|Félicité Capliez, journalière à Iwuy}, {parentsf|fille de Pierre Joseph et de Félicité Locquet}.","{mariage|Ils sont unis}. {temoins|Un oncle et un cousin du marié témoignent}. {signe|Trois Desjardins signent}."],
 [['Prouvé',"Jean-Baptiste et Félicité se marient à Iwuy le 24 novembre 1841, un an avant la naissance de Louis Henry Hubert."],['Prouvé',"Rémi Desjardins est l’oncle du marié."]],1428.57)

T2('mariage-leblanc-simon-1849','leblanc-simon-1849',1,'Victor Leblanc épouse Lucie Simon',[780,40,1340,900],
 "Le 27 décembre 1849, à Hordain. Ils reconnaissent le même jour leur fille Adolphine, née deux ans plus tôt : la future femme de Théophile.",
 [('date','date','La date',"L’an mil huit cent quarante-neuf, le vingt-sept décembre, à sept heures du soir, devant Charles Auguste Fardel, maire","",[b(830,70,1310,80,12),b(830,96,1310,106,12),b(830,120,1310,130,12)]),
  ('mari','epoux','Le marié',"Victor Leblanc, âgé de vingt-sept ans, journalier, né le 20 décembre 1822","",[b(830,190,1310,196,12),b(830,215,1310,222,12),b(830,240,1100,245,12)]),
  ('parentsm','parent','Ses parents',"Fils d’Henri Leblanc, journalier, cinquante et un ans, et de Rosalie Tison, fileuse, cinquante-trois ans, présents","",[b(1100,245,1310,250,12),b(830,265,1310,272,12),b(830,288,1310,295,12)]),
  ('femme','epoux','La mariée',"Lucie Adélaïde Simon, âgée de vingt-quatre ans et dix mois, fileuse, née le 27 février 1825","",[b(830,310,1310,318,12),b(830,334,1310,342,12),b(830,357,1100,364,12)]),
  ('parentsf','parent','Ses parents',"Fille de feu Jean-Baptiste Simon, mort le sept août 1849, et de Marguerite Bara, soixante-cinq ans","Le père est mort quatre mois plus tôt.",[b(1100,364,1310,370,12),b(830,378,1310,386,12),b(830,400,1310,408,12),b(830,423,1310,430,12)]),
  ('enfant','epoux','Ils légitiment leur fille',"Marie Adolphine Leblanc, née d’eux le huit décembre 1847, à une heure après midi","C’est la mère de Georges.",[b(830,545,1310,553,12),b(830,570,1310,578,12),b(830,595,1310,602,12),b(830,620,1310,626,12)]),
  ('mariage','date','Le mariage est prononcé',"Au nom de la loi que Victor Leblanc et Lucie Adélaïde Simon sont unis par mariage","",[b(830,818,1310,826,12),b(830,842,1310,848,12)]),
  ('temoins','temoin','Les témoins',"Jean-Baptiste Cauchy, maréchal ; Jean-Baptiste Tison, tisseur, oncle maternel du marié ; Jean-Baptiste Taine","",[b(830,865,1310,872,12),b(830,887,1310,894,12),b(830,910,1310,916,12)])],
 ["{date|Le 27 décembre 1849} comparaissent {mari|Victor Leblanc, 27 ans}, {parentsm|fils d’Henri Leblanc et de Rosalie Tison}, et {femme|Lucie Adélaïde Simon, 24 ans}, {parentsf|fille de feu Jean-Baptiste Simon et de Marguerite Bara}.","{enfant|Ils reconnaissent leur fille Marie Adolphine, née en 1847}. {mariage|Le maire les unit}. {temoins|Parmi les témoins, un oncle Tison}."],
 [['Prouvé',"Adolphine Leblanc est la fille de Victor et de Lucie, légitimée par ce mariage."],['Prouvé',"Jean-Baptiste Simon meurt le 7 août 1849."]],1428.57)

T2('mariage-marcelle-camille-desjardins-victor-barry-1923-celles','barry-desjardins-1923',1,'Marcelle Desjardins épouse Victor Barry',[40,200,700,990],
 "Le 3 novembre 1923, à Celles. La fille aînée de Georges, dix-huit ans, épouse un télégraphiste. Page de gauche.",
 [('date','date','La date',"Le trois novembre mil neuf cent vingt-trois, douze heures et quart","",[b(180,225,700,230,11),b(180,250,450,254,11)]),
  ('mari','epoux','Le marié',"Victor Auguste Barry, télégraphiste, né à Bourbetin, hameau d’Essômes-sur-Marne, le 18 juin 1902, domicilié à Château-Thierry","",[b(280,273,700,277,11),b(180,296,700,300,11),b(180,319,700,323,11),b(180,342,700,346,11)]),
  ('parentsm','parent','Ses parents',"Fils de Célestin Auguste Barry et de Marthe Léontine Nervais, présents et consentants","",[b(180,365,700,369,11),b(180,388,700,392,11),b(180,408,420,412,11)]),
  ('femme','epoux','La mariée',"Marcelle Camille Desjardins, sans profession, née à Ham (Somme) le 21 juin 1905, domiciliée à Celles","",[b(200,432,700,436,11),b(180,455,700,459,11),b(180,478,480,481,11)]),
  ('parentsf','parent','Ses parents',"Fille de Georges Desjardins et de Marie Philomène Telle, son épouse, présents et consentants","",[b(480,480,700,483,11),b(180,500,700,505,11),b(180,523,700,528,11)]),
  ('temoins','temoin','Les témoins',"André Barry, télégraphiste à Château-Thierry, et Henri Billois, peintre","",[b(180,702,700,708,11),b(180,727,700,733,11),b(180,750,700,756,11)]),
  ('signe','epoux','Les signatures',"V. Barry, M. Desjardins, les quatre parents, les témoins et le maire Charmaille","",[[200,870,700,990]])],
 ["{date|Le 3 novembre 1923} comparaissent {mari|Victor Barry, télégraphiste}, {parentsm|fils de Célestin Barry et de Marthe Nervais}, et {femme|Marcelle Desjardins, née à Ham en 1905}, {parentsf|fille de Georges et de Marie Philomène}.","{temoins|Un autre télégraphiste nommé Barry et un peintre sont témoins}. {signe|Tout le monde signe}."],
 [['Prouvé',"Marcelle se marie à Celles à dix-huit ans."],['Lu',"La mère de Victor s’appelle Nervais, lu aussi sur sa fiche militaire."]],1428.57)

T2('mariage-frere-theophile-desjardins-nord','armand-franjus-copie',1,'Armand Desjardins épouse Marie Franjus',[840,60,1340,820],
 "Le 12 novembre 1892, à Celles : le frère aîné de Georges se marie. L’acte commence en haut de la page de droite.",
 [('date','date','La date',"L’an mil huit cent quatre-vingt-douze, le douzième jour du mois de novembre, à onze heures du matin","",[b(880,100,1270,108,11),b(870,124,1270,132,11),b(870,148,1270,156,11),b(870,172,1270,180,11)]),
  ('maire','temoin','Le maire',"Abel Guillaume, maire de Celles-sur-Aisne, canton de Vailly","",[b(870,197,1270,205,11),b(870,221,1270,229,11),b(870,246,1270,253,11),b(870,271,1270,278,11)]),
  ('mari','epoux','Le marié',"Armand Théophile Desjardins, domestique de labour, vingt-quatre ans et dix mois, né à Hordain le 15 janvier 1868","",[b(870,325,1270,333,11),b(870,350,1270,358,11),b(870,378,1270,386,11),b(870,403,1270,411,11),b(870,427,1270,434,11)]),
  ('parents','parent','Ses parents',"Fils majeur de Théophile Desjardins, quarante-neuf ans, manouvrier, et d’Adolphine Leblanc, quarante-cinq ans, ménagère, domiciliés à Celles","",[b(870,500,1270,508,11),b(870,525,1270,533,11),b(870,550,1270,558,11),b(870,577,1270,585,11),b(870,602,1270,610,11)]),
  ('femme','epoux','La mariée',"Marie Constance Angélina Franjus, manouvrière, vingt et un ans et demi, née à Sancy le 12 mai 1871","",[b(870,652,1270,658,11),b(870,678,1270,685,11),b(870,705,1270,712,11),b(870,730,1270,737,11),b(870,755,1270,762,11),b(870,780,1270,787,11)])],
 ["{date|Le 12 novembre 1892}, devant {maire|le maire de Celles}, comparaissent {mari|Armand Desjardins, domestique de labour}, {parents|fils de Théophile et d’Adolphine}, et {femme|Marie Franjus, manouvrière}."],
 [['Prouvé',"Armand, frère de Georges, se marie à Celles en 1892."]],1428.57)

# Journaux de marche (28/12).
T2('journal-54e-ri-1914-09-02-au-06','j54-debut-septembre',1,'Le 54e avant la blessure',[80,80,1340,960],
 "Le journal du régiment de Georges, du 2 au 6 septembre 1914. En quatre jours il recule, puis se bat à Beauzée, en Meuse.",
 [('deux','date','Mercredi 2 septembre',"Le 2e bataillon reçoit l’ordre d’établir une ligne de résistance de la ferme Fayel à la cote 315… L’artillerie ennemie canonne Montfaucon et les tranchées. Aucune perte","",[b(230,140,690,140,45),b(230,355,690,355,70)]),
  ('trois','date','Jeudi 3 septembre',"Le régiment est alerté à 2 h 35, la division se porte sur Aubréville et Parois… Cantonnement à Jubécourt","",[[225,485,690,700]]),
  ('quatre','date','Vendredi 4 et samedi 5',"Départ de Jubécourt à 5 h… Départ de Fleury-sur-Aire à 5 h 25 sur Beauzée, où le régiment fournit les avant-postes","",[[225,735,690,955]]),
  ('six','date','Dimanche 6 septembre',"Dès 6 h 30 la Papeterie ouvre le feu sur des groupes ennemis sortant de Bulainville-Nubécourt… La Papeterie est attaquée de plus en plus fortement","La Papeterie : un moulin à papier tenu par le régiment, à Beauzée.",[[860,212,1340,505]]),
  ('contre','temoin','L’attaque annoncée',"À 13 h 30, l’attaque annoncée de la 40e division, de l’ouest à l’est, qui doit entraîner la ligne du 54e","",[[860,730,1340,960]])],
 ["{deux|Le 2 septembre, sous le canon à Montfaucon}. {trois|Le 3, marche vers Jubécourt}. {quatre|Le 4 et le 5, vers Beauzée}.","{six|Le 6 septembre au matin, les Allemands attaquent la Papeterie de Beauzée}. {contre|L’après-midi, on attend la contre-attaque}."],
 [['Prouvé',"Le 6 septembre 1914, le 54e se bat à Beauzée."],['À vérifier',"Georges a pu être blessé dans ce combat : sa fiche ne donne pas le jour avec certitude."]],1428.57,
 aide='La suite du 6 septembre est à la page suivante.')

T2('journal-54e-ri-1914-09-02-au-06','j54-six-septembre',2,'Le soir du 6 septembre 1914',[190,130,690,900],
 "La fin du récit de la journée. La page de droite est restée blanche.",
 [('colonel','temoin','Le colonel',"Le colonel ne dispose plus que de deux sections intactes et de quelques éléments de la compagnie hors rang, avec lesquels marche le drapeau","",[[200,140,660,240]]),
  ('papeterie','date','La Papeterie',"Le colonel lance ces deux sections sur la Papeterie ; le lieutenant Gallin s’empare des passerelles, rétablit le combat et s’y maintient jusqu’à la fin du jour","",[[200,248,660,470]]),
  ('artillerie','inconnu','Le canon',"L’attaque du 155e a été arrêtée net par l’artillerie allemande","",[[200,472,660,555]]),
  ('signal','date','Au signal de Beauzée',"Le combat est acharné ; le 3e bataillon se maintient difficilement jusqu’à 16 heures","",[[200,558,660,780]]),
  ('soir','lieu','La nuit',"À 20 h 30, ordre d’aller cantonner à Amblaincourt. La moitié des unités environ est dispersée","",[[200,783,660,888]])],
 ["{colonel|Il ne reste au colonel que deux sections}. {papeterie|Elles reprennent la Papeterie}. {artillerie|Ailleurs, le canon arrête l’attaque}.","{signal|Au signal de Beauzée, on tient jusqu’à 16 heures}. {soir|Le soir, la moitié des hommes est dispersée}."],
 [['Lu',"Le 6 septembre a été très dur : la moitié des unités est dispersée."]],1428.57)

T2('journal-54e-ri-1914-09-11-au-16','j54-mi-septembre',1,'La semaine de la blessure',[80,250,1350,960],
 "Le 54e du 11 au 16 septembre. La fiche de Georges le dit hospitalisé à Saint-Maurice à partir du 16.",
 [('onze','date','Vendredi 11 septembre',"Nuit et matinée très calmes jusqu’à 8 heures… La troupe est fatiguée. La canonnade ennemie reprend modérément","",[[215,265,690,490]]),
  ('douze','date','Samedi 12 septembre',"Le régiment reçoit l’ordre de tenir ferme ses positions ; les tranchées sont renforcées… pluie et vent violent","",[[215,520,690,775]]),
  ('treize','date','Dimanche 13 septembre',"Les patrouilles envoyées au lever du jour ne trouvent plus le contact de l’ennemi","",[[215,800,690,955]]),
  ('marche','lieu','Lundi 14 et mardi 15',"Marche sur Lempire, puis départ sur Nixéville et Thierville ; position d’attente à Bras ; l’ennemi est signalé au bois des Caures ; cantonnement à Douaumont","Douaumont, célèbre deux ans plus tard à Verdun.",[[860,460,1350,710]]),
  ('seize','date','Mercredi 16 septembre',"À 5 h le régiment est rassemblé dans le ravin au nord-ouest de Douaumont… puis reçoit l’ordre de retourner cantonner à Douaumont","",[[855,740,1340,955]])],
 ["{onze|Le 11, calme et fatigue}. {douze|Le 12, pluie et tranchées}. {treize|Le 13, l’ennemi a disparu}.","{marche|Le 14 et le 15, marche vers Verdun}. {seize|Le 16, près de Douaumont}."],
 [['Lu',"Autour du 16 septembre, le 54e est à Douaumont : la retraite allemande de la Marne l’a fait avancer."]],1428.57)

T2('journal-287e-ri-1917-04-ordres-attaque','j287-ordres',1,'Les ordres pour le 16 avril 1917',[215,100,1360,880],
 "Le 287e, régiment de Georges en 1917, doit passer l’Aisne et percer. Le journal recopie l’ordre du Chemin des Dames.",
 [('passage','lieu','Le passage de l’Aisne',"La colonne passera par les passerelles 4, 5 et 6 et le pont de bateaux ; rassemblement au nord de l’Aisne","",[[222,455,690,645]]),
  ('tete','temoin','L’ordre de marche',"À partir de H + 3, le bataillon Veyssière en tête, à 500 mètres de la 69e division","",[[222,655,690,880]]),
  ('mission','date','La mission',"La rupture a été obtenue. Le 287e, en liaison avec le 154e et le 155e, s’élève entre le bois de Prouvais et le bois Claque-Dents, contourne Prouvais par le nord","L’ordre suppose que la première ligne allemande aura déjà cédé.",[[878,170,1345,405]]),
  ('objectif','lieu','L’objectif',"Tenir le mont d’Asfeld, la route Proviseux-Plesnoy, le bois des Ormes","",[[878,530,1345,740]])],
 ["{passage|Franchir l’Aisne par des passerelles}, {tete|puis avancer en colonnes derrière la 69e division}.","{mission|Contourner Prouvais après la percée}, {objectif|et tenir le mont d’Asfeld}."],
 [['Lu',"Le 287e devait exploiter une percée qui n’a pas eu lieu comme prévu."]],1428.57)

T2('journal-287e-ri-1917-04-17-au-20','j287-apres',1,'Les jours qui suivent l’attaque',[60,100,1350,950],
 "Du 17 au 20 avril 1917, au Chemin des Dames. L’attaque s’est heurtée aux défenses allemandes ; le 287e s’accroche et perd des hommes.",
 [('pertes17','date','Le 17 avril',"L’artillerie allemande est très active. Tués : 3 sergents, 3 caporaux, 27 soldats ; blessés : 4 caporaux, 44 soldats","",[[225,320,690,520]]),
  ('contre','date','La contre-attaque du 18',"À 16 heures, après un bombardement d’une extrême violence, l’ennemi déclenche une forte contre-attaque, repoussée par les tirs de barrage et les mitrailleuses","",[[225,515,690,860]]),
  ('pertes18','inconnu','Les pertes du 18',"Tués : 1 adjudant, 1 sergent fourrier, 3 sergents, 1 caporal, 16 soldats ; blessés : 56 soldats… ; disparus : 1 caporal et 5 soldats","",[[225,835,690,945]]),
  ('ravitaillement','temoin','Le 19 avril',"Situation sans changement. L’artillerie française ne semble pas riposter avec toute l’énergie désirable. Le ravitaillement est extrêmement difficile","Le reproche est écrit noir sur blanc.",[[878,200,1340,460]]),
  ('vingt','date','Le 20 avril',"Par ordre, l’organisation du secteur est modifiée : deux régiments accolés, le 155e à droite, le 287e à gauche","",[[878,690,1345,915]])],
 ["{pertes17|Le 17, trente-trois morts}. {contre|Le 18, la contre-attaque est repoussée}, {pertes18|avec de nouvelles pertes}.","{ravitaillement|Le 19, les hommes manquent de tout}. {vingt|Le 20, le secteur est réorganisé}."],
 [['Lu',"La fiche de Georges le dit « de belle attitude au feu » le 16 avril 1917."]],1428.57)

# Plans du cadastre (28/12). Aperçu de 1400 pixels de large pour des images de 3000.
T2('cadastre-celles-carrieres-1831','plan-carrieres-1831',1,'Le hameau des Carrières, à Celles',[60,40,1340,900],
 "La feuille du cadastre de 1831 qui montre les Carrières, où vit la famille de Georges quand André naît, en 1913. Chaque bande est un champ ou un jardin, les taches roses sont des maisons.",
 [('titre','lieu','La feuille',"Celles, section B 2, des Grands Ouis, 2e feuille, du n° 382 au n° 1104","",[[145,85,365,255]]),
  ('hameau','lieu','Les Carrières',"Les Carrières","Le nom vient des carrières de pierre. Victor Leblanc, grand-père d’Armand et de Georges, est tailleur de pierres à Celles en 1892.",[[1085,755,1155,775]]),
  ('maisons','maison','Les maisons',"Un petit groupe de bâtiments le long du chemin","La maison de la famille n’est pas identifiée.",[[1108,670,1195,750],[1042,803,1068,822]]),
  ('dessous','lieu','Au-dessus des maisons',"Au dessous des Carrières","Des parcelles en lanières, très étroites.",[[1015,655,1118,678]])],
 ["{titre|Celles, section B, 2e feuille}. {hameau|Les Carrières} : {maisons|quelques maisons le long du chemin}, sous {dessous|les champs en lanières}."],
 [['Prouvé',"La famille de Georges vit au hameau des Carrières en 1913."]],2142.86)

T2('cadastre-hordain-grande-route-1851','plan-grande-route-1851',1,'La grande route de Hordain, 1851',[60,30,1340,880],
 "La première feuille du plan du village. En bas, la route de Cambrai à Valenciennes ; en haut, l’Escaut. Jean-Baptiste et Félicité tiennent leur cabaret « au Pavé ».",
 [('titre','lieu','La feuille',"Hordain, section A dite du Village, 1re feuille, au 2000e","Levée en 1851.",[[1085,295,1250,455]]),
  ('route','lieu','La grande route',"Route nationale n° 29, de Cambrai à Valenciennes","Un bon emplacement pour un cabaret : tout ce qui passe s’arrête.",[b(100,822,1350,836,10)]),
  ('pave','maison','Au Pavé',"Au Pavé","Jean-Baptiste Desjardins y est jardinier et cabaretier entre 1844 et 1858.",[[820,725,915,752]]),
  ('maisons','maison','Les maisons du bord de route',"Quelques bâtiments espacés le long de la chaussée","La maison exacte des Desjardins n’est pas identifiée.",[[545,798,600,826],[645,785,692,826],[800,798,902,828],[1068,788,1138,834]]),
  ('eau','lieu','L’Escaut',"L’Escaut","La rivière, canalisée, borde la commune.",[[470,90,560,140]])],
 ["{titre|Hordain, section A, 1re feuille}. {route|La route de Cambrai à Valenciennes} traverse le bas du plan, avec {maisons|quelques maisons} au lieu-dit {pave|Au Pavé}. En haut, {eau|l’Escaut}."],
 [['Lu',"Le lieu-dit Au Pavé borde la grande route."],['Prouvé',"Jean-Baptiste et Félicité vivent sur la grande route, au Pavé."]],2142.86)

T2('cadastre-hordain-village-1851','plan-village-1851',1,'Le village de Hordain, 1851',[40,30,1360,900],
 "La deuxième feuille : le village maison par maison. C’est dans ces rues que vivent les Desjardins, les Simon, les Bara et les Leblanc.",
 [('titre','lieu','La feuille',"Hordain, section A dite du Village, 2e feuille, au 1000e","",[[990,640,1145,790]]),
  ('place','lieu','La place et l’église',"L’église et la place","Les baptêmes et les mariages d’avant la Révolution se font ici.",[[558,368,692,420]]),
  ('culeau','maison','La rue du Culeau',"Rue du Culeau","Les actes écrivent « rue du Culot » : Albert Desjardins et sa famille y vivent en 1824 et 1826.",[b(863,276,1000,246,10),b(1000,246,1128,215,10)]),
  ('pont','maison','La rue du Pont',"Rue du Pont","Jean-Baptiste Simon, grand-père d’Adolphine Leblanc, y meurt en 1849.",[b(870,322,1095,308,9),b(1095,308,1200,232,9),b(1200,232,1260,142,9)]),
  ('iwuy','lieu','La rue d’Iwuy',"Rue d’Iwuy","La route vers Iwuy, où Jean-Baptiste va se marier en 1841.",[b(200,462,430,395,9),b(430,395,572,426,9)])],
 ["{titre|Hordain, section A, 2e feuille}. Au centre, {place|l’église et la place}. {culeau|La rue du Culeau}, {pont|la rue du Pont}, {iwuy|la rue d’Iwuy}."],
 [['Recoupé',"La « rue du Culot » des actes est la rue du Culeau du plan."],['Lu',"La rue du Pont, où meurt Jean-Baptiste Simon."]],2142.86)
