// L'arbre en éventail : l'accueil et la vue d'ensemble.
import {P,SOSA as TOUS,HA,esc,ico,annees,coul,fiche,accueilVolet,fratrie} from './app.js';
import {geo} from './theme.js';
const NF=['Auvity','Floquet','Beaujard','Rapinat','Velay','Volle','Lepreux','Desjardins'];
const gen=n=>31-Math.clz32(n);
export const usage=p=>p.v?['',p.n]:[p.n.split(' ').length>1?nomDe(p):'',p.c];
const nomDe=q=>{const p={...q,n:q.n.replace(/ \(.*\)$/,'')};return p.n.startsWith(p.c)?p.n.slice(p.c.length).trim().split(' ').pop():p.n.split(' ').pop()};
// Visuel « plan du géomètre » : rose d'un côté, paille de l'autre, une nuance par grand-parent
const LAVIS=['#f9d6dc','#f3b3bf','#f7ecc8','#eed79a'],tonGeo=n=>{const g=gen(n);return g===0?'#fff':g===1?(n===2?'#f6c3cc':'#f3e3b4'):`color-mix(in srgb,${LAVIS[(n>>g-2)-4]} ${Math.max(42,100-(g-2)*9)}%,#fff)`};
const ton=n=>{if(geo())return tonGeo(n);const g=gen(n);if(g===0)return'#fff';if(g<3){const a=n<<(3-g),f=NF.slice(a-8,a-8+(1<<(3-g)));return`color-mix(in oklab,var(--${f[0]}) 42%,color-mix(in oklab,var(--${f[f.length-1]}) 38%,#fff))`.replace('42%',g===1?'30%':'34%')}
 const f=NF[(n>>(g-3))-8];return`color-mix(in srgb,var(--${f}) ${Math.max(20,52-(g-3)*7+(n&1?0:5))}%,#fff)`};

// Anneaux de l'arbre entier : larges au milieu, où tiennent les prénoms composés, plus étroits au bord
const LARG=g=>{const o=[112];for(let i=1;i<=g;i++)o.push(o[i-1]+(i<4?172:i<8?212:150));return o};
export const centres={};
// Le terrain du géomètre : des limites un peu irrégulières, et une rivière entre les deux côtés
const terrain=(eau,R)=>{let A=0,C=0;const L=r=>18+r*.013,
 bouge=(x,y)=>{const k=Math.min(1,Math.hypot(x,y)/R[R.length-1]*2)*(eau?9:4);return[x+k*(Math.sin(x/83+y/131)+Math.sin(y/61-x/97+1.3)),y+k*(Math.sin(y/89-x/127+2)+Math.sin(x/67+y/103+.6))]},
 xy=(r,a)=>bouge(r*Math.cos(a),r*Math.sin(a)).map(v=>v.toFixed(1)).join(' ');
 const serre=(n,r,a)=>{if(!eau||n<2)return a;const g=gen(n),[u,v]=n>>g-1===2?[A,C]:[C,A+2*Math.PI],w=L(r)/r;return u+w+(a-u)*(1-2*w/(v-u))};
 return{serre,cotes:(a,c)=>{A=a;C=c},
  parcelle:(n,r0,r1,a,b)=>{const l=[],arc=(r,a,b)=>{const k=Math.max(1,Math.round(Math.abs(b-a)*r/(eau?95:60)));for(let i=0;i<=k;i++)l.push(xy(r,serre(n,r,a+(b-a)*i/k)))};arc(r0,a,b);arc(r1,b,a);return'M'+l.join('L')+'Z'},
  riviere:Z=>eau?[A,C].map(c=>{const d=[[],[]];for(let r=R[0]-20;r<=Z+30;r+=70)[-1,1].forEach((s,i)=>d[i].push(xy(r,c+s*L(r)/r)));return`<path class="eau" d="M${d[0].join('L')}L${d[1].reverse().join('L')}Z"/>`}).join(''):''}};
export function eventail({gens,petit,nu,entier,hardy,part:sien,couleur}){
 if(sien)hardy=1;const SOSA=sien||(hardy?HA:TOUS),serre=entier||hardy,teinte=hardy?n=>`color-mix(in srgb,var(--${couleur||'Hardy'}) ${52-gen(n)*6+(n&1?0:7)}%,#fff)`:ton;
 const h=entier?170:petit?0:0,R=entier?LARG(gens):petit?[78,190,330,500]:nu?[60,140,220,300,380,460]:gens>4?[72,166,262,356,456,576]:[74,168,268,378,520];
 const poids={},calc=n=>poids[n]=gen(n)>=gens||(!SOSA[2*n]&&!SOSA[2*n+1])?1:(SOSA[2*n]?calc(2*n):0)+(SOSA[2*n+1]?calc(2*n+1):0);if(serre)calc(1);
 const o=[],t=[],pt=(r,a)=>`${(r*Math.cos(a)).toFixed(1)} ${(r*Math.sin(a)).toFixed(1)}`;let id=0;
 const cad=geo()&&!nu,plan=cad&&terrain(entier&&!hardy,R),fond=[];
 const part=(n,a,b)=>{const g=gen(n),p=P[SOSA[n]];if(!p||g>gens)return;const a0=a,b0=b;if(cad&&g){const r=(R[g-1]+R[g])/2;a=plan.serre(n,r,a);b=plan.serre(n,r,b)}
  if(g){const r0=R[g-1],r1=R[g],L=b-a>Math.PI?1:0,m=(a+b)/2,sur=(r0+r1)/2;let tx='';
   if(!nu){const radial=hardy?g>1&&(b-a)*r0<(petit?170:140):g>=(serre?3:petit?3:4);let[nom,pre]=usage(p);const an=entier?annees(p):'';if(radial&&!entier&&pre.length>11)pre=pre.split(' ')[0];let fs=entier?Math.min(radial?44:50,(b-a)*r0*(radial?.42:.2),radial?(r1-r0-14)/(Math.max(pre.length*.5,nom.length*.47)):50):petit?[0,34,31,29][g]:(gens>4?[0,28,26,23,20,18.5]:[0,25,22,19,17.5])[g];if(radial&&!entier)fs=Math.min(fs,(r1-r0-10)/Math.max(pre.length*.52,nom.length*.47));
    if(radial){let d=m*180/Math.PI,f=Math.cos(m)<-.001;tx=`<g transform="rotate(${(d+(f?180:0)).toFixed(2)}) translate(${(f?-sur:sur).toFixed(1)} 0)" text-anchor="middle" font-size="${fs.toFixed(1)}">${nom&&(b-a)*r0>fs*2?`<text y="${(-fs*.14).toFixed(1)}" class="gros">${esc(pre)}</text><text y="${(fs*.86).toFixed(1)}">${esc(nom)}</text>${entier&&an&&(b-a)*r0>fs*3.05?`<text class="an" y="${(fs*1.4).toFixed(1)}" font-size="${(fs*.44).toFixed(1)}">${num(n)}${esc(an)}</text>`:''}`:`<text y="${(fs*.32).toFixed(1)}">${esc((pre+' '+nom).trim())}</text>`}</g>`}
    else{const bas=entier&&Math.sin(m)>.3,arc=r=>{const q='e'+(++id);t.push(`<path id="${q}" fill="none" d="M${pt(r,bas?b:a)}A${r} ${r} 0 ${L} ${bas?0:1} ${pt(r,bas?a:b)}"/>`);return q},l=(r,s,c,f=fs)=>`<text font-size="${f.toFixed(1)}" text-anchor="middle"${c?` class="${c}"`:''}><textPath href="#${arc(r)}" startOffset="50%">${c==='an'?num(n):''}${esc(s)}</textPath></text>`;
     tx=nom?(bas?l(sur-fs*.1,pre,'gros')+l(sur+fs*1,nom)+(an?l(sur+fs*1.55,an,'an',fs*.42):''):l(sur+fs*.18,pre,'gros')+l(sur-fs*.85,nom)+(an?l(sur-fs*1.4,an,'an',fs*.42):'')):l(sur+(bas?fs*.3:-fs*.3),pre,'gros')}}
   if(entier&&!centres[p.id])centres[p.id]={x:sur*Math.cos(m),y:sur*Math.sin(m),n,l:r1-r0,h:(b-a)*sur};
   const d=cad?plan.parcelle(n,r0,r1,a0,b0):`M${pt(r0,a)}A${r0} ${r0} 0 ${L} 1 ${pt(r0,b)}L${pt(r1,b)}A${r1} ${r1} 0 ${L} 0 ${pt(r1,a)}Z`;
   if(cad)fond.push(d);a=a0;b=b0;
   o.push(nu?`<path d="${d}" fill="${teinte(n)}"/>`:`<a href="#${entier?'arbre-tout':'personne'}-${p.id}"${entier?` data-id="${p.id}" data-s="${n}" style="--c:var(--${NF[(n<8?n<<3-g:n>>g-3)-8]});--g:${g}"`:''} data-n="${esc(p.n)}" data-i="${esc([annees(p),p.r].filter(Boolean).join('. '))}" aria-label="${esc(p.n+', '+p.r)}"${entier?' tabindex="-1"':''}><path d="${d}" fill="${teinte(n)}"${p.st==='prouve'||p.v?'':' stroke-dasharray="9 7" style="stroke:#8a5200;stroke-width:2.5"'}/>${tx}</a>`)}
  const pa=SOSA[2*n],ma=SOSA[2*n+1];let c=(a+b)/2;if(serre&&(pa||ma)){const w=pa?poids[2*n]||0:0,x=ma?poids[2*n+1]||0:0;if(hardy)c=a+(b-a)*Math.sqrt(w)/(Math.sqrt(w)+Math.sqrt(x)||1);else if(w+x)c=a+(b-a)*w/(w+x)}
  if(pa)part(2*n,a,c);if(ma)part(2*n+1,c,b)};
 const Z=R[gens];
 const num=n=>cad&&entier&&!hardy?`<tspan class="no">${n}</tspan> `:'';
 if(entier){if(cad&&!hardy)plan.cotes(Math.PI/2,Math.PI/2+2*Math.PI*(poids[2]||0)/((poids[2]||0)+(poids[3]||0)));part(1,Math.PI/2,Math.PI*2.5)}else part(1,Math.PI,2*Math.PI);
 // La sœur jumelle de Camille, à ses côtés au cœur de l'arbre
 const jum=!nu&&!sien&&!hardy?fratrie(SOSA[1])[0]:null,et=jum?`<a href="#personne-${jum}" data-n="${esc(P[jum].n)}" data-i="${esc(P[jum].r)}" aria-label="${esc(P[jum].c+', '+P[jum].r)}"><text class="gros" y="${entier?36:-R[0]*.1}" text-anchor="middle" font-size="${entier?30:petit?22:20}">et ${esc(P[jum].c)}</text></a>`:'';
 const coeur=nu?`<circle r="${R[0]}" fill="var(--parent)"/>`:`<a href="#arbre${entier?'-tout':''}-${SOSA[1]}"${entier?` data-id="${SOSA[1]}" data-s="1"`:''} aria-label="${P[SOSA[1]].c}, le point de départ"><circle r="${R[0]-3}" fill="var(--parent)"/><text class="gros" y="${entier?(jum?-8:12):-R[0]*(jum?.45:.3)}" text-anchor="middle" font-size="${Math.min(entier?50:petit?34:29,R[0]*3.7/P[SOSA[1]].c.length)}">${P[SOSA[1]].c}</text></a>`;
 return`<svg class="eventail" viewBox="${-Z-4} ${-Z-4} ${2*Z+8} ${entier?2*Z+8:Z+6}"${nu?' preserveAspectRatio="xMidYMax slice" aria-hidden="true"':' role="group" aria-label="Arbre en éventail"'}><defs>${t.join('')}</defs><clipPath id="demi${hardy?2:petit?1:0}"><rect x="${-Z-4}" y="${-Z-4}" width="${2*Z+8}" height="${Z+4}"/></clipPath>${cad?`<path class="lisere" d="${fond.join('')}"/>${plan.riviere(Z)}`:''}${o.join('')}${entier?coeur+et:`<g clip-path="url(#demi${hardy?2:petit?1:0})">${coeur}</g>${et}`}</svg>`}

// Les deux façons de regarder l'arbre
export const vues=ici=>`<nav class="choix vues" aria-label="Façons de voir l’arbre">${(geo()?[['accueil','Le plan'],['arbre-tout','En cercle'],['arbre-entier','Arbre entier']]:[['accueil','En cercle'],['arbre-entier','Arbre entier']]).map(([h,t])=>`<a href="#${h}"${ici===h.replace('arbre-','')?' aria-current="page"':''}>${t}</a>`).join('')}</nav>`;
// La fiche s'ouvre en bas : onglets et bouton pour l'agrandir
export const brancheVolet=(vo,racine)=>vo.addEventListener('click',e=>{const g=e.target.closest('[data-grand]');if(g){const h=racine.classList.toggle('haute');g.setAttribute('aria-pressed',h);g.lastChild.textContent=h?'Réduire':'Agrandir';return}
 const t=e.target.closest('[data-onglet]');if(!t)return;vo.querySelectorAll('[data-onglet]').forEach(q=>q.setAttribute('aria-selected',q===t));vo.querySelectorAll('[data-pan]').forEach(q=>q.hidden=q.dataset.pan!==t.dataset.onglet)});
// Pointillé : lien de l'enfant à prouver, ou parent supposé au bout de la branche
export const flou=(par,enf)=>P[enf].st!=='prouve'||P[par].st!=='prouve'&&!P[par].pe&&!P[par].me;
// L'arbre entier, vivant : on zoome, on ouvre une fiche en bas.
let ouvert=0;
const doux=()=>matchMedia('(prefers-reduced-motion:reduce)').matches;
export function arbreVivant(x0){
 const g=Math.max(...Object.keys(TOUS).map(n=>gen(+n)));
 const h=`<div class="vivant"><header class="v-titre"><h1 data-titre>Les murmures du passé</h1><p class="sous">L’histoire des familles Auvity et Velay</p><p class="compte"></p>${vues(geo()?'tout':'accueil')}</header>
 <div class="tout">${eventail({gens:g,entier:1})}<div class="zoom"><button data-z="1.6" aria-label="Agrandir">+</button><output aria-label="Zoom">100 %</output><button data-z=".625" aria-label="Réduire">−</button><button data-z="0" aria-label="Voir tout l’arbre">${ico('tout')}</button><button data-plein aria-label="Plein écran">${ico('plein')}</button></div><div id="bulle" hidden></div></div>
 <section class="volet" aria-live="polite"></section><div class="v-cote">${accueilVolet()}</div></div>`;
 const vue={t:'',plein:1,h,prend:(r,x)=>!r&&!geo()||r==='arbre'&&/^(tout|fait-|en-\d)/.test(x)};
 vue.apres=r=>{
  const racine=r.querySelector('.vivant'),b=r.querySelector('.tout'),s=b.querySelector('svg'),bu=b.querySelector('#bulle'),vo=r.querySelector('.volet'),T=s.viewBox.baseVal.width,pct=b.querySelector('output'),cel=[...s.querySelectorAll('a[data-id]')];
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
  const maj=x=>{const id=x.startsWith('tout-')&&TOUS[P[x.slice(5)]?.so]&&x.slice(5);cel.forEach(a=>a.classList.toggle('ici',a.dataset.id===id));
   racine.dataset.mode=id?'fiche':'';
   if(id){const v=[];for(let n=centres[id].n;n>=1;n>>=1)v.push(TOUS[n]);allume(v,'voie');vo.innerHTML=geo()?fiche(id).replace('href="#accueil"','href="#arbre-tout"'):fiche(id)}else{allume(null);vo.innerHTML=''}
   vo.scrollTop=0;if(tel()&&x!=='')scrollTo(0,0);
   W=b.clientWidth;H=b.clientHeight;k0=base();id?vers(id):!repos||k!==k0?tout():pose();
   return id?P[id].n:''};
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
  addEventListener('keydown',e=>{if(!b.isConnected)return fin.abort();if(e.target.matches('input,textarea')||document.querySelector('dialog[open]'))return;if(e.key==='Escape'&&racine.dataset.mode&&!document.fullscreenElement)location.hash=geo()?'arbre-tout':'accueil';if(e.key==='+'||e.key==='=')zoom(1.6,W/2,H/2,1);if(e.key==='-')zoom(.625,W/2,H/2,1);if(e.key==='0')tout()},opt);
  new ResizeObserver(()=>{if(!b.isConnected||W===b.clientWidth&&H===b.clientHeight)return;W=b.clientWidth;H=b.clientHeight;const r0=repos;k0=base();r0?tout(1):pose()}).observe(b);
  r.querySelector('.compte').innerHTML=`<b data-n="${cel.length-1}">${cel.length-1}</b> ancêtres, <b data-n="${g}">${g}</b> générations avant Camille, depuis <b>1625</b> environ`;
  brancheVolet(vo,racine);
  k0=base();cx=B.x+B.width/2;cy=B.y+B.height/2;k=k0;
  // Première visite : on part de Camille, puis l'arbre se découvre en entier
  if(!ouvert&&!x0&&!doux()){cx=cy=0;k=k0*3.2;pose();s.classList.add('pousse');setTimeout(()=>{if(b.isConnected&&!racine.dataset.mode&&repos)tout(1900)},700);setTimeout(()=>s.classList.remove('pousse'),2600)}else pose();
  ouvert=1;const init=x0||'';if(init||!s.classList.contains('pousse'))maj(init);
  vue.titre=init?1:0};
 return vue}
