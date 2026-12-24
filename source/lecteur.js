// Lecteur d'acte : image avec passages surlignés, transcription à côté.
export function ouvrirActe(hote,acte){
hote.innerHTML=`<div class="lecteur">
<section class="table" aria-label="Image de l’acte">
 <div class="vue" id="vue"><div class="feuille" id="feuille"><img id="img" alt="Page du registre"><svg id="svg" aria-hidden="true"></svg></div>
  <div class="outils"><button id="moins" aria-label="Dézoomer">−</button><button id="plus" aria-label="Zoomer">+</button><button id="acte">L’acte</button><button id="page">Page entière</button><button id="nu" aria-pressed="false">Sans surlignage</button></div>
 </div>
 <div class="legende" aria-live="polite"><div><p id="nom"></p><p class="lu" id="lu"></p></div>
  <div class="pas"><button id="avant" aria-label="Passage précédent"><svg viewBox="0 0 24 24"><path d="M15 4 7 12l8 8"/></svg></button><button id="apres" aria-label="Passage suivant"><svg viewBox="0 0 24 24"><path d="m9 4 8 8-8 8"/></svg></button></div>
  <p class="note" id="note"></p></div>
</section>
<article>
 <nav><a href="#actes">Tous les actes</a><span><a id="precedent">Acte précédent</a><a id="suivant">Acte suivant</a></span></nav>
 <h1 id="titre">Lecture de l’acte</h1><p class="quand" id="quand"></p><p id="resume"></p>
 <ul class="cles" id="cles"></ul>
 <h2>Ce qu’on lit</h2>
 <ol class="lignes" id="lignes"></ol><p class="courant" id="signatures"></p>
 <p class="aide" id="aide"></p>
 <p class="aide">L’orthographe est celle de l’acte. […] : texte perdu. (…) : passage non recopié. Entre crochets : lettres complétées, ou lecture incertaine quand il y a un point d’interrogation. Touchez un passage surligné pour le voir sur l’image.</p>
 <h2 id="titreModerne">En français d’aujourd’hui</h2><p class="courant" id="moderne"></p>
 <h2 id="titreMots">Les mots anciens</h2><dl class="apports mots" id="mots"></dl>
 <h2 id="titreApports">Ce que l’acte nous apprend</h2><dl class="apports" id="apports"></dl>
 <div id="gens"></div>
 <h2 id="titreLignee"></h2><ol class="lignee" id="lignee"></ol><p id="ligneeFin"></p>
 <h2>Source</h2><p id="source"></p><p><a id="lien">Voir la page en ligne</a></p>
</article>
</div>`;

const $=i=>hote.querySelector('#'+i),NS='http://www.w3.org/2000/svg';
const vue=$('vue'),feuille=$('feuille'),table=vue.parentElement;
let A,L=[],z=1,x=0,y=0,actif=-1,cadre='acte';
const el=(n,c,t)=>{const e=document.createElement(n);if(c)e.className=c;if(t!=null)e.textContent=t;return e};

// Hauteur de la ligne d'écriture à l'abscisse x (les lignes montent et ondulent)
const base=(l,x)=>{const b=A.bases[l];let i=1;while(i<b.length-1&&x>b[i][0])i++;const[p,q]=[b[i-1],b[i]];return p[1]+(q[1]-p[1])*(x-p[0])/(q[0]-p[0])};
const contour=k=>{if(k.p)return k.p;const[a,b]=k.x,xs=[a,...A.bases[k.l].map(p=>p[0]).filter(v=>v>a&&v<b),b];
 return[...xs.map(v=>[v,base(k.l,v)-58]),...xs.reverse().map(v=>[v,base(k.l,v)+16])]};

const pose=(glisse)=>{feuille.classList.toggle('glisse',!!glisse);feuille.style.transform=`translate(${x}px,${y}px) scale(${z})`};
const borne=v=>Math.min(3,Math.max(.1,v));
const cadrer=(b,marge,glisse,max=3)=>{const W=vue.clientWidth,H=vue.clientHeight,haut=W<560?56:64;
 z=Math.min(max,(W-marge*2)/(b[2]-b[0]),(H-haut-marge)/(b[3]-b[1]));
 x=W/2-z*(b[0]+b[2])/2;y=haut+(H-haut)/2-z*(b[1]+b[3])/2;pose(glisse)};
const zoomer=(f,cx=vue.clientWidth/2,cy=vue.clientHeight/2,glisse)=>{const n=borne(z*f);x=cx-(cx-x)*n/z;y=cy-(cy-y)*n/z;z=n;pose(glisse);cadre=''};
const voirActe=g=>{cadre='acte';cadrer(A.cadre,8,g);y=(vue.clientWidth<560?56:64)+8-z*A.cadre[1];pose(g)},voirPage=g=>{cadre='page';cadrer([0,0,A.largeur,A.hauteur],8,g)};

const choisir=(i,deroule)=>{actif=i;const p=A.passages[i];
 hote.querySelectorAll('[data-p]').forEach(e=>e.classList.toggle('actif',!!p&&e.dataset.p===p.id));
 $('svg').classList.toggle('choisi',!!p);
 $('nom').textContent=p?p.nom:'Passages surlignés';$('lu').textContent=p?`« ${p.lu} »`:'Touchez un passage';
 $('note').textContent=p?p.note:'Sur l’image ou dans le texte. Les flèches les parcourent un par un.';
 if(!p)return;
 cadre='passage';
 const pts=p.zones.flatMap(contour),X=pts.map(v=>v[0]),Y=pts.map(v=>v[1]);
 cadrer([Math.min(...X)-60,Math.min(...Y)-50,Math.max(...X)+60,Math.max(...Y)+50],0,true,1.6);
 if(deroule)document.querySelector(`#lignes [data-p="${p.id}"],#signatures [data-p="${p.id}"]`)?.scrollIntoView({block:'nearest',behavior:'smooth'})};

const texte=(cible,morceaux)=>{for(const m of morceaux){if(typeof m==='string'){cible.append(m);continue}
 const i=A.passages.findIndex(p=>p.id===m.p),b=el('span','m '+A.passages[i].type,m.t);
 b.dataset.p=m.p;b.tabIndex=0;b.setAttribute('role','button');
 b.onclick=()=>choisir(i);b.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();choisir(i)}};cible.append(b)}};

const vider=(...i)=>i.forEach(n=>$(n).replaceChildren());
const demarrer=()=>{
 vider('svg','lignes','signatures','moderne','apports','mots','lignee','cles');
 Object.entries(A.cles).forEach(([t,n])=>{if(!A.passages.some(p=>p.type===t))return;const li=el('li');li.append(el('i',t),n);$('cles').append(li)});
 $('lignes').className='lignes'+(A.numeros===false?' sans':'');$('aide').textContent=A.aide||'';$('aide').hidden=!A.aide;
 if(A.doc){$('acte').textContent='Le passage';$('titreApports').textContent='Ce que ce document nous apprend';$('titreMots').textContent='Les mots à connaître'}
 $('titreMots').hidden=!A.mots.length;$('titreLignee').hidden=!A.lignee.length;$('titreApports').hidden=!A.apports.length;
 $('titreModerne').hidden=!A.moderne.length;$('lien').parentElement.hidden=!A.lien;if(A.lien)$('lien').href=A.lien;
 $('titre').textContent=A.titre;$('quand').textContent=`${A.date}, ${A.lieu}`;$('resume').textContent=A.resume;$('source').textContent=A.source;$('ligneeFin').textContent=A.ligneeFin;$('titreLignee').textContent=A.ligneeTitre;
 feuille.style.width=A.largeur+'px';feuille.style.height=A.hauteur+'px';$('img').src=A.image;$('img').alt=`Page du registre : ${A.titre}, ${A.date}`;
 const s=$('svg');s.setAttribute('viewBox',`0 0 ${A.largeur} ${A.hauteur}`);
 A.passages.forEach((p,i)=>p.zones.forEach(k=>{const g=document.createElementNS(NS,'polygon');g.setAttribute('points',contour(k).map(v=>v.join()).join(' '));g.setAttribute('class',p.type);g.dataset.p=p.id;g.dataset.i=i;s.append(g)}));
 A.lignes.forEach(l=>{const li=el('li'),d=el('span');texte(d,l);li.append(d);$('lignes').append(li)});
 if(A.signatures.length)$('signatures').append('Signé : ');texte($('signatures'),A.signatures);texte($('moderne'),A.moderne);
 A.apports.forEach(a=>{const d=el('div');d.append(el('dt','',a.statut),el('dd','',a.texte));$('apports').append(d)});
 A.mots.forEach(([m,t])=>{const d=el('div');d.append(el('dt','',m),el('dd','',t));$('mots').append(d)});
 A.lignee.forEach(([n,d],i)=>{const li=el('li',i===A.personne?'ici':'');li.append(el('b','',n),el('span','',d));$('lignee').append(li)});
 choisir(-1);voirActe();
};
const taille=new ResizeObserver(()=>{if(!A||!vue.clientWidth)return;if(cadre==='acte')voirActe();else if(cadre==='page')voirPage();else if(cadre==='passage')choisir(actif)});taille.observe(vue);

$('plus').onclick=()=>zoomer(1.4,undefined,undefined,true);$('moins').onclick=()=>zoomer(1/1.4,undefined,undefined,true);
$('acte').onclick=()=>{choisir(-1);voirActe(true)};$('page').onclick=()=>{choisir(-1);voirPage(true)};
$('nu').onclick=e=>{const n=$('svg').classList.toggle('nu');e.target.setAttribute('aria-pressed',n)};
const aller=d=>{const n=A.passages.length;choisir(actif<0?(d>0?0:n-1):(actif+d+n)%n,innerWidth>860)};
$('avant').onclick=()=>aller(-1);$('apres').onclick=()=>aller(1);
addEventListener('keydown',e=>{if(!vue.isConnected||e.target.matches('input'))return;if(e.key==='ArrowRight')aller(1);if(e.key==='ArrowLeft')aller(-1);if(e.key==='Escape'){choisir(-1);voirActe(true)}});

// Glisser, pincer, molette
const doigts=new Map();let bouge=0,cible=null;
const ecart=()=>{const[a,b]=[...doigts.values()];return[Math.hypot(a.x-b.x,a.y-b.y),(a.x+b.x)/2,(a.y+b.y)/2]};
const pos=e=>{const r=vue.getBoundingClientRect();return{x:e.clientX-r.left,y:e.clientY-r.top}};
vue.addEventListener('pointerdown',e=>{if(e.target.closest('.outils'))return;if(!doigts.size){bouge=0;cible=e.target}vue.setPointerCapture(e.pointerId);doigts.set(e.pointerId,pos(e));vue.classList.add('tient')});
vue.addEventListener('pointermove',e=>{const p=doigts.get(e.pointerId);if(!p)return;const n=pos(e);
 if(doigts.size===1){bouge+=Math.abs(n.x-p.x)+Math.abs(n.y-p.y);doigts.set(e.pointerId,n);if(bouge>6){x+=n.x-p.x;y+=n.y-p.y;cadre='';pose()}}
 else{const[d0,mx,my]=ecart();doigts.set(e.pointerId,n);const[d1,nx,ny]=ecart();x+=nx-mx;y+=ny-my;bouge=99;zoomer(d1/d0,nx,ny)}});
const lacher=e=>{if(!doigts.delete(e.pointerId))return;if(!doigts.size){vue.classList.remove('tient');if(e.type==='pointerup'&&bouge<=6&&cible?.dataset.i)choisir(+cible.dataset.i,innerWidth>860)}};
vue.addEventListener('pointerup',lacher);vue.addEventListener('pointercancel',lacher);
vue.addEventListener('wheel',e=>{if(!A)return;e.preventDefault();const p=pos(e);zoomer(Math.exp(-e.deltaY*(e.ctrlKey?.01:.0015)),p.x,p.y)},{passive:false});


A=acte;demarrer();
}
