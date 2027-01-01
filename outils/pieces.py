"""Documents des récits (fiches militaires, journaux, lettres), lus et surlignés.
Même principe que les actes : passages = (id, type, nom, lu, note, zones), lignes = texte avec {id|mots lus}.
zone = [x0, haut, x1, bas] en pixels de l'image d'origine, multipliés par k quand la lecture s'est faite sur une copie réduite.
Le cadre est la partie montrée dans le récit. pieces() est appelé par donnees.py."""
import re,os,json
from PIL import Image
F='/mnt/project-files/';M=F+'site/pieces/Registre-Matricule-'
RG=F+'rapinat/guerres/';FG=F+'floquet/guerres/';AG=F+'auvity/guerres/';HG=F+'hardy/1893 Henri Louis HARDY/Guerre/';DG=F+'desjardins/guerres/';DL=F+'desjardins/legion-honneur/Legion-honneur-Gery-Francois-DESJARDINS-'
CREUSE='Archives départementales de la Creuse, registre matricule';MDH='Mémoire des hommes, '
LEO='https://www.leonore.archives-nationales.culture.gouv.fr/ui/notice/'
CR='Comité international de la Croix-Rouge, Genève';ARK='https://archives.creuse.fr/ark:22575/'
IMG=lambda a,n:f'https://www.memoiredeshommes.defense.gouv.fr/_recherche-images/show/{a}/{n}?size=full'
D=[]
def d(id,fichier,titre,date,lieu,qui,cadre,resume,passages,lignes,source,lien='',k=1,mots=[],apports=[],aide=''):
    D.append(dict(id=id,fichier=fichier,titre=titre,date=date,lieu=lieu,qui=qui,cadre=cadre,resume=resume,passages=passages,lignes=lignes,source=source,lien=lien,k=k,mots=mots,apports=apports,aide=aide))
def l(y,x0,x1,h=12,b=None):return [x0,y-h,x1,y+(h if b is None else b)]

# ---------- Antoine Rapinat
A1=M+'Antoine-Rapinat(frere-Yvonne)-Part1-vue500.jpg';A2=A1.replace('Part1-vue500','Part2-vue501')
SA=CREUSE+', 1 R 572, matricule 801';LA=ARK+'s005b3f1d0d64523/5b3f1d0d6665a.fiche=arko_fiche_60818fc9f08ba.moteur=arko_default_6089632f7cb9e'
d('antoine-guerre',A1,"La fiche militaire d'Antoine : la guerre",'1914-1918','Guéret (Creuse)','antoiner',[40,996,640,1340],
 "L'armée ouvre une fiche pour chaque homme de 20 ans. Celle d'Antoine est si remplie qu'on y a collé des feuilles. Ce morceau raconte ses quatre blessures, hôpital par hôpital.",
 [('sarrebourg','parent','Première blessure',"Blessé le 20 août 1914 à Sarrebourg","Quatorze jours après son départ pour le front. L'hôpital de Moulins le soigne.",[l(1017,505,622),l(1041,47,276)]),
  ('ypres','parent','Deuxième blessure',"Blessé le 27 décembre 1914 à Ypres (Belgique)","Il était revenu au front depuis trois mois. On l'évacue à Rouen, à l'hôpital Jeanne d'Arc.",[l(1106,196,604)]),
  ('auberive','parent','Troisième blessure',"Blessé le 17 avril 1917 à Aubérive","Une balle au ventre, en Champagne. C'est la plus grave : il est absent du front plus de huit mois.",[l(1172,418,608),l(1195,49,214)]),
  ('ambleny','parent','Quatrième blessure',"Blessé le 12 juin 1918 à Ambleny","À la main gauche. Trois semaines plus tard, il repart encore.",[l(1282,47,382)]),
  ('boulogne','lieu',"Un hôpital au bois de Boulogne","du Pré Catalan au bois de Boulogne","Le célèbre restaurant du bois de Boulogne servait alors d'hôpital.",[l(1305,47,478)])],
 ["Dirigé sur la zone des armées le 6 août 1914. {sarrebourg|Blessé le 20 août 1914 à Sarrebourg}. Évacué sur l'hôpital temporaire n° 1 à Moulins (Allier) le 21 août 1914. Dirigé sur le dépôt à Montluçon le 10 septembre 1914. Retourné aux armées le 26 septembre 1914.",
  "{ypres|Blessé le 27 décembre 1914 à Ypres (Belgique)}. Évacué sur l'hôpital Jeanne d'Arc à Rouen le 28 décembre 1914. Rentré au dépôt à Montluçon le 20 février 1915. Dirigé sur la zone des armées le 26 juillet 1915.",
  "{auberive|Blessé le 17 avril 1917 à Aubérive}. Évacué sur l'hôpital temporaire n° 3 à Troyes le 18 avril 1917. Évacué sur l'hôpital temporaire n° 3 à Guéret le 20 mai 1917. Dirigé sur le dépôt d'Alès (Gard) le 7 juillet 1917. Dirigé aux armées le 2 janvier 1918.",
  "{ambleny|Blessé le 12 juin 1918 à Ambleny}. Évacué sur l'hôpital {boulogne|du Pré Catalan au bois de Boulogne} (Seine) le 13 juin 1918. Reparti aux armées le 3 juillet 1918."],
 SA,LA,mots=[['Zone des armées',"La partie du pays proche du front, commandée par les militaires."],['Dépôt',"La caserne où l'on envoie les soldats guéris, avant de les renvoyer au front."]],
 apports=[['Lu',"Les quatre blessures, avec le jour et le lieu."],['Recoupé',"Son dossier de Légion d'honneur donne exactement les mêmes dates."]])
d('antoine-afrique',A1,"La fiche militaire d'Antoine : Tombouctou",'1922-1924','Guéret (Creuse)','antoiner',[40,1482,640,1800],
 "La même fiche, quelques lignes plus bas. Antoine a signé un nouveau contrat, et l'armée l'envoie en Afrique occidentale.",
 [('bordeaux','lieu','Le départ',"Embarqué à Bordeaux le 7 octobre 1922 sur le vapeur « Tchad »","Il a 28 ans, et 29 trois jours plus tard, en mer.",[l(1523,196,626),l(1543,47,215)]),
  ('dakar','lieu',"L'arrivée","Débarqué à Dakar le 16 octobre 1922","Neuf jours de mer.",[l(1543,218,545)]),
  ('regiment','temoin','Son régiment',"2e Bataillon de Tirailleurs Sénégalais","Des soldats recrutés en Afrique, encadrés par des gradés venus de France, dont Antoine.",[l(1564,62,432)]),
  ('contrat','parent','Un nouveau contrat',"Rengagé pour trois ans sept mois huit jours pour parfaire 15 ans de service","Il compte juste : à quinze ans de service, il aura droit à une retraite.",[l(1587,236,624),l(1608,47,432)]),
  ('tombouctou','lieu','Tombouctou',"des troupes coloniales à Tombouctou","Il signe ce contrat le 13 mai 1924 aux portes du Sahara, dans l'actuel Mali.",[l(1652,47,360)]),
  ('retour','lieu','Le retour',"Embarqué à Dakar le 25 octobre 1924. Débarqué à Bordeaux","Le bateau s'appelle peut-être « Médigna » : le nom est difficile à lire.",[l(1742,47,624),l(1764,47,452)])],
 ["Désigné pour servir en l'A.O.F. et dirigé sur le D.I.C. de Bordeaux le 5 octobre 1922. {bordeaux|Embarqué à Bordeaux le 7 octobre 1922 sur le vapeur « Tchad »}. {dakar|Débarqué à Dakar le 16 octobre 1922}. Affecté au {regiment|2e Bataillon de Tirailleurs Sénégalais} (…).",
  "{contrat|Rengagé pour trois ans sept mois huit jours pour parfaire 15 ans de service} le 13 mai 1924 par devant le suppléant permanent du sous-intendant militaire {tombouctou|des troupes coloniales à Tombouctou}, au titre du service général des troupes coloniales, pour compter du 20 avril 1925.",
  "Entré à l'ambulance le 5 juin 1924, sorti le 18 juin 1924. Dirigé sur Dakar le 1er octobre 1924 en vue de son rapatriement (…). {retour|Embarqué à Dakar le 25 octobre 1924. Débarqué à Bordeaux par le vapeur « Médigna » [?] le 3 novembre 1924}. Parti le 4 novembre 1924 en congé de fin de campagne de trois mois."],
 SA,LA,mots=[['A.O.F.',"Afrique-Occidentale française, huit colonies gouvernées depuis Dakar."],['Ambulance',"Ici, un petit hôpital militaire, pas une voiture."],['Vapeur',"Un bateau à moteur à vapeur."]],
 apports=[['Lu',"Les bateaux, les ports et les dates."],['Inconnu',"Pourquoi il passe treize jours à l'ambulance en juin 1924."]])
d('antoine-chine',A1,"La fiche militaire d'Antoine : Shanghai",'1926-1928','Guéret (Creuse)','antoiner',[40,1830,660,2320],
 "La dernière partie de sa carrière. Il traverse la moitié du monde, passe six mois au Tonkin, puis débarque à Shanghai.",
 [('marseille','lieu','Le départ',"embarqué à Marseille le 2 septembre 1926 sur le vapeur « Latouche-Tréville »","En 1911, un bateau de ce nom, sans doute le même, avait embarqué un aide-cuisinier inconnu : le futur Hô Chi Minh.",[l(1849,378,626),l(1871,52,592)]),
  ('haiphong','lieu',"L'arrivée au Tonkin","Débarqué à Haïphong le 14 octobre 1926","Six semaines de voyage. Haïphong est le grand port du nord du Viêt Nam.",[l(1892,58,472)]),
  ('compagnie','temoin','Sa nouvelle unité',"Passé à la 2e compagnie de Marche de Shang-Haï le 9 avril 1927","Une « compagnie de marche » est formée exprès pour une mission.",[l(1914,410,634),l(1937,52,480)]),
  ('shanghai','lieu','Shanghai',"Débarqué le 16 avril 1927 à Shang-Haï","Quatre jours après le massacre des ouvriers communistes par l'armée de Tchang Kaï-chek. La ville est sous loi martiale.",[l(1959,400,628),l(1981,52,212)]),
  ('rapatrie','lieu','Le retour',"Rapatrié pour libération le 28 juillet 1928 sur le vapeur « Paul Lecat »","Il arrive à Marseille le 1er septembre.",[l(2132,58,622),l(2154,52,160)]),
  ('retraite','parent','La retraite, à 35 ans',"Libéré du service actif après 15 ans de services","Et admis à la « retraite proportionnelle », calculée sur ses quinze ans.",[l(2237,178,642)]),
  ('pons','lieu','Pons',"se retire à Pons, 64 rue des Dames (Charente-Inférieure)","Il y vivra jusqu'à sa mort, quarante-six ans plus tard.",[l(2302,190,650)])],
 ["Désigné pour servir en Indo-Chine, {marseille|embarqué à Marseille le 2 septembre 1926 sur le vapeur « Latouche-Tréville »}. {haiphong|Débarqué à Haïphong le 14 octobre 1926}. Affecté au 2e Régiment de Tirailleurs Tonkinois.",
  "{compagnie|Passé à la 2e compagnie de Marche de Shang-Haï le 9 avril 1927}. Embarqué le dit jour sur le vapeur « Song-Bo ». {shanghai|Débarqué le 16 avril 1927 à Shang-Haï}. Par dépêche ministérielle (…) du 3 juin 1927 le 2e bataillon mixte devient le 103e Bataillon mixte d'infanterie coloniale de Marche. (…)",
  "{rapatrie|Rapatrié pour libération le 28 juillet 1928 sur le vapeur « Paul Lecat »} à destination de Marseille. Débarqué à Marseille le 1er septembre 1928 et affecté au 3e Régiment d'infanterie coloniale. (…)",
  "{retraite|Libéré du service actif après 15 ans de services} et admis à faire valoir ses droits à la retraite proportionnelle. Renvoyé dans ses foyers le 27 novembre 1928. Rayé des contrôles le 28 novembre 1928, {pons|se retire à Pons, 64 rue des Dames (Charente-Inférieure)}."],
 SA,LA,mots=[['Tonkin',"Le nord du Viêt Nam, alors dans l'Indochine française."],['Rayé des contrôles',"Retiré des listes de l'armée. Rien de déshonorant."]],
 apports=[['Lu',"Les dates, les bateaux et les unités."],['Recoupé',"L'autre page de la fiche compte les mêmes périodes : « Indo-Chine », puis « Chine »."]])
d('antoine-campagnes',A2,"Le compte de ses campagnes",'1914-1961','Guéret (Creuse)','antoiner',[50,1475,660,2735],
 "Une longue feuille collée au bas de la fiche. À gauche, l'armée compte chaque période jour par jour, car elles servent à calculer la pension. À droite, les blessures et les médailles.",
 [('b14','parent','Sarrebourg',"par balle au mollet gauche","20 août 1914.",[[356,1522,570,1602]]),
  ('b15','parent','Ypres',"par E.O. à l'omoplate","E.O. veut dire « éclat d'obus ». 27 décembre 1914.",[[356,1648,608,1700]]),
  ('b17','parent','Aubérive',"par balle région abdominale","17 avril 1917.",[[358,1745,592,1824]]),
  ('b18','parent','Ambleny',"par E.O. main gauche","12 juin 1918, dans l'Aisne.",[[354,1868,572,1944]]),
  ('croix','epoux','La croix de guerre',"« Croix de guerre » 2 étoiles de bronze","Une étoile de bronze par citation du régiment. Il en a deux.",[l(2098,362,608)]),
  ('medaille','epoux','La médaille militaire',"« Médaille Militaire » Décret du 22.12.1925","La plus haute décoration pour un sous-officier, après la Légion d'honneur.",[[380,2132,570,2184]]),
  ('aof','lieu',"L'Afrique","A.O.F. du 17-10-22 au 24-10-24","Deux ans et une semaine.",[[62,2280,314,2328]]),
  ('indo','lieu',"L'Indochine","Indo-Chine du 15-10-26 au 8-4-27","Presque six mois.",[[62,2484,318,2536]]),
  ('chine','lieu','La Chine',"Chine du 17-4-27 au 27-7-28","Plus de quinze mois à Shanghai.",[[72,2582,314,2636]]),
  ('legion','epoux',"La Légion d'honneur","Chevalier de la Légion d'Honneur Décret du 7-7-61","Ajouté d'une autre main, trente-trois ans après la fin de sa carrière.",[[352,2208,626,2286]])],
 ["Campagnes. Intérieur, du 2-8-14 au 5-8-14. Armées, du 6-8-14 au 19-8-14. Intérieur (blessé), du 20-8-14 au 25-9-14. Armées, du 26-9-14 au 26-12-14. Intérieur (blessé), du 27-12-14 au 25-7-15. Armées, du 26-7-15 au 16-4-17. Intérieur (blessé), du 17-4-17 au 1-1-18. Armées, du 2-1-18 au 11-6-18. Intérieur (blessé), du 12-6-18 au 2-7-18. Armées, du 3-7-18 au 11-11-18.",
  "Pays rhénans, trois périodes, du 24-6-19 au 6-10-22. En mer, du 7-10-22 au 16-10-22. {aof|A.O.F., du 17-10-22 au 24-10-24}. En mer, du 25-10-24 au 3-11-24. Congé, du 4-11-24 au 3-2-25. En mer, du 2-9-26 au 14-10-26. {indo|Indo-Chine, du 15-10-26 au 8-4-27}. En mer, du 9-4-27 au 16-4-27. {chine|Chine, du 17-4-27 au 27-7-28}. En mer, du 28-7-28 au 1-9-28. Congé, du 2-9-28 au 26-11-28.",
  "Blessures, citations, décorations. Blessé le 20-8-1914 à Sarrebourg, {b14|par balle au mollet gauche} (blessure de guerre). Blessé le 27-12-1914 à Ypres, {b15|par E.O. à l'omoplate}. Blessé le 17-4-1917 à Aubérive, {b17|par balle région abdominale}. Blessé le 12-6-1918 à Ambleny (Aisne), {b18|par E.O. main gauche}.",
  "O[rdre] du Régt n° 239 du 24-6-1918. O[rdre] du Régt n° 950 du 1-10-1917. {croix|« Croix de guerre » 2 étoiles de bronze}. {medaille|« Médaille Militaire », décret du 22-12-1925}. {legion|Chevalier de la Légion d'Honneur, décret du 7-7-61}, J.O. du 11-7-61, page 6328."],
 SA,LA,mots=[['Campagne',"Une période passée en guerre ou outre-mer. Elle compte en plus du service normal."],['Citation',"Un texte officiel qui raconte une belle conduite au feu."]],
 apports=[['Lu',"Chaque période, au jour près."],['Inconnu',"Le texte des deux citations n'est pas dans le dossier."]])
LH="Archives nationales, base Léonore, dossier 19800035/1217/40550";LL=LEO+'313487'
d('antoine-lettre-1961',RG+'Legion-honneur-Antoine-RAPINAT-page12-lettre-manuscrite.jpg',"La lettre d'Antoine",'30 juillet 1961','Pons (Charente-Maritime)','antoiner',[60,130,1130,1560],
 "C'est la seule lettre écrite par un membre de la famille que l'on ait retrouvée. Antoine a 67 ans. Il écrit à Paris pour préparer la cérémonie.",
 [('pons','lieu','Où et quand',"Pons le 30 juillet 1961","Trois semaines après le décret qui le nomme chevalier.",[l(210,250,900,34)]),
  ('antoine','epoux',"L'auteur","Monsieur Rapinat Alphonse Antoine","Alphonse n'apparaît pas sur sa fiche militaire, qui ne dit qu'Antoine.",[l(330,440,1065,32),l(380,250,415,24)]),
  ('bulletin','temoin',"Ce qu'il envoie","un bulletin de naissance","Ce bulletin est encore dans le dossier. Il est daté de la veille.",[l(803,452,1040,30)]),
  ('parrain','temoin','Son parrain',"Monsieur Roger Pellevoizin","Un parrain déjà décoré doit remettre la médaille. Celui d'Antoine est directeur à la Préfecture de police de Paris et maire de Pons.",[l(862,155,712,30)]),
  ('servir','parent','Sa fierté',"de me servir de parrain lors de ma réception dans l'ordre national de la légion d'honneur","",[l(1027,358,1075,28),l(1085,125,1000,28),l(1143,125,1010,28)]),
  ('signature','epoux','Sa signature',"A Rapinat","",[[420,1405,960,1515]])],
 ["{pons|Pons le 30 juillet 1961}","{antoine|Monsieur Rapinat Alphonse Antoine}, 60 rue Émile-Combes à Pons (Charente Maritime)","À Monsieur le chef de service de la légion d'Honneur et de la Médaille Militaire.",
  "Veuillez avoir l'obligeance de trouver ci-inclus {bulletin|un bulletin de naissance}.",
  "{parrain|Monsieur Roger Pellevoizin}, Directeur des Services Techniques de la Préfecture de Police de Paris et Maire de Pons, qui a bien voulu accepter {servir|de me servir de parrain lors de ma réception dans l'ordre national de la légion d'honneur}, ayant expédié lui-même son adhésion à la grande Chancellerie.",
  "Veuillez agréer Monsieur l'assurance de mes sentiments très distingués","{signature|A Rapinat}"],
 LH+', page 12',LL,mots=[['Grande Chancellerie',"Le service de l'État qui gère la Légion d'honneur, à Paris."],['Réception',"La cérémonie où l'on reçoit la médaille. Sans elle, on n'est pas encore membre de l'ordre."]],
 apports=[['Vu',"Son écriture, sur du papier ligné."],['Appris',"Son adresse, et son second prénom."]])
d('antoine-blessures-1961',RG+'Legion-honneur-Antoine-RAPINAT-page10-blessures-et-citations.jpg',"Pourquoi il est décoré",'31 mars 1961','Paris','antoiner',[40,270,1130,1180],
 "Avant de proposer quelqu'un, l'administration résume sa vie militaire sur une page et demande l'avis des gendarmes et du préfet.",
 [('quatre','parent','Quatre blessures',"SARREBOURG, YPRES, AUBERIVE, AMBLENY","Mollet, omoplate, ventre, main. Les mêmes que sur sa fiche de la Creuse.",[[66,302,566,446]]),
  ('citations','parent','Deux citations',"CITÉ à l'O. du Régiment N° 950 du 1-10-17","La seconde porte le numéro 239, du 24 juin 1918, juste après sa quatrième blessure.",[[130,488,566,560]]),
  ('medaille','epoux','Déjà décoré',"MEDAILLE MILITAIRE : Décret du 22-12-25","",[[585,452,1085,488]]),
  ('gendarmes','temoin','Deux avis favorables',"FAVORABLES","Celui de la gendarmerie, puis celui du préfet.",[[582,697,755,729],[582,814,760,845]]),
  ('propose','epoux','La décision',"M. RAPINAT Antoine permettent de lui attribuer la Légion d'Honneur","C'est la signature du ministère qui ouvre la porte à la décoration.",[[100,1046,1080,1086]])],
 ["{quatre|Blessé le 20-8-14 à SARREBOURG, mollet gauche, par balle. Blessé 27-12-14 YPRES, omoplate, E.O. Blessé 17-4-17 AUBERIVE, région abdominale, balle. Blessé 12-6-18 AMBLENY, main gauche, E.O.}",
  "{citations|CITÉ à l'O. du Régiment N° 950 du 1-10-17. CITÉ à l'O. du Régiment N° 239 du 24-6-18}. {medaille|MEDAILLE MILITAIRE : Décret du 22-12-25}.",
  "Avis : {gendarmes|FAVORABLES}. (…)","Le Ministre de la Défense Nationale certifie que les renseignements recueillis sur {propose|M. RAPINAT Antoine permettent de lui attribuer la Légion d'Honneur}. Paris, le 31 MARS 1961"],
 LH+', page 10',LL,mots=[['E.O.',"Éclat d'obus."],['À l\'O.',"À l'ordre : la citation est lue devant tout le régiment."]],apports=[['Lu',"Blessures, citations et avis."]])
d('antoine-ceremonie',RG+'Legion-honneur-Antoine-RAPINAT-page06-proces-verbal-de-reception.jpg',"La cérémonie, racontée par le procès-verbal",'11 novembre 1961','Pons (Charente-Maritime)','antoiner',[40,300,1130,1290],
 "Le jour anniversaire de l'armistice, devant les troupes, le maire de Pons décore Antoine.",
 [('jour','lieu','Le jour',"Le 11 Novembre 1961","Antoine mourra treize ans plus tard, jour pour jour : le 11 novembre 1974.",[l(335,340,1060,22)]),
  ('maire','temoin','Celui qui décore',"Roger Pierre Pellevoizin","Commandeur de la Légion d'honneur, et maire de Pons.",[l(410,340,1060,22)]),
  ('antoine','epoux','Celui qui reçoit',"Monsieur Antoine RAPINAT, Sergent d'Infanterie de Marine","L'infanterie de marine est le nouveau nom de l'infanterie coloniale.",[[340,598,1060,676]]),
  ('formule','parent','La phrase officielle',"nous vous faisons CHEVALIER de la Légion d'Honneur","",[[340,826,1065,886]]),
  ('signature','epoux','Sa signature',"A. Rapinat","",[[430,1140,700,1250]])],
 ["{jour|Le 11 Novembre 1961}, nous {maire|Roger Pierre Pellevoizin}, Commandeur de la Légion d'Honneur, rue du Château d'Eau, Pons (…) avons fait placer devant le front des troupes",
  "{antoine|Monsieur Antoine RAPINAT, Sergent d'Infanterie de Marine}, Pons (Charente Maritime) (…)",
  "« Au nom du Président de la République et en vertu des pouvoirs qui nous sont conférés, {formule|nous vous faisons CHEVALIER de la Légion d'Honneur}. »","{signature|A. Rapinat}"],
 LH+', page 6',LL,mots=[['Devant le front des troupes',"Devant les soldats alignés, comme pour toute remise de médaille militaire."]],apports=[['Lu',"La date, le lieu et le nom du parrain."],['Recoupé',"La lettre d'Antoine annonçait déjà ce parrain."]])

# ---------- Jean Rapinat
SJ=MDH+"journal du 7e régiment d'infanterie coloniale, 26 N 864/13"
d('jean-fiche',M+'Jean-Rapinat-1887(frere-Yvonne).jpg',"La fiche militaire de Jean",'1914-1921','Guéret (Creuse)','jeanr87',[190,1255,1260,1580],
 "Trois lignes suffisent à raconter la fin de Jean. Entre la disparition et la mort officielle, il se passe six ans.",
 [('depart','lieu','Le départ',"Dirigé sur le 7e Régt d'Infanterie coloniale le 3 août 1914","Le jour où l'Allemagne déclare la guerre à la France.",[l(1290,235,1090,18)]),
  ('disparu','parent','La disparition',"Disparu le 15 Mai 1915 à Ville-sur-Tourbe","« Disparu » : personne ne l'a vu mourir, et on n'a pas retrouvé son corps.",[l(1388,235,900,20)]),
  ('jugement','parent','La mort décidée par un juge',"Décès fixé au 15 Mai 1915 par jugement déclaratif de décès rendu le 8 Juillet 1921","Sans corps, il faut un tribunal pour déclarer la mort. La famille a attendu six ans.",[l(1432,470,1250,20),l(1468,235,730,20)]),
  ('mairie','lieu','Au village',"transcrit le 21 Juillet 1921 à la Mairie de Saint Dizier les Domaines","Son nom entre enfin dans le registre des décès de son village.",[l(1504,235,1180,20),l(1538,225,490,20)])],
 ["{depart|Dirigé sur le 7e Régt d'Infanterie coloniale le 3 août 1914}. Arrivé au corps le [8] août 1914.",
  "{disparu|Disparu le 15 Mai 1915 à Ville-sur-Tourbe} (avis [ministériel] du 6 juin 1916). {jugement|Décès fixé au 15 Mai 1915 par jugement déclaratif de décès rendu le 8 Juillet 1921} par le Tribunal de Chambon, {mairie|transcrit le 21 Juillet 1921 à la Mairie de Saint Dizier les Domaines} (Creuse)."],
 CREUSE+', 1 R 527, matricule 354',ARK+'s005c053d7b9044e/5c053d7b94ce3.fiche=arko_fiche_60899204dcfbf.moteur=arko_default_60b7735bea18e',
 apports=[['Lu',"La date, le lieu et le jugement."],['Inconnu',"Comment il est mort. La fiche ne le dit pas."]])
d('jean-journal-soir',RG+'Journal-7e-colonial-1915-05-15-attaque-Part1-vue60.jpg',"Le journal du régiment : 18 h 30",'15 mai 1915','Ville-sur-Tourbe (Marne)','jeanr87',[1250,440,2120,1310],
 "Chaque régiment tient un journal. Celui du 7e colonial raconte heure par heure le soir où Jean disparaît.",
 [('regiment','temoin','Qui était là',"C'est le 7e Régiment qui occupait les tranchées le 15 Mai","Le régiment de Jean était donc en première ligne.",[l(518,1405,2120,22),l(564,1280,1500,22)]),
  ('indice','temoin',"Rien ne l'annonce","aucun indice ne faisait prévoir qu'une attaque ennemie fût, ce soir là, plus menaçante que les autres soirs","",[l(660,1660,2125,22),l(708,1285,2120,22),l(757,1285,1775,22)]),
  ('mines','parent','Trois explosions',"à 18 heures 30, trois commotions énormes et presque simultanées","Les Allemands ont creusé sous la terre et rempli des galeries d'explosif.",[l(1138,1635,2125,24),l(1186,1285,1780,24)]),
  ('crateres','parent','Trois cratères',"trois cratères s'ouvraient sous les tranchées de 1re ligne","",[l(1232,1565,2070,22),l(1280,1285,1625,24)])],
 ["IV. L'attaque.","{regiment|C'est le 7e Régiment qui occupait les tranchées le 15 Mai} au moment où l'ennemi donna l'attaque.",
  "La journée du 15 s'était écoulée, à peu de choses près, comme les précédentes, et {indice|aucun indice ne faisait prévoir qu'une attaque ennemie fût, ce soir là, plus menaçante que les autres soirs}. Nous avions remarqué, cependant, ce jour là et le précédent, sinon une plus grande abondance d'obus ennemis, tout au moins une plus forte proportion d'obus lourds.",
  "D'autre part, l'ennemi avait jeté ces deux derniers jours, sur nos éléments flanquants du Calvaire, un certain nombre de torpilles aériennes dont nous n'avions reçu auparavant aucun échantillon.",
  "Le soir du 15 Mai, {mines|à 18 heures 30, trois commotions énormes et presque simultanées}, furent ressenties dans tout le secteur et {crateres|trois cratères s'ouvraient sous les tranchées de 1re ligne} de la face Nord des Ouvrages décrits"],
 SJ+', vue 60',IMG('48591/image/25039',59),mots=[['Commotion',"Une secousse violente."],['Torpille aérienne',"Un gros obus de tranchée, lancé de tout près."]],
 apports=[['Lu',"L'heure et le déroulé de l'attaque."],['Déduit',"Que Jean était dans cette tranchée : son régiment y était, et il disparaît ce jour-là. Le journal ne le nomme pas."]])
d('jean-journal-assaut',RG+'Journal-7e-colonial-1915-05-15-attaque-Part2-vue61.jpg',"Le journal du régiment : l'assaut",'15 mai 1915','Ville-sur-Tourbe (Marne)','jeanr87',[240,140,2140,960],
 "La page suivante. Les Allemands se jettent dans la tranchée avant même que la terre ne soit retombée.",
 [('sauter','parent','La mine, puis la course',"L'ennemi venait de faire sauter nos tranchées","",[l(232,300,1065,24)]),
  ('fumee','temoin','La fumée',"toute l'étendue de la position se couvre d'une épaisse fumée qui masque toute vue","Le colonel ne voit plus rien, et les téléphones sont coupés.",[l(610,690,1070,22),l(657,255,1090,24),l(704,255,420,22)]),
  ('mottes','parent',"La terre retombe","alors que les mottes de terre de l'explosion tombaient encore, a fait irruption dans nos tranchées","",[l(377,1500,2115,24),l(424,1280,2125,24)]),
  ('sacs','temoin','La résistance',"quelques poignées de nos hommes (…) ont barré les boyaux","Avec des sacs de terre. Ils tiennent toute la nuit, et la tranchée est reprise le lendemain.",[l(660,1490,2120,24),l(805,1465,2130,24)])],
 ["{sauter|L'ennemi venait de faire sauter nos tranchées}, et, à la faveur de l'explosion, donnait l'assaut. (…)",
  "En quelques secondes, {fumee|toute l'étendue de la position se couvre d'une épaisse fumée qui masque toute vue}. Les communications téléphoniques sont coupées. (…)",
  "L'ennemi, {mottes|alors que les mottes de terre de l'explosion tombaient encore, a fait irruption dans nos tranchées} et est parvenu en foule nombreuse dans notre tranchée de soutien (…).",
  "Mais là, {sacs|quelques poignées de nos hommes} réunis autour de quelques uns de leurs officiers (…) {sacs|ont barré les boyaux} (…) avec des sacs de terre et tiennent l'ennemi en respect."],
 SJ+', vue 61',IMG('48591/image/25039',60),mots=[['Boyau',"Un couloir creusé dans la terre, qui relie deux tranchées."],['Tranchée de soutien',"La deuxième, juste derrière celle de première ligne."]],apports=[['Lu',"Le récit de l'assaut."]])
d('jean-journal-pertes',RG+'Journal-7e-colonial-1915-05-16-pertes-Part5-vue70.jpg',"Le journal du régiment : les pertes",'16 mai 1915','Ville-sur-Tourbe (Marne)','jeanr87',[180,180,1100,800],
 "Le lendemain, on compte. Jean est l'un des 165 disparus.",
 [('pertes','temoin','Le bilan',"Nos pertes dans l'engagement du 15 au 16 Mai","",[l(229,275,1025,24)]),
  ('tues','parent','Son régiment',"Troupe 77 tués, 159 blessés, 165 disparus","À quoi s'ajoutent quatre officiers tués et quatre blessés.",[l(560,400,1010,24)])],
 ["{pertes|Nos pertes dans l'engagement du 15 au 16 Mai} pour le total des deux Régiments de la 3e Brigade sont de : 14 officiers tués ou blessés, 563 hommes de troupe tués, blessés ou disparus. Ces pertes se décomposent ainsi :",
  "7e Régt. Officiers : 4 tués, 4 blessés. {tues|Troupe 77 tués, 159 blessés, 165 disparus}.","3e Régt. Officiers : 3 tués, 3 blessés. Troupe : 36 tués, 112 blessés et disparus."],
 SJ+', vue 70',IMG('48591/image/25039',69),apports=[['Lu',"Les chiffres."],['Inconnu',"Combien de ces disparus étaient enterrés sous les mines."]])

# ---------- Michel Floquet
d('michel-fiche',M+'Michel-Floquet-1893(frere-Ernestine).jpg',"La fiche militaire de Michel",'1913-1919','Guéret (Creuse)','michelf93',[185,935,1215,1290],
 "Sur sa fiche, tout tient en cinq lignes : caporal, disparu, prisonnier, rapatrié.",
 [('caporal','epoux','Caporal',"Caporal le 8 octobre 1915","",[l(1038,468,770,18)]),
  ('disparu','parent','La disparition',"Disparu le 9 avril 1916 au Combat de Bras (Meuse)","Bras est un village au nord de Verdun.",[l(1036,812,1195,20),l(1074,200,700,20)]),
  ('prisonnier','lieu','Il est vivant',"Prisonnier à Gardelegen","L'avis officiel est du 6 août 1916, quatre mois après sa capture.",[l(1114,200,515,18)]),
  ('rapatrie','lieu','Le retour',"Rapatrié d'Allemagne le 20 Janvier 1919","Deux mois après l'armistice.",[l(1148,818,1205,20),l(1188,200,415,20)])],
 ["Incorporé à compter du 28 nov[em]bre 1913. Arrivé au corps le 28 dudit, soldat de 2e classe le même jour. {caporal|Caporal le 8 octobre 1915}.",
  "{disparu|Disparu le 9 avril 1916 au Combat de Bras (Meuse)}, avis M[inistéri]el du 1er juin 1916. {prisonnier|Prisonnier à Gardelegen} (avis M[inistéri]el du 6 août 1916).",
  "{rapatrie|Rapatrié d'Allemagne le 20 Janvier 1919}. Classé service auxiliaire par la Commission de Réforme de Guéret le 27 mars 1919 (…)."],
 CREUSE+', 1 R 572, matricule 756',ARK+'s005b86645696a5c/5b8664569a332.fiche=arko_fiche_608998d6909da.moteur=arko_default_60b7735bea18e',
 mots=[['Service auxiliaire',"Un travail à l'armée, mais plus au combat."]],apports=[['Lu',"Le grade, la capture et le retour."]])
SM=MDH+"journal du 78e régiment d'infanterie, 26 N 663/3"
d('michel-journal',FG+'Journal-78e-RI-1916-04-08-au-09-Part1-vue62.jpg',"Le journal du régiment : le 9 avril",'9 avril 1916','Bras, près de Verdun (Meuse)','michelf93',[1385,480,2200,1150],
 "Le 9 avril 1916 est l'un des jours les plus durs de la bataille de Verdun. Voici ce que le régiment de Michel en écrit.",
 [('ecrase','parent','Le bois disparaît',"absolument écrasé par un tir rapide de gros minenwerfer","Ce sont de gros mortiers de tranchée allemands.",[l(617,1735,2110,22),l(664,1392,1755,22)]),
  ('fumee','temoin','On ne voit plus rien',"Une fumée et une poussière épaisses cachent toutes les positions","",[l(664,1762,2185,22),l(713,1392,1720,22)]),
  ('attaque','parent',"18 heures","l'ennemi donne l'attaque sans qu'on puisse s'en apercevoir","",[l(760,1565,2165,22),l(808,1410,1590,22)]),
  ('pris','parent','Pris ou tués',"dont les hommes sont pris ou tués","Michel est l'un des hommes pris. Sa compagnie exacte est inconnue.",[l(1092,1668,2070,22)])],
 ["Le tir est particulièrement intense sur le bois Franco-boche qui, sur la fin du jour, est {ecrase|absolument écrasé par un tir rapide de gros minenwerfer}. {fumee|Une fumée et une poussière épaisses cachent toutes les positions}.",
  "À 18 heures, {attaque|l'ennemi donne l'attaque sans qu'on puisse s'en apercevoir} du P.C. de Bras.",
  "L'assaut traverse le centre du 2e B[ataill]on et s'étend sur les deux côtés, rejetant notre gauche jusqu'au Monument où elle s'accroche et la droite vers le haut du ravin du Monument. Outre les pertes subies stoïquement au cours du bombardement, le B[ataill]on perd sa C[ompagn]ie du centre avec le poste entier du Chef de B[ataill]on et des fractions des deux C[ompagn]ies voisines {pris|dont les hommes sont pris ou tués}."],
 SM+', vue 62',IMG('44666/image/22273',61),mots=[['P.C.',"Poste de commandement."],['Minenwerfer',"Mortier allemand, « lanceur de mines »."]],apports=[['Lu',"Le récit de la journée."],['Déduit',"Que Michel était dans cette partie du front : la liste allemande dit qu'il est pris à la côte du Poivre, juste à côté."]])
d('michel-giessen',FG+'Croix-Rouge-liste-Giessen-Gardelegen-1916-Michel-FLOQUET-P40429.jpg',"Son nom sur une liste allemande",'10 juin 1916','Camp de Giessen (Allemagne)','michelf93',[120,10,1110,700],
 "Les Allemands envoyaient à la Croix-Rouge, à Genève, la liste de leurs prisonniers. Celle-ci traverse deux pages.",
 [('titre','lieu','Le transfert',"Evacués du Gflg Giessen sur le Gflg Gardelegen","Gflg est l'abréviation de Gefangenenlager, camp de prisonniers. Michel change donc de camp.",[[215,38,500,62],[640,38,850,62]]),
  ('michel','epoux','Michel',"Floquet Michel, Korp. 78","Caporal au 78e régiment. L'Allemand qui recopie écrit « Korp. ».",[[155,614,400,637]]),
  ('village','lieu',"Son village","Tercillat (Creuse), Châtelus-Malvaleix","Son village de naissance, et la commune où il habite.",[[412,614,574,637]]),
  ('poivre','parent',"L'endroit et le jour","Côte du Poivre, 9.4.16","Une colline au nord de Verdun, tout près de Bras. C'est le seul document qui dit où il a été pris.",[[727,612,822,637]]),
  ('numero','temoin','Son numéro',"2225","Son numéro de prisonnier.",[[822,612,868,637]])],
 ["{titre|Evacués du Gflg Giessen sur le Gflg Gardelegen}, 6e compagnie. 10 JUIN 1916","5. {michel|Floquet Michel, Korp. 78}. Né à {village|Tercillat (Creuse), domicilié à Châtelus-Malvaleix}, Creuse. Pris à {poivre|Côte du Poivre, le 9.4.16}. {numero|2225}"],
 CR+', liste P 40429','https://grandeguerre.icrc.org/fr/File/Details/3989862/6/2/',apports=[['Lu',"Le lieu et le jour de la capture."],['Recoupé',"La même date que sur sa fiche militaire."]])
d('michel-zerbst',FG+'Croix-Rouge-liste-Gardelegen-Zerbst-1916-Michel-FLOQUET-P41263.jpg',"Encore un camp : Zerbst",'24 juin 1916','Camp de Zerbst (Allemagne)','michelf93',[150,30,1115,560],
 "Deux semaines plus tard, une autre liste. Celle-ci est tapée à la machine.",
 [('titre','lieu','Le transfert',"Evacués du Gflag Gardelegen sur Gflag Zerbst","",[[370,38,895,75]]),
  ('michel','epoux','Michel',"756. Floquet Michel","756 est son matricule en France : c'est bien lui.",[[172,410,448,434]]),
  ('villages','lieu','Les deux villages',"Chatelus, Tercillot","Le secrétaire a inversé les colonnes et mal écrit Tercillat.",[[480,410,745,434]]),
  ('grade','temoin','Son régiment',"Cap. 78","",[[775,410,880,434]])],
 ["{titre|Evacués du Gflag Gardelegen sur Gflag Zerbst}. 24 JUIN 1916","{michel|756. Floquet Michel}. {villages|Chatelus, Tercillot}. {grade|Cap. 78} [régiment]. [Côte du Poivre. Zerbst]"],
 CR+', liste P 41263','https://grandeguerre.icrc.org/fr/File/Details/3989862/6/2/',apports=[['Lu',"Le nom, le matricule et le camp."]],aide="Les guillemets de la liste veulent dire « comme au-dessus ». Les mots remplacés sont entre crochets.")

# ---------- Frères Auvity
d('jean-auvity-journal',AG+'Journal-278e-RI-1914-09-19-au-20-Part2-vue13.jpg',"Le bataillon cerné",'20 septembre 1914','Ferme de Quennevières (Oise)','jeana86',[1420,140,2300,860],
 "Jean est au 278e régiment d'infanterie. À l'aube, le journal bascule en quelques lignes.",
 [('ravin','parent','Par le ravin',"en s'infiltrant par le ravin de Touvent, cernèrent le 6e Bataillon","Touvent, le lieu écrit sur la fiche de Jean.",[l(312,1822,2240,24),l(360,1445,2235,24)]),
  ('prisonniers','parent','Prisonniers',"dont la majeure partie fut faite prisonnière","",[l(408,1445,2240,26)]),
  ('aneantis','parent','Le bilan',"le 6e B[ataill]on et la 19e C[ompagn]ie furent presque anéantis","",[l(680,1862,2200,24),l(724,1445,1890,26)])],
 ["[Les Allemands,] profitant de la dispersion des unités du régiment qui avait été chargé d'occuper les emplacements précédemment tenus par deux régiments actifs, {ravin|en s'infiltrant par le ravin de Touvent, cernèrent le 6e Bataillon} {prisonniers|dont la majeure partie fut faite prisonnière} et continuèrent leur mouvement vers le nord (…).",
  "Dans cette action {aneantis|le 6e B[ataill]on et la 19e C[ompagn]ie furent presque anéantis}, les 17, 18, 20 ne purent rallier chacune qu'un effectif de 150 hommes environ."],
 MDH+"journal du 278e régiment d'infanterie, 26 N 737/1, vue 13",IMG('46001/image/23252',12),apports=[['Lu',"Le récit du 20 septembre."],['Déduit',"Que Jean était au 6e bataillon : c'est lui qui est cerné à Touvent."]])
d('jean-auvity-zossen',AG+'Croix-Rouge-liste-camp-Zossen-1914-Jean-AUVITY-C1837.jpg',"Jean, sur la liste du camp de Zossen",'Novembre 1914','Zossen, près de Berlin','jeana86',[60,70,1080,1290],
 "Moins de deux mois après sa capture, la Croix-Rouge sait où il est. En dessous de lui, trois hommes de son régiment, tous de la Creuse.",
 [('camp','lieu','Le camp',"CAMP DE ZOSSEN PRES BERLIN","",[[480,122,820,150]]),
  ('jean','epoux','Jean',"AUVITY Jean, 278. Inf.","Pris à « Noyon », la ville la plus proche.",[[238,1062,680,1106]]),
  ('louise','temoin',"Qui prévenir","Mme Louise Auvity à la Jocourt","L'adresse donnée par Jean, dans le canton de Boussac.",[[686,1060,1040,1125]]),
  ('creuse','temoin','Ses camarades',"GANSOINAT, THOMAZON, VERGNAUD","Trois autres Creusois du 278e, pris au même endroit.",[[238,1125,460,1280]])],
 ["FRANZOSEN. {camp|CAMP DE ZOSSEN PRES BERLIN}. NOV 1914","{jean|AUVITY Jean, 278. Inf.} Noyon, 1e Comp. {louise|Mme Louise Auvity à la Jocourt}, Cant. de Broussac (Creuse). 20 F.","{creuse|GANSOINAT} Eugène. {creuse|THOMAZON} Alexis. {creuse|VERGNAUD} Henri. (…)"],
 CR+', liste C 1837','https://grandeguerre.icrc.org/fr/List/1276626/735/1837/',apports=[['Lu',"Le régiment, le camp et l'adresse."],['Probable',"« 20 F. » est sans doute la somme qu'il avait sur lui."]])
d('jean-auvity-fiche',M+'Jean-Auvity(frere-Victor).jpg',"La fiche militaire de Jean",'1914-1919','Guéret (Creuse)','jeana86',[185,1345,1190,1640],
 "Quatre ans et quatre mois de captivité, en trois lignes.",
 [('disparu','parent','Disparu',"Disparu le 20 7bre 1914 à Touvent (Oise)","« 7bre » se lit septembre. C'est une vieille abréviation.",[l(1440,200,752,18)]),
  ('camp','lieu',"L'autre camp","Fait prisonnier, interné à Schneidemühl (Allemagne)","Aujourd'hui Piła, en Pologne.",[l(1480,220,1160,18)]),
  ('rapatrie','lieu','Le retour',"Rapatrié d'Allemagne le 23 Janvier 1919","La veille du retour de son frère Paul.",[l(1514,205,820,18)])],
 ["{disparu|Disparu le 20 7bre 1914 à Touvent (Oise)}, avis M[inistéri]el du 14 février 1915. {camp|Fait prisonnier, interné à Schneidemühl (Allemagne)}. {rapatrie|Rapatrié d'Allemagne le 23 Janvier 1919}. Rentré au dépôt le 27 mars 1919. Envoyé le 3 avril 1919 en congé illimité de démobilisation par le 78e Régiment Infanterie. Se retire à Clugnat, Creuse."],
 CREUSE+', matricule 1558','',apports=[['Lu',"La capture, le camp et le retour."]])
d('victor-journal',AG+'Journal-152e-RI-1914-10-26-au-11-02-vue72.jpg',"Le jour où Victor est blessé",'31 octobre 1914','La Costel, près de Saint-Dié (Vosges)','victor',[1400,190,2260,960],
 "Le journal du 152e régiment d'infanterie, le 31 octobre 1914. Il a plu toute la nuit.",
 [('menee','parent',"L'attaque","L'attaque principale, accompagnée d'une section du génie, est menée vigoureusement","",[l(380,1425,2240,22),l(422,1420,1600,22)]),
  ('costel','lieu','La ferme',"sur le mamelon La Costel qu'il occupe et où il se retranche","",[l(422,2085,2240,22),l(466,1420,1965,24)]),
  ('pertes','parent','Le prix',"Les pertes du Régiment à la suite de cette attaque s'élèvent à 23 blessés et 28 tués","Victor est très probablement l'un des 23 blessés : sa fiche donne le même jour.",[l(836,2160,2240,22),l(880,1420,2240,24),l(925,1425,1580,20)])],
 ["{menee|L'attaque principale, accompagnée d'une section du génie, est menée vigoureusement}. Le 3e B[ataill]on arrive presque sans pertes, {costel|sur le mamelon La Costel qu'il occupe et où il se retranche} ; la 8e C[ompagn]ie prolonge la ligne sous bois (…).",
  "Les pertes des allemands, qui n'ont pas bougé de leurs tranchées, sont inconnues mais ils ont souffert du tir de l'artillerie de 65 et de nos mitrailleuses. Le colonel couche à Charémont en prévision d'un retour offensif des allemands. {pertes|Les pertes du Régiment à la suite de cette attaque s'élèvent à 23 blessés et 28 tués}."],
 MDH+"journal du 152e régiment d'infanterie, 26 N 697/13, vue 72",IMG('45286/image/22740',71),mots=[['Génie',"Les soldats qui creusent, minent et construisent."],['Mamelon',"Une petite colline ronde."]],apports=[['Lu',"Le récit et les pertes."],['Déduit',"Le lien avec Victor : le journal ne nomme pas les blessés."]])
d('victor-fiche',M+'Victor-Auvity.jpg',"La fiche militaire de Victor",'1913-1919','Guéret (Creuse)','victor',[170,815,1075,1200],
 "Une commission de médecins décrit la blessure de l'arrière-grand-père de Camille, un an après.",
 [('balle','parent','La blessure',"blessure par balle ayant laissé dans la région scapulaire gauche postérieure une cicatrice adhérente et peu douloureuse","Derrière l'épaule gauche.",[l(882,640,1070,20),l(918,190,1060,20),l(950,190,630,20)]),
  ('guerre','parent','Reconnue',"(blessure de guerre)","Ces trois mots donnent droit à une pension.",[l(950,650,980,20)]),
  ('bras','parent','Un bras qui ne suit plus',"gênant les mouvements du bras gauche","Écrit en 1916. L'armée le garde, mais plus au combat.",[l(1110,532,1060,20)])],
 ["Incorporé à compter du 26 Nov[em]bre 1913. Arrivé au corps le 27 dudit. Classé dans le service auxiliaire pour « {balle|blessure par balle ayant laissé dans la région scapulaire gauche postérieure une cicatrice adhérente et peu douloureuse} » {guerre|(blessure de guerre)} par décision de M. le Gouverneur M[ilitai]re de Paris en date du 30 nov. 1915 (…).",
  "Maintenu service auxiliaire pour « blessure par balle ayant laissé une cicatrice légèrement adhérente et douloureuse {bras|gênant les mouvements du bras gauche} » par la 4e Commission spéciale de réforme de la Seine du 7 avril 1916."],
 CREUSE+', matricule 719',ARK+'s005c07fd8b276f8/5c07fd8b28633.fiche=arko_fiche_608998cc9e5b4.moteur=arko_default_60b7735bea18e',mots=[['Région scapulaire',"L'arrière de l'épaule."],['Adhérente',"La peau est restée collée au muscle."]],apports=[['Lu',"L'avis des médecins."]])
d('paul-journal',AG+'Journal-201e-RI-1918-07-25-Part2-vue156.jpg',"« Ils s'y sont sacrifiés »",'25 juillet 1918','Le Plessier-Huleu (Aisne)','paula',[370,680,1110,1240],
 "Un officier du 201e écrit pourquoi ses hommes ont été submergés. Paul, 19 ans, était parmi eux.",
 [('sommeil','parent','Sept nuits sans dormir',"hommes fatigués, à bout de souffle, ne dormant pas depuis plus de 7 nuits","",[l(712,405,1015,24),l(758,400,1025,24)]),
  ('ordre','temoin',"Ils pouvaient reculer","mais ils avaient reçu l'ordre de tenir la ligne à l'Est de la Station","La station de chemin de fer du Plessier-Huleu.",[l(1032,930,1045,22),l(1075,385,1010,22),l(1118,390,735,22)]),
  ('sacrifies','parent','Le sacrifice',"ils s'y sont sacrifiés et ce n'est qu'une infime minorité qui a pu nous rejoindre","",[l(1118,765,985,22),l(1166,395,1090,22),l(1212,390,822,22)])],
 ["{sommeil|hommes fatigués, à bout de souffle, ne dormant pas depuis plus de 7 nuits}, dont la résistance était par conséquent très amoindrie. La fatigue des déplacements, surtout les journées de combat, était grande.",
  "Au moment de l'attaque les hommes auraient pu lâcher et se replier sans combattre sur la ligne de soutien ; {ordre|mais ils avaient reçu l'ordre de tenir la ligne à l'Est de la Station} ; {sacrifies|ils s'y sont sacrifiés et ce n'est qu'une infime minorité qui a pu nous rejoindre} (…)."],
 MDH+"journal du 201e régiment d'infanterie, 26 N 711/7, vue 156",IMG('45493/image/22900',155),apports=[['Lu',"Le récit de l'officier."]])
d('paul-liste',AG+'Journal-201e-RI-1918-07-25-disparus-Paul-Auvity-Part3-vue158.jpg',"Paul, dans la liste des disparus",'25 juillet 1918','Le Plessier-Huleu (Aisne)','paula',[70,280,1000,1060],
 "Il est très rare qu'un journal de régiment nomme un simple soldat. Celui-ci le fait.",
 [('paul','epoux','Paul',"Auvity Paul","Troisième ligne. Le « 1 » est dans la colonne des disparus, et « do » veut dire « idem ».",[[82,346,720,392]]),
  ('total','parent','Le total',"4, 27, 120","Quatre tués, 27 blessés et 120 disparus.",[[260,992,645,1042]])],
 ["Lansel Robert, 1, d°. Marthiaud Pierre, 1, d°.","{paul|Auvity Paul}, [soldat], 1, d° [disparu].","Paret Alfred, 1, d°. Couvelard Alfred, 1, d°. Ville Marius, 1, d°. (…)","Total : {total|4, 27, 120}"],
 MDH+"journal du 201e régiment d'infanterie, 26 N 711/7, vue 158",IMG('45493/image/22900',157),apports=[['Lu',"Son nom, dans la colonne des disparus."],['Recoupé',"Sa fiche militaire : même jour, même lieu."]])
d('paul-fiche',M+'Paul-Auvity(frere-Victor).jpg',"La fiche militaire de Paul",'1917-1919','Guéret (Creuse)','paula',[150,1000,1150,1290],
 "On avait d'abord écrit « prisonnier ». Quelqu'un a barré le mot et noté « disparu » au-dessus.",
 [('disparu','parent','Le mot corrigé',"Disparu le 25 Juillet 1918 à Plessier-Huleu (Aisne)","",[[165,1130,1125,1182]]),
  ('interne','lieu','En Allemagne',"Interné en Allemagne","L'avis est du 1er octobre 1918. La famille a pu attendre plus de deux mois.",[l(1194,165,540,16)]),
  ('rapatrie','lieu','Le retour',"Rapatrié le 24 janvier 1919","Le lendemain de Jean.",[l(1236,165,630,18)])],
 ["Incorporé le 3 Mai 1917 (…). Passé au 126e Régiment d'Infanterie (aux armées) le 7 janvier 1918. Passé au 201e Régiment d'Infanterie le 19-6-1918. {disparu|~~Prisonnier~~ Disparu le 25 Juillet 1918 à Plessier-Huleu (Aisne)} (secteur de Blanzy). {interne|Interné en Allemagne}, avis M[inistéri]el (…) du 1er octobre 1918. {rapatrie|Rapatrié le 24 janvier 1919}. Passé au 78e Rég[imen]t d'Infanterie le 26 février 1919."],
 CREUSE+', matricule 534','',apports=[['Lu',"La capture et le retour."]])

# ---------- Henri Hardy
SH=MDH+"journal du 248e régiment d'infanterie, 26 N 727/10";kh=2458/1650
d('henri-attaque',HG+'Journal-248e-RI-1917-10-29-vue61.jpg',"5 h 40, l'attaque",'29 octobre 1917','Bois le Chaume, près de Verdun (Meuse)','henrih',[1020,520,1620,1150],
 "Le journal du 248e régiment d'infanterie raconte la matinée où Henri disparaît.",
 [('heure','lieu',"L'heure","À 5 h 40, les allemands déclenchent subitement sur nos premières lignes et sur les arrières un tir très violent","",[l(578,1090,1585,17),l(618,1035,1585,17)]),
  ('chemins','temoin','Son quartier',"tout le quartier des 4-Chemins (6e B[ataill]on)","C'est là que se trouve la compagnie d'Henri, la 22e.",[l(972,1436,1612,17),l(1012,1035,1235,17)]),
  ('aneantis','parent','Le bombardement',"dont les défenseurs avaient été anéantis par le bombardement","",[l(1087,1035,1560,17)])],
 ["{heure|À 5 h 40, les allemands déclenchent subitement sur nos premières lignes et sur les arrières un tir très violent} ne laissant aucun doute sur l'imminence d'une grosse attaque. Le 75 et l'artillerie lourde font aussitôt barrage sur tout le front du sous-secteur.",
  "À 6 h 10 le tir ennemi diminue d'intensité sur les premières lignes et s'allonge, en même temps que des rafales de mitrailleuses balaient toutes nos positions.",
  "L'infanterie ennemie attaque en forces sur le s[ous-]quartier de gauche du quartier des 2-Bois (4e B[ataill]on) et sur {chemins|tout le quartier des 4-Chemins (6e B[ataill]on)}. Des groupes importants pénètrent dans nos premières lignes et s'emparent de plusieurs îlots de résistance {aneantis|dont les défenseurs avaient été anéantis par le bombardement}."],
 SH+', vue 61',IMG('45819/image/23129',60),kh,mots=[['Le 75',"Le canon de campagne français, de 75 millimètres."],['Barrage',"Un rideau d'obus tiré pour empêcher l'ennemi d'avancer."]],apports=[['Lu',"Le récit de la matinée."]])
d('henri-compagnie',HG+'Journal-248e-RI-1917-10-29-vue62.jpg',"La compagnie d'Henri submergée",'29 octobre 1917','Bois le Chaume, près de Verdun (Meuse)','henrih',[260,780,840,1155],
 "La page suivante du même journal cite sa compagnie, la 22e.",
 [('critique','temoin','La situation',"la situation était plus critique","",[l(856,447,745,17)]),
  ('compagnie','parent',"Sa compagnie","(22e C[ompagn]ie) complètement bouleversé et submergé par l'attaque","« Bouleversé » : retourné par les obus.",[l(895,420,822,18),l(934,276,394,17)]),
  ('liaison','parent','Isolée',"n'avait plus de liaison avec les éléments voisins","Plus personne ne sait ce que devient la compagnie.",[l(934,398,795,17),l(974,276,350,17)]),
  ('voisine','temoin','La compagnie voisine',"La 21e C[ompagn]ie (…) avait été anéantie","",[l(972,480,825,17),l(1013,272,494,17)])],
 ["Dans le quartier des 4-Chemins où l'ennemi avait également pénétré, {critique|la situation était plus critique}. Le sous-quartier de droite {compagnie|(22e C[ompagn]ie) complètement bouleversé et submergé par l'attaque} {liaison|n'avait plus de liaison avec les éléments voisins}.",
  "{voisine|La 21e C[ompagn]ie} occupant le s[ous-]quartier de gauche {voisine|avait été anéantie} et l'ennemi occupait les barrages de l'observatoire et de la Goulette."],
 SH+', vue 62',IMG('45819/image/23129',61),2474/1650,apports=[['Lu',"Le sort de la 22e compagnie."],['Recoupé',"La liste des disparus et la fiche de la Croix-Rouge disent bien « 22e »."]])
d('henri-disparus',HG+'Journal-248e-RI-1917-10-29-disparus-vue69.jpg',"Son nom, en haut de la page",'29 octobre 1917','Bois le Chaume, près de Verdun (Meuse)','henrih',[1020,120,1600,700],
 "Le régiment dresse la liste de ses pertes, nom par nom.",
 [('henri','epoux','Henri',"Hardy Henri, Serg[en]t","Le « 1 » est dans la colonne « disparus ».",[[1040,186,1440,226]]),
  ('cie','temoin','Sa compagnie',"22e C[ompagn]ie","",[[1448,190,1530,224]]),
  ('autres','parent','Les suivants',"Grolleau, Bourgeois, Rodier, Cornec, Nicolas, Lemonnier, Benquet, Poher","Huit camarades de la même compagnie, disparus le même jour.",[[1040,228,1440,536]])],
 ["{henri|Hardy Henri, Serg[en]t}, 1 [disparu], {cie|22e C[ompagn]ie}","{autres|Grolleau} Paul, 1. {autres|Bourgeois} Maurice, 1. {autres|Rodier} Louis, 1. {autres|Cornec} François, 1. {autres|Nicolas} Adrien, 1. {autres|Lemonnier} Michel, 1. {autres|Benquet} Paul, 1. {autres|Poher} François, 1. (…)"],
 SH+', vue 69',IMG('45819/image/23129',68),2441/1650,apports=[['Lu',"Son nom, son grade et sa compagnie."]])
d('henri-croix-rouge',HG+'Fiche-Croix-Rouge-Henri-Hardy-demande-famille.jpg',"Un père cherche son fils",'Novembre 1917 à février 1918','Genève (Suisse)','henrih emileh',[30,30,1175,1745],
 "Sans nouvelles, Émile Hardy écrit à la Croix-Rouge. À Genève, on tape sa demande sur une fiche. Les réponses s'ajoutent ensuite, au crayon et au tampon.",
 [('henri','epoux','Henri',"HARDI Henri, Sergent au 248me d'Inf. 22me Comp","Le nom est mal écrit. La naissance, le 9 juillet 1893 à Charly-sur-Marne, prouve que c'est lui.",[[95,278,515,340],[95,395,1168,450]]),
  ('disparu','parent',"Ce que sait la famille","Disparu depuis le 29 Oct (1917). Combat-bois-des-Caurières","",[[548,575,1135,625],[95,630,1100,735]]),
  ('pere','temoin','Son père',"M. Hardi-Bourniche (père) à Saulchery","L'usage de l'époque : le nom du mari suivi de celui de sa femme, née Bourniche.",[[295,795,1095,905]]),
  ('negatif','parent','Première réponse',"Négatif envoyé, 23 I 18","Le 23 janvier 1918 : on ne l'a trouvé sur aucune liste.",[[140,1010,980,1075]]),
  ('trouve','lieu','Retrouvé !',"P 74378. 31/1/18. H.H. Serg[en]t 248 (…) pris 29/10/17 B. des Chaumes","Huit jours plus tard, son nom arrive sur la liste allemande P 74378.",[[60,1085,1165,1240]]),
  ('famille','epoux','La nouvelle arrive',"Communiqué famille, 12.2.18","Trois mois et demi après la disparition.",[[590,1395,1125,1545]])],
 ["F.s.N. 237624. {henri|HARDI Henri, Sergent au 248me d'Inf. 22me Comp}. Matricule 8052. Classe 1913. Né le 9 Juillet 1893 à Charly-sur-Marne (Aisne). {disparu|Disparu depuis le 29 Oct (1917). Combat-bois-des-Caurières}.",
  "Rép : {pere|M. Hardi-Bourniche (père) à Saulchery}, par Charly-s/Marne (Aisne).","{negatif|Négatif envoyé, 23 I 18}",
  "{trouve|P 74378. 31/1/18. H.H. Serg[en]t 248 [inf.] pris 29/10/17 B. des Chaumes}, né 9/7/93 Charly s/M, ad[resse] fam[ille] ci-dessus, évacué de Montmédy sur Gef[angenen]lag[er] Giessen. {famille|Communiqué famille, 12.2.18}",
  "A écrit de Giessen n° 4615 [?], Bar[aque] C (…) rens[eignemen]t du 20/I/18 (…)"],
 CR+", demande F.s.N. 237624",'https://grandeguerre.icrc.org/fr/File/Details/2362186/6/2/',604/1200,apports=[['Lu',"Les dates de la recherche."],['Incertain',"Les dernières lignes au crayon : Henri aurait écrit lui-même de Giessen."]])
d('henri-giessen',HG+'Liste-camp-Giessen-Henri-Hardy-1918-01-31-P74378.jpg',"La liste qui le retrouve",'31 janvier 1918','Camp de Giessen (Allemagne)','henrih',[215,60,1310,900],
 "Voici la liste P 74378, celle que cite la fiche de la Croix-Rouge. Les colonnes sont imprimées en allemand gothique.",
 [('date','lieu',"L'arrivée à Genève","31 JAN 1918","",[[605,80,795,125]]),
  ('henri','epoux','Henri',"Hardy Henri, sergt 248 IR","IR : Infanterie-Regiment.",[[245,495,710,580]]),
  ('capture','parent','La capture',"29-10-17 B. Chaumes, Montmédy","Le bois le Chaume, puis un premier camp à Montmédy, dans la Meuse occupée.",[[722,495,1000,575]]),
  ('adresse','temoin','Ses proches',"M[onsieu]r Hardy à Saulchery par Charly s/Marne (Aisne)","Cette fois le nom est bien écrit.",[[1005,480,1290,592]]),
  ('huon','temoin','Le suivant',"Huon Eugène, sergt 248 IR, 29-10-17","Un sergent breton du même régiment, pris le même jour.",[[245,650,1000,735]])],
 ["{date|31 JAN 1918}. Gflg. Giessen, venant de","20. {henri|Hardy Henri, sergt 248 IR}, {capture|29-10-17 B. Chaumes, Montmédy}, 9-7-93 Charly s/Marne, {adresse|Mr Hardy à Saulchery par Charly S/Marne (Aisne)}","21. {huon|Huon Eugène, sergt 248 IR, 29-10-17} B. Chaumes, Montmédy (…)"],
 CR+', liste P 74378','https://grandeguerre.icrc.org/fr/List/4441993/731/74378/',1211/1431,apports=[['Lu',"Le lieu, la date et l'adresse du père."],['Recoupé',"La fiche de recherche cite cette liste et cette date."]])
d('henri-meschede',HG+'Liste-camp-Meschede-Henri-Hardy-1918-04-12-P78165.jpg',"Le dernier camp connu",'12 avril 1918','Camp de Meschede (Allemagne)','henrih',[205,60,1310,1470],
 "Au printemps 1918, Henri est transféré à Meschede. C'est de là, ou d'un camp voisin, qu'il s'évade.",
 [('camp','lieu','Le camp',"Meschede venant du [Lager Giessen]","Écrit au crayon rouge.",[[470,262,985,312]]),
  ('henri','epoux','Henri',"105. HARDY Henri, [Serg.] 248, 22 K.","22 K. : 22e compagnie.",[[245,1348,725,1462]]),
  ('verdun','parent','La capture',"Verdun 29.10.17","",[[732,1345,998,1385]]),
  ('pere','temoin','Son père',"M. Hardy Sauchery (Aisne)","Il manque une lettre à Saulchery.",[[1015,1345,1265,1460]])],
 ["12 AVR 1918. {camp|Meschede venant du [Lager Giessen]}","{henri|105. HARDY Henri, [Serg.], Inf. 248, 22 K.} {verdun|Verdun 29.10.17}, Lager Giessen, 9.7.93 Charly s/Marne, {pere|M. Hardy Sauchery (Aisne)}"],
 CR+', liste P 78165','https://grandeguerre.icrc.org/fr/List/4441993/731/78165/',1211/1496,apports=[['Lu',"Le transfert à Meschede."],['Inconnu',"D'où et comment il s'est évadé."]])

# ---------- Géry Desjardins
SG="Archives nationales, base Léonore, dossier LH//750/19";LG=LEO+'114017';kg=1154/1300
d('gery-bapteme',DL+'page2-acte-de-bapteme-1779.jpg',"Son baptême, recopié en 1817",'28 février 1779','Hordain (Nord)','gery jb1739 avet',[60,60,1270,1240],
 "Pour prouver qui il est, Géry fait recopier son baptême par le maire de Hordain. Le papier porte les fleurs de lys : le roi est revenu.",
 [('date','lieu','La date',"L'an Mil sept Cent septante dix neuf, Le vingt huit de fevrier","On dit « septante » dans le Nord.",[[315,495,1140,558]]),
  ('gery','epoux',"L'enfant","gery françois Desjardins né le même jour","Souligné à l'encre par l'administration.",[[590,558,1160,618]]),
  ('parents','parent','Ses parents',"jean Baptiste Desjardins, carrieur (…) et de Marie françoise avet","Ce sont aussi les parents d'Albert, l'ancêtre de Camille. Le père taille la pierre.",[[660,612,1260,668],[545,665,900,715]]),
  ('parrain','temoin','Son parrain',"gery lefebvre, garçon, qui a déclaré ne savoir écrire","Il donne son prénom à l'enfant. Saint Géry est un évêque de Cambrai.",[[415,718,1215,768]]),
  ('absent','parent','Le père absent',"le pere absent","",[[660,848,870,888]])],
 ["Du registre aux actes de l'état Civil de la Commune d'hordain pour l'an Mil sept Cent soixante dix neuf, est extrait l'acte dont la teneur s'ensuit.",
  "{date|L'an Mil sept Cent septante dix neuf, Le vingt huit de fevrier} a été Baptisé par nous, {gery|gery françois Desjardins né le même jour} à trois heures après midi, fils légitime de {parents|jean Baptiste Desjardins, carrieur} de son stile, {parents|et de Marie françoise avet} son épouse, de cette paroisse,",
  "a été parrain {parrain|gery lefebvre, garçon, qui a déclaré ne savoir écrire}, de ce enquis suivant l'ordonnance, et Marraine petronille Rufin jeune fille soussignée, {absent|le pere absent}. Sont signés petronille Rufin, J. B. Debrun curé.",
  "pour extrait certifié collationné conforme à l'original delivré à hordain le 23 fevrier 1817. Fardel, maire"],
 SG+', page 2',LG,kg,mots=[['De son stile',"De son métier."],['Collationné',"Comparé mot à mot avec l'original."],['Carrieur',"Carrier : il extrait la pierre."]],
 apports=[['Lu',"Ses parents, ce qui en fait le frère d'Albert."]])
d('gery-campagnes',DL+'page4-etat-des-services.jpg',"Quinze ans de guerre en un tableau",'1802-1817','Metz (Moselle)','gery',[45,40,1235,500],
 "L'armée du roi certifie les services rendus à l'Empereur. À gauche ses grades, à droite ses guerres.",
 [('gery','epoux','Géry',"Desjardins (Gery françois) M[aréch]al des Logis, né à d'Hordain","",[[270,55,830,88]]),
  ('soldat','lieu',"L'entrée dans l'armée","Soldat (…) 6 avril 1802","Il a 23 ans.",[[185,234,362,256]]),
  ('marechal','epoux','Maréchal des logis',"16 mars 1811","L'équivalent de sergent, dans les troupes à cheval.",[[185,300,405,322]]),
  ('legion','epoux',"La Légion d'honneur","Légionnaire 25 7bre 1814","Septembre 1814 : Napoléon est à l'île d'Elbe, et c'est Louis XVIII qui le décore.",[[185,402,328,424]]),
  ('ocean','lieu',"1803 à 1805","Côtes de l'océan","L'armée qui devait débarquer en Angleterre.",[[675,236,890,258]]),
  ('allemagne','lieu',"Les campagnes de l'Empire","Allemagne, Prusse et Pologne, Allemagne","Les années d'Austerlitz, d'Iéna et de Wagram. Rien ne dit qu'il était à ces batailles.",[[675,268,890,368]]),
  ('russie','parent','La Russie',"1812 Russie","Sur la grande armée partie en Russie, très peu d'hommes sont revenus. Géry est l'un d'eux.",[[668,376,890,398]]),
  ('saxe','parent','La Saxe',"1813 Saxe","La dernière campagne en Allemagne, celle de Leipzig.",[[668,398,890,420]]),
  ('total','temoin','Le total',"Total des Campagnes, 10","",[[685,448,895,476]])],
 ["N° de matricule 10. {gery|M. Desjardins (Gery françois) Mal des Logis, né à d'Hordain}, dép. du Nord, le 28 fevrier 1779, fils de Jean Baptiste et de Marie françoise Avet",
  "Train d'artillerie. {soldat|Soldat, 6 avril 1802}. Brigadier, 30 juin 1803. {marechal|Maréchal des Logis, 16 mars 1811}. {legion|Légionnaire, 25 7bre 1814}. Total des services au 1er fevrier 1817 : 14 [ans] 9 [mois] 24 [jours].",
  "Campagnes de guerre. An 12, 13, {ocean|Côtes de l'océan}, 2. An 14, 1806, {allemagne|Allemagne}, 2. 1807, 1808, {allemagne|Prusse et Pologne}, 2. 1809, 1811, {allemagne|Allemagne}, 2. {russie|1812, Russie}, 1. {saxe|1813, Saxe}, 1. {total|Total des Campagnes, 10}.",
  "Certifié par nous Membres du Conseil d'Administration dudit Escadron. Metz, le 1er fevrier 1817."],
 SG+', page 4',LG,2154/1300,mots=[["Train d'artillerie","Les conducteurs qui mènent les chevaux, les canons et les munitions."],['An 12, an 13',"Le calendrier de la Révolution : de septembre 1803 à septembre 1805."]],
 apports=[['Lu',"Ses grades et ses dix campagnes."],['Inconnu',"Les batailles : la colonne est restée vide."]])
d('gery-serment-1817',DL+'page6-serment.jpg',"Je jure d'être fidèle au Roi",'16 février 1817','Metz (Moselle)','gery',[25,130,1265,1230],
 "Pour garder sa médaille, l'ancien soldat de Napoléon doit jurer fidélité à Louis XVIII. Le texte est imprimé, il ne reste qu'à signer.",
 [('ordre','temoin',"Un ordre devenu royal","ORDRE ROYAL DE LA LÉGION D'HONNEUR","Napoléon avait créé la Légion d'honneur en 1802. Le roi l'a gardée, en changeant son nom.",[[380,135,1130,250]]),
  ('serment','parent','Le serment',"Je jure d'être fidèle au ROI, à l'honneur et à la Patrie","",[[338,552,1165,596]]),
  ('reveler','parent','Et de dénoncer',"de révéler à l'instant tout ce qui pourrait venir à ma connaissance, et qui serait contraire au service de Sa Majesté","",[[338,604,1165,692]]),
  ('metz','lieu','Où et quand',"Metz, le seize février 1817","",[[375,985,1145,1050]]),
  ('signature','epoux','Sa signature',"Desjardins","Il sait écrire, ce qui n'est pas courant pour le fils d'un carrier.",[[675,1085,890,1200]])],
 ["{ordre|ORDRE ROYAL DE LA LÉGION D'HONNEUR}. FORMULE DU SERMENT.",
  "{serment|Je jure d'être fidèle au ROI, à l'honneur et à la Patrie} ; {reveler|de révéler à l'instant tout ce qui pourrait venir à ma connaissance, et qui serait contraire au service de Sa Majesté} et au bien de l'État ; de ne prendre aucun service et de ne recevoir aucune pension ni traitement d'un Prince étranger, sans le consentement exprès de Sa Majesté ; d'observer les lois, ordonnances et réglemens, et généralement faire tout ce qui est du devoir d'un brave et loyal Chevalier de la Légion d'honneur.",
  "À {metz|Metz le seize février 1817}. {signature|Desjardins}"],
 SG+', page 6',LG,kg,apports=[['Vu',"Sa signature."]])

# ---------- Georges Desjardins
d('georges-fiche',M+'Georges-Desjardins-Part1.jpg',"La fiche militaire de Georges",'1907-1919','Soissons (Aisne)','georges theophile leblanc',[115,130,1440,1320],
 "Le recto de sa fiche : un portrait en quelques mots, puis tous ses régiments. L'encoche en bas à gauche est une note collée plus tard.",
 [('georges','epoux','Georges',"Desjardins Georges, né le 15 Avril 1886 à Celles-sur-Aisne","",[[215,150,915,265],[155,350,860,388]]),
  ('metier','epoux','Son métier',"domestique de culture","Ouvrier logé dans une ferme.",[l(476,600,885,18)]),
  ('parents','parent','Ses parents',"fils de Théophile et de Leblanc Adolphine","",[l(512,140,845,18)]),
  ('portrait','temoin','Son portrait',"cheveux châtain foncé, yeux noirs, 1 m 63","Aucune photo de lui n'a été retrouvée. C'est tout ce qu'on sait de son visage.",[[950,355,1415,530]]),
  ('rappel','parent','La guerre',"Rappelé à l'activité au 54e Régiment d'Infanterie par décret du 1er Août 1914 (Mobilisation Générale)","",[l(1062,340,890,18),l(1096,135,928,18)]),
  ('passe','temoin','Son second régiment',"Passé au 287e Régiment d'Infanterie le 11 Juin 1916","Celui du Chemin des Dames.",[l(1128,610,910,18),l(1162,135,490,18)]),
  ('fin','lieu','La démobilisation',"Envoyé en congé illimité de démobilisation (…) le 4 Février 1919","",[l(1246,325,935,18),l(1278,140,650,18)])],
 ["{georges|Desjardins Georges, né le 15 Avril 1886 à Celles-sur-Aisne}, canton de Vailly, département de l'Aisne, profession de {metier|domestique de culture}, {parents|fils de Théophile et de Leblanc Adolphine}. {portrait|Cheveux et sourcils châtain foncé, yeux noirs, front ordinaire, nez moyen, bouche petite, menton rond, visage ovale. Taille 1 m 63}.",
  "Incorporé au 54e Régiment d'Infanterie à compter du 8 Octobre 1907 (…). Envoyé dans ses foyers le 25 septembre 1909 (…). A reçu un certificat de bonne conduite.",
  "{rappel|Rappelé à l'activité au 54e Régiment d'Infanterie par décret du 1er Août 1914 (Mobilisation Générale)}. Arrivé au corps le 4 Août 1914. {passe|Passé au 287e Régiment d'Infanterie le 11 Juin 1916}. Passé au 124e Rég[imen]t Territorial d'Infanterie le 24 Décembre 1917 (…). Soldat de 1re classe le 14 Juillet 1918. Passé au 5e Rég[imen]t du Génie le 5 Novembre 1918. {fin|Envoyé en congé illimité de démobilisation (…) le 4 Février 1919} à Nanteuil-Saâcy (Seine-et-Marne)."],
 "Archives départementales de l'Aisne, registre matricule, matricule 905",'',2072/1650,mots=[['Territorial',"Un régiment d'hommes plus âgés, moins exposés."]],apports=[['Lu',"Son portrait et ses régiments."]])
d('georges-journal',DG+'Journal-287e-RI-1917-04-16-au-17-vue33.jpg',"Le journal du régiment : le 16 avril",'16 avril 1917','Entre la Miette et l\'Aisne (Aisne)','georges',[250,700,1610,1100],
 "Le premier jour de l'offensive du Chemin des Dames. La page se lit de gauche à droite : la marche, puis l'arrêt.",
 [('passerelles','lieu',"6 h 45","les B[ataill]ons passent les passerelles","Ils franchissent la rivière Aisne sur de petits ponts posés par l'armée.",[l(856,280,705,17)]),
  ('saxe','temoin','La résistance',"la résistance opiniâtre de l'ennemi dans l'ouvrage du Roi de Saxe","Un petit fort de tranchées.",[l(1028,420,810,17),l(1064,265,590,17)]),
  ('impossible','parent','Le lendemain',"toute nouvelle progression devenant impossible","Le 17 avril, l'attaque est finie.",[l(824,1538,1600,17),l(858,1045,1508,17)])],
 ["6 heures = heure H. 6 h 45 : {passerelles|les B[ataill]ons passent les passerelles} et vont se placer dans les tranchées qui leur ont été assignées (Centres de l'Autobus et de Tarbes).",
  "9 heures : Le 4e B[ataill]on (B[ataill]on Veyssière) doit suivre à 500 m. le mouvement du 267e. Sa marche est retardée par {saxe|la résistance opiniâtre de l'ennemi dans l'ouvrage du Roi de Saxe} où un îlot de résistance s'est constitué. (…)",
  "Toutes les 1res et 2es positions allemandes sont enlevées, mais la progression est arrêtée sur la 3e position allemande. (…) Pertes = tués : un sergent, trois caporaux, 29 soldats (…). Blessés : (…) 142 soldats (…). disparus : 2 caporaux et 22 soldats.",
  "17 avril 1917. Les troupes organisent le terrain conquis, {impossible|toute nouvelle progression devenant impossible} (…)."],
 MDH+"journal du 287e régiment d'infanterie, 26 N 739/6, vue 33",IMG('46048/image/23283',32),2292/1650,mots=[['Heure H',"L'heure fixée pour l'attaque."]],apports=[['Lu',"Le déroulé et les pertes."],['Recoupé',"La citation de Georges est datée du même jour. Le journal ne le nomme pas."]])

# ---------- Jacques Beaujard
kj=1523/1650
d('jacques-fiche',F+'actes-beaujard/guerres/Registre-Matricule-Jacques-Beaujard.jpg',"La fiche militaire de Jacques",'1897-1919','Guéret (Creuse)','jacquesb silvainb jannot',[75,60,1570,1230],
 "Le portrait administratif de Jacques à 20 ans, et la raison pour laquelle il n'a fait qu'un an de service.",
 [('jacques','epoux','Jacques',"Beaujard Jacques, né le 11 Janvier 1877 à Nouzerines","",[[410,85,890,165],[265,168,430,206],[160,300,885,348]]),
  ('parents','parent','Ses parents',"fils de feu Silvain et de Cholin Anne","« Feu » veut dire que son père est mort.",[[95,472,850,512]]),
  ('veuve','parent','Dispensé',"Dispensé art. 21, fils aîné de veuve","La loi gardait à la maison celui qui faisait vivre sa mère.",[[100,722,700,768]]),
  ('portrait','temoin','Son portrait',"châtains, yeux gris bleu, 1 m 69","",[[1035,310,1565,462]]),
  ('regiments','temoin','Ses régiments',"91e, 4e, 33e, 275e, 261e, 42e","De plus en plus nombreux, au point qu'il a fallu coller un papier.",[[1225,1135,1600,1410]])],
 ["{jacques|Beaujard Jacques, né le 11 Janvier 1877 à Nouzerines}, canton de Boussac, département de la Creuse, profession de cultivateur, {parents|fils de feu Silvain et de Cholin Anne}. {portrait|Cheveux et sourcils châtains, yeux gris bleu, front ordinaire, nez petit, bouche moyenne, menton rond, visage ovale. Taille 1 m 69}.",
  "Décision du conseil de révision : {veuve|Dispensé art. 21, fils aîné de veuve}.",
  "Incorporé au 78e Rég[imen]t d'Inf[anter]ie à compter du 14 Novembre 1898 (…). Envoyé en congé le 20 septembre 1899 en attendant son passage dans la réserve de l'armée active. Certificat de bonne conduite « accordé ».",
  "{regiments|91e Régt Tal d'Infie à Guéret. 4e Régt Infie. 33e Régt Infie. 275e Régt d'Infanterie. 261e Régt d'Infie. 42e Régt Tal d'Infie}."],
 CREUSE+', matricule 259','',kj,apports=[['Lu',"Son portrait et ses régiments."]])
d('jacques-journal',F+'actes-beaujard/guerres/Journal-261e-RI-1916-06-28-au-30(jour-blessure-Jacques).jpg',"Le journal du régiment : le 28 juin",'28 juin 1916','Thiaumont, près de Verdun (Meuse)','jacquesb',[70,90,830,1080],
 "Le jour où un éclat casse la jambe de Jacques, vu par le journal de son régiment.",
 [('thiaumont','lieu',"L'endroit","nous progressons légèrement sur la ligne Retranchement Z, ouvrage Thiaumont","Un petit fort de béton, pris et repris sans arrêt pendant l'été 1916.",[l(228,255,820,16),l(264,228,435,16)]),
  ('soir','parent','18 h 30',"l'ennemi après un tir de pilonnage de 2 h ½ attaque","Deux heures et demie d'obus, puis l'assaut.",[l(608,345,810,16)]),
  ('trous','temoin',"De trou en trou","la progression de trous d'obus à trous d'obus nous a permis d'élargir notre ligne","Il n'y a plus de tranchée. Les hommes avancent d'un trou à l'autre.",[l(748,435,795,16),l(784,230,525,16)]),
  ('pertes','parent','Le bilan du jour',"Tués 68, Blessés 184, Disparus 12","Jacques est l'un des 184 blessés.",[[225,870,545,970]])],
 ["28 Juin (suite). [Nous repoussons l'attaque ennemie] lui infligeant des pertes sérieuses et lui faisant une quinzaine de prisonniers. Nous maintenons entièrement notre ligne et {thiaumont|nous progressons légèrement sur la ligne Retranchement Z, ouvrage Thiaumont}. (…)",
  "À 18 h 30 {soir|l'ennemi après un tir de pilonnage de 2 h ½ attaque} les positions françaises de la cote 321. La section de mitrailleuses du 247e tirant sur les allemands qui s'avancent à l'attaque contribue à repousser cette attaque.",
  "Au cours de la journée {trous|la progression de trous d'obus à trous d'obus nous a permis d'élargir notre ligne} autour du retranchement Z d'environ 50 m.",
  "Pertes. 1° Troupe : a) {pertes|Tués = 68, b) Blessés = 184, c) Disparus = 12}. 2° Officiers : néant."],
 MDH+"journal du 261e régiment d'infanterie, 26 N 731/1",'',1221/1650,mots=[['Cote 321',"Une colline de 321 mètres. L'armée nomme les hauteurs par leur altitude."]],apports=[['Lu',"Les combats et les pertes."],['Recoupé',"La fiche de Jacques donne la même date et « devant Thiaumont »."]])

# ---------- Paul Velay
d('valentin-fiche',M+'Paul-Baptistin-Velay(frere-Auguste,resistant).jpg',"La fiche militaire de Paul Velay",'1920-1957','Avignon (Vaucluse)','paulv jules pourchy',[150,520,1370,1417],
 "Une fiche militaire ordinaire, recouverte de papiers collés après la guerre. C'est là que son rôle dans la Résistance est écrit.",
 [('rail','temoin','Cheminot',"Classé dans l'affectation spéciale de l'administration des chemins de fer P.L.M. à Avignon","En cas de guerre, les cheminots restent à leur poste.",[[145,1040,765,1142],[145,1148,502,1180]]),
  ('reseau','epoux','Le réseau',"en qualité d'agent P1 du 1.10.42 au 31.12.43 au réseau résistance fer","Un agent P1 aide le réseau tout en gardant son travail.",[[145,1192,945,1290]]),
  ('citation','parent','La citation',"agent de renseignements en territoire occupé par l'ennemi, a porté la lutte contre l'Allemand à un rare degré de dévouement","",[[950,812,1355,1000],[950,1014,1200,1044]]),
  ('gestapo','parent',"La prison","incarcéré par la Gestapo a conservé tout son sang froid pour ne pas compromettre ses amis","Il n'a donné personne.",[[1204,1014,1355,1044],[950,1058,1355,1196]]),
  ('croix','epoux','Les médailles',"Croix de guerre étoile d'argent, Médaille de la Liberté","La Médaille de la Liberté est américaine.",[[950,1255,1355,1372]]),
  ('carte','lieu','Reconnu en 1952',"Carte du combattant volontaire de la Résistance","",[[950,665,1355,750]])],
 ["Détail des services. Appelé à l'activité, affecté au 173e R[é]g[iment d']Inf[anterie] 4.10.20. (…) Renvoyé dans ses foyers le 4.3.22. {rail|Classé dans l'affectation spéciale de l'administration des chemins de fer P.L.M. à Avignon}. A servi au[x] F.F.C. {reseau|en qualité d'agent P1 du 1.10.42 au 31.12.43 au réseau résistance fer} (…).",
  "Carte d'interné résistant (…) du 28.3.52. Carte du combattant n° 28402 du 2.5.52. {carte|Carte du combattant volontaire de la Résistance} n° 02720 du 24.6.52.",
  "Citations. Cité à l'O. de la division, {citation|agent de renseignements en territoire occupé par l'ennemi, a porté la lutte contre l'Allemand à un rare degré de dévouement}, {gestapo|incarcéré par la Gestapo a conservé tout son sang froid pour ne pas compromettre ses amis}.",
  "Décorations. {croix|Croix de guerre étoile d'argent, Médaille de la Liberté}. Croix du c[ombattan]t volontaire 39-45 (…)."],
 "Archives départementales de Vaucluse, registre matricule, matricule 1715",'',3136/1650,mots=[['F.F.C.',"Forces françaises combattantes, le nom officiel des réseaux de la Résistance."]],apports=[['Lu',"Le réseau, la citation et les médailles."],['Inconnu',"Dans quelle prison il était."]])

# ---------- Antoine Vellein
d('vellein-registre',F+'velay/guerres/Registre-Matricule-Antoine-Vellein-1813-9e-RI-ligne-vue203.jpg',"Antoine, soldat n° 16805",'1813-1814',"9e régiment d'infanterie de ligne",'antoinev',[50,1590,1290,1890],
 "Le grand registre du 9e régiment de ligne. Une case par homme : le nom, le portrait, l'arrivée et la sortie.",
 [('antoine','epoux','Antoine',"N° 16805. antoine jacques Vellein","",[[60,1602,345,1665]]),
  ('parents','parent','Ses parents',"fils de Jacques et de Esprit Berbizot [?]","Esprite Berbizier. Le secrétaire écrit comme il entend.",[[60,1662,240,1708]]),
  ('portrait','temoin','Son portrait',"1 m 630, visage ovale, front étroit, yeux bruns, nez bien fait, cheveux noirs","Il n'existe aucune image de lui. Ces lignes ont été écrites en le regardant.",[[60,1752,340,1850]]),
  ('arrivee','lieu',"L'arrivée","Arrivé au Corps le 25 avril 1813","Il vient du 52e de ligne, où il était arrivé le même jour.",[[352,1625,585,1652]]),
  ('metier','epoux','Son métier',"profession de Tisserand","",[[352,1742,545,1770]]),
  ('sortie','parent','La sortie',"Rayé des Contrôles le 31 Juillet 1814 étant à l'hôp[ital] du 24 mars","Il est à l'hôpital quand l'Empereur abdique, le 6 avril 1814.",[[918,1620,1255,1672]])],
 ["{antoine|N° 16805. antoine jacques Vellein}, {parents|fils de Jacques et de Esprit Berbizot [?]}, né le 1 Juin 1780 à Orange, département du Vaucluse, {portrait|taille d'1 m 630, visage ovale, front étroit, yeux bruns, nez bien fait, bouche moy[enne], menton rond, cheveux noirs}.",
  "{arrivee|Arrivé au Corps le 25 avril 1813}, incorporé, venant du 52e Régt de Ligne où il était arrivé le dit jour. Son dernier domicile était à Orange, département du Vaucluse, {metier|profession de Tisserand}.",
  "1 B[ataillon] 2 C[ompagnie]. Fusilier. {sortie|Rayé des Contrôles le 31 Juillet 1814 étant à l'hôp. du 24 mars}."],
 MDH+"registre du 9e régiment d'infanterie de ligne, GR 21 YC 84, vue 203",IMG('90413/image/45722',202),3010/1306,mots=[['Fusilier',"Le simple soldat à pied."],['Rayé des contrôles',"Retiré des listes du régiment."]],apports=[['Lu',"Son portrait, son arrivée et sa sortie."]])

# ---------- Pages de registres (cadastre, recensements)
import pages

# ---------- Fabrication
# 4 nombres = rectangle ; 5 = bande penchée (x0,y0,x1,y1,demi-hauteur) ; 8 = quatre coins
coins=lambda q:[list(q[i:i+2]) for i in(0,2,4,6)] if len(q)==8 else [[q[0],q[1]-q[4]],[q[2],q[3]-q[4]],[q[2],q[3]+q[4]],[q[0],q[1]+q[4]]] if len(q)==5 else [[q[0],q[1]],[q[2],q[1]],[q[2],q[3]],[q[0],q[3]]]
CLES={'epoux':'La personne','parent':'Le moment fort','lieu':'Dates et lieux','temoin':'Le régiment, le contexte'}
ap=lambda o:re.sub(r' (?=[:;?!»])|(?<=«) ','\u00a0',o.replace("'",'’')) if isinstance(o,str) else [ap(x) for x in o] if isinstance(o,(list,tuple)) else {k:ap(v) for k,v in o.items()} if isinstance(o,dict) else o
def pieces(src,SL,refaire=False):
    os.makedirs(src+'documents',exist_ok=True);noms={};liste=[]
    for f in os.listdir(src+'documents'):
        if f.endswith('.json'):os.remove(src+'documents/'+f)
    for a in D:
        W,H=Image.open(a['fichier']).size;r=min(1,2200/W);w,h=round(W*r),round(H*r);k=a['k']*r
        n=noms.setdefault(a['fichier'],a['id']);img=f'documents/{n}.jpg'
        page_publiee=os.path.relpath(os.path.realpath(a['fichier']),os.path.realpath(src)).replace(os.sep,'/')
        if r==1 and page_publiee.startswith('images/feuilles/'):
            # La page est déjà sur le site : pas de seconde copie (poids, limite GitHub Pages de 1 Go)
            if os.path.exists(src+img):
                os.makedirs(src+'../originaux/documents-doublons',exist_ok=True);os.replace(src+img,src+f'../originaux/documents-doublons/{n}.jpg')
            img=page_publiee
        elif refaire or not os.path.exists(src+img):
            im=Image.open(a['fichier']).convert('RGB');(im if r==1 else im.resize((w,h),Image.LANCZOS)).save(src+img,quality=80,progressive=True)
        v=src+f"documents/{a['id']}-v.jpg"
        if refaire or not os.path.exists(v):
            c=[round(x*a['k']) for x in a['cadre']];im=Image.open(a['fichier']).convert('RGB').crop(c);im.thumbnail((1600,2400));im.save(v,quality=80,progressive=True)
        z=lambda b:[round(v*k) for v in b]
        ps=[dict(id=i,type=t,nom=ap(nm),lu=ap(lu),note=ap(no),zones=[{'p':coins(q)} for q in map(z,zs)]) for i,t,nm,lu,no,zs in a['passages']]
        ids={p['id'] for p in ps};vus=set();ln=[]
        for t in a['lignes']:
            m=[]
            for x in re.split(r'(\{[^}]*\})',ap(t).replace('~~Prisonnier~~','[Prisonnier, barré]')):
                if x.startswith('{'):i,s=x[1:-1].split('|',1);assert i in ids,(a['id'],i);vus.add(i);m.append(dict(p=i,t=s))
                elif x:m.append(x)
            ln.append(m)
        assert vus==ids,(a['id'],'jamais cités',ids-vus)
        o=dict(doc=1,id=a['id'],titre=ap(a['titre']),date=a['date'],lieu=ap(a['lieu']),image=img,largeur=w,hauteur=h,cadre=z(a['cadre']),resume=ap(a['resume']),passages=ps,lignes=ln,signatures=[],moderne=[],
          numeros=False,aide=ap(a['aide']),cles=CLES,mots=ap(a['mots']),apports=[dict(statut=s,texte=ap(t)) for s,t in a['apports']],source=ap(a['source']),lien=a['lien'],lignee=[],ligneeTitre='',ligneeFin='',personne=-1)
        json.dump(o,open(src+f"documents/{a['id']}.json",'w'),ensure_ascii=False,separators=(',',':'))
        c=o['cadre'];liste.append(dict(id=a['id'],t=o['titre'],d=a['date'],l=o['lieu'],r=o['resume'],p=[SL[q] for q in a['qui'].split() if q in SL],f=os.path.basename(a['fichier']),q=round((c[2]-c[0])/(c[3]-c[1]),3)))
    return liste
