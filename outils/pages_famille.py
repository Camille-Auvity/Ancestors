"""Papiers de famille d'Auguste Velay (28/12). Coordonnées lues sur l'image réduite à 1600 px de haut : k les ramène à l'image."""
from PIL import Image
from pieces import d
P='/mnt/project-files/site/pieces/famille/'
SOURCE='Papier gardé dans la famille'

def F(id,fichier,titre,date,lieu,resume,passages,apports,qui='auguste',source=SOURCE):
    w,h=Image.open(P+fichier).size;k=h/1600
    d(id,P+fichier,titre,date,lieu,qui,[0,0,int(w/k),1600],resume,[(f'p{i}',)+p for i,p in enumerate(passages)],
      ['{p%d|%s}'%(i,p[2]) for i,p in enumerate(passages)],source,'',k,[],apports)

F('plm-1937-reintegration','PLM-1937-reintegration-Auguste-Velay.jpg',"Paris, 1937 : le chemin de fer accepte de le reprendre",'23 janvier 1937','Paris',
 "La lettre du PLM à Auguste, qui habite alors 62, chemin de la Trillade, à Avignon. Elle dit quand et pourquoi il a perdu sa place.",
 [('date','La date',"Paris, le 23 janvier 1937","",[[695,88,1025,132]]),
  ('parent','Sa demande',"Par lettre du 28 juin dernier, vous avez demandé à être réintégré dans les fonctions que vous occupiez au Réseau P.L.M. au mois de mai 1920.","Il écrit donc en juin 1936.",[[320,478,1200,548]]),
  ('parent','Le renvoi',"les ex-agents qui étaient stagiaires au moment où ils ont été licenciés, à la suite des grèves de 1920","Il n'était pas encore titulaire : renvoyé après la grève de mai 1920.",[[248,565,1225,710]]),
  ('parent','La condition',"qu'ils soient susceptibles de réunir 15 années d'affiliation à l'âge de 55 ans. Après examen de votre cas, il a été reconnu que vous pourriez remplir cette condition","",[[248,690,1175,845]]),
  ('parent','La visite médicale',"votre réadmission sera subordonnée au résultat d'un examen médical","Seize ans ont passé.",[[245,855,1200,1048]]),
  ('parent','La suite',"vous serez admis au cadre permanent, en qualité d'agent à l'essai, à compter du jour où vous serez remis en service","",[[240,1060,1195,1172]]),
  ('lieu',"L'adresse","Monsieur VELAY, Auguste, 62, Chemin de la Trillade, AVIGNON (Vaucluse)","",[[35,1478,635,1535]])],
 [['Lu',"La date du renvoi : après les grèves de 1920, et non en 1936."]])
F('plm-1937-essai','PLM-1937-nomination-essai-Auguste-Velay.jpg',"1937 : ouvrier à l'essai",'1er août 1937','Paris',
 "Six mois après la lettre, Auguste est repris au service du matériel et de la traction.",
 [('epoux','Auguste',"Mr Velay Auguste","",[[235,595,900,640]]),
  ('parent','Son poste',"est nommé Ouvrier à l'essai","À 39 ans, il recommence à l'essai.",[[180,652,900,695]]),
  ('parent','Sa paie',"au salaire de vingt-huit francs par jour","",[[180,712,900,815]]),
  ('date','Depuis quand',"qui courra à partir du 30 Juin 1937","",[[180,840,665,880]])],
 [['Lu',"Le jour de son retour au chemin de fer : le 30 juin 1937."]])
F('sncf-1938-ouvrier','SNCF-1938-nomination-ouvrier-Auguste-Velay.jpg',"1938 : titulaire, à la SNCF toute neuve",'4 août 1938','Paris',
 "La SNCF vient d'être créée : on a barré le nom du PLM sur l'ancien formulaire et tamponné le nouveau.",
 [('lieu','Le tampon',"Sté Nationale des Chemins de fer Français, Région du Sud-Est","",[[320,305,880,392]]),
  ('epoux','Auguste',"M Velay, Auguste","",[[285,545,890,595]]),
  ('parent','Sa paie',"est nommé ouvrier au traitement de neuf mille sept cent cinquante francs par an","Il est payé à l'année : il n'est plus à l'essai.",[[230,620,1005,765]]),
  ('date','Les dates',"à partir du 30 juin 1938, avec ancienneté du 1er juin 1938","",[[230,795,895,882]])],
 [['Lu',"Il devient titulaire un an après son retour."]])
F('sncf-1938-notes','SNCF-1938-notes-Auguste-Velay.jpg',"Dépôt de Nevers, 1938 : ses notes",'Août 1938','Nevers',
 "Le bulletin des notes de l'année. Il prouve qu'Auguste travaille alors au dépôt de Nevers.",
 [('lieu','Le dépôt',"Division de la Traction, 4e Arrondt, Dépôt de Nevers","La famille le racontait : il est repris à Nevers.",[[35,45,335,220]]),
  ('epoux','Auguste',"Velay Auguste, ouvrier, résidence Nevers","",[[70,408,1120,530]]),
  ('parent','La note de mérite',"Note chiffrée de 0 à 20 : 12","",[[85,612,1070,660]]),
  ('parent','La note d’aptitude',"Néant","",[[85,975,1120,1130]])],
 [['Lu',"Nevers, et son grade d'ouvrier en 1938."]])
F('retraite-journal','Journal-depart-retraite-Auguste-Velay.jpg',"Le journal annonce sa retraite",'Sans date','Portes-lès-Valence',
 "Une coupure de journal gardée dans la famille. Le nom du journal et la date ont été coupés. Le portrait en bas à droite est celui d'Auguste.",
 [('lieu','Le titre',"PORTES-LÈS-VALENCE. Le départ à la retraite de MM. Velay et Gonon","",[[5,30,760,320]]),
  ('parent','Sa carrière',"M. Velay, qui compte trente-sept années de service dans les chemins de fer à Portes. Militant syndicaliste dévoué, M. Velay restera dans notre cité, où il a de très nombreux amis.","",[[25,1268,385,1415]]),
  ('parent','Juillet 1944',"le 8 juillet 1944, lors de la fusillade au dépôt de Portes, il fut un des premiers, avec le docteur Rosier, à participer à la levée des corps des trente-trois Français fusillés","Le journal confirme le récit de la famille.",[[25,1410,385,1560]]),
  ('epoux','Son portrait',"ci-contre : M. Velay","",[[402,1040,760,1568]])],
 [['Lu',"Son rôle après la fusillade, le docteur Rosier, et son engagement syndical."]],source='Coupure de journal gardée dans la famille')
F('retraite-discours-1','Discours-retraite-Auguste-Velay-p1.jpg',"Le discours des camarades, page 1",'Sans date','Portes-lès-Valence',
 "Écrit à la main, lu le soir de son pot de départ. On ne sait pas qui l'a écrit.",
 [('parent','La fête',"Messieurs, chers camarades, ce soir nous fêtons le départ de notre sympathique camarade Velay. C'est une figure bien connue qui nous quitte pour prendre un repos bien gagné, après une bonne carrière de cheminot.","",[[125,230,1225,462]]),
  ('lieu','Ses surnoms et ses villes',"Subito, Pépito et autres noms prestigieux qu'il a porté avec un égal sourire, sous tous les horizons, Avignon, St Fortunat, Nevers, Portes etc, laisseront dans nos mémoires mille souvenirs attachants, mais jamais tristes.","",[[100,462,1225,700]]),
  ('parent','Son allure',"Connu à cent lieues, ses gestes calmes, sa voix à l'accent à peine prononcé et sa haute taille en ont fait l'orateur éclatant que nous avons pu apprécier.","",[[95,705,1180,865]]),
  ('parent','Son caractère',"Je vous rappellerai seulement sa blague, son amour du service rendu pour lequel il était toujours prêt.","",[[100,995,1225,1110]]),
  ('doute','Ses aventures',"Les murs d'Avignon, la côte de St Fortunat, certains platanes de Portes et la gare de Pouilly vous murmureront peut-être que… enfin passons !","Des histoires connues de ses camarades. On ne sait pas lesquelles.",[[95,1115,1225,1305]]),
  ('epoux','Guston',"Mon cher Guston, tu as terminé ta carrière SNCF","Son surnom.",[[85,1330,1180,1480]])],
 [['Lu',"Sa taille, sa voix, son caractère et les lieux où il a vécu."]])
F('retraite-discours-2','Discours-retraite-Auguste-Velay-p2.jpg',"Le discours des camarades, page 2",'Sans date','Portes-lès-Valence',
 "La fin du discours, avec les cadeaux et le toast.",
 [('parent','Le cadeau',"nous t'offrons ce souvenir qui te rappellera que l'heure c'est l'heure mais qu'après l'heure, c'est plus l'heure","Sans doute une montre ou une pendule.",[[95,80,1205,242]]),
  ('temoin','Les collègues',"Tes collègues des travaux extérieurs t'offrent un cadeau personnel en souvenir des durs moments passés ensemble à la robinetterie.","",[[130,250,1225,412]]),
  ('parent','Le toast',"Je lève mon verre à ta retraite aussi longue que possible avec une bonne santé, je sais que tu sauras conserver le moral nécessaire à ta nouvelle vie.","",[[115,445,1230,640]])],
 [['Lu',"Les derniers mots de ses camarades."]])
