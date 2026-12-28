"""Allège les .jpg publiés (images/ et documents/) : même taille en pixels, donc les zones annotées restent justes.
L'original est d'abord gardé dans site/originaux/. Appelé par version.py avant chaque publication : rien à faire à la main.
Un fichier déjà allégé se reconnaît à sa table de quantification ; allege.json évite seulement de tout relire."""
import io,json,os,shutil
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageFilter
try:import mozjpeg_lossless_optimization as mz
except ImportError:mz=None
ICI=os.path.dirname(os.path.abspath(__file__));SRC=ICI+'/../source/';ORIG=ICI+'/../originaux/';VU=ICI+'/allege.json'
def encode(im):
    o=io.BytesIO();im.save(o,'JPEG',quality=55,optimize=True,progressive=True);return o.getvalue()
SEUIL=sum(Image.open(io.BytesIO(encode(Image.new('RGB',(16,16))))).quantization[0])*.97
def un(rel):
    f=SRC+rel;im=Image.open(f)
    if sum(im.quantization[0])>=SEUIL:return rel,os.path.getsize(f)
    o=ORIG+rel;os.makedirs(os.path.dirname(o),exist_ok=True)
    if not os.path.exists(o) or os.path.getsize(o)!=os.path.getsize(f):
        shutil.copyfile(f,o+'.tmp');os.replace(o+'.tmp',o)
    im=im if im.mode=='L' else im.convert('RGB')
    d=encode(im.filter(ImageFilter.GaussianBlur(.45)))
    if mz:d=mz.optimize(d)
    if len(d)<os.path.getsize(f):
        t=f+f'.{os.getpid()}.tmp';open(t,'wb').write(d);os.replace(t,f)
    return rel,os.path.getsize(f)
def main():
    try:vu=json.load(open(VU))
    except Exception:vu={}
    faire=[]
    for r in ('images','documents'):
        for d,_,fs in os.walk(SRC+r):
            for n in fs:
                p=os.path.join(d,n);rel=os.path.relpath(p,SRC)
                if n.endswith('.jpg') and vu.get(rel)!=os.path.getsize(p):faire.append(rel)
    def sur(rel):
        try:return un(rel)
        except Exception as e:print('alleger :',rel,e);return rel,None
    with ThreadPoolExecutor(8) as ex:
        for i,(rel,n) in enumerate(ex.map(sur,faire),1):
            if n:vu[rel]=n
            if i%200==0 or i==len(faire):
                t=VU+f'.{os.getpid()}.tmp';json.dump(vu,open(t,'w'),separators=(',',':'));os.replace(t,VU)
                print('alleger :',i,'/',len(faire),flush=True)
if __name__=='__main__':main()
