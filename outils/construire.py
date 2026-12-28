"""Construit ../source/actes/*.json, les images et la liste. Usage : python3 construire.py"""
import json,re,shutil,os
from PIL import Image
from floquet import A,MARIAGE
from beaujard import B
from rapinat import RA
from auvity import AU
from volle import VO
from velay import VE
from lepreux import LE
from desjardins import DJ
from epouses import EP
S='../source/';P='/mnt/project-files/floquet/'
def morceaux(t):
    return [({"p":m[0],"t":m[1]} if isinstance(m,tuple) else m) for m in
            [tuple(x[1:-1].split('|',1)) if x.startswith('{') else x for x in re.split(r'(\{[^}]*\})',t) if x]]
def contour(z,h):
    if isinstance(z[0],list): return z
    a,b,c,d=z;return [[a,b-h[0]],[c,d-h[0]],[c,d+h[1]],[a,b+h[1]]]
FAMILLES={"Floquet":(A,[["Jean","vers 1682"],["François","1736"],["Michel","1775"],["Jean","1813"],["Pierre","1841"],["Pierre","1868"],["Ernestine","1900"]],"La lignée, de Jean Floquet à Camille","Ernestine Floquet est l’arrière-grand-mère de Camille."),
 "Beaujard":(B,[["Martin","vers 1665"],["Jean","1700"],["René","1734"],["Étienne","vers 1755"],["Gabriel","1794"],["Antoine","1822"],["Silvain","1854"],["Jacques","1877"],["Justin","1900"]],"La lignée, de Martin Beaujard à Camille","Justin Beaujard est l’arrière-grand-père de Camille."),
 "Rapinat":(RA,[["Pierre","vivant en 1785"],["Léonard","vivant en 1792"],["Léonard","vers 1764"],["Pierre","1786"],["Silvestre","1826"],["Jean","1854"],["Yvonne","1906"]],"La lignée, de Pierre Rapinat à Camille","Yvonne Rapinat est l’arrière-grand-mère de Camille."),
 "Auvity":(AU,[["Gilbert","vers 1672"],["Pierre","vers 1710"],["Gilbert","1760, très probable"],["Denis","vers 1790"],["Gabriel","1827"],["Louis","1857"],["Victor","1893"]],"La lignée, de Gilbert Auvity à Camille","Victor Auvity est l’arrière-grand-père de Camille."),
 "Volle":(VO,[["Jacques","vivant en 1778"],["Pierre","vers 1778"],["André","vers 1808"],["André","1848"],["Marius","1875"],["Élise","1904"]],"La lignée, de Jacques Volle à Camille","Élise Volle est l’arrière-grand-mère de Camille."),
 "Velay":(VE,[["Louis","vivant en 1722"],["Claude","marié en 1738"],["Jacques","1745"],["Antoine","1780"],["Esprit","1801"],["Antoine Roch","1827"],["Jules","1869"],["Auguste","1898"]],"La lignée, de Louis Velay à Camille","Auguste Velay est l’arrière-grand-père de Camille."),
 "Lepreux":(LE,[["Antoine","mort avant 1750"],["Nicolas","1725"],["Pierre François","1763, très probable"],["Michel","vers 1793"],["Firmin","1830"],["Joseph","1856"],["Louis","1884"]],"La lignée, d’Antoine Lepreux à Camille","Louis Lepreux est l’arrière-arrière-grand-père de Camille, par son fils Maurice et sa petite-fille Monique."),
 "Desjardins":(DJ,[["Jean François","vivant en 1762"],["Jean-Baptiste","1739"],["Albert","1764"],["Jean-Baptiste","vers 1792"],["Jean-Baptiste","1813"],["Théophile","1844"],["Georges","1886"],["Yvette","1923"]],"La lignée, de Jean François Desjardins à Camille","Yvette Desjardins est l’arrière-grand-mère de Camille, par sa fille Monique.")}
# Lignée affichée sous les actes des familles des épouses (epouses.py), rangée par famille du mari
EPOUSES={"Auvity":("Denis Dagois","Catherine Dagois",[["Denis","vers 1722"],["Michel","1748"],["Charles","1791"],["Jean","1814"],["Catherine","1859"],["Victor","1893"]]),
 "Floquet":("Charles Geoffroy","Zélie Geoffroy",[["Charles","mort en 1807"],["Pierre","vers 1772"],["Charles","1814"],["Étienne","1844"],["Zélie","1873"],["Ernestine","1900"]]),
 "Beaujard":("Marien Jannot","Marie Honorine Jannot",[["Marien","parti avant 1804"],["Étienne","1800"],["Barthélemy","1835"],["Marie Honorine","1879"],["Justin","1900"]]),
 "Rapinat":("Silvain Guillot","Anne Guillot",[["Silvain","mort en 1801"],["Louis","1798"],["Pierre","1827"],["Anne","1859"],["Yvonne","1906"]]),
 "Volle":("Joachim Aimé","Julie Aimé",[["Joachim","mort avant 1807"],["Jean Pierre","vers 1785"],["Jean Pierre","vers 1812"],["Henri","1855"],["Julie","1878"],["Élise","1904"]]),
 "Velay":("Joseph Pourchy","Marie Joséphine Pourchy",[["Joseph","vivant en 1832"],["Pierre Michel","1805"],["Jean Auguste","1841"],["Marie Joséphine","1875"],["Auguste","1898"]]),
 "Lepreux":("François Lhermitte","Angèle Lhermitte",[["François","vers 1766"],["Victor Bonaventure","1807"],["Victor Émile","1838"],["Angèle","1886"]]),
 "Desjardins":("Martin Telle","Marie Philomène Telle",[["Martin","marié en 1736"],["François","1737"],["Pierre François","1781"],["Pierre François","1823"],["Marie Louise","1846, très probable"],["Marie Philomène","1887"],["Yvette","1923"]])}
def bande(img,pts,nom,marge=.28):
    X=[p[0] for p in pts];Y=[p[1] for p in pts];m=(max(Y)-min(Y))*marge
    b=img.crop((int(min(X)-m),int(min(Y)-m),int(max(X)+m),int(max(Y)+m)));r=150/b.height
    b.resize((int(b.width*r),150),3).save(S+f'images/noms/{nom}.jpg',quality=88)
os.makedirs(S+'images/noms',exist_ok=True)
liste=[]
for famille,a in [(n,a) for n,v in FAMILLES.items() for a in v[0]+EP.get(n,[])]:
    _,LIGNEE,TITRE,FIN=FAMILLES[famille]
    if a in EP.get(famille,[]):d,e,LIGNEE=EPOUSES[famille];TITRE=f'La lignée, de {d} à Camille'.replace('de A','d’A');FIN=f'{e} est l’arrière-arrière-grand-mère de Camille.'
    src=a.get('dossier',P)+a['fichier']+'.jpg';img=Image.open(src).convert('RGB');shutil.copy(src,S+f"images/{a['id']}.jpg")
    ids={p[0] for p in a['passages']}
    o={k:a[k] for k in('titre','date','lieu','cadre','resume','cles','mots','source','personne')}
    o.update(image=f"images/{a['id']}.jpg",largeur=img.width,hauteur=img.height,numeros=a.get('numeros',True),lien=a.get('lien',''),aide=a.get('aide',''),
      passages=[dict(id=i,type=t,nom=n,lu=l,note=c,zones=[{"p":contour(z,a['h'])} for z in zs]) for i,t,n,l,c,zs in a['passages']],
      lignes=[morceaux(l) for l in a['lignes']],signatures=morceaux(a.get('signatures') or ''),moderne=morceaux(a.get('moderne') or ''),
      apports=[dict(statut=s,texte=t) for s,t in a['apports']],lignee=LIGNEE,ligneeTitre=TITRE,ligneeFin=FIN)
    utilises={m['p'] for l in o['lignes']+[o['signatures'],o['moderne']] for m in l if isinstance(m,dict)}
    assert utilises<=ids,(a['id'],utilises-ids)
    if ids-utilises:print(a['id'],'jamais cités :',ids-utilises)
    json.dump(o,open(S+f"actes/{a['id']}.json",'w'),ensure_ascii=False,indent=1)
    z=[p for p in o['passages'] if p['id']==a['nomEcrit']][0]['zones'][a.get('strip',0)]['p'];bande(img,z,a['id'],a.get('marge',.28))
    liste.append(dict(famille=famille,id=a['id'],titre=a['titre'],date=a['date'],lieu=a['lieu'],annee=int(a['id'][-4:])))
f=S+'actes/floquet-blondet-1707.json';o=json.load(open(f));o['cles']=MARIAGE;o['personne']=0;o['ligneeTitre']=FAMILLES['Floquet'][2];o['lien']='';json.dump(o,open(f,'w'),ensure_ascii=False,indent=1)
bande(Image.open(S+o['image']).convert('RGB'),[[1860,684],[2260,689],[2260,763],[1860,758]],'floquet-blondet-1707')
liste.append(dict(famille='Floquet',id='floquet-blondet-1707',titre=o['titre'],date=o['date'],lieu=o['lieu'],annee=1707))
liste.sort(key=lambda x:(list(FAMILLES).index(x['famille']),x['annee']));json.dump(liste,open(S+'actes/liste.json','w'),ensure_ascii=False,indent=1);print(len(liste),'actes')
