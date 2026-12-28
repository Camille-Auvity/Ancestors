"""Papiers Auvity annotés (nuit du 28/12). Coordonnées lues sur l'image affichée : S(f) les ramène à l'image d'origine."""
from pages import page,SI,montage

def Z(f,liste):
    """[x0,y0,x1,y1] lus sur une image affichée réduite ; f = facteur vers l'image d'origine."""
    return [[round(v*f) for v in z] for z in liste]
def pg(cle,fe,titre,cadre,resume,passages,lignes,f,n=1,**k):
    """passages = (clé, type, libellé, texte, note, zones affichées)."""
    page(cle,fe,SI+f'{fe}-{n}.jpg',titre,[round(v*f) for v in cadre],resume,
         [(a,b,c,d,e,Z(f,z)) for a,b,c,d,e,z in passages],lignes,**k)

# ---------- Fiches matricules
pg('av-victor-matricule','registre-matricule-victor-auvity',"La fiche militaire de Victor : la balle de 1914",[95,0,1180,1998],
 "Une fiche remplie de 1913 à 1940. Victor est blessé à l’épaule dès le troisième mois de la guerre, puis part pour l’Orient.",
 [('ne','epoux','Sa naissance',"Né le 22 septembre 1893, à Préveranges","",[[135,185,750,228]]),
  ('parents','parent','Ses parents',"fils de Louis et de Dagois Catherine, domiciliés à Saint-Dizier-les-Domaines","La fiche écrit « Dajois ».",[[135,283,750,332]]),
  ('signa','doute','Son signalement',"Cheveux noirs, yeux bleu clair, front moyen, nez rectiligne, visage long, taille 1 m 65","",[[765,212,1140,328]]),
  ('inc','date','L’incorporation',"Incorporé à compter du 26 novembre 1913, arrivé au corps le 27 dudit","Il est au 152e régiment d’infanterie quand la guerre commence.",[[135,590,750,625]]),
  ('aux','doute','Le service auxiliaire',"blessure par balle ayant laissé dans la région scapulaire gauche postérieure une cicatrice adhérente et peu douloureuse (blessure de guerre)","La « région scapulaire » est l’omoplate.",[[135,625,750,790]]),
  ('arti','lieu','Artillerie, puis train',"Passé au 12e régiment d’artillerie le 5 juin 1915, à la 20e section de secrétaires d’état-major le 16 janvier 1917, au service auto à Orléans le 27 janvier 1917","",[[135,825,750,935]]),
  ('blesse','date','La blessure',"Blessé le 31 octobre 1914, évacué. Entré à l’hôpital de Saint-Dié le 31 octobre, sorti le 14 décembre 1914 ; à Lons-le-Saunier jusqu’au 18 janvier 1915","Puis un mois de convalescence.",[[100,1295,750,1372]]),
  ('orient','lieu','L’Orient',"Parti en Orient le 18 juillet 1917. Rentré en France le 13 avril 1919","La fiche ne dit pas où en Orient.",[[100,1372,750,1408]]),
  ('pension','temoin','La pension',"pension permanente augmentée à 20 % … éclats métalliques inclus dans la région thoracique postérieure gauche","Commission de réforme de Limoges, 12 juin 1930. Les éclats sont restés en lui.",[[115,1433,750,1600]]),
  ('paludisme','doute','Le paludisme',"Paludisme ancien sans séquelles appréciables","Sans doute attrapé en Orient.",[[115,1628,750,1668]]),
  ('lieux','lieu','Ses adresses',"4 juin 1921 à Genouillac, village de Pommeroux ; 5 mai 1929 à Châtelus-Malvaleix, à Chereix ; août 1937 à Ladapeyre, domestique chez Garraud","Les dernières lignes sont au crayon et pâles.",[[755,1055,1140,1208]]),
  ('rappel','date','1939',"Rappelé à l’activité le 6 septembre 1939, affecté à la commission de réquisition hippique n° 132, renvoyé dans ses foyers le 8 septembre 1939","À 46 ans, pour les chevaux.",[[115,1885,750,1978]]),
  ('enfants','parent','Le tampon',"Passé à la plus ancienne classe de la 2e réserve comme père de 2 enfants, 6 mars 1940","Les raisons de ce chiffre ne sont pas connues.",[[115,1838,750,1885]])],
 ["{ne|Né le 22 septembre 1893, à Préveranges}, canton de Châteaumeillant, département du Cher, résidant à Saint-Dizier-les-Domaines […], {parents|fils de Louis et de Dagois Catherine}.",
  "{signa|Cheveux noirs, yeux bleu clair, front moyen, nez rectiligne, visage long. Taille : 1 mètre 65.}",
  "{inc|Incorporé à compter du 26 novembre 1913, arrivé au corps le 27 dudit}. {aux|Classé dans le service auxiliaire pour « blessure par balle ayant laissé dans la région scapulaire gauche postérieure une cicatrice adhérente et peu douloureuse » (blessure de guerre)} […]",
  "{arti|Passé au 12e régiment d’artillerie le 5 juin 1915, puis à la 20e section de secrétaires d’état-major et de recrutement le 16 janvier 1917, au dépôt du service auto à Orléans le 27 janvier 1917} […]",
  "{blesse|Blessé le 31 octobre 1914, évacué, entré à l’hôpital de Saint-Dié […] sorti le 18 janvier 1915, parti en convalescence d’un mois}. {orient|Parti en Orient le 18 juillet 1917. Rentré en France le 13 avril 1919.}",
  "{pension|Pension permanente augmentée à 20 % […] cicatrice profondément déprimée avec perte de substance de l’omoplate gauche, plusieurs petits éclats métalliques inclus}. {paludisme|Paludisme ancien sans séquelles appréciables.}",
  "{lieux|4 juin 1921 Genouillac, village de Pommeroux ; 5 mai 1929 Châtelus-Malvaleix à Chereix ; août 1937 Ladapeyre, domestique chez Mr Garraud.}",
  "{enfants|Passé à la plus ancienne classe de la 2e réserve comme père de 2 enfants, le 6 mars 1940.} {rappel|Rappelé le 6 septembre 1939, affecté à la commission de réquisition hippique n° 132, renvoyé le 8 septembre 1939.}"],
 1.2,date='1913-1940',lieu='Guéret (Creuse)',cote='Archives départementales de la Creuse, registre matricule, classe 1913, matricule 719',
 apports=[['Lu',"La blessure, l’Orient, la pension et les adresses."],['Lecture incertaine',"La commune de la première adresse de 1921."]],
 mots=[['Service auxiliaire',"Apte à servir, mais pas au combat."],['Réquisition hippique',"La saisie des chevaux pour l’armée."]])

pg('av-jean-matricule','registre-matricule-jean-auvity-frere-victor',"La fiche militaire de Jean : quatre ans prisonnier",[100,0,1290,1900],
 "Frère de Victor. Parti le 3 août 1914, disparu dès le 20 septembre, il rentre d’Allemagne en janvier 1919.",
 [('ne','epoux','Sa naissance',"Né le 18 juin 1886, à Préveranges ; cultivateur, à Boussac-Bourg","",[[150,290,850,375]]),
  ('parents','parent','Ses parents',"fils de Louis et de Dagois Catherine, domiciliés à Boussac-Bourg","",[[150,420,850,490]]),
  ('signa','doute','Son signalement',"sourcils noirs, yeux gris, front large, menton rond, visage ovale, taille 1 m 64","Degré d’instruction : 0, il ne sait ni lire ni écrire.",[[855,270,1270,540]]),
  ('soutien','parent','Soutien de famille',"Classé « soutien de famille »","En 1908.",[[150,600,790,670]]),
  ('inc','date','Le service',"Incorporé au 78e régiment d’infanterie à compter du 8 octobre 1908. Envoyé dans la disponibilité le 25 septembre 1910","",[[135,760,850,890]]),
  ('mob','date','La mobilisation',"Rappelé à l’activité par décret du 1er août 1914. Arrivé au corps le 3 août 1914","",[[135,910,850,985]]),
  ('disparu','lieu','Disparu à Touvent',"Disparu le 20 septembre 1914 à Touvent (Oise). Fait prisonnier, interné à Schneidemühl (Allemagne)","Ce jour-là, le journal du 278e raconte que les Allemands ont cerné son bataillon dans le ravin de Touvent.",[[135,1010,850,1075]]),
  ('retour','date','Le retour',"Rapatrié d’Allemagne le 23 janvier 1919. Envoyé en congé de démobilisation le 3 avril 1919. Se retire à Clugnat","",[[135,1072,850,1170]]),
  ('medailles','temoin','Les médailles',"Médaille de la victoire et commémorative","",[[480,1475,850,1505]]),
  ('camp','temoin','Le décompte',"Contre l’Allemagne, du 3 août au 20 septembre 1914 ; en captivité, du 21 septembre 1914 au 22 janvier 1919","Sept semaines au front, plus de quatre ans prisonnier.",[[135,1455,480,1580]]),
  ('adresses','lieu','Ses adresses',"19 novembre 1912 à Malleret ; 11 août 1925 à Clugnat, village de Châtres d’en Bas, chez Martinet","",[[840,1215,1262,1300]])],
 ["{ne|Né le 18 juin 1886, à Préveranges}, département du Cher, résidant à Boussac-Bourg, {parents|fils de Louis et de Dagois Catherine}.",
  "{signa|Sourcils noirs, yeux gris, front large, nez moyen, bouche moyenne, menton rond, visage ovale. Taille 1 m 64.} {soutien|Soutien de famille.}",
  "{inc|Incorporé au 78e d’infanterie à compter du 8 octobre 1908 […]}. {mob|Rappelé par le décret de mobilisation du 1er août 1914, arrivé au corps le 3 août 1914.}",
  "{disparu|Disparu le 20 septembre 1914 à Touvent (Oise), avis ministériel du 14 février 1915. Fait prisonnier, interné à Schneidemühl, Allemagne.} {retour|Rapatrié d’Allemagne le 23 janvier 1919. Rentré au dépôt le 27 mars 1919. Envoyé le 3 avril 1919 en congé illimité de démobilisation. Se retire à Clugnat, Creuse.}",
  "{camp|Contre l’Allemagne : aux armées du 3 août au 20 septembre 1914. En captivité : du 21 septembre 1914 au 22 janvier 1919.} {medailles|Médaille de la victoire et commémorative.}",
  "{adresses|19-11-12, Malleret ; 11 août 25, Clugnat, village de Châtres d’en Bas, chez Martinet.}"],
 1.2,date='1907-1935',lieu='Guéret (Creuse)',cote='Archives départementales de la Creuse, registre matricule, classe 1906, matricule 1558',
 apports=[['Lu',"Le service, la captivité et les adresses."],['Lecture incertaine',"Le nom « Martinet » de la ferme."]],
 mots=[['Soutien de famille',"Un fils dont les parents ont besoin pour vivre : il fait un service plus court."]])

pg('av-ferdinand-matricule','registre-matricule-ferdinand-auvity-frere-victor',"La fiche militaire de Ferdinand : réformé après un mois",[100,0,1450,1900],
 "Frère de Victor. Rappelé le 3 août 1914, il est réformé dès septembre pour une bronchite chronique.",
 [('ne','epoux','Sa naissance',"Né le 16 février 1888, à Préveranges ; résidant à Boussac-Bourg, cultivateur","",[[160,290,875,395]]),
  ('parents','parent','Ses parents',"fils de Louis et de Dagois Catherine, domiciliés à Boussac-Bourg","",[[160,420,875,495]]),
  ('signa','doute','Son signalement',"cheveux châtains, yeux bleu jaunâtre, visage osseux, taille 1 m 59","Degré d’instruction : 0.",[[895,240,1325,545]]),
  ('inc','date','Le service',"Incorporé au 78e régiment d’infanterie à compter du 6 octobre 1909. Passé au 12e escadron du train le 23 février 1911. Envoyé dans la disponibilité le 24 septembre 1911","",[[160,795,875,955]]),
  ('reforme','doute','La réforme',"Réforme n° 2 pour bronchite chronique, commission spéciale de réforme de Guéret du 2 septembre 1914. Maintenu réformé le 28 avril 1915","La réforme n° 2 : sans pension, le mal n’est pas lié au service.",[[160,955,875,1010],[160,1100,875,1150]]),
  ('mob','date','La mobilisation',"Rappelé à l’activité par décret du 1er août 1914, arrivé au corps le 3 août 1914","",[[160,1010,875,1100]]),
  ('camp','temoin','La campagne',"Campagne contre l’Allemagne du 3 août au 2 septembre 1914","",[[160,1155,875,1215],[155,1520,495,1585]]),
  ('adresses','lieu','Ses adresses',"20 octobre 1911 à Guéret ; 1er juin 1913 à Domérat, château de Givrette (Allier)","Rien après 1913.",[[885,1255,1325,1350]])],
 ["{ne|Né le 16 février 1888, à Préveranges}, département du Cher, résidant à Boussac-Bourg, {parents|fils de Louis et de Dagois Catherine}.",
  "{signa|Cheveux châtains, yeux bleu jaunâtre, front rectiligne et petit, visage osseux. Taille 1 m 59.}",
  "{inc|Incorporé au 78e d’infanterie à compter du 6 octobre 1909. Passé au 12e escadron du train le 23 février 1911. Envoyé dans la disponibilité le 24 septembre 1911.}",
  "{reforme|Réforme n° 2 pour bronchite chronique par la commission spéciale de réforme de Guéret du 2 septembre 1914 ; maintenu réformé le 28 avril 1915.} {mob|Rappelé à l’activité par décret de mobilisation du 1er août 1914, arrivé au corps le 3 août 1914.}",
  "{camp|Campagne contre l’Allemagne du 3 août 1914 au 2 septembre 1914.}",
  "{adresses|20/10/1911, Guéret ; 1er juin 1913, Domérat, château de Givrette (Allier).}"],
 1.2,date='1909-1915',lieu='Guéret (Creuse)',cote='Archives départementales de la Creuse, registre matricule, classe 1908, matricule 592',
 apports=[['Lu',"Le service, la réforme et les deux adresses."],['Lecture incertaine',"Le nom du château de Givrette."]],
 mots=[['Escadron du train',"Les transports de l’armée, avec des chevaux."]])

pg('av-paul-matricule','registre-matricule-paul-auvity-frere-victor',"La fiche militaire de Paul : prisonnier à dix-neuf ans",[85,0,1270,1650],
 "Le plus jeune frère de Victor mobilisé en 14-18. Incorporé en mai 1917, pris en juillet 1918 dans l’Aisne.",
 [('ne','epoux','Sa naissance',"Né le 1er novembre 1898, à Préveranges ; cultivateur, à Saint-Dizier","",[[150,245,810,355]]),
  ('parents','parent','Ses parents',"fils de Louis et de Dagois Catherine, domiciliés à Saint-Dizier-les-Domaines","",[[150,360,810,425]]),
  ('signa','doute','Son signalement',"cheveux châtain clair, yeux gris bleu, visage ovale, taille 1 m 66","",[[825,240,1230,425]]),
  ('inc','date','L’incorporation',"Incorporé le 3 mai 1917. Passé au 126e régiment d’infanterie, puis au 201e le 19 juin 1918","",[[120,720,810,815]]),
  ('disparu','lieu','Disparu',"Disparu le 25 juillet 1918 à Plessier-Huleu (Aisne). Interné en Allemagne","Le journal du 201e régiment le nomme dans la liste des disparus de ce jour.",[[120,820,810,865]]),
  ('retour','date','Le retour',"Rapatrié le 24 janvier 1919. Renvoyé dans ses foyers le 7 juin 1920","",[[120,865,810,905],[120,1055,810,1105]]),
  ('courtine','doute','Une note',"Passé au détachement du camp de La Courtine le 17 avril 1919","La Courtine est un grand camp militaire de Creuse.",[[120,985,810,1055]]),
  ('mob39','date','1939',"Rappelé le 2 septembre 1939 à la commission de réquisition n° 132, renvoyé le 3 septembre ; rappelé à nouveau au dépôt le 12 février 1940","",[[120,1130,830,1270]]),
  ('agri','temoin','Affecté à la terre',"Classé dans l’affectation spéciale au titre des services agricoles de la Creuse comme cultivateur, décision du 1er avril 1940","Comme son frère Alphonse, renvoyé à la ferme en 1940.",[[120,1272,830,1375]]),
  ('adresses','lieu','Ses adresses',"13 août 1921 à Genouillac, village de Pommeroux ; avril 1938, même adresse","Victor y habite aussi en juin 1921.",[[830,1225,1210,1330]])],
 ["{ne|Né le 1er novembre 1898, à Préveranges}, département du Cher, résidant à Saint-Dizier, {parents|fils de Louis et de Dagois Catherine}.",
  "{signa|Cheveux châtain clair, yeux gris bleu, front vertical, nez rectiligne, visage ovale. Taille 1 m 66.}",
  "{inc|Incorporé le 3 mai 1917 […]. Passé au 126e régiment d’infanterie le 7 janvier 1918 ; passé au 201e régiment d’infanterie le 19 juin 1918.} {disparu|Disparu le 25 juillet 1918 à Plessier-Huleu (Aisne). Interné en Allemagne.} {retour|Rapatrié le 24 janvier 1919.} […] {courtine|Passé au détachement du camp de La Courtine le 17 avril 1919.}",
  "{mob39|Rappelé à l’activité […] 1939, affecté à la commission de réquisition n° 132 ; rappelé le 12 février 1940, au dépôt d’infanterie 133.} {agri|Classé dans l’affectation spéciale au titre des services agricoles de la Creuse comme cultivateur, décision de la 13e région n° 17632 du 1er avril 1940. Rayé des contrôles le 14 avril 1940.}",
  "{adresses|13 août 1921, Genouillac, village de Pommeroux ; avril 1938, même adresse.}"],
 1.2,date='1917-1940',lieu='Guéret (Creuse)',cote='Archives départementales de la Creuse, registre matricule, classe 1918, matricule 534',
 apports=[['Lu',"La disparition, le retour et la guerre de 1939-1940."],['Lecture incertaine',"Les dates de 1939, rayées et réécrites."]])

pg('av-louis1857-matricule','registre-matricule-louis-auvity-1857',"1877 : Louis, tisserand, ajourné pour faiblesse",[60,120,1900,1400],
 "Le registre du Cher met plusieurs conscrits sur la même double page. La ligne de Louis est la troisième.",
 [('ligne','epoux','Son numéro',"N° 1503, numéro 3 au tirage, canton de Châteaumeillant","",[[100,740,345,930]]),
  ('nom','epoux','Son état civil',"Auvity, Louis, né le 17 janvier 1857 à Préveranges, résidant à Préveranges","",[[352,715,645,800]]),
  ('parents','parent','Ses parents',"fils de Gabriel et de Cotineau Françoise, domiciliés à Préveranges","Ils sont bien les parents connus : c’est le bon Louis.",[[352,795,645,862]]),
  ('taille','doute','Taille et métier',"1 m 57 ; tisserand ; instruction : 0","Il ne sait ni lire ni écrire.",[[645,755,720,905]]),
  ('faible','doute','La décision',"Ajourné à une 2e année, service auxiliaire, faiblesse","",[[720,750,830,890]]),
  ('passe','date','La réserve',"Passé dans la réserve de l’armée active le 1er juillet 1883, dans l’armée territoriale le 1er juillet 1887","Aucun régiment n’est noté : il n’a pas fait de service actif.",[[1275,715,1500,745],[1275,912,1590,935],[1660,815,1760,840]])],
 ["N° {ligne|1503, tirage n° 3, Châteaumeillant}. {nom|Auvity, Louis, né le 17 janvier 1857 à Préveranges, résidant à Préveranges}, canton de Châteaumeillant, département du Cher ; {parents|fils de Gabriel et de Cotineau Françoise, domiciliés à Préveranges}.",
  "{taille|Taille 1 mètre 57, tisserand, instruction 0.} {faible|Ajourné à une 2e année, service auxiliaire : faiblesse.}",
  "{passe|Passé dans la réserve de l’armée active le 1er juillet 1883. Passé dans l’armée territoriale le 1er juillet 1887.}"],
 1,date='1877-1887',lieu='Cher',
 apports=[['Lu',"Sa taille, son métier, la décision et ses parents."]],
 mots=[['Ajourné',"Renvoyé à l’année suivante : il n’était pas jugé assez fort."],['Service auxiliaire',"Des tâches sans combattre, rarement demandées en temps de paix."]])

# ---------- Journaux de régiment
pg('278e-1914','journal-278e-ri-1914-09',"Septembre 1914 : autour de la ferme de Touvent",[0,0,2000,1466],
 "Le 278e régiment d’infanterie, dont Jean fait très probablement partie, tient les abords de Touvent (Oise) du 15 au 18 septembre. Jean disparaît deux jours plus tard, le 20.",
 [('dep','date','15 septembre',"Départ de Tougent à 3 heures 30 ; la brigade va se placer en réserve","Le secrétaire écrit « Tougent » ; la carte écrit « Touvent ».",[[330,705,965,750],[320,748,965,840]]),
  ('canon','doute','Sous la canonnade',"à la suite d’une canonnade ennemie le régiment est arrêté dans le fond du ravin","",[[335,995,940,1085]]),
  ('feu','doute','17 septembre : le feu',"le 5e bataillon se reporte à la ferme de Tougent et toute la journée subit un feu intense de l’artillerie, plusieurs blessés","",[[1255,435,1960,560]]),
  ('demolir','lieu','18 septembre : la ferme',"il subit un feu violent des grosses pièces de l’artillerie ennemie qui cherche à démolir la ferme","Un capitaine et un lieutenant y sont blessés.",[[1255,1115,1960,1275]]),
  ('tranchees','temoin','Les tranchées',"le 6e bataillon […] occupe ses tranchées pendant toute la journée","C’est ce bataillon qui sera pris presque en entier le 20.",[[1255,830,1960,1030]])],
 ["{dep|15 septembre. Départ de Tougent à 3 heures 30, la brigade va se placer en réserve dans le ravin à l’est de la ferme de la Faloise […].}",
  "{canon|À 13 heures 15, à la suite d’une canonnade ennemie, le régiment est arrêté dans le fond du ravin.}",
  "17 septembre. {feu|Dès 5 heures, le 5e bataillon se reporte à la ferme de Tougent et toute la journée subit un feu intense de l’artillerie, plusieurs blessés.}",
  "18 septembre. {tranchees|Le 6e bataillon […] s’est retranché en arrière des crêtes au sud de Puiseux ; il occupe ses tranchées pendant toute la journée} […] {demolir|le 5e bataillon […] subit un feu violent des grosses pièces de l’artillerie ennemie qui cherche à démolir la ferme.}"],
 1,date='15 au 18 septembre 1914',lieu='Touvent (Oise)',cote='Service historique de la Défense, journal du 278e régiment d’infanterie, vue 12',
 aide='Le journal de marche raconte au jour le jour ce que fait le régiment. Il ne nomme presque jamais les simples soldats.',
 apports=[['Lu',"Les positions du 278e autour de Touvent avant le 20 septembre."],['Très probable',"Que Jean soit dans ce régiment : sa fiche dit « régiment d’infanterie de Guéret »."]])

pg('201e-1918a','journal-201e-ri-1918-07-22-au-25',"Juillet 1918 : la crête du Plessier",[120,190,1115,1500],
 "Le 201e régiment, celui de Paul, a pris la crête à côté du village de Plessier-Huleu (Aisne). Le journal donne les consignes et les pertes, trois jours avant sa capture.",
 [('tenir','date','La consigne',"Il faut tenir le village à tout prix","",[[400,505,1100,570]]),
  ('mitr','doute','Les mitrailleuses',"Mise en place de mitrailleuses vers le petit bois au nord-est de la Garenne du Plessier ; il faut s’attendre à des contre-attaques","",[[400,665,1125,855]]),
  ('pertes1','temoin','Les pertes du jour',"Tués : 3. Blessés : 79. Disparu : 1","",[[540,1050,1060,1090]]),
  ('pertes2','temoin','Le lendemain',"Tués : 13. Blessés : 166. Disparus : 3","",[[470,1190,1060,1225]])],
 ["[…] Durant la journée le régiment s’organise sur ses positions et s’étaye fortement sur la crête si laborieusement conquise, et dont l’importance n’échappe à personne. {tenir|Il faut tenir le village à tout prix}, veiller aux points délicats (chemin creux qui sort au nord-est du village, bois du Plessier). {mitr|Mise en place de mitrailleuses vers le petit bois au nord-est de la Garenne du Plessier ; il faut s’attendre à des contre-attaques et se tenir prêt à les briser immédiatement.}",
  "[…] {pertes1|Tués : 3. Blessés : 79. Disparu : 1.}","1443e journée. Voir compte rendu spécial joint. {pertes2|Tués : 13. Blessés : 166. Disparus : 3.}"],
 1,date='22 au 25 juillet 1918',lieu='Plessier-Huleu (Aisne)',cote='Service historique de la Défense, journal du 201e régiment d’infanterie, vue 154',
 mots=[['1443e journée',"Le secrétaire compte les jours depuis le début de la guerre."]],
 apports=[['Lu',"La position, la consigne et les pertes."]])

pg('201e-1918b','journal-201e-ri-1918-07-25-au-26',"25 juillet 1918 : 120 disparus",[190,285,1045,1480],
 "Le soir du 25 juillet, il manque des hommes pour reprendre les positions. Paul fait partie des 120 disparus.",
 [('faute','doute','Faute d’hommes',"la reprise de la station et des anciennes positions à l’est n’étaient plus possibles faute d’hommes","",[[345,305,1040,425]]),
  ('releve','date','La relève',"Le régiment sera relevé le lendemain soir par des éléments de la 25e division","",[[345,445,1040,575]]),
  ('pertes','temoin','Les pertes du 25',"Tués : 4. Blessés : 27. Disparus : 120","Paul est nommé dans la liste des disparus, sur une autre page du journal.",[[500,740,960,775]])],
 ["[…] être exécutées pour la reprise de la station {faute|et des anciennes positions à l’est n’étaient plus possibles faute d’hommes}.",
  "Dans la soirée le lieutenant-colonel est averti que {releve|le régiment sera relevé le lendemain soir par des éléments de la 25e D.I.} […]",
  "{pertes|Tués : 4. Blessés : 27. Disparus : 120.}","26 juillet. 1446e journée. […] Rien à signaler pendant la journée. La relève commencera dès la nuit."],
 1,date='25 et 26 juillet 1918',lieu='Plessier-Huleu (Aisne)',cote='Service historique de la Défense, journal du 201e régiment d’infanterie, vue 159',
 apports=[['Lu',"Les pertes du 25 juillet."]])

# ---------- Actes
_m,m1,m2=montage('Dagois-deces-1797-montage.jpg',[(SI+'deces-michel-dagois-1797-1.jpg',(1000,890,1900,1215)),(SI+'deces-michel-dagois-1797-2.jpg',(70,60,975,510))])
page('dagois-1797','deces-michel-dagois-1797',_m,"Frimaire an VI : la mort de Michel Dagois",[0,0,905,789],
 "L’acte commence au bas d’une page et se termine en haut de la suivante : les deux morceaux sont mis bout à bout.",
 [('marge','date','Dans la marge',"Décès Michel Dagois","",[m1(1010,990,1190,985,65)]),
  ('date','date','La date',"aujourd’hui douze frimaire an six","Le 2 décembre 1797.",[m1(1225,942,1890,922,17),m1(1225,973,1890,954,17)]),
  ('adjoint','temoin','L’officier',"Maurice Bord, adjoint municipal","Les témoins ne savent pas signer.",[m1(1225,1004,1885,987,15),m1(1225,1033,1880,1016,15)]),
  ('temoins','temoin','Les témoins',"Louis Morat, âgé de trente deux ans, et Pierre Bourlaud, âgé de quarante quatre ans, cultivateurs","Lecture probable des noms.",[m1(1225,1135,1860,1122,15),m1(1225,1164,1885,1152,15),m1(1225,1192,1885,1182,15)]),
  ('mort','epoux','Le défunt',"Michel Dagois, âgé de cinquante ans, époux de Françoise Thomas","",[m2(75,150,960,160,19),m2(75,186,960,196,19)]),
  ('heure','lieu','Chez lui, à Louze',"décédé ce jourd’hui deux heures du matin dans sa maison de Louze","Louze est aujourd’hui l’Ouze, à Préveranges.",[m2(75,222,960,232,19),m2(75,258,960,268,19)])],
 ["{marge|Décès Michel Dagois.} {date|Aujourd’hui douze frimaire an six de la République}, huit heures du matin, pardevant moi {adjoint|Maurice Bord, adjoint municipal} de la commune de Préveranges, […] sont comparus {temoins|Louis Morat âgé de trente deux ans et Pierre Bourlaud âgé de quarante quatre ans, cultivateurs en cette commune}, lesquels m’ont déclaré que {mort|Michel Dagois, âgé de cinquante ans, époux de Françoise Thomas}, {heure|est décédé ce jourd’hui deux heures du matin dans sa maison de Louze en cette commune}. […]"],
 cote='Archives départementales du Cher, Préveranges, registre de l’an VI, 3E 702, vues 290 et 291',
 apports=[['Lu',"La date, l’âge, le lieu et la femme."],['Inconnu',"La cause de la mort."]])

page('barbe-1788','naissance-barbe-auvity-1788',SI+'naissance-barbe-auvity-1788-1.jpg',"Novembre 1788 : Barbe, à Domière",[240,150,1100,520],
 "Sur le registre de Mesples (Allier), la petite Barbe est baptisée le jour de sa naissance. C’est une des preuves que Gilbert vivait à Domière.",
 [('marge','date','Dans la marge',"Bapt. Barbe Auvity","",[[255,185,365,300]]),
  ('date','date','La date',"L’an mil sept cent quatre vingt huit le seize novembre","",[[380,175,1055,200]]),
  ('enfant','epoux','L’enfant',"a été baptisée […] Barbe née d’aujourd’hui","",[[375,205,1075,235]]),
  ('parents','parent','Les parents',"du légitime mariage de Gilbert Auvity journalier à Domière, de cette paroisse, et de Marie Martinat","",[[370,238,1080,300]]),
  ('parrains','temoin','Le parrain et la marraine',"le parrain a été François Martinat, la marraine Barbe Martinat, frère et sœur, cousin et cousine de ladite enfant","Des Martinat, donc la famille de la mère.",[[370,298,1085,368]]),
  ('cure','temoin','Le curé',"Chaumeton, curé","Lecture du nom. Personne d’autre ne sait signer.",[[730,370,1080,405]])],
 ["{marge|Bapt. Barbe Auvity.} {date|L’an mil sept cent quatre vingt huit le seize novembre} {enfant|a été baptisée par moi soussigné Barbe née d’aujourd’hui}, {parents|du légitime mariage de Gilbert Auvity journalier à Domière de cette paroisse, et de Marie Martinat}. {parrains|Le parrain a été François Martinat, la marraine Barbe Martinat, frère et sœur, cousin et cousine de la dite enfant}, qui ont déclaré ne savoir signer, de ce interpellés. {cure|Chaumeton curé}."],
 cote='Archives départementales de l’Allier, Mesples, 2 MI EC179/1, vue 268',
 apports=[['Lu',"Barbe, ses parents et ses parrain et marraine."],['Déduction',"Que ce Gilbert soit le Gilbert baptisé à Préveranges en 1760."]])

page('touzet-1813','naissance-marguerite-touzet-1813',SI+'naissance-marguerite-touzet-1813-1.jpg',"Juin 1813 : Marguerite Touzet, au moulin",[1010,610,1920,1300],
 "La mère de Françoise Cotineau naît au moulin des Paumes, à Préveranges. La sage-femme la présente au maire.",
 [('date','date','La date',"L’an mil huit cent treize le vingt un juin","",[[1195,600,1880,642]]),
  ('sage','temoin','La sage-femme',"Madelaine Soubrat, sage femme de cette commune","",[[1185,730,1890,805]]),
  ('lieu','lieu','Née la veille au moulin',"née d’hier sur les cinq heures du soir au moulin des Paumes","Elle naît donc le 20 juin.",[[1180,805,1890,870]]),
  ('parents','parent','Les parents',"du légitime mariage de Jean Touzet mallié et de Catherine Boursau son épouse","Un « mallié » est ici probablement un meunier ou un foulonnier.",[[1175,870,1890,940]]),
  ('enfant','epoux','Le prénom',"Marguerite Touzé","",[[1180,938,1500,975]]),
  ('temoins','temoin','Les témoins',"François Guilmain, laboureur, et Jean Bernard, laboureur","",[[1180,1003,1870,1085]])],
 ["{date|L’an mil huit cent treize le vingt un juin} pardevant nous […] maire […] de la commune de Préveranges, département du Cher, est comparue à trois heures du soir {sage|Madelaine Soubrat, sage femme de cette commune}, laquelle nous a présenté un enfant du sexe féminin {lieu|né d’hier sur les cinq heures du soir au moulin des Paumes} en cette commune, {parents|du légitime mariage de Jean Touzé mallié et de Catherine Boursau son épouse}, et auquel elle a déclaré donner le prénom de {enfant|Marguerite Touzé}. […] En présence de {temoins|François Guilmain, laboureur, âgé de trente trois ans, et de Jean Bernard, âgé de quarante huit ans, aussi laboureur} […]"],
 cote='Archives départementales du Cher, Préveranges, naissances de 1813, 3E 705, vue 282',
 apports=[['Lu',"La date, le moulin et les parents."],['Lecture incertaine',"Le métier du père."]])

page('jdagois-1814','naissance-jean-dagois-1814',SI+'naissance-jean-dagois-1814-1.jpg',"Juillet 1814 : Jean Dagois, à Louze",[1040,540,1920,1030],
 "Le père de Catherine Dagois naît à Louze, chez Charles, tisserand.",
 [('date','date','La date',"L’an mil huit cent quatorze le douze juillet","",[[1210,565,1900,605]]),
  ('sage','temoin','La sage-femme',"Anne Moutat, sage femme","Lecture probable.",[[1200,650,1900,722]]),
  ('enfant','epoux','Né la veille',"un enfant du sexe masculin né d’hier environ les huit heures du soir au lieu de Louze","Jean est donc né le 11 juillet.",[[1190,725,1900,798]]),
  ('parents','parent','Les parents',"du légitime mariage de Charles Dagois tisserand et de Catherine Duplaix son épouse","",[[1180,765,1890,840]]),
  ('temoins','temoin','Les oncles témoins',"Jean Dagois tisserand, âgé de trente six ans, Jean Dagois journalier, âgé de vingt trois ans","Deux témoins de même nom que l’enfant, sans doute des parents.",[[1170,850,1880,940]])],
 ["{date|L’an mil huit cent quatorze le douze juillet} pardevant nous […] maire […] de la commune de Préveranges […] est comparue à huit heures du matin {sage|Anne Moutat, sage femme de cette commune}, laquelle nous a présenté {enfant|un enfant du sexe masculin né d’hier environ les huit heures du soir au lieu de Louze}, {parents|du légitime mariage de Charles Dagois tisserand et de Catherine Duplaix son épouse}, et auquel elle a déclaré donner le prénom de Jean ; les dites présentations et déclarations faites en présence de {temoins|Jean Dagois tisserand âgé de trente six ans, de Jean Dagois journalier âgé de vingt trois ans} […]"],
 cote='Archives départementales du Cher, Préveranges, naissances de 1814, 3E 705, vue 321',
 apports=[['Lu',"La date, les parents et les témoins."],['À noter',"Un registre de tirage au sort le dit né le 13 juillet ; l’acte fait foi."]])

page('alphonse-1901','naissance-alphonse-auvity-1901-frere-victor-saint-saturnin',SI+'naissance-alphonse-auvity-1901-frere-victor-saint-saturnin-1.jpg',"Janvier 1901 : Alphonse, au Petit Mallet",[210,75,1060,825],
 "Le frère de Victor naît à Saint-Saturnin, l’année où la famille y est fermière. La marge a gardé sa mort, en 1980.",
 [('enfant','epoux','La naissance',"un enfant du sexe masculin, né à Saint-Saturnin, le treize du mois de janvier mil neuf cent un à quatre heures du matin","",[[480,300,1030,403]]),
  ('pere','parent','Le père',"du sieur Auvity Louis, âgé de quarante trois ans, profession de cultivateur","",[[480,378,1030,455]]),
  ('mere','parent','La mère',"Dagois Catherine, son épouse, âgée de quarante deux ans, ménagère","",[[480,436,1030,505]]),
  ('prenom','epoux','Le prénom',"le prénom d’Alphonse","",[[480,528,1000,566]]),
  ('temoins','temoin','Les témoins',"Beaufrère Louis, instituteur, et Prat Antoine, garde champêtre","Lecture probable des noms.",[[470,562,1040,722]]),
  ('marge','date','La mort, en marge',"Décédé à Châtelus-Malvaleix (Creuse) le 26 mars 1980","Ajouté à Bourges le 25 avril 1980.",[[232,505,478,640]])],
 ["N° 4. L’an mil neuf cent un, le treize du mois de janvier à huit heures du matin, par devant nous […] est comparue Bourdeau Jeanne, sage femme […] laquelle nous a présenté {enfant|un enfant du sexe masculin, né à Saint-Saturnin, le treize du mois de janvier mil neuf cent un à quatre heures du matin}, {pere|du sieur Auvity Louis, âgé de quarante trois ans, profession de cultivateur}, et de {mere|Dagois Catherine son épouse, âgée de quarante deux ans, profession de ménagère}, demeurant à Saint-Saturnin, auquel enfant le comparant a déclaré donner {prenom|le prénom d’Alphonse}. Les dites déclaration et présentation faites en présence de {temoins|Beaufrère Louis, âgé de quarante un ans, instituteur, et de Prat Antoine, âgé de soixante deux ans, garde champêtre} […]",
  "En marge : {marge|Décédé à Châtelus Malvaleix (Creuse) le 26 mars 1980. Bges le 25-4-80.}"],
 cote='Archives départementales du Cher, Saint-Saturnin, naissances de 1901, 3E 6812, vue 99',
 apports=[['Lu',"La date, les parents et la mort en marge."]])

page('louze-1861','recensement-1861-louze',SI+'recensement-1861-louze-1.jpg',"1861 : les Dagois de Louze",[0,0,2000,1440],
 "Soixante ans après la mort de Michel, on trouve encore plusieurs foyers Dagois au hameau de Louze. Aucun acte lu ne dit leur parenté avec lui.",
 [('veuve','parent','Une veuve Dagois',"Dagois Marguerite, propriétaire, veuve, 44 ans","",[[250,995,865,1030]]),
  ('jean','parent','Son fils Dagois',"Dagois Jean, son fils, 6 ans","",[[225,1145,865,1180]]),
  ('francoise','parent','Une autre veuve',"Dagois Françoise, propriétaire, veuve, 59 ans (âge de lecture probable)","",[[225,1185,865,1220]]),
  ('louis','epoux','Un tisserand',"Dagois Louis, tisserand, 23 ans ; Guillemain Françoise sa femme ; Dagois François leur fils, 1 an","Tisserand, comme Michel et Charles avant lui.",[[1215,470,1810,592]])],
 ["{veuve|Dagois Marguerite, propriétaire, veuve, 44 ans} […] {jean|Dagois Jean, son fils, 6}. {francoise|Dagois Françoise, propriétaire, veuve, 59 (?)}.",
  "{louis|Dagois Louis, tisserand, marié, 23 ; Guillemain Françoise, sa femme, 27 ; Dagois François, leur fils, 1 an.}"],
 cote='Archives départementales du Cher, recensement de Préveranges, 1861, 6 M 0009, vue 11',
 apports=[['Lu',"Les noms, âges et métiers."],['Inconnu',"Leur lien avec nos Dagois."]])

page('contrats-thomas-1770','table-contrats-thomas-1770',SI+'table-contrats-thomas-1770-1.jpg',"Table des contrats : Françoise Thomas, février 1770",[60,100,1945,1100],
 "L’enregistrement a tenu une table alphabétique des contrats de mariage passés devant notaire. La ligne du 6 février 1770 est très probablement celle de Françoise, qui épouse Michel Dagois vingt jours plus tard.",
 [('ligne','epoux','Sa ligne',"Thomas Françoise, laboureuse, Saint-Palais","",[[100,438,590,474]]),
  ('somme','doute','La somme',"89 livres","La colonne des biens mobiliers.",[[1250,420,1370,453]]),
  ('date','date','La date et le notaire',"6 février 1770, Bellaigue","Le notaire Bellaigue.",[[1385,420,1605,453]])],
 ["{ligne|Thomas Françoise, lab[oureuse], Saint-Palais}. Biens du mari : néant ; biens de la femme : néant ; {somme|89}. Contrat du {date|6 février 1770, Bellaigue}."],
 cote='Archives départementales du Cher, table des contrats de mariage, Préveranges, 2 C 1164, vue 35',
 apports=[['Très probable',"Que ce contrat soit celui de Françoise."],['À chercher',"Le contrat lui-même chez le notaire Bellaigue."]],
 mots=[['Contrat de mariage',"Un acte chez le notaire qui fixe ce que chacun apporte."]])

page('contrats-dagois-1770','table-contrats-dagois-1770',SI+'table-contrats-dagois-1770-1.jpg',"Table des contrats : un Dagois charron, février 1770",[60,90,1650,700],
 "Le même jour, chez le même notaire, un Dagois charron de Préveranges. La table a laissé son prénom en blanc.",
 [('ligne','epoux','La ligne',"Dagoix […], charron, Préveranges","Prénom en blanc.",[[100,362,580,395]]),
  ('date','date','La date et le notaire',"6 février 1770, Bellaigue","La même date que la ligne de Françoise Thomas.",[[1385,340,1615,374]])],
 ["{ligne|Dagoix […], charron, Préveranges}. Contrat du {date|6 février 1770, Bellaigue}."],
 cote='Archives départementales du Cher, table des contrats de mariage, Préveranges, 2 C 1164, vue 12',
 apports=[['Très probable',"Que ce soit Michel."],['Lecture probable',"Le métier de charron."]])

page('contrats-duplaix-1784','table-contrats-duplaix-1784',SI+'table-contrats-duplaix-1784-1.jpg',"Table des contrats : Jean Duplaix, février 1784",[80,95,1600,1530],
 "Jean Duplaix, tisserand, passe contrat la veille de son mariage.",
 [('ligne','epoux','La ligne',"Duplaix Jean, tisserand, Préveranges","",[[110,1190,600,1228]]),
  ('date','date','La date',"16 (février 1784), Deschampeaux","La mention « dudit » renvoie au mois de la ligne du dessus.",[[1305,1188,1540,1222]])],
 ["{ligne|Duplaix Jean, tisserand, Préveranges}. Contrat du {date|16 dudit, Deschampeaux}."],
 cote='Archives départementales du Cher, table des contrats de mariage, Châteaumeillant, 2 C 440, vue 12',
 apports=[['Très probable',"Que ce soit le père de Catherine Duplaix."]])

page('contrats-ripon-1839','table-contrats-ripon-1839',SI+'table-contrats-ripon-1839-1.jpg',"Table des contrats : Marie Ripon, février 1839",[60,140,1910,800],
 "Le contrat de Marie Rupon et de Jean Dagois, enregistré le jour même.",
 [('epouse','epoux','Elle',"Ripon Marie, à Saint-Marien","Le nom s’écrit Ripon ici, Rupon en 1873.",[[100,612,600,665]]),
  ('mari','epoux','Lui',"Dagois Jean","",[[610,620,735,662]]),
  ('date','date','La date et le notaire',"25 février 1839, Chambraud ; enregistré le 25 février 1839","",[[1270,625,1600,695]])],
 ["{epouse|Ripon Marie, à Saint-Marien} ; rappel du nom du mari : {mari|Dagois Jean}. Contrat du {date|25 février 1839, Chambraud, enregistré le 25 février 1839}."],
 cote='Archives départementales du Cher, table des contrats de mariage, 135e folio',
 apports=[['Lu',"Les noms, la date et le notaire."],['À chercher',"Le contrat chez le notaire Chambraud."]])

pg('cotineau-brun-1786','mariage-cotineau-brun-1786',"Février 1786 : Michel Cotineau et Jeanne Brun",[190,80,1860,1200],
 "Un journalier et une domestique orpheline se marient à Saint-Saturnin. Elle est sous la tutelle de son oncle depuis 1779.",
 [('date','date','La date',"le vingt unième jour de février 1786","",[[370,300,1010,370]]),
  ('mari','epoux','Lui',"Michel Cotineau, journalier, fils majeur de Gilbert Cotineau et de Françoise Vallet, de Préveranges","",[[370,372,1010,455]]),
  ('femme','epoux','Elle',"Jeanne Brun, domestique, fille mineure de défunt Silvain Brun, laboureur, et de défunte Marie Peronnet","Orpheline des deux parents.",[[370,438,1010,522]]),
  ('tuteur','parent','Son tuteur',"Denis Peronnet, laboureur au village de la Côte, son oncle","",[[370,522,1010,592]]),
  ('temoins','temoin','La famille présente',"Pierre Bridier et Claude Vallet, cousins de l’époux ; Antoine Peronnet, oncle, et Denis Brun, frère de l’épouse","Le frère est domestique à Saint-Priest.",[[1185,125,1745,300]]),
  ('tutelle','date','La tutelle',"Denis Peronnet, tuteur nommé en justice à Châteaumeillant le 19 juin 1779","Une piste : l’acte de tutelle donnerait l’inventaire des parents.",[[1185,505,1745,605]])],
 ["{date|L’an mil sept cent quatre vingt six le vingt unième jour de février}, […] mariage entre {mari|Michel Cotineau, journalier, fils majeur de Gilbert Cotineau aussi journalier et de Françoise Vallet de la paroisse de Préveranges} d’une part, et {femme|Jeanne Brun domestique fille mineure de défunt Silvain Brun laboureur et de défunte Marie Peronnet}, {tuteur|procédante sous l’autorité de Denis Peronnet laboureur au village de la Côte son oncle et son tuteur} […]",
  "[…] en présence de {temoins|Pierre Bridier journalier, Claude Vallet aussi journalier […] cousins de l’époux, et de Antoine Peronnet laboureur […] oncle de l’épouse, de Denis Brun domestique […] son frère} […] {tutelle|Denis Peronnet tuteur de l’épouse nommé en justice à Châteaumeillant le dix neuf juin mil sept cent soixante dix neuf}."],
 1,cote='Archives départementales du Cher, Saint-Saturnin, 3E 809, vue 222',
 apports=[['Lu',"Les noms des parents, du tuteur et des témoins."],['À chercher',"La tutelle de 1779 à la justice de Châteaumeillant."]])

pg('touzet-boursault-1812','mariage-touzet-boursault-1812',"Août 1812 : Claude Touzet et Catherine Boursault",[100,150,1860,1340],
 "Catherine est veuve d’un foulon depuis un an. Claude Touzet, domestique, l’épouse ; on le retrouve foulonnier l’année suivante au moulin des Paumes.",
 [('date','date','La date',"le dix huit août 1812","",[[270,825,985,880]]),
  ('mari','epoux','Lui',"Claude Touzet, domestique, né à Pouligny-Notre-Dame le 3 décembre 1782","",[[260,950,985,1080]]),
  ('pere','parent','Ses parents',"Silvain Touzet, jardinier, et Françoise Bariat, tous deux morts à Pouligny","Il a perdu son père à un an, sa mère à deux.",[[260,1078,985,1212]]),
  ('femme','epoux','Elle',"Catherine Boursault, née à Vigoulant le 25 décembre 1783","",[[260,1205,985,1330],[1040,175,1830,215]]),
  ('veuve','parent','La veuve et ses parents',"veuve de Pierre Chantequebt (?), foulon, mort à Préveranges le 30 avril 1811 ; fille d’Antoine Boursault, propriétaire, et de Marie Beauvais","Le nom du premier mari est de lecture incertaine.",[[1040,210,1830,310]]),
  ('temoins','temoin','Les témoins',"des cultivateurs de Pérassay, Sazeray et Sidiailles, tous « amis des époux »","",[[1045,795,1800,1065]])],
 ["{date|L’an mil huit cent douze le dix huit août} […] {mari|Claude Touzet domestique âgé de trente ans né en la commune de Notre Dame de Pouligny […] le trois décembre mil sept cent quatre vingt deux}, {pere|fils majeur de défunt Silvain Touzet vivant jardinier […] et de défunte Françoise Bariat} […]",
  "et {femme|Catherine Boursault […] âgée de vingt neuf ans née en la commune de Vigoulant le vingt cinq décembre mil sept cent quatre vingt trois}, {veuve|veuve de Pierre Chantequebt vivant foulon, décédé à Préveranges le trente avril mil huit cent onze et fille majeure d’Antoine Boursault propriétaire et de Marie Beauvais} […] {temoins|François […] laboureur à Pérassay, Jean Guillemin, Jean Micheau de Sazeray, Saturnin Dumontet de Sidiailles}."],
 1,cote='Archives départementales du Cher, Préveranges, 3E 705, acte n° 58, vue 239',
 apports=[['Lu',"Les dates de naissance et les parents."],['Lecture incertaine',"Le nom du premier mari et ceux des témoins."]],
 mots=[['Foulon',"Ouvrier qui foule le drap au moulin pour le resserrer."]])

pg('ripon-retat-1818','mariage-michel-ripon-retat-1818',"Juin 1818 : Michel Ripon et Marie Rétat",[125,840,1900,1397],
 "Ils sont tous les deux de Déguilly, et tous les deux orphelins. Deux Cotineau figurent parmi les témoins.",
 [('date','date','La date',"le trente juin 1818, neuf heures du matin","",[[285,850,1000,935]]),
  ('mari','epoux','Lui',"Michel Ripon, né le 13 septembre 1785, domestique à Déguilly","Écrit Rupon ailleurs.",[[240,905,1000,1062]]),
  ('pere','parent','Ses parents',"Louis Ripon, mort à Saint-Marien le 11 octobre 1811, et Françoise Cotineau, morte le 27 août 1807","",[[240,1058,1000,1192]]),
  ('femme','epoux','Elle et ses parents',"Marie Rétat, née le 17 nivôse an II, fille de Nicolas Rétat, mort le 30 fructidor an IV, et de Marie Autissier, morte à Culan le 19 juillet 1816","",[[270,1190,995,1385]]),
  ('temoins','temoin','Les témoins',"Maurice Cotineau, 68 ans ; Jean Cotineau dit Legros, 39 ans ; Jean Bridon, meunier ; Claude Vallette, cultivateur","La mère du marié était une Cotineau.",[[1070,505,1860,700]])],
 ["{date|L’an mil huit cent dix huit et le trente juin, neuf heures du matin}, sont comparus {mari|Michel Ripon né en cette commune le treize septembre mil sept cent quatre vingt cinq, domestique demeurant au village de Déguilly}, {pere|fils majeur de défunts Louis Ripon décédé en la commune de Saint Marien le onze octobre mil huit cent onze et de Françoise Cotineau décédée […] le vingt sept août mil huit cent sept} d’une part ; {femme|Marie Rétat née en cette commune le dix sept nivôse an deux […] fille majeure de défunts Nicolas Rétat […] et de Marie Autissier} d’autre part […]",
  "[…] en présence {temoins|de Maurice Cotineau, cultivateur, âgé d’environ soixante huit ans ; de Jean Cotineau dit Legros, aussi cultivateur, […] ; de Jean Bridon, meunier […] et de Claude Vallette, cultivateur}."],
 1,cote='Archives départementales du Cher, Préveranges, 3E 1833, acte n° 64, vue 134',
 apports=[['Lu',"Les dates de naissance et de mort des quatre parents."]])

pg('cotineau-touzet-1829','mariage-cotineau-touzet-1829',"Septembre 1829 : Vincent Cotineau et Marguerite Touzet",[270,40,1900,1240],
 "Vincent, couvreur à Déguilly, épouse Marguerite, seize ans, fille du foulonnier des Paumes. Deux frères du marié sont témoins.",
 [('date','date','La date',"le premier septembre 1829","",[[400,690,1050,752]]),
  ('mari','epoux','Lui',"Vincent Cotineau, né le 20 fructidor an IX, couvreur à Déguilly, fils de Michel, mort le 26 avril 1807, et de Jeanne Brun, morte en 1817","",[[400,748,1060,900]]),
  ('femme','epoux','Elle',"Marguerite Touzet, née le 20 juin 1813, fille de Jean Touzet, foulonnier, et de Catherine Boursault, morte le 10 décembre 1818","Elle vit avec son père au moulin des Paumes.",[[420,905,1050,1075]]),
  ('deces','date','Un décès oublié',"le décès de Jeanne Brun, à Déguilly, n’est pas au registre","Les témoins l’attestent.",[[1200,135,1840,265]]),
  ('freres','temoin','Les frères de Vincent',"Gilbert Cotineau, laboureur, 32 ans, et Jean Cotineau, maçon, 28 ans, frères de l’époux","Avec deux autres Cotineau, propriétaires.",[[1200,512,1840,610]])],
 ["{date|L’an mil huit cent vingt neuf le premier septembre} […] sont comparus 1° {mari|Vincent Cotineau né en cette commune le vingt fructidor an neuf, fils de Michel décédé en cette commune le vingt six avril mil huit cent sept, de Jeanne Brun décédée en cette commune en mil huit cent dix sept, couvreur demeurant à Déguilly} ;",
  "2° {femme|Marguerite Touzet née en cette commune le vingt juin mil huit cent treize, fille de Jean Touzet foulonnier et de Catherine Boursault décédée en cette commune le dix décembre mil huit cent dix huit} […] {deces|le décès de Jeanne Brun mère du futur époux […] ne se trouvant pas consigné au registre} […]",
  "[…] en présence de {freres|Gilbert Cotineau laboureur, âgé de trente deux ans, de Jean Cotineau maçon, âgé de vingt huit ans, frères de l’époux, demeurant à Déguilly}, d’un autre Jean Cotineau propriétaire à Déguilly et de Martin Louis Cotineau propriétaire au Monté."],
 1,cote='Archives départementales du Cher, Préveranges, 3E 1834, acte n° 21, vue 312',
 apports=[['Lu',"Les deux frères de Vincent et la mort de Michel en 1807."],['Lu',"Jeanne Brun est morte en 1817, sans acte au registre."]])

# Tables décennales (coordonnées lues sur une réduction à 1600 px : f=1.125)
pg('td-deces-denis','table-decenale-deces-auvitit-denis',"Table des décès : Denis Auvity, 1837",[60,40,1540,1090],
 "La table de Saint-Palais range Denis en tête des A. La ligne du dessous donne une Françoise Auvity, morte en 1842.",
 [('denis','date','Denis',"Auvity Denis, 24 décembre 1837","",[[145,198,775,233]]),
  ('francoise','doute','Une Françoise',"Auvity Françoise, 5 août 1842","Peut-être une fille de Denis. L’acte reste à lire.",[[145,236,775,271]])],
 ["N° 349. {denis|Auvity Denis, 24 décembre 1837}.","N° 350. {francoise|Auvity Françoise, 5 août 1842}."],
 1.125,apports=[['Lu',"La date du décès de Denis."],['À chercher',"L’acte de Françoise, Saint-Palais, 1842."]])

pg('td-deces-gabriel','table-decenale-deces-gabriel-auvity',"Table des décès : Gabriel Auvity, 1895",[40,30,1560,1080],
 "Gabriel meurt à L’Âge au début de 1895.",
 [('gabriel','date','Gabriel',"Auvity Gabriel, 4 mars 1895","",[[70,392,780,428]])],
 ["{gabriel|Auvity Gabriel, 4 mars 1895}."],
 1.125,apports=[['Lu',"La date du décès."]])

pg('td-naissance-gabriel','table-decenale-naissance-gabriel-auvity',"Table des naissances : Gabriel Auvity, 1827",[10,40,1580,1150],
 "Sur une page, les premières lettres de dix années de naissances à Préveranges. Les Auvity y sont nombreux ; Augustin, deux ans après Gabriel, est sans doute son frère.",
 [('gabriel','date','Gabriel',"Auvity Gabriel, 13 novembre 1827","L’acte dit né le 11.",[[800,858,1330,896]]),
  ('augustin','doute','Augustin',"Auvity Augustin, 6 septembre 1829","Probablement le fils de Denis recensé à Saint-Palais.",[[815,444,1340,482]])],
 ["{augustin|Auvity Augustin, 6 septembre 1829} […] {gabriel|Auvity Gabriel, 13 novembre 1827}."],
 1.125,apports=[['Lu',"La date portée à la table."],['Probable',"Augustin, frère de Gabriel."]])

pg('td-mariage-dagois','table-decenale-mariage-auvity-dagois',"Table des mariages : Louis et Catherine, 1881",[30,40,1560,1070],
 "Les mariages de Préveranges, lettre A : cinq Auvity se marient entre 1876 et 1881.",
 [('louis','epoux','Louis et Catherine',"Auvity Louis et Dagois Catherine, 8 novembre 1881","",[[135,216,750,264]])],
 ["{louis|Auvity Louis et Dagois Catherine, 8 novembre 1881}."],
 1.125,apports=[['Lu',"La date du mariage."]])

pg('td-naissance-louis','table-decenale-naissance-louis-auvity',"Table des naissances : Louis Auvity, 1857",[60,30,1560,1010],
 "La table de 1853 à 1862 aligne les enfants Auvity, dont Louis et probablement son frère Jean.",
 [('louis','date','Louis',"Auvity Louis, 18 janvier 1857","L’acte dit né le 17.",[[115,804,690,838]]),
  ('jean','doute','Jean',"Auvity Jean, 24 mars 1854","Sans doute le frère de Louis, témoin à son mariage à 27 ans. Un autre Jean naît en 1856.",[[835,132,1340,166]])],
 ["{louis|Auvity Louis, 18 janvier 1857}.","{jean|Auvity Jean, 24 mars 1854}."],
 1.125,apports=[['Lu',"La date portée à la table."],['Probable',"La naissance de Jean en 1854."]])

pg('td-naissances-1863','table-naissances-auvity-preveranges-1863-1872',"Dix ans de naissances Auvity à Préveranges",[0,0,991,670],
 "Au bas de la première page, deux enfants nés le même jour : Auguste et Louise, les jumeaux de Gabriel.",
 [('jumeaux','parent','Des jumeaux',"Auvity Auguste et Auvity Louise, 22 mars 1863","Le recensement de 1872 leur donnait 9 ans à tous les deux.",[[60,560,405,605]]),
  ('francois','doute','François',"Auvity François, 30 juillet 1867","Probablement le frère de Louis qui déclare la mort de Gabriel.",[[60,404,405,428]])],
 ["{francois|Auvity François, 30 juillet 1867}.","{jumeaux|Auvity Auguste, 22 mars 1863. Auvity Louise, 22 mars 1863.}"],
 1,apports=[['Lu',"La naissance d’Auguste et de Louise le même jour."],['Probable',"La naissance de François."]])

pg('td-mariage-alphonse','table-decenale-mariage-auvity-floquet-1924-chatelus-malvalei',"1924 et 1925 : deux mariages sur la même page",[230,190,1330,950],
 "À Châtelus-Malvaleix, Alphonse Auvity épouse Léonie Floquet en décembre 1924. La ligne du dessous est le mariage de Justin Beaujard et d’Yvonne Rapinat, six semaines plus tard.",
 [('alphonse','epoux','Alphonse et Léonie',"Auvity Alphonse et Floquet Léonie, 20 décembre 1924","Alphonse est le plus jeune frère de Victor.",[[260,722,1290,826]]),
  ('beaujard','epoux','Justin et Yvonne',"Beaujard Justin et Rapinat Yvonne, 31 janvier 1925","D’autres ancêtres de la famille, côté Beaujard.",[[260,828,1290,922]])],
 ["N° 2. {alphonse|Auvity Alphonse et Floquet Léonie, 20 décembre 1924}.","N° 3. {beaujard|Beaujard Justin et Rapinat Yvonne, 31 janvier 1925}."],
 1.199,apports=[['Lu',"Les deux dates."]])

# Plans cadastraux (coordonnées lues sur une réduction à 1400 px)
def plan(cle,fe,titre,resume,passages,lignes,l=3000,cadre=(0,0,1400,968),**k):
    pg(cle,fe,titre,list(cadre),resume,[(a,'lieu',b,c,d,[z]) for a,b,c,d,z in passages],lignes,l/1400,**k)

plan('plan-l-age','cadastre-l-age-plan',"Le plan de L’Âge",
 "La section D de Préveranges, au début du XIXe siècle. Gabriel est métayer à L’Âge en 1872 ; Victor y naît en 1893, Gabriel y meurt en 1895.",
 [('age','Le village de l’Âge',"« Vge de l’âge »","Quelques maisons en rouge. On ne sait pas laquelle était la leur.",[575,755,750,852]),
  ('villeneuve','Villeneuve',"« Vge de Villeneuve »","Le hameau voisin.",[700,455,870,565])],
 ["{age|Village de l’Âge}. {villeneuve|Village de Villeneuve}."],l=2000,
 cote='Archives départementales du Cher, plan cadastral de Préveranges, 3 P 2626/19, section D2')

plan('plan-mont','cadastre-mont-plan',"Le plan de Mont",
 "La section E de Préveranges. La famille de Gabriel est recensée à Mont en 1861.",
 [('mont','Le village de Mont',"« Mont Vge »","Les maisons sont en rouge. Aucune n’est identifiée comme la leur.",[490,500,705,645])],
 ["{mont|Mont, village}."],l=2000,cote='Archives départementales du Cher, plan cadastral de Préveranges, 3 P 2626/21, section E2')

plan('plan-petit-mallet','cadastre-petit-mallet-plan',"Le plan du Petit Mallet",
 "Saint-Saturnin, section D3. Louis y est fermier quand naît Alphonse, en 1901.",
 [('mallet','Le Petit Mallet',"« Vge du Pt Mallet »","",[335,80,485,270])],
 ["{mallet|Village du Petit Mallet}."],l=2000,cadre=(0,0,1400,975),cote='Archives départementales du Cher, plan cadastral de Saint-Saturnin, 3 P 2673/21, section D3')

plan('plan-simonet','cadastre-le-simonet-plan',"Le plan du Simonet",
 "Saint-Palais, dans l’Allier. Denis meurt au Simonnet en 1837 ; Gabriel y est recensé en 1846 avec sa mère.",
 [('simonet','Le Simonet',"« Le Simonet »","Deux bâtiments en rouge, près d’un chemin.",[560,528,712,572])],
 ["{simonet|Le Simonet}."],l=2000,cadre=(0,0,1400,893),cote='Archives départementales de l’Allier, 3 P 3253, section A1')

plan('plan-louze3','cadastre-louze-plan-b3',"Le plan de Louze",
 "Préveranges, section B3. Louze est le hameau des Dagois, la famille de Catherine.",
 [('louze','Le village de Louze',"« Vge de Louze »","",[792,690,962,790])],
 ["{louze|Village de Louze}."],cadre=(0,0,1400,978),cote='Archives départementales du Cher, plan cadastral de Préveranges, 3 P 2626/09')

plan('plan-louze4','cadastre-louze-plan-b4',"Le plan de Guilly",
 "La feuille suivante de la section B montre Guilly, sans doute le Déguilly des actes, où vivent les Cotineau et les Rupon au début du XIXe siècle.",
 [('guilly','Guilly',"« Vge de Guilly »","Très probablement Déguilly.",[152,195,300,247])],
 ["{guilly|Village de Guilly}."],cadre=(0,0,1400,970),cote='Archives départementales du Cher, plan cadastral de Préveranges, 3 P 2626/10')

plan('plan-villeneuve','cadastre-villeneuve-plan',"Le plan de Villeneuve",
 "Préveranges, section D1. Le hameau où Catherine Dagois grandit.",
 [('villeneuve','Villeneuve',"« Vge de Villeneuve »","",[345,712,492,795])],
 ["{villeneuve|Village de Villeneuve}."],cadre=(0,0,1400,991),cote='Archives départementales du Cher, plan cadastral de Préveranges, 3 P 2626/18')

plan('plan-loge-lande','cadastre-loge-lande-plan',"La loge de la Lande",
 "Saint-Marien, section A1, à la limite du Cher. La loge de Michel Ripon porte le numéro A 55.",
 [('loge','La loge de Michel Ripon',"« loge de la lande », parcelle 55","Une cabane et ses quelques parcelles, au bord d’un chemin.",[795,342,875,375])],
 ["{loge|loge de la lande, 55}."],cadre=(0,0,1400,933),cote='Archives départementales de la Creuse, plan cadastral de Saint-Marien, 3 P 1940')

plan('plan-loge-bougnat','cadastre-loge-bougnat-plan',"La loge du Grand Bougnat",
 "Saint-Marien, section A4. La loge porte le numéro A 438.",
 [('loge','La loge',"« loge du gd Bougnat »","",[490,725,582,755])],
 ["{loge|loge du grand Bougnat}."],cadre=(0,0,1400,924),cote='Archives départementales de la Creuse, plan cadastral de Saint-Marien, 3 P 1940')
