// Document dans un récit : image surlignée à gauche, passages expliqués à droite. Toucher un passage le montre en grand.
// La carte de voyage se sert du même bloc : une étape remplace un passage.
import {esc} from './app.js';
const zone=k=>[Math.min(...k.p.map(q=>q[0])),Math.min(...k.p.map(q=>q[1])),Math.max(...k.p.map(q=>q[0])),Math.max(...k.p.map(q=>q[1]))];
const boite=l=>[Math.min(...l.map(b=>b[0])),Math.min(...l.map(b=>b[1])),Math.max(...l.map(b=>b[2])),Math.max(...l.map(b=>b[3]))];
const morceaux=(l,t)=>l.map(m=>typeof m==='string'?esc(m):`<span class="m ${t[m.p]}" role="button" tabindex="0" data-p="${m.p}">${esc(m.t)}</span>`).join('');

// Déplacer doucement la vue vers une boîte, sans déformer
function viseur(svg,plein,apres){
 let v=plein,tour=0;const pose=b=>{v=b;svg.setAttribute('viewBox',[b[0],b[1],b[2]-b[0],b[3]-b[1]].map(n=>n.toFixed(1)).join(' '));apres?.(b)};pose(plein);
 return(b,sec)=>{const n=++tour,de=v,t0=performance.now();if(sec||matchMedia('(prefers-reduced-motion:reduce)').matches)return pose(b);
  const pas=t=>{if(n!==tour)return;const k=Math.min(1,(t-t0)/480),e=1-(1-k)**3;pose(de.map((q,i)=>q+(b[i]-q)*e));if(k<1)requestAnimationFrame(pas)};requestAnimationFrame(pas)}}

function brancher(el,zones,plein,{marge=.12,mini=.36,apres}={}){
 const svg=el.querySelector('.doc-im svg'),vise=viseur(svg,plein,apres),r=(plein[2]-plein[0])/(plein[3]-plein[1]);let choisi='';
 const choisir=id=>{choisi=choisi===id?'':id;el.classList.toggle('choisi',!!choisi);
  el.querySelectorAll('[data-p]').forEach(e=>{const a=e.dataset.p===choisi;e.classList.toggle('actif',a);if(e.matches('.passe'))e.setAttribute('aria-pressed',a)});
  if(!choisi)return vise(plein);
  let[a,b,c,d]=boite(zones[choisi]);const L=plein[2]-plein[0],w=Math.max((c-a)*(1+marge*2),(d-b)*(1+marge*3)*r,L*mini),h=w/r;
  if(w>=L)return vise(plein);
  let x=(a+c-w)/2,y=(b+d-h)/2;x=Math.min(Math.max(x,plein[0]),plein[2]-w);y=Math.min(Math.max(y,plein[1]),plein[3]-h);vise([x,y,x+w,y+h])};
 el.addEventListener('click',e=>{const t=e.target.closest('[data-p]');if(t)choisir(t.dataset.p);else if(e.target.closest('.tout-voir')&&choisi)choisir(choisi)});
 el.addEventListener('keydown',e=>{if((e.key==='Enter'||e.key===' ')&&e.target.matches('span[data-p]')){e.preventDefault();choisir(e.target.dataset.p)}});
 return vise}

export function poserDocument(el,d){
 const[a,b,c,e]=d.cadre,R=(c-a)/(e-b),lim=R>2.4&&innerWidth<=860?2:R,m=((c-a)/lim-(e-b))/2,plein=[a,b-m,c,e+m],t=Object.fromEntries(d.passages.map(p=>[p.id,p.type])),z=Object.fromEntries(d.passages.map(p=>[p.id,p.zones.map(zone)]));
 el.classList.toggle('large',R>2.4);
 el.innerHTML=`<header><h3>${esc(d.titre)}</h3><p class="quand">${esc(d.date)}, ${esc(d.lieu)}</p><p>${esc(d.resume)}</p></header>
 <div class="doc-c"><div class="doc-im" style="--r:${lim.toFixed(3)}"><svg role="img" aria-label="${esc(d.titre)}"><image href="documents/${d.id}-v.jpg" x="${a}" y="${b}" width="${c-a}" height="${e-b}" preserveAspectRatio="none"/>${d.passages.map(p=>p.zones.map(k=>`<polygon class="${p.type}" data-p="${p.id}" points="${k.p.map(q=>q.join()).join(' ')}"/>`).join('')).join('')}</svg><button class="tout-voir">Revoir tout le document</button></div>
 <div class="doc-t"><p class="aide">Touchez une phrase pour la voir de près.</p>${d.passages.map(p=>`<button class="passe" data-p="${p.id}" aria-pressed="false"><b>${esc(p.nom)}</b><span><span class="m ${p.type}">${esc(p.lu)}</span></span>${p.note?`<small>${esc(p.note)}</small>`:''}</button>`).join('')}</div></div>
 <details><summary>Le texte, mot à mot</summary><div class="mot-a-mot">${d.lignes.map(l=>`<p>${morceaux(l,t)}</p>`).join('')}${d.aide?`<p class="aide">${esc(d.aide)}</p>`:''}${d.mots.length?`<dl>${d.mots.map(([m,x])=>`<div><dt>${esc(m)}</dt><dd>${esc(x)}</dd></div>`).join('')}</dl>`:''}</div></details>
 <p class="doc-p"><a href="#document-${d.id}">Ouvrir le document en grand</a><span>Source : ${esc(d.source)}</span></p>`;
 brancher(el,z,plein,R>2.4?{mini:.3}:{})}

export function poserVoyage(el,d){
 const z=Object.fromEntries(d.etapes.map(e=>[e.id,[e.b]])),plein=[0,0,d.w,d.h];
 el.classList.add('voyage');
 el.innerHTML=`<header><h3>${esc(d.titre)}</h3><p>${esc(d.texte)}</p></header>
 <div class="doc-c"><div class="doc-im" style="--r:${(d.w/d.h).toFixed(3)}"><svg role="img" aria-label="${esc(d.titre)}"><rect width="${d.w}" height="${d.h}" fill="#dfeaf0"/><path d="${d.terre}" class="terre"/>${d.routes.map(r=>`<path class="route ${r.c}" d="${r.d}"/>`).join('')}
 ${d.points.map(p=>`<g class="pt" data-x="${p.x}" data-y="${p.y}" ${p.e?`data-p="${p.e}"`:''}>${p.n?`<circle r="12"/><text class="no" y="5">${p.n}</text>`:`<circle r="5" class="petit"/>`}<text class="nom" x="${p.a==='end'?-17:p.a==='middle'?0:17}" y="${p.a==='middle'?p.dy:5}" text-anchor="${p.a||'start'}">${esc(p.nom)}</text></g>`).join('')}</svg><button class="tout-voir">Revoir toute la carte</button></div>
 <ol class="doc-t">${d.etapes.map(e=>`<li><button class="passe" data-p="${e.id}" aria-pressed="false"><b><i class="${e.c}">${e.n}</i>${esc(e.t)}</b><span>${esc(e.q)}</span><small>${esc(e.x)}</small></button></li>`).join('')}</ol></div>`;
 const im=el.querySelector('.doc-im'),pts=[...el.querySelectorAll('.pt')];
 // Les noms et les numéros gardent la même taille à l'écran, quel que soit le zoom
 const taille=b=>{const k=(b[2]-b[0])/(im.clientWidth||900),f=im.clientWidth<560?.8:1,loin=b[2]-b[0]>d.w*.6;im.classList.toggle('loin',loin);im.classList.toggle('petite',im.clientWidth<560);el.style.setProperty('--k',k);pts.forEach(p=>p.setAttribute('transform',`translate(${p.dataset.x} ${p.dataset.y}) scale(${(k*f).toFixed(3)})`))};
 let derniere=plein;brancher(el,z,plein,{marge:.02,mini:.05,apres:b=>taille(derniere=b)});new ResizeObserver(()=>taille(derniere)).observe(im)}
