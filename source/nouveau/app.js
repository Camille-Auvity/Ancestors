// Site « Les murmures du passé » : routes, pages et recherche. Données fabriquées par outils/donnees.py.
import {eventail,arbreProche,arbreVivant,flou} from './arbre.js';
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
export const esc=s=>String(s??'').replace(/[&<>"']/g,c=>'&#'+c.charCodeAt()+';').replace(/ (?=[:;?!»])|(?<=«) /g,'\u00a0');
const lire=f=>fetch(f).then(r=>{if(!r.ok)throw Error(f+' '+r.status);return r.json()});
const vu={},unefois=f=>vu[f]??=lire(f).catch(e=>{delete vu[f];throw e});
const [A,HIST,PHOTOS,ACTES,FOND,DOCS,ALLIEES,FEUILLES,MUR]=await Promise.all(['donnees/arbre.json','donnees/histoires.json','donnees/photos.json','actes/liste.json','donnees/fond.json','donnees/documents.json','donnees/alliees.json','donnees/feuilles.json','donnees/mur.json'].map(unefois)).catch(()=>{$('#contenu').innerHTML='<p class="att">Le site ne s’est pas chargé. Vérifiez la connexion, puis rechargez la page.</p>';return[]});
export const P=Object.fromEntries(A.p.map(p=>[p.id,p])),SOSA=Object.fromEntries(A.p.filter(p=>p.so).map(p=>[p.so,p.id]));
export const HA=Object.fromEntries(A.p.filter(p=>p.ha).map(p=>[p.ha,p.id]));
const ENF={};A.p.forEach(p=>[p.pe,p.me].forEach(q=>q&&(ENF[q]??=[]).push(p.id)));
export const enfants=id=>(ENF[id]||[]).sort((a,b)=>(P[a].a||9999)-(P[b].a||9999));
export const fratrie=id=>{const p=P[id],s=new Set([...(ENF[p.pe]||[]),...(ENF[p.me]||[])]);s.delete(id);return[...s].sort((a,b)=>(P[a].a||9999)-(P[b].a||9999))};
const photo=Object.fromEntries(PHOTOS.map(p=>[p.id,p])),acte=Object.fromEntries(ACTES.map(a=>[a.id,a])),hist=Object.fromEntries(HIST.map(h=>[h.id,h])),doc=Object.fromEntries(DOCS.map(d=>[d.id,d]));
export const HISTO=id=>hist[id];
// Récit où un document est montré
const recitDe=id=>HIST.find(h=>h.corps.some(([t,v])=>t==='d'&&v===id));
export const ico=n=>`<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="${{
 accueil:'M3 11 12 4l9 7M6 9.5V20h12V9.5',arbre:'M12 21v-6M12 15c-5 0-8-2-8-6 0-3 3-5 8-6 5 1 8 3 8 6 0 4-3 6-8 6M12 15V9M12 12l3-2.500',carte:'M12 21s7-6.500 7-12A7 7 0 0 0 5 9c0 5.500 7 12 7 12zM9.500 9a2.500 2.500 0 1 0 5 0 2.500 2.500 0 1 0-5 0',histoires:'M12 6c-2-1.500-5-2-9-2v14c4 0 7 .5 9 2 2-1.500 5-2 9-2V4c-4 0-7 .5-9 2zM12 6v14',menu:'M4 7h16M4 12h16M4 17h16',loupe:'M4 10.500a6.500 6.500 0 1 0 13 0 6.500 6.500 0 1 0-13 0M15.500 15.500 21 21',
 familles:'M5 8a3 3 0 1 0 6 0 3 3 0 1 0-6 0M2 20c0-4 2.500-6 6-6s6 2 6 6M14.500 5.500a3 3 0 1 1 1 5.500M17 14c3 .5 5 2.500 5 6',photos:'M3 5h18v14H3zM3 16l5-5 4 4 3-3 6 6M15 9h.01',actes:'M6 3h9l4 4v14H6zM9 11h7M9 15h7M9 7h3',preuves:'M12 3l8 3v6c0 5-3.500 8-8 9-4.500-1-8-4-8-9V6zM8.500 12l2.500 2.500 4.500-5',
 prouve:'M3 12a9 9 0 1 0 18 0 9 9 0 1 0-18 0M8 12.500l3 3 5.500-6.500',probable:'M3 12a9 9 0 1 0 18 0 9 9 0 1 0-18 0M8 13c1.500-2 3-2 4-1s2.500 1 4-1',incertain:'M3 12a9 9 0 1 0 18 0 9 9 0 1 0-18 0M9.500 9.500c0-3 5-3 5 0 0 2-2.500 2-2.500 4M12 16.500v.01',attente:'M3 12a9 9 0 1 0 18 0 9 9 0 1 0-18 0M12 7v5l3.500 2',droite:'m9 5 7 7-7 7',haut:'m5 15 7-7 7 7',tout:'M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5M12 9a3 3 0 1 0 0 6 3 3 0 1 0 0-6',plein:'M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5',ferme:'M6 6l12 12M18 6 6 18',chronologie:'M3 12h18M7 12V7M12 12v6M17 12V5M7 5h.01M12 20h.01M17 3h.01',documents:'M8 3h8l4 4v11H8zM4 7v14h12M11 11h6M11 14h6',livre:'M5 4h12a2 2 0 0 1 2 2v14H7a2 2 0 0 1-2-2zM5 18a2 2 0 0 1 2-2h12M9 8h6'}[n]}"/></svg>`;
export const STATUT={prouve:'Prouvé par un acte',probable:'Très probable',incertain:'Pas prouvé',attente:'Acte attendu'};
export const annees=p=>p.v?'':p.a&&p.z&&p.vie[2][0]!=='e'?`${/^v/.test(p.vie[0])?'vers ':''}${p.a} – ${/^a/.test(p.vie[2])?'avant ':''}${p.z}`:p.a?(p.s==='F'?'née ':'né ')+(/^v/.test(p.vie[0])?'vers ':'en ')+p.a:p.z?(/^e/.test(p.vie[2])?`en vie en ${p.z}`:/^a/.test(p.vie[2])?`mort${p.s==='F'?'e':''} avant ${p.z}`:`mort${p.s==='F'?'e':''} en ${p.z}`):'dates inconnues';
export const coul=p=>`--c:var(--${p.f})`;
const puce=(id,x='')=>`<a class="puce" style="${coul(P[id])}" href="#personne-${id}">${esc(P[id].n)} <small>${esc(x||annees(P[id]))}</small></a>`;
const min=s=>s?s[0].toLowerCase()+s.slice(1):s;
const pl=(n,s,p=s+'s')=>`${n} ${n>1?p:s}`;

const FAM={Auvity:['Paysans du Cher, de l’Allier et de la Creuse. Six frères partis en 1914.','auvity-cotineau-1851'],Floquet:['De Vijon à La Cellette. L’ancêtre Jean s’est marié quatre fois.','floquet-geoffroy-1890'],Beaujard:['Toujours autour de Bussière-Saint-Georges, depuis Martin, né vers 1665.','rene-1734'],Rapinat:['Des maçons de la Creuse. Trois frères partis à la guerre, un seul n’est pas revenu.','silvestre-1826'],
Velay:['Vignerons à Vienne, tisserands à Orange, cheminots à Avignon.','antoine-roch-velay-1827'],Volle:['Paysans, tailleur et cabaretier dans la montagne ardéchoise.','volle-beydon-1873'],Lepreux:['Des fermes de la Brie et de l’Aisne aux lampes du chemin de fer.','louis-lepreux-1884'],Desjardins:['De Hordain, dans le Nord, à l’Aisne. Un soldat de Napoléon.','jean-baptiste-desjardins-1890'],
Hardy:['La famille d’André, le second mari d’Yvette. Pour Monique, la grand-mère de Camille, c’est la sienne.','hardy','la fiche de la Croix-Rouge d’Henri Hardy, vers 1918']};
const NF=Object.keys(FAM).slice(0,8),SF=n=>8+NF.indexOf(n);
const lignee=n=>{const o=[];if(n==='Hardy'){let i=HA[1];while(i){o.push(i);i=P[i].pe}return o}let s=SF(n);while(SOSA[s]){o.push(SOSA[s]);s*=2}return o};

// Les familles des femmes : AL[id], leurs ancêtres (carte numérotée 1, 2, 3...), et leur lignée directe
export const AL=Object.fromEntries(ALLIEES.map(a=>[a.id,a]));
const ancetres=id=>{const o={},f=(i,n)=>{o[n]=i;if(P[i].pe)f(P[i].pe,2*n);if(P[i].me)f(P[i].me,2*n+1)};f(id,1);return o};
const ligneeAl=a=>{const o=[];let i=a.qui;while(i){o.push(i);i=P[i].pe||P[i].me;if(i&&!P[i].n.replace(' (père)','').replace(' (grand-père)','').endsWith(a.n))i=0}return o};
const preA=a=>{const p=P[a.qui];return p.c==='Marie'?p.n.replace(' '+a.n,''):p.c},de=x=>(/^[AEÉIOUYH]/.test(x)?'d’':'de ')+x;
const deQui=a=>`La famille ${de(preA(a))}, femme de ${P[a.mari].c} ${a.f}`;

const PAGES=[['','Arbre','arbre'],['familles','Familles','familles'],['carte','Carte','carte'],['chronologie','Chronologie','chronologie'],['histoires','Histoires','histoires'],['documents','Documents','documents'],['livre','Livre','livre'],['preuves','Est-ce sûr ?','preuves']];
$('#menu').innerHTML=`<a class="marque" href="#accueil">Les murmures du passé</a><ul>${PAGES.map(([r,n])=>`<li><a data-r="${r}" href="#${r||'accueil'}">${n}</a></li>`).join('')}</ul><button class="loupe" data-cherche aria-label="Chercher">${ico('loupe')}<span>Chercher</span></button>`;
$('#bas').innerHTML=['','carte','chronologie','documents'].map(r=>PAGES.find(p=>p[0]===r)).map(([r,n,i])=>`<a data-r="${r}" href="#${r||'accueil'}">${ico(i)}${n}</a>`).join('')+`<button data-plus>${ico('menu')}Tout</button>`;
$('#pages').innerHTML=PAGES.map(([r,n,i])=>`<a href="#${r||'accueil'}">${ico(i)}${n}</a>`).join('')+'<button class="b" data-ferme>Fermer</button>';

// Petite carte de France avec des points
const miniCarte=(ids,{tout}={})=>{const pts=[...new Set(ids)].map(i=>FOND.L[i]).filter(Boolean);if(!pts.length)return'';
 const X=pts.map(p=>p[2]),Y=pts.map(p=>p[3]);let w=Math.max(Math.max(...X)-Math.min(...X)+90,Math.max(...Y)-Math.min(...Y)+90,230),cx=(Math.max(...X)+Math.min(...X))/2,cy=(Math.max(...Y)+Math.min(...Y))/2;
 if(tout){w=1130;cx=670;cy=640}const f=w/420,b=[],R=[['Paris',652,338],['Lyon',843,680],['Marseille',892,953],['Bordeaux',418,800],['Lille',705,130],['Bourges',654,565]];
 const pose=(x,y,l)=>{for(const[dx,dy,a]of[[8,5,'start'],[-8,5,'end'],[0,-9,'middle'],[0,20,'middle']]){const L=l*7.4*f,x0=x+dx*f-(a==='end'?L:a==='middle'?L/2:0),y0=y+dy*f-13*f,q=[x0,y0,x0+L,y0+16*f];if(x0<cx-w/2||x0+L>cx+w/2||b.some(c=>q[0]<c[2]&&q[2]>c[0]&&q[1]<c[3]&&q[3]>c[1]))continue;b.push(q);return[x+dx*f,y+dy*f,a]}};
 pts.forEach(p=>b.push([p[2]-6*f,p[3]-6*f,p[2]+6*f,p[3]+6*f]));
 const t=(n,x,y,g)=>{const q=pose(x,y,n.length);return q?`<text x="${q[0]}" y="${q[1]}" text-anchor="${q[2]}" font-size="${(g?15:13.5)*f}" ${g?'font-weight="700"':'fill="#6a7075"'} stroke="#fff" stroke-width="${3*f}" paint-order="stroke">${esc(n)}</text>`:''};
 return`<svg class="mini" viewBox="${cx-w/2} ${cy-w/2} ${w} ${w}" preserveAspectRatio="xMidYMid slice" role="img" aria-label="Carte : ${esc(pts.map(p=>p[0]).join(', '))}"><rect x="-2000" y="-2000" width="5000" height="5000" fill="#dfeaf0"/><g fill="#fbfbf9" stroke="#cfd4d2" stroke-width="${f*.8}">${FOND.dep.map(d=>`<path d="${d[1]}"/>`).join('')}</g><g fill="var(--encre)">${tout?'':pts.map(p=>t(p[0],p[2],p[3],1)).join('')+R.filter(r=>!pts.some(p=>p[0]===r[0])&&Math.abs(r[1]-cx)<w/2&&Math.abs(r[2]-cy)<w/2).map(r=>`<circle cx="${r[1]}" cy="${r[2]}" r="${2.5*f}" fill="#8b9195"/>`+t(...r)).join('')}</g><g fill="#c23a55" stroke="#fff" stroke-width="${1.5*f}">${pts.map(p=>`<circle cx="${p[2]}" cy="${p[3]}" r="${(tout?6:6.5)*f}"/>`).join('')}</g></svg>`};
const lieuxDe=ids=>ids.flatMap(i=>(P[i].e||[]).map(e=>e.p).filter(x=>x!=null));

const vigActe=id=>{const a=acte[id];return`<a href="#acte-${id}"><span class="im"><img src="images/noms/${id}.jpg" alt="" loading="lazy"></span><b>${esc(a.titre)}</b><small>${esc(a.date)}</small></a>`};
const feuille=Object.fromEntries((FEUILLES||[]).map(f=>[f.id,f]));
const carteActe=id=>{const a=acte[id];return`<a href="#acte-${id}"><span class="im"><img src="images/noms/${id}.jpg" alt="" loading="lazy"></span><b>${esc(a.titre)}</b><small>${esc([a.date,a.lieu].filter(Boolean).join(', '))}</small>${a.re?`<p>${esc(a.re)}</p>`:''}<span class="lien">Lire mot à mot</span></a>`};
const vigFeuille=f=>`<a href="#actes-${f.id}" data-photo="${f.id}"><span class="im${f.n?'':' vide'}">${f.n?`<img src="images/feuilles/${f.id}-m.jpg" alt="" loading="lazy">`:`<span>${esc(f.l||f.t)}</span>`}</span><b>${esc(f.t)}</b><small>${esc([f.d,f.l].filter(Boolean).join(', '))}</small></a>`;
const figFeuille=f=>`<a class="lire papier" href="#actes-${f.id}" data-photo="${f.id}">${f.n?`<img src="images/feuilles/${f.id}-m.jpg" alt="" loading="lazy">`:''}<span><b>${esc(f.t)}</b>${esc([f.d,f.l].filter(Boolean).join(', ')||'La page entière')}</span></a>`;
const parAnnee=l=>[...l].sort((a,b)=>!a.n-!b.n||(a.g==='Table')-(b.g==='Table')||(a.a||9999)-(b.a||9999));
const lesFeuilles=(l,t)=>l.length?`<h2>${t}</h2><p class="intro">Les pages telles qu’elles sont, pas encore recopiées mot à mot.</p><div class="vig">${parAnnee(l).map(vigFeuille).join('')}</div>`:'';
const vigPhoto=id=>{const f=photo[id];return`<a href="#photos-${id}" data-photo="${id}"><span class="im"><img src="images/photos/${id}-m.jpg" alt="" loading="lazy"></span><b>${esc(f.t)}</b><small>${esc(f.d)}</small></a>`};
const vigDoc=d=>`<a href="#document-${d.id}"><span class="im"><img src="documents/${d.id}-v.jpg" alt="" loading="lazy"></span><b>${esc(d.t)}</b><small>${esc(d.d)}</small></a>`;
const carteRecit=h=>`<a href="#histoire-${h.id}"><img src="images/photos/${h.img}-m.jpg" alt="" loading="lazy"><b>${esc(h.titre)}</b><small>${esc(h.quand)}, ${esc(h.fam.join(', '))}</small><p>${esc(h.chapo)}</p></a>`;
const carteFam=n=>`<a class="fam" style="--c:var(--${n})" href="#famille-${n}"><span class="encre"><img src="images/noms/${FAM[n][1]}.jpg" alt="Le nom ${n} écrit dans un registre"></span><div><b>${n}</b><span>${FAM[n][0]}</span></div></a>`;
const carteAl=a=>`<a class="fam" style="--c:var(--${a.f})" href="#famille-${a.id}"><span class="encre"><img src="images/noms/famille-${a.id}.jpg" alt="Le nom ${esc(a.n)} écrit dans un registre" loading="lazy"></span><div><b>${esc(a.n)}</b><span class="qui">${esc(deQui(a))}</span><span>${esc(a.q)}</span></div></a>`;
const lesAlliees=()=>`<h2 id="alliees">Les familles des huit arrière-arrière-grands-mères</h2><p class="intro">Huit femmes ont épousé un Auvity, un Floquet, un Beaujard, un Rapinat, un Velay, un Volle, un Lepreux ou un Desjardins. Elles avaient aussi leur famille. La couleur est celle de la famille de leur mari.</p><div class="cote-t">Du côté du père de Camille</div><div class="familles">${ALLIEES.slice(0,4).map(carteAl).join('')}</div><div class="cote-t">Du côté de sa mère</div><div class="familles">${ALLIEES.slice(4).map(carteAl).join('')}</div>`;
const deuxCotes=()=>`<div class="cote-t">Du côté du père de Camille</div><div class="familles">${NF.slice(0,4).map(carteFam).join('')}</div><div class="cote-t">Du côté de sa mère</div><div class="familles">${NF.slice(4).map(carteFam).join('')}</div><div class="cote-t">La famille de cœur de sa grand-mère Monique</div><div class="familles">${carteFam('Hardy')}</div>`;
// Fin de la chaîne d'une famille : l'arrière-grand-parent, puis les grands-parents, les parents et Camille
const maillon=(i,note,f)=>`<li class="proche${f?' flou':''}" style="${coul(P[i])}"><a href="#personne-${i}"><b>${esc(P[i].n)}</b><small>${esc(note)}</small></a></li>`;
const descente=n=>{const o=[];if(n==='Hardy'){const y=SOSA[15],m=SOSA[7];o.push(maillon(y,'Femme d’André, arrière-grand-mère de Camille',flou(y,m)),maillon(m,'Fille d’Yvette, grand-mère de Camille. Les Hardy sont sa famille'),maillon(SOSA[3],`Mère de Camille, avec ${P[SOSA[2]].c}`))}
 else for(let s=SF(n)>>1;s>1;s>>=1){const i=SOSA[s];o.push(maillon(i,`${P[i].r}, avec ${P[SOSA[s^1]].c}`))}
 const e=fratrie(SOSA[1])[0];o.push(maillon(SOSA[1],e?`Avec ${P[e].c}, sa sœur jumelle`:''));return o.join('')};

const V={};
V['']=()=>arbreVivant('');
export const accueilVolet=()=>{const nb=A.p.length;return`<div class="v-accueil"><p class="v-mode">Touchez un nom : sa vie s’ouvre ici. Pincez ou faites rouler la molette pour vous approcher.</p>
 <button class="champ" data-cherche>${ico('loupe')}Un prénom, un nom, un village</button>
 <h2>Les familles</h2><div class="v-fam">${NF.map(n=>`<a style="--c:var(--${n})" href="#famille-${n}">${n}</a>`).join('')}<a style="--c:var(--Hardy)" href="#famille-Hardy">Hardy</a></div>
 <h2>Par où commencer ?</h2><a class="v-une" href="#histoire-six-freres"><img src="images/photos/zossen-m.jpg" alt=""><b>${esc(hist['six-freres'].titre)}</b><span>${esc(hist['six-freres'].chapo)}</span></a>
 <ul class="v-portes"><li><a href="#chronologie"><b>La chronologie</b><span>Quatre siècles sur une seule ligne</span></a></li><li><a href="#carte"><b>La carte</b><span>Les villages, année par année</span></a></li><li><a href="#documents"><b>Le mur de documents</b><span>${ACTES.length+DOCS.length+FEUILLES.length+PHOTOS.length} actes, fiches, plans et photos</span></a></li><li><a href="#livre"><b>Le livre de famille</b><span>À lire du début à la fin, avec ses sources</span></a></li><li><a href="#arbre-cam"><b>De proche en proche</b><span>L’arbre un parent à la fois, avec frères et sœurs</span></a></li></ul>
 <p class="v-vrai">${ico('prouve')}<span>${A.nb.prouve} liens sur ${nb} sont prouvés par un acte. Les autres ont un bord en pointillé. <a href="#preuves">Voir comment c’est vérifié</a></span></p></div>`};
// La fiche qui s'ouvre à côté de l'arbre
const versArbre=i=>P[i].so?`#arbre-tout-${i}`:`#personne-${i}`;
const puceA=(id,x='')=>puce(id,x).replace(`#personne-${id}`,versArbre(id));
const nomLu=id=>(P[id].ac||[]).find(a=>acte[a]&&acte[a].p[0]===id);
export const fiche=id=>{const p=P[id],n=nomLu(id),ch=[];for(let s=p.so;s>=1;s>>=1)ch.push(SOSA[s]);
 const ac=(p.ac||[]).filter(a=>acte[a]),ds=DOCS.filter(d=>d.p.includes(id)),fl=FEUILLES.filter(f=>f.p.includes(id)),ph=(p.ph||[]).filter(i=>!doc[photo[i].do]),nd=ac.length+ds.length+fl.length+ph.length;
 const bl=(t,l)=>l.length?`<h3>${t}</h3><div class="puces">${l.join('')}</div>`:'',en=enfants(id),fr=fratrie(id);
 const vie=p.v?`<p>Les personnes vivantes n’apparaissent que par leur prénom et leur lien avec Camille.</p>`:`${(p.re||[]).map(t=>`<p>${esc(t)}</p>`).join('')}<ol class="v-dates">${(p.e||[]).filter(e=>!e.x||!p.re).map(e=>`<li><time>${esc(e.a||'Date inconnue')}</time><span>${esc(e.q)}${e.l?`, ${esc(e.l)}`:''}</span></li>`).join('')||'<li><span>On ne connaît ni ses dates ni ses villages. Son nom vient d’un acte de ses enfants.</span></li>'}</ol>${p.hi?`<h3>Dans quelle histoire ?</h3><ul class="v-hist">${p.hi.map(h=>`<li><a href="#histoire-${h}"><img src="images/photos/${hist[h].img}-m.jpg" alt="" loading="lazy"><b>${esc(hist[h].titre)}</b></a></li>`).join('')}</ul>`:''}`;
 const fam=bl('Ses parents',[p.pe,p.me].filter(Boolean).map(i=>puceA(i)))+bl((p.u||[]).length>1?'Ses mariages':p.s==='F'?'Son mari':'Sa femme',(p.u||[]).map(u=>u.k?puceA(u.k,[u.t,u.l].filter(Boolean).join(', ')):`<span class="puce">${esc(u.n||'Nom inconnu')} <small>${esc(u.t||'')}</small></span>`))+bl('Ses enfants',en.map(i=>puceA(i)))+bl('Ses frères et sœurs',fr.map(i=>puceA(i)));
 const pap=`<div class="v-papiers">${ds.map(d=>tuile({k:'d',id:d.id,t:d.t,s:d.d,h:'#document-'+d.id})).join('')}${ac.map(a=>tuile({k:'a',id:a,t:acte[a].titre,s:acte[a].date,h:'#acte-'+a})).join('')}${fl.filter(f=>f.n).map(f=>tuile({k:'f',id:f.id,t:f.t,s:f.d,h:'#actes-'+f.id})).join('')}${ph.map(i=>tuile({k:'p',id:i,t:photo[i].t,s:photo[i].d,h:'#photos-'+i})).join('')}</div>`;
 const ong=[['vie','Sa vie',vie],...(fam?[['fam','Sa famille',fam]]:[]),...(nd?[['doc',`Ses papiers <small>${nd}</small>`,pap]]:[])];
 return`<article class="v-fiche" style="${coul(p)}"><a class="v-ferme" href="#accueil">${ico('ferme')}Tout l’arbre</a>
 ${n?`<a class="v-encre" href="#acte-${n}"><img src="images/noms/${n}.jpg" alt="Son nom écrit dans l’acte de ${acte[n].annee}"><small>Son nom dans l’acte de ${acte[n].annee}</small></a>`:''}
 <h2>${esc(p.n)}</h2><p class="v-qui">${esc([annees(p),p.m].filter(Boolean).join('. '))}</p>
 ${ch.length>1?`<nav class="v-voie" aria-label="De ${esc(p.c)} à Camille"><p>${esc(p.r)}</p>${ch.map((i,k)=>k?`<a href="#arbre-tout-${i}">${esc(P[i].c)}</a>`:`<b>${esc(P[i].c)}</b>`).join(ico('droite'))}</nav>`:''}
 ${p.v?'':`<details class="v-preuve ${p.st}"><summary>${ico(p.st)}${STATUT[p.st]}</summary><p>${esc(p.pq||'')}</p></details>`}
 <div class="v-onglets" role="tablist">${ong.map(([k,t],i)=>`<button role="tab" data-onglet="${k}" aria-selected="${!i}">${t}</button>`).join('')}</div>
 ${ong.map(([k,,h],i)=>`<div data-pan="${k}"${i?' hidden':''}>${h}</div>`).join('')}
 <div class="boutons"><a class="b plein" href="#personne-${id}">Toute sa page</a><a class="b" href="#arbre-${id}">Ses proches</a>${lieuxDe([id]).length?`<a class="b" href="#carte-${id}">Sur la carte</a>`:''}</div></article>`};
const imgT=o=>o.k==='a'||o.k==='d'?`images/mur/${o.k}-${o.id}.jpg`:o.k==='f'?`images/feuilles/${o.id}-m.jpg`:`images/photos/${o.id}-m.jpg`;
const ratio=o=>Math.min(2.6,Math.max(.62,o.k==='p'?photo[o.id].w/photo[o.id].h:MUR[o.k+'-'+o.id]||1));
const tuile=o=>`<a class="tuile" style="--r:${ratio(o).toFixed(2)}" href="${o.h}"${o.k==='p'||o.k==='f'?` data-photo="${o.id}"`:''}><span><img src="${imgT(o)}" alt="" loading="lazy"></span><b>${esc(o.t)}</b><small>${esc(o.s||'')}</small></a>`;

V.familles=()=>({t:'Familles',h:`<div class="page"><h1>Les familles</h1><p class="intro">Les huit premières sont celles des arrière-grands-parents de Camille. La neuvième, les Hardy, est entrée dans la famille par un mariage. Au-dessus de chaque nom, la façon dont un curé ou un maire l’a écrit.</p>${deuxCotes()}${lesAlliees()}</div>`});
// La maison d'abord, puis les récits où passe un ancêtre de cette famille
const hsA=(a,ps)=>HIST.filter(h=>h.id==='maisons-'+a.id.toLowerCase()||h.qui.some(i=>ps.includes(i))).sort((x,y)=>(y.id==='maisons-'+a.id.toLowerCase())-(x.id==='maisons-'+a.id.toLowerCase()));
V.alliee=a=>{const o=ancetres(a.qui),ids=[...new Set(Object.values(o))],set=new Set(ids),l=ligneeAl(a),haut=l[l.length-1],q=P[a.qui],m=P[a.mari],ac=ACTES.filter(x=>x.p.some(i=>set.has(i)&&i!==a.qui)),g=Math.max(...Object.keys(o).map(n=>31-Math.clz32(n))),petit=innerWidth<=860,sur=ids.filter(i=>P[i].st==='prouve').length,ps=ids.filter(i=>i!==a.qui),vieux=ps.reduce((x,i)=>P[i].a&&(!x||P[i].a<P[x].a)?i:x,0);
 return{t:a.n,h:`<div class="bandeau" style="--c:var(--${a.f})"><div class="page"><div><h1>${esc(a.n)}</h1><p>${esc(deQui(a))}. ${esc(a.q)}</p><div class="boutons"><a class="b plein" href="#personne-${a.qui}">La page ${esc(de(q.c))}</a><a class="b" href="#famille-${a.f}">La famille ${a.f}</a></div></div><div><img class="encre" src="images/noms/famille-${a.id}.jpg" alt=""><small>Le nom dans un acte de ${acte[a.img].annee}</small></div></div></div>
 <div class="page"><h2 style="margin-top:0">Qui sont-ils ?</h2><p class="intro">${esc(a.qui_sont)}</p><p>${pl(ps.length,'ancêtre retrouvé','ancêtres retrouvés')} dans cette famille, dont ${ids.filter(i=>i!==a.qui&&P[i].st==='prouve').length} avec un acte à l’appui.${vieux?` La plus ancienne date connue est celle de <a href="#personne-${vieux}">${esc(P[vieux].n)}</a>, ${P[vieux].s==='F'?'née':'né'} ${/^v/.test(P[vieux].vie[0])?'vers':'en'} ${P[vieux].a}.`:''}</p>
 <div class="faits">${a.faits.map(([t,x])=>`<section><h3>${esc(t)}</h3><p>${esc(x)}</p></section>`).join('')}</div>
 <div class="deux"><section><h2 style="margin-top:0">${esc(de(P[haut].c).replace(/^d/,'D'))} à Camille</h2><ol class="chaine" style="--c:var(--${a.f})">${[...l].reverse().map((i,x,t)=>`<li class="${flou(i,t[x+1]||P[a.mari]&&enfants(a.qui).find(e=>P[e].so)||i)?'flou':''}"><a href="#personne-${i}"><b>${esc(P[i].n)}</b><small>${esc([annees(P[i]),P[i].m,P[i].vie?.[1]].filter(Boolean).join(', ')||P[i].r)}</small></a></li>`).join('')}${maillon(SOSA[P[a.qui].so>>1],`Enfant ${de(q.c)} et de ${m.c} ${a.f}`)}${descente(a.f)}</ol></section>
 <aside>${miniCarte(lieuxDe(ids))}<p class="aide-fig">Les villages où l’on a trouvé la famille.</p></aside></div>
 <h2>L’arbre ${esc(de(q.c))}</h2><div class="petit-arbre">${eventail({gens:Math.min(g,petit?3:4),petit,part:o,couleur:a.f})}<p class="aide-fig">${esc(q.c)} est en bas. Au-dessus, ses parents, puis leurs parents.${g>(petit?3:4)?' L’arbre continue plus haut : ouvrez une page pour remonter.':''} Un bord en pointillé : lien très probable, pas encore prouvé.</p></div>
 ${hsA(a,ps).map(carteRecit).join('').replace(/^(.+)$/s,'<h2>Leurs histoires</h2><div class="recits">$1</div>')}
 ${ac.length?`<h2>${pl(ac.length,'acte')} à lire</h2><div class="vig noms">${ac.map(x=>vigActe(x.id)).join('')}</div>`:''}
 ${lesFeuilles(FEUILLES.filter(f=>f.p.some(i=>set.has(i)&&i!==a.qui)),'Les autres papiers')}
 <h2>Ce qui reste à trouver</h2><p>${esc(a.doutes)}</p></div>`}};
V.famille=n=>{if(AL[n])return V.alliee(AL[n]);if(!FAM[n])return;const al=ALLIEES.find(a=>a.f===n);const l=lignee(n),haut=l[l.length-1],ac=ACTES.filter(a=>a.famille===n),hs=HIST.filter(h=>h.fam.includes(n)),ph=PHOTOS.filter(f=>f.p.some(i=>P[i].f===n));
 return{t:n,h:`<div class="bandeau" style="--c:var(--${n})"><div class="page"><div><h1>${n}</h1><p>${FAM[n][0]}</p></div><div><img class="encre" src="images/noms/${FAM[n][1]}.jpg" alt=""><small>Le nom dans ${FAM[n][2]||`un acte de ${acte[FAM[n][1]].annee}`}</small></div></div></div>
 <div class="page"><div class="deux"><section><h2 style="margin-top:0">${esc(de(P[haut].c).replace(/^d/,'D'))} à Camille</h2><ol class="chaine" style="--c:var(--${n})">${[...l].reverse().map((i,x,t)=>`<li class="${flou(i,t[x+1]||(n==='Hardy'?i:SOSA[SF(n)>>1]))?'flou':''}"><a href="#personne-${i}"><b>${esc(P[i].n)}</b><small>${esc([annees(P[i]),P[i].m,P[i].vie?.[1]].filter(Boolean).join(', ')||P[i].r)}</small></a></li>`).join('')}${descente(n)}</ol><div class="boutons"><a class="b plein" href="#arbre-${l[0]}">${ico('arbre')}Voir dans l’arbre</a></div></section>
 <aside>${miniCarte(lieuxDe(l))}${n==='Hardy'?'':`<div class="boutons"><a class="b" href="#carte-famille-${n}">Suivre sur la grande carte</a></div>`}</aside></div>
 ${n==='Hardy'?`<h2>Le petit arbre des Hardy</h2><div class="petit-arbre">${eventail({gens:innerWidth>860?5:3,petit:innerWidth<=860,hardy:1})}<p class="aide-fig">André est en bas. Au-dessus, ses parents, puis leurs parents. Touchez un nom pour ouvrir sa page.</p></div>`:''}
 ${al?`<h2>La famille ${esc(de(preA(al)))}, la femme de ${esc(P[al.mari].c)}</h2><div class="familles seule">${carteAl(al)}</div>`:''}
 ${hs.length?`<h2>Leurs histoires</h2><div class="recits">${hs.map(carteRecit).join('')}</div>`:''}
 ${ph.length?`<h2>Photos et documents</h2><div class="vig">${ph.map(f=>vigPhoto(f.id)).join('')}</div>`:''}
 ${ac.length?`<h2>${pl(ac.length,'acte')} à lire</h2><div class="vig noms">${ac.map(a=>vigActe(a.id)).join('')}</div>`:''}
 ${lesFeuilles(FEUILLES.filter(f=>f.p.some(i=>P[i].f===n)),ac.length?'Les autres papiers':'Les papiers de la famille')}</div>`}};

V.personne=id=>{const p=P[id];if(!p)return;const ac=(p.ac||[]).filter(a=>acte[a]),sien=ac.find(a=>acte[a].p[0]===id),fr=fratrie(id),en=enfants(id),ep=(p.u||[]),ds=DOCS.filter(d=>d.p.includes(id)),ph=(p.ph||[]).filter(i=>!doc[photo[i].do]);
 const fl=FEUILLES.filter(f=>f.p.includes(id)),q=A.q.filter(x=>x.k===id),par=[p.pe,p.me].filter(Boolean),bloc=(t,h)=>h?`<h3>${t}</h3><div class="puces">${h}</div>`:'';
 const stt=p.v?'':`<section class="preuve ${p.st}">${ico(p.st)}<b>${STATUT[p.st]}</b><p>${esc(p.pq||'')}${sien?` <a href="#acte-${sien}">Lire l’acte</a>`:''}</p></section>`;
 return{t:p.n,h:`<div class="bandeau" style="${coul(p)}"><div class="page"><div><h1>${esc(p.n)}</h1><p>${esc(p.r)}.${p.m?` ${esc(p.m)}.`:''}</p><div class="boutons"><a class="b plein" href="${p.so?`#arbre-tout-${id}`:`#arbre-${id}`}">${ico('arbre')}Voir dans l’arbre</a>${p.so?`<a class="b" href="#arbre-${id}">Ses proches</a>`:''}${lieuxDe([id]).length?`<a class="b" href="#carte-${id}">${ico('carte')}Voir sur la carte</a>`:''}${ALLIEES.filter(a=>a.qui===id).map(a=>`<a class="b" href="#famille-${a.id}">La famille ${esc(a.n)}</a>`).join('')}</div></div>${sien?`<div><a href="#acte-${sien}"><img class="encre" src="images/noms/${sien}.jpg" alt="Son nom écrit dans l’acte"></a><small>Son nom dans l’acte de ${acte[sien].annee}</small></div>`:''}</div></div>
 <div class="page"><div class="deux"><section>${p.v?`<p class="intro">Les personnes vivantes n’apparaissent que par leur prénom et leur lien avec Camille.</p>`:`<h2 style="margin-top:0">Sa vie</h2>${p.re?`<div class="recit-vie">${p.re.map(t=>`<p>${esc(t)}</p>`).join('')}</div><h3 class="frise-t">Date par date</h3>`:''}<ol class="vie-ligne">${(p.e||[]).map(e=>`<li${e.x?' class="autour"':''}><time>${esc(e.a||'Date inconnue')}${e.g?`<small>${esc(e.g)}</small>`:''}</time><div><b>${esc(e.q)}</b>${e.l?`, ${esc(e.l)}`:''}${e.d?`<p>${esc(e.d)}</p>`:''}</div></li>`).join('')||'<li><time>?</time><div>On ne connaît ni ses dates ni ses villages. Son nom vient d’un acte de ses enfants.</div></li>'}</ol>${p.no?`<p>${esc(p.no)}</p>`:''}`}
 <div class="proches">${bloc('Ses parents',par.map(i=>puce(i)).join(''))}${bloc(p.s==='F'?'Son mari':'Sa femme',ep.map(u=>u.k?puce(u.k,[u.t,u.l].filter(Boolean).join(', ')||annees(P[u.k])):`<span class="puce">${esc(u.n||'Nom inconnu')} <small>${esc([u.t,u.l].filter(Boolean).join(', '))}</small></span>`).join('')).replace('Son mari',ep.length>1?'Ses mariages':'Son mari').replace('Sa femme',ep.length>1?'Ses mariages':'Sa femme')}${bloc('Ses enfants',en.map(i=>puce(i)).join(''))}${bloc('Ses frères et sœurs',fr.map(i=>puce(i)).join(''))}</div></section>
 <aside>${stt}${q.map(x=>`<p><a href="#preuves">${esc(x.t)}</a></p>`).join('')}<div style="margin-top:22px">${miniCarte(lieuxDe([id]))}</div></aside></div>
 ${p.ec||p.ch?`<div class="reste">${p.ec?`<section><h2>Les papiers se contredisent</h2>${p.ec.map(([q,a,b,g])=>`<div class="ecart"><h3>${esc(q)}</h3><ul><li>${esc(a)}</li><li>${esc(b)}</li></ul><p><b>On garde :</b> ${esc(g)}</p></div>`).join('')}</section>`:''}${p.ch?`<section><h2>Ce qu’on cherche encore</h2>${p.ch.map(([q,b,s])=>`<div class="ecart"><h3>${esc(q)}</h3><p>${esc(b)}${/[.!?]$/.test(b)?'':'.'}</p><p><b>${esc(s)}</b></p></div>`).join('')}</section>`:''}</div>`:''}
 ${p.hi?`<h2>Dans quelle histoire ?</h2><div class="recits">${p.hi.map(h=>carteRecit(hist[h])).join('')}</div>`:''}
 ${ds.length?`<h2>Documents à lire mot à mot</h2><div class="vig">${ds.map(vigDoc).join('')}</div>`:''}
 ${ph.length?`<h2>Photos et ${ds.length?'autres pièces':'documents'}</h2><div class="vig">${ph.map(vigPhoto).join('')}</div>`:''}
 ${ac.length?`<h2>Les actes où l’on parle ${p.s==='F'?'d’elle':'de lui'}</h2><div class="vig noms res">${ac.map(carteActe).join('')}</div>`:''}
 ${lesFeuilles(fl,ac.length?'Les autres papiers':`Les papiers où l’on parle ${p.s==='F'?'d’elle':'de lui'}`)}</div>`}};

V.arbre=id=>/^(tout|fait-|en-\d)/.test(id)?arbreVivant(id==='tout'?'':id):arbreProche(P[id]?id:'cam');

V.histoires=()=>({t:'Histoires',h:`<div class="page"><h1>Histoires de famille</h1><p class="intro">Des vies racontées à partir des archives. À la fin de chaque récit, on dit ce qui est écrit noir sur blanc et ce qu’on suppose.</p><div class="recits">${HIST.map(carteRecit).join('')}</div></div>`});
V.histoire=id=>{const h=hist[id];if(!h)return;const i=HIST.indexOf(h),s=HIST[(i+1)%HIST.length];
 return{t:h.titre,h:`<div class="page"><header class="recit-tete"><div><h1>${esc(h.titre)}</h1><p class="chapo">${esc(h.chapo)}</p></div>${h.img.startsWith('acte-')?`<figure><a href="#acte-${h.img.slice(5)}"><img src="images/photos/${h.img}-m.jpg" alt=""></a><figcaption>${esc(acte[h.img.slice(5)].titre)}, ${esc(acte[h.img.slice(5)].date)}. <a href="#acte-${h.img.slice(5)}">Lire l’acte, mot à mot</a></figcaption></figure>`:`<figure><a href="#photos-${h.img}" data-photo="${h.img}"><img src="images/photos/${h.img}.jpg" alt="${esc(photo[h.img].t)}"></a><figcaption>${esc(photo[h.img].t)}. ${esc(photo[h.img].l)}</figcaption></figure>`}</header><article class="recit">
 ${h.corps.filter(c=>c[0]==='h').length>3?`<nav class="sommaire" aria-label="Dans cette histoire">${h.corps.filter(c=>c[0]==='h').map(([,v],i)=>`<button data-chap="${i}">${esc(v)}</button>`).join('')}</nav>`:''}
 ${h.corps.map(([t,v])=>t==='t'?`<p class="t">${esc(v)}</p>`:t==='h'?`<h2>${esc(v)}</h2>`:t==='d'?`<section class="doc" data-doc="${v}"><p class="att">Ouverture du document…</p></section>`:t==='v'?`<section class="doc" data-voyage="${v}"><p class="att">Ouverture de la carte…</p></section>`:t==='i'?`<figure><a href="#photos-${v}" data-photo="${v}"><img src="images/photos/${v}${photo[v].w>photo[v].h?'':'-m'}.jpg" alt="" loading="lazy"></a><figcaption>${esc(photo[v].t)}. ${esc(photo[v].l)}</figcaption></figure>`:t==='f'?figFeuille(feuille[v]):`<a class="lire" href="#acte-${v}"><img src="images/noms/${v}.jpg" alt=""><span><b>${esc(acte[v].titre)}</b>${esc(acte[v].date)}, à lire mot à mot</span></a>`).join('')}
 <div class="sur ${h.suppose?'':'un'}"><div><h2>Ce qui est sûr</h2><p>${esc(h.sur)}</p></div>${h.suppose?`<div><h2>Ce qui ne l’est pas tout à fait</h2><p>${esc(h.suppose)}</p></div>`:''}</div>
 <div class="proches"><h3>Les personnes de cette histoire</h3><div class="puces">${h.qui.map(i=>puce(i)).join('')}</div></div></article>
 <h2>L’histoire suivante</h2><a class="recit-une" href="#histoire-${s.id}"><img src="images/photos/${s.img}-m.jpg" alt=""><div><h3>${esc(s.titre)}</h3><p>${esc(s.chapo)}</p></div></a></div>`,
 apres:async(r,encore,y)=>{const chap=$('.sommaire',r);if(chap)chap.onclick=e=>{const b=e.target.closest('button');if(b)$$('.recit>h2',r)[b.dataset.chap].scrollIntoView({behavior:'smooth'})};
  const l=$$('[data-doc],[data-voyage]',r);if(!l.length)return;const m=await import('./document.js');
  await Promise.all(l.map(async e=>{const d=await unefois(e.dataset.doc?`documents/${e.dataset.doc}.json`:`donnees/voyage-${e.dataset.voyage}.json`);if(encore())e.dataset.doc?m.poserDocument(e,d):m.poserVoyage(e,d)}));
  if(y&&encore())scrollTo(0,y)}}};
V.document=id=>{const d=doc[id];if(!d)return;const h=recitDe(id),s=h?h.corps.filter(c=>c[0]==='d').map(c=>c[1]):[id],i=s.indexOf(id);
 return{t:d.t,h:'<p class="att">Ouverture du document…</p>',apres:async(r,encore)=>{const[m,a]=await Promise.all([import('./lecteur.js'),unefois(`documents/${id}.json`)]);if(!encore())return;m.ouvrirActe(r,a);
 const n=$('.lecteur nav a',r);if(h){n.href='#histoire-'+h.id;n.textContent=`L’histoire : ${h.titre}`}else{n.href='#photos';n.textContent='Photos et documents'}
 [['precedent',s[i-1],'Document précédent'],['suivant',s[i+1],'Document suivant']].forEach(([k,b,t])=>{const e=$('#'+k,r);e.hidden=!b;e.textContent=t;if(b)e.href='#document-'+b});
 $('#gens',r).innerHTML=`<h2>Les personnes liées</h2><div class="puces">${d.p.map(x=>puce(x)).join('')}</div>`}}};

const filtre=(noms,quoi)=>`<div class="filtres" data-f="${quoi}">${['Tout',...noms].map((n,i)=>`<button aria-pressed="${!i}" data-v="${i?esc(n):''}">${esc(n)}</button>`).join('')}</div>`;
V.photos=id=>{const cat=[...new Set(PHOTOS.map(f=>f.c))];return{t:'Photos et documents',h:`<div class="page"><h1>Photos et documents</h1><p class="intro">Des cartes postales, des lettres et des papiers d’archives. Aucun visage de la famille n’a encore été reconnu sur ces images.</p>${filtre(cat,'photos')}<div class="mur">${PHOTOS.map(f=>`<a href="#photos-${f.id}" data-photo="${f.id}" data-c="${esc(f.c)}"><span class="coupe"><img src="images/photos/${f.id}-m.jpg" width="${f.w}" height="${f.h}" alt="" loading="lazy"></span><b>${esc(f.t)}</b><small>${esc(f.d)}</small></a>`).join('')}</div></div>`,
 apres:r=>{$('.filtres',r).onclick=e=>{const b=e.target.closest('button');if(!b)return;$$('button',b.parentNode).forEach(x=>x.setAttribute('aria-pressed',x===b));$$('.mur a',r).forEach(a=>a.hidden=b.dataset.v&&a.dataset.c!==b.dataset.v)};if(photo[id])ouvrePhoto(id)}}};
const GF={Naissance:'Naissances',Mariage:'Mariages','Décès':'Décès',Recensement:'Recensements','Armée':'Armée',Maison:'Maisons'};
const genre=a=>/^(Bapt|Naiss)/.test(a.titre)?'Naissances':/^(Mar|Rem)/.test(a.titre)?'Mariages':/^(Déc|Inh|Sép)/.test(a.titre)?'Décès':'Recensements';
V.actes=id=>({t:'Actes',h:`<div class="page"><h1>Les actes</h1><p class="intro">${ACTES.length} pages de registres, de ${Math.min(...ACTES.map(a=>a.annee))} à ${Math.max(...ACTES.map(a=>a.annee))}. Ouvrez-en une : les passages importants sont surlignés, et le texte est recopié à côté. Plus bas, ${FEUILLES.length} autres papiers, pas encore recopiés. Certains ne peuvent pas être montrés ici.</p><input class="barre" type="search" placeholder="Un nom, un village, une année" aria-label="Filtrer les actes">${filtre(['Naissances','Mariages','Décès','Recensements','Armée','Maisons'],'genre')}<ol class="actes"></ol><h2>Les autres papiers</h2><div class="vig" id="feuilles"></div><p id="feuilles-non" hidden>Aucun autre papier ne correspond.</p></div>`,
 apres:r=>{let g='',q='';const l=$('.actes',r),tri=[...ACTES].sort((a,b)=>a.annee-b.annee),
 trace=()=>{const m=nu(q).split(/\s+/).filter(Boolean),y=parAnnee(FEUILLES.filter(f=>(!g||GF[f.g]===g||f.g==='Table'&&nu(f.t).includes(nu(g)))&&m.every(w=>nu(`${f.t} ${f.l||''} ${f.d||''} ${f.p.map(i=>P[i].n).join(' ')}`).includes(w)))),x=tri.filter(a=>(!g||genre(a)===g)&&m.every(w=>nu(`${a.titre} ${a.lieu} ${a.date} ${a.famille}`).includes(w)));l.innerHTML=x.map(a=>`<li><a style="--c:var(--${a.famille})" href="#acte-${a.id}"><time>${a.annee}</time><span class="mot"><img src="images/noms/${a.id}.jpg" alt="" loading="lazy"></span><span><b>${esc(a.titre)}</b><small>${esc(a.date)}, ${esc(a.lieu)}</small></span></a></li>`).join('')||'<li>Aucun acte ne correspond. Essayez seulement un nom de famille ou un village.</li>';$('#feuilles',r).innerHTML=y.map(vigFeuille).join('');$('#feuilles-non',r).hidden=y.length>0};
 $('.barre',r).oninput=e=>{q=e.target.value;trace()};$('.filtres',r).onclick=e=>{const b=e.target.closest('button');if(!b)return;$$('button',b.parentNode).forEach(x=>x.setAttribute('aria-pressed',x===b));g=b.dataset.v;trace()};trace();if(feuille[id])ouvrePhoto(id)}});
V.acte=id=>{const a=acte[id];if(!a)return;return{t:a.titre,h:'<p class="att">Ouverture de l’acte…</p>',apres:async(r,encore)=>{const[m,d]=await Promise.all([import('./lecteur.js'),unefois(`actes/${id}.json`)]);if(!encore())return;m.ouvrirActe(r,d);
 const s=ACTES.filter(b=>b.famille===a.famille),i=s.indexOf(a);[['precedent',s[i-1]],['suivant',s[i+1]]].forEach(([n,b])=>{const e=$('#'+n,r);e.hidden=!b;if(b)e.href='#acte-'+b.id});
 $('#gens',r).innerHTML=`<h2>Les personnes de l’acte</h2><div class="puces">${a.p.map(x=>puce(x)).join('')}</div>`}}};

// Chronologie, mur de documents et livre : chargés quand on les ouvre
const Dispo={get A(){return A},HIST,PHOTOS,ACTES,DOCS,FEUILLES,ALLIEES,NF,FAM,lignee,puce,tuile,nu:x=>nu(x),pl,filtre,$,$$,hist,genre,GF};
const plusTard=(f,t)=>x=>({t,h:'<p class="att">Ouverture…</p>',apres:async(r,encore,y)=>{const m=await import(f);if(!encore())return;m.pose(r,x,Dispo);if(y)scrollTo(0,y)}});
V.chronologie=plusTard('./chronologie.js','Chronologie');V.documents=plusTard('./mur.js','Documents');V.livre=plusTard('./livre.js','Le livre de famille');

let carte;
// Ce que le site montre d'un village : récits, documents, photos
const aVoir=nom=>{const ok=l=>l&&(l===nom||l.startsWith(nom+' ')||l.startsWith(nom+',')),o=[...DOCS.filter(d=>ok(d.l)).map(d=>[`#document-${d.id}`,`images/mur/d-${d.id}.jpg`,d.t,d.d]),...ACTES.filter(a=>ok(a.lieu)).map(a=>[`#acte-${a.id}`,`images/mur/a-${a.id}.jpg`,a.titre,a.date]),...FEUILLES.filter(f=>f.n&&ok(f.l)).map(f=>[`#actes-${f.id}`,`images/feuilles/${f.id}-m.jpg`,f.t,f.d])],ph=PHOTOS.filter(f=>f.c==='Lieux'&&(' '+(f.t+' '+f.l).replace(/[^\p{L}-]+/gu,' ')+' ').includes(' '+nom.replace(/[^\p{L}-]+/gu,' ')+' ')).map(f=>[`#photos-${f.id}`,`images/photos/${f.id}-m.jpg`,f.t,f.d]),do_=new Set(DOCS.filter(d=>ok(d.l)).map(d=>d.id));
 return{vues:[...ph,...o],recits:HIST.filter(h=>h.corps.some(([t,v])=>t==='d'&&do_.has(v)||t==='a'&&ok(acte[v].lieu))).map(h=>[`#histoire-${h.id}`,h.titre,h.quand])}};
V.carte=x=>({t:'Carte',plein:1,h:'<div class="carte-hote"></div>',apres:async(r,encore)=>{const[m,D]=await Promise.all([import('./carte.js'),unefois('donnees/carte.json')]);if(!encore())return;const h=$('.carte-hote',r);
 if(!carte){const d=document.createElement('div');d.style.height='100%';h.append(d);carte={d,...m.creerCarte(d,D,aVoir)}}else h.append(carte.d);
 requestAnimationFrame(()=>requestAnimationFrame(()=>{if(!x)return;if(x.startsWith('famille-'))carte.famille(x.slice(8));else if(x.startsWith('lieu-')){const l=FOND.L.find(l=>l&&ancre(l[0])===x.slice(5));if(l)carte.lieu(l[0])}else carte.personne(x)}))}});

const MOTS=[['Acte de naissance, de mariage, de décès','Depuis 1792, le maire écrit chaque événement dans un registre. Il nomme les parents : c’est ainsi qu’on remonte.'],['Registre paroissial','Avant 1792, c’est le curé qui note les baptêmes, les mariages et les enterrements.'],['Recensement','La liste des habitants d’un village, maison par maison.'],['Fiche matricule','Le dossier militaire de chaque homme, à partir de ses 20 ans.'],['Journal de régiment','Le récit tenu chaque jour par une unité pendant la guerre.'],['Journalier','Il loue ses bras à la journée.'],['Colon, métayer','Il cultive la terre d’un autre et partage la récolte.'],['Laboureur','Un paysan qui possède son attelage. Souvent plus à l’aise que ses voisins.'],['Lampiste','Il entretient les lampes et les signaux du chemin de fer.'],['Cantonnier','Il entretient un bout de route ou de voie ferrée.'],['An II, brumaire, ventôse…','Le calendrier de la Révolution, en usage de 1793 à 1805. Les dates sont converties sur le site.'],['PLM','La compagnie de chemin de fer Paris-Lyon-Marseille, avant la SNCF.']];
V.preuves=()=>({t:'Est-ce sûr ?',h:`<div class="page"><h1>Est-ce sûr ?</h1><p class="intro">Chaque lien entre un parent et son enfant est vérifié. Un arbre trouvé sur Internet ne compte pas comme une preuve. Quand un doute reste, il est écrit.</p>
 <div class="statuts">${[['prouve','Un acte ou un document officiel nomme la personne ou ses parents.'],['probable','Plusieurs indices vont dans le même sens, mais aucun acte ne le dit clairement.'],['incertain','Une simple piste. On la garde pour ne pas l’oublier.'],['attente','La famille le dit, et l’acte a été demandé ou reste à lire.']].map(([k,t])=>`<div class="preuve ${k}">${ico(k)}<b>${STATUT[k]}</b><span class="n">${A.nb[k]}</span><p>${t}</p></div>`).join('')}</div>
 <p>Dans l’arbre, un lien non prouvé est tracé en pointillé. Sur chaque page, vous voyez quel acte sert de preuve, et vous pouvez l’ouvrir.</p>
 <h2>Les questions encore ouvertes</h2>${A.q.map(q=>`<details class="question"><summary>${esc(q.t)}<span>${esc(q.s)}</span></summary><p>${esc(q.q)}</p><p><b>Pour :</b> ${esc(q.pour)}</p><p><b>Contre :</b> ${esc(q.contre)}</p><p><b>Ce qui trancherait :</b> ${esc(q.tr)}</p><p><a href="#personne-${q.k}">Voir ${esc(P[q.k].n)}</a></p></details>`).join('')}
 <h2>Les mots qui reviennent</h2><dl class="mots-a">${MOTS.map(([m,t])=>`<div><dt>${m}</dt><dd>${t}</dd></div>`).join('')}</dl></div>`});

// Photo en grand
const dp=$('#photo');let suite=[],ici='';
const ouvrePhoto=id=>{const f=photo[id]||feuille[id],w=!photo[id];ici=id;const n=suite.length>1;dp.innerHTML=`<div class="cadre">${!w?`<img src="images/photos/${id}.jpg" alt="${esc(f.t)}">`:f.n?Array.from({length:f.n},(_,i)=>`<img src="images/feuilles/${id}-${i+1}.jpg" alt="${esc(f.t)}${f.n>1?`, page ${i+1}`:''}">`).join(''):`<p class="sans">Cette page ne peut pas être montrée ici. ${f.li?'Le lien à côté l’ouvre sur le site où elle se trouve.':'Sa référence est à côté.'}</p>`}</div><aside><div class="pas-ph"><button class="b plein" data-ferme>Fermer</button>${n?'<button class="b" data-saut="-1">Précédente</button><button class="b" data-saut="1">Suivante</button>':''}</div><h2>${esc(f.t)}</h2><p>${esc(w?[f.d,f.l].filter(Boolean).join(', '):f.d)}</p>${w?(f.no?`<p>${esc(f.no)}</p>`:''):`<p>${esc(f.l)}</p>`}${f.n>1?`<p>${f.n} pages, l’une sous l’autre.</p>`:''}${f.do?`<p><a class="b" href="#document-${f.do}">Lire mot à mot</a></p>`:''}<h3>Personnes liées</h3><div class="puces" style="justify-content:flex-start">${f.p.map(i=>puce(i)).join('')}</div><p style="margin-top:22px"><small>${f.s?`Source : ${esc(f.s)}.`:'La référence exacte reste à noter.'}${f.li?` <a href="${esc(f.li)}" target="_blank" rel="noopener">Voir l’original</a>`:''}</small></p>${w&&!f.n?'':'<p><small>Touchez l’image pour l’agrandir.</small></p>'}</aside>`;if(!dp.open)dp.showModal();
 $$('.cadre img',dp).forEach(m=>m.onclick=e=>e.target.parentNode.classList.toggle('grand'))};
const saute=d=>{const i=suite.indexOf(ici);if(i>=0&&suite.length>1)ouvrePhoto(suite[(i+d+suite.length)%suite.length])};
dp.addEventListener('keydown',e=>{if(e.key==='ArrowRight')saute(1);if(e.key==='ArrowLeft')saute(-1)});

// Recherche
const ancre=s=>nu(s).replace(/[^a-z0-9]+/g,'-');
const nu=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[’']/g,' ').toLowerCase(),dc=$('#cherche');
const ouvreRecherche=()=>{dc.innerHTML='<form method="dialog"><input type="search" placeholder="Un prénom, un nom, un village" aria-label="Chercher" autocomplete="off"><button>Fermer</button></form><div id="trouve"></div>';dc.showModal();const i=$('input',dc);i.focus();
 const f=()=>{const m=nu(i.value).split(/\s+/).filter(Boolean),ok=s=>m.every(w=>nu(s).includes(w)),r=(t,l)=>l.length?`<h3>${t}</h3>${l.join('')}`:'';
 if(!m.length){$('#trouve').innerHTML='<p>Par exemple : Yvonne, Beaujard, Orange, Verdun.</p>';return}
 const pe=A.p.filter(p=>ok(p.n+' '+(p.a||''))).sort((a,b)=>(b.so>0)-(a.so>0)||(b.a||0)-(a.a||0)).slice(0,14).map(p=>`<a href="#personne-${p.id}"><b>${esc(p.n)}</b><small>${esc([annees(p),min(p.r)].filter(Boolean).join(', '))}</small></a>`);
 const fa=[...Object.keys(FAM).map(n=>[n,n,FAM[n][0]]),...ALLIEES.map(a=>[a.id,a.n,deQui(a)])].filter(x=>ok(x[1])).map(x=>`<a href="#famille-${x[0]}"><b>${esc(x[1])}</b><small>${esc(x[2])}</small></a>`);
 $('#trouve').innerHTML=r('Familles',fa)+r('Personnes',pe)+r('Villages',FOND.L.filter(l=>l&&ok(l[0]+' '+l[1])).slice(0,6).map(l=>`<a href="#carte-lieu-${ancre(l[0])}"><b>${esc(l[0])}</b><small>${esc(l[1])}</small></a>`))+r('Histoires',HIST.filter(h=>ok(h.titre+' '+h.chapo+' '+h.corps.map(c=>c[1]).join(' '))).slice(0,5).map(h=>`<a href="#histoire-${h.id}"><b>${esc(h.titre)}</b><small>${esc(h.quand)}</small></a>`))+r('Documents',DOCS.filter(d=>ok(`${d.t} ${d.r} ${d.l} ${d.d}`)).slice(0,5).map(d=>`<a href="#document-${d.id}"><b>${esc(d.t)}</b><small>${esc(d.d)}, ${esc(d.l)}</small></a>`))+r('Autres papiers',FEUILLES.filter(f=>ok(`${f.t} ${f.l||''} ${f.d||''}`)).slice(0,6).map(f=>`<a href="#actes-${f.id}"><b>${esc(f.t)}</b><small>${esc([f.d,f.l].filter(Boolean).join(', '))}</small></a>`))+r('Actes',ACTES.filter(a=>ok(`${a.titre} ${a.lieu} ${a.annee}`)).slice(0,8).map(a=>`<a href="#acte-${a.id}"><b>${esc(a.titre)}</b><small>${esc(a.date)}, ${esc(a.lieu)}</small></a>`))||'<p>Rien à ce nom. Essayez une autre orthographe, ou seulement le début.</p>'};
 i.oninput=f;f();$('form',dc).onsubmit=e=>{const a=$('#trouve a',dc);if(a&&e.submitter?.matches('button')===false){e.preventDefault();a.click()}};i.onkeydown=e=>{if(e.key==='Enter'){e.preventDefault();$('#trouve a',dc)?.click()}}};

// Clics communs
let clic=false;
document.addEventListener('click',e=>{const t=e.target.closest('[data-cherche],[data-plus],[data-ferme],[data-saut],[data-photo],a[href^="#"]');if(!t)return;
 if('cherche'in t.dataset)return ouvreRecherche();if('plus'in t.dataset)return $('#pages').showModal();if('ferme'in t.dataset)return t.closest('dialog').close();if(t.dataset.saut)return saute(+t.dataset.saut);
 if(t.dataset.photo){e.preventDefault();suite=$$('[data-photo]',$('#contenu')).filter(a=>!a.hidden).map(a=>a.dataset.photo);suite=[...new Set(suite)];return ouvrePhoto(t.dataset.photo)}
 $$('dialog[open]').forEach(d=>d.close());clic=true});
$$('dialog').forEach(d=>d.addEventListener('click',e=>{if(e.target===d)d.close()}));

// Routes : #rubrique ou #rubrique-page. Sans barre oblique, que la page hébergée sur claude.ai ne transmet pas
// Un lien d'avant une correction de date retrouve la personne : même nom, autre année
const sansAn=s=>s.replace(/-\d{4}$/,''),ancien=(r,x)=>{if(!/^(personne|arbre|carte)$/.test(r)||P[x])return x;const l=A.p.filter(p=>sansAn(p.id)===sansAn(x));return l.length===1?l[0].id:x};
const defil=new Map();let avant='',tour=0,vive=null;history.scrollRestoration='manual';
const va=()=>{let h=decodeURIComponent(location.hash.slice(1)).replace(/^\//,'').replace('/','-');if(h==='accueil')h='';if(acte[h])h='acte-'+h;
 const i=h.indexOf('-'),r=i<0?h:h.slice(0,i),x=i<0?'':ancien(r,h.slice(i+1)),n=++tour,c=$('#contenu');if(avant)defil.set(avant[0],scrollY);
 const M=vive;if(M?.la?.()&&(!h||r==='arbre'&&/^(tout|fait-|en-\d)/.test(x))){const t=M.maj(x==='tout'?'':x);document.title=t?`${t} | Les murmures du passé`:'Les murmures du passé';avant=[h,r];clic=false;return}
 const v=(V[r]?.(x))||{t:'Page introuvable',h:'<div class="page"><h1>Cette page n’existe pas</h1><p class="intro">Le lien est peut-être ancien. <a href="#accueil">Revenir à l’accueil</a></p></div>'};
 const pose=()=>{vive=v.maj!==undefined||v.plein&&r!=='carte'?v:null;if(carte?.d.isConnected)carte.arret();c.innerHTML=v.h;document.title=v.t?`${v.t} | Les murmures du passé`:'Les murmures du passé';$('footer').hidden=!!v.plein;
  const s={arbre:'',personne:'',famille:'familles',histoire:'histoires',document:'documents',acte:'documents',actes:'documents',photos:'documents'}[r]??r;$$('[data-r]').forEach(a=>a.dataset.r===s?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current'));
  const y=clic?0:defil.get(h)||0;scrollTo(0,y);clic=false;Promise.resolve(v.apres?.(c,()=>n===tour,y)).catch(()=>{if(n===tour)c.innerHTML='<p class="att">Cette page ne s’est pas chargée. Rechargez pour réessayer.</p>'})};
 const anime=r==='arbre'&&avant[1]==='arbre'&&!v.plein&&document.startViewTransition&&!matchMedia('(prefers-reduced-motion:reduce)').matches;
 if(anime)document.startViewTransition(pose);else pose();avant=[h,r]};
addEventListener('hashchange',va);
export const redessine=va;
queueMicrotask(va);
