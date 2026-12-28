"""Fait oublier l'ancienne version au navigateur : chaque module et chaque feuille de style porte une marque qui change avec son contenu.
À lancer avant chaque publication ; réécrit source/index.html (importmap et liens des styles)."""
import hashlib,json,os,re
S=os.path.dirname(os.path.abspath(__file__))+'/../source/';m=lambda f:hashlib.md5(open(S+f,'rb').read()).hexdigest()[:8]
h=open(S+'index.html').read();J=sorted(f for f in os.listdir(S+'nouveau') if f.endswith('.js'))
carte='<script type="importmap">'+json.dumps({'imports':{f'./nouveau/{f}':f'./nouveau/{f}?v={m("nouveau/"+f)}' for f in J}},separators=(',',':'))+'</script>\n'
h=re.sub(r'<script type="importmap">.*?</script>\n','',h,flags=re.S)
h=re.sub(r'href="nouveau/(\w+\.css)(\?v=\w+)?"',lambda x:f'href="nouveau/{x[1]}?v={m("nouveau/"+x[1])}"',h)
assert '<script type="module">' in h
open(S+'index.html','w').write(h.replace('<script type="module">',carte+'<script type="module">'))
print('version :',len(J),'modules')
# Poids du site (GitHub Pages : 1 Go) : les images nouvelles sont allégées avant chaque publication.
import sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import alleger;alleger.main()
