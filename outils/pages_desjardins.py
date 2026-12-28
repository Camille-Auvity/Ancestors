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
  ('signe','marge','Les signatures',"Desjardins, Franjus, Leblanc","",[b(690,660,760,662,16),b(740,640,860,640,16),b(880,645,1020,648,16)])],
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
  ('deces','marge','La mort',"Décédé le 17 décembre 1921 à Saint-Denis (Seine)","",[b(105,612,480,605,11)])],
 ["{ne|Né le 18 janvier 1882 à Vailly, résidant à Celles-sur-Aisne, domestique de labour}, {parents|fils de Théophile et de Leblanc Adolphine}. {corps|Yeux gris, taille 1 mètre 57}.","{service|Incorporé au 45e régiment d’infanterie le 15 novembre 1903. Envoyé dans la disponibilité le 18 septembre 1906, avec un certificat de bonne conduite}.","{reforme|Réformé définitivement, proposé pour pension permanente 100 % le 11 janvier 1921 : infiltration du sommet droit et induration du sommet gauche, dyspnée d’effort}. {deces|Décédé le 17 décembre 1921 à Saint-Denis}."],
 [['Prouvé',"Victor François est un frère de Georges."]])

P('matricule-victor-desjardins-1902','victor-mort-1921',2,'« Mort pour la France »',[60,0,985,335],
 "La suite de la fiche : la guerre de Victor, ses réformes, et la mention que la mairie a fait ajouter en 1923.",
 [('mort','inconnu','La mention',"Avis de la mairie du 24 janvier 1923 : Mort pour la France","Il est mort trois ans après la guerre, de la maladie contractée au service.",[b(95,52,360,48,10)]),
  ('rappel','temoin','La mobilisation',"Rappelé au 67e régiment d’infanterie, arrivé le 12 août 1914. Passé au 9e régiment du génie le 1er octobre 1915","",[b(80,70,360,62,10),b(80,90,360,83,10),b(80,105,360,98,10),b(80,122,360,115,10)]),
  ('reforme','epoux','Réformé',"Réformé temporairement […] le 25 mai 1916 pour bronchite emphysémateuse persistante","Il est renvoyé chez lui le 29 mai 1916.",[b(80,152,360,148,10),b(80,168,360,164,10),b(80,182,250,178,10)]),
  ('retour','lieu','Rappelé malgré tout',"Classé service auxiliaire le 17 avril 1917 ; rappelé à la 20e section de secrétaires d’état-major","",[b(80,285,360,282,10),b(80,300,360,297,10),b(80,315,360,312,10)]),
  ('adresse','marge','La feuille collée',"Se retire à Paris, 27 rue Gassendi, 14e","",[[610,55,960,100]])],
 ["{mort|Mort pour la France} (avis de la mairie du 24 janvier 1923).","{rappel|Rappelé au 67e régiment d’infanterie, arrivé au corps le 12 août 1914, passé au 9e régiment du génie le 1er octobre 1915}. {reforme|Réformé temporairement le 25 mai 1916 pour bronchite emphysémateuse persistante}.","{retour|Classé service auxiliaire le 17 avril 1917, rappelé à la 20e section de secrétaires d’état-major}. {adresse|Se retire à Paris, 27 rue Gassendi, 14e}."],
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
  ('franjus','epoux','La femme d’Armand',"Franjus Marie Constance Angélina, 19 août 1932","",[b(85,538,435,535,11)])],
 ["Décès : {andre|Desjardins André Georges, 3 février 1932}.","{franjus|Franjus Marie Constance Angélina, 19 août 1932}."],
 [['Prouvé',"Marie Franjus, femme d’Armand, est morte à Celles en 1932."]])
