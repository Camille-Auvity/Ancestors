// Leurs traces : signatures, tailles, métiers et voix du pays. Données fabriquées par outils/traces.py.
import {P,esc,coul,annees} from './app.js';
const ONG=[['signatures','Leurs signatures'],['tailles','Leurs tailles'],['metiers','Leurs métiers'],['voix','Les voix du pays']];
const metre=c=>`${Math.floor(c/100)} m ${String(c%100).padStart(2,'0')}`;
// Du premier au dernier : qui a laissé la première signature de sa lignée
const PREMIER=[['Desjardins','1762','Jean-Baptiste, puis chaque génération après lui.'],['Lepreux','1830','Michel, charretier.'],['Velay','1864','Antoine Roch, mécanicien au chemin de fer.'],['Volle','1875','André, cultivateur.'],['Floquet','1890','Pierre. Son père ne signait pas en 1868.'],['Beaujard','1899','Jacques. Son père ne signait pas en 1876.'],['Auvity','1920','Victor. Ses deux parents déclarent encore ne pas savoir signer.'],['Rapinat','après 1878','Jean ne signe pas à son mariage.']];
const signatures=T=>`<p class="intro">${T.sg.length} signatures, de ${T.sg[0].a} à ${T.sg.at(-1).a}, découpées dans les actes du site. Touchez-en une pour ouvrir la page où elle se trouve.</p>
 <div class="t-sg">${T.sg.map(s=>`<figure style="--r:${(s.w/s.h).toFixed(2)};--c:var(--${s.f})"><a href="#acte-${s.ac}"><img src="images/signatures/${s.im}" alt="Signature : ${esc(s.e)}" width="${s.w}" height="${s.h}" loading="lazy"></a><figcaption><time>${s.a}</time> <a href="#personne-${s.k}">${esc(s.n)}</a>${s.no?`<small>${esc(s.no)}</small>`:''}</figcaption></figure>`).join('')}<i></i></div>
 <h2>Qui a signé le premier ?</h2><p class="intro">Dans chaque lignée, de père en fils. D’autres actes restent à dépouiller : une signature plus ancienne peut encore apparaître.</p>
 <ol class="t-prem">${PREMIER.map(([f,a,t])=>`<li style="--c:var(--${f})"><b>${f}</b><time>${a}</time><span>${esc(t)}</span></li>`).join('')}</ol>
 <p>Chez les Velay, en 1797 et en 1823, les mariées signent et leurs maris non.</p>`;
const CH={'noirs':'#26211e','bruns':'#49301f','châtains':'#7a5232','châtain foncé':'#5a3b24','châtain clair':'#a27a4e','blonds':'#d9b566','blond foncé':'#b08a45','roux':'#bd5a2c'};
const INS={0:'Ne sait ni lire ni écrire.',2:'Sait lire et écrire.',3:'Sait lire, écrire et compter.','1-2-3':'Sait lire, écrire et compter.'};
const homme=t=>`<svg viewBox="0 0 60 180" preserveAspectRatio="none" aria-hidden="true"><path d="M30 34c-13 0-19 5-19 17l-2 48c0 6 7 6 7 0l3-34 1 110c0 6 9 6 9 0V108h2v67c0 6 9 6 9 0l1-110 3 34c0 6 7 6 7 0l-2-48c0-12-6-17-19-17z" fill="var(--c)"/><path d="M26 26h8v11q-4 3-8 0z" fill="#e6c4ab"/><ellipse cx="30" cy="17" rx="10" ry="14" fill="#efd3bd"/><path d="M19 17C17 4 23 0 30 0s13 4 11 17c-1-6-4-8-11-8s-10 2-11 8z" fill="${CH[t.ch]||'#5a3b24'}"/></svg>`;
const tailles=T=>`<p class="intro">Au conseil de révision, l’armée mesure chaque homme de 20 ans et note la couleur de ses cheveux et de ses yeux. C’est le seul portrait qui reste de la plupart d’entre eux.</p>
 <div class="t-choix"><div class="choix" role="group" aria-label="Qui montrer"><button data-q="1" aria-pressed="true">Les ancêtres directs</button><button data-q="" aria-pressed="false">Avec les frères et beaux-frères</button></div><label>Ranger par <select aria-label="Ranger par"><option value="a">année de naissance</option><option value="cm">taille</option></select></label></div>
 <div class="t-toise"><div class="t-rang"></div></div><p class="t-dit" aria-live="polite"></p>
 <p class="aide-fig">Les silhouettes sont dessinées. Seules la taille et la couleur des cheveux viennent des fiches.</p>`;
// Une couleur par sorte de travail
const TR=[['terre','La terre','#4b8a4e',/labour|cultiv|colon|métay|vigner|propri|berger|jardin/i],['bras','À la journée','#8b7a69',/journali|cantonnier|manouvri|domesti|servante|charreti|valet|ménager|manœuv/i],['batir','Bâtir','#6b5bb5',/maçon|couvreur|charpent|carrier/i],['fil','Fil et soie','#c23a55',/tiss|soie|filat|fileu|feston|taill|coutur|linge/i],['rail','Le rail','#1f6d8c',/chemin de fer|PLM|SNCF|Compagnie de l’Est/i],['autre','Autres','#b98a00',/./]];
const PR={'marius-volle-1875':'rail','andre-volle-1808':'fil'};
const sorte=p=>{if(!p.m)return null;const k=PR[p.id];if(k)return TR.find(t=>t[0]===k);let b=null,n=1e9;for(const t of TR){const i=p.m.search(t[3]);if(t[0]!=='autre'&&i>=0&&i<n){n=i;b=t}}const rail=TR[4];return rail[3].test(p.m)?rail:b||TR[5]};
const metiers=(T,D)=>{const L=D.NF.map(n=>[n,D.lignee(n).filter(i=>!P[i].v)]),N=Math.max(...L.map(l=>l[1].length)),fem=Object.values(D.SOSA).map(i=>P[i]).filter(p=>!p.v&&p.s==='F'&&p.m&&!/^(cultiv|proprié|labour)/i.test(p.m)).sort((a,b)=>(a.a||9999)-(b.a||9999));
 return`<p class="intro">Huit lignées, de père en fils. À droite, les arrière-grands-parents de Camille. Chaque couleur est une façon de gagner sa vie.</p>
 <ul class="t-leg">${TR.map(t=>`<li style="--c:${t[2]}">${t[1]}</li>`).join('')}</ul>
 <div class="t-gen" tabindex="0" role="region" aria-label="Métiers par famille et par génération">${L.map(([n,l])=>`<section style="--n:${N}"><h2 style="--c:var(--${n})">${n}</h2>${[...l].reverse().map((i,k,t)=>{const p=P[i],s=sorte(p);return`<a href="#personne-${i}" class="${s?'':'rien'}" style="grid-column:${N-t.length+k+2};--c:${s?s[2]:'#fff'}"><b>${esc(p.c)}</b><small>${p.a||''}</small><span>${esc(p.m||'métier inconnu')}</span></a>`}).join('')}</section>`).join('')}</div>
 <h2>Ce que faisaient les femmes</h2><p class="intro">Les actes les disent souvent « sans profession », même quand elles travaillent à la ferme. Voici celles dont un métier est écrit.</p>
 <ul class="t-fem">${fem.map(p=>{const s=sorte(p)||TR[5];return`<li style="--c:${s[2]}"><a href="#personne-${p.id}"><b>${esc(p.n)}</b> <small>${esc(annees(p))}</small><span>${esc(p.m)}</span></a></li>`}).join('')}</ul>
 <h2>À lire</h2><div class="recits">${['macons','pierre-condamne','soie','du-vin-au-rail'].map(i=>D.carteRecit(D.hist[i])).join('')}</div>`};
const voix=T=>`<div class="t-avis"><b>Aucune de ces voix n’est celle de la famille.</b> Ce sont des gens du même pays, à la même époque. On y entend un parler voisin de celui des ancêtres.</div>
 <div class="t-voix"><div><p>En juin 1913, le linguiste Ferdinand Brunot enregistre des paysans et des musiciens du Berry. En trois jours, il remplit ${T.vo.length} disques, à La Châtre, à Nohant et à Saint-Chartier.</p><p>La Châtre est à 24 kilomètres de Préveranges, le pays des Auvity, et à 31 kilomètres de Châtelus-Malvaleix, celui des Rapinat et des Floquet.</p><p>La langue était proche, pas identique : autour de Préveranges et de Boussac, les parlers du nord et du sud de la France se mêlent.</p></div>${T.svg}</div>
 <h2>Six disques pour commencer</h2><p class="intro">Chaque lien ouvre le disque sur Gallica, le site de la Bibliothèque nationale de France.</p>
 <ol class="t-six">${T.six.map(s=>`<li><a href="${s.h}" target="_blank" rel="noopener">${esc(s.c)}</a><p><b>${esc(s.q)}</b>, à ${esc(s.l)}</p><p>${esc(s.f)}</p></li>`).join('')}</ol>
 <details class="t-tous"><summary>Les ${T.vo.length} disques</summary><table><thead><tr><th>Lieu</th><th>Ce qu’on entend</th><th>Qui parle, chante ou joue</th></tr></thead><tbody>${T.vo.map(v=>`<tr><td>${esc(v.l)} ${v.n}</td><td><a href="${v.h}" target="_blank" rel="noopener">${esc(v.c)}</a></td><td>${esc(v.i&&v.i!=='non relevé'?v.i:'Nom non relevé')}</td></tr>`).join('')}</tbody></table></details>
 <p class="aide-fig">Source : gallica.bnf.fr, Bibliothèque nationale de France, fonds Ferdinand Brunot, Archives de la parole. Nous n’avons pas encore écouté ces disques : les titres et les noms viennent des notices.</p>`;
const F={signatures,tailles,metiers,voix};
export function pose(r,x,D){
 const T=D.TRACES,k=F[x]?x:'signatures';
 r.innerHTML=`<div class="page traces"><h1>Leurs traces</h1><nav class="t-ong" aria-label="Traces">${ONG.map(([i,n])=>`<a href="#traces-${i}"${i===k?' aria-current="page"':''}>${n}</a>`).join('')}</nav>${F[k](T,D)}</div>`;
 const og=r.querySelector('.t-ong'),on=og.querySelector('[aria-current]');if(on)og.scrollLeft=on.offsetLeft-og.offsetLeft-20;
 if(k==='metiers'){const g=r.querySelector('.t-gen');g.scrollLeft=g.scrollWidth}
 if(k!=='tailles')return;
 let q='1',o='a';const ra=r.querySelector('.t-rang'),dit=r.querySelector('.t-dit');
 const montre=i=>{const t=T.tl[i];ra.querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.i==i));dit.innerHTML=`<b>${esc(t.n)}</b>, né en ${t.a} : ${metre(t.cm)}. Cheveux ${esc(t.ch)}, yeux ${esc(t.yx)}. ${INS[t.ins]||''} ${esc(t.no)} <a href="#personne-${t.k}">Sa page</a>${t.li?` <a href="${esc(t.li)}" target="_blank" rel="noopener">La fiche aux archives</a>`:''}`};
 const trace=()=>{const l=T.tl.map((t,i)=>({...t,i})).filter(t=>!q||t.d).sort((a,b)=>a[o]-b[o]||a.a-b.a),m=Math.round(l.reduce((s,t)=>s+t.cm,0)/l.length);
  ra.style.setProperty('--n',l.length);ra.innerHTML=[150,160,170,180].map(c=>`<i style="bottom:calc(var(--h)*${c/190})"><em>${metre(c)}</em></i>`).join('')+l.map(t=>`<button data-i="${t.i}" style="${coul(P[t.k])}" aria-label="${esc(t.n)}, ${metre(t.cm)}"><strong>${t.cm}</strong><span style="height:calc(var(--h)*${t.cm/190})">${homme(t)}</span><em>${esc(P[t.k].c)}<small>${t.a}</small></em></button>`).join('');
  dit.innerHTML=`En moyenne, ${metre(m)}. Le plus grand, ${esc(l.reduce((a,b)=>b.cm>a.cm?b:a).n)}, fait ${metre(Math.max(...l.map(t=>t.cm)))}. Le plus petit, ${esc(l.reduce((a,b)=>b.cm<a.cm?b:a).n)}, ${metre(Math.min(...l.map(t=>t.cm)))}. Touchez une silhouette.`};
 ra.onclick=e=>{const b=e.target.closest('button');if(b)montre(+b.dataset.i)};
 r.querySelector('.t-choix').onclick=e=>{const b=e.target.closest('button');if(!b)return;q=b.dataset.q;b.parentNode.querySelectorAll('button').forEach(y=>y.setAttribute('aria-pressed',y===b));trace()};
 r.querySelector('.t-choix select').onchange=e=>{o=e.target.value;trace()};trace()}
