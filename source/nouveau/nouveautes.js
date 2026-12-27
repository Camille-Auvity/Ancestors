// Nouveautés : ce qui a été ajouté au site, jour par jour, avec un tri par famille et par date.
import {P,esc} from './app.js';
const PERIODES=[['Aujourd’hui',n=>n<1],['7 derniers jours',n=>n<7],['30 derniers jours',n=>n<30],['Plus ancien',n=>n>=30]];
const jour=s=>{const[a,m,j]=s.slice(0,10).split('-').map(Number);return new Date(a,m-1,j)};
const dit=(d,o)=>d.toLocaleDateString('fr-FR',o).replace(/\b1 (?=[a-zéû])/,'1er ');
export async function pose(r,x,D){
 const[J,PO,FI]=await Promise.all(['donnees/nouveautes.json','donnees/posters.json','donnees/films.json'].map(D.unefois)),auj=new Date();auj.setHours(0,0,0,0);
 const nb=s=>Math.round((auj-jour(s))/864e5);
 const table={h:D.HIST,d:D.DOCS,a:D.ACTES,p:D.PHOTOS,f:D.FEUILLES,o:PO,v:FI,q:Object.values(P)},T=[];
 for(const k in table)for(const o of table[k]){const v=J.n[k+':'+o.id];if(!v||k==='q'&&o.v||k==='f'&&!o.n||k==='p'&&o.do)continue;
  const g=k==='q'?[o.id]:k==='h'?o.qui:o.p;
  if(v[0]>J.debut)T.push({k,o,g,t:v[0],c:/[hqov]/.test(k)?k:'d'});
  if(v[1])T.push({k,o,g,t:v[1],c:'m'})}
 const femmes=Object.fromEntries(D.ALLIEES.map(a=>[a.n,new Set(Object.values(D.ancetres(a.qui)))]));
 const deFam=(t,f)=>femmes[f]?t.g.some(i=>femmes[f].has(i))||t.k==='h'&&D.famH(t.o).includes(f):t.k==='h'?t.o.fam.includes(f):t.g.some(i=>P[i].f===f);
 const tuile=({k,o})=>D.tuile(k==='a'?{k,id:o.id,t:o.titre,s:o.date,h:'#acte-'+o.id}:{k,id:o.id,t:o.t,s:o.d,h:(k==='d'?'#document-':k==='p'?'#photos-':'#actes-')+o.id});
 const affiche=({o})=>`<a href="#posters"><span class="im"><img src="posters/${o.f}.jpg" alt="" loading="lazy"></span><b>${esc(o.t)}</b><small>À télécharger, PDF</small></a>`;
 const film=({o})=>`<a href="#film"><span class="im"><img src="film/${o.id}-m.jpg" alt="" loading="lazy"></span><b>${esc(o.t)}</b><small>Film de 2 minutes, avec le son</small></a>`;
 const SORTES=[['v','Film',2,film,'vig'],['o','Posters à télécharger',6,affiche,'vig'],['h','Histoires',6,t=>D.carteRecit(t.o),'recits'],['q','Entrés dans l’arbre',12,t=>D.puce(t.o.id),'puces'],['m','Pages de personnes complétées',12,t=>D.puce(t.o.id),'puces'],['d','Documents et photos',12,tuile,'m-mur']];
 let per='';const ouverts=new Set();
 r.innerHTML=`<div class="page nouv"><h1>Nouveautés</h1><p class="intro">Tout ce qui a été ajouté depuis l’ouverture du site, le ${dit(jour(J.debut),{day:'numeric',month:'long',year:'numeric'})}.</p>
 <div class="f-barre">${D.filtre(PERIODES.map(p=>p[0]),'date')}${D.choixFam([...D.NF,'Hardy',...D.ALLIEES.map(a=>a.n)])}<label class="f-fam">Ranger <select aria-label="Ranger" data-tri><option value="">les plus récentes d’abord</option><option value="v">les plus anciennes d’abord</option></select></label></div><p class="m-n" aria-live="polite"></p><div class="n-corps"></div></div>`;
 const fam=r.querySelector('[data-fam]'),tri=r.querySelector('[data-tri]'),co=r.querySelector('.n-corps');
 const trace=()=>{const ok=PERIODES.find(p=>p[0]===per)?.[1],f=fam.value,l=T.filter(t=>(!ok||ok(nb(t.t)))&&(!f||deFam(t,f))),s=tri.value?1:-1,J_={};
  l.sort((a,b)=>s*a.t.localeCompare(b.t)).forEach(t=>(J_[t.t.slice(0,10)]??=[]).push(t));
  r.querySelector('.m-n').textContent=l.length?D.pl(l.length,'nouveauté'):`Rien de nouveau ${f?`pour la famille ${f} `:''}sur cette période. Essayez une période plus longue${f?' ou une autre famille':''}.`;
  co.innerHTML=Object.keys(J_).map(d=>{const n=nb(d),q=n===0?'aujourd’hui':n===1?'hier':n>1?`il y a ${n} jours`:'';
   return`<section class="n-jour"><h2><time datetime="${d}">${dit(jour(d),{weekday:'long',day:'numeric',month:'long',year:'numeric'}).replace(/^./,c=>c.toUpperCase())}</time>${q?` <small>${q}</small>`:''}</h2>${SORTES.map(([c,nom,max,vue,cl])=>{const e=J_[d].filter(t=>t.c===c);if(!e.length)return'';const cle=d+c,tout=ouverts.has(cle)||e.length<=max+2;
    return`<h3>${nom} <small>${e.length}</small></h3><div class="${cl}">${(tout?e:e.slice(0,max)).map(vue).join('')}${cl==='m-mur'?'<i></i>':''}</div>${tout?'':`<button class="b" data-suite="${cle}">Voir les ${e.length-max} autres</button>`}`}).join('')}</section>`}).join('')};
 r.querySelector('.filtres').onclick=e=>{const b=e.target.closest('button');if(!b)return;b.parentNode.querySelectorAll('button').forEach(y=>y.setAttribute('aria-pressed',y===b));per=b.dataset.v;trace()};
 fam.onchange=tri.onchange=trace;
 co.onclick=e=>{const b=e.target.closest('[data-suite]');if(!b)return;const av=b.previousElementSibling.querySelectorAll('a').length,h=b.previousElementSibling.previousElementSibling.textContent,s=[...co.children].indexOf(b.closest('.n-jour'));ouverts.add(b.dataset.suite);trace();
  const t=[...co.children[s].querySelectorAll('h3')].find(y=>y.textContent===h);t?.nextElementSibling.querySelectorAll('a')[av]?.focus({preventScroll:true})};
 trace()}
