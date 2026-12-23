"""Données des actes Volle. Même format que floquet.py ; V remet en pixels de l'image entière les zones lues sur une découpe de 1800 px de large."""
from floquet import MARIAGE,NAISS,DECES
from rapinat import V
VO=[]
BASE='/mnt/project-files/volle/lignee/'
def acte(**k): VO.append({'dossier':BASE,**k})
AR="https://archives.ardeche.fr/ark:/39673/"
BMS="Archives départementales de l’Ardèche, Mézilhac, baptêmes, mariages, sépultures, 1764-1779"
SANS="Image du dossier de famille, sans cote ni numéro de vue notés."

v=V(0,0,1770)
acte(id="volle-chabrial-1777",dossier="/mnt/project-files/site/outils/images-composees/",fichier="Mariage-Fils-Jacques-Volle-1777",personne=0,h=(34,10),cles=MARIAGE,nomEcrit="pere",marge=.45,
titre="Mariage du fils de Jacques Volle",date="21 octobre 1777",lieu="Mézilhac (Ardèche)",cadre=[0,60,1770,960],
resume="Le marié s’appelle Jacques, comme son père. C’est un frère de Pierre, l’ancêtre de Camille. L’acte montre où vivait la famille : le mas de Combechave, à Mézilhac.",
passages=[
("date","lieu","La date","l’an mil sept cens soixante et dix sept et le vingt uneme octobre","Le 21 octobre 1777.",v([250,108,1570,132])),
("jac","epoux","Le marié","jaques volle","Jacques Volle, le fils. Son nom est repris dans la marge.",v([950,235,1225,230],[45,115,185,110],[65,165,160,162])),
("pere","parent","Le père du marié","fils legitime de jacques","Jacques Volle, le plus ancien Volle connu de cette lignée. Le bord de la page est abîmé.",v([1250,248,1740,258])),
("mere","parent","La mère du marié","de suzanne chambonnet","Suzanne Chambonnet.",v([300,300,850,280])),
("mas","lieu","Où vit la famille","du mas de Combe Chave","Combechave, un mas de Mézilhac.",v([1010,290,1500,297])),
("anne","epoux","La mariée","anne chabrial","Anne Chabrial.",v([715,343,1090,337])),
("pma","parent","Les parents de la mariée","fille naturelle de feux charles et de suzanne serre","Charles Chabrial, déjà mort, et Suzanne Serre. « Naturelle » est ici à prendre avec prudence : le vicaire nomme bien le père et la mère.",v([1115,347,1610,357],[310,518,860,500])),
("mour","lieu","D’où vient la mariée","du lieu de mouras parroisse de marcols","Un lieu de Marcols, la paroisse voisine. « Mouras » est la lecture la plus probable.",v([870,502,1610,500])),
("faure","doute","Où elle habite","au mas [ou Faure ?]","Un mas de Mézilhac. Le nom n’est pas sûr.",v([775,555,1110,562])),
("tem","temoin","Les témoins","jean ville, claude chasson, gabriel volle, pierre ville","Quatre témoins. L’acte ne dit pas si Gabriel Volle est un parent. Seul Jean Ville sait signer.",v([890,792,1140,788],[1160,790,1470,792],[1490,792,1760,792],[310,875,600,875],[1130,930,1410,915])),
("vic","temoin","Le vicaire","Chanut vic.","Chanut, vicaire de Mézilhac.",v([1440,925,1760,925]))],
lignes=["{date|l’an mil sept cens soixante et dix sept et le vingt uneme octobre} apres","avoir publié a la messe du prône pendent trois dimanches consecutifs","les bans de mariage entre {jac|jaques volle} {pere|fils legitime de jacques}","et {mere|de suzanne chambonnet} [… ?] {mas|du mas de Combe Chave} paroisse","de mesillac d’une part, et {anne|anne chabrial} {pma|fille naturelle de feux}","{pma|charles et de suzanne serre} {mour|du lieu de mouras parroisse de marcols}","demeurant actuellement {faure|au mas [ou Faure ?]} susd. parroisse de mesillac d’autre","n’ayant apparu aucun empechement canonique ni civil. je soussigné","vicaire dud. mesillac les ay conjoints en marriage par parole de","present et ay célébré la messe en laquelle leur ay donné la benediction","nuptialle en presence de {tem|jean ville, claude chasson, gabriel volle,}","{tem|pierre ville}. led. jean ville signé avec nous les autres illiterés avec","les parties de ce duement interpellés"],
signatures="{tem|Ville} — {vic|Chanut vic.}",
moderne="{date|Le 21 octobre 1777}, après trois dimanches de bans, le vicaire de Mézilhac a marié {jac|Jacques Volle}, {pere|fils de Jacques} et {mere|de Suzanne Chambonnet}, {mas|du mas de Combechave}, et {anne|Anne Chabrial}, {pma|fille de feu Charles et de Suzanne Serre}, {mour|de Mouras, paroisse de Marcols}, qui habite {faure|un mas} de Mézilhac. Témoins : {tem|Jean Ville, Claude Chasson, Gabriel Volle et Pierre Ville}. {vic|Chanut, vicaire}.",
aide="L’acte commence en bas d’une page et finit en haut de la suivante. Les deux morceaux sont réunis ici en une seule image.",
mots=[["Illiterés","Qui ne savent pas écrire."],["Dud., susd., led.","Du dit, sus-dite, le dit."]],
apports=[["Prouvé","Jacques Volle et Suzanne Chambonnet ont un fils Jacques, marié en 1777."],["Prouvé","La famille vit au mas de Combechave."]],
source=BMS+", vues 228 et 229.",lien=AR+"dec1775fd17499ec7edff183b25fdd25/daogrp/0/228")

v=V(0,714,858)
acte(id="francoise-1778",fichier="Naissance-Fille-Francoise-Volle-1778",personne=0,h=(20,6),cles=NAISS,nomEcrit="pere",marge=.45,
titre="Baptême de Françoise Volle",date="9 mai 1778",lieu="Mézilhac (Ardèche)",cadre=[0,710,858,915],
resume="Françoise est la plus jeune enfant connue de Jacques Volle. Son frère Jean Pierre et sa sœur Jeanne sont parrain et marraine. Est-ce Pierre, l’ancêtre de Camille ? Rien ne le prouve.",
passages=[
("date","lieu","La date","L’an mille sept cents soixante dix huit et le neufvieme may","Le 9 mai 1778. L’enfant est née et baptisée ce jour-là.",v([220,95,1590,55])),
("fr","epoux","L’enfant","françoise volle","Françoise Volle.",v([445,145,820,135],[45,120,205,115],[50,165,150,162])),
("pere","parent","Le père","jacques","Jacques Volle, le même que dans l’acte de 1777.",v([1160,120,1330,112])),
("mere","parent","La mère","suzonne chambonnet","Suzanne Chambonnet, écrite « suzonne ».",v([1475,115,1700,108],[215,210,495,200])),
("mas","lieu","Où vit la famille","mas de Combechaue","Combechave, comme en 1777. Le prieur écrit u pour v.",v([720,200,1240,180])),
("jp","doute","Le parrain","jean pierre volle son frere","Jean Pierre, frère de l’enfant. Pour être parrain, il doit être déjà grand. Pierre, l’ancêtre de Camille, a environ 53 ans en 1831 : il serait trop jeune, sauf si son âge est faux. L’idée que ce soit le même homme reste donc fragile.",v([505,265,1090,245])),
("jea","temoin","La marraine","jeanne volle sa soeur","Jeanne Volle, sœur de l’enfant.",v([1390,240,1700,220],[200,330,390,320])),
("and","temoin","Un témoin","andré chassons","André Chasson, qui ne sait pas écrire.",v([580,325,925,310])),
("pri","temoin","Le prieur","Michel prieur","Michel, le curé de Mézilhac, qui porte ici le titre de prieur.",v([410,400,890,390]))],
lignes=["{date|L’an mille sept cents soixante dix huit et le neufvieme may} est née","et baptisée {fr|françoise volle} fille legitime de {pere|jacques} et de {mere|suzonne}","{mere|chambonnet} habitants au {mas|mas de Combechaue} parroisse de mesillac","son parrain {jp|jean pierre volle son frere} sa marraine {jea|jeanne volle}","{jea|sa soeur} present {and|andré chassons} illiteré avec le parrain et la marraine","enquis."],
signatures="{pri|Michel prieur}",
moderne="{date|Le 9 mai 1778} est née et a été baptisée {fr|Françoise Volle}, fille de {pere|Jacques} et de {mere|Suzanne Chambonnet}, qui habitent le {mas|mas de Combechave}, à Mézilhac. Parrain : {jp|Jean Pierre Volle, son frère}. Marraine : {jea|Jeanne Volle, sa sœur}. Présent : {and|André Chasson}. {pri|Michel, prieur}.",
mots=[["Prieur","Le titre du curé dans certaines paroisses liées à un prieuré."],["Enquis","À qui on a demandé (s’il savait signer)."]],
apports=[["Prouvé","Jacques et Suzanne ont aussi Françoise, Jeanne et un Jean Pierre."],["Manque","Le baptême de Pierre n’a pas été trouvé. Les registres de 1764 à 1792 ont été lus en grande partie, et il y manque des images."]],
source=BMS+", vue 236.",lien=AR+"dec1775fd17499ec7edff183b25fdd25/daogrp/0/236")

v=V(79,331,1104);w=V(79,907,1104)
acte(id="pierre-volle-1831",fichier="Deces-Pierre-Volle-1831",personne=1,h=(25,8),cles=DECES,nomEcrit="pierre",strip=2,marge=.45,numeros=False,
titre="Décès de Pierre Volle",date="24 mars 1831",lieu="Mézilhac (Ardèche)",cadre=[85,325,1183,1650],
resume="Cet acte relie deux siècles. Pierre meurt à La Feuille, et son fils André vient le déclarer. Le maire note ses parents : Jacques Volle et Suzanne Chambonnet. L’encre est très pâle.",
passages=[
("date","lieu","La date de l’acte","mil huit cent trente un, le vingt huit du mois de mars","Le 28 mars 1831, à onze heures du matin, quatre jours après la mort. Le « huit » se lit mal.",v([580,235,1370,215],[1510,205,1735,205],[735,285,865,280])),
("maire","temoin","Le maire","jacques aulagnier","Jacques Aulagnier, maire. Il signe seul.",v([850,345,1590,342])+w([835,1130,1510,1110])),
("mez","lieu","La commune","Mézilhac","Mézilhac, dans le canton d’Antraigues.",v([740,460,1000,452])),
("chab","temoin","Le premier déclarant","jean pierre chabrial","Jean Pierre Chabrial, 40 ans environ, tisserand et voisin.",v([545,583,1190,578])),
("and","parent","Le fils, second déclarant","André volle, vingt trois ans, tailleur d’habits, fils","André Volle, l’ancêtre de Camille. À 23 ans, il est déjà tailleur d’habits. Il serait donc né vers 1808.",v([505,770,930,760],[500,820,800,815],[1205,805,1590,800],[1110,875,1250,870])),
("feu","lieu","Où ils vivent","la feuille","La Feuille, un lieu de Mézilhac. Le père et le fils y habitent.",v([490,880,830,875])+w([1360,95,1420,95],[465,185,690,180])),
("pierre","epoux","Le défunt","pierre volle","Pierre Volle. La marge répète son nom.",v([40,145,220,138],[100,220,265,218])+w([420,60,830,55])),
("age","doute","Son âge","cinquante [trois ?]","Sans doute 53 ans, mais le dernier chiffre se lit mal. Il serait né vers 1778.",w([1280,40,1690,35])),
("voit","lieu","Son métier","voiturier","Voiturier : il transporte des marchandises avec une charrette ou des bêtes.",w([670,110,1040,105])),
("pere","parent","Son père","feu jacques volle","Jacques Volle, déjà mort : celui des actes de 1777 et 1778.",w([670,250,1260,240])),
("mere","parent","Sa mère","feue suzanne chambonnet","Suzanne Chambonnet, déjà morte.",w([545,390,1360,380])),
("mort","lieu","Le jour et l’heure","vingt quatre mars, huit heures du soir","Le 24 mars 1831 à huit heures du soir, dans sa maison.",w([775,495,1160,485],[1460,480,1640,475],[485,565,600,560],[925,550,1060,548]))],
lignes=["L’an {date|mil huit cent trente un}, le {date|vingt huit} du mois de {date|mars} à onze heure du matin","Par-devant nous {maire|jacques aulagnier}, Officier de l’état civil de la commune de {mez|mezilhac} canton d’antraigues, département de l’Ardèche, sont comparus :","1° {chab|jean pierre chabrial} âgé de quarante ans, profession de tisserant demeurant au mas [… ?] voisin","2° {and|andré volle} âgé de {and|vingt trois} ans, profession de {and|tailleur d’habits} demeurant à {feu|la feuille}, {and|fils} du défunt","Lesquels nous ont déclaré que {pierre|pierre volle} âgé de {age|cinquante [trois ?]} ans, profession de {voit|voiturier} demeurant à {feu|la feuille}","fils de {pere|feu jacques volle} et de {mere|feu suzanne chambonnet}","est décédé le {mort|vingt quatre} du mois de {mort|mars} à {mort|huit} heure du {mort|soir} dans sa maison située en la commune de mezilhac","Et ont, les d. declarants, ainsi que les témoins déclaré etre illiterés","l’acte ci-dessus, après qu’il leur en a été fait lecture. Nous maire avons signé"],
signatures="{maire|aulagnier}",
moderne="{date|Le 28 mars 1831}, devant {maire|Jacques Aulagnier}, maire de {mez|Mézilhac}, {chab|Jean Pierre Chabrial, tisserand}, et {and|André Volle, 23 ans, tailleur d’habits}, déclarent la mort de {pierre|Pierre Volle}, {voit|voiturier}, {age|53 ans environ}, qui vivait {feu|à La Feuille}. Il était le fils de {pere|feu Jacques Volle} et de {mere|feue Suzanne Chambonnet}. Il est mort {mort|le 24 mars à huit heures du soir}. Personne ne sait écrire, sauf le maire.",
mots=[["Voiturier","Celui qui transporte des marchandises."],["Feu, feue","Mort, morte."]],
apports=[["Prouvé","Pierre est le fils de Jacques Volle et de Suzanne Chambonnet."],["Prouvé","André, tailleur d’habits, est le fils de Pierre."],["Manque","Le baptême de Pierre et son mariage avec Jeanne Michel restent introuvables. Une demande est partie aux archives de l’Ardèche."]],
source="Archives départementales de l’Ardèche, Mézilhac, NC 16212, vue 4, acte n° 3.",lien=AR+"vta201c6bdda82dd0b4/daogrp/0/4")

v=V(0,347,1136);w=V(0,852,1183)
acte(id="jeanne-michel-1832",fichier="Deces-JeanneMarie-Michel-1832",personne=1,h=(26,8),cles=DECES,nomEcrit="jeanne",marge=.45,numeros=False,
titre="Décès de Jeanne Michel, veuve de Pierre Volle",date="15 décembre 1832",lieu="Mézilhac (Ardèche)",cadre=[0,340,1183,1520],
resume="Jeanne meurt moins de deux ans après Pierre, au même endroit. Sa mère s’appelle Jeanne Volle : deux familles qui se croisent sans doute depuis longtemps.",
passages=[
("date","lieu","La date de l’acte","mil huit cent trente deux, le seize du mois de decembre","Le 16 décembre 1832, à onze heures du matin.",v([520,80,1260,65],[1370,60,1520,55],[600,135,960,125])),
("maire","temoin","Le maire","jacque aulagnier","Jacques Aulagnier, qui avait déjà signé l’acte de Pierre.",v([770,197,1450,182])+w([830,970,1370,950])),
("mez","lieu","La commune","Mezilhac","Mézilhac.",v([740,303,1110,293])),
("dec","temoin","Les déclarants","jean antoine [chastagnier ?], louis vialle","Deux voisins de 38 ans, cultivateurs. Ils ne savent pas écrire.",v([490,420,1330,405],[490,610,860,602])),
("jeanne","epoux","La défunte","jeanne michel","Jeanne Michel. La marge ajoute son second prénom, Marie.",v([1060,750,1480,747],[55,120,330,115],[50,235,310,230],[70,305,340,303])),
("mari","parent","Son mari","femme de feu pierre volle","Pierre Volle, mort en mars 1831. Ces mots sont ajoutés devant la ligne.",v([310,835,990,808])),
("age","lieu","Son âge","soixante","Soixante ans. En 1809, un autre acte lui donne 40 ans : elle serait donc née entre 1769 et 1772.",v([1165,807,1510,797])),
("men","lieu","Son métier","ménagère","Ménagère. Le maire a barré un premier mot.",v([690,870,1040,860])),
("feu","lieu","Où elle vit","la feuille","La Feuille, comme Pierre.",v([1310,855,1685,850])),
("pere","parent","Son père","feu jacque michel","Jacques Michel, déjà mort.",w([640,190,1450,162])),
("mere","parent","Sa mère","feu jeanne volle","Jeanne Volle, déjà morte. Son lien avec la famille de Pierre n’est pas connu.",w([530,297,1290,280])),
("mort","lieu","Le jour et l’heure","quinze decembre, onze heures du soir","Le 15 décembre 1832, à onze heures du soir.",w([715,412,870,408],[1240,395,1530,380],[425,472,540,467],[845,460,970,457]))],
lignes=["L’an {date|mil huit cent trente deux}, le {date|seize} du mois de {date|decembre} à onze heure du matin","Par-devant nous {maire|jacque aulagnier}, Officier de l’état civil de la commune de {mez|Mezilhac} canton d’antraigues, département de l’Ardèche, sont comparus :","1° {dec|jean antoine [chastagnier ?]} âgé de trente huit ans, profession de cultivateur demeurant à mezilhac, voisin de la défunte","2° {dec|louis vialle} âgé de trente huit ans, profession de cultivateur demeurant à [Sagne ?], voisin de la défunte","Lesquels nous ont déclaré que {jeanne|jeanne michel} {mari|femme de feu pierre volle} âgé de {age|soixante} ans, profession de {men|ménagère} demeurant à {feu|la feuille}","fille de {pere|feu jacque michel} et de {mere|feu jeanne volle}","est décédé le {mort|quinze} du mois de {mort|decembre} à {mort|onze} heure du {mort|soir} dans maison située en la commune de mezilhac","Et ont, les declarans ont [dit] etre illiteré ainsi que les temoins et nous aulagnier maire avons signé","l’acte ci-dessus, après qu’il leur en a été fait lecture"],
signatures="{maire|aulagnier}",
moderne="{date|Le 16 décembre 1832}, devant {maire|Jacques Aulagnier}, maire de {mez|Mézilhac}, {dec|deux voisins} déclarent la mort de {jeanne|Jeanne Michel}, {men|ménagère}, {age|60 ans}, {mari|veuve de Pierre Volle}, qui vivait {feu|à La Feuille}. Elle était la fille de {pere|feu Jacques Michel} et de {mere|feue Jeanne Volle}. Elle est morte {mort|le 15 décembre à onze heures du soir}.",
mots=[["Ménagère","Femme qui tient la maison, souvent aussi la ferme."]],
apports=[["Prouvé","Jeanne Michel est la femme de Pierre Volle."],["Prouvé","Ses parents sont Jacques Michel et Jeanne Volle."],["Non prouvé","Un lien de parenté entre Jeanne Volle et la famille de Pierre."]],
source="Archives départementales de l’Ardèche, Mézilhac, NC 16391, vue 11, acte n° 18.",lien=AR+"vtad7be924203e3ad89/daogrp/0/11")

v=V(1410,301,1242);w=V(1599,1354,1166)
acte(id="volle-sanial-1836",fichier="Mariage-Volle-Sanial-1836",personne=2,h=(30,9),cles=MARIAGE,nomEcrit="and",marge=.45,numeros=False,
titre="Mariage d’André Volle et Victoire Sanial",date="30 janvier 1836",lieu="Mézilhac (Ardèche)",cadre=[1410,295,2821,1770],
resume="André, le tailleur d’habits, épouse Victoire, fille d’un maçon de Sardiges. Le maire se trompe sur un point : il écrit que les parents d’André sont présents, alors que tous deux sont morts.",
passages=[
("date","lieu","La date","mil huit cent trente six, le trente du mois de janvier","Le 30 janvier 1836, à trois heures du soir.",v([485,325,1170,320],[1255,320,1470,318],[600,387,960,372])),
("maire","temoin","Le maire","jacques aulagnier","Jacques Aulagnier.",v([665,443,1440,443])),
("mez","lieu","La commune","Mezilhac","Mézilhac.",v([780,555,1080,550])),
("and","epoux","Le marié","André volle","André Volle, le fils de Pierre.",v([505,665,980,660],[30,350,380,345])),
("age","lieu","Son âge et son métier","vingt sept ans, tailleur d’habits","27 ans, tailleur d’habits. Il serait né vers 1808, mais sa naissance n’est pas dans les registres de Mézilhac.",v([415,720,740,710],[1190,705,1680,692])),
("pere","parent","Le père du marié","feu pierre volle","Pierre Volle, mort en 1831.",v([860,830,1390,828])),
("mere","parent","La mère du marié","feue jeanne marie michel","Jeanne Marie Michel, morte en 1832.",v([510,945,1480,925])),
("err","doute","Une erreur du maire","ses parents presents et acceptants","Impossible : les deux parents d’André sont morts, et le maire l’a écrit quelques lignes plus haut.",v([1165,1045,1795,1030],[370,1090,660,1085])),
("vic","epoux","La mariée","victoire sanial","Victoire Sanial, 22 ans, ménagère, née à Mézilhac.",w([235,92,860,87],[155,147,460,137])+v([20,405,360,388],[35,460,290,450])),
("pma","parent","Le père de la mariée","jean sanial, maçon","Jean Sanial, maçon. Une ancienne lecture donnait « Ziaz Sonial » : c’est bien Jean Sanial.",w([575,267,1050,262],[405,322,630,317])),
("mma","parent","La mère de la mariée","rose armandon","Rose Armandon, ménagère.",w([245,387,880,392])),
("sar","lieu","Où vivent ses parents","au lieu de Sardiges","Sardiges, un lieu de Mézilhac.",w([980,312,1640,297],[980,427,1530,397])),
("pres","parent","L’accord des parents","son pere et de sa mere presents et acceptants","Eux sont bien là.",w([980,500,1700,470],[95,560,860,545]))],
lignes=["L’an {date|mil huit cent trente six} le {date|trente} du mois de {date|janvier} à trois heures du soir","par-devant nous {maire|jacques aulagnier} Officier de l’état civil de la commune de {mez|Mezilhac} canton d’antraigue département de l’Ardèche, sont comparus :","1° {and|André volle} âgé de {age|vingt sept} ans, profession de {age|tailleur d’habits} natif de Mezilhac domicilié à Mezilhac","fils legitime de {pere|feu pierre volle} et de {mere|feue jeanne marie michel}","ledit comparant ayant le consentement de {err|ses parents presents et acceptants}","2° {vic|victoire sanial} âgée de {vic|vingt deux} ans, profession de menagère native de Mezilhac domiciliée à Mezilhac","fille legitime de {pma|jean sanial} profession de {pma|maçon} domicilié {sar|au lieu de sardiges}","et de {mma|rose armandon} profession de menagère domiciliée {sar|au lieu de sardiges}","ladite comparante ayant le consentement de {pres|son pere et de sa mere presents et acceptants}"],
signatures="",
moderne="{date|Le 30 janvier 1836}, devant {maire|Jacques Aulagnier}, maire de {mez|Mézilhac}, se marient {and|André Volle}, {age|27 ans, tailleur d’habits}, fils de {pere|feu Pierre Volle} et de {mere|feue Jeanne Marie Michel}, et {vic|Victoire Sanial, 22 ans}, fille de {pma|Jean Sanial, maçon}, et de {mma|Rose Armandon}, {sar|qui vivent à Sardiges} et {pres|sont présents}. {err|L’acte dit aussi que les parents d’André sont présents, ce qui est impossible.}",
aide="La fin de l’acte, avec les témoins et les signatures, est sur la page suivante. Elle n’est pas dans le dossier de famille.",
mots=[["Natif","Né dans la commune."]],
apports=[["Prouvé","André est le fils de Pierre Volle et de Jeanne Marie Michel."],["Prouvé","Victoire est la fille de Jean Sanial et de Rose Armandon."],["Manque","L’acte de naissance d’André, vers 1808."]],
source="Mézilhac (Ardèche), mariages de 1836, acte n° 2. "+SANS)

v=V(1478,335,1281);w=V(1478,1025,1281)
acte(id="andre-volle-1848",fichier="Naissance-Andre-Volle-1848",personne=3,h=(29,9),cles=NAISS,nomEcrit="enf",strip=2,marge=.45,numeros=False,
titre="Naissance d’André Volle",date="16 août 1848",lieu="Mézilhac (Ardèche)",cadre=[1478,335,2790,2040],
resume="Un fils qui porte le prénom de son père. André père a 41 ans, et le maire le dit maintenant cultivateur. Il ne sait pas signer.",
passages=[
("date","lieu","La date de l’acte","quarante huit, le dix sept du mois d’août","Le 17 août 1848, à huit heures du matin.",v([1000,300,1130,285],[1385,300,1680,283],[535,360,680,355])),
("maire","temoin","Le maire","jean pierre beydon maire","Jean Pierre Beydon, maire, avec une très grande signature. En 1873, l’enfant épousera la fille d’un Jean Pierre Beydon. Rien ne prouve que ce soit le même homme.",v([705,420,1300,410],[395,475,570,470])+[[[1976,1745],[2368,1745],[2368,1915],[1976,1915]]]),
("pere","parent","Le père","André volle, quarante un ans, cultivateur","André Volle. L’acte lui donne 41 ans ; d’après son mariage, il en aurait environ 40.",v([350,650,760,635],[455,712,780,702],[1245,695,1640,675])),
("chef","lieu","Où ils vivent","au chef lieu de Mezilhac","Au chef-lieu, c’est-à-dire au village même.",v([555,770,1250,752])),
("naiss","lieu","Le jour de naissance","le jour precedent à trois heure du matin","Le 16 août 1848, à trois heures du matin. En 1873, l’acte de mariage dira le 17 par erreur.",v([555,880,970,865],[1155,877,1255,874],[1570,877,1800,872],[365,950,640,942])),
("mere","parent","La mère","victoire sagnial","Victoire Sanial, 36 ans, ménagère. Son nom est écrit « Sagnial ».",w([495,147,1050,137],[345,200,1080,192])),
("enf","epoux","L’enfant","André","André Volle, l’ancêtre de Camille.",v([25,372,215,367],[20,470,235,462])+w([545,330,785,317])),
("tem","temoin","Les témoins","jean pierre delubac, jacques souche","Deux voisins : Jean Pierre Delubac, 39 ans, cultivateur, et Jacques Souche, 35 ans, voiturier. Ils ne savent pas signer.",w([360,440,910,427],[470,607,940,597]))],
lignes=["L’an mil huit cent quarante-{date|huit}, le {date|dix sept} du mois d’{date|août}, à huit heure du matin","Par-devant nous {maire|jean pierre beydon maire} Officier de l’état civil de la commune de Mezilhac canton d’antraigues département de l’Ardèche, est comparu :","{pere|André volle} âgé de {pere|quarante un} ans, profession de {pere|cultivateur} demeurant {chef|au chef lieu de Mezilhac}","lequel nous a présenté un enfant du sexe masculin né le {naiss|jour precedent} à {naiss|trois} heure du {naiss|matin} à {naiss|Mezilhac} commune dud. Mezilhac","enfant legitime de lui déclarant et de {mere|victoire sagnial} son épouse {mere|menagère agée de trente six ans} domiciliée avec son mari","auquel enfant le dit comparant a déclaré donner les prénoms de {enf|André}","Lesdites déclaration et présentation faites en présence de {tem|jean pierre delubac} âgé de trente neuf ans, profession de cultivateur demeurant à Mezilhac voisin","et de {tem|jacques souche} âgé de trente cinq ans, profession de voiturier demeurant à Mezilhac voisin","Et ont, les dit declarant et temoins déclaré ne savoir signer l’acte ci-dessus, après qu’il leur en a été fait lecture"],
signatures="{maire|Beydon}",
moderne="{date|Le 17 août 1848}, devant {maire|Jean Pierre Beydon, maire}, {pere|André Volle, 41 ans, cultivateur}, {chef|qui vit au village de Mézilhac}, présente un garçon {naiss|né la veille à trois heures du matin}, son fils et celui de {mere|Victoire Sanial, 36 ans}. Il l’appelle {enf|André}. Témoins : {tem|Jean Pierre Delubac et Jacques Souche}. Aucun d’eux ne sait signer.",
mots=[["Chef-lieu","Le village principal de la commune, par opposition aux mas et hameaux."]],
apports=[["Prouvé","André, né en 1848, est le fils d’André Volle et de Victoire Sanial."]],
source="Mézilhac (Ardèche), naissances de 1848, acte n° 30. "+SANS)

v=V(1500,120,1300);w=V(1500,1060,1400)
acte(id="volle-beydon-1873",fichier="Mariage-Volle-Beydon-1873",personne=3,h=(33,10),cles=MARIAGE,nomEcrit="and",marge=.45,numeros=False,
titre="Mariage d’André Volle et Élisa Beydon",date="10 février 1873",lieu="Mézilhac (Ardèche)",cadre=[1500,110,2920,1860],
resume="Les parents d’André sont là, et son père est de nouveau « tailleur d’habits ». Élisa vient aussi de Mézilhac. Sa mère est morte.",
passages=[
("date","lieu","La date","treize, le dix du mois de fevrier","Le 10 février 1873, à quatre heures du soir.",v([830,212,990,208],[1165,208,1245,205],[525,280,730,272])),
("maire","temoin","Le maire","jean pierre mathon maire","Jean Pierre Mathon, maire.",v([775,335,1555,322])),
("and","epoux","Le marié","André volle","André Volle, cultivateur.",v([360,640,700,632],[355,697,640,690])+w([20,165,185,160],[20,245,180,240])),
("naiss","doute","Sa date de naissance","dix sept août 1848","C’est la date où sa naissance a été déclarée. Il est né la veille, le 16.",v([1290,680,1755,665])),
("pere","parent","Le père du marié","André volle, tailleur d’habits","André Volle, le tailleur.",v([890,805,1240,795],[585,870,975,862])),
("mere","parent","La mère du marié","victoire sanial","Victoire Sanial, ménagère.",v([415,940,870,932])),
("cons","parent","Leur accord","ses père et mère ici presents","Ils sont tous les deux présents.",v([1085,1037,1690,1022],[300,1110,960,1098])),
("eli","epoux","La mariée","marie henriette eliza beydon","Marie Henriette Élisa Beydon, ménagère. Les actes suivants l’appellent Élisa.",w([430,95,1280,80],[20,350,250,335],[10,415,300,410],[25,485,165,480])),
("neli","lieu","Sa naissance","dix mars 1847, à mezilhac","Née le 10 mars 1847 à Mézilhac.",w([1235,133,1630,122],[330,210,600,205])),
("pma","parent","Le père de la mariée","jean pierre beydon, cultivateur","Jean Pierre Beydon, cultivateur. Il est présent.",w([945,252,1490,238],[545,320,830,312])),
("mma","parent","La mère de la mariée","defunte hortense vallete","Hortense Vallette, déjà morte.",w([410,372,1090,355]))],
lignes=["L’an mil huit cent soixante-{date|treize}, le {date|dix} du mois de {date|fevrier} à quatre heures du soir","par-devant nous soussigné {maire|jean pierre mathon maire} Officier de l’état civil de la commune de Mezilhac canton d’antraigues département de l’Ardèche, sont comparus publiquement et dans la maison commune :","1° {and|André volle} profession de {and|cultivateur} né le {naiss|dix sept août 1848} à Mezilhac domicilié à Mezilhac","fils legitime et majeur de {pere|André volle} profession de {pere|tailleur d’abits} domicilié à Mezilhac","et de {mere|victoire sanial} profession de menagère domiciliée à Mezilhac","ledit comparant ayant le consentement de {cons|ses père et mère ici presents et acceptents}","2° {eli|marie henriette eliza beydon} profession de menagère née le {neli|dix mars 1847} à {neli|Mezilhac} domiciliée à Mezilhac","fille legitime et majeure de {pma|jean pierre beydon} profession de {pma|cultivateur} domicilié à Mezilhac","et de {mma|defunte hortense vallete} profession de menagère domiciliée à Mezilhac de son vivant","ladite comparante ayant le consentement de son père ici present et acceptent","Lesquels nous ont requis de procéder à la célébration du mariage projeté entr’eux et dont les publications ont été faites devant la principale porte de notre Maison-commune, savoir : la première, le vingt six quatrième dimenche du mois de janvier à onze heures du matin"],
signatures="",
moderne="{date|Le 10 février 1873}, devant {maire|Jean Pierre Mathon, maire}, se marient {and|André Volle, cultivateur}, {naiss|né en août 1848}, fils d’{pere|André Volle, tailleur d’habits}, et de {mere|Victoire Sanial}, {cons|tous deux présents}, et {eli|Marie Henriette Élisa Beydon}, {neli|née le 10 mars 1847 à Mézilhac}, fille de {pma|Jean Pierre Beydon, cultivateur}, et de {mma|feue Hortense Vallette}.",
aide="La fin de l’acte, avec les témoins et les signatures, est sur la page suivante. Elle n’est pas dans le dossier de famille.",
mots=[["Maison commune","La mairie."],["Publications","L’annonce du mariage, affichée deux dimanches de suite."]],
apports=[["Prouvé","André est le fils d’André Volle et de Victoire Sanial."],["Prouvé","Élisa est la fille de Jean Pierre Beydon et d’Hortense Vallette."]],
source="Mézilhac (Ardèche), mariages de 1873, acte n° 3. "+SANS)

v=V(1600,320,1340);w=V(1590,960,1350)
acte(id="marius-volle-1875",fichier="Naissance-Marius-Volle-1875",personne=4,h=(31,10),cles=NAISS,nomEcrit="enf",strip=1,marge=.45,numeros=False,
titre="Naissance de Marius Ernest Volle",date="26 août 1875",lieu="Mézilhac (Ardèche)",cadre=[1590,310,2960,1950],
resume="Ici le maire écrit « Ernest Marius ». Les actes suivants diront Marius Ernest. Son père signe : c’est la première signature d’un Volle de la lignée.",
passages=[
("date","lieu","La date","quinze, le vingt six du mois d’août","Le 26 août 1875. L’acte est écrit le jour même, à quatre heures du soir.",v([840,275,1070,268],[1240,285,1490,275],[525,332,700,322])),
("maire","temoin","Le maire","jean pierre mathon maire","Jean Pierre Mathon, le maire du mariage de 1873.",v([840,395,1610,388])+w([840,1180,1460,1150])),
("pere","parent","Le père","André volle, vingt sept ans, cultivateur","André Volle, 27 ans, cultivateur. Il signe en bas à gauche.",v([1070,610,1470,600],[415,725,720,718],[1125,722,1440,715])+w([310,1105,475,1085])),
("chef","lieu","Où ils vivent","au chef lieu de la commune de Mezilhac","Au village de Mézilhac.",v([520,782,1670,775])),
("naiss","lieu","L’heure de naissance","le même jour à un heure du matin","Le jour même, à une heure du matin.",v([530,900,950,897],[1155,905,1260,905],[1500,912,1710,915])),
("mere","parent","La mère","eliza beydon, vingt huit ans","Élisa Beydon, 28 ans, ménagère.",w([480,252,910,245],[335,308,870,300])),
("enf","epoux","L’enfant","Erneste marius","Ernest Marius. Son acte de mariage dira « Marius Ernest ».",w([20,145,270,135],[425,432,895,428],[35,210,235,202],[45,272,270,262])),
("tem","temoin","Les témoins","louis mathon, jean vernet","Louis Mathon, 38 ans, qui habite Laviolle, et Jean Vernet, 37 ans. Ils sont cultivateurs et ils signent.",w([310,540,765,530],[435,722,880,710],[515,1112,980,1095],[940,1065,1160,1040])),
("marge","doute","La mention dans la marge","10 août 1898 […] a contracté mariage avec Aimé Julie Mélanie Victoire","Le greffier a noté le mariage à côté de la naissance. Il écrit « 10 août 1898 » ; l’acte de mariage, lui, est du 10 septembre.",[[[1597,1215],[1728,1215],[1728,1935],[1597,1935]]])],
lignes=["L’an mil huit cent soixante-{date|quinze}, le {date|vingt six} du mois d’{date|août}, à quatre heures du soir","Par devant nous soussigné {maire|jean pierre mathon maire} Officier de l’état civil de la commune de Mezilhac canton d’antraigues département de l’Ardèche, est comparu :","{pere|André volle} âgé de {pere|vingt sept} ans, profession de {pere|cultivateur} demeurant {chef|au chef lieu de la commune de Mezilhac}","lequel nous a présenté un enfant du sexe masculin né le {naiss|même jour} à {naiss|un} heure du {naiss|matin} au chef lieu de la commune de Mezilhac","enfant legitime de lui déclarant et de {mere|eliza beydon} son épouse {mere|agée de vingt huit ans} menagère domiciliée avec son mari","auquel enfant le dit comparant a déclaré donner les prénoms de {enf|Erneste marius}","Lesdites déclaration et présentation faites en présence de {tem|louis mathon} âgé de trente huit ans, profession de cultivateur demeurant au mas du [Beynet ?] commune de la violle","et de {tem|jean vernet} âgé de trente sept ans, profession de cultivateur demeurant au mas de la pradale commune de Mezilhac","Après lecture du présent acte, le comparant et les temoins ont signé avec nous maire","Dans la marge : {marge|Par acte en date du 10 août 1898 inscrit à la mairie de St Genest Lachamp, Volle Marius Ernest dont la naissance est constatée dans l’acte ci-contre a contracté mariage avec Aimé Julie Mélanie Victoire. Pour mention, le greffier}"],
signatures="{pere|volle} — {tem|Mathon} — {tem|Vernet} — {maire|Mathon mre}",
moderne="{date|Le 26 août 1875}, devant {maire|Jean Pierre Mathon, maire}, {pere|André Volle, 27 ans, cultivateur}, {chef|qui vit au village de Mézilhac}, présente un garçon {naiss|né le jour même à une heure du matin}, son fils et celui de {mere|Élisa Beydon, 28 ans}. Il l’appelle {enf|Ernest Marius}. Témoins : {tem|Louis Mathon et Jean Vernet}. {marge|Dans la marge : son mariage de 1898 avec Julie Mélanie Victoire Aimé.}",
mots=[["Mention marginale","Une note ajoutée plus tard à côté de l’acte, ici pour le mariage."],["Mas","Une ferme, avec ses terres."]],
apports=[["Prouvé","Marius est le fils d’André Volle et d’Élisa Beydon."],["Prouvé","C’est bien lui qui épouse Julie Aimé : la mention dans la marge le dit."]],
source="Mézilhac (Ardèche), naissances de 1875, acte n° 28. "+SANS)

v=V(240,240,1340);w=V(240,940,1340)
acte(id="andre-volle-1893",fichier="Deces-Andre-Volle-1893",personne=2,h=(35,10),cles=DECES,nomEcrit="and",marge=.45,numeros=False,
titre="Décès d’André Volle, le tailleur",date="10 juin 1893",lieu="Mézilhac (Ardèche)",cadre=[235,240,1590,1950],
resume="Un acte à lire avec méfiance. Les parents d’André y sont faux : le maire écrit André Volle et Suzette Vialle, alors que son mariage de 1836 nomme Pierre Volle et Jeanne Marie Michel.",
passages=[
("date","lieu","La date de l’acte","treize, le dix du mois de juin","Le 10 juin 1893, à midi.",v([965,357,1125,352],[1255,350,1390,342],[580,430,750,420])),
("maire","temoin","Le maire","jean jacques chasson maire","Jean Jacques Chasson, maire.",v([865,472,1625,450],[825,550,1040,545])+w([900,1200,1420,1175])),
("mez","lieu","La commune","Mezilhac","Mézilhac.",v([645,620,1035,612])),
("fils","parent","Le fils, premier déclarant","volle André fils, cinquante ans","André, né en 1848. L’acte lui donne « cinquante » ans : il en a 44. Il signe.",v([440,735,1020,715],[395,782,625,778])+w([475,1070,760,1060])),
("chi","temoin","Le second déclarant","chirossel regis","Régis Chirossel, 60 ans, cultivateur et voisin.",v([475,892,1025,875])+w([985,1050,1470,1035])),
("and","epoux","Le défunt","volle André","André Volle.",w([935,95,1480,82],[30,378,295,375],[35,458,300,445])),
("age","doute","Son âge","quatre-vingt-sept ans","D’après son mariage et le décès de son père, il serait né vers 1808 : il aurait environ 85 ans.",w([1215,135,1640,125])),
("tail","lieu","Son métier","tailleur d’habits","Toujours tailleur d’habits, comme à 23 ans.",w([620,195,1020,188])),
("femme","parent","Sa femme","veuf de defunte sanial victoire","Victoire Sanial, déjà morte. C’est elle qui prouve qu’il s’agit du bon André.",w([415,310,905,298],[990,310,1535,300])),
("fauxp","doute","Le nom de son père","feu volle André","Faux. Son père est Pierre Volle : le mariage de 1836 le dit, et André a lui-même déclaré le décès de Pierre, son père, en 1831.",w([610,360,1250,350])),
("fauxm","doute","Le nom de sa mère","defunte suzette vialle","Faux aussi. Sa mère est Jeanne Marie Michel.",w([485,465,1310,450])),
("mort","lieu","Le jour et l’heure","le dix juin, à cinq heures du matin, au chef lieu","Le 10 juin 1893 à cinq heures du matin, chez lui, au village.",w([690,572,860,562],[1310,555,1530,545],[390,630,520,620],[810,612,1000,605],[1110,660,1755,642]))],
lignes=["L’an mil huit cent quatre-vingt {date|treize}, le {date|dix} du mois de {date|juin}, à [l’]heure du midi","Par-devant nous soussigné {maire|jean jacques chasson maire} et Officier de l’état civil de la commune de {mez|Mezilhac} canton d’antraigues département de l’Ardèche, sont comparus :","1° {fils|volle André fils} âgé de {fils|cinquante} ans, profession de cultivateur demeurant à Mezilhac fils du défunt,","2° {chi|chirossel regis} âgé de soixante ans, profession de cultivateur demeurant à Mezilhac voisin du défunt,","lesquels nous ont déclaré que {and|volle André} âgé de {age|quatre-vingt-sept} ans, profession de {tail|tailleur d’habits} demeurant à Mezilhac né à Mezilhac","{femme|veuf de defunte sanial victoire}","fils de {fauxp|feu volle André} profession de cultivateur demeurant à Mezilhac de son vivant","et de {fauxm|defunte suzette vialle} profession de menagère demeurant à Mezilhac de son vivant","est décédé le {mort|dix} du mois de {mort|juin} à {mort|cinq} heures du {mort|matin} dans sa maison d’habitation située {mort|au chef-lieu de la} commune de Mezilhac","duquel décès nous nous sommes assuré.","Après lecture du présent acte, les témoins ont signé avec nous maire"],
signatures="{fils|volle} — {chi|chirossel} — {maire|Chasson}",
moderne="{date|Le 10 juin 1893 à midi}, devant {maire|Jean Jacques Chasson}, maire de {mez|Mézilhac}, {fils|André Volle, le fils}, et {chi|Régis Chirossel, un voisin}, déclarent la mort d’{and|André Volle}, {tail|tailleur d’habits}, {age|87 ans}, {femme|veuf de Victoire Sanial}. Il est mort {mort|le matin même à cinq heures, au village}. L’acte le dit fils de {fauxp|feu André Volle} et de {fauxm|feue Suzette Vialle}, ce qui est faux.",
mots=[["De son vivant","Quand il ou elle vivait encore."]],
apports=[["Prouvé","C’est bien l’André du mariage de 1836 : même femme, même métier."],["Écart","Les parents écrits ici sont faux. Les actes de 1831 et de 1836 sont plus proches des faits et disent la même chose."]],
source="Mézilhac (Ardèche), décès de 1893, acte n° 15. "+SANS)

v=V(40,79,1070);w=V(40,682,1070);x=V(1522,79,832);y=V(1316,698,1038)
acte(id="volle-aime-1898",fichier="Mariage-Marius-Volle",personne=4,h=(21,7),cles=MARIAGE,nomEcrit="mar",marge=.45,numeros=False,
titre="Mariage de Marius Volle et Julie Aimé",date="10 septembre 1898",lieu="Saint-Genest-Lachamp (Ardèche)",cadre=[40,79,2378,1480],
resume="Julie a vingt ans et travaille la soie, comme beaucoup de jeunes filles de la région. Son grand-père est témoin. Marius signe en grand, et ses parents signent aussi.",
passages=[
("date","lieu","La date","dix huit, le dix du mois de septembre","Le 10 septembre 1898, à cinq heures du soir.",v([965,232,1115,228],[1205,232,1280,230],[605,285,835,280])),
("lieu","lieu","La commune","St Genest Lachamp","Saint-Genest-Lachamp, la commune de la mariée.",v([785,80,1310,72],[1165,447,1680,440])),
("maire","temoin","Le maire","ambert henri maire","Henri Ambert, maire.",v([880,342,1465,338])+y([1325,1225,1700,1220])),
("mar","epoux","Le marié","volle marius ernest","Marius Ernest Volle, 23 ans, cultivateur. Il habite Gluiras.",v([520,605,1160,605],[430,652,680,650],[1280,715,1500,712])+w([45,247,480,240])+y([1015,895,1560,860])+x([1200,1040,1725,1032])),
("nmar","lieu","Sa naissance","vingt six août mil huit cent soixante quinze, à mezilhac","La date est exacte : elle est la même que dans son acte de naissance.",v([830,658,1770,668],[425,707,685,703])),
("pere","parent","Le père du marié","volle andré, aubergiste","André Volle. À 50 ans, l’ancien cultivateur tient une auberge à Mézilhac.",v([990,765,1310,760],[600,812,865,808])+y([1190,1165,1445,1145])),
("mere","parent","La mère du marié","beydon elisa","Élisa Beydon. Elle signe « Beydon ».",v([505,870,860,865])+y([530,1165,890,1155])),
("jul","epoux","La mariée","aimé julie melanie victoire","Julie Mélanie Victoire Aimé, ouvrière en soie.",w([500,293,1275,292],[395,332,695,330],[20,335,345,325],[75,395,215,388])+y([1060,955,1420,940])+x([195,1095,1000,1090])),
("njul","lieu","Sa naissance","onze mai mil huit cent soixante dix huit, à St Genest Lachamp","Le 11 mai 1878. À 20 ans, elle est mineure : la majorité est à 21 ans.",w([880,332,1785,337],[430,390,920,385])),
("pma","parent","Le père de la mariée","aimé henri","Henri Aimé, cultivateur à Saint-Genest-Lachamp.",w([1045,447,1395,442])),
("mma","parent","La mère de la mariée","monteil julie victoire melanie","Julie Victoire Mélanie Monteil. Elle ne sait pas signer : une note dans la marge le dit.",w([510,540,1355,537])),
("not","lieu","Le contrat","Me Delarbre achille, notaire à gluiras, vingt sept août","Un contrat de mariage signé deux semaines plus tôt chez le notaire de Gluiras.",x([1080,785,1560,778],[130,842,330,838],[790,835,1290,822])),
("tem","temoin","Les témoins","michel eugène, monteil emile, avenas louis henri","Eugène Michel, 54 ans, aubergiste à Gluiras, est l’oncle de Marius. Émile Monteil, 40 ans, est l’oncle de Julie. Louis Henri Avenas, 30 ans, est garde champêtre.",y([480,75,885,72],[495,232,880,228],[495,393,1045,390],[690,180,1180,175],[770,340,1285,337])),
("gp","parent","Le grand-père de la mariée","monteil jacques, grand père de la future","Jacques Monteil, 69 ans, cultivateur à Marcols. Il ne sait pas signer.",y([545,557,970,555],[775,672,1420,667]))],
lignes=["L’an mil huit cent quatre-vingt {date|dix huit}, le {date|dix} du mois de {date|septembre} à cinq heures du soir","par-devant nous soussigné {maire|ambert henri maire} Officier de l’état civil de la commune de {lieu|St Genest Lachamp} canton du cheylard département de l’Ardèche, sont comparus publiquement et dans la maison commune :","1° {mar|volle marius ernest} profession de {mar|cultivateur} né le {nmar|vingt six août mil huit cent soixante quinze} à {nmar|mezilhac} domicilié à {mar|gluiras}","fils légitime de {pere|volle andré} profession d’{pere|aubergiste} domicilié à mezilhac et de {mere|beydon elisa} profession de ménagère domiciliée à mezilhac","ledit comparant ayant le consentement de ses père et mère ici présents","2° {jul|aimé julie melanie victoire} profession d’{jul|ouvrière en soie} née le {njul|onze mai mil huit cent soixante dix huit} à {njul|St Genest Lachamp} domiciliée à St Genest Lachamp","fille légitime et mineure de {pma|aimé henri} profession de cultivateur domicilié à St Genest Lachamp et de {mma|monteil julie victoire melanie} profession de ménagère domiciliée à St Genest Lachamp","ladite comparante ayant le consentement de ses père et mère ici présents","publications : la première, le vingt huit du mois d’août dernier à onze heures du matin et la seconde, le quatre du mois de septembre, et pareilles publications faites à mezilhac et à gluiras","leur contrat a été reçu par {not|Me Delarbre achille} notaire à {not|gluiras}, le {not|vingt sept août} mil huit cent quatre vingt dix huit","nous avons déclaré au nom de la loi, que lesdits {mar|volle marius ernest} et {jul|aimé julie melanie victoire} étaient unis en mariage.","en présence de {tem|michel eugène} âgé de cinquante quatre ans, profession d’aubergiste domicilié à gluiras {tem|oncle du futur}","de {tem|monteil emile} âgé de quarante ans, profession de cultivateur domicilié à marcols {tem|oncle de la future}","de {tem|avenas louis henri} âgé de trente ans, profession de garde champêtre domicilié à St Genest Lachamp non parent des futurs","et de {gp|monteil jacques} âgé de soixante neuf ans, profession de cultivateur domicilié à marcols {gp|grand père de la future}","Après lecture du présent acte, les parties et les témoins ont signé avec nous. sauf monteil jacques grand père de la future qui a dit ne savoir signer (1)","(1) ainsi que monteil julie victoire melanie mère de la future. renvoi approuvé"],
signatures="Michel — {mar|Volle Marius} — {jul|Julie Aimé} — Monteil — Avenas — {mere|Beydon} — {pere|volle} — Aimé — {maire|Ambert maire}",
moderne="{date|Le 10 septembre 1898}, {maire|Henri Ambert}, maire de {lieu|Saint-Genest-Lachamp}, marie {mar|Marius Ernest Volle, cultivateur à Gluiras}, {nmar|né le 26 août 1875 à Mézilhac}, fils d’{pere|André Volle, aubergiste}, et d’{mere|Élisa Beydon}, et {jul|Julie Mélanie Victoire Aimé, ouvrière en soie}, {njul|née le 11 mai 1878}, fille d’{pma|Henri Aimé} et de {mma|Julie Victoire Mélanie Monteil}. Le {not|contrat} a été signé à Gluiras. Témoins : {tem|Eugène Michel, Émile Monteil, Louis Henri Avenas}, et {gp|Jacques Monteil, grand-père de Julie}.",
aide="L’acte commence à gauche et finit à droite. Les phrases imprimées qui se répètent d’un acte à l’autre sont abrégées dans le texte.",
mots=[["Ouvrière en soie","Elle travaille sans doute dans une des fabriques où l’on préparait le fil de soie, nombreuses en Ardèche."],["Futur, future","Le marié et la mariée."],["Renvoi","Une note ajoutée dans la marge, qui complète le texte."]],
apports=[["Prouvé","Marius est le fils d’André Volle et d’Élisa Beydon."],["Prouvé","On connaît trois générations du côté de Julie, jusqu’à Jacques Monteil, né vers 1829."]],
source="Archives départementales de l’Ardèche, Saint-Genest-Lachamp, NC 17204, vues 3 et 4, acte n° 2.",lien=AR+"vta7a9344f11a26782a/daogrp/0/3")

v=V(20,20,901)
acte(id="elise-volle-1904",fichier="Naissance-Elise-Volle-1904",personne=5,h=(20,7),cles=NAISS,nomEcrit="enf",marge=.3,
titre="Naissance d’Élise Volle",date="22 octobre 1904",lieu="Dunières (Haute-Loire)",cadre=[20,20,930,650],
resume="La famille a quitté l’Ardèche. Marius est devenu cantonnier, et il vit au lieu de la Gare, à Dunières. Élise y naît un matin d’octobre.",
passages=[
("date","lieu","La date de l’acte","vingt-trois du mois d’octobre","Le 23 octobre 1904, à deux heures du soir.",v([1160,193,1695,197])),
("maire","temoin","Le maire","Lemoyne de Vernon Joseph, maire","Joseph Lemoyne de Vernon, maire de Dunières.",v([1225,262,1780,262])),
("dun","lieu","La commune","Dunières","Dunières, en Haute-Loire, à une quarantaine de kilomètres au nord de Saint-Genest-Lachamp.",v([1285,332,1450,332])),
("pere","parent","Le père","Marius Ernest Volle, vingt-neuf ans, cantonnier","Marius Volle, 29 ans. Il est cantonnier : il entretient la route ou la voie ferrée. L’acte ne dit pas laquelle.",v([1370,397,1735,403],[700,460,1220,462],[950,1205,1090,1200])),
("gare","lieu","Où ils vivent","au lieu de la Gare","Près de la gare.",v([1690,467,1740,467],[565,525,840,527])),
("naiss","lieu","Le jour de naissance","vingt-deux octobre, à neuf heures du matin","Élise est née la veille, le 22 octobre 1904.",v([685,593,1035,597],[1500,600,1780,605],[565,660,700,662])),
("mere","parent","La mère","Julie Mélanie Victoire Aimé, vingt-six ans","Julie Aimé, 26 ans.",v([1480,672,1755,672],[560,735,865,732],[1240,733,1450,738])),
("enf","epoux","L’enfant","Elise Henria Julie","Élise Henria Julie Volle. « Henria » est écrit avec un H très orné.",v([45,410,430,410],[1525,805,1790,808],[55,337,220,335])),
("tem","temoin","Les témoins","François Fayolle, Pierre Marie Largeron","François Fayolle, 35 ans, charron, et Pierre Marie Largeron, 31 ans, scieur. Tous signent.",v([1565,865,1690,865],[530,938,675,938],[1340,935,1720,940],[1105,1205,1295,1195],[1340,1215,1580,1220]))],
lignes=["L’an mil neuf cent quatre, et le {date|vingt-trois du mois d’octobre}, à","deux heures du soir, par devant nous {maire|Lemoyne de Vernon Joseph, maire},","officier de l’état civil de la commune de {dun|Dunières}, arrondissement","d’Yssingeaux (Haute-Loire), a comparu {pere|Marius Ernest Volle},","âgé de {pere|vingt-neuf ans, cantonnier}, domicilié en cette commune {gare|au}","{gare|lieu de la Gare}, lequel nous a présenté un enfant du sexe féminin,","né le {naiss|vingt-deux octobre} mil neuf cent quatre, {naiss|à neuf heures du}","{naiss|matin}, dans son domicile de lui déclarant et de {mere|Julie Mélanie}","{mere|Victoire Aimé}, son épouse, âgée de {mere|vingt-six ans}, ménagère, domiciliée","au même lieu, auquel enfant on a donné les prénoms de {enf|Elise Henria Julie}.","Les dites déclaration et présentations faites en présence de {tem|François}","{tem|Fayolle}, âgé de trente cinq ans, charron, et de {tem|Pierre Marie Largeron}, âgé","de trente un ans, scieur, tous deux domiciliés en cette commune, lesquels,","ainsi que le déclarant, après lecture faite, ont signé avec nous."],
signatures="{pere|Volle} — {tem|Fayolle} — {tem|Largeron}",
moderne="{date|Le 23 octobre 1904}, devant {maire|Joseph Lemoyne de Vernon}, maire de {dun|Dunières}, {pere|Marius Ernest Volle, 29 ans, cantonnier}, {gare|qui vit près de la gare}, présente une fille {naiss|née la veille à neuf heures du matin}, de lui et de {mere|Julie Mélanie Victoire Aimé, 26 ans}. On l’appelle {enf|Élise Henria Julie}. Témoins : {tem|François Fayolle et Pierre Marie Largeron}.",
mots=[["Cantonnier","Ouvrier qui entretient une portion de route ou de voie ferrée."],["Charron","Artisan qui fabrique les charrettes et les roues."]],
apports=[["Prouvé","Élise est la fille de Marius Volle et de Julie Aimé."],["À documenter","Le lien entre Élise et la génération suivante vient des informations de la famille. L’acte qui le prouve n’est pas encore dans le dossier."]],
source="Dunières (Haute-Loire), naissances de 1904, acte n° 92. "+SANS)
