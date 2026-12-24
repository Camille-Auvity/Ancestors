"""Carte du voyage d'Antoine Rapinat : fond Natural Earth simplifié, étapes de sa fiche militaire.
Les traits en mer sont dessinés à la main le long de la route habituelle : la fiche ne donne que les ports."""
import json
X=lambda lon:round((lon+22)*10,1)
Y=lambda lat:round((57-lat)*11.5,1)
W,H=1500,656
def terre(geojson):
    from shapely.geometry import shape,box
    from shapely.affinity import affine_transform
    o=[];c=box(-22,-.5,128,57)
    for f in json.load(open(geojson))['features']:
        g=shape(f['geometry']).buffer(0).intersection(c).simplify(.045)
        for p in getattr(g,'geoms',[g]):
            if p.geom_type=='Polygon' and p.area>.02:o.append('M'+'L'.join(f'{X(a):g} {Y(b):g}' for a,b in p.exterior.coords[:-1])+'Z')
    return ''.join(o)
def trait(l):return 'M'+'L'.join(f'{X(a)} {Y(b)}' for a,b in l)
def bo(a,b,c,d):return [X(a),Y(d),X(c),Y(b)]
def voyage(geojson):
    ATL=[(-.57,44.84),(-1.3,45.6),(-3,45.4),(-9.8,44),(-10.2,38),(-13,30),(-18,22),(-18.3,16),(-17.44,14.69)]
    AFR=[(-17.44,14.69),(-13.7,13.8),(-10.4,14.4),(-8,12.65),(-5.5,13.9),(-4.2,14.5),(-3,16.77)]
    ASIE=[(5.37,43.3),(6.5,41),(9.3,41.3),(12,38.7),(15.6,38.2),(18,36.6),(25,33.8),(32.35,31.3),(32.55,29.9),(35,26.5),(38.5,20.5),(41.5,15.5),(43.3,12.6),(46,12.1),(52,12.7),(60,11.5),(72,8),(79.5,5.7),(88,5.8),(95,6),(100,3.8),(103.8,1.1),(105.5,4),(109.5,10),(110,14),(109,18),(107.3,20.3),(106.68,20.86)]
    CHI=[(106.68,20.86),(107.8,20.9),(108,20.1),(110.3,20.15),(112,20.8),(115,22),(118.5,24),(121,27),(122.5,30.5),(121.47,31.23)]
    e=[('front','•','1914-1918, le front','Quatre blessures','Sarrebourg, Ypres, Aubérive, Ambleny. Quatre fois soigné, quatre fois renvoyé.','r0',bo(.5,47.6,9.5,51.6)),
     ('wiesbaden','1','1919-1922, le Rhin','Wiesbaden','L’armée française occupe la rive du Rhin après la victoire.','r0',bo(3,47.5,12,52)),
     ('bordeaux','2','7 octobre 1922','Bordeaux','Il embarque sur le « Tchad ».','r1',bo(-12,38,8,49)),
     ('dakar','3','16 octobre 1922','Dakar','Neuf jours de mer. Il rejoint les tirailleurs sénégalais.','r1',bo(-21,9,-5,21)),
     ('tombouctou','4','13 mai 1924','Tombouctou','Il signe un nouveau contrat aux portes du Sahara. Il est de retour à Bordeaux le 3 novembre.','r1',bo(-19,9,2,21)),
     ('marseille','5','2 septembre 1926','Marseille','Il embarque sur le « Latouche-Tréville ».','r2',bo(-3,37,15,47)),
     ('haiphong','6','14 octobre 1926','Haïphong','Six semaines de voyage, puis six mois au Tonkin.','r2',bo(98,13,116,26)),
     ('shanghai','7','16 avril 1927','Shanghai','Quinze mois sur place. Il est de retour à Marseille le 1er septembre 1928.','r2',bo(104,18,127,34)),
     ('pons','8','Novembre 1928','Pons','Il a 35 ans et prend sa retraite de soldat, en Charente-Maritime.','r0',bo(-6,42,7,49))]
    pt=lambda n,nom,lon,lat,ei,a='start',dy=0:dict(n=n,nom=nom,x=X(lon),y=Y(lat),e=ei,a=a,dy=dy)
    p=[pt('',n,b,a,'front',c,dy) for n,a,b,c,dy in[('Sarrebourg',48.73,7.05,'middle',24),('Ypres',50.85,2.88,'middle',-12),('Aubérive',49.2,4.42,'start',0),('Ambleny',49.38,3.18,'end',0)]]
    p+=[pt('1','Wiesbaden',8.24,50.08,'wiesbaden'),pt('8','Pons',-.55,45.58,'pons','end'),pt('2','Bordeaux',-.57,44.84,'bordeaux','middle',30),pt('5','Marseille',5.37,43.3,'marseille'),pt('3','Dakar',-17.44,14.69,'dakar','middle',30),pt('4','Tombouctou',-3,16.77,'tombouctou'),pt('6','Haïphong',106.68,20.86,'haiphong','end'),pt('7','Shanghai',121.47,31.23,'shanghai','end')]
    return dict(titre='Quinze ans de route',texte='Les dates et les ports sont ceux de sa fiche militaire. Le tracé entre deux ports est supposé : c’est la route habituelle des bateaux. Touchez une étape pour vous en approcher.',
      w=W,h=H,terre=terre(geojson),routes=[dict(c='r1',d=trait(ATL)),dict(c='r1',d=trait(AFR)),dict(c='r2',d=trait(ASIE)),dict(c='r2',d=trait(CHI))],points=p,
      etapes=[dict(id=a,n=n,t=t,q=q,x=x,c=c,b=b) for a,n,t,q,x,c,b in e])
