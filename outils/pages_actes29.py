"""Actes reçus des mairies le 29/12 : naissances de Georgette (1917) et Lucie (1919) Desjardins, mariage Hardy x Desjardins (1947)."""
from pieces import d
P='/mnt/project-files/site/pieces/actes29/'

def F(id,f,titre,date,lieu,qui,taille,resume,passages,apports,source):
    W,H=taille
    d(id,P+f,titre,date,lieu,qui,[0,0,W,H],resume,[(f'p{i}',)+p[-5:] for i,p in enumerate(passages)],
      ['{p%d|%s}'%(i,p[-3]) for i,p in enumerate(passages)],source,apports=apports)

NAN='Mairie de Nanteuil-sur-Marne, copie reçue le 29 décembre 2026'
F('naissance-georgette-desjardins-1917','Naissance-Georgette-Desjardins-1917-Nanteuil-sur-Marne.jpg',"Georgette, née en pleine guerre",'7 décembre 1917','Nanteuil-sur-Marne','georgetted georges telle',(1524,1250),
 "L'acte n° 16 de Nanteuil. Georges est mobilisé, et il déclare pourtant lui-même sa fille. La marge donne la suite de sa vie.",
 [('date','epoux','La naissance',"Le sept décembre mil neuf cent dix sept, quatre heures du matin, est née à Nanteuil sur Marne, Georgette Desjardins","",[[455,170,1345,340]]),
  ('parent','Le père',"André Georges Desjardins, trente deux ans, manouvrier, mobilisé","L'acte inverse ses prénoms. Il est soldat.",[[455,340,1345,455]]),
  ('parent','La mère',"Marie Philomène Telle, trente et un ans, journalière, son épouse","",[[455,405,1345,520]]),
  ('temoin','Les témoins',"Albert Jules Clovis Lecointre, employé au chemin de fer de l'Est, et Auguste Boulangier, ouvrier agricole","",[[450,715,1345,865]]),
  ('lieu','Son mariage',"A contracté mariage en la mairie de Brasles (Aisne) le 29 avril 1939 avec Motté Jean Louis Alexandre","Ajouté en marge.",[[35,355,440,620]]),
  ('date','Sa mort',"Décédée à Château-Thierry (Aisne) le 17 avril 1989","",[[35,810,440,960]])],
 [['Prouvé',"Georgette est la fille de Georges Desjardins et de Marie Philomène Telle."],['Lu',"Son mariage avec Jean Motté, en 1939."]],NAN)

F('naissance-lucie-desjardins-1919','Naissance-Lucie-Desjardins-1919-Nanteuil-sur-Marne.jpg',"Lucie, et les quatre lignes de sa vie",'13 septembre 1919','Nanteuil-sur-Marne','lucied georges telle',(1524,1418),
 "L'acte n° 20 de Nanteuil. La marge s'est remplie pendant cent ans : deux mariages, un divorce, et sa mort en 2019, écrite sur une page à la fin du registre.",
 [('date','epoux','La naissance',"Le treize septembre mil neuf cent dix neuf, dix heures du soir, est né à Nanteuil sur Marne Lucie Desjardins","",[[405,50,1340,160]]),
  ('parent','Les parents',"Georges Gaston André Desjardins, trente trois ans, manouvrier, et Marie Philomène Telle, trente deux ans, sans profession","",[[405,165,1395,345]]),
  ('temoin','Les témoins',"Gustave Adrien Lemistre et Albert Jules Clovis Lecointre, employés de chemin de fer","Lecointre était déjà là pour Georgette.",[[405,540,1395,730]]),
  ('lieu','Premier mariage',"A contracté mariage à Château-Thierry le 10 octobre 1936 avec Jean René Bellier","Elle vient d'avoir 17 ans.",[[35,540,400,775]]),
  ('date','Le divorce',"Mariage dissous par jugement de divorce rendu le 31 mai 1946 par le tribunal civil de Château-Thierry","",[[35,850,570,975]]),
  ('doute','Second mariage',"Par acte en date du 29 septembre 1948, à Malataverne (Drôme), a contracté mariage avec…","Le nom du mari est sur la ligne coupée. C'est très probablement Roger Cabanel, que l'acte de décès de sa mère dit son gendre.",[[35,1000,690,1062]]),
  ('date','Sa mort',"Décédée à Béziers (Hérault) le 14 janvier 2019","Elle avait 99 ans.",[[415,1165,1455,1300]])],
 [['Prouvé',"Lucie est la fille de Georges Desjardins et de Marie Philomène Telle."],['Lu',"Ses deux mariages, son divorce et sa mort."]],NAN)

def z(x0,y0,x1,y1): return [int(x0*1.053),int(y0*1.053),int(x1*1.053),int(y1*1.053)]
F('mariage-hardy-desjardins-1947','Mariage-Hardy-Desjardins-1947-Saint-Etienne.jpg',"Saint-Étienne, 1947 : André et Yvette se marient",'1er avril 1947','Saint-Étienne','hardya yvette telle maurice',(2106,860),
 "L'acte n° 372, à 16 h 15. André et Yvette habitent à la même adresse. L'acte dit aussi où vit alors la mère d'Yvette.",
 [('date','date','La date',"Le premier avril mil neuf cent quarante-sept, seize heures quinze minutes","",[z(420,75,1940,115)]),
  ('epoux','André',"André Henri Hardy, monteur, né à Château-Thierry, vingt-sept ans, domicilié à Saint-Étienne, rue d'Arcole, 12","Son père et sa mère sont morts.",[z(420,140,1965,250)]),
  ('epoux','Yvette',"Yvette Desjardins, employée, née à Celles-sur-Aisne, vingt-quatre ans, domiciliée à Saint-Étienne, rue d'Arcole, 12","",[z(420,222,1965,298)]),
  ('lieu','La rue Carnot',"Marie Philomène Telle, sa veuve, femme de ménage, domiciliée à Château-Thierry, rue Carnot, 46","La mère d'Yvette habite au 46.",[z(420,300,1940,353)]),
  ('parent','Le premier mariage',"Divorcée de Maurice Marcel Lepreux","",[z(420,355,1640,380)]),
  ('temoin','Les témoins',"Adrien Devillière, transporteur, et Philomène Grange épouse Marmeys, employée aux hospices","",[z(420,530,1940,635)])],
 [['Lu',"L'acte entier, l'adresse d'André et d'Yvette, et le métier de monteur d'André."]],'Mairie de Saint-Étienne, copie intégrale délivrée le 29 décembre 2026')

def y(x0,y0,x1,y1): return [int(v*1241/1075) for v in (x0,y0,x1,y1)]
P='/mnt/project-files/site/pieces/actes30/'
F('deces-telle-1992','Deces-Marie-Philomene-Telle-1992-Portiragnes.jpg',"1992 : Marie Philomène meurt à 105 ans",'1er décembre 1992','Portiragnes','telle lucied cabanel georges mltelle',(1241,1754),
 "L'acte écrit à la main à la mairie de Portiragnes. Il dit où elle vivait à la fin, et qui est venu la déclarer.",
 [('date','La date',"Le premier décembre mil neuf cent quatre vingt douze à onze heures","",[y(320,65,945,200)]),
  ('lieu','Chez sa fille',"est décédée chez sa fille 23, Chemin de la Procession à Portiragnes","L'acte ne donne pas le prénom de sa fille.",[y(320,165,945,295)]),
  ('epoux','Marie Philomène',"Marie, Philomène Telle, retraitée, née le trente mai mil huit cent quatre vingt sept à Ham (Somme)","",[y(320,255,945,440)]),
  ('parent','Sa famille',"veuve de Georges, Gaston Desjardins, fille de Marie Louise Philomène Telle","Aucun père n'est nommé.",[y(320,405,945,555)]),
  ('temoin','Le déclarant',"de son beau-fils Roger Cabanel, retraité, soixante sept ans","« Beau-fils » veut ici dire gendre. Cabanel est le nom du restaurant de Lucie.",[y(320,778,945,885)])],
 [['Lu',"L'heure, le lieu et le nom du gendre."],['Déduit',"La fille chez qui elle vit est très probablement Lucie."]],'Mairie de Portiragnes, copie reçue le 29 décembre 2026')

def w(x0,y0,x1,y1): return [x0,y0,x1,y1]
P='/mnt/project-files/site/pieces/actes31/'
F('naissance-robert-auvity-1921','Naissance-Pierre-Robert-Auvity-1921-Genouillac.jpg',"Robert, né à Pommeroux",'3 juin 1921','Genouillac','robertav victor ernestine pierref68 sbigouret',(1773,1245),
 "L'acte n° 18 de Genouillac. Il prouve que Robert est le fils de Victor et d'Ernestine, et la marge résume la suite de sa vie.",
 [('date','La naissance',"Le trois juin mil neuf cent vingt-et-un, huit heures, est né à Pommeroux Pierre Robert Auvity","",[w(630,365,1485,440)]),
  ('parent','Les parents',"Victor Marius Auvity, vingt sept ans, et Angèle Ernestine Floquet, vingt ans, tous deux cultivateurs","Ils habitent Pommeroux, un village de Genouillac.",[w(630,440,1490,550)]),
  ('temoin','Les témoins',"Pierre Floquet, cinquante deux ans, cultivateur à Chereix, et Lucien Aumaréchal, maréchal-ferrant","Pierre Floquet est le père d'Ernestine.",[w(640,695,1485,820)]),
  ('lieu','Son mariage',"Marié le 11 décembre 1943 à Saint-Dizier-les-Domaines avec Suzanne Renée Bigouret","Ajouté en marge. Le nom se lit aussi « Bigauret » ; l'Insee écrit Bigouret.",[w(145,750,610,860)]),
  ('date','Sa mort',"Décédé le 30 janvier 2014 à Bonnat","",[w(145,860,610,925)])],
 [['Prouvé',"Robert est le fils de Victor Auvity et d'Ernestine Floquet, donc le frère de Camille Roger."],['Lu',"Son mariage de 1943."]],'Mairie de Genouillac, photocopie certifiée du 28 décembre 2026')
