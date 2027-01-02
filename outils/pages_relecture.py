"""Papiers annotés lors de la relecture du 01/01/2027. Coordonnées lues sur l'image réduite à 1400 px au plus ; k les ramène à l'image."""
from PIL import Image
from pages import page,SI,montage

def A(fe,titre,resume,cadre,passages,apports=None,mots=None,aide='',n=1,lieu='',f=None):
    """passages = (rôle, titre court, texte lu, note, [zones x0,y0,x1,y1])."""
    f=f or SI+f'{fe}-{n}.jpg';w,h=Image.open(f).size;k=max(w/1400,h/1400)
    P=[(f'p{i}','lieu' if r=='date' else r,lab,lu,note,z) for i,(r,lab,lu,note,z) in enumerate(passages)]
    page(fe,fe,f,titre,cadre,resume,P,['{p%d|%s}'%(i,p[3]) for i,p in enumerate(P)],k=k,mots=mots or [],apports=apports or [],aide=aide,lieu=lieu)

A('dolle-deces-1832-neuilly',"La mort de Marie Madeleine Dollé",
 "Marie Madeleine meurt chez elle, à Remonvoisin, le 13 mars 1832. Deux voisins vont la déclarer au maire. L’acte commence en bas de la page de gauche et finit en haut de la page de droite.",[200,495,735,800],
 [('date','La date',"L’an mil huit cent trente deux, le treize mars","La déclaration est faite à une heure après midi.",[[318,504,718,525],[318,524,560,543]]),
  ('temoin','Les déclarants',"[…] âgé de quarante trois ans, et Honoré Gabriel Dijon, âgé de trente quatre ans","Le premier est cordonnier. Son nom se lit mal.",[[318,582,718,601],[318,601,718,621]]),
  ('epoux','La défunte',"que Marie Madeleine Dollet, mariée à Sébastien Dugué, manouvrier","Son nom est écrit « Dollet ». Son mari a cinquante ans.",[[318,641,718,660],[318,660,718,678]]),
  ('lieu','Le hameau',"domicilié à Remonvoisin, commune de Neuilly","Remonvoisin est un hameau de Neuilly-Saint-Front.",[[318,679,718,697]]),
  ('parent','Ses parents',"âgée de cinquante cinq ans, fille de Jean Baptiste Dollet et de Marie Madeleine Claret, ses père et mère tous deux décédés","Les autres actes appellent le père François. Les déclarants se sont sans doute trompés.",[[318,700,718,718],[290,737,718,758],[318,758,718,778],[318,779,700,797]]),
  ('date','L’heure du décès',"est décédée ce jour à dix heures du matin, en son domicile à Remonvoisin","La fin de l’acte est sur la page de droite.",[[848,76,1265,100],[848,96,1265,122]])],
 apports=[['Lu',"La date, l’âge, le mari et les parents de Marie Madeleine."],['Lecture incertaine',"Le nom du premier déclarant."]],
 mots=[['Manouvrier',"Ouvrier payé à la journée."]])

A('fallet-bapteme-1771-dhuisy',"Le baptême de Claude Fallet",
 "Claude naît et est baptisé le même jour, à Dhuisy, en juin 1771. Son acte est au milieu de la page de droite.",[720,495,1372,668],
 [('epoux','L’enfant',"Claude, fils né aujourd’hui du légitime mariage","Il est baptisé le jour de sa naissance.",[[800,518,1370,541]]),
  ('parent','Le père',"de Claude Fallet, manouvrier en ce lieu","Le père porte le même prénom que son fils.",[[800,540,1060,562],[1225,518,1370,541]]),
  ('parent','La mère',"et de Madeleine Lallement","La fille de François Lallement et de Madeleine Girault.",[[1060,540,1300,562]]),
  ('date','La date',"baptisé par nous curé soussigné, ce neuf juin 1771","Le curé signe Bonnet.",[[800,562,1370,586]]),
  ('temoin','Le parrain',"Le parrain a été François Lallement, garçon","« Garçon » veut dire célibataire : ce n’est pas le grand-père, qui est marié. Sans doute un frère de la mère.",[[1080,568,1370,586],[800,590,1060,612]]),
  ('temoin','La marraine',"et la marraine Madeleine Maillard, fille","« Fille » veut dire célibataire. Elle porte le nom de l’autre grand-mère, mais ce n’est pas elle. Elle ne sait pas signer.",[[1060,590,1370,612],[800,614,1370,636]]),
  ('temoin','La signature',"francois Lallement","Le parrain signe de sa main.",[[930,642,1200,668]])],
 apports=[['Lu',"La date, les parents, le parrain et la marraine."],['Déduit',"Le lien du parrain avec la mère, d’après le nom et le célibat."]],
 mots=[['Manouvrier',"Ouvrier payé à la journée."]])

A('fallet-naissance-1795-dhuisy',"La naissance de Marie Madeleine Fallet",
 "Marie Madeleine naît à Dhuisy pendant la Révolution. Le maire écrit la date du calendrier républicain : le 13 fructidor an III, c’est le 30 août 1795. Son acte est la page de droite.",[740,88,1332,680],
 [('date','La date',"Aujourd’hui treize fructidor de l’an trois de la République","Soit le 30 août 1795, à dix heures du matin.",[[795,90,1325,113],[795,113,1310,135]]),
  ('temoin','Le maire',"moi Charles François Susset, maire de la commune de Dhuisy","Depuis la Révolution, c’est le maire qui tient les actes, et non plus le curé.",[[905,136,1325,158],[800,158,1320,180]]),
  ('parent','Le père',"Claude Fallet, manouvrier en cette commune","Il vient déclarer sa fille le jour même.",[[990,250,1325,274],[800,272,900,294]]),
  ('temoin','Les témoins',"Pierre Toupry, berger, et Charlotte Caquelard son épouse","Un couple de voisins.",[[995,272,1262,296],[800,297,1180,320]]),
  ('parent','La mère',"Marie Madeleine Basile Lecomte, son épouse","Elle est écrite « Le Comte ».",[[1190,336,1325,358],[800,362,1325,388]]),
  ('lieu','La maison',"accouchée ce matin sur les sept heures dans sa maison, d’une fille","Marie Madeleine naît chez ses parents.",[[800,388,1325,410],[800,410,1260,432]]),
  ('epoux','Le prénom',"les prénoms de Marie Madeleine","Elle porte les prénoms de sa mère. Elle épousera Michel Lepreux.",[[900,438,1280,462]]),
  ('temoin','Qui signe',"Claude Fallet et Charlotte Caquelard ont déclaré ne savoir signer","Seul le témoin Toupry signe avec le maire.",[[790,575,1325,610],[790,612,1325,648],[790,648,900,675]])],
 apports=[['Lu',"La date, l’heure, les parents et les témoins."]],
 mots=[['Fructidor',"Un mois du calendrier républicain, d’août à septembre."]])

A('guidet-bapteme-1770-arcy',"Le baptême de Marie Geneviève Guidet",
 "Marie Geneviève naît à Servenay, un hameau d’Arcy-Sainte-Restitue, en mai 1770. Son acte est le deuxième de la page de gauche.",[45,268,735,475],
 [('epoux','L’enfant et le père',"Marie Marguerite Geneviève, fille de Nicolas Guidet","« Baptême » est écrit dans la marge.",[[150,301,728,283,13]]),
  ('parent','La mère',"et de Marie Marguerite Droux, manouvrier, demeurant à Servenay","La mère et la fille partagent leurs prénoms.",[[150,331,728,312,13]]),
  ('date','La date',"hameau de cette paroisse, est née et a été baptisée le dix sept mai","Née et baptisée le même jour.",[[145,361,728,342,13]]),
  ('temoin','Le parrain',"par nous vicaire soussigné. Le parrain Étienne Erloy","Le nom du parrain se lit mal.",[[145,391,700,373,13]]),
  ('temoin','La marraine',"la marraine Marie Marguerite Conin, qui ont déclaré ne savoir signer","Ni le parrain ni la marraine ne savent écrire.",[[145,422,710,406,13],[145,456,340,450,13]])],
 apports=[['Lu',"La date, le hameau et les parents."],['Lecture incertaine',"Les noms du parrain et de la marraine."]],
 mots=[['Manouvrier',"Ouvrier payé à la journée."],['Vicaire',"Le prêtre qui aide le curé."]])

A('lecomte-mariage-1770-dhuisy',"Le mariage de Pierre Lecomte et Marie Jeanne Girault",
 "Un veuf et une veuve se marient à Dhuisy, le 20 novembre 1770. L’évêque de Meaux a donné sa permission la veille.",[158,178,715,690],
 [('epoux','Le marié',"Pierre Lecomte, veuf de Marie Jeanne Girault","La première femme semble porter le même nom que la seconde.",[[170,216,700,238,13]]),
  ('epoux','La mariée',"et Marie Jeanne Girault, veuve de Denis Hardy","Elle est de la paroisse de Dhuisy ; lui vient de Coulombs.",[[165,262,700,290,13]]),
  ('date','La permission',"la permission de Monseigneur l’évêque de Meaux en date du dix neuf novembre","La permission de l’évêque est datée de la veille.",[[165,328,700,358,13]]),
  ('date','Le jour',"la messe à leur intention, ce vingt novembre","Le curé célèbre la messe le jour même.",[[170,508,700,536,13]]),
  ('parent','Du côté du marié',"Pierre Lallement, oncle de l’époux, et Jean Brice Bonnet, ami","",[[170,539,700,567,13]]),
  ('parent','Du côté de la mariée',"Jean Girault, père de l’épouse, et Pierre Girault, son frère","",[[170,570,700,598,13]]),
  ('temoin','Les signatures',"Jean Girault, Pierre Girault, Le Comte, Bonnet","Le marié signe ; la mariée déclare ne pas savoir.",[[170,640,640,682]])],
 apports=[['Lu',"La date, les deux veuvages et les témoins."],['Lecture incertaine',"Le nom de la première femme."]],
 mots=[['De droit, de fait',"La paroisse officielle, et celle où l’on habite vraiment."]])

A('moussart-bapteme-1729-saint-gengoulph',"Le baptême de Jean Louis Moussart",
 "Un enfant né le lendemain de Noël 1729 à Saint-Gengoulph. Son acte est au milieu de la page de gauche.",[178,320,735,560],
 [('date','La date',"L’an mil sept cent vingt neuf, le 26e décembre, j’ai baptisé","C’est le curé Chéron qui parle.",[[185,340,722,370,12]]),
  ('parent','Les parents',"le fils de Jean Moussart et de Catherine Campiaux","Ils sont mariés et habitent la paroisse.",[[185,365,722,397,12]]),
  ('epoux','Le prénom',"né le même jour, auquel on a imposé le nom de Jean Louis","Né et baptisé le même jour.",[[185,416,722,447,12]]),
  ('temoin','Le parrain',"Louis Poncet, de la paroisse de Germigny sous Coulombs","Germigny, le village des Lepreux.",[[185,440,722,474,12],[370,472,722,498,12]]),
  ('temoin','La marraine',"la marraine Jeanne Papillon, femme de Jean Moussart, grand-père de l’enfant","Le père et le grand-père portent le même prénom.",[[430,484,722,502,11],[185,484,722,522,12]]),
  ('temoin','Qui signe',"qui ne sait point signer ; le parrain a signé avec nous","Louis Poncet signe ; Jeanne Papillon ne sait pas écrire.",[[185,507,700,540,12],[185,528,690,560,12]])],
 apports=[['Lu',"La date, les parents, le parrain et la marraine."]])

A('dolle-mariage-1809-latilly',"Le mariage de Jean Baptiste Dollé et Pélagie Bénard",
 "Le frère de Marie Madeleine se marie à Latilly, le 14 novembre 1809. Ses deux parents sont là. L’acte commence sur la page de droite.",[750,140,1150,700],
 [('date','La date',"L’an mil huit cent neuf, le quatorze novembre","À dix heures du matin, devant le maire Pierre Louis Chain.",[[766,143,1140,168]]),
  ('epoux','Le marié',"Jean Baptiste Dollé, manouvrier, demeurant à Remonvoisin, commune de Neuilly Saint Front","Il habite le même hameau que sa sœur.",[[766,255,1140,278],[766,277,1140,300]]),
  ('date','Son âge',"âgé de trente trois ans dix mois et trois jours","Il est né le 11 janvier 1776.",[[766,335,1140,357]]),
  ('parent','Ses parents',"fils de François Dollé, manouvrier, et de Marie Magdeleine Claret, ici présents et consentants","Le père et la mère sont vivants et d’accord.",[[766,357,1140,378],[766,379,1140,400]]),
  ('epoux','La mariée',"Marie Françoise Pélagie Bénard, âgée de vingt deux ans neuf mois","Elle est de Latilly.",[[766,401,1140,423],[766,424,1140,446]]),
  ('parent','Ses parents',"fille de Nicolas Bénard, manouvrier, et de Jeanne Léonne Véry","",[[766,446,1140,468],[766,468,1140,492]])],
 apports=[['Lu',"La date, l’âge du marié et les parents des deux époux."]],
 mots=[['Manouvrier',"Ouvrier payé à la journée."]])

A('lepreux-bapteme-1664-germigny',"Le baptême de Marguerite Lepreux",
 "Marguerite est baptisée à Germigny en janvier 1664, sous Louis XIV. Son acte est en haut de la page de droite.",[838,58,1340,245],
 [('epoux','L’enfant et le père',"Marguerite, fille de Faron Lepreulx","Le nom s’écrit alors « Lepreulx ».",[[842,62,1330,90]]),
  ('parent','La mère',"et de dame Anne Mousson, a été baptisée","",[[842,90,1330,118]]),
  ('date','La date',"le lundi vingt huitième jour du mois de janvier 1664","",[[842,118,1330,147],[842,147,1010,176]]),
  ('temoin','Le parrain',"son parrain fut […] Vincent Le Preulx, praticien et notaire","Un parent qui travaille chez les gens de loi. La lecture de son métier reste incertaine.",[[1010,149,1330,176],[842,176,1330,206]]),
  ('temoin','La marraine',"et la marraine Nicolle Huguet","",[[842,206,1290,238]])],
 apports=[['Lu',"La date et les parents de Marguerite."],['Lecture incertaine',"Le métier du parrain."]],
 mots=[['Praticien',"Homme qui connaît la procédure et aide les gens de justice."]])

A('moussart-mariage-1728-saint-gengoulph',"Le mariage de Nicolas Moussart et Antoinette Le Gros",
 "Nicolas, fils de Jean Moussart, se marie à Saint-Gengoulph en novembre 1728. Son acte est en haut de la page de droite.",[748,80,1315,500],
 [('date','La date',"L’an mil sept cent vingt huit, le 23e jour de novembre","",[[760,88,1310,111]]),
  ('temoin','Les bans',"en la paroisse de Dammart, à cause de la demeure de la mère d’une des parties","Les bans sont aussi lus à Dammart, où habite la mère d’un des deux.",[[760,155,1310,178],[760,176,1310,198]]),
  ('epoux','Le marié',"entre Nicolas Moussart, fils de Jean Moussart, manouvrier, et de défunte Marie Couvreux","Sa mère est déjà morte.",[[1092, 221, 1311, 233, 11], [761, 228, 1311, 258, 11], [761, 250, 888, 257, 11]]),
  ('epoux','La mariée',"et Antoinette Le Gros, fille de défunt Antoine Le Gros, manouvrier, et de Nicole Campiaux","Son père est mort.",[[1059, 265, 1311, 278, 11], [761, 272, 1311, 305, 11]]),
  ('parent','Les témoins',"en présence de Martin et Jacques Campiaux, oncles maternels de la mariée","Les frères de sa mère.",[[860, 395, 1302, 424, 11], [761, 411, 993, 425, 11]])],
 apports=[['Lu',"La date, les parents des deux mariés et les oncles présents."]],
 mots=[['Bans',"L’annonce du mariage, lue à la messe trois dimanches de suite."]])

A('mariage-beydon-faure-1790',"Le mariage d’Antoine Beydon et Jeanne Marie Faure",
 "Ils se marient à Mézilhac le 10 juin 1790. Il a fallu une dispense, car ils étaient parents. L’acte est en haut de la page.",[78,155,885,690],
 [('date','La date',"L’an mil sept cent quatre vingt dix et le dixième jour du mois de juin","",[[128,212,828,168,13]]),
  ('temoin','La dispense',"la dispense […] obtenue, avec celle d’un empêchement de parenté","Les deux mariés sont cousins.",[[116,262,850,218,13],[116,296,850,246,13]]),
  ('epoux','Le marié',"entre Antoine Beydon, fils légitime de Jean Antoine et de Marie Bourret","",[[400,282,850,248,12],[114,340,852,278,13]]),
  ('epoux','La mariée',"et Jeanne Marie Faure, fille aussi légitime de Jean et de Marie Vernet","",[[560,346,852,318,12],[114,402,852,338,13]]),
  ('temoin','Les témoins',"en présence de Claude Chassoux, François Michel, Jean Faure et Claude Michel","Tous disent ne pas savoir signer, les mariés aussi.",[[200,603,870,535,13],[118,640,850,572,13],[118,668,420,645,13]])],
 apports=[['Lu',"La date, la dispense et les parents des deux mariés."]],
 mots=[['Dispense',"La permission de l’Église pour se marier entre parents."]])

A('deces-antoine-martinat-1783',"L’enterrement d’Antoine Martinat",
 "Antoine Martinat est enterré à Mesples le 28 septembre 1783. Son acte est en bas de la page de gauche.",[140,662,705,852],
 [('date','La date',"L’an mil sept cent quatre vingt trois, le vingt huit de septembre","",[[165,670,668,686,10],[150,688,668,704,10]]),
  ('epoux','Le défunt',"a été inhumé […] le corps d’Antoine Martinat, de cette paroisse","",[[150,708,660,724,10]]),
  ('date','Son âge',"âgé d’environ quarante cinq ans, veuf d’Anne Dupré","Sa femme s’appelait Anne Leprat à leur mariage. Le curé écrit ici « Dupré ».",[[170,736,672,748,10]]),
  ('temoin','Son frère',"en présence d’Antoine Martinat frère","Le frère porte le même prénom.",[[170,756,655,768,10]]),
  ('temoin','Les autres',"qui ont déclaré ne savoir signer","Le curé Chaumeton signe seul.",[[170,790,640,806,10],[170,810,560,826,11]])],
 apports=[['Lu',"La date, l’âge approximatif et le nom de sa femme."]])

A('deces-marie-martinat-1808',"La mort de Marie Martinat",
 "Marie Martinat meurt à Domière en mars 1808. C’est le premier acte de l’année, sur la page de droite.",[722,325,1365,680],
 [('date','La date',"Du vingt trois mars mil huit cent huit","Elle est morte la veille, à deux heures.",[[880,350,1300,332,12]]),
  ('epoux','La défunte',"acte de décès de Marie Martinat, décédée d’hier […] au village de Domière","",[[870,378,1362,354,12],[870,402,1200,388,12]]),
  ('parent','Ses parents',"fille de défunt Antoine et de défunte Anne Leprat","",[[870,428,1362,406,12]]),
  ('epoux','Son mari',"femme à Gilbert Auvity, demeurant audit lieu","",[[870,456,1230,440,12]]),
  ('temoin','Les déclarants',"Maurice Martinat, âgé de quarante cinq ans, et Pierre Boutan, trente six ans","Deux voisins. Maurice porte son nom de jeune fille.",[[870,482,1330,462,12],[870,510,1345,482,12],[870,535,1355,510,12]])],
 apports=[['Lu',"La date, le lieu, les parents et le mari."]])

A('deces-martine-martinat-1732',"L’enterrement de Martine, femme de Maurice Martinat",
 "Martine meurt à environ seize ans, en février 1732. Son acte est au milieu de la page, sous une tache ronde.",[155,470,760,590],
 [('epoux','La défunte',"Martine, vivante femme de Maurice Martinat","",[[175,500,520,486,11]]),
  ('date','Son âge',"âgée d’environ seize ans, est décédée","",[[520,486,755,477,11]]),
  ('date','Les dates',"le neuf et a été inhumée le dix février mil sept cent trente deux","Morte le 9, enterrée le 10.",[[175,522,755,499,11]]),
  ('lieu','Le cimetière',"dans le cimetière de cette paroisse","",[[175,541,480,531,11]])],
 apports=[['Lu',"La date, l’âge et le nom du mari."],['Lecture difficile',"La page est pâle et tachée."]])

A('mariage-auvity-martinat-1785',"Le mariage de Gilbert Auvity et Marie Martinat",
 "Gilbert et Marie se marient à Mesples le 18 janvier 1785. Ils sont tous les deux mineurs et orphelins. L’acte commence sur la page de gauche.",[150,115,690,505],
 [('date','La date',"L’an mil sept cent quatre vingt cinq, le dix huit janvier","",[[175,146,672,140,11],[175,173,640,168,11]]),
  ('epoux','Le marié',"Gilbert Auvity, laboureur à Domière, fils mineur de défunt Pierre et de défunte Jeanne Perrot","Ses deux parents sont morts.",[[175,204,672,196,11],[175,232,672,224,11],[175,260,672,252,11]]),
  ('parent','Son frère',"sous l’autorité de François Auvity son frère, en la paroisse de Préveranges","Son frère aîné donne son accord.",[[175,288,672,280,11],[175,318,672,310,11]]),
  ('epoux','La mariée',"Marie Martinat, fille mineure de défunt Antoine, vivant propriétaire, et de défunte Anne Dupras","Sa mère est écrite « Dupras », ailleurs « Leprat ».",[[175,346,672,338,11],[175,376,672,368,11],[175,405,672,398,11]]),
  ('parent','Son oncle',"d’Antoine Martinat son oncle et tuteur nommé en justice","C’est lui qui s’occupe de l’orpheline.",[[175,434,672,426,11],[175,462,672,454,11]])],
 apports=[['Lu',"La date, les parents morts, le frère du marié et l’oncle de la mariée."]],
 mots=[['Tuteur',"La personne chargée d’un orphelin mineur."]])

A('naissance-antoine-martinat-1737',"Le baptême d’Antoine Martinat",
 "Antoine naît au village de Lavaud, à Saint-Pierre-le-Bost, le 20 février 1737. Son acte est en haut de la page de droite.",[785,75,1290,265],
 [('date','La date',"Le vingtième février mil sept cent trente sept est né","",[[797, 90, 1250, 119, 10]]),
  ('epoux','L’enfant',"et a été baptisé avant midi Antoine Martinat, fils de Maurice","",[[797, 110, 1266, 140, 10]]),
  ('parent','Les parents',"Martinat, laboureur, habitant du village de Lavaud […] et de Magdelaine Chapuzet","Laboureur : il cultive avec son propre attelage.",[[797, 129, 1270, 162, 10], [797, 148, 1273, 182, 10]]),
  ('temoin','Le parrain',"son parrain, Antoine Chapuzet, son aïeul","C’est son grand-père.",[[797, 167, 1277, 200, 10]]),
  ('temoin','La marraine',"et sa marraine Gilberte, qui a déclaré ne savoir signer","Son nom de famille reste incertain.",[[797, 188, 1239, 220, 10]])],
 apports=[['Lu',"La date, le village, les parents et le parrain."]])

A('naissance-jean-baptiste-auvity-1785',"Marie Martinat marraine",
 "Le 6 août 1785, à Mesples, Marie Martinat est marraine d’un enfant Auvity. L’acte est en bas de la page de gauche.",[150,708,690,870],
 [('date','La date',"L’an mil sept cent quatre vingt cinq, le six d’août","",[[187, 725, 644, 747, 10]]),
  ('epoux','L’enfant',"a été baptisé […] Jean Baptiste, né de ce matin","",[[204, 747, 648, 769, 10]]),
  ('parent','Ses parents',"du légitime mariage de Jacques Auvity, laboureur à Domière, et de Marguerite Simon","",[[204, 766, 669, 788, 10], [204, 787, 677, 807, 10]]),
  ('temoin','La marraine',"la marraine Marie Martinat, femme de Gilbert Auvity","Mariée depuis sept mois avec Gilbert.",[[204, 826, 660, 840, 10]])],
 apports=[['Lu',"La date, les parents de l’enfant et la marraine."]])

A('naissance-marie-martinat-1766',"Le baptême de Marie Martinat",
 "Marie naît vers minuit et elle est baptisée à Mesples le 2 novembre 1766. Son acte est sur la page de gauche.",[120,430,660,580],
 [('date','La date',"L’an mil sept cent soixante six et le second du mois de novembre","",[[132, 449, 655, 474, 10]]),
  ('epoux','L’enfant',"a été baptisée […] Marie, née vers la minuit","",[[132, 469, 643, 494, 10]]),
  ('parent','Ses parents',"du légitime mariage d’Antoine Martinat, laboureur de Domière, et d’Anne Dupra","Anne est ailleurs écrite « Leprat ».",[[132, 488, 635, 513, 10], [132, 511, 410, 523, 10]]),
  ('temoin','Le parrain',"a été parrain Antoine Martinat, oncle et commun","Commun : il vit avec la famille.",[[286, 522, 647, 536, 10], [132, 532, 265, 539, 10]]),
  ('temoin','La marraine',"marraine Marie Martinat, tante et commune","Elle donne son prénom à l’enfant.",[[265, 539, 655, 561, 10]])],
 apports=[['Lu',"La date, les parents, le parrain et la marraine."]],
 mots=[['Commun',"Membre d’une communauté : plusieurs foyers d’une famille qui exploitent ensemble."]])

A('naissance-pierre-auvity-1717',"Le baptême de Pierre Auvity",
 "Pierre est baptisé à Culan en août 1717. Son acte est en haut de la page de droite.",[705,30,1300,215],
 [('epoux','L’enfant',"a été baptisé par moi soussigné Pierre, fils légitime","",[[732, 53, 1268, 35, 11]]),
  ('parent','Les parents',"de Gilbert Auvity, laboureur, et d’Anne Meardon sa femme","Le curé écrit « Auviry ».",[[723, 87, 1282, 70, 11]]),
  ('date','La date',"né le même jour et an que dessus","La date est dans l’acte qui précède : août 1717.",[[723, 117, 1263, 98, 11]]),
  ('temoin','Le parrain',"son parrain a été Pierre Guerinet","",[[723, 150, 1025, 140, 11], [1025, 140, 1277, 128, 11]]),
  ('temoin','La marraine',"et sa marraine Marguerite Auvity, qui a déclaré ne savoir signer","Une parente.",[[723, 179, 1254, 151, 11], [723, 206, 916, 198, 11]]),
  ('temoin','Qui signe',"le parrain a signé avec nous","La signature de Guerinet est en dessous.",[[916, 198, 1208, 183, 11], [934, 234, 1099, 222, 11]])],
 apports=[['Lu',"Les parents, le parrain et la marraine."]])

A('sepulture-anne-meardon-1727',"L’inhumation d’Anne Meardon",
 "Anne Meardon est enterrée en janvier 1727. Son acte est en haut de la page de gauche.",[150,132,668,330],
 [('date','La date',"L’an mil sept cent vingt sept, le vingt un du mois de janvier","",[[222, 154, 666, 165, 11], [222, 188, 374, 185, 11]]),
  ('lieu','Le cimetière',"a été inhumée par moi […] dans le cimetière de Saint-Ursin","",[[374, 185, 666, 180, 11], [222, 218, 666, 207, 11]]),
  ('epoux','La défunte',"Anne Meardon, vivante épouse de Gilbert Auvity, laboureur","",[[390, 243, 666, 233, 11], [222, 282, 502, 268, 11]]),
  ('date','Son âge',"décédée du jour d’hier, étant âgée d’environ quarante cinq ans","Son âge est approximatif.",[[502, 268, 666, 262, 11], [222, 314, 666, 294, 11]])],
 apports=[['Lu',"La date, le cimetière, le mari et l’âge."]])

A('mariage-martinat-leprat-1759',"Le mariage d’Antoine Martinat et d’Anne Leprat",
 "Ils se marient à Viplaix en février 1759. Ils ont tous les deux vingt deux ans. L’acte commence en bas de la page de droite.",[845,415,1340,600],
 [('date','La date',"L’an mil sept cent cinquante neuf, le treize février","",[[860, 427, 1321, 417, 9], [860, 449, 936, 445, 9]]),
  ('epoux','Le marié',"entre Antoine Martinat, âgé de vingt deux ans","",[[860, 466, 1313, 451, 9]]),
  ('parent','Ses parents',"fils de Maurice Martinat, laboureur […] et de Magdelaine Chapuzet","",[[860, 485, 1302, 472, 9], [860, 538, 1302, 527, 9]]),
  ('epoux','La mariée',"et Anne Leprat, âgée de vingt deux ans","",[[860, 555, 1313, 543, 9]]),
  ('parent','Ses parents',"fille de feu Annet Leprat, vivant marchand, et de feue Marie Desfougères","Ses deux parents sont morts. Son père était marchand.",[[860, 571, 1313, 564, 9], [860, 590, 1302, 583, 9]])],
 apports=[['Lu',"La date, les âges et les parents des deux mariés."]])

A('naissance-jean-auvity-1707',"Le baptême de Jean Auvity",
 "Jean naît à Culan en mars 1707, fils de Gilbert et d’Anne Meardon. Son acte est en bas de la page de droite.",[720,645,1310,840],
 [('date','La date',"L’an mil sept cent sept, le neuf du mois de mars","",[[975,636,1290,640,10],[760,652,1250,668,10]]),
  ('epoux','Les parents',"Jean, fils légitime de Gilbert Auvity et d’Anne Meardon","Le curé écrit « Auvity ».",[[761, 681, 1296, 698, 11]]),
  ('date','La naissance',"sa femme, né de la nuit précédente","",[[761, 713, 1038, 722, 11]]),
  ('temoin','Le parrain',"son parrain a été Jean Auvity","Un parent du même nom.",[[1038, 722, 1296, 729, 11], [761, 747, 911, 748, 11]]),
  ('temoin','La marraine',"et sa marraine Marie Faure","",[[911, 746, 1110, 754, 11], [761, 779, 833, 778, 11]]),
  ('temoin','Qui signe',"qui ont déclaré ne savoir signer","Le curé signe avec un témoin.",[[833, 778, 1242, 783, 11], [761, 806, 1106, 808, 11]])],
 apports=[['Lu',"Les parents, le parrain et la marraine."]])

A('naissance-madeleine-auvity-1786',"Le baptême de Madeleine Auvity",
 "Madeleine naît à Domière le 13 janvier 1786. C’est la fille aînée connue de Gilbert et de Marie. Son acte est en bas de la page de gauche.",[215,555,690,720],
 [('date','La date',"L’an mil sept cent quatre vingt six, le treize de janvier, jour du baptême de Notre Seigneur","",[[237, 564, 675, 571, 9], [222, 584, 471, 582, 9]]),
  ('epoux','L’enfant',"a été baptisée […] Madeleine, née de ce matin","",[[471, 582, 675, 581, 9], [222, 604, 489, 602, 9]]),
  ('parent','Ses parents',"de Gilbert Auvity, à Domière, et de Marie Anne Martinat son épouse","",[[222, 624, 672, 623, 9], [222, 645, 507, 643, 9]]),
  ('temoin','Le parrain',"le parrain a été Maurice Martinat, oncle de l’enfant","Le frère de Marie.",[[507, 643, 672, 643, 9], [222, 666, 500, 665, 9]]),
  ('temoin','La marraine',"la marraine Madeleine Jamet, femme de Pardoux Juillet, à Domière","",[[500, 665, 668, 663, 9], [222, 688, 668, 685, 9]])],
 apports=[['Lu',"La date, les parents, le parrain et la marraine."]])

A('naissance-marie-auvity-1715',"Le baptême de Marie Auvity",
 "Marie est baptisée à Culan le 3 novembre 1715. Son acte est en haut de la page de gauche.",[140,90,670,300],
 [('date','La date',"L’an mil sept cent quinze, le trois du mois de novembre","",[[164, 110, 666, 104, 12], [173, 141, 246, 140, 12]]),
  ('epoux','L’enfant',"a été baptisée […] Marie, fille légitime","",[[254, 140, 666, 135, 12], [173, 172, 368, 167, 12]]),
  ('parent','Ses parents',"de Gilbert Auvity, laboureur, et d’Anne Meardon sa femme","",[[368, 167, 650, 161, 12], [173, 201, 666, 190, 12]]),
  ('temoin','Le parrain',"son parrain a été Denis Simonet","",[[507, 212, 666, 208, 12], [173, 255, 368, 247, 12]]),
  ('temoin','La marraine',"et sa marraine Marie Rochepelle, qui ont signé avec nous","Les deux savent signer.",[[368, 247, 666, 237, 12], [173, 284, 621, 265, 12]])],
 apports=[['Lu',"La date, les parents, le parrain et la marraine."]])

A('naissance-marie-jeanne-auvity-1714',"Le baptême de Marie Jeanne Auvity",
 "Marie Jeanne est baptisée à Culan le 30 mai 1714. Son acte est en bas de la page de droite.",[720,715,1320,905],
 [('date','La date',"L’an mil sept cent quatorze, le trente du mois de mai","",[[748, 743, 1228, 721, 11], [738, 775, 775, 773, 11]]),
  ('epoux','L’enfant',"a été baptisée […] Marie Jeanne, fille légitime","",[[785, 775, 1269, 740, 11], [738, 805, 854, 798, 11]]),
  ('parent','Ses parents',"de Gilbert Auvity, laboureur, et d’Anne Meardon sa femme, née du jour d’hier","",[[863, 798, 1292, 770, 11], [738, 835, 1251, 803, 11]]),
  ('temoin','Le parrain',"son parrain a été Léger Auvoux","",[[738, 863, 1066, 840, 11]]),
  ('temoin','La marraine',"et sa marraine demoiselle Marie Jeanne Maugenest","Elle donne son prénom et elle signe.",[[1066, 840, 1251, 826, 11], [738, 888, 1015, 874, 11], [937, 893, 1228, 879, 11]])],
 apports=[['Lu',"La date, les parents, le parrain et la marraine."]])

A('naissance-pierre-auvity-1713',"Le baptême d’un premier Pierre Auvity",
 "Le 31 janvier 1713, Gilbert et Anne font baptiser un fils prénommé Pierre. Son acte est sur la page de gauche.",[150,135,700,340],
 [('date','La date',"L’an mil sept cent treize, le dernier jour du mois de janvier","",[[197, 167, 679, 150, 12], [205, 196, 383, 190, 12]]),
  ('epoux','L’enfant',"a été baptisé […] Pierre, fils légitime","",[[387, 190, 683, 177, 12], [205, 226, 514, 213, 12]]),
  ('parent','Ses parents',"de Gilbert Auvity et d’Anne Meardon sa femme","",[[522, 213, 679, 207, 12], [205, 258, 675, 237, 12]]),
  ('date','La naissance',"né du jour d’hier","Il est né la veille.",[[205, 287, 421, 277, 12]]),
  ('temoin','Le parrain',"son parrain a été Alexandre Maugenest, bourgeois","Un bourgeois de Culan tient l’enfant.",[[429, 277, 675, 264, 12], [205, 315, 679, 294, 12]])],
 apports=[['Lu',"La date, les parents et le parrain."]])

A('deces-claude-bourgogne-1806',"La mort de Claude Bourgogne",
 "Claude Bourgogne meurt à Saint-Eugène le dernier jour de février 1806. Son acte est en bas de la page de droite.",[750,485,1285,865],
 [('date','La déclaration',"L’an mil huit cent six, le premier de mars","",[[758, 499, 1260, 514, 12], [758, 528, 873, 532, 12]]),
  ('temoin','Les déclarants',"ont comparu Claude Bourgogne et Jean Baptiste Bourgogne, tous deux habitants de cette commune","Claude, le père, ne sait pas signer. Jean Baptiste signe.",[[997, 608, 1264, 619, 12], [758, 623, 1264, 648, 12]]),
  ('epoux','Le défunt',"que le nommé Claude Bourgogne","",[[935, 662, 1244, 678, 12]]),
  ('parent','Ses parents',"fils de Claude Bourgogne et de Marie Jacob","",[[758, 683, 1141, 701, 12]]),
  ('date','La mort',"est décédé d’hier, onze heures du soir, le dernier de février, âgé de quarante six ans","L’acte écrit 46 ans.",[[1141, 701, 1244, 705, 12], [758, 711, 1264, 732, 12], [758, 738, 832, 740, 12]])],
 apports=[['Lu',"La date de la mort, l’âge et les parents."]])

A('deces-francois-eloi-crapart-1911',"La mort de François Éloi Crapart",
 "Le grand-père d’Ernestine meurt à Verdelot en juillet 1911, à 80 ans. La suite de son acte est sur la page de droite.",[800,90,1290,720],
 [('temoin','Les déclarants',"ont comparu Budan Léon Joseph, instituteur, et Delabarre Léon Aristide, entrepreneur de maçonnerie","Deux amis du défunt.",[[868, 199, 1286, 190, 12], [868, 225, 1286, 217, 12], [868, 250, 1286, 242, 12], [868, 276, 1286, 268, 12]]),
  ('epoux','Le défunt',"Crapart François Éloi, âgé de quatre vingts ans, sans profession","",[[1131, 328, 1286, 322, 12], [868, 356, 1286, 348, 12]]),
  ('date','Sa naissance',"né le vingt neuf octobre mil huit cent trente, à Choisy en Brie","",[[1062, 382, 1286, 377, 12], [868, 411, 1286, 402, 12], [868, 437, 1085, 433, 12]]),
  ('parent','Ses parents',"fils légitime des défunts Crapart Jean Pierre et Camus Denise Suzanne","",[[1051, 460, 1286, 454, 12], [868, 488, 1286, 480, 12], [868, 514, 982, 511, 12]]),
  ('epoux','Sa femme',"époux de Mareau Marguerite Adeline, âgée de soixante douze ans","",[[982, 511, 1286, 503, 12], [868, 540, 1286, 528, 12]]),
  ('date','La mort',"est décédé hier, à huit heures du matin, en son domicile","Le 3 juillet 1911.",[[868, 591, 1286, 583, 12], [868, 620, 1074, 614, 12]])],
 apports=[['Lu',"La naissance, les parents, la femme et la date de la mort."]])

A('matricule-gustave-bourniche',"La fiche militaire de Gustave Bourniche",
 "Gustave, le plus jeune frère de Marie Zélia, est de la classe 1900. La fiche raconte sa vie de soldat jusqu’à sa mort en novembre 1914.",[50,40,860,1300],
 [('epoux','Son nom',"Bourniche Gustave Frédéric","Matricule 160, classe 1900.",[[50,40,545,140]]),
  ('date','Sa naissance',"né le 22 décembre 1880 à Charly sur Marne, vigneron","Il habite Saulchery.",[[55,188,510,288]]),
  ('parent','Ses parents',"fils de feu Louis Constant et de feue Legrand Félicie Eulalie","Ses deux parents sont morts.",[[55,290,540,312]]),
  ('temoin','Son portrait',"cheveux et sourcils châtains, yeux bleus, visage ovale, 1 m 61","",[[565,195,840,290]]),
  ('temoin','Le service',"incorporé au 87e régiment d’infanterie à compter du 15 novembre 1901","Trois ans, puis un certificat de bonne conduite.",[[70,535,530,640]]),
  ('temoin','Le garde champêtre',"dispensé de ses périodes d’exercices comme garde champêtre à Saulchery","",[[70,785,480,862]]),
  ('date','La guerre',"rappelé au 67e régiment d’infanterie […] décédé suite de blessures de guerre le 14 novembre 1914","Il meurt à l’hôpital de Dijon, à 33 ans, trois mois après la mobilisation.",[[70,1048,480,1160]])],
 apports=[['Lu',"La naissance, le signalement, le service et la mort au combat."]],
 mots=[['Classe',"L’année où un homme a vingt ans."]])

A('matricule-celestin-crapart',"La fiche militaire de Célestin Crapart",
 "Célestin, un oncle d’Ernestine, est charretier à Verdelot. La fiche va jusqu’à la fin de la Grande Guerre.",[15,70,780,1330],
 [('epoux','Son nom',"Crapart Célestin Médard","Matricule 787.",[[20,75,450,165]]),
  ('date','Sa naissance',"né le 7 juin 1870 à Verdelot, profession de charretier","",[[25,205,470,290]]),
  ('parent','Ses parents',"fils de François Éloi et de Mareau Marguerite Adeline","",[[25,290,475,318]]),
  ('temoin','Son portrait',"cheveux et sourcils châtains, yeux bleus, visage allongé, 1 m 78","Il est très grand pour son temps.",[[480,205,750,290]]),
  ('temoin','Le conseil',"ajourné en 1891 pour faiblesse, bon en 1892","",[[30,418,470,445]]),
  ('temoin','Le service',"dirigé le 12 novembre 1892 sur le 76e de ligne","",[[45,518,440,575]]),
  ('date','La guerre',"rappelé à l’activité […] mis en sursis d’appel comme agriculteur en 1917 […] libéré le 10 décembre 1918","Il sert de 1914 à 1917, puis il retourne aux champs.",[[50,1040,440,1310]])],
 apports=[['Lu',"La naissance, le signalement et les services."]],
 mots=[['Sursis d’appel',"La permission de quitter l’armée pour un travail utile au pays."]])

A('matricule-georges-crapart',"La fiche militaire de Georges Crapart",
 "Georges, un oncle d’Ernestine, est de la classe 1892. Cuirassier à vingt ans, il finit sergent pendant la Grande Guerre.",[100,70,880,1360],
 [('epoux','Son nom',"Crapart Georges Arthur","Matricule 869.",[[105,80,480,148]]),
  ('date','Sa naissance',"né le 30 mars 1872 à Verdelot, profession de charretier","",[[108,188,582,275]]),
  ('parent','Ses parents',"fils de François Éloi et de Mareau Marguerite Adeline","",[[108,277,582,298]]),
  ('temoin','Le cuirassier',"dirigé le 16 novembre 1893 sur le 8e régiment de cuirassiers","La cavalerie lourde. Il a un certificat de bonne conduite.",[[135,505,560,640]]),
  ('date','La guerre',"rappelé à l’activité par décret du 1er août 1914 […] nommé sergent en 1917","Il change plusieurs fois de régiment et finit au génie.",[[140,1015,528,1100],[140,1105,528,1270]]),
  ('temoin','Le retour',"campagne contre l’Allemagne […] libéré du service militaire en 1919","",[[140,1270,528,1362]])],
 apports=[['Lu',"La naissance, les parents et les services."]])

A('matricule-edmond-bourniche',"La fiche militaire d’Edmond Bourniche",
 "Edmond, le frère de Marie Zélia, est vigneron à Saulchery. Dragon à vingt ans, il sert de nouveau de 1914 à 1918.",[55,95,800,1390],
 [('epoux','Son nom',"Bourniche Edmond Ernest Émile","Matricule 787, classe 1891.",[[65,100,470,190]]),
  ('date','Sa naissance',"né le 11 juillet 1871 à La Chapelle sur Chézy, profession de vigneron","",[[65,245,522,325]]),
  ('parent','Ses parents',"fils de Louis et de Legrand Eulalie, domiciliés à Saulchery","",[[65,327,522,370]]),
  ('temoin','Son portrait',"cheveux et sourcils châtains, yeux châtains, 1 m 64","",[[535,250,795,325]]),
  ('temoin','Le dragon',"incorporé au 5e régiment de dragons à compter de novembre 1892","Les dragons sont des cavaliers.",[[80,565,470,720]]),
  ('date','La guerre',"conduit les chevaux de la réquisition à Château-Thierry […] passé au parc d’aviation le 15 mars 1916","Il commence la guerre avec les chevaux et la continue dans l’aviation.",[[80,1025,465,1100]]),
  ('temoin','La fin',"libéré du service militaire le 20 décembre 1918","",[[85,1190,465,1230]])],
 apports=[['Lu',"La naissance, le signalement et les services."]])

A('naissance-blanche-crapart-1866',"La naissance de Blanche Crapart",
 "Blanche, la mère d’Ernestine, naît à Verdelot le 14 octobre 1866. Son acte est au milieu de la page de droite.",[780,495,1310,700],
 [('date','La date',"L’an mil huit cent soixante six, le quatorze octobre, heure de midi","",[[786,508,1300,521,8]]),
  ('parent','Le père',"Crapart François Éloy, âgé de trente six ans, charron","Il fabrique les roues et les charrettes.",[[786,539,1305,554,8],[786,554,1000,560,8]]),
  ('parent','La mère',"de son légitime mariage avec Marguerite Adeline Mareau, son épouse, âgée de vingt sept ans","",[[786,586,1305,601,8],[786,602,880,606,8]]),
  ('epoux','Les prénoms',"les prénoms de Blanche Désirée","Écrits en grosses lettres.",[[786,620,1090,630,9]])],
 apports=[['Lu',"La date, les parents et leur âge."],['Lecture difficile',"La page est très pâle."]])

A('mariage-hardy-bourniche',"Le mariage d’Émile Hardy et Marie Zélia Bourniche",
 "Le 27 décembre 1890, à Saulchery, Émile épouse Marie Zélia. Lui a 26 ans, elle 17. L’acte commence en bas de la page de gauche.",[305,60,1260,850],
 [('date','La date',"L’an mil huit cent quatre vingt dix, le vingt septième jour du mois de décembre","",[[375,553,682,556,11],[312,578,682,578,11]]),
  ('epoux','Le marié',"Émile Ernest Hardi, vigneron, domicilié à Saulchery, âgé de vingt six ans huit mois","Il est né à Blesmes le 14 avril 1864.",[[312,682,682,686,11],[312,706,682,710,11],[312,730,682,734,11]]),
  ('parent','Ses parents',"fils majeur de Jean Baptiste Hardi […] et de Marie Julie Bourgogne","Ils sont vignerons.",[[312,778,682,786,11],[312,805,682,810,11]]),
  ('epoux','La mariée',"et demoiselle Marie Zélia Bourniche, vigneronne, âgée de dix sept ans cinq mois","Elle est mineure, ses parents sont là.",[[850,128,1245,130,10],[850,149,1245,151,10],[850,168,1245,171,10]])],
 apports=[['Lu',"La date, les âges, la naissance d’Émile et ses parents."]])

A('mariage-hardy-michiel',"Le mariage d’Henri Hardy et Ernestine Michiel",
 "En pleine guerre, Henri se marie à Saulchery pendant une permission, le 14 mars 1917. L’acte est sur la page de droite. Les lignes d’autres familles sont floutées.",[710,390,1345,900],
 [('date','La date',"Le quatorze mars mil neuf cent dix sept, cinq heures du soir","",[[915,408,1345,405,13],[915,436,990,436,13]]),
  ('epoux','Le marié',"Henri Louis Hardy, garçon charcutier, militaire en permission régulière","Né à Charly sur Marne le 9 juillet 1893.",[[915,527,1342,522,13],[915,557,1342,552,13],[915,588,1342,583,13]]),
  ('parent','Ses parents',"fils majeur de Émile Ernest Hardy, garde champêtre, et de Marie Zélia Bourniche","",[[1040,617,1342,613,13],[915,648,1342,643,13]]),
  ('epoux','La mariée',"Ernestine Julia Michiel, sans profession, née à Saint Cyr sur Morin le trente janvier mil huit cent quatre vingt onze","",[[1160,708,1342,705,13],[915,738,1342,735,13],[915,769,1342,766,13],[915,799,1160,797,13]]),
  ('parent','Ses parents',"fille majeure de Pierre Michiel et de Blanche Désirée Crapart […] tous deux décédés","Ernestine est orpheline.",[[1040,829,1342,826,13],[915,860,1342,857,13],[915,890,1000,889,13]])],
 apports=[['Lu',"La date, les naissances et les parents des deux mariés."]])

A('naissance-marguerite-mareau-1839',"La naissance de Marguerite Adeline Mareau",
 "La grand-mère d’Ernestine naît le 21 juillet 1839 à Bussières, au hameau de Fontaine Drain. Son acte est sur la page de gauche.",[65,40,715,560],
 [('date','La date',"L’an mil huit cent trente neuf, le vingt un juillet","",[[213, 89, 708, 89, 14], [213, 115, 461, 119, 10]]),
  ('parent','Le père',"le sieur Amand Apollinaire Mareau, âgé de vingt sept ans","Le nom s’écrit aussi « Marceau ».",[[491, 167, 708, 173, 10], [213, 193, 683, 199, 10]]),
  ('lieu','La maison',"née audit lieu de Fontaine Drain […] aujourd’hui à sept heures du matin","",[[213, 274, 708, 278, 10], [213, 324, 411, 329, 10]]),
  ('parent','La mère',"de son légitime mariage avec Adèle Rosalie Lavechin, son épouse, âgée de vingt sept ans","",[[411, 327, 708, 332, 10], [213, 352, 683, 356, 10], [213, 377, 461, 380, 10]]),
  ('epoux','Les prénoms',"les prénoms de Marguerite Adeline","Écrits en souligné.",[[572, 423, 708, 428, 10], [213, 449, 275, 450, 10]]),
  ('temoin','Les témoins',"Amand Apollinaire Lemistre, âgé de quarante trois ans, et Louis Levasseur","Le père ne sait pas signer.",[[213, 482, 702, 486, 10], [213, 508, 702, 512, 10], [213, 534, 702, 538, 10]])],
 apports=[['Lu',"La date, le hameau et les deux parents."],['Lecture incertaine',"L’orthographe des noms de famille."]])

# Lignée du Berry (Duplaix, Moutat, Ripon, Cotineau)
A('mariage-ripon-cotineau-1779',"Le mariage de Louis Ripon et Françoise Cotineau",
 "Le 9 février 1779, à Préveranges, Louis épouse Françoise. Il a vingt-six ans, elle en a dix-huit. Leur acte est en haut de la page.",[100,100,1240,660],
 [('date','La date',"L’an mil sept cent soixante dix neuf le neuf février","",[[250,152,760,132,15]]),
  ('epoux','Le marié',"Louis Rippon, âgé de vingt six ans […] fils majeur de défunt Philippe Rippon et de défunte Françoise Lazarde","Il a déjà perdu son père et sa mère.",[[170,200,1195,160,15],[170,241,1195,200,15]]),
  ('epoux','La mariée',"et Françoise Cottineau, âgée de dix huit ans, fille de Gilbert Cottineau, sabotier, et de Françoise Valet","Le nom s’écrit aussi « Cotineau ».",[[170,290,1195,241,15],[170,325,640,305,15]]),
  ('temoin','La famille présente',"le père et la mère de l’épouse, Jean Valet son oncle, Antoine Valet son cousin, François Rippon et Jean Rippon, frères de l’époux","Personne ne sait signer.",[[170,530,1195,485,15],[170,575,1195,530,15],[170,618,1195,573,15]])],
 apports=[['Lu',"La date, les âges et les parents des deux mariés."],['Lecture incertaine',"Le détail des liens de parenté des témoins."]])

A('bapteme-jean-duplaix-1761',"Le baptême de Jean Duplaix",
 "Jean naît le 7 avril 1761 au soir, au village de Chezelles, à Préveranges. Il est baptisé le lendemain.",[60,45,1200,350],
 [('date','La date',"L’an mil sept cent soixante un le huit avril","La date du baptême.",[[235,68,800,75,14]]),
  ('epoux','L’enfant',"Jean né d’hier environ les neuf heures du soir au village de Chezelles","",[[235,105,1170,117,15],[235,148,470,153,15]]),
  ('parent','Les parents',"du légitime mariage d’Antoine Duplaix, laboureur dudit lieu, et d’Anne Besicaud sa femme","",[[475,154,1170,160,15],[235,190,530,196,15]]),
  ('temoin','Le parrain et la marraine',"parrain Jean Duplaix frère de l’enfant et marraine Anne Morat femme de Martin Duplaix","Le parrain porte son prénom. C’est son frère.",[[535,196,1170,202,15],[235,237,1170,245,15]])],
 apports=[['Lu',"La naissance, le village, les parents et le parrain."]],
 mots=[['Laboureur',"Paysan qui cultive avec son attelage."]])

A('mariage-duplaix-moutat-1784',"Le mariage de Jean Duplaix et Anne Moutat",
 "Le 17 février 1784, à Saint-Saturnin, Jean le tisserand épouse Anne, une jeune veuve. C’est le début de l’acte.",[100,0,1280,560],
 [('date','La date',"L’an mil sept cent quatre vingt quatre le dix septième jour de février","",[[290,40,1270,22,18],[270,108,470,104,18]]),
  ('epoux','Le marié',"Jean Duplaix, tixerant, fils mineur d’Antoine Duplaix, laboureur, et de défunte Anne Besicot","Jean est tisserand. Sa mère est morte.",[[880,93,1270,76,18],[270,172,1270,124,20],[270,232,470,222,18]]),
  ('epoux','La mariée',"et Anne Moutat, veuve majeure de Silvain Larrère, laboureur, de cette paroisse","Elle a déjà été mariée une fois.",[[1070,182,1270,172,18],[270,290,1200,238,20],[270,355,560,340,18]]),
  ('date','Les bans',"par trois dimanches consécutifs […] vingt cinq janvier dernier, premier et huit de ce mois","Le mariage est annoncé trois dimanches de suite, dans les deux églises.",[[270,440,1270,385,18],[270,505,800,480,18]])],
 apports=[['Lu',"La date, le métier de Jean, le premier mariage d’Anne et les parents de Jean."]],
 mots=[['Tixerant',"Tisserand."]])

A('deces-de-jean-duplaix-1797',"La mort de Jean Duplaix",
 "Jean meurt chez lui, à la Couture, à trente-cinq ans. La déclaration est faite le 1er floréal an V, le 20 avril 1797.",[60,110,1330,560],
 [('date','La date',"Aujourd’huy premier floréal cinquième année républicaine, dix heures du matin","C’est le calendrier de la Révolution.",[[360,132,1290,150,17]]),
  ('temoin','Les déclarants',"Pierre Moutat âgé de soixante ans, cultivateur, et François Boubet, journalier","Il porte le nom d’Anne et pourrait être son père, mais l’acte ne le dit pas.",[[640,285,1300,305,17],[300,320,1300,345,17]]),
  ('epoux','Le défunt',"que Jean Duplaix âgé de trente cinq ans époux de Anne Moutat est décédé d’hier huit heures du soir","",[[640,355,1300,372,17],[300,398,1300,418,17]]),
  ('lieu','La maison',"dans sa maison située au lieu de la Couture en cette commune","",[[1150,398,1300,402,17],[300,438,1000,452,17]])],
 apports=[['Lu',"La date, l’heure, l’âge et le lieu."]])

A('deces-de-francoise-cotineau-1807',"La mort de Françoise Cotineau",
 "Françoise meurt au Grand Bougnat, à Saint-Marien, le 26 août 1807. Son acte est en bas de la page de droite.",[850,505,1250,840],
 [('date','La date',"L’an mil huit cent sept, le vingt sept du mois d’août, à quatre heures du soir","La date de la déclaration.",[[866,552,1215,547,9],[866,573,1110,570,9]]),
  ('temoin','Les déclarants',"Louis Rippon, couvreur, et […] demeurant au Grand Bougnat","Le premier est son mari.",[[866,634,1236,627,9],[866,655,1150,650,9]]),
  ('epoux','La défunte',"le vingt six de ce mois, à trois heures du soir, Françoise Cottineau épouse du sieur Louis Rippon, âgée de quarante","Elle a en réalité quarante-six ans.",[[1005,686,1236,681,9],[866,708,1236,702,9],[866,727,1050,723,9]]),
  ('lieu','La maison',"est décédée en sa maison de demeure au Grand Bougnat","",[[905,793,1230,785,9]])],
 apports=[['Lu',"La date, le lieu et le nom du mari."],['Lecture incertaine',"L’âge et le nom du second déclarant."]])

A('deces-de-louis-ripon-1811',"La mort de Louis Ripon",
 "Louis, couvreur, meurt au Grand Bougnat le 11 octobre 1811, quatre ans après Françoise. Son acte est en bas de la page de droite.",[860,520,1310,865],
 [('date','La date',"L’an mil huit cent onze, le onze du mois d’octobre, à deux heures du soir","",[[880,561,1236,561,10],[880,582,1100,582,10]]),
  ('temoin','Les déclarants',"Jean Boubet et Jean Martin, cultivateurs au lieu du Grand Bougnat","",[[878,650,1250,645,10],[878,671,1000,670,10]]),
  ('epoux','Le défunt',"Louis Rippon, couvreur, âgé de soixante ans","Il était né vers 1751.",[[990,731,1270,726,10]]),
  ('lieu','La maison',"est décédé au lieu de la Loge du Grand Bougnat en sa maison","",[[910,806,1270,800,10]])],
 apports=[['Lu',"La date, l’âge, le métier et le lieu."]])

# Lignée Hardy et alliés
A('mariage-hardy-garnier-1812-09-30-nogent-l-artaud',"Le mariage de Louis Germain Hardy et Victoire Garnier",
 "Le 30 septembre 1812, à Nogent-l’Artaud, Louis Germain épouse Victoire. L’acte commence en haut de la page de droite.",[715,110,1290,770],
 [('epoux','Le marié',"Louis Germain Hardy, manouvrier, demeurant en cette commune où il est né le onze janvier mil sept cent quatre vingt onze","",[[822,172,1277,172,11],[822,194,1277,194,11],[822,218,1277,218,11]]),
  ('parent','Ses parents',"fils mineur de défunt Jean Antoine Hardy et de Marie Catherine Mauclère, à présent sa veuve","Son père est mort. Sa mère consent au mariage.",[[822,243,1277,243,11],[822,268,1277,268,11]]),
  ('epoux','La mariée',"Victoire Léocade Garnier […] née à Saulchery le seize février mil sept cent quatre vingt neuf","Elle est majeure, ses parents sont morts.",[[862,321,1277,321,11],[830,344,1277,344,11],[830,367,1000,367,11]]),
  ('parent','Ses parents',"fille majeure des défunts Antoine Garnier et Marie Madeleine Bedel","",[[1000,367,1277,367,11],[830,389,1240,389,11]]),
  ('temoin','Le frère',"de Claude Antoine Hardy, garde port, âgé de trente six ans, frère de l’époux","Un garde-port surveille le port où l’on charge les marchandises sur la rivière.",[[790,719,1278,719,11],[790,744,1150,744,11]])],
 apports=[['Lu',"Les naissances et les parents des deux mariés, et le frère de l’époux."],['Lecture incertaine',"L’année écrite en tête de l’acte."]])

A('naissance-jean-baptiste-hardy-1826',"La naissance de Germain Jean Baptiste Hardy",
 "Il naît le 24 août 1826 au soir, à Nogent-l’Artaud. Son acte, le numéro 67, est sur la page de droite.",[705,320,1370,730],
 [('date','La date',"L’an mil huit cent vingt six le vingt cinq août à sept heures","La date de la déclaration.",[[828,340,1298,338,12]]),
  ('parent','Le père',"est comparu Louis Germain Hardy, âgé de trente six ans, berger","Le père signe.",[[1230,438,1300,436,12],[782,463,1293,459,12]]),
  ('epoux','L’enfant',"né hier à dix heures du soir en sa demeure […] les prénoms de Germain Jean Baptiste","",[[790,510,1300,505,12],[790,557,1300,553,12]]),
  ('parent','La mère',"Victoire Léocade Garnier son épouse, âgée de trente sept ans","",[[790,530,1300,526,12]]),
  ('temoin','Les témoins',"Louis Pierre Garnier, âgé de soixante huit ans, marchand épicier, et Nicolas Médard Darviller, instituteur","Un Garnier, sans doute un parent de la mère.",[[790,600,1300,595,12],[790,622,1300,617,12],[790,643,1300,638,12]])],
 apports=[['Lu',"La date, le métier du père et les âges des parents."]])

A('mariage-bourniche-masson-1845',"Le mariage de Louis Prosper Bourniche et Marie Louise Masson",
 "Le 25 février 1845, à La Chapelle-sur-Chézy. L’acte commence en bas de la page de gauche et continue à droite.",[260,90,1180,800],
 [('date','La date',"le vingt cinq jour du mois de février à trois heures après midi","",[[300,652,665,640,9]]),
  ('epoux','Le marié',"Louis Prosper Constant Bourniche, cultivateur, âgé de vingt deux ans, né à Nogent l’Artaud","",[[385,737,660,722,9],[282,752,666,737,9],[282,766,660,751,9]]),
  ('parent','Ses parents',"fils mineur de François Constant Bourniche, cultivateur, âgé de cinquante et un ans, et de Louise Augustine Adélaïde Fouquet","Ils habitent la Bisgauderie, à Montfaucon.",[[805,176,1180,178,10],[805,198,1180,198,10],[805,217,1180,218,10],[805,236,1180,236,10]]),
  ('epoux','La mariée',"et Marie Louise Joséphine Masson, sans profession, âgée de vingt un ans, née à La Chapelle sur Chézy","",[[1045,262,1180,264,10],[805,283,1180,283,10],[805,302,1180,303,10]]),
  ('parent','Ses parents',"fille majeure de Louis Masson, âgé de cinquante deux ans, cultivateur, et de Marie Henriette Lemoine","",[[805,370,1180,372,10],[805,391,1180,393,10],[805,413,1100,414,10]])],
 apports=[['Lu',"La date, les âges, les naissances et les parents des deux mariés."],['Lecture incertaine',"Le nom de jeune fille de la mère du marié."]])

A('mariage-crapart-camus-1826',"Le mariage de Jean Pierre Crapart et Denise Camus",
 "Le 17 janvier 1826, à Choisy-en-Brie, un charron épouse la fille d’un charron. L’acte est au milieu de la page de gauche.",[260,265,625,580],
 [('date','La date',"L’an mil huit cent vingt six le dix sept janvier, dix heures du matin","",[[272,273,608,272,9]]),
  ('epoux','Le marié',"Jean Pierre Crapart, charron […] âgé de vingt sept ans, né à Choisy le dix nivôse an sept","Le dix nivôse an sept tombe à la fin de décembre 1798.",[[265,309,612,319,9],[265,331,612,342,9],[265,354,455,361,9]]),
  ('parent','Ses parents',"fils majeur de Jacques Antoine Toussaint Crapart, charron à Coffery […] et de Marie Jeanne Camus","Ils ont soixante-trois et soixante-sept ans.",[[455,361,612,368,9],[265,377,612,394,9],[265,400,612,420,9]]),
  ('epoux','La mariée',"et Denise Suzanne Camus […] âgée de dix neuf ans, née à Choisy le sept novembre mil huit cent six","",[[284,478,612,495,9],[265,494,612,511,9]]),
  ('parent','Ses parents',"fille mineure de Jean François Camus, charron […] et de Denise Gabrielle Landrin","Le marié et le beau-père ont le même métier.",[[265,513,612,532,9],[265,552,612,571,9]])],
 apports=[['Lu',"La date, les métiers, les naissances et les parents."],['Lecture incertaine',"Le nom de la mère de la mariée."]],
 mots=[['Charron',"Artisan qui fait les roues et les charrettes."]])

A('mariage-marot-lavechin-1837',"Le mariage d’Amand Marot et Adèle Lavechin",
 "Le 6 juillet 1837, à Nogent-l’Artaud, un berger veuf se remarie. L’acte est sur la page de gauche.",[140,120,710,520],
 [('date','La date',"L’an mil huit cent trente sept, le sixième jour du mois de juillet","",[[272,152,688,146,10]]),
  ('epoux','Le marié',"Amand Apollinaire Marot, âgé de vingt cinq ans, berger […] né le deux mai mil huit cent douze","",[[286,261,706,265,10],[260,281,706,284,10],[260,300,470,303,10]]),
  ('parent','Un premier mariage',"veuf en premières noces de défunte Antoinette Adèle Eugénie Masson, décédée le vingt sept juin mil huit cent trente six","Il a perdu sa première femme un an plus tôt.",[[470,303,706,306,10],[260,321,706,326,10],[260,341,706,345,10]]),
  ('parent','Ses parents',"fils de Claude Ponce Marot […] et de Marie Marguerite Robinet","Ils sont présents.",[[260,366,706,370,10],[260,388,706,391,10]]),
  ('epoux','La mariée',"Adèle Rosalie Lavechin, âgée de vingt six ans […] fille majeure de défunt Louis Thomas Lavechin et de défunte Anne Rosalie Mentel","Ses deux parents sont morts.",[[290,425,706,430,10],[260,447,706,452,10],[260,470,706,475,10],[260,490,706,497,10],[260,508,706,515,10]])],
 apports=[['Lu',"La date, le veuvage, les âges et les parents."],['Lecture incertaine',"L’orthographe des noms propres."]])

# Ancêtres directs, septième génération
A('mariage-desbordes-jomiau-1814',"Le mariage de François Desbordes et Marie Anne Jomiau",
 "Le 21 juin 1814, à Saint-Pierre-le-Bost, ils se marient et reconnaissent leurs deux enfants. L’acte commence en bas de la page de gauche.",[265,55,1365,900],
 [('date','La date',"L’an mil huit cent quatorze et le vingt un juin","",[[275,880,690,882,11]]),
  ('epoux','Le marié',"François Desbordes né au village de Chez, commune de Saint Sauvier, le vingt six mars mil sept cent quatre vingt cinq, journalier","",[[875,76,1352,72,9],[875,94,1352,90,9],[875,112,1000,111,9]]),
  ('parent','Ses parents',"fils majeur des défunts Jean Desbordes […] et de Marie Desmoulins décédée dans la commune de Saint Sauvier le dix huit germinal an onze","Son père est mort à Boussac-Bourg.",[[1000,111,1352,108,9],[875,130,1352,126,9],[875,148,1352,145,9],[875,166,1352,163,9],[875,184,1080,183,9]]),
  ('epoux','La mariée',"et Marie Anne Jomiau née au village de Faugère, commune de Saint Martinien, le quinze février mil sept cent quatre vingt deux, journalière","",[[1080,183,1352,181,9],[875,204,1352,201,9],[875,222,1352,219,9]]),
  ('parent','Ses parents',"fille majeure de défunt Denis Jomiau […] et de Françoise Puret ici présente et consentante","Sa mère vit avec elle.",[[875,260,1352,256,9],[875,278,1352,275,9],[875,296,1352,293,9]]),
  ('epoux','Les enfants reconnus',"il est né d’eux deux enfants […] le garçon de Nicolas et la fille sous celui de Marguerite","Ils sont nés avant le mariage et deviennent légitimes.",[[875,638,1352,634,9],[875,657,1352,653,9],[875,675,1352,671,9],[875,693,1352,689,9],[875,711,1352,707,9]])],
 apports=[['Lu',"Les naissances et les parents des deux mariés, et leurs deux enfants."]])

A('naissance-de-jean-pierre-chaussabel-1825',"La naissance de Jean Pierre Chaussabel",
 "Il naît le 30 janvier 1825 à six heures du matin, au lieu de la Feuille, à Mézilhac.",[150,250,930,1150],
 [('date','La date',"L’an mil huit cent vingt cinq, le trentième du mois de janvier","",[[185,337,860,335,19],[175,378,520,376,19]]),
  ('parent','Le père',"Est comparu Pierre Chaussabel âgé de quarante ans, cultivateur, demeurant au lieu de la Feuille","",[[200,520,620,517,18],[180,555,880,550,18],[180,590,880,583,18]]),
  ('epoux','L’enfant',"un enfant du sexe masculin né le même jour […] les prénoms de Jean Pierre","",[[180,622,800,617,18],[180,662,460,660,18],[180,765,760,758,18]]),
  ('parent','La mère',"de lui, déclarant, et de Françoise Ferratier, son épouse","",[[180,697,520,694,18]]),
  ('temoin','Les témoins',"Pierre Volle âgé de quarante ans […] et Jacques Chaussabel âgé de cinquante ans, cultivateurs à la Feuille","Personne ne sait signer.",[[180,835,700,828,18],[180,868,960,862,18],[380,905,760,900,18],[180,940,860,933,18],[180,975,660,970,18]])],
 apports=[['Lu',"La date, le lieu, les parents et les témoins."]])

A('naissance-de-marianne-chaussabel-1811',"La naissance de Marianne Chaussabel",
 "Marianne naît en novembre 1811, à Mézilhac. Son grand-père maternel est témoin.",[150,240,920,1000],
 [('date','La date',"L’an mil huit cent onze, le neuf jour du mois de novembre","La date de la déclaration.",[[235,323,870,322,19],[235,357,520,356,19]]),
  ('parent','Le père',"Est comparu Jean Pierre Chaussabel âgé de trente ans, cultivateur","L’acte l’appelle Jean Pierre.",[[255,495,700,492,17],[190,530,870,525,17]]),
  ('epoux','L’enfant',"un enfant du sexe féminin né le jour avant […] les prénoms de Marianne","",[[230,590,870,585,17],[230,625,620,622,17],[190,728,780,722,17]]),
  ('parent','La mère',"de lui, déclarant, et de Françoise Ferratier, son épouse","",[[190,662,620,658,17]]),
  ('temoin','Le grand-père',"Étienne Ferratier âgé de soixante ans, maçon, demeurant au lieu du Crouzet","C’est le père de Françoise.",[[250,795,560,791,17],[230,828,910,822,17]])],
 apports=[['Lu',"La date, les parents et le témoin Ferratier."]])

A('naissance-de-marie-chaussabel-1814',"La naissance de Marie Chaussabel",
 "Marie naît en mars 1814, à Mézilhac. Un Ferratier est encore témoin.",[150,230,920,1000],
 [('date','La date',"L’an mil huit cent quatorze, le seize jour du mois de mars","",[[190,308,870,305,19],[180,345,520,343,19]]),
  ('parent','Le père',"Est comparu Jean Pierre Chaussabel âgé de trente deux ans, cultivateur","",[[255,485,720,480,17],[180,520,860,515,17]]),
  ('epoux','L’enfant',"un enfant du sexe féminin né le même jour […] les prénoms de Marie","",[[180,590,870,583,17],[180,625,620,620,17],[180,725,640,720,17]]),
  ('parent','La mère',"de lui, déclarant, et de Françoise Ferratier, son épouse","",[[180,660,620,655,17]]),
  ('temoin','Les témoins',"Étienne Ferratier âgé de trente six ans, cultivateur au Crouzet, et Henri Masson, quarante ans","",[[180,795,520,790,17],[180,830,880,824,17],[380,865,700,861,17]])],
 apports=[['Lu',"La date, les parents et les témoins."],['Lecture incertaine',"Le nom du second témoin."]])

A('deces-de-marie-rapinat-veuve-megret-1816',"La mort de Marie Rapinat",
 "Marie, veuve d’un maçon, meurt à Pommerange en mars 1816. Son acte est en haut de la page de gauche.",[165,120,600,500],
 [('date','La date',"L’an mil huit cent seize, le vingt trois du mois de mars","",[[183,180,545,180,10],[183,200,360,200,10]]),
  ('temoin','Les déclarants',"Jean […] et Jean Nicaud, laboureurs demeurant à Pommerange, âgés de cinquante ans","",[[183,263,560,262,10],[183,283,480,282,10]]),
  ('epoux','La défunte',"Marie Rapinat, veuve de Jean Mégret, maçon, demeurant à Pommerange","L’acte ne dit ni son âge ni ses parents.",[[200,357,560,355,10],[183,377,500,376,10]])],
 apports=[['Lu',"La date, le village et le nom du mari."]])

A('deces-de-jacques-pinet-1820',"La mort de Jacques Pinet",
 "Jacques meurt chez lui, à Agnielles, le 22 mai 1820. Son acte est le premier de la page.",[25,35,1215,480],
 [('date','La date',"L’an mil huit cent vingt et le vingt trois mai","La date de la déclaration.",[[40,62,1180,82,17]]),
  ('temoin','Les voisins',"Jean Joseph Blache âgé de vingt quatre ans […] et Jean Pierre Bermond […] voisins de feu Jacques Pinet","Les deux voisins signent.",[[520,150,1180,168,17],[40,190,1180,218,17],[40,232,840,252,17]]),
  ('epoux','Le défunt',"ledit Jacques Pinet âgé de cinquante six ans, cultivateur de cette commune, y marié","",[[300,290,1140,308,17],[40,322,640,335,17]]),
  ('lieu','La mort',"est décédé le vingt deux mai mil huit cent vingt à sept heures du soir en sa maison située audit Agnielles","",[[640,338,1180,350,17],[40,370,1180,393,17]])],
 apports=[['Lu',"La date, l’heure, l’âge et la maison."]])

A('deces-de-marie-anne-gadiot-1832',"La mort de Marie Anne Gadiot",
 "Marie Anne meurt chez elle, à Vichel-Nanteuil, le 25 juillet 1832. Son acte, le numéro 9, est sur la page de gauche.",[200,250,700,690],
 [('date','La date',"L’an mil huit cent trente deux, le vingt cinquième jour du mois de juillet","",[[335,262,690,262,9],[335,281,520,281,9]]),
  ('epoux','La défunte',"Marie Anne Gadiot âgée de quarante huit ans, épouse de Antoine Lefèvre vivant","",[[430,454,690,453,9],[318,473,690,473,9],[318,492,560,492,9]]),
  ('parent','Ses parents',"fille de défunt Louis Gadiot et de défunte Marianne Chenu","Ses deux parents sont morts à Vichel.",[[450,530,690,529,9],[318,549,690,549,9],[318,568,690,568,9]]),
  ('date','L’heure',"est décédée ce jour […] à deux heures du soir","",[[318,586,690,586,9],[318,605,560,605,9]])],
 apports=[['Lu',"La date, l’âge, le mari et les parents."]])

A('deces-de-silvain-desjobert-1824',"La mort de Silvain Desjobert",
 "Silvain meurt à Puimaury, à Saint-Dizier-les-Domaines, le 19 avril 1824.",[230,240,1130,880],
 [('date','La date',"L’an mil huit cent vingt quatre, le vingtième jour du mois d’avril","La date de la déclaration.",[[360,343,1000,326,18],[380,380,700,370,18]]),
  ('temoin','Les déclarants',"Étienne Brunet, cultivateur au village de Grauvergne, voisin du décédé, et Jean Baugerand, meunier aux Boissières","",[[360,520,1090,483,14],[360,545,1090,508,14],[360,570,1090,535,14]]),
  ('epoux','Le défunt',"le jour d’hier dix neuf […] à neuf heures du matin, Desjobert Silvain, cultivateur, âgé de cinquante huit ans","Le nom s’écrit ici « Dejaubert ».",[[360,612,1090,570,14],[360,650,1090,615,14],[360,700,900,672,14]]),
  ('parent','Sa femme',"époux de Jeanne Maldant","",[[360,690,640,678,14]]),
  ('lieu','La maison',"est décédé en sa maison située au lieu de Puimaury","",[[480,835,900,826,12]])],
 apports=[['Lu',"La date, l’âge, la femme et le lieu."],['Lecture incertaine',"L’orthographe des noms propres."]])

A('bapteme-francois-desbordes-saint-sauvier-1785-10-02',"Le baptême de François Desbordes",
 "François naît et est baptisé le 2 octobre 1785, à Saint-Sauvier. Son acte est au milieu de la page.",[75,530,960,800],
 [('date','La date',"L’an mil sept cent quatre vingt cinq le deux octobre","",[[160,548,940,556,16]]),
  ('epoux','L’enfant',"a été baptisé par moi curé soussigné François, né de ce jour aux Chez de cette paroisse","",[[180,590,920,598,16],[180,625,380,628,16]]),
  ('parent','Les parents',"du légitime mariage de Jean Desbordes, laboureur dudit lieu, et de Marie Desmoulins son épouse","",[[380,628,920,636,16],[180,668,920,676,16]]),
  ('temoin','Le parrain et la marraine',"a été parrain François Desbordes, oncle de l’enfant, et marraine Marie […]","L’enfant porte le prénom de son oncle.",[[200,705,920,715,16],[200,740,920,750,16]])],
 apports=[['Lu',"La date, le village, les parents et le parrain."],['Lecture incertaine',"Le nom de la marraine."]])

A('deces-dantoine-lefevre-1846',"La mort d’Antoine Lefèvre",
 "Antoine meurt à Vichel-Nanteuil le 25 mars 1846, quatorze ans après Marie Anne. Son acte, le numéro 4, est sur la page de droite.",[670,365,1190,670],
 [('date','La date',"L’an mil huit cent quarante six, le vingt cinquième jour du mois de mars, à trois heures de relevée","La date de la déclaration.",[[752,386,1150,370,11],[752,408,950,402,11]]),
  ('epoux','Le défunt',"que Antoine Lefèvre, âgé de soixante quatre ans, manouvrier, domicilié en cette commune","",[[675,576,1180,548,10],[675,596,1000,587,10]]),
  ('parent','Sa femme et ses parents',"veuf de Marie Anne Gadiot […] fils des défunts Louis Lefèvre et de Marie Rose Devillers","",[[790,595,1180,582,10],[675,618,1180,601,10],[675,638,1000,629,10]]),
  ('lieu','La mort',"est décédé en sa demeure ce jourd’hui à sept heures du matin","",[[880,630,1180,620,10],[675,660,900,653,10]])],
 apports=[['Lu',"La date, l’âge, la femme et les parents."],['Lecture incertaine',"Le nom de la mère."]])

A('deces-de-jean-louis-prevost-et-marie-madeleine-lallemand-181',"Deux morts à Latilly, en mai 1810",
 "En moins d’une semaine, Jean Louis Prévost meurt à 41 ans, puis Marie Madeleine Lallemand, la mère de sa femme. Un acte par page.",[300,90,1195,700],
 [('epoux','Jean Louis Prévost',"que Jean Louis Prevost, manouvrier, domicilié en cette commune, âgé de quarante un ans, était décédé ce matin à quatre heures","L’acte est sur la page de gauche, daté du douze mai.",[[305,468,690,459,11],[305,490,690,481,11],[305,509,690,500,11]]),
  ('parent','Ses parents et sa femme',"de Louis Prevost et de Angélique Chenu, et mary de Marie Madeleine Bricoteau","",[[305,531,690,524,11],[305,564,690,557,11],[305,587,600,581,11]]),
  ('epoux','Marie Madeleine Lallemand',"que Marie Madeleine Lallemand, veuve de Louis Bricoteau, était décédée hier dix sept du présent mois à trois heures après midy","L’acte est sur la page de droite, daté du dix-huit mai.",[[760,345,1190,334,11],[760,369,1190,358,11],[760,393,1190,382,11],[760,417,1000,411,11]]),
  ('lieu','Sa naissance',"la dite Marie Madeleine Lallemand née à Cointicourt","",[[760,440,1190,430,11]])],
 apports=[['Lu',"Les deux dates, les âges et les liens de famille."]])

A('deces-marguerite-desbordes-1877',"La mort de Marguerite Desbordes",
 "Marguerite, blanchisseuse, meurt aux Plats, à Nouzerines, le 10 décembre 1877. Son acte est le numéro 7, au milieu de la page.",[40,520,880,945],
 [('date','La date',"L’an mil huit cent soixante-dix-sept, et le dix du mois de décembre","",[[272,541,872,533,12]]),
  ('temoin','Les déclarants',"Jean Desbordes, âgé de cinquante huit ans, cultivateur […] frère à la défunte, et Antoine Floquet, âgé de quarante deux ans, cultivateur […] neveu","Son frère et son neveu.",[[650,601,872,597,11],[250,627,872,617,11],[250,649,872,640,11],[250,671,700,665,11]]),
  ('epoux','La défunte',"que Marguerite Desbordes, veuve en secondes noces de Jean Échégu, née à Saint-Pierre-le-Bost, âgée de soixante-cinq ans, blanchisseuse, domiciliée à Boussac","Elle s’est mariée deux fois.",[[420,710,872,700,11],[260,733,872,723,11],[260,756,872,748,11],[260,779,600,775,11]]),
  ('parent','Ses parents',"fille de feu François Desbordes et de feue Marie Jomiau","Elle est née avant leur mariage, qui l’a reconnue en 1814.",[[560,779,872,773,11],[260,802,560,800,11]])],
 apports=[['Lu',"La date, le métier, les deux mariages et les parents."]])

A('naissance-dune-seconde-marie-chaussabel-1817',"La naissance d’une seconde Marie Chaussabel",
 "En janvier 1817, une autre fille de Pierre et Françoise reçoit le prénom de Marie.",[150,260,860,940],
 [('date','La date',"L’an mil huit cent dix sept, le trente du mois de janvier","La date de la déclaration.",[[235,290,730,284,19],[165,325,420,323,19]]),
  ('parent','Le père',"Est comparu Pierre Chaussabel, âgé de trente six ans, cultivateur, demeurant au lieu de la Feuille","",[[180,460,640,454,17],[160,495,780,487,17],[160,528,790,520,17]]),
  ('epoux','L’enfant',"un enfant du sexe féminin né le jour précédent […] les prénoms de Marie","",[[160,562,780,555,17],[160,595,600,590,17],[160,693,680,687,17]]),
  ('parent','La mère',"de lui, déclarant, et de Françoise Ferratier, son épouse","",[[160,628,560,623,17]]),
  ('temoin','Les témoins',"Jean Louis Vialle, âgé de soixante quinze ans, et Louis Chaussabel, vingt cinq ans, cultivateurs","Le premier signe.",[[175,765,750,757,17],[160,832,780,825,17],[160,865,500,862,17]])],
 apports=[['Lu',"La date, les parents et les témoins."]])

A('naissance-nicolas-desbordes-fils-de-charlotte-jomiau-saint-sauvier-1810-10-10',"La naissance de Nicolas Desbordes",
 "En octobre 1810, à Saint-Sauvier, François Desbordes se déclare le père d’un garçon né hors mariage. C’est l’acte numéro 36.",[60,485,960,1250],
 [('date','La date',"le onze octobre mil huit cent dix à une heure après midy","La date de la déclaration.",[[260,508,900,503,13]]),
  ('parent','Le père',"est comparu François Desbordes, domestique à la Prugne, commune de Saint Pierre le Bost","",[[250,600,900,593,13],[260,625,900,618,13]]),
  ('parent','La mère',"que hier soir […] Charlotte Jomiau, fille à défunt Denis et à Marie Redon, s’est accouchée","L’acte la nomme Charlotte. En 1814, Marie Anne Jomiau reconnaît Nicolas : c’est la même femme, avec le même compagnon et le même père, Denis, mort en 1807. L’acte de 1814 lui donne pourtant une autre mère, Françoise Puret : Marie Redon reste donc probable.",[[260,762,930,752,13],[260,790,930,780,13],[260,815,900,808,13]]),
  ('epoux','L’enfant',"d’un enfant de sexe masculin […] vouloir donner le prénom de Nicolas","",[[260,839,900,832,13],[65,955,245,955,13],[65,985,245,985,13],[65,1015,245,1015,13]]),
  ('parent','La reconnaissance',"dont lui François Desbordes s’est déclaré en présence des susdits deux témoins être le père","",[[260,865,900,858,13],[260,893,900,888,13]])],
 apports=[['Lu',"La date, le père et la reconnaissance."],['À vérifier',"Le prénom et la mère de la maman, qui ne collent pas avec le mariage de 1814."]])

# Ancêtres directs, septième génération et au-delà (suite)
A('bapteme-anne-lacoste-1733',"Le baptême d’Anne Lacoste",
 "Anne est baptisée le 26 juillet 1733 à Saint-Dizier. Son acte est le dernier de la page.",[55,1185,1015,1325],
 [('date','La date',"Le 26 juillet de l’an 1733","",[[65,1217,1000,1203,13]]),
  ('epoux','L’enfant',"a été baptisée Anne de La Coste","Le curé écrit son nom en deux mots.",[[65,1243,560,1236,12]]),
  ('parent','Ses parents',"fille de Sylvain et de Barbe Panieux, ses père et mère, du village de la […]","Le nom du village se lit mal.",[[560,1236,990,1231,12],[65,1267,450,1262,12]]),
  ('temoin','Le parrain et la marraine',"son parrain Pierre La Coste, sa marraine Anne […], qui n’ont su signer","",[[450,1262,990,1256,12],[65,1290,420,1286,12]])],
 apports=[['Lu',"La date, les parents et le parrain."],['Lecture incertaine',"Le village et le nom de la marraine."]])

A('bapteme-dangelique-chenu-1744',"Le baptême d’Angélique Chenu",
 "Angélique naît et est baptisée le 23 mars 1744 à Brécy. Son acte est en bas de la page de droite.",[735,615,1240,748],
 [('date','La date',"Le vingt trois mars 1744 est née et a été baptisée","",[[760,638,1225,620,10]]),
  ('parent','Ses parents',"une fille du légitime mariage de Jacques Chenu, manouvrier de cette paroisse, et de Marie Anne Huot","Le curé écrit « Huyot ».",[[755,660,1225,640,10],[755,680,905,674,10]]),
  ('epoux','Son prénom',"à laquelle a été imposé le nom d’Angélique","",[[905,674,1140,665,10]]),
  ('temoin','Le parrain et la marraine',"la marraine Angélique Watrel […] ont déclaré ne savoir signer, ainsi que le père","Le père ne sait pas signer.",[[755,702,1220,684,10],[755,723,1150,711,10]])],
 apports=[['Lu',"La date, les parents et la marraine."]],
 mots=[['Manouvrier',"Ouvrier payé à la journée."]])

A('bapteme-de-jean-hippolyte-crouzet-1789',"Le baptême de Jean Hippolyte Crouzet",
 "Jean Hippolyte naît et est baptisé le 20 avril 1789 à Saint-Laurent-d’Olt. Son acte est le premier de la page.",[140,40,950,235],
 [('epoux','L’enfant',"Jean Hippolyte Crouzet, fils légitime","",[[165,80,560,73,15]]),
  ('parent','Ses parents',"de Pierre, maçon, et de Marie Jeanne Veyssade, mariés à Saint-Laurent","La mère est ici « Veyssade » ; on écrit aussi Vayssade.",[[560,73,910,66,15],[150,114,700,102,15]]),
  ('date','La date',"est né et a été baptisé le vingt avril mil sept cent quatre vingt neuf","Moins de trois mois avant la prise de la Bastille.",[[700,102,920,97,15],[150,147,800,133,15]]),
  ('temoin','Le parrain et la marraine',"parrain Hippolyte Guérin, fils, soussigné, et la marraine Marie Jeanne Crouzet qui n’a su signer","Le parrain signe.",[[150,180,900,167,15],[150,212,700,200,15]])],
 apports=[['Lu',"La date, les parents, le métier du père et les parrains."]])

A('bapteme-de-jean-louis-gadiot-1746',"Le baptême de Jean Louis Gadiot, un jumeau",
 "Jean Louis naît le 8 juillet 1746, avec une sœur jumelle, Anne Louise. Leurs deux actes se suivent en haut de la page de droite.",[690,85,1215,335],
 [('epoux','Le jumeau',"Jean Louis, fils jumeau de Louis Gadiot et d’Anne Gaudichon sa femme","",[[705,117,1175,108,14],[705,148,880,145,14]]),
  ('date','La date',"naquit le huit juillet mil sept cent quarante six et fut baptisé le même jour","",[[880,145,1180,138,14],[705,179,1140,171,14]]),
  ('temoin','Le parrain et la marraine',"a eu pour parrain Jean Pelletier et pour marraine Anne Lotret","",[[705,207,1040,201,13]]),
  ('parent','La jumelle',"Anne Louise, fille jumelle de Louis Gadiot et d’Anne Gaudichon","Elle est baptisée le même jour.",[[705,268,1200,255,13],[705,290,1200,278,13],[705,312,1180,301,13]])],
 apports=[['Lu',"La date, les parents et la sœur jumelle."]])

A('bapteme-isidore-caplier-iwuy-1761-01-09',"Le baptême d’Isidore Caplier",
 "Isidore est baptisé à Iwuy le 9 janvier 1761. Son acte est au milieu de la page.",[180,470,915,820],
 [('date','La date',"L’an mil sept cent soixante et un le neuf janvier","",[[195,512,870,486,16]]),
  ('epoux','L’enfant',"fut baptisé Isidore Caplier","",[[195,545,530,532,16]]),
  ('parent','Ses parents',"fils de Dominique, tonnelier de son métier, et de Marie Anne Josèphe Jacquemart son épouse légitime","Le père fabrique des tonneaux.",[[530,532,900,518,16],[195,580,880,552,16],[195,613,520,600,16]]),
  ('temoin','Le parrain et la marraine',"le parrain fut Pierre Louis Jacquemart, jeune homme de la paroisse de Crèvecœur résidant en cette paroisse","Le parrain porte le nom de la mère. Le père est absent.",[[520,600,900,587,16],[195,647,880,620,16],[195,680,870,655,16],[195,715,850,690,16]]),
  ('temoin','La signature du parrain',"Pierre Louis Jacquemart","",[[225,802,460,795,16]])],
 apports=[['Lu',"La date, les parents, le métier du père et le parrain."]],
 mots=[['Tonnelier',"Artisan qui fabrique des tonneaux."]])

A('deces-de-louis-gadiot-1802',"La mort de Jean Louis Gadiot",
 "Jardinier à Nanteuil-sur-Ourcq, il meurt en mars 1802. Son acte est en bas de la page de gauche.",[185,355,690,700],
 [('date','La date',"Du vingt huit jour du mois de ventôse l’an dix","C’est le 19 mars 1802.",[[270,366,675,366,12]]),
  ('epoux','Le défunt',"Louis Gadiot, jardinier en cette commune, époux de Marianne Ribert","« Jean » est ajouté en marge. Sa femme n’est plus Marie Jeanne Chenu : il s’est sans doute remarié.",[[300,395,680,395,11],[245,416,680,416,11],[245,436,690,436,11],[195,402,262,402,12]]),
  ('date','L’heure du décès',"décédé le vingt sept ventôse à neuf heures du soir","",[[265,458,660,456,11]]),
  ('parent','Son âge et ses parents',"âgé de cinquante trois ans […] né à Nanteuil-sur-Ourcq, fils de Louis Gadiot et de Anne Françoise Godichon","Né en 1746, il avait en réalité 55 ans.",[[265,477,680,477,11],[245,497,560,497,11],[265,522,680,520,11],[245,542,380,540,11]]),
  ('temoin','Les témoins',"Laplante Antoine, charron […] et Joseph Tanart, manouvrier","",[[265,562,680,562,11],[265,581,600,581,11],[265,615,680,615,11],[265,628,680,628,11]])],
 apports=[['Lu',"La date, le métier, la femme et les parents."],['Recoupé',"C’est le jumeau baptisé en 1746 : mêmes parents."]],
 mots=[['Ventôse',"Mois du calendrier républicain, de février à mars."],['Charron',"Artisan qui fabrique des roues et des charrettes."]])

A('deces-de-pierre-crouzet-1816',"La chute de Pierre Crouzet",
 "Pierre meurt le 20 mai 1816, après une chute. Toute la page est son acte.",[150,60,1300,580],
 [('date','La date',"L’an mil huit cent seize et le vingt du mois de mai","La déclaration est faite à quatre heures du soir.",[[360,90,1240,90,18],[320,122,760,122,18]]),
  ('temoin','Les déclarants',"Jacques et François Crouzet, père et fils, maçons, habitants du lieu de Saint-Laurent","Toute une famille de maçons.",[[490,291,1280,291,19],[310,330,840,330,19]]),
  ('epoux','Le défunt',"Pierre Crouzet leur frère, marié, âgé d’environ quarante huit ans","Il est mort à six heures du matin.",[[700,442,1230,442,18],[320,478,760,478,18]]),
  ('lieu','La chute',"est décédé à la suite d’une chute au village de Capjalac","L’acte ne dit pas d’où il est tombé.",[[500,538,1170,538,19]])],
 apports=[['Lu',"La date, l’âge, le métier de la famille et la cause de la mort."],['Lecture incertaine',"Le nom du village."]])

A('mariage-de-louis-gadiot-et-marie-jeanne-chenu-1783',"Le mariage de Jean Louis Gadiot et Marie Jeanne Chenu",
 "Ils se marient le 30 avril 1783. L’acte est en bas de la page de droite.",[695,372,1280,855],
 [('date','La date',"L’an mil sept cent quatre vingt trois le trente d’avril","",[[760,391,1240,380,10]]),
  ('epoux','Le marié',"Jean Louis Godiot, fils majeur des défunts Louis Godiot, vivant manouvrier, et Anne Françoise Godichon, de la paroisse de Nanteuil-sur-Ourcq","Ses deux parents sont morts.",[[700,432,1240,414,10],[700,453,1200,437,10]]),
  ('epoux','La mariée',"Marie Jeanne Chenu, fille majeure de Pierre Chenu, maréchal, et de Marie Louise Desprez, de cette paroisse","Son père est maréchal-ferrant.",[[700,473,1240,456,10],[700,496,1230,477,10]]),
  ('date','Les bans',"le treize, le vingt et le vingt sept du présent mois","Aucune opposition.",[[700,538,1240,520,10],[700,560,900,552,10]]),
  ('temoin','Les proches',"du consentement dudit Pierre Chenu, de Nicolas Godiot frère de l’époux […] de François Touzé […] cousin de l’époux","Nicolas est le frère du marié.",[[700,708,1235,688,10],[700,728,1240,708,10],[700,750,1230,732,10]]),
  ('temoin','Les signatures',"P. Chenu, François Touze, Nicolas Gadiot","",[[700,796,1110,786,14]])],
 apports=[['Lu',"La date, les parents des deux mariés et le métier du père de la mariée."]],
 mots=[['Maréchal',"Maréchal-ferrant : il ferre les chevaux."]])

M67,_a,_b=montage('Mariage-Prevost-Chenu-1767-montage.jpg',[(SI+'mariage-de-louis-prevost-et-angelique-chenu-1767-1.jpg',(887,546,1594,964)),(SI+'mariage-de-louis-prevost-et-angelique-chenu-1767-2.jpg',(238,71,864,733))])
A('mariage-de-louis-prevost-et-angelique-chenu-1767',"Le mariage de Louis Prévost et Angélique Chenu",
 "Le 3 novembre 1767, à Brécy, Louis, déjà veuf, épouse Angélique. L’acte commence en bas d’une page et finit sur la suivante : les deux morceaux sont mis bout à bout.",[0,0,905,1400],
 [('date','La date',"L’an mil sept cent soixante et sept le mardi trois novembre","",[[195,22,895,18,16]]),
  ('epoux','Le marié',"se sont épousés Louis Prévost, manouvrier, veuf en premières noces de Marie Antoinette Boivin, de la paroisse de Nanteuil-sur-Ourcq","Il a déjà été marié.",[[195,492,840,478,16],[170,602,800,578,16],[170,636,470,628,16]]),
  ('epoux','La mariée',"Angélique Chenu, fille mineure","Elle n’a pas encore l’âge de se marier sans accord.",[[470,628,830,616,16],[150,676,300,672,16]]),
  ('parent','Ses parents',"de feu Jacques Chenu, vivant manouvrier, et de défunte Marie Anne Huot","Ses deux parents sont morts.",[[300,672,810,650,16],[170,718,790,692,16]]),
  ('temoin','Son oncle',"Nicolas Huot, manouvrier, oncle et curateur de l’épouse","Orpheline et mineure, elle a un curateur : le frère de sa mère, sans doute.",[[150,1090,760,1068,16],[150,1122,300,1118,16]]),
  ('temoin','Les marques des mariés',"ont déclaré ne savoir signer et ont fait leur marque","Chacun trace une croix.",[[240,1215,450,1305],[450,1200,620,1290]])],
 apports=[['Lu',"La date, le veuvage, les parents d’Angélique et son oncle."]],
 mots=[['Curateur',"Adulte chargé de veiller sur un mineur orphelin."]],
 aide="Les deux pages entières sont dans « Actes ».",f=M67)

M13,_a,_b=montage('Deces-Bricoteau-1813-montage.jpg',[(SI+'deces-de-marie-madeleine-bricoteau-1813-1.jpg',(0,333,822,662)),(SI+'deces-de-marie-madeleine-bricoteau-1813-2.jpg',(390,95,1200,740))])
A('deces-de-marie-madeleine-bricoteau-1813',"La mort de Marie Madeleine Bricoteau",
 "Marie Madeleine meurt le 5 août 1813. L’acte commence en bas d’une page et finit sur la suivante : les deux morceaux sont mis bout à bout.",[0,0,1165,1400],
 [('date','La date',"L’an mil huit cent treize le cinq août dix heures du matin","La déclaration à la mairie de Latilly.",[[170,45,1160,35,26],[170,100,1060,92,26]]),
  ('temoin','Son fils et son frère',"Jean Louis Prévost, manouvrier […] vingt un ans, fils de la décédée, et Jean Louis Bricoteau, trente trois ans, frère","",[[170,345,1140,335,26],[170,402,1140,394,26],[230,535,1140,520,26],[230,590,1140,578,26],[230,700,1140,688,26]]),
  ('epoux','La défunte',"Marie Madeleine Bricoteau est décédée ce matin à huit heures à son domicile […] à l’âge de quarante quatre ans","",[[230,757,1140,745,26],[230,815,1140,802,26],[230,868,1140,858,26],[230,920,300,920,24]]),
  ('parent','Ses parents et son mari',"de Louis Bricoteau et Marie Madeleine Lallemand, et veuve de Jean Louis Prévost","",[[230,982,1140,970,26],[230,1037,1140,1025,26],[230,1092,420,1090,26]])],
 apports=[['Lu',"La date, l’âge, les parents et le mari."]],
 aide="Les deux pages entières sont dans « Actes ».",f=M13)

A('mariage-de-jean-pierre-chaussabel-1852',"Le mariage de Jean Pierre Chaussabel et Rosalie Liganesche",
 "À Aubenas, le 26 octobre 1852, un cordonnier de Mézilhac épouse une jeune femme de dix-sept ans. Voici la première page.",[0,90,920,1300],
 [('date','La date',"L’an mil huit cent cinquante-deux, le vingt-six du mois d’octobre, à huit heures du soir","",[[190,308,800,322,15],[190,345,760,345,15]]),
  ('epoux','Le marié',"Jean Pierre Chaussabel, âgé de vingt-sept ans, cordonnier, natif de Mézilhac, domicilié à Aubenas","",[[175,490,880,482,14],[175,518,860,514,14],[175,545,860,540,14]]),
  ('parent','Ses parents',"fils majeur de feu Pierre Chaussabel et de Françoise Ferratier, ménagère, à Mézilhac","Sa mère est là et consent.",[[175,575,860,570,14],[175,625,700,622,14],[175,690,700,688,14]]),
  ('epoux','La mariée',"Rosalie Liganesche, âgée de dix-sept ans, sans profession, native d’Aubenas","",[[200,925,850,915,14],[175,950,860,940,14],[175,976,860,968,14]]),
  ('parent','Orpheline',"fille mineure de feu Henri Liganesche et de feue Jeanne Charre","Ses deux parents sont morts. Un conseil de famille donne son accord.",[[175,1000,800,995,14],[175,1052,600,1050,14],[175,1108,860,1098,14]])],
 apports=[['Lu',"La date, les âges, les métiers et les parents."],['Lecture incertaine',"Le nom de la mère de Rosalie."]],
 mots=[['Conseil de famille',"Réunion de parents ou d’amis qui décide pour un mineur orphelin."]])

A('bapteme-de-joseph-crouzet-1790',"Le baptême de Joseph Crouzet",
 "Joseph est baptisé le 1er décembre 1790 à Saint-Laurent-d’Olt. Son acte est le troisième de la page.",[105,575,905,765],
 [('epoux','L’enfant',"Joseph Crouzet, fils légitime","",[[128,600,480,595,15]]),
  ('parent','Ses parents',"de Pierre, tisserand, et de Marie Jeanne Veyssade, mariés à Saint-Laurent","En 1789, le père est dit maçon.",[[480,595,880,590,15],[128,640,560,634,15]]),
  ('date','La date',"est né et a été baptisé le premier décembre mil sept cent quatre vingt dix","",[[560,634,880,630,15],[128,678,560,674,15]]),
  ('temoin','Le parrain et la marraine',"parrain Jacques Crouzet et la marraine Marianne Veyssade, qui n’ont su signer","Un membre de chaque famille.",[[560,674,880,668,15],[128,715,880,706,15]])],
 apports=[['Lu',"La date, les parents et les parrains."]])

A('bapteme-etienne-ferratier-1775',"Le baptême d’Étienne Ferratier",
 "Étienne naît le 23 avril 1775 au Crouzet, à Mézilhac. Son acte est le dernier de la page.",[135,935,945,1110],
 [('date','La date',"L’an mil sept cent soixante quinze et le vingt troisième avril est né","",[[235,962,915,948,11]]),
  ('epoux','L’enfant',"et baptisé le vingt quatre Étienne Ferratier","",[[235,990,560,978,11]]),
  ('parent','Ses parents',"fils légitime d’Étienne et de Françoise Fenouil, habitants au Crouzet, paroisse de Mézilhac","",[[560,978,920,966,11],[235,1018,920,994,11]]),
  ('temoin','Le parrain et la marraine',"son parrain Bernard Lefort et sa marraine Catherine Duplan","Personne ne sait signer.",[[235,1043,920,1022,11],[235,1070,920,1048,11]])],
 apports=[['Lu',"La date, les parents et le hameau."],['Lecture incertaine',"Le nom du parrain."]])

A('bapteme-leonard-jomiau-treignat-1782-05-02',"Le baptême de Léonard Jomiau",
 "Léonard est baptisé en mai 1782 à Treignat. Le curé écrit « Jaumaud ».",[170,910,1015,1175],
 [('date','La date',"L’an mil sept cent quatre vingt deux et le deux may","",[[190,945,1000,922,18]]),
  ('epoux','L’enfant',"a été baptisé Léonard Jaumaud, né d’hier, fils légitime","",[[190,990,1005,965,18]]),
  ('parent','Ses parents',"de Denis Jaumaud, journalier au Ginet, et de Marie Redon son épouse","La famille s’écrira ensuite Jomiau.",[[190,1032,1005,1008,18],[190,1075,440,1068,18]]),
  ('temoin','Le parrain et la marraine',"parrain Léonard Debreuil, marraine Marie Palaud, qui ne savent signer","",[[440,1070,900,1050,18],[190,1118,900,1095,18],[190,1160,550,1148,18]])],
 apports=[['Lu',"La date, les parents et le hameau."]],
 mots=[['Journalier',"Ouvrier payé à la journée."]])

A('bapteme-marianne-chaussabel-1780',"Le baptême de Marianne Chaussabel",
 "Marianne naît le 4 novembre 1780 à Mézilhac. Son acte est au milieu de la page.",[150,430,1285,755],
 [('date','La date',"L’an mil sept cent quatre vingt et le quatrième novembre est née","",[[270,470,1265,442,19]]),
  ('epoux','L’enfant',"et baptisée le six Marianne Chaussebel, fille","",[[270,510,1240,485,19]]),
  ('parent','Ses parents',"légitime de Pierre et de Françoise Peyronnet, habitants au mas du Sarailler, paroisse de Mézilhac","",[[270,557,1245,525,19],[270,602,740,586,19]]),
  ('temoin','Le parrain et la marraine',"son parrain Antoine Peyronnet, sa marraine Jeanne Chaussebel","Un membre de chaque famille.",[[740,586,1245,572,19],[270,648,1245,620,19]])],
 apports=[['Lu',"La date, les parents et le hameau."]])

A('bapteme-marie-desmoulins-saint-palais-1762-03-21',"Le baptême de Marie Desmoulins",
 "Marie est baptisée le 21 mars 1762 à Saint-Palais. Son acte est le quatrième de la page.",[100,870,960,1055],
 [('date','La date',"L’an mil sept cent soixante deux et le vingt un mars","",[[135,890,950,892,12]]),
  ('epoux','L’enfant',"a été baptisée […] Marie, née d’hier environ dix heures du soir","",[[135,914,950,916,12]]),
  ('parent','Ses parents',"du légitime mariage de Blaise Desmoulins et de Jeanne Lafaye son épouse, tisserands aux Bruges","",[[135,940,950,942,12],[135,965,620,966,12]]),
  ('temoin','Le parrain',"a été parrain Blaise Sartin, laboureur","",[[620,966,950,968,12],[135,990,500,992,12]])],
 apports=[['Lu',"La date, les parents et leur métier."],['Lecture incertaine',"Le nom du village."]])

A('bapteme-marie-jeanne-vayssade-les-hermaux-1763-07-18',"Le baptême de Marie Jeanne Vayssade",
 "Marie Jeanne naît aux Hermaux, en Lozère, le 18 juillet 1763. Son acte est le premier de la page.",[70,75,975,305],
 [('epoux','L’enfant',"Marie Jeanne Vayssade, fille","",[[85,98,560,112,14]]),
  ('parent','Ses parents',"à Jean et à Suzanne Almié, du lieu des Hermaux","",[[560,112,940,122,14],[85,122,560,132,14]]),
  ('date','La date',"est née et baptisée le dix huitième juillet mil sept cent soixante trois","",[[560,132,960,148,14],[85,154,950,176,14]]),
  ('temoin','Le parrain et la marraine',"parrain Joseph Vayssade, marraine Marie Jeanne Deltour","Elle reçoit le prénom de sa marraine.",[[85,188,960,215,14],[85,222,960,248,14]])],
 apports=[['Lu',"La date, les parents et les parrains."]])

A('bapteme-marie-louise-meresse-iwuy-1763-10-29',"Le baptême de Marie Louise Méresse",
 "Marie Louise naît et est baptisée à Iwuy le 29 octobre 1763. Son acte est en haut de la page.",[170,130,690,420],
 [('date','La date',"L’an mil sept cent soixante trois le vingt neuf octobre","",[[195,150,620,156,10],[195,170,460,174,10]]),
  ('epoux','L’enfant',"fut baptisée Marie Louise Méresse, née aujourd’hui sur les cinq heures du matin","",[[460,174,640,176,10],[195,190,640,196,10],[195,212,300,214,10]]),
  ('parent','Ses parents',"fille de Pierre Martin, mulquinier de son métier, et de Jeanne Françoise Lenglet","Le père tisse des toiles fines.",[[300,214,640,216,10],[195,233,640,238,10]]),
  ('temoin','Le parrain et la marraine',"parrain Louis Joseph Guidez, marraine Scolastique Lenglet","Seul le parrain sait signer.",[[195,297,640,303,10],[195,319,640,323,10],[195,395,480,398,12]])],
 apports=[['Lu',"La date, les parents et le métier du père."]],
 mots=[['Mulquinier',"Tisserand de toiles fines de lin."]])

A('bapteme-nicolas-desbordes-saint-sauvier-1787-05-03',"Le baptême de Nicolas Desbordes",
 "Nicolas naît le 3 mai 1787 à Saint-Sauvier. Le curé écrit « Laborde ».",[40,680,1065,880],
 [('date','La date',"L’an mil sept cent quatre vingt sept le trois mai a été baptisé","",[[155,710,1040,698,13]]),
  ('epoux','L’enfant',"Nicolas, né de ce jour","",[[155,738,760,730,13]]),
  ('parent','Ses parents',"du légitime mariage de Jean Laborde, laboureur, et de Marie Desmoulins son épouse","C’est la famille Desbordes, mariée en 1784.",[[155,768,1030,756,13],[155,797,420,794,13]]),
  ('temoin','Le parrain et la marraine',"a été parrain […] Nicolas de Méritroux, et marraine Marie Gaudros","Le père est absent.",[[420,794,1030,784,13],[155,826,900,818,13]])],
 apports=[['Lu',"La date, les parents et les parrains."],['Lecture incertaine',"Les noms du parrain et de la marraine."]])

A('deces-de-jean-aldebert-1815',"La mort de Jean Aldebert",
 "Jean meurt chez lui, au village, le 3 janvier 1815. Son acte ouvre le registre de l’année.",[505,545,1040,830],
 [('date','La date',"L’an mil huit cent quinze, le troisième du mois de janvier","La déclaration est faite à une heure du soir.",[[515,562,1000,562,10],[515,581,760,581,10]]),
  ('temoin','Les déclarants',"Jean Pierre et François Cayrac, frères, cultivateurs","Des voisins.",[[640,665,1015,660,11],[515,697,830,695,11]]),
  ('epoux','Le défunt',"Jean Aldebert […] mari de Marie […] âgé d’environ quarante huit ans","",[[640,746,1010,742,10],[515,765,1000,760,10]]),
  ('date','L’heure du décès',"le trois janvier à quatre heures du matin […] est décédé dans sa maison","",[[640,728,1000,724,9],[515,747,640,747,9],[515,800,900,795,11]])],
 apports=[['Lu',"La date, l’âge et le mariage."],['Lecture incertaine',"Les noms des déclarants et de l’épouse."]])

A('deces-de-louis-prevost-1803',"La mort de Louis Prévost",
 "Louis, manouvrier, meurt à Nanteuil-sur-Ourcq le 9 floréal de l’an XI, en avril 1803. Son acte est sur la page de gauche.",[325,360,730,660],
 [('date','La date',"Du dixième jour du mois de floréal l’an onze","",[[335,373,700,371,11]]),
  ('epoux','Le défunt',"Louis Prévost, manouvrier, demeurant à Nanteuil-sur-Ourcq","",[[335,398,700,394,11],[335,418,690,414,11]]),
  ('date','L’heure du décès',"décédé le neuf floréal à six heures du matin","",[[335,456,705,452,11]]),
  ('parent','Son âge',"âgé de soixante douze ans","Il est né à Billy, près de l’Ourcq.",[[430,475,720,471,11],[335,490,560,488,11]]),
  ('temoin','Les déclarants',"Laplante, charron […] et Jean Louis Prévost, manouvrier à Latilly, âgé de trente quatre ans","Jean Louis est sans doute son fils.",[[335,548,700,544,11],[335,588,700,584,11],[335,606,700,602,11]])],
 apports=[['Lu',"La date, l’âge et le métier."],['Déduit',"Le lien avec Jean Louis Prévost."]],
 mots=[['Floréal',"Mois du calendrier républicain, d’avril à mai."]])

A('deces-de-marie-jeanne-chenu-femme-gadiot-1786',"La mort de Marie Jeanne Chenu",
 "Elle meurt en juillet 1786, trois ans après son mariage, à trente-neuf ans. Son acte est le premier de la page de gauche.",[240,80,700,330],
 [('date','La date',"L’an mil sept cent quatre vingt six le vingt neuf juillet","La date de l’enterrement.",[[250,98,690,96,10],[250,120,330,120,10]]),
  ('epoux','La défunte',"le corps de Marie Jeanne Chenu, âgée de trente neuf ans environ, décédée d’hier","",[[330,120,690,117,10],[250,141,690,138,10]]),
  ('epoux','Son mari',"épouse de Jean Louis Gadiot, jardinier","Resté veuf, il se remariera.",[[250,163,690,160,10]]),
  ('temoin','Les présents',"en présence de son mari, de Jacques Gadiot, du clerc de cette paroisse et de celui de Vichel","",[[250,206,690,204,10],[250,228,690,226,10],[250,250,690,248,10],[250,270,690,268,10]])],
 apports=[['Lu',"La date, l’âge, le mari et le métier."]])

A('deces-denis-jomiau-saint-sauvier-1807-04-06',"La mort de Denis Jomiau",
 "Denis meurt à Saint-Sauvier en avril 1807. C’est son fils Léonard qui le déclare. Son acte est le numéro 11.",[150,170,930,440],
 [('date','La date',"le six avril mil huit cent sept à cinq heures du soir","",[[365,196,910,188,11]]),
  ('temoin','Son fils',"est comparu Léonard Jomiau, colon au Chezeau, assisté d’Antoine et Laurent Redon","Les Redon sont la famille de sa mère.",[[365,282,915,274,11],[365,310,915,302,11],[365,338,600,336,11]]),
  ('epoux','Le défunt',"Denis Jomiau son père, âgé de soixante dix ans, est décédé ce matin dans sa maison","",[[600,336,915,330,11],[365,366,915,360,11],[365,394,700,390,11]])],
 apports=[['Lu',"La date, l’âge et le fils."],['Déduit',"Les Redon seraient les parents de Marie Redon, sa femme."]],
 mots=[['Colon',"Paysan qui cultive la terre d’un autre contre une part de la récolte."]])

A('deces-detienne-ferratier-1816',"La mort d’Étienne Ferratier",
 "Étienne meurt au Crouzet, à Mézilhac, le 5 mai 1816. Toute la page est son acte.",[60,330,910,960],
 [('date','La date',"L’an mil huit cent seize, le six du mois de mai","La date de la déclaration.",[[175,352,660,340,18],[175,388,360,386,16]]),
  ('temoin','Les voisins',"Louis Vialle, demeurant au Crouzet, sabotier, et Jacques Faure, cultivateur","",[[175,526,470,522,16],[175,555,760,551,16],[175,628,720,623,16]]),
  ('epoux','Le défunt',"Étienne Feratier, âgé de soixante dix ans, cultivateur, demeurant au Crouzet","Le nom s’écrit aussi Ferratier.",[[450,730,700,728,18],[380,764,740,760,16],[175,800,700,795,18]]),
  ('date','L’heure du décès',"est décédé le cinq du mois de mai à six heures du matin en sa maison","",[[175,905,700,900,18],[175,942,900,935,18]])],
 apports=[['Lu',"La date, l’âge, le hameau et les voisins."]],
 mots=[['Sabotier',"Artisan qui fait des sabots."]])

A('deces-jean-desbordes-1806',"La mort de Jean Desbordes",
 "Jean meurt à la Léchère, à Boussac-Bourg, en mars 1806. Son acte est le numéro 21, en bas de la page.",[45,745,790,1115],
 [('date','La date',"mil huit cent six, le dix neuvième jour du mois de mars","",[[215,765,740,765,14],[215,797,460,797,14]]),
  ('temoin','Les déclarants',"[…] propriétaires au lieu de la Léchère","Des voisins.",[[215,877,760,877,14],[215,905,600,905,14]]),
  ('epoux','Le défunt',"Jean Desbordes, cultivateur, demeurant à la Léchère, âgé de quarante trois ans","Il est mort le 17 mars à une heure du matin.",[[215,966,760,962,14],[215,1000,760,998,14],[215,1032,470,1032,14]]),
  ('parent','Sa dernière femme',"époux en dernières noces de Gabrielle Mayet","Il avait été marié à Marie Desmoulins.",[[470,1032,760,1030,14],[215,1065,560,1065,14]])],
 apports=[['Lu',"La date, l’âge et la dernière épouse."],['Recoupé',"Marie Desmoulins est morte en 1803."]])

A('deces-marie-desmoulins-saint-sauvier-1803-04-07',"La mort de Marie Desmoulins",
 "Marie meurt au Chezeau, à Saint-Sauvier, en avril 1803. Son acte est le troisième de la page.",[125,995,985,1260],
 [('date','La date',"aujourd’hui dix huitième jour du mois de germinal an onze","C’est le 8 avril 1803.",[[140,1014,975,1004,13]]),
  ('epoux','La défunte',"Marie Demoulin, décédée d’hier à six heures du soir, âgée de quarante ans","",[[200,1045,960,1036,13],[140,1075,600,1070,13]]),
  ('parent','Son mari',"épouse de Jean Desborde, laboureur au Chezeau de cette commune, native de Saint-Palais","",[[600,1070,960,1064,13],[140,1106,560,1100,13]]),
  ('temoin','Les voisins',"Antoine Jessé, trente deux ans, laboureur au Chezeau, et Joseph […] trente huit ans, à Doujat","",[[140,1140,960,1128,13],[140,1170,960,1158,13],[140,1200,900,1190,13]])],
 apports=[['Lu',"La date, l’âge, le mari et le lieu de naissance."]],
 mots=[['Germinal',"Mois du calendrier républicain, de mars à avril."]])

A('deces-pierre-rapinat-1790',"La mort de Pierre Rapinat",
 "Pierre, manœuvre, est enterré le 19 avril 1790 à Saint-Dizier. Son acte est sur la page de droite.",[775,262,1330,470],
 [('date','La date',"le dix neuf avril mil sept cent quatre vingt dix","C’est la date de l’enterrement.",[[895,283,1320,283,9]]),
  ('epoux','Le défunt',"Pierre Rapinat, manœuvre, veuf en secondes noces de défunte Marie […]","Il s’est marié deux fois.",[[895,322,1320,324,9],[895,340,1320,342,9],[895,360,1120,362,9]]),
  ('lieu','La Coste',"au village de la Coste en cette même paroisse, âgé d’environ soixante et dix huit ans","",[[895,378,1320,380,9],[895,398,1320,400,9]]),
  ('temoin','Ses enfants',"ont assisté à son convoi Nicolas, Léonard et Jean Rapinat ses enfants, Jean Martin son gendre","Trois fils et un gendre.",[[895,416,1320,420,9],[895,436,1320,440,9],[895,454,1320,458,9]])],
 apports=[['Lu',"La date, l’âge, le hameau et les enfants."]],
 mots=[['Manœuvre',"Ouvrier qui travaille de ses mains, payé à la journée."]])

A('mariage-antoine-desbordes-x-louise-laurent-saint-sauvier-1776-02-19',"Le mariage d’Antoine Desbordes et Louise Laurent",
 "Ils se marient à Saint-Sauvier le 19 février 1776. Leur acte est le deuxième de la page.",[60,705,1090,1190],
 [('date','La date',"L’an mil sept cent soixante et seize le dix neuf février","",[[190,730,760,722,13]]),
  ('epoux','Le marié',"Antoine Desbordes, fils d’Annet Desbordes, laboureur, et d’Anne Pinon sa femme","",[[150,757,1040,745,13],[150,786,600,780,13]]),
  ('epoux','La mariée',"Louise Laurent, fille mineure de défunt Claude Laurent, tisserand, et de défunte Marguerite […]","Elle est orpheline.",[[600,780,1040,772,13],[150,815,1040,802,13],[150,843,300,841,13]]),
  ('temoin','Son curateur',"procédant sous l’autorité de Jean Pinon, laboureur, son curateur","Un Pinon, comme la mère du marié.",[[300,841,1040,830,13],[150,872,640,865,13]]),
  ('temoin','Les proches',"Antoine Desbordes, journalier, oncle de l’époux, et Pierre Laurent, frère de l’épouse","Personne ne sait signer.",[[150,1062,1040,1050,13],[150,1090,1040,1078,13]])],
 apports=[['Lu',"La date, les parents et les proches."]],
 mots=[['Curateur',"Adulte chargé de veiller sur un mineur orphelin."]])

A('mariage-de-pierre-crouzet-et-marie-jeanne-vayssade-1788',"Le mariage de Pierre Crouzet et Marie Jeanne Vayssade",
 "Ils se marient à Saint-Laurent-d’Olt le 21 octobre 1788. Elle vient des Hermaux, de l’autre côté de la limite avec la Lozère. Leur acte est au milieu de la page.",[120,270,975,805],
 [('date','La date',"L’an mil sept cent quatre vingt huit et le vingt unième jour du mois d’octobre","",[[150,297,960,289,12],[150,322,400,320,12]]),
  ('epoux','Le marié',"Pierre Crouzet, travailleur journalier, fils légitime de feu Jacques Crouzet et d’Antoinette Veyres, de Saint-Laurent","Son père est mort.",[[150,347,960,343,12],[150,372,900,368,12]]),
  ('epoux','La mariée',"Marie Jeanne Vayssade, fille légitime de Jean Vayssade, travailleur, et de Suzanne Almiès, du lieu des Hermaux, diocèse de Mende","",[[150,397,960,395,12],[150,422,900,421,12]]),
  ('temoin','Les signatures',"les conjoints n’ont su signer","Ni Pierre ni Marie Jeanne ne savent écrire.",[[140,668,850,662,12],[140,696,520,694,12]])],
 apports=[['Lu',"La date, les parents et les lieux d’origine."]],
 mots=[['Travailleur',"Dans le Midi, ouvrier de la terre."]])

A('mariage-desbordes-agenin-1814',"Le mariage de Nicolas Desbordes et Marie Agenin",
 "Nicolas, fils de Jean Desbordes et de Marie Desmoulins, se marie à Leyrat le 31 octobre 1814. L’acte retrace la mort de ses deux parents.",[145,600,910,1095],
 [('date','La date',"L’an mil huit cent quatorze et le trente un d’octobre","",[[165,628,840,610,15],[165,660,300,657,15]]),
  ('epoux','Le marié',"Nicolas Desbordes, né en la commune de Saint-Sauvier le trois mai 1787","",[[500,762,900,750,14],[165,802,860,778,14],[165,832,250,830,14]]),
  ('parent','Ses parents',"fils de Jean Desbordes, décédé à la Léchère le 19 mars 1806, et de Marie Desmoulins, décédée au Chezeau en germinal","Ses parents sont morts tous les deux.",[[250,832,880,814,14],[165,866,860,846,14],[165,898,860,878,14]]),
  ('epoux','La mariée',"Marie Agenin, née en ce bourg le 8 janvier 1777, fille de Jean Agenin […] et de feue Louise […]","Elle a dix ans de plus que lui.",[[250,975,890,955,14],[165,1008,890,990,14],[165,1040,700,1030,14],[165,1075,890,1055,14]])],
 apports=[['Lu',"La date, la naissance de Nicolas et la mort de ses parents."]])

A('mariage-jean-desbordes-x-marie-desmoulins-saint-sauvier-1784-11-10',"Le mariage de Jean Desbordes et Marie Desmoulins",
 "Ils se marient à Saint-Sauvier le 10 novembre 1784. Leur acte commence au milieu de la page.",[180,485,1060,825],
 [('date','La date',"L’an mil sept cent quatre vingt quatre le dix novembre","",[[230,505,1030,498,13]]),
  ('epoux','Le marié',"Jean Desbordes, laboureur, âgé de vingt un ans, fils mineur de défunt Annet Desbordes et de défunte Anne Pinon","Orphelin, il a son frère Antoine pour curateur.",[[230,562,1030,555,13],[230,595,1030,592,13],[230,620,500,622,13]]),
  ('epoux','La mariée',"Marie Desmoulins, âgée de vingt deux ans, domestique, fille de Blaise Desmoulins, tisserand, et de Jeanne Lafaye, de Saint-Palais","",[[500,622,1030,628,13],[230,652,1030,652,13],[230,678,900,682,13]])],
 apports=[['Lu',"La date, les âges, les métiers et les parents."]],
 mots=[['Curateur',"Adulte chargé de veiller sur un mineur orphelin."]])

A('mariage-de-pierre-amicheau-et-gilberte-ferrasson-1763',"Le mariage de Pierre Amicheau et Gilberte Ferrasson",
 "Ils se marient à Saint-Marien le 14 février 1763, le même jour que d’autres couples de la famille. L’acte est sur la page de droite.",[750,470,1310,860],
 [('date','La date',"L’an mil sept cent soixante trois et le quatorze février","",[[790,497,1270,480,8],[770,518,880,514,8]]),
  ('epoux','Le marié',"Pierre Amicheau, fils de François Amicheau et de défunte Françoise Paquet","",[[870,565,1295,548,9],[760,585,960,580,9]]),
  ('epoux','La mariée',"Jeanne Gilberte Ferrasson, fille de Jean Ferrasson et de défunte Gilberte Gesset, de Saint-Pierre-le-Bost","",[[960,580,1295,565,9],[770,603,1295,582,9],[770,622,900,618,9]]),
  ('temoin','Les autres couples',"Claude Ferrasson avec Françoise Amicheau","Un frère de la mariée épouse une sœur du marié.",[[900,620,1295,605,9],[770,642,1295,625,9]])],
 apports=[['Lu',"La date et les parents des mariés."],['Lecture incertaine',"Le nom de la mère de la mariée."]])

A('mariage-desjobert-lacoste-1763',"Le mariage de Nicolas Desjobert et Anne Lacoste",
 "Le 8 février 1763, à Saint-Dizier, le curé marie plusieurs couples dans un seul acte. Nicolas et Anne sont le troisième.",[165,455,745,575],
 [('epoux','Le marié',"entre Nicolas Desjobert […] fils de Jean Desjobert, marchand, et de défunte Jeanne Charmassier","Son père est marchand.",[[450,473,740,468,8],[250,494,700,486,8],[250,510,560,506,8]]),
  ('epoux','La mariée',"avec Anne Lacoste, fille de Silvain Lacoste et de Barbe […], tous de cette paroisse","",[[560,505,740,502,8],[250,530,740,522,8],[250,550,600,545,8]])],
 apports=[['Lu',"Les noms des mariés et de leurs parents."],['Recoupé',"Le baptême d’Anne, en 1733, donne les mêmes parents."]])

A('premier-mariage-de-louis-prevost-avec-marie-antoinette-boivi',"Le premier mariage de Louis Prévost",
 "À vingt-trois ans, Louis épouse Marie Antoinette Boivin, trente et un ans, le 1er juillet 1755. Devenu veuf, il épousera Angélique Chenu.",[180,85,700,425],
 [('epoux','Le marié',"Louis Prévost, âgé de vingt et trois ans, fils mineur de Martin Prévost, manouvrier, et de Marie Couet","Il a un tuteur, Jacques Gadiot.",[[200,107,690,99,11],[200,131,690,122,11],[200,154,690,146,11]]),
  ('epoux','La mariée',"Marie Antoinette Boivin, âgée de trente et un ans, fille de Pierre Boivin et de Marie Lévêque","Huit ans de plus que lui.",[[200,179,690,172,11],[200,201,690,194,11]]),
  ('date','La date',"célébré […] le premier du mois de juillet mil sept cent cinquante cinq","",[[200,358,690,348,11],[200,388,690,378,11]]),
  ('temoin','Les témoins',"Jacques Gadiot son tuteur, Joseph Couet son oncle du côté maternel","",[[200,410,690,400,11]])],
 apports=[['Lu',"La date, les âges, les parents et le tuteur."]],
 mots=[['Tuteur',"Adulte qui gère les affaires d’un mineur."]])

A('mariage-danne-volle-et-jacques-roche-1819',"Le mariage d’Anne Volle et Jacques Roche",
 "Anne, fille de Jacques Volle et de Suzanne Chambonnet, se marie à Mézilhac en avril 1819, à quarante-cinq ans. Voici la première page.",[35,295,880,1070],
 [('date','La date',"L’an mil huit cent dix neuf, et le dix neuf du mois d’avril","",[[70,340,700,325,18],[70,368,200,365,16]]),
  ('epoux','Le marié',"Jacques Roche, âgé de soixante cinq ans, cultivateur, natif d’Antraigues","",[[70,462,470,452,16],[50,492,800,478,16]]),
  ('epoux','La mariée',"Anne Volle, de quarante cinq ans, native de Mézilhac, domiciliée au lieu de la Feuille","",[[110,860,300,848,16],[50,885,560,872,16],[45,915,480,905,16]]),
  ('parent','Ses parents',"fille majeure de feu Jacques Volle et de feue Suzanne Chambonnet","Ses parents sont morts.",[[45,948,480,936,16],[45,1005,640,995,16]])],
 apports=[['Lu',"La date, les âges, le hameau et les parents."]])

M06,_a,_b=montage('Mariage-Prevost-Bricoteau-1806-montage.jpg',[(SI+'mariage-de-francois-denis-prevost-et-marie-francoise-bricote-1.jpg',(925,758,1476,975)),(SI+'mariage-de-francois-denis-prevost-et-marie-francoise-bricote-2.jpg',(360,64,906,977))])
A('mariage-de-francois-denis-prevost-et-marie-francoise-bricote',"Le mariage de François Denis Prévost et Marie Françoise Bricoteau",
 "Ils se marient à Latilly le 9 décembre 1806. L’acte commence en bas d’une page et continue sur la suivante : les deux morceaux sont mis bout à bout.",[0,0,861,1400],
 [('date','La date',"L’an mil huit cent six le neuf décembre","",[[0,25,650,15,22]]),
  ('epoux','Le marié',"François Denis Prévost, né le quatorze mai 1771 à Nanteuil-sur-Ourcq, fils majeur de Denis Prévost et de Geneviève Vallée","Son père est mort en l’an II.",[[20,215,650,207,20],[20,254,651,246,20],[12,312,650,307,24],[12,364,650,356,24],[12,415,650,407,24]]),
  ('epoux','La mariée',"Marie Françoise Bricoteau, âgée de vingt huit ans, fille de Louis Bricoteau et de Marie Madeleine Lallemand","",[[12,518,690,512,24],[12,624,690,616,24],[12,679,690,669,24],[12,730,690,724,24]])],
 apports=[['Lu',"La date, la naissance du marié et les parents des deux mariés."]],
 aide="Les deux pages entières sont dans « Actes ».",f=M06)

A('mariage-jamet-galland-1766',"Le mariage de Marie Galland, sœur de Jeanne",
 "Le 10 février 1766, à Clugnat, Marie Galland épouse Jean Jamet, un veuf. Elle a les mêmes parents que Jeanne Galland, notre ancêtre.",[190,610,900,940],
 [('date','La date',"le dix février mil sept cent soixante six","",[[205,655,880,640,14]]),
  ('epoux','Le marié',"Jean Jammet, veuf de Marie Aufore, du village de Ligaudais","",[[210,818,880,802,14],[210,852,520,844,14]]),
  ('epoux','La mariée',"Marie Galland, fille de défunt Sébastien Galland et d’Anne Tranchant, du village d’Étables","Son père est mort.",[[520,845,880,838,14],[210,887,880,873,14],[210,920,880,907,14]])],
 apports=[['Lu',"La date, les mariés et les parents de Marie."],['Déduit',"Mêmes parents que Jeanne : elles sont sœurs."]])

A('mariage-leonard-jomiau-x-marguerite-boutillon-saint-sauvier-1810-02-20',"Le mariage de Léonard Jomiau et Marguerite Boutillon",
 "Ils se marient à Saint-Sauvier le 20 février 1810. Leur acte commence au milieu de la page.",[180,690,950,1190],
 [('date','La date',"Le vingt février de l’an mil huit cent dix à neuf heures du matin","",[[200,715,930,700,13]]),
  ('epoux','Le marié',"Léonard Jomeau, fils majeur de défunt Denis et de Marie Redon, laboureur au Chezeau","Son père Denis est mort en 1807.",[[200,826,930,815,13],[190,854,900,843,13],[190,880,450,878,13]]),
  ('epoux','La mariée',"Marguerite Boutillon, fille mineure de Marien et de Marie Fromenteau, laboureurs","",[[240,914,930,904,13],[190,945,930,936,13]]),
  ('lieu','Sa naissance',"le futur époux né en la commune de Treignat le deux mai mil sept cent quatre vingt deux","C’est la date de son baptême, que nous avons.",[[190,1145,944,1135,13],[190,1172,944,1162,13]])],
 apports=[['Lu',"La date, les parents et la naissance de Léonard."],['Recoupé',"La naissance à Treignat concorde avec l’acte de 1782."]])

A('deces-isidore-caplier-iwuy-1804-01-23',"La mort d’Isidore Caplier",
 "Isidore meurt à Iwuy en janvier 1804, à quarante-trois ans. Son acte est le premier de la page.",[60,60,945,715],
 [('date','La date',"L’an douze de la République française, le troisième jour du mois de pluviôse","C’est le 24 janvier 1804.",[[272,84,935,80,13],[232,108,935,104,13]]),
  ('temoin','Ses frères',"Pierre Caplier, âgé de cinquante quatre ans, tonnelier, et François Joseph Caplier, âgé de quarante ans, tailleur","Les deux déclarants sont ses frères.",[[232,158,920,152,13],[232,186,920,180,13],[232,212,920,206,13]]),
  ('epoux','Le défunt',"Isidore, âgé de quarante trois ans […] fils de défunt Dominique Caplier et de défunte Marie Anne Jacquemart, et époux de Louise Méresse, encore vivante","",[[232,404,920,398,13],[232,432,920,426,13],[232,460,920,454,13],[232,488,920,482,13]])],
 apports=[['Lu',"La date, les frères, les parents et la femme."],['Lecture incertaine',"Le métier d’Isidore."]],
 mots=[['Pluviôse',"Mois du calendrier républicain, de janvier à février."]])

A('mariage-isidore-caplier-x-marie-louise-meresse-iwuy-1789-06-16',"Le mariage d’Isidore Caplier et Marie Louise Méresse",
 "Ils se marient à Iwuy le 16 juin 1789. Les deux mariés savent signer.",[60,70,1075,1310],
 [('date','La date',"L’an mil sept cent quatre vingt neuf le seize juin","Avec un seul ban : l’archevêque de Cambrai les dispense des deux autres.",[[195,112,1040,100,17],[195,148,600,142,17]]),
  ('epoux','Le marié',"Isidore Caplier, journalier de cette paroisse, âgé de vingt huit ans, fils des feus Dominique Caplier et de Marie Anne Joseph Jacquemart","Ses deux parents sont morts.",[[200,497,993,450,18],[200,543,993,500,18],[200,595,993,560,18],[200,640,900,612,18]]),
  ('epoux','La mariée',"Marie Louise Méresse, fileuse, âgée de vingt cinq ans, fille de Pierre Martin Méresse et de Jeanne Françoise Lenglet","",[[200,678,993,653,18],[200,722,993,698,18],[200,760,993,750,18],[200,808,700,795,18]]),
  ('temoin','Les signatures',"Isidore Caplier, Marie Louise Méresse, François Joseph Caplier","Le frère d’Isidore signe aussi.",[[215,1072,640,1068,22],[165,1150,720,1140,25],[165,1222,690,1214,25]])],
 apports=[['Lu',"La date, les âges, les métiers et les parents."]])

A('bapteme-jean-chenu-fils-de-jacques-epieds-1729-02-02',"Le baptême de Jean Chenu",
 "Jean naît à Épieds le 2 février 1729. C’est un frère aîné d’Angélique, notre ancêtre.",[250,315,950,625],
 [('date','La date',"L’an 1729 le deuxième jour de février est né","",[[268,345,945,345,17]]),
  ('epoux','L’enfant',"Jean Chenu, fils de Jacque Chenu et de Marianne Huyot","",[[268,380,945,380,17],[268,413,520,413,17]]),
  ('temoin','Le parrain et la marraine',"par Jean Allart le parrain qui a signé et par Jeanne Chertier la marraine","",[[268,482,945,482,17],[268,515,800,515,17]])],
 apports=[['Lu',"La date, les parents et les parrains."],['Déduit',"Mêmes parents qu’Angélique : c’est son frère."]])

A('bapteme-jean-vayssade-les-hermaux-1735-07-10',"Le baptême de Jean Vayssade",
 "Jean naît aux Hermaux, en Lozère, le 10 juillet 1735. Son acte est l’avant-dernier de la page.",[55,1000,950,1160],
 [('epoux','L’enfant',"Jean Vayssade","",[[67,1062,270,1050,13]]),
  ('parent','Ses parents',"fils à Joseph et à Françoise Rodier, mariés du lieu et paroisse des Hermaux","",[[270,1050,930,1017,13],[67,1087,400,1070,13]]),
  ('date','La date',"est né et baptisé le dixième juillet mil sept cent trente cinq","",[[400,1070,930,1040,13],[67,1113,380,1100,13]]),
  ('temoin','Le parrain et la marraine',"parrain Jean Belot, marraine Jeanne Rodier","La marraine porte le nom de la mère.",[[380,1100,930,1070,13],[67,1142,200,1136,13]])],
 apports=[['Lu',"La date, les parents et les parrains."]])

A('bapteme-suzanne-almies-vebron-1736-03-11',"Le baptême de Suzanne Almiès",
 "Suzanne naît à Vébron, dans les Cévennes, en mars 1736. Son acte est le dernier de la page.",[110,1055,995,1190],
 [('epoux','L’enfant',"Suzanne Almiès","",[[150,1078,420,1081,13]]),
  ('parent','Ses parents',"fille de Jean et Marguerite Lapize, mariés du lieu de Vébron","",[[420,1081,975,1098,13],[150,1108,330,1110,13]]),
  ('date','La date',"est née le huitième mars mil sept cent trente six et a été baptisée le onze","",[[330,1110,975,1124,13],[150,1134,250,1136,13]]),
  ('temoin','Le parrain et la marraine',"parrain Étienne Lapize, marraine Suzanne Almiès, ses oncle et tante","",[[250,1136,975,1150,13],[150,1160,480,1164,13]])],
 apports=[['Lu',"La date, les parents, l’oncle et la tante."]])

A('mariage-blaise-desmoulins-x-jeanne-lafaye-saint-palais-1761-01-28',"Le mariage de Blaise Desmoulins et Jeanne Lafaye",
 "Le 28 janvier 1761, à Saint-Palais, Blaise, tisserand, épouse Jeanne, une veuve. Leur acte est en bas de la page.",[150,665,1000,860],
 [('date','La date',"L’an mil sept cent soixante et un et le vingt huit janvier","",[[182,692,985,676,10]]),
  ('epoux','Le marié',"Blaise Desmoulins, tisserand […] âgé de trente deux ans, de la paroisse de Viplaix","",[[182,730,975,720,10],[182,750,975,740,10]]),
  ('parent','Ses parents',"fils des défunts Gilbert Desmoulins et de Marie Coffin, de leur vivant laboureurs à Viplaix","Deux ancêtres de plus.",[[182,772,975,762,10],[182,791,975,781,10]]),
  ('epoux','La mariée',"Jeanne Lafaye, âgée de trente ans, veuve de Jean Rullet, laboureur au village des Bruges","",[[182,812,975,803,10],[182,831,975,822,10]])],
 apports=[['Lu',"La date, les âges, les parents de Blaise et le premier mari de Jeanne."],['Lecture incertaine',"Le nom de la mère de Blaise."]])

A('bapteme-de-louis-gadiot-1750',"Le baptême de Louis Gadiot",
 "Louis naît à Nanteuil-sur-Ourcq le 28 mai 1750. C’est un frère cadet de Jean Louis, notre ancêtre.",[200,550,680,710],
 [('epoux','L’enfant',"Louis Gadiot","",[[212,577,330,574,12]]),
  ('parent','Ses parents',"fils de Louis Gadiot, manouvrier de cette paroisse, et de Anne Françoise Gaudichon sa femme","",[[330,574,670,554,12],[212,602,670,580,12]]),
  ('date','La date',"naquit le vingt huit du mois de may mil sept cent cinquante et a été baptisé le même jour","",[[212,627,670,606,12],[212,652,670,634,12]]),
  ('temoin','Le parrain et la marraine',"le parrain a été Louis […] et la marraine Françoise Claret","",[[212,678,670,662,12],[212,704,560,690,12]])],
 apports=[['Lu',"La date et les parents."],['Lecture incertaine',"Le nom du parrain."]])

A('bapteme-de-martin-prevost-1701',"Le baptême de Martin Prévost",
 "Martin naît à Nanteuil-sur-Ourcq le 7 octobre 1701. Son acte ouvre la page de gauche.",[100,100,660,250],
 [('date','La date',"Ce jourd’huy septième octobre est venu au monde et a été baptisé le huitième","",[[218,123,655,121,11],[218,143,300,143,11]]),
  ('epoux','L’enfant et ses parents',"Martin, fils de Martin Prévot et de Louise de Laitre son épouse","",[[300,143,655,139,11],[218,167,400,167,11]]),
  ('temoin','Le parrain et la marraine',"le parrain Louis Dumontier et la marraine Marie Tonnelier","La marraine ne sait pas écrire, le parrain signe.",[[400,167,655,165,11],[218,189,655,191,11]])],
 apports=[['Lu',"La date, les parents et les parrains."]])

A('deces-de-marie-anne-huot-femme-chenu-1748',"La mort de Marie Anne Huot",
 "Femme de Jacques Chenu, elle meurt en mars 1748, quatre ans après la naissance d’Angélique. Son acte est sur la page de gauche.",[185,195,670,315],
 [('date','La date',"Ce jourd’huy 21 mars 1748 a été inhumée, décédée d’hier","",[[190,202,660,224,11]]),
  ('epoux','La défunte',"Marie Anne Huot, âgée d’environ quarante cinq ans","",[[190,224,660,244,11]]),
  ('epoux','Son mari',"femme de Jacques Chenu, manouvrier, lequel a assisté à son convoi et a déclaré ne savoir signer","",[[190,270,660,282,11],[190,292,660,303,11]])],
 apports=[['Lu',"La date, l’âge et le mari."]])

A('deces-de-marie-francoise-lebrun-femme-prevost-1727',"La mort de Marie Françoise Lebrun",
 "Femme de Martin Prévost, elle meurt à vingt-cinq ans, le 28 novembre 1727, dix jours après la naissance de son fils Jean. La même double page garde les trois actes.",[130,75,1260,725],
 [('date','Sa mort',"Le 28 novembre 1727 est décédée en cette paroisse Marie Françoise Lebrun, femme de Martin Prévost, âgée de vingt cinq ans","En haut de la page de droite.",[[723,90,1246,98,10],[723,110,1246,118,10]]),
  ('parent','La naissance de Jean',"Le 18 novembre a été baptisé Jean, fils de Martin Prévost, manouvrier, et de Marie Françoise Lebrun","En bas de la page de gauche.",[[150,694,728,703,10],[150,714,728,723,10]]),
  ('parent','La mort de Jean',"Le 7 décembre est décédé Jean Prévost […] âgé de trois semaines","Le bébé meurt neuf jours après sa mère.",[[722,544,1250,555,9],[722,560,1250,573,9]])],
 apports=[['Lu',"Les trois dates, les âges et les liens."],['Recoupé',"Les trois actes nomment le même couple."]])

A('deces-marie-therese-tison-1805',"La mort de Marie Thérèse Tison",
 "Veuve de Mathias Bara, elle meurt chez elle à Hordain en avril 1805, à soixante-quatorze ans. Son acte est en bas de la page de gauche.",[90,505,710,840],
 [('date','La date',"L’an treize de la République, le huitième jour du mois de floréal","C’est le 28 avril 1805.",[[190,521,700,505,13]]),
  ('temoin','Les voisins',"Barbotin Lambert, âgé de soixante quatorze ans, journalier, et Bara Jean Baptiste, âgé de quarante deux ans","Deux voisins.",[[140,595,700,572,13],[140,624,700,610,13],[140,653,700,644,13]]),
  ('date','L’heure du décès',"que le sept du présent à six heures du soir","Le 27 avril.",[[140,687,700,678,13]]),
  ('epoux','La défunte',"Tison Marie Thérèse, âgée de soixante quatorze ans, fileuse de sa profession, veuve de Bara Mathias, est décédée en sa maison","",[[140,720,700,712,13],[140,753,700,745,13]])],
 apports=[['Lu',"La date, l’âge, le métier et le mari."]],
 mots=[['Fileuse',"Femme qui file le lin ou la laine."],['Floréal',"Mois du calendrier républicain, d’avril à mai."]])

PAS_SUR="Les parents de Gilbert Auvity, notre ancêtre, ne sont pas connus : ce lien de famille n’est pas prouvé."
A('bapteme-de-marie-auvity-1651',"Le baptême de Marie Auvity",
 "Le plus ancien acte Auvity du site : Marie est baptisée à Culan en novembre 1651. Son acte est en haut de la page de droite.",[765,95,1340,320],
 [('date','La date',"Aujourd’huy treizième jour du mois de novembre mil six cent cinquante un","",[[778,112,1320,108,12],[778,137,1320,133,12]]),
  ('epoux','L’enfant et ses parents',"Marie Auvity, fille de Martial Auvity et de Marie Vacquelin","",[[778,165,1320,161,14],[778,195,1320,191,13]]),
  ('lieu','Le village',"[…] du village de Chastelus de cette paroisse de Culan","",[[778,245,1320,241,13]]),
  ('temoin','Le parrain et la marraine',"parrain Mathurin Auvity et marraine Suzanne Bruneau","Le parrain est un Auvity.",[[778,274,1320,270,12],[778,299,1320,295,12]])],
 apports=[['Lu',"La date, les parents, le village et les parrains."],['À savoir',PAS_SUR]])

A('bapteme-de-jehan-auvity-1666',"Le baptême de Jehan Auvity",
 "Fils de Martial Auvity, il est baptisé à Culan en avril 1666. Son acte est au milieu de la page de droite.",[715,530,1345,640],
 [('epoux','L’enfant et ses parents',"le dix neuf avril 1666 […] Jehan, fils de Martial Auvity et de Marie […] sa femme","Le nom de la mère se lit mal.",[[730,548,1320,546,12],[730,572,1320,570,12]]),
  ('temoin','Le parrain et la marraine',"parrain Jehan Sauvagot, marraine Gabrielle […]","",[[730,597,1320,595,12],[730,621,1320,619,12]])],
 apports=[['Lu',"La date, l’enfant et son père."],['À savoir',PAS_SUR]])

A('bapteme-de-jeanne-auvity-1668',"Le baptême de Jeanne Auvity",
 "Autre enfant de Martial Auvity, baptisée à Culan en décembre 1668. Son acte est sur la page de droite.",[690,450,1300,645],
 [('date','La date',"Aujourd’huy troisième jour de décembre mil six cent soixante huit","",[[698,466,1262,470,12],[698,491,1262,495,12]]),
  ('epoux','L’enfant et ses parents',"Jeanne, fille de Martial Auvity et de Marie […] sa femme","Le nom de la mère se lit mal.",[[698,527,1262,523,13],[698,557,1262,551,13]]),
  ('temoin','Le parrain et la marraine',"parrain Jehan […], marraine Jeanne Denisot","",[[698,588,1262,582,13]])],
 apports=[['Lu',"La date, l’enfant et son père."],['À savoir',PAS_SUR]])

A('bapteme-de-marguerite-auvity-1669',"Le baptême de Marguerite Auvity",
 "Marguerite naît à Culan le 6 juin 1669 et est baptisée le lendemain. Son acte est en haut de la page de gauche.",[95,100,710,300],
 [('date','La date',"Le sixième juin 1669 est née et le septième baptisée","",[[150,138,700,108,11],[150,166,700,134,11]]),
  ('parent','Ses parents',"Marguerite Auvity, fille de Mathelin Auvity et d’Anne […]","Le nom de la mère se lit mal.",[[150,197,700,166,13]]),
  ('temoin','Le parrain et la marraine',"parrain Anthoine […], marraine Marguerite Barton","La marraine signe.",[[150,234,700,204,13],[150,266,700,238,13]])],
 apports=[['Lu',"La date, l’enfant et son père."],['À savoir',PAS_SUR]])

A('bapteme-danthoine-auvity-1675',"Le baptême d’Anthoine Auvity",
 "Fils de Jehan Auvity, il est baptisé à Culan en août 1675. Son acte commence tout en bas de la page de gauche, abîmée.",[105,955,715,1045],
 [('date','La date',"le treizième jour du mois d’août mil six cent soixante quinze","",[[150,950,700,953,11]]),
  ('epoux','L’enfant et ses parents',"a été baptisé Anthoine Auvity, fils de Jehan Auvity et de Gabrielle Janardin sa femme","",[[115,975,700,978,11],[115,1000,700,1003,11]])],
 apports=[['Lu',"La date, l’enfant et ses parents."],['Lecture incertaine',"Le nom de la mère."],['À savoir',PAS_SUR]])

A('bapteme-de-jean-auvity-1705',"Le baptême de Jean, fils de Gilbert Auvity",
 "Jean naît à Culan le 10 mars 1705. C’est un fils de Gilbert Auvity et d’Anne Merdon, donc un frère de Pierre, notre ancêtre. Son acte est en bas de la page de gauche.",[105,685,690,835],
 [('date','La date',"L’an mil sept cent cinq le dixième du mois de mars","",[[135,679,670,685,11],[135,701,670,707,11]]),
  ('parent','Ses parents',"Jean, fils de Gilbert Auvity, journalier, et d’Anne Merdon, né ledit jour","",[[135,743,670,747,11],[135,764,380,766,11]]),
  ('temoin','Le parrain et la marraine',"son parrain Jean Auvity, tailleur d’habits, et sa marraine Étiennette Cheminot","Le parrain est un Auvity, tailleur.",[[135,768,670,772,11],[135,789,670,793,11],[135,811,670,813,11]])],
 apports=[['Lu',"La date, les parents, le métier du père et les parrains."]],
 mots=[['Journalier',"Ouvrier payé à la journée."]])

def L(x0,x1,ys,h=11,pente=0):
    "Une zone par ligne ; pente = de combien la ligne descend de gauche à droite."
    return [[x0,y,x1,y+pente,h] for y in ys]
PROCHE="Anne Auvity est sans doute une proche parente de Gilbert Auvity, notre ancêtre, mais ce lien n’est pas prouvé."

A('bapteme-de-mathurin-auvity-1632',"Le baptême de Mathurin Auvity",
 "Le plus ancien acte Auvity retrouvé : Mathurin est baptisé à Culan en novembre 1632. Son acte est au milieu de la page de gauche, à l’encre très pâle.",[60,420,645,615],
 [('epoux','L’enfant',"Mathurin Auvity (écrit aussi dans la marge)","",[[62,483,170,485,16]]),
  ('date','La date',"le […] jour du mois de novembre mil six cent trente deux a été baptisé","",L(180,640,[481,501],10,8)),
  ('parent','Ses parents',"Mathurin Auvity, fils de Léonard Auvity et de Jehanne Grangier","",L(180,640,[522,542],10,8))],
 apports=[['Lu',"La date et le nom de l’enfant."],['Lecture incertaine',"Les noms des parents."],['À savoir',PAS_SUR]])

A('mariages-danne-auvity-et-de-marie-auvity-1677',"Les mariages d’Anne et de Marie Auvity",
 "Le 1er juillet 1677, à Culan, le curé marie le même jour Marie Auvity puis Anne Auvity. Les deux actes sont repris en grand sous la page.",[60,895,1090,1400],
 [('date','La date',"Le premier jour de juillet mil six cent soixante et dix sept","",L(75,1075,[931,972],17,6)),
  ('epoux','Marie Auvity',"après les fiançailles faites […] Mathieu Amyot avec Marie Auvity","",L(90,1075,[1017,1060,1095],17,8)),
  ('date','Le même jour',"Le susdit jour, premier jour de juillet 1677, nous avons aussi reçu à la bénédiction nuptiale","",L(75,1085,[1208,1248],17,10)),
  ('epoux','Anne Auvity',"François Desfougères avec Anne Auvity","",L(90,1085,[1292,1335],17,12))],
 apports=[['Lu',"La date et les noms des deux couples."],['À savoir',PAS_SUR]])

A('bapteme-de-marie-desfougeres-1678',"Le baptême de Marie Desfougères",
 "Premier enfant connu de François Desfougères et d’Anne Auvity, baptisée à Culan en juin 1678. Son acte est sur la page de gauche.",[80,615,695,735],
 [('date','La date',"le onzième juin mil six cent soixante dix huit","",L(135,685,[599,625],9,-3)),
  ('parent','Ses parents',"Marie, fille de François Desfougères et d’Anne Auvity","",L(135,685,[645,665],10,-4)),
  ('temoin','Le parrain et la marraine',"parrain Hubert Rombault, maître chirurgien de cette ville ; marraine […] femme de Me Gilbert […], bailli","Des notables.",L(135,685,[685,703,720],9,-6))],
 apports=[['Lu',"La date, les parents et le métier du parrain."],['À savoir',PROCHE]],
 mots=[['Bailli',"Officier qui rend la justice au nom du seigneur."]])

A('bapteme-de-mathieu-desfougeres-1680',"Le baptême de Mathieu Desfougères",
 "Fils de François Desfougères et d’Anne Auvity, baptisé à Culan en janvier 1680. Son acte ouvre la page de droite.",[718,105,1368,275],
 [('date','La date',"Aujourd’hui vingt huitième jour du mois de janvier mil six cent quatre vingt","",L(728,1358,[123,148],11,4)),
  ('parent','Ses parents',"Mathieu, fils de François Desfougères et d’Anne Auvity","Au-dessus, le curé avait commencé un autre acte, qu’il a barré.",L(728,1358,[191,213],11,2)),
  ('temoin','Le parrain et la marraine',"parrain Mathieu Amyot, marraine Marie Bonnet, né le vingt sixième du courant","Mathieu Amyot est le mari de Marie Auvity.",L(728,1358,[213,236],11,0))],
 apports=[['Lu',"La date, les parents et les parrains."],['À savoir',PROCHE]])

A('bapteme-de-marguerite-desfougeres-1693',"Le baptême de Marguerite Desfougères",
 "Fille de François Desfougères et d’Anne Auvity, baptisée à Culan en mai 1693. L’encre est presque effacée, en bas de la page de droite.",[710,740,1370,830],
 [('date','La date',"l’an mil six cent quatre vingt treize, le dix neuvième jour du mois de may","",L(718,1355,[751,772],10,6)),
  ('parent','L’enfant et ses parents',"Marguerite, fille de François Desfougères et d’Anne Auvity","",L(718,1355,[793],10,6))],
 apports=[['Lu',"La date, l’enfant et ses parents."],['Lecture incertaine',"Le jour, à cause de l’encre pâlie."],['À savoir',PROCHE]])

A('bapteme-de-marie-desfougeres-1696',"Le baptême d’une autre Marie Desfougères",
 "Autre fille de François Desfougères et d’Anne Auvity, baptisée le 8 septembre 1696. Son acte est le dernier de la page.",[250,900,1360,1140],
 [('date','La date',"le huitième jour du mois de septembre 1696","",L(290,1340,[925,971],20,-2)),
  ('parent','Ses parents',"Marie, fille de François Desfougères, laboureur, et d’Anne Auvity","",L(290,1340,[1017],20,0)),
  ('temoin','Le parrain et la marraine',"parrain Gabriel Lanoix, marraine Marie Combaud, qui ont dit ne savoir signer","",L(290,1340,[1063,1108],20,0))],
 apports=[['Lu',"La date, les parents, le métier du père et les parrains."],['À savoir',PROCHE]])

A('deces-danne-auvity-femme-desfougeres-1711',"La mort d’Anne Auvity",
 "Anne meurt à Culan le 30 octobre 1711, à cinquante ans environ. Son acte est en haut de la page de gauche.",[180,105,700,255],
 [('date','La date',"L’an mil sept cent onze, le trentième du mois d’octobre","",L(182,695,[120],10,8)),
  ('epoux','La défunte',"est décédée en cette paroisse Anne Auvity","",L(182,695,[145],10,8)),
  ('epoux','Son mari et son âge',"épouse de François Desfougères, laboureur, âgée d’environ cinquante ans","",L(182,695,[170,193],10,8)),
  ('lieu','Sa sépulture',"inhumée dans le cimetière de Saint-Ursin","",L(182,695,[217,240],10,8))],
 apports=[['Lu',"La date, l’âge, le mari et le cimetière."],['À savoir',PROCHE]])

A('bapteme-de-philippe-auvity-1697',"Le baptême de Philippe Auvity",
 "Philippe, fils de Gilbert Auvity et d’Anne Merdon, est baptisé le 2 juin 1697. C’est un frère de Pierre, notre ancêtre. Son acte est le dernier de la page.",[180,760,1370,1040],
 [('date','La date',"L’an mil six cent quatre vingt dix sept, le deuxième jour de juin","",[[200,785,620,815,20],[620,820,1340,868,20],[200,828,450,840,20]]),
  ('parent','L’enfant et ses parents',"fut baptisé Philippe, fils de Gilbert Auvity et d’Anne Merdon son épouse","",[[450,838,1330,905,20],[200,870,1320,943,20]]),
  ('temoin','Le parrain et la marraine',"parrain Philippe Rossigneux, marraine Gilberte Jannière, qui ont déclaré ne savoir signer","",[[200,918,1320,983,20],[200,962,1000,1015,20]])],
 apports=[['Lu',"La date, les parents et les parrains."]])

A('mariage-de-marguerite-auvity-et-michel-desgros-1687',"Le mariage de Marguerite Auvity et Michel Desgros",
 "Marguerite, baptisée en 1669, se marie à Culan le 27 janvier 1687, à dix-sept ans. Son acte est en bas de la page de droite.",[712,720,1368,945],
 [('date','La date',"Aujourd’hui vingt septième jour de janvier mil six cent quatre vingt sept","",L(722,1355,[730,752],10,2)),
  ('epoux','Le marié',"Michel Desgros, fils de défunt Jehan Desgros et de Françoise […]","",L(722,1355,[774,796],10,2)),
  ('epoux','La mariée',"avec Marguerite Auvity, fille de Mathurin Auvity et de Anne Graptron","",L(722,1355,[797,821],10,2)),
  ('temoin','Les proches',"en présence de […] Auvity son frère, Étienne Auvity son oncle paternel, Marie […]","Toute une parenté Auvity.",L(722,1355,[845,867,890,912],10,2))],
 apports=[['Lu',"La date, les parents des mariés et l’oncle."],['À savoir',PAS_SUR]])

A('mariage-de-francois-auvity-1691',"Le mariage de François Auvity",
 "Fils de Mathurin Auvity et d’Anne Graptron, François se marie à Culan le 19 février 1691. L’acte commence en bas à gauche et finit en haut à droite.",[40,40,1375,955],
 [('date','La date',"L’an mil six cent quatre vingt onze, le dix neuvième jour du mois de février","",L(60,680,[760,795],15,-6)),
  ('epoux','Le marié et ses parents',"après les fiançailles et les trois bans, François, fils de Mathurin Auvity et d’Anne Graptron","Le nom de la mariée ne se lit pas.",L(60,680,[832,870,905],15,-6)),
  ('temoin','Les proches',"en présence de François Auvity […] du Gorre, de Léonard Molat","",L(718,1370,[205,243],15,0))],
 apports=[['Lu',"La date et les parents du marié."],['Lecture incertaine',"La mariée."],['À savoir',PAS_SUR]])

A('mariages-des-deux-jean-auvity-1685',"Les mariages des deux Jean Auvity",
 "Le 27 novembre 1685, à Culan, deux Jean Auvity épousent le même jour deux femmes Bonnefoy. Les deux actes sont sur la page de droite.",[712,590,1368,950],
 [('epoux','Jean l’aîné',"Jehan Auvity l’aîné, demeurant à la Grange […] avec Françoise Bonnefoy","",L(718,1355,[603,622,641],9,-3)),
  ('parent','Les parents et les témoins',"fille de Jehan et de Catherine Bonnefoy, en présence d’Étienne Auvity","",L(718,1355,[659,677,696],9,-3)),
  ('epoux','Jean le jeune',"Jehan Auvity le jeune, fils d’Étienne et de défunte Marguerite Sertain","",L(718,1355,[860,883],10,2)),
  ('epoux','Gilberte Bonnefoy',"et Gilberte Bonnefoy, fille de Jehan et de Catherine Veillat","",L(718,1355,[906,927],10,2))],
 apports=[['Lu',"La date, les deux couples et leurs parents."],['À savoir',PAS_SUR]])

def S(x0,x1,lignes,h=11):
    "Lignes penchées : (hauteur à gauche, hauteur à droite)."
    return [[x0,a,x1,b,h] for a,b in lignes]

A('sepulture-annet-desbordes-saint-sauvier-1776-03-14',"La mort d’Annet Desbordes",
 "Annet, laboureur, est enterré à Saint-Sauvier le 14 mars 1776, vers cinquante ans. Son acte est le deuxième de la page.",[60,360,1075,520],
 [('date','La date',"L’an mil sept cent soixante et seize le quatorze mars","La date de l’enterrement.",S(150,1060,[(383,373)],12)),
  ('epoux','Le défunt',"le corps d’Annet Desbordes, laboureur, âgé d’environ cinquante ans, décédé d’hier","",S(150,1060,[(409,398)],12)),
  ('lieu','Son village',"au village des Chez de cette paroisse, a été inhumé dans le cimetière","",S(150,1060,[(436,426)],12)),
  ('temoin','Les témoins',"en présence de Jean […], de François Duté, laboureur, et de Léonard Mayet, journalier","",S(150,1060,[(462,452),(488,478)],12))],
 apports=[['Lu',"La date, l’âge, le métier et le village."]],
 mots=[['Journalier',"Ouvrier payé à la journée."]])

A('sepulture-anne-pinon-saint-sauvier-1782-05-15',"La mort d’Anne Pinon",
 "Veuve d’Annet Desbordes, elle est enterrée le 15 mai 1782, vers cinquante ans. Son acte est en bas de la page.",[60,830,1085,1030],
 [('date','La date',"L’an mil sept cent quatre vingt deux le quinze mai","La date de l’enterrement.",S(170,560,[(848,866)],11)+S(560,1040,[(880,893)],11)),
  ('epoux','La défunte',"le corps de Anne Pinon veuve d’Annet Laborde, laboureur, âgée d’environ cinquante ans","Laborde : c’est la famille Desbordes.",S(170,560,[(875,898)],11)+S(560,1070,[(900,919)],11)),
  ('lieu','Son village',"décédée d’hier au village des Chez de cette paroisse","",S(170,700,[(903,928)],11)),
  ('parent','Son fils',"en présence de François Laborde son fils","",S(170,1060,[(950,984)],11))],
 apports=[['Lu',"La date, l’âge, le mari et le fils."]])

A('sepulture-suzanne-almies-les-hermaux-1792-12-27',"La mort de Suzanne Almiès",
 "Suzanne meurt aux Hermaux le 26 décembre 1792, vers soixante ans. Son acte est le deuxième de la page.",[100,255,1040,440],
 [('epoux','La défunte',"Suzanne Almiès, femme de Jean Vayssade du lieu et paroisse des Hermaux","",S(150,1000,[(308,253)],12)),
  ('epoux','Son métier et son âge',"fournière et âgée d’environ 60 ans","La fournière fait cuire le pain au four du village.",S(150,1000,[(340,285)],12)),
  ('date','La date',"est décédée le 26 et enterrée le 27 décembre 1792 au cimetière des Hermaux","",S(150,1030,[(372,315)],12)+S(150,560,[(402,375)],12))],
 apports=[['Lu',"La date, l’âge, le métier et le mari."]],
 mots=[['Fournière',"Femme qui tient le four à pain."]])

A('mariage-martin-rapinat-1766',"Le mariage de Françoise Rapinat, fille de Pierre",
 "En février 1766, à Saint-Dizier, Françoise Rapinat, fille de Pierre et de Catherine, épouse Jean Martin, meunier. Son acte est sur la page de droite.",[820,440,1360,900],
 [('epoux','Le marié',"Jean Martin, meunier, fils de défunt Antoine Martin et de Marguerite Moreau","",S(865,1330,[(573,548),(594,569)],10)),
  ('epoux','La mariée',"avec Françoise Rapina, fille de Pierre Rapina et de Catherine Aufort, tous de cette paroisse","",S(865,1330,[(615,590),(636,611)],10)),
  ('temoin','Sa famille',"en présence de Léonard Rapina oncle de l’épouse, de Pierre Rapina son père, de Léonard Rapina son frère","Trois Rapinat à la noce.",S(865,1330,[(790,766),(812,788),(833,809)],10))],
 apports=[['Lu',"La date, les mariés, les parents et la famille."],['Lecture incertaine',"Le nom de la mère."]])

A('mariage-pierre-martin-meresse-x-jeanne-francoise-lenglet-iwuy-1760-11-11',"Le mariage de Pierre Martin Méresse et Jeanne Françoise Lenglet",
 "Ils se marient à Iwuy en novembre 1760. Lui est veuf, elle a trente-trois ans. Leur acte occupe le milieu de la page.",[150,680,870,1100],
 [('date','La date',"L’an mil sept cent soixante […] novembre, après la publication des trois bans","",S(190,830,[(718,700)],13)),
  ('epoux','Le marié',"Pierre Martin Méresse, veuf de feue Marie Josèphe Berthin","Il a déjà été marié.",S(190,835,[(757,725),(785,753)],13)),
  ('epoux','La mariée',"Jeanne Françoise Lenglet, fille âgée de trente trois ans","",S(190,835,[(812,782)],13)),
  ('parent','Ses parents',"de Casimir, tisserand, et de feue Marie Dominique Allard","Un ancêtre tisserand de plus.",S(190,835,[(840,813),(868,840)],13)),
  ('temoin','La signature',"Pierre Martin Méresse","Le marié signe, la mariée ne sait pas écrire.",S(190,800,[(1058,1040)],14))],
 apports=[['Lu',"La date, le veuvage, l’âge et les parents de la mariée."]])

A('mariage-jacques-chenu-x-marie-anne-huot-epieds-1725-11-12',"Le mariage de Jacques Chenu et Marie Anne Huot",
 "Le 12 novembre 1725, à Épieds, Jacques épouse Marie Anne. Ce sont les parents d’Angélique, notre ancêtre. Leur acte est en haut de la page.",[150,110,910,610],
 [('date','La date',"L’an mil sept cent vingt cinq le douzième novembre","",S(260,895,[(150,141)],13)),
  ('epoux','Le marié',"Jacques Chenu, fils de Jean Chenu et de défunte Louise Lagnier","",S(240,895,[(238,230),(270,261)],13)),
  ('epoux','La mariée',"Marie Anne Huot, fille des défunts Nicolas Huot et de Magdelaine Seret","Quatre ancêtres sont nommés sur ces lignes.",S(240,895,[(304,293),(337,326)],13)),
  ('temoin','Les signatures',"lesdits conjoints qui ont déclaré ne savoir signer","",S(240,895,[(540,526),(568,556)],12))],
 apports=[['Lu',"La date, les mariés et leurs quatre parents."]])

A('mariage-jean-vayssade-x-suzanne-almies-les-hermaux-1762-10-20',"Le mariage de Jean Vayssade et Suzanne Almiès",
 "Le curé des Hermaux recopie en octobre 1762 le contrat passé chez le notaire. Suzanne, venue de Vébron, vit au village depuis dix ans.",[200,250,990,800],
 [('epoux','Le marié',"Jean Vayssade, fils légitime de Joseph Vayssade et de Françoise Rodier, du lieu des Hermaux","",S(220,965,[(322,298),(388,352)],14)),
  ('epoux','La mariée',"Suzanne Almiès, fille de feus Jean Almiès et Marguerite Lapise, du lieu de Vébron en Cévennes","",S(220,965,[(440,402),(495,458),(545,508)],14)),
  ('lieu','Dix ans aux Hermaux',"ladite Almiès ayant resté environ dix ans au lieu des Hermaux","",S(220,965,[(598,560),(645,610)],14)),
  ('date','Le contrat',"reçu par Maître Reversat, notaire de Saint-Germain, le quinzième octobre mil sept cent soixante deux","",S(220,965,[(692,652),(742,720)],14))],
 apports=[['Lu',"Les parents, le village de Suzanne, le notaire et la date."],['Piste',"Le contrat chez le notaire Reversat reste à trouver."]])

A('mariage-de-francois-amichaud-et-francoise-pasquet-1739',"Le mariage de François Amichaud et Françoise Pasquet",
 "Le 9 février 1739, à Saint-Marien, François épouse une veuve de Préveranges. Leur acte est sur la page de gauche.",[60,390,700,740],
 [('epoux','Le marié',"François Amichaud, fils de feu Louis et de Marguerite Defourneau, de cette paroisse","",S(80,690,[(434,420),(456,440)],10)),
  ('epoux','La mariée',"et Françoise Pasquet, veuve de Jean Jamet, de la paroisse de Préveranges","",S(80,690,[(478,462),(500,482)],10)),
  ('temoin','Les proches',"Marguerite Defourneau mère de l’époux, Gilbert Baudichon son beau-frère, la mère de l’épouse","",S(80,690,[(612,592),(634,614),(656,636)],10))],
 apports=[['Lu',"La date, les mariés et leurs parents."]])

A('mariage-de-louis-gadiot-et-anne-francoise-gaudichon-1743',"Le mariage de Louis Gadiot et Anne Françoise Gaudichon",
 "Ils se marient en juillet 1743. La fin de l’acte, avec les noms, est en haut de la page de droite.",[690,190,1200,440],
 [('epoux','Le marié',"le mariage entre Louis Gadio, majeur, fils de défunt Louis Gadio, vivant manouvrier, et de Marguerite […]","",S(695,1185,[(241,207),(266,232),(294,252)],9)),
  ('epoux','La mariée',"et Anne Françoise Gaudichon, fille majeure d’Antoine Gaudichon et de […] de La Porte","",S(695,1185,[(322,283),(352,307)],9)),
  ('temoin','Les signatures',"Antoine Gaudichon, Claude Gadiot","Le père de la mariée signe.",S(730,1150,[(408,370)],16))],
 apports=[['Lu',"Les mariés et leurs parents."],['Lecture incertaine',"Le nom de la mère du marié."]],
 mots=[['Manouvrier',"Ouvrier payé à la journée."]])

A('bapteme-joseph-vayssade-les-hermaux-1704-07-06',"Le baptême de Joseph Vayssade",
 "Joseph naît aux Hermaux le 6 juillet 1704. Le curé écrit « Beyssade ». Son acte est le troisième de la page.",[60,555,975,740],
 [('epoux','L’enfant et ses parents',"L’an mil sept cent quatre a été baptisé Joseph Beyssade, fils à Pierre et à Catherine Teyssier","",S(80,950,[(600,573),(635,608)],15)),
  ('date','La date',"qui naquit le 6 juillet dite année","",S(420,950,[(631,608)],13)),
  ('temoin','Le parrain et la marraine',"son parrain a été Joseph […] et la marraine Marie Teyssier","La marraine porte le nom de la mère.",S(80,950,[(668,643)],14))],
 apports=[['Lu',"La date et les parents."],['À savoir',"Dans cette région, Vayssade, Veyssade et Beyssade sont le même nom."]])

A('deces-de-martin-prevost-1726',"La mort de Martin Prévost",
 "Martin, manouvrier, meurt le 10 avril 1726. Son acte est au milieu de la page de gauche.",[200,470,750,570],
 [('date','La date',"Le 10 avril mil sept cent vingt six est décédé et enterré","",S(205,725,[(486,497)],9)),
  ('epoux','Le défunt',"dans le cimetière de cette paroisse le sieur Martin Prévost, manouvrier, après avoir reçu tous les sacrements","",S(205,725,[(501,515),(515,530)],9)),
  ('temoin','Les signatures',"Martin Prévost, Louis Prévost","Deux parents signent, dont un autre Martin.",S(205,700,[(548,560)],14))],
 apports=[['Lu',"La date, le métier et la sépulture."]],
 mots=[['Manouvrier',"Ouvrier payé à la journée."]])

A('mariage-dantoine-gaudichon-et-anne-de-la-porte-1712',"Le mariage d’Antoine Gaudichon et Anne de La Porte",
 "Ils se marient le 12 juillet 1712. Leur acte est en bas de la page de gauche, et Antoine signe de sa main.",[205,580,750,770],
 [('date','La date',"Ce jourd’hui douzième de juillet mil sept cent douze","",S(225,750,[(610,597)],10)),
  ('epoux','Le marié',"Antoine Godichon, fils de Jean Godichon, de la paroisse de Rozet-Saint-Albin","",S(225,750,[(630,617)],10)),
  ('epoux','La mariée',"avec Anne de La Porte, fille de Louis de La Porte, de cette paroisse","",S(225,750,[(655,640)],10)),
  ('temoin','La signature',"Antoine Gaudichon","Son père ou un parent signe à côté.",S(225,750,[(752,735)],14))],
 apports=[['Lu',"La date, les mariés et leurs pères."]])

A('mariage-de-louis-micheau-et-marguerite-defourneaux-1703',"Le mariage de Louis Micheau et Marguerite Defourneaux",
 "Ils se marient à la fin de 1703. L’acte est sur la page de gauche, d’une petite écriture serrée.",[200,470,750,590],
 [('epoux','Le marié',"entre Louis Micheau, fils de feu Thomas et de Marie […]","Le nom de sa mère se lit mal.",S(225,745,[(522,511),(545,532)],9)),
  ('epoux','La mariée',"et de Marguerite Defourneaux, fille de […] et de Louise Bonnard","",S(225,745,[(564,549)],9))],
 apports=[['Lu',"Les mariés, le père du marié et la mère de la mariée."],['Lecture incertaine',"La page est difficile : la mère du marié et le père de la mariée."]])

A('mariage-de-martin-prevost-et-louise-de-laitre-1700',"Le mariage de Martin Prévost et Louise de Laistre",
 "Ils se marient le 9 novembre 1700. Toute la page de gauche est leur acte, et Martin le signe.",[110,100,655,520],
 [('date','La date',"Ce jourd’hui neuf novembre 1700","",S(225,650,[(134,130)],11)),
  ('epoux','Le marié',"Martin Prévost, fils de Jean Prévost, manouvrier, et de Simonne Douillet","Deux ancêtres de plus.",S(225,650,[(224,215),(243,234),(262,255)],10)),
  ('epoux','La mariée',"Louise de Laistre, fille de défunt François de Laistre, manouvrier, et de Jeanne Couteau","Elle est de Nanteuil-sur-Ourcq.",S(225,650,[(335,325),(362,350),(385,374)],11))],
 apports=[['Lu',"La date, les mariés et leurs quatre parents."]])

A('mariage-jean-almies-x-marguerite-lapise-vebron-1730-11-16',"Le mariage de Jean Almiès et Marguerite Lapize",
 "Ils se marient à Vébron, dans les Cévennes, le 16 novembre 1730. Leur acte est en bas de la page.",[100,835,950,1010],
 [('date','La date',"Ce jourd’hui 16 novembre 1730, j’ai béni le mariage","",S(130,560,[(863,880)],12)),
  ('epoux','Les mariés',"de Jean Almiès avec Marguerite Lapize, les bans ayant été dûment publiés","",S(560,945,[(880,898)],12)+S(130,560,[(894,908)],12)),
  ('lieu','La promesse',"les parties ayant promis et juré de vivre et mourir dans la religion catholique, apostolique et romaine","Le curé note ce serment : la famille était sans doute d’origine protestante.",S(130,940,[(925,955),(952,983)],12)),
  ('temoin','Les présents',"présents Charles […], Jean Rossel et autres","",S(130,940,[(978,1002)],12))],
 apports=[['Lu',"La date, les mariés et le serment."],['Déduit',"L’origine protestante, à partir du serment demandé."]])

A('mariage-joseph-vayssade-x-francoise-rodier-les-hermaux-1732-01-22',"Le mariage de Joseph Vayssade et Françoise Rodier",
 "Le 22 janvier 1732, Joseph épouse Françoise aux Hermaux. Les lignes du curé montent de gauche à droite.",[100,140,945,640],
 [('date','La date',"Le 22e janvier 1732 j’ai donné","",S(250,900,[(178,150)],14)),
  ('epoux','Les mariés',"la bénédiction nuptiale à Joseph Vayssade et Françoise Roudier, du lieu et paroisse des Hermaux","",S(145,905,[(228,160),(282,210)],16)),
  ('temoin','Les témoins',"en la présence de Joseph Belot, Antoine Roudier, Joseph Boissonnade","",S(145,930,[(462,392),(515,428)],15)),
  ('lieu','Le contrat',"contrat de mariage reçu par Maître Reversat, notaire de Nogaret","",S(145,925,[(565,480),(606,522)],15))],
 apports=[['Lu',"La date, les mariés, les témoins et le notaire."],['Piste',"Le contrat chez le notaire Reversat reste à trouver."]])

A('sepulture-francoise-rodier-les-hermaux-1765-03-21',"La mort de Françoise Rodier",
 "Femme de Joseph Vayssade, elle est enterrée aux Hermaux le 21 mars 1765. Son acte tient en trois lignes au milieu de la page.",[180,530,1050,660],
 [('epoux','La défunte',"Françoise Rodier, femme à Joseph Vayssade des Hermaux","",S(200,1030,[(560,568)],12)),
  ('date','La date',"a été enterrée le vingt un mars mil sept cent soixante cinq","La date de l’enterrement.",S(200,1030,[(598,600),(636,636)],12))],
 apports=[['Lu',"La date et le mari."]])

A('sepulture-joseph-vayssade-les-hermaux-1776-05-26',"La mort de Joseph Vayssade",
 "Joseph meurt le 25 mai 1776, à soixante-dix ans environ. Son acte ouvre la page.",[130,120,1020,270],
 [('epoux','Le défunt',"Joseph Vayssade, âgé de septante ans ou environ","Né en 1704, il en avait en réalité soixante et onze.",S(150,1010,[(150,163)],13)),
  ('date','La date',"est décédé le vingt cinquième mai mil sept cent septante six et enterré le lendemain","",S(150,1010,[(181,196)],13)),
  ('temoin','Les témoins',"présents Antoine Bordy et Antoine Manhe, illettrés","",S(150,1010,[(212,230),(240,245)],13))],
 apports=[['Lu',"La date, l’âge et les témoins."]],
 mots=[['Septante',"Soixante-dix, encore dit ainsi dans le Midi à l’époque."]])

A('naissance-enfant-jean-baptiste-hardy',"La naissance de Julie Georgina Hardy",
 "Julie naît à La Chapelle-sur-Chézy le 6 février 1857. Son acte occupe le haut de la page de gauche.",[300,180,665,545],
 [('parent','Le père',"Jean Baptiste Hardy, âgé de trente ans, berger","Il signe l’acte de sa main.",S(310,660,[(196,196),(218,218)],10)),
  ('date','La naissance',"un enfant du sexe féminin, née hier six février à trois heures du soir","",S(310,660,[(240,240),(262,262)],10)),
  ('parent','La mère',"et de Marie Julie Bourgogne, âgée de vingt-sept ans, son épouse","",S(310,660,[(284,284),(306,306)],10)),
  ('epoux','L’enfant',"les prénoms de Julie Georgina","",S(310,660,[(328,328),(350,350)],10)),
  ('temoin','La signature',"Jean Baptiste Hardy","",S(390,660,[(515,515)],14))],
 apports=[['Lu',"La date, les parents et leurs âges."]])

A('naissance-enfant-jean-baptiste-hardy2',"La naissance de Marie Hardy",
 "Marie naît en août 1851 à l’hospice de Château-Thierry. C’est la sage-femme qui la déclare.",[300,100,720,540],
 [('date','La naissance',"un enfant du sexe féminin née […] dix août à quatre heures du soir, en l’hospice de l’hôtel-Dieu","",S(315,715,[(162,162),(186,186),(210,210)],11)),
  ('parent','Le père',"monsieur Jean Baptiste Hardy, jardinier, âgé de vingt-cinq ans","",S(315,715,[(236,236),(270,270)],11)),
  ('parent','La mère',"et de Marie Louise Bourgogne, âgée de vingt et un ans, son épouse","",S(315,715,[(296,296),(320,320)],11)),
  ('epoux','L’enfant',"les prénoms de Marie","",S(315,715,[(345,345)],11))],
 apports=[['Lu',"La date, le lieu et les parents."]])

A('deces-fils-emile-ernest-hardy',"La mort de Roger Hardi, huit mois",
 "Roger meurt à Saulchery le 29 février 1916, à huit mois. Son acte est en bas de la page de gauche.",[245,465,700,945],
 [('date','La date',"Le vingt neuf février mil neuf cent seize, onze heures et demie du soir","",S(258,690,[(481,481),(510,510)],13)),
  ('epoux','L’enfant',"Roger Henri Hardi, né à Saulchery le vingt huit juin mil neuf cent quinze","",S(258,690,[(540,540)],13)),
  ('parent','Les parents',"fils de Émile Ernest Hardi, garde champêtre, et de Marie Zélia Bourniche","",S(258,690,[(569,569),(599,599)],13)),
  ('lieu','La maison',"est décédé en son domicile, rue principale","",S(258,690,[(629,629)],13)),
  ('temoin','Les signatures',"Lescuyer, Hardi","Son père signe ; le voisin est l’instituteur.",S(260,640,[(905,905)],20))],
 apports=[['Lu',"La date, l’âge, les parents et la rue."]],
 mots=[['Garde champêtre',"Agent de la commune chargé de surveiller les champs."]])

A('naissance-fille-emile-ernest-hardy',"La naissance d’Alice Yvonne Hardi",
 "Alice naît à Ruvet, hameau de Charly, le 2 décembre 1896. Son acte est sur la page de droite, avec une note ajoutée plus tard dans la marge.",[710,60,1255,600],
 [('parent','Le père',"Hardi Émile Ernest, âgé de trente-deux ans, vigneron, domicilié à Ruvet","",S(826,1250,[(209,209),(234,234),(260,260)],12)),
  ('date','La naissance',"un enfant du sexe féminin, né en sa demeure, hier deux décembre à deux heures de l’après-midi","",S(826,1250,[(288,288),(312,312)],11)),
  ('parent','La mère',"Bourniche Marie Zélia, âgée de vingt-trois ans, vigneronne","",S(826,1250,[(336,336),(360,360)],11)),
  ('epoux','L’enfant',"les prénoms de Alice Yvonne","",S(826,1250,[(385,385)],11)),
  ('temoin','Les témoins',"Vincent Alfred, son oncle, et Hardy Jean Baptiste, soixante-dix ans, son grand-père","",S(826,1250,[(408,408),(432,432),(456,456),(480,480)],11)),
  ('date','La note en marge',"Décédée à Enghien-les-Bains (Val-d’Oise) le 31 mars 1977","",[[712,305,822,450]])],
 apports=[['Lu',"La naissance, les parents, les témoins et le décès en 1977."]])

A('naissance-fille2-emile-ernest-hardy',"La naissance de Rosa Henriette Hardi",
 "Rosa naît à Charly le 6 mars 1899. Son acte est au milieu de la page de gauche.",[180,240,730,690],
 [('date','La date',"le six mars [1899], à midi","",S(305,720,[(257,257)],11)),
  ('parent','Le père',"a comparu Hardi Émile Ernest, âgé de trente-trois ans, vigneron","",S(305,720,[(355,355),(379,379)],11)),
  ('parent','La mère',"et de Bourniche Marie Zélia, âgée de vingt-cinq ans, vigneronne","",S(305,720,[(427,427),(450,450)],11)),
  ('epoux','L’enfant',"les prénoms de Rosa Henriette","",S(305,720,[(498,498)],11)),
  ('temoin','Les grands-pères',"Hardi Jean Baptiste, soixante-treize ans, et Bourniche Constant, cinquante-deux ans, vignerons à Saulchery","",S(305,720,[(522,522),(546,546),(570,570),(594,594)],11))],
 apports=[['Lu',"La naissance, les parents et les deux grands-pères."]])

A('naissance-hardy-i-ernest',"La naissance d’Émile Ernest Hardy",
 "Émile Ernest naît à Blesmes le 14 avril 1864. Son acte est en haut de la page de gauche.",[150,130,680,640],
 [('date','La date',"L’an mil huit cent soixante quatre, le quatorzième jour du mois d’avril","",S(265,665,[(155,155),(180,180)],11)),
  ('parent','Le père',"Jean Baptiste Hardy, âgé de trente-sept ans, berger","",S(265,665,[(296,296),(321,321)],11)),
  ('parent','La mère',"et de Marie Julie Bourgogne, âgée de trente-quatre ans, son épouse","",S(265,665,[(372,372),(397,397)],11)),
  ('epoux','L’enfant',"les prénoms de Émile Ernest","",S(265,665,[(447,447)],11)),
  ('temoin','La signature',"Hardy","Le père signe, à côté de l’instituteur.",S(270,665,[(608,608)],18))],
 apports=[['Lu',"La date, le lieu, les parents et leurs âges."]])

A('naissance-frederic-hardy-1813',"La naissance de Frédéric Hardy",
 "Frédéric naît à Nogent-l’Artaud le 18 août 1813. Son acte est en bas de la page de gauche.",[250,640,705,890],
 [('date','La date',"Du dix huit août mil huit cent treize […] né aujourd’hui à neuf heures du matin","",S(262,700,[(664,676),(768,780),(801,805)],13)),
  ('epoux','L’enfant',"Frédéric","",S(340,480,[(765,768)],16)),
  ('parent','Les parents',"fils de Louis Germain Hardy, manouvrier, et de Victoire Léocade Garnier, sa femme","",S(262,700,[(801,808),(836,840)],13))],
 apports=[['Lu',"La date et les parents."]])

A('bapteme-jean-antoine-hardy-1747-09-18-pavant',"Le baptême de Jean Antoine Hardy",
 "Jean Antoine naît et est baptisé à Pavant le 18 septembre 1747. Son acte est le premier de la page de droite.",[745,385,1215,575],
 [('date','La date',"Jean Antoine, né et baptisé ce dix huit septembre","",S(757,1200,[(398,420)],10)),
  ('parent','Les parents',"fils de Pierre Antoine Hardy, berger, et de Françoise Mangon, sa femme","",S(757,1200,[(420,445),(442,467)],10)),
  ('temoin','Le parrain',"le parrain Jean Mongrolle, garçon de la paroisse de Romilly","",S(757,1200,[(463,489)],10)),
  ('temoin','La marraine',"la marraine Dame Madeleine Dupré, épouse de Monsieur Thibert, marchand","Elle signe de sa main.",S(757,1200,[(486,514),(534,546)],11))],
 apports=[['Lu',"La date, les parents, le parrain et la marraine."]])

A('mariage-hardy-mauclere-1773-01-11-nogent-l-artaud',"Le mariage de Jean Antoine Hardy et Marie Catherine Mauclère",
 "Ils se marient à Nogent-l’Artaud le lundi 11 janvier 1773. L’acte commence en haut de la page de droite.",[755,40,1375,300],
 [('date','La date',"L’an mil sept cent soixante treize, le lundi onze janvier","",S(770,1330,[(72,56)],12)),
  ('epoux','Le marié',"Jean Antoine Hardy, âgé d’environ vingt-six ans, fils de Pierre Antoine Hardy, berger, et de Marie Françoise Mangon","",S(770,1355,[(94,75),(119,99),(142,122)],11)),
  ('epoux','La mariée',"Marie Catherine Mauclère, âgée d’environ dix-neuf ans, fille de Louis, maréchal, et de défunte Marie Françoise […]","Le nom est difficile à lire ; elle a perdu sa mère.",S(770,1340,[(165,145),(190,170),(214,194)],11))],
 apports=[['Lu',"La date, les mariés, leurs âges et leurs parents."],['À savoir',"La page suivante porte la suite de l’acte et les signatures."]],
 mots=[['Maréchal',"Maréchal-ferrant, le forgeron qui ferre les chevaux."]])

A('deces-louis-germain-gabriel-hardy-1846-08-07-la-chapelle-sur',"La mort d’un soldat en convalescence",
 "Louis Germain Gabriel, soldat, était en convalescence chez les siens à La Chapelle-sur-Chézy. Il meurt à l’hospice de Château-Thierry en août 1846. Cette copie de l’acte est sur la page de droite.",[770,110,1260,500],
 [('epoux','Le soldat',"Louis Germain Gabriel Hardy, chasseur au […] régiment d’infanterie légère","",S(785,1245,[(282,289),(302,310)],10)),
  ('lieu','La convalescence',"domicilié en ce moment à La Chapelle-sur-Chézy où il était en convalescence, âgé de vingt cinq ans et demi","",S(785,1245,[(322,330),(340,350)],9)),
  ('parent','Les parents',"fils du sieur Louis Germain Hardy, manouvrier, et de Dame Victoire Garnier","",S(785,1245,[(360,370),(380,390)],9)),
  ('date','La mort',"est décédé à Château-Thierry le jour d’hier, sept août, à onze heures du matin, en l’hospice de l’Hôtel-Dieu","",S(785,1245,[(400,412),(420,432)],9))],
 apports=[['Lu',"La date, le lieu, l’âge, le régiment et les parents."],['Piste',"Le dossier militaire du soldat peut dire de quoi il est mort."]])

A('mariage-victoire-eleonore-hardy-bourgeois-1846-10-14-la-chap',"Le mariage de Victoire Éléonore Hardy",
 "Victoire épouse François Gustave Bourgeois à La Chapelle-sur-Chézy le 14 octobre 1846, deux mois après la mort de son frère.",[250,120,1275,780],
 [('date','La date',"L’an mil huit cent quarante six, le quatorzième jour du mois d’octobre","",S(262,660,[(500,498),(524,520)],12)),
  ('epoux','Le marié',"François Gustave Bourgeois, berger, âgé de vingt-deux ans, né à Villiers-sur-Marne","",S(262,660,[(604,598),(625,620),(644,640)],10)),
  ('epoux','La mariée',"Victoire Éléonore Hardy, âgée de vingt-quatre ans, domestique, née à Nogent-l’Artaud le trois octobre 1822","",S(790,1260,[(157,165),(177,185),(197,205)],10)),
  ('parent','Ses parents',"fille de Louis Germain Hardy, âgé de cinquante cinq ans, manouvrier, et de défunte Victoire Léocade Garnier","",S(790,1260,[(218,225),(238,246),(258,266),(278,285)],10))],
 apports=[['Lu',"La date, les mariés, leurs âges et le père de la mariée."]])

A('table-decenale-deces-emile-hardi',"Émile et Roger dans la table des décès",
 "La table classe par ordre alphabétique les morts de la commune sur dix ans. Deux Hardi se suivent sur la page de gauche.",[55,650,685,825],
 [('epoux','Émile Ernest',"Hardi Émile Ernest, 3 avril 1921","",[[60,722,682,752]]),
  ('parent','Roger Henri',"Hardi Roger Henri, 29 février 1916","Son fils, mort à huit mois.",[[60,754,682,782]])],
 apports=[['Lu',"La date de l’acte de décès de chacun."]])

A('table-decenale-deces-henri-hardy',"Henri Louis dans la table des décès",
 "La table classe par ordre alphabétique les morts de la commune sur dix ans.",[55,620,690,720],
 [('epoux','Henri Louis',"Hardy Henri Louis, 1er mai 1929","Il meurt à trente-cinq ans.",[[60,655,682,686]])],
 apports=[['Lu',"La date de l’acte de décès."]])

A('registre-matricule-hardy-louis',"La fiche militaire d’Henri Louis Hardy",
 "Charcutier, soldat depuis 1913, sergent en 1917, prisonnier en Allemagne : sa fiche raconte six ans de service.",[115,140,890,1170],
 [('epoux','L’état civil',"Né le 9 juillet 1893 à Charly-sur-Marne, charcutier, fils de Émile Ernest et de Bourniche Marie Zélia","",[[140,158,610,282]]),
  ('lieu','Son portrait',"Cheveux blond foncé, yeux gris, visage rond, 1 mètre 68, bras gauche de travers","",[[614,168,880,298]]),
  ('date','La guerre',"Caporal le 19 juillet 1914 […] passé au 248e régiment d’infanterie le 29 octobre 1915 […] sergent le 27 avril 1917","",[[136,495,612,610]]),
  ('date','La capture',"Disparu le 29 octobre 1917 au bois le Chaume, prisonnier de guerre […] en captivité à Meschede. Évadé d’Allemagne","La fiche note qu’il s’est évadé, et qu’il est de retour le 8 novembre 1918.",[[136,612,612,668]]),
  ('date','La mort',"Décédé à Château-Thierry le 1er mai 1929","",[[120,806,612,850]])],
 apports=[['Lu',"Naissance, métier, signalement, unités, captivité et décès."]])

A('fiche-croix-rouge-henri-hardy-index',"La fiche de la Croix-Rouge",
 "Pendant la guerre, la Croix-Rouge de Genève tenait un fichier des prisonniers. Cette fiche renvoie à leurs listes.",[60,400,910,1160],
 [('epoux','Le prisonnier',"Hardy Henri","",[[170,440,800,700]]),
  ('lieu','Son grade et son unité',"Sergent, 248e d’infanterie","",[[65,790,620,880]]),
  ('date','Les numéros de listes',"P 74378, P 78165","Ils renvoient aux registres des prisonniers à Genève.",[[385,935,915,1170]])],
 apports=[['Lu',"Le grade, l’unité et les numéros."],['Piste',"Les registres de la Croix-Rouge peuvent donner le camp et les dates."]])

A('journal-248e-ri-1917-10-29',"Le jour de sa capture, dans le journal du régiment",
 "Le 29 octobre 1917, le jour où Henri disparaît, le 248e régiment raconte une attaque au bois le Chaume, près de Verdun.",[40,105,700,840],
 [('date','Le bombardement',"De 15 h à 15 h 30, le bombardement ennemi par gros calibre devient très violent","",[[232,108,695,192]]),
  ('lieu','La contre-attaque',"la contre-attaque est fixée à 20 h 30","",[[232,340,700,460]]),
  ('date','La nuit',"Ce n’est qu’à 22 h 30 que le signal de la contre-attaque est donné […] les feux des mitrailleuses ennemies empêchent toute progression à droite","",[[232,605,702,760]])],
 apports=[['Lu',"Le déroulement du jour de sa disparition."],['Déduit',"Le journal ne nomme pas Henri ; le lien vient de la date et du lieu de sa fiche."]])

M45,_a,_b=montage('Mariage-Hardy-Mangon-1745-montage.jpg',[(SI+'mariage-hardy-mangon-1745-01-12-pavant-1.jpg',(986,1114,1700,1264)),(SI+'mariage-hardy-mangon-1745-01-12-pavant-2.jpg',(350,107,1000,857))])
A('mariage-hardy-mangon-1745-01-12-pavant',"Le mariage de Pierre Antoine Hardy et Marie Françoise Mangon",
 "Leur acte commence tout en bas d’une page, le 12 janvier 1745, et continue en haut de la suivante. Les deux morceaux sont mis bout à bout.",[0,0,1094,1400],
 [('date','La date',"Ce jourd’hui douze janvier mil sept cent quarante cinq, après les fiançailles…","",[[160,48,1050,140]]),
  ('epoux','Le marié',"Antoine, fils de feu Pierre Hardy, vivant potier de terre, et de Jeanne Vallé","Les deux plus anciens Hardy connus.",S(12,988,[(600,622)],17)),
  ('epoux','La mariée',"Marie Françoise, fille de feu Jacques Mangon, vivant laboureur, et de Jeanne […]","Le nom de sa mère se lit mal.",S(12,988,[(645,668),(686,707)],17)),
  ('lieu','D’où elle vient',"de la paroisse de Jouarre","",S(12,988,[(732,754)],17))],
 apports=[['Lu',"La date, les mariés et leurs quatre parents."]],
 aide="Les deux pages entières sont dans « Actes ».",f=M45)

A('sepulture-antoine-jacques-hardy-1746-10-01-pavant',"La mort d’Antoine Jacques Hardy, sept mois",
 "Antoine Jacques meurt à sept mois, à Pavant. Son enterrement ouvre la page de droite, le 1er octobre 1746.",[760,75,1190,260],
 [('epoux','L’enfant',"Antoine Jacques […] âgé d’environ sept mois","",S(768,1165,[(94,124)],10)),
  ('parent','Les parents',"fils de Pierre Antoine Hardy, pasteur du troupeau […] de cette paroisse, et de Marie Françoise Mangon","Le père est berger.",S(768,1165,[(120,148),(143,170)],10)),
  ('date','L’enterrement',"mort d’hier et enterré le premier octobre","",S(768,1165,[(164,188)],10))],
 apports=[['Lu',"L’âge, les parents et la date."]])

A('table-decenale-mariage-hardy-bourniche',"Le mariage d’Émile et Marie Zélia dans la table",
 "La table classe les mariages de la commune sur dix ans. Leur ligne est en bas de la page de gauche.",[150,770,695,860],
 [('epoux','Les mariés',"Hardi Émile Ernest, Bourniche Marie Zélia, 27 décembre 1890","",[[155,792,690,852]])],
 apports=[['Lu',"La date du mariage."]],
 mots=[['Xbre',"Décembre : le dixième mois de l’ancien calendrier romain."]])

A('table-decenale-naissance-esnest-hardy',"La naissance d’Émile dans la table",
 "La table classe les naissances de la commune sur dix ans. Sa ligne est sur la page de droite.",[715,420,1265,520],
 [('epoux','Émile Ernest',"Hardy Ernest Émile, 14 avril 1864","La table inverse ses deux prénoms.",[[720,452,1262,488]])],
 apports=[['Lu',"La date de naissance."]])

A('table-decenale-mariage-henri-hardy',"Le mariage d’Henri Louis et Ernestine dans la table",
 "La table classe les mariages de la commune sur dix ans. Leur ligne est sur la page de gauche.",[60,450,690,550],
 [('epoux','Les mariés',"Hardy Henri Louis, Michiel Ernestine Julia, 14 mars 1917","Il est alors sergent au front ; sept mois plus tard il est prisonnier.",[[65,460,680,522]])],
 apports=[['Lu',"La date du mariage."]])

A('table-decenale-naissance-henri-louis-hardy-hardi',"Les trois enfants Hardi dans la table",
 "La table classe les naissances de la commune sur dix ans. Alice, Henri Louis et Rosa se suivent sur la page de gauche.",[145,355,700,450],
 [('epoux','Henri Louis',"Hardi Henri Louis, 9 juillet 1893","",[[148,397,695,428]]),
  ('parent','Ses sœurs',"Hardi Alice Yvonne, 2 décembre 1896 ; Hardi Rosa Henriette, 6 mars 1899","",[[148,366,695,397],[148,428,695,459]])],
 apports=[['Lu',"Les trois dates de naissance."]])

A('naissance-marie-hardy-1851',"La naissance de Marie Hardy : le début de l’acte",
 "L’acte de Marie commence en bas de la page de droite, à la mairie de Château-Thierry, le 11 août 1851.",[720,610,1255,800],
 [('date','La date',"L’an mil huit cent cinquante et un, le onzième jour du mois d’août à onze heures du matin","",S(826,1248,[(622,625),(648,650)],11)),
  ('lieu','La mairie',"de la ville de Château-Thierry […] est comparue madame Augustine Julienne","La suite, à la page suivante, donne les parents.",S(826,1248,[(722,722),(746,746),(772,772)],11))],
 apports=[['Lu',"La date et le lieu."]])

A('recensement-saint-cyr-1891',"Les Michiel à Saint-Cyr en 1891",
 "Le recensement liste les habitants maison par maison. Le foyer de Pierre Michiel est vers le bas de la page de gauche.",[60,150,660,850],
 [('parent','Le père',"Michiel Pierre, […] ans, né en Italie, chef","",[[195,688,645,718]]),
  ('parent','Sa femme',"Crapart Blanche, femme","",[[195,718,645,746]]),
  ('epoux','Leur fille',"Michiel Ernestine, enfant","La future femme d’Henri Louis Hardy.",[[195,744,645,772]]),
  ('temoin','Un nourrisson',"Bocquin Charlotte, quelques mois, nourrisson","La famille élève un bébé en nourrice.",[[195,772,645,800]])],
 apports=[['Lu',"La composition du foyer."],['Lecture incertaine',"La page est très pâle : les âges et le métier se lisent mal."]])

A('recensement-saint-cyr-1896',"Les Michiel à Saint-Cyr en 1896",
 "Cinq ans plus tard, la famille compte deux enfants. Elle est sur la page de droite.",[730,100,1330,1000],
 [('parent','Les parents',"Michiel Pierre, chef ; Crapart Blanche, femme","",[[862,628,1250,652],[862,652,1250,680]]),
  ('epoux','Les enfants',"Michiel Ernestine, enfant ; Michiel Ernest, 4 ans","",[[862,680,1250,705],[862,705,1250,732]])],
 apports=[['Lu',"La composition du foyer."]])

A('recensement-saint-cyr-1901-michiel',"Les Michiel à Saint-Cyr en 1901",
 "Le père est chauffeur, trois enfants sont là, et la famille garde encore un nourrisson.",[820,150,1330,900],
 [('parent','Les parents',"Michiel Pierre, 37 ans, chef, chauffeur ; Crapart Blanche, femme","Le chauffeur entretient le feu des chaudières à la papeterie.",[[866,706,1310,736],[866,736,1310,764]]),
  ('epoux','Les enfants',"Michiel Ernestine ; Michiel Ernest ; Michiel Pauline, 9 mois","",[[866,764,1310,792],[866,792,1310,818],[866,818,1310,846]]),
  ('temoin','Le nourrisson',"un enfant en nourrice","",[[866,846,1310,874]])],
 apports=[['Lu',"Les parents, les trois enfants et le nourrisson."]])

A('recensement-saint-cyr-1901-crapart',"Émile Crapart en 1901",
 "Le frère de Blanche vend du vin à Saint-Cyr, et Augustine Riverain, notée comme sa femme, tient l’épicerie.",[820,150,1340,740],
 [('parent','Le chef de famille',"Crapart Émile, chef, marchand de vin, patron","",[[866,572,1330,600]]),
  ('parent','La femme',"Riverain Augustine, femme, épicière","",[[866,604,1330,632]]),
  ('epoux','La maison',"Crapart René, fils ; Riverain Nathalie, belle-sœur","",[[866,634,1330,662],[866,662,1330,690]])],
 apports=[['Lu',"Le métier et la composition du foyer."],['Lecture incertaine',"Les âges se lisent mal."]])

A('recensement-saint-cyr-1911-crapart',"Émile Crapart, hôtelier en 1911",
 "Dix ans plus tard, Émile est devenu hôtelier.",[780,130,1340,760],
 [('parent','Le chef de famille',"Crapart Émile, chef, hôtelier, patron","",[[866,640,1300,672]]),
  ('parent','Sa femme',"Riverain Augustine, femme","",[[866,672,1300,700]]),
  ('epoux','Leur fils',"Crapart René, fils","",[[866,700,1300,728]])],
 apports=[['Lu',"Le métier et la composition du foyer."]])

A('deces-blanche-crapart-1911',"La mort de Blanche Crapart",
 "La mère d’Ernestine meurt à Saint-Cyr-sur-Morin en octobre 1911, à quarante-cinq ans. Son acte commence en bas de la page de droite.",[710,600,1345,920],
 [('date','La date',"L’an mil neuf cent onze, le vendredi vingt octobre","",S(885,1330,[(630,630),(654,654)],12)),
  ('temoin','Les déclarants',"Crapart Émile Augustin, âgé de quarante-deux ans, hôtelier, frère de la défunte, et un voisin papetier","",S(885,1330,[(724,724),(748,748),(772,772),(796,796),(820,820)],12)),
  ('epoux','La défunte',"Crapart Blanche Désirée, âgée de quarante cinq ans","La suite de l’acte est à la page suivante.",S(885,1330,[(877,877)],13))],
 apports=[['Lu',"La date, les déclarants et l’âge."]])

A('naissance-pauline-michiel-1900',"La naissance de Pauline Michiel",
 "La petite sœur d’Ernestine naît en septembre 1900. Son acte commence tout en bas de la page.",[700,770,1345,985],
 [('epoux','L’enfant',"N° 39, naissance Michiel Pauline Adèle, 21 septembre","",[[712,788,845,918]]),
  ('date','Le début de l’acte',"L’an mil neuf cent […] septembre, à huit heures du soir […] commune de Saint-Cyr-sur-Morin","Le reste est à la page suivante.",S(858,1330,[(803,803),(829,829),(856,856),(886,886)],13))],
 apports=[['Lu',"Le nom, la date et le lieu."]])

A('deces-adeline-crapart-1922',"La mort d’Adeline Crapart",
 "La sœur de Blanche meurt à l’hospice de Rebais en novembre 1922. Son acte est recopié à Verdelot, en haut de la page de gauche.",[130,70,680,310],
 [('date','La mort',"Le quatorze novembre mil neuf cent vingt deux […] est décédée à l’hospice de Rebais","",S(255,665,[(90,90),(118,118),(149,149)],14)),
  ('epoux','La défunte',"Adeline Adèle Crapart, sans profession, née à Nogent-l’Artaud le vingt octobre 1860","",S(255,665,[(187,187),(222,222)],15)),
  ('parent','Sa famille',"fille de Éloi François Crapart et de Marguerite Adeline Mareau […] veuve de Marie Félix Galbois","",S(255,665,[(254,254),(284,284),(314,314)],14))],
 apports=[['Lu',"La date, la naissance, les parents et le mari."]])

A('deces-jacques-crapart-1829',"La mort de Jacques Crapart",
 "Jacques Antoine Eustache meurt à Choisy en janvier 1829. Son acte est le second de la page de droite.",[610,370,1070,700],
 [('date','La date',"L’an mil huit cent vingt neuf, le samedi dix janvier","",S(688,1060,[(390,390),(410,410)],10)),
  ('temoin','Les déclarants',"Jean Pierre Crapart, charron […]","Son fils, charron comme lui.",S(688,1060,[(430,430),(450,450)],10)),
  ('epoux','Le défunt',"Jacques Antoine Eustache Crapart, charron […] né à […] mil sept cent cinquante huit, fils d’Antoine et de Louise Lemaire […] marié à Marie Jeanne Camus","",S(688,1060,[(515,515),(538,538),(560,560),(582,582),(604,604)],10))],
 apports=[['Lu',"La date, les parents et la femme."],['Lecture incertaine',"La reproduction est très contrastée."]])

A('naissance-francois-eloi-crapart-1830',"La naissance de François Éloi Crapart",
 "Le grand-père de Blanche naît à Choisy le 29 octobre 1830. Son acte est le second de la page de gauche.",[130,300,610,690],
 [('date','La date',"L’an mil huit cent trente, le vendredi vingt neuf octobre","",S(255,600,[(318,318),(345,345)],12)),
  ('parent','Le père',"Jean Pierre Crapart, charron […] âgé de trente ans","",S(255,600,[(372,372),(398,398)],12)),
  ('parent','La mère',"de son légitime mariage avec Denise Suzanne Camus, son épouse, âgée de vingt quatre ans","",S(255,600,[(450,450),(476,476)],12)),
  ('epoux','L’enfant',"les prénoms de François Éloi","",S(255,600,[(502,502)],12))],
 apports=[['Lu',"La date et les parents."]])

A('bapteme-jacques-crapart-1758',"Le baptême de Jacques Crapart",
 "Jacques Antoine Eustache naît et est baptisé le 20 septembre 1758. Son acte est sur la page de droite.",[710,250,1345,550],
 [('date','La date',"L’an mil sept cent cinquante huit le vingt septembre Jacques Antoine Eustache, né d’aujourd’hui","",S(725,1335,[(275,260),(303,290)],13)),
  ('parent','Les parents',"du légitime mariage d’Antoine Crapart le jeune, charron, et de Louise Le Maire","",S(725,1335,[(335,322),(365,352)],13)),
  ('temoin','Le parrain et la marraine',"le parrain Jacques Antoine Crapart […] la marraine Marie Magdeleine Le Fèvre","",S(725,1335,[(425,412),(455,442)],13))],
 apports=[['Lu',"La date, les parents et le métier du père."]],
 mots=[['Charron',"L’artisan qui fabrique les roues et les charrettes."]])

A('mariage-marot-lambert-1838',"Le remariage de Claude Ponce Marot",
 "Veuf à cinquante-trois ans, Claude Ponce se remarie à Nogent-l’Artaud le 24 décembre 1838. L’acte commence sur la page de gauche.",[145,430,720,880],
 [('date','La date',"L’an mil huit cent trente huit, le vingt quatrième jour du mois de décembre","",S(258,705,[(442,442),(466,466)],11)),
  ('epoux','Le marié',"Claude Ponce Marot, âgé de cinquante trois ans […] né à Citry le trois octobre 1784","",S(258,705,[(566,566),(590,590)],11)),
  ('parent','Sa première femme',"veuf en premières noces de défunte Marie Marguerite Robinet","",S(258,705,[(640,640),(665,665)],11)),
  ('epoux','La mariée',"Et Marie Hélène Lambert, âgée de cinquante et un ans","",S(258,705,[(838,838)],11))],
 apports=[['Lu',"La date, les mariés, leurs âges et le veuvage."]])

A('deces-claude-ponce-marot-1861',"La mort de Claude Ponce Marot",
 "Il meurt à Nogent-l’Artaud le 1er janvier 1861. C’est le premier acte de l’année, sous le titre du registre.",[690,375,1205,860],
 [('date','La date',"L’an mil huit cent soixante et un, le premier jour du mois de janvier","",S(750,1195,[(388,388),(410,410)],11)),
  ('temoin','Les déclarants',"[…] Delétain, cultivateur, et Éloi François Crapart, âgé de trente un ans, charron","Crapart est le mari de sa petite-fille.",S(750,1195,[(502,502),(524,524)],11)),
  ('epoux','Le défunt',"Claude Ponce Marot, âgé de soixante seize ans, propriétaire […] né à Citry, le trois octobre 1784","",S(750,1195,[(567,567),(589,589),(611,611)],11)),
  ('parent','Sa famille',"marié en secondes noces à Marie Hélène Lambert […] fils des défunts François Marot et Catherine Geneviève Mayeur","",S(750,1195,[(633,633),(656,656),(678,678)],11))],
 apports=[['Lu',"La date, l’âge, la naissance, la femme et les parents."]])

A('matricule-louis-jules-crapart',"La fiche militaire de Louis Jules Crapart",
 "Le frère de Blanche a fait son service dans l’infanterie. La fiche donne ses parents et les communes où il a vécu.",[80,100,830,900],
 [('epoux','L’état civil',"Crapart Louis Jules, né en octobre 1864 à Verdelot […] charretier, fils de Éloi et de Marie Marguerite […]","",[[86,188,560,360]]),
  ('date','Le service',"au 131e régiment d’infanterie […] passé dans la réserve le 1er novembre 1889","",[[128,540,560,612],[128,768,508,800]]),
  ('lieu','Ses domiciles',"Verdelot […] Jouarre […] Nogent-l’Artaud […] Lizy-sur-Ourcq","La liste suit ses déménagements.",[[560,818,822,905]])],
 apports=[['Lu',"Les parents, le métier, le régiment et les communes."],['Lecture incertaine',"L’écriture est pâle sur la reproduction."]])

A('naissance-marie-louise-bourgogne-1829',"La naissance de Marie Louise Bourgogne",
 "Elle naît à Saint-Eugène en octobre 1829. Son acte commence en bas de la page de droite.",[700,780,1275,935],
 [('epoux','L’enfant',"N° 7, naissance de Marie Louise Bourgogne, née le 23 octobre","",[[704,788,808,900]]),
  ('date','La date',"L’an mil huit cent vingt neuf, le vingt troisième jour du mois d’octobre","",S(832,1265,[(806,800),(828,822)],11)),
  ('parent','Le père',"A comparu François Rémy Bourgogne, âgé de vingt neuf ans, vigneron, demeurant à Saint-Eugène","La suite, avec la mère, est à la page suivante.",S(832,1265,[(896,890),(918,912)],11))],
 apports=[['Lu',"La date, le lieu et le père."]])

A('mariage-bourgogne-tillois-1834',"Le second mariage de François Rémy Bourgogne",
 "Veuf, le vigneron se remarie à Saint-Eugène le 23 juillet 1834. L’acte commence sur la page de droite.",[710,585,1300,865],
 [('date','La date',"L’an mil huit cent trente quatre, le vingt trois juillet, huit heures du soir","",S(828,1295,[(600,602),(622,624)],11)),
  ('epoux','Le marié',"François Rémy Bourgogne, âgé de trente quatre ans, vigneron […] né en ladite commune le treize germinal an huit","",S(828,1295,[(702,704),(738,740),(759,761)],11)),
  ('parent','Ses parents',"fils majeur de défunt Claude Bourgogne […] et de Marie Françoise Bourgogne","",S(828,1295,[(783,785),(806,808),(829,831)],11))],
 apports=[['Lu',"La date, l’âge, la naissance et les parents du marié."],['À savoir',"La mariée, Marie Thérèse Tillois, est nommée dans la marge."]])

A('matricule-louis-constant-bourniche',"La fiche militaire de Louis Constant Bourniche",
 "Né en 1847, il est de la génération de la guerre de 1870. Sa fiche tient sur une ligne du registre, à gauche et à droite.",[40,390,1350,585],
 [('epoux','L’état civil',"Bourniche Louis Constant, fils de Louis Prosper Constant et de Masson Marie Louise Joséphine […] né le 16 mars 1847 à La Chapelle-sur-Chézy","",[[155,390,560,482]]),
  ('lieu','Son portrait',"Cultivateur à Essômes […] yeux gris, front haut, nez petit, visage ovale","",[[155,482,560,548]]),
  ('date','La dispense',"Dispensé à titre de soutien de famille […] passé dans l’armée territoriale le 30 juin 1877","",[[940,415,1012,578],[1228,390,1345,550]])],
 apports=[['Lu',"Les parents, la naissance, le métier et la dispense."]],
 mots=[['Soutien de famille',"Celui dont le travail fait vivre les siens ; il est dispensé de tout ou partie du service."]])

A('matricule-sosthene-hardy',"La fiche militaire de Sosthène Hardy",
 "Berger comme son père, Sosthène est un fils de Jean-Baptiste Hardy et de Julie Bourgogne.",[150,645,700,815],
 [('epoux','L’état civil',"Hardy Sosthène Baptiste, né à Saint-Eugène, fils de Jean Baptiste et de Bourgogne Julie","",[[182,645,520,745]]),
  ('lieu','Son portrait',"Yeux gris bleu, nez long, visage ovale, marqué de rousseurs ; 1 mètre 64, berger","",[[182,748,640,808]]),
  ('date','La décision',"Dispensé du service d’activité en temps de paix. Bon pour le service auxiliaire","",[[448,695,566,790]])],
 apports=[['Lu',"Les parents, le métier, le portrait et la décision."]])

A('bapteme-claude-ponce-marot-1784',"Le baptême de Claude Ponce Marot",
 "Né le 3 octobre 1784, il est baptisé le lendemain. La suite de son acte ouvre la page de droite.",[715,25,1325,290],
 [('epoux','L’enfant',"Claude Ponce, fils de légitime","",S(722,1310,[(88,50)],13)),
  ('parent','Les parents',"mariage de François Marot, berger, et de Catherine Geneviève Mayeur, ses père et mère, de cette paroisse","",S(722,1310,[(118,80),(140,102),(165,128)],11)),
  ('temoin','Le parrain et la marraine',"le parrain a été Claude […] Leroux […] la marraine Catherine Angélique Baudin","",S(722,1310,[(213,177),(237,201)],11))],
 apports=[['Lu',"Les parents et le métier du père."]])

A('bapteme-louis-francois-bourniche-1791',"Le baptême de Louis François Bourniche",
 "Louis François est baptisé le 23 mai 1791, né de la veille. Son acte est le second de la page de droite.",[755,420,1215,620],
 [('date','La date',"L’an mil sept cent quatre vingt onze, le lundi vingt trois du mois de mai","",S(768,1200,[(442,424),(464,446)],11)),
  ('epoux','L’enfant',"Louis François, né de la veille","",S(768,1200,[(488,470)],11)),
  ('parent','Les parents',"du légitime mariage de Louis François Bourniche et de Catherine Constance Hubier","",S(768,1200,[(510,492),(532,514)],11)),
  ('temoin','Le parrain et la marraine',"le parrain a été Étienne Vignon […] la marraine Geneviève Bourniche","",S(768,1200,[(554,536),(576,558)],11))],
 apports=[['Lu',"La date, les parents, le parrain et la marraine."]])

A('mariage-bourgogne-petit-1824',"Le mariage de François Rémy Bourgogne et Marie Louise Petit",
 "Le vigneron de Saint-Eugène épouse Marie Louise, couturière, en février 1824. Ce sont les parents de Marie Julie.",[250,500,1280,880],
 [('date','La date',"L’an mil huit cent vingt quatre, le onzième jour du mois de février","",S(262,705,[(522,522),(545,545)],12)),
  ('epoux','Le marié',"Bourgogne François Rémi, vigneron […] fils de défunt Claude Bourgogne, décédé en février 1806, et de Marie Françoise Bourgogne","",S(262,705,[(638,640),(660,662),(683,685),(706,708)],11)),
  ('epoux','La mariée',"demoiselle Marie Louise Petit, âgée de vingt sept ans, couturière, fille d’Étienne Petit, vigneron, et de Marie Louise Titon","",S(262,705,[(768,768),(792,792),(815,815),(838,838)],11))],
 apports=[['Lu',"La date, les mariés, leurs métiers et leurs parents."],['À savoir',"La page de droite porte la déclaration du mariage et les signatures."]])

A('deces-marie-francoise-bourgogne-1842',"La mort de Marie Françoise Bourgogne",
 "La mère de François Rémy meurt à Saint-Eugène le 10 janvier 1842, à soixante-treize ans. Son acte est en bas de la page de droite.",[710,775,1290,905],
 [('epoux','La défunte',"N° 2, décès de Marie Françoise Bourgogne, du 10 janvier 1842, âgée de 73 ans","",[[716,778,842,892]]),
  ('date','La date',"L’an mil huit cent quarante deux, le dixième jour du mois de janvier, à neuf heures du matin","",S(850,1282,[(800,802),(822,824)],11)),
  ('temoin','Les déclarants',"ont comparu Joseph Lefevre, âgé de soixante sept ans, vigneron, et Georges Doulet […]","La suite de l’acte est à la page suivante.",S(850,1282,[(878,880),(895,897)],9))],
 apports=[['Lu',"La date, l’âge et les déclarants."]])

M19,_a,_b=montage('Mariage-Leblanc-Carlier-1819-montage.jpg',[(SI+'mariage-de-charles-francois-leblanc-et-lucie-carlier-1819-1.jpg',(1150,395,2115,1425)),(SI+'mariage-de-charles-francois-leblanc-et-lucie-carlier-1819-2.jpg',(240,95,1205,385))])
A('mariage-de-charles-francois-leblanc-et-lucie-carlier-1819',"Le mariage de Charles François Leblanc et Lucie Carlier",
 "Ils se marient à Hordain le 17 mars 1819. L’acte commence sur une page et finit à la suivante : les deux morceaux sont mis bout à bout.",[0,0,1013,1400],
 [('date','La date',"L’an mil huit cent dix neuf, le dix sept du mois de mars à huit heures du matin","",S(122,1005,[(43,13),(78,48)],16)),
  ('epoux','Le marié',"Charles François Leblanc, âgé de vingt un ans, journalier […] fils mineur assisté de François Leblanc son père, journalier, et d’Albertine Tison sa mère","",S(122,1005,[(152,110),(187,145),(222,180),(257,215)],15)),
  ('epoux','La mariée',"Lucie Joseph Carlier, âgée de vingt un ans, journalière […] fille majeure de Joseph Carlier, menuisier, et de Marie Jacqueline Nève","Ses parents sont présents et consentent.",S(122,1005,[(292,249),(327,283),(362,318)],15)),
  ('temoin','Les témoins',"en présence de Géry Bara, 42 ans, Jean Baptiste Gustin, 25 ans, Jean Baptiste Lépine, 34 ans, marchand de tabac, et François Joseph Tison, 29 ans","Le dernier porte le nom de la mère du marié. L’acte ne dit pas s’ils sont parents.",S(122,1005,[(912,870),(952,908),(992,948),(1032,988)],17)),
  ('lieu','Les signatures',"les deux premiers témoins l’ont signé avec nous, les deux derniers et les parties contractantes ont déclaré ne savoir signer","Les mariés ne signent pas.",S(75,975,[(1215,1215),(1248,1248)],15))],
 apports=[['Lu',"La date, les mariés, leurs parents et les témoins."],['À savoir',"François Joseph Tison ne sait pas signer. Aucun lien de parenté n’est écrit."]],
 aide="Les deux pages entières sont dans « Actes ».",f=M19)

A('plan-dalignement-de-la-rue-du-pont-1905',"La rue du Pont en 1905",
 "Le plan dessine chaque maison de la rue où vivent les Hardy, à Saulchery, jusqu’à la Marne.",[0,0,1400,302],
 [('lieu','Le titre',"Voirie urbaine, commune de Saulchery, plan d’alignement de la rue du Pont","",[[35,25,195,150]]),
  ('lieu','Les maisons',"Les bâtiments sont en gris, avec le nom des propriétaires.","En rouge, la limite prévue pour la rue.",[[205,40,600,270]]),
  ('lieu','La Marne',"Au bout de la rue, la rivière.","",[[1230,20,1390,210]])],
 apports=[['Vu',"La forme de la rue et des maisons."],['Lecture incertaine',"Les noms sont trop petits sur cette reproduction."]])

A('plan-dalignement-de-la-grande-rue-du-pont-1897',"La grande rue du Pont en 1897",
 "Huit ans avant le plan de 1905, la même commune fait lever la grande rue du Pont, maison par maison.",[0,0,1400,168],
 [('lieu','La rue',"Les maisons en gris bordent la rue des deux côtés.","",[[0,30,700,140]]),
  ('lieu','La suite',"La rue continue vers la droite, avec ses carrefours.","En rouge, les notes sur l’alignement.",[[700,30,1390,150]])],
 apports=[['Vu',"Le tracé de la rue et des maisons."],['Lecture incertaine',"Les noms sont illisibles sur cette reproduction."]])

A('plan-dalignement-de-la-grande-rue-1887',"La Grande Rue de Saulchery en 1887",
 "Le plan montre la rue principale du village, avec chaque maison et, au-dessus, le nom du propriétaire.",[0,0,1400,249],
 [('lieu','La rue',"Les maisons en gris, de part et d’autre de la Grande Rue.","",[[20,40,790,200]]),
  ('lieu','Vers Charly',"Au bout du plan, la route continue vers Charly.","",[[1250,40,1390,215]])],
 apports=[['Vu',"Le tracé de la rue et des maisons."],['Lecture incertaine',"Les noms sont illisibles sur cette reproduction."]])

A('plan-du-hameau-du-tour-1809',"Le hameau du Tour en 1809",
 "Le cadastre de Saint-Laurent-d’Olt dessine chaque village sur une même feuille. Le Tour, où vit Jean Aldebert, y figure deux fois : le haut et le bas.",[0,0,1400,972],
 [('lieu','La feuille',"Commune de Saint-Laurent, feuille des villages","",[[685,60,870,205]]),
  ('lieu','Tour-bas',"Tour-bas","",[[322,540,485,628]]),
  ('lieu','Tour-haut',"Tour-haut","",[[540,645,712,885]])],
 apports=[['Vu',"La place et les maisons du hameau en 1809."],['À savoir',"Le plan ne dit pas quelle maison était la sienne."]])

A('presse-1885-francois-auvity',"François Auvity dans le journal",
 "Le 17 décembre 1885, une génisse disparaît d’une écurie de Préveranges. Dix jours plus tard, le journal de Bourges raconte l’histoire et nomme le coupable : François, 18 ans, un frère de Louis.",[0,0,1089,1400],
 [('date','Le vol',"Le 17 décembre, dans la matinée, M. de Laprugne, en visitant ses écuries, s’aperçut qu’il lui avait été volé, pendant la nuit, une génisse pouvant valoir 250 francs.","",[[12,112,1079,351]]),
  ('lieu','La foire',"Le voleur avait précisément conduit la bête à Boussac, et le métayer ne tarda pas à la découvrir.","Le métayer avait été envoyé à la foire de Boussac, dans la Creuse, le jour même.",[[12,645,1079,809]]),
  ('epoux','Son nom',"C’est un ouvrier sabotier, âgé de 18 ans ; il se nomme Auvity François et habite Préveranges.","L’âge, le prénom et le village sont les siens.",[[12,873,1079,1021]]),
  ('temoin','Ses mots',"J’avais besoin d’argent pour mes plaisirs, a-t-il répondu, et ce moyen m’étant passé par la tête, je l’ai employé sans autre réflexion…","Le journal les rapporte à sa façon.",[[12,1141,1079,1340]])],
 apports=[['Lu',"Le vol, la foire de Boussac, son métier de sabotier."]])

A('fiche-matricule-francois-auvity',"La fiche militaire de François",
 "Comme tous les hommes de sa classe, François a sa fiche au recrutement. Elle garde la suite de l’affaire de la génisse : la prison, le service, puis la réhabilitation.",[0,0,1400,812],
 [('date','La peine',"Condamné le 5 janvier 1886 par le tribunal de St Amand à 40 jours de prison pour vol.","Plus bas, la fiche redonne la date du jugement, moins lisible.",[[84, 341, 882, 373]]),
  ('temoin','Le bataillon d’Afrique',"1er Bataillon d’Afrique, puis 81e Régiment d’infanterie","Les bataillons d’Afrique recevaient les jeunes gens déjà condamnés.",[[1059, 98, 1339, 177]]),
  ('temoin','Le service',"Parti en détachement le 12 novembre 1888 […]. Passé le 2 février 1890 au 81e Régiment d’infanterie […]","",[[84, 371, 882, 499]]),
  ('epoux','La réhabilitation',"Réhabilité par arrêt de la cour d’appel de Bourges […] et relevé des incapacités légales de la condamnation à 40 jours de prison pour vol […]","La justice efface les effets de la condamnation. Cette partie, très pâle, se lit mal.",[[84, 504, 882, 616]]),
  ('temoin','La réforme',"Réformé n° 2 par la commission spéciale de réforme de Bourges le 12 août 1891 pour bronchite spécifique.","Il quitte l’armée pour raison de santé.",[[84, 611, 882, 667]])],
 apports=[['Lu',"La peine, les deux régiments, la réhabilitation et la réforme."],['Lecture incertaine',"La date de la réhabilitation et une partie du texte pâle."]],n=2)

A('mariage-gervais-lepreux-x-genevieve-moureux-lucy-1750-11-10',"Le mariage de Gervais Lepreux et Geneviève Moureux",
 "Le 10 novembre 1750, à Lucy-le-Bocage, Gervais, venu de Montreuil-aux-Lions, épouse Geneviève. Leur acte est en bas de la page de gauche.",[180,305,665,810],
 [('date','La date',"L’an de grâce mil sept cent cinquante, le dix novembre","",S(195,655,[(329,337),(355,361)],11)),
  ('epoux','Le marié',"Gervais Lepreux, fils mineur de défunt Martin Lepreux et de défunte Anne Cochon","Il a déjà perdu ses deux parents.",S(195,655,[(421,433),(443,453)],11)),
  ('lieu','Son village',"de la paroisse de Montreuil aux Lions","Les Lepreux de Lucy viennent donc de là.",S(195,655,[(465,474)],11)),
  ('epoux','La mariée',"Geneviève Moureux, fille mineure de défunt Louis Moureux et de Marguerite Mera","",S(195,655,[(487,496),(510,520)],11)),
  ('temoin','Les proches du marié',"Martin Lepreux, frère de l’époux, François Porcher, son parrain, François Cochon, son cousin","François Porcher est bien le parrain nommé au baptême de Gervais en 1722.",S(195,655,[(617,626),(637,646),(656,665)],11)),
  ('temoin','Les signatures',"François Porcher, François Cochon, Louis Moureux","",S(180,640,[(712,718)],15)+S(330,490,[(732,737)],13))],
 apports=[['Lu',"La date, les mariés, leurs quatre parents et les témoins."],['Preuve',"Le parrain est le même homme dans l’acte de 1722 : c’est bien le même Gervais."]])

A('mariage-joseph-protais-lepreux-x-helene-apoline-leclert-lucy-1828-07-22',"Le mariage de Joseph Protais Lepreux et Hélène Apoline Leclert",
 "Le 22 juillet 1828, à Lucy-le-Bocage, un jeune maçon se marie. Ce sont les parents de Zoé. L’acte commence en bas de la page de droite et se termine sur la page suivante.",[665,475,1185,800],
 [('date','La date',"L’an mil huit cent vingt huit, le vingt deuxième jour du mois de juillet, onze heures du matin","",S(785,1170,[(528,532),(549,551)],11)),
  ('epoux','Le marié',"Joseph Prothais Le Preux, âgé de vingt deux ans accomplis, maçon","",S(780,1178,[(631,633),(651,654)],11)),
  ('date','Sa naissance',"né en icelle le cinq juin mil huit cent six","",S(780,1170,[(693,696)],11)),
  ('parent','Ses parents',"de Simon Sébastien Le Preux, aussi maçon […] et de défunte Véronique Crochard, sa seconde épouse, décédée","Le père est maçon comme son fils. Il s’était marié deux fois.",S(780,1170,[(716,719),(738,741),(761,767)],11))],
 apports=[['Lu',"La date, l’âge, le métier et les parents du marié."]])

A('mariage-antoine-leclert-x-marie-francoise-guerbette-lucy-1737-10-15',"Le mariage d’Antoine Leclert et Marie Françoise Guerbette",
 "Le 15 octobre 1737, Antoine épouse Marie Françoise à Lucy-le-Bocage. Leur acte est en bas de la page de gauche.",[165,520,690,840],
 [('date','La date',"L’an de grâce mil sept cent trente sept, le quinzième jour d’octobre","",S(180,685,[(551,562),(574,585)],11)),
  ('epoux','Le marié',"Antoine Le Claire, fils de Jean Le Claire et de défunte Geneviève Picourt","Le curé écrit « Le Claire » ; c’est la famille Leclert.",S(510,688,[(636,641)],11)+S(180,688,[(648,660)],11)),
  ('epoux','La mariée',"Marie Françoise Guerbette, fille de défunt Michel Guerbette et Nicole Bournon","",S(270,688,[(671,681)],11)+S(180,440,[(689,697)],11)),
  ('temoin','Les signatures',"Jean Leclerc […] marque de l’épouse","La mariée trace une croix.",S(475,582,[(781,786)],11)+S(385,565,[(799,801)],11))],
 apports=[['Lu',"La date, les mariés et leurs quatre parents."]])

A('mariage-etienne-hubert-leclert-x-marie-marguerite-cochon-lucy-1773-01-12',"Le mariage d’Étienne Hubert Leclert et Marie Marguerite Cochon",
 "Le 12 janvier 1773, Étienne Hubert épouse Marie Marguerite. C’est le tout premier acte du registre de l’année, sous la page imprimée. Il se termine sur la page suivante.",[700,575,1170,735],
 [('date','La date',"L’an mil sept cent soixante treize, le mardi douzième jour du mois de janvier","",S(760,1130,[(592,599),(613,615)],8)),
  ('epoux','Le marié',"Étienne Hubert Leclert […] fils mineur d’Antoine Leclert et de Marie Françoise Guerbette","",S(762,1132,[(631,631),(645,646)],8)),
  ('epoux','La mariée',"Marie Marguerite Cochon […] fille mineure de défunt Jean Baptiste Cochon et de Marie Anne Delinge","",S(885,1130,[(671,667)],8)+S(762,1130,[(688,685)],8)+S(762,940,[(701,698)],8))],
 apports=[['Lu',"La date, les mariés et leurs parents."]])

A('bapteme-simon-sebastien-lepreux-lucy-1766-12-30',"Le baptême de Simon Sébastien Lepreux",
 "Le fils de Gervais et Geneviève est baptisé le jour de sa naissance, le 30 décembre 1766. Son acte est le second de la page de gauche.",[190,355,700,610],
 [('date','La date',"L’an mil sept cent soixante six, le trente décembre","",S(258,655,[(384,374),(405,396)],11)),
  ('epoux','L’enfant',"Simon Sébastien, né d’aujourd’hui","",S(250,520,[(426,420)],11)),
  ('parent','Ses parents',"Gervais Lepreux, manouvrier, et […] Geneviève Moureux, de cette paroisse","Son père travaille à la journée.",S(265,655,[(439,433),(461,454)],10)),
  ('temoin','Le parrain',"Simon Pierre Moureux, de la paroisse de Bussiar […] qui a signé avec nous","Il porte le nom de la mère. Bussiares est un village voisin.",S(265,655,[(483,471),(503,493)],10)+S(262,545,[(594,578)],12))],
 apports=[['Lu',"La date, les parents et le parrain."]])

A('mariage-jean-furet-x-jeanne-bourseaud-saint-silvain-1769-01-31',"Le mariage de Jean Furet et Jeanne Bourseaud",
 "Le 31 janvier 1769, le curé de Saint-Silvain-Bas-le-Roc marie deux couples le même jour. Jean et Jeanne sont le second. L’acte occupe la page de droite et se termine sur la suivante.",[730,235,1290,860],
 [('date','La date',"Le trente et un janvier mil sept cent soixante neuf","",S(805,1215,[(258,250)],12)),
  ('epoux','Le marié',"Jean Furet, fils d’André Furet, métayer, et de Françoise Gasty, demeurant tous à La Roche","Le père cultive une terre qui n’est pas à lui et partage la récolte.",S(800,1258,[(464,442),(486,463)],11)),
  ('epoux','La mariée',"Jeanne Bourseaud, fille de Jean Bourseaud et de Léonarde Ménagier, demeurant tous à Chazeix, paroisse de Lavaufranche","",S(800,1258,[(507,485),(529,505)],11)),
  ('temoin','Les pères',"[…] d’André Furet, père du second contractant, de Jean Bourseaud, père de la seconde contractante","Les deux pères sont là et donnent leur accord.",S(800,1262,[(821,796)],11)+S(800,960,[(843,836)],10))],
 apports=[['Lu',"La date, les mariés, leurs quatre parents et leurs hameaux."],['Lecture incertaine',"Le nom Gasty, qui peut aussi se lire Garty."]])

A('deces-claude-trompat-boussac-bourg-1840-04-01',"La mort de Claude Trompat",
 "Claude meurt au Grosleroux, à Boussac-Bourg, le 1er avril 1840. Son acte est en bas de la page de droite.",[730,495,1310,910],
 [('date','La date',"L’an mil huit cent quarante, le premier jour du mois d’avril, à deux heures du soir","",S(915,1275,[(539,539),(555,555)],9)),
  ('epoux','Le défunt',"Claude Trompat, sans profession, âgé de soixante onze ans","Il est mort à quatre heures du matin.",S(915,1305,[(706,713),(725,727)],10)),
  ('parent','Sa femme',"époux d’Élaine Agenaine, âgée de soixante huit ans","",S(1215,1290,[(727,729)],10)+S(905,1290,[(745,749)],10)),
  ('lieu','Le hameau',"demeurant au lieu du Grosleroux, en cette commune","",S(905,1285,[(764,769)],10)),
  ('temoin','Les déclarants',"[…] Montagne […] et Jean Montagne […] tous les deux tisserands","Deux voisins vont prévenir le maire.",S(910,1290,[(622,623),(637,637),(655,658)],10))],
 apports=[['Lu',"La date, l’âge, le hameau et la femme de Claude."],['Corrigé',"Nous le croyions mort vers 1834."]])

A('naissance-jean-dumery-lavaufranche-1807-10-03',"La naissance de Jean Dumery",
 "Jean naît à Chazeix, dans la maison de sa mère, le 3 octobre 1807. Ses parents ne sont pas mariés, et son père vient le reconnaître. Son acte est au milieu de la page de droite.",[735,340,1300,715],
 [('date','La date',"L’an mille huit cent sept […] et le trois du mois d’octobre, à cinq heures du soir","",S(820,1268,[(376,350),(396,369)],10)),
  ('parent','Le père',"Jean Dumery […] propriétaire, demeurant au lieu Chazain […] âgé de quarante ans","L’acte ajoute un surnom, sans doute « dit le Boit ».",S(1040,1280,[(454,434)],10)+S(820,1280,[(491,454)],10)),
  ('epoux','L’enfant',"auquel il déclare donner le prénom et nom de Jean Dumeris, se reconnaissant pour être le père de cet enfant","",S(820,1292,[(530,491)],10)+S(820,1010,[(551,537)],10)),
  ('parent','La mère',"d’Élisabeth Ruchons, propriétaire, demeurant audit lieu de Chazain […] âgée de trente ans","Elle est propriétaire, comme le père.",S(1080,1260,[(530,513)],10)+S(820,1270,[(572,532)],10)),
  ('lieu','La maison',"lequel enfant est né en la maison de ladite Ruchon, située audit lieu de Chazais","",S(820,1275,[(592,552)],10))],
 apports=[['Lu',"La date, l’âge des parents et la reconnaissance."],['Lecture incertaine',"Le nom de la mère et le surnom du père."],['Piste',"Aucun mariage des parents trouvé entre 1806 et 1810."]])

A('mariage-blaise-leclert-x-marie-jeanne-royer-etrepilly-1761-06-30',"Le mariage de Blaise Leclert et Marie Jeanne Royer",
 "Le 30 juin 1761, à Étrépilly, Blaise, manouvrier à Lucy-le-Bocage, épouse une fille du village. L’acte commence en bas de la page de droite et se termine sur la page suivante.",[705,610,1250,825],
 [('date','La date',"L’an mille sept cent soixante un, le trentième jour du mois de juin","",S(720,1240,[(631,637)],11)+S(715,760,[(658,658)],11)),
  ('epoux','Le marié',"Blaise Le Clere, manouvrier, fils majeur de feu Jean Le Clere et de Marie de Lizi, aussi défunte, de la paroisse de Lucy le Bocage","Ses deux parents sont morts.",S(1185,1240,[(662,664)],11)+S(718,1240,[(678,688)],11)+S(718,1005,[(700,705)],11)),
  ('epoux','La mariée',"Marie Jeanne Royer, fille majeure de François Royer et de feue Marie Anne Trichet, de cette paroisse","Sa mère est morte, son père est présent.",S(1040,1242,[(705,709)],11)+S(718,1225,[(721,724)],11))],
 apports=[['Lu',"La date, les mariés et leurs quatre parents."],['Preuve',"Cet acte confirme que Blaise est le fils de Jean Leclert. Avant lui, ce lien était seulement probable."]])

A('bapteme-marie-jeanne-royer-etrepilly-1736-02-22',"Le baptême de Marie Jeanne Royer",
 "Marie Jeanne naît à Étrépilly le 21 février 1736 et reçoit le baptême le lendemain. Son acte est en haut de la page de droite.",[705,50,1260,235],
 [('date','La date',"L’an mil sept cent trente six, le vingt unième jour du mois de février est née, et le 22e a été baptisée","",S(712,1235,[(74,84)],12)+S(712,1150,[(101,104)],12)),
  ('epoux','L’enfant',"Marie Jeanne Royer, fille de légitime mariage","",S(1155,1225,[(104,104)],12)+S(712,915,[(127,125)],12)),
  ('parent','Ses parents',"de François Royer le jeune, manouvrier, et de Marie Anne Trichet, ses père et mère","On dit « le jeune » pour ne pas le confondre avec un autre François Royer du village.",S(915,1205,[(126,121)],12)+S(712,1245,[(152,146)],12))],
 apports=[['Lu',"La date, l’enfant et ses parents."]])

A('mariage-simon-sebastien-lepreux-x-veronique-crochard-gandelu-1800-02-19',"Le mariage de Simon Sébastien Lepreux et Véronique Crochard",
 "Le 30 pluviôse an VIII, Simon se remarie à Gandelu. À cette époque, on ne se marie pas dans son village mais au chef-lieu du canton. L’acte commence en bas de la page de gauche.",[200,85,1250,780],
 [('date','La date',"L’an huit de la République française […] le trente pluviôse, neuf heures du matin","C’est le 19 février 1800.",S(235,645,[(660,644),(685,667)],12)),
  ('epoux','Le marié',"Simon Sébastien Le Preux, né le trente décembre mil sept cent soixante six, maçon journalier, demeurant à Lucy le Bocage","",S(1185,1238,[(167,165)],11)+S(742,1238,[(205,190),(226,212)],11)),
  ('parent','Sa première femme',"veuf de défunte Marie Madeleine Le Clere, sa première femme, décédée le cinq thermidor an sept","Elle est morte sept mois plus tôt, le 23 juillet 1799.",S(740,1215,[(247,239)],11)+S(740,885,[(267,265)],11)),
  ('epoux','La mariée',"Véronique Crochard, née le dix huit février mil sept cent soixante onze","",S(745,1225,[(352,339)],11)+S(745,930,[(376,372)],11)),
  ('parent','Ses parents',"fille d’Étienne Crochard, manouvrier, demeurant à Champillon, commune de Bussiares, et de Marie Louise Harvy","",S(930,1225,[(371,363)],11)+S(745,1225,[(399,384)],11)+S(745,945,[(421,416)],11))],
 apports=[['Lu',"La date, les mariés, la première femme et les parents de Véronique."]])

A('bapteme-veronique-crochard-bussiares-1771-02-18',"Le baptême de Véronique Crochard",
 "Véronique naît et reçoit le baptême le 18 février 1771, à Bussiares. Son acte est le premier de la page de gauche.",[285,40,705,225],
 [('date','La date',"L’an 1771, le dix huit février est née et a été baptisée solennellement","",S(310,697,[(61,64)],12)),
  ('epoux','L’enfant',"Véronique, fille d’Estienne","",S(520,697,[(90,92)],12)),
  ('parent','Ses parents',"Crochart, manouvrier en cette paroisse, et de Marie Louise Harvy, son épouse","",S(300,697,[(116,117)],12)),
  ('temoin','Le parrain',"Estienne Crochart, qui a signé","Le parrain porte le même nom que le père. C’est peut-être son fils d’un premier mariage.",S(365,605,[(139,139)],11)+S(303,432,[(204,203)],11))],
 apports=[['Lu',"La date, les parents et le parrain."]])

A('mariage-laurent-leclert-x-marie-jeanne-leclert-lucy-1798-02-13',"Le mariage de Laurent Leclert et Marie Jeanne Leclert",
 "Le 25 pluviôse an VI, à Lucy-le-Bocage, deux Leclert se marient. L’acte commence sur la page de droite et se termine sur la page suivante.",[705,335,1260,795],
 [('date','La date',"Aujourd’hui vingt cinquième jour du mois pluviôse, an sixième de la République française","C’est le 13 février 1798.",S(790,1210,[(372,384),(400,404)],11)),
  ('epoux','Le marié',"Laurent Le Clert, âgé de vingt quatre ans [et] demi, manouvrier, domicilié en la commune de Lucy le Bocage","Il a en réalité vingt trois ans et demi.",S(925,1215,[(529,524)],11)+S(775,1215,[(551,547)],11)),
  ('parent','Ses parents',"fils majeur d’Étienne Hubert Le Clert, manouvrier, et de Marie Marguerite Cochon, sa femme","",S(1160,1215,[(567,566)],11)+S(772,1215,[(591,587)],11)+S(930,1225,[(611,609)],11)+S(770,862,[(633,633)],11)),
  ('epoux','La mariée',"Marie Jeanne Le Clert, âgée de vingt sept ans","Elle aura vingt sept ans en avril.",S(980,1210,[(633,631)],11)+S(772,885,[(655,655)],11)),
  ('parent','Ses parents',"fille majeure de Blaise Le Clert, manouvrier, et de défunte Marie Jeanne Royer, sa femme","Sa mère est déjà morte.",S(925,1215,[(655,651)],11)+S(772,920,[(677,677)],11)+S(1000,1190,[(697,697)],11)+S(768,965,[(721,721)],11))],
 apports=[['Lu',"La date, les mariés et leurs quatre parents."],['À savoir',"Les mariés sont parents. Jean Leclert, mort en 1758, est le grand-père de Marie Jeanne et l’arrière-grand-père de Laurent. L’acte n’en dit rien."]])

A('naissance-helene-apoline-leclert-lucy-1802-02-15',"La naissance d’Hélène Apoline Leclert",
 "Hélène Apoline naît à Lucy-le-Bocage le 26 pluviôse an X. Son acte est en haut de la page de droite.",[675,75,1240,545],
 [('date','La date',"Du vingt sixième jour du mois de pluviôse, l’an dix. Née le vingt six de ce mois, à quatre heures du matin","C’est le 15 février 1802.",S(752,1185,[(136,139)],11)+S(742,1185,[(184,186)],10)+S(742,820,[(200,200)],8)),
  ('epoux','L’enfant',"Hélène Apoline","",S(755,1050,[(167,163)],11)),
  ('parent','Ses parents',"fille de Laurent Le Clert, manouvrier, et de Marie Jeanne Le Clert, sa femme","",S(850,1215,[(200,202)],9)+S(1060,1215,[(230,230)],10)+S(742,965,[(253,250)],10)),
  ('temoin','Les signatures',"A. Delizy, Duclert, Poyart, François Guerbette, L. Le Clert","Le père signe « L. Le Clert ».",S(735,1155,[(410,420),(443,443)],17))],
 apports=[['Lu',"La date, l’enfant, ses parents et la signature du père."]])

A('deces-laurent-leclert-lucy-1850-10-25',"Le décès de Laurent Leclert",
 "Laurent meurt chez lui, à Lucy-le-Bocage, le 25 octobre 1850. L’acte porte le numéro 15. Il commence en bas de la page de gauche et finit en haut de la page de droite.",[190,65,1215,790],
 [('date','La date',"L’an mil huit cent cinquante, le vingt cinquième jour du mois d’octobre","",S(330,695,[(615,613)],11)+S(325,500,[(636,636)],11)),
  ('temoin','Les déclarants',"Étienne Laurent Leclert, âgé de cinquante ans, propriétaire, et Joseph Protais Lepreux, âgé de quarante quatre ans","Son fils et son gendre.",S(640,695,[(714,714)],10)+S(322,695,[(735,733),(757,753)],11)),
  ('epoux','Le défunt',"Laurent Leclert, âgé de soixante seize ans, propriétaire, domicilié à Lucy le Bocage, né au même lieu le dix août mil sept cent soixante quatorze","",S(905,1190,[(137,132)],11)+S(793,1190,[(158,155),(179,173)],11)),
  ('parent','Ses deux femmes',"marié en premières noces à Marie Jeanne Leclert, et en secondes à Marie Marguerite Rose Sirot","",S(1135,1190,[(173,172)],10)+S(793,1195,[(199,194)],11)+S(793,1060,[(219,215)],11)),
  ('parent','Ses parents',"fils de défunt Étienne Hubert Leclert et de défunte Marie Marguerite Cochon","",S(1140,1195,[(232,231)],10)+S(793,1195,[(256,251)],11)+S(793,925,[(276,274)],11))],
 apports=[['Lu',"La date, l’âge, les deux mariages et les parents de Laurent."]])

A('bapteme-laurent-leclert-lucy-1774-08-10',"Le baptême de Laurent Leclert",
 "Laurent naît et reçoit le baptême le 10 août 1774, à Lucy-le-Bocage. Son acte est en bas de la page de droite.",[690,490,1180,715],
 [('date','La date',"L’an mil sept cent soixante quatorze, le mercredy dixième jour du mois d’août, a été baptisé","",S(762,1135,[(508,509),(529,529)],10)),
  ('epoux','L’enfant',"Laurent, né d’aujourd’huy","",S(1020,1140,[(547,547)],10)+S(762,852,[(569,568)],10)),
  ('parent','Ses parents',"du légitime mariage d’Étienne Hubert Leclert, manouvrier, et de Marie Marguerite Cochon, de cette paroisse","",S(852,1135,[(568,566)],10)+S(762,1135,[(590,587)],10)+S(762,830,[(604,604)],9)),
  ('temoin','Ses grands-parents',"le parrain a été Antoine Leclert ; la marraine, Marie Anne Delinge, veuve de défunt Jean Baptiste Cochon, de la paroisse de Belleau","Le parrain est son grand-père, la marraine sa grand-mère. Ils ne savent pas signer.",S(1000,1135,[(604,602)],9)+S(762,1135,[(620,619),(634,634)],8)+S(762,1085,[(653,654)],9))],
 apports=[['Lu',"La date, l’enfant, ses parents, le parrain et la marraine."],['À savoir',"L’acte ne donne pas la parenté du parrain. Elle se déduit de son nom et de sa paroisse."]])

A('bapteme-marie-jeanne-leclert-lucy-1771-04-12',"Le baptême de Marie Jeanne Leclert",
 "Marie Jeanne naît et reçoit le baptême le 12 avril 1771, à Lucy-le-Bocage. Son acte est sur la page de gauche.",[195,230,700,515],
 [('date','La date',"L’an mil sept cent soixante onze, le douzième jour du mois d’avril, a été baptisée","",S(285,650,[(250,243),(275,263)],10)),
  ('epoux','L’enfant',"Marie Jeanne, née d’aujourd’huy","",S(440,660,[(283,277)],10)+S(285,365,[(312,309)],10)),
  ('parent','Ses parents',"du légitime mariage de Blaise Leclert, manouvrier, et de Marie Jeanne Royer, de cette paroisse","",S(365,678,[(306,295)],10)+S(285,655,[(332,311)],10)+S(285,380,[(357,353)],10)),
  ('temoin','Le parrain et la marraine',"le parrain a été François Royer, fils de François Royer, qui a signé avec nous ; la marraine, Marie Anne Thévenin, fille de François Thévenin, tous deux de la paroisse d’Étrépilly","Ils viennent du village de la mère.",S(395,665,[(350,330)],10)+S(285,660,[(382,351),(402,370)],10)+S(285,520,[(422,406)],10)+S(300,465,[(492,488)],13))],
 apports=[['Lu',"La date, l’enfant, ses parents, le parrain et la marraine."]])

A('sepulture-jean-leclert-lucy-1758-06-05',"L’inhumation de Jean Leclert",
 "Jean est enterré à Lucy-le-Bocage le 5 juin 1758. L’acte commence en bas de la page de droite et se termine sur la page suivante.",[705,640,1250,830],
 [('date','La date',"L’an de grâce mil sept cent cinquante huit, le cinq juin","",S(745,1230,[(662,660)],13)+S(762,920,[(692,692)],13)),
  ('epoux','Le défunt',"le corps de Jean Le Clert, décédé en cette paroisse, âgé de soixante dix sept ans ou environ","Il serait donc né vers 1681.",S(925,1205,[(692,690)],13)+S(762,1230,[(722,718)],13)+S(762,900,[(750,750)],13)),
  ('lieu','Le lieu',"a été inhumé dans le cimetière de cette paroisse","",S(915,1185,[(750,750)],13)+S(765,1130,[(780,783)],13))],
 apports=[['Lu',"La date, le nom et l’âge."],['Preuve',"La page suivante nomme « François, Antoine et Blaise Les Clers, ses enfants ». Antoine et Blaise sont donc frères. Antoine signe « ALC », Blaise signe son nom."]])

A('bapteme-blaise-leclert-lucy-1730-11-30',"Le baptême de Blaise Leclert",
 "Blaise est baptisé à Lucy-le-Bocage le 30 novembre 1730. Son acte est au milieu de la page de gauche.",[235,395,695,520],
 [('date','La date',"L’an de grâce mil sept cent trente, le trente novembre","",S(258,680,[(421,403)],10)),
  ('epoux','L’enfant',"a été batisé Blaise","",S(258,395,[(437,432)],9)),
  ('parent','Ses parents',"fils de Jean Le Clert, manouvrier, et de Marie de Lizy, mariez, habitants de cette paroisse","",S(395,680,[(432,418)],9)+S(258,680,[(456,436)],10)),
  ('temoin','Le parrain',"le parrain Blaise Leclert ; la marraine Marie Anne Le Jeune","Le parrain est son frère aîné, qui porte le même prénom.",S(258,680,[(474,453)],9)+S(258,340,[(492,489)],9))],
 apports=[['Lu',"La date, l’enfant, ses parents, le parrain et la marraine."],['Preuve',"L’acte de mariage de 1761 confirme ses parents."]])

A('bapteme-gervais-lepreux-montreuil-aux-lions-1722-06-19',"Le baptême de Gervais Lepreux",
 "Gervais est baptisé à Montreuil-aux-Lions le 19 juin 1722. Son acte est sur la page de droite, sous le cachet.",[700,292,1215,430],
 [('date','La date',"L’an mil sept cent vingt et deux et le 19 juin, j’ay baptizé","",S(718,1190,[(303,315)],9)),
  ('parent','Ses parents',"le fils de Martin Le Preux et Anne Cochon, ses père et mère, mariez ensemble","",S(718,1195,[(321,338)],9)+S(715,850,[(342,346)],9)),
  ('epoux','L’enfant',"auquel on a imposé le nom de Gervaiste","Le curé écrit « Gervaiste » pour Gervais.",S(852,1190,[(347,357)],9)),
  ('temoin','Le parrain et la marraine',"le parrain François Porcher, la marraine Anne Porcher. Mr Jean Henry et Anne Maillet ayant répondu pour lesdits parrain et marraine à cause de leur jeune âge","Ce sont des enfants : deux adultes répondent pour eux. François Porcher sera encore là au mariage de Gervais, en 1750.",S(715,1190,[(363,374),(384,394)],9)+S(715,1075,[(400,406)],9))],
 apports=[['Lu',"La date, l’enfant, ses parents, le parrain et la marraine."]])

A('mariage-francois-bruyand-x-marie-lepreux-montreuil-aux-lions-1734-11-23',"Le mariage de la sœur de Gervais Lepreux",
 "Le 23 novembre 1734, Marie, la sœur de Gervais, se marie à Montreuil-aux-Lions. L’acte est en bas de la page de droite.",[725,508,1235,725],
 [('date','La date',"Le mardi 23 novembre 1734, après la publication des trois bans","",S(755,1190,[(523,518)],10)),
  ('epoux','Le marié',"François Bruyand, fils de François Bruyand défunt et de défunte Barbe Hugot, de la paroisse de Lucy le Bocage","",S(1120,1210,[(580,579)],10)+S(740,1210,[(606,602)],10)+S(740,945,[(628,626)],10)),
  ('epoux','La mariée',"et Marie […], fille de défunt Martin Lepreux et d’Anne Cochon, ses père et mère, de cette paroisse","Son père est déjà mort en 1734. Sa mère est encore en vie.",S(1070,1210,[(624,621)],10)+S(740,1205,[(649,642)],10))],
 apports=[['Lu',"La date, les mariés et leurs parents."],['À savoir',"Ce mariage relie les Lepreux à Lucy-le-Bocage. Gervais s’y marie à son tour seize ans plus tard."]])

A('bapteme-jean-furet-saint-silvain-1772-03-29',"Le baptême de Jean Furet",
 "Jean est baptisé à Saint-Silvain-Bas-le-Roc le 29 mars 1772. Son acte est en bas de la page de droite.",[740,580,1335,715],
 [('epoux','L’enfant',"Jean, fils légitime","",S(805,920,[(629,624)],10)),
  ('parent','Ses parents',"de Jean Furet, laboureur à La Roche, en cette paroisse de Saint-Silvain Ballerot, et de Jeanne Bourseaud, sa femme","",S(920,1295,[(624,596)],10)+S(805,930,[(651,646)],10)),
  ('date','La date',"le vingt neuf mars 1772","",S(805,960,[(672,667)],10)),
  ('temoin','Le parrain et la marraine',"le parrain a été Jean Villatte, dudit lieu ; la marraine, Léonarde Menagier, de Chezeix, paroisse de Lavaufranche, sa grand-mère maternelle","La marraine est donc la mère de Jeanne Bourseaud.",S(962,1315,[(667,636)],10)+S(805,1100,[(690,672)],10))],
 apports=[['Lu',"La date, l’enfant, ses parents et la grand-mère marraine."]])

A('deces-marie-aupetit-champeix-1828-04-02',"Le décès de Marie Aupetit",
 "Marie meurt au village du Teix le 2 avril 1828. Son acte est en bas de la page de droite. Champeix était alors une commune du canton de Boussac.",[895,515,1370,920],
 [('date','La date',"L’an mil huit cent vingt huit, le trois avril […] le deux avril, à huit heures du soir, est décédée","L’acte est écrit le lendemain de la mort.",S(925,1285,[(576,577)],11)+S(1020,1290,[(709,705)],9)+S(925,1140,[(727,722)],9)),
  ('temoin','Les déclarants',"Antoine Vernaudon, âgé de vingt sept ans, fils de la décédée, et Philippe Aufort, âgé de cinquante un ans, gendre de la décédée","Son fils et son gendre, tous deux propriétaires cultivateurs.",S(925,1325,[(660,657),(675,670)],9)),
  ('epoux','La défunte',"Marie Aupetit, âgée de soixante douze ans","Elle serait donc née vers 1756.",S(1140,1310,[(721,717)],9)+S(925,1020,[(744,741)],9)),
  ('parent','Son mari',"épouse de Jean Vernaudon, propriétaire cultivateur, demeurant audit village du Teix","",S(1022,1305,[(740,735)],9)+S(915,1275,[(765,752)],10))],
 apports=[['Lu',"La date, l’âge, le mari, le fils et le gendre."],['À savoir',"L’acte ne nomme pas ses parents."]])

A('deces-veronique-crochard-lucy-1822-09-06',"Le décès de Véronique Crochard",
 "Véronique meurt à Lucy-le-Bocage le 6 septembre 1822. L’acte commence en bas de la page de gauche et finit en haut de la page de droite.",[175,80,1200,790],
 [('date','La date',"L’an mil huit cent vingt deux, le septième jour du mois de septembre […] le jour d’hier, six septembre, vers les onze heures du soir","",S(290,672,[(610,607)],11)+S(250,385,[(631,631)],11)+S(1090,1180,[(177,176)],11)+S(735,1105,[(207,203)],11)),
  ('temoin','Les déclarants',"Antoine Poyart, âgé de soixante sept ans, instituteur, et Antoine Bruyant, âgé de quarante quatre ans, maçon","Deux voisins. L’instituteur avait déjà signé la naissance d’Hélène Apoline en 1802.",S(325,670,[(741,739)],11)+S(250,668,[(765,761)],11)+S(728,875,[(138,136)],11)),
  ('epoux','La défunte',"Véronique Crochard, âgée de cinquante deux ans","Elle a en réalité cinquante et un ans.",S(1108,1185,[(197,195)],11)+S(735,1045,[(231,226)],11)),
  ('parent','Son mari',"épouse de Simon Sébastien Le Preux, maçon, domicilié audit Lucy le Bocage, son mary et son survivant","",S(820,1170,[(253,241)],11)+S(737,1185,[(279,266)],11))],
 apports=[['Lu',"La date, l’âge et le mari."]])

A('naissance-jean-dumery-1766','Baptême de Jean Dumery',
 'Jean naît à La Chaume le 30 décembre 1766 et il est baptisé le lendemain. Son nom est écrit « Démery ».',[780, 530, 1345, 745],
 [('date', 'La date', 'Le trente décembre mille sept cent soixante et six est né au village de La Chaume en cette paroisse et le lendemain a été baptisé', 'La Chaume est un village de Toulx.', [[808, 548, 1300, 578], [808, 572, 1300, 602]]), ('epoux', 'L’enfant et son père', 'Jean fils légitime de Jean Démery laboureur', 'Le nom s’écrit ensuite Dumery.', [[806, 608, 1290, 635]]), ('parent', 'La mère', 'et de Marie Danton sa femme du dit village', 'On la retrouve en 1791, quand elle se remarie.', [[806, 636, 1290, 662]]), ('temoin', 'Parrain et marraine', 'a été parrain Jean Déguet journalier et marraine Jeanne Martin du dit village qui n’ont su signer', '', [[806, 662, 1290, 690], [806, 690, 1230, 712]])],
 apports=[['Lu', 'La date et le lieu de naissance, les parents, le parrain et la marraine.']],mots=[])

A('naissance-francoise-chaumillat-1771','Baptême de Françoise Chaumillat',
 'Anne Françoise Chaumillat, qui épouse Michel Floquet en 1802, est baptisée Françoise le 9 juin 1771. C’est son seul acte connu qui nomme ses parents.',[735, 110, 1275, 315],
 [('date', 'La date', 'L’an mil sept cent soixante onze, le neuf juin a été baptisée Françoise', '', [[790, 123, 1180, 145], [790, 145, 1270, 167]]), ('lieu', 'Le village', 'Chaumillat, né le même jour au village de la Reine', 'La Reine est un village de Bussière-Saint-Georges.', [[780, 166, 1260, 188], [780, 186, 1000, 208]]), ('parent', 'Ses parents', 'du légitime mariage de Jean Chaumillat laboureur et de Marie Chatelain', '', [[780, 206, 1250, 228], [780, 226, 1080, 248]]), ('temoin', 'Parrain et marraine', 'le parrain a été Pierre Chaumillat oncle paternel de la baptisée et la marraine Françoise Chatelain tante maternelle', 'La fillette porte le prénom de sa marraine.', [[1080, 226, 1265, 248], [780, 246, 1265, 268], [780, 266, 1255, 290]])],
 apports=[['Lu', 'La date, le village, les parents, l’oncle et la tante.']],mots=[])

A('deces-francoise-chaumillat-1848','Décès de Françoise Chaumillat',
 'Françoise meurt à l’automne 1848, au village des Coussières. L’acte lui donne quatre-vingts ans ; elle en avait soixante-dix-sept.',[732, 71, 1362, 341],
 [('date', 'La date et le lieu', 'est décédé le dix sept du mois de novembre à six heures du soir au village des Coussières', 'L’acte est dressé le lendemain, 18 novembre.', [[870, 275, 1292, 299], [870, 293, 1021, 314]]),
  ('epoux', 'La défunte', 'Chaumilliat Françoise, âgée de quatre vingt ans', 'Le nom de son mari Michel Floquet n’est pas donné.', [[1006, 184, 1146, 197], [872, 218, 1016, 233]]),
  ('lieu', 'Où elle est née', 'née en la commune de Bussière Saint George', '', [[1121, 203, 1354, 218]]),
  ('parent', 'Ses parents', 'fille de feu Chaumilliat Jean et de feu Chatelain', 'Les mêmes noms qu’au baptême de 1771.', [[1079, 236, 1348, 252]]),
  ('temoin', 'Les déclarants', 'Cannier Léonard, vingt cinq ans, cantonnier, et Amartin Jean, trente deux ans, cultivateur, demeurant au village des Coussières', 'Deux voisins.', [[1124, 135, 1354, 151], [872, 149, 1354, 164], [872, 161, 1246, 175]])],
 apports=[['Lu', 'La date, le lieu, le village natal et les parents.']],mots=[])

A('mariage-cholin-chaumillat-1789','Mariage d’André Cholin et de Françoise Chaumillat',
 'Avant d’épouser Michel Floquet, Françoise a été mariée à André Cholin. Elle a dix-sept ans, son père est mort et sa mère est présente.',[0, 190, 1077, 1110],
 [('date', 'La date', 'Item […] Vu le congé de Mr le vicaire de Préveranges et celui du curé de Saint Pierre le Bost en date du 23 février 1789', '« Item » renvoie au mariage précédent, daté du 23 février 1789.', [[388, 430, 1002, 467], [378, 467, 1011, 505], [378, 509, 655, 550]]),
  ('epoux', 'Le marié', 'entre André Cholin laboureur âgé de 26 ans, fils de Jean Cholin ici présent et consentant et de Marie Daosaud du village de Sugère', 'Le nom de sa mère et celui du village se lisent mal.', [[378, 193, 1007, 223], [378, 223, 1026, 253], [336, 253, 1021, 284]]),
  ('epoux', 'La mariée', 'Françoise Chaumilliat âgée de 18 ans fille mineure de défunt Jean Chaumilliat', 'Elle a en fait dix-sept ans.', [[322, 284, 1035, 317], [322, 315, 730, 347]]),
  ('parent', 'Sa mère', 'et de Marie Chatelain ici présente et consentante du village de Sugère', 'Marie Chatelain est donc encore vivante en 1789.', [[739, 315, 1044, 347], [378, 347, 1040, 378]]),
  ('temoin', 'Les témoins', 'en présence de Silvain Martin, de Léonard Gansonnet, de Vincent Vignaud et de Jean Liondor', 'Personne ne sait signer.', [[322, 828, 1030, 859], [322, 859, 1021, 891], [322, 891, 1026, 923]])],
 apports=[['Lu', 'La date, les époux, leurs âges et leurs parents.'], ['Lecture incertaine', 'Le nom de la mère d’André et celui du village.']],mots=[['Item', 'De même : le curé reprend la date de l’acte précédent.']])

A('mariage-chaumillat-chatelain-1770','Mariage de Jean Chaumillat et de Claire Chatelain',
 'Seize mois avant la naissance de Françoise, Jean Chaumillat, du village de la Reine, épouse Claire Chatelain. Leurs quatre parents sont morts et l’acte les nomme.',[230, 110, 1385, 800],
 [('date', 'La date', 'L’an mil sept cent soixante dix, le vingt six février', 'L’acte commence au bas de la page de gauche.', [[254, 727, 699, 748], [254, 745, 425, 766]]),
  ('epoux', 'Le marié', 'Jean Chaumillat, fils de défunt Jean Chaumillat et de défunte Marguerite Mourat, demeurant au village de la Reine', 'Le nom de sa mère se lit Mourat ou Moutat.', [[811, 131, 1216, 149], [808, 149, 1228, 167], [808, 167, 1280, 186], [808, 187, 1125, 206]]),
  ('epoux', 'La mariée', 'Claire Chatelain, fille de défunt Jean Chatelain et de défunte Marguerite Collet', 'Au baptême de 1771, la femme de Jean est appelée Marie.', [[1125, 187, 1283, 206], [808, 206, 1283, 226], [808, 226, 1271, 245]]),
  ('parent', 'Son frère', 'ladite Claire Chatelain procédant sous l’autorité de Silvain Chatelain son frère et curateur, demeurant au village de la Grande Betouille', 'Lecture incertaine pour le nom du village.', [[808, 245, 1277, 265], [808, 265, 1277, 283], [808, 283, 1277, 303]]),
  ('temoin', 'Les témoins', 'Nicolas Julien beau-frère de la mariée, Claude Molles et Antoine Gamaire cousins germains', '', [[808, 443, 1274, 460], [808, 460, 1274, 477], [808, 477, 1274, 494]])],
 apports=[['Lu', 'La date, les époux et leurs quatre parents.'], ['Très probable', 'Ce couple est celui des parents de Françoise, née en juin 1771.']],mots=[['Curateur', 'Celui qui assiste un mineur émancipé ou un orphelin.']])

A('deces-marie-chatelain-1805','Décès de Marie Chatelain',
 'La mère de Françoise meurt en 1805, à soixante ans, chez Nicolas Amartin. Elle est veuve en dernières noces de Silvain Amartin.',[120, 210, 1205, 785],
 [('date', 'La date', 'L’an quatorze, le dix neuvième jour du mois de Brumaire', 'Soit le 10 novembre 1805.', [[325, 228, 1065, 268], [325, 272, 560, 312]]),
  ('epoux', 'La défunte', 'Marie Chatelain âgée de soixante ans, veuve en dernière noce de Silvain Amartin', 'Ses parents ne sont pas nommés.', [[640, 508, 1070, 542], [335, 548, 1160, 585]]),
  ('temoin', 'Les déclarants', 'Nicolas Amartin et Jean Amartin frères, cultivateurs', '', [[325, 392, 1125, 428], [325, 432, 880, 470]]),
  ('lieu', 'Le lieu', 'demeurante au lieu des Châtaigniers en cette commune', '', [[320, 627, 1140, 662]])],
 apports=[['Lu', 'La date, l’âge, le remariage et le lieu.']],mots=[['Brumaire an XIV', 'Mois du calendrier révolutionnaire, ici en novembre 1805.']])

A('deces-etienne-demaison-1831','Décès d’Étienne Demaison',
 'Étienne meurt à La Faye-Chapon en juillet 1831, à 71 ans. Son acte donne le nom de ses deux parents, inconnus jusqu’ici.',[241, 122, 1385, 773],
 [('date', 'La date', 'L’an mil huit cent trente un, le sixième jour du mois de juillet', 'L’acte est dressé le lendemain de la mort.', [[317, 213, 1026, 247], [317, 247, 1026, 281]]),
  ('epoux', 'Le défunt', 'le cinquième jour de ce mois […] Étienne Demaison âgé de soixante onze ans, époux de Catherine Portet', '', [[317, 457, 1379, 499], [302, 499, 1379, 544], [302, 544, 582, 588]]),
  ('parent', 'Ses parents', 'fils de feu Jean Demaison et de feue Anne Delomme, né à Clugnat', 'C’est le seul acte lu qui les nomme.', [[582, 544, 1379, 588], [317, 588, 1349, 639]]),
  ('temoin', 'Les déclarants', 'Martial Aubo, 47 ans, et Antoine Demaison, 65 ans, cultivateurs à La Faye-Chapon', 'Antoine porte le même nom ; leur lien n’est pas dit.', [[1020, 341, 1379, 383], [296, 383, 1379, 457]])],
 apports=[['Lu', 'La date, l’âge, la femme et les parents.']],mots=[])

A('deces-catherine-portet-1840','Décès de Catherine Portet',
 'Catherine meurt à La Faye-Chapon en décembre 1840, à 75 ans, veuve d’Étienne Demaison. L’acte ne nomme pas ses parents.',[290, 146, 1148, 749],
 [('date', 'La date', 'L’an mil huit cent quarante, le vingtième jour du mois de décembre', '', [[320, 162, 1002, 195], [302, 191, 911, 228]]),
  ('epoux', 'La défunte', 'hier dix neuvième de ce mois […] Portet Catherine âgée de soixante quinze ans, épouse de feu Demaison Étienne propriétaire', '', [[545, 454, 1032, 487], [302, 491, 1032, 523], [302, 523, 1032, 554]]),
  ('lieu', 'Le lieu', 'demeurant au lieu de La Faye-Chapon en cette dite commune de Clugnat', '', [[302, 556, 1014, 588], [302, 590, 509, 621]])],
 apports=[['Lu', 'La date, l’âge et le veuvage.']],mots=[])

A('deces-marie-aujourdhui-1806','Décès de Marie Aujourd’hui',
 'Marie meurt à Saint-Avy en septembre 1806. Son enfant meurt le même jour : son acte suit le sien. Les deux figurent dans un supplément au registre.',[225,140,1335,308],
 [('date', 'La date', 'L’an mil huit cent six, le vingt unième jour du mois de septembre', 'L’acte est dressé au lendemain de la mort.', [[230,142,1250,163]]),
  ('epoux', 'La défunte', 'Marie Aujourd’huy […] épouse de Jean Nadaud', '', [[700,222,1200,245],[240,243,640,265]]),
  ('parent', 'Ses parents', 'fille de défunt Christophe Aujourd’huy et de défunte Jeanne Rousseaud', 'Les deux sont déjà morts en 1806.', [[650,240,1330,264],[240,262,670,285]])],
 apports=[['Lu', 'La date, le mari et les deux parents.']],mots=[])

A('mariage-aujourdhui-rousseaud-1769','Mariage de Christophe Aujourd’hui et Jeanne Rousseaud',
 'En janvier 1769, Christophe Aujourd’hui, veuf, épouse Jeanne Rousseaud dans la paroisse de Rimondeix.',[805,305,1370,935],
 [('date', 'La date', 'le dix sept janvier mil sept cent soixante neuf', '', [[810,312,1295,345]]),
  ('epoux', 'Le marié', 'Christophe Aujourd’huy, laboureur, veuf de Léonarde Jeandin, du village de Saint-Avy', 'Le curé abrège « Christophe ». Le nom de sa première femme est une lecture incertaine.', [[815,375,1345,440]]),
  ('parent', 'La mariée et ses parents', 'Jeanne Rousseaud, fille de Jean Rousseaud, laboureur, et de défunte Marie Benoist', '', [[815,440,1350,525]]),
  ('temoin', 'Les présents', 'en présence et du consentement de Léonard Chudet, Antoine Pinet et de Jean […]', 'La suite est à la page suivante.', [[815,870,1360,945]])],
 apports=[['Lu', 'La date, les mariés et les parents de Jeanne.']],mots=[])

A('bapteme-marie-aujourdhui-1771','Baptême de Marie Aujourd’hui',
 'Marie naît au village de Saint-Avy et elle est baptisée le même jour, en décembre 1771.',[140,55,690,295],
 [('date', 'La date', 'le onze décembre mil sept cent soixante onze', '', [[165,62,685,88]]),
  ('epoux', 'L’enfant et ses parents', 'Marie Aujourd’huy, fille légitime de Christophe Aujourd’huy, laboureur, et de Jeanne Rousseaud sa femme', '', [[165,90,670,185]]),
  ('temoin', 'Parrain et marraine', 'Jean Rousseaud son grand père et Marie Benoist sa cousine', 'La marraine porte le nom de sa grand-mère.', [[165,188,670,262]])],
 apports=[['Lu', 'La date, les parents et le grand-père.']],mots=[])

A('mariage-nadaud-aujourdhui-1787','Mariage de Jean Nadaud et Marie Aujourd’hui',
 'En janvier 1787, Jean Nadaud, couvreur, épouse Marie Aujourd’hui, qui a seize ans et n’a plus son père.',[250,258,1220,548],
 [('date', 'La date', 'le vingt trois janvier mil sept cent quatre vingt sept', 'Le curé a corrigé le quantième.', [[262,262,1150,292]]),
  ('epoux', 'Le marié et ses parents', 'Jean Nadaud couvreur âgé d’environ vingt quatre ans, fils de Jean Nadaud laboureur et de défunte Rose Tixier', '', [[262,294,1200,348]]),
  ('parent', 'La mariée et ses parents', 'Marie Aujourd’huy âgée de seize ans, fille mineure de feu Christophe Aujourd’huy laboureur et de Jeanne Rousseaud', '', [[262,350,1205,400]]),
  ('temoin', 'Les présents', 'Jean Nadaud père, Jean Biguet, Jeanne Rousseaud mère et tutrice, Blaise Aujourd’huy oncle paternel', 'Blaise permet de remonter d’une génération.', [[255,468,1200,522]])],
 apports=[['Lu', 'La date, les âges, les parents et l’oncle.']],mots=[])

A('mariage-nadaud-rousseaud-1788','Mariage de Jean Nadaud et Jeanne Rousseaud',
 'Un an après le mariage de leurs enfants, Jean Nadaud et Jeanne Rousseaud, tous deux veufs, se marient à leur tour.',[195,465,935,1062],
 [('date', 'La date', 'Le vingt neuf janvier mil sept cent quatre vingt huit', '', [[205,470,900,497]]),
  ('epoux', 'Les mariés', 'Jean Nadaud, veuf de Rose Tixier […] et Jeanne Rousseaud veuve de Christophe Aujourd’huy', 'Le prénom Christophe est ici écrit en entier.', [[200,550,900,665]]),
  ('temoin', 'Les présents', 'Silvain Billet, Léonard Rousseaud, Gilbert Candoret et Christophe Aujourd’huy', '', [[200,915,900,1025]])],
 apports=[['Lu', 'La date, les deux veuvages et les témoins.']],mots=[])

A('naissance-elisabeth-ruchon-1768','Baptême d’Élisabeth Ruchon',
 'Élisabeth naît à Montebras, un village de Soumans, et elle est baptisée le même jour.',[60, 520, 1133, 790],
 [('date', 'La date et le village', 'Le vingt trois avril susdite année est née à Montebras et le même jour a été baptisée', '', [[170, 522, 1115, 560], [170, 552, 1115, 595]]), ('epoux', 'L’enfant', 'Élisabeth Ruchon fille légitime', '', [[320, 590, 1110, 632]]), ('parent', 'Ses parents', 'd’Antoine Ruchon tisserand et de Anne Carat', 'Le nom de la mère se lit « Corat » ici, « Carat » ailleurs.', [[170, 628, 1110, 672]]), ('temoin', 'Parrain et marraine', 'a été son parrain Gilbert Gaynet et la marraine demoiselle Élisabeth Bourdeau', 'Le nom du parrain se lit mal.', [[170, 668, 1115, 712], [170, 712, 1000, 752]])],
 apports=[['Lu', 'La date, le village et les parents.'], ['Lecture incertaine', 'Le nom du parrain.']],mots=[])

A('mariage-vernaudon-ruchon-1791','Mariage de Jean Vernaudon et d’Élisabeth Ruchon',
 'À 22 ans, Élisabeth, appelée ici Isabelle, épouse Jean Vernaudon, veuf de Jeanne Naboudet. Elle est domestique à Chazeix, dans le village de son mari.',[79, 588, 1142, 1131],
 [('date', 'La date', 'Le premier février mil sept cent quatre vingt onze', '', [[204, 594, 1063, 650]]), ('epoux', 'Le marié', 'Jean Vernaudon homme veuf de Jeanne Naboudet du village de Chazeix', '', [[204, 667, 1131, 712], [204, 703, 1086, 752]]), ('epoux', 'La mariée', 'Isabelle Ruchon, fille de défunt Antoine Ruchon et d’Anne Carat, demeurant audit village, domestique', 'Son père est mort avant 1791.', [[204, 741, 1131, 792], [204, 780, 1131, 828]]), ('temoin', 'Sa famille', 'ont assisté Anne Carat mère d’Isabelle Ruchon du village de Montebras, Jean Ruchon son frère, Léonard […]', '', [[204, 933, 1131, 975], [204, 967, 1131, 1006]])],
 apports=[['Lu', 'La date, les époux, les parents de la mariée et son métier.']],mots=[])

A('mariages-jabot-dumery-1791','Trois mariages le même jour',
 'Le curé marie trois couples d’un coup : Marie Danton, la mère de Jean, avec Nicolas Jabot ; Jean avec Marie Jabot ; sa sœur Marie avec Toussaint Jabot.',[0, 0, 833, 1240],
 [('date', 'La date', 'Le sept mars mil sept cent quatre vingt onze', '', [[55, 25, 830, 70]]), ('parent', 'La mère remariée', 'Nicolas Jabot […] âgé d’environ cinquante quatre ans veuf de Marie Auriche […] et Marie Danton âgée de cinquante trois ans veuve d’Antoine Bigouret', 'Marie Danton a déjà été veuve deux fois.', [[100, 85, 830, 130], [55, 280, 830, 315], [55, 305, 830, 350], [55, 340, 830, 380]]), ('epoux', 'Jean et Marie Jabot', 'Jean Dumery âgé d’environ vingt trois ans, fils de feu Jean Dumery et de Marie Danton, […] et Marie Jabot âgée de dix sept ans, fille de Nicolas Jabot', 'Jean a en réalité 24 ans.', [[55, 400, 830, 440], [55, 440, 830, 480], [55, 478, 830, 515], [55, 510, 830, 545]]), ('temoin', 'La sœur et le frère', 'Toussaint Jabot âgé de vingt ans fils de Nicolas Jabot […] Marie Dumery âgée de vingt un ans fille de défunt Jean Dumery et de Marie Danton', '', [[55, 590, 830, 650], [55, 650, 830, 690], [55, 740, 830, 780], [55, 775, 830, 815]])],
 apports=[['Lu', 'Les trois couples, leurs âges et leurs parents.']],mots=[['Bans', 'Annonces du mariage faites à l’église.']])

A('mariage-dumery-vincent-1794','Mariage de Jean Dumery et de Gilberte Vincent',
 'Veuf de Marie Jabot, Jean se remarie avec Gilberte Vincent. La date est celle du calendrier révolutionnaire : le 12 germinal an II.',[0, 0, 852, 1060],
 [('date', 'La date', 'Aujourd’hui douze du mois germinal l’an deuxième de la République', 'Soit le 1er avril 1794.', [[180, 20, 800, 75], [180, 60, 800, 110]]), ('parent', 'Ses parents', 'majeur et légitime de défunt Jean Dumery laboureur vivant au lieu de La Roche […] et de Marie Danton demeurant à La Bajoux', '', [[210, 505, 850, 540], [210, 540, 850, 575], [210, 575, 850, 610]]), ('epoux', 'Son veuvage', 'Ledit Jean Dumery veuf de défunte Marie Jabot', 'La première femme est morte trois ans après le mariage au plus.', [[210, 615, 850, 660]]), ('epoux', 'La mariée', 'Et Gilberte Vincent fille légitime et mineure de Jean Vincent laboureur et de Marie Laurent du village de Coudrenier', '', [[230, 660, 850, 700], [230, 700, 850, 735], [230, 735, 850, 770]])],
 apports=[['Lu', 'La date, les parents de Jean, la mort de Marie Jabot et les parents de Gilberte.']],mots=[])

A('mariage-dumery-naboudet-1799','Mariage de Jean Dumery et de Marie Naboudet',
 'Veuf de Gilberte Vincent, Jean épouse Marie Naboudet, veuve elle aussi. Elle meurt en octobre 1806.',[0, 0, 1291, 854],
 [('date', 'La date', 'Aujourd’hui dix pluviôse l’an sept de la République', 'Soit le 29 janvier 1799.', [[157, 0, 674, 34]]), ('epoux', 'Le marié', 'Jean Dumery veuf en secondes noces de Gilberte Vincent demeurant à La Chaume commune de Toulx', '', [[567, 135, 1291, 180], [157, 163, 629, 202]]), ('parent', 'Ses parents', 'de défunt Jean Dumery et de défunte Marie Danton', '', [[157, 202, 629, 238], [157, 242, 584, 275]]), ('epoux', 'La mariée', 'et Marie Naboudet veuve de Léonard Ferrandon demeurant à Lavaufranche fille de défunt Jean Naboudet et de défunte Jeanne Chezeau', '', [[152, 331, 1146, 382], [152, 369, 1056, 421]])],
 apports=[['Lu', 'La date, les époux et leurs parents.']],mots=[])

A('mariage-dumery-ruchon-1808','Mariage de Jean Dumery et d’Élisabeth Ruchon',
 'L’acte commence en bas de la page de gauche et finit en haut de la page de droite. Jean et Élisabeth ont 40 ans. Le même jour, le fils d’Élisabeth se marie aussi.',[100, 50, 1335, 945],
 [('date', 'La date', 'L’an mil huit cent huit […] et le vingt neuf du mois de février', '', [[240, 440, 715, 475]]), ('epoux', 'Le marié', 'Jean Dumery âgé de quarante ans, né en la commune de Toulx-Sainte-Croix le trente décembre mil sept cent soixante six, veuf de défunte Marie Naboudet, fils de défunt Jean Dumery et de défunte Marie Danton', 'La date de naissance est la bonne : c’est celle du baptême.', [[240, 550, 710, 590], [240, 585, 710, 640], [240, 635, 710, 680]]), ('epoux', 'La mariée', 'et Élisabeth Ruchon âgée de quarante ans, née en la commune de Soumans le vingt trois avril mil sept cent soixante huit, veuve de défunt Jean Vernaudon, fille de défunt Antoine Ruchon et de Jeanne Carat', '', [[240, 688, 710, 725], [240, 720, 710, 760], [240, 755, 710, 800]]), ('parent', 'Leur fils', 'il est né d’eux un enfant inscrit […] sous les noms de Jean Dumery, lequel ils reconnaissent pour leur fils', '', [[858, 130, 1320, 160], [858, 160, 1320, 195], [858, 195, 1320, 225]]), ('temoin', 'Les témoins', 'Léonard Ruchon âgé de quarante quatre ans, frère de la future, métayer à Montebras, Jean Ruchon, frère de la future […]', '', [[858, 215, 1320, 250], [858, 245, 1320, 278]])],
 apports=[['Lu', 'Les dates de naissance, les parents, la reconnaissance du fils.']],mots=[])

A('deces-dumery-ruchon-1827','Décès de Jean Dumery et d’Élisabeth Ruchon',
 'Jean meurt le 25 décembre 1827 à Chazeix, Élisabeth le 29. Les deux actes sont sur la même double page.',[100, 130, 1300, 890],
 [('epoux', 'Jean', 'le sieur Jean Dumeris âgé de soixante six ans propriétaire et membre du conseil municipal de cette commune', 'Il a en réalité 60 ans.', [[155, 715, 532, 732], [155, 732, 532, 748], [155, 747, 532, 762]]), ('date', 'Sa mort', 'aujourd’hui vingt cinq de ce mois à huit heures du matin', '', [[155, 698, 532, 715]]), ('parent', 'Sa femme', 'époux en quatrièmes noces d’Élisabeth Ruchon', 'C’est bien son quatrième mariage.', [[155, 762, 532, 795]]), ('epoux', 'Élisabeth', 'la nommée Élisabeth Ruchon veuve en secondes noces de Jean Dumeris', '', [[920, 318, 1292, 332], [920, 338, 1292, 372]]), ('date', 'Sa mort', 'le jour d’hier vingt neuf de ce mois à quatre heures du soir', '', [[920, 300, 1292, 332]])],
 apports=[['Lu', 'Les deux dates, le lieu et le métier.'], ['Écart', 'L’âge de Jean est trop fort de six ans.']],mots=[])

# Côté maternel du père (ancêtres de Lucette), 02/01/2027
A('deces-jean-megret-1812',"La mort de Jean Mégret",
 "Jean meurt le 5 décembre 1812, à onze heures du matin. Deux voisins vont le déclarer le lendemain. Son acte est en bas de la page.",[0,700,957,1300],
 [('date','La date',"L’an mil huit cent douze, le six du mois de décembre","C’est le jour de la déclaration.",[[298,750,825,775]]),
  ('temoin','Les déclarants',"Jean Nicaud, laboureur, âgé de soixante ans, et Jean Chicot, meunier, âgé de quarante ans","Deux voisins, qui ne savent pas signer.",[[295,870,828,905],[295,908,828,940]]),
  ('date','Le jour de la mort',"lesquels nous ont déclaré que, [le] cinq de ce mois, à onze heures du matin","Il est mort la veille.",[[298,950,825,972],[298,974,560,1000]]),
  ('epoux','Le défunt',"Mégret Jean, maçon, âgé de soixante ans, demeurant à Soumeranges","L’acte ne dit ni sa femme ni ses parents.",[[560,978,830,1008],[298,1008,865,1040]])],
 apports=[['Lu',"La date exacte, l’âge, le métier et le hameau."],['À savoir',"Les parents ne sont pas nommés."]])

A('deces-marguerite-nigron-1835',"La mort de Marguerite Nigron",
 "Marguerite meurt au Batteix le 31 janvier 1835. L’encre est très pâle. Son nom est répété dans la marge.",[0,60,967,670],
 [('date','La date',"L’an mil huit cent trente cinq, le premier du mois de février","La déclaration est faite le lendemain de la mort.",[[288,158,810,182],[288,182,700,205]]),
  ('temoin','Les déclarants',"Jean Lauzanne et autre Jean Lauzanne, tous les deux maçons, âgés de plus de trente ans","Ils habitent aussi le Batteix.",[[283,280,885,305],[283,308,830,332]]),
  ('date','Le jour de la mort',"le trente un janvier","",[[478,375,640,398]]),
  ('epoux','La défunte',"Marguerite Nigron, née à Châtelus, femme d’Étienne Lauzanne, demeurant au Batteix","C’est bien la mère de Jeanne.",[[283,425,862,455],[283,465,400,495]]),
  ('lieu','Son âge',"âgée de soixante quinze ans","Elle serait donc née vers 1760. Ses parents ne sont pas nommés.",[[370,562,640,586]]),
  ('temoin','La marge',"N° 4, Nigron Marguerite","",[[10,495,215,520]])],
 apports=[['Lu',"La date, le mari, l’âge et le hameau."],['Lecture incertaine',"Le lien des déclarants avec la défunte, écrit trop pâle."]])

A('deces-etienne-lauzanne-1841',"La mort d’Étienne Lauzanne",
 "Étienne meurt au Batteix le 24 mai 1841. Deux de ses fils, maçons, le déclarent. Son acte est l’avant-dernier bloc de la page.",[0,890,940,1200],
 [('date','La date',"L’an mil huit cent quarante un, le vingt cinq mai","C’est le jour de la déclaration.",[[180,915,700,940]]),
  ('temoin','Les fils',"[…] Lauzanne, âgé de trente quatre ans, et autre […] Lauzanne, âgé de quarante ans, tous les deux maçons, demeurant au Batteix, fils du défunt","Les deux portent, semble-t-il, le même prénom.",[[228,985,915,1012],[180,1015,900,1045]]),
  ('epoux','Le défunt',"qu’Étienne Lauzanne leur père, âgé de soixante dix huit ans, veuf de Marguerite Nigron","Il serait né vers 1763.",[[180,1048,912,1075],[180,1078,420,1102]]),
  ('date','La mort',"est décédé au Batteix, le jour d’hier à trois heures après midi","Donc le 24 mai.",[[420,1078,915,1102]])],
 apports=[['Lu',"La date, l’âge, la veuve et le hameau."]])

A('deces-silvain-megret-1841',"La mort de Silvain Mégret",
 "Silvain meurt à Soumeranges le 6 septembre 1841. Ses déclarants sont deux Rapinat. Son acte est en bas de la page.",[0,905,939,1225],
 [('date','La date',"L’an mil huit cent quarante un, le six septembre","La mort et la déclaration sont du même jour.",[[180,935,915,968]]),
  ('temoin','Un voisin Rapinat',"Antoine Rapinat, maçon, âgé de quarante quatre ans, voisin du défunt","Sept ans plus tard, la fille de Silvain épouse un Rapinat.",[[260,1010,915,1038]]),
  ('temoin','Son gendre',"Étienne Rapinat, cultivateur, âgé de vingt cinq ans, gendre du défunt, demeurant à La Forêt, commune de Genouillac","Un Rapinat a donc déjà épousé une fille de Silvain avant 1841.",[[180,1045,915,1072],[180,1078,560,1102]]),
  ('epoux','Le défunt',"Silvain Mégret, cultivateur, époux en secondes noces de Jeanne Lauzanne, âgé de cinquante huit ans","Jeanne est la mère de Catherine.",[[360,1105,915,1132],[180,1135,915,1165]])],
 apports=[['Lu',"La date, l’âge, la veuve et les deux déclarants."],['À savoir',"Le lien entre Antoine Rapinat et les ancêtres Rapinat reste à chercher."]])

A('deces-silvain-guillot-1801',"La mort de Silvain Guillot",
 "Silvain meurt à La Prugne le 10 juillet 1801. L’acte date du calendrier républicain : le 22 messidor an IX. Il est sur un formulaire imprimé.",[0,190,760,720],
 [('date','La date',"Du vingt deuxième jour du mois de messidor l’an neuf","La déclaration est du 11 juillet 1801.",[[232,210,712,245]]),
  ('epoux','Le défunt',"Silvain Guillot, décédé le vingt un messidor à onze heures du soir, cultivateur, âgé de trente huit ans, né à Saint-Dizier","Il serait né vers 1763.",[[235,250,710,275],[235,282,665,305]]),
  ('parent','Sa femme',"époux de […] Lacoste, demeurant au Theil, commune de Saint-Dizier","Marie Lacoste, son épouse.",[[232,320,612,345],[232,350,612,372]]),
  ('parent','Ses parents',"fils de feu Pierre Lacoste et de défunte Élisabeth Aubrun","« Lacoste » est le nom de sa femme : le père s’appelle sans doute Pierre Guillot.",[[235,418,645,440]]),
  ('temoin','Les déclarants',"Jean Assimon, meunier, voisin, et Jean Lacoste, cultivateur, beau-frère du défunt","Le beau-frère signe.",[[235,442,712,485],[235,488,712,535]])],
 apports=[['Lu',"La date, l’âge, le lieu de naissance, la mère."],['Déduit',"Le nom du père : Pierre Guillot, probable."]])

A('deces-jean-aussanaire-1841',"La mort de Jean Aussanaire",
 "Jean meurt le 30 novembre 1841 au Futheix, chez son gendre. Son acte est le dernier de la page.",[0,905,935,1260],
 [('date','La date',"L’an mil huit cent quarante un, le premier décembre, à deux heures après midi","C’est la déclaration.",[[152,928,905,962]]),
  ('temoin','Les déclarants',"Silvain Aussanaire, quarante cinq ans, fils du défunt, et François Mathurin, trente six ans, son gendre","Le fils habite les Bracons, le gendre le Futheix.",[[150,988,915,1012],[150,1015,915,1045],[150,1045,915,1072]]),
  ('date','La mort',"le trente du mois de novembre expiré, à une heure après midi","",[[300,1068,915,1095]]),
  ('epoux','Le défunt',"Jean Aussanaire, âgé de soixante dix huit ans, né en cette commune, veuf de Françoise Doizon, cultivateur, demeurant aux Bracons","Françoise est donc morte avant lui.",[[150,1095,915,1122],[150,1122,915,1148]]),
  ('lieu','La maison',"est décédé en la maison de François Mathurin son gendre, sise au Futheix","",[[150,1150,915,1178]])],
 apports=[['Lu',"La date, l’âge, la veuve, le fils et le gendre."]])

A('naissance-pierre-cholin-1822',"La naissance de Pierre Cholin",
 "Pierre naît aux Coussières le 23 septembre 1822, à une heure du matin. Son père le déclare le lendemain. Son acte est en bas de la page.",[0,885,905,1310],
 [('date','La date',"L’an mil huit cent vingt deux, le vingt quatre du mois de septembre","C’est la déclaration.",[[120,895,820,918],[105,920,300,948]]),
  ('parent','Le père',"Ursin Cholin, âgé de trente sept ans, laboureur, demeurant aux Coussières","Les Coussières sont aussi le village de Françoise Chaumillat.",[[455,968,850,995],[115,1000,845,1025]]),
  ('date','La naissance',"né du vingt trois de ce mois à une heure du matin","",[[125,1058,800,1085]]),
  ('epoux','La mère',"Anne Nouérat, son épouse","Le nom s’écrit aussi Moizat ou Noizat dans les actes suivants.",[[220,1078,600,1103]]),
  ('epoux','L’enfant',"auquel il a déclaré vouloir donner le prénom de Pierre","",[[125,1108,565,1135]]),
  ('temoin','Les témoins',"François Tacque, journalier, trente deux ans, et Thomas Gibard, laboureur, trente deux ans","",[[120,1135,860,1165],[120,1170,840,1200]])],
 apports=[['Lu',"La date, le hameau, le métier du père, le nom de la mère."],['Probable',"Ursin serait le fils de Françoise Chaumillat : à prouver par son mariage."]])

A('deces-nicolas-darquet-1835',"La mort de Nicolas Darquet",
 "Nicolas meurt à La Faye le 29 juillet 1835. L’acte est sur un formulaire imprimé, et il nomme ses parents.",[0,760,1021,1320],
 [('date','La date',"L’an mil huit cent trente cinq, le trentième jour du mois de juillet","C’est la déclaration.",[[262,810,790,840]]),
  ('temoin','Les déclarants',"Jean Darquet, vingt deux ans, fils du défunt, et Antoine Merot, vingt neuf ans, son ami","Jean signe « Darquet ».",[[270,935,800,1000],[270,1000,800,1025]]),
  ('date','La mort',"le vingt neuvième jour de ce mois, à neuf heures du matin","",[[450,1045,720,1070],[270,1070,430,1095]]),
  ('epoux','Le défunt',"Nicolas Darquet, âgé de soixante huit ans, propriétaire à La Faye, époux de Marie Bouchonnet","Sa femme vit encore.",[[430,1070,795,1095],[270,1092,790,1120],[270,1122,790,1150]]),
  ('parent','Ses parents',"fils de feu Victor Darquet et de feue Marie Martinat","Deux ancêtres de plus.",[[270,1140,805,1172]]),
  ('lieu','Sa naissance',"né en la commune de Saint-Marien","",[[270,1165,825,1192]])],
 apports=[['Lu',"La date, l’âge, la veuve et les deux parents."]])

A('mariage-jean-bricoteau-x-marguerite-pery-neuilly-saint-front-1745-11-09',"Le mariage de Jean Bricoteau et Marguerite Péry",
 "Le 9 novembre 1745, Jean épouse Marguerite à Neuilly-Saint-Front, dans la paroisse Saint-Remy. Leur acte est en haut de la page de gauche.",[225,70,670,410],
 [('date','La date',"L’an 1745, le neuf de novembre","",S(245,520,[(119,106)],11)),
  ('epoux','Le marié',"Jean Bricaulaux, fils de deffunt Jean Bricaulaux et de Magdeleine Berlin, ses père et mère","Le curé écrit « Bricaulaux » pour Bricoteau. Le père du marié est déjà mort.",S(634,664,[(132,130)],10)+S(246,664,[(168,150)],10)+S(255,600,[(186,170)],10)),
  ('epoux','La mariée',"et de Marie Marguerite Péry, fille de Simon Péry et de Marie Catherine Brigot, ses père et mère","",S(300,664,[(198,180)],10)+S(255,664,[(217,200)],10)),
  ('temoin','Les signatures',"L’époux et l’épouse ont déclaré ne sçavoir signer","Deux témoins signent pour eux : Étienne de Biévre et Antoine Bouquet.",S(255,655,[(355,338)],10)+S(325,525,[(371,364)],11)+S(290,490,[(392,383)],12))],
 apports=[['Lu',"La date, les mariés et leurs quatre parents."],['À savoir',"Le nom de la mère du marié peut aussi se lire « Bertin »."]])

A('bapteme-jean-louis-bricoteau-neuilly-saint-front-1751-06-17',"Le baptême de Jean Louis Bricoteau",
 "Jean Louis naît et reçoit le baptême le 17 juin 1751, à Neuilly-Saint-Front. Son acte est en bas de la page de gauche.",[130,630,700,850],
 [('date','La date',"L’an 1751, le jeudy dix sept juin est né et a été baptisé","",S(235,690,[(670,662)],11)+S(245,395,[(696,692)],10)),
  ('epoux','L’enfant',"Jean Louis","",S(243,345,[(718,716)],10)),
  ('parent','Ses parents',"fils de Jean Bricoteaux, manouvrier, et de Margueritte Péry, son épouse","",S(350,690,[(716,708)],10)+S(240,605,[(742,735)],10)),
  ('temoin','Le parrain et la marraine',"le parain a été Pierre Péry ; la maraine, Marie Louise Croch[art]","Pierre Péry porte le nom de la mère. Il signe.",S(250,690,[(764,752)],10)+S(367,482,[(805,796)],12))],
 apports=[['Lu',"La date, l’enfant, ses parents, le parrain et la marraine."],['Probable',"Jean Louis est très probablement le Louis Bricoteau mort à Latilly en 1807. Aucun acte ne le dit encore."]])

A('bapteme-marie-madeleine-bricoteau-neuilly-saint-front-1773-11-30',"Le baptême de Marie Madeleine Bricoteau",
 "Marie Madeleine naît et reçoit le baptême le 30 novembre 1773, à Neuilly-Saint-Front. Son acte, le numéro 85, est en bas de la page de gauche.",[185,560,735,830],
 [('date','La date',"L’an mil sept cent soixante treize, le trente novembre est née et a été baptisée le même jour","",S(290,722,[(582,577)],11)+S(283,545,[(602,600)],10)),
  ('epoux','L’enfant',"Marie Magdeleine","",S(430,572,[(621,619)],10)),
  ('parent','Ses parents',"fille de Louis Bricoteaux, manouvrier, et de Marie Magdeleine Lallemand, ses père et mère de légitime mariage","",S(578,720,[(619,616)],10)+S(283,710,[(649,643)],10)+S(283,722,[(675,668)],11)),
  ('temoin','Le parrain et la marraine',"le parrain Jean Bricoteaux, la marrainne Marie Jeanne Aubry, qui ont déclaré ne savoir signer","Le parrain est peut-être le grand-père de l’enfant.",S(290,722,[(706,697)],11)+S(283,722,[(736,726)],11))],
 apports=[['Lu',"La date, l’enfant, ses parents, le parrain et la marraine."],['À savoir',"À sa mort, en 1813, on lui donne 44 ans. D’après ce baptême, elle en a 39."]])

A('bapteme-marie-anne-rosalie-bricoteau-latilly-1776-01-31',"Le baptême de Marie Anne Rosalie Bricoteau",
 "Marie Anne Rosalie, sœur de Marie Madeleine, naît à Latilly le 31 janvier 1776. Son acte est en haut de la page de gauche.",[175,65,690,305],
 [('epoux','L’enfant',"Marie Anne Rosalie","",S(296,445,[(95,92)],10)),
  ('parent','Ses parents',"fille de Louis Bricoteau, manouvrier à Resson, hameau de cette paroisse, et de Magdeleine Lallemant, sa femme","La famille a quitté Neuilly pour Ressons.",S(450,682,[(91,90)],10)+S(296,680,[(117,111)],10)+S(296,440,[(144,140)],10)),
  ('date','La date',"est née et a été baptisée le trente un de janvier","L’année, 1776, est en tête du registre.",S(445,684,[(139,133)],10)+S(296,372,[(165,161)],10)),
  ('temoin','Le parrain',"le parein Estienne Bricoteau, fils mineur de Jacque Bricoteau, chartier à Neuilly St Frond","Encore des Bricoteau de Neuilly.",S(500,684,[(155,151)],10)+S(296,684,[(187,176)],10)+S(296,350,[(208,206)],10))],
 apports=[['Lu',"La date, l’enfant, ses parents et le parrain."]])

A('bapteme-marie-francoise-victoire-bricoteau-latilly-1778-02-05',"Le baptême de Marie Françoise Victoire Bricoteau",
 "Marie Françoise Victoire, sœur de Marie Madeleine, est baptisée à Latilly le 5 février 1778. Son acte est au milieu de la page de gauche.",[160,315,685,590],
 [('epoux','L’enfant',"Marie Françoise Victoire","",S(262,452,[(335,333)],10)),
  ('parent','Ses parents',"fille de Louis Bricoteau, manouvrier à Resson, hameau de cette paroisse, et de Marie Magdeleine Lallemant, sa femme","",S(455,665,[(333,331)],10)+S(262,665,[(356,352)],10)+S(262,545,[(380,378)],10)),
  ('date','La date',"est née le quatre février et a été baptisée le cinq","",S(552,668,[(378,375)],10)+S(256,500,[(403,400)],10)),
  ('temoin','Le parrain',"le parein a été François Lallemant, fils mineur de François Jean Louis Lallemant, manouvrier au Vadon, paroisse de Mongru","Il porte le nom de la mère. C’est peut-être un parent.",S(254,668,[(427,419)],10)+S(250,668,[(456,453)],10)+S(250,402,[(480,476)],10))],
 apports=[['Lu',"La date, l’enfant, ses parents et le parrain."]])

A('mariage-simon-pery-x-marie-catherine-brigault-neuilly-saint-front-1717-10-19',"Le mariage de Simon Péry et Marie Catherine Brigault",
 "Le 19 octobre 1717, Simon épouse Marie Catherine à Neuilly-Saint-Front, dans la paroisse Saint-Remy. Leur acte est au milieu de la page de gauche.",[130,360,670,640],
 [('date','La date',"L’an de grace mil sept cent dix sept, mardi dix neufvième octobre","Un seul ban est publié. Une dispense évite les deux autres.",S(175,645,[(379,374)],11)+S(175,360,[(398,395)],10)),
  ('epoux','Le marié',"Simon Péry, fils de Simon Péry et de Marie Brisfoteau, ses père et mère","Le nom de sa mère est aussi écrit Briffoteau.",S(378,635,[(476,473)],10)+S(175,568,[(493,488)],10)),
  ('epoux','La mariée',"et de Marie Catherine Brigault, fille de défunt Pierre Brigault et Julienne Dieu, ses père et mère","Son père est déjà mort.",S(570,630,[(487,486)],10)+S(175,655,[(513,504)],10)+S(175,465,[(528,524)],10)),
  ('temoin','Les marques',"marque de Simon Péry ; marque de Pierre Péry","Ils dessinent leurs initiales : ils ne savent pas écrire leur nom.",[[150,600,285,610,24]])],
 apports=[['Lu',"La date, les mariés et leurs quatre parents."],['À savoir',"Quinze mois plus tard, Louis Péry, frère de Simon, épouse Marie Marguerite Brigault, sœur de Marie Catherine."]])

A('deces-julienne-dieu-veuve-de-pierre-brigault-neuilly-saint-front-1721-09-06',"La mort de Julienne Dieu",
 "Julienne, veuve de Pierre Brigault, meurt à Neuilly-Saint-Front le 6 septembre 1721. Son acte est en bas de la page de gauche.",[100,630,675,815],
 [('date','La date',"Semedy 6 7bre 1721","« 7bre » veut dire septembre.",S(133,370,[(654,649)],11)),
  ('epoux','La défunte',"Julienne Dieu, veufve de Pierre Brigaut, agée d’environ soixante cinq ans","Elle serait donc née vers 1656.",S(380,650,[(676,671)],11)+S(128,650,[(697,692)],11)+S(132,178,[(717,715)],10)),
  ('lieu','L’enterrement',"son corps a été inhumé le même jour, au soir, avec les prières et cérémonies accoutumées","",S(200,640,[(714,709)],11)+S(132,655,[(735,730)],11)),
  ('parent','Sa famille',"en présence de ses enfans, parens et voisins","",S(200,640,[(755,748)],11)+S(145,210,[(775,773)],10))],
 apports=[['Lu',"La date, l’âge, le nom du mari et la présence des enfants."]])

A('bapteme-marie-marguerite-pery-neuilly-saint-front-1723-07-18',"Le baptême de Marie Marguerite Péry",
 "Marie Marguerite reçoit le baptême à Neuilly-Saint-Front le 18 juillet 1723. Son acte est le deuxième de la page de droite.",[675,228,1205,380],
 [('date','La date',"Dimanche 18 juillet 1723","",S(692,920,[(254,244)],11)),
  ('epoux','L’enfant',"Marie Marguerite","",S(1095,1180,[(239,236)],10)+S(695,810,[(274,269)],10)),
  ('parent','Ses parents',"fille de Simon Péry et de Marie Catherine Brigault, mariez ensemble, de cette paroisse","",S(822,1168,[(268,253)],10)+S(692,1190,[(295,272)],11)),
  ('temoin','Le parrain et la marraine',"Le parrain Étiene de Bierve, marchand bonnetier ; la marraine Marguerite […]","Étienne signe ici. Il signe encore au mariage de sa filleule, en 1745.",S(725,1190,[(312,290)],11)+S(697,930,[(333,319)],11)+S(985,1180,[(354,340)],12))],
 apports=[['Lu',"La date, l’enfant, ses parents et le parrain."],['Mal lisible',"Le nom de la marraine est taché."]])

A('bapteme-julienne-brigault-fille-de-pierre-neuilly-saint-front-1690-03-02',"Le baptême de Julienne Brigault",
 "Julienne, sœur aînée de Marie Catherine, reçoit le baptême à Neuilly-Saint-Front le 2 mars 1690. Son acte est au milieu de la page de gauche.",[150,375,675,570],
 [('date','La date',"Ce jourd’huy deuxième mars 1690","",S(170,545,[(402,404)],12)),
  ('epoux','L’enfant',"Jullienne","",S(548,630,[(424,420)],10)),
  ('parent','Ses parents',"fille de Pierre Brigault, clerc, et de Jullienne Dieu, ses père et mère","Le clerc aide le curé à l’église et tient souvent l’école.",S(182,635,[(446,440)],12)+S(182,390,[(466,464)],11)),
  ('temoin','Le parrain et la marraine',"le parain Vincent Herbelin, la maraine Marguerite Bailleux, lesquels ont signez","",S(400,668,[(467,462)],12)+S(188,650,[(487,482)],12)+S(180,290,[(508,506)],10)),
  ('temoin','La signature du père',"Brigault","Il signe ici comme père. Ailleurs sur la page, il signe « Brigault, clerc » au bas des actes d’enterrement.",[[498,530,665,520,20]])],
 apports=[['Lu',"La date, l’enfant, ses parents, le métier du père et sa signature."]],
 mots=[['Clerc',"Homme de la paroisse qui assiste le curé, chante et tient parfois l’école."]])

A('deces-marie-bouchonnet-1838',"La mort de Marie Bouchonnet",
 "Marie meurt à La Faye le 1er avril 1838, trois ans après son mari. Son acte est le troisième de la double page, en bas à gauche, et il nomme ses parents.",[90,500,720,930],
 [('date','La date',"L’an mil huit cent trente huit, le deuxième jour du mois d’avril","C’est la déclaration.",[[185,548,545,585]]),
  ('temoin','Les déclarants',"François Châtelin, trente sept ans, et Mathurin Gaty, trente deux ans, amis de la défunte","Deux voisins, aucun enfant.",[[188,625,558,702]]),
  ('date','La mort',"le premier jour de ce mois, à cinq heures du matin","",[[190,704,548,722]]),
  ('epoux','La défunte',"Marie Bouchonnet, âgée de soixante cinq ans, sans profession, à La Faye","Elle serait née vers 1773.",[[190,720,552,755]]),
  ('parent','Ses parents',"fille de feu Jean Bouchonnet et de feue Anne Combeau","Deux ancêtres de plus.",[[370,754,552,772],[190,768,470,790]]),
  ('epoux','Son mari',"veuve de Nicolas Darquet, et née en cette commune","Elle est née à Nouzerines.",[[300,785,565,805],[190,802,400,820]])],
 apports=[['Lu',"La date, l’âge, le mari et les deux parents."]])

A('deces-francoise-doizon-1829',"La mort de Françoise Doizon",
 "Françoise meurt aux Bracons le 4 novembre 1829, un mois après le mariage de son fils Silvain. L’acte ne nomme pas ses parents.",[760,60,1380,420],
 [('date','La date',"L’an mil huit cent vingt neuf, le cinquième jour du mois de novembre","C’est la déclaration.",[[890,122,1260,168]]),
  ('temoin','Les déclarants',"Pierre Chauvet, trente quatre ans, maréchal, gendre de la défunte, et Jean Huguet, soixante cinq ans, son voisin","Lecture des noms à confirmer.",[[890,208,1305,250]]),
  ('date','La mort',"le quatre de ce mois, à deux heures du soir","",[[1000,250,1295,272]]),
  ('epoux','La défunte',"Françoise Doizon, âgée de cinquante huit ans, épouse de Jean Aussanaire, demeurant aux Bracons","Elle serait née vers 1771.",[[1000,272,1290,288],[890,284,1290,302]])],
 apports=[['Lu',"La date, l’âge et le mari."]])

A('bapteme-marie-catherine-brigault-neuilly-saint-front-1695-01-28',"Le baptême de Marie Catherine Brigault",
 "Marie Catherine, fille du clerc de la paroisse, reçoit le baptême à Neuilly-Saint-Front le 28 janvier 1695. Son acte est en bas de la page de droite.",[630,395,1165,785],
 [('date','La date',"L’an mil six cent quatre vingt quinze, le vingt huit janvier","",S(645,1120,[(427,411)],12)+S(645,920,[(450,446)],12)),
  ('parent','Ses parents',"la fille de Pierre Brigault, clerc de ladite paroisse, et de Jullienne Dieu, ses père et mère","",S(1060,1155,[(494,490)],12)+S(645,1155,[(529,517)],13)+S(645,1085,[(558,552)],13)),
  ('epoux','L’enfant',"à laquelle on a imposé le nom de Marie Catherine","",S(765,1135,[(585,576)],13)+S(645,920,[(618,617)],13)),
  ('temoin','Le parrain et la marraine',"le parrein Charles Vign[…] et la marreine Marie Catherine Deschamps","Elle porte les prénoms de sa marraine. La fin du nom du parrain se lit mal.",S(930,1150,[(615,606)],13)+S(645,1105,[(645,639)],13)+S(645,975,[(675,672)],13)),
  ('temoin','La signature du père',"Brigault","Le curé note que le père est présent. Il signe avec un grand paraphe.",[[635,732,925,728,40]])],
 apports=[['Lu',"La date, l’enfant, ses parents et la marraine."],['À savoir',"Marie Catherine a donc vingt-deux ans quand elle épouse Simon Péry, en octobre 1717."]])

A('mariage-gendreau-rabillon-1767',"La double noce du Boischevron",
 "Le 27 octobre 1767, Étienne Gendreau épouse Anne Rabillon. Le même jour, le frère d’Anne épouse la demi-sœur d’Étienne. L’acte est sur la page de gauche, au milieu.",[80,285,720,600],
 [('date','La date',"Le vingt sept octobre mil sept cens soixante sept, après les publications","",[[180,292,690,328]]),
  ('epoux','Le marié',"Étienne Gendreau, laboureur, fils de défunt Claude Gendreau et de défunte Marie Rapin, du village du Boischevron","Deux ancêtres de plus.",[[240,308,690,330],[180,328,690,348]]),
  ('epoux','La mariée',"Anne Rebillion, fille de défunt Jean Rebillion, laboureur, et de défunte Jeanne Doison, du village de Chestibillion, paroisse de Bétête","Deux autres.",[[375,348,690,370],[180,368,690,390],[180,388,425,412]]),
  ('parent','L’autre couple',"Jacques Rebillion, frère d’Anne, et Marie Gendreau, fille de Claude Gendreau et de Marguerite Bordat","Claude Gendreau s’était remarié.",[[425,386,690,408],[180,408,690,488]]),
  ('temoin','Les témoins',"George Combaud, Pierre Jannot, Léonard Doison et Jean Rebillion","Aucun ne sait signer.",[[180,535,690,572]])],
 apports=[['Lu',"La date, les deux mariés et leurs quatre parents."]])

A('naissance-marie-bouchonnet-1772',"Le baptême de Marie Bouchonnet",
 "Marie naît à La Faye le dernier jour de février 1772, une année bissextile, et elle est baptisée le lendemain. L’acte est sur la page de gauche.",[60,310,700,450],
 [('date','La date',"Du dernier février mil sept cent soixante douze, est née, et a été baptisée le premier mars","Le 29 février.",[[150,325,690,368]]),
  ('parent','Ses parents',"Marie, fille de Jean Bouchonnet, laboureur, et d’Anne Combaud sa femme, du village de La Faye","",[[140,368,690,410]]),
  ('temoin','Les parrains',"Antoine Larigoderie et Marie Bouchonnet","La marraine porte le nom de la famille.",[[140,408,690,432]])],
 apports=[['Lu',"La naissance, le village et les parents."]])

A('deces-etienne-gendreau-1807',"La mort d’Étienne Gendreau",
 "Étienne meurt au Boischevron le 17 avril 1807. Son acte est en haut de la page de gauche. Il ne nomme pas ses parents.",[100,60,710,430],
 [('date','La date',"L’an mil huit cent sept, le dix huit du mois d’avril","C’est la déclaration.",[[210,105,560,150]]),
  ('parent','Le déclarant',"Jacques Gendreaux, fils du défunt, âgé de trente trois ans, propriétaire au Boischevron","",[[210,188,600,222]]),
  ('epoux','Le défunt',"le dix sept de ce mois, est décédé Étienne Gendreaux, âgé de soixante deux ans, homme marié avec Anne Rébillion","Il serait né vers 1745.",[[210,240,620,300]]),
  ('temoin','Le neveu',"Silvain Rebillon, neveu du défunt, âgé de trente trois ans","Lecture à confirmer.",[[210,300,690,330]])],
 apports=[['Lu',"La date, l’âge, la femme et le fils."]])

A('deces-marie-doizon-1822',"La mort de Marie Doizon",
 "Marie meurt le 24 novembre 1822, à Nouzerines. Son acte est en haut de la page de gauche. Il la dit âgée de quatre-vingt-treize ans.",[90,85,630,470],
 [('date','La date',"L’an mil huit cent vingt deux, le vingt cinquième jour du mois de novembre","C’est la déclaration.",[[120,134,500,177]]),
  ('temoin','Les gendres',"Antoine Mayet, cinquante ans, et Antoine Thomas, quarante deux ans, tous les deux gendres de la défunte","Antoine Thomas, de La Chinaud, est le mari de sa fille Jeanne.",[[115,217,500,281]]),
  ('epoux','La défunte',"Marie Doizon, âgée de quatre vingt treize ans, veuve de feu Jean Jannot","L’âge est peut-être grossi. Le village se lit mal.",[[115,291,500,359]])],
 apports=[['Lu',"La date, l’âge, le mari et deux gendres."],['À savoir',"L’acte ne nomme pas ses parents."]])

A('deces-jean-ladet-1830',"La mort de Jean Ladet",
 "Jean meurt à Montjoint le 29 janvier 1830. Son acte est en bas de la page de droite.",[720,460,1300,850],
 [('date','La date',"L’an mil huit cent trente, le trentième jour du mois de janvier","C’est la déclaration.",[[912,531,1277,574]]),
  ('parent','Ses fils',"Philippe Ladet, trente cinq ans, et Barthélemy Ladet, trente trois ans, propriétaires","Barthélemy est l’ancêtre de Camille.",[[900,611,1277,647]]),
  ('epoux','Le défunt',"le vingt neuvième jour de ce mois, à onze heures du matin, Jean Ladet, âgé de cinquante sept ans","Il serait né vers 1773.",[[912,649,1267,701]]),
  ('epoux','Sa femme',"veuf de feue Gilberthe Ladure","",[[900,699,1197,719]])],
 apports=[['Lu',"La date, l’âge, la femme et deux fils."]])

A('deces-antoinette-lamore-1830',"La mort d’Antoinette Lamore",
 "Antoinette meurt à La Bétoulière le 15 avril 1830, deux mois et demi après Jean Ladet. Son acte est en haut de la page de droite.",[725,90,1300,440],
 [('date','La date',"L’an mil huit cent trente, le seizième jour du mois d’avril","C’est la déclaration.",[[917,137,1277,181]]),
  ('temoin','Les neveux',"Jean et Antoine Mousseau, frères, colons à La Bétoulière, neveux de la défunte","",[[912,214,1277,252]]),
  ('epoux','La défunte',"le quinzième jour de ce mois, à neuf heures du matin, Antoinette Lamore","",[[912,257,1279,318]]),
  ('epoux','Son mari',"âgée de soixante dix ans, veuve de feu Jean Bourdeau, colon","",[[912,297,1277,335]])],
 apports=[['Lu',"La date, l’âge et le mari."],['À savoir',"L’acte ne nomme pas ses parents."]])

A('mariage-simon-pery-x-marie-briffoteau-neuilly-saint-front-1691-04-30',"Le mariage de Simon Péry et Marie Briffoteau",
 "Simon et Marie se marient à Neuilly-Saint-Front, dans la paroisse Saint-Front, le 30 avril 1691. Leur acte est en bas de la page de gauche.",[190,505,690,785],
 [('date','La date',"Le trentiesme jour du mois d’apvril mil six cens quatre vingt et unze","",S(222,640,[(521,524)],11)+S(220,347,[(542,541)],11)),
  ('epoux','Le marié',"Simon Péry, aagé de vingt quatre ans ou environ, de la parroisse du Mont Saint Remy de Nully","« Nully » est Neuilly. La ville a deux paroisses, Saint-Front et Saint-Remy-du-Mont.",S(488,648,[(558,556)],11)+S(216,668,[(575,574)],11)+S(216,390,[(594,593)],11)),
  ('epoux','La mariée',"Marie Briffoteaux, aagée de vingt deux ans ou environ, de cette parroisse","",S(448,658,[(591,590)],11)+S(210,648,[(611,611)],11)),
  ('temoin','Les signatures',"Trois témoins et le curé Dombras","Les mariés ne signent pas.",[[232,705,472,700,14],[310,732,400,725,18],[468,728,622,728,20],[206,752,400,752,20]])],
 apports=[['Lu',"La date, les deux noms, les deux âges et les paroisses."],['À savoir',"L’acte ne nomme pas les parents. Simon serait né vers 1667 et Marie vers 1669."]])

A('bapteme-simon-pery-neuilly-saint-front-1692-02-03',"Le baptême de Simon Péry",
 "Simon, premier enfant de Simon Péry et de Marie Briffoteau, reçoit le baptême le 3 février 1692. Son acte est au milieu de la page de gauche.",[190,235,690,405],
 [('date','La date',"Le troiziesme jour du mois de febvrier mil six cens quatre vingt et douze","",S(222,645,[(256,252)],11)+S(215,480,[(275,271)],11)),
  ('epoux','L’enfant',"Simon","",S(296,345,[(295,294)],11)),
  ('parent','Ses parents',"filz de Simon Péry et de Marie Briffoteaux, ses père et mère","Ils sont mariés depuis neuf mois.",S(352,645,[(293,287)],11)+S(213,498,[(314,309)],11)),
  ('temoin','Le parrain et la marraine',"son parain Pierre […] ; sa maraine Élizabeth […], qui a déclaré ne sçavoir signé","Le parrain signe, la marraine non. Leurs noms de famille se lisent mal.",S(500,605,[(311,308)],11)+S(212,645,[(337,329)],11)+S(212,670,[(355,350)],11)),
  ('temoin','Les signatures',"Le parrain et le curé Dombras","",[[212,390,345,394,13],[490,373,645,375,18]])],
 apports=[['Lu',"La date, l’enfant et ses parents."],['À savoir',"Simon a vingt-cinq ans quand il épouse Marie Catherine Brigault, en octobre 1717."]])

A('mariage-pierre-brigault-x-julienne-dieu-neuilly-saint-front-1689-06-20',"Le mariage de Pierre Brigault et Julienne Dieu",
 "Pierre, clerc de la paroisse voisine, épouse Julienne le 20 juin 1689, deux mois après la mort de sa première femme. L’acte est au milieu de la page de gauche.",[130,237,675,560],
 [('date','La date',"Le vingtiesme jour du mois de juin mil six cens quatre vingt et neuf","",S(178,645,[(255,250)],11)+S(168,292,[(273,269)],11)),
  ('epoux','Le marié',"Pierre Brigault, aagé de quarante deux ans ou environ, de la parroisse du Mont Saint Remy de Nully","Il serait né vers 1647.",S(390,648,[(287,284)],11)+S(155,645,[(310,300)],12)+S(155,262,[(329,325)],12)),
  ('epoux','La mariée',"Julienne Dieu, aagée de trente quatre ans ou environ, de cette parroisse","Elle serait née vers 1655.",S(325,640,[(326,319)],12)+S(168,455,[(352,345)],12)),
  ('temoin','Les témoins',"présence d’Alexandre Brigault, Jean Brigault, Pierre Dieu, Louis Dieu […]","Alexandre est le frère du marié, d’après un acte d’avril 1689.",S(168,610,[(418,395)],12)+S(165,640,[(437,416)],12)),
  ('temoin','Les signatures',"Trois Brigault et Louis Dieu","Chez le clerc, toute la famille sait écrire.",[[160,464,360,455,24],[370,455,628,445,24],[410,503,605,495,20],[165,510,350,508,20]])],
 apports=[['Lu',"La date, les deux noms, les deux âges, les paroisses et les témoins."],['À savoir',"L’acte ne nomme pas les parents des mariés."]])

A('mariage-francois-nicolas-lhermitte-x-marie-jeanne-petronille-girault-sommelans-1792-12-04',"Le mariage de François Nicolas Lhermitte et Pétronille Girault",
 "Ils se marient à la mairie de Sommelans le 4 décembre 1792, l’an premier de la République. C’est un des tout premiers mariages civils du village.",[115,62,690,600],
 [('date','La date',"Ce jourd’huy quatre décembre mil sept cent quatre vingt douze, l’an premier de la république françoise","L’officier écrit d’abord « vingt novembre », puis le raye.",S(222,648,[(83,82)],12)+S(203,628,[(103,102)],10)+S(200,275,[(124,124)],10)),
  ('epoux','Le marié',"François Nicolas Lhermite, manouvrier, né le quinze février mil sept cent soixante six","« Nicolas » est ajouté dans la marge.",S(405,625,[(147,147)],11)+S(200,465,[(165,166)],11)+[[126,156,186,158,12]]),
  ('parent','Ses parents',"son père Alexis Lhermitte, manouvrier, domicilié en la commune de Neuilly Saint Front, et Marie Jeanne Lebrun, sa mère","",S(468,648,[(168,167)],11)+S(198,648,[(181,186)],11)+S(198,370,[(203,203)],11)),
  ('epoux','La mariée',"Marie Jeanne Pétronille Giraut, née le vingt sept may mil sept cent soixante six","Son acte de baptême dit le 25 mai.",S(222,635,[(222,226)],11)+S(198,402,[(242,241)],11)),
  ('parent','Ses parents',"son père deffunt Pierre Girault et sa mère Genevière Grégoire, tous de la commune de Sommelan","",S(406,625,[(243,245)],11)+S(198,655,[(262,265)],11)),
  ('temoin','Les témoins',"Pierre Louis Fiseux, garde champêtre, son beau père ; François Grégoire, oncle maternel de la fille","Pierre Louis est le second mari de sa mère.",S(345,640,[(285,285)],11)+S(200,658,[(305,306)],11)+S(200,658,[(325,326)],11)),
  ('temoin','La signature du père',"Alexis Lhermitte","Le père du marié signe. Les mariés déclarent qu’ils ne savent pas écrire.",[[400,512,578,516,15]])],
 apports=[['Lu',"Les noms, les dates de naissance et les quatre parents."],['À savoir',"Ce François est bien le père de Victor Bonaventure, né en 1807 : même village, même âge, même femme. On l’appelle parfois Alexis, comme son père."]])

A('bapteme-francois-theodore-delahaye-parrain-lhermitte-marraine-girault-sommelans-1784-11-12',"Nicolas et Pétronille, parrain et marraine",
 "Le 12 novembre 1784, à Sommelans, le fils d’un berger est baptisé. Son parrain et sa marraine ont dix-huit ans. Ils se marieront huit ans plus tard.",[695,545,1215,810],
 [('date','La date',"L’an mil sept cent quatre vingt quatre, le douze de novembre","",S(705,1180,[(576,562)],13)+S(703,812,[(607,604)],12)),
  ('epoux','L’enfant',"François Théodore, fils de Joseph Delahaye, berger en ce lieu, et de Charlotte Bluquette, son épouse","",S(953,1182,[(630,618)],12)+S(703,1195,[(663,648)],13)+S(703,910,[(694,688)],12)),
  ('temoin','Le parrain',"le parrain a été Nicolas François Lhermitte","",S(922,1180,[(687,676)],12)+S(708,892,[(722,716)],12)),
  ('temoin','La marraine',"la marraine a été Marie Jeanne Pétronille Giraut","",S(898,1180,[(714,702)],12)+S(700,972,[(751,746)],13)),
  ('lieu','Ils ne signent pas',"lesquels ont déclaré ne sçavoir signer, de ce interpellé","",S(985,1180,[(744,737)],12)+S(698,1070,[(775,769)],13))],
 apports=[['Lu',"Les noms du parrain et de la marraine, dans la même phrase."],['À savoir',"On choisit souvent pour parrain et marraine deux jeunes gens du village. Ceux-ci se marient le 4 décembre 1792."]])

A('mariage-pierre-louis-fisseux-x-marie-genevieve-gregoire-veuve-girault-sommelans-1780-01-11',"Le second mariage de Marie Geneviève Grégoire",
 "Veuve de Pierre Girault, Marie Geneviève se remarie à Sommelans le 11 janvier 1780. Sa fille Pétronille a treize ans.",[165,78,690,825],
 [('date','La date',"L’an mil sept cent quatre vingt, le onze de janvier","",S(180,632,[(97,94)],12)),
  ('epoux','Le marié',"Pierre Louis Fisseux, mannouvrier, agé d’environ quarante six ans","",S(436,632,[(220,219)],12)+S(182,552,[(251,246)],12)),
  ('epoux','La mariée',"Marie Geneviève Grégoire, agée d’environ trente neuf ans, veuve de Pierre Giraut, mannouvrier, aussi de cette paroisse","",S(186,655,[(352,346)],12)+S(182,650,[(376,369)],12)+S(184,290,[(402,400)],12)),
  ('parent','Son oncle',"Nicolas Viet, laboureur en ce lieu, oncle maternel de l’épouse","C’est le frère de sa mère, Marie Jeanne Viet.",S(570,635,[(506,505)],12)+S(184,630,[(541,533)],12)),
  ('parent','Son frère et son beau-frère',"François Grégoire, mannouvrier à Maubry ; Pierre Bourniche, mannouvrier en ce lieu, beau frère","Maubry est un hameau de Neuilly-Saint-Front.",S(210,630,[(566,560)],12)+S(184,635,[(590,587)],12)+S(465,635,[(615,613)],12)+S(184,565,[(643,640)],12)),
  ('temoin','Les signatures',"Viet, François Grégoire, Pierre Bourniche, Maugras, Pierre Fisseux","Maugras est le maître d’école. La mariée ne sait pas signer.",[[205,712,290,712,14],[182,745,378,732,16],[400,727,648,725,18],[180,780,295,778,15],[312,772,460,765,15]])],
 apports=[['Lu',"La date, les mariés, le nom du premier mari et les liens des témoins."],['À savoir',"Pierre Louis devient le beau-père de Pétronille. Il est témoin à son mariage, en 1792."]])

A('naissance-marie-jeanne-cecile-lhermitte-sommelans-1795-03-27',"La naissance de Marie Jeanne Cécile Lhermitte",
 "Marie Jeanne Cécile, fille de François et de Pétronille, naît à Sommelans le 7 germinal an III, c’est-à-dire le 27 mars 1795. Son acte est au milieu de la page de gauche.",[90,265,680,725],
 [('date','La date',"Ce jourd’huy sept germinal l’an trois de la république","",S(170,628,[(286,293)],12)),
  ('parent','Le père',"Pierre François Lhermitte, manouvrié demeurant en cette commune","L’officier se trompe de premier prénom : c’est François Nicolas.",S(520,628,[(342,344)],10)+S(166,628,[(357,358)],9)),
  ('epoux','L’enfant',"une fille née le sept germinal, trois et demy du matin […] Marie Jeanne Cécile","",S(345,612,[(508,509)],10)+S(160,395,[(523,523)],10)+S(443,605,[(561,566)],10)+S(160,300,[(573,573)],10)),
  ('parent','La mère',"Marie Jeanne Pétronille Giro, sa femme","L’officier écrit le nom comme il l’entend : Giro pour Girault.",S(158,490,[(539,545)],11)),
  ('temoin','Un témoin',"Geneviève Cécile Aurelle Giro, fille de défunt Pierre Giro et Geneviève Grégoire","Elle a les mêmes parents que la mère. C’est sa sœur, et l’enfant porte son prénom, Cécile.",S(372,625,[(380,380)],9)+S(166,585,[(395,397)],10)+S(166,325,[(417,415)],11))],
 apports=[['Lu',"La date, l’enfant, ses deux parents et sa tante."]],
 mots=[['Germinal',"Mois du calendrier révolutionnaire, de la fin mars à la mi-avril."]])

A('bapteme-marie-jeanne-petronille-girault-sommelans-1766-05-25',"Le baptême de Marie Jeanne Pétronille Girault",
 "Marie Jeanne Pétronille naît et reçoit le baptême à Sommelans le 25 mai 1766. Son acte est le premier de l’année, en bas de la page de droite.",[765,595,1275,850],
 [('date','La date',"L’an mil sept cent soixante six, le vingt cinq de may, est née et le même jour a été baptisée","",S(785,1235,[(606,620)],12)+S(785,1115,[(634,650)],12)),
  ('epoux','L’enfant',"Marie Jeanne Pétronille","",S(868,1052,[(667,676)],12)),
  ('parent','Ses parents',"fille de Pierre Giraut, mannouvrier, et de Geneviève Grégoire, son épouse","",S(1062,1205,[(678,684)],12)+S(780,1210,[(692,708)],13)+S(783,842,[(716,718)],12)),
  ('temoin','Le parrain et la marraine',"le parrain a été Pierre Ducrocq, la marraine Marie Jeanne Grégoire, qui ont signez avec nous","Un Pierre Ducrocq est aussi témoin à son mariage, en 1792.",S(848,1190,[(722,738)],12)+S(783,1235,[(752,768)],13)),
  ('temoin','Les signatures',"Pierre Ducrocq, Marie Jeanne Grégoire","Une femme de la famille sait écrire son nom.",[[768,830,948,832,14],[950,832,1215,818,16]])],
 apports=[['Lu',"La date, l’enfant, ses deux parents, le parrain et la marraine."]])

A('bapteme-francois-nicolas-lhermitte-neuilly-saint-front-1766-02-16',"Le baptême de François Nicolas Lhermitte",
 "François Nicolas naît à Neuilly-Saint-Front le 15 février 1766 et reçoit le baptême le lendemain. Son acte, à l’encre pâle, porte le numéro 23, en bas de la page de gauche.",[130,500,715,785],
 [('date','La date',"L’an mil sept cens soixante six, le seizième jour de février, est né d’hier à sept heures du matin","Il est donc né le 15 février.",S(248,712,[(523,521)],12)+S(248,670,[(550,545)],12)),
  ('epoux','L’enfant',"François Nicolas","",S(245,420,[(603,598)],12)),
  ('parent','Ses parents',"fils d’Alexis Lhermitte, manouvrier, et de Marie Jeanne Lebrun, ses père et mère, de cette paroisse","",S(422,708,[(598,591)],12)+S(252,708,[(625,608)],12)),
  ('temoin','Le parrain et la marraine',"le parrain François Viet, la marraine Marie Marguerite […], qui ont déclaré ne savoir signer","Les Viet sont la famille du beau-père d’Alexis.",S(320,695,[(647,633)],12)+S(246,705,[(675,660)],12))],
 apports=[['Lu',"La date, l’enfant et ses deux parents. La date de naissance est celle que donne l’acte de mariage de 1792."],['Mal lisible',"Le nom de la marraine."]])

A('mariage-pierre-girault-x-marie-genevieve-gregoire-sommelans-1761-11-17-p1',"Le mariage de Pierre Girault et Marie Geneviève Grégoire, première page",
 "Pierre Girault, né à Chézy-en-Orxois, se marie à Sommelans le 17 novembre 1761. L’acte commence en bas de la page de droite.",[705,600,1225,815],
 [('date','La date',"L’an mil sept cent soixante un, le dix sept de novembre","",S(710,1160,[(622,620)],12)+S(716,805,[(655,654)],12)),
  ('epoux','Le marié',"Pierre Giraut, mannouvrier, natif de Chézy en Orxois, né le trente janvier mil sept cent trente cinq","La date est exacte : son acte de baptême existe.",S(850,1180,[(683,680)],12)+S(718,1185,[(710,705)],12)+S(718,815,[(740,737)],12)),
  ('parent','Ses parents',"fils majeur des deffunts Pierre Giraut, mannouvrier, et d’Antoinette Dufresne, tous deux morts à Chézy en Orxois","Il a vingt-six ans et n’a plus ses parents.",S(820,1180,[(738,730)],12)+S(718,1165,[(772,763)],12)+S(718,975,[(800,794)],12))],
 apports=[['Lu',"La date, le marié, sa date de naissance et ses parents."],['À savoir',"La suite de l’acte, avec la mariée, est sur la page suivante."]])

A('mariage-pierre-girault-x-marie-genevieve-gregoire-sommelans-1761-11-17-p2',"Le mariage de Pierre Girault et Marie Geneviève Grégoire, seconde page",
 "La suite de l’acte nomme la mariée, ses parents et les témoins. Elle remplit la page de gauche.",[150,90,690,825],
 [('epoux','La mariée',"Marie Geneviève Grégoire, née le vingt huit septembre mil sept cent quarante un","« Marie » est le dernier mot de la page d’avant. Elle a vingt ans.",S(175,648,[(106,102)],12)+S(172,408,[(134,131)],12)),
  ('parent','Ses parents',"fille mineure de deffunt Simon Grégoire, mannouvrier, et de Marie Jeanne Viet […], tous deux de cette paroisse","",S(412,650,[(131,128)],12)+S(172,650,[(168,155)],12)+S(175,620,[(197,187)],12)),
  ('temoin','Le tuteur du marié',"François Dufresne, mannouvrier, demeurant à Monmarlet, hameau de Damard, tuteur de l’époux","C’est un parent de sa mère, Antoinette Dufresne.",S(390,655,[(468,462)],12)+S(172,645,[(505,487)],12)+S(178,285,[(531,528)],12)),
  ('parent','Le consentement de la mère',"Marie Jeanne Viet, de cette paroisse, mère de l’épouse","",S(300,650,[(527,512)],12)+S(172,335,[(560,554)],12)),
  ('temoin','Un oncle',"Nicolas Viet, mannouvrier en ce lieu, oncle maternel de l’épouse","",S(475,628,[(579,570)],12)+S(172,650,[(618,595)],12)),
  ('temoin','Les signatures',"Jary, Chain, Pierre Maugras clerc, Nicolas Viet, Joseph Viet […]","La mariée déclare qu’elle ne sait pas signer.",[[500,740,605,738,18],[155,772,450,768,14],[450,763,578,760,13],[152,800,272,790,12]])],
 apports=[['Lu',"La mariée, sa date de naissance, ses parents, le tuteur et l’oncle."]])

A('mariage-simon-gregoire-x-marie-jeanne-viet-sommelans-1741-06-27',"Le mariage de Simon Grégoire et Marie Jeanne Viet",
 "Un charretier et une servante se marient à Sommelans le 27 juin 1741. L’acte, d’une écriture très serrée, est au milieu de la page de gauche.",[170,270,690,480],
 [('date','La date',"L’an mil sept cent quarante et un, le vingt septième jour du mois de juin","",S(182,655,[(290,280)],9)),
  ('epoux','Le marié',"Simon Gringoire, fils de deffunt Louis Gringoire, vivant chartier, et de deffunte Magdelaine Després, ses père et mère, agé de vingt quatre ans","Le curé écrit Gringoire. Les actes suivants écrivent Grégoire.",S(478,655,[(300,294)],8)+S(188,658,[(321,306)],9)),
  ('lieu','Son métier',"chartier domestique de la paroisse du Mont Saint Remy de Neuilly","Il conduit les charrettes d’un maître.",S(190,560,[(335,321)],9)),
  ('epoux','La mariée',"Marie Jeanne Viet, fille de deffunt George Viet, vivant laboureur à Sommelan, et de Marie Jeanne Lebrun, […] agée de vingt deux ans environ, servante","Elle a en fait vingt ans : son baptême est d’août 1720.",S(560,658,[(320,317)],9)+S(190,658,[(349,332)],9)+S(190,500,[(365,353)],9)),
  ('temoin','Les signatures',"Louis Lebrun, Nicolas Viet, Gilles Viet, François Herbelin, le maître d’école et le curé","",[[335,402,455,400,14],[455,398,658,402,13],[198,424,292,421,10],[330,430,560,422,13],[190,450,650,452,13]])],
 apports=[['Lu',"La date, les mariés, leurs quatre parents et leurs métiers."],['À savoir',"Marie Geneviève, leur première fille, naît trois mois plus tard."]])

A('bapteme-pierre-girault-chezy-en-orxois-1735-01-30',"Le baptême de Pierre Girault",
 "Pierre naît et reçoit le baptême à Chézy-en-Orxois le 30 janvier 1735. Son acte est le dernier de la page de droite.",[680,595,1195,745],
 [('date','La date',"L’an mil sept cent trente cinq, le trente jour de janvier, est né et le même jour a été bâtizé","",S(690,1168,[(612,612)],12)+S(688,925,[(632,632)],11)),
  ('epoux','L’enfant',"Pierre","",S(695,790,[(649,649)],11)),
  ('parent','Ses parents',"fils de Pierre Giraux et d’Antoinette Dufrene, ses père et mère, mariés ensemble","Ils sont mariés depuis neuf mois.",S(798,1145,[(651,651)],11)+S(686,1065,[(674,674)],11)),
  ('temoin','Le parrain et la marraine',"le parrein Pierre Brulez, qui a signé, la marreine Madeleine Dufrene, qui a déclaré ne savoir signer","",S(1066,1172,[(673,673)],11)+S(688,1135,[(693,693)],11)+S(688,1170,[(714,713)],11)),
  ('temoin','Les signatures',"Pierre Brulez et le vicaire Lemaire","",[[692,732,862,734,13],[890,732,1052,730,15]])],
 apports=[['Lu',"La date, l’enfant, ses parents, le parrain et la marraine."],['À savoir',"C’est la date que Pierre donne à son mariage, vingt-six ans plus tard."]])

A('mariage-pierre-girault-x-antoinette-dufresne-chezy-en-orxois-1734-05-04',"Le mariage de Pierre Girault et Antoinette Dufresne",
 "Pierre, veuf, se remarie à Chézy-en-Orxois le 4 mai 1734. L’acte est en bas de la page de gauche.",[165,410,705,752],
 [('date','La date',"L’an mil sept cent trente quatre, le quatrième jour de may","",S(172,650,[(428,427)],12)+S(178,218,[(450,450)],11)),
  ('epoux','Le marié',"Pierre Giraux, veuf de feüe Françoise Thomas, d’une part","L’acte ne dit ni son âge ni ses parents.",S(178,668,[(540,540)],13)),
  ('epoux','La mariée',"Antoinette Dufrene, fille de Jean Dufrene et de deffunte Antoinette Lourdelet, tous deux de cette parroisse","",S(188,690,[(568,568)],13)+S(168,660,[(597,595)],13)+S(185,325,[(620,619)],11)),
  ('temoin','Les signatures',"Jean Dufresne, Pierre Dufresne, Lourdelet […]","Le père signe. Les mariés déclarent ne pas savoir écrire.",[[400,684,545,685,13],[200,715,418,710,14],[425,714,560,708,15]])],
 apports=[['Lu',"La date, les mariés, la première femme de Pierre et les parents d’Antoinette."]])

A('bapteme-marie-jeanne-viet-sommelans-1720-08-27',"Le baptême de Marie Jeanne Viet",
 "Marie Jeanne reçoit le baptême à Sommelans le 27 août 1720. Son acte est le dernier de la page de droite.",[665,655,1180,725],
 [('date','La date',"Le vingt septième aoust mil sept cent vingt","",S(676,920,[(667,670)],9)),
  ('epoux','L’enfant',"Marie Jeanne","",S(945,1045,[(672,673)],9)),
  ('parent','Ses parents',"fille de George Viet et de Marie Jeanne Lebrun, ses père et mère","",S(1047,1152,[(673,675)],9)+S(678,880,[(683,689)],9)),
  ('temoin','Le parrain et la marraine',"le parrain Antoine Le Febvre, la marraine Marie Bourgeois, qui ont déclaré ne sçavoir écrire","La lecture des deux noms n’est pas certaine.",S(880,1152,[(689,697)],9)+S(678,930,[(704,706)],9))],
 apports=[['Lu',"La date, l’enfant et ses deux parents."]])

A('mariage-alexis-lhermitte-x-marie-jeanne-lebrun-neuilly-saint-front-1760-04-15',"Le mariage d’Alexis Lhermitte et Marie Jeanne Lebrun",
 "Alexis, de Sommelans, épouse Marie Jeanne à Neuilly-Saint-Front le 15 avril 1760. L’acte porte le numéro 44. Il finit en haut de la page de droite, avec les signatures.",[140,90,1275,735],
 [('date','La date',"L’an mil sept cens soixante, le quinze avril","",S(172,545,[(298,293)],12)),
  ('epoux','Le marié',"Alexis Lhermite, fils mineur de deffunt Alexis Lhermite et de Marguerite Frais, ses père et mère, de la paroisse de Sommelan","« Mineur » veut dire moins de vingt-cinq ans. La lecture de « Frais » n’est pas certaine.",S(412,688,[(360,355)],12)+S(186,678,[(398,385)],12)+S(186,392,[(429,421)],12)),
  ('epoux','La mariée',"Marie Jeanne Lebrun, fille majeure de deffunt Jean Lebrun et de Marguerite Guyot, de cette paroisse","",S(515,684,[(418,414)],12)+S(186,684,[(458,443)],12)+S(190,318,[(486,481)],12)),
  ('temoin','Les témoins',"Nicolas Viet, beau père de l’époux, Jean Demoncy, marchand, son parrain, Michel […], frère de l’épouse","La mère d’Alexis s’est donc remariée avec Nicolas Viet.",S(372,674,[(688,677)],12)+S(198,675,[(721,706)],13)),
  ('temoin','Les signatures des mariés',"Alexis Lhermitte, Marie Jeanne Lebrun","Ils savent tous les deux écrire leur nom.",[[893,214,1052,207,14],[1073,231,1258,228,13]]),
  ('temoin','Le beau-père',"Nicolas Viet","",[[1058,208,1188,203,13]])],
 apports=[['Lu',"La date, les mariés, leurs quatre parents et le remariage de la mère d’Alexis."],['Lecture probable',"Le nom de famille de Marguerite, et celui de Michel."]])

A('mariage-pierre-chenu-x-marie-louise-despres-grand-rozoy-1741-01-24',"Le mariage de Pierre Chenu et Marie Louise Després",
 "Un maréchal-ferrant de Villeneuve-sur-Fère épouse la fille d’un laboureur de Cordoux, à Grand-Rozoy, le 24 janvier 1741. L’acte remplit la page de gauche.",[320,115,735,655],
 [('date','La date',"L’an mil sept cent quarante et un, le vingt quatre janvier","",S(332,725,[(138,137)],12)+S(334,605,[(156,153)],12)),
  ('epoux','Le marié',"Pierre Michel Chenu, garçon majeur","« Majeur » veut dire vingt-cinq ans ou plus.",S(638,725,[(178,173)],11)+S(328,650,[(213,194)],12)),
  ('parent','Ses parents',"fils de deffunt Pierre Chenu et de Marie Thérèse Bou[…], ses père et mère, de la paroisse de Vilneuve sur Fère","Le nom de la mère disparaît dans la reliure.",S(652,725,[(194,190)],11)+S(332,725,[(233,205)],12)+S(333,722,[(250,218)],12)+S(338,630,[(270,245)],12)),
  ('epoux','La mariée',"Marie Louise Després","",S(662,725,[(242,236)],11)+S(334,495,[(291,272)],12)),
  ('parent','Ses parents',"fille de Jean Després, laboureur, et de Marie Bouton, ses père et mère, de cette paroisse","",S(497,722,[(271,250)],12)+S(334,712,[(314,272)],12)+S(338,722,[(336,285)],12)),
  ('temoin','Les signatures',"Jean Després, Pierre Chenu […]","Le beau-père et le marié signent tous les deux.",[[338,614,442,608,14],[468,637,592,632,15]])],
 apports=[['Lu',"La date, les mariés, le père du marié et les deux parents de la mariée."],['Mal lisible',"Le nom de famille de la mère de Pierre."],['À savoir',"Cordoux est un hameau de Grand-Rozoy."]])

A('bapteme-marie-louise-despres-grand-rozoy-1717-09-29',"Le baptême de Marie Louise Després",
 "Marie Louise naît et reçoit le baptême à Grand-Rozoy le 29 septembre 1717. Son acte est au milieu de la page de droite.",[695,195,1125,425],
 [('date','La date',"L’an mil sept cens dix sept, le vingt neuf septembre","",S(712,1118,[(237,207)],12)+S(718,835,[(259,250)],12)),
  ('parent','Ses parents',"la fille de Jean Desprez, laboureur, demeurant à Cordoü, et de Marie Bouton, sa femme","",S(716,1112,[(298,265)],12)+S(718,1108,[(320,285)],12)+S(718,772,[(338,334)],11)),
  ('epoux','L’enfant',"on luy a imposé le nom de Marie Louise","",S(780,1108,[(333,304)],12)+S(718,832,[(359,350)],12)),
  ('temoin','Le parrain et la marraine',"le parrein Antoine Després, la marreine Marguerite Cu[…], lesquels ont déclaré tous deux ne sçavoir signé","La fin du nom de la marraine se lit mal.",S(838,1118,[(348,318)],12)+S(718,1090,[(382,342)],13))],
 apports=[['Lu',"La date, l’enfant, ses parents et le parrain."],['À savoir',"Marie Louise a vingt-trois ans quand elle épouse Pierre Chenu, en janvier 1741."]])

A('bapteme-jean-pierre-chenu-villeneuve-sur-fere-1744-03-10',"Le baptême de Jean Pierre Chenu",
 "Jean Pierre, fils du maréchal-ferrant de Villeneuve-sur-Fère, reçoit le baptême le 10 mars 1744. Son grand-père est son parrain. L’acte est en bas de la page de gauche.",[230,660,655,840],
 [('date','La date',"Le dixiesme jour du mois de mars présente année 1744","",S(252,628,[(692,668)],12)+S(254,295,[(716,714)],11)),
  ('epoux','L’enfant',"Jean Pierre","",S(510,622,[(699,689)],12)),
  ('parent','Ses parents',"fils de Pierre Chenu, mareschal, et de Marie Louise Després, son espouse","",S(256,625,[(738,709)],12)+S(258,498,[(758,742)],12)),
  ('parent','Le parrain, son grand-père',"le parain Jean Després, laboureur à Cordoü, paroisse du Grand Rozoy","",S(502,632,[(742,733)],12)+S(262,632,[(778,750)],12)+S(266,328,[(803,798)],11)),
  ('temoin','La marraine',"Marie Catherine Chenu","Une parente du père, sans doute sa sœur.",S(440,632,[(789,773)],12)),
  ('temoin','Les signatures',"Jean Després et Marie Catherine Chenu","",[[284,829,398,822,11],[398,812,592,795,14],[430,830,542,824,12]])],
 apports=[['Lu',"La date, l’enfant, ses parents, le parrain et la marraine."],['À savoir',"Cet acte relie les deux villages : le père de Marie Louise est bien le laboureur de Cordoux."]])

A('bapteme-jean-francois-chenu-villeneuve-sur-fere-1747-01-17',"Le baptême de Jean François Chenu",
 "Jean François, frère de Jean Pierre, reçoit le baptême à Villeneuve-sur-Fère le 17 janvier 1747. L’acte est serré sous le titre du registre, en bas de la page de droite.",[700,640,1230,815],
 [('date','La date',"Le dix sept du mois de janvier 1747","",S(755,1038,[(677,660)],11)),
  ('epoux','L’enfant',"Jean François","",S(838,950,[(692,685)],11)),
  ('parent','Ses parents',"fils de Pierre Chenu, mareschal, et de Marie Louise Després, son espouse","",S(952,1205,[(686,671)],11)+S(758,1080,[(717,699)],11)),
  ('temoin','Le parrain et la marraine',"François Donjon, mareschal à Coincy ; la marainne, épouse dudit Donjon","Le parrain a le même métier que le père, dans un bourg voisin.",S(765,1195,[(733,710)],11)+S(763,1215,[(757,728)],11)),
  ('temoin','Les signatures',"Marie Madeleine […], Donjon et le curé","",[[843,774,1102,760,15],[1122,753,1222,743,13]])],
 apports=[['Lu',"La date, l’enfant, ses parents et le parrain."]])

A('bapteme-jeanne-chenu-villeneuve-sur-fere-1748-11-24',"Le baptême de Jeanne Chenu",
 "Jeanne, fille du maréchal-ferrant de Villeneuve-sur-Fère, naît le 23 novembre 1748 et reçoit le baptême le lendemain. C’est probablement Marie Jeanne Chenu, la femme de Jean Louis Gadiot.",[755,395,1215,625],
 [('date','La date',"Le vingt quatre du mois de novembre présente année 1748, a esté baptisée, née la veille","",S(775,1198,[(416,405)],12)+S(772,1185,[(439,427)],12)),
  ('epoux','L’enfant',"Jeanne","",S(775,848,[(466,463)],12)),
  ('parent','Ses parents',"fille de Pierre Chenu, mareschal, et de Marie Louise Després, son espouse","",S(855,1190,[(463,451)],12)+S(778,1185,[(492,477)],12)),
  ('temoin','Le parrain et la marraine',"Jean […] Dubourg, laboureur de cette paroisse ; Jeanne Vaudron, fermière de Combernon","Combernon est une ferme près de Villeneuve-sur-Fère.",S(775,1180,[(516,504)],12)+S(772,1165,[(542,530)],12)+S(772,1195,[(568,552)],12)),
  ('temoin','Les signatures',"Dubourg et Jeanne Vaudron","",[[785,602,918,595,16],[933,594,1155,590,16]])],
 apports=[['Lu',"La date, l’enfant, ses parents, le parrain et la marraine."],['Pas certain',"L’acte dit « Jeanne », pas « Marie Jeanne ». Aucune autre fille du couple ne porte ce prénom dans le registre de 1743 à 1749. L’âge donné à son décès, 39 ans en 1786, est proche du sien."]])

A('naissance-jean-marie-auguste-dugue-neuilly-saint-front-1805-03-28',"La naissance de Jean Marie Auguste Dugué",
 "Jean Marie Auguste, frère aîné de Félicité Dugué, naît à Remonvoisin le 7 germinal an XIII, c’est-à-dire le 28 mars 1805. Son acte, le numéro 76, est au milieu de la page de droite.",[725,245,1270,665],
 [('date','La date',"L’an treize, le sept germinal, à trois heures après midi","",S(868,1232,[(262,262)],11)+S(828,860,[(290,290)],10)),
  ('parent','Le père',"Louis Sébastien Dugué, manouvrier à Remonvoisin, commune de Neuilly","Remonvoisin est un hameau de Neuilly-Saint-Front.",S(898,1232,[(338,337)],11)+S(815,945,[(362,362)],11)),
  ('epoux','L’enfant',"né le sept germinal an treize, à quatre heures du matin […] Jean Marie Auguste","",S(875,1245,[(386,384)],11)+S(1160,1255,[(432,432)],11)+S(818,950,[(464,462)],11)),
  ('parent','La mère',"Marie Madeleine Dollet, sa femme","",S(1005,1258,[(407,406)],11)),
  ('temoin','La signature du père',"Louis Sébastien Dugué","Le père sait écrire.",[[982,588,1192,583,14]])],
 apports=[['Lu',"La date, l’enfant et ses deux parents."],['À savoir',"Ses parents sont déjà mariés en mars 1805. Leur mariage n’est ni à Neuilly, ni à Latilly."]])
