// Le livre de famille : un chapitre par famille, du plus ancien au plus proche, avec les sources en notes.
import {P,esc,annees,coul} from './app.js';
const pt=s=>/[.!?»]$/.test(s)?s:s+'.';
export function pose(r,x,D){
 const NOMS=[...D.NF,'Hardy'],deja=new Set();
 const chap=NOMS.map(n=>{const gens=[],notes=[];for(const i of [...D.lignee(n)].reverse()){const p=P[i],l=[i,...(p.u||[]).map(u=>u.k).filter(Boolean)];for(const k of l){if(deja.has(k)||P[k].v||!(P[k].re||[]).length)continue;deja.add(k);if(P[k].pq)notes.push([k,P[k].pq]);gens.push({p:P[k],n:P[k].pq?notes.length:0,ep:k!==i})}}
  const al=D.ALLIEES.find(a=>a.f===n),hs=D.HIST.filter(h=>h.fam.includes(n));return{n,gens,notes,al,hs}});
 r.innerHTML=`<div class="livre"><nav class="l-som" aria-label="Chapitres"><p>Chapitres</p><ol>${chap.map((c,i)=>`<li><button data-c="${i}" style="--c:var(--${c.n})">${c.n}</button></li>`).join('')}</ol></nav>
 <article><header><h1>Le livre de famille</h1><p class="chapo">Toute l’histoire d’un seul tenant : neuf familles, une par chapitre, du plus ancien ancêtre connu jusqu’aux grands-parents de Camille. Les petits chiffres renvoient aux sources, à la fin de chaque chapitre.</p></header>
 ${chap.map((c,i)=>`<section class="l-chap" id="livre-${i}" style="--c:var(--${c.n})"><header><img src="images/noms/${D.FAM[c.n][1]}.jpg" alt="Le nom ${c.n} écrit dans un registre"><div><h2>${c.n}</h2><p>${esc(D.FAM[c.n][0])}</p></div><button class="b" data-copie="${i}">Copier le texte</button></header>
 ${c.gens.map(g=>`<div class="l-p${g.ep?' ep':''}"><h3 style="${coul(g.p)}"><a href="${g.p.so?'#arbre-tout-':'#personne-'}${g.p.id}">${esc(g.p.n)}</a>${annees(g.p)?`<small>${esc(annees(g.p))}</small>`:''}</h3>${g.p.re.map((t,k,a)=>`<p>${esc(t)}${g.n&&k===a.length-1?`<sup><button data-note="${i}-${g.n}" aria-label="Source ${g.n}">${g.n}</button></sup>`:''}</p>`).join('')}</div>`).join('')}
 ${c.al?`<div class="l-p"><h3><a href="#famille-${c.al.id}">La famille ${esc(c.al.n)}</a></h3><p>${esc(c.al.qui_sont)}</p></div>`:''}
 ${c.hs.length?`<p class="l-hist"><b>À lire aussi :</b> ${c.hs.map(h=>`<a href="#histoire-${h.id}">${esc(h.titre)}</a>`).join(', ')}.</p>`:''}
 <details class="l-notes"><summary>Les sources du chapitre</summary><ol>${c.notes.map(([k,t],m)=>`<li id="note-${i}-${m+1}"><b>${esc(P[k].n)}.</b> ${esc(pt(t))}</li>`).join('')}</ol></details></section>`).join('')}</article></div><div id="l-note" role="status" hidden></div>`;
 const bu=r.querySelector('#l-note'),bs=[...r.querySelectorAll('.l-som button')],va=i=>r.querySelector('#livre-'+i).scrollIntoView();
 r.onclick=async e=>{if(!r.querySelector('.livre'))return r.onclick=null;const b=e.target.closest('button');bu.hidden=true;if(!b)return;const d=b.dataset;
  if(d.c)va(d.c);
  else if(d.note){const[i,m]=d.note.split('-'),[k,t]=chap[i].notes[m-1];bu.innerHTML=`<b>${esc(P[k].n)}</b> ${esc(pt(t))}`;bu.hidden=false;const q=b.getBoundingClientRect(),w=bu.offsetWidth;bu.style.left=Math.max(10,Math.min(innerWidth-w-10,q.left-w/2))+scrollX+'px';bu.style.top=q.bottom+scrollY+6+'px'}
  else if(d.copie){const c=chap[d.copie],t=[c.n,D.FAM[c.n][0],'',...c.gens.flatMap(g=>[g.p.n+(annees(g.p)?` (${annees(g.p)})`:''),...g.p.re.map((x,k,a)=>x+(g.n&&k===a.length-1?` [${g.n}]`:'')),'']),'Sources',...c.notes.map(([k,t],m)=>`${m+1}. ${P[k].n}. ${pt(t)}`)].join('\n');try{await navigator.clipboard.writeText(t);b.textContent='Copié'}catch{b.textContent='La copie n’a pas marché'}setTimeout(()=>b.textContent='Copier le texte',2200)}};
 const io=new IntersectionObserver(l=>l.forEach(e=>{if(e.isIntersecting){const i=e.target.id.slice(6);bs.forEach(b=>b.toggleAttribute('aria-current',b.dataset.c===i))}}),{rootMargin:'-20% 0px -70%'});r.querySelectorAll('.l-chap').forEach(s=>io.observe(s));
 const i=NOMS.indexOf(x);if(i>=0)requestAnimationFrame(()=>va(i))}
