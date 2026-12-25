"""Vignettes et proportions pour le mur de documents (images/mur, donnees/mur.json). À relancer après donnees.py."""
import json,os
from PIL import Image
S=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../source');os.chdir(S)
J=lambda f:json.load(open(f))
r={}
def vig(src,dst):
    if os.path.exists(dst) and os.path.getmtime(dst)>=os.path.getmtime(src):
        w,h=Image.open(dst).size;return round(w/h,3)
    im=Image.open(src);im.draft('RGB',(900,900));im=im.convert('RGB');im.thumbnail((760,560));im.save(dst,quality=74);return round(im.width/im.height,3)
for a in J('actes/liste.json'):r['a-'+a['id']]=vig(J(f"actes/{a['id']}.json")['image'],f"images/mur/a-{a['id']}.jpg")
for d in J('donnees/documents.json'):r['d-'+d['id']]=vig(f"documents/{d['id']}-v.jpg",f"images/mur/d-{d['id']}.jpg")
for f in J('donnees/feuilles.json'):
    if f.get('n'):
        w,h=Image.open(f"images/feuilles/{f['id']}-m.jpg").size;r['f-'+f['id']]=round(w/h,3)
json.dump(r,open('donnees/mur.json','w'),separators=(',',':'));print(len(r),min(r.values()),max(r.values()))
