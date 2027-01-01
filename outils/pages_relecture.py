"""Papiers annotés lors de la relecture du 01/01/2027. Coordonnées lues sur l'image réduite à 1400 px au plus ; k les ramène à l'image."""
from PIL import Image
from pages import page,SI

def A(fe,titre,resume,cadre,passages,apports=None,mots=None,aide='',n=1,lieu=''):
    """passages = (rôle, titre court, texte lu, note, [zones x0,y0,x1,y1])."""
    f=SI+f'{fe}-{n}.jpg';w,h=Image.open(f).size;k=max(w/1400,h/1400)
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
