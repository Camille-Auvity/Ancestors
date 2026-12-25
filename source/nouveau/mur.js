// Le mur de documents : tout ce que le site montre, en images ou en liste.
import {P,esc} from './app.js';
const an=s=>{const m=String(s||'').match(/\b1[5-9]\d\d\b|\b20[0-2]\d\b/);return m?+m[0]:0};
const RG=[['Recensements',/recensement|Zoé|cabaret|père inconnu/i],['Mariages',/mariage/i],['Naissances',/naissance|baptême/i],['Décès',/décès|mort de/i],['Armée',/militaire|journal|campagne|décoré|cérémonie|lettre|liste|soldat|camp\b|bataillon|Victor est blessé|sacrifiés|attaque|compagnie d’Henri|haut de la page|père cherche|Quinze ans|Je jure|Légion|fiche d|berger absent|faible complexion|nom connu|trop petit|fils de tisserand|ajourné|frère aîné|exempté/i],['Maisons',/./]];
const PH={Lieux:'Photos de lieux',Guerres:'Armée',Prisonniers:'Armée','Légion d’honneur':'Armée'};
export function pose(r,x,D){
 const T=[...D.DOCS.map(d=>({k:'d',id:d.id,t:d.t,s:d.d,l:d.l,h:'#document-'+d.id,p:d.p,a:an(d.d),n:1,g:RG.find(g=>g[1].test(d.t))[0]})),
  ...D.ACTES.map(a=>({k:'a',id:a.id,t:a.titre,s:a.date,l:a.lieu,h:'#acte-'+a.id,p:a.p,a:a.annee,n:1,g:D.genre(a)})),
  ...D.PHOTOS.filter(f=>!f.do).map(f=>({k:'p',id:f.id,t:f.t,s:f.d,l:f.l,h:'#photos-'+f.id,p:f.p,a:an(f.d),g:PH[f.c]||'Photos de lieux'})),
  ...D.FEUILLES.map(f=>({k:'f',id:f.id,t:f.t,s:f.d,l:f.l,h:'#actes-'+f.id,p:f.p,a:f.a||an(f.d),g:D.GF[f.g]||(f.g==='Plan'?'Maisons':'Tables'),v:!f.n}))].sort((a,b)=>(a.a||9999)-(b.a||9999)||a.t.localeCompare(b.t));
 const G=['Naissances','Mariages','Décès','Recensements','Armée','Maisons','Photos de lieux','Tables'];let g='',f='',q='',vue=x==='liste'?'liste':'mur',lus=false;
 r.innerHTML=`<div class="page mur-page"><div class="m-tete"><h1>Documents</h1><div class="choix" role="group"><button data-m="mur" aria-pressed="${vue==='mur'}">En images</button><button data-m="liste" aria-pressed="${vue==='liste'}">En liste</button></div></div><p class="intro">${T.length} pages de registres, fiches, plans et photos, de ${T[0].a} à nos jours. ${T.filter(t=>t.n).length} sont annotées : on touche une phrase, elle s’éclaire sur la page.</p>
 <div class="m-barre"><input class="barre" type="search" placeholder="Un nom, un village, une année" aria-label="Filtrer les documents"><label>Famille <select aria-label="Famille"><option value="">Toutes</option>${[...D.NF,'Hardy'].map(n=>`<option>${n}</option>`).join('')}</select></label><label class="coche"><input type="checkbox"> Annotés seulement</label></div>${D.filtre(G,'g')}<p class="m-n" aria-live="polite"></p><div class="m-corps"></div></div>`;
 const co=r.querySelector('.m-corps'),n=r.querySelector('.m-n');
 const trace=()=>{const m=D.nu(q).split(/\s+/).filter(Boolean),l=T.filter(t=>(!g||t.g===g)&&(!lus||t.n)&&(!f||t.p.some(i=>P[i].f===f))&&(!m.length||(t.c??=D.nu(`${t.t} ${t.l||''} ${t.s||''} ${t.p.map(i=>P[i].n).join(' ')}`),m.every(w=>t.c.includes(w)))));
  n.textContent=l.length?D.pl(l.length,'document'):'Rien ne correspond. Essayez seulement un nom de famille ou un village.';
  if(vue==='liste'){co.innerHTML=l.length?`<ol class="m-liste">${l.map(t=>`<li><a href="${t.h}"${t.k==='p'||t.k==='f'?` data-photo="${t.id}"`:''}><time>${t.a||'?'}</time><b>${esc(t.t)}</b><span>${esc(t.k==='p'?t.s:[t.s,t.l].filter(Boolean).join(', '))}</span><em>${t.n?'annoté':t.v?'référence seule':''}</em></a></li>`).join('')}</ol>`:'';return}
  let s=0;const b={};l.filter(t=>!t.v).forEach(t=>(b[t.a?Math.floor(t.a/50)*50:9999]??=[]).push(t));
  co.innerHTML=Object.keys(b).map(k=>`<section><h2>${k==='9999'?'Sans date':`${k} à ${+k+49}`}</h2><div class="m-mur">${b[k].map(D.tuile).join('')}<i></i></div></section>`).join('')+(l.some(t=>t.v)?`<p>${D.pl(l.filter(t=>t.v).length,'autre papier ne peut pas être montré','autres papiers ne peuvent pas être montrés')} ici. Leur référence est dans la liste.</p>`:'')};
 r.querySelector('.barre').oninput=e=>{q=e.target.value;trace()};r.querySelector('select').onchange=e=>{f=e.target.value;trace()};r.querySelector('.coche input').onchange=e=>{lus=e.target.checked;trace()};
 r.querySelector('.filtres').onclick=e=>{const b=e.target.closest('button');if(!b)return;b.parentNode.querySelectorAll('button').forEach(y=>y.setAttribute('aria-pressed',y===b));g=b.dataset.v;trace()};
 r.querySelector('.choix').onclick=e=>{const m=e.target.dataset.m;if(!m)return;vue=m;r.querySelectorAll('[data-m]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.m===m));history.replaceState(null,'',m==='liste'?'#documents-liste':'#documents');trace()};
 trace()}
