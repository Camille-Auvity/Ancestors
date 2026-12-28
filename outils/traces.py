"""Signatures, tailles et voix de 1913 pour la page « Traces » : donnees/traces.json et images/signatures/.
Sources : voix-signatures-tailles/ (csv et page) et la feuille « Tailles » de data.py. À relancer après donnees.py."""
import csv,json,os,re,shutil,sys,unicodedata
ICI=os.path.dirname(os.path.abspath(__file__));R=ICI+'/../../';S=ICI+'/../source/';V=R+'voix-signatures-tailles/'
sys.path.insert(0,R+'excel/source')
import data
J=lambda f:json.load(open(S+f));A=[p for p in J('donnees/arbre.json')['p'] if not p.get('v')];ACT=J('actes/liste.json')
nu=lambda s:unicodedata.normalize('NFD',s.lower().replace('’',"'")).encode('ascii','ignore').decode()
ty=lambda s:re.sub(r' (?=[:;?!»])|(?<=«) ','\u00a0',s.replace("'",'’'))
lire=lambda f:list(csv.DictReader(open(V+f,encoding='utf-8-sig')))
PID={}
def qui(nom,naiss=None,parmi=None):
    """La personne du site qui porte ce nom ; s'arrête si le nom est ambigu."""
    n=nu(re.split(r'[,(]',nom)[0]).replace('-',' ').split();mots=lambda p:nu(p['n']).replace('-',' ').split()
    c=[p for p in A if (parmi is None or p['id'] in parmi) and n[-1] in mots(p)+[nu(p['f'])] and any(x in mots(p) for x in n[:-1])]
    if naiss:c=[p for p in c if p.get('a')==naiss]
    if len(c)>1:
        m=max(sum(x in nu(p['n']).replace('-',' ').split() for x in n) for p in c);c=[p for p in c if sum(x in nu(p['n']).replace('-',' ').split() for x in n)==m]
    return c
sg=[];os.makedirs(S+'images/signatures',exist_ok=True)
from PIL import Image
for r in lire('signatures.csv'):
    y=int(r['annee']);t=nu(r['acte']);ac=[a for a in ACT if a['annee']==y];nm=lambda a:sum(w in t for w in re.findall(r'\w{4,}',nu(a['titre'])));a=max(ac,key=nm) if ac else None
    c=qui(r['ancetre'],None,set(a['p']) if a else None) or qui(r['ancetre'])
    b=re.search(r'né\w* (?:en|vers) (\d{4})',r['ancetre'])
    if b:c=[p for p in c if p.get('a')==int(b[1])] or c
    c=[p for p in c if (p.get('a') or 0)<y and (p.get('z') or 9999)>=y] or c
    if y==1909 and r['ancetre']=='Marie Philomène Telle':c=[p for p in c if p['id']=='marie-philomene-telle-1887']      # la mariée, pas sa mère
    if len(c)!=1:print('à préciser :',r['annee'],r['ancetre'],[p['id'] for p in c],a and a['id'])
    w,h=Image.open(V+'signatures/'+r['fichier']).size;shutil.copy(V+'signatures/'+r['fichier'],S+'images/signatures/')
    sg.append(dict(a=y,n=ty(r['ancetre']),e=r['ecrit'],k=c[0]['id'] if c else '',f=c[0]['f'] if c else r['branche'],no=ty(r['note']),im=r['fichier'],w=w,h=h,ac=a['id'] if a else '',t=ty(r['acte']),d=r['date'],l=r['lieu'],s=ty(r['source']),li=r['lien']))
# Les Hardy : signatures lues sur leurs pages entières (feuilles), car elles n'ont pas de version annotée.
# feuille | page | cadre en pixels de l'image | année | nom | écrit | personne | note
HARDY=[('mariage-hardy-mauclere-1773-01-11-nogent-l-artaud',2,(590,270,885,322),1773,'Louis Mauclère, maréchal','Louis Mauclere','louis-mauclere',''),
 ('mariage-hardy-mauclere-1773-01-11-nogent-l-artaud',2,(165,512,590,566),1773,'Marie Catherine Mauclère','Marie Catherine Mauclerc','marie-mauclere-1753','Son mari et ses beaux-parents ne savent pas signer.'),
 ('mariage-hardy-garnier-1812-09-30-nogent-l-artaud',2,(430,448,800,548),1812,'Louis Germain Hardy','Germain hardy','louis-hardy-1791',''),
 ('mariage-hardy-garnier-1812-09-30-nogent-l-artaud',2,(425,540,915,606),1812,'Victoire Léocade Garnier','Victoire Léocade Garnier','victoire-garnier-1789',''),
 ('naissance-hardy-i-ernest',1,(800,866,910,916),1864,'Jean-Baptiste Hardy, berger','hardy','jean-baptiste-hardy-1826',''),
 ('mariage-hardy-michiel',2,(400,652,500,716),1917,'Henri Louis Hardy','Hardy','henri-hardy-1893',''),
 ('mariage-hardy-michiel',2,(505,655,757,708),1917,'Ernestine Michiel','Ernestine Michiel','ernestine-michiel-1891',''),
 ('mariage-hardy-michiel',2,(785,640,993,718),1917,'Émile Ernest Hardy, garde champêtre','E Hardy','emile-hardy-1864',''),
 ('mariage-hardy-michiel',2,(405,738,770,794),1917,'Marie Zélia Bourniche','Zélia Bourniche','marie-bourniche-1873','')]
FEU={x['id']:x for x in J('donnees/feuilles.json')}
for i,pg,cadre,y,n,e,k,no in HARDY:
    im=Image.open(S+f'images/feuilles/{i}-{pg}.jpg').convert('L').crop(cadre);w,h=round(im.width*200/im.height),200
    fi=f'{y}_{k}.jpg';im.resize((w,h),Image.LANCZOS).save(S+'images/signatures/'+fi,quality=88);x=FEU[i]
    sg.append(dict(a=y,n=ty(n),e=e,k=k,f='Hardy',no=ty(no),im=fi,w=w,h=h,ac='',fe=i,t=x['t'],d=x.get('d') or '',l=x.get('l') or '',s='',li=''))
sg.sort(key=lambda s:s['a'])
T={r['id']:r for r in lire('tailles.csv')};tl=[]
SUP={'P053':('Maurice Charles Volle',1915),'P609':('François Cotineau',1840),'P528':('Jean Rapinat',1858),'P530':('Pierre Rapinat',1862),'P514':('Jean Gabriel Danton',1874),'P563':('Charles Geoffroy',1878),
 'P584':('Henri Victor Aimé',1881),'P601':('Auguste Dagois',1882),'P594':('Pierre Auguste Pourchy',1869),'P596':('Félix Émile Lhermitte',1866),'P296':('Émile Ernest Hardy',1864),'P568':('François Telle',1851),'P361':('Pierre François Telle',1823),'P571':('Gilbert Dagois',1840),'P575':('Jean Dagois',1849),'P294':('Pierre Michiel',1863),'P307':('Sosthène Hardy',1853),'P302':('Louis Constant Bourniche',1847),'P832':('Edmond Bourniche',1871),'P833':('Gustave Bourniche',1880),'P827':('François Constant Bourniche',1793),'P100':('Aymé Volle',1888),'P553':('André Marius Volle',1899),'P827':('François Constant Bourniche',1793)}
FE={os.path.basename(x['f']) if 'f' in x else x['id']:x for x in J('donnees/feuilles.json')}
for l in data.TA.strip().split('\n'):
    i,cm,ch,yx,ins,no,fi,co,vu,li=(l.split('|')+['']*10)[:10]
    if i=='P520':continue      # Ernest Michiel : sa fiche porte une affaire qu'on ne publie pas
    n,b=(T[i]['nom'],int(T[i]['naissance'])) if i in T else SUP[i]
    c=qui(n,b)
    if len(c)!=1:print('à préciser :',i,n,b,[p['id'] for p in c]);continue
    p=c[0];tl.append(dict(k=p['id'],n=p['n'],f=p['f'],a=b,cm=int(float(cm)),ch=ch,yx=yx,ins=ins,d=1 if p.get('so') else 0,no=ty(re.sub(r'\s*Page pas encore[^.]*\.','',no)),s=ty(co)+(f', vue {vu}' if vu else ''),li=li))
src=open(V+'source/page.py').read();G='https://gallica.bnf.fr/ark:/12148/'
six=eval(re.search(r'^P=(\[.*?^\(.*?\)\])',src,re.S|re.M)[1]);svg=re.search(r'<svg.*?</svg>',open(V+'index.html').read(),re.S)[0]
vo=[dict(l=r['lieu'],n=r['disque'],c=ty(r['contenu']),i=ty(r['interpretes']),h=r['lien']) for r in lire('voix-berry-1913.csv')]
json.dump(dict(sg=sg,tl=tl,vo=vo,six=[dict(q=ty(q),c=ty(c),h=G+k,l=l,f=ty(f)) for q,c,k,l,f in six],svg=svg),open(S+'donnees/traces.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(sg),'signatures',len(tl),'tailles',len(vo),'disques',sum(not s['ac'] and not s.get('fe') for s in sg),'sans acte')
