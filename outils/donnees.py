"""Fabrique les données du site (arbre, récits, photos, carte) à partir de l'arbre du projet.
Usage : python3 donnees.py <carte-ancetres.html>   (relancer après une mise à jour de data.py ou histoires.py)
Règle : une personne vivante n'a que son prénom et son lien de parenté. verifier() arrête tout si une donnée passe."""
import re,json,sys,unicodedata,os
from PIL import Image,ImageOps
Image.MAX_IMAGE_PIXELS=None
ICI=os.path.dirname(os.path.abspath(__file__));SRC=ICI+'/../source/';sys.path.insert(0,ICI)
from histoires import PHOTOS,HISTOIRES
from actes_personnes import ACTES
from vies import vies
from feuilles import FEUILLES
ns={};exec(open('/mnt/project-files/excel/source/data.py').read(),ns)
SANS=lambda t:t.replace('Le père de Camille l\'a confirmé','La famille l\'a confirmé')
lig=lambda s:[l.split('|') for l in s.strip().split('\n')]
ns={k:(v.replace('ton dossier','le dossier').replace(' : voir Liens non prouvés','').replace(' ; absente en 1931 et 1936','').replace('moniquejj|1936|','moniquejj|1936-03|').replace(', Monique et Claude',' et leur fille Monique').replace('dit par toi','dit par la famille').replace('rapporté par toi','rapporté par la famille').replace('selon toi','selon la famille') if isinstance(v,str) else v) for k,v in ns.items()}      # elle est morte en 1929
BRUT=lig(ns['P']);CH='k fam nom pre s ne nel de del_ met pere mere st pq no'.split()
P={r[0]:dict(zip(CH,r),id=f'P{i+1:03d}') for i,r in enumerate(BRUT)}
# Deux demi-frères de Monique, vivants : prénom et parenté seulement (oui de Camille, 26/12/2026). Rien d'autre à écrire sur eux.
DEMI={'demi1':'Bernard','demi2':'Marcel'}
for k,x in DEMI.items():P[k]={**dict.fromkeys(CH,''),'k':k,'fam':'Lepreux','pre':x,'s':'M','pere':'maurice','st':'D','id':'P000'}
for k in('gilbertd','leoniev','gabrielf'):P.pop(k)          # sans lien établi avec la famille
HORS=('reneevand','georgesvand','cesarvand','lainel','jzlegrand','polvand','evandelet','jeminy','robertha33','ginetteha')      # personnes de l'Excel à ne pas publier (lien avec les Hardy seulement probable, témoignages privés)
for k in {*HORS,*ns.get('RETIRES',())}:P.pop(k)
if P['antoineb']['de']=='>1866':P['antoineb']['de']='>1901'      # recensement de 1901, La Forge
if P['ladet']['de']=='>1866':P['ladet']['de']='>1891'      # recensement de 1891, Le Verger
an=lambda s:int(re.search(r'\d{4}',s)[0]) if re.search(r'\d{4}',s or '') else None
ANNEE=2026
VIV={k for k,p in P.items() if not p['de'] and (an(p['ne']) or 0)>=ANNEE-115}|{'claudeh','jlvagnoux','thibautv','jonasv','cedrica','solenea','charlesc',*DEMI}
VIV-={'maurice'}      # décès inconnu, publié avec l'accord de Camille (24/12/2026)
MOIS='janvier février mars avril mai juin juillet août septembre octobre novembre décembre'.split()
def date(s,mort=False):
    if s and re.fullmatch(r'\d{4}-\d{4}',s):return f'de {s[:4]} à {s[5:]}'
    if not s:return ''
    m=re.match(r'([~<>]?)(\d{4})(?:-(\d\d))?(?:-(\d\d))?$',s);q,a,mo,j=m.groups()
    if q=='<':return 'avant '+(a if (mo or '12')!='01' else a)
    if q=='>':return ('encore en vie en ' if mort else 'après ')+a
    t=(('1er ' if j=='01' else f'{int(j)} ') if j else '')+(MOIS[int(mo)-1]+' ' if mo else '')+a
    return ('vers ' if q else '')+t
html=open(sys.argv[1]).read();D=json.JSONDecoder().raw_decode(html[html.index('const D=')+8:])[0]
DEP=dict(D['nd'])
NDEP={'21':'Côte-d’Or','71':'Saône-et-Loire','89':'Yonne','94':'Val-de-Marne','92':'Hauts-de-Seine','87':'Haute-Vienne','30':'Gard','37':'Indre-et-Loire','68':'Haut-Rhin','59':'Nord','51':'Marne','77':'Seine-et-Marne'};DEP={**NDEP,**DEP}
def lieu(s):
    m=re.match(r'(.*) \((\w+)\)$',s or '')
    return TYP(f'{m[1]} ({DEP.get(m[2],m[2])})' if m else s or '')
# Les lieux connus de l'Excel que la carte du 24/12 n'a pas (familles trouvées le 25/12) : un point, sans le contour de la commune
def lambert(lat,lon):      # Lambert 93 en km, y vers le bas, comme prep.py de la carte
    import math as h
    e=.0818191910428158;r=h.radians;m=lambda p:h.cos(p)/h.sqrt(1-(e*h.sin(p))**2);t=lambda p:h.tan(h.pi/4-p/2)/((1-e*h.sin(p))/(1+e*h.sin(p)))**(e/2)
    p1,p2=r(44),r(49);n=(h.log(m(p1))-h.log(m(p2)))/(h.log(t(p1))-h.log(t(p2)));R=lambda p:6378.137*m(p1)/(n*t(p1)**n)*t(p)**n
    g=n*r(lon-3);q=R(r(lat));return round(700+q*h.sin(g),2),round(7200-(6600+R(r(46.5))-q*h.cos(g)),2)
_vu={(l[0],str(l[1])) for l in D['L']}
_ut={x for t in('P','M','R') for l in ns[t].strip().split('\n') for x in l.split('|')}
for c,(dep,la,lo) in json.load(open('/mnt/project-files/excel/source/geo2.json')).items():
    if (c,dep) not in _vu and f'{c} ({dep})' in _ut:D['L'].append([c,dep,*lambert(la,lo),'']);D['nd'].setdefault(dep,NDEP.get(dep,dep))
def ou(s):   # indice du lieu sur la carte
    m=re.match(r'(.*) \((\w+)\)$',s or '')
    return next((i for i,l in enumerate(D['L']) if m and l[0]==m[1] and str(l[1])==m[2]),None)
def cap(s):
    f=lambda w:w if w in('RI','RIT','PLM','SNCF','BCP','BCA','RA') else re.sub(r"(^|['’-])(\w)",lambda m:m[1]+m[2].upper(),w.lower())
    return re.sub(r"[A-ZÉÈÀÂÊÎÔÛÇÄËÏÖÜ'’-]{3,}",lambda m:f(m[0]),s)
TYP=lambda s:re.sub(r"(\w)'(\w)",r'\1’\2',s).replace("'","’")
# --- textes adressés à Camille, à réécrire pour la famille
NOTE={'moniquejj':'','renev':'','raymondav':'Élevé à Chereix, à Châtelus-Malvaleix, chez ses grands-parents Floquet, avec son frère Maurice. Son père était le frère de Victor et sa mère la sœur d’Ernestine : il était cousin de Camille Roger des deux côtés.',
'robertav':'À l’état civil : Pierre Robert. En 1926, 1931 et 1936, il vit à Chereix, à Châtelus-Malvaleix, chez ses grands-parents Floquet, avec Camille Roger.',
'georgesav':'En 1931 et 1936, il vit à Chereix, à Châtelus-Malvaleix, chez ses grands-parents Floquet, avec ses frères.',
'mauriceav':'Élevé à Chereix, à Châtelus-Malvaleix, chez ses grands-parents Floquet, dans la même maison que Camille Roger. Leurs pères étaient frères et leurs mères étaient sœurs : ils étaient cousins des deux côtés.',
'alphonse':'Petit frère de Victor. Les deux frères ont épousé deux sœurs, Ernestine et Léonie Floquet. En 1929 et en 1937, il habite Chereix, à Châtelus-Malvaleix.','leonief':'Sœur d’Ernestine Floquet. Les deux sœurs ont épousé deux frères, Victor et Alphonse Auvity.',
'auguste':'Mécanicien à l’usine d’engrais Nitard en 1936. La famille raconte qu’il avait perdu son poste au chemin de fer à cause des grèves, avant de retrouver le chemin de fer à Nevers et à Portes-lès-Valence.',
'yvette':'Descendue à Cruas, en Ardèche, grâce à sa sœur Lucie. Elle y tenait « Les Coopérateurs », un commerce d’alimentation.',
'kunglas':'Écrit Kangle ou Kanglès. Son nom avait d’abord été mal lu.','etienneb':'Son baptême n’a pas été retrouvé. En octobre 1756, c’est son frère Gilbert qui naît.',
'suzannev':'Née rue Krüger, chemin des Sources.','victor':'Né au hameau de L’Âge. Blessé à l’épaule en octobre 1914.','ernestine':'Née à Villeveix.',
'camille':'','elisev':'Née au lieu-dit de la Gare.','maurice':'','georgetted':'','lucied':'Tenait le restaurant Cabanel, devant la mairie de Portes-lès-Valence.',
'furet':'Son acte de mariage la dit née en 1816, à tort.','andrev08':'Son acte de décès nomme d’autres parents, à tort.','jb1792':'Âge calculé d’après son mariage. Le registre de sa naissance manque.',
'hardya':'Second mari d’Yvette Desjardins. Pupille de la Nation.','michiel':'Son acte de mariage la dit née le 30 janvier 1891.','claudeh':'',
'pierref41':'Né aux Coussières. Encore soumis à l’armée à 27 ans. Mort à Chereix.','lberth':'Cousine germaine de son mari : leurs pères, Jean et Clément, sont frères.'}
PQ={'moniquejj':'Recensement de 1936, à Montfavet (Avignon), qui la dit fille d’Auguste Velay, chez lui et sa femme Elise. Dates : fichier des décès de l’Insee. Son acte de naissance n’a pas encore été lu.',
'renev':'Frère de Claude, selon la famille. Dates : fichier des décès de l’Insee, qui ne nomme pas ses parents. Aucun acte n’a encore été lu.',
'alphonse':'Acte de naissance n° 4 de Saint-Saturnin (3E 6812, vue 99), avec son décès noté en marge, et fiche matricule n° 975 de la classe 1921 (Guéret). Les deux nomment ses parents.',
'raymondav':'Recensement de 1946, qui le dit fils d’Alphonse Auvity, dont Léonie Floquet est l’épouse. La famille le confirme. Dates : fichier des décès de l’Insee. Son acte de naissance n’a pas encore été lu.',
'robertav':'Son acte de naissance de 1921 le dit fils de Victor Auvity et d’Ernestine Floquet. Les recensements de 1926, 1931 et 1936 le montrent chez ses grands-parents Floquet.',
'georgesav':'Recensements de 1931 et 1936, qui le disent petit-fils de Pierre Floquet, et de 1946, qui le dit neveu d’Alphonse Auvity, comme Camille Roger. Frère de Camille Roger, selon la famille. Dates : fichier des décès de l’Insee. Son acte de naissance n’a pas encore été lu.',
'mauriceav':'Recensement de 1946, qui le dit fils d’Alphonse Auvity, dont Léonie Floquet est l’épouse. La famille le confirme. Dates : fichier des décès de l’Insee. Son acte de naissance n’a pas encore été lu.',
'camille':'Livret de famille.','suzannev':'Acte de naissance, avec ses mentions en marge, et acte de décès.','yvonne':'Acte de naissance et livret de famille.','justin':'Acte de naissance, avec mention du décès.',
'georgetted':'Selon la famille. La fiche militaire de son père donne le bon nombre d’enfants. L’acte n’a pas encore été lu.','lucied':'Selon la famille. La fiche militaire de son père donne le bon nombre d’enfants. L’acte n’a pas encore été lu.'}
ABR=[(r'\bRI de ligne','régiment d’infanterie de ligne'),(r'\bRI coloniale','régiment d’infanterie coloniale'),(r'\bRIT\b','régiment territorial'),(r'\bRI\b','régiment d’infanterie'),(r'\bBCP\b','bataillon de chasseurs à pied'),(r'\bBCA\b','bataillon de chasseurs alpins'),(r'\bRA\b','régiment d’artillerie'),(r'PLM','chemin de fer PLM')]
def clair(s):
    s=re.sub(r'(\d\d)/(\d\d)/(\d{4})',lambda m:date(f'{m[3]}-{m[2]}-{m[1]}'),s)
    s=re.sub(r'(?<!\w)(\d\d)/(0[1-9]|1[0-2])\b',lambda m:f"{int(m[1])} {MOIS[int(m[2])-1]}",s)
    for a,b in ABR:s=re.sub(a,b,s)
    return TYP(s.replace('chemin de fer chemin de fer','chemin de fer'))
def propre(s):
    s=re.sub(r"[^.]*(feuille|dossier vide|\bCam\b|\btoi\b|\bton\b)[^.]*\.?",'',s).strip()
    return clair(re.sub(r'\s+',' ',s))
ENF={}
for k,p in P.items():
    for q in(p['pere'],p['mere']):
        if q:ENF.setdefault(q,[]).append(k)
# --- numéros d'ancêtre et lien de parenté
SO={1:'cam'}
for n in range(1,4096):
    if n in SO:
        p=P[SO[n]]
        for d,q in((0,'pere'),(1,'mere')):
            if p[q]:SO[2*n+d]=p[q]
SOSA={}
for n,k in SO.items():SOSA.setdefault(k,n)
F=lambda k:P[k]['s']=='F'
prenom=lambda k:{'cam':'Camille','marielouisel':'Marie Louise'}.get(k) or (P[k]['pre'].split()[0] if k in VIV else USU.get(k,P[k]['pre'].split(' (')[0].split()[0]))
USU={'celiner':'Céline','marier89':'Mélanie','jeanr87':'Jean','antoiner':'Antoine','robertav':'Robert','vchaurs':'Henriette','evlher':'Victor Émile','pfthib':'Pierre François','maherb':'Marie Augustine','ncotteret':'N.','ernestine':'Ernestine','zelie':'Zélie','roch':'Antoine Roch','telle':'Marie Philomène','esprit':'Esprit','mariusj':'Marius','jb1739':'Jean-Baptiste','georgetted':'Georgette','marcellet':'Marcelle','marielouisel':'Marie Louise'}
def rel(k):
    if k=='cam':return 'C’est Camille, le point de départ de l’arbre'
    f=F(k);n=SOSA.get(k)
    if n:
        g=n.bit_length()-1
        if g==1:return ('Mère' if f else 'Père')+' de Camille'
        if g<=5:return ('arrière-'*(g-2)+('grand-mère' if f else 'grand-père')).capitalize()+' de Camille'
        return f'Ancêtre de Camille, {g} générations plus haut'
    p=P[k]
    par=[q for q in(p['pere'],p['mere']) if q in SOSA]
    if par:
        fr=[x for x in ENF[par[0]] if x in SOSA]
        if k=='elisecam':return 'Sœur jumelle de Camille'
        if fr:return ('Sœur' if f else 'Frère')+(' de Camille' if fr[0]=='cam' else f' {de(prenom(fr[0]))}, {rel(fr[0])[0].lower()+rel(fr[0])[1:]}')
    return None
de=lambda n:('d’' if n[0] in 'AEIOUÉHY' else 'de ')+n
M=[x for x in lig(ns['M']) if not {*x[:2]}&{*HORS}]
CPL={}
for r in M:
    for a,b in((r[0],r[1]),(r[1],r[0])):
        if a in P:CPL.setdefault(a,[]).append((b if b in P else '',r))
HA={};_h={1:'hardya'}      # les Hardy se comptent à partir d'André, second mari d'Yvette
for n in range(1,1024):
    if n in _h:
        for d,q in((0,'pere'),(1,'mere')):
            if P[_h[n]][q]:_h[2*n+d]=P[_h[n]][q];HA.setdefault(_h[2*n+d],2*n+d)
def rel2(k):
    r=rel(k)
    if r:return r
    p=P[k]
    if k in HA:
        g=HA[k].bit_length()-1;return ((('Mère' if F(k) else 'Père') if g==1 else ('arrière-'*(g-2)+('grand-mère' if F(k) else 'grand-père')).capitalize())+' d’André Hardy') if g<5 else f'Ancêtre d’André Hardy, {g} générations plus haut'
    if p['fam']=='Hardy':return 'De la famille Hardy'
    for b,_ in CPL.get(k,[]):
        if b and rel(b):return ('Femme' if F(k) else 'Mari')+f' {de(prenom(b))}, {rel(b)[0].lower()+rel(b)[1:]}'
    for q in ENF.get(k,[]):
        if rel(q) or any(rel(b) for b,_ in CPL.get(q,[]) if b):return ('Mère' if F(k) else 'Père')+f' {de(prenom(q))}'
    for q in(p['pere'],p['mere']):
        if q:return ('Fille' if F(k) else 'Fils')+f' {de(prenom(q))}'+(f' {nomf(q)}' if q not in VIV else '')
    return 'Famille Hardy, par alliance' if p['fam']=='Hardy' else 'Lien exact inconnu'
rel2_=lambda k:{'patrick':'Oncle de Camille, frère de Thierry','catherinev':'Tante de Camille, sœur de Sylvie','jlvagnoux':'Oncle de Camille, avec Catherine','thibautv':'Cousin de Camille, fils de Catherine et Jean-Luc','jonasv':'Cousin de Camille, fils de Catherine et Jean-Luc','cedrica':'Cousin de Camille, fils de Patrick','solenea':'Cousine de Camille, fille de Patrick','demi1':'Demi-frère de Monique, grand-mère de Camille','demi2':'Demi-frère de Monique, grand-mère de Camille','moniquejj':'Sœur de Claude, grand-père de Camille','renev':'Frère de Claude, grand-père de Camille','denisenoel':'Seconde femme de Maurice, arrière-grand-père de Camille','robertav':'Frère de Camille Roger, grand-père de Camille','georgesav':'Frère de Camille Roger, grand-père de Camille','mauriceav':'Cousin germain de Camille Roger, grand-père de Camille','raymondav':'Cousin germain de Camille Roger, grand-père de Camille','claudeh':'De la famille Hardy','hardya':'Second mari d’Yvette, arrière-grand-mère de Camille'}.get(k) or rel2(k)
nomf=lambda k:cap(P[k]['nom'].split(' puis ')[-1]).replace("Aujourd'Hui",'Aujourd’hui').replace("D'Allonville",'d’Allonville')
def aff(k):
    if k in VIV:return prenom(k)
    p=P[k];x=USU.get(k) or p['pre'];m=re.match(r'(.*?)( \(.*\))$',x)      # « (père) » se met après le nom
    return f'{m[1]} {nomf(k)}{m[2]}' if m else f'{x} {nomf(k)}'
def slug(s):
    s=unicodedata.normalize('NFD',s).encode('ascii','ignore').decode().lower();return re.sub(r'[^a-z0-9]+','-',s).strip('-')
# adresses déjà partagées, gardées quand une date ou un nom a été précisé (25/12)
ANCIEN=dict(furet='marie-furet-1815',simon='lucie-simon',berbiguier='esprite-berbiguier-1746',brody='marie-brody-1788',trompat='gilberte-trompat',bladet='barthelemy-ladet',ssaumade='suzanne-saumade',uzet='thercide-uzet-1848',pcholin='pierre-cholin',
 armandon='rose-armandon',ffdugue='francoise-dugue-1812',lcrouzet='louis-crouzet-1830',vallete='hortense-vallete',barbotin='florentine-barbotin',mneve='mathieu-neve',caplier='felicite-caplier-1818',vcotineau='vincent-cotineau',touzet='marguerite-touzet',
 rouvier='jeanne-rouvier',bord='marie-bord',pguitard='pierre-guitard',kunglas='marie-kunglas-1837',smegret='silvain-megret',lauzanne='jeanne-lauzanne',renelh='rene-hardy-1909',pgivre='paulette')
SL={}
for k,p in P.items():
    b=slug(aff(k)) if k in VIV else slug(f"{(USU.get(k) or p['pre'].split(' (')[0].split()[0])} {nomf(k)}")+(f"-{an(p['ne'])}" if an(p['ne']) else '')
    s=b=ANCIEN.get(k,b);i=2
    while s in SL.values():s=f'{b}-{i}';i+=1
    SL[k]='cam' if k=='cam' else s      # adresse gardée : des liens ont pu être partagés
# --- passages : on écarte tout ce qui situe une personne vivante
R=lig(ns['R'])
PRV={('camille','1957'),('justin','1929'),('auguste','1935'),('louisl','1911'),('louisl','1918')}
ACQUIS=ns.get('ACQUIS',set())      # filiations tenues pour acquises par la famille, sans acte lu : « selon la famille », pas « prouvé »
ST={'P':'prouve','R':'probable','N':'incertain','D':'attente'}
G={r[0]:r for r in lig(ns['G'])}
actp={}
for i,ks in ACTES.items():
    for k in ks.split():
        assert k in P,(i,k);actp.setdefault(k,[]).append(i)
# --- la famille proche dans la frise, les âges, les contradictions, ce qu'on cherche encore
VIES=vies(P);PROCHE='·'
plein=lambda d:len(d or '')==10
def age(ne,d):
    if not ne or not d or ne[0] in'<>' or d[0] in'<>' or not an(ne):return ''
    a=an(d)-an(ne)
    if a<1 or a>107:return ''
    if plein(ne) and plein(d):
        a-=d[5:]<ne[5:];return f'à {a} an'+'s'*(a>1) if a else ''
    return f'vers {a} ans'
def famille(k,e):
    """Naissances et mariages des enfants, décès des proches, s'ils tombent pendant la vie de la personne et ne sont pas déjà dits."""
    p=P[k];o=[];enf=[c for c in P if k in(P[c]['pere'],P[c]['mere']) and c not in VIV];pren=lambda c:P[c]['pre'].split()[0].split('(')[0].strip()
    dates=[an(x[0]) for x in e if an(x[0]) and x[0][0]!='<'];fin=an(p['de']) if p['de'] and p['de'][0] not in'<' else None
    fin=fin or max(dates,default=0);deja=' '.join(x[1]+(x[3] or '') for x in e)
    def met(d,q,l,qui,large=0):
        if not d or d[0] in'<>' or not an(d):return
        if not large and an(d)>fin or p['de'] and p['de'][0]!='>' and d.lstrip('~')>p['de'].lstrip('~<')[:len(d.lstrip('~'))]:return
        if any(an(x[0])==an(d) and any(w in x[1]+(x[3] or '') for w in P[qui]['pre'].split() if len(w)>3) for x in e):return
        o.append((d,q,l,PROCHE))
    for c in enf:
        f=P[c]['s']=='F';nc=aff(c) if P[c]['nom']!=P[k]['nom'] else TYP(' '.join(P[c]['pre'].split()))
        met(P[c]['ne'],f"Naissance de {'sa fille' if f else 'son fils'} {nc}",P[c]['nel'],c,1)
        met(P[c]['de'],f"Mort de {'sa fille' if f else 'son fils'} {nc}",P[c]['del_'],c)
        for b,r in CPL.get(c,[]):
            if b not in VIV and r[2]:met(r[2],f"Mariage de {'sa fille' if f else 'son fils'} {nc}"+(f' avec {aff(b)}' if b else ''),r[3],c)
    for q,m in(('pere','Mort de son père'),('mere','Mort de sa mère')):
        c=p[q]
        if c in P and c not in VIV and (not p['ne'] or P[c]['de'] and an(P[c]['de']) and an(p['ne']) and an(P[c]['de'])>=an(p['ne'])):met(P[c]['de'],f'{m}, {aff(c)}',P[c]['del_'],c)
    for b,r in CPL.get(k,[]):
        if b and b not in VIV and not r[5].startswith('Dissous'):met(P[b]['de'],f"Mort de {'sa femme' if P[b]['s']=='F' else 'son mari'}, {aff(b)}",P[b]['del_'],b)
    vu=[];return [x for x in o if not(x in vu or vu.append(x))]
JMA=lambda t:re.sub(r'(\d\d)/(\d\d)/(\d{4})',lambda m:date(f'{m[3]}-{m[2]}-{m[1]}'),t).replace('Dossier','dossier')
ECARTS={}
for k,q,a,b,g in lig(ns['D']):
    if 'Ton dossier' in a+b or k not in P or k in VIV:continue
    ECARTS.setdefault(k,[]).append([TYP(JMA(x)) for x in(q,a,b,g)])
CHERCHE={}
AUSSI={'pierref41':['silvestre'],'georgetted':['lucied'],'mauriceav':['georgesav'],'suzannev':['mariusj'],'jules':['auguste','louisl'],'auguste':[]}
for q,pour,_,etat,k in lig(ns['T']):
    if k not in P or k in VIV or any(re.search(r'\b'+P[v]['pre'].split()[0]+r'\b',q+pour) for v in('claudev','monique')):continue
    s_='Demandé, on attend la réponse.' if re.search('attendue|mois au moins',etat) else 'Cherché, pas encore trouvé.' if re.search('non trouvé|Absent|Cherché dans',etat) else 'Reste à chercher.'
    for x in [k]+AUSSI.get(k,[]):CHERCHE.setdefault(x,[]).append([TYP(re.sub(r'(\d\d)/(\d\d)/(\d{4})',lambda m:date(f'{m[3]}-{m[2]}-{m[1]}'),t)) for t in(q,pour)]+[s_])
LISTE=json.load(open(SRC+'actes/liste.json'))
assert {a['id'] for a in LISTE}==set(ACTES),{a['id'] for a in LISTE}^set(ACTES)
rang={a['id']:a['annee'] for a in LISTE}
S={}
for k,p in P.items():
    n=SOSA.get(k)
    cote=('' if not n or n==1 else 'pere' if bin(n)[3]=='0' else 'mere')
    o=dict(id=SL[k],n=aff(k),c=prenom(k),f=p['fam'],s=p['s'],r=rel2_(k),st='attente' if k in ACQUIS else ST[p['st']])
    if n:o['so']=n
    if cote:o['co']=cote
    if k in HA or k=='hardya':o['ha']=HA.get(k,1)
    for q,z in(('pere','pe'),('mere','me')):
        if p[q]:o[z]=SL[p[q]]
    o['u']=[]
    for b,r in CPL.get(k,[]):
        v=k in VIV or b in VIV
        if not b and k in VIV:continue
        note=clair(cap(r[5]));m=re.match(r'(?:.*, )?[Aa]vec ([^,.(]+)',note) if not b else None
        o['u'].append({x:y for x,y in dict(k=SL[b] if b else '',n='' if b else (m[1].strip() if m else ''),t='' if v else date(r[2]),l='' if v else lieu(r[3])).items() if y})
    if k in VIV:
        o['v']=1;o['pq']='Lien lu dans un recensement, qui le nomme avec ses parents.' if k=='claudev' else 'Lien lu dans un acte ou un livret de famille.' if p['st']=='P' and k not in ACQUIS else 'Selon la famille. Son acte de naissance n’a pas encore été lu.'
        S[k]={a:b for a,b in o.items() if b not in('',[])};continue
    o['a']=an(p['ne']);o['z']=an(p['de'])
    o['vie']=[date(p['ne']),lieu(p['nel']),date(p['de'],True),lieu(p['del_'])]
    o['m']=clair(p['met']);o['pq']=TYP(PQ.get(k) or propre(p['pq']));o['no']=TYP(NOTE[k] if k in NOTE else propre(p['no']))
    e=[]
    if p['ne'] or p['nel']:e.append((p['ne'],'Naissance',p['nel'],''))
    for b,r in CPL.get(k,[]):
        if b in VIV or not r[2]:continue
        nb=aff(b) if b else (re.match(r'(?:.*, )?[Aa]vec ([^,.(]+)',cap(r[5])) or [0,''])[1].strip()
        e.append((r[2],'Mariage'+(f' avec {nb}' if nb else ''),r[3],'' if b else cap(r[5])))
    for r in R:
        if r[0]==k and (k,r[1]) not in PRV and 'Naissance de Claude' not in r[3] and 'selon la famille' not in r[3]:
            e.append((r[1],re.sub(r'\s*\((dit par|témoignage)[^)]*\)','',r[3]),r[2],''))
    if k=='alphonse':e+=[('1921-04-08','Armée : 12e régiment du génie',None,'Sapeur, il part avec les troupes françaises en Allemagne, dans les pays rhénans. Il rentre chez lui le 29 mai 1923.'),('1940-02-24','Rappelé à l’armée',None,'En mars 1940, il est classé comme cultivateur et renvoyé à sa ferme.')]
    if k in G and k not in('alphonse','auguste','mariusj','husson'):
        g=G[k]
        if g[3].startswith('Tirage au sort, '):x=g[3][16:];e.append((g[1][:4],'Tirage au sort',None,x[0].upper()+x[1:]+' '+g[4]+'.'))
        else:e.append((re.match(r'\d*',g[1])[0],'Armée : '+g[2] if g[2] not in('Inconnue','Inconnu','Aucun','Aucun régiment') else 'Armée',None,(g[3]+' '+g[4]+('.' if g[4] and g[4][-1]!='.' else '')) ))
    if p['de'] and p['de'][0]!='>' :e.append((p['de'],'Décès',p['del_'],''))
    e+=famille(k,e)
    fin=an(p['de']) or 9999
    clef=lambda x:(an(x[0]) or fin)+({'Naissance':-.5,'Décès':.6}.get(x[1],0))+(int(x[0].lstrip('~<>')[5:7] or 0)/100 if len(x[0].lstrip('~<>'))>=7 else 0)
    e.sort(key=clef)
    o['e']=[{x:y for x,y in dict(a=date(a),q=clair(cap(q)),l=lieu(l) if l else '',p=ou(l) if l else None,d=clair(d),g=age(p['ne'],a) if q!='Naissance' else '',x=1 if d is PROCHE else '').items() if y not in('',None)} for a,q,l,d in e]
    for x in o['e']:
        if x.get('x'):x.pop('d',None)
    if k in VIES:o['re']=[TYP(t) for t in VIES[k]];o['no']=''
    o['ec']=ECARTS.get(k,[]);o['ch']=CHERCHE.get(k,[])
    o['ac']=sorted(actp.get(k,[]),key=rang.get)
    o['ph']=[x[0] for x in PHOTOS if k in x[6].split()]
    o['hi']=[h['id'] for h in HISTOIRES if k in h['qui'].split()]
    S[k]={a:b for a,b in o.items() if b not in('',[],None)}
# --- questions ouvertes
Q=[]
for t,ks,q,pour,contre,tr,sol in lig(ns['L']):
    if ks in('gabrielf','leoniev','gilbertd')+HORS:continue
    if ks in VIV:
        x={'claudev':('Claude et ses parents','C’est le maillon qui relie Camille aux Velay et aux Volle.'),'monique':('Monique et ses parents','C’est le maillon qui relie Camille aux Lepreux et aux Desjardins.')}[ks]
        Q.append(dict(t=x[0],k=SL[ks],q=x[1],pour='La filiation est donnée par la famille, et rien ne la contredit.',contre='Aucun acte n’a encore été lu.',tr='Son acte de naissance, demandé à la mairie.',s='En attente'));continue
    fam=lambda s:clair(SANS(s)).replace('C’est toi qui donnes','La famille donne').replace('Cam confirme','La famille confirme').replace('Monique confirme que ce sont ses tantes','La famille confirme').replace('Monique','La famille')
    Q.append(dict(t=TYP(t),k=SL[ks],q=fam(q),pour=fam(pour),contre=fam(contre),tr=TYP(tr),s=sol.replace('À documenter','En attente')))
OUT=SRC+'donnees/';os.makedirs(OUT,exist_ok=True);os.makedirs(SRC+'images/photos',exist_ok=True)
ec=lambda n,o:open(OUT+n,'w').write(json.dumps(o,ensure_ascii=False,separators=(',',':')))
for a in LISTE:a['p']=[SL[k] for k in ACTES[a['id']].split()];a['re']=json.load(open(f"{SRC}actes/{a['id']}.json"))['resume']
json.dump(LISTE,open(SRC+'actes/liste.json','w'),ensure_ascii=False,indent=1)
fe=[]
for i,g,t,d,l,ks,no,cote,vue,li,n in FEUILLES:
    assert not set(ks.split())&VIV,('pièce avec une personne vivante',i)
    fe.append({x:y for x,y in dict(id=i,g=g,t=t,d=d,l=l,p=[SL[k] for k in ks.split() if k in SL],no=no,s=', '.join(filter(None,(cote,f'vue {vue}' if vue else ''))),li=li,n=int(n),a=an(d)).items() if y or x=='n'})
from pages import PAPIER
for x in fe:
    if x['id'] in PAPIER:x['do']=PAPIER[x['id']]
ec('feuilles.json',fe)
from alliees import alliees
ec('alliees.json',alliees(SL,SRC))
# --- images
def tire(src,dst,w,q=80,boite=None,ratio=None):
    if os.path.exists(dst) and '--images' not in sys.argv:return Image.open(dst).size
    im=ImageOps.exif_transpose(Image.open(src)).convert('RGB')
    if boite:im=im.crop(boite)
    if ratio:
        W,H=im.size;h=min(H,int(W/ratio));im=im.crop((0,0,W,h))
    if im.width>w:im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    im.save(dst,quality=q,progressive=True);return im.size
from pieces import pieces
DOCS=pieces(SRC,SL,'--images' in sys.argv);DOC={x['id'] for x in DOCS}
# Carte du voyage d'Antoine : dépend d'un gros fond de carte, donc refaite seulement si le fond est là
FOND_MONDE=ICI+'/../../carte/source/ne_10m_admin_0_countries.geojson'
if os.path.exists(FOND_MONDE):
    from voyage import voyage;ec('voyage-antoine.json',voyage(FOND_MONDE))
ph=[]
for i,f,t,l,c,d,qui,so,li in PHOTOS:
    b=None
    if i in('zossen','schneidemuhl'):w_,h_=Image.open(f).size;b=(24,22,w_-24,h_-24)      # cadre noir de la numérisation
    W,H=tire(f,f'{SRC}images/photos/{i}.jpg',2000,82,b);tire(f'{SRC}images/photos/{i}.jpg',f'{SRC}images/photos/{i}-m.jpg',760,78)
    dl=[x['id'] for x in DOCS if x['f']==os.path.basename(f)];ph.append(dict(id=i,**({'do':dl[0]} if dl else {}),t=t,l=l,c=c,d=d,p=[SL[k] for k in qui.split()],s=so,li=li,w=W,h=H))
# Sous le titre de chaque histoire : qui est la personne pour Camille. Clé choisie à la main quand la première de « qui » ne convient pas ; '' : rien
LIEN={'tirage-au-sort': '', 'freres-et-neveux': '', 'freres-de-marius': 'marius', 'macons': '', 'draps-coffre-brebis': '', 'quarante-kilometres': '', 'chereix': 'camille', 'maisons-beaujard': 'justin', 'maisons-floquet': 'ernestine', 'maisons-auvity': 'victor', 'maisons-volle': 'elisev', 'maisons-velay': 'jules', 'maisons-lepreux': 'maurice', 'maisons-dagois': P['victor']['mere'], 'maisons-geoffroy': 'zelie', 'maisons-lhermitte': 'lhermitte', 'maisons-telle': 'telle', 'maisons-aime': 'aime', 'maisons-pourchy': 'pourchy', 'maisons-desjardins': 'georges', 'du-vin-au-rail': 'auguste', 'six-freres': 'victor', 'saumade': 'esaumade'}
_nom=lambda k:f'{prenom(k)} {nomf(k)}' if P[k]['pre'].split()[0] not in('Marie','Jean','Pierre','Camille') else aff(k)
def lien_camille(h):
    k=LIEN.get(h['id'],h['qui'].split()[0])
    if not k:return ''
    n=SOSA.get(k);f=F(k);r=rel2_(k);nom=_nom(k);min=r[0].lower()+r[1:]
    cote=lambda n:'père' if bin(n)[3]=='0' else 'mère'
    if n and n.bit_length()-1<=5:return f"{nom} est l’{min}, du côté de sa {cote(n)}." if min[0]=='a' and cote(n)=='mère' else f"{nom} est {'l’' if min[0]=='a' else 'la ' if f else 'le '}{min}, du côté de son {cote(n)}." if cote(n)=='père' else f"{nom} est {'la' if f else 'le'} {min}, du côté de sa mère."
    if n:
        g=n.bit_length()-1;b=SO[n>>(g-3)];return f"{nom} est {'une' if f else 'un'} ancêtre de Camille, {g} générations plus haut, par {_nom(b)}, {'son arrière-grand-mère' if F(b) else 'son arrière-grand-père'}."
    if 'André Hardy' in r:return f"{nom} est {'l’' if min[0]=='a' else 'la ' if f else 'le '}{min}, le second mari d’Yvette Desjardins, l’arrière-grand-mère de Camille."
    return f"{nom} est {'la' if f else 'le'} {re.sub(r', (arrière|ancêtre|grand)',lambda m:', l’'+m[1] if m[1]!='grand' else ', le grand',min,count=1)}."
# Mots d'autrefois : expliqués à la fin de chaque histoire qui les emploie
LEX=[(r'cadastre','Le cadastre','Le plan et le registre de toutes les terres et de toutes les maisons, avec le nom des propriétaires. Il servait à calculer l’impôt.'),
(r'recensement','Le recensement','La liste des habitants, maison par maison, refaite en général tous les cinq ans.'),
(r'tables? des successions','La table des successions','Une liste tenue par l’administration des impôts : elle dit qui est mort, où, et ce qu’il laisse.'),
(r'journaliers?|journalière','Journalier','Quelqu’un qui travaille à la journée chez les autres.'),
(r'manouvrier','Manouvrier','Un ouvrier sans métier précis, payé à la journée.'),
(r'laboureur','Laboureur','Un paysan qui a sa charrue et ses bêtes. Il est souvent un peu plus à l’aise que les autres.'),
(r'métayers?|\bcolons?\b','Métayer, colon','Un paysan qui cultive la terre d’un autre et partage la récolte avec lui.'),
(r'fermiers?\b','Fermier','Un paysan qui loue la terre et la ferme.'),
(r'tisserand','Tisserand','Un homme qui tisse la toile, souvent chez lui.'),
(r'\bcarrier\b','Carrier','Un ouvrier qui tire la pierre du sol.'),
(r'cantonnier','Cantonnier','Un ouvrier qui entretient une route ou une voie de chemin de fer.'),
(r'ajusteur','Ajusteur','Un ouvrier qui façonne et assemble des pièces de métal.'),
(r'\bPLM\b','PLM','Paris-Lyon-Méditerranée, la compagnie de chemin de fer du Sud-Est.'),
(r'\bmas de\b|\bun mas\b|même mas\b','Un mas','Dans le Sud, une ferme isolée ou un petit groupe de maisons.'),
(r'maison commune','La maison commune','La mairie.'),
(r'hospice','L’hospice','La maison où l’on accueillait les pauvres, les malades et les vieillards.'),
(r'légitime\b','Légitimer','Reconnaître officiellement un enfant né avant le mariage de ses parents.'),
(r'homonymes?','Homonyme','Quelqu’un qui porte le même nom, mais qui n’est pas la même personne.'),
(r'cousine?s? germaine?s?','Cousins germains','Des cousins qui ont les mêmes grands-parents.'),
(r'chef de ménage','Le chef de ménage','La personne au nom de qui la maison est comptée dans le recensement.'),
(r'croix de guerre|citations?\b|\bcité\b','La citation, la croix de guerre','Une citation est un éloge écrit par l’armée après un acte de courage. Elle donne droit à une médaille, la croix de guerre.'),
(r'conseil de révision','Le conseil de révision','L’examen médical que passaient les jeunes gens avant le service militaire.'),
(r'insoumis','Insoumis','Celui qui ne se présente pas quand l’armée l’appelle.'),
(r'tirailleurs','Les tirailleurs','Des régiments recrutés surtout en Afrique, avec des officiers français.'),
(r'chasseurs à pied','Les chasseurs à pied','Des soldats d’infanterie, choisis à l’origine pour leur rapidité.'),
(r'maréchal des logis','Maréchal des logis','Le grade de sergent dans la cavalerie, l’artillerie et les chars.'),
(r'pupille de la Nation','Pupille de la Nation','Un enfant aidé par l’État parce que son père a été tué ou gravement touché par la guerre.'),
(r'commission de réforme','La commission de réforme','Les médecins de l’armée qui décident si un soldat blessé ou malade a droit à une pension.')]
def lexique(h):
    t=' '.join([h['chapo'],*[v for q,v in h['corps'] if q in('t','h')]]);return [[a,b] for x,a,b in LEX if re.search(x,t)]
hi=[]
for h in HISTOIRES:
    im=h['img']
    if im[0]=='@':
        a=json.load(open(f'{SRC}actes/{im[1:]}.json'));x0,y0,x1,y1=a['cadre'];tire(f'{SRC}{a["image"]}',f'{SRC}images/photos/acte-{im[1:]}-m.jpg',900,78,(x0,y0,x1,y1),1.5);im='acte-'+im[1:]
    if im[0]=='%':tire(f'{SRC}documents/{im[1:]}-v.jpg',f'{SRC}images/photos/doc-{im[1:]}-m.jpg',900,78,None,1.5);im='doc-'+im[1:]
    for t,v in h['corps']:assert t in('t','h') or (t=='v' and v=='antoine') or (t=='c' and v=='rue-galvani') or (t=='d' and v in DOC) or (t=='f' and any(x[0]==v for x in FEUILLES)) or (t=='a' and v in ACTES) or (t=='i' and any(x[0]==v for x in PHOTOS)),(h['id'],v)
    hi.append(dict(h,img=im,qui=[SL[k] for k in h['qui'].split()],lien=lien_camille(h),mots=lexique(h)))
# --- fonds de carte légers (France) et carte complète filtrée
def alleger(d,pas):
    o=[]
    for r in re.findall(r'M([^MZ]*)',d):
        P_=[tuple(map(float,q.split())) for q in r.split('L')];k=[P_[0]]
        for q in P_[1:]:
            if abs(q[0]-k[-1][0])+abs(q[1]-k[-1][1])>=pas:k.append(q)
        if len(k)>3:o.append('M'+'L'.join(f'{x:.0f} {y:.0f}' for x,y in k)+'Z')
    return ''.join(o)
# Cruas, vers 1958 : souvenir rapporté par Camille le 25/12/2026
_c=next(e for e in S['yvette']['e'] if 'Coopérateurs' in e['q'])
for k in('yvette','hardya'):S[k]['e']=[e for e in S[k]['e'] if 'Coopérateurs' not in e['q']]      # l'Excel le dit aussi
for k,g in(('yvette','vers 35 ans'),('hardya','vers 38 ans')):
    l=S[k]['e'];l.insert(next(i for i,e in enumerate(l) if '1954' in e.get('a',''))+1,dict(_c,a='vers 1958',q='Reprise des « Coopérateurs », un commerce d’alimentation, avec '+('André' if k=='yvette' else 'Yvette')+' : souvenir rapporté par la famille',g=g))
vus={e['p'] for o in S.values() for e in o.get('e',[]) if 'p' in e}
ec('fond.json',dict(dep=[[x[0],alleger(x[3],5)] for x in D['deps']],L=[[l[0],DEP.get(str(l[1]),l[1]),l[2],l[3]] if i in vus else 0 for i,l in enumerate(D['L'])]))
ID={p['id']:k for k,p in P.items()}
CP={i:dict(v) for i,v in D['P'].items() if i in ID and ID[i] not in VIV}
for i,v in CP.items():
    k=ID[i];v.update(k=SL[k],c={'pere':'Papa','mere':'Maman'}.get(S[k].get('co'),v['c']),ro=S[k]['r'],ne=S[k]['vie'][0],de=S[k]['vie'][2],pq=S[k].get('pq',''),m=S[k].get('m',''));v.pop('lien',None)
E=[]
if 'alphonse' in P and P['alphonse']['id']=='P029':      # la carte du 24/12 compte encore Alphonse Auvity deux fois (P029 et P375)
    D['E']=[[*e[:2],'P029',*e[3:]] if e[2]=='P375' else e for e in D['E'] if e[2]!='P029']
for e in D['E']:
    k=ID.get(e[2])
    if e[2] not in CP or (k,str(e[0])) in PRV:continue
    d=e[5] or ''
    if k=='auguste' and (e[0]==1935):continue
    if k=='maurice' and 'Second mariage' in d:d='Avec Denise Germaine Rosalie NOËL'
    if any(b in VIV and e[3]=='Mariage' for b,_ in CPL.get(k,[])):continue
    e=list(e);e[1]=clair(str(e[1])) if e[1] else 'Date inconnue';e[5]=clair(re.sub(r'\s*\((dit par|témoignage)[^)]*\)','',d));E.append(e)
# Les Hardy, neuvième famille de la carte : leur lignée jusqu'à André, et les étapes que la carte du 24/12 n'a pas
LIEU={l[0]:i for i,l in enumerate(D['L'])}
def lieu(n,dep,x,y):
    if n not in LIEU:LIEU[n]=len(D['L']);D['L'].append([n,dep,x,y,''])
    return LIEU[n]
lieu('Roubaix','59',712.3,134.1);lieu('Montmirail','51',739.5,336.3)   # Lambert 93 en km, y vers le bas (prep.py de la carte)
D['nd'].setdefault('59','Nord');D['nd'].setdefault('51','Marne')
_k={v:k for k,v in SL.items()};HL=[*(_k[i] for i in('pierre-hardy-2','pierre-hardy','jean-hardy-1747','louis-hardy-1791')),'jbh','emileh','henrih','hardya']
for k in [*HL,'renelh','bourgogne']:
    i=P[k]['id']
    if i not in CP:CP[i]=dict(n=f"{P[k]['pre'].split(' (')[0]} {'BOURGOGNE' if k=='bourgogne' else 'HARDI' if k=='renelh' else 'HARDY'}",s=0,c='Par remariage',b='Hardy',ro=S[k]['r'],ne=S[k]['vie'][0],de=S[k]['vie'][2],st='Prouvé',pq=S[k].get('pq',''),m=S[k].get('m',''),k=SL[k])
# Les Michiel, venus d’Italie (27/12/2026) : Pietro, né à Cavasso Nuovo, puis Ernestine et André
_pm=P['pmichiel']['id'];_s=S['pmichiel'];CP.setdefault(_pm,dict(n='Pietro MICHIEL',s=0,c='Par remariage',b='Hardy',ro=_s['r'],ne=_s['vie'][0],de=_s['vie'][2],st='Prouvé',pq=_s.get('pq',''),m=_s.get('m',''),k=SL['pmichiel']))
for i,v in CP.items():
    if S[ID[i]].get('ha'):v['h']=1
E=[e for e in E if not(e[2]==P['yvette']['id'] and 'Coopérateurs' in e[5])]
for a,q,k,t,l,x in [
 (1826,'24 août 1826','jbh','Naissance',"Nogent-l'Artaud",''),(1829,'23 octobre 1829','bourgogne','Naissance','Saint-Eugène',''),
 (1851,'15 avril 1851','jbh','Mariage','Saint-Eugène','Avec Marie Louise BOURGOGNE'),(1851,'15 avril 1851','bourgogne','Mariage','Saint-Eugène','Avec Germain Jean Baptiste HARDY'),
 (1851,'10 août 1851','jbh','Naissance d’un enfant','Château-Thierry','Marie'),(1857,'6 février 1857','jbh','Naissance d’un enfant','La Chapelle-sur-Chézy','Julie Georgina'),
 (1864,'14 avril 1864','jbh','Naissance d’un enfant','Blesmes','Émile Ernest'),
 (1906,'1906','emileh','Résidence','Saulchery','Hameau du Pont, rue du Fort, garçon laitier'),(1906,'1906','bourniche','Résidence','Saulchery','Hameau du Pont, rue du Fort, avec son mari'),
 (1909,'23 juillet 1909','renelh','Naissance','Montmirail',''),(1909,'23 juillet 1909','emileh','Naissance d’un enfant','Montmirail','René Lucien'),
 (1911,'1911','renelh','Résidence','Montmirail','8, la Chaussée, chez ses parents, à 2 ans'),(1911,'1911','emileh','Résidence','Montmirail','8, la Chaussée, garçon laitier'),(1911,'1911','bourniche','Résidence','Montmirail','8, la Chaussée, avec son mari'),
 (1926,'1926','renelh','Résidence','Saulchery','Au Pont, Route Nationale, opticien, chez sa mère'),(1930,'12 juillet 1930','renelh','Mariage','Saulchery','Avec Paulette Suzanne GIVRE'),
 (1936,'1936','renelh','Résidence','Saulchery','Au Pont, Route Nationale, mécanicien au Silicate de Nogent-l’Artaud'),(1971,'1er août 1971','renelh','Décès','Nice',''),
 (1919,'1919-1920','henrih','Résidence','Château-Thierry','12, rue de Fère'),(1920,'1920','michiel','Résidence','Château-Thierry','12, rue de Fère, à la naissance d’André'),
 (1921,'1921','emileh','Résidence','Saulchery','Dans la Grande Rue, vigneron'),(1921,'1921','bourniche','Résidence','Saulchery','Dans la Grande Rue, avec son mari'),(1921,'1921','renelh','Résidence','Saulchery','Dans la Grande Rue, chez ses parents'),
 (1931,'1931','bourniche','Résidence','Saulchery','Au Pont, rue Haute, veuve, nourrice'),(1931,'1931','renelh','Résidence','Saulchery','Au Pont, rue Haute, mécanicien, chez sa mère'),
 (1939,'Avant la guerre','hardya','Souvenir de famille','Château-Thierry','Coiffeur. Aucun document ne le prouve'),
 (1954,'vers 1954','hardya','Souvenir de famille','Roubaix','Rue Galvani, vers 1954-1958. Aucun document ne le prouve'),
 (1954,'vers 1954','yvette','Souvenir de famille','Roubaix','Rue Galvani, vers 1954-1958. Aucun document ne le prouve'),
 *[(1958,'vers 1958',k,'Souvenir de famille','Cruas','Reprise des « Coopérateurs », un commerce d’alimentation') for k in('hardya','yvette')]]:
    E.append([a,q,P[k]['id'],t,LIEU[l],x]+([None,1] if t[0]=='S' else []))
# Denise Noël, seconde femme de Maurice Lepreux (demande de Camille, 25/12/2026)
_i=P['denisenoel']['id'];_s=S['denisenoel'];CP[_i]=dict(n='Denise Germaine Rosalie NOËL',s=0,c='Maman',b='Lepreux',ro=_s['r'],ne=_s['vie'][0],de=_s['vie'][2],st='Probable',pq=_s['pq'],m='',k=SL['denisenoel'])
E+=[[1926,'17 juillet 1926',_i,'Naissance',LIEU['Château-Thierry'],''],[1948,'23 février 1948',_i,'Mariage',LIEU['Chierry'],'Avec Maurice Marcel LEPREUX'],[2009,'21 avril 2009',_i,'Décès',LIEU['Château-Thierry'],'']]
# Les ancêtres trouvés le 25/12 et leurs proches : naissances, mariages, vies et décès lus dans l'Excel, que la carte du 24/12 n'a pas
_o={(n,str(dp)):i for i,(n,dp,*_) in enumerate(D['L'])}
def _ou(s):
    m=re.match(r'(.*) \((\w+)\)$',s or '');return _o.get((m[1],m[2])) if m else None
_ne=[k for k,p in P.items() if int(p['id'][1:])>=610 and k not in VIV]
for k in _ne:
    s=S[k];CP[P[k]['id']]=dict(n=f"{P[k]['pre'].split(' (')[0]} {P[k]['nom']}",s=P[k]['s'] or 0,c={'pere':'Papa','mere':'Maman'}.get(s.get('co'),''),b=P[k]['fam'],ro=s['r'],ne=s['vie'][0],de=s['vie'][2],st={'prouve':'Prouvé','probable':'Très probable'}.get(s['st'],'À documenter'),pq=s.get('pq',''),m=s.get('m',''),k=SL[k])
def _an(q):
    m=re.search(r'\d{4}',q or '');return int(m[0]) if m else 0
_dj={(e[2],e[3],e[0]) for e in E};_pl={x for k in _ne for x in(k,P[k].get('pere'),P[k].get('mere')) if x}|{b for k in _ne for b,_ in CPL.get(k,[]) if b}|{x for x,p in P.items() if {p['pere'],p['mere']}&set(_ne)}
def _aj(q,k,t,l,x=''):
    a=_an(q)
    if t in('Naissance','Décès') and (q or '')[:1] in '<>':return
    if a and k in P and k not in VIV and P[k]['id'] in CP and _ou(l) is not None and (P[k]['id'],t,a) not in _dj:E.append([a,clair(date(q)) if t!='Résidence' or re.fullmatch(r'\d{4}-(0\d|1[0-2])(-\d\d)?',q) else q,P[k]['id'],t,_ou(l),TYP(x)]);_dj.add((P[k]['id'],t,a))
for k in _pl:
    _aj(P[k]['ne'],k,'Naissance',P[k]['nel']);_aj(P[k]['de'],k,'Décès',P[k]['del_'])
    for b,r in CPL.get(k,[]):
        if b and b not in VIV:_aj(r[2],k,'Mariage',r[3],f"Avec {P[b]['pre'].split(' (')[0]} {P[b]['nom']}")
for l in ns['R'].strip().split('\n'):
    k,q,li,x=(l.split('|')+['']*4)[:4]
    if k in _pl and (k,q) not in PRV and 'Naissance de Claude' not in x and 'selon la famille' not in x:_aj(q.replace('<','avant '),k,'Résidence',li,x)
E.sort(key=lambda e:e[0] or 9999)
D['lig']=[*D['lig'][:8],[P[k]['id'] for k in HL],[P[k]['id'] for k in('osmichiel','pmichiel','michiel','hardya')]]
use={e[4] for e in E};new={o:n for n,o in enumerate(sorted(use))}
for e in E:e[4]=new[e[4]]
CD=dict(D,P=CP,E=E,L=[D['L'][o] for o in sorted(use)],lig=[[x for x in l if x in CP] for l in D['lig']],liens={k:v for k,v in D['liens'].items() if k in CP})
CD['liens']={k:[[TYP(re.sub(r'\bCam confirme','La famille confirme',SANS(str(y)))) for y in x] for x in v] for k,v in CD['liens'].items()}
nd={str(l[1]) for l in CD['L']};CD['nd']={k:v for k,v in D['nd'].items() if k in nd};CD['pays']=[[n,alleger(d,2.2)] for n,d in D['pays']]
# Trajet de personnes vivantes, demandé par Camille le 26/12/2026 : prénoms et lien de parenté seulement, jamais de date, ni la naissance de Sylvie
CD['L']=[*CD['L'],['Cernusco sul Naviglio','Italie, près de Milan',1193.6,688.54,'']]
CD['trajets']=[dict(de=next(i for i,l in enumerate(CD['L']) if l[0]=='Portes-lès-Valence'),a=len(CD['L'])-1,f=[4,5,6,7],qui='Claude et Monique, les grands-parents maternels de Camille',t='Ils sont partis de Portes-lès-Valence, dans la Drôme, pour Cernusco sul Naviglio, près de Milan. Souvenir de famille.')]
ec('carte.json',CD)
nb={x:sum(1 for k,o in S.items() if o['st']==x) for x in ST.values()}
ec('arbre.json',dict(p=list(S.values()),q=Q,nb=nb));ec('histoires.json',hi);ec('photos.json',ph);ec('documents.json',DOCS)
# --- contrôle : rien sur les vivants
# interdits.json : mots à ne jamais laisser passer (lieux de personnes vivantes). Gardé hors du repo.
INTERDITS=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'interdits.json')))
def verifier():
    t={f:open(d+f).read() for d in(OUT,SRC+'documents/') for f in os.listdir(d) if f.endswith('.json')};mal=[]
    for k in VIV:
        p=P[k];fl=[]
        if p['ne'] and len(p['ne'])>=10:fl+=[date(p['ne']),p['ne'],'/'.join(p['ne'].split('-')[::-1])]
        pr=p['pre'].split()
        fl+=[f"{x} {nomf(k)}" for x in({pr[0],p['pre']} if nomf(k) not in('',) else [])]+([p['pre']] if len(pr)>1 and pr[0]!='Marie' else [])
        for f,s in t.items():
            for x in fl:
                for m in re.finditer(re.escape(x)+r'(?![\w])',s):
                    c=s[max(0,m.start()-40):m.end()+50]
                    if any(re.search(re.escape(x),aff(j)) for j in P if j not in VIV and aff(j) in s[max(0,m.start()-40):m.end()+40]):continue
                    mal.append((k,f,x,c))
    for x in INTERDITS:
        for f,s in t.items():
            if x=='Cernusco' and f=='carte.json':s=s.replace(json.dumps(CD['L'][-1][0],ensure_ascii=False),'',1).replace(CD['trajets'][0]['t'],'',1)      # le trajet voulu par Camille, et rien d'autre
            for m in re.finditer(re.escape(x),s):
                # un fait daté d'avant 1915, écrit juste avant dans le même enregistrement, ne peut pas concerner un vivant
                av=s[max(0,m.start()-60):m.start()].rsplit('{',1)[-1]
                an=re.findall(r'"(1[5-9]\d\d)(?:-\d\d)*"',av)
                if an and max(map(int,an))<1915:continue
                if x=='Nice (' and '1er août 1971' in s[max(0,m.start()-110):m.start()].rsplit('{',1)[-1]:continue      # la mort de René Lucien Hardi, et rien d'autre
                mal.append(('texte',f,x,s[max(0,m.start()-60):m.end()+60]))
    return mal
mal=verifier()
print('vivants',sorted(VIV));print(len(S),'personnes',nb,len(SOSA),'ancêtres directs',{f:os.path.getsize(OUT+f)//1024 for f in os.listdir(OUT)})
for m in mal:print('!',m)
if mal:sys.exit('Données à corriger avant de mettre en ligne')
import nouveautes;nouveautes.maj()      # la date de chaque ajout, pour la page Nouveautés
