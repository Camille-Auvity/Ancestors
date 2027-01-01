"""Pages de registres des récits (cadastre, recensements, actes, fiches), lues et surlignées.
Même principe que pieces.py, qui importe ce fichier. La date, le lieu, la cote et le lien viennent de feuilles.py.
Zone : [x0,haut,x1,bas], ou b(x0,y0,x1,y1,h) pour une ligne penchée. Mesures en pixels de l'image, multipliées par k."""
import os,glob,re
from PIL import Image,ImageFilter
from feuilles import FEUILLES
from pieces import d,F
Image.MAX_IMAGE_PIXELS=None
FE={x[0]:x for x in FEUILLES};PAPIER={};SP=F+'site/pieces/';SI=F+'site/source/images/feuilles/'
RB=F+'rapinat/maison-le-batteix/';BM=F+'beaujard/maisons/registres/';FV=F+'fins-de-vie/';AU=F+'auvity/'
b=lambda x0,y0,x1,y1,h=20:(x0,y0,x1,y1,h)
def cote_vue(c,vue):
    "Ajoute la vue à la cote, sauf si la cote la donne déjà (vue 12, vues 24 et 25)."
    vus={n for g in re.findall(r'\bvues? (\d+(?:(?: et | à |-)\d+)*)',c) for n in re.findall(r'\d+',g)}
    nums=set(re.findall(r'\d+',str(vue or '')))
    return c if not vue or (nums and nums<=vus) else f'{c}, vue {vue}'
def page(id,feuille,fichier,titre,cadre,resume,passages,lignes,k=1,qui='',date='',lieu='',mots=[],apports=[],aide='',cote=''):
    _,g,t,da,li,ks,no,co,vue,lien,n=FE[feuille];PAPIER.setdefault(feuille,id)      # le papier entier renvoie à la page expliquée
    d(id,fichier,titre,date or da,lieu or li or 'Châtelus-Malvaleix (Creuse)',qui or ks,cadre,resume,passages,lignes,cote_vue(cote or co,vue),lien,k,mots,apports,aide)
def montage(nom,morceaux,cache=()):
    """Met bout à bout des bandes de même largeur, prises dans des pages différentes (sans les voisins)."""
    s=SP+nom
    if not os.path.exists(s):
        ims=[Image.open(f).convert('RGB') for f,z in morceaux]
        for i,x0,y0,x1,y1 in cache:      # lignes de personnes peut-être vivantes : floutées
            m=ims[i].crop((x0,y0,x1,y1));ims[i].paste(m.resize((max(1,m.width//24),max(1,m.height//24)),Image.BOX).resize(m.size,Image.BICUBIC),(x0,y0))
        ims=[i.crop(z) for i,(f,z) in zip(ims,morceaux)];w=max(i.width for i in ims)
        o=Image.new('RGB',(w,sum(i.height for i in ims)+14*(len(ims)-1)),'white');y=0
        for i in ims:o.paste(i,(0,y));y+=i.height+14
        o.save(s,quality=92)
    y=0;r=[s]
    for f,z in morceaux:r.append((lambda z,y:lambda x0,y0,x1,y1,h=24:(x0-z[0],y0-z[1]+y,x1-z[0],y1-z[1]+y,h))(z,y));y+=z[3]-z[1]+14
    return r
BOUT="Ce sont les lignes de la famille, prises sur deux pages qui se suivent et mises bout à bout. Les pages entières sont dans « Actes »."
MR=[['Id., do',"Abréviations de « idem » et « dito » : la même chose que la ligne du dessus."],['Chef',"Le chef de ménage, celui au nom de qui la maison est comptée."]]
MC=[['Mutation',"L'année où le registre change le nom du propriétaire. C'est parfois un an ou plus après la vente ou l'héritage."]]

# ---------- Beaujard, les quatre maisons
page('verger-1866','recensement-nouzerines-1866',SI+'recensement-nouzerines-1866-1.jpg',"Le recensement de 1866 : trois générations au Verger",[165,115,985,810],
 "Tous les cinq ans, la mairie écrit le nom de chaque habitant, maison par maison. Les Beaujard sont dans la deuxième maison du Verger.",
 [('gabriel','epoux','Le grand-père',"Beaujard Gabriel, cultivateur, chef de ménage, 71 ans","Il est veuf : le chiffre 1 est dans la colonne des veufs.",[b(300,606,890,592,14)]),
  ('antoine','epoux','Le fils',"Beaujard Antoine, cultivateur, son fils, 44 ans","",[b(300,641,890,627,14)]),
  ('jeanne','epoux','La belle-fille',"Ladet Jeanne, son épouse, 38 ans","",[b(300,679,890,663,14)]),
  ('enfants','parent','Les petits-enfants',"Élisabeth, 14 ans, et Silvain, 11 ans","Silvain sera le père de Jacques.",[b(300,715,890,701,14),b(300,752,890,738,14)]),
  ('berthe','temoin','La domestique',"Alalinarde Berthe, domestique, 12 ans","Une enfant placée. Le même nom revient en 1901 chez les Beaujard, à La Forge. On ne sait pas s'il y a un lien.",[b(300,787,890,775,14)])],
 ["Le Verger, village. Maison 2, ménage 2.","{gabriel|6. Beaujard Gabriel, cultivateur, chef de ménage, veuf, 71 ans.} {antoine|7. Beaujard Antoine, cultivateur, son fils, marié, 44 ans.} {jeanne|8. Ladet Jeanne, son épouse, 38 ans.} {enfants|9. Beaujard Élisabeth, leur fille, 14 ans. 10. Beaujard Silvain, leur fils, 11 ans.} {berthe|11. Alalinarde Berthe, domestique, 12 ans.}"],
 cote='Archives départementales de la Creuse, recensement de Nouzerines, 1866',lieu='Nouzerines (Creuse)',apports=[['Lu',"Les six personnes de la maison et leur âge."],['Lecture incertaine',"Le nom Alalinarde."]])
G=lambda m:glob.glob(BM+m)[0]
page('verger-1886','recensement-1886-le-verger-beaujard',G('Recensement-1886*'),"Le recensement de 1886 : Anne et ses quatre enfants",[230,270,2620,3830],
 "Vingt ans plus tard, Silvain est mort. Sa veuve, Anne Cholin, est restée au Verger chez les parents de son mari.",
 [('antoine','epoux','Le chef',"Beaujard Antoine, 63 ans, cultivateur, chef","",[b(770,2975,2440,2925,44)]),
  ('jeanne','epoux','Sa femme',"Ladet Jeanne, 65 ans","Vingt-sept ans de plus qu'en 1866, vingt ans plus tôt : les âges sont donnés de mémoire.",[b(770,3078,2440,3026,44)]),
  ('anne','parent','La belle-fille',"Cholin Anne, 36 ans, bru","Elle est veuve depuis un an.",[b(770,3180,2440,3130,44)]),
  ('enfants','epoux','Les quatre enfants',"Marie, 8 ans, Jacques, 10 ans, Élisabeth, 6 ans, et Auguste, 5 ans","Jacques est l'ancêtre de Camille. Il avait 8 ans à la mort de son père.",[b(770,3280,2440,3232,44),b(770,3383,2440,3335,44),b(770,3483,2440,3436,44),b(770,3583,2440,3536,44)]),
  ('jean','temoin','Le domestique',"Bourdeaux Jean, 18 ans, domestique","Sans Silvain, il faut des bras à la ferme.",[b(770,3685,2440,3640,44)])],
 ["Le Verger, hameau. Maison 5, ménage 5.","{antoine|23. Beaujard Antoine, 63 ans, cultivateur, chef.} {jeanne|24. Ladet Jeanne, 65 ans, sa femme.} {anne|25. Cholin Anne, 36 ans, bru.}","{enfants|26. Beaujard Marie, 8 ans, fille de la précédente. 27. Beaujard Jacques, 10 ans, fils. 28. Beaujard Élisabeth, 6 ans, fille. 29. Beaujard Auguste, 5 ans, fils.} {jean|30. Bourdeaux Jean, 18 ans, domestique.}"],
 qui='antoineb ladet cholin jacquesb',mots=[['Bru',"La belle-fille."]]+MR,apports=[['Lu',"Les huit personnes de la maison."],['Déduit',"« Fille de la précédente » : les quatre enfants sont donc ceux d'Anne et de Silvain."]])
page('verger-auclair','cadastre-le-verger-domaine-auclair',G('Cadastre-Maisons-Auclair*'),"Les deux maisons de Jean Auclair",[2030,1540,3780,2240],
 "Le registre des maisons donne une case à chaque propriétaire. Voici celle de Jean Auclair, très probablement le propriétaire de la maison des Beaujard.",
 [('nom','temoin','Le propriétaire',"Auclair Jean, à la Peirouse","Il n'habite pas au Verger, mais à La Peyrouse, à Vijon.",[b(2160,1672,2980,1655,50)]),
  ('d233','lieu','La première maison',"D 233, Le Verger, maison","C'est celle où les Beaujard ont très probablement vécu.",[b(2110,2000,3180,1985,32)]),
  ('d246','lieu','La seconde',"D 246, Le Verger, maison","Il n'en possède que la moitié, d'après la liste de ses terres.",[b(2170,2062,3180,2046,30)]),
  ('demol','parent','La fin',"Démol[ition], entrée 1882, sortie 1886","Le trait à la plume raye la maison du registre. En 1886, elle n'existe plus.",[b(3200,1978,3490,1972,30),b(3200,2042,3490,2036,28)])],
 ["Case 6. M. {nom|Auclair Jean, à la Peirouse}.","{d233|D 233, Le Verger, maison}. {demol|Démol[ition], 1882, 1886}. {d246|D 246, Le Verger, maison}. {demol|Démol[ition], id., id.}"],
 mots=MC,apports=[['Lu',"Le propriétaire, les deux maisons et leur démolition."],['Très probable',"Que les Beaujard aient habité D 233 : on y arrive en écartant les autres maisons du hameau."]])
page('verger-terres','cadastre-le-verger-domaine-auclair',G('Cadastre-Compte-Auclair*'),"Le domaine de Jean Auclair",[2010,160,3740,2560],
 "Le même homme, dans le registre des terres. Une page entière lui suffit à peine : champs, prés, châtaigneraies, et la maison au milieu.",
 [('nom','temoin','Le propriétaire',"Auclair Jean, à la Peirouse (1840)","Il reprend le domaine d'Étienne Auclair, dont le nom est barré au-dessus.",[[2030,690,2330,940]]),
  ('chambre','lieu','Une chambre au Verger',"1842, 1867 : 230, le Verger, chambre","",[b(2300,965,3700,955,26)]),
  ('maison','parent','La maison',"1882 : 233, id., maison","En 1882, les maisons passent dans un registre à part : c'est la page d'avant.",[b(2360,1078,3700,1066,26)]),
  ('cour','lieu','Autour',"233, id., sol, étable, cour","",[b(2360,1132,3700,1120,26)])],
 ["{nom|Auclair Jean, à la Peirouse (1840)}.","{chambre|1842, 1867 : 230, le Verger, chambre}. {maison|1882 : 233, id., maison}. {cour|1895 : 233, id., sol, étable, cour}."],
 cote='Cadastre, 3 P 1566, folio 3',mots=MC,apports=[['Lu',"Le nom, les parcelles 230 et 233 et leurs dates."],['Non transcrit',"Les autres lignes, qui sont des terres."]])
page('forge-1901','recensement-1901-la-forge-beaujard',G('Recensement-1901*'),"Le recensement de 1901 : treize à La Forge",[2720,280,5060,2380],
 "La maison compte treize personnes. Jacques en est le chef, à 23 ans. Autour de lui, quatre générations.",
 [('jacques','epoux','Le chef',"Beaujard Jacques, 23 ans, chef, cultivateur, patron","« Patron » veut dire qu'il travaille à son compte. Il a en fait 24 ans.",[b(3180,1068,4990,1018,42)]),
  ('marie','epoux','Sa femme et leur fils',"Jeannot Marie, 21 ans, épouse ; Justin, 7 mois, fils","Marie Honorine Jannot. Justin est né à La Forge en 1900.",[b(3180,1172,4650,1130,42),b(3180,1278,4650,1238,42)]),
  ('antoine','epoux','Le grand-père',"Beaujard Antoine, 73 ans, grand-père","Il a en fait 78 ans. C'est la dernière fois qu'on le voit vivant.",[b(3180,1378,4650,1338,42)]),
  ('anne','epoux','La mère',"Cholin Anne, 49 ans, mère","",[b(3180,1482,4650,1440,42)]),
  ('fratrie','parent','Ses deux sœurs et son frère',"Marie, 21 ans, Élisabeth, 20 ans, Auguste, 19 ans","Les enfants du Verger, quinze ans plus tard. Auguste travaille pour son frère.",[b(3180,1690,4650,1645,42),b(3180,1790,4650,1748,42),b(3180,1892,4990,1840,42)]),
  ('alal','temoin','Une autre famille',"Alalinarde Jean, beau-frère, et Louise, Eugène, Eugénie, Marie, nièces et neveu","De qui Jean est-il le mari ? La liste ne le dit pas. Le nom de famille est difficile à lire.",[b(3180,1585,4990,1535,42),b(3180,1985,4650,1945,42),b(3180,2090,4650,2050,42),b(3180,2195,4650,2152,42),b(3180,2295,4650,2255,42)])],
 ["La Forge. Maison 166, ménage 159.","{jacques|635. Beaujard Jacques, 23 ans, chef, cultivateur, patron.} {marie|636. Jeannot Marie, 21 ans, épouse. 637. Beaujard Justin, 7 mois, fils.} {antoine|638. Beaujard Antoine, 73 ans, grand-père.} {anne|639. Cholin Anne, 49 ans, mère.} {alal|640. Alalinarde Jean, beau-frère, cultivateur chez Beaujard.}","{fratrie|641. Beaujard Marie, 21 ans, sœur. 642. Beaujard Élisabeth, 20 ans, sœur. 643. Beaujard Auguste, 19 ans, frère, cultivateur chez Beaujard.} {alal|644. Alalinarde Louise, 6 ans, nièce. 645. Eugène, 5 ans, neveu. 646. Eugénie, 3 ans, nièce. 647. Marie, 9 mois, nièce.}"],
 mots=MR,apports=[['Lu',"Les treize noms et les liens de parenté."],['Lecture incertaine',"Le nom Alalinarde."]])
page('chevron-terres','cadastre-bois-chevron-jacques-beaujard',G('Cadastre-Compte-Jacques*'),"Ce que possède Jacques à Bois-Chevron",[140,170,1960,1010],
 "Le compte de Jacques dans le registre des terres, ouvert en 1904. Six lignes, environ 1 hectare 39 en tout.",
 [('nom','epoux','Le propriétaire',"Baujard Jacques, époux Jeannot, à Bussière Saint-Georges","Le registre précise « époux Jeannot » : le bien vient de sa femme. Et Jacques n'habite pas sur place.",[b(360,262,1490,248,40)]),
  ('sol','parent','La ferme',"C 226, au Bois Chevron, sol, grange, étable, cour","Le sol de la maison et ses bâtiments : 74 m².",[b(210,690,900,675,34)]),
  ('jardin','lieu','Le jardin',"216, id., jardin, 1 are 55","",[b(210,738,1130,722,24)]),
  ('champs','lieu','Les champs',"Grand Champ, terre, 58 ares 37 ; le Patural, terre, deux fois 22 ares","",[b(210,798,1130,780,26),b(210,850,1130,832,24),b(210,905,1130,888,24)]),
  ('pature','lieu','Une pâture revendue',"243, pâture, 33 ares 39, sortie en 1911","La ligne est barrée : c'est le premier morceau qu'il laisse partir.",[b(210,955,1950,938,26)]),
  ('annee','temoin',"L'année","Entrée 1904","Le bien vient du folio 499 : celui de Barthélemy Jannot, son beau-père.",[b(1590,672,1880,664,28)])],
 ["Folio 748. M. {nom|Baujard Jacques, époux Jeannot, à Bussière St Georges}.","{sol|C 226 p[artie], au Bois Chevron, sol, grange, étable, cour, 74 centiares}. Tiré de 499, {annee|entrée 1904}. {jardin|216 p., id., jardin, 1 are 55}. {champs|245 p., Grand Champ, terre, 58 ares 37. 246 p., le Patural, id., 22 ares 43. 246 p., id., 22 ares 44.} {pature|243 p., pâture, 33 ares 39, porté à 751, sortie 1911.}","Total : 1 hectare 38 ares 92."],
 mots=[['P[artie]',"La parcelle est partagée : Jacques n'en a qu'un morceau."],['Are, centiare',"100 m² et 1 m²."]]+MC,apports=[['Lu',"Le nom, les six biens, leur surface et les dates."],['Vérifié',"L'addition des six lignes donne bien le total du registre."]])
page('chevron-maison','cadastre-bois-chevron-jacques-beaujard',G('Cadastre-Maison-Bois*'),"La maison passe du beau-père au gendre",[260,1540,1960,2160],
 "La même maison dans le registre des bâtiments. Le nom de Barthélemy Jannot est rayé, celui de Jacques est écrit dessous.",
 [('barth','epoux','Le beau-père',"Janot Barthélemy, au bois Chevron","On a corrigé son nom au-dessus : « Jeannot ». Dans les actes, la famille s'écrit Jannot.",[b(400,1660,1260,1655,46)]),
  ('jacques','parent','Le gendre',"Beaujard Jacques, époux Jeannot, à Bussière St Georges (1904)","C'est la seule maison trouvée au nom d'un Beaujard de la lignée.",[b(460,1735,1760,1722,34)]),
  ('maison','lieu','La maison',"C 226, maison","Elle est comptée en deux morceaux. Le premier est rayé. L'autre reste à Jacques.",[b(330,1988,1000,1980,24),b(380,2055,1000,2045,28)])],
 ["Case 92. M. {barth|Janot (corrigé : Jeannot) Barthélemy, au bois Chevron}. {jacques|Beaujard Jacques, ép[oux] Jeannot, à Bussière St Georges (1904)}.","{maison|C 226, au bois Chevron, maison. C 226, id., maison}."],
 cote='Cadastre, 3 P 1565, case 92, vue 32',date='1882 à 1904',mots=MC,apports=[['Lu',"Les deux noms, la date et la maison."]])
page('beaufonds-1911','recensement-1911-beaufonds-beaujard',G('Recensement-1911*'),"Le recensement de 1911 : à Beaufonds",[340,110,1400,1185],
 "Cette liste donne l'année et le lieu de naissance de chacun, ce qui permet de suivre la famille d'une commune à l'autre.",
 [('jacques','epoux','Le chef',"Beaujard Jacques, 1877, Nouzerines, chef, cultivateur, patron","",[b(590,934,1370,920,20)]),
  ('marie','epoux','Sa femme',"Beaujard Marie, 1879, id., femme","Marie Honorine Jannot. La liste donne aux femmes le nom de leur mari.",[b(590,980,1370,969,20)]),
  ('fils','parent','Leurs trois fils',"Justin, 1900, Jean, 1901, et Maurice, 1904, nés à Bussière-Saint-Georges","Maurice y naît en 1904 : la famille n'avait donc pas encore quitté La Forge ou ses environs.",[b(590,1028,1370,1016,20),b(590,1074,1370,1062,20),b(590,1121,1370,1110,20)]),
  ('valet','temoin','Le domestique',"Jabard Xavier, 1894, Châtelus, domestique agricole","Il a 16 ou 17 ans.",[b(590,1167,1370,1158,20)])],
 ["Beaufond. Maison 5, ménage 5.","{jacques|17. Beaujard Jacques, 1877, Nouzerines, chef, cultivateur, patron.} {marie|18. Beaujard Marie, 1879, id., femme, s[ans] p[rofession].} {fils|19. Beaujard Justin, 1900, Bussière-Saint-Georges, fils. 20. Beaujard Jean, 1901, id., fils. 21. Beaujard Maurice, 1904, id., fils.} {valet|22. Jabard Xavier, 1894, Châtelus-Malvaleix, domestique agricole chez Beaujard.}"],
 mots=MR,apports=[['Lu',"Les six personnes, leur année et leur lieu de naissance."]])
page('beaufonds-1926','recensement-1926-beaufonds-beaujard',SP+'Recensement-1926-Beaufonds-voisins-floutes.jpg',"Le recensement de 1926 : Yvonne arrive",[1250,1560,2850,2070],
 "Justin et Yvonne se sont mariés le 31 janvier 1925. Un an plus tard, ils vivent chez les parents de Justin.",
 [('jacques','epoux','Le chef',"Beaujard Jacques, 1877, Nouzerines, chef, cultivateur, patron","",[b(1360,1680,2740,1645,36)]),
  ('marie','epoux','Sa femme',"Id. Marie, 1879, id., femme","",[b(1360,1755,2500,1728,36)]),
  ('justin','parent','Les jeunes mariés',"Justin, 1900, fils, cultivateur ; Yvonne, 1906, Saint-Dizier, bru","Yvonne Rapinat, arrière-grand-mère de Camille. Elle vient de Saint-Dizier-les-Domaines.",[b(1360,1832,2510,1803,36),b(1360,1908,2510,1878,36)]),
  ('maurice','epoux','Le plus jeune fils',"Id. Maurice, 1904, Bussière, fils, cultivateur","Jean, le deuxième, n'est plus dans la maison.",[b(1360,1985,2510,1952,36)])],
 ["{jacques|7. Beaujard Jacques, 1877, Nouzerines, F[rançais], chef, cultivateur, patron.} {marie|8. Id. Marie, 1879, id., femme, s[ans] p[rofession].} {justin|9. Id. Justin, 1900, Bussière, fils, cultivateur. 10. Id. Yvonne, 1906, St Dizier, bru, s. p.} {maurice|11. Id. Maurice, 1904, Bussière, fils, cultivateur.}"],
 mots=[['Bru',"La belle-fille."]]+MR,apports=[['Lu',"Les cinq personnes et leurs liens."]],aide="Les autres habitants de la page sont floutés.")

# ---------- Chereix
page('table-1924','table-decenale-mariage-auvity-floquet-1924-chatelus-malvalei',SI+'table-decenale-mariage-auvity-floquet-1924-chatelus-malvalei-1.jpg',"La liste des mariages de Châtelus-Malvaleix",[320,290,1570,1140],
 "Tous les dix ans, la mairie dresse la liste des mariages. L'acte d'Alphonse et Léonie n'est pas en ligne : cette ligne est la seule trace.",
 [('alphonse','epoux','Les mariés',"Auvity Alphonse et Floquet Léonie","Le frère de Victor épouse la sœur d'Ernestine.",[[435,865,870,930],[525,925,850,990]]),
  ('date','lieu','La date',"20 décembre 1924","",[[1195,925,1520,990]]),
  ('justin','parent','Juste en dessous',"Beaujard Justin et Rapinat Yvonne, 31 janvier 1925","Un autre couple d'arrière-grands-parents de Camille. Leurs petits-enfants, un Auvity et une Beaujard, se marieront entre eux.",[[430,985,900,1052],[545,1048,920,1112],[1195,1048,1520,1112]])],
 ["Table décennale des actes de mariages et divorces de la commune de Châtelus-Malvaleix, du premier janvier 1923 au 31 décembre 1932.","2. {alphonse|Auvity Alphonse et Floquet Léonie}, {date|20 décembre 1924}.","3. {justin|Beaujard Justin et Rapinat Yvonne, 31 janvier 1925}."],
 qui='alphonse leonief justin yvonne',apports=[['Lu',"Les deux mariages et leurs dates."]])
R1,h1,p1,q1=montage('Recensement-1926-Chereix-montage.jpg',[(AU+'Recensement-1926-Chatelus-Malvaleix-Chereix-foyer-Floquet-Auvity-Part2-vue91.jpg',(1040,310,2740,632)),(AU+'Recensement-1926-Chatelus-Malvaleix-Chereix-foyer-Floquet-Auvity-Part1-vue90.jpg',(3185,2545,4885,3000)),(AU+'Recensement-1926-Chatelus-Malvaleix-Chereix-foyer-Floquet-Auvity-Part2-vue91.jpg',(1040,636,2740,1284))],[(2,1370,735,2800,872)])
page('chereix-1926','recensement-1926-chatelus-malvaleix-chereix-foyer-floquet-au',R1,"Le recensement de 1926 : quatorze à Chereix",[0,0,1700,1453],
 "Pierre et Zélie Floquet vivent avec leurs enfants, leurs deux gendres et trois petits-fils. Quatorze personnes dans la même maison.",
 [('pierre','epoux','Les grands-parents',"Floquet Pierre, 1869, chef, et Geoffroy Zélie, 1873","Pierre est né en fait en 1868.",[p1(3440,2575,4830,2563,26),p1(3440,2645,4600,2635,26)]),
  ('soeurs','parent','Les deux sœurs mariées',"Floquet Angèle, 1900, et Floquet Léonie, 1903, filles","Angèle, c'est Ernestine : son premier prénom est Angèle. Elles sont écrites sous leur nom de jeune fille.",[p1(3440,2700,4600,2690,26),p1(3440,2755,4600,2748,26)]),
  ('enfants','temoin','Leurs frères et sœurs',"Marie, 1906, Lucien et Georges, 1909, puis Lucie et Renée","Les deux dernières sont floutées : on ne connaît pas leur décès.",[p1(3440,2810,4600,2803,26),p1(3440,2865,4830,2855,26),q1(1380,710,2720,675,28)]),
  ('victor','parent','Les deux frères',"Auvity Victor, 1892, et Auvity Alphonse, 1901, gendres","Les maris d'Ernestine et de Léonie. Ils travaillent pour leur beau-père.",[q1(1380,920,2720,905,28),q1(1380,1000,2720,982,28)]),
  ('petits','epoux','Les petits-fils',"Robert, 1921, Camille, 1924, et Maurice, 1925","Robert et Camille Roger sont les fils de Victor, Maurice celui d'Alphonse. Camille Roger est l'arrière-grand-père de Camille.",[q1(1380,1070,2500,1052,28),q1(1380,1145,2500,1128,28),q1(1380,1222,2500,1206,28)])],
 ["Chereix. Maison 364, ménage 343.","{pierre|1075. Floquet Pierre, 1869, Préveranges, chef, cultivateur, patron. 1076. Geoffroy Zélie, 1873, Clugnat, femme.} {soeurs|1077. Floquet Angèle, 1900, La Cellette, fille. 1078. Floquet Léonie, 1903, id., fille.} {enfants|1079. Floquet Marie, 1906, id., fille. 1080. Floquet Lucien, 1909, Bétête, fils, cultivateur. 1081. Floquet Georges, 1909, Bétête, fils, cultivateur. 1082. Lucie, fille. 1083. Renée, fille.}","{victor|1084. Auvity Victor, 1892, St Saturnin, gendre, cultivateur. 1085. Auvity Alphonse, 1901, id., gendre, id.} {petits|1086. Auvity Robert, 1921, Genouillac, petit-fils. 1087. Auvity Camille, 1924, id., id. 1088. Auvity Maurice, 1925, Châtelus, id.}"],
 mots=MR,apports=[['Lu',"Les quatorze personnes et leurs liens."],['Recoupé',"« Angèle » est bien Ernestine : même année, même commune de naissance, et c'est son premier prénom dans son acte de naissance."]],aide=BOUT)
R2,h2,p2,q2=montage('Recensement-1931-Chereix-montage.jpg',[(AU+'Recensement-1931-Chatelus-Malvaleix-Chereix-foyer-Floquet-Auvity-Part2-vue18.jpg',(950,300,2660,622)),(AU+'Recensement-1931-Chatelus-Malvaleix-Chereix-foyer-Floquet-Auvity-Part1-vue17.jpg',(3124,2738,4834,2985)),(AU+'Recensement-1931-Chatelus-Malvaleix-Chereix-foyer-Floquet-Auvity-Part2-vue18.jpg',(950,626,2660,1366))],[(2,1255,1195,2660,1352)])
page('chereix-1931','recensement-1931-chatelus-malvaleix-chereix-foyer-floquet-au',R2,"Le recensement de 1931 : Ernestine n'est plus là",[0,0,1710,1337],
 "Ernestine est morte deux ans plus tôt. Victor, son mari, n'est plus dans la maison. Leurs trois fils y sont restés.",
 [('pierre','epoux','Les grands-parents',"Floquet Pierre, 1868, chef, métayer, et Geoffroy Zélie, 1873","« Métayer » : la ferme n'est pas à lui. Il partage la récolte avec le propriétaire.",[p2(3430,2795,4770,2760,26),p2(3430,2872,4600,2838,26)]),
  ('leonie','epoux','Le couple qui reste',"Floquet Léonie, 1903, fille, et Auvity Alphonse, 1901, gendre, ouvrier agricole","Ils élèvent les cinq garçons avec les grands-parents.",[p2(3430,2946,4600,2912,26),q2(1265,682,2640,652,32)]),
  ('siens','temoin','Leurs fils',"Maurice, 1925, et Raymond, 1929","",[q2(1265,758,2430,735,30),q2(1265,838,2430,815,30)]),
  ('orphelins','parent',"Les trois fils d'Ernestine","Pierre, 1921, Camille, 1924, et Georges, 1928","Pierre, c'est Robert : il s'appelle Pierre Robert. Camille Roger a 7 ans. Georges est né en 1927.",[q2(1265,1005,2430,980,30),q2(1265,1085,2430,1060,30),q2(1265,1162,2430,1140,30)]),
  ('tantes','temoin','Les tantes',"Marie, 1906, puis Renée et Lucie","Les deux dernières lignes sont floutées : on ne connaît pas leur décès.",[q2(1265,925,2430,900,30)])],
 ["Chereix. Maison 331, ménage 332.","{pierre|898. Floquet Pierre, 1868, Préveranges, chef, métayer, patron. 899. Geoffroy Zélie, 1873, Clugnat, femme.} {leonie|900. Floquet Léonie, 1903, La Cellette, fille. 901. Auvity Alphonse, 1901, St Saturnin, gendre, ouvrier agricole chez Floquet.} {siens|902. Auvity Maurice, 1925, Châtelus, petit-fils. 903. Auvity Raymond, 1929, id., id.}","{tantes|904. Floquet Marie, 1906, La Cellette, fille.} {orphelins|905. Auvity Pierre, 1921, Genouillac, petit-fils. 906. Auvity Camille, 1924, id., id. 907. Auvity Georges, 1928, Châtelus, id.} {tantes|908. Renée, fille. 909. Lucie, fille.}"],
 mots=[['Métayer',"Un paysan qui cultive la terre d'un autre et lui donne une part de la récolte."]]+MR,apports=[['Lu',"Les douze personnes de la maison."],['Déduit',"Ernestine est morte en 1929 et Victor n'est pas sur la liste. Un autre recensement de 1931 le trouve à Ladapeyre, domestique chez un négociant."]],aide=BOUT)
R3,h3,p3,q3=montage('Recensement-1936-Chereix-montage.jpg',[(AU+'Recensement-1936-Chatelus-Malvaleix-Chereix-foyer-Floquet-Auvity-vue41.jpg',(3170,395,4780,688)),(AU+'Recensement-1936-Chatelus-Malvaleix-Chereix-foyer-Floquet-Auvity-vue41.jpg',(1110,2265,2720,2935)),(AU+'Recensement-1936-Chatelus-Malvaleix-Chereix-foyer-Floquet-Auvity-vue41.jpg',(3170,692,4780,1066))],[(1,1290,2872,2720,2935)])
page('chereix-1936','recensement-1936-chatelus-malvaleix-chereix-foyer-floquet-au',R3,"Le recensement de 1936 : les cinq cousins",[0,0,1610,1365],
 "Sept ans après la mort d'Ernestine, ses fils et leurs cousins grandissent toujours ensemble.",
 [('pierre','epoux','Les grands-parents',"Floquet Pierre, 1868, et Floquet-Geoffroy Marie, 1873","Marie Zélie Geoffroy, écrite ici sous son premier prénom.",[p3(1370,2308,2495,2312,28),p3(1370,2385,2495,2392,28)]),
  ('leonie','epoux','Léonie et Alphonse',"Auvity Alphonse, 1901, gendre, et Auvity-Floquet Léonie, 1903, fille","",[p3(1370,2460,2495,2468,28),p3(1370,2535,2495,2545,28)]),
  ('autres','temoin','Le reste de la famille',"Léon et Marcel, 1909, Marie, 1895, Lucie et son mari, couvreur","Les deux fils nés en 1909 s'appelaient Lucien et Georges en 1926. La ligne de Lucie est floutée : on ne connaît pas son décès.",[p3(1370,2612,2495,2622,28),p3(1370,2680,2495,2694,28),p3(1370,2752,2495,2770,28),p3(1370,2822,2700,2845,28)]),
  ('camille','parent',"Les fils d'Ernestine","Camille, 1924, Robert, 1921, et Georges, 1927, petits-fils","Camille Roger a 12 ans, ou presque.",[q3(3400,720,4540,738,26),q3(3400,797,4540,813,28),q3(3400,948,4540,966,28)]),
  ('siens','temoin',"Les fils de Léonie","Maurice, 1925, et Raymond, 1929, petits-fils","",[q3(3400,874,4540,892,30),q3(3400,1032,4540,1050,24)])],
 ["Chereix. Maison 242, ménage 271.","{pierre|802. Floquet Pierre, 1868, Préveranges, c[hef] de m[énage], cultivateur. 803. Floquet-Geoffroy Marie, 1873, Clugnat, épouse.} {leonie|804. Auvity Alphonse, 1901, St Saturnin, gendre. 805. Auvity-Floquet Léonie, 1903, La Cellette, fille.} {autres|806. Floquet Léon, 1909, Bétête, fils. 807. d° Marcel, 1909, d°, d°. 808. Aumaréchal-Floquet Marie, 1895, Tercillat, fille. 809. Aurousseau Georges, 1910, Genouillac, gendre, ouvrier couvreur. 810. Lucie, fille.}","{camille|811. Auvity Camille, 1924, Genouillac, petit-fils. 812. d° Robert, 1921, d°, d°.} {siens|813. d° Maurice, 1925, Châtelus-Malvaleix, d°.} {camille|814. d° Georges, 1927, d°, d°.} {siens|815. d° Raymond, 1929, d°, d°.}"],
 mots=MR,apports=[['Lu',"Les personnes de la famille et leurs liens."]],aide=BOUT)
page('chereix-1946','recensement-1946-chatelus-malvaleix-chereix',SI+'recensement-1946-chatelus-malvaleix-chereix-1.jpg',"Le recensement de 1946 : après la guerre",[1040,545,1890,760],
 "Alphonse est devenu chef de ménage. Pierre et Zélie ont leur propre maison, juste à côté.",
 [('alphonse','epoux','Le couple',"Auvity Alphonse, 1901, et Auvity née Floquet Léonie, 1903","",[b(1277,583,1865,579,11),b(1277,605,1865,602,11)]),
  ('fils','temoin','Leurs fils',"Maurice, 1925, et Raymond, 1929, fils, cultivateurs","",[b(1277,627,1865,623,11),b(1277,648,1865,645,11)]),
  ('neveux','parent','Leurs neveux',"Camille, 1924, manœuvre, et Georges, 1927, cultivateur","« Neveu » : c'est ce mot qui prouve que Camille Roger et Georges sont les fils du frère d'Alphonse. Robert, l'aîné, est parti.",[b(1277,668,1865,664,11),b(1277,690,1865,687,11)]),
  ('pierre','epoux','Les grands-parents',"Floquet Pierre, 1868, et Floquet née Geoffroy Zélie, 1873","Pierre a 77 ou 78 ans, Zélie 72 ou 73. Il meurt en 1951, elle en 1966.",[b(1277,709,1865,706,10),b(1277,729,1865,726,11)])],
 ["Chereix. Ménage 221. {alphonse|569. Auvity Alphonse, ch[ef] de mén[age], 1901, cultivateur. 570. Auvity née Floquet Léonie, épouse, 1903, cultivatrice.} {fils|571. Auvity Maurice, fils, 1925, cultivateur. 572. Auvity Raymond, fils, 1929, cultivateur.} {neveux|573. Auvity Camille, neveu, 1924, manœuvre. 574. Auvity Georges, neveu, 1927, cultivateur.}","Ménage 222. {pierre|575. Floquet Pierre, ch[ef] de mén[age], 1868, sans [profession]. 576. Floquet née Geoffroy Zélie, épouse, 1873, sans.}"],
 mots=[['Manœuvre',"Un ouvrier sans spécialité."]],apports=[['Lu',"Les huit personnes et leurs liens."]],aide="Les autres habitants de la page sont masqués : certains sont peut-être encore en vie.")

# ---------- Fiches militaires : Louis Gabriel, Jules, Auguste
page('louis-gabriel-fiche','registre-matricule-louis-gabriel-auvity-frere-victor',SI+'registre-matricule-louis-gabriel-auvity-frere-victor-2.jpg',"La fiche militaire de Louis Gabriel",[150,1340,960,2300],
 "La guerre de Louis Gabriel tient sur une feuille collée. Il part le premier jour ou presque, à 29 ans.",
 [('depart','lieu','Le départ',"Parti aux armées le 6 août 1914","Trois jours après la déclaration de guerre. Il était arrivé à la caserne le 4.",[b(195,1398,775,1396,18)]),
  ('blesse','parent','La blessure',"Blessé le 13 septembre 1914 à Fontenoy, par balle à la main gauche","Il a tenu un peu plus d'un mois. Il passe six semaines à l'hôpital de Bernay, dans l'Eure.",[[190,2008,865,2084]]),
  ('chasseurs','temoin','Le retour',"Passé au 14e bataillon de chasseurs le 12 août 1915. Parti aux armées le 28 septembre 1915","",[[190,1556,865,1660]]),
  ('cite','parent','La croix de guerre',"Cité à l'ordre du bataillon n° 160 du 18 novembre 1915. Croix de guerre","Sept semaines après être reparti au front.",[[190,2086,870,2198]]),
  ('retour','lieu','La fin',"Envoyé le 21 février 1919 en congé illimité de démobilisation, se retire à St Dizier les Domaines","Quatre ans et demi de guerre.",[[190,1662,865,1762]])],
 ["{depart|Parti aux armées le 6 août 1914}. Blessé le 13 septembre 1914. Évacué et hospitalisé. Entré le 17 septembre 1914 à l'hôpital complémentaire 17 de Bernay, sorti le 28 octobre 1914. Rejoint le dépôt après convalescence. {chasseurs|Passé au 14e bataillon de chasseurs le 12 août 1915. Parti aux armées le 28 septembre 1915}.","{retour|Envoyé le 21 février 1919 en congé illimité de démobilisation, […] se retire à St Dizier les Domaines (Creuse)}.","Blessures. {blesse|Blessé le 13 septembre 1914 à Fontenoy par balle à la main gauche}. Citations, décorations. {cite|Cité à l'o[rdre] du Bataillon n° 160 du 18 novembre 1915. Croix de guerre}, médaille de la victoire et commémorative."],
 lieu='Guéret (Creuse)',date='1914-1919',mots=[['Cité à l’ordre',"Sa conduite est lue devant tout le bataillon. Cela donne droit à la croix de guerre."]],apports=[['Lu',"Les dates, la blessure et la citation."],['À noter',"Une autre ligne de la même fiche, au crayon, dit « blessé le 14 »."]])
RJ,j1,j2=montage('Registre-Matricule-Jules-Auvity-montage.jpg',[(SI+'registre-matricule-jules-auvity-frere-victor-1.jpg',(160,1640,1030,1800)),(SI+'registre-matricule-jules-auvity-frere-victor-2.jpg',(150,705,1020,1500))])
page('jules-fiche','registre-matricule-jules-auvity-frere-victor',RJ,"La fiche militaire de Jules : la balle de Nanteuil",[0,0,870,969],
 "En haut, la guerre de Jules en quatre lignes. En dessous, la feuille collée sur sa fiche : les médecins y reviennent pendant des années.",
 [('campagne','lieu','Sa guerre',"Contre l'Allemagne du 17 décembre 1914 au 22 septembre 1919","Il part à 19 ans. Il en a 23 à son retour.",[j1(170,1715,580,1710,16),j1(170,1748,540,1742,16)]),
  ('cite','parent','La citation',"Cité à l'ordre du régiment le 5 avril 1917","Un mois après sa blessure.",[j1(585,1714,1022,1710,16)]),
  ('blesse','parent','La blessure',"Blessé le 5 mars 1917 à Nanteuil","",[j1(585,1748,970,1744,16),j1(585,1778,740,1776,15)]),
  ('genie','temoin','Ses régiments',"149e puis 416e d'infanterie, 4e puis 5e régiment de Génie","Le génie creuse les tranchées, pose les mines et bâtit les ponts.",[j2(165,760,860,757,15),j2(165,786,860,782,14),j2(165,812,590,809,14)]),
  ('plaie','parent','Les suites',"Séquelles de plaie pénétrante de l'abdomen par balle. Perte de substance osseuse 9e côte","L'armée lui propose une pension de 25 % en 1920.",[j2(165,934,860,930,15),j2(165,960,860,956,15),j2(165,985,860,982,15),j2(165,1012,860,1009,15)]),
  ('poumon','temoin','Six ans plus tard',"Plaie pénétrante thoraco-abdominale droite par balle, suivie de pleurésie purulente ayant nécessité l'opération","La balle a traversé le corps et abîmé le poumon. En 1923, il touche une pension définitive.",[[15,875,712,969]])],
 ["{campagne|Contre l'Allemagne du 17 décembre 1914 au 22 septembre 1919}. {cite|Cité o[rdre] du rég[imen]t le 5 avril 1917}. {blesse|Blessé le 5 mars 1917 à Nanteuil}.","Incorporé le 17 décembre 1914 […] {genie|soldat de 2e classe le 18 décembre 1914. Passé au 416e régiment d'infanterie le 1er avril 1915. Passé au 4e régiment de Génie le 3 septembre 1915}. […] Se retire à Grenoble (Isère).","{plaie|Proposé pension temporaire 25 % par la commission de réforme de Limoges du 22 avril 1920 pour : séquelles de plaie pénétrante de l'abdomen par balle. Perte de substance osseuse 9e côte}. […] 1923 : {poumon|reliquats de plaie pénétrante thoraco abdominale droite par balle suivie de pleurésie purulente ayant nécessité l'opération de l'empyème}."],
 lieu='Guéret (Creuse)',date='1914-1923',cote='Archives départementales de la Creuse, registre matricule, matricule 392',mots=[['Empyème',"Du pus autour du poumon. On ouvre entre deux côtes pour le vider."],['Commission de réforme',"Les médecins militaires qui décident des pensions."]],apports=[['Lu',"Les dates, la blessure et les pensions."],['Lecture incertaine',"Quelques mots des avis médicaux."]],aide="Deux morceaux de la même fiche, mis bout à bout. La fiche entière est dans « Actes ».")
page('jules-1940','registre-matricule-jules-auvity-frere-victor',SI+'registre-matricule-jules-auvity-frere-victor-2.jpg',"La fiche militaire de Jules : 1940",[150,1960,890,2270],
 "La même feuille, tout en bas. À la guerre suivante, Jules a 44 ans. L'armée le rappelle, puis le laisse à son usine.",
 [('rappel','lieu','Le rappel',"Rappelé à l'activité le 25 mars 1940","",[[180,2025,560,2065]]),
  ('pas','parent','Il ne part pas',"Arrivé au Corps le : n'a pas rejoint","",[[180,2075,560,2112]]),
  ('usine','temoin',"L'usine","Affectation spéciale à la Société nationale de Constructions Aéronautiques du Sud-Ouest, à Suresnes","L'usine construit des avions : ses ouvriers sont plus utiles là qu'au front.",[[175,2112,865,2222]])],
 ["Classé dans la position « sans affectation » le 15 mars 1939. {rappel|Rappelé à l'activité le 25 mars 1940}. Affecté au dépôt d'infanterie n° 133. {pas|Arrivé au Corps le : n'a pas rejoint}.","{usine|Classé dans l'affectation spéciale au titre du tableau 3 et de la Région de Paris pour une durée indéterminée au titre de la Sté Nle de Constructions Aéronautiques du Sud Ouest, 1 et 7 quai Maréchal Galliéni à Suresnes (Seine)}, d[écisi]on du Général C[ommandan]t la Région de Paris, 23 mars 1940."],
 lieu='Guéret (Creuse)',date='1940',cote='Archives départementales de la Creuse, registre matricule, matricule 392',mots=[['Affectation spéciale',"Un homme mobilisable que l'on garde à son poste, dans une usine utile à la guerre."]],apports=[['Lu',"Le rappel, la date et l'usine."]])
page('auguste-fiche','registre-matricule-auguste-velay',SI+'registre-matricule-auguste-velay-1.jpg',"La fiche militaire d'Auguste",[95,135,1500,930],
 "Auguste a 20 ans en 1918. L'armée l'examine trois fois et le renvoie trois fois chez lui.",
 [('naissance','epoux','Son état civil',"Né le 21 février 1898 à Veynes, Hautes-Alpes","Son père travaillait déjà pour le chemin de fer.",[b(130,366,700,360,18)]),
  ('metier','parent','Son métier',"Profession de mécanicien P.L.M.","À 20 ans, il est déjà au chemin de fer Paris-Lyon-Méditerranée.",[[545,435,925,475]]),
  ('portrait','temoin','Son portrait',"Cheveux châtains, yeux marrons, front fuyant, nez rectiligne, visage ovale. 1 mètre 63","",[[930,298,1470,385],[950,475,1210,505]]),
  ('faible','lieu','Ajourné deux fois',"Classé dans la 5e partie de la liste en 1917, faiblesse, et en mars 1918, faiblesse","",[[105,718,850,785]]),
  ('exempt','parent','Exempté',"Exempté en septembre 1918 par le Conseil de Révision de Vaucluse pour faiblesse irrémédiable","Deux mois avant la fin de la guerre. Il vivra jusqu'à 72 ans.",[[95,845,915,910]])],
 ["Velay, Auguste Claude Antoine. {naissance|Né le 21 février 1898 à Veynes}, département des Htes Alpes, résidant à Avignon, département de Vaucluse, {metier|profession de mécanicien P.L.M.}, fils de Jules Louis et de Pourchy Marie Joséphine.","{portrait|Cheveux châtains, yeux marrons, front fuyant, nez rectiligne, visage ovale. Taille : 1 mètre 63}.","{faible|Classé dans la 5e partie de la liste en 1917, faiblesse. Classé dans la 5e partie de la liste en mars 1918, faiblesse}. {exempt|Exempté en septembre 1918 par le Conseil de Révision de Vaucluse pour faiblesse irrémédiable}."],
 lieu='Avignon (Vaucluse)',date='1917-1918',mots=[['Conseil de révision',"Les médecins et les officiers qui disent si un jeune homme est bon pour le service."],['P.L.M.',"La compagnie de chemin de fer Paris-Lyon-Méditerranée, avant la SNCF."]],apports=[['Lu',"Tout le haut de la fiche. Le reste est vide."]])

# ---------- Mariages de Clugnat, naissance de Roger
HF=F+'huit-familles/pages/'
page('clement-1810','mariage-clement-berthomier-brunet-1810',HF+'Mariage-Clement-Berthomier-Brunet-1810.jpg',"Le mariage de Clément et d'Anne",[1035,165,1895,1335],
 "Clément est l'aîné des deux frères. Son fils Sébastien épousera la fille de l'autre, Léonarde.",
 [('clement','epoux','Le marié',"Clément Bartomier, maçon, âgé de vingt-neuf ans, né au Courtiaux","Le maire écrit « Bartomier ». Le nom deviendra Berthomier.",[[1655,272,1892,308],[1178,308,1885,342]]),
  ('parents','parent','Ses parents',"Fils majeur de Jean Bartomier […] et de feue Jeanne Galland","Les mêmes parents que Jean, dix-sept ans plus tard : c'est ce qui prouve qu'ils sont frères.",[[1660,372,1885,404],[1178,404,1420,438],[1340,440,1660,474]]),
  ('anne','epoux','La mariée',"Anne Brunet, âgée de vingt ans, née au dit village du Courtiaux","Les deux familles habitent le même hameau.",[[1790,510,1890,542],[1178,544,1890,580]]),
  ('pere','temoin','Son père',"Fille mineure de Pierre Brunet, maçon, ici présent","Maçon, comme le marié.",[[1770,580,1890,610],[1175,612,1590,645]]),
  ('signer','temoin','Les signatures',"Ont déclaré ne savoir signer, de même que les contractants","Seul le maire signe.",[[1490,1255,1890,1290],[1175,1290,1390,1318]])],
 ["L'an mil huit cent dix, le douzième jour du mois de mars, neuf heures du matin, […] sont comparus pour contracter mariage {clement|Clément Bartomier, maçon, âgé de vingt neuf ans, né au Courtiaux}, commune de Clugnac, le premier mars mil sept cent quatre vingt un, […] {parents|fils majeur de Jean Bartomier} demeurant au même village du Courtiaux, ici présent et consentant, {parents|et de feue Jeanne Galland}, décédée à Clugnac le dix neuf brumaire an onze […] ;","et {anne|Anne Brunet, âgée de vingt ans, née au dit village du Courtiaux} le quatorze octobre mil sept cent quatre vingt dix, {pere|fille mineure de Pierre Brunet, maçon, ici présent} et consentant, […] et de feue Jeanne Jamet, décédée au susdit village du Courtiaux le vingt neuf fructidor an six […].","[Témoins : Nicolas Peyrot et René Jamet, cousins de la mariée, Louis Ravaud et Philipe Bute] lesquels, après qu'il leur a été donné lecture de l'acte, {signer|ont déclaré ne savoir signer, de même que les contractants}. Decourteix, maire."],
 k=1.4,mots=[['Fille mineure',"À vingt ans, une femme a besoin de l'accord de son père."],['An onze, an six',"Le calendrier de la Révolution : 1802 et 1798."]],apports=[['Lu',"Les mariés, leurs parents et les témoins."],['Lecture incertaine',"Le nom « Jamet »."]])
page('jean-1827','mariage-jean-berthomier-vernaudon-1827',HF+'Mariage-Jean-Berthomier-Vernaudon-1827.jpg',"Le mariage de Jean et de Gilberte",[1035,45,1895,830],
 "Dix-sept ans après Clément, son frère Jean se marie à son tour. Leur fille Léonarde épousera son cousin Sébastien.",
 [('jean','epoux','Le marié',"Jean Berthomier, âgé de trente-quatre ans, né au Courtiaux […] le treize thermidor an deux, profession de maçon","Né le 31 juillet 1794, il a en fait 32 ans. Le maire s'est trompé pour les deux mariés.",[[1828,150,1890,178],[1140,175,1890,203],[1140,201,1600,226]]),
  ('parents','parent','Ses parents',"Fils majeur de Jean Berthomier et de défunte Jeanne Galand","Les parents de Clément. Sébastien et Léonarde ont donc les mêmes grands-parents.",[[1228,228,1700,254]]),
  ('gilberte','epoux','La mariée',"Gilberte Vernaudon, […] née au lieu du Theix, commune de Champeix, le vingt-quatre thermidor an deux","Onze jours de moins que son mari. Cette commune n'a pas été retrouvée.",[[1565,264,1885,292],[1140,293,1885,321]]),
  ('cousin','temoin','Un cousin',"Léonard Butte, […] cousin germain du futur","",[[1115,653,1330,682],[1355,680,1560,705]]),
  ('signer','temoin','Les signatures',"Déclaré ne savoir signer","",[[1290,772,1530,802]])],
 ["L'an mil huit cent vingt sept, le treizième jour du mois de février, à onze heures du matin, […] sont comparus pour contracter mariage {jean|Jean Berthomier, âgé de trente quatre ans, né au Courtiaux, commune de Clugnac, le treize thermidor an deux de la République, profession de maçon}, […] {parents|fils majeur de Jean Berthomier et de défunte Jeanne Galand}, […] décédée au dit lieu du Courtiaux le dix huit brumaire an onze ;","et {gilberte|Gilberte Vernaudon, âgée de trente quatre ans, née au lieu du Theix, commune de Champeix [?], le vingt quatre thermidor an deux de la République}, fille majeure de Jean Vernaudon et de Marie Aupetit […].","[Témoins : Charles Jamet,] {cousin|Léonard Butte, […] cousin germain du futur}, Pierre Auxiètre et Philippe Aufort, beaux-frères de la future, lesquels […] ont, ainsi que les père et mère et les contractants, {signer|déclaré ne savoir signer}."],
 k=1.4,mots=[['Thermidor an deux',"Juillet et août 1794, dans le calendrier de la Révolution."]],apports=[['Lu',"Les mariés, leurs parents et les témoins."],['Calculé',"Leur âge exact, d'après les dates de naissance."],['Lecture incertaine',"« Champeix »."]])
page('pierre-1808','mariage-pierre-geoffroy-adenis-1808',HF+'Mariage-Pierre-Geoffroy-Adenis-1808.jpg',"Le mariage du maçon et de la servante",[175,45,1040,1255],
 "Pierre et Catherine sont nés dans le même hameau, La Faye-Chapon. Lui est maçon, elle est servante.",
 [('pierre','epoux','Le marié',"Pierre Geoffroy, âgé de trente-six ans, né à la Faye Chapon, maçon","On a souligné son nom dans le registre.",[[715,118,1020,152],[245,148,1010,182]]),
  ('pere','parent','Son père',"Fils de Charles Geoffroy, décédé à la Faye Chapon le mois de juillet 1807","",[[610,178,1010,210],[235,208,1005,240]]),
  ('catherine','epoux','La mariée',"Catherine Adenis, âgée de vingt-trois ans, née à la Faye Chapon, […] servante à Gadonnet, chez Galmard","",[[635,335,1005,368],[245,363,1010,392],[245,390,680,422]]),
  ('orpheline','parent','Son enfance',"Fille de défunt Jean Adenis, décédé à la Faye Chapon le dix-huit juin 1789","Elle avait environ quatre ans.",[[680,385,1005,418],[240,418,1010,452]]),
  ('temoins','temoin','Les témoins',"Sébastien Geoffroy, âgé de trente ans, frère du futur, […] Jean Adenis, oncle de la future","",[[245,922,995,962],[850,1020,990,1045],[245,1048,630,1080]]),
  ('signer','temoin','Les signatures',"Ont déclaré, et les contractants, ne savoir signer","",[[725,1120,1000,1152],[245,1150,650,1188]])],
 ["Aujourd'huy vingt trois février mil huit cent huit, par devant nous, […] maire, […] sont comparus {pierre|Piere Geoffroy, âgé de trente six ans, né à la Faye Chapon, maçon}, domicilié à la Faye Chapon, commune de Clugniat, majeur, {pere|fils de Charle Geoffroy, décédé à la Faye Chapon, le mois de juillet mil huit cent sept}, […] et de défunte Jeanne Aupetit, décédée à la Faye Chapon le quinze décembre mil sept cent quatre vingt huit […] ;","et {catherine|Catherine Adenis, âgée de vingt trois ans, née à la Faye Chapon, commune de Clugniat, majeure, servante à Gadonnet, chez Galmard}, {orpheline|fille de défunt Jean Adenis, décédé à la Faye Chapon le dix huit juin mil sept cent quatre vingt neuf}, […] et de Marie Portet [?], domiciliée à la Faye Chapon, ici présente et consentante.","[…] en présence de {temoins|Sébastien Geoffroy, âgé de trente ans, frère du futur}, domicilié à Pradelette, […] Sébastien Breton [?], […] Jean Aubot [?], […] {temoins|et de Jean Adenis, oncle de la future}, […] lesquels, après qu'il leur a été donné lecture de l'acte de mariage, {signer|ont déclaré, et les contractants, ne savoir signer}. Decourteix, maire."],
 k=1.4,mots=[['Futur, future',"Le marié et la mariée."]],apports=[['Lu',"Les mariés, leurs parents et les témoins de la famille."],['Lecture incertaine',"Les noms suivis de [?]."]])
z=lambda *q:tuple(round(v*1.211) for v in q)
RR,r1,r2=montage('Naissance-Roger-Georges-Desjardins-1925-montage.jpg',[(F+'desjardins/fratrie-yvette/Naissance-Roger-Georges-Desjardins-1925-Celles-sur-Aisne-vue83.jpg',z(20,1165,1000,1345)),(F+'desjardins/fratrie-yvette/Naissance-Roger-Georges-Desjardins-1925-Celles-sur-Aisne-vue83.jpg',z(1015,55,1995,735))])
rz=lambda r,x0,y0,x1,y1:r(*z(x0,(y0+y1)/2,x1,(y0+y1)/2,(y1-y0)/2))
page('roger-1925','naissance-roger-georges-desjardins-1925-celles-sur-aisne',RR,"La naissance de Roger",[0,0,1187,1055],
 "Roger est un des enfants de Marie Philomène, et le petit frère d'Yvette. L'acte commence en bas d'une page et finit en haut de la suivante.",
 [('roger','epoux','Le bébé',"Le vingt-deux février 1925, une heure, est né Roger Georges","",[rz(r1,325,1195,995,1238),rz(r1,275,1238,995,1282),rz(r1,275,1282,440,1325)]),
  ('georges','parent','Le père',"Georges Gaston Desjardins, né à Celles-sur-Aisne le quinze avril 1886, manouvrier","Onze ans plus tôt, il partait à la guerre.",[rz(r1,850,1282,995,1325),rz(r2,1300,75,1745,122),rz(r2,1300,122,1735,165),rz(r2,1300,165,1995,205),rz(r2,1300,205,1750,248)]),
  ('marie','parent','La mère',"Marie Philomène Telle, née à Ham (Somme) le trente mai 1887","Elle a 37 ans. Elle vivra jusqu'à 105 ans.",[rz(r2,1880,205,1995,248),rz(r2,1300,248,1930,292),rz(r2,1300,292,1990,335),rz(r2,1300,335,1650,378)]),
  ('signe','temoin','La signature',"Sur la déclaration du père qui, lecture faite, a signé","",[rz(r2,1650,502,1995,545),rz(r2,1300,545,1950,588),rz(r2,1305,680,1485,715)])],
 ["N° 8. {roger|Le vingt-deux février mil neuf cent vingt-cinq, une heure, est né Roger Georges}, du sexe masculin, de {georges|Georges Gaston Desjardins, né à Celles sur Aisne le quinze avril mil huit cent quatre vingt six, manouvrier}, et de {marie|Marie Philomène Telle, née à Ham (Somme) le trente mai mil huit cent quatre vingt sept}, sans profession, son épouse, domiciliés à Celles sur Aisne.","Dressé le vingt-trois février mil neuf cent vingt-cinq, douze heures trente minutes, {signe|sur la déclaration du père qui, lecture faite, a signé} avec nous, Gaston Charmaille, maire de Celles sur Aisne."],
 qui='rogerd georges telle',mots=[['Manouvrier',"Un ouvrier qui se loue à la journée."]],apports=[['Lu',"Tout l'acte."]],aide="Le début et la fin de l'acte, pris sur deux pages et mis bout à bout. La page entière est dans « Actes ».")

# ---------- Le Batteix
RC='Archives départementales de la Creuse, '
page('batteix-plan','cadastre-le-batteix-plan-1835',RB+'Cadastre-1835-Plan-Le-Batteix-section-B1-vue7.jpg',"Le plan du Batteix, dessiné en 1835",[600,4050,1960,5260],
 "Le géomètre a mesuré le hameau et l'a dessiné en grand. Les bâtiments sont en rouge, les cours et les jardins en clair. Chaque numéro renvoie à un propriétaire.",
 [('nom','temoin','Le hameau',"Le Batteix, à l'échelle de 1 à 1250","Un centimètre du plan vaut douze mètres et demi.",[[735,4500,1250,4670]]),
  ('n15','parent','La maison de Silvestre',"15","En 1835, c'est une petite grange avec une étable : 36 m². Silvestre a 9 ans et n'habite pas encore là. Elle sera à lui en 1859.",[(962,5113,990,5088,1024,5122,993,5148)]),
  ('n16','lieu','La grange collée',"16","Il l'achète en 1860. Avec sa cour, elle fait 87 m².",[(990,5088,1018,5063,1052,5100,1024,5122)]),
  ('n17','lieu',"La maison d'en face","17","De l'autre côté du chemin. Il en achète la moitié en 1873, à Jean Appert.",[(928,4988,1058,4940,1090,4993,972,5048)]),
  ('n22','temoin','Le grand domaine',"22","De loin le plus long bâtiment. Il appartient à une dame de Guéret, qui n'habite pas là.",[(1345,5002,1530,4892,1565,4948,1372,5042)])],
 ["{nom|Le Batteix, à l'échelle de 1 à 1250}.","Parcelles : 9, 10, 11, 12, 13, 14, {n15|15}, {n16|16}, {n17|17}, 18, 19, 20, 21, {n22|22}, 23, puis, au nord-est, 28 à 35."],
 mots=[['Cadastre',"Le plan de toutes les propriétés d'une commune, avec la liste des propriétaires. Il sert à calculer l'impôt."]],
 apports=[['Lu',"Le nom du hameau, l'échelle et les numéros."],['Recoupé',"Les propriétaires viennent de la liste de 1836 et du compte de Silvestre."]])
page('batteix-silvestre','cadastre-compte-silvestre-rapinat-1859',RB+'Cadastre-Compte-Silvestre-Rapinat-folio738-1859-1887-vue153.jpg',"Ce que possède Silvestre, ligne par ligne",[130,195,1965,1080],
 "Le registre ouvre une page à chaque propriétaire. À gauche, l'année d'achat et l'année de sortie. En quatorze ans, le maçon achète une grange, deux terres et deux maisons.",
 [('nom','epoux','Le propriétaire',"Rapinat Silvain, à Batteix","C'est Silvestre : le recensement donne aux deux noms la même femme et les mêmes enfants.",[b(630,238,1300,236,28)]),
  ('grange','lieu','1859, la grange',"B 15, le Batteix, grange étable, 36 centiares","Trente-six mètres carrés, la taille d'un studio.",[b(320,662,1250,656,24)]),
  ('terres','lieu','1860, deux terres et une grange',"Les Augères, terre, 85 ares ; les Coussats, terre, 77 ares 70 ; B 16, grange, étable, cour","Plus d'un hectare et demi d'un coup. Les deux terres viennent du grand domaine.",[b(320,712,1250,710,24),b(320,770,1250,768,24),b(320,822,1250,818,24)]),
  ('maison','parent','1862, la maison',"15, Batteix, maison. C.N. Une ouverture","« C.N. » veut dire construction nouvelle. La maison n'a qu'une ouverture : l'impôt compte les portes et les fenêtres.",[b(150,880,280,882,20),b(305,880,1130,876,24),[1700,850,1785,900]]),
  ('face','lieu',"1873, la maison d'en face","17 p[artie], le Batteix, maison, et sol en cour","Il n'en a que la moitié. Elle a aussi une seule ouverture.",[b(320,928,1130,922,24),b(320,985,1130,980,22)]),
  ('fin','temoin','La sortie',"1887","Cinq ans après la mort de Silvestre, ses biens passent à ses enfants.",[[370,632,452,680],[370,745,452,795],[370,962,452,1005]])],
 ["Folio 738. M. {nom|Rapinat Silvain, à Batteix}. Suite du f° 731.","{grange|1859-1887. B 15, le Batteix, g[range] é[curi]e, 36 centiares}, tiré de 136, porté à 193.","{terres|1860-1873. A 550 p., les Augères [?], terre, 85 ares. 1860-1887. B 60 p., les Coussats, terre, 77 ares 70. 1860-1887. 16, le Batteix, g. é. cour, 87 centiares}.","{maison|1862-1882. 15, Batteix, maison. C. N. 1 ouv[erture]}.","{face|1873-1882. 17 p., le Batteix, maison. 1 ouv. 1873-1887. 17 p., id., sol en cour, 31 centiares}. {fin|1887}, porté à 135."],
 cote=RC+'cadastre, 3 P 1642, folio 738',mots=[['Centiare, are',"1 m² et 100 m²."],['Tiré de, porté à',"Le numéro de page de l'ancien propriétaire, puis du suivant."]]+MC,
 apports=[['Lu',"Les biens, les surfaces et les années."],['Probable',"Que Silvestre ait bâti la maison lui-même : il est maçon, mais le registre ne le dit pas."],['Lecture incertaine',"« Les Augères ». Le nom des Coussats est lu plus clairement en 1887."]])
page('batteix-1866','recensement-1866-le-batteix-rapinat',RB+'Recensement-1866-Rapinat-Le-Batteix-vue55.jpg',"Le recensement de 1866 : huit personnes, une ouverture",[2960,2110,5080,3460],
 "Sept ans après l'achat de la grange. La maison 78 du recensement est celle de Silvestre.",
 [('silvestre','epoux','Le chef',"Rapinat Sylvain, maçon, chef de ménage, 40 ans","",[b(3400,2628,4760,2572,36)]),
  ('emigrant','parent','Il part loin',"Émigrant","C'est le mot des maçons de la Creuse : ils partent bâtir en ville au printemps et reviennent l'hiver.",[b(4785,2572,5030,2558,32)]),
  ('catherine','epoux','Sa femme',"Mégret Catherine, 40 ans","Quand il est parti, elle tient la maison et les terres.",[b(3400,2728,4760,2670,34)]),
  ('aines','epoux','Les aînés',"Jean, 12 ans, Marguerite, 10 ans","Jean est l'ancêtre de Camille. Marguerite épousera Jean Faroche.",[b(3400,2826,4760,2768,34),b(3400,2924,4760,2868,34)]),
  ('petits','epoux','Les quatre petits',"Jean, 8 ans, Marie, 5 ans, Pierre, 3 ans, Marie, 6 mois","Deux Jean et deux Marie dans la même maison. C'était courant : l'enfant portait le prénom de son parrain ou de sa marraine.",[b(3400,3020,4760,2968,34),b(3400,3118,4760,3070,34),b(3400,3220,4760,3162,34),b(3400,3320,4790,3254,34)]),
  ('voisin','temoin','Le voisin',"Apert Jean, maçon, 59 ans, et son fils Étienne, maçon, émigrant","C'est à lui que Silvestre achètera la moitié de la maison d'en face.",[b(3400,2230,4760,2180,40),b(3400,2425,5030,2365,40)])],
 ["Le Bateix. Maison 77. {voisin|288. Apert Jean, maçon, chef de ménage, 59 ans} [?]. 289. Lauzanne Henriette, sa femme, 58 ans. {voisin|290. Apert Étienne, maçon, fils de Jean, 29 ans, émigrant}. 291. Trote [?] Marie, femme d'Étienne, sa bru, 28 ans.","Maison 78. {silvestre|292. Rapinat Sylvain, maçon, chef de ménage, 40 ans}, {emigrant|émigrant}. {catherine|293. Mégret Catherine, sa femme, 40 ans}. {aines|294. Rapinat Jean, leur fils, 12 ans. 295. Rapinat Marguerite, leur fille, 10 ans}. {petits|296. Rapinat Jean, leur fils, 8 ans. 297. Rapinat Marie, leur fille, 5 ans. 298. Rapinat Pierre, leur fils, 3 ans. 299. Rapinat Marie, leur fille, 6 mois}."],
 cote=RC+'recensement, 6 M 45-2',apports=[['Lu',"Les huit personnes, les âges et le mot « émigrant »."],['Lecture incertaine',"L'âge de Jean Apert."]])
page('batteix-1881','recensement-1881-le-batteix-rapinat',RB+'Recensement-1881-Rapinat-Le-Batteix-vue62.jpg',"Le recensement de 1881 : le dernier de Silvestre",[2660,500,4900,1290],
 "Quinze ans ont passé. Deux enfants vivent encore là, un troisième est à l'armée, et un gendre est arrivé.",
 [('silvestre','epoux','Le couple',"Rapinat Silvestre, 56 ans, maçon, chef, et Catherine, 60 ans","Cette fois, il est écrit sous son vrai prénom. Catherine a en fait 55 ans.",[b(3130,722,4570,680,36),b(3130,818,4570,782,34)]),
  ('maria','parent','La plus jeune',"Maria, 15 ans, fille","Le bébé de 1866. C'est très probablement elle qui recevra la maison.",[b(3130,914,4570,876,34)]),
  ('gendre','temoin','Le gendre',"Faroche Jean, 22 ans, maçon, gendre","Le mari de Marguerite. Elle n'est pas inscrite ce jour-là.",[b(3130,1015,4570,982,34)]),
  ('soldat','lieu','Le fils soldat',"Jean, 23 ans, soldat, fils","Le second Jean, celui qui avait 8 ans en 1866.",[b(3130,1118,4570,1082,34)]),
  ('pierre','epoux','Le dernier fils',"Pierre, 18 ans, maçon, fils","Maçon comme son père, son frère aîné et son beau-frère.",[b(3130,1212,4570,1178,34)])],
 ["Maison 229, ménage 293. {silvestre|1111. Rapinat Silvestre, 56 ans, maçon, chef de m[énage]. 1112. Rapinat Catherine, 60 ans, id., sa femme}. {maria|1113. Rapinat Maria, 15 ans, id., fille}. {gendre|1114. Faroche Jean, 22 ans, id., gendre}. {soldat|1115. Rapinat Jean, 23 ans, soldat, fils}. {pierre|1116. Rapinat Pierre, 18 ans, maçon, fils}."],
 qui='silvestre megret',cote=RC+'recensement, 6 M 92-1',mots=[['Id.',"« Idem » : la même chose que la ligne du dessus."]],apports=[['Lu',"Les six personnes, les âges et les métiers."],['Très probable',"Que cette Maria soit la propriétaire de 1887."]])
page('silvestre-1882','deces-silvestre-rapinat-1882',FV+'Deces-Silvestre-Rapinat-1882-Chatelus-Malvaleix-vue333.jpg',"L'acte de décès de Silvestre",[1475,160,2730,745],
 "Le lendemain de sa mort, son fils Jean et son voisin Jean Appert vont à la mairie, à sept heures du matin.",
 [('jean','parent','Le fils',"Jean Rapinat, cultivateur, âgé de vingt-huit ans, demeurant à Vilvet, commune de la Cellette, fils du décédé","L'ancêtre de Camille. Il a quitté le Batteix.",[[2355,290,2720,325],[1735,318,2720,350]]),
  ('appert','temoin','Le voisin',"Appert Jean, âgé de soixante-neuf ans, cultivateur, demeurant au Batheix","L'ancien maçon d'en face. Ils se connaissent depuis plus de trente ans.",[[1735,343,2720,378],[1735,372,1965,396]]),
  ('mort','epoux','Le défunt',"Rapinat Silvestre, époux de Catherine Mégret, né à Bétête, âgé de cinquante-six ans, profession de maçon","",[[1998,390,2620,425],[1735,425,1870,458],[2285,425,2460,458],[1735,460,2060,492],[2170,465,2365,496]]),
  ('parents','parent','Ses parents',"Fils de feu Rapinat Pierre et de feue Marie Guitard","« Feu » : ils sont morts tous les deux.",[[2110,492,2690,525],[1735,520,2060,555]]),
  ('heure','lieu',"Le jour et l'heure","Décédé au dit lieu du Batheix le dix-sept du présent mois, à sept heures et demie du soir","Il est mort chez lui.",[[2115,530,2630,565],[1735,562,1930,592],[1990,562,2620,600]]),
  ('signer','temoin','Les signatures',"Les déclarants ont dit ne savoir signer","Le maire signe seul.",[[2075,632,2660,665]])],
 ["N° 18. L'an mil huit cent quatre-vingt-deux, et le dix huit du mois de juin, à sept heures du matin, par-devant nous, Georges Boyron [?], maire, […] sont comparus sieur {jean|Jean Rapinat, cultivateur, âgé de vingt huit ans, demeurant à Vilvet, commune de la Cellette, fils du décédé}, et {appert|Appert Jean, âgé de soixante neuf ans, cultivateur, demeurant au Batheix en cette commune},","lesquels nous ont déclaré que {mort|Rapinat Silvestre, époux de Catherine Mégret, né à Bétête, âgé de cinquante six ans, profession de maçon}, domicilié à Batheix, en cette commune, {parents|fils de feu Rapinat Pierre, et de feue Marie Guitard}, est {heure|décédé au dit lieu du Batheix le dix sept du présent mois, à sept heures et demie du soir} […].","Et lecture faite du présent acte, {signer|les déclarants ont dit ne savoir signer}, en conséquence, nous avons seul signé."],
 cote=RC+'4E70/12, acte 18',apports=[['Lu',"Tout l'acte."],['Lecture incertaine',"« Vilvet » et le nom du maire."]])
RP,m1,m2=montage('Cadastre-Partage-Rapinat-1887-montage.jpg',[(RB+'Cadastre-Compte-Maria-Rapinat-folio193-1887-vue101.jpg',(2020,170,3640,1130)),(RB+'Cadastre-Compte-Faroche-epoux-Rapinat-folio135-1887-vue72.jpg',(2005,180,3625,1080))])
page('batteix-1887','cadastre-partage-rapinat-1887',RP,"1887, le partage entre les enfants",[0,0,1620,1874],
 "Deux pages du même registre. En haut, la part de Maria. En bas, celle de Jean Faroche, le mari de Marguerite. Les deux pages avaient déjà servi : les anciens propriétaires sont barrés.",
 [('maria','epoux','Une fille',"Rapinat Maria, au Batteix","Elle a une vingtaine d'années.",[m1(2375,290,2960,282,34)]),
  ('grange','parent','Elle reçoit la maison',"1887, B 15, le Batteix, 36, tiré de 738","Folio 738 : c'est la page de Silvestre. Ce registre ne compte que le sol. La maison elle-même est dans le registre des bâtiments.",[m1(2035,938,3440,938,34)]),
  ('achats','lieu','Elle achète des terres',"1891 : les Bregères, terres, et le Petit Bourgnon, pâture","Trois morceaux, 34 ares en tout.",[m1(2035,990,3440,990,26),m1(2035,1042,3440,1042,24),m1(2035,1092,3440,1092,24)]),
  ('faroche','epoux','Un gendre',"Faroche Jean Gabriel, époux Rapinat, au Batteix","Le registre écrit le nom du mari, même quand le bien vient de sa femme.",[m2(2320,308,3180,300,36)]),
  ('reste','parent','Ils reçoivent le reste',"1887, B 16, grange, étable, cour ; 17, sol, cour ; 60, les Coussats, terre","La grange collée à la maison, la moitié de la maison d'en face et la moitié de la terre.",[m2(2020,862,3440,868,30),m2(2020,908,3440,912,28),m2(2020,960,3440,960,26)])],
 ["Folio 193. {maria|Rapinat Maria, au Batteix}. {grange|1887. B 15, le Batteix, g[ran]ge é[cur]ie, 36 [centiares], tiré de 738}. {achats|1891. 66 p., les Bregères, terre, 16 ares 08. 73 p., id., terre, 15 ares 26. 205 p., le Petit Bourgnon, pâture, 3 ares 10}.","Folio 135. {faroche|Faroche Jean Gabriel, ép[ou]x Rapinat, au Batteix}. {reste|1887. B 16, le Batteix, g. é. cour, 87 [centiares], tiré de 738. 17 p., id., sol, cour, 31. 60 p., les Coussats, terre, 38 ares 85}."],
 cote=RC+'cadastre, 3 P 1641, folios 193 et 135',mots=MC,apports=[['Lu',"Les noms, les biens et les dates."],['Très probable',"Que Maria soit la plus jeune fille de Silvestre, bébé en 1866."]],aide="Deux pages du même registre, mises l'une sous l'autre. Les pages entières sont dans « Actes ».")
page('catherine-1910','deces-catherine-megret-1910',FV+'Deces-Catherine-Megret-1910-Chatelus-Malvaleix-vue252.jpg',"L'acte de décès de Catherine",[65,85,1245,635],
 "Vingt-huit ans après Silvestre. Catherine vivait seule au Batteix. Ce sont un voisin et un ami qui la déclarent.",
 [('voisins','temoin','Un voisin et un ami',"Cussac François, journalier, voisin de la décédée, et Sartin François, 71 ans, ami","Aucun de ses enfants n'est nommé. Tous les deux savent signer.",[[965,188,1220,214],[395,215,1220,245],[380,242,1240,272],[395,272,1220,304]]),
  ('catherine','epoux','La défunte',"Mégret Catherine, veuve de Rapinat Silvestre, née à Châtelus le dix-sept février 1826","Elle a 84 ans.",[[645,308,1205,342],[395,345,520,375],[840,345,1205,377],[470,378,715,405]]),
  ('erreur','lieu','Une erreur',"Fille de feu Rapinat Silvain et de feue Lauzanne Jeanne","Le maire écrit le nom de son mari à la place de celui de son père. Il s'appelait Silvain Mégret.",[[735,398,1205,428],[395,425,620,452]]),
  ('mort','parent','Sa mort',"Décédée au dit lieu du Batteix le vingt-neuf du présent mois, à une heure du soir","L'année suivante, la maison est rayée du registre.",[[665,422,1205,452],[395,450,945,480],[820,450,1080,480]])],
 ["N° 21. L'an mil neuf cent dix, et le trente du mois de septembre, à sept heures du matin, […] sont comparus {voisins|MM. Cussac François, journalier, âgé de trente deux ans, voisin de la décédée, demeurant au Bateix, commune de Chatelus, et Sartin François, pâtissier [?], âgé de soixante onze ans, ami}, demeurant en cette ville de Chatelus,","lesquels nous ont déclaré que {catherine|Mégret Catherine, veuve de Rapinat Silvestre, née à Chatelus, le dix sept février mil huit cent vingt six}, profession de néant, domiciliée au Bateix, commune de Chatelus, {erreur|fille de feu Rapinat Silvain et de feue Lauzanne Jeanne}, est {mort|décédée au dit lieu du Batteix le vingt neuf du présent mois, à une heure du soir} […].","Et, lecture faite du présent acte, les comparants ont signé avec nous."],
 cote=RC+'4E70/17, acte 21',apports=[['Lu',"Tout l'acte."],['Corrigé',"Le nom de son père, d'après son acte de mariage de 1848."]])
RD,n1,n2=montage('Cadastre-Maisons-Demolies-1911-montage.jpg',[(RB+'Cadastre-Maison-Maria-Rapinat-case307-demolie-1911-vue88.jpg',(90,180,1910,1095)),(RB+'Cadastre-Maison-Faroche-Rapinat-case304-demolie-1911-vue87.jpg',(90,1600,1910,2240))])
page('batteix-1911','cadastre-maisons-demolies-1911',RD,"1911 : « Démol »",[0,0,1820,1569],
 "La fin des deux maisons, dans le registre des bâtiments. En haut, celle de Maria, en bas, celle des Faroche. Quand une maison disparaît, on raye la ligne : son propriétaire ne paie plus d'impôt dessus.",
 [('maria','epoux','La maison de Silvestre',"Rapinat Maria, au Batteix. B 15, Batteix, maison","Elle a gardé la même description pendant cinquante ans.",[n1(350,682,1160,672,36),n1(270,1016,930,1008,26)]),
  ('demol1','parent','Démolie',"Démol, 1887, 1911","Entrée au nom de Maria en 1887, sortie en 1911.",[[1265,780,1550,850]]),
  ('ouverture','lieu','Une ouverture',"1","La dernière colonne compte les portes et les fenêtres. Il n'y en a toujours qu'une.",[n1(1735,992,1835,990,24)]),
  ('faroche','epoux',"La maison d'en face","Faroche Jean Gabriel, époux Rapinat, au Batteix. B 17 p[artie], maison","Les Faroche l'ont fait reclasser entre-temps : la ligne est écrite trois fois.",[n2(350,1725,1480,1718,36),n2(270,2058,930,2052,26),n2(270,2122,930,2118,26),n2(330,2184,930,2182,26)]),
  ('demol2','parent','Démolie aussi',"Démol, 1911","La même année que l'autre.",[n2(1355,2178,1640,2176,30)])],
 ["Case 307. {maria|Rapinat Maria, au Batteix. B 15, Batteix, maison}, tiré de 237. {demol1|Démol[ition], 1887, 1911}. Ouvertures : {ouverture|1}.","Case 304. {faroche|Faroche Jean Gabriel, ép[ou]x Rapinat, au Batteix. B 17 p., Batteix, maison. B 17 p., le Batteix, maison. 17 p., id., maison}. {demol2|Démol[ition], 1911}. Ouvertures : 1 à 1."],
 cote=RC+'cadastre, 3 P 1640, cases 307 et 304',mots=MC,apports=[['Lu',"Les noms, les deux maisons, la démolition et les années."],['À noter',"1911 est l'année où le registre l'écrit. La maison a pu tomber un peu plus tôt."]],aide="Deux pages du même registre, mises l'une sous l'autre. Les pages entières sont dans « Actes ».")

# ---------- Le Verger, la maison neuve ; décès d'Ernestine et de Jacques
page('verger-neuve','cadastre-le-verger-maison-neuve-1888',G('Cadastre-Maison-neuve*'),"La maison neuve du Verger, en 1888",[2010,180,3760,1100],
 "Deux ans après la démolition, une nouvelle case s'ouvre au nom de Jean Auclair.",
 [('nom','temoin','Le propriétaire',"Auclair Jean, à la Peyrouse (Indre)","Le même homme que pour la maison démolie.",[b(2180,612,3060,588,40)]),
  ('maison','parent','La maison',"D 239, le Verger, maison","Une autre parcelle, de l'autre côté de la route.",[b(2110,945,2760,925,28)]),
  ('neuve','lieu','Construction nouvelle',"C.N., 1888","",[b(3090,908,3160,905,26),b(3290,902,3370,898,26)]),
  ('ouvertures','temoin','Quatre ouvertures',"1 à 4","C'est plus confortable : l'ancienne n'en avait qu'une.",[b(3530,893,3640,888,26)])],
 ["Case 189. M. {nom|Auclair Jean, à la Peyrouse (Indre)}. [Deux propriétaires suivants, en 1895 et 1901.]","{maison|D 239, le Verger, maison}, classe 3. {neuve|C[onstruction] N[ouvelle], 1888}. Ouvertures : {ouvertures|1 à 4}."],
 cote=RC+'cadastre, 3 P 1565, case 189',mots=MC,apports=[['Lu',"Le propriétaire, la parcelle, l'année et les ouvertures."],['Possible',"Que la famille y ait vécu : elle est encore au Verger en 1891, et Jean Auclair est très probablement son propriétaire."]])
page('ernestine-1929','deces-ernestine-floquet-1929',FV+'Deces-Ernestine-Floquet-1929-Chatelus-Malvaleix-vue47.jpg',"L'acte de décès d'Ernestine",[60,1030,1970,1830],
 "Ernestine meurt un lundi de février, un peu après midi. L'acte est écrit le jour même.",
 [('heure','parent','Sa mort',"Le quatre février 1929, à douze heures trente, est décédée en son domicile, à Chereix","L'acte ne dit pas de quoi.",[b(500,1072,1890,1068,32),b(510,1135,1650,1130,30)]),
  ('ernestine','epoux','Ernestine',"Angèle Ernestine Floquet, née à la Cellette le vingt-deux septembre 1900","Elle a 28 ans. Angèle est son premier prénom, celui du recensement de 1926.",[b(500,1196,1640,1190,30),b(490,1266,1140,1262,30)]),
  ('parents','epoux','Ses parents',"Fille de Pierre Floquet et de Zélie Joffroy","Geoffroy, écrit comme on le prononce. Ils sont vivants tous les deux.",[b(1480,1258,1945,1254,30),b(1120,1332,1480,1328,30)]),
  ('victor','parent','Son mari',"Épouse de Victor Marius Auvity","",[b(500,1392,1270,1384,34)]),
  ('alphonse','temoin','Celui qui déclare',"Alphonse Auvity, cultivateur, beau-frère de la décédée","Le frère de Victor, marié à la sœur d'Ernestine. Victor n'est pas nommé parmi les présents.",[b(1440,1535,1945,1530,34),b(500,1602,1010,1596,30)]),
  ('signe','temoin','Sa signature',"Auvity","",[[790,1745,970,1810]])],
 ["N° 4. {heure|Le quatre février mil neuf cent vingt-neuf, à douze heures trente, est décédée en son domicile, à Chereix}, {ernestine|Angèle Ernestine Floquet, née à la Cellette le vingt deux septembre mil neuf cent}, sans profession, {parents|fille de Pierre Floquet et de Zélie Joffroy}, {victor|épouse de Victor Marius Auvity}.","Dressé le quatre février mil neuf cent vingt-neuf, à seize heures, sur la déclaration de {alphonse|Alphonse Auvity, cultivateur, beau-frère de la décédée}, âgé de vingt huit ans, domicilié à Chereix, qui, lecture faite, a signé avec nous, Jean Petit, maire de Châtelus Malvaleix. {signe|Auvity}."],
 cote=RC+'4E70/21, acte 4',apports=[['Lu',"Tout l'acte."],['On ne sait pas',"La cause de sa mort."]])
page('jacques-1938','deces-jacques-beaujard-1938',FV+'Deces-Jacques-Beaujard-1938-Genouillac-vue34.jpg',"L'acte de décès de Jacques",[1370,1235,2630,1820],
 "Jacques meurt quatre mois après sa femme, dans la même ferme.",
 [('heure','parent','Sa mort',"Le vingt-neuf avril 1938, à vingt-trois heures, est décédé à Beaufonds","",[b(1640,1276,2520,1272,20),b(1980,1328,2610,1322,20)]),
  ('jacques','epoux','Jacques',"Beaujard Jacques, né à Nouzerines le onze janvier 1877","Il a 61 ans. Il est né au Verger, la première des quatre maisons.",[b(1670,1370,2520,1366,20),b(1620,1416,2260,1410,20)]),
  ('mere','lieu','Une erreur',"Fils de Beaujard Silvain et de Aussiète Anne","Sa mère s'appelait Anne Cholin. Auxiètre est le nom d'un oncle, le mari de sa tante Élisabeth. Le voisin s'est sans doute trompé.",[b(2350,1420,2520,1416,20),b(1610,1450,1720,1448,18),b(2100,1460,2340,1456,18)]),
  ('veuf','parent','Veuf',"Veuf de Marie Odorine Jannot","Marie Honorine, morte en décembre 1937.",[b(1900,1508,2350,1500,20)]),
  ('voisin','temoin','Le voisin',"Labetoulle Jean, cultivateur à Beaufonds, âgé de cinquante-quatre ans","Il avait déjà déclaré le décès de Marie Honorine. En 1911, il habitait déjà le hameau.",[b(2230,1610,2610,1604,20),b(1600,1640,2120,1632,18),b(2130,1652,2460,1646,20)])],
 ["N° 14. {heure|Le vingt neuf avril mil neuf cent trente-huit, à vingt trois heures, est décédé à Beaufonds}, commune de Genouillac, Creuse, {jacques|Beaujard Jacques, né à Nouzerines, Creuse, le onze janvier mil huit cent soixante dix sept}, {mere|fils de Beaujard Silvain et de Aussiète Anne}, {veuf|veuf de Marie Odorine Jannot}.","Dressé le trente avril mil neuf cent trente-huit, à neuf heures, sur la déclaration de {voisin|Labetoulle Jean, cultivateur à Beaufonds, commune de Genouillac, âgé de cinquante quatre ans}, qui, lecture faite, a signé avec nous, Ducluzeau Jean, maire de Genouillac."],
 cote=RC+'4E108/26, acte 14',apports=[['Lu',"Tout l'acte."],['Corrigé',"Le nom de sa mère, d'après les recensements et l'acte de mariage de Jacques."]])

# ---------- Les autres histoires
S1=SI+'recensement-pop-stdizierslesdomaines-1911-1.jpg'
page('mas-1911','recensement-pop-stdizierslesdomaines-1911',S1,"Le recensement de 1911 : dix à la maison du Mas",[1045,150,1790,1215],
 "Trois ans avant la guerre, Louis et Catherine ont encore huit enfants chez eux, dont les six futurs soldats.",
 [('parents','epoux','Les parents',"Auvity Louis, 1857, chef, cultivateur, et Dagois Catherine, 1857","",[b(1172,887,1760,880,16),b(1172,918,1660,913,15)]),
  ('soldats','parent','Les six futurs soldats',"Louis, Jules, Paul, Ferdinand, Jean et Victor","L'aîné a 27 ans, Paul en a 11. Trois ans plus tard, les plus âgés partent tous.",[b(1172,953,1760,945,15),b(1172,987,1760,976,15),b(1172,1020,1700,1012,15),b(1172,1120,1765,1110,15),b(1172,1152,1765,1141,15),b(1172,1186,1765,1174,15)]),
  ('alphonse','temoin','Le septième garçon',"Alphonse, 1900, né à Saint-Saturnin","Il a 10 ans. En fait, il est né en janvier 1901.",[b(1172,1054,1700,1044,15)]),
  ('eudoxie','epoux','La fille',"Édoxie, 1893, née à Préveranges","Eudoxie vivra jusqu'en 1977.",[b(1172,1088,1700,1078,15)])],
 ["Le Mas. Maison 1, ménage 1. {parents|1. Auvity Louis, 1857, Préveranges, chef, cultivateur, patron. 2. Dagois Catherine, 1857, id., femme.} {soldats|3. Auvity Louis, 1884, id., fils, cultivateur chez Auvity. 4. Auvity Jules, 1895, Préveranges, id. 5. Auvity Paul, 1899, id., id.} {alphonse|6. Auvity Alphonse, 1900, St Saturnin, id.} {eudoxie|7. Auvity Édoxie, 1893, Préveranges, fille.} {soldats|8. Auvity Ferdinand, 23 ans, fils, cultivateur chez Auvity. 9. Auvity Jean, 25 ans, id. 10. Auvity Victor, 17 ans, id.}"],
 lieu='Saint-Dizier-les-Domaines (Creuse)',cote=RC+'recensement de Saint-Dizier-les-Domaines, 1911',mots=MR,apports=[['Lu',"Les dix personnes de la maison."],['À noter',"Pour les trois derniers, la liste donne l'âge à la place de l'année."]])
page('alphonse-fiche','registre-matricule-alphonse-auvity-frere-victor',SI+'registre-matricule-alphonse-auvity-frere-victor-1.jpg',"La fiche militaire d'Alphonse",[200,860,1130,1950],
 "Alphonse avait 13 ans en 1914. Il échappe à la guerre de ses frères, mais pas à l'uniforme.",
 [('sapeur','temoin','Le service',"Incorporé le 8 avril 1921, sapeur de 2e classe","Il a 20 ans. Il sert au 12e régiment du génie.",[[205,915,745,950],[205,950,935,985]]),
  ('rhin','lieu','Deux ans sur le Rhin',"Pays rhénans, du 9 avril 1921 au 21 juin 1922, puis demi-campagne du 22 juin 1922 au 29 mai 1923","Après la victoire, l'armée française occupe la rive du Rhin.",[[205,1775,630,1915]]),
  ('enfants','epoux','Père de deux enfants',"Passé à la classe de mobilisation 1917 comme père de deux enfants","Maurice et Raymond. Un père de famille est compté parmi des hommes plus âgés, appelés plus tard.",[[220,1105,880,1165]]),
  ('rappel','lieu','Rappelé en 1940',"Rappelé à l'activité le 24 février 1940. Arrivé au corps le 26 février 1940","Il a 39 ans.",[[205,1195,820,1228],[205,1258,820,1290]]),
  ('ferme','parent','Renvoyé à sa ferme',"Affectation spéciale en qualité de cultivateur à Châtelus-Malvaleix. Libéré le 19 mars 1940","L'armée a besoin de blé autant que de soldats. Il reste trois semaines.",[[205,1290,1075,1405],[745,1425,1045,1460]])],
 ["{sapeur|Incorporé le 8 avril 1921. Arrivé au corps et sapeur de 2e classe le 10 avril 1921}. Renvoyé dans ses foyers le 29 mai 1923. Certificat de bonne conduite accordé.","{enfants|Passé à la classe de mobilisation 1917 comme père de deux enfants}. […] {rappel|Rappelé à l'activité le 24 février 1940. Affecté au dépôt du Génie n° 4. Arrivé au Corps le 26 février 1940}. {ferme|Classé dans l'affectation spéciale au titre du tableau 4 et de la 13e Région en qualité de cultivateur à Châtelus Malvaleix (durée indéterminée)}, décision du général commandant la 13e Région en date du 13 mars 1940. {ferme|Libéré […] le 19.3.40}.","Campagnes. {rhin|Pays Rhénans, du 9 avril 1921 au 21 juin 1922. Demi campagne, du 22 juin 1922 au 29 mai 1923}."],
 lieu='Guéret (Creuse)',date='1921-1940',mots=[['Sapeur',"Un soldat du génie, qui construit ou détruit ponts, routes et abris."],['Affectation spéciale',"Un homme mobilisable que l'on garde à son poste, parce que son travail est utile à la guerre."]],apports=[['Lu',"Les dates, le rappel et le retour à la ferme."]])
RS,s1,s2=montage('Recensement-1836-Saint-Palais-montage.jpg',[(SI+'recensement-pop-saint-palais-1836-1.jpg',(130,1196,850,1400)),(SI+'recensement-pop-saint-palais-1836-1.jpg',(1040,212,1760,414))])
page('denis-1836','recensement-pop-saint-palais-1836',RS,"Le recensement de 1836 : Denis et ses sept enfants",[0,0,720,420],
 "La famille commence en bas d'une page et finit en haut de la suivante. Le recenseur écrit « Auvitit ».",
 [('denis','epoux','Le père',"Auvitit Denis, propriétaire, 46 ans","Ici, il porte son vrai prénom. Il meurt l'année suivante. « Propriétaire » : il a donc un peu de terre à lui.",[s1(225,1222,800,1214,17)]),
  ('francoise','epoux','La mère',"Amichaud Françoise, 40 ans","",[s1(225,1262,800,1252,17)]),
  ('grands','epoux','Les grands',"Jacques, 20 ans, Jean, 17 ans, François, 11 ans","",[s1(225,1303,800,1290,17),s1(225,1344,800,1329,17),s1(225,1383,800,1370,16)]),
  ('leonard','parent','Léonard',"Auvitit Léonard, 8 ans","Le prénom du frère mort, celui que Denis avait pris pour se marier.",[s2(1135,232,1755,229,18)]),
  ('petits','epoux','Les petits',"Augustin, 5 ans, Jacques, 4 ans, Marie, 2 ans","Un deuxième Jacques. L'aîné a seize ans de plus.",[s2(1135,272,1755,269,17),s2(1135,312,1755,308,17),s2(1135,352,1755,348,17)]),
  ('catherine','temoin','La petite domestique',"Catherine, fille naturelle, domestique, 11 ans","Elle n'a pas de nom de famille : son père ne l'a pas reconnue. On plaçait ces enfants très jeunes.",[s2(1135,392,1755,387,17)])],
 ["Ménage 28. {denis|146. Auvitit Denis, propriétaire, 46 ans.} {francoise|147. Amichaud Françoise, idem, 40 ans.} {grands|148. Auvitit Jasque, idem, 20 ans. 149. Auvitit Jean, idem, 17 ans. 150. Auvitit François, idem, 11 ans.}","{leonard|151. Auvitit Léonard, 8 ans.} {petits|152. Auvitit Augustin, 5 ans. 153. Auvitit Jasque, 4 ans. 154. Auvitit Marie, 2 ans.} {catherine|155. Catherine, fille naturelle, domestique, 11 ans.}"],
 lieu='Saint-Palais (Allier)',cote="Archives départementales de l'Allier, recensement de Saint-Palais, 1836",mots=[['Fille naturelle',"Une enfant née hors mariage."]],apports=[['Lu',"Les dix personnes, leur âge et leur métier."]],aide=BOUT)
CT1=SI+'recensement-1926-chateau-thierry-henri-ernestine-andre-hardy-1.jpg';CT2=SI+'recensement-1926-chateau-thierry-barry-marcelle-desjardins-1.jpg'
RH,t0,t1=montage('Recensement-1926-Chateau-Thierry-Hardy-montage.jpg',[(CT1,(200,140,1140,290)),(CT1,(200,785,1140,937))])
page('hardy-1926','recensement-1926-chateau-thierry-henri-ernestine-andre-hardy',RH,"Le recensement de 1926 : les Hardy au 27",[0,0,940,316],
 "Village Saint-Martin, à Château-Thierry. Henri est rentré de captivité depuis plus de sept ans.",
 [('henri','epoux','Le père',"Hardy Henri, 1893, né à Charly, chef, manœuvre chez Parry","Il mourra trois ans plus tard, à 35 ans. Le nom du patron est difficile à lire.",[t1(325,825,1135,822,15)]),
  ('ernestine','epoux','La mère',"Femme née Michiel Ernestine, 1891, née à Saint-Cyr-sur-Morin","",[t1(380,865,930,863,18)]),
  ('andre','parent','Le fils',"Hardy André, 1920, né à Château-Thierry, enfant","Il a 6 ans. Vingt et un ans plus tard, il épousera Yvette Desjardins.",[t1(325,912,930,910,15)])],
 ["27, Village Saint-Martin. Ménage 2260. {henri|6762. Hardy Henri, 1893, Charly, chef, manœuvre, Parry [?].} {ernestine|6763. F[emme] née Michiel Ernestine, 1891, St Cyr s/ Morin, femme.} {andre|6764. Hardy André, 1920, Ch[âteau]-Th[ierr]y, enfant.}"],
 mots=[['Manœuvre',"Un ouvrier sans spécialité."]],apports=[['Lu',"Les trois personnes et l'adresse."],['À noter',"Les mots au crayon, entre les lignes, ont été ajoutés plus tard pour d'autres habitants."]],aide="Seules les lignes de la famille sont montrées.")
RK,u0,u1=montage('Recensement-1926-Chateau-Thierry-Barry-montage.jpg',[(CT2,(200,145,1180,295)),(CT2,(200,1296,1180,1384))])
page('barry-1926','recensement-1926-chateau-thierry-barry-marcelle-desjardins',RK,"Le recensement de 1926 : Marcelle au 53",[0,0,980,252],
 "Quelques portes plus loin, dans la même rue. La sœur aînée d'Yvette vient de s'y installer avec son mari.",
 [('victor','epoux','Le mari',"Barry Victor, 1902, né à Essômes, chef, chauffeur","",[u1(370,1322,1160,1318,15)]),
  ('marcelle','parent',"La sœur d'Yvette","Femme née Desjardins Marcelle, 1905, née à Ham, ouvrière","Yvette, elle, a 3 ans en 1926. André Hardy, qui vit au 27, en a 6.",[u1(370,1365,1170,1364,18)])],
 ["53, Village Saint-Martin. Ménage 2272. {victor|6803. Barry Victor, 1902, Essômes, chef, chauffeur, Deneuville [?].} {marcelle|6804. F[emme] née Desjardins Marcelle, 1905, Ham, femme, ouvrière, Boivines [?].}"],
 apports=[['Lu',"Le couple, les métiers et l'adresse."],['On ne sait pas',"Si les deux familles se parlaient déjà."]],aide="Seules les lignes de la famille sont montrées.")
page('jacques-261','journal-261e-ri-1916-06-01-au-26-jacques-arrive-du-275e',SI+'journal-261e-ri-1916-06-01-au-26-jacques-arrive-du-275e-1.jpg',"Le journal du 261e : en route vers Verdun",[55,60,1190,880],
 "Le mois qui précède la blessure de Jacques, écrit jour après jour. Son ancien régiment disparaît, le nouveau se rapproche de Verdun.",
 [('dissous','parent','Comment Jacques arrive',"Un bataillon (le 5e) du 275e, qui est dissous","Jacques vient du 275e. Le 1er juin, il change de régiment sans l'avoir demandé.",[[165,265,615,315]]),
  ('grenade','temoin',"Un accident à l'exercice","Une grenade explose prématurément et blesse 11 soldats","Le lendemain de son arrivée. Le chiffre peut aussi se lire 4.",[[170,435,600,512]]),
  ('attente','lieu',"Deux semaines d'attente","Situation sans changement","La même phrase chaque jour. Tous savent où le régiment va ensuite.",[[760,335,1040,365]]),
  ('camions','lieu','Le départ',"Il est enlevé vers 16 h 30 par camions autos pour le camp de Nixéville","Le 23 juin. Les camions prennent la route de Verdun. Nixéville est à une dizaine de kilomètres de la ville.",[[755,693,1185,752]]),
  ('signal','parent','La veille',"Ordre est donné de se tenir prêt à partir au 1er signal","Le 26 juin, à midi. Jacques est blessé deux jours plus tard.",[[755,795,1165,852]])],
 ["1er juin. À dater du 1er juin, le régiment est constitué à 3 bataillons et 3 c[ompagn]ies de mitrailleuses par l'adjonction d'{dissous|un bataillon (le 5e) du 275e qui est dissous} […].","2 juin. Au cours d'un exercice de lancement de grenades, {grenade|une grenade explose prématurément et blesse 11 [?] soldats} de la 17e c[ompagn]ie.","3 juin. Le régiment quitte ses cantonnements dans la matinée et va s'embarquer à Bayon […]. 4 juin. Le régiment débarque à Nettancourt (Meuse) […].","11 juin. {attente|Situation sans changement}. [La même chose jusqu'au 22.]","23 juin. Le régiment quitte les cantonnements de Froidos et Waly et se porte à Triaucourt où il arrive vers 10 heures. {camions|Il est enlevé vers 16 h 30 par camions autos pour le camp de Nixéville} où il arrive vers 20 heures. 24 juin. Repos au camp de Nixéville.","26 juin. Le 26 à midi {signal|ordre est donné de se tenir prêt à partir au 1er signal}."],
 lieu='Meuse',cote='Mémoire des hommes, journal du 261e régiment, 26 N 731/1',mots=[['Cantonner',"Loger les soldats dans les maisons et les granges d'un village."]],apports=[['Lu',"Les mouvements du régiment."],['Déduit',"Jacques passe du 275e au 261e le 1er juin, d'après sa fiche : il fait partie de ce bataillon ou de la compagnie de mitrailleuses."]])
page('justin-fiche','registre-matricule-justin-beaujard',SI+'registre-matricule-justin-beaujard-1.jpg',"La fiche militaire de Justin : le genou",[195,210,1540,1690],
 "Justin a 19 ans quand il part au service. La guerre est finie depuis plus d'un an. Il en revient pourtant infirme.",
 [('portrait','epoux','Son portrait',"Cheveux roux, yeux gris-bleu, visage ovale, 1 mètre 66","C'est le seul portrait de lui sur le site.",[[1045,325,1500,390],[1290,480,1500,515]]),
  ('depart','lieu','Le départ',"Incorporé le 17 mars 1920","Au 121e régiment d'infanterie.",[[215,900,970,935]]),
  ('hopital','parent',"L'hôpital","Entré à l'hôpital mixte de Montluçon le 19 avril 1920","Un mois après son arrivée. Il y retourne en novembre et ne rejoint son corps qu'en février 1921.",[[215,1208,1025,1240]]),
  ('genou','parent','Le genou',"Séquelles d'arthrite purulente du genou","Une infection. Il n'y avait pas encore d'antibiotiques.",[[215,1515,1040,1580]]),
  ('raide','parent','Une jambe raide',"Ankylose en rectitude du genou droit, suite de résection du genou, raccourcissement de près de 6 cm","On lui a retiré l'articulation. Il sera pourtant cultivateur toute sa vie.",[[215,1600,985,1672]]),
  ('pension','temoin','La pension',"Pension permanente 60 %","Décidée à Limoges en octobre 1930, dix ans après.",[[205,1555,1020,1605]])],
 ["Né le 26 septembre 1900 à Bussière St Georges […], résidant à Genouillac, […] profession de cultivateur, fils de Jacques et de Jannot Marie. {portrait|Cheveux roux, yeux gris bleu, […] visage ovale, taille 1 m. 66}.","{depart|Incorporé le 17 mars 1920}. […] {hopital|Entré à l'hôpital mixte de Montluçon le 19 avril 1920}. Parti en congé de convalescence d'un mois le 24 juin 1920. Rentré au dépôt le 24 juillet 1920. Entré hôpital mixte de Montluçon le 3 novembre 1920. Sort le 24 décembre 1920 avec un congé de convalescence de 45 jours. […] Rejoint son corps le 27 février 1921.","Envoyé dans la disponibilité le 3 mars 1922. […] Réformé définitivement n° 1 […] pour gêne fonctionnelle du membre inférieur droit, {genou|séquelles d'arthrite purulente du genou}. Déjà réformé définitif n° 1, {pension|pension permanente 60 %} par la commission de réforme de Limoges du 2 octobre 1930. {raide|Ankylose en rectitude du genou droit suite de résection du genou, raccourcissement de près de 6 cm}."],
 lieu='Guéret (Creuse)',date='1920-1930',cote='Archives départementales de la Creuse, registre matricule, matricule 752',mots=[['Ankylose',"L'articulation ne plie plus."],['Résection',"L'opération qui enlève un morceau d'os."],['Réformé n° 1',"Renvoyé pour un mal attrapé pendant le service. Cela donne droit à une pension."]],apports=[['Lu',"Les dates, le mal et la pension."],['Lecture incertaine',"Quelques jours dans les dates d'hôpital."]])
page('paul-resistant','registre-matricule-paul-baptistin-velay-frere-auguste-resist',SI+'registre-matricule-paul-baptistin-velay-frere-auguste-resist-1.jpg',"La fiche militaire de Paul : la Résistance",[140,480,1450,2400],
 "La fiche était presque vide. Après la guerre, on y colle des feuilles entières pour raconter ce que Paul a fait en secret.",
 [('reseau','temoin','Le réseau',"Au réseau Résistance-Fer","Le réseau des cheminots. Paul travaille à l'administration du chemin de fer, à Avignon.",[[155,1310,815,1355]]),
  ('agent','parent','Agent',"Agent P1 du 1.10.42 au 31.12.43, puis agent P2 du 1.1.44 au 14.5.44","P2 : il ne fait plus que cela.",[[155,1262,985,1310],[155,1468,985,1512]]),
  ('mission','temoin','Un grade',"Chargé de mission de 3e classe, […] sous-lieutenant pendant la durée de la mission","",[[145,1672,745,1718],[145,1818,815,1912]]),
  ('interne','parent','La prison',"Interné résistant du 15.5.44 au 21.8.44","Quatorze semaines. Avignon est libérée quelques jours après.",[[145,1905,960,1975]]),
  ('citation','parent','La citation',"Incarcéré par la Gestapo, a conservé tout son sang-froid pour ne pas compromettre ses amis","",[[1000,1068,1425,1250]]),
  ('decorations','lieu','Les décorations',"Croix de guerre étoile d'argent, médaille de la Liberté","Puis la croix du combattant volontaire, en 1957.",[[1000,1310,1420,1448]]),
  ('cartes','lieu','Les cartes',"Carte d'interné résistant, carte du combattant, carte du combattant volontaire de la Résistance","Toutes les trois en 1952, huit ans après.",[[1000,495,1425,812]])],
 ["Classé dans l'affectation spéciale de l'administration des chemins de fer PLM à Avignon. […] A servi au FFC en qualité d'{agent|agent P1 du 1.10.42 au 31.12.43} {reseau|au réseau résistance fer}, attestation d'appartenance FFC […]. A servi au FFC en qualité d'{agent|agent P2 du 1.1.44 au 14.5.44} […] en qualité de {mission|chargé de mission de 3e classe}, grade correspondant homologué par la commission nationale d'homologation, {mission|sous-lieutenant pendant la durée de la mission}. {interne|Interné résistant du 15.5.44 au 21.8.44}.","{cartes|Carte d'interné résistant n° 121301.615 du 28.3.52. Carte du combattant n° 28402 du 2.5.52. Carte du combattant volontaire de la Résistance […] du 24.6.52}.","Citations. Cité à l'o[rdre] de la division : agent de renseignements en territoire occupé par l'ennemi, a porté la lutte contre l'Allemand à un rare degré de dévouement. {citation|Incarcéré par la Gestapo, a conservé tout son sang-froid pour ne pas compromettre ses amis}.","Décorations. {decorations|Croix de guerre étoile d'argent. Médaille de la Liberté}."],
 lieu='Avignon (Vaucluse)',date='1942-1957',mots=[['FFC',"Forces françaises combattantes : les réseaux de renseignement de la France libre."],['P1, P2',"P1 : un agent qui garde son métier. P2 : un agent à plein temps."]],apports=[['Lu',"Les dates, la citation et les décorations."],['Lecture incertaine',"Quelques numéros de décision."]])
RT,v1,v2,v3=montage('Mariage-Thomas-Jannot-1793-montage.jpg',[(SI+'mariage-antoine-thomas-jannot-1793-1.jpg',(215,1105,1035,1395)),(SI+'mariage-antoine-thomas-jannot-1793-1.jpg',(1120,85,1940,1365)),(SI+'mariage-antoine-thomas-jannot-1793-2.jpg',(215,140,1035,500))])
w=lambda f,x0,y0,x1,y1:f(x0,(y0+y1)/2,x1,(y0+y1)/2,(y1-y0)/2)
page('thomas-1793','mariage-antoine-thomas-jannot-1793',RT,"Le second mariage du 29 janvier 1793",[0,0,820,1958],
 "L'acte tient sur trois pages. La France est en République depuis quatre mois. Ce n'est plus le curé qui marie, mais un commissaire de la commune.",
 [('date','lieu','La date',"Vingt-neuf janvier mil sept cent quatre-vingt-treize, l'an second de la République","Louis XVI a été guillotiné huit jours plus tôt.",[w(v1,340,1118,1000,1160),w(v1,240,1160,1000,1200)]),
  ('antoine','epoux','Le marié',"Antoine Thomas, laboureur, demeurant à la Chinaux","",[w(v2,1345,268,1900,305),w(v2,1130,308,1385,350)]),
  ('orphelin','parent','Ses parents',"Fils mineur et légitime de défunt Barthélemi Thomas, laboureur, et de défunte Marie Bourdon","Il est orphelin de père et de mère.",[w(v2,1620,350,1900,390),w(v2,1130,395,1890,440),w(v2,1130,440,1560,485)]),
  ('jeanne','epoux','La mariée',"Jeanne Jannot, de Cheztrilleau, fille mineure et légitime de défunt Jean Jannot, laboureur, et de Marie Doizon","",[w(v2,1650,480,1890,520),w(v2,1130,525,1890,575),w(v2,1130,575,1720,622)]),
  ('frere','temoin','Son frère',"Barthélemi Jannot, laboureur, âgé de trente-quatre ans, […] frère de la future","",[w(v2,1700,610,1860,650),w(v2,1130,660,1740,712),w(v2,1130,720,1540,762)]),
  ('oncles','temoin','Les oncles',"Philippe Ladet, 48 ans, et Léonard Ladet, 40 ans, laboureurs, oncles au futur","Les mêmes témoins que pour le mariage d'avant.",[w(v2,1270,810,1880,865),w(v2,1130,858,1930,912),w(v2,1130,910,1920,962),w(v2,1130,962,1400,1005)]),
  ('signer','temoin','Les signatures',"Déclaré ne savoir signer","Seul Jany, le commissaire, signe.",[w(v3,770,360,960,400),w(v3,225,402,440,445)])],
 ["Aujourd'hui {date|vingt neuf janvier mil sept cent quatre vingt treize, l'an second de la république française}, à onze heures du matin, […] dans la salle publique de la maison commune de la municipalité de Nouzerine, par devant nous Jean Baptiste Jany, commissaire nommé","par le Conseil général de la commune du dit lieu pour recevoir les actes destinés à constater les naissances, mariages et décès, ont comparu {antoine|Antoine Thomas, laboureur, demeurant à la Chinaux}, municipalité de Nouzerine, district de Boussac, département de la Creuse, {orphelin|fils mineur et légitime de deffunt Barthélemi Thomas, laboureur, et de deffunte Marie Bourdon} […], et {jeanne|Jeanne Jannot, de Cheztrilleau, fille mineure et légitime de deffunt Jean Jannot, laboureur, et de Marie Doizon}, vivante, demeurante à Cheztrilleau ;","assistés de {frere|Barthélemi Jannot, laboureur, âgé de trente quatre ans, demeurant à Cheztrilleau, frère de la future}, et de Pierre Jannot, laboureur, âgé de trente quatre ans, cousin germain de la future, {oncles|de Philippe Ladet, laboureur, âgé de quarante huit ans, oncle au futur, et de Léonard Ladet, laboureur, âgé de quarante ans, demeurant à Bourgieu [?], oncle au futur} […].","[…] les deux mariés, ainsi que Barthélemi Jannot, Pierre Jannot, Philippe Ladet et Léonard Ladet, témoins, ayant sur notre interpellation {signer|déclaré ne savoir signer}. Jany, commissaire."],
 mots=[['Laboureur',"Un paysan qui possède son attelage."],['District',"Une division du département, pendant la Révolution."]],apports=[['Lu',"Les mariés, leurs parents et les témoins."],['Lecture incertaine',"Les noms des hameaux."]],aide="Trois morceaux de l'acte, mis l'un sous l'autre. Les pages entières sont dans « Actes ».")
page('jules-velay-fiche','registre-matricule-jules-velay',SI+'registre-matricule-jules-velay-1.jpg',"La fiche militaire de Jules : l'armée, puis le rail",[290,240,1555,1560],
 "Jules fait deux ans de service. Ensuite, chaque fois que l'armée l'appelle, le chemin de fer le garde.",
 [('naissance','epoux','Son état civil',"Né le 4 mai 1869 à Orange","Fils d'Antoine Roch, mécanicien, et de Rosalie Claudine Buisson.",[b(325,440,830,436,18)]),
  ('metier','parent','Son métier',"Profession d'ajusteur mécanicien","Il façonne et assemble les pièces des machines.",[b(625,540,940,538,18)]),
  ('portrait','temoin','Son portrait',"Bruns, front ordinaire, nez petit, menton rond, visage ovale. 1 mètre 58","",[[1070,430,1520,548]]),
  ('faible','lieu','Ajourné',"Ajourné pour faiblesse en 1890, bon en 1891","Son fils Auguste sera exempté pour la même raison, en 1918.",[[300,775,880,840]]),
  ('armurier','temoin','Soldat armurier',"Soldat armurier le 27 septembre 1892","L'armée se sert de ses mains : il répare les armes du 141e régiment.",[b(600,1035,1010,1028,18)]),
  ('rail','parent','Au chemin de fer',"Classé non-disponible des chemins de fer PLM, ajusteur à Veynes","Veynes, dans les Hautes-Alpes : c'est là qu'il se marie et qu'Auguste naît en 1898.",[[340,1375,1055,1422],[340,1435,1055,1478]]),
  ('avignon','lieu',"Chef d'équipe","Brigadier-ajusteur à Avignon (n'a pas été mobilisé)","En 1914, à 45 ans, il reste à l'atelier.",[[655,1466,1060,1502],[340,1496,615,1528]])],
 ["Velay, Jules Louis. {naissance|Né le 4 mai 1869, à Orange}, […] résidant à Avignon, […] {metier|profession d'ajusteur mécanicien}, fils de feu Antoine Roch et de Buisson Rosalie Claudine. {portrait|Cheveux et sourcils bruns, yeux bruns, front ordinaire, nez petit, bouche petite, menton rond, visage ovale. Taille 1 m. 58}.","{faible|Ajourné pour faiblesse en 1890. Bon en 1891}. Parti pour le 141e Régiment d'Infanterie le 12 novembre 1891 […]. {armurier|Soldat armurier le 27 septembre 1892}. Soldat de 1re classe le 29 novembre 1892. Envoyé en congé le 24 septembre 1893. […] Certificat de bonne conduite : accordé.","{rail|Classé non-disponible des chemins de fer PLM, ajusteur à Veynes}, du 27 août 1894 au 10 octobre 1894. {rail|Classé non-disponible des chemins de fer PLM, ajusteur à Veynes}, du 10 août 1895. {avignon|Brigadier-ajusteur à Avignon (n'a pas été mobilisé)}."],
 lieu='Avignon (Vaucluse)',date='1889-1918',mots=[['Non-disponible',"Un homme que l'armée laisse à son poste, parce que son travail est indispensable."]],apports=[['Lu',"Le métier, le service et le classement au chemin de fer."]])
page('louis-lepreux-fiche','registre-matricule-louis-lepreux',SI+'registre-matricule-louis-lepreux-1.jpg',"La fiche militaire de Louis : le lampiste",[210,270,1590,1500],
 "La fiche raconte comment le fils des deux domestiques entre au chemin de fer. Il n'en sortira plus.",
 [('naissance','epoux','Son état civil',"Né le 25 avril 1884 à Lucy-le-Bocage","",[b(300,312,900,306,18)]),
  ('domestique','temoin','Son premier métier',"Profession de domestique","Comme son père et sa mère avant lui.",[b(645,420,945,418,16)]),
  ('portrait','temoin','Son portrait',"Blonds, yeux châtain clair, menton rond, visage plein. 1 mètre 73","",[[1125,295,1575,425]]),
  ('service','lieu','Le service',"Incorporé au 67e régiment d'infanterie à compter du 9 octobre 1905","Deux ans, à Soissons. Il revient soldat de 1re classe.",[[320,825,1090,865]]),
  ('lampiste','parent','Lampiste',"Classé dans l'affectation spéciale comme lampiste à la Compagnie des chemins de fer de l'Est du 5 février 1912","Il entretient les lampes des gares et des trains.",[[305,1290,1000,1355]]),
  ('guerre','parent','1914',"Rappelé à l'activité le 2 août 1914 […] et maintenu provisoirement à la disposition de la Commission de Réseau de l'Est","Rappelé, mais à son poste : les trains de l'Est portent les soldats et les canons vers le front.",[[300,1355,1015,1450]]),
  ('gares','lieu','De gare en gare',"Provins, 22 juillet 1911 ; Château-Thierry, gare, 1927","C'est à Château-Thierry que son fils rencontrera la famille Desjardins.",[[1100,1310,1530,1435]])],
 ["Lepreux, Louis Théodore. {naissance|Né le 25 avril 1884, à Lucy le Bocage}, canton de Charly sur Marne, […] résidant à Neuilly Saint Front, […] {domestique|profession de domestique}, fils de Joseph Théodore et de Crouzet Delphine. {portrait|Cheveux et sourcils blonds, yeux châtain clair, front couvert, nez moyen, bouche moyenne, menton rond, visage plein. Taille 1 m. 73}.","{service|Incorporé au 67e Régiment d'Infanterie à compter du 9 octobre 1905} […]. Soldat de 1re classe le 11 juillet 1906. Envoyé dans la disponibilité le 29 septembre 1907.","{lampiste|Classé dans l'affectation spéciale comme lampiste à la Cie des chemins de fer de l'Est du 5 février 1912}. {guerre|Rappelé à l'activité le 2 août 1914 (mobilisation générale) et maintenu provisoirement à la disposition de la Commission de Réseau de l'Est}.","{gares|22 juillet 1911, rue des Capucins [?], Provins. 15 mai 1927, Château-Thierry, gare}."],
 lieu='Soissons (Aisne)',date='1905-1927',cote="Registre matricule, matricule 162, classe 1904",apports=[['Lu',"Les métiers, les dates et les adresses."],['Lecture incertaine',"Le nom de la rue à Provins."]])

# ---------- Maisons des Floquet
RF=F+'floquet/maisons/registres/'
PC,c1=montage('Plan-Les-Coussieres.jpg',[(RF+'Cadastre-plan-Saint-Marien-Les-Coussieres-3P1940-vue5.jpg',(1350,1640,2350,2300))])
Q=lambda f,*c:[v for i in range(0,8,2) for v in f(c[i],c[i+1],0,0,0)[:2]]      # quatre coins, dans un montage
R_=lambda f,x0,y0,x1,y1:Q(f,x0,y0,x1,y0,x1,y1,x0,y1)
page('coussieres-plan','cadastre-les-coussieres-plan',PC,"Le plan des Coussières",[0,0,1000,660],
 "Le géomètre a dessiné une seule ferme : deux bâtiments face à face, une cour, deux jardins. Sur cette feuille, l'ouest est en haut.",
 [('nom','lieu','Le hameau',"Les Coussières","",[R_(c1,1752,1825,2205,1912)]),
  ('maison','parent','La maison',"579, le bâtiment du bas","Il touche le jardin appelé « de maison ». C'est très probablement là que Pierre est né.",[Q(c1,1606,1928,1672,1970,1664,2012,1574,1960)]),
  ('grange','temoin','La grange',"579, le bâtiment du haut","Il touche le « jardin de la grange ». Les deux bâtiments et la cour ont le même numéro.",[Q(c1,1615,1846,1722,1820,1735,1858,1627,1888)]),
  ('jardin','epoux','Le jardin de la maison',"580","",[R_(c1,1680,1935,1742,1992)]),
  ('chanvre','epoux','La chènevière',"581","On y faisait pousser le chanvre, pour filer la toile de la maison.",[R_(c1,1630,2060,1760,2125)])],
 ["{nom|Les Coussières}. Parcelles : {maison|579}, maison ; {grange|579}, grange, écurie et cour ; {jardin|580}, jardin ; {chanvre|581}, chènevière."],
 lieu='Saint-Marien (Creuse)',mots=[['Chènevière',"Un champ de chanvre."]],apports=[['Lu',"Le nom, les bâtiments et les numéros."],['Déduit',"Quel bâtiment est la maison : ce sont les noms des deux jardins qui le disent."]],aide="Un morceau de la feuille. La feuille entière est dans « Actes ».")
PE,c2=montage('Parcelles-Les-Coussieres.jpg',[(RF+'Cadastre-etat-de-section-Les-Coussieres-3P1587-1-vue178.jpg',(1060,935,2540,2360))])
page('coussieres-parcelles','cadastre-les-coussieres-parcelles',PE,"À qui sont Les Coussières ?",[0,0,1480,1425],
 "Cette liste va avec le plan. Pour chaque numéro, elle donne le propriétaire, le nom du lieu et ce qu'on y trouve.",
 [('nom','temoin','Le propriétaire',"Bourdon Gentier, Ét[ien]ne Ant[oi]ne, à Beaufort, p[our] s[on] d[omai]ne des Coussières","Il habite ailleurs. « Id. » le répète à chaque ligne : tout est à lui. Le second mot du nom est difficile à lire.",[R_(c2,1075,965,1505,1055)]),
  ('maison','parent','La maison',"579, Les Coussières, m[ais]on, g[range], écurie et cour","C'est la seule maison du hameau. Les Floquet n'ont donc pas pu habiter ailleurs, dans cette commune.",[R_(c2,1555,1890,2025,1978)]),
  ('jardins','epoux','Les deux jardins',"578, le jardin de la grange ; 580, de maison, jardin","",[R_(c2,1555,1772,2025,1862),R_(c2,1555,2130,2030,2195)]),
  ('chanvre','epoux','Le chanvre',"581, la chènevière","Près d'un demi-hectare.",[R_(c2,1555,2250,2040,2312)]),
  ('terres','lieu','Autour',"Pâture, bois taillis, prés, terres et châtaigneraie","On vivait en grande partie de ce que donnait la ferme, châtaignes comprises.",[R_(c2,1555,960,2020,1745)])],
 ["{nom|Bourdon Gentier [?], Étienne Antoine, à Beaufort, pour son domaine des Coussières}.","{terres|571, de la Guérenne, pâture. 572, la Brande, bois taillis. 573, de la Font, pré. 574, le Not, pré. 575, de la Grange, terre. 576, champ de la Guérenne, terre. 577, la Plante, châtaigneraie.}","{jardins|578, le jardin de la grange, jardin.} {maison|579, les Coussières, maison, grange, écurie et cour.} {jardins|580, de maison, jardin.} {chanvre|581, la Chènevière, chènevière.} 582, Topignière, terre."],
 lieu='Saint-Marien (Creuse)',mots=[['Domaine',"Une ferme entière, confiée à une famille de colons."],['Brande',"Une lande, avec des bruyères et des genêts."]],apports=[['Lu',"Les parcelles et leur usage."],['Lecture incertaine',"Le nom « Gentier »."]])
PH,c3=montage('Plan-Chereix.jpg',[(RF+'Cadastre-plan-Chatelus-Chereix-3P1860-vue4.jpg',(2050,2420,3150,3120))])
page('chereix-plan','cadastre-chereix-plan',PH,"Le plan de Chereix",[0,0,1100,700],
 "Le hameau au XIXe siècle, bien avant l'arrivée des Floquet. Les bâtiments sont en rose.",
 [('nom','lieu','Le hameau',"Chereix","",[R_(c3,2580,2695,2885,2805)]),
  ('a381','parent','La maison probable',"381","La seule maison de cette partie de la ferme qui reste comptée comme maison après 1926.",[Q(c3,2426,2526,2460,2545,2420,2614,2392,2598)]),
  ('a382','temoin',"L'autre partie","382 et 385","Des maisons jusque vers 1926, puis des bâtiments agricoles. La famille a pu y habiter avant.",[Q(c3,2380,2628,2412,2648,2362,2715,2332,2696),Q(c3,2318,2712,2348,2732,2330,2759,2299,2740)]),
  ('a425','epoux','La maison de maître',"425","Celle de la propriétaire, la veuve Appert. Elle compte treize ouvertures.",[Q(c3,2543,2820,2643,2830,2638,2866,2536,2854)])],
 ["{nom|Chereix}. À gauche du chemin, les bâtiments de la ferme : {a381|381}, {a382|382}, 383, {a382|385}, 386 et 387. En face, la maison de maître : {a425|425}."],
 apports=[['Lu',"Le plan et les numéros."],['Probable',"Que la famille ait habité la parcelle 381."]],aide="Un morceau de la feuille. La feuille entière est dans « Actes ».")
PM,m0,m1,m2=montage('Maisons-Chereix-1911.jpg',[(RF+'Matrice-batiments-1911-1961-ferme-de-Chereix-3P2329-vue74.jpg',(160,1590,1840,1732)),(RF+'Matrice-batiments-1911-1961-ferme-de-Chereix-3P2329-vue74.jpg',(160,1945,1840,2240)),(RF+'Matrice-batiments-1911-1961-ferme-de-Chereix-3P2329-vue74.jpg',(160,2325,1840,2385))])
page('chereix-maisons','cadastre-chereix-maisons-1911',PM,"La ferme de Chereix, dans le registre des maisons",[0,0,1680,525],
 "Aucun Floquet ni Auvity n'est propriétaire dans la commune entre 1911 et 1961. Leur ferme était très probablement celle-ci.",
 [('nom','temoin','Les propriétaires',"Moreigne Henri, médecin, nu-propriétaire par Appert veuve née Aubret, usufruitière, 55 boulevard Pasteur à Paris et à Chereix","Le médecin possède les murs. La veuve garde l'usage de la ferme jusqu'à sa mort. Le recensement écrit son nom « Aubray ».",[[205,20,1475,128]]),
  ('a381','parent','La maison probable',"381, Chereix, maison","Six ouvertures. Elle n'est jamais rayée.",[m1(545,1972,1015,1974,22)]),
  ('a382','lieu','Les maisons déclassées',"382 et 385, Chereix, maison. 1926 : b[âtiment] rural","Rayées vers 1926 : elles deviennent des granges ou des étables.",[m1(545,2022,1100,2026,21),m1(545,2067,1100,2070,21),m1(280,2015,520,2022,22),m1(280,2060,520,2067,20)]),
  ('a425','epoux','La maison de maître',"425, Chereix, maison","Son revenu est près de cinq fois celui de la 381.",[m1(545,2118,1050,2118,22)]),
  ('a388','temoin','Un achat',"1925 : 388, Chereix, maison","",[m2(565,2356,1050,2358,24)])],
 ["Case 212. M. {nom|Moreigne Henri, médecin, nu-propriétaire par Appert veuve née Aubret [?], usufruitière, 55 boulevard Pasteur à Paris et à Chereix}.","{a381|A 381, Chereix, maison}. {a382|A 382, do, do. 1926, bâtiment rural. A 385, do, do. Id., bâtiment rural}. {a425|A 425, do, do}. A 425, do, do. 1926, bâtiment rural. A 425, do, pavillon.","1925, tiré de 175 : {a388|A 388, Chereix, maison}."],
 mots=[['Nu-propriétaire',"Celui à qui le bien reviendra, mais qui ne peut pas encore s'en servir."],['Usufruitière',"Celle qui s'en sert, ou en touche le loyer, jusqu'à sa mort."],['Ouvertures',"Les portes et les fenêtres, sur lesquelles on payait un impôt."]]+MC,
 apports=[['Lu',"Les noms, les parcelles et les dates."],['Très probable',"Que ce soit la ferme des Floquet : on y arrive en comparant les recensements de 1911 et de 1921."]],aide="Trois morceaux de la page. Elle nomme aussi des propriétaires plus récents, que l'on ne montre pas.")
P11,n1,n2=montage('Recensement-1911-Chereix-montage.jpg',[(RF+'Recensement-1911-Chereix-6M171-2-vue71.jpg',(1530,1182,2440,1325)),(RF+'Recensement-1911-Chereix-6M171-2-vue72.jpg',(470,632,1380,972))])
page('chereix-1911','recensement-1911-chereix',P11,"Le recensement de 1911 : avant les Floquet",[0,0,910,497],
 "Les Floquet ne sont pas encore à Chereix. Cette page dit qui tenait la ferme avant eux.",
 [('veuve','temoin','La propriétaire',"Aubray Laurence, 1837, née à Argenton, chef","C'est la veuve Appert. Elle a 73 ou 74 ans.",[n1(1665,1210,2430,1198,20)]),
  ('bonnes','temoin','Ses deux domestiques',"Simonet Marie, 1860, et Chezeau Maria, 1864, domestiques","Leur patronne est écrite « V[euv]e Appert ». C'est ce mot qui permet de faire le lien.",[n1(1665,1256,2435,1248,20),n1(1665,1304,2435,1296,20)]),
  ('fermier','parent','Le fermier',"Chambaraud Léonard, 1874, chef, cultivateur, patron","Il a trois domestiques : c'est une grosse ferme.",[n2(580,668,1370,652,20)]),
  ('pasquet','lieu','Le domestique',"Pasquet Jean, 1874, domestique, cultivateur chez Chambaraud","Retenez son nom : il est encore là en 1921, mais son patron s'appelle Floquet.",[n2(580,860,1375,848,20)])],
 ["Chereix. Maison 368, ménage 372. {veuve|1250. Aubray Laurence, 1837, Argenton, chef.} {bonnes|1251. Simonet Marie, 1860, St Dizier, domestique, Vve Appert. 1252. Chezeau Maria, 1864, Châtelus, id., id.}","Maison 376, ménage 377. {fermier|1268. Chambaraud Léonard, 1874, Bétête, chef, cultivateur, patron.} 1269 à 1271. Ses trois enfants. {pasquet|1272. Pasquet Jean, 1874, Châtelus, domestique, cultivateur, Chambaraud.} 1273. Langlois Augustine, 1884, domestique. 1274. Denizard Henri Jean, 1899, domestique."],
 qui='pierref68 zelie',mots=MR,apports=[['Lu',"Les noms, les métiers et les patrons."],['Déduit',"Chambaraud tenait la ferme avant Pierre Floquet : même domestique, même place dans la liste."]],aide="Deux morceaux de deux pages qui se suivent. Les pages entières sont dans « Actes ».")
P21,o0,o1,o2,o3=montage('Recensement-1921-Chereix-montage.jpg',[(RF+'Recensement-1921-Floquet-Chereix-6M184-2-vue21.jpg',(3230,1902,4730,2165)),(RF+'Recensement-1921-Floquet-Chereix-6M184-2-vue21.jpg',(3230,2985,4730,3235)),(RF+'Recensement-1921-Floquet-Chereix-6M184-2-vue22.jpg',(1205,655,2705,1725)),(RF+'Recensement-1921-Floquet-Chereix-6M184-2-vue22.jpg',(1205,2160,2705,2250))],[(2,960,1455,2720,1632)])
page('chereix-1921','recensement-1921-chereix-floquet',P21,"Le recensement de 1921 : quinze à table",[0,0,1500,1715],
 "Dix ans ont passé. Pierre Floquet est maintenant le patron de la ferme, avec quinze personnes sous son toit.",
 [('veuve','temoin','La propriétaire',"Aubray Laurence, 1837, chef","Toujours là, avec une seule domestique.",[o0(3290,1947,4720,1925,32)]),
  ('pierre','epoux','Pierre et Zélie',"Floquet Pierre, 1869, chef, cultivateur, patron ; Floquet Zélie, 1873, femme","« Patron » : il travaille à son compte. La ferme, elle, n'est pas à lui.",[o1(3290,3047,4720,3015,32),o1(3290,3120,4720,3090,32)]),
  ('michel','epoux','Michel',"Floquet Michel, 1893, fils, cultivateur","Le fils fait prisonnier à Verdun en 1916.",[o1(3290,3192,4720,3162,32)]),
  ('marie','temoin','Marie, belle-fille ?',"Floquet Marie, 1894, née à Genouillac, fille","« Belle » est barré devant « fille ». Aucun autre enfant n'est né à Genouillac : c'est peut-être la femme de Michel.",[o2(1240,712,2690,698,32)]),
  ('gendres','parent','Les gendres et leurs femmes',"Aumaréchal Lucien, gendre, et Eugénie, 1895 ; Routhon René, beau-fils, et Louise, 1897","Les deux hommes travaillent pour leur beau-père.",[o2(1240,798,2690,780,32),o2(1240,882,2690,872,32),o2(1240,964,2690,952,32),o2(1240,1054,2690,1048,32)]),
  ('leonie','parent','Léonie',"Floquet Léonie, 1903, fille","Trois ans plus tard, elle épouse Alphonse Auvity. Sa sœur Ernestine, mariée l'année d'avant, n'est pas dans la maison.",[o2(1240,1152,2690,1148,32)]),
  ('petits','epoux','Les plus jeunes',"Marie, 1907, Georges et Lucien, 1909, puis Lucie et Renée","Les deux dernières sont floutées : on ne connaît pas leur décès.",[o2(1240,1240,2690,1235,32),o2(1240,1325,2690,1322,32),o2(1240,1410,2690,1415,32)]),
  ('mere','epoux','La grand-mère',"Floquet Madeleine, 1842, née à Soumans, mère","Madeleine Dumery, la mère de Pierre. Elle meurt ici deux ans plus tard, à 80 ans.",[o2(1240,1676,2690,1686,32)]),
  ('pasquet','lieu','Le domestique',"Pasquet Jean, 1874, domestique, Floquet","Le même qu'en 1911 : il est resté quand le fermier a changé.",[o3(1240,2205,2690,2216,32)])],
 ["Chereix. {veuve|1065. Aubray Laurence, 1837, Argenton, chef.} 1066. Chezeau Marie, 1864, domestique.","Maison 371, ménage 358. {pierre|1078. Floquet Pierre, 1869, Préveranges, chef, cultivateur, patron. 1079. Floquet Zélie, 1873, Clugnat, femme.} {michel|1080. Floquet Michel, 1893, La Cellette, fils, cultivateur.}","{marie|1081. Floquet Marie, 1894, Genouillac, [belle, barré] fille.} {gendres|1082. Aumaréchal Lucien, 1891, St Dizier, gendre, cultivateur, Floquet. 1083. Aumaréchal Eugénie, 1895, Tercillat, fille. 1084. Routhon René, 1898, Châtelus, beau-fils, cultivateur, Floquet. 1085. Routhon Louise, 1897, Tercillat, fille.} {leonie|1086. Floquet Léonie, 1903, La Cellette, fille.}","{petits|1087. Floquet Marie, 1907, id., id. 1088. Floquet Georges, 1909, Bétête, fils. 1089. Floquet Lucien, 1909, id., id. 1090. Lucie, fille. 1091. Renée, fille.} {mere|1092. Floquet Madeleine, 1842, Soumans, mère.}","{pasquet|1098. Pasquet Jean, 1874, Châtelus, chef, domestique, Floquet.}"],
 mots=MR,apports=[['Lu',"Les quinze personnes, leurs liens et leurs patrons."],['À noter',"Michel est né à Tercillat, d'après son acte, et Madeleine à Lavaufranche. La liste se trompe souvent sur les lieux."]],aide=BOUT)

# ---------- Maisons des Auvity
page('simonet-1846','recensement-pop-saint-palais-1846',SI+'recensement-pop-saint-palais-1846-1.jpg',"Le recensement de 1846 : une seule maison au Simonet",[60,575,900,888],
 "Neuf ans après la mort de Denis, sa veuve est toujours au Simonet. Elle s'est remariée.",
 [('simonet','lieu','Le hameau',"Simonest : maison 1, ménage 1","Il n'y a qu'une maison. Celle-ci est donc très probablement celle où Denis est mort.",[b(115,682,245,665,16),b(270,603,330,603,14)]),
  ('louis','temoin','Le nouveau mari',"Debize Louis, cultivateur, chef de ménage, 50 ans","",[b(375,600,850,591,13)]),
  ('francoise','epoux','La mère',"Amichot Françoise, sa femme, 54 ans","Françoise Amichaut, veuve de Denis.",[b(375,628,850,617,13)]),
  ('jeanne','temoin','Leur fille',"Debize Jeanne, fille du chef de ménage, 6 ans","",[b(375,662,850,652,14)]),
  ('gabriel','parent','Gabriel',"Auvity Gabriel, fils id., 18 ans","L'ancêtre de Camille. Cinq ans plus tard, il se marie et part pour Préveranges.",[b(375,725,850,718,14)]),
  ('enfants','epoux','Ses frères et sa sœur',"François, 22 ans, Augustin, 17 ans, Jacques, 15 ans, et Marie, 12 ans","Sur la ligne de François : « fils de la femme Debize ».",[b(375,693,850,686,15),b(375,766,850,752,14),b(375,800,850,788,13),b(375,833,850,822,14)]),
  ('marteau','temoin','La domestique',"Marteaux Françoise, domestique, 22 ans","",[b(375,865,850,858,13)])],
 ["{simonet|Simonest. Maison 1, ménage 1.} {louis|1. Debize Louis, cultivateur, chef de ménage, 50 ans.} {francoise|2. Amichot Françoise, sa femme, 54 ans.} {jeanne|3. Debize Jeanne, fille du chef de ménage, 6 ans.} {enfants|4. Auvity François, fils de la femme Debize, 22 ans.} {gabriel|5. Auvity Gabriel, fils id., 18 ans.} {enfants|6. Auvity Augustin, fils id., 17 ans. 7. Auvity Jacques, fils id., 15 ans. 8. Auvity Marie, fille id., 12 ans.} {marteau|9. Marteaux Françoise, domestique, 22 ans.}"],
 lieu='Saint-Palais (Allier)',cote="Archives départementales de l'Allier, recensement de Saint-Palais, 1846",apports=[['Lu',"Les neuf personnes et leurs liens."],['Lecture incertaine',"Le prénom de la domestique."]])
page('mont-1861','recensement-pop-preverange-1866',SI+'recensement-pop-preverange-1866-1.jpg',"Le recensement de Mont : Louis enfant",[1050,60,1900,490],
 "Gabriel et Françoise vivent à Mont avec trois garçons. Louis, le plus jeune, est l'ancêtre de Camille.",
 [('gabriel','epoux','Le père',"Auvity Gabriel, cult[ivateu]r, 33 ans","",[b(1226,227,1795,222,17)]),
  ('francoise','epoux','La mère',"Cotineau Françoise, sa femme, 26 ans","",[b(1226,267,1795,262,17)]),
  ('louis','parent','Louis',"Auvity Louis, leur fils, 5 ans","Il est né à Mont le 17 janvier 1857.",[b(1226,384,1795,381,17)]),
  ('freres','epoux','Ses frères',"Vincent, 10 ans, et Jean, 7 ans","",[b(1226,305,1795,301,17),b(1226,345,1795,341,17)]),
  ('claire','temoin','La domestique',"Thomas Claire, domestique, 24 ans","",[b(1226,424,1795,420,17)]),
  ('marie','temoin','Une petite fille',"Rivière Marie, 4 ans","Elle n'est pas de la famille. Après « fille de », on lit peut-être « Noël Gilberte ».",[b(1226,462,1795,462,18)])],
 ["Suite et fin de Mont. Maison 22, ménage 22. {gabriel|1. Auvity Gabriel, cultivateur, 33 ans.} {francoise|2. Cotineau Françoise, sa femme, 26 ans.} {freres|3. Auvity Vincent, leur fils, 10 ans. 4. Auvity Jean, id., 7 ans.} {louis|5. Auvity Louis, id., 5 ans.} {claire|6. Thomas Claire, domestique, 24 ans.} {marie|7. Rivière Marie, fille de [Noël Gilberte ?], 4 ans.}"],
 lieu='Préveranges (Cher)',cote='Archives départementales du Cher, 6 M 0009',apports=[['Lu',"Les sept personnes de la maison 22."],['À noter',"Louis a 4 ans, pas 5 : les âges des recensements sont souvent approximatifs."]])

RA=F+'auvity/maisons/registres/'
page('age-1872','recensement-1872-l-age',RA+'Recensement-1872-Auvity-L-Age-6M0064-vue27.jpg',"Le recensement de 1872 : Gabriel métayer",[1465,455,2730,1000],
 "La famille a quitté Mont pour L'Âge, un hameau voisin de la même commune. Louis a 15 ans.",
 [('gabriel','epoux','Gabriel',"Auvity Gabriel, métayer, 44 ans, Allier","La liste le dit né dans l'Allier. Son acte de naissance dit Préveranges, dans le Cher.",[b(1765,512,2570,512,22)]),
  ('francoise','epoux','Sa femme',"Cotineau Françoise, sa femme, 36 ans, Cher","",[b(1765,570,2570,570,24)]),
  ('louis','parent','Louis',"Auvity Louis, son fils, 15 ans","L'ancêtre de Camille.",[b(1765,741,2570,741,22)]),
  ('freres','epoux','Les autres enfants',"Vincent, 19 ans, Jean, 18 ans, Auguste et Louise, 9 ans, François, 5 ans","Auguste et Louise ont le même âge : peut-être des jumeaux.",[b(1765,627,2570,627,22),b(1765,687,2570,687,22),b(1765,802,2570,802,22),b(1765,860,2570,860,22),b(1765,917,2570,917,22)]),
  ('bonne','temoin','La domestique',"Rabret [?] Françoise, domestique, 25 ans","",[b(1765,973,2570,973,20)]),
  ('age','lieu','Le hameau',"L'Âge : maison 5, ménage 5","Cinq maisons en tout.",[b(1602,745,1690,745,32)])],
 ["{age|L'Âge (fin). Maison 5, ménage 5.} {gabriel|18. Auvity Gabriel, métayer, 44 ans, Allier.} {francoise|19. Cotineau Françoise, sa femme, 36 ans, Cher.} {freres|20. Auvity Vincent, son fils, 19 ans, Allier. 21. Auvity Jean, id., 18 ans, Cher.} {louis|22. Auvity Louis, id., 15 ans, id.} {freres|23. Auvity Auguste, id., 9 ans, id. 24. Auvity Louise, sa fille, 9 ans, id. 25. Auvity François, son fils, 5 ans, id.} {bonne|26. Rabret [?] Françoise, domestique, 25 ans, id.}"],
 mots=[['Métayer',"Il cultive la ferme d'un autre et partage la récolte avec lui."]],apports=[['Lu',"Les neuf personnes, leurs âges et le métier de Gabriel."],['Lecture incertaine',"Le nom de la domestique."]])
P91,a0,a1=montage('Recensement-1891-L-Age-montage.jpg',[(RA+'Recensement-1891-Auvity-L-Age-6M0108-vue31.jpg',(100,1312,1330,1538)),(RA+'Recensement-1891-Auvity-L-Age-6M0108-vue31.jpg',(1465,285,2695,668))])
page('age-1891','recensement-1891-l-age',P91,"Le recensement de 1891 : le père et le fils",[0,0,1230,625],
 "Près de vingt ans plus tard, Gabriel est toujours à L'Âge. Louis a maintenant sa propre maison dans le hameau.",
 [('gabriel','epoux','Gabriel et Françoise',"Auvity Gabriel, 63 ans, cult[ivateu]r, chef ; Cotineau Françoise, 56 ans, sa femme","Maison 1. Il n'est plus dit métayer.",[a0(395,1343,1190,1340,25),a0(395,1398,1190,1395,25)]),
  ('ferrasson','temoin','Le pensionnaire',"Ferrasson Gilbert, 70 ans, rentier, son pensionnaire","Il paie pour être logé et nourri. Il porte le nom du maire de 1857, mais rien ne dit que ce soit lui.",[a0(395,1455,1215,1452,24)]),
  ('bonne','temoin','La domestique',"Boulade Clara, 14 ans, sa domestique","",[a0(395,1509,1230,1506,24)]),
  ('louis','parent','Louis et Catherine',"Auvity Louis, 34 ans, cult[ivateu]r, chef ; Dagois Catherine, 32 ans, sa femme","Maison 4. Mariés depuis dix ans.",[a1(1745,318,2545,316,25),a1(1745,370,2545,368,25)]),
  ('enfants','epoux','Leurs enfants',"Gilbert, 8 ans, Gabriel, 7 ans, Jean, 4 ans, Ferdinand, 3 ans, et Marie, 1 an","Victor n'est pas encore né : il arrive deux ans plus tard, dans ce hameau.",[a1(1745,423,2545,421,25),a1(1745,477,2545,475,25),a1(1745,533,2545,531,25),a1(1745,587,2545,585,25),a1(1745,640,2545,640,24)])],
 ["L'Âge. Maison 1, ménage 1. {gabriel|1. Auvity Gabriel, 63 ans, cultivateur, chef. 2. Cotineau Françoise, 56 ans, sa femme.} {ferrasson|3. Ferrasson Gilbert, 70 ans, rentier, son pensionnaire.} {bonne|4. Boulade Clara, 14 ans, sa domestique.}","Maison 4, ménage 4. {louis|12. Auvity Louis, 34 ans, cultivateur, chef. 13. Dagois Catherine, 32 ans, sa femme.} {enfants|14. Auvity Gilbert, 8 ans, son fils. 15. Auvity Gabriel, 7 ans, id. 16. Auvity Jean, 4 ans, id. 17. Auvity Ferdinand, 3 ans, id. 18. Auvity Marie, 1 an, sa fille.}"],
 mots=[['Rentier',"Quelqu'un qui vit de son argent, sans travailler."]],apports=[['Lu',"Les deux maisons et leurs onze habitants."]],aide="Deux morceaux de la même double page. La page entière est dans « Actes ».")
page('mallet-1901','recensement-1901-petit-mallet',RA+'Recensement-1901-Auvity-Le-Petit-Mallet-6M0137-vue18.jpg',"Le recensement de 1901 : huit enfants au Petit Mallet",[1420,1105,2720,1665],
 "Louis a pris une ferme en location. Ses huit enfants à la maison ont de trois mois à seize ans.",
 [('louis','epoux','Louis',"Auvity Louis, 44 ans, chef, fermier, patron","Fermier : il paie un loyer fixe. Son père, lui, partageait la récolte.",[b(1735,1140,2690,1140,22)]),
  ('catherine','epoux','Catherine',"Dagois Catherine, 40 ans, femme","",[b(1735,1196,2530,1196,24)]),
  ('victor','parent','Victor',"Auvity Victor, 7 ans, fils","L'ancêtre de Camille.",[b(1735,1455,2530,1455,24)]),
  ('alphonse','temoin','Alphonse',"Auvity Alphonse, 3 mois, fils","Le dernier. Plus tard, Victor et lui épouseront deux sœurs, Ernestine et Léonie Floquet.",[b(1735,1624,2530,1624,23)]),
  ('gabriel','lieu','L\'aîné à la maison',"Auvity Gabriel, 16 ans, fils, ouvrier agricole chez Auvity","À 16 ans, il travaille pour son père.",[b(1735,1246,2690,1246,22)]),
  ('autres','epoux','Les autres',"Ferdinand, 14 ans, Marie, 12 ans, Eudoxie, 10 ans, Jules, 5 ans, et Paul, 3 ans","Pour Marie et Eudoxie, le mot « fils » a été corrigé.",[b(1735,1302,2530,1302,22),b(1735,1357,2530,1357,22),b(1735,1408,2530,1408,22),b(1735,1512,2530,1512,23),b(1735,1568,2530,1568,22)])],
 ["Petit Mallet. Maison 5, ménage 5. {louis|1006. Auvity Louis, 44 ans, chef, fermier, patron.} {catherine|1007. Dagois Catherine, 40 ans, femme.} {gabriel|1008. Auvity Gabriel, 16 ans, fils, ouvrier agricole, Auvity.} {autres|1009. Auvity Ferdinand, 14 ans, fils. 1010. Auvity Marie, 12 ans, fille. 1011. Auvity Eudoxie, 10 ans, fille.} {victor|1012. Auvity Victor, 7 ans, fils.} {autres|1013. Auvity Jules, 5 ans, fils. 1014. Auvity Paul, 3 ans, fils.} {alphonse|1015. Auvity Alphonse, 3 mois, fils.}"],
 mots=[['Fermier',"Il loue la ferme et garde toute la récolte."],['Patron',"Il travaille à son compte."]],apports=[['Lu',"Les dix personnes, leurs âges et leurs métiers."]])
PLM,l0=montage('Plan-Le-Mas.jpg',[(RA+'Cadastre-plan-Le-Mas-3P1926-vue3.jpg',(5700,3900,6500,4460))])
page('mas-plan','cadastre-le-mas-plan',PLM,"Le plan du Mas",[0,0,800,560],
 "Deux bâtiments et une cour, seuls au milieu des champs. Les Auvity y arrivent bien après ce dessin.",
 [('nom','lieu','Le hameau',"Le Mas","",[R_(l0,6070,4095,6312,4158)]),
  ('maison','parent','La maison probable',"165, le petit bâtiment","Il touche le jardin appelé « de maison ». Le petit rond sur le côté est peut-être un four à pain.",[Q(l0,5960,4198,6002,4198,6026,4262,5964,4270)]),
  ('grange','temoin','La grange probable',"165, le long bâtiment","",[Q(l0,5996,3962,6038,3982,5966,4106,5934,4090)]),
  ('jardin','epoux','Le jardin',"166","",[R_(l0,5960,4274,6012,4304)])],
 ["{nom|Le Mas}. Parcelles : {maison|165}, maison ; {grange|165}, grange, écurie et cour ; {jardin|166}, jardin ; 167, pâture."],
 apports=[['Lu',"Le plan et les numéros."],['Probable',"Lequel des deux bâtiments est la maison."],['Supposé',"Le four à pain."]],aide="Un morceau de la feuille. La feuille entière est dans « Actes ».")
PLE,e0=montage('Parcelles-Le-Mas.jpg',[(RA+'Etats-de-section-Le-Mas-3P1670-vue8.jpg',(2815,745,4540,1215))])
page('mas-parcelles','cadastre-le-mas-parcelles',PLE,"Les parcelles du Mas",[0,0,1725,470],
 "La liste qui va avec le plan. Au XIXe siècle, la ferme est à une dame Guérin, qui y habite.",
 [('nom','temoin','La propriétaire',"Guerin, la dame, au Mas","",[R_(e0,2835,770,3215,845)]),
  ('maison','parent','La maison',"165, Le Mas, m[ais]on, g[rang]e, écurie et cour","La seule maison du hameau.",[R_(e0,3270,770,3760,865)]),
  ('jardin','epoux','Le jardin',"166, de maison, jardin","C'est ce nom qui permet de reconnaître la maison sur le plan.",[R_(e0,3270,1005,3740,1085)]),
  ('pature','lieu','La pâture',"167, le Signer [?], pâture","",[R_(e0,3270,1115,3755,1190)])],
 ["{nom|Guerin, la dame, au Mas}. {maison|165, le Mas, maison, grange, écurie et cour}. {jardin|166, de maison, jardin}. {pature|167, le Signer [?], pâture}."],
 apports=[['Lu',"La propriétaire et les parcelles."],['Lecture incertaine',"Le nom de la pâture."]])
PLX,x0_,x1_,x2_,x3_=montage('Maisons-Le-Mas.jpg',[(RA+'Matrice-batiments-1882-1911-ferme-du-Mas-3P1667-vue28.jpg',(2060,500,3560,650)),(RA+'Matrice-batiments-1882-1911-ferme-du-Mas-3P1667-vue28.jpg',(2060,880,3560,1045)),(RA+'Matrice-batiments-apres-1911-ferme-du-Mas-3P2556-vue17.jpg',(2090,1630,3590,1732)),(RA+'Matrice-batiments-apres-1911-ferme-du-Mas-3P2556-vue17.jpg',(2090,1950,3590,2015))])
page('mas-maisons','cadastre-le-mas-maisons',PLX,"À qui est la ferme du Mas ?",[0,0,1500,512],
 "Deux registres se suivent, avant et après 1911. Les Auvity n'y sont pas : ils louent la ferme à une veuve de Chereix.",
 [('veuve','temoin','La propriétaire avant 1911',"Favaillon Marie Louise, v[eu]ve Appert, à Chereix (Châtelus)","« Appert » est écrit au-dessus d'un nom barré.",[x0_(2150,612,3490,585,42)]),
  ('mas82','parent','La maison du Mas',"A 165, Le Mas, maison","Entrée en 1882. Huit ouvertures.",[x1_(2085,945,2660,928,27)]),
  ('apres','temoin','La propriétaire après 1911',"Appert Louis, veuve née Favillon, Marie, à Chereix","La même personne : elle était veuve de Louis Appert.",[x2_(2235,1692,3170,1692,32)]),
  ('mas11','parent','La même maison',"A 165, Le Mas, maison","",[x3_(2435,1983,2915,1983,24)])],
 ["Registre de 1882 à 1911, case 77. {veuve|Favaillon Marie Louise, veuve Appert, à Chereix (Châtelus)}. {mas82|A 165, Le Mas, maison}, 1882. Une autre maison est barrée : elle sort en 1891.","Registre d'après 1911, case 2. {apres|Appert Louis, veuve née Favillon, Marie, à Chereix}. {mas11|A 165, Le Mas, maison}."],
 mots=[['Ouvertures',"Les portes et les fenêtres, sur lesquelles on payait un impôt."]]+MC,
 apports=[['Lu',"Les noms, le numéro et le hameau."],['Pas établi',"Le lien exact avec l'autre veuve Appert, celle de la ferme des Floquet."]],aide="Quatre morceaux de deux pages. Les pages entières sont dans « Actes ».")

# ---------- Maisons des Volle
RV=F+'volle/maisons/registres/';SF=F+'site/source/images/feuilles/'
page('suzanne-1772','naissance-suzanne-volle-1772',SF+'naissance-suzanne-volle-1772-1.jpg',"Le baptême de Suzanne, à Combechave",[120,1255,1510,1660],
 "Suzanne est une sœur de Pierre, l'ancêtre de Camille. Six ans plus tard, un autre baptême nomme encore le même mas.",
 [('date','lieu','La date',"le douzième février est née, et baptisée le treize","1772.",[b(882,1342,1449,1291,24),b(342,1439,655,1407,24)]),
  ('suzanne','epoux','Suzanne',"Susanne Volle, fille légitime","",[b(667,1402,1190,1356,24)]),
  ('parents','parent','Ses parents',"de Jacques et de Susanne Chambonnet","Les plus anciens Volle de l'arbre.",[b(1192,1354,1419,1334,24),b(342,1492,682,1456,24)]),
  ('mas','lieu','Où ils vivent',"habitants à Combechave, paroisse de Mézilhac","Un mas : une ferme isolée, avec ses terres.",[b(690,1456,1495,1390,24)]),
  ('parrain','temoin','Le parrain',"Gabriel Volle","Il est aussi témoin au mariage de Jacques, le frère, en 1777.",[b(342,1556,832,1498,24)]),
  ('marraine','epoux','La marraine',"Françoise Volle, sa sœur","",[b(840,1497,1442,1440,24),b(342,1615,422,1608,24)])],
 ["B. Susanne Volle. L'an mil sept [cent] soixante-douze et {date|le douzième février est née et baptisée le treize} {suzanne|Susanne Volle, fille légitime} {parents|de Jacques et de Susanne Chambonnet}, {mas|habitants à Combechave, paroisse de Mézilhac}. {parrain|Son parrain a été Gabriel Volle} et {marraine|sa marraine Françoise Volle, sa sœur}. Présents : Claude Chassons et Jean Pierre Chassons, illitérés avec le parrain et la marraine. Michel, prieur."],
 mots=[['Illitéré',"Qui ne sait pas écrire."],['Prieur',"Le curé de cette paroisse."]],apports=[['Lu',"La famille vit à Combechave en 1772."]])
PCB,k0=montage('Plan-Combechave.jpg',[(RV+'Cadastre-plan-1843-Mezilhac-La-Feuille-Combechave-3P2630-17.jpg',(3850,2680,4650,3240))])
page('combechave-plan','cadastre-mezilhac-plan',PCB,"Le plan de Combechave",[0,0,800,560],
 "Un seul bâtiment, entre deux ruisseaux. Le plan date de 1843, soixante-cinq ans après le dernier baptême. Sur cette feuille, le nord est à gauche.",
 [('nom','lieu','Le mas',"Combe-Chave","",[R_(k0,4000,2885,4195,2928),R_(k0,4035,3065,4500,3150)]),
  ('maison','parent','La maison',"189","Le seul bâtiment du mas : c'est très probablement leur maison, ou celle qui l'a remplacée.",[Q(k0,4072,2921,4113,2928,4104,2995,4062,2987)])],
 ["{nom|Combe-Chave}. Parcelle {maison|189}, un bâtiment. Autour : 186, 187 et 188."],
 lieu='Mézilhac (Ardèche)',apports=[['Lu',"Le nom et le numéro."],['Très probable',"Que ce soit la maison de Jacques et de Suzanne."]],aide="Un morceau de la feuille. La feuille entière est dans « Actes ».")
PLF,k1=montage('Plan-La-Feuille.jpg',[(RV+'Cadastre-plan-1843-Mezilhac-La-Feuille-Combechave-3P2630-17.jpg',(4500,90,5320,480))])
page('feuille-plan','cadastre-mezilhac-plan',PLF,"Le plan de La Feuille",[0,0,820,390],
 "Trois bâtiments au bord du chemin, douze ans après la mort de Pierre. Sur cette feuille, le nord est à gauche.",
 [('nom','lieu','Le hameau',"La Feuille","",[R_(k1,5003,215,5185,285)]),
  ('b166','parent','Un bâtiment',"166","L'une de ces trois maisons était la leur. On ne sait pas laquelle.",[Q(k1,4854,303,4911,289,4925,334,4868,336)]),
  ('b168','parent','Le deuxième',"168","",[Q(k1,4919,291,4970,279,4982,308,4931,323)]),
  ('b169','parent','Le troisième',"169","Il est un peu à l'écart, au bord du chemin.",[Q(k1,5189,171,5241,163,5247,185,5196,195)])],
 ["{nom|La Feuille}. Bâtiments : {b166|166}, {b168|168} et {b169|169}."],
 lieu='Mézilhac (Ardèche)',apports=[['Lu',"Le nom et les numéros."],['Pas établi',"Lequel des trois était la maison de Pierre."]],aide="Un morceau de la feuille. La feuille entière est dans « Actes ».")
page('feuille-1846','recensement-1846-la-feuille',RV+'Recensement-1846-Mezilhac-La-Feuille-vue8.jpg',"Le recensement de 1846 : trois maisons à La Feuille",[190,880,1660,1960],
 "Pierre et Jeanne sont morts, et leur fils André n'est plus là. Un autre Volle habite encore le hameau.",
 [('nom','lieu','Le hameau',"La Feuille, mas","",[[295,880,540,985]]),
  ('un','temoin','La première maison',"La famille Chastagnier","Neuf personnes.",[[765,935,1650,1525]]),
  ('antoine','epoux','La deuxième maison',"Valle Antoine, cultivateur, chef de ménage, 50 ans, et Chastagnier Henriette, sa femme, 41 ans","« Valle » pour Volle, sans doute. Son lien avec Pierre n'est pas connu.",[b(765,1562,1650,1566,28),b(765,1634,1650,1636,28)]),
  ('veuve','epoux','Avec eux',"Valle veuve Rieu, Magdeleine, et Rieu Henriette, sa fille","",[b(765,1700,1650,1706,28),b(765,1768,1650,1772,28)]),
  ('trois','temoin','La troisième maison',"Souche Henri, cultivateur, chef de ménage, 45 ans, et sa femme Françoise","",[b(765,1832,1650,1838,28),b(765,1902,1650,1908,28)])],
 ["{nom|La Feuille, mas.} {un|Maison 1. 6 à 14. Chastagnier Jean Pierre, cultivateur, chef de ménage, sa femme et leurs sept enfants.}","{antoine|Maison 2. 15. Valle Antoine, cultivateur, chef de ménage, 50 ans. 16. Chastagnier Henriette, femme Valle, sa femme, 41 ans.} {veuve|17. Valle veuve Rieu, Magdeleine, cultivatrice. 18. Rieu Henriette, cultivatrice, sa fille.}","{trois|Maison 3. 19. Souche Henri, cultivateur, chef de ménage, 45 ans. 20. Ferratier [?] femme Souche, Françoise, sa femme.}"],
 apports=[['Lu',"Les trois maisons et leurs habitants."],['Pas établi',"Le lien entre Antoine et Pierre. Antoine a 50 ans : il est né vers 1796."]])
page('mezilhac-1851','recensementpop-1851-volle',SF+'recensementpop-1851-volle-1.jpg',"Le recensement de 1851 : le tailleur devenu cabaretier",[170,230,1420,720],
 "André a quitté La Feuille pour le village de Mézilhac. Il tient un cabaret avec sa femme.",
 [('maison','lieu','La maison',"Maison 21, ménage 27","Le numéro est celui de la liste, pas celui du plan : on ne sait donc pas où elle était.",[b(275,462,375,460,20)]),
  ('andre','epoux','André',"Volle André, cabaretier, 40 ans","Tailleur en 1831, cultivateur en 1848, cabaretier ici. Son décès le dira de nouveau tailleur.",[b(435,460,1205,452,20)]),
  ('victoire','epoux','Victoire',"Sanial, femme Volle, Victoire, sa femme, même profession, 38 ans [?]","Elle tient le cabaret avec lui.",[b(435,512,1205,504,22)]),
  ('filles','epoux','Leurs filles',"Victoire, 14 ans, et Rosalie, 10 ans","",[b(435,564,1205,556,20),b(435,615,1205,608,20)]),
  ('fils','parent','Leur fils',"Volle André, 3 ans","L'ancêtre de Camille.",[b(435,667,1205,660,20)])],
 ["{maison|Maison 21, ménage 27.} {andre|125. Volle André, cabaretier, 40 ans.} {victoire|126. Sanial fe Volle, Victoire, sa fe, même profession, 38 ans [?].} {filles|127. Volle Victoire, leur fille, 14 ans. 128. Volle Rosalie, leur fille, 10 ans.} {fils|129. Volle André, leur fils, 3 ans.}"],
 lieu='Mézilhac (Ardèche)',cote="Archives départementales de l'Ardèche, recensement de Mézilhac, 1851",mots=[['Cabaretier',"Il sert à boire, souvent dans la salle de sa propre maison."]],apports=[['Lu',"Les cinq personnes et le métier des parents."]])
page('mezilhac-1911','recensementpop-1911-volle',SF+'recensementpop-1911-volle-1.jpg',"Le recensement de 1911 : toujours cabaretiers",[1040,1130,1920,1360],
 "Soixante ans après, le petit André de 1851 tient à son tour le cabaret du village.",
 [('andre','epoux','André',"Volle André, chef de ménage, cabaretier","Il a 62 ans.",[b(1240,1167,1870,1163,15)]),
  ('elisa','epoux','Élisa',"Volle Élisa, sa femme, ménagère","Élisa Beydon.",[b(1240,1209,1870,1206,15)]),
  ('enfants','epoux','Trois enfants',"Eugène, 1878, son fils, cult[ivateu]r ; Élise, 1881, sa fille ; Aimé, 1888, son fils, boulanger","Marius, l'ancêtre de Camille, est déjà parti.",[b(1240,1249,1870,1246,15),b(1240,1290,1870,1287,15),b(1240,1330,1870,1327,15)]),
  ('lieu','lieu','Où',"Chef-lieu de Mézilhac","",[Q(lambda x,y,*z:[x,y],1072,565,1105,565,1105,965,1072,965)])],
 ["{lieu|Chef-lieu de Mézilhac.} {andre|53. Volle André, 1847, chef de ménage, cabaretier.} {elisa|54. Volle Élisa, 1846 [?], sa femme, ménagère.} {enfants|55. Volle Eugène, 1878, son fils, cultivateur. 56. Volle Élise, 1881, sa fille. 57. Volle Aimé, 1888, son fils, boulanger.}"],
 lieu='Mézilhac (Ardèche)',cote="Archives départementales de l'Ardèche, recensement de Mézilhac, 1911",mots=MR,apports=[['Lu',"Les cinq personnes et leurs métiers."],['À noter',"André est né en 1848, pas en 1847."]])
page('menets-1911','recensement-1911-les-menets',RV+'Recensement-1911-Volle-Les-Menets-Saint-Fortunat-vue18.jpg',"Le recensement de 1911 : Marius au chemin de fer",[220,2870,2440,3395],
 "La même année, Marius vit aux Menets, à Saint-Fortunat, avec sa femme et trois enfants. Les lieux de naissance racontent leurs déménagements.",
 [('lieu','lieu','Le hameau',"Les Menêts : maison 1, ménage 1","Une maison de la liste. On ne sait pas laquelle c'était sur place.",[b(240,3160,630,3160,40)]),
  ('marius','epoux','Marius',"Volle Marius, 35 ans, né à Mézilhac, chef de m[énage], poseur, Cie CFD","Il pose et entretient les rails des Chemins de fer départementaux, une ligne à voie étroite.",[b(720,2935,2410,2930,40)]),
  ('julie','epoux','Julie',"Julie, 33 ans, née à S[ain]t-Genest-L[achamp], épouse","",[b(720,3042,2410,3042,40)]),
  ('elise','parent','Élise',"Élise, 6 ans, née à Dunières (Haute-Loire), enfant","L'arrière-grand-mère de Camille.",[b(720,3250,2410,3248,40)]),
  ('fils','epoux','Ses frères',"Marius, 11 ans, né à Gluiras, et Henri, 4 ans, né à Dunières","Henri reprendra la ferme du Puy.",[b(720,3147,2410,3145,40),b(720,3352,2410,3352,40)])],
 ["{lieu|Les Menêts. Maison 1, ménage 1.} {marius|1. Volle Marius, 35, Mézilhac, id., chef de m., poseur, Cie CFD.} {julie|2. id. Julie, 33, St Genest L., id., épouse.} {fils|3. id. Marius, 11, Gluiras, id., enfant.} {elise|4. id. Élise, 6, Dunières (Hte L.), id., id.} {fils|5. id. Henri, 4, id., id., id.}"],
 mots=[['Poseur',"L'ouvrier qui pose et entretient les rails."],['Cie CFD',"La Compagnie des chemins de fer départementaux."]]+MR,apports=[['Lu',"Les cinq personnes, leurs âges et le métier de Marius."]])
PP1,k2=montage('Plan-Le-Puy-1812.jpg',[(RV+'Cadastre-plan-1812-Saint-Fortunat-Le-Puy-3P2680-15.jpg',(8150,2700,8850,3190))])
page('puy-1812','cadastre-le-puy-plan-1812',PP1,"Le Puy en 1812",[0,0,700,490],
 "Un siècle avant l'arrivée des Volle, la maison est déjà là. Elle est dessinée en rose.",
 [('nom','lieu','Le lieu',"Peu","C'est ainsi que le géomètre écrit « Le Puy ».",[R_(k2,8510,2900,8605,2965)]),
  ('maison','parent','La maison',"15","",[Q(k2,8424,2911,8482,2915,8478,3018,8414,3004)]),
  ('a14','temoin','À côté',"14","Une autre parcelle, avec un bâtiment accolé.",[R_(k2,8505,2945,8545,2982)]),
  ('terres','epoux','Autour',"16 et 18, « T » et « L » ; 12, « V »","Des lettres disent l'usage du sol : sans doute T pour terre, L pour lande et V pour vigne.",[R_(k2,8315,2990,8410,3058),R_(k2,8315,2835,8365,2910),R_(k2,8685,2770,8790,2850)])],
 ["{nom|Peu}. Parcelles {maison|15}, {a14|14}, {terres|12 V, 16 T, 18 L}, 17 L, 533, 532 V."],
 lieu='Saint-Fortunat-sur-Eyrieux (Ardèche)',apports=[['Lu',"Le nom, les numéros et les lettres."],['Déduit',"Le sens des lettres."]],aide="Un morceau de la feuille. La feuille entière est dans « Actes ».")
PP3,q0_,q1_=montage('Recensements-Le-Puy.jpg',[(RV+'Recensement-1931-Volle-Le-Puy-Saint-Fortunat-vue10.jpg',(400,1905,2510,2350)),(RV+'Recensement-1936-Volle-Le-Puy-Saint-Fortunat-vue17.jpg',(2620,2140,4730,2425))],[(0,785,2183,2510,2350)])
page('puy-1931','recensement-le-puy-1931-1936',PP3,"Le Puy en 1931 et en 1936 : du père au fils",[0,0,2110,745],
 "Marius est maintenant chez lui : le recensement le dit « propriétaire exploitant ». Cinq ans plus tard, c'est son fils Henri.",
 [('puy','lieu','Le lieu',"Le Puy : maison 1, ménage 1","Une seule maison. On sait donc laquelle était la leur.",[R_(q0_,420,2085,520,2330),q0_(540,2145,735,2140,38),R_(q1_,2680,2220,2762,2422),q1_(2790,2320,2950,2316,35)]),
  ('marius','parent','Marius en 1931',"Volle Marius, 55, né à Mézilhac, ch[ef] de mén[age], prop[riétaire] expl[oitant], patron","L'ancien poseur de rails a sa ferme.",[q0_(790,1965,2500,1968,35)]),
  ('julie','epoux','Julie en 1931',"Volle-Aimé Julie, 52, épouse, néant","« Néant » : l'agent ne lui note pas de métier.",[q0_(790,2042,2500,2050,33)]),
  ('henri','epoux','Henri',"1931 : Volle Henri, 24, enfant, ouv[rier] agricole. 1936 : Volle Henri, 28, chef de ménage, prop[riétaire] exp[loitant], patron","En cinq ans, le fils a pris la place du père.",[q0_(790,2140,2500,2145,33),q1_(3010,2192,4700,2205,32)]),
  ('jeanne','temoin','Sa femme',"Volle Borie [?] Jeanne, 30, née à Saint-Fortunat, épouse","",[q1_(3010,2290,4700,2305,32)]),
  ('mere','epoux','Julie en 1936',"Volle-Aimé Julie, 58, mère","Marius n'est plus dans la maison. Le recensement de 1946 dit Julie veuve : elle vit toujours au Puy.",[q1_(3010,2386,4700,2396,30)])],
 ["1931. {puy|Le Puy. Maison 1, ménage 1.} {marius|1. Volle Marius, 55, Mézilhac, ch. de mén., prop. expl., patron.} {julie|2. Volle-Aimé Julie, 52, St Genest Lachamp, épouse, néant.} {henri|3. Volle Henri, 24, Dunières (H. L.), enfant, ouv. agricole, Volle.} Deux autres enfants, floutés.","1936. {puy|Le Puy. Maison 1, ménage 1.} {henri|1. Volle Henri, 28, Dunières (Hte Loire), chef de ménage, prop. exp., patron.} {jeanne|2. Volle Borie [?] Jeanne, 30, St Fortunat, épouse, néant.} {mere|3. Volle Aimé Julie, 58, St Genest Lachamp, mère, id.}"],
 mots=MR,apports=[['Lu',"Les noms, les âges et les métiers."],['Pas trouvé',"L'acte d'achat de la ferme et le décès de Marius."]],aide="Seulement les lignes de la famille. Deux enfants sont floutés, car ils sont peut-être encore en vie.")
PP2,k3=montage('Plan-Le-Puy-1952.jpg',[(RV+'Cadastre-plan-1952-Saint-Fortunat-Le-Puy-3P2680-39.jpg',(2400,2480,3200,3000))])
page('puy-1952','cadastre-le-puy-plan-1952',PP2,"Le Puy en 1952",[0,0,800,520],
 "La maison est au même endroit qu'en 1812. Six ans plus tôt, Henri et sa mère vivaient encore ici.",
 [('nom','lieu','Le lieu',"Le Puy","",[R_(k3,2405,2895,2755,2958)]),
  ('maison','parent','La maison',"564 et 565, les bâtiments hachurés","Ils sont serrés autour d'une petite cour.",[Q(k3,2882,2624,2952,2638,2968,2732,2864,2748)]),
  ('vergers','epoux','Les cultures',"563 et 529, « Vg. »","Une abréviation du cadastre : vigne ou verger, on ne sait pas lequel.",[R_(k3,2838,2738,2935,2850),R_(k3,3000,2830,3075,2915)])],
 ["{nom|Le Puy}. Bâtiments : {maison|564 et 565}. {vergers|563 et 529, Vg.} 562, Pz."],
 lieu='Saint-Fortunat-sur-Eyrieux (Ardèche)',apports=[['Lu',"Le nom, les numéros et les bâtiments."],['Pas établi',"Le sens de « Vg. »."]],aide="Un morceau de la feuille. La feuille entière est dans « Actes ».")

# ---------- Maisons des Velay
page('sources-1911','recensement-1911-avignon-velay',F+'velay/Recensement-1911-Avignon-Jules-Velay-Auguste-Paul-Marius.jpg',"Le recensement de 1911 : la famille de Jules à Avignon",[85,60,1085,1660],
 "Jules a quitté Orange. Il vit à Avignon avec Joséphine et leurs trois fils. Suzanne, leur fille, naîtra en 1915. Trois autres ménages de la même page travaillent aussi pour le PLM.",
 [('rue','lieu','La rue',"Chemin des Sources (gauche)","Écrit en montant, dans la marge. C'est aujourd'hui l'avenue des Sources.",[[88,590,188,1390]]),
  ('jules','epoux','Jules',"Velay Jules, 1869, Orange, chef, ajusteur, PLM","Il ajuste les pièces de métal des machines du chemin de fer.",[b(305,942,1065,942,23)]),
  ('jos','parent','Sa femme',"Joséphine, 1875, Veynes, épouse","Marie Joséphine Pourchy. « Sp » veut dire sans profession.",[b(475,990,955,990,20)]),
  ('aug','epoux','Auguste',"Auguste, 1898, Veynes, fils","L'arrière-grand-père de Camille. Il a 13 ans.",[b(475,1034,955,1034,20)]),
  ('paul','epoux','Paul',"Paul, 1899, Avignon, fils","Le futur résistant, sous le nom de Valentin.",[b(475,1078,955,1078,20)]),
  ('marius','epoux','Marius',"Marius, 1907, Avignon, fils","Le plus jeune des trois frères.",[b(475,1124,955,1124,20)])],
 ["{rue|Chemin des Sources (gauche).} Ménage 5381. {jules|Velay Jules, 1869, Orange, id., chef, ajusteur, PLM.} {jos|Joséphine, 1875, Veynes, id., ép., sp.} {aug|Auguste, 1898, id., id., fils, id.} {paul|Paul, 1899, Avignon, id., id., id.} {marius|Marius, 1907, id., id., id., id.}"],
 mots=[['PLM',"La compagnie de chemin de fer Paris-Lyon-Méditerranée."],['Ajusteur',"L'ouvrier qui taille et ajuste les pièces de métal."]]+MR,apports=[['Lu',"Les cinq personnes, leurs années et lieux de naissance, la rue."],['Pas établi',"La maison : le registre ne donne pas de numéro de rue."]])
RO=F+'velay/maisons/registres/'
page('pontneuf-1856','recensement-1856-orange',RO+'Recensement-1856-Orange-rue-du-Pont-Neuf-Esprit-et-Roch-VELAY.jpg',"Le recensement de 1856 : le père et le fils au chemin de fer",[250,480,2350,3560],
 "Deux couples vivent ensemble rue du Pont-Neuf : Esprit et Élisabeth, puis leur fils Antoine Roch et sa première femme.",
 [('rue','lieu','La rue',"Rue du Pont Neuf","Écrite en montant, dans la marge.",[[470,1480,680,2650]]),
  ('esprit','epoux','Esprit',"Velay Esprit, employé au chemin de fer, 54 ans","L'ancien tisserand a changé de métier. Le train passe à Orange depuis 1854.",[b(960,2140,2245,2145,46)]),
  ('eli','parent','Sa femme',"Saumade Élisabeth, sa femme, 51 ans","",[b(960,2235,2245,2240,46)]),
  ('roch','epoux','Antoine Roch',"Velay Roch, mécanicien au chemin de fer, 39 ans","Le registre se trompe de dix ans : il est né en août 1827.",[b(960,2330,2245,2335,46)]),
  ('combe','parent','Sa première femme',"Combe Eugénie, sa femme, 22 ans","Les autres actes l'appellent Marie Julie. Elle meurt en 1862.",[b(960,2425,2245,2430,46)])],
 ["{rue|Rue du Pont Neuf.} Maison 515, ménage 718.","{esprit|2507. Velay Esprit, employé au chem[in] de fer, 54.} {eli|2508. Saumade Élisabeth, sa femme, 51.} {roch|2509. Velay Roch, mécanicien au chem[in] de fer, 39.} {combe|2510. Combe Eugénie, sa femme, 22.}"],
 mots=[['Maison 515',"Le numéro de la maison dans la liste, pas dans la rue."]],apports=[['Lu',"Les quatre personnes, leurs métiers et la rue."],['Corrigé',"L'âge d'Antoine Roch : 28 ou 29 ans, et non 39."]])
page('pontneuf-1861','recensement-1861-orange',RO+'Recensement-1861-Orange-rue-du-Pont-Neuf-Elisabeth-SAUMADE-veuve-VELAY.jpg',"Le recensement de 1861 : Élisabeth, veuve et couturière",[130,280,2280,3560],
 "Esprit est mort l'été d'avant. Élisabeth forme maintenant un ménage à elle seule, dans la même rue.",
 [('rue','lieu','La rue',"rue du Pont-Neuf","",[[190,1560,345,2780]]),
  ('eli','parent','Élisabeth',"Saumade Élisabeth, veuve Velay, id., 56 ans","« Id. » répète le métier de la ligne du dessus : couturière.",[b(620,860,1950,858,44)]),
  ('milon','temoin','Sa voisine',"Milon Victoire, veuve Saumade, couturière, 27 ans","Elle porte le nom de famille d'Élisabeth. Le lien entre elles n'est pas établi.",[b(620,765,1950,763,42)]),
  ('arnoux','temoin','Dans la maison d’après',"Arnoux Florent, menuisier, 63 ans","En 1860, un Florent Arnoux, menuisier, est venu déclarer la mort d'Esprit. C'était très probablement ce voisin.",[b(350,952,1950,950,44)])],
 ["{rue|Rue du Pont-Neuf.}","{milon|Ménage 734. 2522. Milon Victoire, v[euv]e Saumade, couturière, 27.} {eli|Ménage 735. 2523. Saumade Élisabeth, v[euv]e Velay, id., 56.} {arnoux|Maison 560, ménage 736. 2524. Arnoux Florent, menuisier, 63.}"],
 mots=MR[:1],apports=[['Lu',"Les trois voisins, leurs métiers et leurs âges."],['Très probable',"Que Florent Arnoux soit le témoin de 1860 : même nom, même métier, un âge qui correspond."]])
page('jardins-1872','recensement-1872-orange',RO+'Recensement-1872-Orange-famille-Roch-VELAY.jpg',"Le recensement de 1872 : cinq à la maison",[740,480,3860,5560],
 "Antoine Roch vit rue des Jardins avec sa seconde femme, leurs deux premiers fils et sa mère.",
 [('rue','lieu','La rue',"des Jardins","Écrit une seule fois, à la première maison de la rue. Les Velay sont trois maisons plus loin. La rue donne aujourd'hui dans l'avenue Charles-de-Gaulle, l'ancienne rue des Arènes où Jules est né.",[b(770,2185,1100,2170,50)]),
  ('roch','epoux','Antoine Roch',"Velay Roch, mécanicien, 44 ans, né à Orange","",[b(1400,3490,3500,3510,42)]),
  ('ros','parent','Sa femme',"Buisson Rosine, 28 ans, née à Avignon","Rosalie Claudine Buisson. « Rosine » est sans doute son prénom de tous les jours.",[b(1400,3640,3500,3655,42)]),
  ('marius','epoux','Marius',"Velay Marius, 7 ans, né à Orange","L'aîné. Il sera mécanicien dans la marine.",[b(1400,3785,3500,3802,42)]),
  ('jules','epoux','Jules',"Velay Louis Jules, 3 ans, né à Orange","L'ancêtre de Camille.",[b(1400,3935,3500,3960,42)]),
  ('eli','parent','La grand-mère',"Saumade Élisabeth, 68 ans","Elle a rejoint son fils. Le chiffre 1 est dans la colonne des veuves.",[b(1400,4078,3500,4092,42)])],
 ["{rue|Des Jardins.} […] Maison 503, ménage 706.","{roch|2298. Velay Roch, mécanicien, 44, id. [Orange].} {ros|2299. Buisson Rosine, 28, Avignon.} {marius|2300. Velay Marius, 7, Orange.} {jules|2301. Velay Louis Jules, 3, id.} {eli|2302. Saumade Élisabeth, 68, id.}"],
 mots=MR[:1],apports=[['Lu',"La rue, les cinq personnes, leurs âges et leurs lieux de naissance."],['Pas établi',"Laquelle des maisons de la rue : 503 est un numéro de liste."]])
page('fusterie-1876','recensement-1876-orange',RO+'Recensement-1876-Orange-35-rue-Grande-Fusterie-VELAY.jpg',"Le recensement de 1876 : le numéro 35",[380,330,2640,3740],
 "C'est la page qui donne l'adresse exacte. Dans la marge de gauche, une main a noté les numéros de la rue : 21, 23, 25, jusqu'à 37.",
 [('rue','lieu','La rue',"Rue Grande Fusterie","",[[570,1640,665,2380]]),
  ('num','lieu','Le numéro',"35","Le suivant, le 37, est le dernier de la page.",[[405,2775,485,2875]]),
  ('roch','epoux','Antoine Roch',"Velay Roch, époux Buisson, mécanicien, 48 ans","",[b(930,2822,2140,2825,42)]),
  ('ros','parent','Sa femme',"Buisson Rosine, épouse Velay, 32 ans","",[b(930,2920,2140,2923,42)]),
  ('fils','epoux','Leurs trois fils',"Marius, 12 ans, Louis Jules, 7 ans, et Philibert Auguste, 4 ans","Le petit dernier est très probablement Paul Auguste, le frère connu par sa fiche militaire.",[b(930,3010,2140,3012,40),b(930,3108,2140,3110,42),b(930,3208,2140,3210,40)]),
  ('eli','parent','La grand-mère',"Saumade Élisabeth, veuve Velay, 72 ans","La dernière fois qu'on la voit vivante. Elle est morte avant son fils, donc avant mai 1888.",[b(930,3308,2140,3310,46)]),
  ('eys','temoin','Au 33',"Eyssartel Rosalie, femme Giraudy, 45 ans","Elle sera encore leur voisine dix ans plus tard.",[b(930,2430,2140,2433,38)])],
 ["{rue|Rue Grande Fusterie.} [N° 33] {eys|2538. Eyssartel Rosalie, femme Giraudy, s[ans] p[rofession], 45.}","[N°] {num|35}. Maison 552, ménage 784. {roch|2542. Velay Roch, époux Buisson, mécanicien, 48.} {ros|2543. Buisson Rosine, épouse Velay, s. p., 32.} {fils|2544. Velay Marius, s. p., 12. 2545. Velay Louis Jules, s. p., 7. 2546. Velay Philibert Auguste, s. p., 4.} {eli|2547. Saumade Élisabeth, v[euv]e Velay, s. p., 72.}"],
 apports=[['Lu',"La rue, le numéro, les six personnes et leurs âges."],['Très probable',"Que Philibert Auguste soit Paul Auguste : aucun acte ne le prouve encore."]])
page('fusterie-1886','recensement-1886-orange',RO+'Recensement-1886-Orange-rue-Grande-Fusterie-VELAY.jpg',"Le recensement de 1886 : ils ne sont plus que quatre",[280,170,2490,3640],
 "Dix ans plus tard, la famille est toujours dans la rue. Élisabeth n'est plus là. Marius, l'aîné, est parti dans la marine.",
 [('rue','lieu','La rue',"rue Grande Fusterie","Un trait la termine juste sous la famille. Après, c'est la place du Cirque.",[[405,500,500,1000]]),
  ('roch','epoux','Antoine Roch',"Velay Roch, 58 ans, mécanicien, chef","Il lui reste deux ans à vivre.",[b(770,685,2160,665,42)]),
  ('ros','parent','Sa femme',"Buisson Rosalie, 41 ans","Cette fois, son vrai prénom.",[b(770,783,1540,766,40)]),
  ('jules','epoux','Jules',"Velay Jules, 17 ans","",[b(770,882,1540,862,40)]),
  ('paul','epoux','Le plus jeune',"Velay Paul, 13 ans","Très probablement le Philibert Auguste de 1876.",[b(770,982,1540,955,40)]),
  ('eys','temoin','La voisine',"Eyssartel Rosalie, 56 ans, rentière","Elle habitait au 33 en 1876. Les Velay sont donc très probablement restés au 35.",[b(770,588,2000,565,38)]),
  ('cirque','lieu','La place',"cirque","Les maisons suivantes donnent sur la place.",[[430,1035,500,1215]])],
 ["{rue|Rue Grande Fusterie.} {eys|Eyssartel Rosalie, 56, française, rentière.}","Maison 538, ménage 759. {roch|2412. Velay Roch, 58, mécanicien, chef.} {ros|2413. Buisson Rosalie, 41.} {jules|2414. Velay Jules, 17.} {paul|2415. Velay Paul, 13.}","{cirque|Cirque.} Maison 539."],
 mots=[['Rentière',"Qui vit de ses revenus, sans travailler."]],apports=[['Lu',"Les quatre personnes, la rue et l'ordre des maisons."],['Déduit',"L'absence de Marius : sa fiche militaire dit qu'il est engagé dans la marine à cette date."]])
PO,o1=montage('Plan-Orange-rue-Grande-Fusterie.jpg',[(RO+'Plan-cadastre-Orange-section-T-la-ville.jpg',(2380,3480,3080,3960))])
page('fusterie-plan','cadastre-orange-plan',PO,"Le plan de la rue Grande-Fusterie",[0,0,700,480],
 "Ce plan est plus ancien que les Velay de cette rue et ne porte pas les numéros. Mais le recensement suit l'ordre des maisons : le 35 est l'avant-dernière avant la place.",
 [('m702','parent','L’emplacement probable',"702","Une petite maison, juste avant celle du coin.",[Q(o1,2619,3773,2670,3760,2683,3782,2620,3797)]),
  ('m701','temoin','L’autre possibilité',"701","Si le 37 n'était pas la maison du coin.",[Q(o1,2556,3706,2652,3696,2670,3758,2597,3775)]),
  ('petite','lieu','Un repère',"Rue Petite Fusterie","Elle porte encore ce nom.",[Q(o1,2690,3602,2870,3700,2853,3728,2668,3620)]),
  ('place','lieu','La place',"Place [du Cirque]","Aujourd'hui la place des Frères-Mounet, devant le théâtre antique.",[R_(o1,2535,3895,2760,3958)])],
 ["Section T, la ville. Maisons {m701|701} et {m702|702}. {petite|Rue Petite Fusterie.} {place|Place [du Cirque].}"],
 lieu='Orange (Vaucluse)',apports=[['Lu',"Les numéros des parcelles, la rue Petite-Fusterie et la place."],['Probable',"Que la maison soit la parcelle 702, à une maison près."]],aide="Un morceau de la feuille. La feuille entière est dans « Actes ».")

# ---------- Maisons des Lepreux
page('maurice-1920','naissance-maurice-lepreux',SI+'naissance-maurice-lepreux-1.jpg',"La naissance de Maurice, au 27",[0,0,1402,1035],
 "C'est cet acte qui donne l'adresse exacte à Magenta. Elle y est écrite trois fois : pour la naissance, pour les parents et pour un voisin.",
 [('date','lieu','La date',"Le vingt-trois avril mil neuf cent vingt, à dix heures et demie du matin","",[b(398,55,1300,58,24),b(395,97,790,97,22)]),
  ('lieu','lieu','Où il naît',"est né rue de l'école maternelle, 27","À la maison, pas à l'hôpital.",[b(800,97,1360,97,22),b(395,143,675,143,24)]),
  ('maurice','epoux','Maurice',"Maurice Marcel Lepreux","L'arrière-grand-père de Camille.",[b(685,143,1130,143,24)]),
  ('pere','parent','Son père',"Louis Théodore Lepreux, trente-six ans, employé de chemin de fer","",[b(680,188,1380,186,22),b(395,230,1010,230,20)]),
  ('mere','parent','Sa mère',"Angèle Lucie Lhermitte, son épouse, trente-quatre ans","",[b(1050,224,1380,222,22),b(395,272,1130,270,22)]),
  ('dom','lieu','Où ils vivent',"domiciliés à Magenta, rue de l'École Maternelle, 27","",[b(545,318,1390,314,22),b(395,362,560,362,22)]),
  ('voisin','temoin','Le voisin',"Georges Baudet, employé de chemin de fer, à Magenta, rue de l'école maternelle, n° 27","Il habite la même maison. La famille Baudet y est encore au recensement de 1921.",[b(605,578,1350,578,22),b(395,627,1380,620,22)]),
  ('autre','temoin',"L'autre témoin","Alfred Entremont, employé de chemin de fer, rue de la République, n° 11","Un cheminot, lui aussi.",[b(840,490,1390,490,22),b(395,533,1380,530,22),b(395,578,490,578,20)]),
  ('yvette','epoux','Dans la marge',"Marié à Étampes-sur-Marne le 21 avril 1941 avec Yvette Desjardins","Les arrière-grands-parents de Camille.",[[50,212,395,388]]),
  ('denise','epoux','Son second mariage',"Marié à Chierry le 23/2/1948 avec Denise Germaine Rosalie Noël","Elle est la seconde femme de Maurice.",[[25,410,425,655]]),
  ('jug','temoin','La fin du premier mariage',"Mariage dissous par jugement du tribunal civil de Château-Thierry du 23/5/46","Le premier mariage, avec Yvette.",[[20,665,390,900]])],
 ["{date|Le vingt trois avril mil neuf cent vingt à dix heures et demie du matin}, {lieu|est né rue de l'école maternelle, 27} {maurice|Maurice Marcel Lepreux}, du sexe masculin, de {pere|Louis Théodore Lepreux, trente six ans, employé de chemin de fer} et de {mere|Angèle Lucie Lhermitte, son épouse, trente quatre ans}, sans profession, {dom|domiciliés à Magenta rue de l'École Maternelle 27}.","Dressé par nous le vingt trois avril mil neuf cent vingt à cinq heures du soir sur présentation de l'enfant et déclaration faite par le père en présence de {autre|Alfred Entremont, employé de chemin de fer, à Magenta, rue de la République n° 11} et de {voisin|Georges Baudet, employé de chemin de fer, à Magenta rue de l'école maternelle n° 27} […].","En marge : {yvette|Marié à Étampes sur Marne le 21 avril 1941 avec Yvette Desjardins}. {denise|Marié à Chierry le 23/2/1948 avec Denise Germaine Rosalie Noël}. {jug|Mariage dissous par jug[ement] du tribunal civil de Château Thierry du 23/5/46}."],
 apports=[['Lu',"La date, les parents, l'adresse, les deux témoins et les deux mariages de Maurice."]])
RL=F+'lepreux/maisons/registres/'
page('marigny-1891','recensement-1891-lucy',RL+'Recensement-1891-Lucy-le-Bocage-Firmin-Zoe-Eugene-Leon-Lepreux-rue-de-Marigny-vue3.jpg',"Le recensement de 1891 : la rue de Marigny",[220,190,2480,3560],
 "Firmin a 61 ans et travaille encore comme domestique. Ses voisins portent des noms que l'on retrouve sur le plan de la rue.",
 [('rue','lieu','La rue',"Le Village, Rue de Marigny","",[[330,1360,480,2230]]),
  ('firmin','epoux','Firmin',"Lepreux Firmin Théodore, 61 ans, domestique, chef de ménage","",[b(745,1348,2165,1340,42)]),
  ('zoe','parent','Zoé',"Lepreux Françoise Félicité Zoé, 58 ans, sans profession, sa femme","Lepreux est aussi son nom de jeune fille.",[b(745,1445,2160,1437,42)]),
  ('fils','epoux','Deux garçons',"Eugène Achille, 16 ans, domestique, et Léon Victor, 8 ans, « son fils »","Zoé aurait eu 50 ans à la naissance de Léon. Il est peut-être leur petit-fils.",[b(745,1540,2165,1532,42),b(745,1642,2165,1632,42)]),
  ('delizy','temoin','Les voisins d’avant',"Delizy, trois personnes, et Lagache","Deux sœurs dans une maison, Eugène Delizy et sa femme dans l'autre.",[b(745,955,2165,948,40),b(745,1052,2165,1043,40),b(745,1147,2165,1137,40),b(745,1250,2165,1240,40)]),
  ('leclert','temoin','Les voisins d’après',"Leclert Louis Laurent, 59 ans, rentier, et sa femme","La mère de Zoé s'appelait aussi Leclert. On ne sait pas s'ils sont parents.",[b(745,1735,2165,1725,42),b(745,1830,2165,1818,42)]),
  ('vide','lieu','Une remarque',"Une maison est inhabitée dans la rue de Marigny","",[[2170,1180,2430,1580]])],
 ["{rue|Le Village. Rue de Marigny.}","{delizy|Maison 23. Delizy Julie Rose Célestine, 59, rentière, chef de ménage. Delizy Denise Françoise, 49, sa sœur. Maison 24. Delizy Joseph Eugène Victor, 51, cultivateur, chef de ménage. Lagache Julie Félicité Zoé, 48, sa femme.}","Maison 25. {firmin|69. Lepreux Firmin Théodore, 61, domestique, chef de ménage.} {zoe|70. Lepreux Françoise Félicité Zoé, 58, sans profession, sa femme.} {fils|71. Lepreux Eugène Achille, 16, domestique, son fils. 72. Lepreux Léon Victor, 8, sans profession, son fils.}","{leclert|Maison 26. Leclert Louis Laurent, 59, rentier, chef de ménage. Vaumoraint Louise Agathe, 60, sa femme.} {vide|Une maison est inhabitée dans la rue de Marigny.}"],
 mots=[['Maison 25',"Le numéro de la maison dans la liste, pas dans la rue."]],apports=[['Lu',"La rue, les quatre personnes et leurs voisins."],['Pas établi',"Que Léon soit vraiment le fils de Zoé."]])
page('marigny-1896','recensement-1896-lucy',RL+'Recensement-1896-Lucy-le-Bocage-Firmin-Zoe-Leon-Lepreux-rue-de-Marigny-vue3.jpg',"Le recensement de 1896 : Léon travaille à 13 ans",[170,150,2400,3560],
 "Cinq ans plus tard, Firmin est toujours domestique, à 66 ans. C'est la dernière fois qu'on le voit dans un recensement.",
 [('rue','lieu','La rue',"Rue de Marigny","",[[225,1260,385,2340]]),
  ('firmin','epoux','Firmin',"Lepreux Théodore Firmin, 66 ans, domestique, chef de ménage","Ses deux prénoms sont inversés.",[b(690,2003,2140,2003,42)]),
  ('zoe','parent','Zoé',"Lepreux Zoé Françoise Félicité, 63 ans, sans profession, sa femme","",[b(690,2103,2140,2103,42)]),
  ('leon','epoux','Léon',"Lepreux Léon, 13 ans, domestique, leur fils","À 13 ans, l'école est finie : il est placé comme domestique.",[b(690,2197,2140,2197,42)]),
  ('leclert','temoin','Le voisin',"Leclert Louis Laurent, 64 ans, garde ch[ampêtre]","",[b(690,2290,2140,2290,42)])],
 ["{rue|Rue de Marigny.} Maison 28, ménage 28.","{firmin|76. Lepreux Théodore Firmin, 66, F, domestique, ch[ef] de ménage.} {zoe|77. Lepreux Zoé Françoise Félicité, 63, F, sans prof[ession], sa femme.} {leon|78. Lepreux Léon, 13, F, domestique, leur fils.}","Maison 29. {leclert|79. Leclert Louis Laurent, 64, F, garde ch[ampêtre], ch[ef] de mén[age].}"],
 apports=[['Lu',"La rue, les trois personnes et leur voisin."]])
page('marigny-1901','recensement-1901-lucy',RL+'Recensement-1901-Lucy-le-Bocage-Zoe-veuve-et-Leon-Lepreux-vue2.jpg',"Le recensement de 1901 : Zoé sans Firmin",[140,190,2400,3560],
 "Firmin est mort en août 1899. Zoé est devenue chef de ménage. Léon, 18 ans, est resté avec elle.",
 [('rue','lieu','La rue',"Le Village, Rue de Marigny","",[[285,1470,400,2740]]),
  ('zoe','parent','Zoé',"Lepreux Zoëe, 68 ans, chef de ménage","",[b(670,1745,2080,1745,42)]),
  ('leon','epoux','Léon',"Lepreux Léon, 18 ans, son fils","Il n'est plus là en 1906.",[b(670,1845,2080,1845,42)]),
  ('voisins','temoin','Les voisins',"Delizy Denise et Julie, Lagache Félicité, puis Leclert","Les mêmes noms qu'en 1891, dans un autre ordre.",[b(670,1468,2080,1468,38),b(670,1557,2080,1557,38),b(670,1650,2080,1650,38),b(670,1932,2340,1932,38)])],
 ["{rue|Le Village. Rue de Marigny.}","{voisins|Maison 4. Delizy Denise, 58, ch[ef] de ménage. Delizy Julie, 69, sa sœur. Maison 5. Lagache Félicité, 58, ch[ef] de ménage.}","Maison 6. {zoe|13. Lepreux Zoëe, 68, id., id.} {leon|14. Lepreux Léon, 18, id., son fils.}","{voisins|Maison 7. Leclert Victor, 30, ch[ef] de ménage, manouvrier.}"],
 mots=MR[:1],apports=[['Lu',"La rue, Zoé, Léon et leurs voisins."]])
PZ,z1,z2=montage('Recensements-1906-1911-Lucy-montage.jpg',[(RL+'Recensement-1906-Lucy-le-Bocage-Zoe-veuve-Lepreux-vue2.jpg',(150,1410,2400,1800)),(RL+'Recensement-1911-Lucy-le-Bocage-Zoe-veuve-Lepreux-vue2.jpg',(150,1255,2400,1740))])
page('marigny-1911','recensement-1911-lucy',PZ,"1906 et 1911 : Zoé reste, seule",[0,0,2250,889],
 "En haut, 1906. En bas, 1911. Zoé vit seule, entourée des mêmes voisines : les sœurs Delizy et Félicité Lagache.",
 [('z06','parent','Zoé en 1906',"Lepreux Zoé, 1833, Lucy-le-Bocage, chef de ménage","",[z1(665,1755,2170,1752,36)]),
  ('z11','parent','Zoé en 1911',"Lepreux V[eu]ve Zoé, 1833, Lucy-le-B[ocage], chef, s[ans] p[rofession]","Elle a 77 ou 78 ans. C'est sa dernière trace.",[z2(650,1390,2170,1378,40)]),
  ('voisines','temoin','Ses voisines',"Delizy Julie et Denise, Lagache Félicité","Elles étaient déjà là en 1891. Félicité est sans doute veuve : elle est chef de ménage.",[z1(665,1460,2170,1455,34),z1(665,1557,2170,1552,34),z1(665,1652,2170,1650,34),z2(650,1488,2170,1478,38),z2(650,1585,2170,1572,38),z2(650,1690,2170,1672,38)]),
  ('rue','lieu','La rue',"[Rue de] Marigny","Le mot est écrit en montant. La page entière donne « Rue de Marigny ».",[[145,20,268,390],[165,609,240,889]])],
 ["1906. {rue|[Rue de] Marigny.} {voisines|Delizy Julie Rose, 1832. Delizy Denise, 1842, sa sœur. Lagache Félicité, 1842.} Maison 6 : {z06|13. Lepreux Zoé, 1833, Lucy le Bocage, id., chef de ménage, néant.}","1911. Maison 4 : {z11|8. Lepreux Vve Zoé, 1833, Lucy le B., chef, s. p.} {voisines|Delizy Julie, 1832. Delizy Denise, 1842, sa sœur. Delizy née Lagache Félicité, 1842, chef.}"],
 date='1906 et 1911',cote='Aisne, E-dépôt 207 F1, recensements de Lucy-le-Bocage, 1906 et 1911',apports=[['Lu',"Zoé, son année de naissance et ses voisines, à cinq ans d'écart."],['Pas trouvé',"Son acte de décès."]],aide="Des morceaux de deux pages, mis l'un sous l'autre. Les pages entières sont dans « Actes ».")
PL,l0=montage('Plan-1895-rue-de-Marigny.jpg',[(RL+'Plan-1895-rue-de-Marigny-Lucy-le-Bocage-2S2-487.jpg',(12100,950,16300,2200))])
page('marigny-plan','plan-1895-lucy',PL,"Le plan de 1895 : entre Delizy et Leclert",[0,0,4200,1250],
 "Pour élargir la rue, on a dessiné chaque maison avec le nom de son propriétaire. Les Lepreux n'y sont pas : ils étaient donc sans doute locataires. Le haut du plan est au sud.",
 [('delizy1','temoin','Les maisons Delizy',"Delizy Eugène ; D[emoise]lle Delizy Julie","Les voisins d'avant, sur la liste de 1891.",[Q(l0,12275,1210,12850,1155,12800,1300,12280,1340),Q(l0,13110,1115,13470,1080,13500,1210,13140,1270),R_(l0,13300,1295,13760,1375)]),
  ('leclert','temoin','Les maisons Leclert',"Leclert Louis Laurent : 1re maison, 2e maison","Les voisins d'après.",[Q(l0,15055,1560,15375,1690,15310,1800,15020,1665),Q(l0,14790,1690,15200,1860,15180,1910,14770,1745)]),
  ('zone','parent','Entre les deux',"La partie de la rue où vivaient probablement les Lepreux","On ne sait pas dans quelle maison : peut-être l'une de celles des Delizy ou des Leclert.",[Q(l0,13690,1100,14790,1450,14770,1500,13670,1150)]),
  ('veron','lieu','La maison Véron',"Héritiers Véron-Constant, maison","Un bâtiment se trouve encore exactement à cet endroit.",[Q(l0,15375,1690,15965,1890,15920,1990,15310,1800),Q(l0,15480,1960,16180,2130,16160,2190,15460,2010)])],
 ["{delizy1|Delizy Eugène, bâtiment. Dlle Delizy Julie, bâtiment, maison, cour.} {zone|(…)} {leclert|Leclert Louis-Laurent, cour, 1re maison, 2e maison.} {veron|Héritiers Véron-Constant, maison.}"],
 mots=[["Plan d'alignement","Un plan qui fixe la largeur d'une rue et ce que chaque propriétaire doit reculer."]],apports=[['Lu',"Les noms des propriétaires."],['Probable',"La partie de la rue, d'après l'ordre des maisons dans les recensements."],['Non transcrit',"Les noms ajoutés plus tard au crayon."]],aide="Un morceau du plan. Le plan entier est dans « Actes ».")
PM,m1,m2=montage('Recensement-1891-Marizy-montage.jpg',[(RL+'Recensement-1891-Marizy-Sainte-Genevieve-Joseph-Lepreux-Delphine-Crouzet-rue-du-Four-vue2.jpg',(2520,3245,4730,3500)),(RL+'Recensement-1891-Marizy-Sainte-Genevieve-Ernestine-et-Louis-Lepreux-suite-vue3.jpg',(230,520,2440,1030))])
page('marizy-1891','recensement-1891-marizy',PM,"Le recensement de 1891 : sept rue du Four",[0,0,2210,779],
 "Joseph, le fils de Firmin, vit à Marizy-Sainte-Geneviève. Dans la maison, il y a cinq enfants : les deux siens et trois nourrissons placés.",
 [('rue','lieu','La rue',"Rue du Four","Elle n'existe plus sous ce nom.",[[110,360,240,770]]),
  ('joseph','epoux','Joseph',"Lepreux Joseph, 34 ans, cantonnier, chef du ménage","Domestique à son mariage, il entretient maintenant les routes.",[m1(3030,3312,4460,3322,40)]),
  ('delphine','epoux','Delphine',"Crouzet Delphine, 28 ans, sa femme","",[m1(3030,3412,4460,3410,40)]),
  ('enfants','parent','Leurs enfants',"Ernestine, 8 ans, et Louis, 7 ans","Louis est l'ancêtre de Camille.",[m2(715,598,2130,592,40),m2(715,697,2130,692,40)]),
  ('nourrissons','temoin','Les nourrissons',"Poncé Julien, 3 ans, Poncé Jeanne, 2 ans, et Mutterer Léonie, 6 mois","Des enfants confiés à la famille contre un peu d'argent. Leurs noms sont difficiles à lire.",[m2(715,793,2130,790,40),m2(715,887,2130,885,40),m2(715,985,2130,980,40)])],
 ["Maison 20, ménage 20. {joseph|59. Lepreux Joseph, 34, Français, cantonnier, chef du ménage.} {delphine|60. Crouzet Delphine, 28, id., sans, sa femme.}","{rue|Rue du Four.} {enfants|61. Lepreux Ernestine, 8, Français, sans, leur fille. 62. Lepreux Louis, 7, id., sans, leur fils.} {nourrissons|63. Poncé Julien, 3, id., sans, leur nourrisson. 64. Poncé Jeanne, 2, id. 65. Mutterer Léonie, 6 mois, id.}"],
 mots=[['Cantonnier',"L'ouvrier qui entretient les routes d'un canton."]],apports=[['Lu',"Les sept personnes, la rue et le métier de Joseph."],['Lecture incertaine',"Les noms Poncé et Mutterer."]],aide=BOUT)
page('vichel-1911','recensement-1911-vichel',RL+'Recensement-1911-Vichel-Nanteuil-Louis-Lepreux-Angele-Germaine-vue2.jpg',"Le recensement de 1911 : Louis n'est pas encore cheminot",[2430,150,4700,3560],
 "Louis et Angèle vivent à Vichel-Nanteuil, le pays d'Angèle. Sa mère habite avec eux.",
 [('maison','lieu','La maison',"Maison 10, ménage 10","",[[2690,1400,2890,1760]]),
  ('louis','epoux','Louis',"Lepreux Louis, 1884, Lucy-le-Bocage, chef de m[énage], ouvrier livreur, Vigier","Il travaille pour un patron, Vigier. « Livreur » est une lecture probable.",[b(2940,1450,4640,1448,42)]),
  ('angele','parent','Angèle',"Lepreux Angèle, 1886, Vichel-N[anteuil], épouse","",[b(2940,1548,4640,1548,42)]),
  ('germaine','epoux','Germaine',"Lepreux Germaine, 1908, Vichel-N[anteuil], fille","",[b(2940,1645,4640,1645,42)]),
  ('mere','temoin','La belle-mère',"Lhermitte Félicité, 1843, Vichel-N[anteuil], belle-mère","Angélique Prévost, veuve de Victor Émile Lhermitte. L'année et le lieu de naissance sont les siens, mais le prénom est différent.",[b(2940,1742,4640,1742,42)])],
 ["{maison|Maison 10, ménage 10.} {louis|40. Lepreux Louis, 1884, Lucy le Bocage, id., chef de m., ouvrier livreur, Vigier.} {angele|41. Lepreux Angèle, 1886, Vichel-N., id., épouse.} {germaine|42. Lepreux Germaine, 1908, Vichel-N., id., fille.} {mere|43. Lhermitte Félicité, 1843, Vichel-N., id., belle-mère.}"],
 apports=[['Lu',"Les quatre personnes, leurs années et lieux de naissance."],['Très probable',"Que « Félicité » soit Angélique Prévost, née à Vichel le 1er février 1843."],['Lecture incertaine',"Le mot « livreur »."]])

# ---------- Maisons des Desjardins
AG13=F+'desjardins/fratrie-yvette/Naissance-Andre-Georges-Desjardins-1913-Celles-sur-Aisne-vue105.jpg'
z13=lambda x0,y0,x1,y1:[round(v*1.211) for v in(x0,y0,x1,y1)]
page('carrieres-1913','naissance-andre-georges-desjardins-1913-celles-sur-aisne',AG13,"La naissance d'André, au hameau des Carrières",z13(1000,1000,1970,1350),
 "Le secrétaire de mairie écrit deux fois le nom du hameau : l'enfant y est né, et ses parents y habitent.",
 [('date','lieu','La date',"Le vingt novembre mil neuf cent treize, deux heures du soir","Il aura 18 ans à sa mort, en 1932.",[z13(1280,1012,1965,1050),z13(1250,1055,1470,1092)]),
  ('andre','epoux','Le bébé',"André Georges","Le grand frère d'Yvette, qui naîtra dix ans plus tard.",[z13(1250,1096,1500,1132)]),
  ('hameau','lieu','Le hameau',"né au hameau des Carrières ; domiciliés au hameau des Carrières, en cette commune","Il figure sur le plan de 1831. Il n'en reste rien.",[z13(1480,1055,1968,1094),z13(1735,1228,1925,1266),z13(1250,1270,1920,1310)]),
  ('georges','parent','Le père',"Georges Desjardins, vingt-sept ans, manouvrier","Neuf mois plus tard, il part à la guerre.",[z13(1840,1096,1965,1134),z13(1250,1135,1930,1178)]),
  ('marie','parent','La mère',"Marie Philomène Telle, vingt-six ans, sans profession, son épouse","",[z13(1335,1182,1930,1222),z13(1250,1226,1645,1265)])],
 ["N° 8. {date|Le vingt novembre mil neuf cent treize, deux heures du soir}, est {hameau|né au hameau des Carrières}, {andre|André Georges}, du sexe masculin, de {georges|Georges Desjardins, vingt-sept ans, manouvrier}, et de {marie|Marie Philomène Telle, vingt-six ans, sans profession, son épouse}, {hameau|domiciliés au hameau des Carrières, en cette commune}. Dressé par Nous, le vingt novembre mil (…)"],
 mots=[['Manouvrier',"Un ouvrier qui se loue à la journée."]],apports=[['Lu',"Le hameau, la date et les parents."],['Pas dit',"Dans quelle maison du hameau."]],aide="La fin de l'acte est sur la page suivante du registre.")
PMO,m0=montage('Recensement-1936-Montmirail.jpg',[(F+'desjardins/yvette/Recensement-1936-Chateau-Thierry-Marie-Telle-Yvette-Roger-Desjardins-vue161.jpg',(150,742,1904,1650))],[(0,472,742,1904,1450)])
page('montmirail-1936','recensement-1936-montmirail',PMO,"Le recensement de 1936 : avenue de Montmirail",[0,0,1754,908],
 "Georges est mort depuis un peu plus d'un an. Marie Philomène élève seule les deux derniers. Elle travaille à la journée.",
 [('rue','lieu','La rue',"Avenue de Montmirail","Le numéro est écrit sur la page d'avant : le 30, très probablement.",[R_(m0,190,770,315,1565)]),
  ('marie','parent','Marie Philomène',"Desjardins-Telle Marie, 1897, Ham, chef, journalière","L'agent s'est trompé de dix ans : elle est née en 1887.",[m0(570,1487,1720,1487,32)]),
  ('yvette','epoux','Yvette',"Desjardins Yvette, 1923, Celles-sur-Aisne, fille","L'arrière-grand-mère de Camille, à 13 ans.",[m0(570,1558,1500,1558,32)]),
  ('roger','epoux','Roger',"Desjardins Roger, 1925, id., fils","Le plus jeune, à 11 ans.",[m0(570,1628,1500,1628,20)])],
 ["{rue|Avenue de Montmirail.} Ménage 1753. {marie|4754. Desjardins-Telle Marie, 1897, Ham, f., chef, journalière.} {yvette|4755. Desjardins Yvette, 1923, Celles s/ Aisne, f., fille.} {roger|4756. Desjardins Roger, 1925, do, f., fils.}"],
 mots=MR,apports=[['Lu',"L'avenue, les trois personnes et le métier de la mère."],['Très probable',"Le numéro 30."],['Erreur du document',"L'année de naissance de Marie Philomène."]],aide="Les lignes des voisins sont floutées, car certains sont peut-être encore en vie.")
RD=F+'desjardins/maisons/registres/'
page('cabaret-1848','naissance-pierre-joseph-desjardins-1848',RD+'Naissance-Pierre-Joseph-Desjardins-1848-11-30-Hordain-vue585.jpg',"1848 : le père est cabaretier",[95,575,1090,1185],
 "Quatre ans après Théophile naît Pierre Joseph, au bord de la même route. Son père ne se dit plus jardinier, mais cabaretier.",
 [('date','lieu','La date',"le trente Novembre […] né aujourd'hui à trois heures du matin","",[b(335,606,935,610,18),b(415,836,740,838,17)]),
  ('pere','epoux','Le père',"Jean Baptiste Desjardins, âgé de trente-cinq ans, cabaretier","Il a 35 ans depuis six jours.",[b(648,756,1062,762,18),b(318,792,474,795,17)]),
  ('lieu','lieu','La maison',"en sa demeure, sise en cette commune, sur la chaussée de Cambrai à Valenciennes","La même route que dans l'acte de Théophile, nommée par ses deux bouts.",[b(740,840,1062,842,17),b(320,868,845,878,17)]),
  ('mere','parent','La mère',"félicité Capiez, son épouse légitime","Félicité Caplier. Le nom change d'un acte à l'autre.",[b(320,902,652,908,18)]),
  ('enfant','epoux','Le bébé',"Pierre Joseph","Il sera peintre à Bouchain.",[b(400,938,540,938,18)]),
  ('tem','temoin','Les témoins',"Louis Géri Desjardins, 33 ans, cultivateur, et Isaac Albert Tison, 34 ans, tisserand","Louis Géri porte le nom de la famille. L'acte ne dit pas sa parenté.",[b(430,976,1065,986,18),b(318,1012,775,1016,17)]),
  ('signe','temoin','La signature',"desjardins","Le cabaretier signe d'une main sûre.",[b(540,1144,675,1140,20)])],
 ["N° 89. L'an mil huit cent quarante-huit, {date|le trente Novembre} à quatre heures du soir, pardevant nous, Charles Auguste Fardel, Maire (…) a comparu {pere|Jean Baptiste Desjardins, âgé de trente-cinq ans, cabaretier}, domicilié en cette commune, lequel nous a présenté un enfant du sexe masculin, {date|né aujourd'hui à trois heures du matin}, {lieu|en sa demeure, sise en cette commune, sur la chaussée de Cambrai à Valenciennes}, de lui déclarant et de {mere|félicité Capiez, son épouse légitime}, et auquel il a déclaré vouloir donner le prénom de {enfant|Pierre Joseph}.","Les dites présentation et déclaration ont été faites en présence de {tem|Louis Géri Desjardins, âgé de trente-trois ans, cultivateur, et de Isaac Albert Tison, âgé de trente-quatre ans, tisserand}, domiciliés en cette commune. Le père et les deux témoins ont signé avec nous (…). {signe|desjardins}, Tison, L. Desjardins, Fardel."],
 mots=[['Cabaretier',"Celui qui tient un cabaret : on y boit et on y mange."],['Chaussée',"Une grande route construite en dur, ici pavée."]],apports=[['Lu',"Le métier et la route."],['Pas dit',"Laquelle des maisons de la route."]])
page('cabaret-1858','naissance-alfred-desjardins-1858',RD+'Naissance-Alfred-Desjardins-1858-01-26-Hordain-vue918.jpg',"1858 : c'est la mère qui est cabaretière",[1125,235,2140,790],
 "Dix ans plus tard, le père est de nouveau jardinier, et le cabaret est au nom du métier de Félicité.",
 [('date','lieu','La date',"le vingt-six Janvier […] né hier, à trois heures du soir","Alfred est né le 25 janvier 1858.",[b(1380,290,1905,294,17),b(1450,460,1850,462,17)]),
  ('pere','epoux','Le père',"Jean-Baptiste Desjardins, âgé de quarante-cinq ans, jardinier","Il a en fait 44 ans.",[b(1468,392,2095,390,17)]),
  ('lieu','lieu','La maison',"en sa demeure, sise en cette commune, au pavé","« Au Pavé » est aussi écrit sur le plan de 1851.",[b(2030,460,2100,460,17),b(1358,494,1816,494,17)]),
  ('mere','parent','La mère',"Félicité Capliez, âgée de quarante-un ans, cabaretière, son épouse","Pour une fois, l'acte donne un vrai métier à une femme de la famille.",[b(1850,494,2116,494,17),b(1355,528,1760,526,17)]),
  ('enfant','epoux','Le bébé',"Alfred","Il sera facteur rural.",[b(1545,561,1645,561,17)]),
  ('tem','temoin','Les amis',"Prosper Lespagnol, 40 ans, charron, et François Tison, 24 ans, tailleur de pierres blanches, amis au père de l'enfant","",[b(1405,597,2110,600,17),b(1355,630,2095,626,17),b(1355,662,1885,662,17)]),
  ('marge','lieu','En marge',"Par acte du 13 Février 1902, inscrit à la mairie de St Amand, Desjardins Alfred […] a contracté mariage avec Herbin Placidie Désiré[e]","Une note ajoutée 44 ans plus tard : elle nous apprend son mariage.",[[1130,232,1358,463]])],
 ["N° 4. L'an mil huit cent cinquante-huit, {date|le vingt-six Janvier}, à huit heures du matin, pardevant nous Évariste Joseph Lefebvre, maire (…) a comparu {pere|Jean-Baptiste Desjardins, âgé de quarante-cinq ans, jardinier}, domicilié en cette commune, lequel nous a présenté un enfant du sexe masculin, {date|né hier, à trois heures du soir}, de lui déclarant, {lieu|en sa demeure, sise en cette commune, au pavé} et de {mere|Félicité Capliez, âgée de quarante-un ans, cabaretière, son épouse}, et auquel il a déclaré vouloir donner le prénom d'{enfant|Alfred}.","Ladite déclaration et présentation faite en présence de {tem|Prosper Lespagnol, âgé de quarante ans, charron, et de François Tison, âgé de vingt-quatre ans, tailleur de pierres blanches, tous deux domiciliés en cette commune, amis au père de l'enfant} (…).","En marge : {marge|Par acte du 13 Février 1902, inscrit à la mairie de St Amand, Desjardins Alfred […] a contracté mariage avec Herbin Placidie Désiré[e].}"],
 mots=[['Charron',"L'artisan qui fabrique et répare les charrettes."],['Pavé',"La route pavée, et le quartier qui la borde."]],apports=[['Lu',"Les deux métiers et le lieu."]])
page('rue-du-pont-1868','naissance-armand-theophile-desjardins-1868',RD+'Naissance-Armand-Theophile-Leblanc-Desjardins-1868-01-15-Hordain-vue278.jpg',"1868 : un enfant « d'un père inconnu »",[1110,530,2150,1320],
 "Le père est écrit « inconnu », mais l'enfant s'appelle Théophile, comme lui. La marge raconte la suite.",
 [('date','lieu','La date',"le quinze Janvier […] né aujourd'hui, à neuf heures du matin","",[b(1370,622,1992,628,19),b(1545,868,2010,872,19)]),
  ('sage','temoin','La sage-femme',"Décarpigny Jeanne Thérèse, 44 ans, sage-femme","C'est elle qui déclare la naissance, comme souvent quand le père n'est pas là.",[b(1368,785,2132,792,19),b(1368,826,1730,828,18)]),
  ('mere','parent','La mère',"Leblanc Adolphine, âgée de vingt ans, journalière","",[b(2030,870,2132,872,19),b(1362,904,1838,912,19)]),
  ('inconnu','epoux','Le père',"d'un père inconnu","",[b(1398,948,1595,952,19)]),
  ('enfant','epoux','Le bébé',"Armand-Théophile","",[b(1468,990,1745,988,20)]),
  ('lieu','lieu','La maison',"né en la demeure de sa mère, sise en cette Commune, rue du Pont","C'est à peu près la rue Jules-Ferry d'aujourd'hui.",[b(1910,995,2140,999,19),b(1360,1028,1910,1034,19)]),
  ('marge','parent','Trois ans plus tard',"L'enfant dénommé ci-contre a été reconnu et légitimé par le mariage de Théophile Desjardins avec la demoiselle Marie Adolphine Leblanc","Le mariage est du 10 juillet 1871.",[[1118,730,1366,1005]])],
 ["N° 5. L'an mil huit cent soixante-huit, {date|le quinze Janvier}, à quatre heures du soir, pardevant nous, Alexandre Philippe Adrien Caudmont, Maire (…) a comparu {sage|Décarpigny Jeanne Thérèse, âgée de quarante-quatre ans, sage-femme, domiciliée à Paillencourt}, laquelle nous a présenté un enfant du sexe masculin, {date|né aujourd'hui, à neuf heures du matin}, de {mere|Leblanc Adolphine, âgée de vingt ans, journalière}, domiciliée en cette Commune, et {inconnu|d'un père inconnu}, et auquel elle a déclaré vouloir donner les prénoms de {enfant|Armand-Théophile}, le dit enfant {lieu|né en la demeure de sa mère, sise en cette Commune, rue du Pont}. (…)","En marge : Enfant naturel non reconnu. {marge|L'enfant dénommé ci-contre a été reconnu et légitimé par le mariage de Théophile Desjardins avec la demoiselle Marie Adolphine Leblanc, qui a eu lieu en cette commune le dix juillet mil huit cent soixante et onze.}"],
 mots=[['Enfant naturel',"Né de parents qui ne sont pas mariés."],['Légitimer',"Donner à un enfant, par le mariage des parents, les mêmes droits que s'il était né après."]],apports=[['Lu',"La rue, la mère et la reconnaissance de 1871."]])

# ---------- Maisons des Hardy
HN,n1,n2=montage('Naissance-Henri-Hardy-1893.jpg',[(SI+'naissance-henri-hardy-1.jpg',(1010,615,1815,1200)),(SI+'naissance-henri-hardy-2.jpg',(410,85,1010,465))])
page('ruvet-1893','naissance-henri-hardy',HN,"La naissance d'Henri, à Ruvet",[0,0,805,979],
 "Émile et Marie Zélia sont vignerons tous les deux, dans un hameau de Charly-sur-Marne.",
 [('date','lieu','La date',"né […] hier neuf juillet, à deux heures du soir","",[n1(1190,1042,1672,1049,18)]),
  ('pere','epoux','Le père',"Monsieur Hardy Émile Ernest, âgé de vingt-neuf ans, vigneron","",[n1(1325,903,1775,898,18),n1(1190,936,1522,942,17)]),
  ('lieu','lieu','Le hameau',"domicilié à Ruvet, hameau de cette commune […] né en sa demeure","Ruvet existe toujours, au milieu des vignes.",[n1(1525,943,1775,945,17),n1(1190,970,1465,974,17),n1(1558,1013,1790,1015,17)]),
  ('mere','parent','La mère',"dame Bourniche Marie Zélia, âgée de dix-neuf ans, vigneronne, son épouse","",[n1(1395,1078,1765,1082,18),n1(1190,1110,1755,1120,18)]),
  ('marge','temoin','En marge',"Marié à Saulchery le 14 Mars 1917 avec Michiel Ernestine Julia","",[R_(n1,1015,800,1068,1122)]),
  ('aieul','parent','Le grand-père',"Hardy Jean Baptiste, âgé de soixante-sept ans, vigneron […] aïeul paternel de l'enfant","L'ancien berger est devenu vigneron. Il vit à Saulchery.",[n2(770,186,1008,186,18),n2(430,221,745,223,18),n2(430,292,950,294,17)])],
 ["N° 42. L'An mil huit cent quatre-vingt-treize, le dix juillet, à onze heures du matin (…) a comparu {pere|Monsieur Hardy Émile Ernest, âgé de vingt-neuf ans, vigneron}, {lieu|domicilié à Ruvet, hameau de cette commune}, lequel nous a présenté un enfant du sexe masculin, {lieu|né en sa demeure} {date|hier neuf juillet, à deux heures du soir}, de lui déclarant et de {mere|dame Bourniche Marie Zélia, âgée de dix-neuf ans, vigneronne, son épouse}, auquel enfant il a été donné les prénoms de Henri Louis.","Le présent acte a été rédigé en présence de Messieurs Vincent Alfred, âgé de quarante-six ans, manouvrier, {aieul|Hardy Jean Baptiste, âgé de soixante-sept ans, vigneron}, tous deux domiciliés à Saulchery, Aisne, le premier oncle et {aieul|le second aïeul paternel de l'enfant}. (…)","En marge : {marge|Marié à Saulchery le 14 Mars 1917 avec Michiel Ernestine Julia.}"],
 qui='henrih emileh bourniche jbh michiel',cote='Archives départementales de l’Aisne, Charly-sur-Marne, naissance n° 42 de 1893',apports=[['Lu',"Le hameau, les métiers et le grand-père."],['Pas dit',"Laquelle des maisons de Ruvet."]],aide="L'acte est à cheval sur deux pages. Les deux morceaux sont mis bout à bout.")
page('fort-1906','recensement-pop-hardy-1906',SI+'recensement-pop-hardy-1906-1.jpg',"Le recensement de 1906 : rue du Fort",[1030,70,1950,1450],
 "Au Pont, un hameau de Saulchery, beaucoup d'hommes travaillent pour les laiteries. Émile aussi.",
 [('rue','lieu','La rue',"Le Pont, Rue du Fort","Ce nom a disparu des plans d'aujourd'hui.",[[1045,1220,1108,1445]]),
  ('emile','epoux','Émile',"Hardy Émile, 1864, Blesmes, chef, garçon laitier chez Bezault, laitier en gros","Le vigneron de 1893 a changé de métier.",[b(1205,1186,1930,1187,18)]),
  ('zelia','parent','Marie Zélia',"Bourniche Marie Zélia, 1873, Charly, épouse","",[b(1205,1232,1930,1233,19)]),
  ('henri','epoux','Henri',"Hardy Henri, 1893, Charly, fils","Il a 12 ans. Il sera le père d'André.",[b(1205,1271,1930,1271,17)]),
  ('autres','temoin','Les autres enfants',"Yvonne, 1896 ; Rosa, 1899 ; André, 1905","Ce petit André est l'oncle de l'autre André Hardy, né en 1920.",[b(1205,1312,1930,1312,17),b(1205,1350,1930,1350,17),b(1205,1390,1930,1390,17)])],
 ["{rue|Le Pont. Rue du Fort.} Maison 1, ménage 1. {emile|355. Hardy Émile, 1864, Blesmes, fr., chef, garçon laitier, Bezault laitier en gros.} {zelia|356. Bourniche Marie Zélia, 1873, Charly, fr., épouse.} {henri|357. Hardy Henri, 1893, Charly, fr., fils.} {autres|358. Hardy Yvonne, 1896, do, fr., fille. 359. Hardy Rosa, 1899, do, fr., fille. 360. Hardy André, 1905, Saulchery, fr., fils.}"],
 mots=MR,apports=[['Lu',"La rue, les six personnes et le métier d'Émile."]])
page('fere-1920','naissance-andre-hardy',SI+'naissance-andre-hardy-1.jpg',"La naissance d'André, 12 rue de Fère",[988,776,1985,1462],
 "Une adresse complète, avec le numéro. La marge résume le reste de sa vie.",
 [('date','lieu','La date',"Le quatre Janvier mil neuf cent vingt, neuf heures du matin","",[b(1230,800,1940,800,19),b(1230,838,1368,838,17)]),
  ('lieu','lieu',"L'adresse","est né rue de Fère n° 12","Son père y est installé depuis octobre 1919, d'après sa fiche militaire.",[b(1375,838,1705,836,18)]),
  ('andre','epoux','Le bébé',"André Henri","",[b(1735,835,1962,832,20)]),
  ('pere','parent','Le père',"Henri Louis Hardy, vingt-six ans, employé","Rentré de captivité quatorze mois plus tôt.",[b(1505,876,1970,872,20),b(1230,926,1402,926,18)]),
  ('mere','parent','La mère',"Ernestine Julia Michiel, vingt-huit ans, sans profession","",[b(1500,924,1970,922,19),b(1230,966,1545,968,18)]),
  ('pupille','temoin','1933',"Adopté par la Nation suivant jugement […] en date du 5 octobre 1933","Il a 13 ans. Son père est mort depuis quatre ans.",[[990,1015,1230,1250]]),
  ('mariage','temoin','1947',"Contracté mariage en la mairie de Saint-Étienne le 1 avril 1947 avec Yvette Desjardins","",[[990,1280,1400,1443]]),
  ('deces','temoin','1987',"Décédé à Valence (Drôme) le 10 Janvier 1987","",[[1435,1380,1970,1446]])],
 ["{date|Le quatre Janvier mil neuf cent vingt, neuf heures du matin}, {lieu|est né rue de Fère n° 12}, {andre|André Henri}, du sexe masculin, de {pere|Henri Louis Hardy, vingt-six ans, employé}, et de {mere|Ernestine Julia Michiel, vingt-huit ans, sans profession}, domiciliés à Château-Thierry. Dressé le six Janvier mil neuf cent vingt (…).","En marge : {pupille|Adopté par la Nation suivant jugement du tribunal de 1re instance de Château-Thierry en date du 5 octobre 1933.} {mariage|Contracté mariage en la mairie de Saint-Étienne le 1 avril 1947 avec Yvette Desjardins.} {deces|Décédé à Valence (Drôme) le 10 Janvier 1987.}"],
 cote='Archives départementales de l’Aisne, Château-Thierry, naissance n° 5 de 1920',mots=[['Adopté par la Nation',"L'État aide les enfants dont le père est mort ou blessé à cause de la guerre. On dit aussi « pupille de la Nation »."]],apports=[['Lu',"L'adresse, et les trois grandes dates de sa vie."]],aide="Les naissances des autres enfants, sur la même page, sont floutées.")
H31,g0=montage('Recensement-1931-Hardy.jpg',[(SI+'recensement-1931-chateau-thierry-ernestine-andre-hardy-1.jpg',(85,650,1130,1605))])
page('hardy-1931','recensement-1931-chateau-thierry-ernestine-andre-hardy',H31,"Le recensement de 1931 : Ernestine seule avec André",[0,0,1045,955],
 "Henri est mort depuis deux ans. Ernestine et André sont restés dans la même maison.",
 [('rue','lieu','La rue',"Village S[ain]t-Martin","",[R_(g0,115,665,185,1108)]),
  ('num','lieu','Le numéro',"27","Trois ménages y vivent.",[R_(g0,213,1112,255,1160)]),
  ('ernestine','epoux','La mère',"Hardy née Michel Ernestine, 1891, St-Cyr, chef, ménagère","L'agent écrit « Michel » au lieu de Michiel.",[R_(g0,322,1503,1005,1548)]),
  ('andre','parent','Le fils',"Hardy André, 1920, Château-Thierry, enfant","Il a 11 ans.",[R_(g0,322,1549,935,1582)])],
 ["{rue|Village St-Martin.} Maison {num|27}. Ménage 2483. {ernestine|7199. Hardy née Michel Ernestine, 1891, St Cyr, do, chef, ménagère.} {andre|7200. do André, 1920, Ch[âteau]-Thierry, do, enfant.}"],
 mots=MR,apports=[['Lu',"L'adresse et les deux personnes."]],aide="Les lignes des voisins sont floutées, car certains sont peut-être encore en vie.")
HR=F+'hardy/maisons/registres/'
H21=HR+'Recensement-1921-Hardi-Saulchery-Grande-Rue-vue5.jpg'
S21,_,s1=montage('Recensement-1921-Hardy-Saulchery.jpg',[(H21,(310,330,2370,518)),(H21,(310,1125,2370,1750))])
page('saulchery-1921','recensement-1921-saulchery',S21,"Le recensement de 1921 : la dernière maison d'Émile",[0,0,2060,827],
 "Émile est redevenu vigneron, à son compte. C'est le dernier recensement où il est inscrit.",
 [('maison','lieu','La maison',"73","L'agent n'écrit pas de rue. On la déduit de l'ordre des voisins.",[R_(s1,330,1265,510,1355)]),
  ('emile','epoux','Émile',"Hardi Émile Ernest, 14 avril 1864, Blesmes, chef, vigneron, patron","« Patron » veut dire qu'il travaille à son compte. L'agent écrit « Hardi » avec un i.",[R_(s1,520,1140,2350,1222)]),
  ('zelia','parent','Marie Zélia',"née Bourniche, Marie Zélia, 20 juillet 1873, Charly, épouse, sans profession","",[R_(s1,520,1226,2350,1318)]),
  ('andre','parent','André Robert',"André Robert, 1 mai 1905, Saulchery, fils","Il a 15 ans.",[R_(s1,520,1322,2350,1416)]),
  ('rene','parent','René Lucien',"René Lucien, 23 juillet 1909, Montmirail, fils","Il a 11 ans. La famille est donc passée par Montmirail, dans la Marne, vers 1909.",[R_(s1,520,1420,2350,1512)]),
  ('baron','temoin','Les voisins',"Baron Albert Léopold, vigneron, patron","Leur maison aide à placer celle des Hardy sur le plan de 1887.",[R_(s1,520,1520,2350,1715)])],
 ["Maison {maison|73}, ménage 73. {emile|187. Hardi Émile Ernest, 14 avril 1864, Blesmes, chef, vigneron, patron.} {zelia|188. do née Bourniche Marie Zélia, 20 juillet 1873, Charly, épouse, sans.} {andre|189. do André Robert, 1 mai 1905, Saulchery, fils, do.} {rene|190. do René Lucien, 23 juillet 1909, Montmirail, fils, do.}","Maison 74, ménage 74. {baron|191. Baron Albert Léopold, 1863, chef, vigneron, patron. 192. Née Bedel Louise Félicie, 1865, Saulchery, épouse, sans.}"],
 mots=MR,apports=[['Lu',"Les quatre personnes, leur date de naissance et le métier d'Émile."],['Pas dit',"Le nom de la rue."]],aide="L'en-tête du tableau et les lignes de la famille sont mis bout à bout.")
H31S=HR+'Recensement-1931-Hardi-Bourniche-Saulchery-rue-Haute-vue9.jpg'
S31,r0,r1,r2=montage('Recensement-1931-Hardy-Saulchery.jpg',[(F+'hardy/maisons/source/Marge-1931-rue-Haute.jpg',(0,0,1200,240)),(H31S,(590,3085,2540,3310)),(H31S,(3015,955,4830,1185))],cache=[(1,860,3192,2520,3275),(2,3130,1075,4800,1185)])
page('saulchery-1931','recensement-1931-saulchery',S31,"Le recensement de 1931 : Marie Zélia, nourrice",[0,0,1950,723],
 "Dix ans plus tard, Marie Zélia est veuve. Elle garde des enfants chez elle.",
 [('rue','lieu','La rue',"Le Pont, Rue Haute, n[umér]os pairs","Le Pont est le hameau où la famille vivait déjà en 1906.",[R_(r0,40,20,1160,225)]),
  ('maison','lieu','La maison',"68","",[R_(r1,620,3200,700,3275)]),
  ('zelia','parent','Marie Zélia',"Vve Hardi née Bourniche, Marie Zélia, 1873, Charly, chef, nourrice","Elle a cinq nourrissons chez elle, nés entre 1926 et 1930. Leurs noms ne sont pas montrés.",[R_(r1,860,3095,2250,3188)]),
  ('rene','epoux','René',"Hardi René, 1909, Montmirail, chef, mécanicien","L'enfant de 1921 a grandi. Il vit avec sa femme dans la même maison que sa mère.",[R_(r2,3130,968,4820,1070)])],
 ["{rue|Le Pont. Rue Haute, n[umér]os pairs.} Maison {maison|68}. Ménage 61. {zelia|449. Vve Hardi née Bourniche, Marie Zélia, 1873, Charly, do, chef, nourrice.} (…)","Ménage 62. {rene|455. Hardi René, 1909, Montmirail, do, chef, mécanicien.} (…)"],
 mots=MR+[['Nourrice',"Une femme payée pour garder et nourrir chez elle les enfants des autres. Beaucoup venaient de Paris."]],apports=[['Lu',"La rue, la maison et les deux métiers."],['Pas dit',"Qui possède la maison."]],aide="Le nom de la rue est écrit de bas en haut dans la marge : il est tourné ici pour être lu. Les autres lignes sont floutées, car ces personnes sont peut-être encore en vie.")

# ---------- Maisons des Lhermitte
LH=F+'lhermitte/maisons/registres/'
page('nanteuil-1841','recensement-1841-nanteuil',LH+'Recensement-Nanteuil-1841-foyer-Prevost-Lefevre-E-depot-376-1F2-vue5.jpg',"Le recensement de 1841 : dix personnes sous un toit",[260,760,2400,1740],
 "Les parents d'Angélique vivent au hameau de Nanteuil, deux ans avant sa naissance.",
 [('menage','lieu','Le ménage',"36","Les dix lignes portent le même numéro. Elles sont comptées comme un seul ménage.",[[515,780,612,1722]]),
  ('theodore','parent','Le père',"Prévot Théodore, manouvrier","Pierre Théodore Prévost. Il se loue à la journée.",[[620,775,1530,852]]),
  ('anastasie','parent','La mère',"Lefève Anastasie, sa femme","",[[620,868,1530,950]]),
  ('enfants','temoin','Les enfants',"François, Augustine, Esther, Célestine, Anastasie","Célestine est déjà « domestique ». La liste ne donne pas les âges.",[[620,965,1530,1440]]),
  ('lefevre','temoin','Les Lefèvre',"Lefève Antoine, manouvrier, Célestine, Dominique","Le père d'Anastasie s'appelle Antoine Lefèvre et vit encore. C'est très probablement lui.",[[620,1452,1530,1722]])],
 ["Ménage {menage|36}. {theodore|151. Prévot Théodore, manouvrier.} {anastasie|152. Lefève Anastasie, sa femme.} {enfants|153. Prévot François. 154. Prévot Augustine. 155. Prévot Esther. 156. Prévot Célestine, domestique. 157. Prévot Anastasie.} {lefevre|158. Lefève Antoine, manouvrier. 159. Lefève Célestine. 160. Lefève Dominique.}"],
 mots=[['Manouvrier',"Un ouvrier qui se loue à la journée."]],apports=[['Lu',"Les dix noms et les métiers."],['Très probable',"Qu'Antoine Lefèvre soit le père d'Anastasie."]],aide="Les petits traits à droite sont des cases cochées : garçon, homme marié, fille, femme mariée.")
page('nanteuil-1872','recensement-1872-nanteuil',LH+'Recensement-Nanteuil-1872-foyer-Lhermitte-Prevost-E-depot-376-1F2-vue2.jpg',"Le recensement de 1872 : Félicité, seule avec deux enfants",[240,2020,2420,2560],
 "Le recensement appelle Angélique par un autre prénom, Félicité. Son mari n'est pas sur la liste.",
 [('maison','lieu','La maison',"6","",[[470,2180,622,2262]]),
  ('felicite','epoux','Félicité',"Prévost Félicité, sans profession, 29 ans, Nanteuil","C'est Angélique, née en février 1843.",[[695,2070,2190,2160]]),
  ('emile','parent','Émile',"Lhermitte Émile, son fils, 6 ans","",[[695,2168,2190,2254]]),
  ('alice','parent','Alice',"Lhermitte Alice, sa fille, 3 ans","",[[695,2264,2190,2350]]),
  ('instituteur','temoin','Les voisins',"Laforge Gustave, instituteur, 22 ans, et Moguet Louise, sa femme, 20 ans","Maison 7, juste après celle des Lhermitte.",[[695,2360,2190,2535]])],
 ["Maison {maison|6}. {felicite|17. Prévost Félicité, sans profession, 29 ans, née à Nanteuil.} {emile|18. Lhermitte Émile, son fils, 6 ans, Nanteuil.} {alice|19. Lhermitte Alice, sa fille, 3 ans, Nanteuil.}","Maison 7. {instituteur|20. Laforge Gustave, instituteur, 22 ans, Charly-sur-Marne. 21. Moguet Louise, sa femme, 20 ans, Hautevesnes.}"],
 apports=[['Lu',"Les personnes, leurs âges et la maison voisine."],['Pas dit',"Où est Victor ce jour-là. Il est domestique : il logeait peut-être chez son patron."],['Lecture incertaine',"Le nom Moguet."]])
page('nanteuil-1876','recensement-1876-nanteuil',LH+'Recensement-Nanteuil-1876-foyer-Lhermitte-Prevost-E-depot-376-1F2-vue2.jpg',"Le recensement de 1876 : la famille au complet",[260,1630,2420,2095],
 "Victor est là, cette fois. La page est déchirée juste sur la ligne du dernier enfant.",
 [('maison','lieu','La maison',"4","",[[478,1665,630,1735]]),
  ('victor','epoux','Victor',"Lhermitte Victor, domestique, 38 ans, né à Sommelans","",[[715,1658,2190,1746]]),
  ('felicite','epoux','Félicité',"Prévost Félicité, sans profession, 33 ans, née à Nanteuil","",[[715,1756,2190,1842]]),
  ('emile','parent','Émile',"Lhermitte Émile, 10 ans, né à Nanteuil","",[[715,1852,2190,1930]]),
  ('alice','parent','Le dernier enfant',"8 ans, née à Nanteuil","Le nom a disparu dans le pli. L'âge et le lieu désignent Alice.",[[1480,1936,2190,1988]]),
  ('instituteur','temoin','Le voisin',"Baudin Victor, instituteur, 45 ans, né à Viffort","Maison 5. L'instituteur a changé, pas le voisinage.",[[715,1996,2190,2078]])],
 ["Maison {maison|4}. {victor|11. Lhermitte Victor, domestique, 38 ans, né à Sommelans.} {felicite|12. Prévost Félicité, sans profession, 33 ans, née à Nanteuil.} {emile|13. Lhermitte Émile, 10 ans, né à Nanteuil.} {alice|(…) 8 ans, née à Nanteuil.}","Maison 5. {instituteur|15. Baudin Victor, instituteur, 45 ans, né à Viffort.}"],
 apports=[['Lu',"Trois noms, les âges et les lieux de naissance."],['Très probable',"Que la ligne déchirée soit celle d'Alice."]])
page('nanteuil-1881','recensement-1881-nanteuil',LH+'Recensement-Nanteuil-1881-foyer-Lhermitte-Prevost-E-depot-376-1F2-vue4.jpg',"Le recensement de 1881 : toujours à côté de l'instituteur",[200,1050,2420,2330],
 "Victor n'est plus domestique mais manouvrier. Émile, 15 ans, est parti travailler à Vichel.",
 [('hameau','lieu','Le hameau',"Nanteuil (2e section)","C'est écrit de bas en haut, dans la marge.",[[240,1600,360,2310]]),
  ('maison','lieu','La maison',"12","",[[455,1545,610,1625]]),
  ('victor','epoux','Victor',"Lhermitte Victor, 43 ans, manouvrier, chef, né à Sommelans","",[[700,1456,2380,1546]]),
  ('felicite','epoux','Félicité',"Prévost Félicité, 38 ans, sans profession, sa femme, née à Nanteuil","",[[700,1554,2380,1640]]),
  ('alice','parent','Alice',"Lhermitte Alice, 13 ans, leur fille","",[[700,1648,2380,1728]]),
  ('instituteur','temoin','Le voisin',"Lepore Joseph, 28 ans, instituteur, chef","Maison 11, avec sa femme et ses deux filles. C'est le troisième instituteur en neuf ans.",[[700,1072,2380,1146]])],
 ["{hameau|Nanteuil (2e section).}","Maison 11. {instituteur|126. Lepore Joseph, 28 ans, instituteur, chef, né à Pierrepont.} (…)","Maison {maison|12}. {victor|130. Lhermitte Victor, 43 ans, manouvrier, chef, né à Sommelans.} {felicite|131. Prévost Félicité, 38 ans, sans profession, sa femme, née à Nanteuil-V.} {alice|132. Lhermitte Alice, 13 ans, id., leur fille, id.}"],
 mots=[['Domestique, manouvrier',"Le domestique vit chez un patron, à l'année. Le manouvrier rentre chez lui et se loue à la journée."]],apports=[['Lu',"Les personnes, les âges, les métiers et le hameau."],['Lecture incertaine',"Le nom Lepore."]])
page('nanteuil-plan','plan-nanteuil-1888',LH+'Plan-Nanteuil-1888-2S2-534-vue1.jpg',"Le plan de 1888 : le jardin de l'instituteur",[8900,850,12100,2150],
 "On dessine la route pour l'élargir et on note le nom des riverains. Celui des Lhermitte n'y est pas.",
 [('jardin','lieu','Le jardin',"La commune de Nanteuil-Vichel. Jardin de l'instituteur","Le jardin n'est pas forcément à côté de la maison. Il ne suffit donc pas à placer celle des Lhermitte.",[[10060,900,10880,1160]]),
  ('veuve','temoin','Une autre Prévost',"cour, Vve Prévôt","C'est sans doute Véronique Darré, veuve de Louis Nicolas Prévost. Angélique, elle, n'est pas encore veuve en 1888.",[[10640,1510,10900,1600],[10600,1615,10890,1895]]),
  ('rolland','temoin','Les voisins',"Rolland Alexandre, jardin, cour et bâtiment","",[[9180,950,9630,1110],[10370,1500,10600,1760]])],
 ["{jardin|La commune de Nanteuil-Vichel. Jardin de l'instituteur.} {rolland|Rolland Alexandre, jardin. Cour, Rolland Alexandre.} {veuve|Cour, Vve Prévôt.}"],
 mots=[["Plan d'alignement","Un plan qui fixe la largeur d'une route et la limite des maisons qui la bordent."]],apports=[['Lu',"Les noms des riverains."],['Probable',"L'identité de la veuve Prévôt."],['Pas trouvé',"La maison des Lhermitte. Ils n'étaient sans doute pas propriétaires."]],aide="C'est un morceau du plan, qui fait plus d'un mètre de long. La feuille entière est dans « Actes ».")
page('vichel-1896','recensement-1896-vichel',LH+'Recensement-Vichel-1896-foyer-Lhermitte-Prevost-E-depot-376-1F2-vue2.jpg',"Le recensement de 1896 : la première maison de Vichel",[180,460,2400,800],
 "La famille a quitté le hameau pour le village. Il ne reste qu'Angèle, la petite dernière.",
 [('vichel','lieu','Le village',"Vichel, maison 1, ménage 1","",[[195,590,590,700]]),
  ('victor','epoux','Victor',"Lhermitte Émile Victor, 58 ans, manouvrier, chef de ménage","C'est la dernière fois qu'on le trouve en vie.",[[695,490,2110,577]]),
  ('felicite','epoux','Félicité',"Prévost Félicité, 53 ans, épouse","",[[695,592,2110,677]]),
  ('angele','parent','Angèle',"Lhermitte Angèle, 10 ans, enfant","L'arrière-arrière-grand-mère de Camille.",[[695,692,2110,778]])],
 ["{vichel|Vichel. Maison 1, ménage 1.} {victor|1. Lhermitte Émile Victor, 58, Français, manouvrier, chef de ménage.} {felicite|2. Prévost Félicité, 53, id., néant, épouse.} {angele|3. Lhermitte Angèle, 10, id., id., enfant.}"],
 apports=[['Lu',"Les trois personnes, leurs âges et le village."]])
page('vichel-1901','recensement-1901-vichel',LH+'Recensement-Vichel-1901-Angelique-Prevost-veuve-Lhermitte-E-depot-376-1F2-vue2.jpg',"Le recensement de 1901 : Félicité est bien Angélique",[140,500,2400,735],
 "Cette fois, l'agent écrit Angélique, avec sa date de naissance. Le doute sur le prénom disparaît.",
 [('vichel','lieu','Le village',"Vichel, maison 1, ménage 1","",[[155,595,520,690]]),
  ('angelique','epoux','Angélique',"Prévost Angélique, 58 ans, chef de ménage, journalière, née à V[ichel]-N[anteuil] le 1er février 1843","La date est celle de son acte de naissance.",[[650,535,2325,590]]),
  ('veuve','temoin','La note au crayon',"M. 1864 – Vve 1888","Mariée en 1864, c'est juste. Pour le veuvage, on lit 1888, mais Victor est encore là en 1896. Il faut sans doute comprendre 1898.",[[640,592,1000,622]]),
  ('angele','parent','Angèle',"Lhermitte Angèle Lucie, 15 ans, enfant, née à V.-N. le 14 janvier 1886","",[[650,632,2325,718]])],
 ["{vichel|Vichel. Maison 1, ménage 1.} {angelique|1. Prévost Angélique, 58, Française, chef de ménage, journalière, née à V. N. le 1er février 1843.} {veuve|M. 1864 – Vve 1888.} {angele|2. Lhermitte Angèle Lucie, 15, do, enfant, néant, née à V. N. le 14 janvier 1886.}"],
 mots=[['Journalière',"Une femme payée à la journée, aux champs ou dans les maisons."]],apports=[['Lu',"Les deux femmes et leurs dates de naissance exactes."],['Erreur probable',"L'année du veuvage : 1898 plutôt que 1888. L'acte de décès de Victor reste à trouver."]])

# ---------- Maisons des sept autres familles
RP=[['Folio',"Le numéro de la page du registre. Chaque propriétaire a la sienne."]]
RAYE="Les lignes barrées ne sont pas des erreurs. On raye une parcelle quand elle change de propriétaire."
LU=lambda s:['Lu',s]
# Dagois et Ripon
page('ripon-lande','cadastre-ripon-registre',F+'dagois/maisons/registres/Registre-proprietaires-Saint-Marien-Ripon-f110-111-3P1571-vue69.jpg',"La loge de Michel Ripon au cadastre",[250,250,1950,960],
 "Michel Ripon est journalier. Le registre l'inscrit pourtant comme propriétaire d'une petite ferme.",
 [('nom','parent','Le propriétaire',"Ripont Michel, à la loge de la lande de Saint-Marien","Son nom s'écrit Ripon, Rupon ou Ripont selon les papiers. Il est mort en 1838, mais le registre garde son nom vingt ans de plus.",[[285,440,565,690]]),
  ('total','lieu','La surface',"5 19 19","5 hectares, 19 ares et 19 mètres carrés : le total de ses terres.",[[1318,458,1442,512]]),
  ('loge','lieu','La maison',"A 55, loge de la lande, loge","« Loge » est ici le mot pour la maison. En dessous, le sol, l'écurie et la cour.",[[765,628,1200,680]]),
  ('vente','temoin','La fin',"1858","Toutes les parcelles changent de propriétaire la même année.",[[620,455,672,900]])],
 ["{nom|Ripont Michel, à la loge de la lande de Saint-Marien.}","{vente|1858.} A 52, de la lande, terre. {total|5 19 19.} A 53, chènevière. A 54, jardin. {loge|A 55, loge de la lande, loge.} A 55, sol, écurie, cour. A 56, terre, 2 87 50. A 59, terre. A 86, terre, 1 09 90."],
 qui='mrupon',mots=[['Loge',"Une petite maison isolée, bâtie au bord des landes."],['Chènevière',"Un champ de chanvre, pour faire de la toile."]]+RP,apports=[LU("Le nom, la loge, les parcelles et la surface."),['Pas dit',"Qui habite la loge entre 1838 et 1858."]],aide=RAYE,cote='Archives départementales de la Creuse, registre des propriétaires de Saint-Marien, 3 P 1571, folio 110')
page('ripon-bougnat','cadastre-ripon-registre',F+'dagois/maisons/registres/Registre-proprietaires-Saint-Marien-Ripon-f110-111-3P1571-vue69.jpg',"La loge du Grand Bougnat, « en ruine »",[2020,250,3740,770],
 "Louis Ripon est mort en 1811 dans la loge du Grand Bougnat. Le cadastre la donne ensuite aux héritiers de Nicolas Ripon.",
 [('nom','temoin','Les propriétaires',"Ripont, les héritiers de Nicolas et la veuve, à la loge de la lande du grand bouquat","Nicolas est sans doute un fils de Louis. Aucun acte ne le dit encore.",[[2045,460,2345,745]]),
  ('total','lieu','La surface',"0 39 51","Moins d'un demi-hectare.",[[3058,460,3182,512]]),
  ('loge','lieu','La maison',"A 438, loge du grand bouquat, loge","« Bouquat » est une autre façon d'écrire Bougnat.",[[2470,522,2920,574]]),
  ('ruine','parent','La fin',"1851, en ruine","",[[2375,520,2432,570],[3555,530,3705,585]])],
 ["{nom|Ripont, les héritiers de Nicolas et la veuve, à la loge de la lande du grand bouquat.}","1853. A 437, de la lande, terre. {total|0 39 51.} {ruine|1851.} {loge|A 438, loge du grand bouquat, loge} : {ruine|en ruine.} 1853. Sol et cour. A 439, jardin."],
 qui='lripon',mots=RP,apports=[LU("Le nom de la loge, ses propriétaires et la mention « en ruine »."),['Probable',"Que ce soit la loge où Louis est mort : c'est la seule qui porte ce nom."]],aide=RAYE,cote='Archives départementales de la Creuse, registre des propriétaires de Saint-Marien, 3 P 1571, folio 111')
def rg(x0,x1,ys,h):return [[x0,y-h,x1,y+h] for y in ys]
page('villeneuve-1861','recensement-1861-villeneuve',F+'dagois/maisons/registres/Recensement-Preveranges-1861-Villeneuve-foyer-Jean-Dagois-6M0009-vue20.jpg',"Le recensement de 1861 : Catherine a 2 ans",[1520,170,2700,790],
 "Jean Dagois, Marie Ripon et sept enfants vivent dans la même maison, à Villeneuve.",
 [('maison','lieu','La maison',"8","Le premier chiffre est la maison, le second le ménage.",[[1575,500,1680,555]]),
  ('jean','epoux','Le père',"Dagois Jean, cultivateur, 47 ans","",rg(1690,2520,[305],25)),
  ('marie','epoux','La mère',"Ripon Marie, sa femme, 40 ans","",rg(1690,2520,[359],25)),
  ('enfants','temoin','Les aînés',"Gilbert, 21 ans, Marie, 18, Louis, 17, Euphrasie, 13, Jean, 11, et Gilbert, 6","Deux frères portent le même prénom, l'aîné et l'avant-dernier.",rg(1690,2520,[413,466,520,573,628,683],24)),
  ('catherine','parent','Catherine',"Dagois Catherine, 2 ans","La future femme de Louis Auvity, et la mère des six frères.",rg(1690,2520,[737],25))],
 ["Maison {maison|8}. {jean|1. Dagois Jean, cultivateur, 47 ans.} {marie|2. Ripon Marie, sa femme, 40 ans.} {enfants|3. Gilbert, leur fils, 21 ans. 4. Marie, leur fille, 18 ans. 5. Louis, 17 ans. 6. Euphrasie, 13 ans. 7. Jean, 11 ans. 8. Gilbert, 6 ans.} {catherine|9. Catherine, 2 ans.}"],
 apports=[LU("Les neuf personnes, leurs âges et le numéro de la maison."),['Pas dit',"Où est cette maison dans le hameau."]],aide="Les traits au milieu de la page sont des cases cochées : garçon, homme marié, fille, femme mariée.")
page('villeneuve-1872','recensement-1872-villeneuve',F+'dagois/maisons/registres/Recensement-Preveranges-1872-Villeneuve-foyer-Jean-Dagois-6M0064-vue14.jpg',"Le recensement de 1872 : un tisserand et trois générations",[1520,665,2740,1185],
 "Onze ans plus tard, Jean est noté tisserand. Une de ses filles vit là avec son mari et leur bébé.",
 [('lieu','lieu','Le hameau',"Villeneuve (suite)","",[[1525,690,1590,1130]]),
  ('jean','epoux','Le père',"Dagois Jean, tisserand, 57 ans","",rg(1690,2490,[760],25)),
  ('marie','epoux','La mère',"Rupon Marie, sa femme, 51 ans","Elle meurt l'année suivante.",rg(1690,2490,[817],25)),
  ('enfants','temoin','Les enfants encore là',"Jean, 22 ans, Gilbert, 17 ans, et Solange, 8 ans","Catherine n'est pas sur la liste. Elle a 12 ou 13 ans.",rg(1690,2490,[875,933,990],25)),
  ('euphrasie','temoin','Le jeune ménage',"Morat Jean, cultivateur, 26 ans, Dagois Euphrasie, sa femme, 23 ans, et Marie, 2 ans","Euphrasie avait 13 ans en 1861.",rg(1690,2490,[1048,1104,1162],25))],
 ["{lieu|Villeneuve (suite).} Maison 11.","{jean|40. Dagois Jean, tisserand, 57 ans.} {marie|41. Rupon Marie, sa femme, 51 ans.} {enfants|42. Dagois Jean, son fils, 22 ans. 43. Dagois Gilbert, 17 ans. 44. Dagois Solange, sa fille, 8 ans.} {euphrasie|45. Morat Jean, cultivateur, 26 ans. 46. Dagois Euphrasie, sa femme, 23 ans. 47. Morat Marie, sa fille, 2 ans.}"],
 apports=[LU("Les huit personnes de la maison."),['Pas dit',"Où est Catherine. Beaucoup d'enfants de cet âge étaient placés dans une ferme."]])
page('villeneuve-1891','recensement-1891-villeneuve',F+'dagois/maisons/registres/Recensement-Preveranges-1891-Villeneuve-Jean-Dagois-77-ans-6M0108-vue21.jpg',"Le recensement de 1891 : Jean, 77 ans, chez son fils",[150,425,1400,895],
 "C'est la dernière trace de Jean Dagois. Il est veuf depuis dix-huit ans.",
 [('lieu','lieu','Le hameau',"Villeneuve","",[[155,610,210,885]]),
  ('gilbert','temoin','Le fils',"Dagois Gilbert, 36 ans, cultivateur, chef","C'est le plus jeune des deux Gilbert : il avait 6 ans en 1861.",rg(330,1215,[478],25)),
  ('famille','temoin','Sa famille',"Gerboulon Anne, sa femme, 36 ans, Marie, 10 ans, Julie et Marguerite, 5 ans, Auguste, 8 ans","Julie et Marguerite ont le même âge : sans doute des jumelles.",rg(330,1215,[532,583,636,688,740],24)),
  ('jean','epoux','Jean',"Dagois Jean, 77 ans, cultivateur, son père","",rg(330,1215,[794],25)),
  ('domestique','temoin','La domestique',"Gerboulon Marie, 31 ans","Le même nom que la femme de Gilbert.",rg(330,1215,[846],24))],
 ["{lieu|Villeneuve.} Maison 13.","{gilbert|62. Dagois Gilbert, 36, cultivateur, chef.} {famille|63. Gerboulon Anne, 36, sa femme. 64. Dagois Marie, 10, sa fille. 65. Dagois Julie, 5. 66. Dagois Marguerite, 5. 67. Dagois Auguste, 8, son fils.} {jean|68. Dagois Jean, 77, cultivateur, son père.} {domestique|69. Gerboulon Marie, 31, sa domestique.}"],
 mots=MR,apports=[LU("Les huit personnes de la maison et leur parenté."),['Lecture incertaine',"Le nom Gerboulon."],['À trouver',"L'acte de décès de Jean, après 1891."]])
# Geoffroy, Demaison, Berthomier
page('geoffroy-1045','cadastre-geoffroy-registre',F+'geoffroy/maisons/registres/Registre-proprietaires-Clugnat-Charles-Geoffroy-3P1646-vue228.jpg',"Le compte de Charles Geoffroy",[1960,140,3680,2230],
 "Charles commence en 1846 avec les parts de terres de son grand-père. La maison arrive douze ans plus tard.",
 [('nom','parent','Le propriétaire',"Geoffroy Charles, à La Faye-Chapon","Il est maçon. Il a 32 ans quand son compte s'ouvre.",[[2255,170,2830,250]]),
  ('m1198','lieu','Sa maison',"1858, E 1198, Faye-Chapon, maison","Achetée ou reçue en 1858. Le registre ne dit pas comment.",[b(1975,1628,3580,1610,32)]),
  ('m1175','lieu','La part des Demaison',"1868, E 1175, à La Faye-Chapon, maison","Elle vient du folio 316, celui des parents de sa femme.",[b(1975,1850,3580,1830,32)]),
  ('sol','temoin','Le sol',"E 1175, sol, 1868, 1886","La part de maison quitte son compte en 1886.",[b(1975,1910,3580,1890,28)])],
 ["Folio 1045. {nom|Geoffroy Charles, à La Faye-Chapon.}","1846 : des parts de prés, de terres et de grange, venues des folios 389 et 527.","{m1198|1858. E 1198, Faye-Chapon, maison.} {m1175|1868. E 1175, à La Faye-Chapon, maison, venue du folio 316.} {sol|1868-1886. E 1175, à La Faye-Chapon, sol.}"],
 qui='cgeoffroy',mots=RP+MC,apports=[LU("Les deux maisons, les années et les folios d'où elles viennent."),['Pas dit',"S'il a acheté la première maison ou s'il en a hérité."]],aide=RAYE)
page('demaison-316','cadastre-demaison-registre',F+'geoffroy/maisons/registres/Registre-proprietaires-Clugnat-Charles-Demaison-3P1645-vue165.jpg',"Un quart de maison pour les Demaison",[190,150,1960,1470],
 "Charles Demaison ne possède pas toute sa maison, mais un quart. Ses enfants Étienne et Jeanne lui succèdent.",
 [('charles','parent','Le père',"Desmaison Charles, à La Faye-Chapon","Le père de Jeanne, la femme de Charles Geoffroy.",[[540,205,1330,258]]),
  ('enfants','epoux','Les enfants',"Desmaison Étienne et Jeanne, épouse Geoffroy, à La Faye-Chapon (1868)","Charles est mort en 1839. Le registre change de nom presque trente ans après.",[[530,264,1760,358]]),
  ('total','lieu','La surface',"3 16 78","Un peu plus de 3 hectares.",[[1140,640,1290,695]]),
  ('maison','lieu','La maison',"E 1175, un quart, maison","À droite, le folio 1045 : celui de Charles Geoffroy.",[b(270,1348,1940,1342,30)])],
 ["Folio 316. {charles|Desmaison Charles, à La Faye-Chapon.} {enfants|Desmaison Étienne et Jeanne, épouse Geoffroy, à La Faye-Chapon (1868).}","{total|3 16 78.} (…) E 1174, à La Faye-Chapon, 1/2, jardin. {maison|1869. E 1175, 1/4, maison, porté aux folios 1309 et 1045.}"],
 qui='chdemaison jdemaison',mots=RP+MC,apports=[LU("Les noms, la part d'un quart et la surface."),['Lu ailleurs',"La moitié de la maison est à Jean Demaison, folio 317, la page d'en face. Le dernier quart est à Jean Desnoyer."]],aide=RAYE,cote='Archives départementales de la Creuse, registre des propriétaires de Clugnat, 3 P 1645, folio 316')
page('geoffroy-222','cadastre-geoffroy-maisons',F+'geoffroy/maisons/registres/Registre-maisons-Clugnat-maison-Geoffroy-case222-3P1644-vue70.jpg',"Les deux maisons de Charles, comptées par leurs fenêtres",[2060,1560,3740,2160],
 "En 1882, les maisons ont leur propre registre. On y note le nombre de portes et de fenêtres, qui servent à calculer un impôt.",
 [('nom','parent','Le propriétaire',"Geoffroy Charles, à La Faye-Chapon","Il est mort en 1880. Le registre porte encore son nom.",[[2270,1615,3205,1712]]),
  ('fille','temoin','Après lui',"Turquet Antoine, veuve née Geoffroy, au Mas (Roches), 1898","Une femme née Geoffroy : sans doute une fille de Charles.",[[2185,1716,3690,1795]]),
  ('m1175','lieu','La première',"E 1175, La Faye-Chapon, maison, une ouverture, 1882-1886","",[[2100,1968,3650,2034]]),
  ('m1198','lieu','La seconde',"E 1198, maison, deux ouvertures","Une porte et une fenêtre, c'est tout. L'autre n'avait que la porte.",[[2100,2038,3650,2105]])],
 ["Case 222. {nom|M. Geoffroy Charles, à La Faye-Chapon.} {fille|M. Turquet Antoine, veuve née Geoffroy, au Mas (Roches), 1898.}","{m1175|1. E 1175, La Faye-Chapon, maison, 1882, 1886, 1 ouverture.} {m1198|2. E 1198, id., maison, 1882, 2 ouvertures.}"],
 mots=[['Ouvertures',"Les portes et les fenêtres. Un impôt en dépendait jusqu'en 1926."]],apports=[LU("Les deux maisons et leurs ouvertures."),['Lecture incertaine',"Le nom Turquet."]])
page('berthomier-76','cadastre-clement-berthomier',F+'geoffroy/maisons/registres/Registre-proprietaires-Clugnat-Clement-Berthomier-f76-3P1645-vue44.jpg',"Clément Berthomier, aux Courtiaux",[200,150,1960,1620],
 "Clément est maçon. Il possède plus de 8 hectares et une maison.",
 [('nom','parent','Le propriétaire',"Barthonier Clément, aux Courtioux","Le nom de famille change d'une page à l'autre : Barthonier, Berthonier, Berthomier.",[[560,155,1330,240]]),
  ('total','lieu','La surface',"8 21 55","8 hectares et 21 ares.",[[1150,590,1290,645]]),
  ('maison','lieu','La maison',"E 388, aux Courtioux, maison","À droite, le folio 1059 : celui de son fils Sébastien.",[[430,1428,1820,1488]])],
 ["Folio 76. {nom|Barthonier Clément, aux Courtioux.}","D 634, pré Clavaud, pré. {total|8 21 55.} (…) {maison|E 388, aux Courtioux, maison, porté au folio 1059.}"],
 mots=RP,apports=[LU("Le nom, la maison et la surface."),['Lu ailleurs',"Le folio 1059 est bien celui de Sébastien."]],aide=RAYE)
page('berthomier-1059','cadastre-sebastien-berthomier',F+'geoffroy/maisons/registres/Registre-proprietaires-Clugnat-Sebastien-Berthomier-3P1646-vue235.jpg',"Sébastien reçoit la maison, puis la vend",[1960,180,3700,1250],
 "Le fils de Clément garde la maison neuf ans. Elle part en 1856.",
 [('nom','parent','Le propriétaire',"Barthonnier Sébastien, au Courtioux","",[[2270,215,3150,315]]),
  ('arrivee','temoin','L\'arrivée',"1847, tiré du folio 76","Tout vient du compte de son père, Clément.",[[1960,630,2020,690],[3352,625,3430,690]]),
  ('maison','lieu','La maison',"E 388, au Courtioux, maison, 1856","Elle passe au folio 963, chez un autre propriétaire. La cour et le jardin partent la même année.",[[1985,1022,3620,1082]])],
 ["Folio 1059. {nom|Barthonnier Sébastien, au Courtioux.}","{arrivee|1847, tiré du folio 76.} D 635, pré Clavaud, bois taillis. (…) {maison|1856. E 388, au Courtioux, maison, porté au folio 963.} 1856. Sol, grange, cour. 1856. E 389, jardin."],
 qui='sberth',mots=RP+MC,apports=[LU("Les années, la maison et les folios d'avant et d'après.")],aide=RAYE)
page('berthomier-79','cadastre-berthomier-pere',F+'geoffroy/maisons/registres/Registre-proprietaires-Clugnat-Antoine-et-Jean-pere-Berthomier-f78-79-3P1645-vue45.jpg',"Jean Berthomier père, 11 hectares",[1960,170,3700,1810],
 "Le père de Clément et de Jean est le plus riche des trois. Tout son compte est barré d'un grand trait en 1843.",
 [('nom','parent','Le propriétaire',"Barthonier Jean, père, au Courtioux","",[[2290,195,3060,268]]),
  ('total','lieu','La surface',"11 23 21","",[[2885,612,3045,668]]),
  ('maison','lieu','La maison',"E 282, maison","Elle passe au folio 78, celui d'Antoine Berthomier, sur la page d'en face.",[[2060,1640,3660,1698]]),
  ('annee','temoin','La fin',"1843","L'année où ses biens sont partagés dans le registre.",[[2058,620,2118,680]])],
 ["Folio 79. {nom|Barthonier Jean, père, au Courtioux.}","{annee|1843.} D 632, pré Clavaud, pâture. {total|11 23 21.} (…) E 281, au Courtioux, jardin. {maison|E 282, maison, porté au folio 78.} E 282, sol, écurie et cour."],
 qui='jberth0',mots=RP+MC,apports=[LU("Le nom, la maison, la surface et l'année du partage."),['Pas dit',"Si Jean est mort en 1843, ou s'il a donné ses biens de son vivant."]],cote='Archives départementales de la Creuse, registre des propriétaires de Clugnat, 3 P 1645, folio 79')
page('berthomier-81','cadastre-jean-berthomier-fils',F+'geoffroy/maisons/registres/Registre-proprietaires-Clugnat-Jean-fils-Berthomier-f81-3P1645-vue46.jpg',"Jean Berthomier fils, la maison démolie",[1950,130,3700,1290],
 "C'est la maison où Léonarde a très probablement grandi. Le registre note sa disparition d'un seul mot.",
 [('nom','parent','Le propriétaire',"Barthonier Jean, fils, au Courtioux, à Fleurat","« Au Courtioux » est barré et remplacé par « à Fleurat », sans doute la commune de ce nom, dans la Creuse. Jean a donc quitté le hameau.",[[2260,140,3180,222]]),
  ('maison','lieu','La maison',"1879, E 277, au Courtioux, maison, démolie","",[[2030,1035,3680,1092]])],
 ["Folio 81. {nom|Barthonier Jean, fils, au Courtioux, à Fleurat.}","(…) E 268, la Chènevière. {maison|1879. E 277, au Courtioux, maison, démolie.} 1893. E 277, sol et cour. E 284, jardin."],
 qui='jberth94',mots=RP+MC,apports=[LU("Le nom, le départ et la maison démolie."),['Très probable',"Que Léonarde y ait grandi : c'est la maison de son père."]],aide=RAYE)
# Jannot, Thomas, Darquet, Aussanaire
page('thomas-270','cadastre-thomas-registre',F+'jannot/maisons/registres/Registre-proprietaires-Nouzerines-heritiers-Antoine-Thomas-f270-3P1566-vue148.jpg',"Deux maisons pour les héritiers d'Antoine Thomas",[240,380,1960,1720],
 "Le compte est au nom de tous les enfants ensemble. En 1850, il est vidé d'un coup.",
 [('nom','parent','Les propriétaires',"Thomas, les héritiers d'Antoine, à la Chinaud","Marie Thomas, la femme d'Étienne Jannot, est une des filles d'Antoine.",[[270,395,550,610]]),
  ('total','lieu','La surface',"14 76 42","Presque 15 hectares.",[[1318,430,1450,482]]),
  ('m425','lieu','La première maison',"1850, C 425, à la Chinaud, maison","Elle va au folio 360, chez Barthélemy Thomas.",[[595,1418,1960,1476]]),
  ('m426','lieu','La seconde',"1850, C 426, maison","Elle va au folio 405, chez Jean Baptiste Thomas.",[[595,1542,1960,1598]])],
 ["{nom|Thomas, les héritiers d'Antoine, à la Chinaud.}","1849. B 332, Grand Pré, pré. {total|14 76 42.} (…) {m425|1850. C 425, à la Chinaud, maison, porté au folio 360.} Sol, étable, cour. {m426|1850. C 426, maison, porté au folio 405.} Sol et cour."],
 mots=RP+MC,apports=[LU("Les deux maisons et le partage de 1850."),['Pas dit',"Laquelle des deux Marie habitait avant son mariage."]],aide=RAYE)
page('darquet-56','cadastre-darquet-registre',F+'jannot/maisons/registres/Registre-proprietaires-Nouzerines-Nicolas-Darquet-f56-3P1566-vue41.jpg',"Nicolas Darquet, le plus grand domaine",[230,385,1960,860],
 "La liste de ses terres remplit la page. Le total dépasse 48 hectares.",
 [('nom','parent','Le propriétaire',"Darquet Nicolas, à La Faye","Le père d'Élisabeth.",[[250,395,535,570]]),
  ('jean','temoin','Après lui',"Jean, à La Faye, 1835","Sans doute un fils de Nicolas. Il reprend le compte en 1835.",[[255,580,535,735]]),
  ('grange','lieu','La grange',"D 643, à La Faye, grange, étable, cour","",[[705,585,1310,640]]),
  ('maison','lieu','La maison',"D 665, à La Faye, maison","",[[705,755,1310,812]]),
  ('total','lieu','La surface',"48 02 42","Le total est refait à chaque achat ou vente. C'est ici le plus élevé.",[[1318,808,1448,858]])],
 ["{nom|Darquet Nicolas, à La Faye.} {jean|Jean, à La Faye, 1835.}","D 552, pré du moulin, pré. D 641, ouche de la grange, pâture. D 642, terre. {grange|D 643, à La Faye, grange, étable, cour.} D 650, le bois Paris, châtaigneraie. D 656, la plante. {maison|D 665, à La Faye, maison.} {total|48 02 42.}"],
 mots=[['Ouche',"Un bon terrain clos, près de la maison."]]+RP,apports=[LU("Les noms, la maison, la grange et les surfaces."),['Probable',"Que Jean soit le fils de Nicolas."]],aide=RAYE)
page('aussanaire-25','cadastre-aussanaire-registre',F+'jannot/maisons/registres/Registre-proprietaires-Betete-Silvain-Aussanaire-f25-3P1632-vue16.jpg',"Silvain Aussanaire, deux maisons aux Bracons",[1580,250,3190,930],
 "Silvain est mort en 1850. Son compte reste ouvert jusqu'au partage de 1866.",
 [('nom','parent','Le propriétaire',"Aussonnaire Silvain, aux Bracons","",[[1645,290,1890,455]]),
  ('total','lieu','La surface',"7 86 95","Presque 8 hectares.",[[2555,295,2685,345]]),
  ('m678','lieu','La première maison',"1866, B 678, les Bracons, maison","Elle est coupée en deux : folios 650 et 658. Le folio 658 est celui d'Anne.",[[1935,752,3170,805]]),
  ('m679','lieu','La seconde',"1866, B 679, maison","Elle va au folio 659, chez l'autre Anne.",[[1935,862,3170,912]])],
 ["{nom|Aussonnaire Silvain, aux Bracons.}","1866. B 174, de la Gane du pont, pré. {total|7 86 95.} (…) {m678|1866. B 678, les Bracons, maison, porté aux folios 650 et 658.} Sol, écurie et cour. {m679|1866. B 679, maison, porté au folio 659.}"],
 mots=RP+MC,apports=[LU("Les deux maisons, la surface et les folios des héritiers.")],aide=RAYE)
page('aussanaire-658','cadastre-aussanaire-partage-2',F+'jannot/maisons/registres/Registre-proprietaires-Betete-partage-Aussanaire-1866-3P1633-vue127.jpg',"Deux sœurs, le même prénom, deux parts",[130,270,3190,730],
 "En 1866, les deux Anne reçoivent chacune une part de maison. Le registre les distingue par leur mari.",
 [('anne','parent','La femme de Barthélemy',"Jannot Barthélemy, époux Aussonnaire Anne, au Bois-Chevron (Nouzerines)","L'ancêtre de Camille. Elle vit déjà chez les Jannot.",[[138,310,385,570]]),
  ('part','lieu','Sa part',"1 79 05","Un peu moins de 2 hectares.",[[1078,322,1200,368]]),
  ('m678','lieu','Sa moitié de maison',"1866, 1867, B 678 en partie, les Bracons, maison","Elle entre en 1866 et sort en 1867, vers le folio 650. C'est celui de sa sœur Élisabeth.",[[385,412,1590,460]]),
  ('autre','temoin','L\'autre Anne',"Lorcerie Henri, époux Aussonnaire Anne, aux Bracons","Elle reste au hameau.",[[1690,295,1900,570]]),
  ('m679','lieu','Sa maison',"B 679, les Bracons, maison","",[[1905,512,3170,565]])],
 ["Folio 658. {anne|Jannot Barthélemy, époux Aussonnaire Anne, au Bois-Chevron (Nouzerines).} 1866, 1867. B 249, le bois, châtaigneraie. {part|1 79 05.} B 261, la chaume, terre. {m678|1866, 1867. B 678 en partie, les Bracons, maison, tiré du folio 25, porté au folio 650.}","Folio 659. {autre|Lorcerie Henri, époux Aussonnaire Anne, aux Bracons.} 1866. B 174, de la Gane du pont, pré. (…) {m679|1866. B 679, les Bracons, maison.}"],
 qui='bjannot aussanaire',mots=RP+MC,apports=[LU("Les deux maris, les parts et les années."),['Déduit',"Anne cède sa moitié de maison à sa sœur Élisabeth : le folio 650 est à son nom."]],aide=RAYE)
# Guillot, Desjobert, Mazurier, Rapinat
page('guillot-177','cadastre-louis-guillot',F+'guillot/maisons/registres/Registre-proprietaires-Saint-Dizier-Louis-Guillot-f177-3P1668-vue104.jpg',"Louis Guillot, du Theil à Puy-Maury",[1980,170,3630,1320],
 "Une même page raconte un déménagement. « Au Teil » est écrit d'abord, « Puymaury » est ajouté ensuite.",
 [('nom','parent','Le propriétaire',"Guillot Louis, au Teil, Puymaury","",[[2280,196,3090,272]]),
  ('pierre','epoux','Après lui',"Pierre","Son fils, le père d'Anne Guillot.",[[2560,274,2725,318]]),
  ('total','lieu','La surface',"6 66 97","",[[2855,575,2995,628]]),
  ('theil','lieu','La maison du Theil',"1841, A 204, le Teil, maison et cour","Elle change de propriétaire en 1841.",[[2060,565,3600,628]]),
  ('ecurie','lieu','Le bâtiment de Puy-Maury',"B 90, Puy maury, écurie","Le mot « écurie » est écrit par-dessus un autre mot. En bas à gauche, l'année 1885.",[[2070,1200,2760,1262]])],
 ["Folio 177. {nom|Guillot Louis, au Teil, Puymaury.} {pierre|Pierre.}","{theil|1841. A 204, le Teil, maison et cour, porté au folio 29.} {total|6 66 97.} Sol. A 207, grange et écurie. A 230, le jardin. (…) 1885. B 80, le jardin, porté au folio 125. {ecurie|B 90, Puy maury, écurie.}"],
 mots=RP+MC,apports=[LU("Les deux lieux, la maison du Theil et l'année 1841."),['Déduit',"Pierre est le fils de Louis d'après son acte de mariage."]],aide=RAYE)
page('maldant-250','cadastre-jeanne-maldant',F+'guillot/maisons/registres/Registre-proprietaires-Saint-Dizier-Jeanne-Maldant-veuve-Desjobert-f250-3P1668-vue141.jpg',"La maison de Jeanne Maldant",[170,170,1970,1030],
 "Une veuve propriétaire : la grand-mère maternelle de Pierre Guillot.",
 [('nom','parent','La propriétaire',"Maldant Jeanne, veuve Desjobert, au Puy Maury","Son mari Silvain est mort en 1824.",[[630,195,1750,265]]),
  ('total','lieu','La surface',"3 18 81","Un peu plus de 3 hectares.",[[1215,582,1350,628]]),
  ('maison','lieu','La maison',"1850, B 88, Puy Maury, maison","Elle va au folio 416, chez Jean Coulandon.",[[480,692,1960,740]]),
  ('petit','epoux','Pour son petit-fils',"177","Trois terres vont au folio 177, celui des Guillot.",[[1808,645,1892,692],[1808,900,1892,947],[1808,955,1892,1002]])],
 ["Folio 250. {nom|Maldant Jeanne, veuve Desjobert, au Puy Maury.}","1848. B 30, pâture. {total|3 18 81.} 1850. B 45, bois taillis, porté au folio {petit|177}. {maison|1850. B 88, Puy Maury, maison, porté au folio 416.} (…) 1850. B 194, pâture, et B 216, terre, portés au folio {petit|177}."],
 qui='jmaldant',mots=RP+MC,apports=[LU("Le nom, la maison et la surface."),['Lecture incertaine',"Les deux derniers chiffres de la surface."],['Déduit',"Le partage de 1850 suit sans doute sa mort. L'acte reste à trouver."]],aide=RAYE+" L'autre nom, sous le sien, est celui d'un propriétaire venu plus tard.")
page('mazurier-260','cadastre-mazurier-registre',F+'guillot/maisons/registres/Registre-proprietaires-Saint-Dizier-Anne-et-Marie-Mazurier-f260-3P1668-vue146.jpg',"Tout ce que possèdent Anne et Marie Mazurier",[365,170,1960,850],
 "Cinq lignes suffisent : un pré, un jardin, un champ de chanvre et une maison.",
 [('nom','parent','Les propriétaires',"Mazurier Anne et Marie, au Puy Maury","Marie est la mère de la femme de Pierre Guillot. Anne est soit sa fille, soit sa sœur, morte en 1851.",[[700,215,1650,300]]),
  ('total','lieu','La surface',"0 09 61","Moins de 10 ares, soit à peine 1 000 mètres carrés.",[[1245,580,1390,632]]),
  ('maison','lieu','La maison',"1882, B 106, Puy Maury, maison, écurie et cour","En 1882, les maisons passent dans un registre à part, case 129.",[[490,732,1955,785]])],
 ["Folio 260. {nom|Mazurier Anne et Marie, au Puy Maury.}","1885. B 103, pré. {total|0 09 61.} B 104, jardin. B 105, chènevière. {maison|1882. B 106, Puy Maury, maison, écurie et cour.} 1885. Sol."],
 mots=[['Chènevière',"Un champ de chanvre, pour faire de la toile."]]+RP,apports=[LU("Les deux prénoms et les cinq lignes."),['Pas établi',"Si Anne est la fille ou la sœur de Marie. Les deux s'appelaient Anne."]],aide=RAYE)
page('mazurier-129','cadastre-mazurier-maison',F+'guillot/maisons/registres/Registre-maisons-Saint-Dizier-Mazurier-case129-3P1667-vue41.jpg',"Une maison, une seule ouverture",[1960,505,3760,1040],
 "Une porte, et pas de fenêtre comptée. La maison disparaît en 1885.",
 [('nom','parent','Les propriétaires',"Mazurier Anne et Marie, au Puy Maury","Marie avait une fille et une sœur appelées Anne. Les deux étaient mortes en 1882 : le registre n'a pas suivi.",[[2105,530,3400,665]]),
  ('maison','lieu','La maison',"B 106, Puy Maury, maison","",[[2065,890,2700,962]]),
  ('fin','temoin','La fin',"Démolition, 1882, 1885","1882 est l'ouverture du registre, 1885 l'année où la maison est rayée.",[[3130,880,3420,935]]),
  ('ouverture','lieu','Les ouvertures',"1","",[[3500,880,3620,935]])],
 ["Case 129. {nom|M. Mazurier Anne et Marie, au Puy Maury.}","{maison|1. B 106, Puy Maury, maison.} {fin|Démolition, 1882, 1885.} {ouverture|1 ouverture.}"],
 mots=[['Ouvertures',"Les portes et les fenêtres. Un impôt en dépendait jusqu'en 1926."]],apports=[LU("Les noms, l'ouverture unique et la démolition.")])
D8,(g1,g2)=(lambda r:(r[0],r[1:]))(montage('Registre-Desjobert-Rapinat.jpg',[(F+'guillot/maisons/registres/Registre-proprietaires-Saint-Dizier-Jean-Desjobert-f125-3P1668-vue78.jpg',(2010,180,3700,760)),(F+'guillot/maisons/registres/Registre-proprietaires-Saint-Dizier-Jean-Desjobert-f125-3P1668-vue78.jpg',(2010,1400,3700,1850))]))
page('rapinat-125','cadastre-desjobert-rapinat',D8,"1885 : Jean Rapinat devient propriétaire",[0,0,1690,1044],
 "Jean Rapinat reprend un compte ouvert par un Desjobert. Il y ajoute ce qui venait des Guillot, la famille de sa femme.",
 [('avant','temoin','Avant lui',"Desjobert Jean, au Puy Maury","Un Desjobert du même hameau. Sa parenté avec Jeanne n'est pas établie.",[g1(2290,240,3130,235,42)]),
  ('jean','parent','Jean Rapinat',"1885, Rapinat Jean, au Puy Maury","Le mari d'Anne Guillot. Ils sont mariés depuis sept ans.",[g1(2290,302,3190,302,32)]),
  ('m89','lieu','Un bâtiment',"B 89, Puy Maury, maison","Il est classé ensuite comme atelier.",[g1(2015,658,3600,652,26)]),
  ('ecurie','lieu','L\'écurie des Guillot',"1885, B 90, à Puy Maury, sol, écurie","",[g2(2015,1510,3560,1505,24)]),
  ('venu','epoux','D\'où ça vient',"177","Huit parcelles viennent du folio 177, celui de Louis et de Pierre Guillot.",[g2(3375,1630,3450,1630,210)])],
 ["Folio 125. {avant|Desjobert Jean, au Puy Maury.} {jean|1885. Rapinat Jean, au Puy Maury.} {m89|B 89, Puy Maury, maison.}","1885. B 80, jardin. {ecurie|B 90, à Puy Maury, sol, écurie.} B 195, pré. B 74, chènevière. B 194, pâture. B 184, pré. B 79, jardin. B 185, chènevière. {venu|Tirés du folio 177.}"],
 mots=RP+MC,apports=[LU("Le changement de nom en 1885 et les parcelles des Guillot."),['Pas prouvé',"Que la famille ait habité l'un de ces bâtiments."]],aide="Deux morceaux de la même page sont mis bout à bout : le haut, puis les lignes de 1885. La page entière est dans « Actes ».")
page('rapinat-65','cadastre-rapinat-puy-maury',F+'guillot/maisons/registres/Registre-maisons-Saint-Dizier-Jean-Rapinat-case65-3P1667-vue25.jpg',"La case de Jean Rapinat : maison ou atelier ?",[1960,560,3760,1070],
 "Le registre dit d'abord « maison ». Le mot est barré et remplacé par « atelier ».",
 [('avant','temoin','Avant lui',"Desjobert Jean, au Puy Maury","",[[2100,565,3100,642]]),
  ('jean','parent','Jean Rapinat',"Rapinat Jean, à Puy Maury (substitution pour 1885)","Il remplace Jean Desjobert à partir de 1885.",[[2100,645,3570,720]]),
  ('batiment','lieu','Le bâtiment',"B 89, Puy Maury","",[[2055,895,2530,975]]),
  ('atelier','temoin','La correction',"Maison, corrigé en atelier","Jean est maçon. C'est pour cela qu'on ne peut pas dire que la famille vivait là.",[[2535,870,2700,960]])],
 ["Case 65. {avant|M. Desjobert Jean, au Puy Maury.} {jean|M. Rapinat Jean, à Puy Maury (substitution pour 1885).}","{batiment|1. B 89, Puy Maury,} {atelier|maison, corrigé en atelier.} 1882."],
 mots=[['Substitution',"Le remplacement d'un propriétaire par un autre."]],apports=[LU("Les noms, l'année et la correction."),['Pas dit',"Quand le mot « atelier » a été ajouté."]])
# Aimé
A46,(g1,g2)=(lambda r:(r[0],r[1:]))(montage('Recensement-1846-Aime.jpg',[(F+'aime/maisons/registres/Recensement-Saint-Genest-Lachamp-1846-Magnanoux-foyer-Aime-vue4.jpg',(230,1060,2200,1180)),(F+'aime/maisons/registres/Recensement-Saint-Genest-Lachamp-1846-Magnanoux-foyer-Aime-vue4.jpg',(230,2175,2200,2632))]))
page('magnanoux-1846','recensement-1846-saint-genest',A46,"Le recensement de 1846 : la ferme de Magnanoux",[0,0,1970,591],
 "Trois Aimé et trois domestiques sous le même toit, dans la troisième maison du hameau.",
 [('lieu','lieu','Le hameau',"Magnanoux","Aujourd'hui Manianoux.",[g1(260,1110,560,1110,28)]),
  ('pere','parent','Le grand-père',"Aimé J. Pierre, cultivateur, 63 ans","",[g2(735,2215,1830,2212,34)]),
  ('pierre','epoux','Le fils',"Aimé Pierre, fils, 32 ans","Il s'appelle Jean Pierre comme son père. La liste dit Pierre pour ne pas les confondre.",[g2(735,2293,1830,2286,34)]),
  ('jeanne','epoux','La belle-fille',"Chambon Jeanne, sa femme, 30 ans","Jeanne Chambonnet, en entier. Ils sont mariés depuis cinq ans.",[g2(735,2370,1830,2362,34)]),
  ('domestiques','temoin','Les domestiques',"Mounier Régis, 21 ans, Célérien Marie, 38 ans, et Volange Marie, 21 ans","",[g2(735,2445,1830,2436,32),g2(735,2518,1830,2510,32),g2(735,2590,1830,2582,32)])],
 ["{lieu|Magnanoux.} Maison 3.","{pere|16. Aimé J. Pierre, cultivateur, 63 ans.} {pierre|17. Aimé Pierre, fils, 32 ans.} {jeanne|18. Chambon Jeanne, sa femme, 30 ans.} {domestiques|19. Mounier Régis, domestique, 21 ans. 20. Célérien Marie, domestique, 38 ans. 21. Volange Marie, domestique, 21 ans.}"],
 apports=[LU("Les six personnes et leurs âges."),['Lecture incertaine',"Les noms des trois domestiques."]],aide="Deux morceaux de la même page sont mis bout à bout : le nom du hameau, puis la maison des Aimé. La page entière est dans « Actes ».")
page('combe-1861','recensement-1861-saint-genest',F+'aime/maisons/registres/Recensement-Saint-Genest-Lachamp-1861-Combe-de-Mars-Pierre-Aime-vue24.jpg',"Le recensement de 1861 : les Aimé à Combe de Mars",[230,2540,2250,3060],
 "La famille a changé de lieu. Henri a 6 ans, trois frères et sœur, et plus aucun domestique.",
 [('lieu','lieu','Le lieu',"Combe de Mars, maison 134","",[[270,2585,520,2655]]),
  ('pierre','epoux','Le père',"Aimé Pierre, propriétaire cultivateur, 47 ans","Il meurt trois ans plus tard.",[b(610,2592,1790,2585,33)]),
  ('jeanne','epoux','La mère',"Chambon Jeanne, sa femme, 45 ans","",[b(610,2670,1790,2660,33)]),
  ('freres','temoin','Les frères et la sœur',"Jean Louis Joseph, leur fils aîné, 11 ans, Jean Pierre, leur troisième fils, 3 ans, et Philomène, leur fille, 14 ans","L'aînée des quatre est écrite en dernier. Aucun autre papier lu ne parle d'elle.",[b(610,2748,1790,2738,33),b(610,2908,1790,2898,33),b(610,2985,1790,2975,33)]),
  ('henri','parent','Henri',"Aimé Henri, leur fils cadet, 6 ans","Le père de Julie. Il vivra là jusqu'à sa mort, en 1916.",[b(610,2828,1790,2818,33)])],
 ["{lieu|Combe de Mars, maison 134.}","{pierre|25. Aimé Pierre, propriétaire cultivateur, 47 ans.} {jeanne|26. Chambon Jeanne, sa femme, 45 ans.} {freres|27. Aimé Jean Louis Joseph, leur fils aîné, 11 ans.} {henri|28. Aimé Henri, leur fils cadet, 6 ans.} {freres|29. Aimé Jean Pierre, leur 3e fils, 3 ans. 30. Aimé Philomène, leur fille, 14 ans.}"],
 apports=[LU("Les six personnes et le mot « propriétaire »."),['Pas dit',"Ce que Philomène est devenue."]])
page('combe-1876','recensement-1876-saint-genest',F+'aime/maisons/registres/Recensement-Saint-Genest-Lachamp-1876-Combe-de-Mars-fermier-Ambert-vue21.jpg',"Le recensement de 1876 : un fermier dans la maison",[200,2130,2230,2465],
 "Jean Pierre est mort depuis douze ans. La famille n'est plus là, et d'autres font tourner la ferme.",
 [('lieu','lieu','Le lieu',"Combe de Mars, maison 124","",[[295,2170,560,2250]]),
  ('fermier','temoin','Le fermier',"Ambert Auguste, fermier cultivateur, 30 ans","« Fermier » veut dire qu'il paie un loyer. La maison reste donc à quelqu'un d'autre.",[b(610,2190,1770,2184,32)]),
  ('famille','temoin','Sa famille',"Sa femme et leurs enfants Auguste et Mélanie, 2 ans","Le nom de la femme est trop pâle pour être lu.",[b(610,2268,1770,2260,32),b(610,2345,1770,2338,32),b(610,2425,1770,2418,30)])],
 ["{lieu|Combe de Mars, maison 124.}","{fermier|623. Ambert Auguste, fermier cultivateur, 30 ans.} {famille|624. (…), épouse Ambert, ménagère. 625. Ambert Auguste, leur fils. 626. Ambert Mélanie, leur fille, 2 ans.}"],
 apports=[LU("Le mot « fermier » et le nom Ambert."),['Déduit',"La maison est toujours aux Aimé : ils y reviennent en 1881, et Henri y est propriétaire."]])
page('combe-1881','recensement-1881-saint-genest',F+'aime/maisons/registres/Recensement-Saint-Genest-Lachamp-1881-Combe-de-Mars-Henri-Aime-vue25.jpg',"Le recensement de 1881 : Henri est de retour, avec deux erreurs",[180,1495,2080,1865],
 "Henri est marié depuis quatre ans. Celui qui tient la liste se trompe sur sa femme, et sans doute sur les enfants.",
 [('lieu','lieu','Le lieu',"Combe de Mars, maison 161","",[[290,1525,430,1850]]),
  ('henri','epoux','Henri',"Aimé Henri, 28 ans, propriétaire cultivateur, chef","Il a en réalité 25 ou 26 ans.",[b(520,1570,1760,1562,34)]),
  ('femme','epoux','Sa femme',"Chambaud Marie, 24 ans, sa femme","C'est Julie Monteil. Le nom ressemble à celui de sa belle-mère, Chambonnet.",[b(520,1650,1760,1645,34)]),
  ('fils','temoin','Le fils',"Aimé Henri, 3 ans, leur fils","Henri Victor est né en 1881 : ce serait plutôt lui, le bébé.",[b(520,1732,1760,1724,34)]),
  ('julie','parent','Julie',"Aimé Julie, 5 mois, leur fille","Elle est née en mai 1878 et a donc presque 3 ans. Les deux âges ont sans doute été inversés.",[b(520,1812,1760,1804,34)])],
 ["{lieu|Combe de Mars, maison 161.}","{henri|759. Aimé Henri, 28 ans, propriétaire cultivateur, chef.} {femme|760. Chambaud Marie, 24 ans, sa femme.} {fils|761. Aimé Henri, 3 ans, leur fils.} {julie|762. Aimé Julie, 5 mois, leur fille.}"],
 mots=MR,apports=[LU("Les quatre personnes et le mot « propriétaire »."),['Erreur probable',"Le nom de la femme et les âges des deux enfants."]])
page('combe-1891','recensement-1891-saint-genest',F+'aime/maisons/registres/Recensement-Saint-Genest-Lachamp-1891-Combe-de-Mars-Henri-Aime-vue33.jpg',"Le recensement de 1891 : quatre enfants",[90,995,2070,1490],
 "Cette fois, tout est juste, sauf l'orthographe du nom à la première ligne : « Aymé ».",
 [('henri','epoux','Henri',"Aymé Henri, 38 ans, cultivateur, chef","",[b(590,1045,1850,1035,35)]),
  ('femme','epoux','Julie Monteil',"Monteil Julie, 36 ans, ménagère, femme","",[b(590,1125,1850,1115,34)]),
  ('julie','parent','Julie',"Aimé Julie, 12 ans, fille","Elle se marie sept ans plus tard avec Marius Volle.",[b(590,1205,1850,1195,34)]),
  ('autres','temoin','Les trois autres',"Henri, 10 ans, Marie, 7 ans, et Émile, 4 ans","",[b(590,1285,1850,1275,34),b(590,1362,1850,1352,34),b(590,1442,1850,1432,33)])],
 ["{henri|1. Aymé Henri, 38, cultivateur, chef.} {femme|2. Monteil Julie, 36, ménagère, femme.} {julie|3. Aimé Julie, 12, fille.} {autres|4. Aimé Henri, 10, fils. 5. Aimé Marie, 7, fille. 6. Aimé Émile, 4, fils.}"],
 mots=MR,apports=[LU("Les six personnes de la maison."),['Pas lisible',"Le nom du lieu : la page est trouée à cet endroit."]])
page('combe-1906','recensement-1906-saint-genest',F+'aime/maisons/registres/Recensement-Saint-Genest-Lachamp-1906-Combe-de-Mars-Julie-Aime-vue29.jpg',"Le recensement de 1906 : quatre enfants adultes",[150,2185,2160,2685],
 "Julie a 27 ans et elle est mariée depuis 1898. Elle figure pourtant ici, chez ses parents.",
 [('lieu','lieu','Le lieu',"Combe de Mars","",[[335,2235,430,2655]]),
  ('parents','epoux','Les parents',"Aimé Henri, né en 1857, propriétaire exploitant, patron, et Monteil Julie, née en 1858 à Mézilhac","Henri est né en 1855 d'après son acte de naissance.",[b(620,2250,2060,2245,34),b(620,2325,2060,2320,33)]),
  ('autres','temoin','Les frères et la sœur',"Henri, né en 1881, ouvrier agricole, Marie, née en 1883, servante, et Émile, né en 1885","",[b(620,2405,2060,2400,34),b(620,2475,2060,2470,33),b(620,2550,2060,2545,33)]),
  ('julie','parent','Julie',"Aimé Julie, née en 1879, fille","Elle est écrite en dernier, à la suite des autres.",[b(620,2628,2060,2622,33)])],
 ["{lieu|Combe de Mars.}","{parents|1. Aimé Henri, 1857, Saint-Genest-Lachamp, chef de maison, propriétaire exploitant, patron. 2. Monteil Julie, 1858, Mézilhac, épouse.} {autres|3. Aimé Henri, 1881, fils, ouvrier agricole. 4. Aimé Marie, 1883, fille, servante. 5. Aimé Émile, 1885, fils.} {julie|6. Aimé Julie, 1879, fille, néant.}"],
 apports=[LU("Les six personnes et leur année de naissance."),['Pas dit',"Pourquoi Julie est là. Son mari n'est pas sur la liste."]])
page('combe-1911','recensement-1911-saint-genest',F+'aime/maisons/registres/Recensement-Saint-Genest-Lachamp-1911-Combe-de-Mars-Henri-Aime-vue17.jpg',"Le recensement de 1911 : trois générations",[200,1470,2560,2250],
 "Le fils Henri Victor a une femme et une petite fille. Son père est toujours le patron.",
 [('lieu','lieu','Le lieu',"Combes de Mars","",[[255,1510,390,2170]]),
  ('parents','epoux','Les grands-parents',"Aimé Henri, né en 1855, propriétaire cultivateur, patron, et Julie, née en 1859 à Mézilhac","",[b(590,1562,2490,1580,45),b(590,1650,2490,1660,45)]),
  ('jeunes','temoin','Le jeune ménage',"Henri Victor, né en 1881, fils, Eugénie, née en 1890, bru, et Julie Marie, née en 1909, petite-fille","Henri Victor est noté « domestique de ferme », au service de son père.",[b(590,1765,2490,1785,45),b(590,1870,2490,1880,45),b(590,1970,2490,1985,45)]),
  ('emile','temoin','Émile',"Aimé Émile, né en 1887, fils","Il était né en 1885 sur la liste précédente. Le recensement de 1886 donne raison à celle-là.",[b(590,2072,2490,2082,45)]),
  ('domestique','temoin','Le domestique',"Blazard François, né en 1895 à Lyon","",[b(590,2178,2490,2190,42)])],
 ["{lieu|Combes de Mars.}","{parents|1. Aimé Henri, 1855, chef de ménage, propriétaire cultivateur, patron. 2. Aimé Julie, 1859, Mézilhac, épouse.} {jeunes|3. Aimé Henri Victor, 1881, fils, domestique de ferme. 4. Aimé Eugénie, 1890, bru. 5. Aimé Julie Marie, 1909, petite-fille.} {emile|6. Aimé Émile, 1887, fils.} {domestique|7. Blazard François, 1895, Lyon, domestique.}"],
 mots=[['Bru',"La belle-fille."]]+MR,apports=[LU("Les sept personnes de la maison."),['Lecture incertaine',"Le nom Blazard."]])
page('combe-1921','recensement-1921-saint-genest',F+'site/pieces/Recensement-1921-Aime.jpg',"Le recensement de 1921 : le fils a pris la suite",[0,0,2300,685],
 "Henri est mort en 1916. Son fils Henri Victor dirige maintenant la ferme.",
 [('lieu','lieu','Le lieu',"Combe de Mars","",[[15,210,115,620]]),
  ('henri','epoux','Le chef',"Aimé Henri, né en 1881, chef de ménage, cultivateur, patron","",[b(355,125,2180,100,45)]),
  ('eugenie','epoux','Sa femme',"Eugénie, née en 1890, épouse, ménagère","",[b(355,235,2180,208,42)]),
  ('emile','temoin','Le frère',"Émile, né en 1885, frère du chef","",[b(355,532,2180,522,45)]),
  ('pupille','temoin','Le pupille',"Raymond Gabriel, né en 1904 à Paris, pupille, domestique","Un enfant de l'Assistance publique, placé à la ferme.",[b(355,645,2180,628,36)])],
 ["{lieu|Combe de Mars.}","{henri|1. Aimé Henri, 1881, Saint-Genest-Lachamp, Français, chef de ménage, cultivateur, patron.} {eugenie|2. Eugénie, 1890, épouse, ménagère.} (…) {emile|5. Émile, 1885, frère du chef.} {pupille|6. Raymond Gabriel, 1904, Paris, pupille, domestique.}"],
 mots=[['Pupille',"Un enfant sans parents, ou séparé d'eux, confié à l'État."]],apports=[LU("Les personnes de la maison et leur place dans la famille."),['Très probable',"Que le pupille vienne de l'Assistance publique de Paris."]],aide="Deux lignes sont floutées. Ce sont des enfants, qui ont pu vivre jusqu'à nos jours.")
# Pourchy
page('agnielles-1836','recensement-1836-agnielles',F+'pourchy/maisons/registres/Recensement-Agnielles-1836-foyer-Joseph-Pourchy-6M187-8-vue4.jpg',"Le recensement de 1836 : trois générations",[330,1660,1490,1965],
 "Joseph, son fils, sa belle-fille et deux petits-enfants. Le secrétaire écrit « Pourcin ».",
 [('menage','lieu','Le ménage',"25","Le même numéro est répété à chaque ligne.",[[408,1690,452,1950]]),
  ('joseph','parent','Le grand-père',"Pourcin Joseph, cultivateur, 56 ans","",[b(455,1712,1300,1700,26)]),
  ('pierre','epoux','Le père',"Pourcin Pierre Michel, 31 ans","",[b(455,1768,1300,1757,26)]),
  ('marie','epoux','La mère',"Pinet, femme Pourcin, Marie, 29 ans","",[b(455,1822,1300,1814,26)]),
  ('enfants','temoin','Les enfants',"Marie, 4 ans, et Joseph, 1 an","Jean Auguste naîtra cinq ans plus tard.",[b(455,1878,1300,1870,26),b(455,1934,1300,1924,25)])],
 ["Ménage {menage|25}. {joseph|113. Pourcin Joseph, cultivateur, 56.} {pierre|114. Pourcin Pierre Michel, id., 31.} {marie|115. Pinet, femme Pourcin, Marie, id., 29.} {enfants|116. Pourcin Marie, 4. 117. Pourcin Joseph, 1.}"],
 mots=MR[:1],apports=[LU("Les cinq personnes et leurs âges.")])
page('agnielles-1851','recensement-1851-agnielles',F+'pourchy/maisons/registres/Recensement-Agnielles-1851-foyer-Pourchy-Pinet-6M231-1-vue6.jpg',"Le recensement de 1851 : Joseph est berger à 15 ans",[280,1385,1500,1705],
 "La dernière liste où Pierre Michel est en vie.",
 [('maison','lieu','La maison',"29","",[[352,1470,450,1535]]),
  ('pierre','epoux','Le père',"Pourchi Pierre, propriétaire cultivateur, 45 ans","",[b(470,1437,1370,1432,26)]),
  ('marie','epoux','La mère',"Pinet Marie, sa femme, même profession, 40 ans","",[b(470,1494,1370,1492,26)]),
  ('freres','temoin','Les aînés',"Joseph, leur fils, berger, 15 ans, et Pierre, 12 ans","À côté de Pierre, une note : il vit du travail de ses parents.",[b(470,1548,1370,1546,26),b(470,1604,1370,1602,26)]),
  ('auguste','parent','Auguste',"Pourchi Auguste, 9 ans","Jean Auguste, le futur cheminot.",[b(470,1662,1370,1660,26)])],
 ["Maison {maison|29}. {pierre|139. Pourchi Pierre, propriétaire cultivateur, 45 ans.} {marie|140. Pinet Marie, sa femme, même profession, 40 ans.} {freres|141. Pourchi Joseph, leur fils, berger, 15 ans. 142. Pourchi Pierre, son frère, vivant du travail de ses parents, 12 ans.} {auguste|143. Pourchi Auguste, id., 9 ans.}"],
 mots=MR[:1],apports=[LU("Les cinq personnes, leurs âges et les métiers.")])
page('agnielles-1856','recensement-1856-agnielles',F+'pourchy/maisons/registres/Recensement-Agnielles-1856-Marie-Pinet-veuve-Pourchy-6M244-1-vue2.jpg',"Le recensement de 1856 : Marie, chef de ménage",[1640,1770,2680,1970],
 "Trois lignes en bas de page. Le père n'est plus là.",
 [('menage','lieu','Le ménage',"15","",[[1705,1865,1765,1912]]),
  ('marie','epoux','La mère',"Pinet, veuve Pourchi, Marie, cultivatrice, chef de ménage, 45 ans","Le premier prénom écrit est barré.",[b(1770,1822,2545,1815,26)]),
  ('pierre','temoin','Pierre',"Pourchi Pierre, son fils cadet, 14 ans","Il avait 12 ans en 1851. C'est donc lui l'aîné des deux : les âges sont inversés.",[b(1770,1876,2545,1868,26)]),
  ('auguste','parent','Auguste',"Pourchi Auguste, son fils aîné, 16 ans","Il a en réalité 14 ans.",[b(1770,1936,2545,1926,27)])],
 ["Ménage {menage|15}. {marie|28. Pinet, veuve Pourchi, Marie, cultivatrice, chef de ménage, 45.} {pierre|29. Pourchi Pierre, son fils cadet, 14.} {auguste|30. Pourchi Auguste, son fils aîné, 16.}"],
 apports=[LU("Le mot « veuve » et les deux fils."),['Erreur probable',"L'ordre des deux frères et leurs âges."]])
page('pourchy-233','cadastre-joseph-pourchy',F+'pourchy/maisons/registres/Registre-proprietaires-Agnielles-Joseph-Pourchy-f233-3P103-1-vue108.jpg',"Le compte de Joseph Pourchy",[3700,2130,6900,4240],
 "La liste est longue : des dizaines de petites parcelles, pour environ 4 hectares en tout.",
 [('nom','parent','Le propriétaire',"Pourchy Joseph, à Agnielles","Le grand trait en croix ferme son compte, quand tout passe à son fils.",[[3830,2240,4490,2540]]),
  ('total','lieu','La surface',"3 84 84, puis 4 19 44","",[[5760,2395,6040,2580]]),
  ('maison','lieu','La maison',"D 1175, le Village, maison","",[[4680,4060,6440,4165]])],
 ["{nom|Pourchy Joseph, à Agnielles.}","D 109, friche. D 151, labour. {total|3 84 84. 4 19 44.} (…) D 1123, labour. {maison|D 1175, le Village, maison.} D 1175, sol."],
 mots=[['Labour',"Une terre labourée."],['Friche',"Une terre qu'on ne cultive pas."]]+RP,apports=[LU("Le nom, la maison et les surfaces.")],aide="La page entière est dans « Actes ».")
page('pourchy-293','cadastre-pierre-michel-pourchy',F+'pourchy/maisons/registres/Registre-proprietaires-Agnielles-Pierre-Michel-Pourchy-f293-3P103-1-vue135.jpg',"Le nom qui change quand Pierre Michel meurt",[3700,970,6920,1690],
 "Les mots ajoutés sous le nom permettent de dater sa mort à quelques années près.",
 [('nom','parent','Le propriétaire',"Pourchy Pierre Michel, les hoirs, à Agnielles","« Les hoirs » sont les héritiers. Pierre Michel est donc mort.",[[3840,1050,4480,1385]]),
  ('annee','temoin','L\'année',"En 1856 pour 1857","Le changement est fait en 1856 et compte à partir de 1857.",[[3840,1395,4480,1520]]),
  ('total','lieu','La surface',"6 40 74","Plus de 6 hectares, contre 4 du temps de Joseph.",[[5700,1510,6010,1600]])],
 ["{nom|Pourchy Pierre Michel, les hoirs, à Agnielles.} {annee|En 1856 pour 1857.}","D 926, friche. D 927, labour. D 1124, labour. {total|6 40 74.}"],
 mots=[['Hoirs',"Les héritiers, en langage de notaire."]]+RP,apports=[LU("Les mots « les hoirs » et l'année."),['Déduit',"Pierre Michel est mort au plus tard en 1856. Il vivait en 1851."]])
page('pourchy-case-30','cadastre-pourchy-maison',F+'pourchy/maisons/registres/Registre-maisons-Agnielles-maison-Pourchy-demolie-en-1897-case30-vue13.jpg',"La maison démolie en 1897",[3300,2650,5980,3480],
 "Deux ouvertures, un trait, un mot : la fin de la maison sous l'église.",
 [('nom','parent','Les propriétaires',"Pourchy Pierre Michel (les hoirs), à Agnielles","Vingt-six ans au moins après sa mort, la maison est encore à son nom.",[[3630,2700,5350,2865]]),
  ('maison','lieu','La maison',"D 1175, le Village, maison","",[[3440,3300,4460,3400]]),
  ('fin','temoin','La fin',"Démolition, 1882, 1897","1882 est l'ouverture du registre.",[[5100,3300,5580,3400]]),
  ('ouvertures','lieu','Les ouvertures',"2","",[[5690,3300,5870,3410]])],
 ["Case 30. {nom|M. Pourchy Pierre Michel (les hoirs), à Agnielles.}","{maison|1. D 1175, le Village, maison.} {fin|Démolition, 1882, 1897.} {ouvertures|2 ouvertures.}"],
 mots=[['Hoirs',"Les héritiers, en langage de notaire."],['Ouvertures',"Les portes et les fenêtres. Un impôt en dépendait jusqu'en 1926."]],apports=[LU("Le nom, la maison et l'année de la démolition.")])
# Telle
page('colombier-plan','cadastre-rue-colombier-plan',F+'telle/maisons/registres/Plan-Saint-Quentin-1814-rue-du-Colombier-3P0876-section-D3.jpg',"La « rue du Colombé » sur le plan de Saint-Quentin",[6560,1640,7560,2340],
 "Le plan montre seulement le début de la rue, au coin de la place de Foy.",
 [('rue','lieu','La rue',"Rue du Colombé","Très probablement la rue du Colombier des actes de 1846.",[[6898,1690,6975,1918]]),
  ('coin','temoin','Les maisons du coin',"2370 et 2371","Elles donnent sur la place. Rien ne dit que la famille habitait là.",[[6955,1845,7030,1915]]),
  ('place','lieu','La place',"Place de Foy","Elle permet de retrouver l'endroit aujourd'hui : c'est le départ de la rue de la Poterne.",[[6955,1945,7050,2065]]),
  ('aumale','temoin','Un indice de date',"Rue d'Aumale","Le duc d'Aumale est un fils du roi Louis-Philippe. Le plan daterait donc de son règne, entre 1830 et 1848 : le temps où Philomène est née.",[[6600,1928,6835,1965]])],
 ["{rue|Rue du Colombé.} {aumale|Rue d'Aumale.} {place|Place de Foy.} Maisons {coin|2370, 2371}, 2372…"],
 mots=[['Supplément',"Une feuille ajoutée au plan quand la ville a grandi et que de nouvelles rues sont nées."]],apports=[LU("Les noms des rues et de la place."),['Très probable',"Que « Colombé » soit le Colombier des actes."],['Pas connu',"Le numéro de la maison."]],aide="Les parties hachurées sont les bâtiments.")

# ---------- Les maçons : trois fiches militaires
MT=F+'metiers/Registre-Matricule-';CS='Archives départementales de la Creuse, registre matricule, ';h=lambda y,x0,x1,d=17:(x0,y-d,x1,y+d)
page('pierre62-condamne','registre-matricule-pierre-rapinat-1862',MT+'Pierre-Rapinat-1862(fils-Silvestre)-1R394-vue146.jpg',"La fiche militaire de Pierre : deux condamnations",[240,1610,1110,2360],
 "L'armée suit chaque homme pendant vingt-cinq ans. Elle note ses périodes d'exercices, et aussi ses ennuis avec la justice.",
 [('nice','parent','Première condamnation',"Condamné le 22 mai 1891 par le tribunal correctionnel de Nice à la peine de 8 jours de prison pour vol","Il a 28 ans. Il habite Nice depuis le 1er mars, au quartier Saint-Isidore.",[h(1720,335,1090),h(1754,322,955)]),
  ('absent','temoin',"Il ne vient pas","N'a pas répondu à la convocation pour sa 2e période d'exercices de réserviste","Tous les réservistes devaient revenir quelques semaines à la caserne.",[h(1860,322,1085),h(1896,322,1090)]),
  ('insoumis','parent','Insoumis',"Déclaré insoumis le 3 novembre 1893","L'armée ne sait plus où il est, ou il refuse de venir. La fiche ne dit pas lequel des deux.",[h(1963,350,980)]),
  ('nimes','parent','Seconde condamnation',"Condamné le 21 avril 1904 par la cour d'appel de Nîmes à cinq mois de prison pour vol, outrages et violences à main armée envers la gendarmerie","Il a 41 ans. La fiche ne raconte pas la scène : il faudrait lire l'arrêt.",[h(2078,328,1096),h(2116,322,1090),h(2154,322,1080),h(2188,318,692)]),
  ('mort','lieu','Sa mort',"Décédé à Alais (Gard) le 18 juin 1908","Alais est l'ancienne façon d'écrire Alès. Il a 45 ans.",[h(2186,696,1092,22),h(2224,318,612,20)]),
  ('libere','temoin','Libéré après sa mort',"Libéré du service militaire le 1er octobre 1908","Le tampon a été mis trois mois et demi après son décès.",[h(2332,362,1048)])],
 ["A accompli une période d'exercices dans le 78e d'infanterie du 7 au 31 octobre 1889. {nice|Condamné le 22 mai 1891 par le tribunal correctionnel de Nice à la peine de 8 jours de prison pour vol}. A accompli une période d'exercices dans le 78e régiment d'infanterie du… [la date n'est pas remplie]",
  "{absent|N'a pas répondu à la convocation pour sa 2e période d'exercices de réserviste} (première fois, art. 75 de la loi du 15 juillet 1889). {insoumis|Déclaré insoumis le 3 novembre 1893}. Passé dans l'armée territoriale le 1er novembre 1896.",
  "{nimes|Condamné le 21 avril 1904 par arrêt contradictoire de la cour d'appel de Nîmes à cinq mois de prison pour vol, outrages et violences à main armée envers la gendarmerie}. {mort|Décédé à Alais (Gard) le 18 juin 1908}.",
  "Passé dans la réserve de l'armée territoriale le 1er octobre 1902. {libere|Libéré du service militaire le 1er octobre 1908}."],
 date='1889-1908',lieu='Guéret (Creuse)',cote=CS+'1 R 394, matricule 639',
 mots=[['Insoumis',"Homme qui ne se présente pas quand l'armée le convoque."],['Arrêt contradictoire',"Décision rendue en présence de l'accusé, qui a pu se défendre."],['Armée territoriale',"L'armée des hommes plus âgés, après la réserve."]],
 apports=[['Lu',"Les deux condamnations, avec le tribunal, la date, la peine et le motif."],['À lire',"Le jugement de Nice et l'arrêt de Nîmes. Eux seuls peuvent dire ce qui s'est passé."]])
page('pierre62-adresses','registre-matricule-pierre-rapinat-1862',MT+'Pierre-Rapinat-1862(fils-Silvestre)-1R394-vue146.jpg',"Où Pierre travaillait",[1205,1395,1770,1760],
 "Un homme encore soldat de réserve devait dire à la gendarmerie où il habitait. Cinq adresses en six ans, de la Loire à la Méditerranée.",
 [('thore','lieu','1886',"Thoré, région de Blois","Le 22 avril : le printemps, quand partent les maçons.",[h(1560,1210,1755,20)]),
  ('loiret','lieu','1889',"Poilly, région de Montargis, puis La Madeleine, région de Fontainebleau","Deux chantiers la même année, en mai et en juillet.",[h(1598,1210,1755),h(1634,1210,1755)]),
  ('nice','lieu','1891',"Nice, quartier Saint-Isidore","À près de 700 kilomètres du Batteix.",[h(1669,1210,1755)]),
  ('firminy','lieu','1892',"Firminy, rue de la Paix","Une ville de mines et d'usines, près de Saint-Étienne. C'est sa dernière adresse connue de l'armée.",[(1210,1686,1755,1742)])],
 ["Localités successives habitées. {thore|22 avril 1886, Thoré, Blois}. {loiret|6 mai 1889, Poilly, Montargis. 15 juillet 1889, La Madeleine, Fontainebleau}. {nice|1er mars 1891, Nice, « Saint-Isidore », Antibes}. {firminy|16 août 1892, Firminy, rue de la Paix, 3 [numéro peu lisible], Montbrison}."],
 date='1886-1892',lieu='Guéret (Creuse)',cote=CS+'1 R 394, matricule 639',mots=[['Subdivision de région',"Le bureau militaire dont dépend la commune, dans la troisième colonne."]],
 apports=[['Lu',"Les dates et les communes."],['Supposé',"Qu'il y soit allé pour des chantiers. Il est maçon, mais la fiche ne dit pas pourquoi il déménage."]])
page('jean58-tunisie','registre-matricule-jean-rapinat-1858',MT+'Jean-Rapinat-1858(fils-Silvestre)-1R374-vue376.jpg',"La fiche militaire de Jean : la Tunisie",[280,1100,1245,1400],
 "Jean est le frère de Pierre et de l'ancêtre, qui s'appelle Jean lui aussi. Il part soldat pour quatre ans.",
 [('depart','lieu','Le départ',"Parti de Guéret le 7 novembre 1879","Il a 21 ans.",[h(1192,360,795)]),
  ('casse','parent','Trois mois soldat de première classe',"Soldat de 1re classe le 21 mai 1881, soldat de 2e classe le 18 août 1881 ayant été cassé ledit jour","Cassé : il perd son grade par punition. La fiche ne donne pas la raison.",[h(1227,365,1230),h(1262,365,500)]),
  ('tunisie','lieu','La Tunisie',"En Tunisie, du 17 octobre 1881 au 4 juin 1883","La France vient d'occuper le pays. Il y reste près de vingt mois.",[h(1300,553,1190)]),
  ('refuse','parent','Pas de certificat',"Certificat de bonne conduite refusé","Presque tous les soldats le recevaient en partant.",[h(1335,365,722)])],
 ["{depart|Parti de Guéret le 7 novembre 1879}. Arrivé au corps le 8 dudit. {casse|Soldat de 1re classe le 21 mai 1881, soldat de 2e classe le 18 août 1881 ayant été cassé ledit jour}. Envoyé en congé le 24 septembre 1883 en attendant son passage dans la réserve de l'armée active.",
  "Campagnes : {tunisie|en Tunisie, du 17 octobre 1881 au 4 juin 1883}. {refuse|Certificat de bonne conduite refusé}. Passé dans la réserve de l'armée active le 1er juillet 1884."],
 date='1879-1884',lieu='Guéret (Creuse)',cote=CS+'1 R 374, matricule 367',apports=[['Lu',"Les dates, la Tunisie, la punition et le refus du certificat."]])
page('danton-vincennes','registre-matricule-jean-gabriel-danton-1874',MT+'Jean-Gabriel-Danton-1874(mari-Celine-Rapinat)-matricule619.jpg',"Danton s'installe à Vincennes",[1255,1485,1945,1965],
 "Jean Gabriel Danton est maçon, né à Clugnat. En 1901, il épouse Céline Rapinat, la sœur d'Yvonne.",
 [('rue7','lieu','Juin 1898',"Vincennes, rue de Paris, n° 7","",[(1265,1640,1800,1716)]),
  ('rue74','lieu','28 juin 1898',"Vincennes, rue de Paris, 74","Il change d'adresse dans la même rue, le même mois.",[(1265,1716,1800,1788)]),
  ('retour','lieu','1903',"Vincennes, 74 rue de Paris","Il est marié depuis deux ans, et revient à la même adresse.",[(1265,1828,1800,1886)]),
  ('clugnat','parent','La guerre',"Clugnat, village de Pradelette, 9 septembre 1914","Un mois après la mobilisation, il est rentré au pays. L'artillerie l'appelle en novembre, à 40 ans.",[(1265,1894,1800,1955)])],
 ["Localités successives habitées. {rue7|Juin 1898, Vincennes, rue de Paris, n° 7}. {rue74|28 juin 1898, Vincennes, rue de Paris, 74}. Mai 1900, [commune peu lisible], Chalon-sur-Saône. {retour|10 mai 1903, Vincennes, 74, rue de Paris}. {clugnat|9 septembre 1914, Clugnat, village Pradelette}."],
 date='1898-1914',lieu='Guéret (Creuse)',cote=CS+'classe 1894, matricule 619',apports=[['Lu',"Les adresses et les dates."],['Recoupé',"Félix et Jean Rapinat, ses beaux-frères, habitent Vincennes et Saint-Mandé à partir de 1912."]])

# ---------- Services militaires des familles des épouses et des Hardy (25/12)
# Zones lues sur une vue de 1900 px de haut ou de large (échelle s). Q(...) assemble l'en-tête et la ligne de l'homme.
def Q(nom,f,s,bandes,cache=()):
    r=montage(nom,[(f if isinstance(f,str) else f[i],tuple(round(v*s) for v in z)) for i,z in enumerate(bandes)],[(i,*(round(v*s) for v in z)) for i,z in cache])
    o=[(lambda g:lambda x0,y0,x1,y1:(lambda q:[q[0],q[1],q[2],q[3]])(g(x0*s,y0*s,x1*s,y1*s,0)))(g) for g in r[1:]]
    w,h=Image.open(r[0]).size
    return [r[0],[0,0,w,h]]+o
MG=F+'%s/guerres/';TS="La liste des jeunes gens de 20 ans du canton. Chacun a tiré un numéro : il est dans la colonne du début."
TI=[['Tirage au sort',"Avant 1905, l'armée ne prenait pas tout le monde. Chaque garçon de 20 ans tirait un numéro. Les petits numéros partaient, les grands restaient en général chez eux."],['Conseil de révision',"Les médecins et les élus qui examinent les jeunes gens et décident qui est bon pour le service."]]
f,c,A_=Q('Tirage-1825-Pierre-Michel-Pourchy.jpg',MG%'pourchy'+'Tirage-au-sort-1825-Pierre-Michel-Pourchy-1805-1R531-vue37.jpg',7374/1900,[(155,68,1790,405)])
page('tirage-pourchy-1825','tirage-1825-pierre-michel-pourchy',f,"Pierre Michel, le berger absent",c,TS+" Pierre Michel a le 49.",
 [('nom','epoux','Pierre Michel',"49. Pourcy, pierre michel","Le nom est écrit comme on l'entend.",[A_(172,245,335,325)]),
  ('ne','lieu','Sa naissance',"12 floréal an 13","Le 2 mai 1805, dans le calendrier de la Révolution.",[A_(336,245,412,362)]),
  ('parents','parent','Où il vit',"Né à Agnielles ; dép[artemen]t des Bouches du rhône ; fils de Joseph et d'aubespin françoise","Il est loin de chez lui, en Provence.",[A_(415,228,570,398)]),
  ('berger','epoux','Son métier',"Berger","",[A_(574,300,662,330)]),
  ('pere','temoin','Son père est là pour lui',"Propre au Service, absent, représenté par Son père","Il est jugé bon sans avoir été vu. Sa taille n'est pas remplie.",[A_(854,238,962,330)]),
  ('libre','parent','Libéré',"Libéré, décision du 11 avril 1826","Le même « id. » descend toute la page : les six jeunes gens sont libérés le même jour.",[A_(968,238,1268,295)])],
 ["{nom|49. Pourcy, pierre michel}, {ne|12 floréal an 13}. {parents|Né à Agnielles, canton d'aspres, dép[artemen]t des h[au]tes alpes, résidant [dans le] dép[artemen]t des Bouches du rhône, fils de Joseph et d'aubespin françoise, domiciliés à Agnielles}. {berger|Berger}.",
  "{pere|Propre au Service, absent, représenté par Son père}. {libre|Libéré, décision du 11 avril 1826, En vertu de l'art[icle] 17 de la Loi du 10 Mars 1818}."],
 mots=TI,apports=[['Lu',"Son numéro, son métier, ses parents et la décision."],['Supposé',"Qu'il gardait des troupeaux qui passent l'hiver en Provence et l'été en montagne. Le registre dit seulement « berger »."]])
f,c,H_,A_=Q('Tirage-1834-Jean-Dagois.jpg',[MG%'dagois'+'Tirage-au-sort-1834-Jean-Dagois-1814(pere-Catherine)-2R8-vue57.jpg']*2,2269/1900,[(128,92,1810,248),(128,620,1810,825)])
page('tirage-dagois-1834','tirage-1834-jean-dagois',f,"Jean, le tisserand « de faible complexion »",c,TS+" Jean a le 45.",
 [('nom','epoux','Jean',"45. Dagois, Jean","",[A_(190,635,386,745)]),
  ('ill','epoux',"Il ne sait pas lire","illétré","Son acte de mariage dit aussi qu'il ne sait pas signer.",[A_(240,755,386,790)]),
  ('ne','lieu','Sa naissance',"13 Juillet 1814","Son acte de naissance donne le 11. C'est lui qui fait foi.",[A_(390,650,455,785)]),
  ('parents','parent','Ses parents',"fils de charles et de Duplaix cathérine, domiciliés à Préveranges","",[A_(460,742,650,808)]),
  ('metier','epoux','Son métier',"tisserand","Écrit en travers de la colonne, faute de place.",[A_(655,640,718,755)]),
  ('exempt','parent','Exempté',"exempté, faible compl[exi]on","Les six garçons de cette page du registre sont tous exemptés.",[A_(980,680,1290,722)])],
 ["{nom|45. Dagois, Jean}. {ill|illétré}. {ne|13 Juillet 1814}. Né à Préveranges, canton de chateaumeillant, département du cher, résidant à Préveranges, {parents|fils de charles et de Duplaix cathérine, domiciliés à Préveranges}. {metier|tisserand}.",
  "Observations du sous-préfet : faible complexion. Décision : {exempt|exempté, faible compl[exi]on}."],
 mots=TI+[['Complexion',"La constitution physique. « Faible complexion » : trop fragile pour être soldat."]],apports=[['Lu',"Son numéro, son métier, ses parents et la décision."]],aide="L'en-tête du registre et la ligne de Jean, mis bout à bout.")
f,c,H_,C_,A_=Q('Tirage-1860-Gilbert-Dagois.jpg',[MG%'dagois'+'Tirage-au-sort-1860-Gilbert-Dagois-1840(frere-Catherine)-2R104-vue27.jpg']*3,2309/1900,[(125,108,1790,248),(125,440,1790,630),(125,1192,1790,1386)])
page('tirage-dagois-1860','tirage-1860-gilbert-dagois',f,"Gilbert, et un nom connu sur la même page",c,TS+" Gilbert a le 54. Quatre lignes plus haut, le 50 est un Cotineau.",
 [('nom','epoux','Gilbert',"54. Dagois, gilbert, [né le] 28 mai 1840","Le jour se lit mal : 28 ou 25.",[A_(180,1205,452,1355)]),
  ('parents','parent','Ses parents',"fils de jean et de Ripon marie","Ce sont aussi les parents de Catherine.",[A_(454,1312,640,1348)]),
  ('vue','temoin','Ce qu\'il fait valoir',"1 m 61. mauvaise vue","",[A_(715,1280,860,1318)]),
  ('exempt','parent','Refusé',"Impropre au service, faiblesse","",[A_(975,1232,1282,1308)]),
  ('cotineau','epoux','François Cotineau',"50. Cotineau, françois, [né le] 5 juillet 1840, Laboureur, fils de vincent et de Thouzet marguerite","Vincent Cotineau et Marguerite Touzet sont les parents de Françoise, la femme de Gabriel Auvity. François est donc très probablement son frère.",[C_(180,455,452,605),C_(454,560,640,600)]),
  ('exo','parent','Il paie pour ne pas partir',"Propre au service. EXONÉRÉ","De 1855 à 1868, une famille pouvait verser une somme à l'État pour éviter le service.",[C_(975,480,1115,552),C_(1355,490,1530,565)])],
 ["{cotineau|50. Cotineau, françois, 5 juillet 1840, Laboureur, fils de vincent et de Thouzet marguerite}, domiciliés à Préveranges. 1 m 64. Faible de constitution. {exo|Propre au service. EXONÉRÉ}.",
  "{nom|54. Dagois, gilbert, 28 mai 1840}. (0) [il ne sait ni lire ni écrire]. Né à Préveranges, {parents|fils de jean et de Ripon marie}, domiciliés à Préveranges. Cultivateur. {vue|1 m 61. mauvaise vue}. {exempt|Impropre au service, faiblesse}."],
 mots=TI+[['Exonéré',"Dispensé contre de l'argent versé à l'État."]],apports=[['Lu',"Les deux lignes et leurs décisions."],['Très probable',"Que François soit le frère de Françoise Cotineau : mêmes parents, même commune."]],aide="L'en-tête du registre et deux lignes de la même page, mis bout à bout.",qui='gilbertd40 cotineau vcotineau')
f,c,H_,A_=Q('Tirage-1864-Louis-Dagois.jpg',[MG%'dagois'+'Tirage-au-sort-1864-Louis-Dagois-1844(frere-Catherine)-2R121-vue33.jpg']*2,2266/1900,[(72,92,1862,258),(72,636,1862,832)])
page('tirage-dagois-1864','tirage-1864-louis-dagois',f,"Louis, trop petit",c,TS+" Louis a le 69.",
 [('nom','epoux','Louis',"69. Dagois, louis, 19 août 1844","",[A_(130,645,408,800)]),
  ('macon','epoux','Son métier',"maçon","Son père et son frère Jean sont tisserands.",[A_(612,728,686,755)]),
  ('motif','temoin',"Ce qu'il fait valoir","présent. faiblesse de constitution. Défaut de taille","",[A_(738,652,842,775)]),
  ('exempt','parent','Exempté',"Exempté, Défaut de taille","Il n'atteint pas la taille minimale. Sa taille exacte n'est pas écrite.",[A_(975,680,1328,760)])],
 ["{nom|69. Dagois, louis, 19 août 1844}. (0) [il ne sait ni lire ni écrire]. Né à Préveranges, fils de Jean et de Ripon marie, domiciliés à préveranges. {macon|maçon}. {motif|présent. faiblesse de constitution. Défaut de taille}. {exempt|Exempté, Défaut de taille}."],
 mots=TI,apports=[['Lu',"Son métier et la décision."]],aide="L'en-tête du registre et la ligne de Louis, mis bout à bout.")
f,c,H_,A_=Q('Tirage-1869-Jean-Dagois.jpg',[MG%'dagois'+'Tirage-au-sort-1869-Jean-Dagois-1849(frere-Catherine)-2R149-vue29.jpg']*2,2315/1900,[(125,110,1775,268),(125,628,1775,814)])
page('tirage-dagois-1869','tirage-1869-jean-dagois',f,"Jean, le tisserand fils de tisserand",c,TS+" Jean a le 45, comme son père trente-cinq ans plus tôt.",
 [('nom','epoux','Jean',"45. Dagois, jean, 20 octobre 1849","",[A_(182,640,448,790)]),
  ('metier','epoux','Son métier',"tisserand. 1 m 65","",[A_(648,722,764,756)]),
  ('motif','temoin','Une douleur',"Douleur à la poitrine par suite d'efforts","La note du sous-préfet.",[A_(866,638,955,702)]),
  ('exempt','parent','Exempté',"Exempté, faible","",[A_(965,695,1230,740)])],
 ["{nom|45. Dagois, jean, 20 octobre 1849}. (0) [il ne sait ni lire ni écrire]. Né à préveranges, fils de jean et de Ripon marie, domiciliés à préveranges. {metier|tisserand. 1 m 65}. {motif|Douleur à la poitrine par suite d'efforts}. {exempt|Exempté, faible}."],
 mots=TI,apports=[['Lu',"Son numéro, son métier et la décision."]],aide="L'en-tête du registre et la ligne de Jean, mis bout à bout.")
f,c,H_,A_=Q('Tirage-1874-Gilbert-Dagois-cadet.jpg',[MG%'dagois'+'Tirage-au-sort-1874-Gilbert-Dagois-cadet-1854(frere-Catherine)-2R173-vue35.jpg']*2,2206/1900,[(125,78,1800,288),(125,848,1800,1172)])
page('tirage-dagois-1874','tirage-1874-gilbert-dagois-cadet',f,"L'autre Gilbert, ajourné deux fois",c,"Après la défaite de 1870, la loi change : presque tout le monde doit servir. On n'exempte plus les faibles tout de suite, on les fait revenir.",
 [('nom','epoux','Gilbert le cadet',"39. Dagois, Gilbert, né le 17 décembre 1854","",[A_(335,858,612,945),A_(502,1002,615,1022)]),
  ('parents','parent','Ses parents',"fils de Jean et de feue Marie Ripon","Marie est morte en juillet 1873.",[A_(380,936,612,975)]),
  ('ajourne','parent','Ajourné une fois',"ajourné à un an, faiblesse de complexion","",[A_(848,932,952,1030)]),
  ('encore','parent','Puis encore',"Ajourné 2e année, Faiblesse. Séance du 22 Mai 1876","La suite n'est pas sur cette page.",[A_(845,1040,952,1106)])],
 ["{nom|39. Dagois, Gilbert, né le 17 [décem]bre 1854} à Préveranges, {parents|fils de Jean et de feue Marie Ripon}. Cultivateur. Faible de constitution.",
  "Décision : {ajourne|ajourné à un an, faiblesse de complexion}. {encore|Ajourné 2e année, Faiblesse. Séance du 22 Mai 1876}."],
 mots=TI+[['Ajourné',"Renvoyé chez lui, à revoir l'année suivante."]],apports=[['Lu',"Les deux ajournements."],['Inconnu',"La décision finale."]],aide="L'en-tête du registre et la case de Gilbert, mis bout à bout.")
f,c,H_,A_=Q('Tirage-1858-Pierre-Pourchy.jpg',[MG%'pourchy'+'Tirage-au-sort-1858-Pierre-Pourchy-1838(frere-Jean-Auguste)-1R566-vue215.jpg']*2,8223/1900,[(215,68,1670,202),(215,755,1670,952)])
page('tirage-pourchy-1858','tirage-1858-pierre-pourchy',f,"Pierre, le frère aîné",c,TS+" Pierre a le 19.",
 [('nom','epoux','Pierre',"19. Pourchi, pierre michel, cultiv[ateur], Agnielles","Le registre lui donne les deux prénoms de son père.",[A_(224,772,552,872)]),
  ('ne','lieu','Sa naissance',"Né le 27 Novembre 1838 à Agnielles","",[A_(740,772,930,808)]),
  ('parents','parent','Ses parents',"fils de feu Pierre et de Pinet Marie","« Feu » : son père est déjà mort.",[A_(740,880,930,916)]),
  ('zero','epoux',"Il ne sait ni lire ni écrire","0","C'est ce que veut dire le 0 dans la colonne de l'instruction.",[A_(1010,768,1100,800)]),
  ('exempt','parent','Exempté',"Exempté, faible","",[[*A_(1115,770,1330,870)]])],
 ["{nom|19. Pourchi, pierre michel, cultiv[ateur], Agnielles}. faible. {ne|Né le 27 Novembre 1838 à Agnielles}, canton d'aspres-les-Veynes, résidant à Agnielles, {parents|fils de feu Pierre et de Pinet Marie}, domiciliés à Agnielles. Degré d'instruction : {zero|0}. {exempt|Exempté, faible}."],
 mots=TI,apports=[['Lu',"Sa date de naissance, ses parents et la décision."]],aide="L'en-tête du registre et la ligne de Pierre, mis bout à bout.")
f,c,A_=Q('Tirage-1861-Jean-Auguste-Pourchy.jpg',MG%'pourchy'+'Tirage-au-sort-1861-Jean-Auguste-Pourchy-1841-1R569-vue137.jpg',8264/1900,[(205,85,1670,406)])
page('tirage-pourchy-1861','tirage-1861-jean-auguste-pourchy',f,"Jean Auguste, exempté lui aussi",c,TS+" Jean Auguste a le 31.",
 [('nom','epoux','Jean Auguste',"31. Pourchin, Jean aug[us]te, cult[ivateur], Agnielles","",[A_(216,240,545,328)]),
  ('faible','temoin',"Ce qu'il fait valoir","faible de constitution","",[A_(588,282,730,308)]),
  ('ne','lieu','Sa naissance',"Né le 7 [septem]bre 1841 à agnielles","",[A_(732,228,900,266)]),
  ('parents','parent','Ses parents',"fils de feu Pierre et de Pinet Marie","",[A_(732,338,900,372)]),
  ('lire','epoux','Il sait lire et écrire',"1. 2","1 : il sait lire. 2 : il sait écrire. Son frère Pierre, trois ans plus tôt, avait un 0.",[A_(1020,282,1085,310)]),
  ('exempt','parent','Exempté',"Exempté, faible","",[A_(1110,232,1345,335)])],
 ["{nom|31. Pourchin, Jean aug[us]te, cult[ivateur], Agnielles}. {faible|faible de constitution}. {ne|Né le 7 [septem]bre 1841 à agnielles}, canton d'aspres, {parents|fils de feu Pierre et de Pinet Marie}. Degré d'instruction : {lire|1. 2}. {exempt|Exempté, faible}."],
 mots=TI,apports=[['Lu',"Ses parents, son instruction et la décision."]])

R1="L'armée ouvre une fiche pour chaque homme de 20 ans et la suit pendant vingt-cinq ans. "
page('emile-hardy-fiche','registre-matricule-emile-ernest-hardy-1864',MG%'hardy'+'Registre-Matricule-Emile-Ernest-Hardy-1864(pere-Henri-Louis)-1R2_0697-matricule5.jpg',"La fiche d'Émile, caporal",[145,75,1165,1650],R1+"Celle d'Émile raconte trois ans de caserne, puis cinq adresses.",
 [('nom','epoux','Émile',"Hardi, Émile Ernest, [né] le 14 Avril 1864 à Blesmes","Le nom est écrit avec un i.",[[225,85,530,170],[225,182,440,206],[185,280,650,304]]),
  ('metier','epoux','Son métier',"Vigneron","",[[540,360,660,382]]),
  ('portrait','temoin','Son portrait',"Cheveux et sourcils bruns, yeux bruns, menton à fossette, 1 m 70, Cicatrice au front","On n'a pas de photo de lui.",[[792,278,1140,375],[845,396,1050,420]]),
  ('depart','lieu','Le départ',"Incorporé au 1er Rég[imen]t d'Infanterie à compter du 5 Décembre 1885","",[[215,705,725,738],[215,742,770,764]]),
  ('caporal','parent','Caporal',"Caporal le 6 Juin 1886","Six mois après son arrivée.",[[365,785,690,808]]),
  ('conge','lieu','Le retour',"Envoyé en Congé le 12 [septem]bre 1888","Le tampon du mois se lit mal. Il repart avec un certificat de bonne conduite.",[[265,860,630,880]]),
  ('villages','lieu','Ses adresses',"Saulchery, Charly, Saulchery, Viels-Maisons, Montmirail","Il est à Montmirail en mai 1909. Son fils René y naît en juillet.",[[790,1075,1110,1195]]),
  ('libre','lieu','Libéré',"Libéré du service militaire le 1er Octobre 1910","Il a 46 ans.",[[230,1608,570,1632]])],
 ["{nom|Hardi, Émile Ernest, né le 14 Avril 1864 à Blesmes}, résidant à Saulchery, profession de {metier|Vigneron}, fils de Jean Baptiste et de Bourgogne Marie Julie. N° 6 de tirage dans le canton de Charly. {portrait|Cheveux et sourcils bruns, yeux bruns, front ordinaire, nez moyen, bouche grande, menton à fossette, visage ovale, 1 m 70. Cicatrice au front}.",
  "{depart|Incorporé au 1er Rég[imen]t d'Infanterie à compter du 5 Décembre 1885} comme appelé à l'activité. {caporal|Caporal le 6 Juin 1886}. Passé au 145e Rég[imen]t d'Infanterie (…). {conge|Envoyé en Congé le 12 [septem]bre 1888} en attendant son passage dans la Réserve. A reçu un certificat de bonne conduite.",
  "Localités successives habitées : {villages|juillet 1885, Saulchery ; 2 mai 1892, Charly ; 18 [septem]bre 1904, Saulchery ; 5 janvier 1909, Viels-Maisons ; 29 mai 1909, Montmirail}. {libre|Libéré du service militaire le 1er Octobre 1910}."],
 k=3079/1900,date='1884-1910',lieu='Soissons (Aisne)',apports=[['Lu',"Son service, son portrait et ses cinq adresses."],['Lecture incertaine',"Le mois du retour, en 1888."]])
page('felix-lhermitte-fiche','registre-matricule-felix-emile-lhermitte-1866',MG%'lhermitte'+'Registre-Matricule-Felix-Emile-Lhermitte-1866(frere-Angele)-1R2_0701-matricule157.jpg',"La fiche de Félix Émile, chasseur à cheval",[110,90,1140,1672],R1+"Félix Émile, l'aîné d'Angèle, passe de la ferme aux chevaux, puis à Paris.",
 [('nom','epoux','Félix Émile',"Lhermitte, Félix Émile, né le 14 Mars 1866 à Nanteuil Vichel","",[[185,95,590,205],[245,215,470,240],[150,314,650,338]]),
  ('metier','epoux','Son métier',"Manouvrier, garçon d'écurie","Le second métier est ajouté au crayon.",[[495,398,805,425]]),
  ('chasseur','parent','Le 14e chasseurs',"Incorporé au 14e Régiment de Chasseurs à compter du 3 Octobre 1887","Un régiment de cavalerie légère. Il y reste trois ans.",[[180,748,758,795]]),
  ('conge','lieu','Le retour',"Envoyé le 24 Septembre 1890 en congé","",[[248,848,670,866]]),
  ('paris','lieu','Paris',"Levallois-Perret, puis Paris, rue de Berri, rue des Acacias, rue du Renard","Quatre adresses en sept ans. La rue de Berri donne sur les Champs-Élysées.",[[765,1142,1090,1230]]),
  ('neuilly','lieu','Neuilly',"Neuilly-sur-Seine, 82 rue de Longchamp, puis 144 avenue de Neuilly","",[[765,1236,1090,1296]]),
  ('libre','lieu','Libéré',"Libéré du service militaire le 1er Octobre 1912","Deux ans avant la guerre. À 48 ans, il ne sera pas rappelé.",[[195,1645,560,1670]])],
 ["{nom|Lhermitte, Félix Émile, né le 14 Mars 1866 à Nanteuil Vichel}, profession de {metier|Manouvrier, garçon d'écurie}, fils d'Émile Victor et de Prévost Félicité Angélique. 1 m 63.",
  "{chasseur|Incorporé au 14e Régiment de Chasseurs à compter du 3 Octobre 1887}, comme appelé à l'activité. Chasseur de 1re classe le 14 février 1889. {conge|Envoyé le 24 Septembre 1890 en congé} en attendant son passage dans la Réserve. A reçu un certificat de bonne conduite.",
  "Localités successives habitées : juillet 1887, Nanteuil Vichel. {paris|29 mai 1894, Levallois Perret, rue de Lorraine ; 11 avril 1895, Paris, 16 [ou 15] r[ue] de Berri ; 14 avril 1896, Paris, 51 r[ue] des Acacias ; 3 février 1901, Paris, 19 r[ue] du Renard}. {neuilly|3 mars 1904, Neuilly sur Seine, 82 rue de Longchamps ; 17 janvier 1906, Neuilly s[ur] Seine, 144 avenue de Neuilly}. {libre|Libéré du service militaire le 1er Octobre 1912}."],
 k=3068/1900,date='1886-1912',lieu='Soissons (Aisne)',apports=[['Lu',"Son régiment et ses adresses."],['Lecture incertaine',"Quelques numéros de rue."],['Supposé',"Qu'il s'occupait de chevaux à Paris aussi. La fiche dit « garçon d'écurie », sans date."]])
AV=MG%'aime'+'Registre-Matricule-Henri-Victor-Aime-1881(frere-Julie)-1R138-2-vue%s.jpg'
f,c,A_,B_,C_=Q('Matricule-Henri-Victor-Aime-complet.jpg',[AV%538,AV%539,AV%539],3058/1900,[(148,90,1180,1112),(148,1026,1180,1226),(148,1338,1180,1646)])
page('henri-aime-fiche','registre-matricule-henri-victor-aime-1881',f,"La fiche d'Henri Victor, gazé en septembre 1918",c,R1+"Celle d'Henri Victor compte plus de quatre ans de guerre.",
 [('nom','epoux','Henri Victor',"Aimé, Henri Victor, né le 15 Juin 1881 à Saint Genest Lachamp, cultivateur","",[A_(325,98,540,158),A_(250,164,405,188),A_(180,262,710,286)]),
  ('portrait','temoin','Son portrait',"sourcils blonds, yeux roux, 1 m 63","",[A_(804,268,1130,365)]),
  ('service','lieu','Le service',"arrivé au Corps le 15 Novembre 1902 ; Envoyé dans la disponibilité le 23 Septembre 1905","Trois ans au 16e régiment de chasseurs, à cheval.",[A_(205,692,785,714),A_(212,750,800,774)]),
  ('rappel','parent','La mobilisation',"Rappelé à l'activité (…) arrivé au 15e Escadron du Train le 4 Août 1914","Le train transporte les vivres, les munitions et les blessés.",[B_(200,1056,738,1080)]),
  ('armees','lieu','Toute la guerre',"Aux armées du 7 août 1914 au 11 novembre 1918","Du premier mois au dernier jour.",[C_(215,1532,610,1552)]),
  ('gaz','parent','Le gaz',"Intoxication par gaz le 2 septembre 1918. Évacué le 3 septembre 1918, sorti de l'hôpital le 9 septembre 1918","Dix semaines avant l'armistice.",[C_(212,1594,555,1616),C_(212,1617,710,1642)]),
  ('retour','lieu','Le retour',"en congé illimité (…) 26 février 1919. Se retire à Combe de Mars (Ardèche)","La ferme de ses parents.",[C_(195,1390,715,1416),C_(195,1440,665,1470)]),
  ('refus','temoin','Deux fois, pas assez',"inval[idité] inf[érieure] à 10 %, (…) Com[mission] de réforme de Nîmes du 24 Mars 1920 (…) du 18 Juin 1921","Il dit qu'il garde des séquelles du gaz et des douleurs dans la poitrine. En dessous de 10 %, il n'y a pas de pension.",[B_(198,1084,732,1222)]),
  ('pension','parent','La pension proposée',"Proposé pour pension temporaire, invalidité 10 %, par la C[ommission de] R[éforme] de Valence du 20 juin 1928, pour conjonctivite consécutive à une intoxication par gaz","Dix ans après, on reconnaît enfin que le gaz a abîmé ses yeux.",[A_(195,798,802,870)]),
  ('ancien','lieu','Un ancien gazé',"proposé pour pension temporaire, invalidité 10 %, (…) du 28 Juillet 1930, pour « Légère conjonctivite chez un ancien gazé (…), bon état général »","Il a 49 ans. Ses poumons vont bien.",[A_(195,972,802,1098)]),
  ('carte','epoux','Combattant',"certif[icat] combattant 25-5-29","",[C_(808,1340,1062,1366)])],
 ["{nom|Aimé, Henri Victor, né le 15 Juin 1881 à Saint Genest Lachamp, cultivateur}, fils d'Aimé Henri et de Monteil Julie Victoire. {portrait|sourcils blonds, yeux roux, front large, nez pointu, bouche moyenne, menton rond, visage large, 1 m 63}.",
  "Mis en route et {service|arrivé au Corps le 15 Novembre 1902}, chasseur de 2e classe. {service|Envoyé dans la disponibilité le 23 Septembre 1905}. Certificat de bonne conduite : accordé. Maintenu service armé. {pension|Proposé pour pension temporaire, invalidité 10 %, par la C[ommission de] R[éforme] de Valence du 20 juin 1928, pour : « Conjonctivite consécutive à une intoxication par gaz} (…). Pas de séquelles pulmonaires d'intoxication par gaz » (…). Maintenu service armé, {ancien|proposé pour pension temporaire, invalidité 10 %, par la C.R. de Valence du 28 Juillet 1930, pour « Légère conjonctivite chez un ancien gazé. Pas de symptômes pathologiques pulmonaires chez un ancien gazé, bon état général »}.",
  "{rappel|Rappelé à l'activité par décret de mobilisation générale du 1er Août 1914, arrivé au 15e Escadron du Train le 4 Août 1914}. {refus|Maintenu service armé, inval[idité] inf[érieure] à 10 %, s[ur] pièces, par la Com[mission] de réforme de Nîmes du 24 Mars 1920. Maintenu service armé, inv[alidité] inférieure à 10 % (…) par la C[ommissi]on de réf[orme] de Nîmes du 18 Juin 1921, pour : « Allégat[ion de] séquelles [d']intoxication par gaz, conjonctivité légère (…), se plaint de douleurs thoraciques »}.",
  "Parti aux armées le 7 août 1914 (…). Mis {retour|en congé illimité de démob[ilisati]on, le 26 février 1919 (…). Se retire à Combe de Mars (Ardèche)}. Campagne c[ontre l']Allemagne : (…) {armees|Aux armées du 7 août 1914 au 11 novembre 1918} (…). Blessure : {gaz|Intoxication par gaz le 2 septembre 1918. Évacué le 3 septembre 1918, sorti de l'hôpital le 9 septembre 1918}. {carte|Certif[icat] combattant 25-5-29}."],
 date='1901-1930',lieu='Privas (Ardèche)',mots=[['Train des équipages',"Les soldats qui transportent les vivres, le matériel et les blessés, à cheval ou en voiture."],['Commission de réforme',"Les médecins militaires qui examinent les anciens soldats et fixent leur taux d'invalidité."]],
 apports=[['Lu',"Les dates, les unités, le gaz, le retour et les quatre commissions."],['Pas trouvé',"L'endroit où il a été gazé. La fiche dit que la pension est proposée, pas qu'elle a été versée."]],aide="Trois morceaux de la même fiche, mis bout à bout.")
page('auguste-dagois-fiche','registre-matricule-auguste-dagois-1882',MG%'dagois'+'Registre-Matricule-Auguste-Dagois-1882(neveu-Catherine)-2R624-vue443.jpg',"La fiche d'Auguste, quatre ans aux munitions",[98,20,1172,1665],R1+"Auguste est le fils de Gilbert le cadet, donc le cousin des six frères Auvity.",
 [('nom','epoux','Auguste',"Dagois, Auguste, né le 18 Août 1882 à Préveranges","",[[165,75,550,130],[195,138,335,162],[160,238,600,260]]),
  ('parents','parent','Ses parents',"fils de Gilbert et de Gerboulon Anne","",[[150,350,680,375]]),
  ('soutien','epoux','Soutien de famille',"Bon. Dispensé, soutien de famille","Il ne fait que dix mois de service au lieu de trois ans.",[[125,528,695,556]]),
  ('depart','parent','Le départ',"Aux armées, 4e C[ompagn]ie du 8e Train, le 4-8-14","Il est aux armées dès le deuxième jour de la guerre.",[[160,1102,630,1126]]),
  ('munitions','lieu','Les munitions',"Parti aux armées, 12e S.M.A. du 1er R.A.C., le 17-10-15 ; 210e R.A.C., 23e S.M.A., le 1-4-17","Ces sections portent les obus de l'arrière jusqu'aux canons.",[[160,1170,770,1192],[160,1204,700,1230]]),
  ('medailles','parent','Ses médailles',"Médaille Commémorative française de la Grande Guerre ; Médaille de la Victoire","",[[235,845,680,890],[235,908,690,955]]),
  ('campagnes','lieu','Le compte des jours',"Armées : du 4-8-14 au 26-9-15 ; du 17-10-15 au 11-11-18","Trois semaines de dépôt seulement, à l'automne 1915.",[[775,1270,1180,1295],[775,1326,1180,1350]]),
  ('enfants','epoux','Père de famille',"comme père de 2 enfants","En 1923, l'armée le range avec des hommes plus âgés, parce qu'il a deux enfants.",[[195,1456,450,1478]]),
  ('chez','lieu','Le retour',"Se retire à Préveranges","",[[775,1072,1040,1096]])],
 ["{nom|Dagois, Auguste, né le 18 Août 1882 à Préveranges}, cultivateur, {parents|fils de Gilbert et de Gerboulon Anne}. 1 m 60, yeux bleus. {soutien|Bon. Dispensé, soutien de famille}. Soldat de 2e classe le 14 novembre 1903. Envoyé en congé le 24 septembre 1904.",
  "Rappelé à l'activité par l'ordre de mobilisation générale du 1er août 1914. Arrivé au corps le 3-8-14. {depart|Aux armées, 4e C[ompagn]ie du 8e Train, le 4-8-14}. Rentré au Dépôt le 27-9-15. Passé au 1er R.A.C. (…) {munitions|Parti aux armées, 12e S.M.A. du 1er R.A.C., le 17-10-15. Passé aux armées au 210e R.A.C., 23e S.M.A., le 1-4-17}. Passé P.A.D. 169, 22e S.M.A., le 6-7-1917.",
  "Campagnes contre l'Allemagne : {campagnes|Armées, du 4-8-14 au 26-9-15 (…) ; Armées, du 17-10-15 au 11-11-18} (…). Décorations : {medailles|Médaille Commémorative française de la Grande Guerre ; Médaille Commémorative Interalliée dite « Médaille de la Victoire »}. {chez|Se retire à Préveranges}. Rattaché à la classe de mob[ilisation] 1898 le 30 sept[embre] 1923 {enfants|comme père de 2 enfants}."],
 k=2500/1900,date='1902-1931',lieu='Bourges (Cher)',mots=[['S.M.A.',"Section de munitions d'artillerie."],['R.A.C.',"Régiment d'artillerie de campagne."]],
 apports=[['Lu',"Ses unités, ses dates, ses médailles et ses deux enfants."],['Recoupé',"Le recensement de 1891 le montre à Villeneuve, chez Gilbert et Anne, avec son grand-père Jean."]])
f,c,A_=Q('Matricule-Pierre-Auguste-Pourchy.jpg',MG%'pourchy'+'Registre-Matricule-Pierre-Auguste-Pourchy-1869(neveu-Jean-Auguste)-1R966-vue200.jpg',4520/1900,[(160,115,1175,1765)])
page('auguste-pourchy-fiche','registre-matricule-pierre-auguste-pourchy-1869',f,"La fiche de Pierre Auguste, soldat à 48 ans",c,R1+"Pierre Auguste a 44 ans en août 1914. L'armée le garde encore quatre ans, loin du front puis de retour dans un régiment.",
 [('nom','epoux','Pierre Auguste',"Pourchy, Pierre Auguste, né le 22 Novembre 1869 à Agnielles","",[A_(225,125,505,208),A_(240,216,455,242),A_(185,318,605,342)]),
  ('parents','parent','Ses parents',"fils de Pierre et d'Eugénie Dumas","Cette fiche prouve qui est sa mère.",[A_(172,424,690,450)]),
  ('aine','epoux','Sept enfants',"Bon. Dispensé, Aîné de sept enfants","",[A_(290,608,705,658)]),
  ('voies','parent','Garder les voies',"détaché aux G.V.C. de Montélimar le 15 avril [1915]","Des hommes trop âgés pour les tranchées surveillent les rails et les ponts.",[A_(222,1552,735,1580)]),
  ('poudre','lieu','La poudrerie',"Détaché à l'Atelier de Construction de Lyon le 11 janvier 1916. Passé à la Poudrerie Nationale de S[ain]t-Chamas le 9 juillet 1916","On y fabrique des explosifs, au bord de l'étang de Berre.",[A_(222,1100,738,1172)]),
  ('ferme','epoux','Renvoyé à sa ferme',"Renvoyé provisoirement dans ses foyers (…) mars 1917 comme propriétaire exploitant","Le pays manque de bras pour les récoltes.",[A_(365,1152,738,1192)]),
  ('r141','parent','De nouveau soldat',"Passé au 141e Rég[imen]t d'Infanterie le 10 Novembre 1917","Il va avoir 48 ans.",[A_(222,1194,738,1236)]),
  ('adresses','lieu','Ses adresses',"Salon, Pierrevert, Manosque, Lurs, Pierrevert, Salon","Il a quitté la montagne d'Agnielles pour la Provence, comme son grand-père berger.",[A_(808,1112,1130,1345)]),
  ('pension','parent','Une pension proposée',"Dégagé d'obligations militaires et proposé pour pension temp[orai]re de 20 %","Une croix renvoie à la note du dessus.",[A_(652,1243,730,1264),A_(228,1265,750,1291)]),
  ('reforme','temoin','La commission de réforme',"C[ommissi]on de Réforme de Marseille du 16 Septembre 1920, pour « dyspepsie gastro-intestinale »","Des troubles de l'estomac et de la digestion. Il a 50 ans.",[A_(226,928,794,994)])],
 ["{nom|Pourchy, Pierre Auguste, né le 22 Novembre 1869 à Agnielles}, cultivateur, {parents|fils de Pierre et d'Eugénie Dumas}, domiciliés à Agnielles. 1 m 63. {aine|Bon. Dispensé, Aîné de sept enfants}. Incorporé à compter du 11 Novembre 1890 (…). Envoyé en congé le 23 septembre 1891.",
  "Rappelé à l'activité par ordre de mobilisation générale. Arrivé au 112e Rég[imen]t t[erritori]al [d']Inf[anter]ie le 3 août 1914. Renvoyé le 30 août 1914. Rappelé (…) pour être {voies|détaché aux G.V.C. de Montélimar le 15 avril 1915}. {poudre|Détaché à l'Atelier de Construction de Lyon le 11 janvier 1916. Passé à la Poudrerie Nationale de S[ain]t Chamas le 9 juillet 1916}. {ferme|Renvoyé provisoirement dans ses foyers le 15 [?] mars 1917 comme propriétaire exploitant}. {r141|Passé au 141e Rég[imen]t d'Inf[anter]ie le 10 Novembre 1917}. Renvoyé dans ses foyers (…) novembre 1918. {pension|Dégagé d'obligations militaires et proposé pour pension temp[orai]re de 20 %} : {reforme|C[ommissi]on de Réforme de Marseille du 16 Septembre 1920, pour « dyspepsie gastro-intestinale »}.",
  "Localités successives habitées : {adresses|1896, Salon ; 7 janvier 1899, Pierrevert ; 30 septembre 1899, Manosque ; octobre 1901, Lurs, camp[agne] de la G[ran]de Bastide ; 22 mai 1910, Pierrevert ; 23 juin 1913, Salon, q[uart]ier de Richebois}."],
 date='1889-1920',lieu='Gap (Hautes-Alpes)',mots=[['G.V.C.',"Garde des voies de communication."],['Régiment territorial',"Un régiment d'hommes de 34 à 49 ans."],['Commission de réforme',"Les médecins militaires qui examinent les anciens soldats et fixent leur taux d'invalidité."]],
 apports=[['Lu',"Ses affectations, ses adresses et ses parents."],['Lecture incertaine',"Quelques jours et la date de 1913."],['Pas dit',"Si la pension a bien été versée."]])

# ---------- La blanchisserie de Maurice Lepreux, Étampes-sur-Marne (photos aériennes IGN, itinéraire de la grand-mère de Camille)
_ig='IGN, photos aériennes historiques, Remonter le temps';_li='https://remonterletemps.ign.fr'
d('blanchisserie-itineraire',F+'site/planches/Blanchisserie-Etampes-itineraire-annees-1950.jpg',"Le chemin de la blanchisserie",'Années 1950','Étampes-sur-Marne (Aisne)','maurice',[0,0,1121,996],
 "Une photo prise d'avion. Le trait rouge suit l'itinéraire donné de mémoire par la grand-mère de Camille.",
 [('pont','lieu','Le petit pont',"On vient de Château-Thierry et on passe au-dessus de la voie ferrée.","C'est l'avenue de Montmirail.",[[660,245,750,340]]),
  ('rue','temoin','À droite',"La première rue à droite : la rue de la Prairie.","Environ 240 mètres après le pont.",[[765,705,865,805]]),
  ('maison','epoux','La blanchisserie',"Une maison avec ses dépendances, sur la droite.","Environ 200 mètres après le virage. Plus loin, il n'y a plus de maison de ce côté jusqu'à la voie ferrée.",[[370,695,480,800]])],
 ["{pont|1. Le pont au-dessus de la voie ferrée.} {rue|2. La rue de la Prairie, à droite.} {maison|3. La maison, dans le cercle rouge.}","Le trait, les numéros et le cercle rouges ont été ajoutés sur la photo. Les distances sont mesurées à l'œil."],_ig,_li)
d('blanchisserie-avant-apres',F+'site/planches/Blanchisserie-Etampes-avant-apres-1971-1975-1992.jpg',"La maison, le chantier, la route",'1971-1992','Étampes-sur-Marne (Aisne)','maurice',[0,0,1840,600],
 "Le même endroit, vu d'avion à trois dates. Le cercle rouge entoure toujours l'emplacement de la maison.",
 [('a71','epoux','1971',"La maison est là, avec ses dépendances.","Autour, des champs et des jardins. La route n'existe pas.",[[362,332,490,460]]),
  ('a75','temoin','25 novembre 1975',"Le chantier s'arrête contre la maison.","La bande blanche, c'est la route en construction. La maison est encore debout.",[[620,365,1025,545]]),
  ('a92','lieu','31 octobre 1992',"La maison a disparu.","La route passe exactement à sa place.",[[1580,210,1710,340]])],
 ["{a71|1971.} {a75|1975.} {a92|1992.}","Les cercles rouges et les dates ont été ajoutés sur les photos."],_ig+', missions 2613-0111, 93PHQ6041 et 94PHQ4961',_li)

# ---------- Les branches nouvelles (25/12) : Uzest, Saumade, Rasteau, Crouzet, Dumery
BN='/mnt/project-files/site/pieces/branches/'
g=lambda X,Y,s:lambda x0,y0,x1,y1,h:b(X+s*x0,Y+s*y0,X+s*x1,Y+s*y1,round(h*s))
v=g(2300,150,1.276)
page('uzest-1848','naissance-angelique-uzest-1848',BN+'Naissance-Angelique-Uzest-Vitrolles-1848-vue3.jpg',"L'acte de naissance d'Angélique",[2330,60,4330,1500],
 "L'enfant s'appelle Angèle Therside. Le secrétaire a laissé un blanc à la place du nom de la mère, et ne l'a jamais rempli.",
 [('marge','temoin','Dans la marge',"N° 4. Naissance de Simon angèle thersside du 19 janvier","Le prénom du père est pris pour le nom de l'enfant.",[v(60,800,335,800,34),v(60,875,310,875,30),v(55,925,270,925,30),v(120,975,285,975,28)]),
  ('pere','parent','Le père',"uzes simon propriétaire domicilié en cette commune","Son vrai prénom est Jean Étienne. Simon est le prénom du grand-père, qui vit dans la même maison.",[v(1030,215,1580,195,30),v(370,290,725,275,28)]),
  ('nee','lieu','La naissance',"né ce jourd'hui à cinq heures du matin","",[v(480,350,1215,320,28)]),
  ('blanc','epoux','Le blanc',"et de (…) son épouse âgée de vingt-six ans","C'est ici qu'il manque le nom de la mère.",[v(690,398,1575,375,34)]),
  ('nom','epoux','Le prénom',"prénom de angèle thersside","Plus tard, on l'appellera Angélique Thercide, Angéline ou Thercide.",[v(385,535,930,510,34)]),
  ('signe','temoin','Le père ne signe pas',"excepté le père qui par nous requis de signer a déclaré ne le savoir","",[v(890,860,1575,855,28),v(370,925,1055,925,28)])],
 ["L'an mil huit cent quarante-huit (…), une heure de l'après-midi, par devant nous Joseph Rizoul [?], maire et officier de l'état civil de la commune de Vitrolles, canton de Barcillonnette, arrondissement de Gap, département des Hautes-Alpes, est comparu à la mairie {pere|uzes simon, propriétaire domicilié en cette commune}, lequel nous a présenté un enfant du sexe féminin, {nee|né ce jourd'hui à cinq heures du matin}, de lui déclarant, âgé de trente ans, {blanc|et de (…) son épouse, âgée de vingt-six ans}, et auquel il a déclaré vouloir donner le {nom|prénom de angèle thersside}.",
  "Les dites déclaration et présentation ont été faites en présence de Pierre Gautier, âgé de quarante-sept ans, et Fortuné Millou, âgé de trente-un ans (…). Et ont les témoins signé avec nous le présent, après que lecture en a été faite, {signe|excepté le père qui, par nous requis de signer, a déclaré ne le savoir}.",
  "En marge : {marge|N° 4. Naissance de Simon angèle thersside du 19 janvier}."],
 apports=[['Lu',"La date, l'heure, les prénoms et le nom du père."],['Prouvé ailleurs',"Le recensement de 1851 nomme les deux parents : Étienne Uzès et Élisabeth Grimaud."],['Lecture incertaine',"Le nom du maire."]])
v=g(0,0,1.5)
page('uzest-1851','recensement-1851-vitrolles-uzest',BN+'Recensement-1851-Vitrolles-famille-Uzest-vue3.jpg',"Le recensement de 1851 : Angélique a 3 ans",[60,960,1900,1620],
 "La page qui donne la réponse. Angélique vit avec ses parents, ses grands-parents et sa tante, au hameau Les Amieux.",
 [('lieu','lieu','Le hameau',"Les Amieux","",[[255,1068,360,1125]]),
  ('simon','parent','Le grand-père',"Uzès Simon, propriétaire cultivateur, 72 ans","Il meurt l'année suivante. Il était né à Esparron.",[v(485,757,1125,757,20)]),
  ('robert','parent','La grand-mère',"Robert Marie, sa femme, 60 ans","",[v(485,805,1125,805,20)]),
  ('etienne','epoux','Le père',"Uzès Étienne, leur fils, 28 ans","Le registre se trompe : il en a 31.",[v(485,850,1125,850,20)]),
  ('grimaud','epoux','La mère, enfin nommée',"Grimaud Élisabeth, sa femme, 40 ans","Les autres actes l'appellent Louise, ou Marie Louise.",[v(485,900,1125,900,20)]),
  ('ange','epoux','Angélique',"Uzès Angélique, leur fille, 3 ans","L'âge exact.",[v(485,945,1125,945,20)]),
  ('mag','temoin','La tante',"Uzès Magdeleine, sœur, 26 ans","",[v(485,992,1125,992,20)])],
 ["{lieu|Les Amieux}. {simon|Uzès Simon, propriétaire cultivateur, 72.} {robert|Robert Marie, sa femme, 60.} {etienne|Uzès Étienne, leur fils, 28.} {grimaud|Grimaud Élisabeth, sa femme, 40.} {ange|Uzès Angélique, leur fille, 3.} {mag|Uzès Magdeleine, sœur, 26.}"],
 apports=[['Prouvé',"Angélique est la fille d'Étienne Uzès, lui-même fils de Simon et de Marie Robert."],['Très probable',"Que cette Élisabeth soit la Louise Grimaud née à La Faurie en 1808."]])
v=g(1950,0,1.5)
page('uzest-1886','recensement-1886-saint-genis-pourchy',BN+'Recensement-1886-Saint-Genis-Pourchy-Uzest-vue3.jpg',"Le recensement de 1886 : le garde-barrière",[2330,2190,3700,2620],
 "Jean Auguste Pourchy garde un passage à niveau, à Saint-Genis. Sa femme et trois de leurs filles vivent avec lui.",
 [('auguste','epoux','Jean Auguste',"Pourchi Auguste, 45 ans, garde-barrière, chef de ménage","Il ferme la route quand un train arrive.",[v(300,1500,1015,1500,21)]),
  ('ange','epoux','Angélique',"Uzet Angéline, 38 ans, sa femme","38 ans en 1886 : née en 1848. C'est bien elle.",[v(300,1552,1015,1552,21)]),
  ('jose','parent','Joséphine',"Pourchi Joséphine, 12 ans","Elle épousera Jules Velay en 1896. Le registre lui donne un an de trop.",[v(300,1605,1015,1605,21)]),
  ('petites','parent','Ses sœurs',"Baptistine, 9 ans, et Augustine","L'âge d'Augustine est difficile à lire.",[v(300,1657,1015,1657,21),v(300,1705,1015,1705,21)])],
 ["{auguste|Pourchi Auguste, 45, garde-barrière, chef de ménage.} {ange|Uzet Angéline, 38, sa femme.} {jose|Pourchi Joséphine, 12, leur fille.} {petites|Pourchi Baptistine, 9. Pourchi Augustine.}"],
 mots=[['Garde-barrière',"La personne qui ouvre et ferme les barrières là où la route croise les rails. La famille logeait souvent dans une petite maison au bord de la voie."]],apports=[['Lu',"Les noms, les âges et le métier."],['Pas établi',"À quel passage à niveau ils vivaient."]])
v=g(2000,1150,1.1176)
page('saumade-1863','deces-suzanne-saumade-1863',BN+'Deces-Suzanne-Saumade-1863-vue2.jpg',"La mort de Suzanne Saumade",[2005,1250,3640,2140],
 "Onze mois avant le mariage de sa fille. Cet acte donne ce qui manquait : le nom de ses parents.",
 [('marge','epoux','La défunte',"N° 6. Saumade Suzanne","",[v(85,145,155,145,24),v(20,190,275,190,22)]),
  ('genin','temoin','Un voisin',"Genin Noël Louis, garanceur","Il travaille la garance, une plante dont la racine teint en rouge.",[v(1055,265,1375,262,22),v(285,332,435,330,20)]),
  ('bremond','temoin','Un autre voisin',"Bremond Louis Charles, concierge à l'usine de Beauport","",[v(890,315,1410,312,22),v(290,378,625,375,20)]),
  ('suz','epoux','Suzanne',"Saumade Suzanne, sans profession, âgée de cinquante-deux ans, née à Orange","Élisabeth Saumade est née à Orange, elle aussi.",[v(580,458,1390,450,26),v(295,515,870,503,22)]),
  ('par','parent','Ses parents',"fille de feu Jean Saumade et de défunte Jeanne Rouvier","Ce sont aussi les parents d'Élisabeth, la mère d'Antoine Roch Velay. Les deux femmes étaient sœurs.",[v(925,545,1405,537,24),v(300,607,720,600,22)]),
  ('usine','lieu','Où elle meurt',"dans sa maison d'habitation (…) à l'usine de Beauport","",[v(1130,588,1395,586,20),v(300,652,1410,632,22),v(305,695,445,692,20)])],
 ["L'an mil huit cent soixante-trois et le vingt-trois février, à neuf heures du matin, par devant nous Roland Jean Pierre, maire (…) de Vedènes, sont comparus (…) les sieurs {genin|Genin Noël Louis, garanceur}, âgé de quarante-un ans, et {bremond|Bremond Louis Charles, concierge à l'usine de Beauport}, âgé de trente-sept ans, (…) voisins de la défunte, lesquels nous ont déclaré que ce jourd'hui à deux heures du matin {suz|Saumade Suzanne, sans profession, âgée de cinquante-deux ans, née à Orange} et domiciliée en cette commune de Vedènes, épouse de Buisson Claude, {par|fille de feu Jean Saumade et de défunte Jeanne Rouvier}, en leur vivant mariés, est décédée {usine|dans sa maison d'habitation, sise sur le territoire de cette commune à l'usine de Beauport}.",
  "En marge : {marge|N° 6. Saumade Suzanne}."],
 mots=[['Garanceur',"Un ouvrier de la garance, la grande culture du Vaucluse à cette époque. Elle colorait les pantalons rouges des soldats."],['Feu, défunte',"Déjà mort, déjà morte."]],
 apports=[['Prouvé',"Suzanne et Élisabeth Saumade ont les mêmes parents."],['Donc',"Antoine Roch Velay et Rosalie Buisson, mariés en 1864, étaient cousins germains."]])
v=g(1900,100,1.4)
page('berbiguier-1743','mariage-berbiguier-colombet-1743',BN+'Mariage-Antoine-Berbiguier-Marie-Magdelaine-Colombet-Orange-1743-06-18.jpg',"Un mariage à Orange en 1743",[2180,240,3640,2080],
 "Le curé d'Orange écrit en français. Il note que la mariée vient de Rasteau, et c'est ce mot qui mène au village.",
 [('ant','epoux','Le marié',"Antoine Berbeguié, ménager, âgé d'environ vingt-quatre ans","Le nom s'écrit de plusieurs façons.",[v(745,335,1180,335,24),v(240,378,1135,392,24)]),
  ('ppa','parent','Ses parents',"fils légitime d'Esprit Berbeguier, aussi ménager, ici présent, et d'Esprite Compayre","",[v(1000,440,1150,440,20),v(240,440,1135,440,24),v(240,488,960,495,24)]),
  ('mag','epoux','La mariée',"Marie Magdeleine Colombet, âgée d'environ vingt-quatre ans","",[v(370,555,1130,558,24),v(245,600,745,600,24)]),
  ('ppm','parent','Ses parents',"fille légitime de Christophle Colombet, ménager, ici présent, et de Magdeleine Chaumard","",[v(815,600,1160,602,22),v(240,655,1155,665,24),v(240,712,800,715,24)]),
  ('rast','lieu','Son village',"du lieu du Rasteau","À une vingtaine de kilomètres d'Orange.",[v(815,728,1200,740,24)]),
  ('tem','temoin','Les témoins',"Bonnefoy, maître chirurgien ; Jousserand, cocher ; Donadieu, cavalier de la maréchaussée ; Reynaud, maître cordonnier","La maréchaussée est l'ancêtre de la gendarmerie.",[v(240,985,1125,985,24),v(230,1038,1165,1042,24),v(235,1090,1150,1095,24),v(230,1145,480,1145,22)]),
  ('ill','epoux','Ils ne signent pas',"les parties illitérées","Les mariés ne savent pas écrire.",[v(1075,1145,1165,1145,22),v(235,1195,545,1200,24)])],
 ["Le jour et an que dessus, après deux publications faites ici et une au Rasteau (…), mariage a été célébré, selon la forme de la s[ain]te Église, entre {ant|Antoine Berbeguié, ménager, âgé d'environ vingt-quatre ans}, {ppa|fils légitime d'Esprit Berbeguier, aussi ménager, ici présent, et d'Espritte Compayre}, de cette ville d'une part, et {mag|Marie Magdeleine Colombet, âgée d'environ vingt-quatre ans}, {ppm|fille légitime de Christophle Colombet, ménager, ici présent, et de Magdeleine Chaumard}, {rast|du lieu du Rasteau}, d'autre (…).",
  "Présents les parents et amis, s[ieu]r Joseph {tem|Bonnefoy, m[aîtr]e chirurgien, Pierre Jousseran, cocher (…), s[ieu]r Jacques Donadieu, cavalier de la maréchaussée, s[ieu]r Louis Reynaud, m[aîtr]e cordonnier}, témoins requis et soussignés, {ill|les parties illitérées}."],
 mots=[['Ménager',"En Provence, un paysan qui possède sa terre et vit de sa récolte."]],
 apports=[['Lu',"Les noms des mariés et de leurs quatre parents."],['Très probable',"Qu'Esprite Berbiguier, baptisée deux ans plus tard, soit la femme de Jacques Velay."]])
v=g(2700,0,1.934)
page('rasteau-1706','mariage-colombet-chaumard-1706',BN+'Mariage-Christophe-Colombet-Magdeleine-Chaumard-Rasteau-1706-11-23.jpg',"Un mariage en latin en 1706",[2800,2530,5290,3760],
 "À Rasteau, le curé écrit en latin et transforme les prénoms : Christophe devient Christophorus, et Esprit devient Spiritus.",
 [('date','lieu','La date',"Anno quo supra et die vigesima tertia novembris","« L'an ci-dessus et le vingt-troisième jour de novembre. » L'an, c'est 1706.",[v(290,1370,1305,1370,28),v(325,1435,810,1440,26)]),
  ('chr','epoux','Le marié',"Christophorum Colombet","Christophe Colombet. Il a 32 ans.",[v(1025,1500,1300,1515,28),v(315,1545,640,1545,26)]),
  ('pc','parent','Ses parents',"filium Spiritus et quondam Margaretae Bremond","« Fils d'Esprit et de feue Marguerite Bremond. »",[v(655,1548,1300,1550,30),v(320,1600,890,1600,28)]),
  ('mag','epoux','La mariée',"Magdalenam Chaumard","Magdeleine Chaumard. Elle a 16 ans.",[v(1090,1625,1300,1632,26),v(315,1655,690,1645,28)]),
  ('pm','parent','Ses parents',"filiam Francisci et Clementiae Fauriol","« Fille de François et de Clémence Fauriol. »",[v(700,1660,1260,1675,30),v(315,1715,655,1715,28)]),
  ('cure','temoin','Le curé',"sic Chabrand curatus","Le curé Chabrand. L'encre s'efface.",[v(645,1888,1210,1888,28)]),
  ('crayon','temoin','Au crayon',"Colombet + Chaumard","Un lecteur a noté les noms dans la marge, bien plus tard.",[v(65,1382,275,1382,24),v(60,1485,280,1485,24)])],
 ["{date|Anno quo supra et die vigesima tertia novembris} celebratum fuit matrimonium per et inter {chr|Christophorum Colombet}, {pc|filium Spiritus et quondam Margaretae Bremond}, et inter {mag|Magdalenam Chaumard}, {pm|filiam Francisci et Clementiae Fauriol}, tribus factis publicationibus, nullo detecto impedimento canonico (…), {cure|sic Chabrand curatus}. En marge : {crayon|Colombet + Chaumard}.",
  "En français : l'an ci-dessus et le vingt-troisième jour de novembre a été célébré le mariage entre Christophe Colombet, fils d'Esprit et de feue Marguerite Bremond, et Magdeleine Chaumard, fille de François et de Clémence Fauriol, après trois publications, sans qu'aucun empêchement ait été découvert."],
 mots=[['Quondam',"« Autrefois », en latin. Placé devant un nom, il veut dire que la personne est morte."]],apports=[['Prouvé',"Les parents des deux mariés."],['Recoupé',"Les baptêmes de Christophe, en 1674, et de Magdeleine, en 1690, sont dans les registres du même village."]])
v=g(0,0,1.464)
page('crouzet-1857','mariage-crouzet-kangles-1857',BN+'Mariage-Louis-Crouzet-Kangles-Rodez-1857-vue8.jpg',"Le mariage des parents de Delphine",[90,120,1960,2700],
 "À Rodez, le 11 novembre 1857. Cette page donne le vrai nom de la mère de Delphine et ramène l'arbre d'une génération en arrière.",
 [('louis','epoux','Le marié',"Louis Crouzet, militaire retraité","Il a 26 ans. Il a perdu l'usage d'un membre à l'armée et touche une pension depuis août 1856.",[v(1070,215,1290,215,20),v(350,265,565,262,20)]),
  ('ne','lieu','Sa naissance',"né à Saint-Laurent-d'Olt le vingt-huit septembre mil huit cent trente et un","",[v(740,262,1280,258,20),v(345,300,790,298,20)]),
  ('pl','parent','Ses parents',"Louis Crouzet, charpentier (…) et Marguerite Aldebert","",[v(1125,298,1315,298,20),v(345,342,560,342,20),v(395,385,680,385,20)]),
  ('marie','epoux','La mariée',"Marie Kangle, couturière, domiciliée à Rodez","Kangle ici, Kanglès ailleurs. À Lucy-le-Bocage, en 1882, on avait lu Kunglas.",[v(530,450,1310,445,22)]),
  ('pm','parent','Ses parents',"Antoine Kangle, menuisier, et Marie Lacas","Tous deux sont présents.",[v(760,540,1310,540,20),v(365,590,590,590,20)]),
  ('tem','temoin','Les témoins',"Malaterre, coiffeur ; Marty, menuisier ; Périer, marchand de bois ; Druilhe, cordonnier","Un menuisier et un marchand de bois : les relations de travail du père de la mariée, sans doute.",[v(945,1345,1310,1342,20),v(690,1378,1100,1376,20),v(450,1412,1025,1412,20),v(440,1450,760,1448,20)]),
  ('sig','temoin','La signature de Louis',"Crouzet","Louis sait écrire. Marie, non.",[v(505,1695,655,1690,28)])],
 ["L'an mil huit cent cinquante-sept, le onze du mois de novembre, à cinq heures du soir, (…) sont comparus {louis|Louis Crouzet, militaire retraité}, domicilié et {ne|né à S[ain]t-Laurent-d'Olt le vingt-huit septembre mil huit cent trente un}, fils légitime et majeur de {pl|Louis Crouzet, charpentier}, domicilié à S[ain]t-Laurent-d'Olt, ici présent et consentant, {pl|et de Marguerite Aldebert}, sans profession (…).",
  "Et {marie|Marie Kangle, couturière, domiciliée à Rodez}, née à S[ain]t-Laurent-d'Olt le dix décembre mil huit cent trente-huit, fille légitime et mineure d'{pm|Antoine Kangle, menuisier, et de Marie Lacas}, domiciliés à Rodez, ici présents et consentants.",
  "(…) en présence de {tem|Eugène Malaterre, coiffeur, Laurent Marty, menuisier, Barthélemy Périer, marchand de bois, et Jean Druilhe [?], cordonnier} (…). Lesquels (…) ont signé avec nous, sauf l'épouse, le père de l'époux et la mère de l'épouse qui ont déclaré ne savoir. {sig|Crouzet}."],
 apports=[['Prouvé',"Les quatre parents, tous nommés."],['Supposé',"La raison de sa retraite militaire si jeune."]])
v=g(1000,0,.7143)
page('dumery-1827','mariage-dumery-trompat-1827',BN+'Mariage-Jean-Dumery-Trompat-1827-Part2-vue134.jpg',"Deux Jean Dumery sur la même page",[1015,45,1905,1310],
 "En haut, la fin du mariage de Jean Dumery et de Gilberte Trompat. En bas, celui de l'autre Jean Dumery, son demi-frère, avec Marie Trompat, la sœur de Gilberte.",
 [('gil','epoux','La mariée',"Et Gilberte Trompat, née au moulin de Malleret","L'ancêtre de Camille. Elle a 18 ans.",[v(885,103,1050,95,24),v(290,180,580,170,26)]),
  ('meun','parent','Ses parents',"fille de Claude Trompat, meunier, et d'Anne Agenin","Ils vivent au moulin.",[v(925,193,1150,180,24),v(285,280,775,260,26)]),
  ('sig','temoin','Elle signe',"gilberte trompat","Les mariés, les pères et les témoins ne savent pas écrire. Elle, si.",[v(530,1350,865,1310,36)]),
  ('marge','epoux','L’autre mariage',"10. Jean Dumeri et Marie Trompat","L'acte n° 9 porte le nom de Jean Dumeri et Gilberte Trompat.",[v(45,1470,300,1455,26),v(45,1545,300,1530,26)]),
  ('autre','parent','L’autre Jean',"jean dumeri, cultivateur, né au village de Chazeix (…) le dix-sept fructidor an treize","Né en septembre 1805, deux ans avant son frère.",[v(725,1512,1245,1480,24),v(330,1607,1135,1540,26)]),
  ('mere','parent','Une autre mère',"de feue Marie Naboudet, décédée (…) le vingt-deux octobre mil huit cent six","Le père s'est remarié. Un an plus tard naît un second garçon, et on l'appelle encore Jean.",[v(1105,1592,1240,1580,24),v(330,1702,1250,1627,26),v(330,1748,440,1738,24)])],
 ["(…) d'une part. {gil|Et Gilberte Trompat, née au moulin de Malleret}, commune du même nom, le neuf septembre mil huit cent huit, {meun|fille de Claude Trompat, meunier, et d'Anne Agenin}, ici présents et consentants, demeurant ensemble au moulin du Gros Leroux [?] (…). Témoins qui ont, avec ledit Jean Dumeri comparant et autres susnommés, déclaré ne savoir signer, et ladite Gilberte Trompat signé avec nous. {sig|gilberte trompat}.",
  "{marge|10. Jean Dumeri et Marie Trompat.} L'an mil huit cent vingt-sept et le vingt-six février, onze heures du matin, (…) sont comparus {autre|Jean Dumeri, cultivateur, né au village de Chazeix, commune de Lavaufranche, le dix-sept fructidor an treize}, fils d'autre Jean Dumeri, propriétaire cultivateur, ici présent et consentant, et {mere|de feue Marie Naboudet, décédée audit village de Chazeix le vingt-deux octobre mil huit cent six} (…)."],
 apports=[['Prouvé',"Les deux mariages, le même matin, à une heure d'écart."],['Lecture incertaine',"Le nom du moulin."]])
# Saumade, de Claret à Pompignan
v=g(160,90,.51)
page('claret-1795','mariage-saumade-bonhomme-1795',BN+'Mariage-Joseph-Jacques-Saumade-Bonhomme-1795-vue116.jpg',"Le père écrit le mariage de son fils",[150,80,1185,1000],
 "Le père du marié et l'homme qui écrit l'acte sont une seule et même personne. Il dit « moi », puis parle de lui comme d'un autre.",
 [('date','temoin','La date',"huit messidor, troisième année de la République","Le 26 juin 1795. La Révolution a changé le calendrier.",[v(375,95,1770,125,62)]),
  ('moi','parent','Celui qui écrit',"par devant moi, Joseph Saumade, officier public","Il est menuisier. La commune l'a élu pour tenir les registres, que les curés tenaient avant lui.",[v(355,197,1640,228,66)]),
  ('marie','epoux','Le marié',"Joseph Jacques Saumade, âgé de vingt-deux [ans], menuisier","",[v(1590,548,1925,565,60),v(65,605,1180,640,62)]),
  ('pere','parent','Le père du marié',"fils de Joseph Saumade, âgé de quarante-cinq ans, menuisier","C'est toujours lui. Il avait 46 ans.",[v(250,722,1755,768,62)]),
  ('mere','parent','La mère',"et de défunte Marie Dufour","Le nom est écrit « Dusfours ». Elle était déjà morte en 1793.",[v(1765,770,1945,778,58),v(65,825,455,840,60)]),
  ('elle','epoux','La mariée',"Françoise Bonhomme","Son père Étienne tisse le cadis, un drap de laine.",[v(910,862,1550,880,62)]),
  ('signe','parent','Le père signe',"Saumade, officier p[ublic]","",[v(1520,1655,1945,1665,75)]),
  ('fils','epoux','Le fils signe',"J. J. Saumade fils","",[v(270,1735,855,1742,90)])],
 ["Ce jourd'hui {date|huit messidor, troisième année de la République} française une et indivisible, {moi|par devant moi, Joseph Saumade, officier public}, membre du conseil général de la commune de Claret, département de l'Hérault, élu pour rédiger les actes de naissances, mariages et décès des citoyens, sont comparus dans la maison commune pour contracter mariage entre {marie|Joseph Jacques Saumade, âgé de vingt et deux [ans], menuisier}, domicilié de la municipalité de Claret, {pere|fils de Joseph Saumade, âgé de quarante-cinq ans, menuisier}, {mere|et de défunte Marie Dusfours}, d'une part, et {elle|Françoise Bonhomme}, âgée de vingt [… ?] ans, fille d'Étienne Bonhomme (…) et de défunte Jeanne Nougaret (…).",
  "Témoins : François Ollivier, tisserand de cadis, Jean Roussel, cultivateur, Joseph Jean, facturier en laine, André Carrière, cultivateur. (…) Moi, Joseph Saumade, après avoir fait lecture de l'acte (…).",
  "Signatures : Jean Roussel, {signe|Saumade, officier p[ublic]}, Carrière, {fils|J. J. Saumade fils}, Joseph Jean, Ollivier."],
 mots=[['Officier public',"La personne élue pour écrire les naissances, les mariages et les décès. Depuis la fin de 1792, ce n'est plus le travail du curé."],['Cadis',"Un drap de laine épais et bon marché, tissé dans les Cévennes et le Gévaudan."]],
 apports=[['Prouvé',"Joseph Jacques est le fils de Joseph Saumade et de Marie Dufour. L'acte de décès de Jean, à Orange, nomme les mêmes parents."],['Lecture incertaine',"L'âge exact de la mariée."]])
v=g(1120,430,.505)
page('pompignan-1709','bapteme-marc-antoine-saumade-1709',BN+'Bapteme-Marc-Antoine-Saumade-1709-vue28.jpg',"Un baptême pendant le grand hiver",[1115,430,2130,685],
 "D'habitude, on baptise un enfant dans les jours qui suivent sa naissance. Cette fois, le curé explique pourquoi on a attendu.",
 [('ne','epoux','La naissance',"Le vingt et un janvier 1709 est né Marc Antoine Saumade","",[v(480,105,1955,195,46)]),
  ('par','parent','Les parents',"fils d'Antoine et Marie Granier sa femme","",[v(445,165,1640,215,44)]),
  ('temps','lieu','Le mauvais temps',"a été baptisé le vingt-neuf, à cause du mauvais temps","Huit jours d'attente, au plus froid de l'hiver de 1709.",[v(1670,235,1955,248,42),v(465,218,1600,265,46)]),
  ('marc','temoin','Le parrain',"son parrain Marc Saumade, de Galargues le Petit","Un parent, sans doute. Le lien n'est pas connu.",[v(1620,275,1930,295,42),v(455,268,1500,308,46)]),
  ('signe','parent','Le père et le parrain signent',"Saumade, Saumade","Les deux hommes savent écrire.",[v(1235,410,1490,418,70),v(1615,430,1965,445,72)])],
 ["{ne|Le vingt-un janvier 1709 est né Marc Antoine Saumade}, {par|fils d'Antoine et Marie Granier sa femme}, {temps|a été baptisé le vingt-neuf à cause du mauvais temps}. {marc|Son parrain Marc Saumade, de Galargues le Petit}, sa marraine Marie Bourgoin, par nous, François Azemar, curé, avec les père et parrain soussigné[s].","Signatures : Azemar, curé, {signe|Saumade, Saumade}."],
 mots=[['Le grand hiver de 1709',"L'un des hivers les plus froids qu'on ait connus en France. Le blé a gelé dans les champs, et beaucoup de gens ont eu faim."]],
 apports=[['Prouvé',"Marc Antoine est le frère de Joseph, l'ancêtre de Camille."]])
v=g(260,800,.5)
page('pompignan-1640','bapteme-louis-saumade-1640',BN+'Bapteme-Louis-Saumade-1640-vue10.jpg',"Deux lignes de 1640",[225,690,1195,1030],
 "Une page pleine de baptêmes, deux lignes pour chacun. Le bas de page est de la même main.",
 [('date','temoin','La date',"L'an 1640 et le 23e de 7bre","« 7bre » se lit septembre : c'était le septième mois de l'ancien calendrier romain.",[v(40,150,705,132,50)]),
  ('louis','epoux','Le bébé',"a été baptisé Louis Saumade","",[v(715,135,1405,112,52)]),
  ('pere','parent','Son père',"fils d'Antoine","",[v(1420,112,1755,100,46)]),
  ('mere','parent','Sa mère',"et Jeanne Alary","",[v(45,215,415,207,48)]),
  ('parrain','temoin','Le parrain',"le parrain Étienne Roussel","Le mari de Françoise.",[v(438,207,985,190,48)]),
  ('marraine','temoin','La marraine',"la marraine Françoise Saumade","Probablement la sœur du père.",[v(1005,190,1595,168,48)])],
 ["{date|L'an 1640 et le 23e de 7bre} {louis|a esté baptisé Louis Saumade}, {pere|fils d'Anthoine} {mere|et Jeanne Alary}. {parrain|Le parrin Estienne Roussel}, {marraine|la marrine Fran[çoise] Saumade}. Bonnardy [?], vicaire."],
 apports=[['Prouvé',"C'est bien l'ancêtre : il meurt en 1713 à 72 ans, et l'enterrement de sa mère, en 1705, le nomme."],['Lecture incertaine',"Le nom du vicaire."]])

# ---------- Documents montrés sans explication dans trois histoires (relecture du 26/12)
v=g(0,0,1.27)
page('georges-54e','journal-54e-ri-1914-09-07-au-10',F+'desjardins/guerres/Journal-54e-RI-1914-09-07-au-10-Part1-vue26.jpg',"Le journal du 54e : quatre jours de septembre",[60,640,2286,1590],
 "Chaque régiment tient un journal. Georges n'y est pas nommé, mais il est là. On lit la page de gauche, puis celle de droite.",
 [('sept','lieu','Le 7 septembre',"Pas d'incidents, pas de pertes","Le régiment attend, près de Rembercourt, dans la Meuse.",[v(70,560,240,558,17),v(325,706,735,703,19)]),
  ('obus','temoin','Le 8, un obus',"un obus percutant tomba à proximité du groupe, tuant sur le coup le lieutenant-colonel Boissaud et le commandant Ricq","En quelques secondes, le régiment perd deux de ses chefs.",[v(590,1060,840,1054,19),v(290,1102,830,1092,19),v(290,1140,815,1128,20),v(285,1172,370,1170,19)]),
  ('nuit','temoin','La nuit du 9',"une attaque de nuit de l'ennemi sur ce point est en cours","Deux compagnies arrivent à minuit, en plein combat.",[v(1505,777,1715,773,19),v(1120,812,1680,810,19),v(1125,845,1355,848,18)]),
  ('dix','temoin','Le 10',"Le régiment est alerté à 0 h, l'ennemi prononce une attaque sur notre front","",[v(940,1026,1090,1024,18),v(1150,1027,1745,1030,19),v(1105,1065,1710,1062,19)])],
 ["Lundi {sept|7 septembre}. Départ d'Amblaincourt à 2 heures, rassemblement articulé du régiment dans le vallon, 1 500 m E. de Rembercourt ; le régiment est en réserve. {sept|Pas d'incidents, pas de pertes.}",
  "Mardi 8 septembre. Alerte à 4 heures. (…) Au moment où le lieutenant-colonel donnait des ordres au commandant Ricq, vers 6 h 45, en présence du capitaine adjoint et un peu au S.E. du signal d'Érize détruit, {obus|un obus percutant tomba à proximité du groupe, tuant sur le coup le lieutenant-colonel Boissaud et le commandant Ricq}, blessant légèrement le capitaine adjoint. (…)",
  "Mercredi 9 septembre. (…) À 20 h 15, ordre de porter ces 2 compagnies à la côte 267, N.O. de Rembercourt ; elles y arrivent à 24 h, au moment où {nuit|une attaque de nuit de l'ennemi sur ce point est en cours} d'exécution. Pertes : voir état modèle A.",
  "{dix|Jeudi 10 septembre. Le régiment est alerté à 0 h, l'ennemi prononce une attaque sur notre front} par Rembercourt (…)."],
 mots=[['Réserve',"La troupe gardée en arrière, prête à remplacer celle qui se bat."],['État modèle A',"Une liste à part, avec les noms des morts et des blessés. Elle n'est pas sur cette page."]],
 apports=[['Lu',"Les combats de son régiment, jour par jour."],['Très probable',"Que Georges ait été blessé pendant ces journées : il entre à l'hôpital le 16."]])
d('michel-croix-rouge',F+'floquet/guerres/Croix-Rouge-fiche-Michel-FLOQUET.jpg',"La fiche de Michel à Genève",'1916','Genève (Suisse)','michelf93',[10,10,392,345],
 "Une petite fiche en carton, écrite à la main. Il y en avait des millions, rangées par ordre alphabétique.",
 [('flo','temoin','Le rangement',"FLO","Les trois premières lettres du nom, pour retrouver la fiche dans sa boîte.",[[140,20,232,70]]),
  ('nom','epoux','Michel',"Floquet Michel","",[[22,78,355,138]]),
  ('reg','lieu','Son régiment',"Korp. 78 I.R.","Caporal au 78e régiment d'infanterie. L'abréviation est allemande, comme dans les listes.",[[15,180,245,235]]),
  ('num','parent','Les deux numéros',"P. 40429, P. 41263","Ce sont les numéros des listes de prisonniers où son nom apparaît. Les voici juste après.",[[180,245,330,332]])],
 ["{flo|FLO}","{nom|Floquet Michel}","{reg|Korp. 78 I.R.}","{num|P. 40429. P. 41263}"],
 'Comité international de la Croix-Rouge','https://grandeguerre.icrc.org/fr/File/Details/3989862/6/2/',apports=[['Lu',"Son nom, son grade, son régiment et les deux numéros."]])
d('gery-dossier',F+'desjardins/legion-honneur/Legion-honneur-Gery-Francois-DESJARDINS-page1-couverture.jpg',"La couverture de son dossier",'1814-1866','Paris','gery',[35,45,1130,1180],
 "Toute sa carrière tient dans cette chemise en papier. La dernière ligne, en bas à droite, a été ajoutée à sa mort.",
 [('nom','epoux','Géry',"Desjardins (Géry François)","",[[465,130,1105,215]]),
  ('ne','lieu','Sa naissance',"né le 28 février 1779, à Hordain (Nord)","",[[308,217,785,256]]),
  ('grade','temoin','Son grade',"Maréchal des logis à l'escadron du train d'artillerie de Metz","C'est le grade de sergent, chez ceux qui conduisent les canons.",[[300,262,1112,306]]),
  ('croix','parent','La décoration',"Chevalier de l'Ordre royal de la Légion d'honneur, pour prendre rang à dater du 15 octobre 1814","L'ordre créé par Napoléon est devenu « royal » : le roi Louis XVIII l'a gardé.",[[325,432,1000,482],[305,485,800,522]]),
  ('pieces','temoin','Ce que contient le dossier',"Acte de naissance, procès-verbal d'individualité, (…) état de service, serment","Deux de ces papiers sont montrés plus haut.",[[320,812,955,1105]]),
  ('mort','epoux','Sa mort',"D[écéd]é le 3 Xbre 1866","« Xbre » se lit décembre : X est le chiffre romain dix, et décembre était le dixième mois du calendrier romain.",[[640,1052,1000,1108]])],
 ["Au sieur {nom|Desjardins (Géry François)}, {ne|né le 28 février 1779, à Hordain (Nord)}, {grade|maréchal des logis à l'escadron du train d'artillerie de Metz}, {croix|chevalier de l'Ordre royal de la Légion d'honneur, pour prendre rang à dater du 15 octobre 1814}. Brevet signé à Paris le 10 février 1818.",
  "Pièces jointes : {pieces|1. Acte de naissance. 2. P. V. d'individualité. 3. Déclare avoir envoyé son brevet à la Grande Chancellerie. 4. État de service. 5. Serment.}","{mort|Dé le 3 Xbre 1866}."],
 'Base Léonore, cote LH//750/19','https://www.leonore.archives-nationales.culture.gouv.fr/ui/notice/114017',mots=[['Procès-verbal d\'individualité',"Un papier où des témoins jurent que l'homme est bien celui qu'il dit être."]],apports=[['Prouvé',"Les dates de sa naissance, de sa décoration et de sa mort."]])

v=g(1130,60,1)
page('gendreau-1849','deces-louise-gendreau-marie-thomas-1849',F+'branches-bloquees/pages-creuse/Deces-Louise-Gendreau-et-Marie-Thomas-1849-Nouzerines-vue190.jpg',"La mort de Louise, la femme du soldat",[1200,58,2245,505],
 "Louise meurt quarante-six ans après le départ de Marien. Son fils et son frère viennent le déclarer.",
 [('marge','temoin','Dans la marge',"Décès de Gendreau Louise","",[[1212,90,1345,185]]),
  ('fils','parent','Son fils',"Étienne Jannot, âgé de quarante-sept ans (…), fils à la défunte","L'enfant du soldat, devenu propriétaire.",[v(885,85,1098,90,18),v(742,146,955,142,18)]),
  ('frere','parent','Son frère',"Silvain Gendreau, âgé de cinquante-sept ans","",[v(985,142,1098,140,18),v(243,192,690,179,18)]),
  ('quand','lieu','Le jour',"le dix-sept de ce mois, à sept heures du soir","Le 17 juin 1849.",[v(300,254,805,234,18)]),
  ('louise','epoux','Louise',"Louise Gendreau, âgée de soixante-dix ans","",[v(832,232,1098,230,18),v(245,286,515,279,18)]),
  ('veuve','temoin','Veuve',"veuve de Marien Jannot","L'acte le dit mort. Il ne dit ni où, ni quand.",[v(705,268,1062,260,18)]),
  ('par','parent','Ses parents',"fille de feu Étienne Gendreau et de feue Anne Rabillon","On ne connaissait pas leurs noms avant de lire cet acte.",[v(245,314,975,294,18)]),
  ('ou','lieu','Où elle meurt',"en sa maison, sise au lieu du Boischevron","",[v(985,320,1105,314,18),v(245,377,612,354,18)])],
 ["L'an mil huit cent quarante-neuf, le dix-huit juin, à dix heures du matin, par devant nous Pierre Antoine Beaufils, maire (…) de Nouzerines, (…) sont comparus {fils|Étienne Jannot}, âgé de quarante-sept ans, propriétaire cultivateur demeurant au lieu du Boischevron, {fils|fils à la défunte}, et {frere|Silvain Gendreau, âgé de cinquante-sept ans}, aussi propriétaire cultivateur, (…) frère à la défunte, lesquels nous ont déclaré que {quand|le dix-sept de ce mois, à sept heures du soir}, {louise|Louise Gendreau, âgée de soixante-dix ans}, sans profession, {veuve|veuve de Marien Jannot}, {par|fille de feu Étienne Gendreau et de feue Anne Rabillon}, (…) est décédée {ou|en sa maison, sise au lieu du Boischevron}. (…) Ils ont déclaré ne savoir signer. Beaufils, maire.","En marge : {marge|Décès de Gendreau Louise}."],
 mots=[['Feu, feue',"Déjà mort, déjà morte."]],apports=[['Prouvé',"Les parents de Louise, son mariage avec Marien et son fils Étienne."]])

# Floquet, de Vijon
v=g(470,810,.3375)
page('vijon-1673','bapteme-martine-floquet-1673-vijon',BN+'Naissance-Martine-Floquet-fille-Silvain-1673-Vijon-vue226.jpg',"Une fille de Silvain, cardeur",[465,805,1150,1215],
 "C'est le plus ancien acte connu sur les Floquet de la famille. Il donne enfin le métier de Silvain. Le curé écrit « Floque ».",
 [('date','temoin','La date',"le dernier jour du mois d'octobre mil six cent soixante et treize","Le 31 octobre 1673, sous Louis XIV.",[v(50,175,1850,85,60),v(80,265,800,240,50)]),
  ('ne','epoux','L\'enfant',"a été baptisée Martine","C'est très probablement une grande sœur de Jean Floquet.",[v(960,215,1900,160,50)]),
  ('pere','parent','Le père',"fille de Silvain Floque, cardeur","Un cardeur peigne la laine avant qu'on la file.",[v(80,330,1370,265,56)]),
  ('mere','parent','La mère',"et de Marguerite Desbordes sa femme","Ils sont donc mariés. L'acte de leur mariage n'est pas retrouvé.",[v(110,425,1450,350,56)]),
  ('parrain','temoin','Le parrain',"son parrain Jean Desbordes","Il porte le nom de la mère. C'est peut-être un parent, l'acte ne le dit pas.",[v(80,535,930,470,56)]),
  ('signe','lieu','Le curé signe',"Bordas, curé de Vijon","Le parrain et la marraine ne savent pas écrire.",[v(950,1000,1800,900,120)])],
 ["{date|Le dernier jour du mois d'octobre mil six cent soixante et treize}, {ne|a été baptisée Martine}, {pere|fille de Silvain Floque, cardeur}, {mere|et de Marguerite Desbordes sa femme}. A été {parrain|son parrain Jean Desbordes}, la marraine Martine Athomas. Fait par moi, curé soussigné (…), qui ont dit ne savoir signer avec lesdits parrain et marraine.","Signature : {signe|Bordas, curé de Vijon}."],
 mots=[['Cardeur',"L'ouvrier qui démêle et peigne la laine, avant qu'on en fasse du fil."]],
 apports=[['Prouvé',"Silvain Floquet et Marguerite Desbordes sont mariés et vivent à Vijon."],['Très probable',"Ce sont les parents de Jean Floquet, l'ancêtre de Camille : son mariage de 1707 donne les mêmes noms."],['Lecture incertaine',"Le nom de la marraine."]])

# ---------- Les nouveaux ancêtres : leurs moulins, leurs maisons, leurs métiers (26/12)
s=g(0,0,1.211)
page('trompat-273','cadastre-trompat-registre',BN+'Registre-proprietaires-Boussac-Bourg-Claude-Trompat-meunier-Grosleroux-folio273-vue152.jpg',"Tout ce que possède le meunier",[45,80,1170,900],
 "Le registre du cadastre donne une page à chaque propriétaire. Claude Trompat a deux moulins : un pour la farine, un pour les draps. Tout est barré, parce que tout a été partagé.",
 [('nom','epoux','Le propriétaire',"Trompat Claude, meunier à Grosleroux","Un meunier travaille souvent dans le moulin d'un autre. Claude, lui, est chez lui.",[[66,240,222,362]]),
  ('maison','lieu','La maison',"409, le Grosleroux, maison","",[[340,406,628,436]]),
  ('drap','parent','Le moulin à drap',"425, Grosleroux, maillerie à drap, revenu 30 francs","Des maillets de bois, poussés par l'eau, battent le drap de laine pour le rendre plus serré.",[[340,628,628,658],[862,628,922,658]]),
  ('farine','parent','Le moulin à farine',"426, idem, moulin à farine, revenu 120 francs","C'est de loin ce qui rapporte le plus.",[[340,702,632,732],[862,702,922,732]]),
  ('total','temoin','Le total',"2 hectares 55, revenu 203 francs 14","",[[718,254,804,286],[924,254,1006,286]]),
  ('annee','temoin',"L'année du partage","1835","La même date à chaque ligne. Claude est sans doute mort peu avant, mais son décès n'a pas été retrouvé.",[[262,252,302,878]]),
  ('parts','temoin','Les trois parts',"299, 300, 307","Ce sont les pages des trois personnes qui héritent. La page 300 est celle de Jean Dumery, l'ancêtre de Camille.",[[1046,252,1168,878]])],
 ["Folio 273. {nom|Trompat Claude, meunier à Grosleroux}.","Vendu en {annee|1835}. {maison|E 409, le Grosleroux, maison}. {drap|425, Grosleroux, maillerie à drap}. {farine|426, idem, moulin à farine}. Autour : des prés, des terres, trois jardins et une chènevière.","{total|Contenance totale : 2 hectares 55 ares 78. Revenu total : 203 francs 14}. Porté aux folios {parts|299, 300 et 307}."],
 mots=[['Maillerie',"Un moulin à foulon : l'eau y fait battre des maillets sur les draps de laine."],['Chènevière',"Un champ de chanvre, pour faire de la toile."],['Revenu',"Une somme calculée par l'administration pour fixer l'impôt. Ce n'est pas ce que le moulin rapportait vraiment."]],
 apports=[['Prouvé',"Claude Trompat est propriétaire de ses deux moulins."],['Pas encore trouvé',"Sa date de mort. Le troisième héritier, Antoine Jouhannet, est peut-être un autre gendre."]])
page('grosleroux-plan','cadastre-grosleroux-plan',BN+'Plan-1829-Boussac-Bourg-moulin-de-Grosleroux-E425-E426-maison-E409.jpg',"Le plan du moulin de Grosleroux",[0,0,1211,908],
 "Le dessin du géomètre, en 1829. La maison du meunier est en haut, les deux moulins sont plus bas, vers la rivière.",
 [('nom','temoin','Le hameau',"Grosleroux","",[s(26,380,287,380,30)]),
  ('m409','epoux','La maison',"409","Claude Trompat et Anne Agenin y vivent.",[s(335,280,425,280,46)]),
  ('m425','parent','Le moulin à drap',"425","En 1835, il revient à Jean Dumery, le mari de Gilberte.",[s(275,492,315,492,18)]),
  ('m426','parent','Le moulin à farine',"426","",[s(224,472,256,472,14)])],
 ["Hameau de {nom|Grosleroux}, commune de Boussac-Bourg. Parcelles {m409|409}, {m425|425} et {m426|426}. À droite passe la Petite Creuse."],
 apports=[['Lu',"Les numéros du plan et ceux du registre sont les mêmes."],['Recoupé',"Une note du registre dit que les deux moulins sont démolis en 1854."]])
page('paumes-plan','cadastre-paumes-plan',BN+'Plan-1811-Preveranges-moulin-des-Paumes-Touzet-E738.jpg',"Le moulin où naît Marguerite Touzet",[120,250,1211,908],
 "Le plan est de 1811. Marguerite naît dans ce moulin deux ans plus tard, le 20 juin 1813.",
 [('nom','temoin','Le nom',"Moulin des Paumes","",[s(455,455,900,455,28)]),
  ('moulin','epoux','Le bâtiment',"738","Le père de Marguerite y est foulonnier : il bat les draps de laine.",[s(664,452,722,452,26)]),
  ('eau','lieu',"L'eau","La Joyeuse","La petite rivière qui fait tourner la roue.",[(412,825,545,688,568,715,435,852)])],
 ["{nom|Moulin des Paumes}, commune de Préveranges. Parcelle {moulin|738}, au bord de {eau|la Joyeuse}."],
 mots=[['Foulonnier',"L'ouvrier du moulin à foulon, où l'eau fait battre les draps."]],
 apports=[['Prouvé',"Marguerite est née dans ce moulin."],['Pas encore trouvé',"Le nom du propriétaire : la liste n'est pas en ligne."]])
page('sauze-plan','cadastre-sauze-plan',BN+'Plan-1811-Preveranges-moulin-de-Sauze-Cotineau-A518-A519.jpg',"Le moulin de Sauzé et le village au-dessus",[0,200,1211,908],
 "Vincent Cotineau meurt dans ce moulin en 1874. Marguerite, sa veuve, meurt en 1897 à Marcot, le village juste à côté.",
 [('nom','temoin','Le nom',"Moulin de Sauzé","Les actes l'écrivent aussi Saulzet ou Sauzais.",[s(35,250,310,250,52)]),
  ('moulin','epoux','Le moulin',"518 et 519","Deux bâtiments, dans le creux.",[s(350,247,388,247,14),s(360,274,397,274,14)]),
  ('marcot','lieu','Le village',"Marcot","",[s(520,658,682,658,22)])],
 ["{nom|Moulin de Sauzé}, parcelles {moulin|518 et 519}. Plus bas, le village de {marcot|Marcot}."],
 apports=[['Prouvé',"Le nom existe encore : « le Saulzé », au même endroit."],['Pas encore trouvé',"À qui était le moulin."]])
Z,z1,z2=montage('Recensement-1872-Sauze-montage.jpg',[(BN+'Recensement-1872-Preveranges-moulin-Le-Sauzais-Vincent-Cotineau-vue30-droite.jpg',(628,803,1195,862)),(BN+'Recensement-1872-Preveranges-moulin-Le-Sauzais-Vincent-Cotineau-suite-vue31-gauche.jpg',(40,106,607,264))])
page('sauze-1872','recensement-1872-sauze',Z,"Huit personnes dans le moulin",[0,0,567,231],
 "En 1872, une seule maison au moulin de Sauzé. Trois générations y vivent, et deux des fils portent le même prénom.",
 [('vincent','epoux','Le chef',"Cotineau Vincent, meunier, 72 ans","Il a encore deux ans à vivre.",[z1(768,824,1092,818,12)]),
  ('marguerite','epoux','Sa femme',"Touzet Marguerite, 60 ans","Elle est née dans un autre moulin de la commune.",[z1(768,850,1092,847,12)]),
  ('jeunes','temoin','Les plus jeunes',"François, 14 ans, Julie, 18 ans, Jean, 22 ans","",[z2(172,127,478,122,12),z2(172,152,478,149,12),z2(172,178,478,174,12)]),
  ('francois','parent','Le fils aîné au moulin',"Cotineau François, meunier, 30 ans","Le même prénom que son petit frère de 14 ans. Il a repris le métier.",[z2(172,203,478,200,12)]),
  ('famille','parent','Sa famille',"Bourdeau Anne, sa femme, 26 ans, et Marguerite, 4 ans","La petite porte le prénom de sa grand-mère.",[z2(172,229,478,226,12),z2(172,254,478,251,12)])],
 ["{vincent|Cotineau Vincent, meunier, 72 ans}. {marguerite|Touzet Marguerite, sa femme, 60 ans}. {jeunes|Cotineau François, son fils, 14 ans. Julie, sa fille, 18 ans. Jean, son fils, 22 ans}. {francois|Cotineau François, meunier, 30 ans}. {famille|Bourdeau Anne, sa femme, 26 ans. Cotineau Marguerite, sa fille, 4 ans}."],
 aide=BOUT,apports=[['Lu',"Les noms, les âges et le métier."],['À savoir',"Les âges des recensements sont approchés."]])
page('beydon-1846','recensement-1846-mezilhac',BN+'Recensement-1846-Mezilhac-Jean-Pierre-Beydon-maire-Saint-Berint-vue7.jpg',"Le maire et sa famille, seuls dans leur mas",[130,232,1000,740],
 "Sur cette page, un mas est une maison, et une maison est une famille. À Saint-Bérint, il n'y a que les Beydon.",
 [('mas','lieu','Le mas',"Saint-Bérint, mas, maison 2","On l'écrit aujourd'hui Saint-Brint.",[[150,488,378,524]]),
  ('jp','epoux','Le chef',"Beydon Jean Pierre, 41 ans","",[b(388,492,556,488,18),[700,474,870,506]]),
  ('maire','temoin','Son travail',"cultivateur, chef de ménage, et maire","Le mot « maire » est tout petit, au bout de la ligne.",[[560,476,678,510]]),
  ('hortense','epoux','Sa femme',"Valette, femme Beydon, Hortense, 38 ans","",[[388,512,870,544]]),
  ('fils','parent','Leurs cinq fils',"André Célestin, 18 ans, Gustave, 13, Jovite, 9, Aimé, 6, Jules, 2","Élisa, l'ancêtre de Camille, naît l'année suivante.",[[388,546,870,578],[388,582,870,612],[388,616,870,648],[388,652,870,682],[388,686,870,716]]),
  ('cure','temoin','Au bourg',"le curé, 52 ans, et sa domestique","Le voisin le plus proche sur la page. Ils habitent au village.",[[388,410,870,470]])],
 ["Mézilhac, chef-lieu : {cure|le curé, 52 ans, et une domestique du curé}.","{mas|Saint-Bérint, mas, maison 2, ménage 2}. {jp|Beydon Jean Pierre}, {maire|cultivateur, chef de ménage, et maire}, 41 ans. {hortense|Valette, femme Beydon, Hortense, sa femme, 38 ans}. {fils|Beydon fils aîné, André Célestin, 18 ans. Gustave, 13 ans. Jovite, 9 ans. Aimé, 6 ans. Jules, 2 ans}."],
 mots=[['Mas',"Une ferme isolée, dans le Midi."]],apports=[['Prouvé',"Jean Pierre est maire et vit à Saint-Brint avec les siens."]])
page('brint-plan','cadastre-saint-brint-plan',BN+'Plan-1843-Mezilhac-maison-Beydon-Saint-Brint-parcelle-C328.jpg',"La maison du maire, seule au milieu des prés",[300,60,1211,908],
 "Le plan est de 1843, trois ans avant le recensement. Il n'y a qu'une maison à Saint-Brint.",
 [('nom','temoin','Le nom',"Saint-Brint","",[s(785,325,865,325,16)]),
  ('maison','epoux','La maison',"328","En 1846, sept personnes y vivent.",[s(864,338,926,332,26)]),
  ('jardin','lieu','Le jardin',"327","",[s(904,288,952,288,26)]),
  ('cour','lieu','La cour',"329","",[s(868,362,906,362,15)])],
 ["{nom|Saint-Brint}, commune de Mézilhac. Parcelles {maison|328}, {jardin|327} et {cour|329}."],
 apports=[['Prouvé',"C'est la seule maison du mas, donc celle des Beydon."]])
Z,z1,z2=montage('Deces-Jean-Baptiste-Simon-1849-montage.jpg',[(BN+'Deces-Jean-Baptiste-Simon-1849-Hordain-acte86-vue617.jpg',(135,626,600,812)),(BN+'Deces-Jean-Baptiste-Simon-1849-Hordain-acte86-vue617.jpg',(600,56,1150,300))])
page('simon-1849','deces-jean-baptiste-simon-1849',Z,"7 août 1849, rue du Pont",[0,0,550,444],
 "L'acte commence en bas d'une page et finit en haut de la suivante. Il porte le numéro 86. Six semaines plus tard, le registre en est déjà au numéro 142.",
 [('date','temoin','La date',"le sept du mois d'août","",[z1(420,656,568,652,12)]),
  ('gendre','parent','Celui qui déclare',"Charles Henri Pora, trente-huit ans, journalier, gendre du défunt","Il est là une heure après la mort.",[z1(168,750,574,746,13)]),
  ('mort','epoux','Le défunt',"Jean-Baptiste Simon","",[z2(1002,76,1106,72,12),z2(734,97,794,96,12)]),
  ('age','temoin','Son âge',"soixante-sept ans, quatre mois, quinze jours, journalier","Le maire a compté jusqu'au jour près.",[z2(796,96,1118,92,12),z2(734,121,796,120,11)]),
  ('parents','parent','Ses parents',"Séraphin Simon et Catherine Josèphe Bara","",[z2(734,142,1070,136,12)]),
  ('femme','epoux','Sa femme',"Jeanne Marguerite Bara, soixante-cinq ans, fileuse","Le même nom que la mère de Jean-Baptiste.",[z2(734,164,1120,158,13)]),
  ('rue','lieu',"L'adresse","rue du Pont","C'est la rue où sa petite-fille Adolphine accouchera en 1868.",[z2(796,212,900,210,12)]),
  ('signe','temoin','Il signe',"Pora","Son gendre sait écrire son nom. L'autre témoin, non.",[z2(846,282,908,280,15)])],
 ["L'an mil huit cent quarante-neuf, {date|le sept du mois d'août}, à neuf heures du matin (…), ont comparu {gendre|Charles Henri Pora, âgé de trente-huit ans, journalier, gendre du défunt}, et Antoine Delille, (…) lesquels nous ont déclaré qu'aujourd'hui, à huit heures du matin, {mort|Jean-Baptiste Simon}, {age|âgé de soixante-sept ans quatre mois quinze jours, journalier}, né et domicilié en cette commune, fils des défunts {parents|Séraphin Simon et de Catherine Josèphe Bara}, et époux de {femme|Jeanne Marguerite Bara, âgée de soixante-cinq ans, fileuse}, (…) est décédé en sa demeure, sise en cette commune, {rue|rue du Pont}. (…) Le premier témoin a signé avec nous.","Signatures : {signe|Pora}, et le maire."],
 aide="L'acte est à cheval sur deux pages : les deux morceaux sont mis bout à bout. La double page entière est dans « Actes ».",mots=[['Journalier',"Un ouvrier payé à la journée."]],
 apports=[['Prouvé',"La date, l'adresse et la famille."],['Pas écrit',"La cause de la mort."]])
page('simon-frere-1849','deces-charles-henri-simon-1849',BN+'Deces-Charles-Henri-Simon-1849-Hordain-acte99-vue620.jpg',"20 août 1849, son frère",[600,96,1150,450],
 "Treize jours et treize actes plus tard, le registre écrit encore le nom de Simon.",
 [('num','temoin','Le numéro',"N° 99","Jean-Baptiste avait le numéro 86.",[[624,184,684,208]]),
  ('date','temoin','La date',"le vingt août, à dix heures du matin","",[b(982,138,1126,138,11)]),
  ('voisins','temoin','Ceux qui déclarent',"voisins du défunt","Pas de famille cette fois : un tonnelier et un journalier.",[b(1034,240,1120,240,11)]),
  ('mort','epoux','Le défunt',"Charles Henri Simon","",[b(896,285,1088,284,13)]),
  ('age','temoin','Son âge',"cinquante-huit ans douze jours, journalier","",[b(734,306,976,304,11)]),
  ('parents','parent','Les mêmes parents',"Séraphin Simon et Catherine Bara","C'est ce qui prouve que Jean-Baptiste et lui sont frères.",[b(896,328,1116,326,12),b(734,346,774,346,11)]),
  ('rue','lieu',"L'adresse","rue du Culot","",[b(836,366,918,368,11)])],
 ["{num|N° 99}. L'an mil huit cent quarante-neuf, {date|le vingt août, à dix heures du matin} (…), ont comparu Joseph Lecocq, âgé de quarante et un ans, tonnelier, et Charles François Carsel [?], journalier, {voisins|voisins du défunt}, (…) lesquels nous ont déclaré qu'aujourd'hui, à sept heures du matin, {mort|Charles Henri Simon}, {age|âgé de cinquante-huit ans douze jours, journalier}, (…) fils des défunts {parents|Séraphin Simon et de Catherine Bara}, (…) est décédé en sa demeure, sise en cette commune, {rue|rue du Culot}."],
 apports=[['Prouvé',"Charles Henri est le frère de Jean-Baptiste."],['Pas écrit',"La cause de la mort."],['Lecture incertaine',"Le nom du second voisin."]])
page('grimaud-1836','recensement-1836-la-faurie',BN+'Recensement-1836-La-Faurie-Notre-Dame-foyer-Jean-Grimaud-vue14-gauche.jpg',"Louise, 27 ans, chez ses parents",[190,165,1170,480],
 "Douze ans avant la naissance d'Angélique, sa mère vit encore chez ses parents, à La Faurie.",
 [('pere','parent','Le père',"Grimaud Jean, cultivateur, 55 ans","",[b(380,368,830,364,18),[970,350,1016,384]]),
  ('mere','parent','La mère',"Roux, femme Grimaud, Magdeleine, 52 ans","",[b(366,411,700,402,18),[970,386,1016,418]]),
  ('louise','epoux','La fille',"Grimaud Louise, 27 ans","Louise est née en décembre 1808 : l'âge est juste.",[b(380,458,660,448,18),[970,430,1016,464]])],
 ["Ménage 153. {pere|Grimaud Jean, cultivateur, 55 ans}. {mere|Roux, femme Grimaud, Magdeleine, 52 ans}. {louise|Grimaud Louise, 27 ans}."],
 apports=[['Lu',"Les trois noms et les trois âges."]])
page('grimaud-331','cadastre-grimaud-uzes-registre',BN+'Registre-proprietaires-La-Faurie-Grimaud-puis-Uzes-folio331-vue150.jpg',"Un nom barré, un autre dessous",[85,85,1110,1700],
 "La page porte d'abord le nom de Jean Grimaud. Vers 1850, on le barre et on écrit celui de Jean Étienne Uzès, le père d'Angélique. Toute la ferme passe du beau-père au gendre.",
 [('grimaud','parent',"L'ancien propriétaire","Grimaud Jean, à Notre-Dame","Le père de Louise.",[[112,912,306,984]]),
  ('uzes','epoux','Le nouveau',"Uzès Jean Étienne, à Notre-Dame","Le mari de Louise. Il sera barré à son tour.",[[130,986,306,1052]]),
  ('date','temoin','Le changement',"1850-1851","",[[168,1064,292,1094]]),
  ('maison','lieu','La maison',"1550, maison","Louise y a grandi.",[[402,1574,650,1608]]),
  ('autour','lieu','Autour de la maison',"1544, terre ; 1546, jardin ; 1549, aire","",[[402,1470,650,1572]])],
 ["Folio 331. {grimaud|Grimaud Jean, à Notre-Dame}, barré. {uzes|Uzès Jean Étienne, à Notre-Dame}, barré. {date|(1850-1851)}.","En bas de la page, à Notre-Dame : {autour|1544, labour ; 1546, jardin ; 1549, aire} ; {maison|1550, maison}.","Avec la page suivante, la ferme fait 7 hectares 16, en une quarantaine de petits morceaux."],
 mots=[['Aire',"Le sol dur où l'on bat le blé."],['Labour',"Une terre cultivée."]]+MC,
 apports=[['Prouvé',"Jean Étienne Uzès reprend toute la propriété de Jean Grimaud. Avec les recensements, cela montre que sa femme est bien Louise, la fille de Jean."]])
page('notre-dame-plan','cadastre-notre-dame-plan',BN+'Plan-1829-La-Faurie-Notre-Dame-maison-Grimaud-Uzes-parcelle-A1550.jpg',"La maison de Notre-Dame",[180,60,900,560],
 "Le hameau en 1829. La maison des Grimaud est toute petite, serrée entre ses voisines.",
 [('nom','temoin','Le hameau',"Notre-Dame","",[b(430,205,655,115,42)]),
  ('maison','epoux','La maison',"1550","Louise y grandit. Elle y reviendra avec son mari.",[(418,352,458,362,452,384,414,376)]),
  ('aire',"lieu","L'aire","1549","",[(456,362,486,370,482,396,450,388)])],
 ["Hameau de {nom|Notre-Dame}. Parcelles {maison|1550} et {aire|1549}."],
 apports=[['Lu',"Les numéros du plan et ceux du registre sont les mêmes."]])
page('gendreau-plan','cadastre-gendreau-plan',BN+'Plan-Nouzerines-Bois-Chevron-maison-Gendreau-C218.jpg',"Deux maisons, une cour",[80,180,775,640],
 "Louise Gendreau est née à Bois-Chevron. Elle y épouse Marien Jannot. Leurs deux maisons sont à quelques pas l'une de l'autre.",
 [('gendreau','parent','La maison des Gendreau',"218","C'est la maison de Silvain, le frère de Louise. Elle y est probablement née.",[(340,354,362,350,370,378,348,384)]),
  ('jannot','epoux','La maison des Jannot',"226","Louise y vit avec Marien, puis sans lui. En 1904, elle passera à Jacques Beaujard, le mari de son arrière-petite-fille.",[(280,360,328,316,342,336,298,382)]),
  ('four','lieu','Le four à pain',"217","Il est aux Gendreau.",[[326,382,346,400]]),
  ('nom','temoin','Le hameau',"Bois-[Chevron]","",[[660,382,775,424]])],
 ["{nom|Bois-Chevron}, commune de Nouzerines. Parcelles {gendreau|218}, {four|217} et {jannot|226}."],
 apports=[['Prouvé',"Les deux maisons et leurs propriétaires."],['Probable',"Que la maison de Silvain soit celle de leurs parents, où Louise a grandi."]])
page('crouzet-1876','recensement-1876-crouzet',BN+'Recensement-1876-Saint-Laurent-Louis-Crouzet-garde-champetre-vue10-gauche.jpg',"Neuf personnes chez le garde champêtre",[235,95,1211,1430],
 "Le recensement de 1876, à Saint-Laurent-d'Olt. La maison 143 est celle de Louis Crouzet.",
 [('louis','epoux','Le chef',"Crouzet Louis, 46 ans","",[b(355,1011,560,1004,22),[934,986,968,1024]]),
  ('garde','temoin','Son métier',"garde champêtre","Il surveille les champs, les chemins et la chasse pour la commune.",[[640,990,742,1034]]),
  ('marie','epoux','Sa femme',"Kanglès Marie, 38 ans","",[b(355,1058,742,1056,20),[934,1034,968,1072]]),
  ('josephine','temoin','La première fille',"Joséphine, 15 ans","",[b(355,1106,742,1108,18),[934,1092,968,1124]]),
  ('delphine','epoux',"L'ancêtre de Camille","Léonie, 13 ans","C'est Delphine : elle a l'âge exact. Cinq ans plus tard, elle est domestique à Paris.",[b(355,1155,742,1160,18),[934,1138,968,1172]]),
  ('autres','parent','Les cinq petits',"Rosalie, 11 ans, Léon, 9, Éliza, 7, Louis, 6 [?], Henri, 2","",[b(355,1204,742,1208,18),b(355,1250,742,1252,18),b(355,1300,742,1304,18),b(355,1352,742,1354,18),b(355,1398,742,1402,18)])],
 ["Maison 143. {louis|Crouzet Louis}, {garde|garde champêtre}, 46 ans. {marie|Kanglès Marie, sa femme, 38 ans}. {josephine|Crouzet Joséphine, sa fille, 15 ans}. {delphine|Crouzet Léonie, sa fille, 13 ans}. {autres|Rosalie, sa fille, 11 ans. Léon, son fils, 9 ans. Éliza, sa fille, 7 ans. Louis, son fils, 6 ans [?]. Henri, son fils, 2 ans}."],
 apports=[['Lu',"Les noms, les âges et le métier."],['Très probable',"Que Léonie soit Delphine : même âge, mêmes parents, un autre prénom."]])
page('crouzet-1891','recensement-1891-crouzet',BN+'Recensement-1891-Saint-Laurent-Louis-Crouzet-ex-militaire-vue5.jpg',"« Ex militaire », trente-cinq ans après",[72,62,576,395],
 "En 1891, Louis a 60 ans. À la question du métier, il ne répond pas « garde champêtre », mais ce qu'il était à 25 ans.",
 [('louis','epoux','Le chef',"Crouzet Louis, 60 ans","",[b(192,267,362,263,11)]),
  ('metier','temoin','Son métier',"ex militaire","",[[402,257,460,275]]),
  ('marie','epoux','Sa femme',"Kanglès Marie, 54 ans","",[b(192,290,362,287,11)]),
  ('fanny','parent','La dernière',"Crouzet Fanny, 11 ans","La seule encore à la maison.",[b(192,314,362,310,11)]),
  ('elise','parent','La maison voisine',"Clavel Joseph, 27 ans, et Crouzet Élise, 21 ans","Leur fille s'est mariée et habite à côté.",[b(192,337,362,334,11),b(192,361,362,356,11)])],
 ["Maison 14. {louis|Crouzet Louis, 60 ans}, {metier|ex militaire}, chef. {marie|Kanglès Marie, 54 ans, épouse}. {fanny|Crouzet Fanny, 11 ans, fille}.","Maison 15. {elise|Clavel Joseph, 27 ans, journalier, chef. Crouzet Élise, 21 ans, épouse}."],
 apports=[['Lu',"Les noms, les âges et « ex militaire »."]])

_a,_b=(BN+'Pension-militaire-Louis-Crouzet-1856-page%s.jpg'%p for p in ('630','631'))
Z,z1,z2,z3,z4=montage('Pension-Louis-Crouzet-1856-montage.jpg',[(_a,(16,112,1206,388)),(_a,(16,1402,1206,1458)),(_b,(0,118,1190,470)),(_b,(0,1436,1190,1492))])
page('pension-crouzet-1856','pension-louis-crouzet-1856',Z,"La pension d'un soldat de 24 ans",[0,0,1190,782],
 "Le Bulletin des lois imprime la liste des soldats pensionnés, sur deux pages côte à côte. Voici la ligne de Louis, au numéro 65.",
 [('nom','epoux','Le soldat',"Crouzet (Louis)","",[z2(34,1420,328,1420,15)]),
  ('ne','lieu','Sa naissance',"28 septembre 1831, Saint-Laurent-d'Olt","C'est bien lui : même date, même village.",[z2(342,1430,604,1430,26)]),
  ('regiment','temoin','Son régiment',"soldat au 95e régiment d'infanterie de ligne","La ligne dit « Idem au 95e idem » : la même chose que plus haut dans la page.",[z2(622,1420,802,1420,15)]),
  ('service','temoin','Son temps à l\'armée',"2 ans, 5 mois, 16 jours","",[z2(812,1420,922,1420,15)]),
  ('campagnes','temoin','Ses campagnes',"2 ans","Les années de guerre. Elles comptent en plus pour la pension.",[z2(930,1420,1036,1420,15)]),
  ('motif','parent','Le motif',"Perte de l'usage d'un membre","Le motif est écrit pour le premier soldat de la page. Les autres ont « Idem ». On ne dit pas si c'est un bras ou une jambe.",[z3(36,436,168,436,32),z4(70,1454,130,1454,14)]),
  ('somme','epoux','La somme',"388 francs par an","",[z4(714,1454,776,1454,14)]),
  ('foyer','lieu','Où il est',"dans ses foyers, à Saint-Laurent-d'Olt","Il est rentré chez lui.",[z4(812,1454,882,1454,14),z4(1020,1466,1188,1466,26)]),
  ('date','temoin','Le début',"9 août 1856","",[z4(922,1466,1014,1466,26)])],
 ["N° 65. {nom|Crouzet (Louis)}, {ne|28 septembre 1831, Saint-Laurent-d'Olt (Aveyron)}. {regiment|Soldat au 95e régiment d'infanterie de ligne}. Services effectifs : {service|2 ans, 5 mois, 16 jours}. Campagnes : {campagnes|2 ans}. Total : 4 ans, 5 mois, 16 jours.",
  "Base des droits à la pension : {motif|perte de l'usage d'un membre}. Pension annuelle : 223 francs du Trésor et 165 francs de l'armée, au total {somme|388 francs}. {foyer|Dans ses foyers, à Saint-Laurent-d'Olt}. À partir du {date|9 août 1856}."],
 aide="Ce sont l'en-tête et la ligne de Louis, prises sur deux pages et mises bout à bout. Les pages entières sont dans « Actes ».",
 mots=[['Campagne',"Une année passée à la guerre."],['Idem',"La même chose que la ligne du dessus."]],
 apports=[['Prouvé',"Le régiment, la durée du service, le motif et la somme."],['Probable',"Que ce soit en Crimée : le 95e s'y bat en 1855. La page ne nomme pas la guerre."],['Pas encore trouvé',"Son dossier, qui dirait où et quand il a été touché."]])

# ---------- Contrats de mariage, résumés du contrôle des actes (26/12)
CT=F+'actes-beaujard/pages-entieres/'
MCT=[['Contrôle des actes',"Un bureau royal qui résumait chaque acte de notaire dans un registre, et faisait payer une taxe."],['Livre, sol',"La monnaie d'avant la Révolution. Une livre vaut vingt sols."]]
page('contrat-merot','contrat-beaujard-merot-1720',CT+'Contrat-Mariage-Beaujard-Merot-1720-AD23-2C1-18-vue32.jpg',"Cent livres et presque rien d'autre",[1240,1590,2200,1835],
 "Un formulaire imprimé, rempli à la plume. L'employé note le strict minimum : qui, où, combien.",
 [('quoi','temoin','Le type d\'acte',"pour Mariage","",[b(1680,1627,1860,1625,18)]),
  ('somme','lieu','La somme',"100 livres","",[b(1395,1690,1475,1682,18)]),
  ('jean','epoux','Le marié',"Jean Baujard, demeurant à Bussière","Il a 19 ans.",[b(1285,1733,1505,1718,17),b(1670,1716,1800,1713,17)]),
  ('fr','epoux','La mariée',"Françoise Merot, demeurant à Bussière","Son nom est bien Merot, comme à l'église.",[b(1290,1762,1505,1750,13),b(1690,1737,1810,1734,9)]),
  ('not','temoin','Le notaire',"Plattat, ou Plassat, à Bussière","Le nom est difficile à lire.",[b(1310,1783,1490,1776,9),b(1725,1759,1825,1756,10)])],
 ["Du dit jour, pour {quoi|mariage}, portant la somme de {somme|100 livres}, passé entre {jean|Jean Baujard, demeurant à Bussière}, et {fr|Françoise Merot, demeurant à Bussière}, par {not|Plattat (?), notaire demeurant à Bussière}."],
 mots=MCT,apports=[['Prouvé',"Jean et Françoise ont passé un contrat devant un notaire de Bussière."],['Lecture incertaine',"Le nom du notaire."]])
page('contrat-butte','contrats-beaujard-butte-1753',CT+'Contrats-Mariage-Beaujard-Butte-1753-AD23-2C1-54-vue77.jpg',"Deux frères chez le notaire",[235,1050,1010,1535],
 "Étienne et René Beaujard épousent Marguerite et Marie Butte. Les deux contrats sont signés le même jour et résumés l'un sous l'autre.",
 [('etienne','epoux','Le premier marié',"Étienne Baujard, colon et métayer","Il cultive la terre d'un autre et partage la récolte.",[b(470,1100,900,1085,12)]),
  ('jean','parent','Le père',"sous l'autorité de Jean Baujard son père","",[b(372,1122,697,1110,11)]),
  ('merot','parent','La mère',"et de défunte Françoise Merot sa mère","Sur certains baptêmes, elle s'appelle Pagier. Ce contrat confirme le nom de Merot.",[b(700,1112,915,1102,11),b(365,1142,497,1137,10)]),
  ('brosse','lieu','Le village',"demeurant à La Brosse, de Bussière-Saint-Georges","",[b(500,1138,925,1124,11)]),
  ('marg','epoux','La première mariée',"Marguerite Butte, autorisée de Silvain Butte","C'est très probablement la sœur de Marie.",[b(430,1158,925,1145,11)]),
  ('rien','lieu','Ce qu\'ils ont',"aucuns biens-fonds, seulement quelques effets de valeur de quatre-vingts livres","Pas de terre ni de maison.",[b(372,1191,890,1180,10),b(385,1207,915,1197,10)]),
  ('not','temoin','Le notaire et la date',"Delestang, le vingt février 1753","C'est aussi le jour du mariage à l'église.",[b(370,1230,905,1230,12)]),
  ('rene','epoux','Le second marié',"René Baujard, autorisé de son père ci-dessus nommé","L'ancêtre de Camille. Il a 18 ans.",[b(793,1324,858,1320,12),b(378,1356,872,1348,12)]),
  ('marie','epoux','La seconde mariée',"Marie Butte","",[b(500,1384,690,1376,12)]),
  ('silvain','parent','Son père',"autorisée de Silvain Butte son père, journalier métayer","Un ancêtre de plus : aucun autre acte lu ne le nommait.",[b(695,1376,855,1370,11),b(378,1400,900,1391,11)]),
  ('quarante','lieu','Leur part',"chacun quarante livres","",[b(400,1435,865,1426,10)])],
 ["5. Du dit jour 28 février 1753 a été contrôlé un contrat de mariage fait entre {etienne|Étienne Baujard, colon et métayer}, {jean|sous l'autorité de Jean Baujard son père}, {merot|et de défunte Françoise Merot sa mère}, {brosse|demeurant à La Brosse, de Bussière-Saint-Georges}, d'une part, et {marg|Marguerite Butte, autorisée de Silvain Butte}, colon, demeurant en la paroisse de Nouzerines. Déclarant n'avoir {rien|aucuns biens-fonds, avec affirmation, seulement quelques effets de valeur de quatre-vingts livres}. (…) Passé devant {not|Delestang, notaire (…), le vingt février 1753}.",
  "6. Du dit jour, autre contrat de mariage porté dans celui ci-dessus, fait entre {rene|René Baujard, autorisé de son père ci-dessus nommé}, d'une part, et {marie|Marie Butte}, {silvain|autorisée de Silvain Butte son père, journalier métayer}, des paroisses de Nouzerines et Bussière, leurs droits évalués avec affirmation de {quarante|chacun quarante livres}. (…) Le dit jour vingt février 1753."],
 mots=[['Biens-fonds',"Les terres et les maisons."],['Colon, métayer',"Un paysan qui cultive la terre d'un autre et partage la récolte avec lui."]]+MCT,
 apports=[['Prouvé',"Marie Butte est la fille de Silvain Butte. La mère de René et d'Étienne est Françoise Merot."],['Très probable',"Que Marguerite soit la sœur de Marie : le même Silvain Butte l'autorise."]])
page('contrat-dussous','contrat-beaujard-dussous-1776',CT+'Contrat-Mariage-Beaujard-Dussous-1776-AD23-2C1-75-vue59.jpg',"Quatre-vingt-dix livres et des meubles",[275,597,1010,778],
 "Étienne, le fils de René, passe son contrat la veille de son mariage à l'église.",
 [('quoi','temoin','Le type d\'acte',"Contrat de mariage en communauté","Ils mettent en commun ce qu'ils auront.",[b(395,625,905,618,13)]),
  ('etienne','epoux','Le marié',"entre Étienne Beaujard, journalier","",[b(908,620,997,619,12),b(285,652,455,646,12)]),
  ('marg','epoux','La mariée',"et Marguerite Dussous","",[b(285,677,560,671,11)]),
  ('somme','lieu','Ce qu\'elle apporte',"la somme de quatre-vingt-dix livres pour ses droits, et des meubles","La valeur des meubles est difficile à lire.",[b(285,698,962,684,11),b(285,716,925,706,9)]),
  ('not','temoin','Le notaire',"Parrot","Le lieu est difficile à lire.",[b(433,729,520,729,12)]),
  ('date','temoin','La date',"le 12 février","Le mariage a lieu le lendemain.",[b(828,725,972,720,14)])],
 ["4. Du dit jour, {quoi|contrat de mariage en communauté} {etienne|entre Étienne Beaujard, journalier} au village de (…), paroisse de Bussière-Saint-Georges, {marg|et Marguerite Dussous}. Le futur pris à ses droits, la future se constitue {somme|la somme de quatre-vingt-dix livres pour ses droits, et des meubles} (…). Passé par-devant {not|Parrot}, notaire à (…), {date|le 12 février}."],
 mots=MCT,apports=[['Prouvé',"La date, les mariés et la somme."],['Lecture incertaine',"Le village d'Étienne, la valeur des meubles et le lieu du notaire."]])
page('contrat-floquet','contrat-floquet-savignat-1768',F+'floquet/Contrat-Mariage-Floquet-Savignat-1768-AD23-2C23-45-vue16.jpg',"Quatre mariés, un seul contrat",[285,935,1180,1440],
 "Un frère et une sœur Savignat se marient ensemble. Le contrat est si long que l'employé remplit trois cases.",
 [('rene','epoux','Le premier couple',"René Savignat, laboureur, et Anne Grandjean","",[b(858,954,1035,952,12),b(300,974,412,972,11),b(505,971,765,970,11)]),
  ('francois','epoux','Le second marié',"François Floquet, journalier","L'ancêtre de Camille. Il travaille à la journée.",[b(885,974,997,972,11),b(308,996,537,993,13)]),
  ('berthe','epoux','La seconde mariée',"Berthe Savignat","Dans d'autres actes, elle s'appelle Gilberte.",[b(552,991,747,990,11)]),
  ('pere','parent','Le père Savignat',"lesdits Savignat institués héritiers par leur père","Léonard Savignat fait de ses deux enfants ses héritiers.",[b(752,989,1015,988,11),b(313,1014,687,1009,11)]),
  ('coffre','lieu','Ce que Berthe apporte',"un coffre et du linge","",[b(695,1027,1017,1021,11)]),
  ('biens','lieu','Ce que François apporte',"tous ses biens, échus de ses père et mère, cent quatre-vingts livres","Ses parents sont morts. C'est sa part d'héritage.",[b(425,1043,980,1038,11),b(352,1085,903,1080,12)]),
  ('anne','lieu','Ce qu\'Anne apporte',"quatre-vingts livres, un coffre, douze aunes de toile, six draps","Douze aunes font plus de quatorze mètres.",[b(306,1153,1000,1148,11),b(306,1174,597,1171,11)]),
  ('not','temoin','Le notaire et la date',"Mérigot, notaire à Clugnat, le sept","Le 7 février, deux jours avant le mariage à l'église.",[b(806,1205,927,1204,11),b(398,1224,512,1224,12),b(590,1224,695,1224,13)]),
  ('communs','lieu','Tous ensemble',"les quatre futurs époux communs en tous biens acquêts qu'ils feront","Tout ce qu'ils gagneront sera partagé à quatre.",[b(367,1274,1002,1273,14),b(343,1297,677,1295,13)])],
 ["6. Contrat de mariage double entre {rene|René Savignat, laboureur, et Anne Grandjean}, d'une part, {francois|François Floquet, journalier}, et {berthe|Berthe Savignat}, {pere|lesdits Savignat institués héritiers par leur père} (…). Ladite Savignat se constitue {coffre|un coffre (…) et du linge}. Ledit Floquet se constitue {biens|tous les biens qui lui sont échus de ses père et mère (…), la somme de cent quatre-vingts livres}.",
  "7. Et ladite Anne Grandjean, l'une des futures, se constitue tous les biens et droits qui lui sont échus par le décès de ses père et mère, et en outre une somme de {anne|quatre-vingts livres, un coffre, douze aunes de toile, six draps} (…). Passé devant {not|Mérigot, notaire à Clugnat, le sept} dudit.",
  "8. Et deviennent {communs|les quatre futurs époux communs en tous biens acquêts qu'ils feront}."],
 mots=[['Acquêts',"Ce qu'on achète ou gagne après le mariage."],['Aune',"Une mesure de tissu, environ 1,20 mètre."]]+MCT,
 apports=[['Prouvé',"Les deux couples, l'héritage des Savignat, les biens de François et la mise en commun."],['Lecture incertaine',"Le détail du linge de Berthe, serré entre deux lignes imprimées."]])
page('contrat-rapinat','contrat-rapinat-gouyet-1785',F+'rapinat/Contrat-Mariage-Rapinat-Gouyet-1785-AD23-2C23-56-vue187.jpg',"Héritiers à égalité avec leurs frères et sœurs",[285,1000,1060,1192],
 "Quatre ans avant la Révolution, Léonard Rapinat et Henriette Gouyet passent leur contrat à Châtelus.",
 [('leonard','epoux','Le marié',"Léonard Rapinat, métayer à Châtelus","",[b(728,1020,1035,1017,14),b(295,1054,425,1049,13)]),
  ('henriette','epoux','La mariée',"Henriette Gouyet, de Jalesches","",[b(430,1051,720,1047,13)]),
  ('heritiers','lieu','L\'héritage',"institués héritiers concurremment avec leurs frères et sœurs, chacun par leurs parents","Personne n'est favorisé : chacun aura sa part.",[b(795,1049,1045,1047,13),b(300,1080,998,1073,13)]),
  ('not','temoin','Le notaire',"Gérouilhe, notaire à Châtelus","",[b(695,1114,857,1113,18),b(378,1137,537,1136,16)]),
  ('date','temoin','La date',"le six","Le 6 septembre 1785, jour du mariage à l'église.",[b(605,1144,662,1144,15)])],
 ["6. Du même jour, contrat de mariage de {leonard|Léonard Rapinat, métayer à Châtelus}, et d'{henriette|Henriette Gouyet, de Jalesches}, qui sont {heritiers|institués héritiers concurremment avec leurs frères et sœurs, chacun par leurs parents}. Passé devant {not|Gérouilhe, notaire à Châtelus}, {date|le six}."],
 mots=[['Concurremment',"Ici, à égalité."]]+MCT,apports=[['Prouvé',"Léonard est métayer, et chacun héritera avec ses frères et sœurs."]])

# ---------- Contrats des familles des épouses (26/12) : zones lues sur une découpe de 1900 px, reportées à l'échelle de la page
HF=F+'huit-familles/pages/'
def decoupe(x0,y0,l):
    """Découpe commençant en (x0,y0), large de l, dans une page ramenée à 2000 px de large."""
    s=l/1900;return lambda a,ya,c,yc,h=18:(x0+a*s,y0+ya*s,x0+c*s,y0+yc*s,h*s)
z=decoupe(980,1050,980)
page('contrat-aupetit','contrat-geoffroy-aupetit-1767',HF+'Contrat-Mariage-Geoffroy-Aupetit-1767-AD23-2C23-44-vue45.jpg',"Charles et Jeanne : deux cents livres à deux",[1175,1188,1830,1322],
 "Le résumé de leur contrat, dans une écriture serrée. L'employé note les noms, ce que chacun apporte, et ce qu'il a touché pour la taxe.",
 [('charles','epoux','Le marié',"Charles Geoffroy, journalier","Il travaille à la journée chez les autres.",[z(1105,293,1625,297)]),
  ('jeanne','epoux','La mariée',"Jeanne Aupetit","",[z(455,328,775,326)]),
  ('lui','lieu','Ce qu\'il apporte',"tous ses biens, qu'il a évalués à cent cinquante livres","",[z(795,326,1565,330),z(465,366,975,364)]),
  ('pere','parent','L\'héritière',"instituée héritière par son père","Son père la désigne par contrat. Le résumé ne dit pas son nom.",[z(985,364,1580,362),z(465,400,535,400)]),
  ('elle','lieu','Ce qu\'elle apporte',"qu'elle a évalués à cinquante livres","",[z(1090,404,1580,400),z(465,428,545,428)]),
  ('not','temoin','Le notaire et la date',"Cambret, notaire à Clugnat, le deux","Le 2 mars 1767.",[z(1265,455,1460,455),z(560,485,735,485),z(870,490,1070,490)])],
 ["9. Du dit jour, contrat de mariage de {charles|Charles Geoffroy, journalier}, et {jeanne|Jeanne Aupetit}. Le futur s'est constitué {lui|tous ses biens, qu'il a évalués à cent cinquante livres}. La future, {pere|instituée héritière par son père}, s'est constitué les biens de sa mère (?) {elle|qu'elle a évalués à cinquante livres}.",
  "Le futur a donné de gain de survie à la future quatre-vingt-dix-neuf livres, et elle à lui trente-six livres. Passé devant {not|Cambret, notaire à Clugnat, le deux dudit}. Reçu trois livres."],
 k=2.9265,mots=[['Gain de survie',"La somme promise à celui des deux qui survivra à l'autre."]]+MCT,
 apports=[['Prouvé',"Le métier de Charles et ce que chacun apporte."],['Lecture incertaine',"« Les biens de sa mère » : le mot est taché."]])
z=decoupe(1030,365,870)
page('contrat-adenis','contrat-adenis-portet-1782',HF+'Contrat-Mariage-Adenis-Portet-1782-AD23-2C23-55-vue55.jpg',"Trois frères, trois sœurs, un seul contrat",[1036,370,1795,668],
 "Un seul contrat pour six mariés. L'employé doit prendre deux cases du formulaire. À gauche, il note pourquoi il ne croit pas les sommes déclarées.",
 [('freres','epoux','Les trois frères',"Léonard Adenis, Jean Adenis et autre Jean Adenis, manœuvres","Deux frères portent le même prénom. L'un des deux Jean est l'ancêtre de Camille, le mari de Marie.",[z(1045,40,1530,38),z(305,95,890,90),z(310,145,515,143)]),
  ('soeurs','epoux','Les trois sœurs',"Anne, Marie et Marguerite Portet, de Clugnat","Marie est l'ancêtre de Camille.",[z(1185,127,1545,124),z(312,184,905,174)]),
  ('biens','lieu','Ce qu\'ils déclarent',"trois cent soixante-dix livres","À six. « Pour la faculté du contrôle » : c'est la somme qui sert à calculer la taxe.",[z(1160,210,1625,200),z(395,272,515,268)]),
  ('pere','parent','Le père',"Silvain Adenis, père des futurs époux","On ne connaissait pas son nom.",[z(935,255,1100,254),z(385,310,990,300)]),
  ('don','parent','Il donne tout',"une démission générale de tous ses biens meubles et immeubles","De son vivant, il laisse à ses fils tout ce qu'il a, terres comprises.",[z(1160,298,1480,296),z(398,366,1360,352)]),
  ('nourrir','parent','À une condition',"à la charge de le nourrir et entretenir","C'est sa retraite : ses fils s'occuperont de lui jusqu'à sa mort.",[z(490,412,1285,398)]),
  ('valeur','lieu','La valeur',"mille deux cents livres","",[z(335,454,915,443)]),
  ('commun','temoin','Tous ensemble',"les six futurs contractent communauté","Les trois couples mettent leurs gains en commun.",[z(720,487,1500,466)]),
  ('marge','temoin','L\'employé se méfie',"il y a fausse estimation","Il a retrouvé un acte de 1773 : les Portet louaient leurs terres 130 livres par an, et ils avaient alors dix enfants. Pour lui, les sœurs ont donc plus qu'elles ne le disent.",[z(30,258,250,250),z(25,305,232,300),z(30,600,235,590),z(30,625,235,612)]),
  ('not','temoin','Le notaire et la date',"Parry le jeune, notaire à Clugnat, le trois","Le 3 février 1782.",[z(985,540,1225,540),z(435,578,620,576),z(820,575,905,575)])],
 ["3. Du même jour, contrat de mariage de {freres|Léonard Adenis, Jean Adenis et autre Jean Adenis, qui ont tous pris la qualité de manœuvres}, de la paroisse de Nouziers, avec {soeurs|Anne, Marie et Marguerite Portet, de Clugnat}, qui ont estimé leurs biens, pour la faculté du contrôle, est-il dit, à {biens|trois cent soixante-dix livres}.",
  "Par le même contrat, {pere|Silvain Adenis, père des futurs époux}, leur fait {don|une démission générale de tous ses biens meubles et immeubles}, avec tradition actuelle, {nourrir|à la charge de le nourrir et entretenir}, estimation à {valeur|mille deux cents livres}.",
  "Par le même contrat, {commun|les six futurs contractent communauté}. Les futurs donnent chacun cent livres (?) de gain de survie aux futures, et elles moitié. Passé devant {not|Parry le jeune, notaire à Clugnat, le trois}. Reçu dix-neuf livres dix sols.",
  "Dans la marge : {marge|Il y a fausse estimation} de l'apport des futures, qui possèdent des fonds affermés par acte du 7 novembre 1773 à 130 livres par an. Il y avait alors dix enfants…"],
 k=2.893,mots=[['Démission de biens',"Un don de tout ce qu'on possède, fait de son vivant à ses enfants."],['Tradition actuelle',"La remise se fait tout de suite, sans attendre la mort du père."],['Gain de survie',"La somme promise à celui des deux qui survivra à l'autre."]]+MCT,
 apports=[['Prouvé',"Silvain est le père des trois frères, et il leur donne ses biens."],['Lecture incertaine',"Le montant du gain de survie."]])
# remariage de 1790 : deux articles de la même page, mis bout à bout
_f=HF+'Contrat-Remariage-Geoffroy-Portet-et-inventaire-1790-AD23-2C23-58-vue191.jpg';_k=2.9865;_e=lambda *v:tuple(round(x*_k) for x in v)
_s,_a,_b=montage('Contrat-Geoffroy-Portet-1790.jpg',[(_f,_e(1012,1232,1795,1398)),(_f,_e(1012,690,1795,834))])
_z=lambda y0,g:(lambda a,ya,c,yc,h=18,o=decoupe(1010,y0,890):g(*[v*_k for v in o(a,ya,c,yc,h)]))
i=_z(1230,_a);z=_z(690,_b)
page('contrat-portet','contrat-geoffroy-portet-1790',_s,"L'inventaire, puis le remariage",[0,0,2338,942],
 "Deux résumés de la même page, à onze jours d'écart. D'abord la liste des meubles de Charles, puis son contrat avec Marie Portet.",
 [('inv','lieu','L\'inventaire',"inventaire mobilier fait à la demande de Charles Geoffroy, journalier de La Faye-Chapon","Avant de se remarier, il fait compter ce qu'il a.",[i(430,92,940,90),i(1175,86,1500,82),i(340,132,1150,130)]),
  ('somme','lieu','Le total',"quatorze cent quatre-vingt-dix-huit livres","Dix fois ce qu'il apportait en 1767.",[i(1500,128,1585,126),i(340,172,965,166)]),
  ('seigle','lieu','Le seigle en terre',"dix quartes de blé seigle ensemencé, estimé à quatre-vingt-dix livres","On est en janvier : la récolte n'a pas levé, mais elle compte déjà.",[i(1420,178,1597,178),i(335,207,705,203),i(780,232,1425,230)]),
  ('charles','epoux','Le marié',"Charles Geoffroy, journalier, veuf de Jeanne Aupetit, de La Faye-Chapon","",[z(1010,42,1540,28),z(330,76,590,72),z(600,74,1110,70)]),
  ('marie','epoux','La mariée',"Marie Portet, veuve de Jean Adenis","L'une des trois sœurs de 1782.",[z(1140,68,1512,62),z(340,107,560,102)]),
  ('lui','lieu','Ce qu\'il apporte',"sept cent quarante-neuf livres","Tout juste la moitié de l'inventaire. L'autre moitié revient sans doute aux enfants de Jeanne.",[z(1450,94,1562,90),z(325,140,717,133)]),
  ('elle','lieu','Ce qu\'elle apporte',"deux cent cinquante livres","",[z(325,170,955,160)]),
  ('date','temoin','La date',"le sept","Le 7 février 1790.",[z(860,243,955,243)])],
 ["9. Du même jour, {inv|inventaire mobilier fait au réquisitoire de Charles Geoffroy, journalier de La Faye-Chapon, paroisse de Clugnat}, montant à {somme|quatorze cent quatre-vingt-dix-huit livres}. Cet inventaire comprend {seigle|dix quartes de blé seigle ensemencé}, dont le produit a été fixé à neuf setiers et {seigle|estimé à quatre-vingt-dix livres} en totalité. Passé devant Parry le jeune, à Clugnat, le vingt-sept.",
  "5. Du même jour, contrat de mariage de {charles|Charles Geoffroy, journalier, veuf de Jeanne Aupetit, de La Faye-Chapon, paroisse de Clugnat}, et {marie|Marie Portet, veuve de Jean Adenis}. Le futur se constitue ses biens, qu'il déclare de valeur de {lui|sept cent quarante-neuf livres}. La future se constitue les siens, qu'elle déclare aussi de valeur de {elle|deux cent cinquante livres}.",
  "Le futur donne deux cents livres de gain de survie à la future, et celle-ci lui reconnaît cent vingt livres pour les dépenses. Passé {date|le sept}. Reçu cinq livres."],
 aide="Ce sont deux articles de la même page, remis dans l'ordre des dates. La page entière est dans « Actes ».",
 mots=[['Quarte, setier',"Des mesures de grain. Leur taille change d'un village à l'autre."],['Gain de survie',"La somme promise à celui des deux qui survivra à l'autre."]]+MCT,
 apports=[['Prouvé',"Charles et Marie sont veufs, et se remarient ensemble."],['Déduit',"La moitié pour lui, la moitié pour les enfants du premier mariage : le calcul tombe juste, mais l'acte ne le dit pas."]])
z=decoupe(980,60,980)
page('contrat-thomas','contrat-thomas-bourdon-1772',HF+'Contrat-Mariage-Thomas-Bourdon-1772-AD23-2C1-72-vue198.jpg',"Deux frères, deux sœurs, deux dots égales",[1175,105,1815,614],
 "Douze jours avant la noce, les deux familles passent un seul acte pour deux mariages.",
 [('freres','epoux','Les deux frères',"Jean et Barthélemy Thomas","Barthélemy est l'ancêtre de Camille.",[z(1245,234,1560,215),z(560,302,705,292)]),
  ('antoine','parent','Leur père',"Antoine Thomas, charpentier, de la paroisse de Nouzerines","L'acte de mariage de ses fils ne donnait pas son métier.",[z(800,290,1375,264),z(568,350,865,338)]),
  ('soeurs','epoux','Les deux sœurs',"Jeanne et Marie Bourdon","Marie est l'ancêtre de Camille.",[z(1305,318,1485,314),z(625,400,910,385)]),
  ('joseph','parent','Leur père, mort',"filles de défunt Joseph Bourdon","",[z(925,382,1520,350)]),
  ('marguerite','parent','Leur mère',"sous l'autorité de Marguerite Carteron, leur mère","Veuve, c'est elle qui marie ses filles.",[z(690,434,1550,420),z(680,492,780,490)]),
  ('dot','lieu','La dot',"a doté ses filles à chacune deux cents livres","La même somme pour les deux.",[z(720,588,1560,550)]),
  ('soeurst','lieu','Les filles Thomas',"cinq cents livres","Antoine a donné plus à chacune de ses propres filles, déjà mariées.",[z(1300,665,1565,655),z(630,752,885,742)]),
  ('commun','temoin','Tous ensemble',"seront tous quatre futurs communs","Les deux couples mettent leurs gains en commun.",[z(905,938,1590,908)]),
  ('not','temoin','Le notaire et la date',"Peyrot, notaire à Boussac, le seize","Le 16 janvier 1772.",[z(1115,1012,1290,1010),z(1320,1010,1590,1004),z(700,1045,945,1028)])],
 ["1. Du vingt-neuf janvier 1772, a été contrôlé deux contrats de mariage dans le même acte, fait entre {freres|Jean et Barthélemy Thomas}, fils à {antoine|Antoine Thomas, charpentier, de la paroisse de Nouzerines}, d'une part ; {soeurs|Jeanne et Marie Bourdon}, {joseph|filles de défunt Joseph Bourdon}, et {marguerite|sous l'autorité de Marguerite Carteron, leur mère}.",
  "2. Les futurs se sont constitué tous leurs biens et droits, sans évaluation, et la mère des futures {dot|a doté ses filles à chacune deux cents livres}. Et le père des deux garçons futurs époux a doté ses filles, sœurs des futurs, à chacune la somme de {soeurst|cinq cents livres} ; portant gain de survie accordé",
  "3. par lesdits deux futurs à chacune leur future de la somme de trente livres, ce qui fait pour les deux soixante. Et {commun|seront tous quatre futurs communs}, chacun à leur égard seulement. Passé devant {not|Peyrot, notaire à Boussac, le seize dudit}."],
 k=2.713,mots=[['Gain de survie',"La somme promise à celui des deux qui survivra à l'autre."]]+MCT,apports=[['Prouvé',"Le métier d'Antoine, et la dot des deux sœurs."]])
z=decoupe(980,380,980)
page('contrat-galland','contrat-berthomier-galland-1776',HF+'Contrat-Mariage-Berthomier-Galland-1776-AD23-2C23-50-vue99.jpg',"Quatre draps et quatre serviettes",[1022,372,1800,1046],
 "Ce jour-là, la famille de Jeanne occupe presque toute la page : son contrat en haut, et deux reçus en bas.",
 [('jean','epoux','Le marié',"Jean Berthomier, manœuvre","L'employé écrit « Bartoumier ».",[z(965,14,1470,26)]),
  ('jeanne','epoux','La mariée',"Jeanne Galand, de Clugnat","",[z(370,48,740,50)]),
  ('lui','lieu','Ce qu\'il apporte',"ses biens estimés à deux cents livres","",[z(1050,54,1522,62),z(362,90,455,92)]),
  ('mere','parent','Ce que donne sa mère',"apanée par sa mère à cent livres et quatre linceuls et quatre serviettes","Un linceul, à l'époque, c'est un simple drap de lit.",[z(955,96,1510,102),z(370,130,890,134)]),
  ('pere','parent','Son père est mort',"les biens à elle échus par le décès de son père","",[z(385,165,1090,186)]),
  ('anne','parent','Sa mère a un nom',"Jeanne Galand, veuve, à Anne Tranchant, sa mère","Un reçu de 60 livres, passé le même jour. Cette Jeanne est dite veuve : si c'est bien la mariée, elle se remarie.",[z(1390,840,1505,842),z(365,868,1185,888)]),
  ('draps','parent','Encore des draps',"quatre linceuls et quatre serviettes, par Anne Tranchant et Jeanne Galand, veuves","Les mêmes quatre draps et quatre serviettes, sans doute rendus par une autre famille.",[z(820,1097,1330,1108),z(590,1135,1360,1150)]),
  ('date','temoin','La date',"le onze","Le 11 février 1776.",[z(875,465,985,466)])],
 ["3. Du même jour, contrat de mariage de {jean|Jean Berthomier, manœuvre}, et {jeanne|Jeanne Galand, de Clugnat}. Le futur s'est constitué {lui|ses biens estimés à deux cents livres}. La future a été constituée et {mere|apanée par sa mère à cent livres et quatre linceuls et quatre serviettes}, et s'est en outre icelle future constitué {pere|les biens à elle échus par le décès de son père}, et n'a estimé le tout qu'à cent livres, même avec affirmation.",
  "4. Le futur donne deux cent quarante livres de gain de survie à la future, et elle à lui quarante livres. Passé {date|le onze}. Reçu trois livres.",
  "6. Du même jour, quittance simple de soixante livres, par {anne|Jeanne Galand, veuve, à Clugnat, à Anne Tranchant, sa mère}, de la même paroisse.",
  "7. Du même jour, quittance de {draps|quatre linceuls et quatre serviettes}, estimés à quinze livres, par {draps|Anne Tranchant et Jeanne Galand, veuves}, à Clugnat, à Sébastien Jamet, laboureur, et Jeanne Jouandin (?), veuve."],
 k=2.9405,mots=[['Apanée',"Qui a reçu sa part de la famille."],['Quittance',"Un reçu : la preuve qu'une somme a été payée ou un bien rendu."]]+MCT,
 apports=[['Prouvé',"Ce que chacun apporte, et la mort du père de Jeanne."],['Très probable',"Que la « Jeanne Galand, veuve » des deux reçus soit la mariée, donc qu'Anne Tranchant soit sa mère : même jour, même notaire, mêmes draps."]])
z=decoupe(980,850,980)
page('contrat-brunet','contrat-brunet-jamet-1785',HF+'Contrat-Mariage-Brunet-Jamet-1785-AD23-2C23-56-vue118.jpg',"Un frère qui partage",[1090,948,1800,1106],
 "Quelques lignes, et un geste rare : le frère de la mariée renonce à être le seul héritier.",
 [('pierre','epoux','Le marié',"Pierre Brunet, maçon","",[z(1085,235,1550,230)]),
  ('jeanne','epoux','La mariée',"Jeanne Jamet, de Clugnat","Ailleurs, son nom se lit Jannet ou Jaunet.",[z(385,284,855,272)]),
  ('frere','parent','Son frère',"Clément Jamet, frère de la future","",[z(388,322,970,314)]),
  ('partage','lieu','Ce qu\'il fait',"qui l'associe à l'institution d'héritier que lui avait faite leur père commun","Leur père avait choisi Clément. Clément partage avec elle.",[z(990,312,1480,305),z(390,362,1155,348)]),
  ('not','temoin','Le notaire et la date',"Mérigot, notaire à Clugnat, le dix","Le 10 janvier 1785.",[z(1010,405,1165,405),z(480,434,635,432),z(840,431,912,431)])],
 ["7. Du même jour, contrat de mariage de {pierre|Pierre Brunet, maçon}, et {jeanne|Jeanne Jamet, de Clugnat}, qui se prennent à leurs droits. Intervient {frere|Clément Jamet, frère de la future}, {partage|qui l'associe à l'institution d'héritier que lui avait faite leur père commun}. Il a été stipulé un droit de rétention en faveur de la future. Passé devant {not|Mérigot, notaire à Clugnat, le dix}. Reçu sept livres dix sols."],
 k=2.893,mots=[['Institution d\'héritier',"La promesse, faite devant notaire, de laisser ses biens à quelqu'un."],['À leurs droits',"Chacun apporte ce qui lui revient, sans dire combien."]]+MCT,apports=[['Prouvé',"Jeanne a un frère, Clément, et ils partagent l'héritage de leur père."]])
z=decoupe(980,60,980)
page('contrat-lacoste','contrat-guillot-lacoste-1787',HF+'Contrat-Mariage-Guillot-Lacoste-1787-AD23-2C23-57-vue114.jpg',"Sept cent cinquante livres de dot",[1135,105,1775,402],
 "Marie Lacoste apporte 750 livres. À Clugnat, dans les mêmes années, les mariées de la famille en ont 50, 100 ou 250.",
 [('silvain','epoux','Le marié',"Silvain Guillot, laboureur du Theil, paroisse de Saint-Dizier","",[z(960,122,1445,106),z(322,158,630,152)]),
  ('marie','epoux','La mariée',"Marie Lacoste, de La Varenne, même paroisse","",[z(655,150,1230,140)]),
  ('herite','parent','L\'héritier',"institué héritier par ses père et mère","",[z(315,198,842,182)]),
  ('dot','lieu','La dot',"sept cent cinquante livres","",[z(1290,176,1482,168),z(322,234,565,228)]),
  ('frere','parent','Le frère paie',"Silvain Lacoste, son frère, lui en a payé cent cinquante livres","Le reste est promis, pas encore donné.",[z(650,220,1445,196),z(325,270,430,266)]),
  ('simonet','parent','Le beau-frère',"Louis Simonet, beau-frère du futur, contracte avec lui une communauté","Les deux hommes mettent leurs gains en commun. Trois ans plus tard, ils emprunteront ensemble.",[z(1095,272,1482,268),z(395,340,1275,330)]),
  ('not','temoin','Le notaire et la date',"Regnaud, notaire à Genouillac, le quatorze","Le 14 février 1787.",[z(950,545,1150,540),z(440,580,660,578),z(770,585,935,583)])],
 ["1. Du vingt-sept février 1787, contrat de mariage de {silvain|Silvain Guillot, laboureur du Theil, paroisse de Saint-Dizier}, et de {marie|Marie Lacoste, de La Varenne, même paroisse}. Le futur est {herite|institué héritier par ses père et mère}, et la future est dotée par les siens à {dot|sept cent cinquante livres}, dont {frere|Silvain Lacoste, son frère, lui en a payé cent cinquante livres}.",
  "Le futur donne à la future cent livres de gain de survie, et elle à lui cinquante livres. {simonet|Louis Simonet, beau-frère du futur, contracte avec lui une communauté}, avec",
  "2. convention qu'au moment de la dissolution, s'il n'a pas d'enfants, il retirera cent cinquante livres de préciput avant partage. Passé devant {not|Regnaud, notaire à Genouillac, le quatorze}. Reçu douze livres dix sols pour deux droits."],
 k=2.9085,mots=[['Préciput',"Une somme qu'on prend avant de partager le reste."],['Gain de survie',"La somme promise à celui des deux qui survivra à l'autre."]]+MCT,apports=[['Prouvé',"La dot, le frère de Marie et le beau-frère de Silvain."]])
z=decoupe(980,1080,980)
page('contrat-maldant','contrat-desjobert-maldant-1790',HF+'Contrat-Mariage-Desjobert-Maldant-1790-AD23-2C23-58-vue190.jpg',"Sept cents livres, un coffre et quatre brebis",[1160,1106,1790,1404],
 "Le contrat le plus vivant de la série : on y voit le trousseau, et le cadeau du beau-frère.",
 [('silvain','epoux','Le marié',"Silvain Desjobert, laboureur, de Saint-Dizier","",[z(985,90,1460,76),z(380,130,508,126)]),
  ('jeanne','epoux','La mariée',"Jeanne Maldant, de Genouillac","",[z(530,124,1030,110)]),
  ('argent','lieu','L\'argent',"sept cents livres en argent","",[z(940,150,1400,145)]),
  ('trousseau','lieu','Le trousseau',"six linceuls, six serviettes et un coffre de menuiserie","Des draps, du linge et le coffre pour les ranger.",[z(1410,146,1478,145),z(382,194,1230,180)]),
  ('orpheline','parent','Orpheline',"les biens de ses défunts père et mère","",[z(1010,243,1462,235),z(478,290,640,286)]),
  ('brebis','parent','Le cadeau',"Jean Boiron, beau-frère de la future, lui constitue quatre brebis","Elles valent vingt livres.",[z(665,286,1002,280),z(475,324,1370,310)]),
  ('not','temoin','Le notaire et la date',"Biarnois, notaire à Châtelus, le sept","Le 7 février 1790.",[z(950,505,1132,500),z(500,545,670,538),z(840,556,945,555)])],
 ["8. Du même jour, contrat de mariage de {silvain|Silvain Desjobert, laboureur, de Saint-Dizier}, et {jeanne|Jeanne Maldant, de Genouillac}. Le futur est institué héritier par ses père et mère. La future se constitue {argent|sept cents livres en argent}, {trousseau|six linceuls, six serviettes et un coffre de menuiserie}, objets estimés quarante-quatre livres, et une centième partie dans {orpheline|les biens de ses défunts père et mère}, évaluée dix livres. {brebis|Jean Boiron, beau-frère de la future, lui constitue quatre brebis}",
  "9. estimées vingt livres. Le futur donne cent livres de gain de survie à la future, et elle à lui cinquante livres. Passé devant {not|Biarnois, notaire à Châtelus, le sept}. Reçu dix livres."],
 k=2.989,mots=[['Linceul',"À l'époque, un drap de lit."],['Gain de survie',"La somme promise à celui des deux qui survivra à l'autre."]]+MCT,apports=[['Prouvé',"Le trousseau, le cadeau de Jean Boiron, et la mort des parents de Jeanne."],['Lecture incertaine',"« Une centième partie »."]])
# tables du Cher : l'en-tête et les lignes, mis bout à bout
_f=HF+'Table-Contrats-Mariage-Charles-Dagois-Duplaix-1812-AD18-1Q1222-vue20.jpg';_c=2264/2000;_e=lambda *v:tuple(round(x*_c) for x in v)
_s,_a,_b=montage('Table-Contrats-Dagois-1812.jpg',[(_f,_e(80,52,1880,210)),(_f,_e(80,768,1880,888))]);z=lambda *v,g=_b,c=_c:g(*[x*c for x in v[:4]],16*c)
page('table-dagois-1812','table-contrats-dagois-1812',_s,"Cent francs pour Catherine",[0,0,2038,329],
 "Pour la branche Dagois, seules des tables sont en ligne. Ce ne sont pas des résumés, juste des listes : une ligne pour le mari, une ligne pour la femme.",
 [('charles','epoux','Le marié',"Dagois Charles, fils, à Préveranges","",[z(145,829,435,824),z(495,826,540,826)]),
  ('cath','epoux','La mariée',"Duplaix Catherine, fille, à Préveranges","Elle a 16 ans.",[z(145,858,475,862),z(495,861,540,861)]),
  ('cent','lieu','Ce qu\'elle apporte',"100","Cent francs, écrits dans la colonne des biens de la femme. Celle de Charles est vide.",[z(828,827,890,827),z(828,867,890,867),z(1165,833,1222,833),z(1165,868,1222,868)]),
  ('date','temoin','La date',"24 novembre","1812. C'est le jour même du mariage à la mairie.",[z(1345,842,1440,834)]),
  ('not','temoin','Le notaire',"Després","« Id. » : le même que la ligne du dessus.",[z(1465,796,1535,794),z(1465,838,1520,838)])],
 ["{charles|Dagois, Charles, fils, à id. [Préveranges]}. À la femme : {cent|100}. {date|24 novembre [1812]}. {not|Id. [Després]}.","{cath|Duplaix, Catherine, fille, à id.} À la femme : {cent|100}. Id., id."],
 aide="Ce sont l'en-tête de la table et ses quelques lignes utiles, mis bout à bout. La page entière est dans « Actes ».",
 mots=[['Id.',"La même chose que la ligne du dessus."]],apports=[['Prouvé',"Les deux noms sont ensemble, à la date de leur mariage."]])
_f=HF+'Table-Contrats-Mariage-Jean-Dagois-Ripon-1839-AD18-1Q3902-vue62.jpg';_c=2290/2000;_e=lambda *v:tuple(round(x*_c) for x in v)
_s,_a,_b=montage('Table-Contrats-Dagois-1839.jpg',[(_f,_e(112,165,1912,280)),(_f,_e(112,320,1912,680))]);z=lambda *v,g=_b,c=_c:g(*[x*c for x in v[:4]],20*c)
page('table-dagois-1839','table-contrats-dagois-1839',_s,"Le tisserand et l'orpheline",[0,0,2061,558],
 "La table suivante est plus bavarde : elle donne le métier, le nom de la femme et le régime du mariage. Jean est sur la cinquième ligne.",
 [('jean','epoux','Le marié',"Dagois Jean, tisserand, à Préveranges","",[z(130,636,380,646),z(425,645,628,650)]),
  ('marie','epoux','La mariée',"Ripon Marie","Ailleurs, elle est écrite Rupon. Elle a perdu son père deux mois plus tôt.",[z(638,640,768,650)]),
  ('meubles','lieu','Ce qu\'il apporte',"130","Cent trente francs de meubles.",[z(838,648,900,648)]),
  ('date','temoin','La date',"11 février 1839","Le jour de leur mariage à la mairie.",[z(1265,660,1340,658)]),
  ('not','temoin','Le notaire',"Chambraud","Son nom est deux lignes plus haut.",[z(1372,498,1482,496),z(1400,661,1435,661)]),
  ('regime','temoin','Le régime',"Communauté","Ce que les époux gagnent est à tous les deux.",[z(1600,362,1705,360),z(1605,662,1645,662)])],
 ["{jean|Dagois, Jean, tisserand, Préveranges}. Rappel du nom de la femme : {marie|Ripon Marie}. Meubles et objets mobiliers : {meubles|130}. Date du contrat : {date|11 id. [février 1839]}. Notaire : {not|id. [Chambraud]}. Régime adopté : {regime|id. [communauté]}."],
 aide="Ce sont l'en-tête de la table et ses cinq premières lignes, mis bout à bout. La page entière est dans « Actes ».",
 mots=[['Id.',"La même chose que la ligne du dessus."]],apports=[['Prouvé',"Le contrat, le métier de Jean et le régime de la communauté."]])

# ---------- Michiel, Crapart, Marot : la famille d'Ernestine (27/12/2026)
_M=F+'site/pieces/';_AD='Archives départementales de Seine-et-Marne, ';_SC='Saint-Cyr-sur-Morin (Seine-et-Marne)'
page('mich-naissance','naissance-michiel-ernestine',SF+'naissance-michiel-ernestine-1.jpg',"La naissance d’Ernestine, 8 janvier 1891",[995,720,1905,1335],
 "L’acte est écrit le jour même, à la mairie de Saint-Cyr. La mention dans la marge a été ajoutée vingt-six ans plus tard, au moment du mariage.",
 [('pere','parent','Le père',"Michiel Pierre, manouvrier, âgé de vingt-sept ans","Il s’appelle Pietro. La mairie l’écrit Pierre.",[b(1342,909,1820,924,20)]),
  ('bebe','epoux','L’enfant',"Ernestine Julia, née aujourd’hui à deux heures du matin","",[b(1268,977,1888,992,20),b(1268,1006,1415,1010,20),b(1570,1134,1790,1143,20)]),
  ('mere','parent','La mère',"Crapart Blanche Désirée, âgée de vingt-quatre ans","Elle est née à Verdelot, à une quinzaine de kilomètres.",[b(1268,1040,1878,1056,20)]),
  ('marge','temoin','En marge, 1917',"Mariée à Saulchery le 14 mars 1917 avec Hardy Henri Louis","",[[1055,905,1262,1215]])],
 ["N° 4. L’an mil huit cent quatre-vingt-onze, le jeudi huit janvier (…) {pere|Michiel Pierre, manouvrier, âgé de vingt-sept ans}, demeurant à Saint-Cyr-sur-Morin, lequel nous a présenté un enfant {bebe|du sexe féminin, né aujourd’hui, huit janvier, à deux heures du matin}, de lui et de {mere|Crapart Blanche Désirée, âgée de vingt-quatre ans}, sans profession, son épouse (…) et auquel il a déclaré donner les prénoms d’{bebe|Ernestine Julia}.",
  "En marge : {marge|Par acte dressé à la mairie de Saulchery le 14 mars 1917, Michiel Ernestine Julia a contracté mariage avec M. Hardy Henri Louis.}"],
 qui='michiel pmichiel crapart',apports=[['Lu',"La date, l’heure, les noms et les âges des parents, le mariage en marge."]])
page('mich-1906','recensement-saint-cyr-1906',_M+'Michiel-recensement-1906-montage.jpg',"1906 : Ernestine fabrique des billets de banque",[0,0,1798,770],
 "Le recensement de 1906 compte la maison des Michiel sur deux pages : les parents en bas de l’une, les enfants en haut de l’autre. Les bandes sont mises bout à bout.",
 [('pierre','parent','Le père',"Michiel Pierre, 1863, Italie, charretier","Il est noté « naturalisé français ».",[b(390,368,1770,362,32)]),
  ('blanche','parent','La mère',"Crapart Blanche, 1866, Verdelot","",[b(390,440,1590,434,32)]),
  ('ern','epoux','Ernestine',"Michiel Ernestine, 1891, Saint-Cyr, fille, papetière, Banque de France","Elle a quinze ans.",[b(330,578,1740,580,32)]),
  ('enf','temoin','Les deux autres',"Ernest, 1892 ; Pauline, 1900","",[b(330,648,1740,650,30),b(330,720,1590,722,30)])],
 ["{pierre|Michiel, Pierre, 1863, Italie, naturalisé français, chef, charretier.}","{blanche|Crapart, Blanche, 1866, Verdelot, femme.}","{ern|Michiel, Ernestine, 1891, Saint-Cyr, fille, papetière, Banque de France.}","{enf|Michiel, Ernest, 1892, fils. Michiel, Pauline, 1900, fille.}"],
 aide="L’image du registre est petite : les mots se devinent mieux qu’ils ne se lisent. Le métier d’Ernestine est écrit sur deux lignes, dans la dernière colonne.",
 apports=[['Lu',"Qu’Ernestine travaille à 15 ans à la papeterie de la Banque de France."]])
page('mich-1911','recensement-saint-cyr-1911-michiel',_M+'Michiel-recensement-1911-montage.jpg',"1911 : Blanche est veuve, Ernestine est placée",[0,0,1714,520],
 "Pietro est mort depuis trois ans. Blanche tient la maison avec ses deux filles. Ernestine a vingt ans.",
 [('blanche','parent','La mère',"Crapart Blanche, Verdelot, chef, ménagère","Elle mourra quelques mois plus tard.",[b(380,345,1540,340,30)]),
  ('ern','epoux','Ernestine',"Michiel Ernestine, 1891, fille, domestique chez M. Crapart","Sans doute chez son oncle Émile, l’hôtelier.",[b(380,410,1700,404,34)]),
  ('pau','temoin','Pauline',"Michiel Pauline, 1900","Elle a dix ou onze ans. On perd sa trace après.",[b(380,490,1560,484,30)])],
 ["{blanche|Crapart, Blanche, Verdelot, chef, ménagère.}","{ern|Michiel, Ernestine, 1891, Saint-Cyr, fille, domestique, M. Crapart, Saint-Cyr.}","{pau|Michiel, Pauline, 1900, fille.}"],
 apports=[['Lu',"La composition de la maison et le métier d’Ernestine."],['Très probable',"Que M. Crapart soit l’oncle Émile, hôtelier au bourg."]])
page('mich-1911-henri','recensement-saint-cyr-1911-henri',_M+'Hardy-recensement-1911-montage.jpg',"1911 : Henri Hardy habite le même village",[0,0,1832,724],
 "La même année, le recensement compte chez un charcutier de Saint-Cyr, M. Morel, un jeune ouvrier venu de l’Aisne. C’est le futur mari d’Ernestine.",
 [('morel','temoin','Le patron',"Morel Émile, chef, charcutier, patron","",[b(355,372,1760,368,30)]),
  ('henri','epoux','Henri',"Hardy Henri, 1893, Charly-sur-Marne, ouvrier charcutier, chez M. Morel","Il a dix-huit ans.",[b(355,672,1790,676,34)])],
 ["{morel|Morel, Émile, chef, charcutier, patron.} Regnault, Eugénie, femme. Morel, Suzanne, fille. Morel, Claire, fille.","{henri|Hardy, Henri, 1893, Charly-sur-Marne (Aisne), ouvrier charcutier, M. Morel, Saint-Cyr.}"],
 apports=[['Lu',"Qu’Henri Hardy vit à Saint-Cyr en 1911."],['Très probable',"Qu’Ernestine et lui se soient connus là. Aucun papier ne le dit."]])
page('mich-pietro','deces-pietro-michiel-1908',_M+'Michiel-deces-Pietro-1908-montage.jpg',"La mort de Pietro : d’où il venait",[0,0,958,840],
 "Écrit dix-huit ans après son mariage, il redit où Pietro est né, mais se trompe sur le nom de sa mère. Il est à cheval sur deux pages.",
 [('emile','temoin','Le beau-frère',"Crapart Émile-Augustin, hôtelier, beau-frère du défunt","C’est lui qui déclare la mort.",[b(310,122,952,112,14),b(310,153,952,143,14)]),
  ('pietro','parent','Pietro',"Michiel Pietro, âgé de quarante-quatre ans, manouvrier, né à Cavasso Nuovo, province d’Udine","",[b(700,268,945,262,14),b(310,303,952,297,14),b(310,335,952,330,14)]),
  ('ne','lieu','Sa naissance',"(Italie) le vingt-quatre décembre mil huit cent soixante-trois","Son acte de mariage dit le 24 octobre.",[b(265,548,860,546,14),b(265,580,720,578,14)]),
  ('parents','parent','Ses parents',"Michiel Osvaldo et Teti Marianna, tous deux défunts","Le nom de sa mère se lit Teti ou Tete. En réalité, elle s’appelle Zambon.",[b(265,614,900,612,14)])],
 ["N° 35. Décès de Pietro Michiel, 31 juillet. (…) ont comparu {emile|Crapart Émile-Augustin, âgé de trente-neuf ans, hôtelier, beau-frère du défunt} (…) lesquels nous ont déclaré que {pietro|Michiel Pietro, âgé de quarante-quatre ans, manouvrier, domicilié en notre commune, né à Cavasso Nuovo, province d’Udine} {ne|(Italie) le vingt-quatre décembre mil huit cent soixante-trois}, du légitime mariage des défunts époux {parents|Michiel Osvaldo et Teti Marianna}, époux de Crapart Blanche Désirée (…) est décédé."],
 apports=[['Lu',"Le lieu et le jour de sa naissance, les noms de ses parents."],['À faire',"Retrouver son acte de naissance en Italie."]])
page('mich-1855','mariage-crapart-mareau-1855',_M+'Crapart-mariage-1855-montage.jpg',"1855 : la mariée a seize ans, son grand-père signe en capitales",[0,0,892,721],
 "Au mariage des grands-parents d’Ernestine, à Verdelot, trois morceaux de l’acte sont mis bout à bout.",
 [('marg','epoux','La mariée',"Marguerite Adeline Mareau, âgée de seize ans, née à Bussières","",[b(230,62,890,58,14),b(230,92,890,90,14),b(230,122,890,118,14)]),
  ('pere','parent','Son père',"Amand Apollinaire Mareau, berger","",[b(470,236,890,232,13),b(230,266,890,262,13)]),
  ('ponce','temoin','Le grand-père',"Claude Ponce Mareau, âgé de soixante et onze ans, grand-père de l’épouse","",[b(360,462,880,458,13),b(230,490,880,486,13)]),
  ('sign','temoin','Sa signature',"MARROT","À 33 ans, il déclarait ne pas savoir signer.",[[175,585,445,640]])],
 ["(…) Et demoiselle {marg|Marguerite Adeline Mareau, âgée de seize ans, manouvrière, domiciliée à Verdelot, née à Bussières le vingt et un juillet 1839} (…) fille mineure de {pere|Amand Apollinaire Mareau, berger} (…)","(…) {ponce|Claude Ponce Mareau, âgé de soixante et onze ans, grand-père de l’épouse} (…)","Signatures : Crapart Éloy, {sign|MARROT}, Crapart, Picard."],
 apports=[['Lu',"L’âge de la mariée et le lien avec Claude Ponce."]])
page('mich-1819','deces-francois-marot-1819',_M+'Marot-Hardy-1819-montage.jpg',"1819 : un Marot et un Hardy sur la même page",[0,0,949,847],
 "Au registre de Nogent-l’Artaud, la mort d’un ancêtre d’Ernestine. Sur la même page, un Hardy signe comme témoin, 98 ans avant le mariage d’Ernestine et d’Henri.",
 [('francois','parent','Le mort',"François Maraux, manouvrier, âgé de soixante-douze ans","Le même nom que Marot.",[b(190,80,900,74,16),b(190,118,900,112,16)]),
  ('ponce','parent','Son fils',"Claude Ponce Maraux, fils du défunt, qui déclare ne savoir signer","",[b(210,235,900,232,16),b(190,275,900,272,16),b(190,310,900,306,16)]),
  ('hardy','epoux','Un Hardy',"Claude Antoine Hardy, garde-port","Très probablement le frère de l’ancêtre d’Henri.",[b(320,665,820,662,16),b(235,702,820,700,16),[530,765,660,822]])],
 ["Du douze juillet 1819. Acte de décès de {francois|François Maraux, manouvrier (…) âgé de soixante-douze ans}. Sur la déclaration faite par {ponce|Claude Ponce Maraux, manouvrier (…) fils du défunt, lequel a déclaré ne savoir signer} (…)",
  "Au-dessous d’un autre acte, sur la page voisine : (…) par {hardy|Claude Antoine Hardy, garde-port} (…) lesquels ont signé. Signature : Hardy."],
 apports=[['Lu',"Les deux noms sur la même page."],['Très probable',"Que ce Claude Antoine soit un frère de l’ancêtre d’Henri."]])
page('mich-publication','publication-michiel-crapart-1890',SF+'publication-michiel-crapart-1890-1.jpg',"Cavasso, juillet 1890 : Pietro a des parents",[60,598,562,852],
 "Pietro va se marier en France. Le consulat d’Italie à Paris demande à la mairie de son village d’afficher la nouvelle. La mairie recopie la demande dans son registre.",
 [('date','temoin','La date et l’expéditeur',"12 juillet 1890, Consulat général d’Italie à Paris","",[b(222,613,540,609,9),b(236,663,532,660,11)]),
  ('pietro','epoux','Pietro',"Di Michiel Pietro, 27 ans, né à Cavasso Nuovo, journalier à Verdelot","Le nom s’écrit « Di Michiel » dans son village.",[b(290,733,542,730,9),b(222,750,542,746,9)]),
  ('parents','parent','Ses parents',"fils d’Osvaldo et de Zambon Marianna","Le nom de sa mère est Zambon. Son acte de décès français écrit « Teti » : c’est une erreur.",[b(313,768,542,764,9)]),
  ('blanche','epoux','Blanche',"Crapart Bianca Desiderata, 24 ans, cuisinière, fille de Francesco et de Mareau Margherita Adelina","Les prénoms français sont traduits.",[b(222,785,542,782,9),b(222,802,542,799,9),b(222,819,542,816,9),b(222,836,330,835,9)]),
  ('marge','lieu','En marge',"N° 5. Di Michiel Pietro e Crapart Bianca Desiderata","L’affiche reste du 13 au 24 juillet.",[[68,620,224,820]])],
 ["L’anno milleottocentonovanta addì {date|dodici luglio} nell’ufficio municipale di Cavasso Nuovo si trascrive la seguente richiesta di pubblicazione di matrimonio. {date|Consolato generale d’Italia in Parigi.} (…) si intende contrarre tra 1° {pietro|Di Michiel Pietro d’anni 27 nato a Cavasso Nuovo provincia di Udine residente in Verdelot di professione giornaliere} {parents|figlio di Osvaldo, e di Zambon Marianna} ; 2° {blanche|Crapart Bianca Desiderata d’anni 24 nata a Verdelot (…) di professione cuoca figlia di Francesco e di Mareau Margherita Adelina}.",
  "En marge : {marge|N° 5. Di Michiel Pietro e Crapart Bianca Desiderata.}"],
 qui='pmichiel crapart osmichiel mteti',mots=[['Addì',"« Le jour de », dans les actes italiens."],['Giornaliere',"Journalier : payé à la journée."]],
 apports=[['Prouvé',"Les noms des parents de Pietro, Osvaldo et Marianna Zambon."]])
page('mich-mariage','mariage-michiel-crapart-1890',SF+'mariage-michiel-crapart-1890-1.jpg',"Verdelot, lundi 27 octobre 1890 : le mariage",[20,30,1040,815],
 "Pietro épouse Blanche à la mairie de Verdelot. Les parents de Blanche sont là. Ceux de Pietro sont restés en Italie.",
 [('pierre','epoux','Le marié',"Michiel Pierre, sujet italien, manouvrier, né à Cavasso Nuovo le 24 octobre 1863","Sa fiche militaire et son acte de décès disent le 24 décembre.",[b(232,157,506,150,9),b(113,177,498,170,9),b(113,195,500,190,9),b(113,213,330,209,9)]),
  ('parents','parent','Ses parents',"Michiel Osvalde, jardinier, et Zambon Marianne, qui vivent à Cavasso","Ils sont donc tous les deux en vie en 1890.",[b(113,268,498,265,9),b(110,287,505,284,9),b(110,306,505,303,9),b(110,325,505,322,9)]),
  ('blanche','epoux','La mariée',"Crapart Blanche Désirée, cuisinière, 24 ans, née à Verdelot","",[b(167,343,520,340,9),b(110,362,500,359,9)]),
  ('consul','lieu','Le consul',"un certificat du consul général du Roi d’Italie à Paris, et deux affiches à Cavasso les 13 et 20 juillet","La mairie française a besoin de ces deux papiers pour marier un étranger.",[b(120,590,505,585,9),b(115,609,500,604,9),b(115,682,500,678,9),b(115,700,330,696,9)]),
  ('temoins','temoin','Les témoins',"Signorelli Auguste et Lazzaretto Angelo, terrassiers, amis du marié","Deux Italiens d’après leurs signatures. Les deux autres témoins, Beaujean et Gallois, sont des amis de Blanche.",[b(600,426,1025,412,9),b(590,445,1025,431,9),b(590,464,1025,450,9)]),
  ('signatures','temoin','Les signatures',"Michiel, Blanche Crapart, Crapart, A. Marrot","La mère de Blanche signe « A. Marrot », comme son grand-père en 1855.",[[597,645,715,692],[737,693,892,724],[780,645,1010,692]])],
 ["N° 45. (…) sont comparus publiquement {pierre|le sieur Michiel Pierre, sujet italien, manouvrier, âgé de vingt-six ans, né à Cavasso Nuovo, province d’Udine (Italie), le vingt-quatre octobre mil huit cent soixante-trois} (…) {parents|fils majeur et légitime de Michiel Osvalde, jardinier, âgé de soixante-trois ans, et de Zambon Marianne, sans profession (…), domiciliés ensemble au dit Cavasso Nuovo}, d’une part ; et demoiselle {blanche|Crapart Blanche Désirée, cuisinière, âgée de vingt-quatre ans, née en cette commune} (…)",
  "(…) {consul|un certificat (…) par le consul général de Sa Majesté le Roi d’Italie à la résidence de Paris (…) les publications ont été faites à la mairie du dit Cavasso Nuovo les dimanches treize et vingt juillet} (…)",
  "En présence des sieurs : {temoins|1° Signorelli Auguste, terrassier, âgé de trente-quatre ans, (…) ami de l’époux ; 2° Lazzaretto Angel, terrassier, âgé de vingt-sept ans, (…) ami de l’époux} (…)",
  "Signatures : {signatures|Michiel, Blanche Crapart, Crapart, A. Marrot, Signorelli Augusto, Lazzaretto Angelo, Beaujean, Gallois.}"],
 qui='pmichiel crapart osmichiel mteti feloi mareau',mots=[['Sujet italien',"De nationalité italienne."],['Terrassier',"Il creuse et déplace la terre, sur les chantiers."]],
 apports=[['Lu',"La date du mariage, les parents des deux époux, les témoins."]])
page('mich-matricule','matricule-pietro-michiel',SF+'matricule-pietro-michiel-1.jpg',"Sa fiche militaire : 1,64 mètre et une signature française",[75,70,665,900],
 "Devenu français, Pietro entre sur les registres de l’armée. Il n’a plus l’âge du service actif : il passe directement dans la territoriale, la réserve des hommes mûrs.",
 [('ne','lieu','Sa naissance',"Né le 24 décembre 1863 à Cavasso Nuovo","",[b(93,173,434,168,10)]),
  ('parents','parent','Ses parents',"fils d’Osvaldo et de Teté Marianna","Encore « Teté » au lieu de Zambon.",[b(87,234,432,230,10)]),
  ('corps','temoin','Son portrait',"Cheveux et yeux châtains, menton rond, 1 mètre 64","",[[442,128,640,222]]),
  ('instruction','temoin','Son instruction',"Degré : 0","0 veut dire qu’il ne sait ni lire ni écrire. Il sait pourtant signer.",[[455,262,610,300]]),
  ('francais','epoux','Français',"Naturalisé français par décret du 23 novembre 1895","",[b(115,405,414,401,12),b(115,421,414,418,10)]),
  ('periode','temoin','Au régiment',"Une période d’exercices au 36e territorial, du 3 au 16 octobre 1898","Deux semaines, à 34 ans.",[b(120,866,378,862,9),b(120,879,378,875,9)]),
  ('mort','parent','La fin',"Décédé le 31 juillet 1908 à Saint-Cyr-sur-Morin","",[b(120,785,433,780,11)])],
 ["{ne|Né le 24 décembre 1863 à Cavasso Nuovo}, (…) {parents|fils de Osvald et de Teté Marianne}.","{corps|Cheveux, sourcils, yeux châtains (…), menton rond, taille 1 m 64.} {instruction|Degré d’instruction : 0.}","{francais|Naturalisé français par décret en date du 23 novembre 1895.}","{periode|A accompli une période d’exercices dans le 36e régiment territorial d’infanterie du 3 au 16 octobre 1898.}","{mort|Décédé le 31 juillet 1908 à Saint-Cyr-sur-Morin.}"],
 mots=[['Territoriale',"L’armée des hommes les plus âgés, rappelés en cas de guerre."]],
 apports=[['Lu',"La date de naturalisation, la taille, la période à l’armée."]])
page('mich-osvaldo','deces-osvaldo-michiel-1896',SF+'deces-osvaldo-michiel-1896-1.jpg',"1896 : Osvaldo meurt au bord de la lagune",[0,590,772,1085],
 "Le père de Pietro meurt à Malamocco, un village de la lagune de Venise, à une centaine de kilomètres de chez lui. Il a 77 ans, et l’acte le dit toujours maraîcher.",
 [('date','temoin','La déclaration',"26 novembre 1896","",[b(281,608,762,605,11)]),
  ('declarants','temoin','Ceux qui déclarent',"Un balayeur de 27 ans et un batelier de 70 ans, de Venise","Ce ne sont pas des proches : ils déclarent aussi les morts voisins de la page.",[b(262,706,766,703,11),b(262,730,766,727,11),b(262,755,766,752,11),b(262,779,766,776,11)]),
  ('mort','epoux','Osvaldo',"De Michiele Osvaldo, dit Mas, 77 ans, maraîcher, habitant Cavasso où il est né","« Mas » est un surnom, qui sépare les branches de ce nom très répandu au village.",[b(262,826,766,822,11),b(257,850,766,846,11),b(262,874,766,870,11)]),
  ('inconnus','parent','Ses parents',"On ignore le nom de son père et celui de sa mère","Les déclarants ne le connaissent pas assez.",[b(262,897,766,894,11),b(262,921,580,918,11)]),
  ('zambon','epoux','Sa femme',"marié à Zambon Marianna","C’est ce qui permet d’être sûr que c’est bien lui.",[b(600,920,766,918,11),b(262,944,462,941,11)])],
 ["L’anno milleottocentonovantasei, addì {date|ventisei di novembre} (…) Uffiziale dello Stato Civile del Comune di Venezia, {declarants|sono comparsi Giustini Angelo, di anni ventisette, spazzino (…) e Focardi Lodovico, di anni settanta, barcajuolo}, i quali mi hanno dichiarato che a ore antimeridiane quattro (…) di jeri, nella casa posta in Malamocco, è morto {mort|De Michiele Osvaldo detto Mas, di anni settantasette, ortolano, residente in Cavasso Nuovo, nato in detto luogo}, {inconnus|da ignorasi la paternità (…) e da ignorasi la maternità}, {zambon|marito di Zambon Marianna}."],
 qui='osmichiel mteti pmichiel',mots=[['Ortolano',"Maraîcher."],['Barcajuolo',"Batelier."],['Spazzino',"Balayeur."],['Da ignorasi',"« On ne sait pas. »"]],
 apports=[['Lu',"Le jour et le lieu de sa mort, son âge, son métier, sa femme."]])

page('mich-anna','mariage-costantin-michiel-1884',SF+'mariage-costantin-michiel-1884-1.jpg',"Cavasso, 1884 : Anna, la sœur de Pietro, se marie",[20,30,975,1110],
 "Six ans avant son frère, Anna Michiel épouse au village un ouvrier de terrazzo du village voisin d’Arba. Ses deux parents sont encore en vie.",
 [('date','temoin','Le jour',"30 novembre 1884, à la maison communale de Cavasso Nuovo","",[b(390,135,955,130,16)]),
  ('antonio','temoin','Le marié',"Costantin Antonio, 38 ans, « terazzajo », né et habitant à Arba","Il fabrique les sols en terrazzo, une spécialité de ce coin du Frioul.",[b(388,320,955,318,16),b(388,350,900,348,16)]),
  ('anna','epoux','Anna',"Di Michiel Anna, 29 ans, paysanne, née à Cavasso Nuovo","",[b(640,412,945,410,14),b(385,443,940,440,15)]),
  ('parents','parent','Ses parents',"fille d’Osvaldo et de Maria Zambon","« Maria » est Marianna. Tous deux habitent Cavasso.",[b(515,473,945,470,14),b(385,503,860,500,15)]),
  ('bans','lieu','Les annonces',"à Cavasso Nuovo et à Arba, les 16 et 23 novembre","",[b(378,925,945,918,17),b(378,955,945,950,17)]),
  ('sign','temoin','Sans signature',"les époux se déclarent « illetterati »","Ni elle ni lui ne savent écrire.",[b(378,988,945,983,17),b(378,1018,900,1012,17)])],
 ["L’anno milleottocentottantaquattro addì {date|trenta di Novembre} (…) sono personalmente comparsi : 1. {antonio|Costantin Antonio, di anni trentaotto, terazzajo, nato in Arba residente in Arba} (…) 2. {anna|Di Michiel Anna di anni ventinove, contadina, nata in Cavasso Nuovo} (…) {parents|figlia di Osvaldo (…) e di Maria Zambon, residente in Cavasso Nuovo}.",
  "(…) le pubblicazioni di matrimonio seguite {bans|in Cavasso Nuovo ed in Arba nei giorni sedici e ventitre Novembre} (…) Letto, confermato e firmato ad eccezione degli {sign|sposi che si dichiarono illetterati}."],
 qui='annami acostantin osmichiel mteti',mots=[['Contadina',"Paysanne."],['Terazzajo',"Ouvrier qui pose les sols en terrazzo, faits d’éclats de pierre liés au mortier puis polis."],['Illetterati',"Qui ne savent ni lire ni écrire."]],
 apports=[['Lu',"La sœur de Pietro, son mari, et que les deux parents vivent en 1884."]])
page('mich-marianna','deces-marianna-zambon-1905',SF+'deces-marianna-zambon-1905-1.jpg',"Février 1905 : Marianna meurt à Borgo Zamboni",[0,0,959,780],
 "La mère de Pietro a vécu neuf ans de plus que son mari. Son acte de décès est le seul papier lu qui nomme ses parents.",
 [('date','temoin','La déclaration',"3 février 1905","",[b(335,122,900,118,15)]),
  ('decl','temoin','Ceux qui déclarent',"Zambon Mattia, 60 ans, propriétaire, et Mariutto Alvise, 68 ans, sacristain","Le premier porte son nom : peut-être un parent.",[b(340,268,900,265,14),b(340,298,700,296,14),b(340,328,900,324,14)]),
  ('lieu','lieu','La maison',"à Borgo Zamboni, au numéro 2","Le hameau porte le nom de sa famille.",[b(340,388,895,384,14),b(340,418,545,415,12)]),
  ('mort','epoux','Marianna',"Zambon Mariana, 76 ans, ménagère, née à Cavasso","Morte la veille, le 2 février, à six heures du matin.",[b(550,418,895,415,14),b(338,448,885,446,14)]),
  ('pere','parent','Ses parents',"fille de feu Sante, paysan, et de feue Pinal Anna, paysanne","Ce sont les arrière-arrière-grands-parents d’André Hardy.",[b(340,478,895,476,14),b(330,508,895,505,14)]),
  ('veuve','epoux','Veuve',"veuve de Di Michiel Osvaldo","",[b(340,538,890,534,14)])],
 ["L’anno millenovecentocinque, addì {date|tre di Febbraio} (…) sono comparsi {decl|Zambon Mattia, di anni sessanta, possidente, (…) e Mariutto Alvise, di anni sessantaotto, santese} (…) nella casa posta in {lieu|Borgo Zamboni al numero due} è morta {mort|Zambon Mariana, di anni settantasei, casalinga, residente in questo Comune, nata in questo Comune}, da {pere|fu Sante (…) e da fu Pinal Anna}, {veuve|vedova a Di Michiel Osvaldo}."],
 qui='mteti szambon apinal osmichiel',mots=[['Fu',"« Feu » : la personne est morte."],['Possidente',"Propriétaire."],['Santese',"Sacristain."],['Borgo',"Un hameau, un groupe de maisons."]],
 apports=[['Lu',"Le jour et la maison de sa mort, et les noms de ses parents."]])
page('mich-emile','matricule-emile-crapart',SF+'matricule-emile-crapart-1.jpg',"1917 : l’oncle Émile ne rentre pas",[60,30,1300,1940],
 "La fiche militaire de l’oncle hôtelier. Il est rappelé à 45 ans, garde des voies puis sapeur, et meurt à l’hôpital militaire.",
 [('ne','lieu','Sa naissance',"Né le 24 février 1869 à Verdelot","",[b(170,352,640,346,18)]),
  ('parents','parent','Ses parents',"fils d’Eloi François et de Marot Adeline","Les grands-parents d’Ernestine.",[b(170,472,780,468,18)]),
  ('portrait','temoin','Son portrait',"Cheveux châtains, yeux gris, 1 mètre 69","",[[852,345,1250,455]]),
  ('blois','temoin','Service à 21 ans',"Dirigé le 13 novembre 1890 sur le 113e régiment d’infanterie","Ce régiment est à Blois : sa femme en vient.",[b(216,830,850,822,18),b(216,930,800,926,18)]),
  ('guerre','temoin','1914',"Garde des voies de communication du 2 août 1914, puis passé au 5e régiment du génie","",[b(200,1600,820,1590,18),b(200,1628,815,1620,18)]),
  ('accident','temoin','L’accident',"Entré à l’hôpital de Coulommiers, des suites d’un accident en service du 22 juin 1917","À La Ferté-sous-Jouarre.",[b(200,1676,780,1672,18),b(200,1698,770,1694,18),b(200,1722,815,1716,18)]),
  ('mort','epoux','La mort',"Décédé au dit hôpital le 6 juillet 1917 des suites de sa maladie","Il n’a pas été reconnu « mort pour la France ».",[b(205,1765,750,1760,22),b(205,1795,500,1792,20)])],
 ["{ne|Né le 24 février 1869 à Verdelot}, (…) {parents|fils d’Eloi François et de Marot Adeline}. {portrait|Cheveux et sourcils châtains, yeux gris, taille 1 m 69.}","{blois|Dirigé le 13 novembre 1890 sur le 113e régiment d’infanterie (…) Certificat de bonne conduite accordé.}","{guerre|G.V.C. du 2 août 1914 (…) Passé au 5e régiment du génie.} Détaché aux travaux agricoles le 15 mars 1917. {accident|Entré le 2 juillet 1917 à l’hôpital complémentaire 57 à Coulommiers (…) accident en service commandé le 22 juin 1917 à La Ferté-sous-Jouarre.}","{mort|Décédé au dit hôpital le 6 juillet 1917 des suites de sa maladie.}"],
 qui='emilecr feloi mareau',mots=[['G.V.C.',"Garde des voies de communication : des hommes mûrs qui surveillent les voies et les ponts."],['Sapeur',"Soldat du génie."]],
 apports=[['Lu',"La date et la cause de sa mort."]])

# ---------- Les Hardy : le mariage qui prouve la lignée (27/12/2026)
_s,*_=montage('Hardy-mariage-1851-montage.jpg',[(SF+'mariage-hardy-bourgogne-1851-1.jpg',(1140,760,1850,1285)),(SF+'mariage-hardy-bourgogne-1851-2.jpg',(285,190,1000,1280)),(SF+'mariage-hardy-bourgogne-1851-2.jpg',(1040,180,1850,490))])
page('hardy-1851','mariage-hardy-bourgogne-1851',_s,"Saint-Eugène, 1851 : Jean-Baptiste dit de qui il est le fils",[0,0,810,1953],
 "Jusqu’à cet acte, aucun papier ne reliait Jean-Baptiste Hardy à ses parents. Il est coupé en deux pages. Les trois morceaux sont mis bout à bout.",
 [('jean','epoux','Le marié',"Germain Jean Baptiste Hardy, berger, né à Nogent-l’Artaud en août 1826","L’acte dit le 25 ; son acte de naissance dit le 24.",[b(230,182,700,178,15),b(30,214,660,210,15),b(30,246,680,242,15)]),
  ('pere','parent','Son père et sa mère',"fils mineur de Louis Germain Hardy, manouvrier, et de feue Victoire Léocade Garnier","C’est la phrase qui manquait.",[b(25,312,690,308,15),b(20,346,690,342,15),b(30,379,680,375,15)]),
  ('marie','epoux','La mariée',"Marie Louise Bourgogne, domestique, née à Saint-Eugène","L’acte lui donne le 14 janvier 1830. Son acte de naissance dit le 23 octobre 1829.",[b(35,563,705,568,14),b(15,594,705,600,14)]),
  ('bourg','parent','Ses parents',"fille de François Bourgogne et de feue Françoise Petit","Sa mère s’appelait en réalité Marie Louise Petit.",[b(15,656,710,663,14),b(10,688,710,696,14)]),
  ('unis','temoin','Le mariage',"Germain Jean Baptiste Hardy et Marie Louise Bourgogne sont unis","",[b(20,1286,705,1294,14),b(20,1318,490,1324,14)]),
  ('temoins','temoin','Les témoins',"Sébastien Désiré Garnier, oncle maternel, et Auguste Bourgeois, beau-frère","L’oncle porte le nom de sa mère.",[b(20,1381,700,1390,14),b(15,1412,705,1422,14),b(10,1445,705,1456,14)]),
  ('signe','epoux','Les signatures',"Germain Hardy, et son père : Hardy","La mariée ne sait pas signer.",[[245,1860,640,1945],[255,1775,420,1835]])],
 ["(…) Ont comparu {jean|Germain Jean Baptiste Hardy, berger, âgé de vingt-quatre ans huit mois, né à Nogent-l’Artaud le vingt-cinq août mil huit cent vingt-six}, (…) domicilié à Blesmes, {pere|fils mineur de Louis Germain Hardy, manouvrier, domicilié à la Chapelle-sur-Chézy, et de feue Victoire Léocade Garnier} (…) ici présent et consentant, d’une part.",
  "Et {marie|Marie Louise Bourgogne, domestique, âgée de vingt et un ans, née à Saint-Eugène le quatorze janvier mil huit cent trente} (…) {bourg|fille majeure de François Bourgogne, manouvrier domicilié en cette commune, et de Françoise Petit, décédée} (…)",
  "(…) déclarons au nom de la loi que {unis|Germain Jean Baptiste Hardy et Marie Louise Bourgogne sont unis par le mariage}.",
  "{temoins|En présence de Sébastien Désiré Garnier, vigneron, âgé de cinquante-sept ans, domicilié à Saulchery, oncle maternel de l’époux ; d’Auguste Bourgeois, berger, (…) beau-frère de l’époux} (…)",
  "Signatures : {signe|Germain Hardy, Hardy}, Bourgogne, Dehan, Garnier."],
 qui='jbh bourgogne louisgerm garnier fremybourg mlpetit',mots=[['Fils mineur',"Il n’a pas 25 ans : il lui faut l’accord de son père."],['Feue',"Morte."]],
 apports=[['Prouvé',"Que Jean-Baptiste est le fils de Louis Germain Hardy et de Victoire Garnier. La lignée remonte ainsi d’acte en acte jusqu’à Pavant."]])
page('gustave-mort','mort-pour-la-france-gustave-bourniche',SF+'mort-pour-la-france-gustave-bourniche-1.jpg',"La fiche de Gustave, mort en novembre 1914",[30,10,595,890],
 "L’armée remplit une fiche pour chaque soldat mort à la guerre. Celle de Gustave Bourniche, le plus jeune frère de Marie Zélia, tient sur une page.",
 [('nom','epoux','Le soldat',"Bourniche Gustave Frédéric, soldat de 2e classe au 67e régiment d’infanterie","",[[120,68,480,118],[110,128,500,240]]),
  ('mort','parent','Sa mort',"14 novembre 1914, à l’hôpital de Dijon, de blessures de guerre","Trois mois après la mobilisation.",[[225,325,530,360],[60,362,560,400],[160,405,500,442]]),
  ('ne','lieu','Sa naissance',"Né le 22 décembre 1880 à Charly","Il avait 33 ans.",[[90,490,430,528],[110,532,540,568]])],
 ["{nom|Bourniche, Gustave Frédéric. Grade : 2e classe. Corps : 67e régiment d’infanterie.} Classe 1900, matricule 160, Soissons.","{mort|Mort pour la France le 14 novembre 1914 à l’hôpital de Dijon (Côte-d’Or). Genre de mort : blessures de guerre.}","{ne|Né le 22 décembre 1880 à Charly (Aisne).}"],
 qui='gustavebn bourniche',apports=[['Lu',"Le régiment, la date, le lieu et la cause de sa mort."]])

# ---------- Velay d'Orange, les frères et sœurs (27/12)
VF=F+'velay/fratries-orange/'
page('carmes-1836','recensement-1836-orange-antoine-vellein-et-esprit-vellein-concierge',VF+'Recensement-1836-Orange-Antoine-Vellein-et-Esprit-Vellein-concierge.jpg',"Le recensement de 1836 : le père et le fils sur la même page",
 [60,80,1260,1720],
 "La mairie note chaque habitant. En haut, Antoine avec sa seconde femme et une fille du premier mariage. En bas, son fils Esprit avec les siens.",
 [('antoine','epoux','Le père',"Vellein Antoine, tisserand, 52 ans, veuf en premières noces de Marguerite Gazet","La note dans la marge dit son premier mariage.",[[153,353,1221,407]]),
  ('coste','parent','La seconde femme',"Coste Thérèse, femme Vellein, 43 ans","",[[153,409,1221,461]]),
  ('jeanne','parent','La sœur d’Esprit',"Vellein Jeanne, couturière, 31 ans, enfant du premier lit","« Du premier lit » veut dire du premier mariage.",[[153,464,1221,514]]),
  ('esprit','epoux','Esprit',"Vellein Esprit, concierge, 35 ans","On le connaissait tisserand. En 1836, il est concierge.",[[153,1415,1221,1468]]),
  ('foyer','epoux','Sa femme et leur fils',"Saumade Élisabeth, 33 ans, et Vellein Roch, 9 ans","",[[153,1470,1221,1521],[153,1522,1221,1574]])],
 ["Ménage 701. {antoine|2753. Vellein Antoine, tisserand, 52 ans, veuf en 1res noces de Margte Gazet.} {coste|2754. Coste, femme Vellein, Thérèse, 43 ans.} {jeanne|2755. Vellein Jeanne, couturière, 31 ans, enfant du 1er lit.}",
  "Ménage 707. {esprit|2772. Vellein Esprit, concierge, 35 ans.} {foyer|2773. Saumade, femme Vellein, Élisabeth, 33 ans. 2774. Vellein Roch, 9 ans.}"],
 apports=[['Lu',"Les deux foyers, les âges et les métiers."],['Non transcrit',"Les voisins de la même page."]])
page('henri-insoumis','matricule-henri-eugene-velay-classe-1912',VF+'Matricule-Henri-Eugene-Velay-classe-1912.jpg',"La fiche d’Henri : un soldat mort depuis quatorze ans",
 [100,60,740,1060],
 "L’armée ouvre une fiche au nom de chaque garçon de la classe. Celle d’Henri Eugène Velay se termine par une radiation, douze ans après.",
 [('nom','epoux','Le nom',"Velay, Henri Eugène","Le trait en travers raye la fiche.",[[124,77,503,135]]),
  ('ne','lieu','La naissance',"Né le 29 février 1892 à Orange, fils de Marius Claude et de Marie Joséphine Dominique","",[[128,164,503,256]]),
  ('insoumis','temoin','L’armée le cherche',"Déclaré insoumis le 4 décembre 1913. Mobilisation générale du 2 août 1914 : n’a pas rejoint","Un insoumis est un appelé qui ne se présente pas.",[[128,416,503,480]]),
  ('mort','parent','La réponse',"Rayé de l’insoumission le 5 novembre 1925, décédé à Avignon le 26 mars 1899","L’avis de décès n’arrive à l’armée qu’en 1925.",[[128,486,503,558]])],
 ["{nom|Velay, Henri Eugène.} {ne|Né le 29 février 1892 à Orange, fils de Marius Claude et de Dominique Marie Joséphine.}",
  "{insoumis|Appelé au 52e régiment d’infanterie à Montélimar. Manque à l’appel. Déclaré insoumis le 4 décembre 1913. Mobilisation générale du 2 août 1914. N’a pas rejoint.} {mort|Rayé du contrôle de l’insoumission le 5 novembre 1925, étant décédé à Avignon le 26 mars 1899.}"],
 apports=[['Lu',"La naissance, les parents, l’insoumission et la date de la mort."]])

# ---------- Velay : la condamnation de Louis, le décès d'Élisabeth, le contrat de 1823
VE_='/mnt/project-files/velay/'
page('louis-condamnation','matricule-louis-pierre-marius-vellein-classe-1907',VE_+'fratries-orange/Matricule-Louis-Vellein-classe-1907-feuillet-rapporte.jpg',"Le feuillet collé sur la fiche de Louis",
 [150,30,590,965],"Un papier ajouté sur la fiche militaire : en 1940, Louis, boucher, est condamné pour avoir vendu du porc trop cher.",
 [('qui','epoux','Louis',"Vellein Louis Pierre Marius, boucher","La fiche garde l’orthographe de sa naissance. Son surnom est « Velay ».",[[186,42,520,98]]),
  ('juge','temoin','Le jugement',"Jugement par défaut du tribunal correctionnel d’Orange, 28 décembre 1940","« Par défaut » veut dire qu’il n’était pas à l’audience. Le jugement lui est remis en main propre le 19 février 1941.",[[180,736,525,776]]),
  ('peine','parent','La peine',"Vingt-cinq jours de prison avec sursis, cent francs d’amende et les frais","Avec le sursis, il ne va pas en prison.",[[178,778,525,819]]),
  ('motif','parent','Le motif',"Hausse illicite (viande de porc), le 17 septembre 1940","Il a vendu au-dessus du prix autorisé.",[[178,805,525,833]])],
 ["{qui|Vellein. Louis Pierre Marius, surnom Velay.} Condamnations. {juge|Condamné par jugement par défaut du tribunal correctionnel d’Orange du 28-12-1940, signifié le 19-2-1941 à personne,} {peine|à vingt cinq jours d’emprisonnement, à cent francs d’amende et aux dépens, avec sursis pour la prison,} {motif|pour hausse illicite (viande de porc) commis le 17-9-1940}, (…)"],
 date='1940',mots=[['Par défaut',"Jugé sans être présent."],['Sursis',"La peine n’est pas exécutée, sauf nouvelle condamnation."],['Hausse illicite',"Vendre plus cher que le prix fixé par les autorités."]],
 apports=[['Lu',"La date, le tribunal, la peine et le motif."],['Pas lu',"Le jugement lui-même, qui n’est pas en ligne."]])
page('elisabeth-1880','deces-elisabeth-saumade-1880',VE_+'enregistrement/Deces-Elisabeth-Saumade-1880.jpg',"Le décès d’Élisabeth, rue Grande-Fusterie",
 [0,90,1400,720],"Élisabeth Saumade, veuve d’Esprit, meurt à 76 ans dans la maison de son fils Antoine Roch.",
 [('date','temoin','Le jour',"Treize juillet 1880","",[[420,108,1280,150]]),
  ('elle','epoux','Élisabeth',"Élisabeth Saumade, sans profession, âgée de soixante-seize ans","Son nom est écrit en grand, pour le retrouver.",[[320,312,1340,405]]),
  ('parents','parent','Ses parents',"Fille de feu Jean Saumade et de défunte Jeanne Rouvier","« Feu » et « défunte » : ils sont morts tous les deux.",[[320,398,1340,436]]),
  ('mari','epoux','Son mari',"Veuve d’Esprit Antoine Vellein","",[[320,434,1340,472]]),
  ('maison','temoin','La maison',"Dans son domicile, rue Grande Fusterie n° trente-cinq","La même adresse que son fils aux recensements.",[[320,474,1340,515]])],
 ["N° 126. L’an mil huit cent quatre-vingt, et le {date|treize juillet} (…) nous ont déclaré que {elle|Élisabeth Saumade, sans profession, âgée de soixante-seize ans}, née et domiciliée à Orange, {parents|fille de feu Jean Saumade et de défunte Jeanne Rouvier} son épouse, {mari|veuve d’Esprit Antoine Vellein}, est décédée aujourd’hui à dix heures du matin, {maison|dans son domicile, rue Grande Fusterie n° trente cinq}."],
 apports=[['Lu',"La date exacte de sa mort, qu’on ne connaissait pas, et l’adresse."]])
page('contrat-velay-1823','table-contrats-mariage-orange-1823-vellein-saumade',VE_+'enregistrement/Table-Contrats-mariage-Orange-1823-Vellein-Saumade.jpg',"Le contrat d’Esprit : un métier à tisser et une vigne",
 [140,130,1720,700],"Trois jours avant le mariage, Esprit et Élisabeth passent chez le notaire. Le bureau de l’enregistrement résume l’acte en une ligne.",
 [('qui','epoux','Esprit',"Velay Antoine Esprit, tisseur, Orange, et Saumade","Ici le nom est déjà écrit Velay.",[[150,545,700,610]]),
  ('meubles','parent','Les meubles',"Donation mobilière : un métier de tisserand et deux draps de lit, 26 francs","",[[700,545,900,615]]),
  ('vigne','parent','La vigne',"Donation immobilière : 26 ares 75 centiares de vigne à Orange","La surface est une lecture probable, et le nom du quartier n’est pas lisible.",[[930,545,1150,620]]),
  ('notaire','temoin','Le notaire',"16 novembre 1823, maître Meissonnier","",[[1150,555,1430,595]])],
 ["{qui|Velay. Antoine Esprit, tisseur, Orange. Saumade.} {meubles|Donation mobilière un métier de tisserand et 2 draps de lit, 26 F.} {vigne|Donation immobilière : 26 ares 75 centiares vigne à Orange, quartier (…)} {notaire|16 novembre 1823, Meissonnier, 24 novembre 1823.}"],
 mots=[['Donation',"Ce que les parents donnent à leur enfant au moment du mariage."],['Are',"100 mètres carrés. La vigne fait donc environ un quart d’hectare."]],
 apports=[['Lu',"Le notaire, la date et ce qu’Esprit reçoit."],['Pas en ligne',"Le contrat lui-même, chez le notaire."]])

# ---------- Volle, les frères de Marius (27/12)
VF='/mnt/project-files/volle/fratries/';VS='/mnt/project-files/site/pieces/volle/'
page('ayme-carte','carte-combattant-ayme-volle-1929',VF+'Carte-combattant-Ayme-Volle-1888(frere-Marius).jpg',"La carte du combattant d'Aymé, avec sa photo",[20,20,1032,660],
 "En 1929, l'État donne une carte à ceux qui ont combattu. Celle d'Aymé porte sa photo et sa signature.",
 [('photo','temoin','Sa photo',"Une photo collée dans le coin, avec le timbre en relief de l'Office.","Cheveux courts, moustache, veston sombre et cravate rayée.",[[92,262,338,578]]),
  ('nom','epoux','Son nom',"M. Volle, prénoms : Aymé","Il écrit son prénom avec un y. Les recensements l'écrivent aussi « Aimé ».",[[440,232,940,270],[380,268,900,305]]),
  ('domicile','lieu','Chez lui',"Domicile : Mézilhac. Né le 17-3-1888 à Mézilhac, Ardèche","",[[370,305,720,342],[370,345,965,385],[390,378,960,418]]),
  ('date','parent','La date',"À Privas, le 29 juin 1929","Il a 41 ans. La guerre est finie depuis plus de dix ans.",[[575,418,975,455]]),
  ('signature','temoin','Sa signature',"Volle","",[[820,490,955,592]])],
 ["Office national du combattant. Comité départemental de l'Ardèche. Carte du combattant n° 8871.","Délivrée à {nom|M. Volle, prénoms : Aymé}. {domicile|Domicile : Mézilhac. Né le 17-3-1888 à Mézilhac, Ardèche}.","{date|À Privas, le 29 juin 1929}. {photo|[Photo]}. Le titulaire : {signature|Volle}."],
 apports=[['Lu',"Le nom, la naissance, le domicile et la date."]])
page('ayme-fiche','fiche-matricule-ayme-volle',VF+'Registre-Matricule-Ayme-Volle-1888(frere-Marius)-1908-matricule769-vue3.jpg',"La fiche militaire d'Aymé : deux blessures et une citation",[55,40,1005,1290],
 "L'armée ouvre une fiche pour chaque homme de 20 ans et la suit pendant vingt-cinq ans. Celle d'Aymé est couverte de papiers collés. Sur cette vue, le papier est rabattu sur une partie des lignes.",
 [('nom','epoux','Aymé',"Volle, Aymé","",[[115,55,520,150]]),
  ('etat','lieu','Sa naissance',"Né le 17 mars 1888 à Mézilhac, profession de boulanger, fils d'André et de Beydon Eliza","Ses parents sont nommés : c'est le frère de Marius.",[[130,190,635,240],[130,270,635,338]]),
  ('portrait','temoin','Son signalement',"Cheveux et sourcils bruns, yeux roux, nez gros, taille 1 m 63","",[[640,188,935,335]]),
  ('depart','lieu','Le service',"Incorporé à compter du 6 octobre 1909. Envoyé dans la disponibilité le 24 septembre 1911","Deux ans dans les commis et ouvriers d'administration, où l'armée place souvent les boulangers.",[[115,560,635,610]]),
  ('guerre','parent','La guerre',"Rappelé (…) arrivé le 3 août 1914. Passé au 24e bataillon de chasseurs à pied le 15 mai 1915, au 51e le 5 juin 1916","De l'arrière, il passe en première ligne.",[[115,632,645,712]]),
  ('campagne','temoin','Campagne',"Contre l'Allemagne, du 3 août 1914 au 21 mars 1919","",[[112,1100,365,1152]]),
  ('citation','parent','La citation',"Cité à l'ordre du 51e bataillon de chasseurs (…) « Bon chasseur. Belle attitude au feu. » Croix de guerre, étoile de bronze","La citation parle des combats du 13 au 17 août 1916.",[[368,1103,640,1195]]),
  ('blessures','parent','Les deux blessures',"Blessé le 16 août 1916 à Maurepas, éclat d'obus, bras gauche. Blessé le 2 octobre 1918 à Saint-Quentin, plaie au pied gauche par balle","Deux blessures, à deux ans d'écart.",[[368,1195,640,1252]]),
  ('carte','temoin',"L'après-guerre","Certif[icat de] combattant, 6 mai 1929","",[[642,1200,895,1240]])],
 ["{nom|Volle, Aymé}. {etat|Né le 17 mars 1888 à Mézilhac, profession de boulanger, fils d'André et de Beydon Eliza}. {portrait|Cheveux et sourcils bruns, yeux roux, nez gros, taille 1 m 63}.",
  "{depart|Incorporé à compter du 6 octobre 1909. Envoyé dans la disponibilité le 24 septembre 1911}. {guerre|Rappelé à l'activité, arrivé le 3 août 1914. Passé au 24e bataillon de chasseurs à pied le 15 mai 1915, au 51e le 5 juin 1916}.",
  "Campagne : {campagne|contre l'Allemagne, du 3 août 1914 au 21 mars 1919}. {citation|Cité à l'ordre du 51e bataillon de chasseurs, n° 110 du 27 août 1916 : « Bon chasseur. Belle attitude au feu. A été blessé au cours des opérations du 13 au 17 août 1916. » Croix de guerre, étoile de bronze}.",
  "{blessures|Blessé le 16 août 1916 à Maurepas, éclat d'obus, bras gauche. Blessé le 2 octobre 1918 à Saint-Quentin, plaie au pied gauche par balle}. {carte|Certificat de combattant, 6 mai 1929}."],
 k=2927/1500,apports=[['Lu',"Ses régiments, ses blessures et sa citation."]])
def _t(z,y):return lambda x0,y0,x1,y1:[x0-z[0],y0-z[1]+y,x1-z[0],y1-z[1]+y]
H=_t((2550,2485),354)
page('mezilhac-1921','recensement-mezilhac-1921-volle',VS+'mezilhac-1921-lignes.jpg',"Le recensement de 1921 : le café et le fournil",[0,0,2240,974],
 "La mairie écrit les habitants maison par maison. Dans la même maison du village vivent les vieux parents avec Eugène, et Aymé avec sa femme. Ce sont les lignes de la famille, sous l'en-tête de la page.",
 [('andre','epoux','Le père',"Volle André, 1848, chef de ménage, cafetier","Il a 72 ou 73 ans et tient toujours son café.",[H(3040,2482,4600,2580)]),
  ('elisa','epoux','La mère',"Volle Elisa, 1847, son épouse","Elle meurt trois ans plus tard.",[H(3040,2590,4600,2690)]),
  ('eugene','parent','Eugène',"Volle Eugène, 1878, son fils, cultivateur","",[H(3040,2697,4600,2797)]),
  ('ayme','parent','Aymé',"Volle Aimé, 1888, chef de ménage, boulanger","Il a son propre foyer.",[H(3040,2800,4600,2900)]),
  ('irma','epoux','Sa femme',"Volle Irma, 1891, née à Lachamp-Raphaël, son épouse","Née Ranchon.",[H(3040,2903,4600,3000)]),
  ('emile','temoin',"L'apprenti","Ranchon Émile, 1903, frère de l'épouse, apprenti boulanger","Le jeune frère d'Irma apprend le métier chez Aymé.",[H(3040,3005,4600,3103)])],
 ["Chef-lieu de Mézilhac. Maison 1.","{andre|50. Volle André, 1848, chef de ménage, cafetier.} {elisa|51. Volle Elisa, 1847, son épouse.} {eugene|52. Volle Eugène, 1878, son fils, cultivateur.}","{ayme|53. Volle Aimé, 1888, chef de ménage, boulanger.} {irma|54. Volle Irma, 1891, Lachamp-Raphaël, son épouse.} {emile|55. Ranchon Émile, 1903, frère de l'épouse, apprenti boulanger.}"],
 apports=[['Lu',"Les six personnes, leur âge et leur métier."],['Lecture incertaine',"Le dernier chiffre de l'année de naissance d'André, mal formé."]])
H=_t((2580,1955),349);J=_t((200,1668),805)
page('mezilhac-1931','recensement-mezilhac-1931-volle',VS+'mezilhac-1931-lignes.jpg',"Le recensement de 1931 : dix ans plus tard",[0,0,2370,1069],
 "Ce sont les lignes de la famille, prises sur deux pages du même cahier. En haut le foyer d'Aymé, en bas celui d'Eugène.",
 [('ayme','parent','Le boulanger',"Volle Aymé, 1888, chef de ménage, boulanger, patron","",[H(3100,1958,4940,2038)]),
  ('irma','epoux','Sa femme',"Volle Ranchon Irma, née à Lachamp-Raphaël, épouse","La liste écrit 1894. Celle de 1921 disait 1891.",[H(3100,2046,4940,2126)]),
  ('fils','epoux','Leur fils',"Volle Aymé, 1929, né à Mézilhac, fils","Il porte le prénom de son père.",[H(3100,2134,4940,2214)]),
  ('beaux','temoin','Chez eux',"Ranchon Émile, beau-frère, aide boulanger, et Ranchon Beydon Henria, belle-sœur","L'apprenti de 1921 travaille toujours avec Aymé.",[H(3100,2220,4940,2392)]),
  ('eugene','parent','Eugène',"Volle Eugène, 1878, chef de ménage, fermier cultivateur, patron","",[J(700,1682,2410,1755)]),
  ('marie','epoux','Sa femme',"Volle Curinier Marie, 1885, née à Saint-Genest-Lachamp, épouse","",[J(700,1760,2410,1838)]),
  ('andre','epoux','Le père',"Volle André, 1848, père","C'est la dernière fois qu'on le voit. Il a 82 ou 83 ans.",[J(700,1848,2410,1925)])],
 ["Chef-lieu. {ayme|47. Volle Aymé, 1888, chef de ménage, boulanger, patron.} {irma|48. Volle Ranchon Irma, 1894, Lachamp-Raphaël, épouse.} {fils|49. Volle Aymé, 1929, Mézilhac, fils.} {beaux|50. Ranchon Émile, 1904, beau-frère, aide boulanger. 51. Ranchon Beydon Henria, belle-sœur, ménagère.}",
  "{eugene|136. Volle Eugène, 1878, chef de ménage, fermier cultivateur, patron.} {marie|137. Volle Curinier Marie, 1885, Saint-Genest-Lachamp, épouse.} {andre|138. Volle André, 1848, Mézilhac, père.}"],
 apports=[['Lu',"Les deux foyers."]])
page('andre-marius-fiche','fiche-matricule-andre-marius-volle',VF+'Registre-Matricule-Andre-Marius-Volle-1899(frere-Elise)-1919-matricule366.jpg',"La fiche militaire d'André Marius, le frère d'Élise",[95,40,940,1160],
 "La fiche d'un jeune homme appelé dans la dernière année de la guerre.",
 [('nom','epoux','André Marius',"Volle, André Marius","",[[150,60,520,160]]),
  ('etat','lieu','Sa naissance',"Né le 28 août 1899 à Gluiras, résidant à Saint-Fortunat, profession de cultivateur, fils de Marius Ernest et d'Aimé Julie Mélanie Victoire","Les parents d'Élise.",[[150,188,625,315]]),
  ('portrait','temoin','Son signalement',"Cheveux châtains, yeux châtains, taille 1 m 62","",[[640,190,930,338]]),
  ('appel','parent',"L'appel","arrivé au corps le 18 avril 1918. Passé au 163e régiment d'infanterie le 26 avril 1919. Caporal le 9 juillet 1919. Passé au 99e le 18 janvier 1921","Il a 18 ans quand il part.",[[152,515,635,582]]),
  ('retour','lieu','Le retour',"Renvoyé dans ses foyers le 23 mars 1921 (…) Se retire à Saint-Fortunat","Il est rappelé quelques semaines en mai et juin 1921.",[[152,590,635,660]]),
  ('voies','parent','Les chemins de fer',"affectation spéciale comme cantonnier de la Compagnie des chemins de fer départementaux à Saint-Fortunat","Le métier de son père.",[[152,720,635,815]]),
  ('rhin','temoin','La Rhénanie',"Contre l'Allemagne du 18 avril 1918 au 23 octobre 1919, puis occupation des pays rhénans","Après l'armistice, l'armée occupe la rive gauche du Rhin.",[[152,1005,390,1158]]),
  ('adresses','lieu','Ses adresses',"Les Ollières, hameau de la Pimpie (1922), Saint-Fortunat (1926), recrutement de la Seine (1936)","Après 1936, on perd sa trace.",[[640,862,940,940]])],
 ["{nom|Volle, André Marius}. {etat|Né le 28 août 1899 à Gluiras, résidant à Saint-Fortunat, cultivateur, fils de Marius Ernest et d'Aimé Julie Mélanie Victoire}. {portrait|Cheveux châtains, yeux châtains, 1 m 62}.",
  "{appel|Arrivé au corps le 18 avril 1918. Passé au 163e régiment d'infanterie le 26 avril 1919. Caporal le 9 juillet 1919. Passé au 99e le 18 janvier 1921}. {retour|Renvoyé dans ses foyers le 23 mars 1921, se retire à Saint-Fortunat}.",
  "{voies|Affectation spéciale comme cantonnier de la Compagnie des chemins de fer départementaux à Saint-Fortunat}. {rhin|Campagne contre l'Allemagne du 18 avril 1918 au 23 octobre 1919, occupation des pays rhénans}. {adresses|Les Ollières, hameau de la Pimpie (15.11.22), Saint-Fortunat (13.1.26), recrutement de la Seine (2.3.36)}."],
 k=3184/1500,apports=[['Lu',"Sa naissance, ses parents, son service et ses adresses."]])
page('henri-aime-carte','carte-combattant-henri-victor-aime-1929',VF+'Carte-combattant-Henri-Victor-Aime-1881(frere-Julie).jpg',"La carte du combattant d'Henri Victor, avec sa photo",[20,25,1012,705],
 "La même année qu'Aymé Volle, Henri Victor Aimé reçoit sa carte du combattant, avec sa photo.",
 [('photo','temoin','Sa photo',"Une photo collée dans le coin.","Chapeau, moustache, nœud papillon.",[[88,342,325,640]]),
  ('nom','epoux','Son nom',"M. Aimé, prénoms : Henri Victor","",[[440,307,960,380]]),
  ('domicile','lieu','Chez lui',"Domicile : Saint-Genest-Lachamp. Né le 15-6-1881 à Saint-Genest-Lachamp","",[[430,380,960,490]]),
  ('date','parent','La date',"À Privas, en juin 1929","",[[500,490,970,530]]),
  ('signature','temoin','Sa signature',"Aimé","",[[730,585,915,628]])],
 ["Office national du combattant. Comité départemental de l'Ardèche. Carte du combattant n° 8695.","Délivrée à {nom|M. Aimé, prénoms : Henri Victor}. {domicile|Domicile : Saint-Genest-Lachamp. Né le 15-6-1881 à Saint-Genest-Lachamp}.","{date|À Privas, en juin 1929}. {photo|[Photo]}. Le titulaire : {signature|Aimé}."],
 apports=[['Lu',"Le nom, la naissance et le domicile."],['Lecture incertaine',"Le jour de juin."]])

# ---------- Les Volle avant la Révolution (28/12)
VA=F+'volle/anciens/';AD7='Archives départementales de l’Ardèche, Mézilhac, BMS ';BMS1='https://archives.ardeche.fr/ark:/39673/aefc59935fc7448516d9459e4ccf1992/daogrp/0/';BMS2='https://archives.ardeche.fr/ark:/39673/dec1775fd17499ec7edff183b25fdd25/daogrp/0/'
d('jeanne-michel-1767',VA+'Naissance-Jeanne-Michel-1767-Mezilhac-vue87.jpg',"Le baptême de Jeanne Michel, et son grand-père Vincent",'1er octobre 1767','Mézilhac (Ardèche)','michel jacquesmi jeannevo vincentv',[0,640,885,870],
 "La femme de Pierre Volle n’avait ni baptême ni date de naissance connus. Le voici : elle est née la veille, le 30 septembre 1767, et son parrain est son grand-père, un Volle.",
 [('date','lieu','La date',"Le premier du mois d'octobre mil sept cens soixante sept","Le registre dit aussi qu'elle est née « le jour précédent ».",[b(93,702,815,682,11)]),
  ('jeanne','epoux','Jeanne',"Jeanne Michel née le jour précédent","Elle deviendra la femme de Pierre Volle.",[b(93,750,340,743,11)]),
  ('parents','parent','Ses parents',"fille légitime de Jaque et de Jeanne Volle","Jeanne Michel a une mère née Volle, et épousera un Volle.",[b(350,742,820,727,11),b(93,772,150,771,11)]),
  ('grandpere','parent','Le grand-père',"son porrain a été Vincens Volle son grand père","Le père de sa mère. C'est une génération de plus, qu'aucun autre acte lu ne donne.",[b(590,761,795,755,10),b(93,795,345,788,11)]),
  ('marraine','temoin','La marraine',"sa marrene Jeanne Michel sa tante","Une sœur de Jacques, sans doute.",[b(350,788,770,777,11)])],
 ["{date|Le premier du mois d'octobre mil sept cens soixante sept} dans l'église parroissialle de Mézillac par moy soussigné a été baptisée {jeanne|Jeanne Michel née le jour précédent}, {parents|fille légitime de Jaque et de Jeanne Volle}, demeurants au lieu et parroisse dudit Mézillac. {grandpere|Son porrain a été Vincens Volle son grand père}, {marraine|sa marrene Jeanne Michel sa tante}. Présents Vincens Moulin, illitéré, et Jean Pierre Michel, signé."],
 AD7+'1764-1779, vue 87',BMS2+'87',mots=[['Porrain, marrene',"Parrain, marraine."],['Illitéré',"Qui ne sait pas écrire."]],apports=[['Lu',"La date, les parents et le grand-père."],['Très probable',"Que ce soit elle qui ait épousé Pierre Volle : les parents concordent."]])
d('jacques-volle-1754',VA+'Naissance-Jacques-Volle-fils-1754-Mezilhac-vue139.jpg',"Le baptême de Jacques fils, à La Feuille",'18 février 1754','Mézilhac (Ardèche)','jacquesvo2 jacquesvo chambonnet',[0,70,881,260],
 "Jacques, le plus ancien fils connu de Jacques et de Suzanne, est né à La Feuille, soixante-dix-sept ans avant que son frère Pierre y meure.",
 [('date','lieu','La date',"L'an mille sept cent cinquante quatre et le dix huitième jour du mois de février","",[b(40,128,880,84,11),b(40,145,420,128,10)]),
  ('jacques','epoux','Jacques',"Jacques Volle né le jour d'hyer","Il épousera Anne Chabrial en 1777.",[b(40,172,430,153,10)]),
  ('parents','parent','Ses parents',"fils légitime d'autre Jacques et Susanne Chambonnet","Le père s'appelle Jacques lui aussi : « autre » veut dire « un autre du même nom ».",[b(440,153,875,134,10),b(40,190,260,180,10)]),
  ('lieu','lieu','Le mas',"mariés demeurant à la Feuille","La Feuille est le hameau où Pierre mourra en 1831.",[b(265,180,560,166,10)]),
  ('parrain','temoin','Le parrain',"autre Jacques Volle","Très probablement son oncle, le frère aîné du père.",[b(40,212,325,199,10)]),
  ('marraine','temoin','La marraine',"la marraine Jeanne Ville","",[b(330,198,630,184,10)])],
 ["{date|L'an mille sept cent cinquante quatre et le dix huitième jour du mois de février} dans l'église parroissiale de Mezilhac a été batisé {jacques|Jacques Volle né le jour d'hyer}, {parents|fils légitime d'autre Jacques et Susanne Chambonnet} {lieu|mariés demeurant à la Feuille} de cette paroisse. {parrain|Le parrain a été autre Jacques Volle}, {marraine|la marraine Jeanne Ville}. Présents François Chambonnet et Claude Michel, tous illitérés."],
 AD7+'1737-1763, vue 139',BMS1+'139',apports=[['Lu',"La date, le lieu et les parents."],['Pas établi',"Qui est le parrain."]])
d('gabriel-volle-1766',VA+'Mariage-Gabriel-Volle-x-Francoise-Vigne-1766-Mezilhac-vue46.jpg',"Le mariage de Gabriel, de Pralamotte",'février 1766','Mézilhac (Ardèche)','jacquesvo',[0,240,885,1140],
 "Au mas de Pralamotte vit un autre Jacques Volle, marié à Marie Dumas. Son fils Gabriel est témoin chez notre Jacques en 1777 et parrain de sa fille en 1772.",
 [('date','lieu','La date',"l'an mil sept cens soixante six et le […] février","Le jour est resté en blanc.",[b(105,267,600,257,12),b(755,268,862,266,12)]),
  ('gabriel','epoux','Gabriel',"Gabriel Volle fils","",[b(628,318,878,332,13)]),
  ('parents','parent','Ses parents',"légitime de Jacques et Marie Dumas de Pralamotte","Très probablement le frère aîné de notre Jacques et sa femme : Gabriel est alors son neveu.",[b(108,355,450,345,12),b(450,345,805,356,12)]),
  ('epouse','temoin','La mariée',"Françoise Vigne fille aussi légitime de Mathieu et Marianne Chaneac","De la Prévenche, à Marcols.",[b(598,373,878,394,13),b(108,417,420,405,12),b(420,405,808,418,12)]),
  ('temoins','temoin','Les témoins',"André Dumas, Jean Pierre Mouyon, André Volle et Jean Chassons","",[b(115,925,800,897,13),b(125,952,800,922,13)])],
 ["{date|L'an mil sept cens soixante six et le […] février} dans l'église parroissialle de Mézillac, après deux publications de bans de mariage à contracter entre {gabriel|Gabriel Volle fils} {parents|légitime de Jacques et Marie Dumas de Pralamotte}, parroisse dudit Mézillac, d'une part, et {epouse|Françoise Vigne fille aussi légitime de Mathieu et Marianne Chaneac}, du mas de la Prévenche, parroisse de Marcols, d'autre (…).",
  "En présence de {temoins|André Dumas, Jean Pierre Mouyon, André Volle et Jean Chassons}, les deux premiers signés, les autres illitérés."],
 AD7+'1764-1779, vue 46',BMS2+'46',mots=[['Bans',"L'annonce du mariage à l'église, plusieurs dimanches de suite."],['Mas',"Ferme ou petit hameau."]],apports=[['Lu',"Les parents de Gabriel et leur mas."],['Très probable',"Que Gabriel soit le neveu de notre Jacques."]])
d('marianne-volle-1758',VA+'Naissance-Marianne-Volle-1758-Mezilhac-vue166-haut.jpg',"Le baptême de Marianne, à la grange de Combechave",'25 janvier 1758','Mézilhac (Ardèche)','mariannevo jacquesvo chambonnet',[0,40,917,185],
 "Une fille de Jacques et de Suzanne, sœur de Pierre, naît à la grange de Combechave.",
 [('date','lieu','La date',"L'an mille sept cent cinquante huit et le vingt cinquième jour du mois de janvier","",[b(76,83,866,54,9),b(82,104,240,97,9)]),
  ('marianne','epoux','Marianne',"Marianne Vole née le même jour","",[b(682,75,870,68,9),b(82,127,215,120,9)]),
  ('parents','parent','Ses parents',"fille légitime de Jacques et Susanne Chambonnet mariés","",[b(220,120,728,93,9)]),
  ('lieu','lieu','La maison',"demeurant à la grange de Combechave","Une grange peut désigner une ferme habitée.",[b(733,92,866,84,9),b(82,146,450,124,9)]),
  ('parrain','temoin','Le parrain',"le parrain a été André Chatton","",[b(460,123,765,106,9)]),
  ('marraine','temoin','La marraine',"la marraine Françoise Chambonnet","Sans doute une parente de Suzanne.",[b(775,105,875,100,9),b(87,167,285,154,9)])],
 ["{date|L'an mille sept cent cinquante huit et le vingt cinquième jour du mois de janvier} dans l'église parroissialle de Mezilhac a été baptisée {marianne|Marianne Vole née le même jour}, {parents|fille légitime de Jacques et Susanne Chambonnet mariés} {lieu|demeurant à la grange de Combechave} de cette parroisse ; {parrain|le parrain a été André Chatton}, {marraine|la marraine Françoise Chambonnet}. Présents Bernard et Jean Pierre Chatton, les sachants écrire soussignés avec moy, les autres illétrés de ce enquis."],
 AD7+'1737-1763, vue 166',BMS1+'166',mots=[['Les sachants écrire',"Ceux qui savent signer."]],apports=[['Lu',"La date, la maison et les parents."]])
d('jeanne-volle-1751',VA+'Naissance-Jeanne-Volle-1751-Mezilhac-vue109.jpg',"Le baptême de Jeanne, de Pralamotte",'15 avril 1751','Mézilhac (Ardèche)','jacquesvo',[0,590,875,700],
 "Le premier acte lu où paraît le foyer de Jacques Volle et de sa femme Dumas, à la grange de Pralamotte.",
 [('date','lieu','La date',"L'an mille sept cent cinquante un et le quinziesme jour du mois d'avril","",[b(65,630,780,600,10)]),
  ('jeanne','epoux','Jeanne',"Jeanne Vole née le jour d'hyer","Elle est donc née le 14 avril.",[b(530,628,790,615,10)]),
  ('parents','parent','Ses parents',"fille légitime de Jacques et [blanc] Dumas","Le curé a laissé le prénom de la mère en blanc. Les actes suivants disent Marie.",[b(60,668,320,653,10),b(395,648,500,641,10)]),
  ('lieu','lieu','La maison',"mariés à la grange de Pra la Motte","",[b(505,641,775,628,10)]),
  ('parrain','temoin','Le parrain',"le parrain a été Jean Chatton","",[b(165,676,450,660,10)]),
  ('marraine','temoin','La marraine',"la marraine Jeanne Cuer","",[b(455,660,665,648,10)])],
 ["{date|L'an mille sept cent cinquante un et le quinziesme jour du mois d'avril} dans l'église parroissialle de Mezilhac a été baptisée {jeanne|Jeanne Vole née le jour d'hyer}, {parents|fille légitime de Jacques et […] Dumas} {lieu|mariés à la grange de Pra la Motte} de cette parroisse ; {parrain|le parrain a été Jean Chatton}, {marraine|la marraine Jeanne Cuer}. Présents Mathieu, illitéré, et Batiste Ville, illitéré de ce enquis, et moy soussigné."],
 AD7+'1737-1763, vue 109',BMS1+'109',apports=[['Lu',"La date, la maison et le nom des parents."]])
S26=VA+'Mariage-Marie-Volle-x-Pierre-Moyres-1765-Mezilhac-vue26.jpg';S27=VA+'Mariage-Marie-Volle-x-Pierre-Moyres-1765-Mezilhac-vue27.jpg'
m,p1,p2=montage('marie-volle-1765.jpg',[(S26,(0,495,855,740)),(S27,(0,95,889,430))])
d('marie-volle-1765',m,"Marie Volle épouse un cordonnier",'9 mai 1765','Mézilhac (Ardèche)','jacquesvo',[0,0,889,594],
 "Marie, du mas de Pralamotte, épouse Pierre Moyres. Un Jean Volle signe au bas de l’acte.",
 [('date','lieu','La date',"le neufviéme jour du mois de may 1765","",[p1(75,517,810,535,10)]),
  ('mari','temoin','Le marié',"Pierre Moyres cordonier demeurant au lieu de Cros, parroisse d'Issamoulenc","",[p1(350,585,810,598,10),p1(75,612,380,621,10)]),
  ('marie','epoux','La mariée',"Marie Volle","",[p1(245,681,378,684,10)]),
  ('parents','parent','Ses parents',"fille légitime de Jacques Volle et de Marie Dumas, habitant au mas du Pralamotte","C'est l'acte qui nomme le plus clairement le couple.",[p1(385,682,805,692,10),p1(92,712,845,727,10)]),
  ('temoins','temoin','Les témoins',"André Dumas, Jean Pierre Mouyon, Jean Volle signés avec le fiancé, et Gabriel Volle","Jean et Gabriel sont sans doute les frères de la mariée.",[p2(90,312,820,336,10),p2(90,340,600,362,10)])],
 ["L'an mil sept cens soixante cinq et {date|le neufviéme jour du mois de may} dans l'église parroissiale de Misilhac, après trois publications des bans de mariage à contracter entre {mari|Pierre Moyres cordonier demeurant au lieu de Cros, parroisse d'Issamoulenc}, fils légitime de François Moyres et feu Françoise Curinier, du lieu et parroisse de Saint-Pierreville, d'une part, et {marie|Marie Volle} aussi {parents|fille légitime de Jacques Volle et de Marie Dumas, habitant au mas du Pralamotte} (…).",
  "En présence de {temoins|André Dumas, Jean Pierre Mouyon, Jean Volle signés avec le fiancé, et Gabriel Volle}, illitéré de ce enquis et requis."],
 AD7+'1764-1779, vues 26 et 27',BMS2+'26',mots=[['Cordonnier',"Celui qui fabrique les chaussures."]],aide="Le bas de la vue 26 et le haut de la vue 27, mis bout à bout.",apports=[['Lu',"Les parents et le mas."]])
d('jean-volle-1767',VA+'Deces-Jean-Volle-1767-Pralamotte-vue77.jpg',"La mort de Jean, à Pralamotte",'janvier 1767','Mézilhac (Ardèche)','jacquesvo',[0,720,905,908],
 "Jean, fils de Jacques Volle et de Marie Dumas, meurt à environ vingt-cinq ans.",
 [('date','lieu','La date',"Le vingt cinquième de l'an mil sept cens soixante sept","Le registre de 1767 s'ouvre par « le deuxième de l'an » : il s'agit très probablement du 25 janvier.",[b(100,755,870,743,11)]),
  ('lieu','lieu','La maison',"au mas du Pralamotte","",[b(700,746,875,743,11),b(100,785,300,781,11)]),
  ('jean','epoux','Jean',"Jean Vole agé d'environ vingt cinq ans","Il serait né vers 1742.",[b(260,803,715,797,11)]),
  ('parents','parent','Ses parents',"fils légitime de Jaque et Marie Dumas","",[b(720,797,860,795,11),b(100,836,385,831,11)]),
  ('obseques','temoin','L’enterrement',"le lendemain son corps a été enterré dans le cimetière de l'église","",[b(780,821,870,820,11),b(100,868,860,843,11)])],
 ["{date|Le vingt cinquième de l'an mil sept cens soixante sept} {lieu|au mas du Pralamotte}, parroisse de Mezillac, est décédé après avoir été administré des sacrements {jean|Jean Vole agé d'environ vingt cinq ans} et {parents|fils légitime de Jaque et Marie Dumas}, habittant dudit lieu, et {obseques|le lendemain son corps a été enterré dans le cimetière de l'église} parroissialle dudit Mézillac, en présence entre autres d'Antoine […]."],
 AD7+'1764-1779, vue 77',BMS2+'77',apports=[['Lu',"L'âge, la maison et les parents."]])

# ---------- Lepreux à Germigny (28/12/2026)
def _G(k,ox=0,oy=0,h=11):
    return lambda x0,y0,x1,y1,hh=h:b(ox+x0/k,oy+y0/k,ox+x1/k,oy+y1/k,hh)
def _R(k,x0,y0,x1,y1,ox=0,oy=0):
    return [ox+x0/k,oy+y0/k,ox+x1/k,oy+y1/k]
A19=_G(2.206);B19=_G(2.206,640)
_f=SI+'lepreux-mariage-1819-dhuisy-1.jpg'
page('lepreux-mariage-1819','lepreux-mariage-1819-dhuisy',_f,"Dhuisy, 1819 : le mariage qu’on cherchait",[0,0,1280,907],
 "Le 21 juin 1819, devant le maire de Dhuisy, Michel Lepreux épouse Marie Madeleine Fallet. L’acte nomme les quatre parents : c’est lui qui fait monter la lignée.",
 [('date','lieu','La date',"L’an mil huit cent dix neuf le vingt un Juin","Le 21 juin 1819.",[A19(530,245,1400,250)]),
  ('michel','epoux','Le marié',"Michel Eleonor Preu, majeur de vingt six ans","Né vers 1793. Le maire écrit « Preu » : le nom s’écrit de plusieurs façons.",[A19(560,445,1400,440)]),
  ('pere','parent','Son père',"fils de pierre françois Preu Garde Moulin demeurant à Germigny","Pierre François Lepreux garde un moulin et habite Germigny. Il est présent et consent.",[A19(400,490,1400,485),A19(390,540,1400,530)]),
  ('mere','parent','Sa mère',"de Geneviève Didet ses père et Mère","Les autres actes écrivent « Guidet ».",[A19(390,585,860,570)]),
  ('epouse','epoux','La mariée',"Demoiselle Marie Madeleine Fallet fille Majeure","",[A19(620,625,1270,615),A19(390,675,660,668)]),
  ('beaux','parent','Les parents de la mariée',"de Claude Fallet manouvrier demeurant à d’huisy et de Marie Madeleine Bazile Lecomte","Claude Fallet est ouvrier agricole.",[A19(660,672,1390,655),A19(390,718,1300,705),A19(390,770,620,766)]),
  ('pub','lieu','Les bans',"la première le trente du mois de Mai […] la seconde le six Juin […] dans la Commune de Germigny que celle de d’huisy","Le mariage est annoncé deux dimanches, dans les deux villages.",[A19(390,1000,1400,985),A19(390,1052,1400,1028),A19(390,1105,1330,1085)]),
  ('age','parent','L’âge du père',"pierre françois Preu agé de Cinquante cinq ans","Cinquante-cinq ans en 1819 : né vers 1763 ou 1764. C’est ce qui permet de chercher son baptême.",[B19(180,155,900,140)]),
  ('claude','parent','L’âge de Claude',"Claude Fallet agé de quarante huit ans […] père de la future","Il est donc né vers 1771.",[B19(220,380,1210,375),B19(160,435,700,430)]),
  ('signe','temoin','La signature',"Le preux","Quelqu’un signe « Le preux » à côté d’autres lettres mal formées. La mariée, elle, ne sait pas signer.",[_R(2.206,480,715,900,800,640)])],
 ["{date|L’an mil huit cent dix neuf le vingt un Juin}, pardevant nous Claude Louis Blavot, maire et officier de l’état civil de la commune de Dhuisy […]",
  "Sont comparus le sieur {michel|Michel Eleonor Preu, majeur de vingt six ans}, {pere|fils de pierre françois Preu, garde-moulin demeurant à Germigny}, ci présent et consentant, et {mere|de Geneviève Didet}, ses père et mère.",
  "Et demoiselle {epouse|Marie Madeleine Fallet, fille majeure} {beaux|de Claude Fallet, manouvrier demeurant à Dhuisy, et de Marie Madeleine Bazile Lecomte}, ses père [et mère] ci présent et consentant.",
  "Publications : {pub|la première le trente du mois de Mai, la seconde le six Juin, tant dans la commune de Germigny que celle de Dhuisy}.",
  "Témoins : {age|1° pierre françois Preu, âgé de cinquante cinq ans}, père du futur. 2° Antoine Théodore Charpentier, parrain de la future. 3° {claude|Claude Fallet, âgé de quarante huit ans, père de la future}. 4° Pierre Rozalie Lecomte, manouvrier à La Loge, commune de Cocherel. {signe|Le preux}."],
 lieu='Dhuisy (Seine-et-Marne)',date='1819',cote="Dhuisy, 5 Mi 1854, acte 16",mots=[['Manouvrier',"Ouvrier agricole payé à la journée."],['Bans',"L’annonce publique du mariage avant la cérémonie."]],
 apports=[['Lu',"Les quatre parents, leurs métiers et leurs âges."],['Recoupé',"Le recensement et l’acte de naissance de Firmin donnent les mêmes noms."]])

B63=_G(2.6786,100)
page('lepreux-bapteme-1763','lepreux-bapteme-1763-germigny',SI+'lepreux-bapteme-1763-germigny-1.jpg',"Germigny, 1763 : des jumeaux",[90,0,650,390],
 "Le 16 juin 1763, Marie Anne Moussard accouche de deux enfants. La fille meurt le jour même. Le garçon reçoit le nom de François Pierre.",
 [('fille','temoin','La jumelle',"est decedée & a été inhumée […] une fille","Ondoyée à la maison par la sage-femme, elle n’a pas de prénom dans l’acte.",[B63(80,140,1410,100),B63(70,185,1440,150)]),
  ('date','lieu','La date',"L’an mil sept cent soixante & trois le seize juin est né","",[B63(90,705,1410,650)]),
  ('nom','epoux','L’enfant',"& a été baptisé François Pierre","Très probablement le « Pierre François » qui marie son fils en 1819.",[B63(80,750,900,715)]),
  ('pere','parent','Le père',"de Nicolas Lepreux Chartier","Il conduit les charrettes.",[B63(100,795,1410,735)]),
  ('mere','parent','La mère',"& de Marie Anne Moussart son Epouse","",[B63(100,840,900,810)]),
  ('parrain','temoin','Le parrain',"Pierre Jean Baptiste Villette Mannouvrier","Il signe sous l’acte.",[B63(100,890,1400,840)]),
  ('marraine','temoin','La marraine',"Françoise Elizabeth Forée","Elle déclare ne savoir signer.",[B63(105,940,1380,880),B63(105,990,400,980)])],
 ["L’an mil sept cent soixante et trois le seize juin {fille|est décédée et a été inhumée au cimetière de cette paroisse une fille} du légitime mariage de Nicolas Lepreux, chartier, et de Marie Anne Moussart, baptisée à la maison par la sage femme […]",
  "{date|L’an mil sept cent soixante et trois le seize juin est né} et {nom|a été baptisé François Pierre}, fils du légitime mariage de {pere|Nicolas Lepreux, chartier} demeurant en ce lieu, et {mere|de Marie Anne Moussart, son épouse}. Le parrain a été {parrain|Pierre Jean Baptiste Villette, manouvrier}, qui a signé, et la marraine {marraine|Françoise Elizabeth Forée}, qui a déclaré ne savoir signer. Goussard, curé."],
 lieu='Germigny-sous-Coulombs (Seine-et-Marne)',date='1763',cote="Germigny, 5 Mi 3334",mots=[['Chartier',"Charretier."],['Inhumée',"Enterrée."]],
 apports=[['Lu',"La date, les parents, la mort de la jumelle."],['Très probable',"Que François Pierre soit le Pierre François de 1819 : l’âge concorde, mais aucun acte ne le dit."]])

K=1.1719;_p1=SI+'lepreux-mariage-1750-germigny-1.jpg';_p2=SI+'lepreux-mariage-1750-germigny-2.jpg'
_m,_t1,_t2=montage('Lepreux-mariage-1750.jpg',[(_p1,(700,590,1260,780)),(_p2,(100,0,660,700))])
page('lepreux-mariage-1750','lepreux-mariage-1750-germigny',_m,"Germigny, 1750 : Nicolas et Marie Anne",[0,0,560,904],
 "Le 22 juin 1750, Nicolas Lepreux, vingt-quatre ans, épouse Marie Anne Moussard, dix-sept ans. L’acte commence au bas d’une page et se poursuit sur la suivante : les deux morceaux sont mis bout à bout.",
 [('date','lieu','La date',"L’an mil sept cent cinquante le vingt deux Juin","",[_t1(718,654,1193,638)]),
  ('nicolas','epoux','Le marié',"Nicolas Lepreux chartier agé d’environ vingt quatre ans neuf mois","Cela le fait naître vers septembre 1725. Son baptême, du 9 septembre 1725, a été retrouvé : les deux actes concordent.",[_t1(722,690,1218,670),_t1(720,712,830,706)]),
  ('antoine','parent','Son père',"fils de deffunct Antoine Lepreux Laboureur","Antoine est mort avant le mariage. Un laboureur possède ses bêtes et cultive pour son compte.",[_t1(835,704,1186,690)]),
  ('marg','parent','Sa mère',"& de Margueritte Desaunois sa femme","Elle est vivante et présente.",[_t1(720,731,1206,706)]),
  ('coul','lieu','Les deux paroisses',"la parroisse de Coulombs pour le domicile de fait & de cette parroisse pour le domicile de droit","Il habite Coulombs, mais son domicile légal est Germigny.",[_t1(723,751,1164,726),_t2(139,41,617,30)]),
  ('anne','epoux','La mariée',"Marie Anne Moussard agée d’environ dix sept ans trois mois","",[_t2(139,65,621,49),_t2(139,86,380,77)]),
  ('beaux','parent','Les parents de la mariée',"fille de deffunt Joseph Moussard Mannouvrier & d’Anne Poncet sa femme","Joseph est mort, lui aussi.",[_t2(380,77,615,67),_t2(141,106,615,88)]),
  ('disp','lieu','La dispense',"ayant obtenue dispense du troisieme ban","L’évêché de Meaux les dispense de la troisième annonce à l’église.",[_t2(155,291,623,258)]),
  ('temoins','temoin','Les témoins',"Pierre Moussard Mannouvrier […] d’Augustin Couillard […] de François Ducler mareschal & de Pierre Bocheron","Pierre Moussard est sans doute un parent de la mariée.",[_t2(162,491,637,465),_t2(162,520,630,489),_t2(162,543,604,509),_t2(162,561,641,530)]),
  ('signe','temoin','Qui sait signer',"ladite Desaunois & ladite Poncet avec le contractant ont déclaré ne sçavoir signer","La mariée signe « Marie Anne Moussard ». Nicolas et les deux mères ne savent pas.",[_t2(163,604,623,575),_t2(163,621,544,591),[_t2(162,606,638,681)[0],_t2(162,606,638,681)[1],_t2(162,606,638,681)[2],_t2(162,606,638,681)[3]]])],
 ["{date|L’an mil sept cent cinquante le vingt deux juin}, après la publication des bans de mariage entre {nicolas|Nicolas Lepreux, chartier, âgé d’environ vingt quatre ans neuf mois}, {antoine|fils de défunt Antoine Lepreux, laboureur}, {marg|et de Marguerite Desaunois, sa femme}, de {coul|la paroisse de Coulombs pour le domicile de fait, et de cette paroisse pour le domicile de droit},",
  "d’une part, et {anne|Marie Anne Moussard, âgée d’environ dix sept ans trois mois}, {beaux|fille de défunt Joseph Moussard, manouvrier, et d’Anne Poncet, sa femme}, de cette paroisse, d’autre part […] les parties {disp|ayant obtenue dispense du troisième ban} […]",
  "En présence de {temoins|Pierre Moussard, manouvrier à Saint-Gengoulph, d’Augustin Couillard, manouvrier, de François Ducler, maréchal, et de Pierre Bocheron, maître d’école} […] {signe|ladite Desaunois et ladite Poncet, avec le contractant, ont déclaré ne savoir signer}."],
 lieu='Germigny-sous-Coulombs (Seine-et-Marne)',date='1750',cote="Germigny, 5 Mi 3333",mots=[['Laboureur',"Au XVIIIe siècle, un paysan aisé qui a des chevaux et une charrue."],['Domicile de droit',"La paroisse dont on dépend officiellement."],['Ban',"L’annonce du mariage à la messe, trois dimanches de suite."]],
 apports=[['Lu',"Les quatre parents et les témoins."],['Recoupé',"L’âge de Nicolas correspond à son baptême de 1725."]])

C=_G(1.1719,0,0,9)
_n1=SI+'lepreux-bapteme-1725-germigny-1.jpg';_n2=SI+'lepreux-bapteme-1725-germigny-2.jpg'
_m,_u1,_u2=montage('Lepreux-bapteme-1725.jpg',[(_n1,(80,610,650,800)),(_n2,(0,30,640,200))])
def _z(t,x0,y0,x1,y1,h=11): return t(x0,y0,x1,y1,h)
page('lepreux-bapteme-1725','lepreux-bapteme-1725-germigny',_m,"Germigny, 1725 : le baptême de Nicolas",[0,0,640,374],
 "Le 9 septembre 1725, un dimanche, le curé Masnières baptise un garçon. Son père s’appelle Antoine, sa mère Marguerite : c’est le plus ancien acte lu de la lignée Lepreux.",
 [('date','lieu','La date',"L’an de grace mil sept cent vingt et cinq […] neufvième de Septembre","La date est écrite en toutes lettres, avec le rang du dimanche après la Pentecôte.",[_z(_u1,192,629,597,629),_z(_u1,196,653,619,650),_z(_u1,198,683,330,681)]),
  ('antoine','parent','Le père',"du Légitime Mariage d’Antoine Le preux","",[_z(_u1,196,715,619,704)]),
  ('marg','parent','La mère',"et de Marguerite des Aunois","Plus tard écrite « Desaunois » ou « Desaulnois ».",[_z(_u1,198,744,560,732)]),
  ('nicolas','epoux','L’enfant',"a été nommé Nicolas","Antoine avait déjà eu un premier Nicolas, né le 23 décembre 1723 et mort le lendemain.",[_z(_u1,198,775,420,766)]),
  ('parrain','temoin','Les parrain et marraine',"Fiacre Le Bon […] Poncet qui ne sçait signer","La fin de l’acte est sur la page suivante. La marraine est une Poncet, le nom de la future belle-mère de Nicolas. Rien ne prouve qu’elles soient parentes.",[_z(_u2,182,77,593,65),_u2(196,93,560,196,0)[:4] if False else [_u2(196,93,560,185,0)[0],_u2(196,93,560,185,0)[1],_u2(196,93,560,185,0)[2],_u2(196,93,560,185,0)[3]]])],
 ["{date|L’an de grâce mil sept cent vingt et cinq, seizième dimanche après la Pentecôte, neuvième de septembre}, par nous, prêtre curé, a été baptisé un enfant mâle {antoine|du légitime mariage d’Antoine Le Preux} {marg|et de Marguerite des Aunois}, et {nicolas|a été nommé Nicolas}. Ses parrains ont été […]",
  "[…] {parrain|Poncet, qui ne sait signer, en présence de François Clément Gillet. Fiacre Le Bon}. Ch. Masnières, curé."],
 lieu='Germigny-sous-Coulombs (Seine-et-Marne)',date='1725',cote="Germigny, 5 Mi 3332",mots=[['Germigny-sous-Coulombs',"Le curé écrit « Germigny sous Coulombs » : la paroisse voisine de Coulombs."]],
 apports=[['Lu',"Les parents, la date et le prénom."],['Lecture incertaine',"Les noms des parrain et marraine."]])

A25=_G(2.344,640,0,10);B25=_G(2.344,640,600,10);L25=_G(1.1719,0,0,10)
_q1=SI+'lepreux-mariage-1825-germigny-1.jpg';_q2=SI+'lepreux-mariage-1825-germigny-2.jpg'
page('lepreux-mariage-1825','lepreux-mariage-1825-germigny',_q1,"Germigny, 1825 : le mariage de la sœur",[0,500,660,937],
 "Marie Antoinette, la sœur de Michel, épouse Pierre Remy Leclert. L’acte donne l’âge des parents et nomme un autre frère, Thomas.",
 [('date','lieu','La date',"L’an mil huit Vingt cinq le mercredy vingt six Janvier","",[L25(230,605,760,608)]),
  ('mari','temoin','Le marié',"Pierre Remy le clert né à torcy le quinze thermidor an sept","Fils d’un propriétaire de Belleau.",[L25(230,855,760,855)])],
 ["{date|L’an mil huit cent vingt cinq, le mercredi vingt six janvier} […] sont comparus pour contracter mariage {mari|Pierre Remy Leclert, né à Torcy le quinze thermidor an sept} […]"],
 lieu='Germigny-sous-Coulombs (Seine-et-Marne)',date='1825',cote="Germigny, 1 Mi 1220",apports=[['Lu',"La date et le marié."],['Voir',"La suite sur l’image suivante : la mariée, les parents et le frère."]])
page('lepreux-mariage-1825-suite','lepreux-mariage-1825-germigny',_q1,"1825 : les parents et le frère",[640,0,1280,900],
 "La même page, à droite : la mariée, Pierre François et Geneviève, et le témoin Thomas.",
 [('mariee','epoux','La mariée',"demoiselle marie Antoinette le preux agé de vingt six ans née à Germigny s. Coulombs le vingt six messidor an six","Le 26 messidor an VI, c’est le 14 juillet 1798.",[A25(345,205,1450,215),A25(315,275,1450,290),A25(300,345,1460,340)]),
  ('pere','parent','Le père',"fille majeure et légitime de pierre françois le preux Agé de soixante deux ans profession de manouvrier","Soixante-deux ans en 1825 : né vers 1763.",[A25(250,420,1430,420),A25(270,480,1360,485)]),
  ('mere','parent','La mère',"et Geneviève Guidet agé de cinquante deux ans","Née vers 1773.",[A25(270,545,1450,550),A25(290,605,460,605)]),
  ('thomas','temoin','Le frère',"de Thomas le preux agé de trente un ans profession de chartier Résidant à la commune de d’huzy frère de la future","Thomas, né vers 1794, est charretier à Dhuisy.",[B25(280,320,1430,305),B25(300,385,1430,375),B25(300,440,1430,430)])],
 ["Et de {mariee|demoiselle Marie Antoinette Lepreux, âgée de vingt six ans, née à Germigny-sous-Coulombs le vingt six messidor an six de la République française}, {pere|fille majeure et légitime de Pierre François Lepreux, âgé de soixante deux ans, profession de manouvrier} {mere|et de Geneviève Guidet, âgée de cinquante deux ans}, ses père et mère […]",
  "Témoins : […] {thomas|Thomas Lepreux, âgé de trente un ans, chartier, résidant à la commune de Dhuisy, frère de la future} […]"],
 lieu='Germigny-sous-Coulombs (Seine-et-Marne)',date='1825',cote="Germigny, 1 Mi 1220",apports=[['Lu',"Les âges et le nom du frère."]])

N=lambda x0,y0,x1,y1,h=10:b(660+x0/2.5,y0/2.5,660+x1/2.5,y1/2.5,h)
page('lepreux-naissance-1798','lepreux-naissance-1798-germigny',SI+'lepreux-naissance-1798-germigny-1.jpg',"Germigny, an VI : la naissance de Marie Antoinette",[660,0,1260,400],
 "Sous la Révolution, les naissances sont déclarées à un agent de la commune. L’encre est très pâle, mais on lit encore les parents.",
 [('marge','lieu','La marge',"naissance Marie Antoinette","Le nom de l’enfant, dans la marge.",[[660,135,715,200]]),
  ('pere','parent','Le père',"le Citoyen pierre françois Lepreux Mannouvrier","Il vient déclarer lui-même sa fille.",[N(440,465,1480,430)]),
  ('mere','parent','La mère',"Guidet son Epouse","",[N(150,665,900,645)]),
  ('nom','epoux','L’enfant',"marie antoinette Lepreux","",[N(150,755,720,740)])],
 ["Naissance Marie Antoinette [Lepreux]. {marge|naissance Marie Antoinette}.",
  "[…] en mon domicile {pere|le citoyen Pierre François Lepreux, manouvrier} […] m’ont déclaré que {mere|Guidet son épouse} est accouchée […] d’une fille femelle à laquelle il a donné le prénom de {nom|Marie Antoinette Lepreux} […]"],
 lieu='Germigny-sous-Coulombs (Seine-et-Marne)',date='an VI (1798)',cote="Germigny, 5 Mi 3337",apports=[['Lu',"Les parents et le prénom."],['Lecture incertaine',"L’encre est pâle : la date vient de l’acte de mariage de 1825."]])

D48=lambda x0,y0,x1,y1,h=10:b(x0/1.1719,y0/1.1719,x1/1.1719,y1/1.1719,h)
page('lepreux-deces-lecomte','lepreux-deces-lecomte-1848',SI+'lepreux-deces-lecomte-1848-1.jpg',"Germigny, 1848 : une belle-mère chez Michel",[50,50,660,350],
 "Le 12 mars 1848, Marie Madeleine Lecomte, la mère de Marie Madeleine Fallet, meurt chez son gendre. L’acte dit où elle est née et qui étaient ses parents.",
 [('marge','lieu','La marge',"N° 16 Décès de Marie Madeleine Lecomte 12 mars 1848","",[[68,95,235,235]]),
  ('gendre','parent','Chez Michel',"est décédée au domicile de son gendre, Michel Eléonore Le Preux","Michel a 53 ans. Il héberge la mère de sa femme.",[D48(285,145,755,145),D48(285,180,755,180)]),
  ('nee','lieu','Sa naissance',"Marie Madeleine Lecomte, née à Dhuisy le quinze avril mil sept cent soixante douze","Elle avait 75 ans.",[D48(600,205,755,205),D48(285,232,755,232),D48(285,260,460,260)]),
  ('parents','parent','Ses parents',"fille de Pierre Lecomte et de Marie Jeanne Girault, décédés","Une génération de plus de ce côté.",[D48(460,260,755,260),D48(285,292,590,290)]),
  ('veuve','epoux','Veuve',"veuve de Claude Fallet","Claude est mort avant elle.",[D48(590,292,755,290)])],
 ["{marge|N° 16. Décès de Marie Madeleine Lecomte, 12 mars 1848.}",
  "L’an mil huit cent quarante huit, le douze mars, {gendre|est décédée au domicile de son gendre, Michel Eléonore Le Preux}, âgé de cinquante trois ans, manouvrier, domicilié en cette commune, {nee|Marie Madeleine Lecomte, née à Dhuisy le quinze avril mil sept cent soixante douze}, {parents|fille de Pierre Lecomte et de Marie Jeanne Girault, décédés}, {veuve|veuve de Claude Fallet}. Dressé le treize mars sur la déclaration du gendre."],
 lieu='Germigny-sous-Coulombs (Seine-et-Marne)',date='1848',cote="Germigny, 6 E 216/3, acte 16",apports=[['Lu',"La date, la naissance et les parents."]])

def _cens(y,feu,x0,x1,hy0,hy1,fy0,fy1,rows,titre,resume,passages,lignes,cote,apports,id_):
    f=SI+feu+'-1.jpg'
    m,h_,t_=montage(f'Lepreux-recensement-{y}.jpg',[(f,(x0,hy0,x1,hy1)),(f,(x0,fy0,x1,fy1))])
    H=(hy1-hy0)+14+(fy1-fy0)
    P_=[(a,ty,nom,lu,note,[t_(*r,11) for r in zs]) for a,ty,nom,lu,note,zs in passages]
    page(id_,feu,m,titre,[0,0,x1-x0,H],resume,P_,lignes,lieu='Germigny-sous-Coulombs (Seine-et-Marne)',date=str(y),cote=cote,apports=apports)
_cens(1841,'lepreux-recensement-1841-germigny',80,640,75,150,480,602,0,"Le recensement de 1841",
 "Michel est manouvrier à Germigny. Cinq personnes vivent dans la maison. Les lignes sont pâles : l’image est contrastée.",
 [('michel','epoux','Le père',"Le Preux Michel Eleonor manouvrier","",[(117,494,405,494)]),
  ('femme','epoux','Sa femme',"Fallet marie madelaine Sa femme","Elle garde son nom de jeune fille sur la liste.",[(117,517,405,517)]),
  ('aine','temoin','L’aîné',"Le Preux Eléonore leur 1er fils","Un garçon, malgré le prénom.",[(117,540,405,540)]),
  ('firmin','parent','Firmin',"Le Preux firmin leur 2e fils","Il a onze ans : c’est l’ancêtre de Camille.",[(117,564,405,564)]),
  ('victor','temoin','Le petit',"Le Preux françois victor leur 3e fils","",[(117,588,405,588)])],
 ["{michel|162. Le Preux Michel Eleonor, manouvrier.}","{femme|163. Fallet Marie Madelaine, sa femme.}","{aine|164. Le Preux Eléonore, leur 1er fils.}","{firmin|165. Le Preux Firmin, leur 2e fils.}","{victor|166. Le Preux François Victor, leur 3e fils.}"],
 "Germigny, recensement de 1841",[['Lu',"Les cinq membres du foyer."]],'lepreux-rec-1841')
_cens(1846,'lepreux-recensement-1846-germigny',80,620,77,166,696,792,0,"Le recensement de 1846",
 "La famille habite ruelle Tailler. Quatre personnes restent à la maison : les aînés sont partis.",
 [('michel','epoux','Le père',"Le Preux Michel, chef de ménage, 53 ans","",[(177,708,535,708)]),
  ('femme','epoux','Sa femme',"Fallet Victoire [?], sa femme, 51 ans","Le prénom est difficile à lire.",[(177,731,535,731)]),
  ('firmin','parent','Firmin',"Le Preux Firmin, leur fils, 15 ans","",[(177,754,535,754)]),
  ('victor','temoin','Victor',"Le Preux Victor, 2e fils, 10 ans","",[(177,776,535,776)])],
 ["{michel|265. Le Preux Michel, manouvrier, chef de ménage, 53 ans.}","{femme|266. Fallet [prénom mal lu], sa femme, 51 ans.}","{firmin|267. Le Preux Firmin, leur fils, 15 ans.}","{victor|268. Le Preux Victor, 2e fils, 10 ans.}"],
 "Germigny, recensement de 1846",[['Lu',"Les âges et la composition du foyer."],['Lecture incertaine',"Le prénom de la mère."]],'lepreux-rec-1846')
_cens(1851,'lepreux-recensement-1851-germigny',80,640,68,162,205,262,0,"Le recensement de 1851 : la veuve",
 "Michel est mort en 1849. Sa veuve vit seule avec son dernier fils, qui a seize ans.",
 [('veuve','epoux','La veuve',"Fallet femme Lepreux Marie Madelaine, marchande de volaille [?]","La mention est difficile à lire : manouvrière ou marchande.",[(176,226,558,226)]),
  ('fils','temoin','Le fils',"Le Preux François Victor, son fils, 16 ans","",[(176,249,558,249)])],
 ["{veuve|Fallet, femme Lepreux, Marie Madelaine.}","{fils|Le Preux François Victor, son fils, 16 ans.}"],
 "Germigny, recensement de 1851",[['Lu',"La veuve et son fils."],['Lecture incertaine',"Son métier."]],'lepreux-rec-1851')

d('lepreux-mariage-1698',SI+'lepreux-mariage-richard-1698-1.jpg',"Germigny, 1698 : la fille du notaire",'8 avril 1698','Germigny-sous-Coulombs (Seine-et-Marne)','',[680,560,1260,830],
 "Avant Antoine, on trouve déjà des Lepreux à Germigny. Jeanne, fille d’un notaire, se marie en 1698. Son père est un frère de Faron : c’est une cousine germaine d’Antoine.",
 [('date','lieu','La date',"Le Mardy huitième jour d’Avril 1698","",[b(640+180/2.2,519+210/2.2,640+1180/2.2,519+160/2.2,9)]),
  ('jeanne','parent','La mariée',"Jeanne Le Preux fille de feu Vincent Le Preux vivant notaire et de Jeanne Vignette","Son père, mort, était notaire.",[b(640+195/2.2,519+455/2.2,640+1230/2.2,519+385/2.2,9),b(640+175/2.2,519+500/2.2,640+1230/2.2,519+420/2.2,9),b(640+170/2.2,519+535/2.2,640+700/2.2,519+505/2.2,9)]),
  ('mari','temoin','Le marié',"Nicolas Richard fils de feu Antoine Richard vivant manouvrier","",[b(640+180/2.2,519+375/2.2,640+1340/2.2,519+300/2.2,9),b(640+190/2.2,519+415/2.2,640+1350/2.2,519+345/2.2,9)])],
 ["{date|Le mardi huitième jour d’avril 1698}, après les fiançailles et la publication des bans […] ont été mariés {mari|Nicolas Richard, fils de feu Antoine Richard, vivant manouvrier}, et de défunte Jeanne Huiart, et {jeanne|Jeanne Le Preux, fille de feu Vincent Le Preux, vivant notaire, et de Jeanne Vignette}, tous de cette paroisse."],
 'Germigny, 5 Mi 3331, vue 134','https://archives-en-ligne.seine-et-marne.fr/mdr/index.php/docnumViewer/calculHierarchieDocNum/139992/870:991974:18219:139992/900/1440',
 apports=[['Lu',"Les noms des mariés et de leurs parents."],['Recoupé',"Cousine d’Antoine, né en 1669."]])
d('lepreux-deces-jean-1714',SI+'lepreux-deces-jean-1714-1.jpg',"Germigny, 1714 : la mort de Jean",'28 janvier 1714','Germigny-sous-Coulombs (Seine-et-Marne)','',[100,20,660,300],
 "Jean Lepreux, fermier, meurt à trente-six ans. Sa femme et trois frères l’accompagnent au cimetière : Jacques, Antoine et Faron.",
 [('date','lieu','La date',"Le Dimanche vingt huit Janvier 1714","",[b(165,66,640,72,11)]),
  ('jean','epoux','Le mort',"Jean Le Preux fermier de bois Boulare agé de trente six ans","Il est né vers 1678. Boulare est un lieu de la paroisse de Germigny.",[b(172,128,645,132,11),b(172,148,645,152,11)]),
  ('femme','temoin','Sa femme',"Catherine Mareau sa femme","",[b(172,169,482,173,11)]),
  ('freres','parent','Les frères',"Jacques Antoine et Faron les Preux ses frères","C’est l’Antoine de la famille : à son mariage, en 1704, Jacques et Jean sont dits ses frères.",[b(484,170,645,173,11),b(172,190,500,194,11)]),
  ('signe','temoin','Les signatures',"Jacques Le Preux […] Antoine Le Preux","Antoine sait signer.",[b(420,258,620,262,13),b(420,283,620,287,13)])],
 ["{date|Le dimanche vingt huit janvier 1714}, à une heure après minuit, décéda après avoir reçu le saint viatique et l’extrême-onction, et fut inhumé le vingt neuf, {jean|Jean Le Preux, fermier de Bois-Boulare, âgé de trente six ans}. {femme|Catherine Mareau sa femme}, {freres|Jacques, Antoine et Faron les Preux ses frères} ont assisté à son inhumation et signé, excepté ladite Mareau qui a dit ne savoir signer.",
  "{signe|Jacques Le Preux, Antoine Le Preux}."],
 'Germigny, 5 Mi 3332, vue 57','https://archives-en-ligne.seine-et-marne.fr/mdr/index.php/docnumViewer/calculHierarchieDocNum/139993/870:991974:18219:139993/900/1440',
 mots=[['Viatique',"La communion donnée à un mourant."]],
 apports=[['Lu',"La mort de Jean et ses trois frères."],['Recoupé',"Cet Antoine est le père de Nicolas."]])

d('lepreux-bapteme-francois-1714',SI+'lepreux-bapteme-francois-1714-1.jpg',"Germigny, 1714 : le frère aîné de Nicolas",'22 septembre 1714','Germigny-sous-Coulombs (Seine-et-Marne)','',[40,515,660,720],
 "Onze ans avant Nicolas, Antoine et Marguerite ont déjà un fils, François.",
 [('date','lieu','La date',"Le samedy vingt deux septembre 1714","",[b(168,540,640,527,10)]),
  ('enfant','epoux','L’enfant',"François","",[b(230,578,365,572,10)]),
  ('pere','parent','Le père',"fils d’Anthoine Le Preux","",[b(415,569,648,558,10)]),
  ('mere','parent','La mère',"et de Marguerite des Aulnois","",[b(215,600,520,586,10)]),
  ('parrain','temoin','Les parrain et marraine',"Michel de la Haye receveur de Romigny […] Magdeleine Perrier","Le parrain est receveur d’une seigneurie voisine : la famille a des relations.",[b(150,624,635,601,10),b(150,645,630,622,10)])],
 ["{date|Le samedi vingt deux septembre 1714} est né en légitime mariage et fut baptisé le lendemain {enfant|François}, {pere|fils d’Anthoine Le Preux} […] {mere|et de Marguerite des Aulnois}. {parrain|Son parrain Michel de la Haye, receveur de Romigny, la marraine Magdeleine Perrier}, qui ont signé avec nous. Lamy."],
 'Germigny, 5 Mi 3332, vue 58','https://archives-en-ligne.seine-et-marne.fr/mdr/index.php/docnumViewer/calculHierarchieDocNum/139993/870:991974:18219:139993/900/1440',
 apports=[['Lu',"La date et les parents."]])

# --- Lepreux : les tables décennales, annotées (28/12/2026)
_T=SI+'%s-1.jpg'
def _tab(id_,f,titre,cadre,resume,passages,lignes,apports=[]):
    page(id_,f,_T%f,titre,cadre,resume,passages,lignes,apports=apports)
_tab('lepreux-table-dhuisy','table-decenale-naissance-firmin-lepreux-dhaisy',"Dhuisy : deux naissances Lepreux dans la table",[90,110,1310,1800],
 "Tous les dix ans, la mairie dresse la liste alphabétique des actes. Celle de Dhuisy porte deux enfants de Michel.",
 [('victoirel','epoux','La sœur',"Lepreux, marie victoire, 28 août 1825","Née cinq ans avant Firmin.",[b(230,376,1215,356,24)]),
  ('firmin','epoux','Firmin',"Lepreux, firmin Théodore, 7 mars","L’année, 1830, est donnée par les lignes voisines. L’acte dit qu’il est né le 6 mars.",[b(215,998,1200,972,26)])],
 ["59. {victoirel|Lepreux, Marie Victoire, 28 août 1825}","[…] 70. {firmin|Lepreux, Firmin Théodore, 7 mars [1830]}"],
 [['Ce que ça apporte',"La date de naissance de Marie Victoire."]])
_tab('lepreux-table-michel','table-decenale-deces-michel-lepreux',"Germigny, 1849 : la mort de Michel dans la table",[120,130,1270,1850],
 "La liste des décès de Germigny sur dix ans. Michel et la mère de sa femme s’y suivent presque.",
 [('lecomte','parent','La belle-mère',"Lecomte Marie Madeleine Bazile Ve Claude, 13 dito dito","Le « dito » renvoie aux lignes au-dessus : mars 1848.",[b(190,1325,1225,1312,22)]),
  ('michell','epoux','Michel',"Le Preux Michel Léonore, 9 juillet 1849","Son nom est écrit en deux mots.",[b(190,1388,1225,1376,24)])],
 ["58. {lecomte|Lecomte, Marie Madeleine Bazile, veuve Claude, 13 [mars 1848]}","59. {michell|Le Preux, Michel Léonore, 9 juillet 1849}"])
_tab('lepreux-table-mariage-1852','table-decenale-lepreux-francoise-zoe-felicite-mariage',"Lucy-le-Bocage, 1852 : Lepreux épouse Lepreux",[60,40,900,1200],
 "La liste des mariages de la commune, sur dix ans.",
 [('firmin zoe','epoux','Les mariés',"Lepreux firmin Théodore et Lepreux françoise félicité Zoé, 30 Xbre","Xbre veut dire décembre. L’année, 1852, est reportée d’une ligne à l’autre.",[b(218,485,885,475,30)])],
 ["19. {firmin zoe|Lepreux, Firmin Théodore, et Lepreux, Françoise Félicité Zoé, 30 décembre [1852]}"])
_tab('lepreux-table-naissance-1856','table-decenale-joseph-lepreux-lucylebocage',"Lucy-le-Bocage : trois enfants de Firmin dans la table",[860,40,1760,1190],
 "La liste des naissances de la commune, sur dix ans. Les trois Lepreux s’y suivent.",
 [('josephl','epoux','Joseph',"Lepreux Joseph Théodore, 28 décembre 1856","Le mois est écrit « 10bre » : décembre.",[b(945,402,1600,398,18)])],
 ["37. Lepreux, Victoire Hélène, 16 […] 1853","Lepreux, Firmin Victor, 26 juillet 1855","{josephl|Lepreux, Joseph Théodore, 28 décembre 1856}"],
 [['Ce que ça apporte',"Une sœur et un frère de Joseph : Victoire Hélène (1853) et Firmin Victor (1855)."]])
_tab('lepreux-table-mariage-1882','table-decenale-mariage-lepreux-joseph',"Lucy-le-Bocage, 1882 : Joseph épouse Delphine",[60,40,900,1225],
 "La liste des mariages de la commune, sur dix ans.",
 [('josephl crouzet','epoux','Les mariés',"Lepreux Joseph Théodore et Crouzet Delphine, 21 Janvier 1882","",[b(208,672,888,668,34)])],
 ["9. {josephl crouzet|Lepreux, Joseph Théodore, et Crouzet, Delphine, 21 janvier 1882}"])
_tab('lepreux-table-louis-1884','table-decenale-louis-lepreux-naissance-lucy-le-bocage',"Lucy-le-Bocage, 1884 : Louis dans la table",[40,40,910,1250],
 "La liste des naissances de la commune, sur dix ans.",
 [('louisl','epoux','Louis',"Lepreux Louis Théodore, 25 Avril 1884","Le fils de Joseph et de Delphine.",[b(192,866,895,870,18)])],
 ["22. {louisl|Lepreux, Louis Théodore, 25 avril 1884}"])
_tab('lepreux-table-deces-1899','table-decenale-deces-firmin-lepreux',"Lucy-le-Bocage, 1899 : la mort de Firmin dans la table",[880,40,1750,1200],
 "La liste des décès de la commune, sur dix ans.",
 [('firmin','epoux','Firmin',"Lepreux Firmin Théodore, 26 Août 1899","Il avait 69 ans.",[b(915,805,1540,815,20)])],
 ["{firmin|Lepreux, Firmin Théodore, 26 août 1899}"])
_tab('lepreux-table-1908','tabledecenale-lepreux-lhermite',"Vichel-Nanteuil : le mariage de Louis et Angèle, et un enfant perdu",[40,40,1760,1250],
 "La table des mariages et des décès de la commune. On y lit le mariage de 1908, puis, parmi les morts, un René Louis Lepreux.",
 [('louisl lhermitte','epoux','Les mariés',"Lepreux Louis Théodore et Lhermitte Angèle Lucie, 20 Janvier 1908","",[b(106,300,880,308,44)]),
  ('renelouisl','parent','L’enfant mort',"Lepreux René Louis, 27 mai 1910","La table ne nomme pas ses parents. Qu’il soit le fils de Louis et d’Angèle est probable.",[b(925,494,1730,494,22)])],
 ["{louisl lhermitte|Lepreux, Louis Théodore, et Lhermitte, Angèle Lucie, 20 janvier 1908}","[…] Décès. {renelouisl|Lepreux, René Louis, 27 mai 1910}"])

# --- Lepreux, côté Lhermitte : naissances
def _L(y): return [360,int(y*1.538)-17,935,int(y*1.538)+15]
def _R2(y): return [1160,int(y*1.538)-17,1748,int(y*1.538)+15]
page('lepreux-naissance-lhermitte-1807','naissance-victor-bonaventure-lhermitte-1807',SI+'naissance-victor-bonaventure-lhermitte-1807-1.jpg',"Sommelans, 1807 : la naissance de Victor Bonaventure",[320,190,1790,1190],
 "Une copie tapée à la machine d’un acte de 1807. Il est à cheval sur les deux pages.",
 [('date','lieu','La date',"le seize juin à six heures du soir","Sommelans est un village de l’Aisne, près de Neuilly-Saint-Front.",[_L(599),_L(622)]),
  ('pere','parent','Le père',"françois LHERMITTE manouvrier […] agé de quarente et un ans","Il déclare ne pas savoir signer.",[_L(690),_L(712),_L(736)]),
  ('mere','parent','La mère',"marie jeanne GIRAULT son épouse agée de quarente un ans","",[_R2(172),_R2(195)]),
  ('enfant','epoux','L’enfant',"les prénoms de victor bonaventure","Le second prénom vient sans doute du premier témoin, Jean Bonaventure Ocry.",[_R2(150),_R2(218)])],
 ["{date|L’an mil huit cent sept, le seize juin à six heures du soir}, […] est comparu {pere|François Lhermitte, manouvrier, âgé de quarante et un ans}, lequel nous a présenté un enfant {enfant|né le seize juin à cinq heures après midi}, de lui déclarant et {mere|de Marie Jeanne Girault son épouse, âgée de quarante et un ans}, auquel il a déclaré vouloir donner {enfant|les prénoms de Victor Bonaventure}."],
 lieu='Sommelans (Aisne)')
page('lepreux-naissance-dugue-1812','naissance-felicite-dugue-1812',SI+'naissance-felicite-dugue-1812-1.jpg',"Neuilly-Saint-Front, 1812 : la naissance de Félicité",[290,10,1040,700],
 "L’acte numéro 27, à gauche. La fillette est née le jour même.",
 [('date','lieu','La date',"le vingt trois mars","",[b(392,88,992,62,18)]),
  ('pere','parent','Le père',"Louis Sébastien Dugué âgé de trente trois ans manouvrier","Il demeure dans un hameau de Neuilly.",[b(392,182,1007,146,18)]),
  ('mere','parent','La mère',"Marie Magdeleine Bollet son épouse","",[b(392,317,1007,283,18)]),
  ('enfant','epoux','L’enfant',"les prénoms de Félicité Françoise","Très probablement la femme de Victor Bonaventure Lhermitte. Aucun acte ne les relie encore.",[b(392,350,1007,318,17),b(392,384,615,372,17)])],
 ["{date|L’an mil huit cent douze, le vingt-trois mars}, […] est comparu {pere|Louis Sébastien Dugué, âgé de trente-trois ans, manouvrier}, […] lequel nous a présenté un enfant du sexe féminin, né ce jour à trois heures après midi, de lui présentant et de {mere|Marie Magdeleine Bollet son épouse}, auquel enfant il a déclaré vouloir donner {enfant|les prénoms de Félicité Françoise}."],
 lieu='Neuilly-Saint-Front (Aisne)',apports=[['Lecture incertaine',"Le nom du hameau et celui de la mère."]])

def _l(x0,y0,x1,y1,h=18): return b(int(x0*1.538),int(y0*1.538),int(x1*1.538),int(y1*1.538),h)
page('lepreux-naissance-lhermitte-1838','naissance-victor-emile-lhermitte-1838',SI+'naissance-victor-emile-lhermitte-1838-1.jpg',"Sommelans, 1838 : la naissance de Victor Émile",[960,100,1860,1290],
 "L’acte numéro 1, sur la page de droite. La mention en travers date de 1930 : le registre a été recopié après la guerre.",
 [('date','lieu','La date',"le troisième jour du mois de février","",[_l(757,388,1140,378),_l(757,414,1140,404)]),
  ('pere','parent','Le père',"L’hermite Victor Bonnaventure âgé de trente et un an profession de Valet de Charrue","Un valet de charrue conduit l’attelage d’une ferme.",[_l(757,486,1140,476),_l(757,510,1140,500),_l(757,534,1140,524)]),
  ('mere','parent','La mère',"Françoise Félicité son épouse Dugué âgée de vingt six ans","Son nom confirme le mariage de Victor avec Félicité Dugué.",[_l(757,606,1140,596),_l(757,630,900,627)]),
  ('enfant','epoux','L’enfant',"les prénoms de Victor Emile","",[_l(757,655,1140,645)]),
  ('temoins','temoin','Les témoins',"Champ Victor […] Berger […] et Louis Viel […] cultivateur","",[_l(757,680,1140,670),_l(757,705,1140,695)])],
 ["{date|L’an mil huit cent trente-huit, le troisième jour du mois de février} à six heures du matin, […] a comparu {pere|L’Hermite Victor Bonaventure, âgé de trente et un ans, profession de valet de charrue}, […] lequel nous a présenté un enfant du sexe masculin, né à Sommelans, […] de lui déclarant et de {mere|Françoise Félicité Dugué son épouse, âgée de vingt-six ans}, […] auquel enfant il a donné {enfant|les prénoms de Victor Émile}. […] en présence de {temoins|Champ Victor, berger, et de Louis Viel, cultivateur}."],
 lieu='Sommelans (Aisne)')
def _m(x0,y0,x1,y1,h=16): return b(int(x0*1.538),int((y0-910)*1.538),int(x1*1.538),int((y1-910)*1.538),h)
page('lepreux-naissance-prevost-1843','naissance-angelique-prevost-1843',SI+'naissance-angelique-prevost-1843-1.jpg',"Nanteuil-Vichel, 1843 : la naissance d’Angélique",[1010,200,1730,1247],
 "Le premier acte de l’année dans la commune.",
 [('date','lieu','La date',"le deuxième jour du mois de février","",[_m(785,1247,1095,1240),_m(745,1269,1095,1262)]),
  ('pere','parent','Le père',"Pierre, Théodore Prevost, âgé de quarante huit ans, manouvrier","",[_m(735,1367,1105,1362),_m(735,1389,1105,1384)]),
  ('mere','parent','La mère',"Anastasie Lefevre, âgée de quarante ans, son épouse","",[_m(735,1468,1105,1462),_m(735,1488,880,1486)]),
  ('enfant','epoux','L’enfant',"du sexe féminin […] le prénom de Angélique","Née la veille, le premier février, à deux heures de l’après-midi.",[_m(735,1428,1105,1421),_m(735,1447,1105,1440),_m(735,1508,1020,1504)])],
 ["{date|L’an mil huit cent quarante-trois, le deuxième jour du mois de février}, à huit heures du matin, […] a comparu {pere|Pierre Théodore Prévost, âgé de quarante-huit ans, manouvrier}, […] lequel nous a présenté {enfant|un enfant du sexe féminin, né le premier jour du mois de février à deux heures de relevée}, de lui déclarant et {mere|d’Anastasie Lefèvre, âgée de quarante ans, son épouse}, […] auquel enfant {enfant|il a été donné le prénom d’Angélique}."],
 lieu='Nanteuil-Vichel (Aisne)')

def _d(y0,y1=None,x1=1815): return b(376,y0,x1,y0 if y1 is None else y1,28)
page('lepreux-naissance-crouzet-1863','naissance-delphine-crouzet-1863',SI+'naissance-delphine-crouzet-1863-1.jpg',"Saint-Laurent-d’Olt, 1863 : la naissance de Delphine",[0,1160,1848,2500],
 "L’acte numéro 10. La petite Delphine épousera Joseph Lepreux dix-neuf ans plus tard, à l’autre bout de la France.",
 [('date','lieu','La date',"mil huit cent soixante trois et le neuf Février","",[_d(1246,1262),_d(1282,1298)]),
  ('pere','parent','Le père',"Louis Crouzet cultivateur âgé trente deux ans","Il a quitté l’armée ; il sera plus tard garde champêtre.",[_d(1442,1446),_d(1502,1506)]),
  ('enfant','epoux','L’enfant',"un enfant de sexe féminin […] le prénom de Delphine","Née le matin à deux heures.",[_d(1576,1580),_d(1634,1638),_d(1756,1760,1500)]),
  ('mere','parent','La mère',"et de Marie Kanglès son épouse","",[_d(1694,1698)]),
  ('temoins','temoin','Les témoins',"Pascal Pierre instituteur public […] Louis garde champêtre","",[_d(1814,1820),_d(1874,1880),_d(1944,1950)])],
 ["{date|L’an mil huit cent soixante-trois et le neuf février}, à deux heures de l’après-midi, […] est comparu {pere|Louis Crouzet, cultivateur, âgé de trente-deux ans}, demeurant audit Saint-Laurent-d’Olt, lequel nous a présenté {enfant|un enfant de sexe féminin né le matin à deux heures} dans son domicile, de lui déclarant {mere|et de Marie Kanglès son épouse}, auquel il a déclaré vouloir donner {enfant|le prénom de Delphine}. Lesdites déclaration et représentation faites en présence de {temoins|Pascal Pierre, instituteur public, âgé de quarante-neuf ans, et de Grousset Louis, garde champêtre, âgé de soixante et un ans}."],
 lieu='Saint-Laurent-d’Olt (Aveyron)')

def _e(y0,y1=None,x0=315,x1=1125,h=18): return b(x0,y0,x1,y0 if y1 is None else y1,h)
page('lepreux-deces-crouzet-1873','deces-louis-crouzet-pere-1873',SI+'deces-louis-crouzet-pere-1873-1.jpg',"Saint-Laurent-d’Olt, 1873 : la mort de Louis, le menuisier",[0,0,1211,930],
 "L’acte numéro 123. Louis Crouzet est le grand-père de Delphine.",
 [('date','lieu','La date',"mil huit cent soixante treize et le huit Décembre à midi","Il est mort le matin même, à sept heures.",[_e(56,64),_e(92,100)]),
  ('temoins','temoin','Les déclarants',"Pisson Pierre notre secrétaire […] et Magne Joseph","L’acte précise qu’ils ne sont ni parents ni voisins.",[_e(194,198),_e(236,240),_e(278,282),_e(319,323)]),
  ('lcrouzet0','epoux','Le défunt',"Crouzet Louis menuisier âgé de soixante trois ans","Né en mars 1802, il avait en réalité 71 ans. Les déclarants le connaissent mal.",[_e(466,458)]),
  ('maldebert','epoux','Sa femme',"époux de Marguerite Aldebert","Mariés depuis quarante-six ans.",[_e(498,496),_e(534,532,315,760)]),
  ('parents','parent','Ses parents',"fils de défunts Pierre Crouzet et de Marie Jeanne Vayssade","",[_e(534,532,760,1125),_e(572,570)])],
 ["{date|L’an mil huit cent soixante-treize et le huit décembre à midi}, […] sont comparus {temoins|Pisson Pierre, notre secrétaire, âgé de soixante ans, et Magne Joseph, âgé de soixante-dix ans, non parents ni voisins du décédé}, […] lesquels nous ont déclaré que ce matin à sept heures est décédé dans sa maison d’habitation {lcrouzet0|Crouzet Louis, menuisier, âgé de soixante-trois ans}, originaire dudit Saint-Laurent, {maldebert|époux de Marguerite Aldebert}, et {parents|fils de défunts Pierre Crouzet et de Marie Jeanne Vayssade}."],
 lieu='Saint-Laurent-d’Olt (Aveyron)',apports=[['Écart',"L’âge écrit, 63 ans, ne colle pas avec la naissance de 1802."]])

def _f(y,x0=343,x1=955,h=16): return b(x0,int(y*1.4286),x1,int(y*1.4286),h)
page('lepreux-deces-lhermitte-1877','deces-victor-lhermitte-1877',SI+'deces-victor-lhermitte-1877-1.jpg',"Sommelans, 1877 : la mort de Victor Bonaventure",[60,80,975,1120],
 "L’acte numéro 4, sur la page de gauche. Ses deux fils viennent le déclarer à la mairie.",
 [('date','lieu','La date',"le quatrième jour du mois d’Août","",[_f(236),_f(258)]),
  ('fils','temoin','Ses deux fils',"Félix Eugène Lhermitte, âgé de trente six ans, manouvrier, et Charles Edouard Victor Lhermitte âgé de vingt six ans, domestique","Deux frères de Victor Émile.",[_f(368),_f(390),_f(412)]),
  ('vblher','epoux','Le défunt',"Victor Bonaventure Lhermitte, âgé de soixante dix ans, manouvrier","",[_f(434),_f(456)]),
  ('femme','epoux','Sa femme',"marié à Félicité Françoise Dugué, âgée de soixante cinq ans","",[_f(478),_f(500),_f(522)]),
  ('parents','parent','Ses parents',"fils des défunds Aléxis Lhermitte et Pétronille Giraüld","Son acte de naissance de 1807 dit François et Marie Jeanne Girault. Soixante-dix ans après, ses fils se trompent sur les prénoms.",[_f(544),_f(566)])],
 ["{date|L’an mil huit cent soixante-dix-sept, le quatrième jour du mois d’août}, […] ont comparu {fils|Félix Eugène Lhermitte, âgé de trente-six ans, manouvrier, et Charles Édouard Victor Lhermitte, âgé de vingt-six ans, domestique}, […] lesquels nous ont déclaré que {vblher|Victor Bonaventure Lhermitte, âgé de soixante-dix ans, manouvrier}, demeurant à Sommelans, {femme|marié à Félicité Françoise Dugué, âgée de soixante-cinq ans}, […] {parents|fils des défunts Alexis Lhermitte et Pétronille Giraüld}, est décédé en sa demeure."],
 lieu='Sommelans (Aisne)',apports=[['Nouveau',"Deux fils : Félix Eugène (vers 1841) et Charles Édouard Victor (vers 1851)."]])

def _g(y,x0=161,x1=1146,h=13): return b(x0,int(y/1.2387)+1560,x1,int(y/1.2387)+1560,h)
page('lepreux-deces-aldebert-1887','deces-marguerite-aldebert-1887',SI+'deces-marguerite-aldebert-1887-1.jpg',"Saint-Laurent-d’Olt, 1887 : la mort de Marguerite",[0,1555,1211,1845],
 "L’acte numéro 7, tout en bas de la page. Deux voisins viennent déclarer la mort de la veuve de Louis Crouzet.",
 [('date','lieu','La date',"mil huit cent quatre vingt sept et le huit janvier","Elle est morte la veille.",[_g(44)]),
  ('temoins','temoin','Les voisins',"instituteur âgé de soixante sept et Joseph Retournat chantre âgé de cinquante quatre ans","Un ancien instituteur, Sylvain Fayet, et un chantre.",[_g(100)]),
  ('maldebert','epoux','La défunte',"Marguerite Aldebert leur voisine sans profession âgée de quatre vingt quatre ans veuve de Louis Crouzet","",[_g(130)]),
  ('parents','parent','Ses parents',"fille de feu Jean Aldebert et Anne Marcillac","L’acte de mariage de 1827 appelle sa mère Marie Marcillac.",[_g(161)])],
 ["{date|L’an mil huit cent quatre-vingt-sept et le huit janvier}, à sept heures du matin, […] sont comparus Sylvain Fayet, ancien {temoins|instituteur, âgé de soixante-sept ans, et Joseph Retournat, chantre, âgé de cinquante-quatre ans}, qui nous ont déclaré que {maldebert|Marguerite Aldebert, leur voisine, sans profession, âgée de quatre-vingt-quatre ans, veuve de Louis Crouzet} et {parents|fille de feu Jean Aldebert et Anne Marcillac}, est décédée dans sa maison à Saint-Laurent-d’Olt hier à six heures du matin."],
 apports=[['Écart',"84 ans écrit ; née en novembre 1806, elle en avait 80."]],
 lieu='Saint-Laurent-d’Olt (Aveyron)')

def _h(y0,y1,x0=279,x1=1146,h=15): return b(x0,int(y0/1.2387)+780,x1,int(y1/1.2387)+780,h)
page('lepreux-deces-kangles-1894','deces-marie-kangles-1894',SI+'deces-marie-kangles-1894-1.jpg',"Saint-Laurent-d’Olt, 1894 : la mort de Marie Kanglès",[0,780,1211,1190],
 "L’acte numéro 31. C’est la mère de Delphine Lepreux ; elle n’a pas quitté son village de l’Aveyron.",
 [('date','lieu','La date',"mil huit cent quatre vingt quatorze et le sept mai","Elle est morte la veille au soir.",[_h(55,68)]),
  ('temoins','temoin','Les déclarants',"Lagalie Auguste tailleur d’habits […] et Blanc Joseph propriétaire","",[_h(166,180),_h(207,224)]),
  ('kunglas','epoux','La défunte',"Kanglès Marie, ménagère âgée cinquante six ans originaire du dit Saint Laurent","",[_h(368,386),_h(413,438,279,520)]),
  ('parents','parent','Ses parents',"fille des défunts Kanglès Antoine et Lacas Marie","",[_h(422,440,520,1146),_h(457,463,279,420)]),
  ('lcrouzet','epoux','Son mari',"et épouse de Crouzet Louis","Louis lui survit.",[_h(463,478,420,850)])],
 ["{date|L’an mil huit cent quatre-vingt-quatorze et le sept mai}, à huit heures du matin, […] sont comparus {temoins|Lagalie Auguste, tailleur d’habits, âgé de quarante-trois ans, et Blanc Joseph, propriétaire, âgé de vingt-trois ans}, lesquels nous ont déclaré que hier à six heures du soir est décédée dans sa maison d’habitation {kunglas|Kanglès Marie, ménagère, âgée de cinquante-six ans, originaire dudit Saint-Laurent}, {parents|fille des défunts Kanglès Antoine et Lacas Marie} {lcrouzet|et épouse de Crouzet Louis}."],
 lieu='Saint-Laurent-d’Olt (Aveyron)')

def _k(y,x0=170,x1=1040,h=22): return b(x0,int(y*1.211),x1,int(y*1.211),h)
page('lepreux-rec-crouzet-1881','recensement-1881-crouzet',SI+'recensement-1881-crouzet-1.jpg',"Saint-Laurent-d’Olt, 1881 : la maison du garde champêtre",[110,95,1180,800],
 "Au hameau de Condamas, la famille de Delphine, sans elle : à dix-huit ans, elle n’est plus à la maison.",
 [('lcrouzet','epoux','Le père',"Crouzet Louis, 50, Garde-Champêtre, Chef","",[_k(250)]),
  ('kunglas','epoux','La mère',"Kangle Marie, 43, sa femme","",[_k(290)]),
  ('enfants','parent','Les frères et sœurs de Delphine',"Rosalie 15, Élise 12, Phanie 2, Louis 10, Henri 7","Cinq enfants, que les fiches ne connaissaient pas. Le prénom de la petite se lit mal.",[_k(328),_k(366),_k(406),_k(446),_k(486)])],
 ["{lcrouzet|Crouzet, Louis, 50 ans, garde champêtre, chef} ; {kunglas|Kangle, Marie, 43 ans, sa femme} ; {enfants|Rosalie, 15 ans, Élise, 12 ans, Phanie, 2 ans, leurs filles ; Louis, 10 ans, Henri, 7 ans, leurs fils}."],
 lieu='Saint-Laurent-d’Olt (Aveyron)',date='1881',apports=[['Nouveau',"Cinq frères et sœurs de Delphine."],['Lecture incertaine',"« Phanie »."]])
page('lepreux-rec-lucy-1906','recensement-1906-lucy',SI+'recensement-1906-lucy-1.jpg',"Lucy-le-Bocage, 1906 : Zoé seule, rue de Marigny",[40,50,1000,900],
 "Le village de Lucy, rue de Marigny. Zoé, veuve de Firmin Lepreux, vit seule.",
 [('rue','lieu','La rue',"Le Village, rue de Marigny","Écrit à la verticale sur toute la page.",[[90,330,150,900]]),
  ('zoe','epoux','Zoé',"Lepreux Zoé, 1833, née à Lucy-le-Bocage, chef de ménage, néant","Elle a environ 73 ans et ne déclare plus de travail.",[b(231,721,950,721,17)])],
 ["{rue|Le Village, rue de Marigny}. 13. {zoe|Lepreux, Zoé, née en 1833 à Lucy-le-Bocage, chef de ménage, sans profession}."],
 lieu='Lucy-le-Bocage (Aisne)',date='1906')

# --- Lepreux, côté Lhermitte : mariages
def _o(y): return int(y*1.4286)
_S=SI+'mariage-prevost-lefevre-1836-%d.jpg'
_mp,_p1,_p2=montage('lepreux-mariage-prevost-1836.jpg',[(_S%1,(1050,_o(385),1860,_o(860))),(_S%2,(495,_o(80),1085,_o(860)))])
def _a(y): return _p1(1232,_o(y)-16,1832,_o(y)+16)[:4]
def _b(y): return _p2(510,_o(y)-16,1075,_o(y)+16)[:4]
page('lepreux-mariage-prevost-1836','mariage-prevost-lefevre-1836',_mp,"Nanteuil-Vichel, 1836 : Pierre Théodore se remarie",[0,0,810,_o(475)+14+_o(780)],
 "L’acte numéro 18 tient sur deux pages, mises ici bout à bout. Le marié est veuf depuis deux mois.",
 [('date','lieu','La date',"le vingt huitième jour du mois de Septembre","",[_a(440)]),
  ('ptprevost','epoux','Le marié',"Pierre Théodore Prevost âgé de quarante deux ans, manouvrier","",[_a(562),_a(586)]),
  ('ne','lieu','Sa naissance',"le quatre fructidor an trois de la République française (20 août 1794)","La date républicaine et sa traduction ne concordent pas : le 4 fructidor an III tombe en 1795.",[_a(634),_a(658)]),
  ('veuf','epoux','Son premier mariage',"veuf en premières noces de défunte Marie angélique Darré, décédée à Nanteuil Vichel, le vingt neuf Juillet","",[_a(683),_a(706),_a(728)]),
  ('parents','parent','Ses parents',"fils majeur de défunt Jean Louis Prévost et de défunte marie Madeleine Bricoteau","",[_a(775),_a(800)]),
  ('alefevre','epoux','La mariée',"Anasthasie Lefèvre âgée de trente deux ans journalière […] née à Nanteuil Vichel le quinze Prairial an treize […] (4 Juin 1804)","Encore un calcul faux : le 15 prairial an XIII tombe en 1805.",[_b(95),_b(118),_b(140)]),
  ('parents2','parent','Ses parents à elle',"fille majeure de Antoine Lefèvre manouvrier […] et de défunte marie anne Gadiot","Son père est là et consent.",[_b(186),_b(208),_b(231)]),
  ('temoins','temoin','Les témoins',"Prince Joseph Lequeux […] Oncle de l’époux et Jean Baptiste Claret […] maréchal […] cousin","",[_b(714),_b(736),_b(758),_b(780)])],
 ["{date|L’an mil huit cent trente-six, le vingt-huitième jour du mois de septembre}, […] est comparu {ptprevost|Pierre Théodore Prévost, âgé de quarante-deux ans, manouvrier}, né à Nanteuil-Vichel {ne|le quatre fructidor an trois}, {veuf|veuf de Marie Angélique Darré, décédée le vingt-neuf juillet 1836}, {parents|fils majeur de défunts Jean Louis Prévost et Marie Madeleine Bricoteau}, […]",
  "Et {alefevre|Anastasie Lefèvre, âgée de trente-deux ans, journalière, née à Nanteuil-Vichel le quinze prairial an treize}, {parents2|fille majeure d’Antoine Lefèvre, manouvrier, et de défunte Marie Anne Gadiot}. […] En présence de {temoins|Prince Joseph Lequeux, oncle de l’époux, et Jean Baptiste Claret, maréchal, cousin […]}."],
 lieu='Nanteuil-Vichel (Aisne)',apports=[['Écart',"Les deux dates républicaines sont mal traduites : an III est 1795, an XIII est 1805."]])

# --- Lepreux, côté Aveyron : 1827
_A=SI+'deces-louis-aldebert-enfant-1827-1.jpg';_B=SI+'mariage-crouzet-aldebert-1827-1.jpg';_C=SI+'mariage-crouzet-aldebert-1827-2.jpg'
_ma,_a1,_a2=montage('lepreux-deces-louis-1827.jpg',[(_A,(0,2330,1848,2840)),(_B,(0,150,1848,620))])
def _p(y,x0=370,x1=1800): return _a1(x0,y-24,x1,y+24)[:4]
def _q(y,x0=220,x1=1760): return _a2(x0,y-22,x1,y+22)[:4]
page('lepreux-deces-louis-1827','deces-louis-aldebert-enfant-1827',_ma,"Saint-Laurent-d’Olt, décembre 1827 : le premier enfant de Marguerite",[0,0,1848,996],
 "L’acte numéro 115, à cheval sur deux pages mises ici bout à bout. Huit jours après, Marguerite épousera Louis Crouzet.",
 [('date','lieu','La date',"mil huit cent vingt sept et le vingt quatre décembre à neuf heures du matin","La veille de Noël.",[_p(2452),_p(2508)]),
  ('mm','parent','La grand-mère',"marie Marcillac veuve de feu Jean Aldebert propriétaire habitante au village du Tour","C’est elle qui vient déclarer la mort.",[_p(2631),_p(2686)]),
  ('louisald','epoux','L’enfant',"Louis enfant naturel de Margueritte Aldebert sa fille et d’un père inconnu est décédé hier à onze heures du soir […] âgé d’environ un mois","Rien ne dit qui est le père.",[_q(280),_q(331),_q(382)])],
 ["{date|L’an mil huit cent vingt-sept et le vingt-quatre décembre à neuf heures du matin}, […] s’est présentée {mm|Marie Marcillac, veuve de feu Jean Aldebert, propriétaire habitante au village du Tour} […]",
  "laquelle nous a déclaré que {louisald|Louis, enfant naturel de Marguerite Aldebert sa fille et d’un père inconnu, est décédé hier à onze heures du soir en sa maison d’habitation, âgé d’environ un mois}."],
 apports=[['Nouveau',"Un premier enfant, que rien n’annonçait."]])
_mm,_m1,_m2=montage('lepreux-mariage-crouzet-1827.jpg',[(_B,(0,1320,1848,2864)),(_C,(0,0,1848,800))])
def _w(y0,y1,x0=200,x1=1780,h=27): return b(x0,int(y0*1.68),x1,int(y1*1.68),h)
page('lepreux-mariage-crouzet-1827','mariage-crouzet-aldebert-1827',_mm,"Saint-Laurent-d’Olt, 31 décembre 1827 : un mariage de fin d’année",[0,0,1848,2358],
 "L’acte numéro 117. La fin de la première page et le haut de la seconde, mis bout à bout.",
 [('date','lieu','La date',"mille huit cent vingt sept et le trente et un décembre à dix heures du matin","",[_w(28,40)]),
  ('lcrouzet0','epoux','Le marié',"Louis Crouzet menuisier […] né le huit germinal an dix","Le 8 germinal an X est le 29 mars 1802.",[_w(122,132),_w(158,170)]),
  ('pere1','parent','Ses parents',"De feu Pierre Crouzet maçon […] et de marie jeanne vayssade","Le père est mort en 1816.",[_w(188,205),_w(222,238)]),
  ('maldebert','epoux','La mariée',"Margueritte Aldebert sans profession née le cinq novembre mille huit cent six","Elle a vingt et un ans. Son premier enfant est mort huit jours plus tôt.",[_w(265,290),_w(298,318,200,760)]),
  ('pere2','parent','Ses parents à elle',"feu Jean Aldebert propriétaire cultivateur décédé au village du tour haut […] et de marie Marcillac","Elle vit avec sa mère au Tour haut.",[_w(298,318,760,1780),_w(330,350),_w(360,380)]),
  ('temoins','temoin','Les témoins',"Cyprien Valentin cordonnier […] Pierre jean Riquier cultivateur […] amable Barnier potier","",[b(386,1818,1772,1824,30),b(386,1868,1772,1874,30),b(386,1927,1772,1933,30)])],
 ["{date|L’an mil huit cent vingt-sept et le trente et un décembre à dix heures du matin}, […] est comparu {lcrouzet0|Louis Crouzet, menuisier, né le huit germinal an dix}, du légitime mariage {pere1|de feu Pierre Crouzet, maçon, et de Marie Jeanne Vayssade},",
  "et {maldebert|Marguerite Aldebert, sans profession, née le cinq novembre mil huit cent six}, du légitime mariage {pere2|de feu Jean Aldebert, propriétaire cultivateur, et de Marie Marcillac}. […] En présence de {temoins|Cyprien Valentin, cordonnier, Pierre Jean Riquier, cultivateur, Amable Barnier, potier}, et d’un chaudronnier."],
 apports=[['Nouveau',"La mariée est née en 1806, pas en 1802."]])

def _t(y0,y1,x0=168,x1=938,h=12,f=1.968): return b(int(x0*f),int(y0*f),int(x1*f),int(y1*f),int(h*f))
page('lepreux-mariage-kangle-1836','mariage-kangle-lacas-1836',SI+'mariage-kangle-lacas-1836-1.jpg',"Saint-Laurent-d’Olt, 1836 : un menuisier de Rodez",[0,680,1968,2240],
 "L’acte numéro 52, au milieu de la page. Ce sont les grands-parents maternels de Delphine Lepreux.",
 [('date','lieu','La date',"mil huit cent trente six et le vingt quatre mai à sept heures du matin","",[_t(382,376)]),
  ('askangle','epoux','Le marié',"antoine Sébastien Kangle menuisier […] né à Rodez le vingt janvier mil huit cent douze","",[_t(440,436),_t(466,460,168,700)]),
  ('parents','parent','Ses parents',"Matthieu Kangle cordonnier et marie jeanne […] mariés habitants à Rodez","Le nom de la mère se lit mal.",[_t(466,460,700,938),_t(490,484,168,760)]),
  ('mlacas','epoux','La mariée',"Marie Lacas sans profession […] née à St Laurent le premier août mil huit cent quatorze","",[_t(490,484,760,938),_t(515,510),_t(538,533,168,420)]),
  ('parents2','parent','Ses parents à elle',"Etienne Lacas et Marianne Grousset mariés","",[_t(538,533,420,938)]),
  ('temoins','temoin','Les témoins',"Louis Grousset cordonnier […] Louis Bernon cordonnier […] Philippe Grousset menuisier","Le marié signe « Kangle ». La mariée et ses parents ne savent pas signer.",[_t(994,988),_t(1017,1011),_t(1041,1035)])],
 ["{date|L’an mil huit cent trente-six et le vingt-quatre mai à sept heures du matin}, […] sont comparus {askangle|Antoine Sébastien Kangle, menuisier, né à Rodez le vingt janvier mil huit cent douze}, et légitime à {parents|Matthieu Kangle, cordonnier, et à Marie Jeanne […], mariés habitants à Rodez}, d’une part, et {mlacas|Marie Lacas, sans profession, domiciliée à Saint-Laurent-d’Olt, née le premier août mil huit cent quatorze}, légitime à {parents2|Étienne Lacas et à Marianne Grousset, mariés}. […] En présence de {temoins|Louis Grousset, cordonnier, Louis Bernon, cordonnier, et Philippe Grousset, menuisier}."],
 lieu='Saint-Laurent-d’Olt (Aveyron)')
def _u(y0,y1,x0=195,x1=940,h=13): return _t(y0,y1,x0,x1,h,2.0)
page('lepreux-publications-1857','publications-crouzet-kangles-1857',SI+'publications-crouzet-kangles-1857-1.jpg',"Saint-Laurent-d’Olt, 1857 : le mariage annoncé deux dimanches",[0,1000,2000,2749],
 "Actes numéros 35 et 36 : la mairie affiche deux fois l’annonce, le 25 octobre puis le 1er novembre.",
 [('date','lieu','La première annonce',"mil huit cent cinquante sept et le vingt cinq octobre jour de dimanche","",[_u(528,542),_u(550,566,195,600)]),
  ('lcrouzet','epoux','Le futur',"Louis Crouzet ancien militaire retraité domicilié à St Laurent","Il a vingt-six ans et une pension de l’armée.",[_u(628,640)]),
  ('parents','parent','Ses parents',"fils majeur de Louis Crouzet menuisier et de Marguerite Aldebert","",[_u(652,662),_u(675,685,195,560)]),
  ('kunglas','epoux','La future',"Marie Kanglés couturière fille mineure et légitime de Kanglés antoine et de Marie Lacas demeurant à Rodez","Elle a dix-huit ans.",[_u(703,713),_u(730,740),_u(755,765,195,420)]),
  ('seconde','lieu','La seconde annonce',"mil huit cent cinquante sept et le premier novembre","",[_u(970,982)])],
 ["{date|L’an mil huit cent cinquante-sept et le vingt-cinq octobre, jour de dimanche}, […] a été publié et affiché pour la première fois le mariage qui doit être célébré entre {lcrouzet|Louis Crouzet, ancien militaire retraité, domicilié à Saint-Laurent}, {parents|fils majeur de Louis Crouzet, menuisier, et de Marguerite Aldebert, son épouse}, d’une part, et {kunglas|Marie Kanglès, couturière, fille mineure et légitime de Kanglès Antoine et de Marie Lacas, demeurant à Rodez}, d’autre part.",
  "{seconde|L’an mil huit cent cinquante-sept et le premier novembre}, […] pour la seconde fois."],
 lieu='Saint-Laurent-d’Olt (Aveyron)')

def _v(x0,y0,x1,y1): return [int(x0*1.416),int(y0*1.416),int(x1*1.416),int(y1*1.416)]
page('lepreux-matricule-edmond','registre-matricule-edmond-lepreux-frere-joseph',SI+'registre-matricule-edmond-lepreux-frere-joseph-1.jpg',"Edmond, le frère de Joseph : sa fiche militaire",[100,190,1400,2110],
 "Matricule 535, classe 1887. Edmond, né en 1867, part de Lucy-le-Bocage et finit sergent de ville à Joinville.",
 [('ne','lieu','Sa naissance',"Né le […] Novembre 1867 à Domptin […] fils de firmin Théodore et de Lepreux françoise Félicité Zoé","Profession : domestique.",[_v(118,292,660,318),_v(118,392,660,420)]),
  ('signalement','temoin','Son signalement',"yeux bleus […] front ordinaire […] Taille 1 m. 82 cent.","Il est très grand pour son temps.",[_v(672,300,975,450)]),
  ('service','parent','Son service',"Incorporé au 17e Régiment d’Artillerie […] canonnier-conducteur […] Certificat de Bonne Conduite","Trois ans dans l’artillerie, à partir de novembre 1888.",[_v(150,668,660,818)]),
  ('adresses','lieu','Ses adresses',"Lucy le Bocage […] Paris R. de Plaisance […] Joinville le Pont rue de Paris […] Paris […] St Ours","De la ferme à Paris, puis en Auvergne.",[_v(660,990,940,1140)]),
  ('police','epoux','Son métier',"Sergent de ville à Joinville du 1er Novembre 1901 au 15 Avril 1909","La police le dispense des périodes militaires.",[_v(150,1262,590,1328)])],
 ["{ne|Né le […] novembre 1867 à Domptin, domestique, fils de Firmin Théodore et de Françoise Félicité Zoé Lepreux}.",
  "{signalement|Cheveux et sourcils châtains, yeux bleus, front ordinaire, visage ovale, taille 1 m 82}.",
  "{service|Incorporé au 17e régiment d’artillerie, canonnier-conducteur, envoyé en congé en septembre 1891, certificat de bonne conduite}.",
  "{adresses|1891, Paris, rue de Plaisance ; 1892, Joinville-le-Pont, rue de Paris ; 1894, Paris, rue des Amandiers ; 1909, Saint-Ours}. {police|Sergent de ville à Joinville du 1er novembre 1901 au 15 avril 1909}."],
 apports=[['Lu',"Sa taille, 1,82 m, et ses adresses."]])

import pages_volle  # papiers Volle annotés (fichier à part)
import pages_desjardins  # les enfants de Théophile (fichier à part)
import pages_velay  # papiers Velay annotés (fichier à part)
import pages_famille  # papiers de famille d’Auguste Velay
import pages_famille  # papiers de famille d’Auguste Velay
import pages_actes29  # actes reçus des mairies le 29/12
import pages_auvity  # papiers Auvity annotés (fichier à part)

# ---------- Les Bourniche, de Pavant à La Chapelle-sur-Chézy (28/12/2026)
BOU=SI+'naissance-francois-constant-bourniche-1793-1.jpg'
page('bourniche-1793','naissance-francois-constant-bourniche-1793',BOU,"Pavant, 1793 : la naissance de François Constant",[340,160,1010,720],
 "La République a deux ans et compte avec son nouveau calendrier. Le père vient déclarer son fils le jour même.",
 [('date','lieu','La date',"Tridi le vingt trois frimaire de l'an second, treize décembre mil sept cent quatre vingt treize","L'acte donne les deux calendriers.",[b(355,192,1000,180,13),b(352,212,1000,202,12)]),
  ('pere','parent','Le père',"Louis François Bourniche, cultivateur en cette commune","Il signe à la fin de l'acte.",[b(590,283,1002,272,13),[530,685,642,722]]),
  ('temoins','temoin','Les deux femmes témoins',"Marie Jeanne Péricart, femme de Blaise Hubier, âgée de soixante six ans, et Thérèse Hubier, femme de Nicolas Pilard, âgée de trente deux ans","L'acte ne dit pas leur lien avec l'enfant. Ce sont très probablement sa grand-mère et sa tante maternelles.",[b(625,312,1000,305,13),b(352,338,1000,328,13),b(352,362,760,355,13)]),
  ('mere','parent','La mère',"Catherine Constance Hubier sa femme","",[b(640,477,1000,470,13),b(362,505,600,500,13)]),
  ('enfant','epoux',"L'enfant","les prénoms de François Constant","",[b(362,532,665,527,13)])],
 ["{date|Cejourd'hui tridi le vingt trois frimaire de l'an second de la république française une et indivisible, et treize décembre mil sept cent quatre vingt treize (vieux style)}, à cinq heures du soir, a été apporté au lieu public servant aux séances de la commune de Pavant un enfant qui nous a été présenté par {pere|Louis François Bourniche, cultivateur en cette commune}, assisté de {temoins|Marie Jeanne Péricart femme de Blaise Hubier âgée de soixante six ans et de Thérèse Hubier femme de Nicolas Pilard âgée de trente deux ans}, tous deux vignerons en cette commune, témoins.",
  "[…] nous a dit que cet enfant est un garçon né aujourd'hui à neuf heures du matin, qu'il en est le père et {mere|Catherine Constance Hubier sa femme} la mère, auquel enfant lesdits témoins ont imposé {enfant|les prénoms de François Constant} […]"],
 cote='Archives départementales de l’Aisne, Pavant, registre 1780-an XI',mots=[['Tridi',"Le troisième jour de la décade républicaine."],['Frimaire',"Le mois des frimas, de la fin novembre à la fin décembre."]],
 apports=[['Lu',"La date, les parents et les deux témoins."],['Très probable',"Que les témoins soient la grand-mère et la tante de l'enfant."]])

page('bourniche-garde','registre-garde-francois-constant-bourniche',SI+'registre-garde-francois-constant-bourniche-1.jpg',"1813 : un voltigeur de la Garde impériale",[80,1600,1970,2045],
 "En novembre 1813, l'armée de Napoléon manque d'hommes. Des conscrits de vingt ans entrent dans la Garde. Le registre donne tout le visage de celui-ci.",
 [('nom','epoux','Le soldat',"N° 1354, Bourniche, prénoms : Louis Constance","Le registre écrit « Louis Constance » ; la date, le lieu et les parents sont ceux de François Constant.",[[112,1618,690,1668],[90,1668,560,1702]]),
  ('parents','parent','Ses parents',"fils de Louis François et de Catherine Constance Hubier","",[[90,1702,695,1737]]),
  ('ne','lieu','Né',"né le 13 Xbre 1793 à Pavant","Xbre veut dire décembre.",[[90,1737,500,1775]]),
  ('corps','temoin','Son signalement',"1 m 73, visage ovale, front bas, yeux gris, nez pointu, bouche moyenne, menton rond, cheveux et sourcils châtains","Les marques particulières sont notées « P. V. », peut-être des traces de petite vérole.",[[90,1845,540,2030]]),
  ('entree','lieu',"L'entrée dans la Garde","Entré le 18 9bre 1813, conscrit de l'an 1813 du département de l'Aisne, profession de cultivateur","9bre veut dire novembre.",[[560,1618,1005,1668],[560,1668,1005,1702],[560,1765,860,1805]]),
  ('grade','parent','Son corps',"Voltigeur, 2e bataillon, 2e compagnie","Les voltigeurs sont des soldats d'infanterie légère, placés en avant.",[[1185,1618,1400,1662],[1415,1618,1530,1662]]),
  ('sortie','temoin','La fin',"Passé au 28e de ligne le 6 juillet 1814","Après la première abdication de Napoléon, la Garde est réorganisée.",[[1690,1655,1940,1770]])],
 ["{nom|N° 1354. Bourniche. Prénoms : Louis Constance}. {parents|Fils de Louis François et de Catherine Constance Hubier}, {ne|né le 13 Xbre 1793 à Pavant}, arrondissement de Charly, département de l'Aisne.",
  "{corps|Taille d'un mètre 73 centimètres, visage ovale, front bas, yeux gris, nez pointu, bouche moyenne, menton rond, cheveux et sourcils châtains. Marques particulières : P. V.}",
  "{entree|Entré le 18 9bre 1813, conscrit de l'an 1813 du département de l'Aisne ; profession de cultivateur}. {grade|Voltigeur, 2e bataillon, 2e compagnie}. {sortie|Passé au 28e de ligne le 6 juillet 1814.}"],
 cote='Service historique de la Défense, GR 20 YC 93 (© Ministère des armées)',
 apports=[['Lu',"Son signalement, son entrée dans la Garde et son passage au 28e de ligne."],['Inconnu',"Les batailles où il a été : le registre n'en note aucune."]])

_m,p1,p2=montage('Bourniche-deces-1802-montage.jpg',[(SI+'deces-francois-bourniche-1802-1.jpg',(1080,825,1710,1115)),(SI+'deces-francois-bourniche-1802-2.jpg',(380,225,985,425))])
page('bourniche-1802','deces-francois-bourniche-1802',_m,"1802 : François Bourniche, né à Dhuisy",[0,0,630,504],
 "Un formulaire imprimé, rempli à la main. La fin de l'acte est sur la page suivante : les deux morceaux sont mis bout à bout.",
 [('defunt','epoux','Le défunt',"François Bourniche, cultivateur, âgé de soixante dix six ans","",[p1(1110,900,1560,900,18),p1(1095,1002,1700,998,14)]),
  ('dhuisy','lieu','Où il est né',"né à Dhuisy, département de Seine et Marne","Dhuisy est aussi le village d'une branche des Lepreux, les ancêtres de Camille. C'est une coïncidence de lieu, pas un lien de famille.",[p1(1090,1030,1665,1026,14)]),
  ('femme','parent','Sa femme',"marié avec Catherine Leredde, survivante","",[p1(1100,1053,1690,1049,13),p1(995,1072,1110,1071,12)]),
  ('parents','parent','Ses parents',"fils de François Bourniche et de Félicité Sénicourt ses père et mère","Ils sont nés au tout début du XVIIIe siècle, ou avant.",[p1(1110,1076,1690,1072,13),p1(1090,1100,1400,1100,12)]),
  ('fils','temoin','Son fils le déclare',"Louis François Bourniche, cultivateur à Pavant, âgé de quarante six ans, qui a dit être fils du défunt","",[p2(385,243,975,240,12),p2(385,285,975,281,13),p2(385,265,975,261,11)]),
  ('beaufils','temoin','Et un beau-fils',"Pierre Vincent Legros, bourgeois à Torcy, âgé de quarante trois ans","Lecture probable du nom. François avait donc aussi une fille.",[p2(385,305,975,303,12),p2(385,347,900,345,12),p2(385,325,975,323,11)])],
 ["{defunt|Acte de décès de François Bourniche, décédé le vingt trois à sept heures du soir, profession de cultivateur, âgé de soixante dix six ans}, {dhuisy|né à Dhuisy, département de Seine et Marne}, demeurant en cette commune, {femme|marié avec Catherine Leredde, survivante}, {parents|fils de François Bourniche et de Félicité Sénicourt ses père et mère}.",
  "Sur la déclaration à moi faite par le citoyen {fils|Louis François Bourniche, demeurant à Pavant, profession de cultivateur, âgé de quarante six ans, qui a dit être fils du défunt}, et par le citoyen {beaufils|Pierre Vincent Legros, demeurant à Torcy, profession de bourgeois, âgé de quarante trois ans, qui a dit être beau-fils du défunt}, et ont signé."],
 cote='Archives départementales de l’Aisne, Pavant, registre 1780-an XI',mots=[['Pluviôse an X',"Février 1802."],['Citoyen',"La formule de la Révolution."]],
 apports=[['Lu',"Le lieu de naissance, la femme, les parents et les déclarants."]])

_m,n1,n2=montage('Bourniche-naissance-1822-montage.jpg',[(SI+'naissance-louis-prosper-bourniche-1822-1.jpg',(360,965,1000,1300)),(SI+'naissance-louis-prosper-bourniche-1822-1.jpg',(1190,130,1830,525))])
page('bourniche-1822','naissance-louis-prosper-bourniche-1822',_m,"Nogent-l’Artaud, 1822 : la signature de François Constant",[0,0,640,744],
 "Neuf ans après la Garde, on le retrouve cultivateur et marié. L'acte commence sur une page et finit sur la suivante.",
 [('date','lieu','La date',"Du trois mai mil huit cent vingt deux","",[n1(395,988,925,984,14)]),
  ('enfant','epoux',"L'enfant","Louis Constant Prosper Bourniche","Il sera le grand-père de Marie Zélia Bourniche, la mère d'Henri Hardy.",[n1(380,1150,990,1140,18)]),
  ('pere','parent','Le père',"François Constant Bourniche, cultivateur","",[n1(810,1192,990,1190,15),n1(375,1230,860,1222,17)]),
  ('mere','parent','La mère',"Louise Augustine Adélaïde Fouquet, son épouse","Leur mariage n'est pas encore trouvé.",[n1(860,1228,990,1226,16),n1(375,1272,975,1262,18)]),
  ('signe','temoin','Sa signature',"Signature « Bourniche »","En bas à droite, avec un grand paraphe.",[n2(1565,480,1815,478,36)])],
 ["{date|Du trois mai mil huit cent vingt deux.} Pardevant moi Pierre Robert Béchard, adjoint au maire de la commune de Nogent l'Artaud, […] a été présenté {enfant|Louis Constant Prosper Bourniche}, né aujourd'hui à sept heures du matin, fils de sieur {pere|François Constant Bourniche, cultivateur}, et de {mere|Louise Augustine Adélaïde Fouquet, son épouse}, demeurant en cette commune.",
  "[…] {signe|Bourniche} (signature)."],
 cote='Archives départementales de l’Aisne, Nogent-l’Artaud, naissances de 1822',
 apports=[['Lu',"La date, les parents et la signature du père."],['Très probable',"Que ce père soit le voltigeur né à Pavant : même double prénom, âge qui concorde, communes voisines."]])

page('legrand-1848','mariage-legrand-mangeot-1848',SI+'mariage-legrand-mangeot-1848-1.jpg',"1848 : une mariée de dix-sept ans",[1085,140,1720,1010],
 "À La Chapelle-sur-Chézy, un manouvrier épouse une jeune fille venue de la Marne. Leur fille Félicie sera la mère de Marie Zélia Bourniche.",
 [('mari','epoux','Le marié',"Vincent Joseph Legrand, manouvrier, né en cette commune le 23 janvier 1826","",[[1110,160,1695,225],[1110,230,1695,300]]),
  ('pm','parent','Ses parents',"Pierre Antoine Legrand, manouvrier, et Rosalie Joséphine Couvry","",[[1105,305,1695,475]]),
  ('mariee','epoux','La mariée',"Louise Rosalie Eulalie Mangeot, âgée de dix sept ans et un mois, née à Gionges le 24 mars 1831","Gionges est dans la Marne, près d'Avize.",[[1095,525,1695,700]]),
  ('pf','parent','Ses parents',"Louis Maurice Mangeot, manouvrier, et Augustine Rosalie Richon","Le père est né dans la Meuse, à Boinville, d'après son acte de décès.",[[1095,715,1695,910]])],
 ["Ont comparu {mari|Vincent Joseph Legrand, profession de manouvrier, âgé de vingt deux ans trois mois, né en cette commune le vingt trois janvier mil huit cent vingt six}, fils mineur de {pm|Pierre Antoine Legrand, âgé de cinquante et un ans, manouvrier, et de Rosalie Joséphine Couvry, âgée de cinquante trois ans}, ses père et mère ici présents et consentants, d'une part.",
  "Et demoiselle {mariee|Louise Rosalie Eulalie Mangeot, sans profession, âgée de dix sept ans et un mois, née à Gionges, canton d'Avize, arrondissement d'Épernay, département de la Marne, le vingt quatre mars mil huit cent trente et un}, fille mineure de {pf|Louis Maurice Mangeot, manouvrier, et de Augustine Rosalie Richon, âgée de quarante cinq ans} […]"],
 cote='Archives départementales de l’Aisne, La Chapelle-sur-Chézy, mariages de 1848, n° 12',
 apports=[['Lu',"Les époux, leurs âges et leurs parents."],['Lecture incertaine',"Le nom Richon."]])

_m,q1,q2=montage('Bourniche-mariage-1872-montage.jpg',[(SI+'mariage-bourniche-legrand-1872-2.jpg',(395,160,995,710)),(SI+'mariage-bourniche-legrand-1872-2.jpg',(1135,630,1705,885))])
page('bourniche-1872','mariage-bourniche-legrand-1872',_m,"1872 : un mariage et un fils reconnu",[0,0,600,819],
 "Deux morceaux d'une double page : les deux familles en haut, la reconnaissance de leur fils en bas.",
 [('pere','parent','Le père du marié',"Louis Prosper Constant Bourniche, âgé de quarante neuf ans, propriétaire","Il n'est pas là : il a donné son accord devant un notaire de Chézy-sur-Marne, deux jours avant.",[q1(400,200,990,192,14),q1(400,235,990,228,14),q1(400,295,990,288,13),q1(400,325,900,320,13)]),
  ('mere','parent','La mère du marié',"feue Marie Louise Joséphine Masson, décédée à Essômes le 8 octobre 1854","",[q1(400,360,990,352,14),q1(400,395,990,388,14)]),
  ('mariee','epoux','La mariée',"Félicie Eulalie Legrand, âgée de vingt trois ans, née à La Chapelle-sur-Chézy","",[q1(430,497,990,488,14),q1(400,528,990,520,14),q1(400,560,900,555,14)]),
  ('beaux','parent','Les parents de la mariée',"Vincent Joseph Legrand, aubergiste, et Louise Rosalie Eulalie Mangeot, ménagère","",[q1(400,628,990,615,14),q1(400,660,990,648,14),q1(400,690,850,682,14)]),
  ('enfant','epoux','Leur fils',"Bourniche Edmond Ernest Émile, inscrit le douze juillet mil huit cent soixante onze","Le mariage le rend légitime. Il sera dragon, puis mobilisé de 1914 à 1918.",[q2(1150,660,1700,655,14),q2(1150,722,1690,716,14),q2(1150,748,1700,742,14),q2(1150,780,1640,774,14)])],
 ["[…] {pere|fils majeur de Louis Prosper Constant Bourniche, âgé de quarante neuf ans, propriétaire, domicilié aussi à Essômes, consentant ainsi qu'il résulte de sa procuration passée devant M. Cavalier de Mocomble, notaire à Chézy-sur-Marne, le seize mars présent mois}, et de {mere|défunte Marie Louise Joséphine Masson, décédée à Essômes le huit octobre mil huit cent cinquante quatre} […]",
  "Et demoiselle {mariee|Félicie Eulalie Legrand, sans profession, âgée de vingt trois ans, née à La Chapelle sur Chézy}, fille majeure de {beaux|Vincent Joseph Legrand, âgé de quarante six ans, aubergiste, et de Louise Rosalie Eulalie Mangeot, âgée de quarante ans, ménagère} […]",
  "Lesdits contractants nous ont déclaré qu'antérieurement à leur présent mariage, il est issu d'eux un enfant du sexe masculin qui a été inscrit le douze juillet mil huit cent soixante onze sur les registres de cette commune sous les nom et prénoms de {enfant|Bourniche Edmond Ernest Émile}, […] qu'ils reconnaissent cet enfant comme leur fils."],
 cote='Archives départementales de l’Aisne, La Chapelle-sur-Chézy, mariages de 1872, n° 3',
 apports=[['Lu',"Les parents, la procuration et la reconnaissance d'Edmond."],['À chercher',"La procuration chez le notaire de Chézy."]])

# ---------- Hardy : la fratrie de Louis Prosper Bourniche (28/12/2026)
page('bourniche-gabrielle-1823','naissance-gabrielle-bourniche-1823',SI+'naissance-gabrielle-bourniche-1823-1.jpg',"1823 : une sœur, à Nogent",[190,415,1000,990],
 "Un an et demi après Louis Prosper, François Constant déclare une fille.",
 [('enfant','epoux','L’enfant',"Gabriel Stéphanie Bourniche, née aujourd’hui à neuf heures du matin","Le secrétaire écrit « Gabriel » sans le e.",[[380,538,995,590]]),
  ('parents','parent','Les parents',"François Constant Bourniche, cultivateur, et Louise Augustine Adélaïde Fouquet","",[[370,592,998,655]]),
  ('signe','temoin','La signature',"C. Bourniche","Le père sait signer.",[[760,860,995,925]])],
 ["[…] a été présentée {enfant|Gabriel Stéphanie Bourniche, née aujourd’hui à neuf heures du matin}, fille de {parents|François Constant Bourniche, cultivateur, et de Louise Augustine Adélaïde Fouquet, son épouse}, demeurant en cette commune. […] {signe|C. Bourniche} (signature)."],
 cote='Archives départementales de l’Aisne, Nogent-l’Artaud, naissances de 1823',
 apports=[['Lu',"La date et les parents."]])

_m,q1,q2=montage('Bourniche-naissance-1836-montage.jpg',[(SI+'naissance-marie-emile-bourniche-1836-1.jpg',(230,1050,1005,1300)),(SI+'naissance-marie-emile-bourniche-1836-1.jpg',(1150,150,1710,620))])
page('bourniche-1836','naissance-marie-emile-bourniche-1836',_m,"1836 : Marie Émile, le dernier enfant trouvé",[0,0,775,734],
 "L’acte est coupé en deux : le début au bas d’une page, la suite en haut de la suivante.",
 [('pere','parent','Le père',"François Constant Bourniche, âgé de quarante deux ans, cultivateur","L’âge concorde avec une naissance en décembre 1793.",[q1(400,1239,1000,1244,18),q1(400,1279,1000,1284,18)]),
  ('mere','parent','La mère',"Louise Augustine Adélaïde Fouquet, âgée de trente six ans","Elle est donc née vers 1800.",[q2(1160,252,1695,258,18)]),
  ('enfant','epoux','L’enfant',"Marie Émile","Un prénom double, donné ici à un garçon.",[q2(1160,340,1360,343,18)]),
  ('signe','temoin','La signature',"C. Bourniche","",[q2(1175,582,1420,587,28)])],
 ["[…] est comparu {pere|François Constant Bourniche, âgé de quarante deux ans, cultivateur}, demeurant en cette commune, lequel nous a présenté un enfant du sexe masculin né aujourd’hui à trois heures après midi, de lui déclarant et de {mere|Louise Augustine Adélaïde Fouquet, âgée de trente six ans}, son épouse, auquel enfant il a été donné les prénoms de {enfant|Marie Émile}. […] {signe|C. Bourniche} (signature)."],
 cote='Archives départementales de l’Aisne, Nogent-l’Artaud, naissances de 1836, n° 21',
 apports=[['Lu',"La date, les parents et leurs âges."]])

_m,q1,q2=montage('Bourniche-mariage-1858-montage.jpg',[(SI+'mariage-marie-emile-bourniche-1858-1.jpg',(1015,415,1810,1180)),(SI+'mariage-marie-emile-bourniche-1858-2.jpg',(505,420,1005,815))])
page('bourniche-1858','mariage-marie-emile-bourniche-1858',_m,"1858 : épouser la veuve de son frère",[0,0,795,1174],
 "Marie Émile Bourniche épouse Eulalie Bélin, veuve de son frère François Auguste Amand. La loi l’interdisait : il a fallu l’autorisation de l’Empereur.",
 [('mari','epoux','Le marié',"Marie Émile Bourniche, cultivateur, âgé de vingt deux ans, né à Nogent-l’Artaud","Il habite chez ses parents, à La Bisgauderie, commune de Montfaucon.",[q1(1178,538,1800,540,11),q1(1178,560,1800,562,11)]),
  ('parents','parent','Ses parents',"François Constant Bourniche, soixante quatre ans, et Louise Augustine Adélaïde Fouquet, cinquante huit ans","Tous les deux sont là.",[q1(1178,627,1800,631,11),q1(1178,650,1800,654,11),q1(1178,672,1800,676,11)]),
  ('mariee','epoux','La mariée',"Eulalie Anastasie Bélin, âgée de dix neuf ans huit mois, née à Essises","",[q1(1178,694,1800,698,11),q1(1178,716,1800,720,11),q1(1178,737,1800,741,11)]),
  ('veuve','temoin','Veuve à dix-sept ans',"Veuve en premières noces de François Auguste Amand Bourniche, mort le seize juin 1856","C’est le frère du marié.",[q1(1178,780,1800,784,11),q1(1178,803,1800,807,11),q1(1178,826,1800,830,11)]),
  ('dispense','parent','L’autorisation',"Ordonnance impériale de Sa Majesté Napoléon III, le 24 février 1858","Le Code Napoléon interdisait le mariage entre beau-frère et belle-sœur (article 162). Depuis 1832, le chef de l’État pouvait lever cet interdit.",[q1(1178,946,1800,950,11),q1(1178,966,1800,970,11),q1(1178,987,1800,991,11),q1(1178,1009,1800,1013,11),q1(1178,1074,1800,1076,11),q1(1178,1103,1800,1105,11)]),
  ('freres','temoin','Les frères témoins',"Louis Constant Prosper, ferme de Nouette à Essômes ; Frédéric Prosper, à Montfaucon","Louis Prosper est le grand-père de Marie Zélia.",[q2(510,452,1000,452,20),q2(510,474,1000,474,20),q2(510,495,1000,495,20),q2(510,516,1000,516,20),q2(510,537,1000,537,20)]),
  ('signe','temoin','La signature de la mère',"Adélaïde Fouquet","Elle signe de sa main.",[q2(510,782,760,782,30)])],
 ["Ont comparu {mari|Marie Émile Bourniche, cultivateur, âgé de vingt deux ans et vingt jours, né en la commune de Nogent-l’Artaud}, […] domicilié avec ses père et mère à la Bisgauderie, commune de Montfaucon, fils de {parents|François Constant Bourniche, âgé de soixante quatre ans, et de Louise Augustine Adélaïde Fouquet, son épouse, âgée de cinquante huit ans}, cultivateurs, ici présents et consentants […]",
  "Et de {mariee|Eulalie Anastasie Bélin, sans profession, âgée de dix neuf ans huit mois et vingt quatre jours, née le dix huit juillet 1838}, […] {veuve|veuve en premières noces de François Auguste Amand Bourniche, de son vivant manouvrier, décédé le seize juin 1856} […]",
  "Les dits futurs époux sont {dispense|autorisés à contracter mariage par ordonnance impériale, rendue par Sa Majesté Napoléon trois, Empereur des Français, le vingt quatrième jour du mois de février 1858, […] levant la prohibition portée par l’article cent soixante deux du code Napoléon}.",
  "[…] en présence de {freres|Louis Constant Prosper Bourniche, âgé de trente cinq ans, cultivateur à la ferme de Nouette, commune d’Essômes, frère germain de l’époux ; Frédéric Prosper Bourniche, âgé de trente deux ans, cultivateur […] à Montfaucon, aussi frère germain de l’époux} […] {signe|Adélaïde Fouquet} (signature)."],
 cote='Archives départementales de l’Aisne, Essises, mariages de 1858, n° 8',
 apports=[['Lu',"Les époux, leurs parents, la dispense et les témoins."],['Lecture incertaine',"Le nom de la ferme de Frédéric."],['À chercher',"L’ordonnance de dispense aux Archives nationales."]])

_m,q1,q2=montage('Bourniche-deces-1871-montage.jpg',[(SI+'deces-louise-augustine-adelaide-fouquet-1871-1.jpg',(205,765,985,1095)),(SI+'deces-louise-augustine-adelaide-fouquet-1871-1.jpg',(1000,160,1780,765))])
page('bourniche-1871','deces-louise-augustine-adelaide-fouquet-1871',_m,"1871 : Adélaïde meurt à la Nouette",[0,0,780,949],
 "Le début de l’acte est au bas d’une page, la suite en haut de la suivante : les voici bout à bout. C’est son fils aîné qui déclare sa mort.",
 [('fils','parent','Son fils',"Bourniche Louis Constant Prosper, âgé de quarante-neuf ans, cultivateur à la ferme de la Nouette","Elle vivait chez lui.",[q2(1255,197,1695,197,17),q2(1255,227,1690,227,17)]),
  ('morte','epoux','La défunte',"Louise Augustine Adélaïde Fouquet, âgée de soixante et onze ans, rentière","",[q2(1250,343,1690,343,17),q2(1250,373,1690,373,17)]),
  ('nee','epoux','Sa naissance',"née à Connigis le vingt sept mars mil huit cent","L’acte de naissance lui-même n’a pas été retrouvé.",[q2(1250,402,1690,402,17),q2(1250,432,1500,432,17)]),
  ('parents','parent','Ses parents',"Fille de feu Pierre Prosper Fouquet et de défunte Marie Louise Jaunneau","Une génération de plus. Le nom de la mère est lu Jaunneau.",[q2(1500,432,1690,432,17),q2(1250,462,1690,462,17),q2(1250,492,1420,492,17)]),
  ('mari','epoux','Son mari',"Veuve de François Constant Bourniche","Il est donc mort avant elle. Son acte de décès n’est pas trouvé.",[q2(1425,492,1690,492,17),q2(1250,521,1370,521,17)])],
 ["Ont comparu {fils|Bourniche Louis Constant Prosper, âgé de quarante-neuf ans, cultivateur à la ferme de la Nouette, commune d’Essômes}, et Servoise Louis, âgé de quarante-cinq ans, instituteur,",
  "lesquels nous ont déclaré que dame {morte|Louise Augustine Adélaïde Fouquet, âgée de soixante et onze ans, rentière}, demeurant en la susdite ferme de la Nouette, {nee|née à Connigis le vingt sept mars mil huit cent}, {parents|fille de feu Pierre Prosper Fouquet et de défunte Marie Louise Jaunneau}, {mari|veuve de François Constant Bourniche}, est décédée en sa demeure hier à six heures du soir."],
 cote='Archives départementales de l’Aisne, Essômes-sur-Marne, décès de 1871, n° 80',
 apports=[['Lu',"Sa date et son lieu de naissance, ses parents, la date de sa mort."],['Lecture incertaine',"Le nom Jaunneau."],['Déduit',"François Constant est mort entre avril 1858 et octobre 1871."]])
page('bourniche-1875-stelle','deces-marie-stelle-bourniche-1875',SI+'deces-marie-stelle-bourniche-1875-1.jpg',"Septembre 1875 : Marie Stelle",[950,355,1690,1100],
 "Elle a dix-neuf ans. C’est son mari, Edmond Bourniche, qui déclare sa mort.",
 [('mari','parent','Son mari',"Edmond Bourniche, âgé de vingt cinq ans, cultivateur","Il est aussi son cousin.",[[1150,598,1680,660]]),
  ('morte','epoux','La défunte',"Marie Stelle Bourniche, âgée de dix neuf ans dix mois, née à Essises le 29 octobre 1855","",[[1145,728,1680,860]]),
  ('parents','parent','Ses parents',"Défunt François Auguste Amand Bourniche et Eulalie Anastasie Bélin","La mère s’est remariée avec Marie Émile, frère du père.",[[1145,860,1680,925]])],
 ["Ont comparu {mari|Edmond Bourniche, âgé de vingt cinq ans, cultivateur}, et Édouard Rémy Bruneaux […], domiciliés à La Ville-Chamblon, lesquels nous ont déclaré que {morte|Marie Stelle Bourniche, âgée de dix neuf ans dix mois, sans profession, mariée au premier comparant, née à Essises le vingt neuf octobre 1855}, fille de {parents|défunt François Auguste Amand Bourniche et de Eulalie Anastasie Bélin}, est décédée en sa demeure […]"],
 cote='Archives départementales de l’Aisne, Montfaucon, décès de 1875, n° 12',
 apports=[['Lu',"Son âge, sa naissance et ses parents."],['Inconnu',"La cause de la mort."]])

_m,q1,q2=montage('Bourniche-deces-1875-montage.jpg',[(SI+'deces-zelie-marie-emile-bourniche-1875-1.jpg',(200,335,945,1100)),(SI+'deces-zelie-marie-emile-bourniche-1875-1.jpg',(955,275,1695,1090))])
page('bourniche-1875','deces-zelie-marie-emile-bourniche-1875',_m,"Octobre et novembre 1875 : la fille, puis le père",[0,0,745,1594],
 "En haut l’acte de Zélie, en bas celui de son père, seize jours plus tard. Le second est dressé par un autre frère, adjoint au maire.",
 [('zelie','epoux','La fille',"Zélie Adélaïde Bourniche, âgée de dix sept ans, née à Essises","Demi-sœur de Marie Stelle.",[q1(420,698,940,702,18),q1(420,732,940,736,18),q1(420,765,940,769,18),q1(420,800,940,806,18)]),
  ('adjoint','temoin','Le maire adjoint',"Éléonore Frédéric Prosper Bourniche, adjoint","Il dresse l’acte de décès de son propre frère.",[q2(1125,350,1690,356,20),q2(1125,382,1690,388,20)]),
  ('emile','epoux','Le père',"Marie Émile Bourniche, âgé de trente neuf ans, domestique, né à Nogent-l’Artaud","",[q2(1125,676,1690,682,18),q2(1125,708,1690,714,18)]),
  ('parents','parent','Ses parents, tous deux morts',"Feu François Constant Bourniche et défunte Louise Augustine Adélaïde Fouquet","C’est la preuve qu’ils sont morts avant novembre 1875.",[q2(1125,835,1690,842,18),q2(1125,867,1690,874,18)]),
  ('neveu','parent','Le déclarant',"Edmond Bourniche, neveu du défunt du côté paternel","",[q2(1125,1062,1690,1068,20)])],
 ["Ont comparu Edmond Bourniche […] et Édouard Rémy Bruneaux […], lesquels nous ont déclaré que {zelie|Zélie Adélaïde Bourniche, âgée de dix sept ans, sans profession, née à Essises, domiciliée à La Ville-Chamblon, fille de Marie Émile Bourniche} […] et d’Eulalie Anastasie Bélin, […] est décédée.",
  "[…] pardevant nous {adjoint|Éléonore Frédéric Prosper Bourniche, adjoint, remplissant en l’absence de Monsieur le Maire} les fonctions d’officier de l’état civil, […] ont déclaré que {emile|Marie Émile Bourniche, âgé de trente neuf ans, domestique, né à Nogent-l’Artaud}, marié à Eulalie Anastasie Bélin, fils de {parents|feu François Constant Bourniche et de défunte Louise Augustine Adélaïde Fouquet}, est décédé […] le premier déclarant {neveu|neveu du défunt du côté paternel}."],
 cote='Archives départementales de l’Aisne, Montfaucon, décès de 1875, n° 13 et 14',
 apports=[['Lu',"Les deux décès, les parents et le rôle de Frédéric."],['Inconnu',"La cause de ces morts."]])
import pages_rapinat  # papiers Rapinat annotés (fichier à part)
import pages_floquet  # papiers Floquet annotés (fichier à part)
import pages_beaujard  # papiers Beaujard annotés (fichier à part)
import pages_beaujard_free  # actes Beaujard photographiés par des particuliers, source citée
import pages_lepreux  # actes Lepreux du 30/12
import pages_relecture  # relecture du 01/01/2027
