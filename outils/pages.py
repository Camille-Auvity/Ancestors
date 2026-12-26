"""Pages de registres des récits (cadastre, recensements, actes, fiches), lues et surlignées.
Même principe que pieces.py, qui importe ce fichier. La date, le lieu, la cote et le lien viennent de feuilles.py.
Zone : [x0,haut,x1,bas], ou b(x0,y0,x1,y1,h) pour une ligne penchée. Mesures en pixels de l'image, multipliées par k."""
import os,glob
from PIL import Image,ImageFilter
from feuilles import FEUILLES
from pieces import d,F
Image.MAX_IMAGE_PIXELS=None
FE={x[0]:x for x in FEUILLES};PAPIER={};SP=F+'site/pieces/';SI=F+'site/source/images/feuilles/'
RB=F+'rapinat/maison-le-batteix/';BM=F+'beaujard/maisons/registres/';FV=F+'fins-de-vie/';AU=F+'auvity/'
b=lambda x0,y0,x1,y1,h=20:(x0,y0,x1,y1,h)
def page(id,feuille,fichier,titre,cadre,resume,passages,lignes,k=1,qui='',date='',lieu='',mots=[],apports=[],aide='',cote=''):
    _,g,t,da,li,ks,no,co,vue,lien,n=FE[feuille];PAPIER.setdefault(feuille,id)      # le papier entier renvoie à la page expliquée
    d(id,fichier,titre,date or da,lieu or li or 'Châtelus-Malvaleix (Creuse)',qui or ks,cadre,resume,passages,lignes,(cote or co)+(f', vue {vue}' if vue else ''),lien,k,mots,apports,aide)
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
 [('louis','epoux','Le marié',"Louis Crouzet, militaire retraité","Il a 26 ans. On ne prend pas sa retraite à cet âge : il a peut-être été blessé. Son dossier reste à chercher.",[v(1070,215,1290,215,20),v(350,265,565,262,20)]),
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
