// L'arbre : éventail (accueil, vue d'ensemble) et vue de proche en proche.
import {P,SOSA as TOUS,HA,esc,ico,annees,coul,enfants,fratrie,STATUT,fiche,accueilVolet} from './app.js';
import {faits,vivants} from './faits.js';
const NF=['Auvity','Floquet','Beaujard','Rapinat','Velay','Volle','Lepreux','Desjardins'];
const gen=n=>31-Math.clz32(n);
export const usage=p=>p.v?['',p.n]:[p.n.split(' ').length>1?nomDe(p):'',p.c];
const nomDe=q=>{const p={...q,n:q.n.replace(/ \(.*\)$/,'')};return p.n.startsWith(p.c)?p.n.slice(p.c.length).trim().split(' ').pop():p.n.split(' ').pop()};
const ton=n=>{const g=gen(n);if(g===0)return'#fff';if(g<3){const a=n<<(3-g),f=NF.slice(a-8,a-8+(1<<(3-g)));return`color-mix(in oklab,var(--${f[0]}) 42%,color-mix(in oklab,var(--${f[f.length-1]}) 38%,#fff))`.replace('42%',g===1?'30%':'34%')}
 const f=NF[(n>>(g-3))-8];return`color-mix(in srgb,var(--${f}) ${Math.max(20,52-(g-3)*7+(n&1?0:5))}%,#fff)`};

// Anneaux de l'arbre entier : larges au milieu, où tiennent les prénoms composés, plus étroits au bord
const LARG=g=>{const o=[112];for(let i=1;i<=g;i++)o.push(o[i-1]+(i<4?172:i<8?212:150));return o};
export const centres={};
export function eventail({gens,petit,nu,entier,hardy,part:sien,couleur}){
 if(sien)hardy=1;const SOSA=sien||(hardy?HA:TOUS),serre=entier||hardy,teinte=hardy?n=>`color-mix(in srgb,var(--${couleur||'Hardy'}) ${52-gen(n)*6+(n&1?0:7)}%,#fff)`:ton;
 const h=entier?170:petit?0:0,R=entier?LARG(gens):petit?[78,190,330,500]:nu?[60,140,220,300,380,460]:gens>4?[72,166,262,356,456,576]:[74,168,268,378,520];
 const poids={},calc=n=>poids[n]=gen(n)>=gens||(!SOSA[2*n]&&!SOSA[2*n+1])?1:(SOSA[2*n]?calc(2*n):0)+(SOSA[2*n+1]?calc(2*n+1):0);if(serre)calc(1);
 const o=[],t=[],pt=(r,a)=>`${(r*Math.cos(a)).toFixed(1)} ${(r*Math.sin(a)).toFixed(1)}`;let id=0;
 const part=(n,a,b)=>{const g=gen(n),p=P[SOSA[n]];if(!p||g>gens)return;
  if(g){const r0=R[g-1],r1=R[g],L=b-a>Math.PI?1:0,m=(a+b)/2,sur=(r0+r1)/2;let tx='';
   if(!nu){const radial=hardy?g>1&&(b-a)*r0<(petit?170:140):g>=(serre?3:petit?3:4);let[nom,pre]=usage(p);const an=entier?annees(p):'';if(radial&&!entier&&pre.length>11)pre=pre.split(' ')[0];let fs=entier?Math.min(radial?44:50,(b-a)*r0*(radial?.42:.2),radial?(r1-r0-14)/(Math.max(pre.length*.5,nom.length*.47)):50):petit?[0,34,31,29][g]:(gens>4?[0,28,26,23,20,18.5]:[0,25,22,19,17.5])[g];if(radial&&!entier)fs=Math.min(fs,(r1-r0-10)/Math.max(pre.length*.52,nom.length*.47));
    if(radial){let d=m*180/Math.PI,f=Math.cos(m)<-.001;tx=`<g transform="rotate(${(d+(f?180:0)).toFixed(2)}) translate(${(f?-sur:sur).toFixed(1)} 0)" text-anchor="middle" font-size="${fs.toFixed(1)}">${nom&&(b-a)*r0>fs*2?`<text y="${(-fs*.14).toFixed(1)}" class="gros">${esc(pre)}</text><text y="${(fs*.86).toFixed(1)}">${esc(nom)}</text>${entier&&an&&(b-a)*r0>fs*3.05?`<text class="an" y="${(fs*1.4).toFixed(1)}" font-size="${(fs*.44).toFixed(1)}">${esc(an)}</text>`:''}`:`<text y="${(fs*.32).toFixed(1)}">${esc((pre+' '+nom).trim())}</text>`}</g>`}
    else{const bas=entier&&Math.sin(m)>.3,arc=r=>{const q='e'+(++id);t.push(`<path id="${q}" fill="none" d="M${pt(r,bas?b:a)}A${r} ${r} 0 ${L} ${bas?0:1} ${pt(r,bas?a:b)}"/>`);return q},l=(r,s,c,f=fs)=>`<text font-size="${f.toFixed(1)}" text-anchor="middle"${c?` class="${c}"`:''}><textPath href="#${arc(r)}" startOffset="50%">${esc(s)}</textPath></text>`;
     tx=nom?(bas?l(sur-fs*.1,pre,'gros')+l(sur+fs*1,nom)+(an?l(sur+fs*1.55,an,'an',fs*.42):''):l(sur+fs*.18,pre,'gros')+l(sur-fs*.85,nom)+(an?l(sur-fs*1.4,an,'an',fs*.42):'')):l(sur+(bas?fs*.3:-fs*.3),pre,'gros')}}
   if(entier&&!centres[p.id])centres[p.id]={x:sur*Math.cos(m),y:sur*Math.sin(m),n,l:r1-r0,h:(b-a)*sur};
   const d=`M${pt(r0,a)}A${r0} ${r0} 0 ${L} 1 ${pt(r0,b)}L${pt(r1,b)}A${r1} ${r1} 0 ${L} 0 ${pt(r1,a)}Z`;
   o.push(nu?`<path d="${d}" fill="${teinte(n)}"/>`:`<a href="#${entier?'arbre-tout':'personne'}-${p.id}"${entier?` data-id="${p.id}" data-s="${n}" style="--c:var(--${NF[(n<8?n<<3-g:n>>g-3)-8]});--g:${g}"`:''} data-n="${esc(p.n)}" data-i="${esc([annees(p),p.r].filter(Boolean).join('. '))}" aria-label="${esc(p.n+', '+p.r)}"${entier?' tabindex="-1"':''}><path d="${d}" fill="${teinte(n)}"${p.st==='prouve'||p.v?'':' stroke-dasharray="9 7" style="stroke:#8a5200;stroke-width:2.5"'}/>${tx}</a>`)}
  const pa=SOSA[2*n],ma=SOSA[2*n+1];let c=(a+b)/2;if(serre&&(pa||ma)){const w=pa?poids[2*n]||0:0,x=ma?poids[2*n+1]||0:0;if(hardy)c=a+(b-a)*Math.sqrt(w)/(Math.sqrt(w)+Math.sqrt(x)||1);else if(w+x)c=a+(b-a)*w/(w+x)}
  if(pa)part(2*n,a,c);if(ma)part(2*n+1,c,b)};
 const Z=R[gens];
 if(entier)part(1,Math.PI/2,Math.PI*2.5);else part(1,Math.PI,2*Math.PI);
 const coeur=nu?`<circle r="${R[0]}" fill="var(--parent)"/>`:`<a href="#arbre${entier?'-tout':''}-${SOSA[1]}"${entier?` data-id="${SOSA[1]}" data-s="1"`:''} aria-label="${P[SOSA[1]].c}, le point de départ"><circle r="${R[0]-3}" fill="var(--parent)"/><text class="gros" y="${entier?12:-R[0]*.3}" text-anchor="middle" font-size="${Math.min(entier?50:petit?34:29,R[0]*3.7/P[SOSA[1]].c.length)}">${P[SOSA[1]].c}</text></a>`;
 return`<svg class="eventail" viewBox="${-Z-4} ${-Z-4} ${2*Z+8} ${entier?2*Z+8:Z+6}"${nu?' preserveAspectRatio="xMidYMax slice" aria-hidden="true"':' role="group" aria-label="Arbre en éventail"'}><defs>${t.join('')}</defs><clipPath id="demi${hardy?2:petit?1:0}"><rect x="${-Z-4}" y="${-Z-4}" width="${2*Z+8}" height="${Z+4}"/></clipPath>${o.join('')}${entier?coeur:`<g clip-path="url(#demi${hardy?2:petit?1:0})">${coeur}</g>`}</svg>`}

// Les trois façons de regarder l'arbre
export const vues=ici=>`<nav class="choix vues" aria-label="Façons de voir l’arbre">${[['accueil','En cercle'],['arbre-entier','Arbre entier'],['arbre-cam','De proche en proche']].map(([h,t])=>`<a href="#${h}"${ici===h.replace('arbre-','')?' aria-current="page"':''}>${t}</a>`).join('')}</nav>`;
const tete=()=>`<div class="arbre-tete"><h1>L’arbre</h1>${vues('cam')}</div>`;
// La fiche s'ouvre en bas : onglets et bouton pour l'agrandir
export const brancheVolet=(vo,racine)=>vo.addEventListener('click',e=>{const g=e.target.closest('[data-grand]');if(g){const h=racine.classList.toggle('haute');g.setAttribute('aria-pressed',h);g.lastChild.textContent=h?'Réduire':'Agrandir';return}
 const t=e.target.closest('[data-onglet]');if(!t)return;vo.querySelectorAll('[data-onglet]').forEach(q=>q.setAttribute('aria-selected',q===t));vo.querySelectorAll('[data-pan]').forEach(q=>q.hidden=q.dataset.pan!==t.dataset.onglet)});
let vus=new Set();
const carte=(id,cl='')=>{const p=P[id],nom=vus.has(id)?'none':'p-'+id;vus.add(id);return`<a class="p ${cl}" data-id="${id}" data-st="${p.st}" style="${coul(p)};view-transition-name:${nom}" href="#arbre-${id}"><b>${esc(p.n)}</b><small>${esc(annees(p)||p.r)}</small>${cl&&(p.pe||p.me)?ico('haut').replace('ico','ico plus'):''}${p.st==='prouve'||p.v?'':`<span class="doute">${STATUT[p.st]}</span>`}</a>`};

export function arbreProche(id){
 vus=new Set([id]);const p=P[id],pa=[p.pe,p.me],monte=l=>l.flatMap(q=>q?[P[q].pe,P[q].me]:[null,null]),gp=monte(pa),agp=monte(gp),en=enfants(id),fr=fratrie(id),seuls=p.u||[];
 const vide=(t)=>`<div class="p vide">${t}</div>`,ch=[];for(let s=p.so;s>=1;s>>=1)ch.push(TOUS[s]);
 const chemin=p.so>1?ch.map((i,k)=>k?`<a href="#arbre-${i}">${esc(P[i].c)}</a>`:`<b>${esc(P[i].c)}</b>`).join(ico('droite')):id==='cam'?'Touchez un parent pour remonter le temps.':`<a href="#arbre-cam">Revenir à Camille</a>`;
 const h=`${tete()}<nav class="chemin" aria-label="Chemin jusqu’à Camille">${chemin}</nav><div class="scene"><svg aria-hidden="true"></svg>
 ${agp.some(Boolean)?`<div class="rang agp">${agp.map((g,k)=>g?carte(g,'loin'):agp[k^1]?vide(k%2?'Mère inconnue':'Père inconnu'):'<span></span>').join('')}</div>`:''}
 ${gp.some(Boolean)?`<div class="rang gp">${gp.map((g,k)=>g?carte(g,'loin'):pa[k>>1]?vide(k%2?'Mère inconnue':'Père inconnu'):'<span></span>').join('')}</div>`:''}
 ${pa.some(Boolean)?`<div class="rang pa"${gp.some(Boolean)?'':' style="margin-top:0"'}>${pa.map((q,k)=>q?carte(q):vide(k?'Mère inconnue':'Père inconnu')).join('')}</div>`:''}
 <div class="rang moi"${pa.some(Boolean)?'':' style="margin-top:10px"'}><section class="foyer" style="${coul(p)};view-transition-name:p-${id}"><h2>${esc(p.n)}</h2><p>${esc(annees(p))}</p><p class="rel">${esc(p.r)}.${p.m?' '+esc(p.m)+'.':''}</p>${pa.some(Boolean)||id==='cam'?'':`<p>L’arbre s’arrête ici : on ne connaît pas encore ses parents.</p>`}<div class="boutons"><a class="b plein" href="#personne-${id}">Lire sa page</a>${p.so>1||id==='cam'?'':'<a class="b" href="#arbre-cam">Revenir à Camille</a>'}</div></section>
 ${seuls.length?`<div class="epx"><p class="et">${seuls.length>1?'Ses mariages':p.s==='F'?'Avec':'Avec'}</p>${seuls.map(u=>u.k?carte(u.k,'loin'):`<div class="p"><b>${esc(u.n||'Nom inconnu')}</b><small>${esc(u.t||'')}</small></div>`).join('')}</div>`:''}</div>
 ${en.length?`<div class="rang enf">${en.map(e=>carte(e)).join('')}</div>`:''}
 ${fr.length?`<div class="fratrie"><h3>${fr.length>1?'Ses frères et sœurs':id==='cam'?'Sa sœur jumelle':P[fr[0]].s==='F'?'Sa sœur':'Son frère'}</h3><div class="puces">${fr.map(f=>`<a class="puce" style="${coul(P[f])}" href="#arbre-${f}">${esc(P[f].c)} <small>${esc(annees(P[f]))}</small></a>`).join('')}</div></div>`:''}</div>`;
 return{t:id==='cam'?'Arbre':'Arbre : '+p.n,h,apres:r=>{const s=r.querySelector('.scene');if(!s)return;const f=()=>{if(s.isConnected)traits(s,p)};f();new ResizeObserver(f).observe(s);document.fonts?.ready.then(f)}}}

// Pointillé : lien de l'enfant à prouver, ou parent supposé au bout de la branche
export const flou=(par,enf)=>P[enf].st!=='prouve'||P[par].st!=='prouve'&&!P[par].pe&&!P[par].me;
function traits(s,p){const svg=s.querySelector('svg'),B=s.getBoundingClientRect(),c=e=>{const r=e.getBoundingClientRect();return{x:r.left-B.left+r.width/2,h:r.top-B.top,b:r.bottom-B.top}},o=[];
 const lien=(a,b,f)=>{const y=(a.b+b.h)/2;o.push(`<path d="M${a.x} ${a.b}V${y}H${b.x}V${b.h}"${f?' stroke-dasharray="6 6"':''}/>`)},reel=e=>e&&!e.classList.contains('vide')&&e.classList.contains('p')&&e.offsetParent;
 const gp=[...s.querySelectorAll('.gp>*')],pa=[...s.querySelectorAll('.pa>*')],ag=[...s.querySelectorAll('.agp>*')],moi=s.querySelector('.foyer');
 gp.forEach((g,i)=>{const q=pa[i>>1];if(reel(g)&&reel(q))lien(c(g),c(q),flou(g.dataset.id,q.dataset.id))});
 ag.forEach((g,i)=>{const q=gp[i>>1];if(reel(g)&&reel(q))lien(c(g),c(q),flou(g.dataset.id,q.dataset.id))});
 pa.forEach(q=>{if(reel(q))lien(c(q),c(moi),flou(q.dataset.id,p.id))});
 s.querySelectorAll('.enf>.p').forEach(e=>lien(c(moi),c(e),flou(p.id,e.dataset.id)));
 svg.innerHTML=o.join('')}


// L'arbre entier, vivant : on zoome, on allume un fait ou une année, on ouvre une fiche en bas.
let ouvert=0;
const doux=()=>matchMedia('(prefers-reduced-motion:reduce)').matches;
export function arbreVivant(x0){
 const FAITS=faits(),g=Math.max(...Object.keys(TOUS).map(n=>gen(+n)));
 const h=`<div class="vivant"><header class="v-titre"><h1>Les murmures du passé</h1><p class="sous">L’histoire des familles Auvity et Velay</p><p class="compte"></p>${vues('accueil')}</header>
 <div class="tout">${eventail({gens:g,entier:1})}<div class="zoom"><button data-z="1.6" aria-label="Agrandir">+</button><output aria-label="Zoom">100 %</output><button data-z=".625" aria-label="Réduire">−</button><button data-z="0" aria-label="Voir tout l’arbre">${ico('tout')}</button><button data-plein aria-label="Plein écran">${ico('plein')}</button></div><div id="bulle" hidden></div></div>
 <div class="v-barre"><div class="v-chips" role="group" aria-label="Allumer dans l’arbre">${FAITS.map(f=>`<a class="chip" data-f="${f.id}" href="#arbre-fait-${f.id}">${f.nom} <b>${f.ids.length}</b></a>`).join('')}</div>
 <label class="v-an"><span>En vie en <output>1850</output></span><input type="range" min="1650" max="2000" value="1850" aria-label="Allumer les ancêtres en vie cette année-là"></label></div>
 <section class="volet" aria-live="polite"></section><div class="v-cote">${accueilVolet()}</div></div>`;
 const vue={t:'',plein:1,h,prend:(r,x)=>!r||r==='arbre'&&/^(tout|fait-|en-\d)/.test(x)};
 vue.apres=r=>{
  const racine=r.querySelector('.vivant'),b=r.querySelector('.tout'),s=b.querySelector('svg'),bu=b.querySelector('#bulle'),vo=r.querySelector('.volet'),T=s.viewBox.baseVal.width,pct=b.querySelector('output'),cel=[...s.querySelectorAll('a[data-id]')],an=r.querySelector('.v-an input'),anT=r.querySelector('.v-an output');
  const tx=[...s.querySelectorAll('text')].map(e=>({e,f:+e.getAttribute('font-size')||+e.parentNode.getAttribute('font-size'),an:e.classList.contains('an'),v:1}));
  const tel=()=>innerWidth<=860;let k=1,cx=0,cy=0,k0=1,repos=1,vol=0,W=b.clientWidth,H=b.clientHeight;const B=s.getBBox();
  const base=()=>{const m=Math.max(B.width/W,B.height/H)*Math.min(W,H)*1.03;return T/m},ech=()=>T/k/Math.min(W,H);
  const pose=()=>{const w=T/k,e=ech();s.setAttribute('viewBox',`${(cx-w/2).toFixed(1)} ${(cy-w/2).toFixed(1)} ${w.toFixed(1)} ${w.toFixed(1)}`);bu.hidden=true;pct.textContent=Math.round(k/k0*100)+' %';b.classList.toggle('libre',k>k0*1.04);
   for(const t of tx){const v=t.f/e>(t.an?8.5:5.2)?1:0;if(v!==t.v){t.v=v;t.e.style.display=v?'':'none'}}};
  const va=(x,y,z,ms=750)=>{cancelAnimationFrame(vol);const a=[cx,cy,k];if(doux()||document.hidden){cx=x;cy=y;k=z;return pose()}const t0=performance.now(),f=t=>{let u=Math.min(1,Math.max(0,(t-t0)/ms));u=u*u*(3-2*u);const q=a[2]*(z/a[2])**u,w=Math.abs(z-a[2])<1e-6?u:(1/a[2]-1/q)/(1/a[2]-1/z);cx=a[0]+(x-a[0])*w;cy=a[1]+(y-a[1])*w;k=q;pose();if(u<1&&b.isConnected)vol=requestAnimationFrame(f)};vol=requestAnimationFrame(f)};
  const tout=ms=>{repos=1;va(B.x+B.width/2,B.y+B.height/2,k0=base(),ms)};
  const borne=z=>Math.min(k0*16,Math.max(k0*.8,z));
  const zoom=(f,px=W/2,py=H/2,lent)=>{repos=0;const n=borne(k*f),e=ech(),dx=(px-W/2)*e,dy=(py-H/2)*e,x=cx+dx*(1-k/n),y=cy+dy*(1-k/n);if(lent)return va(x,y,n,320);cancelAnimationFrame(vol);cx=x;cy=y;k=n;pose()};
  // Vers une personne : assez près pour lire son nom, avec la suite de sa lignée vers Camille autour
  const vers=id=>{const c=centres[id];if(!c)return;repos=0;if(c.n===1)return va(0,0,k0*1.7,900);const m=1.12,L=c.l*.75,fit=Math.max((Math.abs(c.x)+L*1.6)/W,(Math.abs(c.y)+L*1.6)/H)*m,lu=Math.max(c.l/(tel()?112:120),c.h/(H*.5)),e=Math.min(fit,lu),z=Math.min(borne(T/Math.min(W,H)/e),k0*3.8),q=e<fit?1-.5*(e/fit)**2:.5;va(c.x*q,c.y*q,z,900)};
  const allume=(ids,cl)=>{const S=ids&&new Set(ids);s.classList.toggle('filtre',!!S);s.classList.toggle('voie',cl==='voie');cel.forEach(a=>a.classList.toggle('on',!!S&&S.has(a.dataset.id)))};
  const maj=x=>{const f=x.startsWith('fait-')&&FAITS.find(f=>f.id===x.slice(5)),y=/^en-\d{4}$/.test(x)&&+x.slice(3),id=x.startsWith('tout-')&&TOUS[P[x.slice(5)]?.so]&&x.slice(5);cel.forEach(a=>a.classList.toggle('ici',a.dataset.id===id));
   racine.dataset.mode=id?'fiche':f?'fait':y?'an':'';r.querySelectorAll('.chip').forEach(a=>{const ok=f&&a.dataset.f===f.id;a.classList.toggle('actif',!!ok);a.href=ok?'#accueil':'#arbre-fait-'+a.dataset.f;if(ok){const q=a.parentNode;q.scrollBy?.({left:a.getBoundingClientRect().left-q.getBoundingClientRect().left-40,behavior:'smooth'})}});r.querySelector('.v-an').classList.toggle('actif',!!y);
   if(id){const v=[];for(let n=centres[id].n;n>=1;n>>=1)v.push(TOUS[n]);allume(v,'voie');vo.innerHTML=fiche(id)}
   else if(f){allume(f.ids);vo.innerHTML=voletFait(f.titre,f.texte,f.ids,f.lien)}
   else if(y){annee(y);an.value=y}
   else{allume(null);vo.innerHTML=''}
   vo.scrollTop=0;if(tel()&&x!=='')scrollTo(0,0);
   W=b.clientWidth;H=b.clientHeight;k0=base();id?vers(id):!repos||k!==k0?tout():pose();
   return id?P[id].n:f?f.titre:y?'En vie en '+y:''};
  const annee=y=>{anT.textContent=y;const l=vivants(y);allume(l);racine.dataset.mode='an';r.querySelector('.v-an').classList.add('actif');r.querySelectorAll('.chip.actif').forEach(a=>{a.classList.remove('actif');a.href='#arbre-fait-'+a.dataset.f});vo.innerHTML=voletFait(l.length?`${l.length>1?l.length+' ancêtres':'Un ancêtre'} en vie en ${y}`:`En ${y}, personne de connu`,l.length?'On ne compte que ceux dont on connaît la naissance et la mort. Il y en avait donc d’autres.':'Aucun ancêtre dont on connaisse à la fois la naissance et la mort ne vivait cette année-là.',l,'',y)};
  an.oninput=()=>{const o=racine.dataset.mode;annee(+an.value);if(o!=='an'||!repos){W=b.clientWidth;H=b.clientHeight;tout(300)}};an.onchange=()=>history.replaceState(null,'','#arbre-en-'+an.value);
  vue.maj=maj;vue.la=()=>b.isConnected;
  b.querySelector('.zoom').onclick=e=>{const q=e.target.closest('button');if(!q)return;if('plein'in q.dataset)return document.fullscreenElement?document.exitFullscreen():racine.requestFullscreen?.();const z=+q.dataset.z;z?zoom(z,W/2,H/2,1):tout()};
  if(!racine.requestFullscreen)b.querySelector('[data-plein]').hidden=true;
  const pos=e=>{const q=b.getBoundingClientRect();return[e.clientX-q.left,e.clientY-q.top]},d=new Map();let bouge=0;
  b.addEventListener('wheel',e=>{if(tel()&&!e.ctrlKey&&!b.classList.contains('libre'))return;e.preventDefault();zoom(Math.exp(-e.deltaY*(e.ctrlKey?.01:.0016)*(e.deltaMode?16:1)),...pos(e))},{passive:false});
  b.addEventListener('pointerdown',e=>{if(e.target.closest('.zoom'))return;cancelAnimationFrame(vol);if(!d.size)bouge=0;d.set(e.pointerId,pos(e))});
  const mv=e=>{const a=d.get(e.pointerId),n=pos(e);if(!a){const l=e.pointerType==='mouse'&&e.target.closest?.('a[data-n]');bu.hidden=!l||!b.contains(l);if(!bu.hidden){bu.innerHTML=`<b>${esc(l.dataset.n)}</b><br>${esc(l.dataset.i)}`;const m=bu.offsetWidth/2+8;bu.style.left=Math.min(W-m,Math.max(m,n[0]))+'px';bu.style.top=Math.max(90,n[1])+'px'}return}
   bouge+=Math.hypot(n[0]-a[0],n[1]-a[1]);if(d.size===1){if(bouge>6){repos=0;b.classList.add('tire');cx-=(n[0]-a[0])*ech();cy-=(n[1]-a[1])*ech();pose()}}else{const o=[...d].find(([i])=>i!==e.pointerId)[1],d0=Math.hypot(a[0]-o[0],a[1]-o[1]),d1=Math.hypot(n[0]-o[0],n[1]-o[1]);if(d0>5)zoom(d1/d0,(n[0]+o[0])/2,(n[1]+o[1])/2)}d.set(e.pointerId,n)};
  const fin=new AbortController(),opt={signal:fin.signal},up=e=>{d.delete(e.pointerId);b.classList.remove('tire');if(!b.isConnected)fin.abort()};
  addEventListener('pointermove',mv,opt);addEventListener('pointerup',up,opt);addEventListener('pointercancel',up,opt);
  b.addEventListener('click',e=>{if(bouge>6){e.preventDefault();e.stopPropagation()}},true);b.addEventListener('dragstart',e=>e.preventDefault());
  addEventListener('keydown',e=>{if(!b.isConnected)return fin.abort();if(e.target.matches('input,textarea')||document.querySelector('dialog[open]'))return;if(e.key==='Escape'&&racine.dataset.mode&&!document.fullscreenElement)location.hash='accueil';if(e.key==='+'||e.key==='=')zoom(1.6,W/2,H/2,1);if(e.key==='-')zoom(.625,W/2,H/2,1);if(e.key==='0')tout()},opt);
  new ResizeObserver(()=>{if(!b.isConnected||W===b.clientWidth&&H===b.clientHeight)return;W=b.clientWidth;H=b.clientHeight;const r0=repos;k0=base();r0?tout(1):pose()}).observe(b);
  r.querySelector('.compte').innerHTML=`<b data-n="${cel.length-1}">${cel.length-1}</b> ancêtres, <b data-n="${g}">${g}</b> générations avant Camille, depuis <b>1625</b> environ`;
  brancheVolet(vo,racine);
  k0=base();cx=B.x+B.width/2;cy=B.y+B.height/2;k=k0;
  // Première visite : on part de Camille, puis l'arbre se découvre en entier
  if(!ouvert&&!x0&&!doux()){cx=cy=0;k=k0*3.2;pose();s.classList.add('pousse');setTimeout(()=>{if(b.isConnected&&!racine.dataset.mode&&repos)tout(1900)},700);setTimeout(()=>s.classList.remove('pousse'),2600)}else pose();
  ouvert=1;const init=x0||'';if(init||!s.classList.contains('pousse'))maj(init);
  vue.titre=init?1:0};
 return vue}
const voletFait=(t,x,ids,lien,y)=>`<div class="v-fait"><div class="v-dit"><a class="v-ferme" href="#accueil">${ico('ferme')}Tout rallumer</a><h2>${esc(t)}</h2><p>${esc(x)}</p>${lien?`<p><a class="b" href="#histoire-${lien[0]}">${esc(lien[1])}</a></p>`:''}</div><ol class="v-noms">${ids.map(i=>P[i]).sort((a,b)=>(b.a||b.z||0)-(a.a||a.z||0)).map(p=>`<li><a style="${coul(p)}" href="#arbre-tout-${p.id}"><b>${esc(p.n)}</b><small>${esc([annees(p),y?(y-p.a>0?`${y-p.a} an${y-p.a>1?"s":""} environ`:'')||'naît cette année-là':p.m].filter(Boolean).join(', '))}</small></a></li>`).join('')}</ol></div>`;
