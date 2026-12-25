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
T={r['id']:r for r in lire('tailles.csv')};tl=[]
SUP={'P528':('Jean Rapinat',1858),'P530':('Pierre Rapinat',1862),'P514':('Jean Gabriel Danton',1874),'P563':('Charles Geoffroy',1878)}
FE={os.path.basename(x['f']) if 'f' in x else x['id']:x for x in J('donnees/feuilles.json')}
for l in data.TA.strip().split('\n'):
    i,cm,ch,yx,ins,no,fi,co,vu,li=(l.split('|')+['']*10)[:10]
    n,b=(T[i]['nom'],int(T[i]['naissance'])) if i in T else SUP[i]
    c=qui(n,b)
    if len(c)!=1:print('à préciser :',i,n,b,[p['id'] for p in c]);continue
    p=c[0];tl.append(dict(k=p['id'],n=p['n'],f=p['f'],a=b,cm=int(cm),ch=ch,yx=yx,ins=ins,d=1 if p.get('so') else 0,no=ty(no),s=ty(co)+(f', vue {vu}' if vu else ''),li=li))
src=open(V+'source/page.py').read();G='https://gallica.bnf.fr/ark:/12148/'
six=eval(re.search(r'^P=(\[.*?^\(.*?\)\])',src,re.S|re.M)[1]);svg=re.search(r'<svg.*?</svg>',open(V+'index.html').read(),re.S)[0]
vo=[dict(l=r['lieu'],n=r['disque'],c=ty(r['contenu']),i=ty(r['interpretes']),h=r['lien']) for r in lire('voix-berry-1913.csv')]
json.dump(dict(sg=sg,tl=tl,vo=vo,six=[dict(q=ty(q),c=ty(c),h=G+k,l=l,f=ty(f)) for q,c,k,l,f in six],svg=svg),open(S+'donnees/traces.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(sg),'signatures',len(tl),'tailles',len(vo),'disques',[s['ac'] for s in sg].count(''),'sans acte')
