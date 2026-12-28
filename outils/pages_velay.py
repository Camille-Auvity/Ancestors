"""Papiers Velay annotés (nuit du 28/12). Coordonnées lues sur une image réduite (au plus 1000 x 1400) : k les ramène à l'image."""
from PIL import Image
from pages import page,SI

def V(fe,titre,resume,cadre,passages,n=1,apports=None,mots=None,lignes=None,aide='',suf=''):
    """passages = (role, label, lu, note, [zones x0,y0,x1,y1]) ; role : epoux, parent, temoin, lieu, date, doute."""
    f=SI+f'{fe}-{n}.jpg';w,h=Image.open(f).size;k=max(w/1000,h/1400)
    P=[(f'p{i}','lieu' if r=='date' else r,lab,lu,note,z) for i,(r,lab,lu,note,z) in enumerate(passages)]
    page(fe+suf,fe,f,titre,cadre,resume,P,lignes or ['{p%d|%s}'%(i,p[3]) for i,p in enumerate(P)],k=k,mots=mots or [],apports=apports or [],aide=aide)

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

# ---------- Velay d'Orange : les naissances
NE=[['An 12',"Calendrier républicain, en usage de 1793 à 1805."],['Illitéré',"Qui ne sait pas signer."]]
V('naissance-jeanne-marguerite-velay-orange-1803-10-06',"La naissance de Jeanne Marguerite",
 "Une sœur d’Esprit, née au début d’octobre 1803, sous le calendrier républicain.",[0,715,1000,1140],
 [('date','La date',"Du quatorzième jour de vendémiaire, l’an douze de la république","Le 14 vendémiaire an 12, soit le 7 octobre 1803. Elle est née la veille.",[[253,727,920,760]]),
  ('epoux','L’enfant',"Jeanne Marguerite Velay, née le jour d’hier","",[[260,768,920,802],[47,826,267,873]]),
  ('parent','Le père',"à une heure du matin, fille de Jacques Antoine Velay, tisseur en toile","Il est appelé Jacques Antoine, puis Antoine dans les actes suivants.",[[253,808,920,842]]),
  ('parent','La mère',"et de Marguerite Gazet, son épouse","",[[253,848,920,885]]),
  ('temoin','Les témoins',"François Richier, 22 ans, et Pons Caulet, 26 ans","",[[260,940,920,1012]]),
  ('parent','Le père ne signe pas',"le déclarant illitéré","Antoine Velay ne sait pas écrire.",[[253,1097,600,1128]])],
 apports=[['Lu',"La date, les parents et le métier du père."]],mots=NE)
V('naissance-jean-antoine-velain-orange-1806-03-14',"La naissance de Jean Antoine",
 "Un frère d’Esprit, né en mars 1806. Le registre écrit « Velain ».",[0,400,1000,900],
 [('date','La date',"L’an mil huit cent six, le quatorze mars","",[[245,408,985,440]]),
  ('parent','Le père',"est comparu Antoine Velain, tisserand, âgé de vingt-cinq ans","",[[245,490,985,565]]),
  ('epoux','La naissance',"né ce jourd’hui à deux heures du matin, de lui et de","",[[245,610,985,645]]),
  ('parent','La mère',"Marguerite Gazet son épouse","",[[245,650,985,685]]),
  ('epoux','Le prénom',"donner les prénoms de Jean Antoine","",[[245,688,985,722]]),
  ('temoin','Les témoins',"Jean Mathieu, cordonnier, et Jean Pierre Clapier, cultivateur","Ce sont eux qui signent : le père ne sait pas.",[[245,765,985,870]])],
 apports=[['Lu',"La date, les parents et les témoins."]])
V('naissance-alexandre-velai-orange-1812-11-16',"La naissance d’Alexandre",
 "Un autre frère d’Esprit. Cet acte donne pour la première fois l’adresse : rue des Carmes, au Pont-Neuf.",[50,865,960,1270],
 [('date','La date',"L’an mil huit cent douze et le dix-sept novembre","Il est né la veille.",[[300,875,940,905]]),
  ('parent','Le père et la maison',"est comparu Antoine Velai, tisserand, âgé de trente-trois ans, domicilié rue des Carmes, quartier du Pont-Neuf","La famille y reste des années.",[[300,938,940,1003]]),
  ('parent','La mère',"Marguerite Gazet, son épouse, est accouchée le jour d’hier à sept heures du matin","",[[300,1008,940,1065]]),
  ('epoux','L’enfant',"un enfant mâle auquel il nous a déclaré donner le prénom d’Alexandre","",[[300,1070,940,1133],[75,880,275,950]]),
  ('temoin','Les témoins',"Alexandre Brunet, militaire pensionné, et Pierre Pert, tisserand","Le père ne sait toujours pas signer.",[[300,1135,940,1240]])],
 apports=[['Lu',"La date, l’adresse, les parents et les témoins."]])
V('naissance-rose-velain-orange-1815-03-19',"La naissance de Rose",
 "Une sœur d’Esprit, née au Pont-Neuf en mars 1815, au moment où Napoléon revient de l’île d’Elbe.",[0,730,940,1080],
 [('date','La date',"L’an mil huit cent quinze et le vingt mars","",[[165,737,930,775]]),
  ('parent','Le père',"Antoine Velin, tisserand, âgé de trente-cinq ans","",[[165,790,930,847]]),
  ('parent','La mère',"Marguerite Gazet, âgée de trente-six ans","",[[165,849,930,878]]),
  ('lieu','La maison',"dans son domicile au quartier du Pont-Neuf","",[[165,880,930,933]]),
  ('epoux','Le prénom',"a donné le prénom de Rose","",[[165,938,930,995],[10,828,160,862]]),
  ('temoin','Les témoins',"Joseph Chevalier et Pierre Bourret, cordonniers","",[[165,998,930,1065]])],
 apports=[['Lu',"La date, les parents, leur âge et le quartier."]])
V('naissance-francoise-velay-fille-de-rose-velay-orange-1816-03-05',"La naissance de Françoise, fille de Rose",
 "Rose Velay, 25 ans, met au monde une fille sans père déclaré, au Pont-Neuf. C’est la sage-femme qui vient à la mairie.",[40,850,945,1165],
 [('date','La date',"L’an mil huit cent seize et le cinq mars","",[[180,872,933,905]]),
  ('temoin','La sage-femme',"Marie Catherine Martin, épouse Heraut, accoucheuse","C’est elle qui déclare l’enfant.",[[180,905,933,950]]),
  ('parent','La mère',"que Rose Velay, âgée de vingt-cinq ans, est accouchée","Peut-être une sœur d’Antoine : ce n’est pas prouvé.",[[180,955,933,975]]),
  ('epoux','L’enfant',"d’un enfant naturel du sexe féminin [...] le prénom de Françoise","« Naturel » : née hors mariage.",[[180,975,933,1015],[53,850,155,985]]),
  ('temoin','Les témoins',"Michel Brice Laye, cordonnier, et Antoine Caulet, propriétaire","",[[180,1018,933,1095]]),
  ('lieu','La maison',"dans la maison du sieur Pierre Martin, au quartier du Pont-Neuf","",[[180,1108,933,1152]])],
 apports=[['Lu',"La mère, son âge, le quartier."],['Pas établi',"Le lien de Rose avec la famille."]])
V('naissance-marie-velay-orange-1821-03-02',"La naissance de Marie",
 "La dernière enfant d’Antoine et de Marguerite, née au Pont-Neuf en mars 1821.",[60,215,960,530],
 [('date','La date',"L’an mil huit cent vingt-un et le deux mars","",[[227,225,940,258]]),
  ('parent','Le père',"est comparu le sieur Antoine Velay, tisserand, âgé de trente-neuf ans","",[[227,285,940,333]]),
  ('parent','La mère',"que Marguerite Gazet, son épouse, âgée de quarante-un ans","Elle accouche pour la dernière fois connue.",[[227,333,940,380]]),
  ('lieu','La maison',"dans sa maison d’habitation, quartier du Pont-Neuf","",[[227,380,940,405]]),
  ('epoux','Le prénom',"le prénom de Marie","",[[227,405,940,455],[80,255,200,450]]),
  ('temoin','Les témoins',"Jean-Baptiste Ely, boulanger, et François Gautier, revendeur","",[[227,455,940,520]])],
 apports=[['Lu',"La date, les parents, leur âge et le quartier."]])
V('naissance-marguerite-vellein-orange-1834-10-31',"La naissance de Marguerite",
 "Antoine a plus de cinquante ans et s’est remarié. Sa femme Marie Coste lui donne une fille, rue des Carmes. Pour la première fois, il signe.",[130,775,945,1130],
 [('date','La date',"L’an mil huit cent trente-quatre et le trente-un octobre","",[[310,800,930,845]]),
  ('parent','Le père',"le sieur Jacques Antoine Vellein, tisserand, âgé de cinquante-un ans","",[[310,845,930,888]]),
  ('parent','La mère',"que Marie Coste, son épouse, âgée de quarante-deux ans","La seconde femme d’Antoine, domestique avant son mariage.",[[310,888,930,908]]),
  ('lieu','La maison',"le vingt-sept du mois [...] dans son domicile, rue des Carmes","",[[310,908,930,950]]),
  ('epoux','Le prénom',"le prénom de Marguerite","",[[310,950,700,975],[150,790,275,885]]),
  ('temoin','Les témoins',"Gaspard Cler, crieur public, et Joseph Jopy, sergent de ville","",[[310,975,930,1040]]),
  ('parent','La signature',"Vellein","En grandes lettres séparées, comme quelqu’un qui apprend à écrire.",[[465,1070,720,1120]])],
 apports=[['Lu',"La date, les parents, la rue et la signature d’Antoine."]],mots=[['Crieur public',"Il annonce à voix haute les avis de la mairie."]])
V('naissance-vincent-vellein-orange-1839-01-23',"La naissance de Vincent",
 "Le premier enfant de Pierre, frère d’Esprit, et de Rose Echevin. Il meurt la même année.",[60,680,920,1220],
 [('date','La date',"L’an mil huit cent trente-neuf et le vingt-trois janvier","",[[248,688,900,735]]),
  ('parent','Le père',"le sieur Pierre Vellein, tisserand, domicilié à Orange, âgé de vingt-deux ans","Pierre est tisserand comme son père.",[[248,788,900,840]]),
  ('parent','La mère',"que Rose Echevin, son épouse, âgée de vingt ans","",[[248,840,900,898]]),
  ('lieu','La maison',"dans son domicile, rue des Carmes","",[[248,898,900,928]]),
  ('epoux','Le prénom',"le prénom de Vincent","",[[248,955,900,1003],[80,700,200,830]]),
  ('temoin','Les témoins',"Gaspard Cler, crieur public, et Denis Michel Roche, rentier","",[[248,1006,900,1095]])],
 apports=[['Lu',"La date, les parents, la rue."]])
V('naissance-julien-vellein-orange-1842-01-10',"La naissance de Julien",
 "Julien, fils de Pierre, naît rue des Sept-Cantons en janvier 1842. Il sera jardinier.",[40,30,940,545],
 [('date','La date',"L’an mil huit cent quarante-deux et le dix janvier","",[[200,40,925,75]]),
  ('parent','Le père',"le sieur Pierre Vellein, tisserand, âgé de vingt-cinq ans","",[[200,160,925,225]]),
  ('parent','La mère',"que Rose Echevin, son épouse, âgée de vingt-trois ans","",[[200,225,925,282]]),
  ('lieu','La maison',"dans son domicile, rue des Sept-Cantons","",[[200,282,925,312]]),
  ('epoux','Le prénom',"le prénom de Julien","",[[200,312,925,372],[60,60,180,290]]),
  ('temoin','Les témoins',"Florent Arnoux, menuisier, et Alexandre Blaise, maçon","",[[200,385,925,505]]),
  ('parent','La signature',"Vellein","Pierre signe.",[[700,495,920,540]])],
 apports=[['Lu',"La date, les parents, la rue et les témoins."]])
V('naissance-jeanne-marguerite-vellein-orange-1844-04-26',"La naissance de Jeanne Marguerite, fille de Pierre",
 "La fille de Pierre et de Rose, nièce d’Esprit, naît rue des Sept-Cantons en avril 1844.",[130,685,945,1245],
 [('date','La date',"L’an mil huit cent quarante-quatre et le vingt-huit avril","",[[330,690,935,725]]),
  ('parent','Le père',"le sieur Pierre Vellein, tisserand, âgé de vingt-sept ans","",[[330,865,935,930]]),
  ('parent','La mère',"Rose Echevin, son épouse, âgée de vingt-cinq ans","",[[330,940,935,972]]),
  ('lieu','La naissance',"le vingt-six du mois courant [...] dans son domicile, rue des Sept-Cantons","",[[330,975,935,1080]]),
  ('epoux','Les prénoms',"les prénoms de Jeanne Marguerite","",[[330,1083,935,1118],[140,735,330,900]]),
  ('temoin','Les témoins',"Jean François Teyssyre, cordonnier, et Jacques Chamoux, garde champêtre","",[[330,1122,935,1245]])],
 apports=[['Lu',"La date, les parents et la rue."]])
V('naissance-louis-vellein-jumeau-orange-1847-01-20',"La naissance de Louis, l’un des jumeaux",
 "Rose Echevin met au monde des jumeaux, Louis et Henri, rue des Carmes, en janvier 1847. Voici l’acte de Louis.",[60,20,930,600],
 [('date','La date',"L’an mil huit cent quarante-sept et le vingt-deux janvier","",[[258,22,920,62]]),
  ('parent','Le père',"le sieur Pierre Vellein, tisserand, âgé de vingt-neuf ans","",[[258,143,920,193]]),
  ('parent','La mère',"Marie Rose Echevin, son épouse, âgée de vingt-sept ans","",[[258,195,920,232]]),
  ('lieu','La maison',"accouchée le vingt du mois courant [...] rue des Carmes","",[[258,234,920,312]]),
  ('epoux','Le jumeau',"d’un enfant mâle jumeau [...] le prénom de Louis","Les deux jumeaux meurent la même année.",[[258,314,920,362],[80,90,230,230]]),
  ('temoin','Les témoins',"Gaspard Balthazard Jean, marchand revendeur, et Henri Arnoux, menuisier","",[[258,395,920,480]]),
  ('parent','La signature',"Vellein","",[[300,548,420,590]])],
 apports=[['Lu',"La date, les parents et la rue."]])
V('naissance-henri-vellein-jumeau-orange-1847-01-20',"La naissance d’Henri, l’autre jumeau",
 "L’acte du second jumeau, rédigé le même jour que celui de Louis.",[40,620,940,1275],
 [('date','La date',"L’an mil huit cent quarante-sept et le vingt-deux janvier","",[[175,628,900,668]]),
  ('parent','Le père',"le sieur Pierre Vellein, tisserand, âgé de vingt-neuf ans","",[[175,800,900,882]]),
  ('parent','La mère',"Marie Rose Echevin, son épouse, âgée de vingt-sept ans","",[[175,884,900,915]]),
  ('lieu','La maison',"accouchée le vingt du mois courant [...] rue des Carmes","",[[175,918,900,978]]),
  ('epoux','Le jumeau',"d’un enfant mâle jumeau [...] le prénom d’Henri","",[[175,985,900,1052],[40,660,145,900]]),
  ('temoin','Les témoins',"Gaspard Balthazard Jean et Henri Arnoux","Les mêmes que pour son frère.",[[175,1090,900,1180]]),
  ('parent','La signature',"Vellein","",[[615,1225,720,1262]])],
 apports=[['Lu',"La date, les parents et la rue."]])
V('naissance-marie-marguerite-vellein-orange-1849-01-20',"La naissance de Marie Marguerite",
 "Encore une fille de Pierre et de Rose, rue des Carmes, en janvier 1849. Antoine Roch, le cousin, est témoin.",[60,700,945,1330],
 [('date','La date',"L’an mil huit cent quarante-neuf et le vingt janvier","",[[345,710,940,748]]),
  ('parent','Le père',"le citoyen Pierre Vellein, tisserand, âgé de trente-deux ans","En 1849, on dit « citoyen » : c’est la République.",[[345,838,940,892]]),
  ('parent','La mère',"Rose Echevin, son épouse, âgée de vingt-neuf ans","",[[345,895,940,930]]),
  ('lieu','La maison',"rue des Carmes","",[[345,955,940,990]]),
  ('epoux','Les prénoms',"les prénoms de Marie Marguerite","",[[345,1015,940,1048],[60,715,260,830]]),
  ('temoin','Le cousin témoin',"Antoine Roch Vellein, serrurier, âgé de vingt-deux ans","Le fils d’Esprit, ancêtre de Camille. Son compagnon est portefaix.",[[345,1078,940,1145]]),
  ('parent','La signature',"Roch Vellin","Antoine Roch signe de sa main.",[[400,1262,575,1312]])],
 apports=[['Lu',"La date, les parents, et la signature d’Antoine Roch."]],mots=[['Portefaix',"Il porte les charges."]])
V('naissance-marie-elisabeth-vellein-orange-1851-08-11',"La naissance de Marie Élisabeth",
 "La fille de Pierre et de Rose naît rue des Carmes en août 1851.",[50,20,930,665],
 [('date','La date',"L’an mil huit cent cinquante-un et le treize août","",[[215,25,900,65]]),
  ('parent','Le père',"le citoyen Pierre Vellein, tisserand, âgé de trente-quatre ans","",[[195,140,900,200]]),
  ('parent','La mère',"Rose Echevin, son épouse, âgée de trente-un ans","",[[195,202,900,260]]),
  ('lieu','La maison',"accouchée le onze du mois courant [...] rue des Carmes","",[[195,265,900,325]]),
  ('epoux','Les prénoms',"les prénoms de Marie Élisabeth","",[[195,330,900,390],[60,45,185,150]]),
  ('temoin','Les témoins',"Maximin Constant et Louis Dominique Armand, peseurs publics","",[[195,392,900,465]]),
  ('parent','La signature',"Vellein","",[[825,605,925,655]])],
 apports=[['Lu',"La date, les parents et la rue."]],mots=[['Peseur public',"Il tient la balance de la ville au marché."]])
V('naissance-eugene-vellein-orange-1854-03-03',"La naissance d’Eugène",
 "Le dernier enfant connu de Pierre et de Rose. Antoine Roch est témoin, et Pierre signe.",[140,15,945,660],
 [('date','La date',"L’an mil huit cent cinquante-quatre et le cinq mars","",[[340,20,940,62]]),
  ('parent','Le père',"Pierre Vellein, tisserand, âgé de trente-sept ans","",[[340,130,940,195]]),
  ('parent','La mère',"Rose Echevin, son épouse, sans profession, âgée de trente-quatre ans","",[[340,197,940,255]]),
  ('lieu','La maison',"rue des Carmes","",[[340,258,940,300]]),
  ('epoux','Le prénom',"le prénom d’Eugène","",[[340,305,940,362],[190,35,330,125]]),
  ('temoin','Le cousin témoin',"Antoine Roch Vellein, serrurier, âgé de vingt-six ans","Le fils d’Esprit.",[[340,378,940,440]]),
  ('parent','La signature',"Vellein Pierre","",[[415,595,565,640]])],
 apports=[['Lu',"La date, les parents et les témoins."],['Lu ailleurs',"Eugène meurt en 1855."]])
V('naissance-jean-baptiste-marie-roch-velay-orange-1856-12-04',"La naissance du petit Roch",
 "Le premier fils connu d’Antoine Roch et de Julie Combe, en décembre 1856. Il meurt à vingt mois.",[50,700,900,1245],
 [('date','La date',"L’an mil huit cent cinquante-six et le six décembre","",[[215,710,880,750]]),
  ('parent','Le père',"Antoine Roch Velay, employé au chemin de fer, âgé de vingt-neuf ans","La famille passe du métier à tisser au rail.",[[215,795,880,870]]),
  ('parent','La mère',"Julie Marie Combe, son épouse, âgée de vingt-deux ans","",[[215,874,880,930]]),
  ('lieu','La maison',"rue du Pont-Neuf","",[[215,935,880,970]]),
  ('epoux','Les prénoms',"les prénoms de Jean-Baptiste Marie Roch","",[[215,972,880,1025],[50,785,175,935]]),
  ('temoin','Le grand-père témoin',"Jean-Baptiste Combe, âgé de quatre-vingt-cinq ans, aïeul maternel","Il vient d’Avignon.",[[215,1052,880,1125]])],
 apports=[['Lu',"La date, les parents, le métier du père."]])
V('naissance-antoine-velay-orange-detail',"La naissance d’Antoine Roch",
 "Le 16 août 1827 naît Antoine Roch Velay, fils d’Esprit et d’Élisabeth, rue du Pont-Neuf. C’est l’ancêtre de Camille.",[60,285,500,660],
 [('date','La date',"L’an mil huit cent vingt-sept et le seize août","",[[143,292,480,332]]),
  ('parent','Le père',"le sieur Esprit Antoine Velay, tisserand, âgé de vingt-six ans","",[[143,372,480,410]]),
  ('parent','La mère',"Élisabeth Saumade, son épouse, âgée de vingt-trois ans","",[[143,410,480,450]]),
  ('lieu','La maison',"dans son domicile, rue du Pont-Neuf","",[[143,452,480,490]]),
  ('epoux','Les prénoms',"les prénoms d’Antoine Roch","",[[143,492,480,515],[62,310,120,412]]),
  ('temoin','Les témoins',"Joseph Roure, greffier de la justice de paix, et Jean Pinguet, tisserand","",[[143,515,480,610]])],
 apports=[['Lu',"La date, les parents, la rue et les témoins."]])

# ---------- Alpes : Pourchy, Grimaud, Uzest
V('naissance-pierre-michel-pourchy-1805',"La naissance de Pierre Michel Pourchy",
 "Pierre Michel naît à Agnielles en mai 1805, sous le calendrier républicain.",[500,20,920,340],
 [('date','La date',"Du treize floréal an treize de la République française","Le 3 mai 1805.",[[600,28,915,78]]),
  ('epoux','L’enfant',"Acte de naissance de Pierre Michel Pourci, né le douze floréal à quatre heures du soir","Né la veille, le 2 mai.",[[600,80,915,128],[512,97,600,185]]),
  ('parent','Les parents',"fils de Joseph Pourci et de Françoise Aubespin son épouse","",[[600,128,915,152]]),
  ('lieu','La commune',"légitime mariage de cette commune d’Agnielles","Un village aujourd’hui presque désert.",[[600,153,915,175]]),
  ('temoin','Les témoins',"Jean Joseph Michel, 44 ans, et Joseph Bertrand, 27 ans, cultivateurs","",[[600,200,915,272]])],
 apports=[['Lu',"La date, l’heure, les parents et la commune."]],mots=[['Floréal',"Mois du calendrier républicain, avril-mai."]])
V('naissance-louise-grimaud-1808',"La naissance de Louise Grimaud",
 "Louise naît à La Faurie, au hameau de Notre-Dame, en décembre 1808. L’acte tient en bas de la page et se termine sur la suivante.",[500,590,950,660],
 [('epoux','Louise',"acte de naissance de Louise Grimaud née le onze décembre","Très probablement la mère d’Angélique Uzest.",[[612,598,940,610],[522,607,612,645]]),
  ('date','La date',"mille huit cent huit à cinq heures du soir","",[[612,610,745,624]]),
  ('parent','Les parents',"fille de Jean Pierre et de Magdelaine Roux, cultivateurs","Ils se sont mariés en 1805.",[[745,610,942,624],[612,624,720,638]]),
  ('lieu','La maison',"domiciliés à Notre-Dame du Villard, hameau de cette commune de La Faurie","La famille Uzès y vit encore en 1856.",[[720,624,945,638],[612,638,790,652]])],
 apports=[['Lu',"La date, les parents et le hameau."],['Très probable',"Que ce soit la mère d’Angélique : même hameau, même âge."]])
V('naissance-jean-etienne-uzest-1820',"La naissance de Jean Étienne Uzès",
 "Le père d’Angélique naît à Vitrolles en février 1820. Son père a quarante-neuf ans.",[60,455,480,665],
 [('epoux','Dans la marge',"N° 5, naissance de Jean Étienne Uzès","",[[105,490,200,625]]),
  ('date','La date',"L’an mil huit cent vingt et le vingt-huit février","La date est au début de l’acte.",[[222,458,470,477]]),
  ('parent','Le père',"est comparu Simon Uzès, âgé de quarante-neuf ans, propriétaire","",[[205,510,475,560]]),
  ('epoux','La naissance',"un enfant du sexe masculin né le jour d’hier à six heures du soir","Né le 27 février.",[[205,562,475,600]]),
  ('parent','La mère',"de lui déclarant et de Marie Robert son épouse","",[[205,602,475,625]]),
  ('epoux','Le prénom',"le prénom de Jean Étienne","",[[205,627,475,650]])],
 apports=[['Lu',"La date et les parents."]])
V('naissance-jean-auguste-pourchy-1841',"La naissance de Jean Auguste Pourchy",
 "Auguste naît à Agnielles en décembre 1841. C’est le père de Joséphine, et il quittera la montagne pour Avignon.",[0,0,500,170],n=2,passages=
 [('epoux','Dans la marge',"N° 19, naissance de Pourchi Jean Auguste, le 7 décembre 1841","",[[100,15,175,118]]),
  ('parent','La mère',"de Pinet Marie, âgée de trente-quatre ans, son épouse","",[[178,27,495,45]]),
  ('epoux','Le prénom',"le prénom de Jean Auguste","",[[178,46,495,62]]),
  ('temoin','Les témoins',"Bertrand Jacques, 45 ans, et Blache Jean Joseph, 46 ans, cultivateurs","",[[178,62,495,95]]),
  ('parent','Le père signe',"Pierre Pourchi","Le père d’Auguste sait écrire son nom.",[[290,105,385,130]])],
 apports=[['Lu',"Les parents, les témoins et la signature du père."]])
V('naissance-jean-etienne-joseph-uzest-1854',"La naissance du petit frère d’Angélique",
 "Jean Étienne Joseph naît à La Faurie en octobre 1854. L’acte nomme la mère, Louise Grimaud.",[510,30,950,370],
 [('date','La date',"L’an mil huit cent cinquante-quatre et le trois du mois d’octobre","",[[655,38,945,72]]),
  ('parent','Le père',"est comparu Étienne Uzès, âgé de trente-quatre ans, cultivateur","",[[655,105,945,155]]),
  ('lieu','La maison',"à Notre-Dame, hameau de cette commune","",[[655,157,945,175]]),
  ('parent','La mère',"de lui déclarant et de Louise Grimaud, âgée de quarante-six ans, son épouse","C’est par cet acte qu’on connaît Louise.",[[655,208,945,248]]),
  ('epoux','L’enfant',"les prénoms de Jean Étienne Joseph","",[[655,265,945,290],[520,55,640,165]])],
 apports=[['Lu',"Les parents, leur âge et le hameau."]])

# ---------- les recensements d'Orange
REC=[['Recensement',"La mairie note tous les habitants, maison par maison, tous les cinq ans."],['Indienne',"Toile de coton imprimée de motifs."]]
def R(fe,titre,resume,cadre,passages,n=1,apports=None,mots=REC):
    V(fe,titre,resume,cadre,passages,n=n,apports=apports or [['Lu',"Les lignes surlignées."]],mots=mots)
R('recensement-1836-orange-jeanne-vellein-chez-le-notaire-beauchamp',"Le recensement de 1836 : Jeanne chez le notaire",
 "La sœur d’Esprit, couturière, est logée chez Jean-Baptiste Beauchamp, notaire. C’est chez un Beauchamp que la famille signera un contrat en 1864.",[105,190,940,520],
 [('epoux','Jeanne',"4454. Vellein Jeanne, couturière, fille, 25 ans","Elle a en réalité 32 ans : les âges du recensement sont approximatifs.",[[118,350,830,385]]),
  ('temoin','Le maître de maison',"4455. Beauchamp Jean-Baptiste, notaire, 26 ans","Me Beauchamp est le notaire.",[[118,388,830,428]]),
  ('temoin','Sa femme',"4456. Marcellin, femme Beauchamp, Eugénie, 22 ans","",[[118,428,830,470]])],
 mots=[['Recensement',"La mairie note tous les habitants, maison par maison, tous les cinq ans."]])
R('recensement-1836-orange-rose-velay-et-sa-fille',"Le recensement de 1836 : Rose et sa fille",
 "Rose Velay vit avec Rosine, sa fille née en 1816. Le recenseur écrit la situation en clair.",[70,190,950,420],
 [('epoux','Rose',"6227. Velay Rose, couturière, fille, 46 ans","« Fille » : elle ne s’est pas mariée.",[[80,252,890,290]]),
  ('epoux','Rosine',"6228. Velay Rosine, taffetassière, 20 ans","Née Françoise en 1816, au Pont-Neuf.",[[80,292,890,335]]),
  ('parent','La remarque',"fille naturelle de la précédente","",[[760,285,920,335]])],
 mots=[['Taffetassière',"Elle tisse le taffetas, une étoffe de soie."],['Fille naturelle',"Née hors mariage."]])
R('recensement-1841-orange-antoine-velay-et-marie-coste',"Le recensement de 1841 : Antoine et sa seconde femme",
 "Rue des Carmes, Antoine le tisserand vit seul avec sa femme. Les enfants sont partis.",[60,190,880,420],
 [('lieu','La rue',"Suite de la rue des Carmes","",[[270,200,700,235]]),
  ('epoux','Antoine',"2634. Velay Antoine, tisserand, homme marié","",[[75,340,740,372]]),
  ('epoux','Sa femme',"2635. Coste Thérèse, sa femme","Marie Thérèse Coste, née à Orsan.",[[75,372,740,406]])])
R('recensement-1841-orange-faubourg-de-pourtoules-esprit-velay',"Le recensement de 1841 : Esprit, imprimeur d’indiennes",
 "Au faubourg de Pourtoules, Esprit a laissé le métier à tisser pour l’impression des tissus. Il est appelé Antoine.",[140,200,960,950],
 [('lieu','La rue',"Suite du faubourg de Pourtoules","",[[300,215,700,250]]),
  ('epoux','Esprit',"2024. Velay Antoine, imprimeur d’indiennes","Son prénom d’usage est Antoine.",[[165,845,880,878]]),
  ('epoux','Élisabeth',"2025. Saumade Élisabeth, sa femme","Le recenseur la note sous son nom de naissance.",[[165,878,880,910]]),
  ('parent','Le fils',"2026. Velay, fils","Antoine Roch, 14 ans.",[[165,910,880,944]])])
R('recensement-1841-orange-rue-des-sept-cantons-pierre-velay',"Le recensement de 1841 : Pierre et Rose",
 "Pierre, le frère d’Esprit, vit rue des Sept-Cantons avec sa femme, Rose Echevin.",[40,590,840,1060],
 [('lieu','La rue',"Rue des Sept-Cantons","",[[240,590,500,630]]),
  ('epoux','Pierre',"2452. Velay Pierre, tisserand","",[[50,978,730,1010]]),
  ('epoux','Rose',"2453. Echevin Rose, sa femme","",[[50,1010,730,1042]])])
R('recensement-1841-orange-rue-du-fond-du-sac-jeanne-velay',"Le recensement de 1841 : Jeanne, couturière",
 "La sœur d’Esprit vit alors seule rue du Fond-du-Sac.",[130,200,950,1070],
 [('lieu','La rue',"Suite de la rue du Fond-du-Sac","",[[300,212,720,248]]),
  ('epoux','Jeanne',"498. Velay Jeanne, couturière, fille","",[[150,968,880,1000]])])
R('recensement-1841-orange-rue-de-l-eveche-rose-velay',"Le recensement de 1841 : Rose, rue de l’Évêché",
 "Cinq ans après, Rose Velay est toujours couturière. Elle n’est plus notée avec sa fille.",[40,180,700,1080],
 [('lieu','La rue',"Suite de la rue de l’Évêché","",[[290,190,580,222]]),
  ('epoux','Rose',"275. Velay Rose, couturière, fille","",[[60,1016,650,1050]])])
R('recensement-1846-orange-rue-des-carmes-pierre-velay',"Le recensement de 1846 : Pierre, rue des Carmes",
 "Pierre et Rose sont revenus rue des Carmes, avec deux enfants.",[100,240,850,540],
 [('lieu','La rue',"Rue des Carmes","",[[115,262,205,298]]),
  ('epoux','Pierre',"2705. Velay Pierre, tisserand, 30 ans","",[[207,393,815,423]]),
  ('epoux','Rose',"2706. Echevin Rose, sa femme, 28 ans","",[[207,424,815,454]]),
  ('parent','Les enfants',"2707. Velay Julien, 4 ans ; 2708. Velay Jeanne, 2 ans","",[[207,455,815,510]])])
R('recensement-1851-orange-rue-du-pont-neuf-esprit-velay-page1',"Le recensement de 1851 : Esprit, rue du Pont-Neuf",
 "Esprit est redevenu tisserand. Sa famille commence au bas de cette page et continue sur la suivante.",[40,380,520,720],
 [('epoux','Esprit',"2490. Velay Antoine, tisserand, homme marié, 49 ans","Le recenseur l’appelle par son second prénom.",[[168,656,490,684]])])
R('recensement-1851-orange-rue-du-pont-neuf-esprit-velay-page2',"Le recensement de 1851 : Élisabeth et Roch",
 "La suite du ménage d’Esprit : sa femme et leur fils.",[40,20,520,230],
 [('epoux','Élisabeth',"2491. Saumade Élisabeth, couturière, 47 ans","",[[172,87,500,111]]),
  ('parent','Le fils',"2492. Velay Roche, serrurier, 23 ans","Antoine Roch, l’ancêtre de Camille.",[[172,111,500,134]])])
R('recensement-1851-orange-pierre-vellein-rose-echevin',"Le recensement de 1851 : la famille de Pierre",
 "Pierre, Rose et deux enfants, toujours au Pont-Neuf, rue des Carmes. Le recenseur écrit « Vellein ».",[60,360,520,520],
 [('epoux','Pierre',"Vellein Pierre, tisserand, 35 ans","",[[168,411,495,431]]),
  ('epoux','Rose',"Echevin Rose","",[[168,431,495,451]]),
  ('parent','Les enfants',"Vellein Julien, 9 ans ; Vellein Jeanne, 7 ans","",[[168,451,495,490]])])
R('recensement-vedene-1861-buisson',"Vedène, 1861 : les Buisson",
 "La famille de Rosalie, la seconde femme d’Antoine Roch, habite Vedène trois ans avant le mariage. Le père est mécanicien chez M. Verdet.",[90,990,730,1190],
 [('parent','Le père',"82. Buisson Claude, mécanicien chez M. Verdet, 42 ans","",[[145,1020,690,1057]]),
  ('parent','La mère',"83. Saumade Suzanne, femme Buisson, 50 ans","La sœur d’Élisabeth Saumade, la mère d’Antoine Roch. Rosalie est donc sa cousine germaine.",[[145,1058,690,1096]]),
  ('epoux','La fille',"84. Buisson Rosine, leur fille, 17 ans","Sans doute Rosalie, mariée en 1864.",[[145,1097,690,1129]]),
  ('parent','Le fils',"85. Buisson Gabriel, leur fils, 12 ans","",[[145,1131,690,1167]])])

# ---------- les recensements des Alpes : Pourchy à Agnielles, Uzès à La Faurie
R('recensement-1841-agnielles',"Agnielles, 1841 : les Pourchy",
 "Le ménage de Pierre Michel Pourchy et de Marie Pinet. Auguste n’y est pas encore : il naît en décembre.",[50,60,480,400],
 [('parent','Le père',"95. Pourchin Pierre Michel, cultivateur","",[[102,241,390,257]]),
  ('parent','La mère',"96. Pinet, sa femme, Marie","",[[102,259,390,275]]),
  ('epoux','Les enfants',"97 à 99. Pourchin fils Pierre, Joseph, Marie","",[[102,277,390,328]])])
R('recensement-1846-agnielles',"Agnielles, 1846 : Auguste a cinq ans",
 "Première fois qu’Auguste, le père de Joséphine, apparaît dans un recensement.",[50,60,480,420],
 [('parent','Les parents',"122. Pourchi Pierre, cultivateur, 41 ans ; 123. Marie, sa femme, 37 ans","",[[180,163,415,197]]),
  ('parent','Les aînés',"124 à 126. Marie, 12 ans ; Joseph, 11 ans ; Pierre, 7 ans","",[[180,198,415,250]]),
  ('epoux','Auguste',"127. Pourchi Auguste, fils, 5 ans","",[[180,252,415,270]])])
R('recensement-1856-la-faurie',"La Faurie, 1856 : les Uzès",
 "Au hameau de Notre-Dame, le ménage d’Étienne Uzès et de Louise Grimaud.",[200,960,860,1140],
 [('parent','Le père',"24. Uzès Étienne, cultivateur, chef de ménage, 40 ans","Les âges du recensement sont approximatifs : il en a 36.",[[300,1003,800,1033]]),
  ('parent','La mère',"25. Grimaud Louise, sa femme, 49 ans","",[[300,1035,800,1065]]),
  ('epoux','La fille',"26. Uzès Zéline (lecture incertaine), leur fille, 10 ans","Très probablement Angélique, la future femme d’Auguste Pourchy.",[[300,1066,800,1096]]),
  ('parent','Le fils',"27. Uzès Joseph, leur fils, 1 an","Jean Étienne Joseph, né en 1854. Il meurt à l’automne.",[[300,1097,800,1128]])])
R('recensement-1861-la-faurie',"La Faurie, 1861 : Angélique a treize ans",
 "Cinq ans plus tard, il ne reste qu’Angélique à la maison.",[150,640,850,840],
 [('parent','Les parents',"16. Uzès Étienne, cultivateur, 41 ans ; 17. Grimaud, sa femme, Louise, 50 ans","",[[350,720,820,780]]),
  ('epoux','Angélique',"18. Uzès Angéline, leur fille, 13 ans","Le prénom est bien celui de la future mère de Joséphine.",[[350,781,820,812]])])
R('recensement-1861-agnielles',"Agnielles, 1861 : Pierre et sa mère",
 "Le grand frère d’Auguste tient la maison, avec sa femme et leur mère veuve.",[490,20,940,260],
 [('parent','Le frère',"1. Pourchi Pierre, cultivateur, chef de ménage, 25 ans","",[[590,109,852,125]]),
  ('parent','Sa femme',"2. Piot Rosalie, sa femme, 25 ans","",[[590,126,852,140]]),
  ('epoux','Leur mère',"3. Pinet Marie, leur mère, 56 ans, veuve","La mère d’Auguste.",[[590,141,852,157]])])
R('recensement-1866-agnielles',"Agnielles, 1866 : le début du ménage de Pierre",
 "Le ménage de Pierre Pourchy commence à la dernière ligne de la page et continue sur la suivante.",[500,520,940,660],
 [('parent','Le frère',"30. Pourci Pierre, cultivateur, chef de ménage, 28 ans","Auguste n’y est plus.",[[590,631,856,649]])])
R('recensement-1866-agnielles-suite',"Agnielles, 1866 : la suite",
 "Les deux premières lignes de la page terminent le ménage de Pierre.",[50,40,480,240],
 [('parent','La fille',"1. Pourci Marie, fille du précédent, 4 ans","",[[200,129,442,146]]),
  ('epoux','La grand-mère',"2. Pinet Marie, mère du chef de ménage, veuve","La mère d’Auguste vit toujours à Agnielles.",[[200,147,442,165]])])
R('recensement-1872-agnielles',"Agnielles, 1872 : Pierre et Eugénie",
 "Le second ménage de Pierre Pourchy, avec quatre enfants. Auguste, lui, est parti.",[40,260,480,430],
 [('parent','Les parents',"69. Pourchy Pierre, cultivateur, 33 ans ; 70. Dumas Eugénie, sa femme, 34 ans","",[[96,292,422,332]]),
  ('epoux','Les enfants',"71 à 74. Marie, 11 ans ; Émélie, 6 ans ; Auguste, 3 ans ; Agnès, 1 an","Auguste est le neveu : Pierre Auguste, né en 1869.",[[96,333,422,412]])])

# ---------- les fiches militaires
MIL=[['Fiche matricule',"Le dossier militaire de chaque homme : état civil, description et services."],['Conseil de révision',"Visite qui dit si le jeune homme est bon pour l’armée."]]
V('registre-matricule-marius-claude-velay-frere-jules',"La fiche militaire de Marius Claude",
 "Le frère de Jules s’engage à vingt ans dans la marine comme mécanicien, puis entre au chemin de fer.",[480,30,900,630],
 [('epoux','Le nom',"Velay Marius Claude","",[[519,59,739,98]]),
  ('date','La naissance',"Né le 10 décembre 1864 à Orange, mécanicien","",[[522,117,740,135]]),
  ('parent','Les parents',"fils d’Antoine Roch et de Buisson Rosalie Claudine, domiciliés à Orange","",[[522,158,740,180]]),
  ('temoin','La marine',"Engagé volontaire, aux équipages de la flotte, à la mairie d’Avignon le 10 mars 1885","Mécanicien, puis quartier-maître, l’équivalent de caporal dans la marine.",[[520,275,742,333]]),
  ('parent','Le chemin de fer',"ajusteur au chemin de fer PLM, puis chauffeur à Avignon","Le PLM reliait Paris à la Méditerranée.",[[540,403,740,440]]),
  ('date','La fin',"Libéré du service militaire le 10 mars 1910","",[[540,598,740,612]])],
 apports=[['Lu',"La naissance, les parents, la marine et le chemin de fer."]],mots=MIL)
V('registre-matricule-paul-auguste-velay-frere-jules',"La fiche militaire de Paul Auguste",
 "Le dernier frère de Jules, trop petit pour l’armée à vingt ans. En 1915, il est fondé de pouvoirs à la trésorerie de Carcassonne.",[0,0,520,1180],
 [('epoux','Le nom',"Velay Paul Auguste","",[[60,105,400,200]]),
  ('date','La naissance',"Né le 30 août 1872 à Orange, résidant à Avignon, comptable","",[[50,235,467,310]]),
  ('parent','Les parents',"fils de feu Antoine Roch et de Buisson Rosalie Claudine, domiciliés à Avignon","Antoine Roch est mort en 1888.",[[50,312,467,340]]),
  ('temoin','L’armée',"Ajourné pour défaut de taille en 1893 et 1894. Exempté en 1895","Il mesure environ 1,48 m.",[[50,425,467,470]]),
  ('temoin','En 1914',"Classé service auxiliaire pour « faiblesse » par le conseil de révision de l’Aude","",[[57,864,412,912]]),
  ('lieu','Carcassonne',"Classé non disponible de la trésorerie générale de l’Aude comme fondé de pouvoirs, le 14 janvier 1915","Un fondé de pouvoirs signe à la place du trésorier.",[[57,995,412,1036]])],
 apports=[['Lu',"La naissance, les parents, la taille et le métier à Carcassonne."]],mots=MIL)
V('tirage-uzes-1840',"Jean Étienne au tirage au sort de 1840",
 "La liste des jeunes gens du canton de Barcillonnette, l’année des vingt ans. Le père d’Angélique y est.",[230,260,960,560],
 [('epoux','Le nom',"8. Uzès Jean Étienne","Le numéro tiré au sort est le 8.",[[318,365,550,500]]),
  ('date','La naissance',"Né le 27 février 1820 à Vitrolles","",[[493,365,552,520]]),
  ('parent','Les parents',"fils de Simon et de Robert Marie, domiciliés à Vitrolles","",[[555,475,715,530]]),
  ('temoin','La décision',"propre au service","",[[912,372,960,416]])],
 apports=[['Lu',"La naissance et les parents."]],mots=[['Tirage au sort',"Le numéro tiré décidait qui partait à l’armée."]])
V('matricule-felix-antoine-vellein-classe-1898',"La fiche militaire de Félix Antoine",
 "Un fils de Julien, cousin de Jules : jardinier à Orange, parti au génie en 1899 et vite réformé.",[220,60,900,1060],
 [('epoux','Le nom',"Vellein Félix Antoine","",[[300,75,535,150]]),
  ('date','La naissance',"Né le 24 mars 1878 à Orange, jardinier horticulteur","Il mesure 1,72 m.",[[255,197,672,267]]),
  ('parent','Les parents',"fils de Julien et de Menu Marie Louise, domiciliés à Orange","Julien est le fils de Pierre, le frère d’Esprit.",[[255,268,672,288]]),
  ('temoin','Le génie',"Parti pour le 7e régiment du génie le 16 novembre 1899. Réformé en décembre pour sa vue","",[[278,482,670,580]]),
  ('temoin','La suite',"Exempté en 1914, puis maintenu en 1917, pour raisons de santé","",[[268,950,621,1046]])],
 apports=[['Lu',"La naissance, les parents, le métier et le parcours."]],mots=MIL)

# ---------- le cadastre d'Agnielles
CAD=[['Cadastre',"Plan et registres qui disent qui possède chaque parcelle, pour l’impôt."],['Folio',"Page du registre : un compte par propriétaire."]]
V('cadastre-pinet-registre-1',"Le compte de Jacques Pinet",
 "Un Jacques Pinet possède des champs à Agnielles. Sa parenté avec Marie Pinet n’est pas établie.",[505,50,940,700],
 [('parent','Le propriétaire',"Pinet Jacques, à Agnielles","Le nom est au milieu de la page.",[[532,365,636,400]])],
 apports=[['Lu',"Le nom du propriétaire."],['Pas établi',"Son lien avec Marie Pinet."]],mots=CAD)
V('cadastre-pinet-registre-2',"Le compte de Jacques Pinet, suite",
 "Le même compte continue à la page suivante.",[40,50,500,700],
 [('parent','Le propriétaire',"Suite de Pinet Jacques, à Agnielles","",[[80,315,178,358]])],
 apports=[['Lu',"Le nom du propriétaire."]],mots=CAD)
V('cadastre-pierre-michel-pourchy-suite',"Le compte des héritiers de Pierre Michel Pourchy, suite",
 "La suite du compte, avec la maison du village. Pierre Michel est mort, ses héritiers gardent la maison.",[0,40,500,300],
 [('parent','Le compte',"Suite du folio 293, au nom de Pourchy Pierre Michel (les hoirs), à Agnielles","« Les hoirs » : les héritiers.",[[89,98,184,170]]),
  ('lieu','La maison',"D 1175, le Village, maison","La maison de la famille, sous l’église.",[[200,159,320,186]])],
 apports=[['Lu',"Le nom du compte et la maison."]],mots=CAD)
V('cadastre-pierre-pourchi',"Le compte de Pierre Pourchi",
 "Des terres passent à Pierre Pourchi en 1901. C’est très probablement le frère d’Auguste.",[40,40,500,650],
 [('parent','Le propriétaire',"Pourchi Pierre","",[[91,98,182,143]]),
  ('date','L’année',"Suite du folio 234, 1901","",[[92,98,215,116]])],
 apports=[['Très probable',"Que ce soit le frère d’Auguste."]],mots=CAD)
V('cadastre-pierre-pourchi-salon',"Pierre Pourchi, parti à Salon",
 "Le compte d’un Pierre Pourchi qui habite désormais Salon, dans les Bouches-du-Rhône.",[40,40,500,650],
 [('parent','Le propriétaire',"Pourchi Pierre, à Salon (Bouches-du-Rhône), auparavant à Agnielles","Très probablement le frère d’Auguste, parti comme lui vers la plaine.",[[91,107,186,142]])],
 apports=[['Lu',"Le nom et la nouvelle adresse."]],mots=CAD)
V('cadastre-agnielles-plan',"Le plan d’Agnielles en 1828",
 "Le village, au bord de la rivière. La maison des Pourchy, D 1175, est juste sous l’église.",[760,590,910,690],
 [('lieu','L’église',"L’église, dans son enclos rond","",[[851,641,864,652]])],
 apports=[['Lu',"Le plan et l’église."],['Pas lisible',"Le numéro de la maison, trop petit sur cette copie."]],mots=CAD)

# ---------- les annonces de mariage (bans)
BANS=[['Bans',"Annonces du mariage, faites à la porte de la mairie, pour que chacun puisse s’y opposer."]]
V('bans-velay-combe-1855',"Les bans du premier mariage d’Antoine Roch",
 "En août 1855, Avignon annonce le mariage d’Antoine Roch, employé au chemin de fer, avec Julie Marie Combe.",[60,365,500,600],
 [('date','La date',"le dimanche douze août mil huit cent cinquante-cinq","",[[170,366,495,385]]),
  ('epoux','Le marié',"Antoine Roch Velay, employé au chemin de fer, né à Orange","",[[180,457,495,492],[68,420,156,466]]),
  ('parent','Ses parents',"fils majeur d’Esprit Antoine Velay, employé au chemin de fer, et d’Élisabeth Saumade","Le père travaille lui aussi au chemin de fer.",[[180,492,495,518]]),
  ('epoux','La mariée',"demoiselle Julie Marie Combe, sans profession, rue Petite Saunerie","",[[180,524,495,560]]),
  ('parent','Ses parents',"fille de Jean-Baptiste Combe, employé à la préfecture, et d’Anne Marguerite Allier (lecture incertaine)","",[[180,562,495,594]])],
 apports=[['Lu',"Les futurs mariés, leurs métiers et leurs parents."]],mots=BANS)
V('bans-velay-buisson-1864',"Les bans du second mariage d’Antoine Roch",
 "Veuf, Antoine Roch annonce en janvier 1864 son mariage avec Rosalie Claudine Buisson, de Vedène.",[110,690,950,1150],
 [('date','La date',"le dimanche trois janvier mil huit cent soixante-quatre","",[[300,692,945,752]]),
  ('epoux','Le marié',"Antoine Roch Velay, mécanicien au chemin de fer, né et domicilié à Orange","",[[300,885,945,945],[120,752,300,940]]),
  ('parent','Ses parents et sa première femme',"fils de feu Esprit Antoine Velay et d’Élisabeth Saumade, veuf de Marie Julie Combe","",[[300,945,945,1015]]),
  ('epoux','La mariée',"demoiselle Rosalie Claudine Buisson, née à Avignon, domiciliée à Vedène","",[[300,1042,945,1090]]),
  ('parent','Ses parents',"fille de Claude Lacroix Buisson, mécanicien, et de défunte Suzanne Saumade","Suzanne est la sœur d’Élisabeth : les mariés sont cousins germains.",[[300,1092,945,1140]])],
 apports=[['Lu',"Les futurs mariés et leurs parents."],['Lu ailleurs',"Suzanne est la sœur d’Élisabeth Saumade (acte de décès de 1863)."]],mots=BANS)
V('bans-velay-pourchy-1896',"Les bans de Jules et Joséphine",
 "En novembre 1896, Veynes annonce deux fois le mariage de Jules, employé au chemin de fer, avec Joséphine Pourchy.",[60,0,900,590],
 [('date','Première annonce',"le quinze novembre mil huit cent quatre-vingt-seize","La seconde annonce, à droite en haut, est du 22.",[[173,408,495,428]]),
  ('epoux','Le marié',"Jules Louis Velay, 28 ans, employé au chemin de fer, domicilié à Veynes","",[[173,455,495,485],[76,428,170,486]]),
  ('parent','Ses parents',"fils de feu Antoine Roch Velay, mécanicien, et de Rosalie Claudine Buisson","Antoine Roch est mort en 1888.",[[173,486,495,514]]),
  ('epoux','La mariée',"demoiselle Joséphine Marie Pourchy, 21 ans, couturière, à Reillanne","",[[173,515,495,530]]),
  ('parent','Ses parents',"fille de Jean Auguste Pourchy, poseur au chemin de fer, et de Thercide Angélique Uzet","Le poseur répare la voie.",[[173,531,495,562]]),
  ('date','Seconde annonce',"N° 48, 2e publication, le 22 novembre","Le même texte, une semaine après.",[[503,47,585,110]])],
 apports=[['Lu',"Les futurs mariés, leurs métiers et leurs parents."]],mots=BANS)
V('publication-buisson-saumade-1841',"Les bans des parents de Rosalie",
 "En décembre 1841, Avignon annonce le mariage de Claude Lacroix Buisson, ouvrier serrurier venu de Mâcon, avec Suzanne Saumade.",[60,70,500,290],
 [('date','La date',"le dimanche dix-neuf décembre mil huit cent quarante-et-un","",[[170,70,495,92]]),
  ('epoux','Le marié',"Claude Lacroix Buisson, ouvrier serrurier, né à Mâcon, rue Four de la Terre","",[[168,144,495,178],[84,122,165,168]]),
  ('parent','Ses parents',"fils de feu Louis Buisson, tonnelier, et de Claudine Charcasset, à Saint-Clément-lès-Mâcon","La famille vient de Saône-et-Loire.",[[165,178,495,210]]),
  ('epoux','La mariée',"demoiselle Suzanne Saumade, couturière, née à Orange","La sœur d’Élisabeth.",[[168,215,495,247]]),
  ('parent','Ses parents',"fille de feu Jean Saumade, serrurier, et de défunte Jeanne Rouvier","Les mêmes parents qu’Élisabeth.",[[168,247,495,280]])],
 apports=[['Lu',"Les futurs mariés et leurs parents."]],mots=BANS)

# ---------- les mariages d'Orange
MAR=[['Feu',"Se dit d’une personne décédée."],['Majeur',"Qui a l’âge de se marier sans la permission des parents."]]
def M(fe,titre,resume,cadre,passages,n=1,apports=None,mots=MAR):
    V(fe,titre,resume,cadre,passages,n=n,apports=apports or [['Lu',"Les mariés, leurs âges, leurs métiers et leurs parents."]],mots=mots)
M('mariage-julien-vellein-marie-elisabeth-combe-orange-1865-02-22',"Le premier mariage de Julien",
 "Julien, le fils de Pierre, jardinier, épouse Marie Élisabeth Combe en février 1865. Antoine Roch est témoin.",[60,20,950,1340],
 [('date','La date',"L’an mil huit cent soixante-cinq, le vingt-deux février","",[[265,32,930,62]]),
  ('epoux','Le marié',"Julien Vellein, jardinier, né à Orange le 9 janvier 1842","",[[265,165,930,228],[80,25,235,272]]),
  ('parent','Ses parents',"fils de feu Pierre Vellein, mort en octobre 1863, et de Rose Echevin, présente","",[[265,230,930,312]]),
  ('epoux','La mariée',"Marie Élisabeth Combe, couturière, née à Orange le 23 octobre 1845","",[[265,314,930,378]]),
  ('parent','Ses parents',"fille de Pierre Combe, jardinier, et de Marie Joséphine Julian","",[[265,380,930,460]]),
  ('temoin','Le cousin témoin',"Roch Vellein, mécanicien, trente-six ans","Antoine Roch, l’ancêtre de Camille.",[[265,985,930,1015]]),
  ('parent','La signature',"Vellein","",[[300,1285,420,1320]])])
M('mariage-julien-vellein-marie-louise-menu-orange-1876-07-05',"Le second mariage de Julien",
 "Veuf depuis moins d’un an, Julien épouse Marie Louise Menu en juillet 1876.",[55,60,950,1400],
 [('date','La date',"L’an mil huit cent soixante-seize et le cinq juillet","",[[280,88,930,112]]),
  ('epoux','Le marié',"Julien Vellein, jardinier, né à Orange le 9 janvier 1842","",[[265,188,930,232],[75,262,205,362]]),
  ('parent','Sa première femme',"veuf de Marie Élisabeth Combe, morte le 8 septembre 1875","",[[265,234,930,305]]),
  ('parent','Ses parents',"fils de feu Pierre Vellein et de Rose Echevin","",[[265,308,930,424]]),
  ('epoux','La mariée',"Marie Louise Menu, couturière, née à Orange le 23 mars 1853","",[[265,428,930,488],[70,494,205,550]]),
  ('parent','Ses parents',"fille de Joseph Menu, cultivateur, et de Claire Chièze","",[[265,490,930,556]]),
  ('temoin','Les témoins',"quatre habitants d’Orange, dont un coiffeur et un chapelier","",[[260,1030,930,1112]])])
M('mariage-marius-velay-marie-dominique-orange-1891-05-30',"Le mariage de Marius Claude",
 "Le frère de Jules, employé au chemin de fer, se marie à Orange en mai 1891. Julien, le cousin, est témoin.",[80,80,960,1270],
 [('date','La date',"L’an mil huit cent quatre-vingt-onze et le trente mai","",[[300,108,940,162]]),
  ('epoux','Le marié',"Marius Claude Velay, employé au chemin de fer, né à Orange le 10 décembre 1864","",[[290,202,940,265],[130,100,280,305]]),
  ('parent','Ses parents',"fils de feu Antoine Roch Velay et de Rosalie Claudine Buisson, sa veuve","",[[290,268,940,352]]),
  ('epoux','La mariée',"Marie Joséphine Henriette Dominique, née à Orange","Couturière, d’après l’arbre.",[[290,355,940,410]]),
  ('parent','Ses parents',"fille d’Henri Dominique et d’Anne Adrienne Martin, sa mère morte","",[[290,414,940,522]]),
  ('temoin','Le cousin témoin',"Julien Vellein, jardinier","",[[295,878,940,915]]),
  ('parent','Les signatures',"Velay Marius, Joséphine Dominique, Henri Dominique, Rosalie Velay","La mère du marié signe de sa main.",[[300,1045,900,1180]])])
M('mariage-pierre-vellein-rose-echevin-orange-1838-04-18',"Le mariage de Pierre et de Rose",
 "Pierre, le frère d’Esprit, épouse Rose Echevin en avril 1838. Ils auront neuf enfants.",[130,30,980,1290],
 [('date','La date',"le dix-huit avril mil huit cent trente-huit, à neuf heures du soir","",[[325,35,970,95]]),
  ('epoux','Le marié',"Pierre Vellein, tisserand, né à Orange le 13 avril 1817","",[[325,168,970,250],[150,35,310,255]]),
  ('parent','Ses parents',"fils d’Antoine Vellein, tisserand, et de feu Anne Marguerite Gazet, morte le 12 novembre 1832","",[[325,252,970,370]]),
  ('epoux','La mariée',"Rose Echevin, ouvrière en soie, née à Orange le 3 février 1819","",[[325,372,970,452]]),
  ('parent','Ses parents',"fille d’Antoine Raymond Echevin, agriculteur, et de Rose Lert (lecture incertaine)","",[[325,454,970,532]]),
  ('parent','Les signatures',"Vellein","",[[370,1155,570,1250]])],
 mots=MAR+[['Ouvrière en soie',"Elle travaille la soie, une activité importante à Orange."]])
M('mariage-antoine-jacques-vellein-marie-coste-orange-1833-07-08-page1',"Le remariage d’Antoine Jacques",
 "Veuf depuis huit mois, Antoine Jacques, tisserand, épouse Marie Coste, domestique, en juillet 1833.",[60,360,960,1340],
 [('date','La date',"L’an mil huit cent trente-trois et le huit juillet","",[[265,375,930,440]]),
  ('epoux','Le marié',"Antoine Jacques Vellein, tisserand, né à Orange le 1er juin 1780","",[[265,500,930,625],[62,465,235,700]]),
  ('parent','Sa première femme',"veuf d’Anne Marguerite Gazet, morte à Orange le 12 novembre 1832","",[[265,626,930,682]]),
  ('parent','Ses parents',"fils de feu Jacques Vellein et d’Esprite Berbiguier, morts en 1823 et en 1817","",[[265,684,930,760]]),
  ('epoux','La mariée',"Marie Coste, domestique, née à Orsan (Gard) le 31 mai 1793","",[[265,815,930,922]]),
  ('parent','Ses parents',"fille de feu André Coste et de Rose Coste, à Bagnols","",[[265,925,930,1008]]),
  ('temoin','Le consentement',"la mère consent par un acte reçu chez Me Balmelle, notaire à Cavillargues","",[[265,1012,930,1078]])])
M('mariage-antoine-jacques-vellein-marie-coste-orange-1833-07-08-page2',"Le remariage d’Antoine Jacques, la fin",
 "La page qui termine l’acte : les témoins et la grande signature d’Antoine.",[260,60,960,610],
 [('epoux','Le mariage',"Antoine Jacques Vellein et Marie Coste sont unis par le mariage","",[[270,118,940,195]]),
  ('temoin','Les témoins',"Barthélemy Bizot, coutelier ; Jean Pinguet, tisserand ; Pierre Antoine Loursac, menuisier ; Claude Soubeyras, tisserand","Pinguet était déjà témoin à la naissance d’Antoine Roch.",[[270,210,940,410]]),
  ('parent','Elle ne signe pas',"non l’épouse, qui a dit ne savoir signer","",[[270,412,940,458]]),
  ('parent','La signature',"Vellein","Antoine signe en grandes lettres détachées.",[[315,478,505,530]])],
 n=1,apports=[['Lu',"Les témoins et la signature d’Antoine."]],mots=[])

# ---------- les Saumade de Pompignan (Gard)
SAU=[['Vicaire',"Le prêtre qui seconde le curé."],['Parrin, marrine',"Parrain et marraine, dans la langue du Midi."]]
def P_(fe,titre,resume,cadre,passages,apports=None,mots=SAU,n=1,suf=''):
    V(fe,titre,resume,cadre,passages,n=n,suf=suf,apports=apports or [['Lu',"Les passages surlignés."]],mots=mots)
P_('bapteme-gratie-saumade-1642',"Le baptême de Gratie Saumade",
 "En mars 1642, à Pompignan, Antoine Saumade et Jeanne Alary font baptiser une fille.",[60,60,505,260],
 [('date','La date',"L’an mil six cent quarante-deux et le quatrième jour du mois de mars","",[[140,92,500,150]]),
  ('epoux','L’enfant',"a été baptisée Gratie Saumade","",[[135,138,500,162]]),
  ('parent','Les parents',"fille d’Antoine [Saumade] et Jeanne Alary","Le curé écrit « Jaune Alari ».",[[135,160,500,184]]),
  ('temoin','Parrain et marraine',"le parrin Pierre Couret, la marrine Gratie Bruguière","L’enfant reçoit le prénom de sa marraine.",[[135,184,500,224]])])
P_('bapteme-antoine-saumade-1665',"Le baptême d’Antoine Saumade",
 "Antoine naît le 2 avril 1665 et est baptisé le 7. Il est le fils de Louis et de Françoise Bouvier.",[545,225,880,340],
 [('date','La naissance',"Le second avril est né","",[[560,243,720,262]]),
  ('epoux','L’enfant',"Anth[oine] Saumade, fils légitime","",[[720,243,878,262]]),
  ('parent','Les parents',"de Louis et Françoise Bouvière, de Guillauman","Guillauman est le mas de la famille.",[[558,262,878,281]]),
  ('date','Le baptême',"et a été baptisé le 7e du courant","",[[558,281,878,297]]),
  ('temoin','Parrain et marraine',"son parrain Anth[oine] Saumade, sa marraine Cath[erine] Cavalière","",[[558,298,878,317]])])
P_('bapteme-louis-saumade-1697',"Le baptême de Louis Saumade",
 "L’aîné connu d’Antoine et de Marie Granier, baptisé en janvier 1697.",[495,165,955,285],
 [('date','La date',"l’an mil six cent quatre-vingt dix-sept et le dix-septième janvier","",[[565,176,945,200]]),
  ('epoux','L’enfant',"baptisé Louis Saumade, né le onzième dudit mois","",[[562,200,945,222],[500,192,555,232]]),
  ('parent','Les parents',"fils d’Antoine et de Marie Granier, sa femme","",[[562,212,945,232]]),
  ('temoin','Parrain et marraine',"son parrain Louis Saumade, sa marraine Marguerite Teyssèdre de Ferrières","",[[562,220,945,250]]),
  ('parent','Les signatures',"Saumade, Granier","La famille sait signer.",[[600,248,925,280]])])
P_('bapteme-antoine-saumade-1699',"Le baptême d’Antoine Saumade, en 1699",
 "Un autre fils d’Antoine, baptisé en octobre 1699. La marge dit qu’il meurt en août 1707, à sept ans.",[495,245,950,360],
 [('date','La date',"l’an mil six cent quatre-vingt dix-neuf, le sept d’octobre est né","",[[570,262,945,282]]),
  ('epoux','L’enfant',"Antoine Saumade","",[[570,276,780,296],[500,252,575,292]]),
  ('parent','Les parents',"fils de Louis et Marie Granier, sa femme, de Guillauman","Le curé se trompe : le père est Antoine, Louis est le grand-père.",[[700,276,945,298]]),
  ('temoin','Parrain et marraine',"son parrain le sieur Jean Granier de Ferrières, sa marraine Jeanne Alary sa grand-mère","Jeanne est en fait son arrière-grand-mère.",[[570,294,945,320]]),
  ('parent','Les signatures',"Saumade, Granier","",[[640,322,940,352]])])
P_('bapteme-joseph-saumade-1714',"Le baptême de Joseph Saumade",
 "Joseph, fils d’Antoine et de Marie Granier, naît en janvier 1714. Il aura deux fils, Jean et Joseph.",[80,130,505,245],
 [('date','La naissance',"Le 28 de jan[vier] de l’an 1714 est né","",[[195,154,350,176]]),
  ('epoux','L’enfant',"Joseph Saumade","",[[350,154,500,176],[95,142,192,176]]),
  ('parent','Les parents',"fils [d’Antoine] et Marie Granier, sa femme","",[[195,168,500,190]]),
  ('temoin','Parrain et marraine',"son parrain Louis Saumade, sa marraine Jeanne Garone","",[[195,182,500,215]])])
P_('mariage-roussel-saumade-1636',"Le mariage de Françoise Saumade",
 "Le plus vieil acte de la famille Saumade, en latin : en 1636, Françoise épouse Étienne Roussel.",[60,60,520,590],
 [('date','Le premier ban',"Anno millesimo sexcentesimo trigesimo sexto et die quarta mensis maii","« L’an 1636, le 4 mai » : première annonce.",[[135,78,505,126]]),
  ('epoux','Le marié',"Stephanum Roussel, filium Joannis et Joannae Barinae","Étienne Roussel, fils de Jean et de Jeanne Barin.",[[135,145,515,180]]),
  ('epoux','La mariée',"Franciscam Saumade, filiam quondam Joannis et Gratiae","Françoise, fille de feu Jean Saumade et de Gratie.",[[135,180,515,218]]),
  ('date','Le mariage',"die decima octava mensis Junii","Le 18 juin.",[[135,310,515,352]]),
  ('temoin','Les témoins',"Pierre Roussel et Antoine Barin","",[[135,470,515,535]]),
  ('temoin','Le prêtre',"Bernardus, vicarius","Le vicaire Bernard.",[[200,538,500,580]])],
 mots=[['Quondam',"« Feu », en latin."],['Ban',"Annonce du mariage à l’église."]])

# ---------- les Saumade au XVIIIe siècle (Pompignan) et les Dufour (Claret)
P_('bapteme-jean-saumade-1746',"Le baptême de Jean Saumade",
 "Jean, fils de Joseph Saumade, cardeur, naît en octobre 1746. L’acte commence en bas de la page.",[510,500,895,562],
 [('epoux','L’enfant',"Bapt[ême] de Jean Saumade","Dans la marge.",[[515,512,600,540]]),
  ('date','La date',"L’an mil sept cens quarante six et le vingt et six octobre","",[[596,511,893,524]]),
  ('parent','Le père',"a été baptisé Jean Saumade né le jour d’hier, fils naturel et légitime de Joseph Saumade, cardeur de Pompignan","Le cardeur démêle la laine avant qu’on la file. La mère est nommée à la page suivante.",[[594,523,893,552]])],
 mots=[['Cardeur',"Ouvrier qui démêle la laine."]])
P_('bapteme-jean-saumade-1746',"La suite du baptême de Jean",
 "La page suivante nomme la mère et les parrain et marraine.",[100,0,520,110],
 [('parent','La mère',"et de Marguerite Baume Frezol","",[[190,32,440,48]]),
  ('temoin','Parrain et marraine',"son parrain Jean Saumade son oncle, ménager de Guillauman ; sa marraine Claire Baume Frezol sa tante","",[[190,48,520,76]]),
  ('parent','Les signatures',"Saumade, Saumade","La famille signe.",[[375,78,505,102]])],n=2,suf='-suite',mots=[])
P_('bapteme-joseph-saumade-1748',"Le baptême de Joseph Saumade, le menuisier",
 "Deux ans après Jean, Joseph naît en décembre 1748. Il sera menuisier à Claret, et c’est l’ancêtre des Saumade d’Orange.",[505,215,900,335],
 [('epoux','L’enfant',"B. de Joseph Saumade","Dans la marge.",[[505,226,575,258]]),
  ('date','La date',"L’an mil sept cens quarante huit et le deuxième de décembre","",[[585,226,895,246]]),
  ('parent','Les parents',"Joseph, fils de Joseph Saumade, cardeur, et de Marguerite Baume Frezol","",[[585,244,895,270]]),
  ('temoin','Parrain et marraine',"son parrain Jean François Pépin, fermier à Valflaunès ; sa marraine Jeanne Aurières sa cousine","",[[590,268,895,305]])],
 mots=[['Cardeur',"Ouvrier qui démêle la laine."],['Illittéré',"Qui ne sait pas signer."]])
P_('bapteme-marie-rose-dufour-1772',"Le baptême de Marie Rose Dufour",
 "En août 1772, à Claret, Joseph Saumade est parrain de la fille de Guillaume Dufour, aubergiste. L’acte commence en bas de la page de gauche.",[20,30,960,610],
 [('epoux','L’enfant',"a été baptisée Marie Rose, née le jour d’hier","",[[70,542,490,566]]),
  ('parent','Les parents',"fille de Guillaume Dufour, aubergiste, et de Marguerite Vitte","",[[70,564,490,590]]),
  ('temoin','Le parrain',"Joseph Saumade, menuisier","L’homme qui épousera Marie Dufour, sa sœur.",[[550,42,750,62]]),
  ('temoin','La marraine',"Marie Dufour, germaine de la baptisée","« Germaine » : sa sœur.",[[750,42,945,82]]),
  ('parent','Les signatures',"Dufour, Saumade","",[[700,100,925,122]])],
 mots=[['Germaine',"Sœur de sang."]])
P_('bapteme-marie-rose-dufour-1789',"Le baptême d’une autre Marie Rose Dufour",
 "En décembre 1789, Marie Dufour, femme de Joseph Saumade, est marraine. C’est la dernière fois qu’on la voit vivante.",[505,200,955,335],
 [('epoux','L’enfant',"a été baptisée Marie Rose, née le trente du mois dernier","",[[550,205,950,232]]),
  ('parent','Les parents',"fille de Joseph Dufour, fermier de la métairie de Millargues, et de Marie Teissier","",[[550,230,950,262]]),
  ('temoin','Le parrain',"Jean Saumade, fermier du mas Neuf","",[[550,262,950,280]]),
  ('temoin','La marraine',"Marie Dufour, épouse de Joseph Saumade, menuisier","",[[550,276,950,302]]),
  ('parent','La signature',"Saumade","",[[820,300,940,322]])],mots=[['Métairie',"Ferme louée à un fermier."]])
P_('mariage-saumade-senegat-1793',"Le second mariage de Joseph Saumade",
 "Le 8 septembre 1793, sous la République, Joseph Saumade, menuisier veuf, épouse Marguerite Sénégat. L’acte commence en bas de page.",[490,700,985,810],
 [('date','La date',"L’an mil sept cent quatre vingt treize et le huit septembre, l’an second de la République","",[[500,704,975,732]]),
  ('epoux','Le marié',"Joseph Saumade, menuisier, âgé de quarante-cinq ans, natif de Pompignan","",[[500,728,975,756]]),
  ('parent','Ses parents',"habitant à Claret, fils de Joseph Saumade, fermier de la métairie de Millargues","",[[500,754,975,808]])],
 mots=[['L’an second',"La deuxième année de la République, 1793."]])
P_('mariage-saumade-senegat-1793',"La mariée, Marguerite Sénégat",
 "La page suivante nomme la mère du marié et la mariée.",[10,20,500,390],
 [('parent','La mère du marié',"et de Marguerite Baume Frezol","",[[15,25,360,48]]),
  ('epoux','La mariée',"a été marié avec Marguerite Sénégat, âgée de trente-sept ans, native de Montpellier","",[[15,46,475,108]]),
  ('temoin','Les témoins',"des habitants de Claret, dont un tisserand de cadis et un aubergiste","Le cadis est un drap de laine.",[[15,110,475,188]]),
  ('parent','Les signatures',"Sénégat, Saumade","",[[25,315,170,350]])],n=2,suf='-suite',mots=[['Cadis',"Drap de laine grossier."]])

# ---------- Rasteau : les Colombet, Fauriol, Chaumard (en latin)
RA=[['Latin',"Les curés de Rasteau écrivent en latin jusqu’au XVIIIe siècle."],['Celebratum fuit matrimonium',"« Le mariage a été célébré »."]]
P_('mariage-colombet-bremond-1665',"Le mariage d’Esprit Colombet et Marguerite Bremond",
 "En octobre 1665, à Rasteau, Esprit Colombet épouse Marguerite Bremond.",[30,295,500,465],
 [('date','La date',"Anno quo supra, mense octobris","« La même année, au mois d’octobre ».",[[105,315,490,335]]),
  ('epoux','Le marié',"Spiritum Colombet, filium naturalem et legitimum Christophori et Elizabeth [Gouarde]","Esprit, fils de Christophe Colombet et d’Élisabeth Girard.",[[135,335,490,372],[38,335,115,396]]),
  ('epoux','La mariée',"honestam Margaretam Bremond, filiam Claudij","Marguerite, fille de Claude Bremond.",[[135,360,490,398]]),
  ('temoin','Les témoins',"Esprit Bourgeaud et Pierre Fauriol","",[[135,415,490,450]])],mots=RA)
P_('mariage-fauriol-mourier-1666',"Le mariage de Pierre Fauriol et Jeanne Mourier",
 "Le 9 août 1666, Pierre, venu du village de Buisson, épouse Jeanne Mourier de Rasteau.",[30,540,500,700],
 [('date','La date',"die nona Augusti","« Le 9 août ».",[[195,552,300,575]]),
  ('epoux','Le marié',"Petrum Fauriau, filium Claudij et Catharinae [Aubert], loci Buissonij","Pierre, fils de Claude et de Catherine, du village de Buisson.",[[138,572,492,622],[38,562,128,615]]),
  ('epoux','La mariée',"honestam filiam Joannam Mouriere, filiam Petri et Margaretae Mancipe","Jeanne, fille de Pierre Mourier et de Marguerite Mancip.",[[138,620,492,658]]),
  ('temoin','Les témoins',"Henri Mancip et Barthélemy Bremond","",[[138,668,492,700]])],mots=RA)
P_('mariage-colombet-ducret-1679',"Le second mariage d’Esprit Colombet",
 "En février 1679, Esprit, veuf, épouse Marguerite Ducret, veuve de Valréas.",[500,495,960,670],
 [('date','La date',"die vigesima prima februarij","« Le 21 février », de la même année 1679.",[[680,497,915,522]]),
  ('epoux','Le marié',"Spiritum Colombet, viduum, filium Christophori et Elizabeth Giraude","Esprit, veuf, fils de Christophe et d’Élisabeth.",[[595,522,955,578],[515,515,605,575]]),
  ('epoux','La mariée',"Margaretam Ducrette, viduam Valreacij","Marguerite, veuve, de Valréas.",[[700,548,955,575]]),
  ('temoin','Les témoins',"Jean Bourgeaud et Antoine Bremond","Antoine Bremond est fils de Claude, comme sa première femme : sans doute le frère de celle-ci.",[[595,622,955,662]])],mots=RA+[['Viduus',"« Veuf »."]])
P_('mariage-chaumard-fauriol-1686',"Le mariage de François Chaumard et Clémence Fauriol",
 "Le 26 septembre 1686, François, venu de Chaudebonne dans la Drôme, épouse Clémence Fauriol.",[30,125,500,312],
 [('date','La date',"die vigesima sexta 7bris","« Le 26 septembre ».",[[140,132,490,162]]),
  ('epoux','Le marié',"Franciscum Chaumard, filium Martini et Margaretae [Neyron], Chaudebonnae in Delphinatu","François, fils de Martin et de Marguerite, de Chaudebonne en Dauphiné.",[[140,162,490,215],[38,160,130,226]]),
  ('epoux','La mariée',"Clementiam Fauriol, filiam Petri et Joannae Mourier","Clémence, fille de Pierre et de Jeanne.",[[140,215,490,255]]),
  ('temoin','Les témoins',"Charles Bremond, Antoine Isnard, Antoine Mancip","",[[140,265,490,300]])],mots=RA)
BL=RA+[['Baptisata, baptisatus',"« Baptisée », « baptisé »."],['Patrinus, matrina',"Parrain et marraine."]]
P_('bapteme-clemence-fauriol-1667',"Le baptême de Clémence Fauriol",
 "Le 1er décembre 1667, Pierre Fauriol et Jeanne Mourier font baptiser leur fille Clémence.",[35,185,500,300],
 [('date','La date',"Eodem anno et die prima Decembris","« La même année, le 1er décembre ».",[[140,193,490,213]]),
  ('epoux','L’enfant',"Clementia Faurielle, filia naturalis nec non legitima","Clémence, fille légitime.",[[140,213,490,234],[40,205,140,268]]),
  ('parent','Les parents',"Petri et Joannae Mouriere coniugum","De Pierre et de Jeanne Mourier, mariés.",[[140,233,490,252]]),
  ('temoin','Le parrain',"Claudius Bremond notarius","Claude Bremond, notaire du village.",[[140,252,490,268]])],mots=BL)
P_('bapteme-christophe-colombet-1674',"Le baptême de Christophe Colombet",
 "En avril 1674 naît Christophe, fils d’Esprit Colombet et de Marguerite Bremond.",[35,370,500,500],
 [('date','La date',"Anno quo supra et die prima mensis Aprilis","« La même année, le 1er avril ».",[[140,378,490,398]]),
  ('epoux','L’enfant',"Christophorus Collombet, filius naturalis nec non legitimus","Christophe, fils légitime.",[[140,396,490,420],[40,405,135,480]]),
  ('parent','Les parents',"Spiritus et Margaretae Bremonde coniugum","D’Esprit et de Marguerite Bremond.",[[140,418,490,440]]),
  ('temoin','Parrain et marraine',"Anthonius Bremond, Claudij filius ; Joanna Bommenelle","Antoine Bremond, fils de Claude, et Jeanne Bommenel.",[[140,438,490,485]])],mots=BL)
P_('bapteme-magdeleine-chaumard-1690',"Le baptême de Magdeleine Chaumard",
 "En janvier 1690, François Chaumard et Clémence Fauriol font baptiser leur fille Magdeleine.",[505,295,985,410],
 [('date','La date',"die duodecima Januarij","« Le 12 janvier ».",[[605,298,965,318]]),
  ('epoux','L’enfant',"Magdalena Chaumard, filia naturalis et legitima","",[[595,318,965,348],[505,318,600,355]]),
  ('parent','Les parents',"Francisci et Clementiae Fauriol coniugum","",[[605,348,965,366]]),
  ('temoin','Parrain et marraine',"Antonius Girard ; Magdalena Mege","",[[605,366,965,390]])],mots=BL)
P_('bapteme-anne-marie-colombet-1716',"Le baptême d’Anne Marie Colombet",
 "En mars 1716 naît la première des filles Colombet que l’arbre connaît.",[505,260,990,400],
 [('date','La date',"die decima quinta martij","« Le 15 mars ».",[[605,262,965,285]]),
  ('epoux','L’enfant',"Anna Maria Colombet, filia naturalis et legitima","",[[605,283,965,316],[525,268,605,335]]),
  ('parent','Les parents',"Christophori et Magdalenae Chaumart coniugum","",[[605,314,965,338]]),
  ('temoin','Parrain et marraine',"Joseph Bremond ; Anna Aubert","",[[605,336,965,375]])],mots=BL)
P_('bapteme-marie-magdeleine-colombet-1719',"Le baptême de Marie Magdeleine Colombet",
 "Le 15 janvier 1719, Christophe et Magdeleine font baptiser Marie Magdeleine, qui sera la mère d’Esprite Berbiguier.",[505,30,990,230],
 [('date','La date',"Anno Domini millesimo septingentesimo decimo nono et die decima quinta Januarij","« L’an 1719, le 15 janvier ».",[[600,35,970,95]]),
  ('epoux','L’enfant',"Maria Magdalena Colombet, filia naturalis et legitima","",[[600,95,970,135],[515,60,610,170]]),
  ('parent','Les parents',"Christophori et Magdalena Chaumar coniugum","",[[600,135,970,165]]),
  ('temoin','Parrain et marraine',"Joseph Bommenel, faber ferrarius ; Gabriela Rol","Joseph Bommenel, forgeron, et Gabrielle Rol.",[[600,165,970,205]])],mots=BL+[['Faber ferrarius',"« Forgeron »."]])

# ---------- Orange : les Berbiguier ; La Faurie : les Grimaud ; Vienne : les Vellay
OR=[['Illettré',"Qui ne sait pas signer."],['Naturelle et légitime',"Née des deux époux mariés."]]
P_('bapteme-elisabeth-berbiguier-1721',"Le baptême d’Élisabeth Berbiguier",
 "En avril 1721, à Orange, Esprit Berbiguier et Esprite Compagre font baptiser Élisabeth, la sœur d’Antoine.",[500,95,945,310],
 [('date','La date',"le treizième avril de l’année mille sept cent vingt-un","",[[610,100,940,160]]),
  ('epoux','L’enfant',"a été baptisée Élisabeth Berbeguier","",[[610,158,940,188],[505,130,605,178]]),
  ('parent','Les parents',"fille naturelle et légitime d’Esprit Berbeguier et de Esprite Compagre","",[[610,190,940,235]]),
  ('date','La naissance',"née le jour d’hier sur les neuf heures du soir","",[[610,235,940,262]]),
  ('temoin','Parrain et marraine',"Joseph Michel et demoiselle Élisabeth [Catrin] (lecture incertaine)","",[[610,262,940,305]])],mots=OR)
P_('bapteme-esprite-berbiguier-1745',"Le baptême d’Esprite Berbiguier",
 "Le 10 décembre 1745, à Orange. Esprite est très probablement la femme de Jacques Velay.",[540,205,950,325],
 [('epoux','L’enfant',"Esprite Berbiguier, fille naturelle et légitime","",[[580,213,940,235]]),
  ('parent','Les parents',"d’Antoine Berbiguier et de Marie Magdelaine Colombet","La mère est celle baptisée à Rasteau en 1719.",[[580,235,940,258]]),
  ('date','La date',"née hier, a été baptisée le dixième décembre","",[[580,258,940,278]]),
  ('temoin','Parrain et marraine',"Esprit Berbiguier et demoiselle Catherine Berbiguier, tous illettrés","",[[580,278,940,318]])],mots=OR)
P_('mariage-grimaud-roux-1805',"Le mariage de Jean Pierre Grimaud et Marie Madeleine Roux",
 "Le 29 janvier 1805, à la mairie de La Faurie. Ce sont les parents de Louise Grimaud.",[525,240,985,700],
 [('date','La date',"Du neuf pluviôse an treize","Le 29 janvier 1805.",[[640,245,960,270]]),
  ('epoux','Le marié',"Jean Pierre Grimaud, fils de Jean et de Louise Laurent, cultivateur","",[[598,270,975,298],[528,318,600,425]]),
  ('epoux','La mariée',"Marie Madeleine Roux, fille de feu Pierre et de Marguerite Bermond","",[[598,298,975,332]]),
  ('parent','Les parents présents',"Jean Grimaud, père du marié, et Marguerite Bermond, mère de la mariée","",[[598,457,975,490]]),
  ('temoin','Les témoins',"Jean Pierre Girard, Jean Garnier, Jean Joseph Antoine Bernard et un autre","",[[598,500,975,548]]),
  ('parent','Les signatures',"Jean Grimaud, Jean Garnier, Pierre Girard","La famille signe.",[[580,628,960,658]])],
 mots=[['Pluviôse',"Mois du calendrier républicain, janvier-février."]])
VI=[['Vellet, Velley, Vellein',"Le même nom : chaque curé l’écrit comme il l’entend."],['Ayeul',"Grand-père."]]
P_('naissance-francoise-vellay-1739',"Le baptême de Françoise Vellay",
 "En février 1739, à Vienne, la première fille connue de Claude et de Pernette Rossillion.",[100,220,520,330],
 [('date','La date',"Le quatrième de février [1739], née et baptisée le 5","",[[200,222,505,236]]),
  ('epoux','L’enfant',"Françoise Vellet, fille naturelle et légitime","",[[195,236,505,250],[100,248,190,298]]),
  ('parent','Les parents',"de Claude Vellet, vigneron, et de Pernette Rossillion","",[[195,251,505,267]]),
  ('temoin','Le parrain',"Louis Vellet son aïeul paternel","Le grand-père, Louis.",[[195,267,505,282]]),
  ('temoin','La marraine',"Françoise Barbier, veuve de feu Jean Rossillion, son aïeule maternelle","La grand-mère maternelle.",[[195,283,505,314]])],mots=VI)
P_('naissance-louise-vellay-1740',"Le baptême de Louise Vellay",
 "En novembre 1740, à Vienne, naît la seconde fille connue.",[525,260,1000,395],
 [('date','La date',"Le septième dudit mois, née et baptisée","Le 7 novembre 1740.",[[660,262,962,282]]),
  ('epoux','L’enfant',"Louise Velley, fille naturelle et légitime de Claude Velley","",[[625,280,962,300],[535,292,605,350]]),
  ('parent','Les parents',"vigneron, et de Pernette Rossillion, ses père et mère","",[[625,300,962,320]]),
  ('temoin','Le parrain',"Jean Quillier (lecture incertaine), vigneron","",[[625,320,962,337]]),
  ('temoin','La marraine',"Louise Rossillion, fille de feu Jean Rossillion, sa tante maternelle","",[[625,338,962,372]])],mots=VI)
P_('naissance-claudine-vellay-1743',"Le baptême de Claudine Vellay",
 "En février 1743, à Vienne, le curé écrit cette fois « Vellein ».",[90,495,520,625],
 [('date','La date',"Le cinquième dudit mois, née, et le 6 baptisée","Le 6 février 1743.",[[205,498,505,516]]),
  ('epoux','L’enfant',"Claudine Vellein, fille naturelle et légitime de Claude","",[[200,516,510,533],[100,520,192,582]]),
  ('parent','Les parents',"Vellein, vigneron, et de Pernette Rossillion","",[[200,533,510,556]]),
  ('temoin','Le parrain',"Philibert Vellein son oncle paternel","",[[200,556,510,582]]),
  ('temoin','La marraine',"Anne Eymer, fille de Laurent Eymer, vigneron","",[[200,583,510,602]])],mots=VI)
P_('mariage-philibert-vellay-rossillion-1744',"Le mariage de Philibert Vellay et Anne Rossillion",
 "Le 14 janvier 1744, à Vienne, Philibert épouse Anne, la sœur de sa belle-sœur.",[100,150,520,350],
 [('date','La date',"Ce mardi quatorzième de janvier [1744]","",[[200,155,515,172]]),
  ('epoux','Le marié',"Philibert Vellay, vigneron, fils de Louis, vigneron, et de Claudine Coche","",[[200,172,515,220],[105,182,202,290]]),
  ('epoux','La mariée',"Anne Rossillion, veuve de Jean Guillot, fille de feu Jean et de Françoise Barbier","Pernette, femme de Claude, est sa sœur.",[[200,224,515,276]]),
  ('temoin','Les témoins',"Claude Vellay, frère de l’époux, Jean Logre, François et Laurent Eymer","",[[200,278,515,325]])],mots=VI)

# ---------- les parents de Claude Buisson (Saône-et-Loire)
V('mariage-buisson-charcosset-1820',"Mâcon, 1820 : les parents de Claude Buisson",
 "Le 16 août 1820, un tonnelier veuf de 57 ans épouse une femme de 30 ans née à Tramayes. L’acte nomme leurs quatre parents.",[520,55,945,580],
 [('date','La date',"Du seize août an mil huit cent vingt","",[[585,62,935,80]]),
  ('epoux','Le marié',"Claude Louis Buisson, veuf de Catherine Burdin, 57 ans, né à Montagnat le 16 décembre 1763, tonnelier à Mâcon","L’acte place Montagnat dans le Jura. La commune de ce nom est dans l’Ain.",[[585,83,935,122]]),
  ('parent','Ses parents',"fils de défunt Pierre Buisson, cultivateur à Montagnat, et de Marie Greffot","La fin du nom de la mère se lit mal.",[[585,122,935,150]]),
  ('epoux','La mariée',"demoiselle Claudine Charcosset, 30 ans, née à Tramayes le 13 juin 1790","",[[585,151,935,185]]),
  ('parent','Ses parents',"fille de défunt Jean Charcosset, tailleur de pierres à Tramayes, et de Benoîte Duvernay, vivante","",[[585,186,935,213]]),
  ('parent','La mère consent',"le consentement de la mère de l’épouse, par acte reçu chez un notaire à Mâcon","",[[590,265,935,293]]),
  ('temoin','Les témoins',"Un agent de police, un concierge et deux garçons de bureau","Des employés de la ville, pas des parents.",[[588,398,935,478]]),
  ('epoux','Les signatures',"les époux qui ont déclaré ne le savoir","Aucun des deux ne sait signer.",[[583,551,810,566]])],
 apports=[['Lu',"Les mariés, leurs âges, leurs lieux de naissance et leurs quatre parents."],['Lecture incertaine',"Le nom Greffot."]],mots=MAR)

V('bapteme-claudine-charcosset-1790',"Tramayes, 1790 : le baptême de Claudine",
 "Claudine Charcosset est baptisée à Tramayes le jour de sa naissance. Son acte est sur la page de droite, vers le bas.",[530,285,880,370],
 [('epoux','L’enfant',"Claudine, fille légitime de Jean Charcosset et de Benoîte Duvernay","",[[535,290,862,316],[468,290,522,335]]),
  ('date','La date',"est née et a été baptisée le treize juin mil sept cent quatre-vingt-dix","Le mariage de 1820 donne la même date.",[[600,303,865,317],[535,316,680,329]]),
  ('temoin','Parrain et marraine',"Le parrain Jean Larochette, la marraine Claudine Luquet","La marraine signe, pas le parrain.",[[680,316,862,329],[535,327,862,345]])],
 apports=[['Lu',"Les parents et la date."],['Lecture incertaine',"Le nom du parrain."]],mots=[['Légitime',"Né de parents mariés."]])

V('naissance-marius-velay-1907',"Avignon, 1907 : la naissance de Marius",
 "Jules Velay déclare son troisième fils le jour même. L’acte prouve que Marius est le frère d’Auguste et de Paul.",[5,60,995,720],
 [('epoux','L’enfant',"Velay Marius Jean","Son nom, dans la marge et dans l’acte.",[[35,120,225,215],[715,385,945,412]]),
  ('date','La naissance',"né aujourd’hui à dix heures et demie du matin","Le 23 juin 1907.",[[285,82,975,110],[620,270,975,292],[240,298,630,322]]),
  ('lieu','La maison',"en sa maison, Chemin des Sources","La famille y est encore au recensement de 1911.",[[630,298,975,322],[238,328,330,352]]),
  ('parent','Le père',"Jules Louis Velay, ajusteur mécanicien aux Rotondes, âgé de trente huit ans","Les rotondes sont les bâtiments où le chemin de fer abrite ses locomotives.",[[740,175,975,200],[240,205,975,232],[240,236,430,262]]),
  ('parent','La mère',"Marie Joséphine Pourchy, couturière, son épouse, âgée de trente un ans","",[[560,328,975,354],[240,358,720,384]]),
  ('temoin','Les témoins',"Charles Brun, publiciste, et Étienne Favier, employé","",[[240,455,975,520]]),
  ('date','Son mariage',"marié à Avignon le 7.9.46 avec Éléonore Francine Midavaine","Ajouté en marge.",[[20,235,232,340]]),
  ('date','Sa mort',"Décédé à Avignon, Vaucluse, le 8 janvier 1988","Mention portée le 15 janvier 1988.",[[30,352,238,570]])],
 apports=[['Lu',"La date, l’heure, l’adresse, les parents et les mentions en marge."]],mots=[['Publiciste',"Homme qui écrit dans les journaux ou s’occupe de publicité."]])
V('naissance-suzanne-velay-1915',"Avignon, 1915 : la naissance de Suzanne",
 "Suzanne naît dix-sept ans après Auguste, pendant la guerre. Son acte prouve qu’elle est la fille de Jules et de Marie Joséphine.",[5,5,985,745],
 [('epoux','L’enfant',"Suzanne Renée Augustine, du sexe féminin","",[[305,178,725,204],[5,230,235,320]]),
  ('date','La naissance',"Le douze février mil neuf cent quinze à six heures du matin","",[[320,112,975,142],[240,146,470,172]]),
  ('lieu','La maison',"est née chemin des Sources, rue Krüger","La même rue que ses frères.",[[470,146,975,172],[240,178,300,204]]),
  ('parent','Le père',"de Jules Louis Velay, quarante cinq ans, ajusteur mécanicien au Dépôt","Le dépôt des locomotives du chemin de fer.",[[240,208,975,234],[240,240,525,266]]),
  ('parent','La mère',"et de Marie Joséphine Pourchy, trente neuf ans, sans profession, son épouse","",[[540,240,975,266],[240,270,900,296]]),
  ('temoin','Les témoins',"Jean Éraclite, employé au chemin de fer, et Cyrille Boutoury, employé à la mairie","Le nom du premier se lit mal.",[[240,388,975,468]]),
  ('date','Son mariage',"Mariée à Avignon le 5 avril 1947 avec Tullio Aldo Carlo Cesa","Ajouté en marge.",[[20,462,235,532]]),
  ('date','Sa mort',"Décédée le 30 juillet 1995 à Barbentane","Mention portée le 15 août 1995.",[[238,12,625,102]])],
 apports=[['Lu',"La date, l’adresse, les parents et les mentions en marge."],['Lecture incertaine',"Le nom du premier témoin."]])
V('naissance-paul-velay-1899',"Avignon, 1899 : la naissance de Paul",
 "Jules Velay déclare son deuxième fils le lendemain de sa naissance. La famille habite alors 6, rue Bon Martinet.",[0,0,1000,781],
 [('epoux', 'L’enfant', 'Velay Paul Baptistin Gabriel', 'Son nom, dans la marge et dans l’acte.', [[5, 56, 192, 114], [206, 449, 554, 486]]),
  ('date', 'La déclaration', 'L’an mil huit cent quatre-vingt-dix-neuf et le vingt-quatre octobre', 'Faite à 9 h 45, le lendemain de la naissance.', [[202, 103, 963, 142], [198, 141, 558, 174]]),
  ('date', 'La naissance', 'né hier, à deux heures et demie du soir', 'Donc le 23 octobre 1899 à 14 h 30.', [[202, 306, 640, 341]]),
  ('lieu', 'La maison', 'en sa maison, rue Bon Martinet, 6', 'Une adresse que l’on ne connaissait pas encore.', [[645, 311, 980, 346], [202, 346, 455, 379]]),
  ('parent', 'Le père', 'le sieur Jules Louis Velay, ajusteur-mécanicien, âgé de trente ans', '', [[640, 205, 980, 239], [202, 233, 980, 270]]),
  ('parent', 'La mère', 'Marie Joséphine Pourchy, son épouse, sans profession, âgée de vingt-quatre ans', '', [[599, 344, 980, 379], [206, 375, 980, 410], [206, 407, 459, 442]]),
  ('temoin', 'Les témoins', 'Casimir Gallet, maçon, 51 ans, et Louis Carias, cordonnier, 55 ans', '', [[558, 480, 980, 517], [202, 510, 996, 548], [202, 542, 822, 579]]),
  ('temoin', 'Les signatures', 'Velay, Gallet, Carias, Jacob adj[oint]', 'Jules signe de sa main.', [[210, 691, 938, 765]]),
  ('date', 'Son mariage', 'Marié à Avignon le 19 août 1926 avec Suzanne Eugénie Sanitas', 'Ajouté en marge, sous le timbre.', [[0, 126, 210, 296]]),
  ('date', 'Sa mort', 'Décédé à Saint-Rémy-de-Provence le 1er novembre 1982', 'Mention portée le 8 novembre 1982.', [[4, 525, 215, 653]])],
 apports=[['Lu',"La date, l’heure, l’adresse, les parents et les mentions en marge."]])
V('deces-suzanne-velay-1995',"Barbentane, 1995 : la mort de Suzanne",
 "Suzanne meurt à 80 ans dans sa maison de Barbentane. L’acte redit ses parents et le nom de son mari.",[0,0,1000,389],
 [('epoux', 'La défunte', 'Suzanne, Renée, Augustine Velay', '', [[788, 32, 986, 56], [246, 56, 505, 78], [10, 102, 125, 170]]),
  ('date', 'Sa mort', 'Le trente juillet 1995, seize heures', 'Le 30 juillet 1995 à 16 h.', [[361, 8, 986, 32], [246, 32, 377, 55]]),
  ('lieu', 'Sa maison', '2, rue Pujade, à Barbentane', 'Elle meurt chez elle.', [[519, 32, 714, 55], [512, 56, 986, 78], [246, 78, 377, 101]]),
  ('lieu', 'Son métier', 'modiste en retraite', 'Elle était déjà modiste au recensement de 1931.', [[377, 78, 585, 101]]),
  ('date', 'Sa naissance', 'née à Avignon le douze février 1915', '', [[585, 78, 986, 101], [246, 101, 561, 124]]),
  ('parent', 'Ses parents', 'Fille de Jules Louis Velay et de Marie Josèphe Pourchy, époux décédés', '', [[594, 101, 986, 124], [246, 124, 854, 147]]),
  ('epoux', 'Son mari', 'Veuve de Tullio, Aldo, Caralo Cesa', 'L’acte écrit « Caralo » pour Carlo. Il est mort avant elle.', [[863, 124, 986, 147], [246, 147, 561, 171]]),
  ('temoin', 'La déclaration', 'Dressé le premier août 1995 sur la déclaration de François […]', 'Faite le surlendemain. Le nom de famille et l’adresse du déclarant sont masqués.', [[361, 193, 986, 217], [246, 217, 986, 240], [246, 240, 580, 263]]),
  ('temoin', 'Le maire', 'Hubert Ginoux, maire de Barbentane', '', [[467, 332, 986, 356]])],
 apports=[['Lu',"L’adresse, l’heure, son métier, ses parents et son veuvage."]])

# Archives municipales d'Avignon, lues le 28/12 (recensements, conscrits, actes)
V('recensement-1901-avignon-chemin-des-sources-jules-velay',"Avignon, 1901 : Jules chemin des Sources",
 "Jules et Marie vivent au n° 13 du chemin des Sources avec leurs deux premiers fils.",[105,80,905,400],
 [('epoux','Jules',"Velay Jules Louis, 31, chef de ménage, ajusteur","",[[185,248,905,282]]),
  ('epoux','Marie',"Pourchy Joséphine, 25, épouse","Le registre lui laisse son nom de jeune fille.",[[185,284,905,318]]),
  ('parent','Les fils',"Velay Auguste, 2 ans ; Velay Paul, 1 an","",[[185,320,905,385]]),
  ('lieu','La maison',"13","Le numéro de la maison sur le chemin des Sources.",[[106,324,142,348]])],
 apports=[['Lu',"Le foyer complet en 1901 et son adresse."]])
V('recensement-1901-avignon-rue-bon-martinet-rosalie-velay',"Avignon, 1901 : une Rosalie rue Bon Martinet",
 "Au 4, rue Bon Martinet, près de l’ancienne maison de Jules, vit seule une « Vélary Rosalie » de 57 ans.",[55,80,905,1285],
 [('doute','Rosalie',"Vélary Rosalie, 57, chef","Très probablement Rosalie Buisson, la mère de Jules, née en 1843. Le nom est écorché : ce n’est pas prouvé.",[[225,1186,700,1224]]),
  ('lieu','La rue',"Rue Bon Martinet","Paul est né au n° 6 de cette rue en 1899.",[[62,560,108,948]]),
  ('lieu','La maison',"4","",[[134,1228,160,1262]])],
 apports=[['Incertain',"Rosalie Buisson encore en vie à Avignon en 1901."]])
V('recensement-1906-avignon-chemin-des-sources-jules-velay',"Avignon, 1906 : toujours chemin des Sources",
 "Cinq ans plus tard, la famille est au n° 7 du chemin des Sources. Marie est couturière.",[55,55,890,1015],
 [('epoux','Jules',"Velay Jules, 1869, Orange, chef, ajusteur","",[[228,872,862,905]]),
  ('epoux','Marie',"Velay Joséphine, 1875, Veynes, épouse, couturière","",[[228,906,862,939]]),
  ('parent','Les fils',"Auguste, né en 1898 ; Paul, né à Avignon","L’année de naissance de Paul est mal écrite.",[[228,941,862,1006]]),
  ('lieu','La rue',"Chemin des Sources (gauche)","",[[72,590,142,965]])],
 apports=[['Lu',"Le foyer en 1906 et le métier de Marie."]])
V('liste-electorale-1921-avignon-velay',"Avignon, 1921 : les Velay sur la liste électorale",
 "Jules, deux de ses fils et son frère Marius Claude votent à Avignon.",[60,90,955,790],
 [('parent','Auguste',"Velay Auguste Claude Antoine, 21.2.98, Veynes, mécanicien PLM, Krüger (Sources)","",[[122,450,940,489]]),
  ('epoux','Jules',"Velay Jules, 4.5.69, Orange, ajusteur, chemin des Sources","",[[122,618,940,652]]),
  ('parent','Son frère',"Velay Marius Claude, 10.12.64, boulevard Sixte Isnard","",[[122,674,940,708]]),
  ('parent','Paul',"Velay Paul Baptistin Gabriel, 24.10.99, comptable, Krüger (Sources)","",[[122,730,940,766]])],
 apports=[['Lu',"Les métiers et les adresses en 1921."]],aide="Les deux autres Velay de la page, nés à Saint-Étienne-de-Lugdarès, ne sont pas reliés à la famille.")
V('recensement-1921-avignon-marius-claude-velay',"Avignon, 1921 : chez Marius Claude",
 "Le frère de Jules habite au 39, boulevard Sixte Isnard, avec sa femme et leur fille Paulette, notée « Claudine ».",[60,60,900,1100],
 [('epoux','Marius Claude',"Velay Marius, 1864, Orange, chef, représentant d’une assurance","",[[215,932,860,968]]),
  ('parent','Sa femme',"Joséphine, 1867, épouse","Marie Joséphine Dominique.",[[215,969,860,1004]]),
  ('parent','Leur fille',"Claudine, 1902, Avignon, couturière","C’est Paulette Henriette Claudia.",[[215,1005,860,1042]])],
 apports=[['Lu',"L’adresse, le métier de Marius Claude et celui de sa fille."]])
V('recensement-1926-avignon-impasse-boyer-velay',"Avignon, 1926 : impasse Boyer",
 "Toute la famille de Jules sous le même toit, avec la mère de Marie. Les autres habitants sont floutés.",[80,70,905,1035],
 [('epoux','Jules',"Velay Jules, 1869, Orange, chef, employé PLM","",[[262,350,900,385]]),
  ('epoux','Marie',"Joséphine, 1875, Veynes, épouse","",[[262,386,900,421]]),
  ('parent','Les enfants',"Auguste, Paul, Marius, Suzanne","Auguste est noté né en 1888 : c’est 1898.",[[262,422,900,568]]),
  ('parent','La mère de Marie',"Pourchy Angèle, 1868, Vitrolles, belle-mère","Angélique Uzest, née en 1848 et veuve depuis 1913. L’année 1868 est fausse.",[[262,570,900,608]]),
  ('doute','Un voisin',"Taxis Marie Clément, 1895, employé PLM","Sans doute le Clément Taxis que Paulette, cousine germaine des enfants, épouse en 1928.",[[262,950,900,985]]),
  ('lieu','La rue',"Impasse Boyer","Au quartier de la Trillade.",[[110,455,160,600]])],
 apports=[['Lu',"Le foyer en 1926 ; Angélique Uzest vivait encore."]])
V('deces-jean-auguste-pourchy-1913',"Avignon, 1913 : la mort de Jean Auguste Pourchy",
 "Le père de Marie meurt chez lui, tout près de chez sa fille, en septembre 1913.",[30,630,900,1260],
 [('epoux','Jean Auguste',"Pourchi Jean Auguste","Son nom, dans la marge.",[[42,672,205,775]]),
  ('date','La date',"Le dix-sept septembre mil neuf cent treize à quatre heures du matin","",[[240,715,890,775]]),
  ('lieu','Sa naissance',"né à Agnielles, Hautes-Alpes, le sept décembre mil huit cent quarante un, retraité du P.L.M.","",[[225,776,890,830]]),
  ('parent','Ses parents',"fils de Pierre Michel Pourchi et de Marie Pinet, décédés","",[[225,832,890,859]]),
  ('parent','Sa femme',"époux de Angèle Therside Uzest","",[[225,861,890,887]]),
  ('lieu','Sa maison',"décédé en son domicile, impasse Krüger, chemin des Sources","",[[225,889,890,915]]),
  ('temoin','Les déclarants',"Jean Eraclite et Joseph Clavel, employés","Jean Eraclite habitait à côté des Velay en 1906.",[[225,940,890,1000]])],
 apports=[['Lu',"La date et le lieu de sa mort, qu’on ne connaissait pas."]])
V('concession-saint-veran-marius-velay-1909',"Saint-Véran, 1909 : la concession de Marius Claude",
 "Le frère de Jules prend au cimetière d’Avignon une concession, devenue ensuite perpétuelle.",[0,60,505,300],
 [('epoux','La ligne',"836, 2.30, Velay Marius, mécanicien au P.L.M.","",[[20,277,325,293]]),
  ('lieu','La tombe',"Plate-bande Est ; passée perpétuelle n° 2888","Le registre des concessions perpétuelles n’est pas en ligne.",[[336,277,500,293]])],
 apports=[['Lu',"Une sépulture Velay à Saint-Véran."],['Incertain',"Rien ne dit que Jules y repose."]])
V('conscrits-1918-auguste-velay',"Avignon : Auguste sur la liste des conscrits, classe 1918",
 "À 18 ans, Auguste est recensé pour le service.",[55,20,990,110],
 [('epoux','Auguste',"Velay Auguste Claude Antoine, 21 février, Veynes","",[[66,33,283,72]]),
  ('parent','Ses parents',"Jules Louis et Pourchy Marie Joséphine","",[[284,38,500,68]]),
  ('lieu','Son adresse',"ch[emin] Sources r[ue] Krüger ; ajusteur","",[[520,35,682,88]])],
 apports=[['Lu',"Le métier et l’adresse vers 1916."]])
V('conscrits-1919-paul-velay',"Avignon : Paul sur la liste des conscrits, classe 1919",
 "Paul est recensé à son tour l’année suivante.",[30,500,965,600],
 [('epoux','Paul',"Velay Paul Baptistin Gabriel, 23 octobre","",[[55,556,332,584]]),
  ('parent','Ses parents',"Jules Louis et Marie Joséphine Pourchy","",[[343,553,495,592]]),
  ('lieu','Son adresse',"Bon Martinet, 6 rue Krüger","",[[502,556,668,584]])],
 apports=[['Lu',"La date de naissance du 23 octobre et l’adresse."]])
V('conscrits-1927-marius-jean-velay',"Avignon : Marius sur la liste des conscrits, classe 1927",
 "Marius est recensé en 1926 ou 1927 ; son adresse est corrigée en marge.",[65,290,720,385],
 [('epoux','Marius',"Velay Marius Jean, 23 juin 1907","",[[72,316,385,346]]),
  ('parent','Ses parents',"Jules Louis et Marie Joséphine Pourchy","",[[388,300,480,368]]),
  ('lieu','Son métier',"Ajusteur mécanicien ; chemin Boyer, route de la Trillade","Le chemin des Sources est barré.",[[495,292,700,370]])],
 apports=[['Lu',"Le métier et le déménagement."]])
V('naissance-marie-louise-velay-1894',"Avignon, 1894 : la naissance de Marie Louise",
 "Première fille connue de Marius Claude et de Marie Joséphine Dominique à Avignon.",[40,600,960,1200],
 [('epoux','L’enfant',"Velay Marie Louise Mireille","",[[80,640,265,770]]),
  ('date','La date',"le vingt-quatre avril mil huit cent quatre-vingt-quatorze, à sept heures du matin","",[[280,680,900,745]]),
  ('parent','Le père',"Marius Claude Velay, chauffeur, âgé de trente ans","",[[280,748,905,810]]),
  ('lieu','La maison',"chemin de la Boussace","",[[280,840,900,880]]),
  ('parent','La mère',"Marie Joséphine Dominique, vingt-six ans","",[[280,880,900,945]]),
  ('date','Son mariage',"Mariée à Avignon le 3 juin 1919 avec Georges Faye","Mention en marge.",[[78,775,270,875]]),
  ('date','Sa mort',"Décédée le 15 février 1983 à Montfavet","Mention en marge.",[[78,905,275,1090]])],
 apports=[['Lu',"Ses dates, son mariage et sa mort."]])
V('naissance-carmen-velay-1898',"Avignon, 1898 : la naissance de Carmen",
 "Carmen naît chemin des Sources, le quartier où Jules s’installe ensuite.",[80,690,945,1240],
 [('epoux','L’enfant',"Velay Carmen Lucienne","",[[105,715,305,805]]),
  ('date','La date',"le vingt-huit juillet ; née hier à une heure du soir","Donc le 27 juillet 1898.",[[310,730,935,790]]),
  ('parent','Le père',"Marius Claude Velay, employé au chemin de fer","",[[310,815,935,875]]),
  ('lieu','La maison',"chemin des Sources","",[[310,905,935,945]]),
  ('date','Son mariage',"Mariée à Avignon le 16 9bre 1920 avec Roger Marius Lacroix","« 9bre » veut dire novembre.",[[90,825,300,915]]),
  ('date','Sa mort',"Décédée à Avignon le 12 janvier 1980","",[[88,985,300,1065]])],
 apports=[['Lu',"Ses dates, son mariage et sa mort."]])
V('naissance-paulette-velay-1902',"Avignon, 1902 : la naissance de Paulette",
 "Troisième fille connue de Marius Claude à Avignon.",[90,90,945,710],
 [('epoux','L’enfant',"Velay Paulette Henriette Claudia","",[[105,150,325,232]]),
  ('date','La date',"le vingt juin mil neuf cent deux ; née hier à huit heures du matin","Donc le 19 juin.",[[330,148,940,200]]),
  ('parent','Le père',"Marius Claude Velay, employé au chemin de fer, trente-sept ans","",[[330,240,935,300]]),
  ('lieu','La maison',"boulevard Sixte Isnard","",[[330,345,940,385]]),
  ('date','Son mariage',"Mariée à Avignon le 9 juin 1928 avec Clément Taxis","",[[100,235,330,300]]),
  ('date','Sa mort',"Décédée à Montfavet le 6 juillet 1981","",[[98,368,322,478]])],
 apports=[['Lu',"Ses dates, son mariage et sa mort."]])
V('mariage-marie-louise-velay-faye-1919',"Avignon, 1919 : Auguste témoin au mariage de sa cousine",
 "Marie Louise épouse Georges Faye, mécanicien au chemin de fer. Auguste, 21 ans, est son premier témoin.",[55,90,930,1270],
 [('epoux','Le marié',"Georges Faye, mécanicien au chemin de fer, né à Valence le 15 décembre 1883","",[[270,262,915,378]]),
  ('epoux','La mariée',"Marie Louise Mireille Velay, sans profession, née à Avignon le 24 avril 1894","",[[270,404,915,490]]),
  ('parent','Ses parents',"Marius Claude Velay, retraité du chemin de fer, et Marie Joséphine Dominique","",[[268,492,915,578]]),
  ('temoin','Auguste',"Auguste Velay, ajusteur au P.L.M., âgé de vingt-un ans","Le fils aîné de Jules.",[[265,734,915,766]]),
  ('temoin','Les signatures',"Faye, M. Louise Velay, Velay, Joséphine Velay, Velay","La dernière signature Velay est sans doute celle d’Auguste.",[[252,1010,830,1260]])],
 apports=[['Lu',"Le mariage et le lien entre les deux familles."]])
V('mariage-carmen-velay-lacroix-1920',"Avignon, 1920 : le mariage de Carmen",
 "Carmen épouse Roger Lacroix. Georges Faye, le mari de sa sœur, est témoin.",[90,100,900,1230],
 [('date','La date',"L’an mil neuf cent vingt et le seize novembre","",[[262,128,895,180]]),
  ('epoux','Le marié',"Roger Marius Lacroix, employé au chemin de fer, né à Avignon le 30 décembre 1895","",[[262,215,895,290]]),
  ('epoux','La mariée',"Carmen Lucienne Velay, sans profession, née le 27 juillet 1898","",[[262,420,895,505]]),
  ('parent','Ses parents',"Marius Claude Velay, retraité du chemin de fer, et Marie Joséphine Dominique","",[[262,508,895,590]]),
  ('temoin','Le témoin',"Georges Faye, mécanicien au chemin de fer","Le beau-frère de la mariée.",[[262,818,895,848]]),
  ('temoin','Les signatures',"Lacroix, C. Velay, Velay, Joséphine Velay, Faye","",[[252,970,880,1215]])],
 apports=[['Lu',"Le mariage et ses témoins."]])
