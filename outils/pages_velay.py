"""Papiers Velay annotés (nuit du 28/12). Coordonnées lues sur une image réduite (au plus 1000 x 1400) : k les ramène à l'image."""
from PIL import Image
from pages import page,SI

def V(fe,titre,resume,cadre,passages,n=1,apports=None,mots=None,lignes=None,aide=''):
    """passages = (role, label, lu, note, [zones x0,y0,x1,y1]) ; role : epoux, parent, temoin, lieu, date, doute."""
    f=SI+f'{fe}-{n}.jpg';w,h=Image.open(f).size;k=max(w/1000,h/1400)
    P=[(f'p{i}','lieu' if r=='date' else r,lab,lu,note,z) for i,(r,lab,lu,note,z) in enumerate(passages)]
    page(fe,fe,f,titre,cadre,resume,P,lignes or ['{p%d|%s}'%(i,p[3]) for i,p in enumerate(P)],k=k,mots=mots or [],apports=apports or [],aide=aide)

LAT=[['Latin',"Les curés de Rasteau écrivent en latin jusqu’au XVIIIe siècle."]]

V('deces-antoine-saumade-1716',"L’enterrement d’Antoine Saumade",
 "Antoine meurt à Pompignan en mai 1716. Son fils Louis est là pour l’enterrement, et il signe.",[385,230,724,400],
 [('date','La date',"L’an mil sept cens seize et le vingtq[uatrième]","Mai 1716.",[[580,318,722,332]]),
  ('epoux','Antoine',"Antoine Saumade âgé d’environ [cinquante un] an","Il avait 51 ans, né en 1665.",[[580,331,722,345],[502,342,578,358]]),
  ('lieu','Où il repose',"a esté enterré dans le cimetiere","Le cimetière de la paroisse de Pompignan.",[[580,346,722,362]]),
  ('temoin','Le curé',"François Azemar curé","Le même curé signe toute la page.",[[580,360,722,374]]),
  ('parent','Son fils',"et Louis Saumade fils du defunct","Louis est né en 1697 : il a 19 ans.",[[580,373,722,388]])],
 apports=[['Lu',"La date, l’âge et la présence de son fils Louis."]])
V('deces-marie-granier-1747',"L’enterrement de Marie Granier",
 "Trente et un ans après son mari, Marie Granier meurt à son tour. Son fils Jean, ménager, est à son enterrement.",[500,425,950,550],
 [('date','La date',"L’an mil sept cens quarante sept et le cinquième mars","Le 5 mars 1747.",[[600,431,932,446]]),
  ('epoux','Marie',"inhumée Marie Granier","Son nom est aussi dans la marge.",[[600,443,932,457],[523,436,598,462]]),
  ('parent','Son mari',"veuve de Antoine Saumade de Guillauman","Guillauman est le mas de la famille.",[[600,455,932,470],[600,466,760,482]]),
  ('lieu','Son âge',"agée d’environ soixante dix ans","Elle serait née vers 1677.",[[760,465,932,482],[600,478,720,495]]),
  ('parent','Son fils',"Jean Saumade menager son fils","Ménager : un paysan qui possède sa terre.",[[720,488,932,506]]),
  ('temoin','La famille',"sr François Granier viguier [...] son neveu","Un Granier de Ferrières, viguier, c’est-à-dire juge du lieu.",[[600,500,932,518]]),
  ('temoin','Les signatures',"Saumade, Granier, Viala","La famille signe, ce qui est rare à l’époque.",[[747,509,930,546]])],
 apports=[['Lu',"L’âge, le mari, le fils et un neveu de Marie."]],mots=[['Ménager',"Paysan propriétaire de sa terre."],['Viguier',"Officier de justice d’un bourg."]])
V('deces-antoine-saumade-1693',"L’enterrement d’Antoine Saumade",
 "Le plus vieux décès connu des Saumade, à Pompignan, en 1693. La suite de l’acte est sur la page suivante.",[505,570,752,660],
 [('epoux','Antoine',"Enterrement : Anthoine Saumade","Son nom, écrit dans la marge.",[[505,580,605,610]]),
  ('date','La date',"L’an mil six cens quatre vingts treize","1693.",[[605,607,750,622]]),
  ('lieu','Où il vit',"Anthoine Saumade du mas de [Guillauman]","Le mas où la famille vit encore cinquante ans plus tard.",[[605,622,750,634]]),
  ('parent','Son âge',"septante quatre ans est decedé","Il serait né vers 1619.",[[605,634,750,646]]),
  ('temoin','L’inhumation',"le lendemain a esté enseveli","Il est enterré le lendemain de sa mort.",[[605,646,750,659]])],
 apports=[['Lu',"La date, le mas et l’âge d’Antoine."]],n=1,aide="Le texte continue sur la seconde page de l’acte.")
V('deces-jeanne-alary-1705',"L’enterrement de Jeanne Alary",
 "Jeanne Alary, veuve d’Antoine Saumade, meurt à 84 ans. Son fils Louis signe avec le vicaire.",[20,455,400,580],
 [('epoux','Jeanne',"Jeanne Alari [en marge]","Son nom, dans la marge.",[[42,488,105,501]]),
  ('date','La date',"Le quatre de juin 1705","Le 4 juin 1705.",[[105,488,230,501]]),
  ('parent','Son mari',"Jeanne Alari veuve d’Anthoine Saumade","Antoine est mort douze ans plus tôt.",[[230,488,398,501]]),
  ('lieu','Son âge',"agée de 84 ans a esté ensevelie dans le cimetiere","Elle serait née vers 1621.",[[105,501,398,514]]),
  ('temoin','Le vicaire',"par nous Guill. Chaliès vicaire","Le même vicaire tient tout le registre.",[[105,513,398,526]]),
  ('parent','Son fils',"Louis Saumade son fils","Louis a alors 64 ans.",[[105,525,260,538]]),
  ('temoin','Les signatures',"Chaliès vicaire, Saumade","Louis signe de sa main.",[[190,538,398,562]])],
 apports=[['Lu',"La date, l’âge, le mari et le fils de Jeanne."]])
V('deces-louis-saumade-1713',"L’enterrement de Louis Saumade",
 "Louis, fils d’Antoine et de Jeanne, meurt à 72 ans. Son fils Jean, prêtre, est présent.",[505,340,748,430],
 [('epoux','Louis',"Enterrement : Louis Saumade","Son nom, dans la marge.",[[508,341,592,368]]),
  ('date','La date',"Le second d’avril 1713","Le 2 avril 1713.",[[598,344,746,357]]),
  ('lieu','Où il vit',"guilhauman, aagé de septante deux ans","Guillauman, le mas de la famille. Il est né vers 1641.",[[598,357,746,370]]),
  ('temoin','L’inhumation',"esté enseveli au cimetière","",[[598,369,746,383]]),
  ('temoin','Le curé',"nous François Azemar curé","",[[598,382,746,395]]),
  ('parent','Son fils',"le sr Jean Saumade prêtre","Un fils devenu prêtre : la famille a les moyens de le faire étudier.",[[598,405,746,418]])],
 apports=[['Lu',"La date, l’âge et la présence du fils prêtre."]],mots=[['Ptre',"Abréviation de « prêtre »."]])
V('deces-jean-saumade-1832',"La mort de Jean Saumade",
 "Le serrurier né à Claret meurt chez lui, rue Juiverie, à Orange, en août 1832.",[592,285,985,470],
 [('date','La date',"L’an mil huit cent trente deux et le douze août","Le 12 août 1832.",[[606,291,945,307]]),
  ('epoux','Jean',"Jean Saumade, serrurier, âgé de cinquante cinq ans","Il est plus vieux que cela : il s’est marié en 1792.",[[606,384,945,398]]),
  ('lieu','Sa naissance',"né à Claret, département de l’Hérault","Claret est un village du Languedoc, près de Pompignan.",[[606,398,945,412]]),
  ('parent','Sa femme',"époux de Jeanne Rouvier","L’ancêtre de Camille. Leur fille Élisabeth a épousé Esprit Velay en 1823.",[[606,412,800,426]]),
  ('parent','Ses parents',"fils de feu Joseph Saumade et de défunte Marie Dufour","Joseph était menuisier.",[[800,412,945,426],[606,426,945,455]]),
  ('lieu','Sa maison',"dans son domicile, rue Juiverie","Une rue du centre d’Orange.",[[606,455,945,470]])],
 apports=[['Lu',"La date, le métier, le lieu de naissance, la femme et les parents."]])
V('deces-jeanne-rouvier-1836',"La mort de Jeanne Rouvier",
 "La veuve du serrurier Jean Saumade meurt rue Justerie, en décembre 1836. L’acte nomme ses parents, les plus anciens Rouvier connus.",[60,0,400,230],
 [('epoux','Jeanne',"N° 284, Rouvier Jeanne","La marge donne le numéro et le nom.",[[110,28,185,87]]),
  ('date','La date',"L’an mil huit cent trente six et dix [huit décembre]","Décembre 1836.",[[203,26,395,42]]),
  ('epoux','Son âge',"Jeanne Rouvier, âgée de soixante un ans","Cela colle avec un baptême de 1775.",[[203,130,395,147]]),
  ('parent','Ses parents',"à Orange, fille de feu Charles Antoine [Rouvier et de] Jeanne Coutelen","La lecture du nom Coutelen n’est pas sûre.",[[203,147,395,181]]),
  ('lieu','Sa maison',"domicile rue Justerie","Dans le vieux centre d’Orange.",[[203,198,330,214]])],
 apports=[['Lu',"L’âge, les parents et la rue."],['Incertain',"Le nom de la mère, Coutelen."]])
V('deces-simon-uzest-1852',"La mort de Simon Uzest",
 "Le grand-père d’Angélique Uzest meurt à Vitrolles, près de Gap, en février 1852. L’acte dit où il est né.",[530,105,935,360],
 [('parent','Le déclarant',"Simon Joseph, propriétaire cultivateur","Un fils de Simon vient déclarer le décès.",[[595,142,930,165]]),
  ('epoux','Simon',"que Simon Uzest âgé de soixante-quinze ans, propriétaire cultivateur","Il serait né vers 1777.",[[595,207,930,250]]),
  ('parent','Sa femme',"domicilié à Vitrolles chef lieu, marié à Marie Elisabette","Marie Elisabeth Robert.",[[595,250,930,270]]),
  ('lieu','Sa naissance',"né à Esparron, département des Hautes Alpes","Le registre d’Esparron de ces années existe en ligne.",[[595,270,930,290]]),
  ('date','La date',"décédé le vingt cinq février présent mois","Le 25 février 1852.",[[595,290,930,310]]),
  ('temoin','Dans la marge',"N° 4, décès, Uzest Simon, 25 février 1852","",[[531,252,590,345]])],
 apports=[['Lu',"L’âge, la femme, le lieu de naissance et la date."]])
V('deces-jean-etienne-joseph-uzest-1856',"La mort du petit Jean Étienne",
 "Le petit frère d’Angélique meurt à deux ans à Vitrolles. Leur père vient lui-même le déclarer.",[500,100,935,380],
 [('date','La date',"L’an mil huit cent cinquante six et le vingt-trois du mois de septembre","Le 23 septembre 1856.",[[640,147,932,183]]),
  ('parent','Le père',"Uzest Etienne, âgé de trente huit ans, cultivateur","Le père d’Angélique.",[[580,213,932,243]]),
  ('epoux','L’enfant',"Joseph Jean Etienne Uzest, âgé de deux ans, né en la commune de La Faurie","Il est né à La Faurie, au hameau de la famille de sa mère.",[[580,288,932,318]]),
  ('parent','Ses parents',"fils de Uzest Etienne [...] et de Marie Louise Grimaud son épouse, âgée de trente six ans","C’est ce qu’on sait de Louise, la mère.",[[580,318,932,360]]),
  ('date','Le décès',"est décédé le jour d’hier vingt deux","Le 22 septembre.",[[580,360,932,378]])],
 apports=[['Lu',"La date, l’âge, les parents et la commune de naissance."]])
V('deces-anne-marguerite-vellein-1861',"La mort de la petite Anne Marguerite",
 "La fille d’Antoine Roch et de Julie Combe meurt à seize mois, rue de Villeneuve, à Orange.",[0,30,1000,450],
 [('date','La date',"L’an mil huit cent soixante un et le dix neuf novembre","Le 19 novembre 1861.",[[189,62,778,116]]),
  ('epoux','L’enfant',"Anne Marguerite Vellein, âgée de seize mois, née à Orange","Elle porte le nom de son arrière-grand-mère, Anne Marguerite Gazet.",[[200,302,905,334],[22,262,167,383]]),
  ('parent','Le père',"fille du sieur Antoine Roch Vellein, employé au chemin de fer","Le premier Velay cheminot.",[[200,334,905,361]]),
  ('parent','La mère',"et de Marie Julie Combe, son épouse","",[[200,358,800,389]]),
  ('lieu','La maison',"chez ses père et mère, rue de Villeneuve","",[[200,386,905,444]])],
 apports=[['Lu',"L’âge, les parents, le métier du père et la rue."]])
V('deces-jeanne-marguerite-vellein-epouse-grely-orange-1876-01-30',"La mort de Jeanne Marguerite",
 "La sœur d’Esprit meurt en janvier 1876, rue des Jardins. L’acte la montre mariée à Jean Pierre Grely.",[40,900,1000,1200],
 [('epoux','Dans la marge',"N° 29, Vellein Jeanne Marguerite","",[[60,955,275,1060]]),
  ('date','La date',"L’an mil huit cent soixante-seize, et le trente un janvier","Le 31 janvier 1876.",[[341,918,955,948]]),
  ('epoux','Jeanne Marguerite',"Jeanne Marguerite Vellein, sans profession, âgée de soixante douze ans","",[[636,1052,975,1083],[303,1083,975,1106]]),
  ('parent','Ses parents',"fille de feu Antoine Jacques Vellein et de défunte Anne Marguerite Gazet","Les mêmes que ceux d’Esprit.",[[303,1108,975,1133],[303,1133,350,1158]]),
  ('parent','Son mari',"épouse de Jean Pierre Grely","",[[350,1133,975,1158]]),
  ('lieu','La maison',"dans sa maison d’habitation, rue des Jardins","",[[303,1158,975,1185]])],
 apports=[['Lu',"L’âge, les parents, le mari et la rue."]])

# ---------- les tables : une ligne à trouver
TAB=[['Table décennale',"Liste alphabétique, faite tous les dix ans, qui renvoie à la date de chaque acte."]]
def T(fe,titre,resume,cadre,z,lu,note,apports=None,mots=None,role='epoux',lab='La ligne',extra=()):
    V(fe,titre,resume,cadre,[(role,lab,lu,note,z)]+list(extra),apports=apports or [['Lu',"La ligne surlignée."]],mots=TAB if mots is None else mots)
T('table-esprite-berbiguier-1745',"La table des baptêmes : Esprite","La liste des baptisés, par ordre alphabétique. Une seule Esprite Berbiguier entre 1744 et 1746.",[50,230,400,470],[[67,349,395,372]],
  "Berbiguier, Esprite, 10 décembre","Le chiffre à droite renvoie à la page du registre.",mots=[])
T('table-decenale-antoine-velay-naissance-vellein',"La table : la naissance d’Antoine Jacques","Antoine Jacques dans la liste des naissances d’Orange.",[510,60,900,200],[[515,108,790,142]],
  "Vellain Antoine Jacques, 130","Le 130 renvoie à l’acte.")
T('table-decenale-mariage-antoine-velay-vellein-gazet',"La table : le mariage d’Antoine et de Marguerite","Leur mariage, dans la liste des mariages de la commune.",[520,400,900,520],[[575,461,898,478]],
  "Vellein, Antoine Jacques, et Anne Marguerite Gazet, 11 nivôse an 6","Le 31 décembre 1797.")
T('table-decenale-naissance-esprit-velay-vellein',"La table : la naissance d’Esprit","Esprit dans la liste des naissances d’Orange, juste sous son frère aîné.",[100,350,500,440],[[148,388,492,411]],
  "Vellein Esprit Antoine, fils d’Antoine et de Margte Gazet, 28 germinal an 9","Le 18 avril 1801.",
  extra=[('parent','Son frère',"Vellein Jacques Antoine, 3 vendémiaire an 7","Le fils aîné, né en 1798.",[[148,366,492,386]])])
T('table-contrats-mariage-orange-1823-saumade-vellein',"La table des contrats : Élisabeth","Le contrat de mariage d’Élisabeth Saumade, noté au nom de la femme.",[50,350,800,450],[[60,398,720,414]],
  "Saumade (Élisabeth), couturière, à Orange, futur Velay","Le contrat est passé en 1823 chez Me Meissonnier.",mots=[['Contrat de mariage',"Acte chez le notaire, qui dit ce que chacun apporte."]])
T('table-decenale-deces-jacques-velay-vellein',"La table : la mort de Jacques","La mort de Jacques Vellein, l’ancêtre venu de Vienne.",[100,440,500,530],[[170,496,470,514]],
  "Vellein Jacques, 12 novembre 1823","Il avait 78 ans.")
T('table-successions-orange-1860-antoine-et-esprit-vellein',"La table des successions de 1860","En 1860, le bureau de l’enregistrement note la mort du père et du fils.",[0,100,900,480],[[62,433,395,450],[505,433,890,450]],
  "12. Vellein Esprit Antoine, employé au chemin de fer, Orange, 61 ans, 29 juillet 1860, époux d’Élisabeth Saumade","Esprit a fini employé au chemin de fer.",
  extra=[('parent','Son père',"3. Vellein Antoine Jacques","Mort la même année, à 79 ans passés.",[[62,205,395,220]])],mots=[['Succession',"Ce qu’on laisse à sa mort. La table sert à l’impôt."]])
T('table-decenale-mariage-velay-saumade-vellein',"La table : le mariage d’Esprit et d’Élisabeth","Leur mariage de 1823, dans la liste des mariages de la commune.",[100,520,500,650],[[125,581,433,627]],
  "Vellein Esprit Antoine à Saumade Élisabeth, 19 novembre 1823","La date renvoie à l’acte.")
T('table-decenale-naissance-antoine-velay-orange',"La table : la naissance d’Antoine Roch","Antoine Roch, fils d’Esprit, dans la liste des naissances d’Orange.",[100,200,500,310],[[125,244,417,263]],
  "Velay Antoine Roch, 16 août 1827","Cette fois le nom est écrit Velay.")
T('table-contrats-mariage-orange-1855-combe-vellein',"La table des contrats : Julie Combe","Le contrat de 1855, noté au nom de la femme, avec ce qu’elle apporte.",[60,560,920,660],[[66,601,918,629]],
  "Combe Julie Marie, couturière, Avignon, futur Vellein : 400 francs de trousseau, 9 août 1855, Me Almaric","Elle apporte 400 francs de trousseau.",mots=[['Trousseau',"Le linge et les vêtements que la mariée apporte."]])
T('table-contrats-mariage-orange-1855-vellein-combe',"La table des contrats : Antoine Roch","Le même contrat, noté au nom du mari.",[60,340,920,440],[[64,377,918,402]],
  "Vellein Antoine Roch, employé au chemin de fer, Orange, future Combe : la portion disponible des biens de son père, 9 août 1855, Me Almaric","Son père lui promet la part qu’il peut donner librement.",mots=[['Quotité disponible',"La part d’un héritage qu’on peut donner à qui l’on veut."]])
T('tabledecenale-mariage-velay-combe-1855',"La table : le mariage de 1855","Le premier mariage d’Antoine Roch, dans la liste des mariages.",[100,120,500,230],[[112,137,475,178]],
  "218. Velay Antoine Roch, marié à Combe Julie Marie, 23 août 1855","Julie est d’Avignon.")
T('table-decenale-deces-antoine-velay-vellein',"La table des décès : cinq Vellein en sept ans","Cinq décès de la famille se suivent sur la même page, entre 1855 et 1861.",[100,210,420,350],[[125,277,400,297]],
  "Vellein Antoine Jacques, 13 février 1860","Le grand-père.",
  extra=[('parent','Son fils',"Vellein Esprit Antoine, 29 juillet 1860","Mort cinq mois après son père.",[[125,297,400,317]]),
         ('parent','Les enfants',"Eugène (1855), Jean Baptiste Marie Roch (1858) et Anne Marguerite (1861)","Trois enfants morts en bas âge.",[[125,237,400,276],[125,318,400,338]])])
T('table-decennale-deces-velay-vellein-orange-1863-1872',"La table : les décès de 1863 à 1872","Quatre lignes de la famille dans la liste des décès.",[60,240,510,360],[[93,281,414,302]],
  "Vellein Pierre, 3 octobre 1863","Pierre, le frère d’Esprit.",
  extra=[('parent','Des enfants',"Velay Marie Marguerite (1868), Vellein Rose Berthe (1868), Vellein Julienne Joséphine Françoise (1870)","",[[93,260,414,280],[93,303,414,347]])])
T('table-decennale-naissances-velay-vellein-orange-1863-1872',"La table : les naissances de 1863 à 1872","Les enfants Velay et Vellein nés à Orange en dix ans.",[500,140,890,320],[[527,198,836,216]],
  "Velay Jules Louis, 6 mai 1869","Jules, l’ancêtre de Camille. Il entrera au chemin de fer à Avignon.",
  extra=[('parent','Ses frères et sœur',"Marius Claude (1864), Marie Marguerite (1866), Paul Auguste (1872)","Les enfants d’Antoine Roch et de Rosalie.",[[527,156,836,197],[527,217,836,238]]),
         ('parent','Les cousins',"Vellein Rose Berthe (1867), Julienne Joséphine (1870), Marie Françoise (1871)","Les enfants de Julien, cousin d’Antoine Roch.",[[527,239,836,301]])])
T('table-decennale-deces-vellein-orange-1873-1882',"La table : les décès de 1873 à 1882","Trois lignes Vellein, dont la sœur d’Esprit.",[60,120,460,240],[[104,153,403,175]],
  "Vellein Jeanne Marguerite, 31 janvier 1876","La sœur d’Esprit.",
  extra=[('parent','Les enfants',"Vellein Julienne Rose (1878) et Auguste Louis (1882)","Deux enfants de Julien.",[[104,176,403,216]])])
T('table-decennale-naissances-vellein-orange-1873-1882',"La table : les enfants de Julien","Cinq naissances Vellein entre 1877 et 1881.",[60,370,460,500],[[87,383,397,486]],
  "Auguste Louis (1881), Félix Antoine (1878), Julienne Rose (1877), Marius Basile (1880), Rose Eugène (1879)","Le registre écrit « Rose Eugène » : c’est un garçon, Roch Eugène, d’après sa mort quatre mois plus tard.")
T('table-decennale-deces-velay-orange-1883-1892',"La table : la mort d’Antoine Roch","Antoine Roch dans la liste des décès de 1883 à 1892.",[480,400,940,540],[[502,463,823,486]],
  "Velay Antoine Roch, 9 mai 1888","")
T('table-decennale-mariages-velay-orange-1883-1892',"La table : le mariage de Marius","Le mariage de Marius dans la liste des mariages.",[480,250,940,370],[[502,288,823,325]],
  "Velay Marius, marié à Dominique Marie, 30 mai 1891","Marius est le frère aîné de Jules.")
T('table-decennale-naissances-velay-vellein-orange-1883-1892',"La table : Henri et Louis","Les deux dernières lignes de la page de gauche.",[50,590,420,690],[[73,637,401,655],[73,655,401,674]],
  "Velay Henri Eugène, 1er mars 1892, et Vellein Louis Pierre Marius, 4 août 1887","La table ne nomme pas les parents.")
SUC=[['Table des successions',"Tenue par le bureau de l’enregistrement, pour l’impôt sur les héritages."]]
T('table-successions-orange-1861-anne-marguerite-vellein',"La table des successions : Anne Marguerite","Même une enfant de seize mois figure dans la table : la colonne dit que ses père et mère sont vivants.",[50,480,950,580],[[65,533,930,553]],
  "41. Vellein Anne Margte, Orange, 16 mois, 19 novembre 1861, père et mère vivants","Elle ne laisse rien.",mots=SUC)
T('table-successions-orange-1863-pierre-vellein',"La table des successions : Pierre","Pierre Vellein, le frère d’Esprit, meurt en 1863.",[50,390,950,490],[[65,429,928,450]],
  "84. Vellein Pierre, tisserand, Orange, 46 ans, 3 octobre 1863","Il laisse un peu de mobilier à déclarer.",mots=SUC)
T('table-successions-orange-1876-jeanne-marguerite-vellein',"La table des successions : Jeanne Marguerite","La sœur aînée d’Esprit, mariée à Jean Pierre Grely.",[80,610,960,700],[[89,653,890,674]],
  "68. Vellein Jeanne Marguerite, Orange, 72 ans, 30 janvier 1876, épouse Grely","",mots=SUC)
T('table-successions-orange-1878-julienne-rose-vellein',"La table des successions : Julienne Rose","Une fille de Julien, morte à seize mois.",[80,520,960,610],[[89,554,900,572]],
  "110. Vellein Julienne Rose, sans profession, Orange, 2 septembre 1878, enfant","La colonne dit « père et mère vivants ».",mots=SUC)
T('table-successions-orange-1879-roch-eugene-vellein',"La table des successions : Roch Eugène","Le petit garçon de Julien, mort à Violès à quatre mois.",[80,390,950,470],[[89,422,410,443],[640,418,900,440]],
  "13. Vellein Roch Eugène, né à Orange, décédé à Violès, 4 mois, 13 septembre 1879, enfant","On l’envoie peut-être en nourrice à Violès : ce n’est pas prouvé.",mots=SUC)
T('table-successions-orange-1880-elisabeth-saumade-veuve-velay',"La table des successions : Élisabeth","Élisabeth Saumade, veuve d’Esprit, meurt en juillet 1880. Son fils vient déclarer la succession.",[80,250,1000,330],[[89,279,410,299],[640,274,930,296]],
  "31. Saumade Élisabeth, Orange, 13 juillet 1880, veuve Velay ; déclaration du 11 janvier 1881 par Roch Velay, son fils","La déclaration elle-même est aux Archives à Avignon, cote 19 Q 8629.",mots=SUC)
T('table-successions-orange-1882-auguste-louis-vellein',"La table des successions : Auguste Louis","Un fils de Julien, mort dans sa première année.",[80,140,950,220],[[89,169,410,191],[640,166,900,188]],
  "73. Vellein Auguste Louis, Orange, 10 mois, août 1882","La colonne dit « ascendants vivants ».",mots=SUC)
T('table-successions-orange-1888-antoine-roch-velay',"La table des successions : Antoine Roch","Antoine Roch meurt en 1888. La table note ses trois enfants.",[80,360,950,440],[[89,389,500,411],[640,386,930,408]],
  "131. Velay Antoine Roch, mai 1888 ; « les trois enfants » ; déclaration en novembre 1888","La déclaration est aux Archives à Avignon, cote 19 Q 8639.",mots=SUC)
T('table-contrats-mariage-orange-1864-vellein-buisson',"La table des contrats : le second mariage","Le contrat d’Antoine Roch avec Rosalie Buisson. La colonne des biens est vide.",[60,200,920,300],[[66,232,540,254],[690,232,870,254]],
  "Velay Antoine Roch, mécanicien, Orange, future Buisson, 9 janvier 1864, Me Beauchamp","Ni argent ni terres : ils se marient sans rien.",mots=[['Contrat de mariage',"Acte chez le notaire, qui dit ce que chacun apporte."]])
T('table-decenale-naissance-jules-velay-orange',"La table : la naissance de Jules","Jules, l’ancêtre de Camille, dans la liste des naissances.",[500,140,890,260],[[527,200,836,218]],
  "Velay Jules Louis, 6 mai 1869","",
  extra=[('parent','Ses frères et sœur',"Marius Claude, Marie Marguerite, Paul Auguste","",[[527,160,836,199],[527,220,836,240]])])
T('table-decenale-deces-antoine-roch-velay',"La table des décès : Antoine Roch","La mort d’Antoine Roch, en mai 1888.",[500,400,940,520],[[555,462,900,482]],
  "Velay Antoine Roch, 9 mai 1888","Il avait 60 ans.")
T('table-publications-velay-pourchy-1896',"La liste des mariages annoncés en 1896","Avant le mariage, la mairie annonce les futurs époux. Jules Velay et Joséphine Pourchy sont là.",[500,190,930,310],[[505,236,900,266]],
  "47 et 48. Velay Jules Louis et Pourchy Joséphine Marie, 15 et 22 [novembre]","Deux annonces, à une semaine d’intervalle.",mots=[['Publications',"Annonces du mariage, affichées à la mairie."],['id.',"La même chose."]])
T('table-decenale-naissance-marius-jean-velay-1907-avignon',"La table : Marius Jean, né en 1907","Seule la ligne de Marius est montrée. Les autres noms sont floutés.",[60,70,500,180],[[70,134,480,158]],
  "425. Velay Marius Jean, 23 juin 07","Un frère d’Auguste.")
T('table-decenale-naissance-suzanne-renee-augustine-velay-1915',"La table : Suzanne, née en 1915","Seule la ligne de Suzanne est montrée. Les autres noms sont floutés.",[60,640,500,700],[[68,658,480,686]],
  "104. Velay Suzanne Renée Augustine, 19 janvier 15","La sœur d’Auguste.")
T('table-matricules-classe-1927-marius-jean-velay-numero-1489-v',"La liste des conscrits de 1927","La liste alphabétique des jeunes gens nés en 1907. Marius est en tête de colonne.",[60,200,310,270],[[72,229,285,253]],
  "Velay Marius Jean, 1489, 3e","Sa fiche militaire porte le numéro 1489, dans le troisième volume.",mots=[['Classe',"L’année des vingt ans."],['Matricule',"Numéro du soldat."]])
