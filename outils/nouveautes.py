"""Journal des ajouts du site (donnees/nouveautes.json) : la date où chaque histoire, document, photo ou personne est apparu.
donnees.py l'appelle à la fin. Un ajout prend la date du jour ; une page de personne dont le récit s'allonge prend une date de mise à jour.
Clés : h histoire, d document annoté, a acte, p photo, f papier, o poster, v film, q personne. Les personnes vivantes n'y sont jamais."""
import json,os,re
from datetime import datetime
from zoneinfo import ZoneInfo
ICI=os.path.dirname(os.path.abspath(__file__));SRC=ICI+'/../source/';JOURNAL='donnees/nouveautes.json';TAILLES=ICI+'/nouveautes-tailles.json'
FICHIERS=[('h','donnees/histoires.json'),('d','donnees/documents.json'),('a','actes/liste.json'),('p','donnees/photos.json'),('f','donnees/feuilles.json'),('o','donnees/posters.json'),('v','donnees/films.json')]
SEUIL=30      # lettres en plus dans le récit d'une vie pour parler de page complétée
sans_an=lambda k:re.sub(r'-\d{4}$','',k)
def etat(lit):
    """{clé: longueur du récit}, d'après une fonction qui lit un fichier du site."""
    ar=lit('donnees/arbre.json');ar=ar['p'] if isinstance(ar,dict) else ar
    o={f"{k}:{x['id']}":0 for k,f in FICHIERS for x in lit(f)}
    o.update({'q:'+x['id']:len(' '.join(x.get('re') or [])) for x in ar if not x.get('v')})
    return o
def compare(vu,tailles,o,t):
    """Met le journal à jour : vu = {clé: [ajout, mise à jour ?]}. Une personne dont la date de naissance change garde sa date d'ajout."""
    partis={}
    for k in vu:
        if k not in o and k[0]=='q':partis.setdefault(sans_an(k),k)
    for k,n in o.items():
        if k not in vu:
            v=partis.pop(sans_an(k),None) if k[0]=='q' else None
            vu[k]=vu[v] if v else [t]
            if v:tailles[k]=tailles.get(v,0)
        a=tailles.get(k,0)
        if a and n-a>SEUIL and vu[k][0]!=t:vu[k]=[vu[k][0],t]
        if n:tailles[k]=n
    for k in [k for k in vu if k not in o]:del vu[k];tailles.pop(k,None)
def maj():
    J=json.load(open(SRC+JOURNAL));T=json.load(open(TAILLES));o=etat(lambda f:json.load(open(SRC+f)))
    compare(J['n'],T,o,datetime.now(ZoneInfo('Europe/Paris')).strftime('%Y-%m-%dT%H:%M'))
    json.dump(J,open(SRC+JOURNAL,'w'),separators=(',',':'));json.dump(T,open(TAILLES,'w'),separators=(',',':'))
    d=max(x[-1] for x in J['n'].values());print('nouveautés :',sum(x[0]>J['debut'] for x in J['n'].values()),'ajouts, dernier le',d)
if __name__=='__main__':maj()
