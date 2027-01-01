"""Actes Lepreux lus le 30/12 : de Pierre François (1792, 1836) à Faron (1625). Coordonnées lues sur un agrandissement."""
from pages import page,b,SI

def K(s,x0=0,y0=0,h=12):
    """ligne lue sur l'agrandissement (échelle s, coin x0,y0) -> ligne de l'image."""
    return lambda a,c,d,e,hh=h:b(int(x0+a/s),int(y0+c/s),int(x0+d/s),int(y0+e/s),hh)
def P(id,feuille,titre,cadre,resume,passages,lignes,**kw):
    page(id,feuille,SI+feuille+'-1.jpg',titre,cadre,resume,passages,lignes,**kw)

G='Germigny-sous-Coulombs (Seine-et-Marne)'

z=K(1.1719,h=13)
P('lepreux-mariage-1792','lepreux-mariage-1792-arcy',"Arcy, 1792 : le maillon qui manquait",[0,0,1280,949],
 "Le 7 août 1792, à Arcy-Sainte-Restitue, dans l’Aisne, un garçon meunier de Germigny épouse une jeune fille du village. L’acte nomme ses parents, Nicolas Lepreux et Marie Anne Moussard : c’est lui qui relie les Lepreux du XIXe siècle à ceux d’avant la Révolution.",
 [('date','lieu','La date',"L’an mil sept cent quatre vingt douze le sept Aoust","",[z(225,130,1130,122)]),
  ('francois','epoux','Le marié',"Francois Lepreux, Garçon Meunier","Plus tard appelé Pierre François. Au mariage de son fils, en 1819, il est garde-moulin.",[z(195,162,1160,155)]),
  ('parents','parent','Ses parents',"fils majeur de Nicolas Lepreux et de Marie Anne Moussart","Il est donc le François Pierre baptisé à Germigny le 16 juin 1763.",[z(195,192,1155,185),z(195,218,1200,215)]),
  ('epouse','epoux','La mariée',"Marie genevieve Guidé, fille mineure","Elle a 22 ans : avant septembre 1792, on reste mineur jusqu’à 25 ans. On écrit ensuite son nom « Guidet ».",[z(195,248,1140,248)]),
  ('beaux','parent','Les parents de la mariée',"de Nicolas Guidé, et de Marie Margueritte Droux","Une génération de plus dans la famille.",[z(195,283,1240,285)]),
  ('mere','parent','La mère absente',"le consentement par ecrit de la mere du susdit epoux laquelle n’a pu assister","Marie Anne Moussard vit encore, mais ne peut pas venir de Germigny : elle donne son accord par écrit.",[z(225,720,1280,738),z(225,752,345,752)]),
  ('frere','temoin','Un témoin',"Guidet frere de l’epouse","Le frère de la mariée signe.",[z(610,772,1050,772,18)])],
 ["{date|L’an mil sept cent quatre vingt douze le sept août}, après la publication d’un ban du futur mariage entre {francois|François Lepreux, garçon meunier}, {parents|fils majeur de Nicolas Lepreux et de Marie Anne Moussart, ses père et mère, de la paroisse de Germigny-sous-Coulombs}, d’une part,",
  "et entre {epouse|Marie Geneviève Guidé, fille mineure} {beaux|de Nicolas Guidé et de Marie Marguerite Droux}, de celle-ci, d’autre part […] vu la dispense de la publication des deux autres bans […]",
  "[…] {mere|et vu le consentement par écrit de la mère du susdit époux, laquelle n’a pu assister à la cérémonie du mariage}. {frere|Guidet, frère de l’épouse}."],
 lieu='Arcy-Sainte-Restitue (Aisne)',date='1792',mots=[['Ban',"L’annonce du mariage à la messe."],['Majeur',"En âge de se marier sans l’accord de ses parents : 25 ans pour les filles avant septembre 1792."]],
 apports=[['Prouvé',"Pierre François est le fils de Nicolas Lepreux et de Marie Anne Moussard."],['Nouveau',"Les parents de Geneviève Guidet."]])

z=K(1.6667,h=11)
P('lepreux-deces-1836','lepreux-deces-1836-brumetz',"Brumetz, 1836 : la mort de Pierre François",[0,0,900,932],
 "Le 22 août 1836, Pierre François meurt chez son patron, à la ferme de la Grange Cauret. Il a 74 ans et il travaille encore. L’acte dit où il est né et de qui.",
 [('date','lieu','La date',"le Vingt deuxieme jour du mois d’Août","",[z(570,235,1495,200),z(590,272,1495,238)]),
  ('decl','temoin','Qui déclare',"Théodore Laurent Hermand […] et Pierre Remy Leclerc","Le premier est son patron, le second son gendre, le mari de Marie Antoinette.",[z(585,545,1495,510),z(590,668,1495,638)]),
  ('defunt','epoux','Le mort',"Pierre Francois Lepreux âgé de soixante quatorze ans","",[z(590,757,1495,722)]),
  ('femme','temoin','Sa seconde femme',"marié à Veronique Borel","Geneviève Guidet est donc morte entre 1825 et 1836.",[z(590,838,1495,805)]),
  ('ne','lieu','Sa naissance',"né à Germigny sous Coulombs","",[z(590,878,1495,845)]),
  ('metier','lieu','Son travail',"domestique à la Grange Cauret","",[z(590,918,1100,900)]),
  ('parents','parent','Ses parents',"fils de feu Nicolas Lepreux et Marie Moussard","La même filiation qu’au mariage de 1792.",[z(590,960,1495,925),z(590,1000,800,995)])],
 ["L’an mil huit cent trente six, {date|le vingt deuxième jour du mois d’août} […] ont comparu {decl|Théodore Laurent Hermand, cultivateur à la Grange Cauret, et Pierre Remy Leclerc, manouvrier à Torcy},",
  "lesquels nous ont déclaré que {defunt|Pierre François Lepreux, âgé de soixante quatorze ans}, domicilié à la Liguetrie, commune de Chézy-en-Orxois, {femme|marié à Véronique Borel}, âgée de cinquante sept ans, {ne|né à Germigny-sous-Coulombs}, {metier|domestique à la Grange Cauret}, {parents|fils de feu Nicolas Lepreux et de Marie Moussard}, est décédé en la demeure du sieur Hermand."],
 lieu='Brumetz (Aisne)',date='1836',mots=[['Gendre',"Le mari de sa fille."],['Manouvrier',"Ouvrier payé à la journée."]],
 apports=[['Prouvé',"La date et le lieu de sa mort, et sa filiation."],['Nouveau',"Son second mariage avec Véronique Borel."]])

z=K(1.1719,h=10)
P('lepreux-mariage-1704','lepreux-mariage-1704-germigny',"Germigny, 1704 : Antoine et Marguerite",[0,0,1280,849],
 "Le 29 octobre 1704, Antoine Le Preux, 35 ans, épouse Marguerite des Aulnois, 18 ans. L’acte commence en bas de la page de gauche et finit en haut de celle de droite, où le feu a abîmé le registre.",
 [('date','lieu','La date',"Le Mercredy vingt neufiesme D’Octobre 1704","",[b(205,666,655,662,9)]),
  ('antoine','epoux','Le marié',"Antoine le Preux agé de 35 ans ou environ","",[b(560,718,680,716,9),b(205,739,470,734,9)]),
  ('parents','parent','Ses parents',"fils de feu Faron le Preux et de deffuncte Anne Mouson","Ses deux parents sont morts avant le mariage.",[b(470,734,682,731,9),b(205,756,480,750,9)]),
  ('marg','epoux','La mariée',"et Marguerite des Aulnois agee de 18 ans","",[b(480,750,682,747,9),b(205,774,420,769,9)]),
  ('beaux','parent','Ses parents à elle',"fille de Louis des Aulnois mareschal et de Marguerite Lourdelet","Le père est maréchal : il ferre les chevaux.",[b(420,769,680,765,9),b(205,790,500,785,9)]),
  ('freres','temoin','La famille',"[Jacq]ues et Jean les Preux freres de l’epoux","",[b(751,143,1170,141,10)]),
  ('signe','temoin','Qui signe',"Anthoinne Le preux","Antoine signe de sa main. Sa femme et sa belle-mère ne savent pas.",[b(1000,212,1162,208,11)])],
 ["{date|Le mercredi vingt neuvième d’octobre 1704}, après les fiançailles et la publication des bans […] ont été mariés {antoine|Antoine Le Preux, âgé de 35 ans ou environ}, {parents|fils de feu Faron Le Preux et de défunte Anne Mouson}, {marg|et Marguerite des Aulnois, âgée de 18 ans}, {beaux|fille de Louis des Aulnois, maréchal, et de Marguerite Lourdelet} […]",
  "[…] père et mère de l’épouse, {freres|Jacques et Jean Les Preux, frères de l’époux} […] témoins {signe|qui ont avec nous et les contractants signé, excepté ladite des Aulnois et Lourdelet sa mère. Anthoinne Le Preux}."],
 lieu=G,date='1704',mots=[['Maréchal',"Le maréchal-ferrant."],['Défunte',"Morte."]],
 apports=[['Lu',"Les quatre parents."],['Nouveau',"Une génération de plus des deux côtés."]])

z=K(1.1719,h=10)
P('lepreux-bapteme-1669','lepreux-bapteme-1669-germigny',"Germigny, 1669 : le baptême d’Antoine",[0,0,1280,918],
 "Le dimanche 13 octobre 1669, on baptise à Germigny un garçon né le 10. C’est Antoine. L’acte est sur la page de droite, au milieu.",
 [('date','lieu','La date',"Le dimanche treiziesme d’Octobre 1669","",[z(915,265,1400,258)]),
  ('enfant','epoux','L’enfant',"nay le 10 Anthoine","",[z(920,290,1420,285)]),
  ('parents','parent','Les parents',"fils legitime de Faron le Preux, et d’Anne Mouson","",[z(920,315,1420,310)]),
  ('parrains','temoin','Parrain et marraine',"Pierre Collet et Catherine le Tendre","Ils ne savent pas signer.",[z(920,342,1400,338),z(920,368,1420,362)])],
 ["{date|Le dimanche treizième d’octobre 1669} est baptisé et {enfant|né le 10, Antoine}, {parents|fils légitime de Faron Le Preux et d’Anne Mouson}. {parrains|Son parrain Pierre Collet, et Catherine Le Tendre la marraine}, lesquels ont déclaré ne savoir signer. Lamy."],
 lieu=G,date='1669',apports=[['Lu',"La date et les parents."],['Recoupé',"Il a 35 ans à son mariage de 1704."]])

z=K(2.419,640,100,h=9)
P('lepreux-bapteme-1625','lepreux-bapteme-1625-germigny',"Germigny, 1625 : le baptême de Faron",[640,30,1260,500],
 "Le 21 mars 1625, sous Louis XIII, on baptise Faron, fils d’Antoine Le Preux et de Jeanne du Vaucher. Saint Faron est un évêque de Meaux, et le prénom est courant dans la région.",
 [('date','lieu','La date',"Le vingt uniesme jour du mois de mars mil six cens vingt cinq","",[z(400,135,1450,128),z(400,175,650,172)]),
  ('enfant','epoux','L’enfant',"a esté baptizé Faron","",[z(650,172,1000,170)]),
  ('parents','parent','Les parents',"fils de Anthoine le preux et de Jeanne du Vaucher","Ce sont les plus anciens ancêtres Lepreux lus dans un acte.",[z(1000,170,1470,165),z(440,218,1150,210)]),
  ('parrains','temoin','Parrain et marraine',"Faron Dumont et Anthoinette le preux","La marraine porte le nom de la famille.",[z(440,262,1470,245)])],
 ["{date|Le vingt et unième jour du mois de mars mil six cent vingt cinq} {enfant|a été baptisé Faron}, {parents|fils d’Antoine Le Preux et de Jeanne du Vaucher} ses père et mère. {parrains|Son parrain Faron Dumont, et Antoinette Le Preux sa marraine}."],
 lieu=G,date='1625',apports=[['Lu',"La date et les parents."],['Lecture incertaine',"Le nom du Vaucher."]])

z=K(1.1719,h=10)
P('lepreux-deces-mouson-1691','lepreux-deces-mouson-1691',"Germigny, 1691 : la mort d’Anne Mouson",[0,0,1280,866],
 "Anne Mouson meurt le 18 janvier 1691, à environ 55 ans. Son mari Faron est vivant : il est à l’enterrement et il signe.",
 [('date','lieu','La date',"Le Jeudy dixhuitiesme jour de Janvier 1691","",[z(875,296,1400,290)]),
  ('anne','epoux','La morte',"Anne Mouson","",[z(1200,342,1400,338)]),
  ('mari','parent','Son mari',"femme de Faron le Preux agee de cinquante cinq ans ou environ","",[z(870,365,1420,360),z(870,388,1000,388)]),
  ('neveu','temoin','La famille',"Nicolas Moisson son nepveu","",[z(870,435,1220,432)]),
  ('signe','temoin','La signature de Faron',"F. Le Preux","La même signature se retrouve en 1695, où un Faron Le Preux est dit oncle et parrain du marié. C’est ce qui permet de rattacher le mari d’Anne au Faron baptisé en 1625.",[z(975,545,1140,545,20)])],
 ["{date|Le jeudi dix huitième jour de janvier 1691} est décédée et fut inhumée au cimetière de céans […] {anne|Anne Mouson}, {mari|femme de Faron Le Preux, âgée de cinquante cinq ans ou environ} […] ledit Le Preux son mari, {neveu|Nicolas Moisson son neveu} et autres de ses parents et amis ont assisté à son convoi.",
  "{signe|F. Le Preux}."],
 lieu=G,date='1691',apports=[['Lu',"La date, l’âge et le mari."],['Très probable',"Que ce Faron soit celui qui est baptisé en 1625."]])

z=K(1.1719,h=9)
P('lepreux-mariage-1695','lepreux-mariage-1695-germigny',"Germigny, 1695 : l’oncle Faron",[0,0,660,560],
 "Ce mariage est celui d’un neveu. Il compte parce qu’un second Faron Le Preux, son oncle, y signe.",
 [('date','lieu','La date',"Le Lundy trente et uniesme et dernier jour de Janvier 1695","",[z(200,45,740,45)]),
  ('neveu','epoux','Le marié',"Faron Le preux fils de feu Vincent Le Preux","Il porte le prénom de son oncle. Vincent est un frère de Faron.",[z(175,114,700,112)]),
  ('oncle','parent','L’oncle',"Faron Le Preux son Oncle et Parrein","",[z(170,230,720,226)]),
  ('signe','temoin','Les deux signatures',"F. Le preux","En haut, le marié. Plus bas, avec un grand paraphe, l’oncle : c’est la même signature qu’à l’enterrement d’Anne Mouson.",[z(310,398,480,398,14),z(380,440,560,440,18)])],
 ["{date|Le lundi trente et unième et dernier jour de janvier 1695} […] ont été mariés {neveu|Faron Le Preux, fils de feu Vincent Le Preux et de Jeanne Vignette}, âgé de vingt sept ans, et Anne Goussart […] en présence de ladite Jeanne Vignette, et de {oncle|Faron Le Preux son oncle et parrain}.",
  "{signe|F. Le Preux}."],
 lieu=G,date='1695',apports=[['Recoupé',"L’oncle signe comme le mari d’Anne Mouson."]])

z=K(3.261,200,230,h=8)
P('lepreux-mariage-1686','lepreux-mariage-1686-vendrest',"Vendrest, 1686 : quatre lignes pour un mariage",[160,230,700,640],
 "En février 1686, à Vendrest, Louis des Aulnois épouse Marguerite Lourdelet. Le curé ne nomme pas leurs parents. Les signatures en disent un peu plus.",
 [('date','lieu','La date',"Le dix neuf feb[vrie]r","Le jour se lit mal.",[z(210,85,620,80)]),
  ('mari','epoux','Le marié',"Louys des Aulnois","",[z(900,135,1400,122)]),
  ('femme','epoux','La mariée',"et Marguerite Lourdelet mes paroissiens","",[z(210,178,1100,165)]),
  ('signe','temoin','Les signatures',"Louis desaulnoi […] Lourdellet […] Claude desaulnoi","Un Julien Lourdelet signe. Marguerite, fille de Pierre Lourdelet et de Chrestienne Capin, baptisée en 1661, avait un frère Julien : c’est peut-être elle.",[z(790,225,1190,232,11),z(200,335,760,340,11),z(840,320,1400,300,11),z(250,440,780,440,11)])],
 ["{date|Le dix neuf février} 1686 ont été mariés avec toutes les saintes cérémonies de l’Église {mari|Louis des Aulnois} {femme|et Marguerite Lourdelet, mes paroissiens}, en présence des témoins soussignés.",
  "{signe|Louis Desaulnois, Lourdelet, Julien Lourdelet, Claude Desaulnois}. Caset, curé."],
 lieu='Vendrest (Seine-et-Marne)',date='1686',apports=[['Lu',"Le mariage et les signatures."],['Probable',"Les parents de Marguerite, d’après un baptême de 1661."]])

z=K(2.344,640,120,h=10)
P('lepreux-deces-1732','lepreux-deces-aulnois-1732',"Germigny, 1732 : la mort de Louis",[640,100,1280,480],
 "Louis Desaunois meurt le 5 janvier 1732, à environ 71 ans : il est donc né vers 1661.",
 [('date','lieu','La date',"L’an mil sept cent trente deux le cinquieme Janvier","",[z(150,285,1300,270)]),
  ('louis','epoux','Le mort',"Louis Desaunois Laboureur age d’environ soixante & onze ans","",[z(400,322,1330,308),z(150,362,420,358)]),
  ('famille','parent','Son fils et son gendre',"Jean Desaunois […] son fils & de Nicolas Poncet […] son gendre","Jean a repris le métier de maréchal.",[z(1100,402,1380,398),z(150,478,1350,470),z(150,515,620,510)])],
 ["{date|L’an mil sept cent trente deux, le cinquième janvier}, est décédé {louis|Louis Desaunois, laboureur, âgé d’environ soixante et onze ans}, après avoir reçu les sacrements, inhumé le même jour en présence de {famille|Jean Desaunois, ci-devant maréchal, son fils, et de Nicolas Poncet, laboureur, son gendre}."],
 lieu=G,date='1732',apports=[['Lu',"La date et l’âge."]])

z=K(2.344,640,480,h=10)
P('lepreux-deces-1742','lepreux-deces-lourdelet-1742',"Germigny, 1742 : la mort de Marguerite",[640,470,1280,790],
 "Dix ans après son mari, Marguerite Lourdelet meurt à environ 83 ans. Ses deux gendres sont là, et Antoine Le Preux signe une dernière fois.",
 [('date','lieu','La date',"le dix neuf may","L’acte est de 1742.",[z(150,200,1300,190)]),
  ('marg','epoux','La morte',"Marguerite Lourdelet agée d’environ quatre vingt trois ans veuve de deffunt Louis Desaunois","",[z(700,320,1400,305),z(150,358,1350,345),z(150,437,400,434)]),
  ('antoine','parent','Ses gendres',"d’Antoine Lepreux & Nicolas Poncet tous deux gendres","Antoine a 72 ans.",[z(1000,432,1400,425),z(150,510,1350,498)]),
  ('signe','temoin','Les signatures',"Antoine Le preux","La dernière trace écrite d’Antoine vivant.",[z(700,600,1100,590,14)])],
 ["L’an mil sept cent quarante deux, {date|le dix neuf mai}, est décédée et a été inhumée le lendemain {marg|Marguerite Lourdelet, âgée d’environ quatre vingt trois ans, veuve de défunt Louis Desaunois, maréchal}, en présence de Jean Desaunois son fils, {antoine|d’Antoine Le Preux et Nicolas Poncet, tous deux gendres de la défunte}.",
  "{signe|Antoine Le Preux}."],
 lieu=G,date='1742',apports=[['Lu',"La date, l’âge et les gendres."]])

# Actes lus le 31/12 : Guidet, Moussard, Fallet et Lhermitte. Coordonnées de l'image.
P('guidet-mariage-1767','guidet-mariage-1767-arcy',"Arcy, 1767 : les parents de Geneviève",[1000,320,1799,1190],
 "Le 2 juin 1767, à Arcy-Sainte-Restitue, Nicolas Guidet épouse Marie Marguerite Droux. Ce sont les parents de Marie Geneviève, la femme de Pierre François Lepreux. L’acte nomme leurs quatre parents.",
 [('date','lieu','La date',"L’an mil sept cent soixante sept le deux juin","",[b(1043,372,1764,345,28)]),
  ('nicolas','epoux','Le marié',"Nicolas Guidet agé de vingt huit ans","",[b(1046,438,1770,408,28)]),
  ('parents','parent','Ses parents',"de deffunt Vincent Guidet, et de Marie Anne Vaudron","Son père est mort, sa mère est présente.",[b(1045,470,1770,438,28)]),
  ('paroisse','lieu','Deux paroisses',"de droit de la paroisse de Courmont, et de fait de celle de Bruyères","Il est paroissien de Courmont, mais il habite Bruyères.",[b(1045,505,1770,478,28),b(1045,545,1300,536,28)]),
  ('marg','epoux','La mariée',"Marguerite Drou agée de vingt six ans","",[b(1300,536,1770,510,28)]),
  ('beaux','parent','Ses parents à elle',"de deffunt Pierre Drou et de Marie Deshuriaux","Elle aussi a perdu son père.",[b(1045,590,1770,552,28)]),
  ('freres','temoin','Les frères',"Vincent Guidet […] son frère, et de la mère de l’Epouse, de Nicolas Droux son frère","Un frère de chaque côté signe le registre.",[b(1045,1078,1770,1035,28),b(1050,1110,1770,1075,28)])],
 ["{date|L’an mil sept cent soixante sept, le deux juin}, après les fiançailles […] et la publication des trois bans du futur mariage entre {nicolas|Nicolas Guidet âgé de vingt huit ans}, fils majeur {parents|de défunt Vincent Guidet et de Marie Anne Vaudron}, {paroisse|de droit de la paroisse de Courmont et de fait de celle de Bruyères}, d’une part,",
  "et {marg|Marguerite Drou âgée de vingt six ans}, fille majeure {beaux|de défunt Pierre Drou et de Marie Deshuriaux}, de cette paroisse, d’autre part […]",
  "[…] en présence de la mère de l’époux, {freres|Vincent Guidet, manouvrier, son frère, et de la mère de l’épouse, de Nicolas Droux, son frère} […]"],
 lieu='Arcy-Sainte-Restitue (Aisne)',date='1767',mots=[['Ban',"L’annonce du mariage à la messe."],['De droit, de fait',"La paroisse dont on dépend, et celle où l’on habite vraiment."]],
 apports=[['Prouvé',"Marie Geneviève est la petite-fille de Vincent Guidet et de Pierre Droux."],['Nouveau',"Une génération de plus : Vincent Guidet, Marie Anne Vaudron, Pierre Droux et Marie Deshuriaux."]])

P('moussard-bapteme-1733','moussard-bapteme-1733-saint-gengoulph',"Saint-Gengoulph, 1733 : la naissance de Marie Anne",[300,100,1280,440],
 "Marie Anne Moussard, la femme de Nicolas Lepreux, naît le 17 février 1733 à Saint-Gengoulph, dans l’Aisne. Son baptême, le lendemain, nomme son père, ses deux grands-parents présents et leur village.",
 [('date','lieu','La date',"le dix huitieme de Feuvrier j’ay baptisé","",[b(332,158,1254,171,26)]),
  ('pere','parent','Le père',"Joseph Moussart garde de la terre et seigneurie de St Gengoulph","Il surveille les bois et les champs du seigneur.",[b(332,185,1254,205,26)]),
  ('nee','lieu','Née la veille',"née le jour précédent","Elle est donc née le 17 février 1733.",[b(332,215,1254,240,26)]),
  ('parrain','temoin','Le parrain',"son parrain a été Jean Moussart grand père paternel","On connaît ainsi le père de Joseph.",[b(332,248,1254,276,26)]),
  ('marraine','temoin','La marraine',"Magdelaine le Conte femme de Louis Poncet grand mère maternel","La mère de sa mère.",[b(332,283,1254,308,26),b(332,320,460,322,26)]),
  ('germigny','lieu','Germigny',"de la paroisse de Germigny sous Coulombs","La grand-mère vient du village des Lepreux.",[b(332,352,1254,378,26)])],
 ["L’an mil sept cent trente trois {date|le dix huitième de février j’ay baptisé} la fille de {pere|Joseph Moussart, garde de la terre et seigneurie de Saint-Gengoulph}, et d’Anne Poncet, ses père et mère […] {nee|née le jour précédent}, à laquelle on a imposé le nom de Marie Anne.",
  "{parrain|Son parrain a été Jean Moussart, grand-père paternel} de l’enfant, la marraine {marraine|Magdelaine Le Conte, femme de Louis Poncet, grand-mère maternelle} de l’enfant, {germigny|de la paroisse de Germigny-sous-Coulombs}, qui ont déclaré ne savoir signer."],
 lieu='Saint-Gengoulph (Aisne)',date='1733',mots=[['Seigneurie',"Les terres et les droits d’un seigneur."],['Imposé',"Donné."]],
 aide="Sur l’acte, le prénom de la mère se lit mal (on croit lire « Étiennette ») ; le mariage de 1750 la nomme Anne.",
 apports=[['Prouvé',"Marie Anne est née le 17 février 1733 à Saint-Gengoulph."],['Nouveau',"Ses grands-parents Jean Moussart, Louis Poncet et Magdelaine Le Conte."]])

P('fallet-mariage-1769','fallet-mariage-1769-dhuisy',"Dhuisy, 1769 : Claude et Marie Madeleine",[640,20,1270,450],
 "À la fin de janvier 1769, à Dhuisy, deux jeunes gens encore mineurs se marient : Claude Fallet et Marie Madeleine Lallement. L’acte nomme leurs parents et plusieurs oncles.",
 [('epoux','epoux','Le marié',"Claude Fallet fils mineur de Claude Fallet","",[b(749,53,1216,48,18),b(749,76,1230,73,18)]),
  ('mere','parent','Sa mère',"Madeleine Maillard","",[b(1100,74,1232,73,18),b(749,95,830,94,18)]),
  ('marg','epoux','La mariée',"Marie Madeleine Lallement fille mineure","",[b(900,93,1232,91,18)]),
  ('beaux','parent','Ses parents à elle',"de François Lallement […] et de Marie Madeleine Girault","",[b(749,115,1235,113,18),b(749,138,860,137,18)]),
  ('oncles1','temoin','Du côté du marié',"de claude Fallet son pere, de pierre Legouge Oncle […] de jean sebastien Fallet son oncle","",[b(745,305,1240,316,18),b(750,325,1240,333,18)]),
  ('oncles2','temoin','Du côté de la mariée',"de françois Lallement son pere, de Medard, et pierre Lallement ses oncles","",[b(750,348,1240,357,18),b(750,367,1100,372,18)])],
 ["[…] la publication de bans du futur mariage entre {epoux|Claude Fallet, fils mineur de Claude Fallet}, manouvrier en cette paroisse, et de {mere|Madeleine Maillard}, d’une part, et {marg|Marie Madeleine Lallement, fille mineure} {beaux|de François Lallement, aussi manouvrier en cette paroisse, et de Marie Madeleine Girault} […]",
  "[…] en présence, du côté de l’époux, {oncles1|de Claude Fallet son père, de Pierre Legouge, oncle à cause de Marie Fallet, de Jean Sébastien Fallet son oncle}, et du côté de l’épouse {oncles2|de François Lallement son père, de Médard et Pierre Lallement ses oncles, de Nicolas Noël son cousin} […]"],
 lieu='Dhuisy (Seine-et-Marne)',date='1769',mots=[['Manouvrier',"Ouvrier payé à la journée."],['Mineur',"Pas encore en âge de se marier sans l’accord des parents."]],
 apports=[['Nouveau',"Les parents de Claude Fallet et de Marie Madeleine Lallement, et leurs oncles."]])

P('fallet-mariage-1792','fallet-mariage-1792-dhuisy',"Dhuisy, 1792 : un mariage sous la République",[640,295,1280,800],
 "Le 17 décembre 1792, à Dhuisy, Claude Fallet épouse Marie Madeleine Bazile Lecomte. La République a trois mois : le mariage n’est plus célébré par le curé, mais à la maison commune.",
 [('date','lieu','La date',"lundy dix sept Decembre l’an premier de la Republique","",[b(760,332,1190,305,22),b(730,348,1225,325,22)]),
  ('claude','epoux','Le marié',"Claude Fallet fils majeur agé de Vingt un an","",[b(725,418,1235,392,22),b(722,440,1000,426,22)]),
  ('parents','parent','Ses parents',"de deffunt claude Fallet […] et de marie Madeleine Lallement","Son père est mort.",[b(1000,426,1235,413,22),b(722,462,1235,437,22)]),
  ('marg','epoux','La mariée',"marie Madeleine Basile le Comte fille mineure agée de Vingt ans","",[b(860,477,1245,464,22),b(722,504,900,498,22)]),
  ('beaux','parent','Ses parents à elle',"de Pierre le Comte […] et de deffunte marie Jeanne Géraut","Sa mère est morte.",[b(900,498,1235,485,22),b(722,528,1235,510,22)]),
  ('famille','temoin','La famille',"Madeleine Lallement sa mere, autorisée de Nicolas Gallot son mari, de François Lallement ayeul de l’Epoux","La mère du marié s’est remariée. Son grand-père est là.",[b(720,737,1250,722,22),b(720,752,1250,738,22),b(720,767,1240,752,22)])],
 ["L’an mil sept cent quatre vingt douze, aujourd’hui {date|lundi dix sept décembre, l’an premier de la République} […] entre {claude|Claude Fallet, fils majeur âgé de vingt un ans}, {parents|de défunt Claude Fallet, manouvrier en ce lieu, et de Marie Madeleine Lallement}, d’une part,",
  "et {marg|Marie Madeleine Bazile Le Comte, fille mineure âgée de vingt ans}, {beaux|de Pierre Le Comte, manouvrier en ce lieu, et de défunte Marie Jeanne Girault}, d’autre part […]",
  "[…] en présence et du consentement, du côté de l’époux, de {famille|Madeleine Lallement sa mère, autorisée de Nicolas Gallot son mari, de François Lallement aïeul de l’époux} […]"],
 lieu='Dhuisy (Seine-et-Marne)',date='1792',mots=[['Maison commune',"La mairie."],['Aïeul',"Le grand-père."]],
 apports=[['Prouvé',"Les parents de Claude Fallet et de Marie Madeleine Lecomte."],['Nouveau',"Sa mère remariée avec Nicolas Gallot."]])

P('lhermitte-mariage-1836','lhermitte-mariage-1836-sommelans',"Sommelans, 1836 : Victor et Félicité",[940,590,1800,1235],
 "Le 1er février 1836, à Sommelans, dans l’Aisne, Victor Lhermitte, valet de charrue, épouse Félicité Dugué, couturière. L’acte nomme leurs parents et donne leurs dates de naissance.",
 [('date','lieu','La date',"le premier jour du mois de février","Mil huit cent trente six.",[b(1150,618,1750,614,30),b(1150,651,1330,650,30)]),
  ('victor','epoux','Le marié',"L’hermite Bonaventure Victor âgé de vingt huit ans, profession de Valet de charrue","Il est né à Sommelans le 16 juin 1807.",[b(1150,804,1790,800,30),b(1150,851,1790,847,30),b(1150,881,1750,878,30)]),
  ('parents','parent','Ses parents',"L’hermite Aléxis manouvrier […] et de Pétronille Girault","Ils sont présents et d’accord.",[b(1150,914,1785,910,30),b(1150,945,1750,940,30)]),
  ('felicite','epoux','La mariée',"Félicité Françoise Dugué âgée de vingt trois ans, couturière","",[b(1150,1020,1790,1015,30)]),
  ('ne','lieu','Sa naissance',"née le vingt trois mars mil huit cent douze","Au hameau de Remonvoisin, à Neuilly-Saint-Front.",[b(1150,1110,1790,1102,30),b(1150,1145,1300,1142,30)]),
  ('pere','parent','Son père',"Louis. Sébastien Dugué domestique","Il habite encore Remonvoisin.",[b(1370,1143,1790,1140,30),b(1150,1182,1790,1176,30)])],
 ["L’an mil huit cent trente six, {date|le premier jour du mois de février} […] sont comparus {victor|L’hermite Bonaventure Victor, âgé de vingt huit ans, profession de valet de charrue} à Sommelans, où il est né le seize juin mil huit cent sept,",
  "fils majeur de {parents|L’hermite Alexis, manouvrier, et de Pétronille Girault} son épouse […] Et demoiselle {felicite|Félicité Françoise Dugué, âgée de vingt trois ans, couturière}, domiciliée à Remonvoisin chez ses père et mère,",
  "{ne|née le vingt trois mars mil huit cent douze}, fille majeure de {pere|Louis Sébastien Dugué, domestique} au hameau de Remonvoisin […]"],
 lieu='Sommelans (Aisne)',date='1836',mots=[['Valet de charrue',"Domestique de ferme qui mène l’attelage et laboure."],['Manouvrier',"Ouvrier payé à la journée."]],
 apports=[['Prouvé',"Félicité est la fille de Louis Sébastien Dugué et de Marie Madeleine Dollé."],['Nouveau',"La date du mariage et les prénoms des parents de Victor."]])

P('lallement-mariage-1743','lallement-mariage-1743-dhuisy',"Dhuisy, 1743 : François et Madeleine",[20,10,645,720],
 "Le 4 février 1743, à Dhuisy, François Lallement, 26 ans, fils d’un cordonnier, épouse Madeleine Girault, 25 ans, fille d’un manouvrier. L’acte nomme leurs quatre parents.",
 [('date','lieu','La date',"L’an mil sept cent quarante trois, le quatre février","",[b(105,38,610,40,15)]),
  ('epoux','epoux','Le marié',"Francois Lallemand aagé de vingt six ans","",[b(130,93,560,93,13)]),
  ('pere','parent','Son père',"Medard Lallemand Cordonnier","",[b(125,119,420,116,13)]),
  ('mere','parent','Sa mère',"deffunte Jeanne Champenois","Elle est déjà morte.",[b(425,116,550,113,13),b(120,143,280,141,13)]),
  ('domicile','lieu','D’où il vient',"de fait de la paroisse de Colombe et de droit de cette paroisse","Il habite Colombe, sans doute Coulombs, et reste rattaché à Dhuisy.",[b(385,136,615,132,13),b(100,169,430,163,13)]),
  ('mariee','epoux','La mariée',"Madelaine Giraut aagée de vingt cinq ans","",[b(440,163,628,160,13),b(105,197,390,192,13)]),
  ('beaux','parent','Ses parents à elle',"fille de Michel Giraut Manouvrier et de Deffunte Marie Poupart","",[b(400,192,582,187,13),b(108,222,618,213,13)]),
  ('temoins','temoin','Les deux familles',"Medard Lallemand […] Michel Giraut pere de Lepouse […] Pierre Lallemand et Etienne Lallemant Medard Lallemand freres de Lepoux","Les pères, les frères du marié, un beau-frère et un cousin de la mariée.",[b(120,580,642,576,13),b(115,606,640,602,13),b(112,632,640,628,13),b(112,656,640,652,13),b(112,680,640,676,13),b(112,704,640,700,13)])],
 ["L’an mil sept cent quarante trois, {date|le quatre février} […] entre {epoux|François Lallemand, âgé de vingt six ans}, fils de {pere|Médard Lallemand, cordonnier}, et de {mere|défunte Jeanne Champenois}, ses père et mère, {domicile|de fait de la paroisse de Colombe et de droit de cette paroisse}, et {mariee|Madeleine Giraut, âgée de vingt cinq ans}, {beaux|fille de Michel Giraut, manouvrier, et de défunte Marie Poupart} […]",
  "{temoins|Présent et consentant Médard Lallemand et Michel Giraut, père de l’épouse, et aussi en présence de Pierre Lallemand, et Étienne Lallemant et Médard Lallemand, frères de l’époux, et de Denis Fournier, beau-frère de l’épouse, Nicolas Giraut, cousin germain de ladite épouse} […]"],
 lieu='Dhuisy (Seine-et-Marne)',date='1743',mots=[['Cordonnier',"Artisan qui fait et répare les chaussures."],['Défunte',"Morte avant ce jour."]],
 apports=[['Nouveau',"Les parents de François Lallement et de Madeleine Girault."]])

P('fallet-bapteme-1748','fallet-bapteme-1748-dhuisy',"Dhuisy, 1748 : la naissance du premier Claude",[20,245,665,430],
 "Le 22 juillet 1748, à Dhuisy, naît Claude, fils de Claude Fallet et de Madeleine Maillard. Il est baptisé le jour même.",
 [('date','lieu','La date',"le vingt deuxieme juillet","",[b(32,273,656,276,16)]),
  ('enfant','epoux','L’enfant',"Claude fils","",[b(330,305,656,310,16)]),
  ('parents','parent','Ses parents',"de Claude Fales et de Madelline Mailliard sa femme","Le nom s’écrit comme on l’entend.",[b(36,340,610,341,16)]),
  ('parrain','temoin','Parrain et marraine',"Mailliard et la marreine a esté Marie Fales","Une personne de chaque famille.",[b(36,375,656,377,16)])],
 ["L’an mil sept cent quarante huit, {date|le vingt deuxième juillet}, est né et le même jour a été baptisé par moi prêtre curé soussigné {enfant|Claude, fils} de {parents|Claude Falès et de Madeleine Mailliard sa femme}. Le parrain a été […] {parrain|Mailliard, et la marraine a été Marie Falès}, lesquels ont déclaré ne savoir signer."],
 lieu='Dhuisy (Seine-et-Marne)',date='1748',apports=[['Nouveau',"La date de naissance du grand-père de Marie Madeleine Fallet."]])

P('fallet-mariage-1747','fallet-mariage-1747-dhuisy',"Dhuisy, 1747 : Claude et Madeleine",[655,590,1260,880],
 "Le 9 janvier 1747, à Dhuisy, Claude Fallet, 22 ans, orphelin, épouse Madeleine Maillard, 26 ans. L’acte nomme leurs quatre parents. Il continue sur la page suivante.",
 [('date','lieu','La date',"L’an mil sept cens quarante sept le neuvieme janvier","",[b(712,612,1228,616,11)]),
  ('epoux','epoux','Le marié',"Claude Fallet fils mineur agé de vingt deux ans","Il est mineur : on l’est alors jusqu’à 25 ans.",[b(990,640,1228,642,11),b(712,659,900,664,11)]),
  ('parents','parent','Ses parents',"de deffunt Sebastien Fallet et de deffunte Marie vol","Les deux sont morts.",[b(905,664,1245,675,11),b(712,682,830,686,11)]),
  ('mariee','epoux','La mariée',"Madeleine Mailliart fille majeure agé de vingt six ans","",[b(1060,698,1232,702,11),b(712,712,940,719,11)]),
  ('beaux','parent','Ses parents à elle',"de deffunt Pierre Mailliart et de Madeleine Noel","Sa mère est vivante : elle est présente. Son nom est le même que celui d’un témoin, Roch Noel.",[b(945,719,1235,728,11),b(712,737,900,741,11)])],
 ["{date|L’an mil sept cent quarante sept, le neuvième janvier}, après la publication du ban du futur mariage entre {epoux|Claude Fallet, fils mineur âgé de vingt deux ans}, {parents|de défunt Sébastien Fallet et de défunte Marie Vol, ses père et mère}, d’une part, et {mariee|Madeleine Maillard, fille majeure âgée de vingt six ans}, {beaux|de défunt Pierre Maillard et de Madeleine Noel, ses père et mère}, d’autre part […]"],
 lieu='Dhuisy (Seine-et-Marne)',date='1747',mots=[['Ban',"L’annonce du mariage à la messe."],['Défunt',"Mort avant ce jour."]],
 apports=[['Nouveau',"Les parents de Claude Fallet et de Madeleine Maillard."]])

page('fallet-mariage-1747-suite','fallet-mariage-1747-dhuisy',SI+'fallet-mariage-1747-dhuisy-2.jpg',"1747 : l’oncle et les témoins",[60,40,650,520],
 "La suite de l’acte : l’oncle de Claude, frère de sa mère, est son curateur. La mère de la mariée consent, et son frère signe parmi les témoins.",
 [('curateur','parent','L’oncle curateur',"du consentement de François vol oncle maternel et Curateur de l’époux","Un curateur veille sur un mineur orphelin.",[b(75,104,617,90,12),b(75,132,330,124,12)]),
  ('laboureur','lieu','Où il vit',"laboureur demeurant à Crepoil","Ajouté en renvoi à la fin de l’acte.",[b(420,434,620,427,12),b(85,462,330,457,12)]),
  ('mere','parent','La mère de la mariée',"presente et consentante Madeleine Noel mere de l’epouse","",[b(75,187,617,160,12)]),
  ('temoins','temoin','Les témoins',"Roch Mailliart frere de ladite epouse […] Antoine Bonnet maitre d’ecole","Le frère, des manouvriers, un berger et le maître d’école.",[b(78,212,617,190,12),b(85,240,620,220,12),b(85,262,620,248,12)])],
 ["[…] par paroles de présent audit mariage, et leur ai donné la bénédiction nuptiale, {curateur|du consentement de François Vol, oncle maternel et curateur de l’époux}, {laboureur|laboureur demeurant à Crépoil}, {mere|présente et consentante Madeleine Noel, mère de l’épouse}, en présence de {temoins|Roch Maillard, frère de ladite épouse, de Roch Noel, d’Antoine Pogart, manouvriers de cette paroisse, de Jean Toupry, berger, d’Antoine Bonnet, maître d’école} […]"],
 lieu='Dhuisy (Seine-et-Marne)',date='1747',mots=[['Curateur',"Celui qui veille sur les intérêts d’un mineur sans parents."],['Manouvrier',"Ouvrier payé à la journée."]],
 apports=[['Nouveau',"François Vol, oncle maternel, laboureur à Crépoil."]])

P('fallet-bapteme-1724','fallet-bapteme-1724-vendrest',"Vendrest, 1724 : la naissance de Claude",[115,355,660,445],
 "Le 9 novembre 1724, à Vendrest, Claude Fallet naît et il est baptisé le jour même.",
 [('date','lieu','La date',"Le 9 9bre 1724","9bre veut dire novembre.",[b(140,380,310,376,8)]),
  ('enfant','epoux','L’enfant',"Claude fils","",[b(520,369,630,366,8)]),
  ('parents','parent','Ses parents',"de Sebastien fallet et de Marie volle","Le nom de la mère s’écrit ici « Volle ».",[b(140,402,400,394,8)]),
  ('parrain','temoin','Le parrain',"son parain Claude volle","Il donne son prénom à l’enfant et signe.",[b(405,394,630,386,8),b(440,426,590,421,9)])],
 ["{date|Le 9 novembre 1724} est né et a été baptisé et nommé {enfant|Claude, fils} {parents|de Sébastien Fallet et de Marie Volle}, {parrain|son parrain Claude Volle}, sa marraine Magdelaine Rain, qui a déclaré ne savoir signer."],
 lieu='Vendrest (Seine-et-Marne)',date='1724',apports=[['Nouveau',"La date et le lieu de naissance du grand-père de Claude (né en 1771)."]])

P('fallet-bapteme-1688','fallet-bapteme-1688-vendrest',"Vendrest, 1688 : Sébastien Fallet",[655,300,1040,450],
 "Le 22 janvier 1688, à Vendrest, on baptise Sébastien, fils de Jean Fallet et de Marguerite Levasseur. L’écriture est difficile, les noms des parrains restent incertains.",
 [('date','lieu','La date',"Le vingt deux","Janvier 1688, l’acte est en tête du registre de l’année.",[b(668,388,790,392,8)]),
  ('enfant','epoux','L’enfant',"baptisé et nommé Sebastien","",[b(850,393,1022,400,8),b(665,401,745,404,8)]),
  ('parents','parent','Ses parents',"fils de Jean falle et de marguerite Levasseur","",[b(970,413,1025,415,8),b(665,421,990,433,8)])],
 ["{date|Le vingt deux} dudit mois a été {enfant|baptisé et nommé Sébastien}, par Jean Blanchard et Magdelaine Bazi (lecture incertaine), {parents|fils de Jean Falle et de Marguerite Levasseur}."],
 lieu='Vendrest (Seine-et-Marne)',date='1688',apports=[['Nouveau',"Les parents de Sébastien Fallet."],['Lecture incertaine',"Les noms du parrain et de la marraine."]])

P('guidet-bapteme-1739','guidet-bapteme-1739-courmont',"Courmont, 1739 : Nicolas Guidet",[320,1140,1010,1370],
 "Le 7 mai 1739, à Courmont, dans l’Aisne, Nicolas Guidet naît et il est baptisé le jour même.",
 [('date','lieu','La date',"Le septieme May 1739","",[b(330,1170,985,1165,15)]),
  ('enfant','epoux','L’enfant',"a esté baptisé Nicolas","",[b(345,1205,700,1205,15)]),
  ('parents','parent','Ses parents',"fils de Vincent Guidet manouvrier et de Marie Vaudron sa femme","",[b(705,1205,980,1205,15),b(345,1237,970,1240,15)]),
  ('parrain','temoin','Parrain et marraine',"Antoine Guidet garçon, la Mareine Marguerite Duval","Ils ne savent pas signer.",[b(340,1270,975,1275,15),b(345,1308,955,1305,15),b(340,1343,870,1343,15)])],
 ["{date|Le septième mai 1739} est né et le même jour {enfant|a été baptisé Nicolas}, {parents|fils de Vincent Guidet, manouvrier, et de Marie Vaudron sa femme}, {parrain|le parrain Antoine Guidet, garçon, la marraine Marguerite Duval, qui ont déclaré ne savoir signer de ce interpellés}."],
 lieu='Courmont (Aisne)',date='1739',mots=[['Manouvrier',"Ouvrier payé à la journée."]],
 apports=[['Prouvé',"Nicolas Guidet est né à Courmont le 7 mai 1739."],['Nouveau',"Ses parents étaient déjà nommés au mariage de 1767 ; voici sa naissance."]])

P('guidet-deces-1750','guidet-deces-1750-courmont',"Courmont, 1750 : la mort de Vincent",[760,590,1350,780],
 "Le 27 octobre 1750, Vincent Guidet meurt à Courmont. L’acte continue sur la page suivante, qui donne son âge.",
 [('date','lieu','La date',"L’an mil sept Cens Cinquante Le vingt Sept octobre","",[b(830,665,1305,648,18)]),
  ('defunt','epoux','Le mort',"Vincent Guidet manouvrier de cette paroisse","Le curé écrit « Guider ».",[b(840,708,1305,690,18)]),
  ('sacrements','temoin','Avant de mourir',"apres avoir receu les Sacremens","",[b(838,750,1050,744,18)])],
 ["{date|L’an mil sept cent cinquante, le vingt sept octobre}, est décédé {defunt|Vincent Guidet, manouvrier de cette paroisse}, {sacrements|après avoir reçu les sacrements}. Il était âgé d’environ […]"],
 lieu='Courmont (Aisne)',date='1750',apports=[['Nouveau',"La date de la mort de Vincent Guidet."]])

page('guidet-deces-1750-suite','guidet-deces-1750-courmont',SI+'guidet-deces-1750-courmont-2.jpg',"1750 : son âge et son enterrement",[180,130,750,460],
 "La suite de l’acte : Vincent a environ 56 ans. Il est enterré le lendemain.",
 [('age','epoux','Son âge',"Cinquante Six ans","Il serait donc né vers 1694.",[b(250,176,420,171,18)]),
  ('enterrement','lieu','Son enterrement',"le lendemain vingt huit […] dans le Cimetiere de Cette paroisse","",[b(430,170,735,159,18),b(250,220,710,200,18),b(255,267,715,245,18)]),
  ('presents','temoin','Qui est là',"en presence de ses parens et amis qui ont Signé","",[b(260,306,710,287,18)])],
 ["{age|Cinquante six ans}. Et {enterrement|le lendemain vingt huit du même mois son corps a été inhumé dans le cimetière de cette paroisse avec les cérémonies ordinaires de l’Église}, {presents|en présence de ses parents et amis qui ont signé} […]"],
 lieu='Courmont (Aisne)',date='1750',apports=[['Nouveau',"Son âge : environ 56 ans."]])

P('vaudron-deces-1775','vaudron-deces-1775-courmont',"Courmont, 1775 : Marie Anne Vaudron",[340,120,1010,345],
 "Marie Anne Vaudron meurt à Courmont le 12 février 1775 au soir. Elle est enterrée le lendemain, à 78 ans environ.",
 [('date','lieu','La date',"le Lundy treize fevrier","C’est le jour de l’enterrement.",[b(360,157,990,148,12)]),
  ('defunte','epoux','La morte',"marie anne Vaudron","",[b(470,180,720,176,12)]),
  ('mari','parent','Son mari',"Epouse de vincent Guidet vivant manouvrier","« Vivant » veut dire : de son vivant.",[b(725,176,995,172,12),b(360,207,470,204,12)]),
  ('age','epoux','Son âge',"agée de Soixante dix huit ans ou Environ","",[b(478,204,855,196,12)]),
  ('temoin','temoin','Qui est là',"en presence du maitre d’Ecole qui a Signé avec moy","",[b(750,252,1000,244,12),b(360,294,745,275,12)])],
 ["{date|L’an mil sept cent soixante quinze, le lundi treize février}, le corps de {defunte|Marie Anne Vaudron}, {mari|épouse de Vincent Guidet vivant manouvrier}, {age|âgée de soixante dix huit ans ou environ}, décédée de la veille vers les sept heures du soir, a été inhumée par moi curé soussigné dans le cimetière de cette paroisse, {temoin|en présence du maître d’école qui a signé avec moi}."],
 lieu='Courmont (Aisne)',date='1775',apports=[['Nouveau',"La date de sa mort et son âge."]])

P('dolle-bapteme-1776','dolle-bapteme-1776-priez',"Priez, 1776 : un fils Dollé",[350,330,925,720],
 "Le 11 janvier 1776, à Priez, on baptise Jean Baptiste, fils de François Dollé et de Marie Madeleine Claret, qui habitent Remontvoisin, à Neuilly-Saint-Front. C’est le curé de Neuilly qui a demandé à son voisin de Priez de le faire.",
 [('date','lieu','La date',"L’an mil sept cens soixante seize le onzieme jour de Janvier","",[b(365,350,905,370,13)]),
  ('cure','temoin','La demande',"que nous a fait faire le sieur Druillet curé de Neuilli St Front","Le curé de Neuilly envoie l’enfant à Priez.",[b(700,388,905,393,13),b(368,397,915,417,13)]),
  ('enfant','epoux','L’enfant',"Jean batiste né du meme jour au matin","",[b(820,437,910,440,13),b(368,453,720,463,13)]),
  ('parents','parent','Ses parents',"françois Dolé manouvrier à Remontvoisin […] Marie Madelene Claret sa femme","",[b(365,480,915,493,13),b(365,503,915,517,13)]),
  ('parrain','temoin','Le parrain',"Jean Batiste Claret fils de Jean Claret","Il signe. Sans doute un parent de la mère.",[b(362,533,915,547,13),b(362,563,700,566,13)]),
  ('marraine','temoin','La marraine',"Marie Jeanne Bourguin fille de Louis Bourguin charpentier","",[b(705,566,910,567,13),b(362,590,875,593,13),b(362,617,520,619,13)])],
 ["{date|L’an mil sept cent soixante seize, le onzième jour de janvier}, […] acquiesçant à la demande {cure|que nous a fait faire le sieur Druillet, curé de Neuilly Saint Front}, a été baptisé dans notre église {enfant|Jean Baptiste, né du même jour au matin}, du légitime mariage de {parents|François Dolé, manouvrier à Remontvoisin, paroisse dudit Neuilly, et de Marie Madeleine Claret sa femme}. {parrain|Le parrain a été Jean Baptiste Claret, fils de Jean Claret, aussi manouvrier, qui a signé avec nous} ; {marraine|la marraine Marie Jeanne Bourguin, fille de Louis Bourguin, charpentier} […]"],
 lieu='Priez (Aisne)',date='1776',mots=[['Acquiesçant',"Acceptant."],['Manouvrier',"Ouvrier payé à la journée."]],
 apports=[['Nouveau',"La naissance de Jean Baptiste, et les Dollé à Remontvoisin dès 1776."]])

P('fallet-mariage-1711','fallet-mariage-1711-chamigny',"Chamigny, 1711 : Sébastien, veuf",[70,515,650,845],
 "Le 22 septembre 1711, à Chamigny, Sébastien Fallet, de Vendrest, épouse Marie Madeleine Lalitte. L’acte le dit déjà veuf : il a donc été marié avant 23 ans. Elle n’est pas une ancêtre.",
 [('date','lieu','La date',"Aujourd’huy 22e du mois et an que dessus","Septembre 1711.",[b(100,527,610,524,11)]),
  ('epoux','epoux','Le marié',"Sebastien Falet homme vefue de la paroisse de Vendrest","« Vefue » : veuf.",[b(95,625,600,625,11),b(95,649,210,649,11)]),
  ('mariee','epoux','La mariée',"Marie magdelaine lalitte fille majeur","",[b(230,647,590,645,11)]),
  ('beaux','parent','Ses parents à elle',"de feu pierre lalitte et de marie […] sa femme","Le nom de la mère est taché.",[b(95,674,620,672,11),b(95,697,260,698,11)]),
  ('signature','temoin','Il signe',"sebastien falle","La signature du marié, au bas de l’acte.",[b(140,806,500,797,20)])],
 ["{date|Le vingt deuxième du mois de septembre 1711}, après les fiançailles célébrées et les bans publiés comme de coutume, j’ai, prêtre curé soussigné, reçu au sacrement de mariage {epoux|Sébastien Falet, homme veuf de la paroisse de Vendrest}, et {mariee|Marie Magdelaine Lalitte, fille majeure} {beaux|de feu Pierre Lalitte et de Marie […] sa femme}, de cette paroisse, en présence des parents et amis des deux parties, qui ont signé avec nous, à l’exception de l’épouse […] {signature|Sébastien Falle} (signature)"],
 lieu='Chamigny (Seine-et-Marne)',date='1711',mots=[['Ban',"L’annonce du mariage à la messe."],['Feu',"Mort."]],
 apports=[['Nouveau',"Sébastien a été marié au moins trois fois : avant 1711, en 1711, puis avec Marie Vol."]])

P('fallet-mariage-1685','fallet-mariage-1685-vendrest',"Vendrest, 1685 : Jean et Marguerite",[285,630,645,745],
 "Le 18 juin 1685, à Vendrest, Jean Fallet épouse Marguerite Levasseur. L’acte tient en trois lignes et ne nomme pas leurs parents. Jean signe.",
 [('date','lieu','La date',"Le 18. juin","L’année est écrite en tête de la page voisine et du registre.",[b(315,648,400,646,9)]),
  ('epoux','epoux','Les mariés',"Jean falla et marguerit Levasseur","",[b(465,661,625,657,9),b(305,678,380,677,9)]),
  ('temoins','temoin','Les témoins',"en presence des temoins soubsignez","",[b(385,676,600,670,9)]),
  ('signature','temoin','Il signe',"Jean falla","Le plus ancien Fallet dont on voie l’écriture.",[b(330,708,425,702,13)])],
 ["{date|Le 18 juin} ont été mariés avec toutes les saintes cérémonies de l’Église {epoux|Jean Falla et Marguerite Levasseur} {temoins|en présence des témoins soussignés}. {signature|Jean Falla} (signature)"],
 lieu='Vendrest (Seine-et-Marne)',date='1685',apports=[['Nouveau',"La date du mariage des plus anciens Fallet lus dans les actes."]])

P('poupart-deces-1734','poupart-deces-1734-dhuisy',"Dhuisy, 1734 : la mort de Marie Poupart",[680,395,1225,595],
 "Le 6 décembre 1734, à Dhuisy, on enterre Marie Poupart, femme de Michel Girault, à 58 ans. Son mari et son frère Louis sont présents.",
 [('date','lieu','La date',"Le sixieme decembre mil sept cent trente quatre","",[b(712,402,1195,415,11)]),
  ('defunte','epoux','La défunte',"Marie Poupart femme de Michel Giraut","",[b(890,455,1195,465,11),b(700,476,800,478,11)]),
  ('age','epoux','Son âge',"aagée de cinquante huit ans","Elle est donc née vers 1676.",[b(1105,488,1215,490,11),b(700,500,870,503,11)]),
  ('famille','parent','Son mari et son frère',"en presence dudit son mari de Louis Poupart son frere","Le frère n’était pas connu.",[b(875,505,1215,512,11),b(700,522,1000,526,11)]),
  ('signature','temoin','Les signatures',"Michel Giraut  Nicolas Charbonnier","Michel Girault sait signer.",[b(850,575,1215,582,15)])],
 ["{date|Le sixième décembre mil sept cent trente quatre} est décédée et a été inhumée dans le cimetière de cette paroisse {defunte|Marie Poupart, femme de Michel Giraut}, manouvrier de cette paroisse, {age|âgée de cinquante huit ans}, {famille|en présence dudit son mari, de Louis Poupart, son frère}, de Nicolas Charbonnier, manouvrier de cette paroisse, qui ont signé. {signature|Michel Giraut, Nicolas Charbonnier} (signatures)"],
 lieu='Dhuisy (Seine-et-Marne)',date='1734',mots=[['Manouvrier',"Ouvrier payé à la journée."]],
 apports=[['Nouveau',"La mort de Marie Poupart, son âge et son frère Louis."]])

P('girault-bapteme-1717','girault-bapteme-1717-dhuisy',"Dhuisy, 1717 : la naissance de Madeleine",[715,570,1240,668],
 "Le 12 février 1717, à Dhuisy, on baptise Madeleine, fille de Michel Girault et de Marie Poupart. Elle épousera François Lallement en 1743.",
 [('date','lieu','La date',"Ce 12 fevrier 1717","",[b(722,586,895,579,11)]),
  ('enfant','epoux','L’enfant',"a esté baptizée Magdelaine","",[b(897,579,1232,573,11)]),
  ('parents','parent','Ses parents',"de Michel Girault et de marie poupart","",[b(720,610,1100,602,12)]),
  ('parrain','temoin','Parrain et marraine',"le parein Denis fournier et la Mareine Marguerite Doyen","Ils ne savent ni écrire ni signer.",[b(820,633,1232,624,11),b(722,660,880,656,11)])],
 ["{date|Le 12 février 1717} a {enfant|été baptisée Magdelaine}, fille {parents|de Michel Girault et de Marie Poupart}, ses père et mère, {parrain|le parrain Denis Fournier et la marraine Marguerite Doyen}, qui ont déclaré ne savoir écrire ni signer."],
 lieu='Dhuisy (Seine-et-Marne)',date='1717',apports=[['Nouveau',"La date de naissance de Madeleine Girault."]])

P('maillard-mariage-1703','maillard-mariage-1703-dhuisy',"Dhuisy, 1703 : Pierre et Madeleine Noel",[175,590,695,735],
 "Le 7 mai 1703, à Dhuisy, Pierre Maillard épouse Madeleine Noel. L’acte commence en bas de la page de gauche et finit en haut de la page de droite. Elle est assistée de son père et de ses frères, qui signent.",
 [('date','lieu','La date',"Ce 7 jour de May","1703.",[b(195,610,420,603,12)]),
  ('marie','epoux','Le marié',"Pierre maillard","",[b(505,652,690,645,12)]),
  ('siens','parent','Sa famille à lui',"assisté de son pere franç[ois] et Nico[las] Maillard et Sanson Josset son oncle","Son père, deux Maillard, et un oncle Josset : le côté de sa mère.",[b(195,688,690,677,12),b(195,718,420,712,12)]),
  ('mariee','epoux','La mariée',"et Magdelaine","Son nom, « Noel », est écrit en haut de la page suivante.",[b(440,716,650,710,12)])],
 ["{date|Le septième jour de mai} ont été conjoints par mariage en face de notre mère Sainte Église de la paroisse de Dhuisy {marie|Pierre Maillard} {siens|assisté de son père, François et Nicolas Maillard et Sanson Josset, son oncle}, {mariee|et Magdelaine} […]"],
 lieu='Dhuisy (Seine-et-Marne)',date='1703',mots=[['Assisté de',"Accompagné de."]],
 apports=[['Nouveau',"La date du mariage des parents de Madeleine Maillard."]])

page('maillard-mariage-1703-suite','maillard-mariage-1703-dhuisy',SI+'maillard-mariage-1703-dhuisy-1.jpg',"1703 : les frères Noel",[695,20,1235,160],
 "La suite de l’acte, en haut de la page de droite : la famille de la mariée et les signatures. Les Maillard ne savent pas signer.",
 [('siens','parent','Sa famille à elle',"noel assistée de son pere Jean et Simon Noel ses freres","Le père n’est pas prénommé ; Jean et Simon sont les frères.",[b(700,42,1140,30,13),b(702,66,800,61,11)]),
  ('signatures','temoin','Les signatures',"Jean Noel, Simon Noel","Les Noel savent signer.",[b(1060,101,1228,95,17),b(718,150,840,144,15)])],
 ["[…] {siens|Noel, assistée de son père, Jean et Simon Noel, ses frères}, lesquels ont signé avec moi à la réserve desdits Maillard, qui ont déclaré ne savoir signer. {signatures|Jean Noel, Simon Noel} (signatures)"],
 lieu='Dhuisy (Seine-et-Marne)',date='1703',apports=[['Nouveau',"Deux frères de Madeleine Noel : Jean et Simon."]])

P('maillard-bapteme-1676','maillard-bapteme-1676-dhuisy',"Dhuisy, 1676 : la naissance de Pierre",[640,362,1135,485],
 "Le 6 avril 1676, à Dhuisy, on baptise Pierre, fils de Pierre Maillard, manouvrier, et de Marie Josset. Son grand-père Sanson Josset est le parrain.",
 [('enfant','epoux','L’enfant et son père',"pierre filz de pierre Mailliard Manouvrier","",[b(632,374,1140,355,11)]),
  ('mere','parent','Sa mère',"et de Marie Josset","",[b(632,397,755,392,11)]),
  ('date','lieu','La date',"le sixiesme Jour d’avril mil six cent soixante et seze","",[b(790,391,1135,371,11),b(632,421,890,408,11)]),
  ('parrain','temoin','Parrain et marraine',"le parrain Sanson Josset la Marraine Marguerite de la Forge","",[b(842,437,1130,420,10),b(632,466,962,450,11)])],
 ["{enfant|Pierre, fils de Pierre Maillard, manouvrier,} {mere|et de Marie Josset}, a été baptisé {date|le sixième jour d’avril mil six cent soixante et seize} par moi, sieur curé dudit lieu soussigné, {parrain|le parrain Sanson Josset, la marraine Marguerite de la Forge}, qui ont déclaré ne savoir écrire ni signer."],
 lieu='Dhuisy (Seine-et-Marne)',date='1676',mots=[['Manouvrier',"Ouvrier payé à la journée."]],
 apports=[['Prouvé',"Pierre Maillard est né à Dhuisy en 1676, de Pierre Maillard et de Marie Josset."]])

P('maillard-mariage-1672','maillard-mariage-1672-dhuisy',"Dhuisy, 1672 : Pierre et Marie Josset",[800,545,1220,760],
 "Le 21 novembre 1672, à Dhuisy, Pierre Maillard épouse Marie Josset. L’acte nomme leurs quatre parents. L’écriture est serrée, et un nom a été ajouté entre les lignes.",
 [('date','lieu','La date',"Cejourdhuy 21 novembre 1672","",[b(880,563,1140,553,10)]),
  ('marie','epoux','Le marié',"Pierre maillart","",[b(1090,578,1215,573,10)]),
  ('parents','parent','Ses parents',"fils de Fran[çois] maillart et marguerite [Houdiard]","La mère est ajoutée entre les lignes ; son nom est difficile à lire.",[b(815,605,985,596,10),b(985,588,1100,580,9)]),
  ('mariee','epoux','La mariée',"et de marie Josset","",[b(995,598,1120,591,9)]),
  ('beaux','parent','Ses parents à elle',"fille de Sanson Josset et Louisse Jolly","",[b(1125,592,1190,588,9),b(815,628,1040,619,10)])],
 ["{date|Aujourd’hui 21 novembre 1672} a été faite la célébration du mariage d’entre {marie|Pierre Maillart}, {parents|fils de François Maillart et de Marguerite Houdiard}, {mariee|et de Marie Josset}, {beaux|fille de Sanson Josset et Louise Joly}, de cette paroisse, après la publication des bans […]"],
 lieu='Dhuisy (Seine-et-Marne)',date='1672',mots=[['Ban',"L’annonce du mariage à la messe."]],
 apports=[['Nouveau',"Deux générations : les parents de Pierre Maillard et ceux de Marie Josset."],['Lecture incertaine',"Le nom de la mère du marié."]])

P('maillard-bapteme-1649','maillard-bapteme-1649-dhuisy',"Dhuisy, 1649 : le plus ancien Maillard",[55,528,560,615],
 "Le 30 janvier 1649, à Dhuisy, on baptise Pierre, fils de François Maillard et de Marguerite Houdiard. Le registre est abîmé sur les bords.",
 [('date','lieu','La date',"Le XXX de janvier 1649","XXX veut dire trente.",[b(70,551,282,546,10)]),
  ('enfant','epoux','L’enfant',"a esté baptizé Pierre","",[b(300,545,500,541,10)]),
  ('parents','parent','Ses parents',"fils de fran[çois] maillard et de Margueritte Houdiard","",[b(502,541,572,540,10),b(60,573,392,559,10)]),
  ('parrain','temoin','Parrain et marraine',"le parain Robert le Cointe la maraine Jeanne Noblet","",[b(60,594,532,584,10)])],
 ["{date|Le trente janvier 1649} {enfant|a été baptisé Pierre}, {parents|fils de François Maillard et de Marguerite Houdiard}, ses père et mère, {parrain|le parrain Robert le Cointe, la marraine Jeanne Noblet}."],
 lieu='Dhuisy (Seine-et-Marne)',date='1649',apports=[['Nouveau',"La naissance de Pierre Maillard et le nom de ses parents."],['Lecture incertaine',"Le nom de la mère, et ceux du parrain et de la marraine."]])

P('lallement-mariage-1698','lallement-mariage-1698-montreuil',"Montreuil, 1698 : Médard et Jeanne",[150,95,760,665],
 "Le 30 juin 1698, à Montreuil-aux-Lions, Médard Lallement, cordonnier, épouse Jeanne Champenois. L’acte commence au bas de la page précédente. Il dit d’où viennent les mariés et nomme leurs quatre parents.",
 [('marie','epoux','Le marié',"Medard Lallemand cordonnier originaire de la Parroisse de Bericourt Diose de Rehims","Il vient du diocèse de Reims. Un arbre en ligne lit Barricourt, dans les Ardennes.",[b(590,178,730,169,10),b(300,197,730,184,10),b(300,219,730,206,10)]),
  ('pere-marie','parent','Ses parents',"fils de Jean Lallemand et de feue Jeanne Renaud","Sa mère est morte.",[b(590,259,730,247,10),b(300,281,730,269,10)]),
  ('mariee','epoux','La mariée',"Jeanne Champenois originaire de la Parroisse de Dhuisy","",[b(600,303,730,295,10),b(300,325,730,309,10),b(300,346,520,338,10)]),
  ('pere-mariee','parent','Ses parents à elle',"fille des feus Charles Champenois et Louise Couillard","Tous deux sont morts.",[b(505,362,730,350,10),b(295,389,525,379,10)]),
  ('accord','temoin','L’accord du père',"par Jean Lallemand son Pere en datte du vingtieme May 1698","Jean n’est pas là : il a donné son accord par écrit.",[b(300,478,730,466,10),b(300,500,730,488,10),b(300,525,360,522,10)]),
  ('temoins','temoin','Les témoins',"en presence de Louis Porcher Ponce Lallemand et Louis Godefroy","",[b(300,622,730,603,11),b(300,644,730,622,11)])],
 ["[…] notaire et contrôleur, le vingt-six du présent mois, entre {marie|Medard Lallemand, cordonnier, originaire de la paroisse de Béricourt, diocèse de Reims}, et demeurant depuis plus de deux ans dans la paroisse de Montreuil, {pere-marie|fils de Jean Lallemand et de feue Jeanne Renaud}, d’une part, et {mariee|Jeanne Champenois, originaire de la paroisse de Dhuisy}, demeurant à Montreuil, {pere-mariee|fille des feus Charles Champenois et Louise Couillard}, d’autre part. Sans opposition, j’ai, en vertu de la permission accordée audit Medard {accord|par Jean Lallemand son père, datée du vingtième mai 1698}, célébré le mariage {temoins|en présence de Louis Porcher, Ponce Lallemand et Louis Godefroy}, qui ont signé avec moi."],
 lieu='Montreuil-aux-Lions (Aisne)',date='1698',mots=[['Feu, feue',"Mort, morte."]],
 apports=[['Nouveau',"Une génération de plus : Jean Lallemant et Jeanne Renaud, Charles Champenois et Louise Couillard."]])

page('lallement-mariage-1698-suite','lallement-mariage-1698-montreuil',SI+'lallement-mariage-1698-montreuil-2.jpg',"1698 : la date",[840,830,1225,955],
 "Le début de l’acte, au bas de la page précédente : la date et les trois annonces à la messe.",
 [('date','lieu','La date',"L’an 1698 le 30e Juin","",[b(853,864,1209,838,13)]),
  ('bans','temoin','Les annonces',"les bans a trois Dimanches ou festes chomables a la Messe de Parroisse","Le mariage a été annoncé trois fois.",[b(875,889,1214,867,12),b(870,913,1215,892,12),b(875,940,1215,918,12)])],
 ["{date|L’an 1698, le 30 juin}, après avoir publié {bans|les bans à trois dimanches ou fêtes chômables à la messe de paroisse}, et contrôlés à Gandelu […]"],
 lieu='Montreuil-aux-Lions (Aisne)',date='1698',apports=[['Prouvé',"Le mariage est du 30 juin 1698."]])

P('lallement-bapteme-1716','lallement-bapteme-1716-dhuisy',"Dhuisy, 1716 : la naissance de François",[145,490,640,590],
 "Le 28 juin 1716, à Dhuisy, on baptise François, fils de Médard Lallement et de Jeanne Champenois. Le prénom est coupé au bord de la page ; le parrain s’appelle François.",
 [('date','lieu','La date',"Ce 28e Juin 1716","",[b(158,510,380,506,10)]),
  ('enfant','epoux','L’enfant',"a été baptisée Fran[çois]","La fin du prénom est dans la reliure. Le curé écrit « baptisée », puis « fils ».",[b(385,506,640,501,10)]),
  ('parents','parent','Ses parents',"filz de medard Lallement et de Jeanne Champenois sa femme","",[b(186,532,640,524,10),b(163,553,260,551,10)]),
  ('parrain','temoin','Parrain et marraine',"le parrein francois Charpentier la m[arraine] Charlotte Le Conte","",[b(265,551,640,543,10),b(165,574,300,572,10)])],
 ["{date|Ce 28 juin 1716} {enfant|a été baptisée Fran[çois]}, {parents|fils de Médard Lallement et de Jeanne Champenois sa femme}, {parrain|le parrain François Charpentier, la marraine Charlotte Le Conte}, qui ont déclaré ne savoir signer."],
 lieu='Dhuisy (Seine-et-Marne)',date='1716',apports=[['Nouveau',"La naissance de François Lallement."]])

P('champenois-deces-1738','champenois-deces-1738-dhuisy',"Dhuisy, 1738 : l’adieu à Jeanne",[60,405,635,640],
 "Le 4 novembre 1738, à Dhuisy, on enterre Jeanne Champenois, femme de Médard Lallement. Son mari et quatre de ses fils sont là. Pierre et François signent.",
 [('date','lieu','La date',"le quatrieme Novembre","1738.",[b(330,425,627,437,11)]),
  ('morte','epoux','La défunte',"Jeanne Champenois femme de Medard Lallemand Mannouvrier","",[b(360,470,627,482,11),b(68,484,500,500,11)]),
  ('age','epoux','Son âge',"aagée d’environ soixante quatre ans","",[b(68,509,330,518,11)]),
  ('fils','parent','Ses fils',"d’Etienne et Medard Lallemand, de Pierre et Francois Lallemand ses enfans","Étienne et Médard ne savent pas signer.",[b(68,534,500,546,11),b(68,557,590,570,11)]),
  ('signatures','temoin','Les signatures',"pierre lallemand, francois lallemand","",[b(80,603,495,618,14)])],
 ["L’an 1738, {date|le quatrième novembre}, est décédée et a été inhumée le même jour {morte|Jeanne Champenois, femme de Médard Lallemand, manouvrier} de cette paroisse, {age|âgée d’environ soixante-quatre ans}, en présence de son mari, {fils|d’Étienne et Médard Lallemand, qui ont déclaré ne savoir signer, de Pierre et François Lallemand, ses enfants}, qui ont signé avec moi. {signatures|pierre lallemand, françois lallemand} (signatures)"],
 lieu='Dhuisy (Seine-et-Marne)',date='1738',apports=[['Nouveau',"La mort de Jeanne et quatre de ses fils."]])

P('lallement-deces-1746','lallement-deces-1746-dhuisy',"Dhuisy, 1746 : Médard meurt subitement",[118,645,615,818],
 "Le 16 avril 1746, à Dhuisy, Médard Lallement meurt « subitement ». On l’enterre le lendemain devant ses quatre fils.",
 [('date','lieu','La date',"le seize Avril est decedé subitement","1746.",[b(330,653,575,649,11)]),
  ('mort','epoux','Le défunt',"Medard Lallemant agé de soixante onze ans","",[b(280,706,581,696,11)]),
  ('fils','parent','Ses fils',"Medard Lallemant et Etienne Lallemant ses enfans, Pierre et François Lallemant aussi ses enfans","",[b(145,734,590,721,11),b(140,759,590,746,11)]),
  ('signature','temoin','La signature de François',"françois lallemand","",[b(375,765,556,763,12)])],
 ["L’an 1746, {date|le seize avril, est décédé subitement} et le lendemain a été inhumé {mort|Médard Lallemant, âgé de soixante-onze ans}, en présence de {fils|Médard Lallemant et Étienne Lallemant, ses enfants, qui ont déclaré ne savoir signer, et Pierre et François Lallemant, aussi ses enfants}, qui ont signé avec nous. {signature|françois lallemand} (signature)"],
 lieu='Dhuisy (Seine-et-Marne)',date='1746',apports=[['Nouveau',"La mort de Médard."]])

P('champenois-bapteme-1622','champenois-bapteme-1622-dhuisy',"Dhuisy, 1622 : la naissance d’un Charles",[618,385,1120,495],
 "Le 13 février 1622, à Dhuisy, on baptise Charles, fils de Marin Champenois et d’Antoinette Josset. Un premier Charles avait été baptisé en janvier 1620.",
 [('date','lieu','La date',"Le 13 febvrier 1622","",[b(630,404,880,400,12)]),
  ('enfant','epoux','L’enfant',"fut bapt[isé] Charle filz de","",[b(890,400,1105,397,12)]),
  ('parents','parent','Ses parents',"Marin Champenois et d’Anthoinette Josset","",[b(625,432,1100,427,12)]),
  ('parrain','temoin','Parrain et marraine',"le parrin Pierre du Boze … et Jehanne Josset marraine","",[b(625,460,1095,456,12),b(625,488,765,484,11)])],
 ["{date|Le 13 février 1622} {enfant|fut baptisé Charles, fils de} {parents|Marin Champenois et d’Antoinette Josset}, {parrain|le parrain Pierre du Boze, fils de Jacques, et Jeanne Josset marraine}."],
 lieu='Dhuisy (Seine-et-Marne)',date='1622',apports=[['Probable',"Ce serait le père de Jeanne. Aucun acte lu ne le dit."]])

P('champenois-bapteme-1633','champenois-bapteme-1633-dhuisy',"Dhuisy, 1633 : un frère, Louis",[640,305,1145,400],
 "Le 6 mai 1633, Marin Champenois et Antoinette Josset font baptiser un fils, Louis. Ce prénom revient dix-huit ans plus tard auprès de Charles.",
 [('date','lieu','La date',"Le 6e may 1633","",[b(655,323,870,322,11)]),
  ('enfant','epoux','L’enfant',"fut baptisé Louis filz","",[b(875,322,1115,319,11)]),
  ('parents','parent','Ses parents',"de Marin Champenois et d’Anthounette Josset","",[b(655,347,1135,344,11)]),
  ('parrain','temoin','Parrain et marraine',"le parrin Louis Julian la marrinne Magdaleine Blanot","",[b(655,367,1090,365,11),b(655,389,910,388,10)])],
 ["{date|Le 6 mai 1633} {enfant|fut baptisé Louis, fils} {parents|de Marin Champenois et d’Antoinette Josset}, {parrain|le parrain Louis Julian, la marraine Madeleine Blanot}."],
 lieu='Dhuisy (Seine-et-Marne)',date='1633',apports=[['Nouveau',"Louis, fils de Marin."]])

P('champenois-bapteme-1651','champenois-bapteme-1651-dhuisy',"Dhuisy, 1651 : Charles et Louise",[635,668,1185,805],
 "Le 18 avril 1651, Charles Champenois et Louise Couillard font baptiser leur fils Louis. Le parrain s’appelle Louis Champenois : sans doute le frère de Charles.",
 [('date','lieu','La date',"Le 18me de avril 1651","",[b(660,710,915,697,12)]),
  ('enfant','epoux','L’enfant',"a esté baptizé Louis filz de","",[b(920,697,1165,684,12)]),
  ('parents','parent','Ses parents',"Charle Champenois et de Louisse Couilliard","Le couple est nommé en entier.",[b(650,745,1170,713,12)]),
  ('parrain','temoin','Le parrain',"le parain Louis Champenois","C’est ce qui le rattache à la famille de Marin.",[b(735,762,960,749,11)])],
 ["{date|Le 18 avril 1651} {enfant|a été baptisé Louis, fils de} {parents|Charles Champenois et de Louise Couillard}, le père et la mère, {parrain|le parrain Louis Champenois}, la marraine […] le Coulte."],
 lieu='Dhuisy (Seine-et-Marne)',date='1651',apports=[['Nouveau',"Un frère de Jeanne."],['Probable',"Charles serait le frère du Louis baptisé en 1633."]])

P('champenois-deces-1691','champenois-deces-1691-dhuisy',"Dhuisy, 1691 : la mort de Charles",[140,5,695,70],
 "Charles Champenois meurt à Dhuisy le 19 novembre 1691. On l’enterre le lendemain. Le prêtre lui donne environ soixante ans.",
 [('date','lieu','La date',"Le lundy 19me novembre 1691 est décédé","Un lundi.",[b(152,28,450,23,9)]),
  ('mort','epoux','Le défunt',"Charles Champenois","",[b(455,23,572,21,9)]),
  ('age','epoux','Son âge',"aagé de soixante ans ou environ","S’il est né en 1622, il en avait 69 : ces âges sont souvent approximatifs.",[b(576,21,680,19,9),b(152,45,262,43,9)]),
  ('inhume','lieu','L’enterrement',"inhumé le mardy 20me … dans le cimetière de St Nicolas de Dhuisy","",[b(300,43,684,36,9),b(149,62,400,57,9)])],
 ["{date|Le lundi 19 novembre 1691 est décédé} {mort|Charles Champenois}, {age|âgé de soixante ans ou environ}, et a été {inhume|inhumé le mardi 20 du même mois dans le cimetière de Saint-Nicolas de Dhuisy}, par moi prêtre curé soussigné."],
 lieu='Dhuisy (Seine-et-Marne)',date='1691',apports=[['Nouveau',"La mort du père de Jeanne."]])

P('noel-bapteme-1677','noel-bapteme-1677-vendrest',"Vendrest, 1677 : Madeleine, fille de Vincent Noël",[665,378,1070,462],
 "Madeleine Noël, qui épousera Pierre Maillard en 1703, est baptisée à Vendrest le 25 juillet 1677. La feuille volante est posée sur le registre de 1679.",
 [('date','lieu','La date',"Le 25 juillet","L’année est celle du cahier, certifié par le curé en janvier 1678.",[b(672,391,786,392,10)]),
  ('enfant','epoux','L’enfant',"nommée Magdelaine","",[b(668,408,860,411,10)]),
  ('parrains','temoin','Parrain et marraine',"par Julien Glay et Marie Lourdelet","",[b(862,411,1028,413,10),b(668,428,838,431,10)]),
  ('parents','parent','Ses parents',"fille de Vincent Noël et de Catherine Lavoisier","Le prêtre avait d’abord écrit Lourdelet, puis il l’a barré.",[b(842,431,1062,436,10),b(668,447,786,449,10),b(972,455,1064,458,10)])],
 ["{date|Le 25 juillet} est née et a été baptisée et {enfant|nommée Madeleine} {parrains|par Julien Glay et Marie Lourdelet}, {parents|fille de Vincent Noël et de Catherine Lavoisier}."],
 lieu='Vendrest (Seine-et-Marne)',date='1677',apports=[['Nouveau',"La naissance de Madeleine et le nom de sa mère."]])

P('noel-mariage-1661','noel-mariage-1661-vendrest',"Vendrest, 1661 : Vincent et Catherine",[495,600,838,648],
 "Le 15 octobre 1661, Vincent Noël épouse Catherine Lavoisier à Vendrest. L’acte tient en trois lignes et ne nomme pas leurs parents.",
 [('date','lieu','La date',"Le quinzième octobre 1661","",[b(562,612,730,614,8)]),
  ('epoux','epoux','Le marié',"Vincent Noël","",[b(500,626,592,627,8)]),
  ('epouse','epoux','La mariée',"Catherine Lavoisier","",[b(594,627,712,629,8)]),
  ('paroisse','lieu','La paroisse',"tous deux de la paroisse","",[b(714,629,832,631,8),b(500,640,560,640,7)])],
 ["{date|Le quinzième octobre 1661} a été célébré le mariage de {epoux|Vincent Noël} et de {epouse|Catherine Lavoisier}, {paroisse|tous deux de la paroisse dudit lieu}."],
 lieu='Vendrest (Seine-et-Marne)',date='1661',apports=[['Nouveau',"Le mariage des parents de Madeleine."]])

P('noel-bapteme-1635','noel-bapteme-1635-vendrest',"Vendrest, 1635 : la naissance de Vincent",[172,682,628,748],
 "Vincent Noël est baptisé à Vendrest en août 1635, dix mois après le mariage de ses parents.",
 [('date','lieu','La date',"Le onzième","Le mois d’août est écrit en tête de colonne.",[b(178,701,236,699,9)]),
  ('enfant','epoux','L’enfant',"fut baptisé Vincent, fils","",[b(245,699,455,694,9)]),
  ('parents','parent','Ses parents',"de François Noël et de Marie Morin","",[b(470,694,620,690,9),b(214,722,305,720,9)]),
  ('parrains','temoin','Parrain et marraine',"le parrain Vincent …, la marraine Marie …","Les noms de famille se lisent mal.",[b(308,720,620,714,9),b(224,737,350,735,8)])],
 ["{date|Le onzième} {enfant|fut baptisé Vincent, fils} {parents|de François Noël et de Marie Morin}, {parrains|le parrain Vincent […], la marraine Marie […]}."],
 lieu='Vendrest (Seine-et-Marne)',date='1635',apports=[['Nouveau',"Les parents de Vincent."]])

P('noel-mariage-1634','noel-mariage-1634-vendrest',"Vendrest, 1634 : François et Marie",[678,276,1080,320],
 "François Noël épouse Marie Morin à Vendrest en octobre 1634. C’est le plus ancien mariage lu dans cette branche.",
 [('date','lieu','La date',"Le … octobre 1634","Le jour se lit mal.",[b(682,288,802,290,8)]),
  ('epoux','epoux','Le marié',"François Noël","",[b(692,304,802,306,8)]),
  ('epouse','epoux','La mariée',"avec Marie Morin","",[b(809,307,918,309,8)]),
  ('temoins','temoin','Les témoins',"présents tous leurs parents","Aucun n’est nommé.",[b(921,309,1076,312,8)])],
 ["{date|Le […] octobre 1634} fut administré le sacrement de mariage à {epoux|François Noël} {epouse|avec Marie Morin}, {temoins|présents tous leurs parents}."],
 lieu='Vendrest (Seine-et-Marne)',date='1634',apports=[['Nouveau',"Une génération de plus."]])

P('noel-deces-1679','noel-deces-1679-vendrest',"Vendrest, mars 1679 : une mort et un baptême",[260,305,665,548],
 "Catherine Lavoisier meurt le 25 mars 1679, à quarante ans environ. Son fils Simon est baptisé le lendemain.",
 [('date','lieu','La date',"le même jour","C’est le 25 mars, date de l’acte qui précède.",[b(266,320,420,323,10)]),
  ('mort','epoux','La défunte',"inhumée au cimetière, Catherine Lavoisier","",[b(266,345,640,354,11),b(266,369,360,371,10)]),
  ('age','epoux','Son âge et son mari',"âgée de quarante ans, femme de Vincent Noël","",[b(364,371,655,380,11),b(266,395,400,398,10)]),
  ('simon','temoin','Le lendemain',"le 26 mars a été baptisé Simon","",[b(266,446,655,457,11),b(266,474,330,475,10)]),
  ('parents','parent','Ses parents',"fils dudit Vincent Noël et de ladite femme Catherine Lavoisier","",[b(366,505,655,514,11),b(266,529,645,540,11)])],
 ["{date|Le même jour} est décédée et a été {mort|inhumée au cimetière Catherine Lavoisier}, {age|âgée de quarante ans, femme de Vincent Noël} […]","{simon|Le 26 mars a été baptisé et nommé Simon} […] {parents|fils dudit Vincent Noël et de ladite femme Catherine Lavoisier}."],
 lieu='Vendrest (Seine-et-Marne)',date='1679',apports=[['Nouveau',"La mort de la mère de Madeleine, qui a un an et demi."]])

P('noel-deces-francois-1679','noel-deces-francois-1679-vendrest',"Vendrest, 1679 : la mort de François",[665,498,1040,590],
 "François Noël meurt le 20 mars 1679, cinq jours avant sa belle-fille Catherine. Ses fils Vincent et Antoine sont là.",
 [('date','lieu','La date',"Le 20 mars","",[b(668,512,790,512,10)]),
  ('mort','epoux','Le défunt',"François Noël","",[b(755,533,882,532,10)]),
  ('age','epoux','Son âge',"âgé de soixante-dix ans","",[b(940,531,1030,529,10),b(676,557,790,556,10)]),
  ('fils','parent','Ses fils',"ses garçons Vincent et Antoine Noël","",[b(842,556,1025,555,10),b(676,578,1030,576,9)])],
 ["{date|Le 20 mars} est décédé et a été inhumé au cimetière {mort|François Noël}, qui fut marié, {age|âgé de soixante-dix ans}, en présence de {fils|ses garçons Vincent et Antoine Noël} et du clerc."],
 lieu='Vendrest (Seine-et-Marne)',date='1679',apports=[['Nouveau',"La mort du grand-père de Madeleine."]])

P('noel-mariage-1679','noel-mariage-1679-germigny',"Germigny, 1679 : Vincent se remarie",[700,95,1130,320],
 "Huit mois après la mort de Catherine, Vincent Noël, laboureur à Vendrest, épouse Marie Poncet, vingt-cinq ans. Pierre Lavoisier signe parmi les parents.",
 [('date','lieu','La date',"Le septième de novembre 1679","",[b(738,107,1126,113,9)]),
  ('epoux','epoux','Le marié',"Vincent Noël, laboureur à Vendrest, quarante ans","En réalité quarante-quatre d’après son baptême.",[b(712,127,1124,130,9),b(712,146,826,147,9)]),
  ('epouse','epoux','La mariée',"et Marie Poncet, vingt-cinq ans","",[b(860,147,1112,148,9),b(712,163,830,163,9)]),
  ('temoins','temoin','Les témoins',"Antoine Noël, Pierre Lavoisier, Antoine et Jean Poncet, Jacques Plisson","Tous parents, sans autre précision.",[b(822,182,1124,184,9),b(712,201,1120,203,9),b(712,221,1124,223,9)])],
 ["{date|Le septième de novembre 1679} ont été mariés {epoux|Vincent Noël, laboureur demeurant à Vendrest, âgé de quarante ans}, {epouse|et Marie Poncet, âgée de vingt-cinq ans}, en présence d’{temoins|Antoine Noël, de Pierre Lavoisier, d’Antoine Poncet, Jean Poncet et Jacques Plisson, tous parents de part et d’autre}."],
 lieu='Germigny-sous-Coulombs (Seine-et-Marne)',date='1679',apports=[['À vérifier',"Pierre Lavoisier est peut-être le père de Catherine. L’acte ne le dit pas."]])

P('noel-deces-1709','noel-deces-1709-dhuisy',"Dhuisy, 1709 : les fils de Vincent",[105,765,650,872],
 "Vincent Noël est enterré à Dhuisy le 18 septembre 1709. Jean, Roch, Simon et François signent.",
 [('date','lieu','La date',"Ce 18 septembre 1709","",[b(112,791,400,781,10)]),
  ('mort','epoux','Le défunt',"Vincent Noël","",[b(112,815,262,809,10)]),
  ('age','epoux','Son âge',"âgé de 78 ans ou environ","Son baptême lui en donne 74.",[b(266,809,450,801,10)]),
  ('fils','parent','Ses fils',"Jean, Roch, Simon et François Noël","",[b(465,801,640,792,10),b(128,845,640,813,11)]),
  ('sign','temoin','Les signatures',"Jean Noël, Roch Noël, François Noël","",[b(215,862,590,838,11),b(420,858,580,852,9)])],
 ["{date|Ce 18 septembre 1709} a été inhumé dans le cimetière {mort|Vincent Noël}, {age|âgé de 78 ans ou environ}, en présence de {fils|Jean, Roch, Simon et François Noël, ses fils}, qui ont signé : {sign|Jean Noël, Roch Noël, François Noël}."],
 lieu='Dhuisy (Seine-et-Marne)',date='1709',apports=[['Nouveau',"Trois frères ou demi-frères de plus pour Madeleine."]])

P('girault-mariage-1701','girault-mariage-1701-dhuisy',"Dhuisy, 1701 : Michel et Marie",[160,272,675,398],
 "Le 27 novembre 1701, Michel Girault épouse Marie Poupart. Chacun vient avec sa mère et un frère.",
 [('date','lieu','La date',"Ce 27 novembre 1701","",[b(170,296,420,289,10)]),
  ('epoux','epoux','Le marié',"Michel Girault, assisté de sa mère","La mère n’est pas nommée.",[b(172,323,475,311,11)]),
  ('frere','temoin','Son frère',"Lambert Girault, son frère","",[b(482,311,670,303,11),b(172,349,232,346,10)]),
  ('epouse','epoux','La mariée',"et Marie Poupart, assistée de sa mère","",[b(236,345,500,333,11)]),
  ('famille','temoin','Sa famille',"Louis Poupart son frère et son parrain","",[b(505,333,670,321,11),b(172,370,505,354,11)]),
  ('sign','temoin','Les signatures',"Lambert Girault, Louis Poupart","",[b(340,378,668,358,12)])],
 ["{date|Ce 27 novembre 1701} ont été conjoints par lien de mariage {epoux|Michel Girault, assisté de sa mère}, {frere|Lambert Girault son frère}, {epouse|et Marie Poupart, assistée de sa mère}, {famille|Louis Poupart son frère et Michel […] son parrain}, qui ont signé : {sign|Lambert Girault, Louis Poupart}."],
 lieu='Dhuisy (Seine-et-Marne)',date='1701',apports=[['Nouveau',"La date du mariage."]])

P('girault-deces-1708','girault-deces-1708-dhuisy',"Dhuisy, 1708 : la veuve de Pierre Girault",[685,205,1230,462],
 "Marie Cornet est enterrée le 17 janvier 1708. Ses fils Lambert et Michel sont là : c’est l’acte qui prouve la filiation de Michel.",
 [('date','lieu','La date',"Ce 17 janvier 1708","",[b(718,226,1016,219,13)]),
  ('mort','epoux','La défunte',"à Dhuisy, Marie Cornet","",[b(690,300,915,290,14)]),
  ('veuve','parent','Son mari',"veuve de défunt Pierre Girault","",[b(920,290,1205,278,14),b(730,342,866,336,14)]),
  ('age','epoux','Son âge',"âgée de soixante et quinze ans environ","Un arbre en ligne dit 81.",[b(870,336,1205,318,15),b(700,378,880,369,14)]),
  ('fils','parent','Ses fils',"Lambert et Michel Girault, ses enfants","",[b(968,364,1200,348,14),b(728,410,1016,396,14)])],
 ["{date|Ce 17 janvier 1708} a été inhumée dans le cimetière de {mort|Dhuisy Marie Cornet}, {veuve|veuve de défunt Pierre Girault}, {age|âgée de soixante et quinze ans ou environ}, en présence de {fils|Lambert et Michel Girault, ses enfants}, témoins qui ont signé."],
 lieu='Dhuisy (Seine-et-Marne)',date='1708',apports=[['Nouveau',"Les parents de Michel."]])

P('girault-deces-1677','girault-deces-1677-dhuisy',"Dhuisy, 1677 : la mort de Pierre Girault",[622,405,1142,565],
 "Pierre Girault, manouvrier, est enterré à Dhuisy le 15 février 1677. Son fils Michel est encore un petit enfant.",
 [('date','lieu','La date',"le quinzième jour de février 1677","",[b(635,415,1128,423,12),b(632,434,1128,437,11)]),
  ('mort','epoux','Le défunt',"le corps de Pierre Girault","",[b(722,507,1052,502,12)]),
  ('metier','epoux','Son métier',"manouvrier","",[b(1055,502,1136,500,11)]),
  ('age','epoux','Son âge',"âgé de quarante ans ou environ","",[b(632,544,948,537,13)])],
 ["Aujourd’hui {date|quinzième jour du mois de février mil six cent septante-sept} a été décédé et inhumé dans le cimetière de l’église Saint-Nicolas de Dhuisy {mort|le corps de Pierre Girault}, {metier|manouvrier}, {age|âgé de quarante ans ou environ}."],
 lieu='Dhuisy (Seine-et-Marne)',date='1677',apports=[['Nouveau',"La mort du père de Michel."]])

P('droux-mariage-1718','droux-mariage-1718-arcy',"Arcy, 1718 : les parents de Marguerite",[315,580,1320,1470],
 "Le 15 février 1718, à Arcy-Sainte-Restitue, Pierre Droux épouse Marie Deshureaux. Lui vient d’Augy, près de Braine, et travaille chez les laboureurs. L’acte nomme leurs quatre parents.",
 [('date','lieu','La date',"quinzié de fevrier mil sept cent dix huit","",[b(470,1340,1220,1340,17)]),
  ('pierre','epoux','Le marié',"Pierre Drou né au village d’Augis lez Braine","Il a environ trente-cinq ans.",[b(865,852,1245,848,16),b(470,884,800,884,16)]),
  ('metier','temoin','Son travail',"au service des laboureurs, et nottament chez le sieur Pottier a Servenay","",[b(470,918,1300,912,16),b(470,950,865,948,16)]),
  ('parents','parent','Ses parents',"fils des deffunt Pierre Drou, et Jeanne Mouzin sa femme","Ils vivaient à Augy.",[b(900,981,1250,978,16),b(470,1014,900,1012,16)]),
  ('marie','epoux','La mariée',"Marie Deshureaux","",[b(672,1079,935,1077,16)]),
  ('beaux','parent','Ses parents à elle',"fille de deffunt Remi Deshureaux […] et de Madeleine Chayere","Son père est enterré à Arcy, sa mère est présente.",[b(940,1077,1250,1076,16),b(470,1113,1285,1110,16),b(470,1146,600,1146,16)]),
  ('hameau','lieu','Le hameau',"habitante de Servenay hameau de notre Paroisse","",[b(610,1146,1275,1143,16)])],
 ["[…] avoir conjoint en mariage {pierre|Pierre Drou né au village d’Augis lez Braine} et demeurant depuis plusieurs années en notre paroisse {metier|au service des laboureurs, et notamment chez le sieur Pottier à Servenay}, et depuis la Saint-Martin en la paroisse de Maast, ledit conjoint {parents|fils des défunts Pierre Drou et Jeanne Mouzin sa femme}, âgé d’environ trente cinq ans, d’une part,",
  "et de l’autre part {marie|Marie Deshureaux}, {beaux|fille de défunt Remi Deshureaux, inhumé au cimetière de notre paroisse, et de Madeleine Chayere sa femme}, {hameau|habitante de Servenay, hameau de notre paroisse} […]. Aujourd’hui {date|quinzième de février mil sept cent dix huit}."],
 lieu='Arcy-Sainte-Restitue (Aisne)',date='1718',apports=[['Prouvé',"Les parents de Pierre et de Marie."],['Nouveau',"Pierre est né à Augy, pas à Arcy."]])

P('droux-bapteme-1741','droux-bapteme-1741-arcy',"Arcy, 1741 : la naissance de Marguerite",[1185,775,2070,1075],
 "Pierre Droux et Marie Deshureaux font baptiser une fille à Arcy le 15 octobre 1741. Elle s’appelle Anne Marguerite. En 1767, son acte de mariage dit seulement Marguerite, et lui donne vingt-six ans.",
 [('date','lieu','La date',"ce quinze octobre mil sept cent quarante et un","Elle est née la veille.",[b(1300,937,2000,914,15)]),
  ('enfant','epoux','L’enfant',"Anne Marguerite née hier","",[b(1315,800,1740,806,15)]),
  ('parents','parent','Ses parents',"fille de Pierre Droux […] et de Marie Deshureaux sa femme","",[b(1760,808,1990,820,15),b(1300,845,1500,842,15),b(1300,879,2030,866,15)]),
  ('metier','temoin','Le métier et le hameau',"man-ouvrier demeurant à Servenay","Manouvrier : il loue ses bras à la journée.",[b(1505,842,2030,838,15)])],
 ["{enfant|Anne Marguerite née hier}, {parents|fille de Pierre Droux} {metier|manouvrier demeurant à Servenay}, hameau de cette paroisse, {parents|et de Marie Deshureaux sa femme}, a été baptisée par moi vicaire d’Arcy soussigné {date|ce quinze octobre mil sept cent quarante et un}."],
 lieu='Arcy-Sainte-Restitue (Aisne)',date='1741',apports=[['Nouveau',"La naissance de Marguerite."],['Recoupé',"Le couple du mariage de 1718 est bien celui de ses parents."]])

P('droux-deces-1747','droux-deces-1747-arcy',"Arcy, 1747 : la mort de Pierre",[1180,270,2100,800],
 "Pierre Droux est enterré à Arcy le 15 avril 1747. Sa femme fait sa marque, son fils Pierre signe.",
 [('date','lieu','La date',"Le samedy quinzieme du mois d’avril","",[b(1320,323,1870,305,16)]),
  ('pierre','epoux','Le défunt',"Pierre droux habitant de Servenay","",[b(1870,305,2060,298,16),b(1320,356,1640,349,16)]),
  ('age','parent','Son âge',"agé d’environ soixante et huit ans","L’acte de 1718 le faisait plus jeune de quelques années.",[b(1645,349,2060,336,16),b(1320,390,1380,389,16)]),
  ('famille','temoin','Les présents',"Marie deshuriaux sa femme, Pierre droux son fils, Louis Le Cler son gendre","Une autre fille est donc déjà mariée.",[b(1320,485,2030,462,16),b(1320,520,2030,500,16),b(1320,555,1620,548,16)])],
 ["{date|Le samedi quinzième du mois d’avril} {pierre|Pierre Droux habitant de Servenay}, {age|âgé d’environ soixante et huit ans}, est décédé […], en présence de {famille|Marie Deshuriaux sa femme, de Pierre Droux son fils, de Louis Le Cler son gendre} et de Pierre Doigt son voisin."],
 lieu='Arcy-Sainte-Restitue (Aisne)',date='1747',apports=[['Lu',"La date, l’âge et les présents."]])

P('droux-bapteme-1681','droux-bapteme-1681-augy',"Augy, 1681 : le baptême de Pierre",[20,615,900,905],
 "Pierre Droux est baptisé à Augy, près de Braine, le 20 juillet 1681. Il est le fils de Pierre Droux et de Jeanne Mouzin.",
 [('date','lieu','La date',"le 20eme de Juillet","L’année 1681 est donnée par les actes voisins.",[b(210,672,500,674,19)]),
  ('pierre','epoux','L’enfant',"a esté baptisé pierre Drouet","",[b(505,674,845,678,19),b(135,724,252,725,19)]),
  ('parents','parent','Ses parents',"fils de pierre et de Jeanne Mousain sa mere","Mousain : c’est Mouzin.",[b(255,725,855,730,19)]),
  ('paroisse','lieu','La paroisse',"tous deux de la paroisse daugy","",[b(135,775,595,788,19)]),
  ('parrains','temoin','Parrain et marraine',"pierre Drouet, et marie soié","",[b(260,827,670,835,19)])],
 ["{date|Le 20e de juillet} {pierre|a été baptisé Pierre Drouet}, {parents|fils de Pierre et de Jeanne Mousain sa mère}, {paroisse|tous deux de la paroisse d’Augy}. Le parrain et la marraine, {parrains|Pierre Drouet et Marie Soié}, ont signé avec moi."],
 lieu='Augy (Aisne)',date='1681',apports=[['Nouveau',"La date et le lieu de naissance de Pierre."],['Prouvé',"Il est bien le fils de Pierre Droux et de Jeanne Mouzin."]])

P('lavoisier-bapteme-1641','lavoisier-bapteme-1641-trocy',"Trocy, 1641 : le baptême de Catherine",[170,405,620,510],
 "Catherine, fille de Pierre Lavoisier et de Jeanne Collinet, est baptisée à Trocy-en-Multien le 18 juin 1641. C’est très probablement la femme de Vincent Noël.",
 [('date','lieu','La date',"Le 18 de juin","L’année 1641 est en tête de page.",[b(236,442,357,436,9)]),
  ('enfant','epoux','L’enfant',"a esté baptizé Catherine fille","",[b(357,436,603,428,9)]),
  ('parents','parent','Ses parents',"de Pierre Lavasie et Jeanne Collinet","Les mots barrés ensuite sont une erreur du curé.",[b(250,461,477,450,9)]),
  ('parrains','temoin','Parrain et marraine',"Jacques Collinet et Jeanne Nicolas","",[b(250,484,603,467,9),b(248,495,292,492,8)])],
 ["{date|Le 18e de juin} {enfant|a été baptisé Catherine fille} de {parents|Pierre Lavasie et Jeanne Collinet}. {parrains|Le parrain Jacques Collinet et la marraine Jeanne Nicolas.}"],
 lieu='Trocy-en-Multien (Seine-et-Marne)',date='1641',apports=[['Probable',"Les parents de Catherine. Son mariage de 1661 ne les nomme pas."]])

P('girault-deces-1753','girault-deces-1753-montreuil',"Montreuil, 1753 : la mort de Michel Girault",[20,985,1090,1380],
 "Michel Girault meurt à Montreuil-aux-Lions le 24 janvier 1753, à environ 78 ans, chez son gendre. Il était bûcheron à Dhuisy.",
 [('date','lieu','La date',"le vingt quatre janvier est décédé","En 1753.",[b(45,1034,1060,1004,18)]),
  ('mort','epoux','Le défunt',"Michel Girault","",[b(80,1086,318,1076,18)]),
  ('age','epoux','Son âge',"âgé de soixante dix huit ans ou environ","Il serait donc né vers 1675.",[b(318,1076,1045,1048,18)]),
  ('gendre','parent','Chez son gendre',"Denis Gérard habitant en cette paroisse son gendre","",[b(70,1142,1030,1100,18)]),
  ('metier','lieu','Son métier',"bûcheron demeurant à Dhuisy diocèse de Meaux","",[b(48,1207,1030,1152,18)]),
  ('femme','parent','Sa femme',"il avait été marié à Marie Poupart","",[b(228,1236,700,1214,18)]),
  ('temoins','temoin','Les témoins',"François Noël, Jean Girault, Nicolas Girault","Avec le curé.",[b(140,1318,975,1300,26),b(140,1358,640,1345,20)])],
 ["L’an 1753 {date|le vingt-quatre janvier est décédé} {mort|Michel Girault}, {age|âgé de soixante-dix-huit ans ou environ}, chez {gendre|Denis Gérard, habitant en cette paroisse, son gendre}, en son vivant {metier|bûcheron demeurant à Dhuisy, diocèse de Meaux}. {femme|Il avait été marié à Marie Poupart.} Le lendemain il a été inhumé en présence des soussignés : {temoins|François Noël, Jean Girault, Nicolas Girault}."],
 lieu='Montreuil-aux-Lions (Aisne)',date='1753',apports=[['Nouveau',"La date et le lieu de sa mort."],['Prouvé',"Il est bien le mari de Marie Poupart."]])

P('champenois-bapteme-1661','champenois-bapteme-1661-dhuisy',"Dhuisy, 1661 : le baptême de Marie",[620,540,1115,650],
 "Marie, fille de Charles Champenois et de Louise Couillard, est baptisée à Dhuisy le 5 avril 1661. On ne la connaissait pas.",
 [('date','lieu','La date',"Le cinquième avril 1661","",[b(670,580,853,571,10)]),
  ('enfant','epoux','L’enfant',"a esté baptisée Marie","",[b(870,571,1080,559,10)]),
  ('parents','parent','Ses parents',"née du mariage de Charles Champenois et de Louise Couillard","",[b(668,603,1070,583,10),b(667,629,790,630,10)])],
 ["{date|Le cinquième avril 1661} {enfant|a été baptisée Marie}, {parents|née du mariage de Charles Champenois et de Louise Couillard}."],
 lieu='Dhuisy (Seine-et-Marne)',date='1661',apports=[['Nouveau',"Une sœur de Jeanne."]])
