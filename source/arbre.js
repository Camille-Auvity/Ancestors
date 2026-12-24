// L'arbre : éventail (accueil, vue d'ensemble) et vue de proche en proche.
import {P,SOSA as TOUS,HA,esc,ico,annees,coul,enfants,fratrie,STATUT} from './app.js';
const NF=['Auvity','Floquet','Beaujard','Rapinat','Velay','Volle','Lepreux','Desjardins'];
const gen=n=>31-Math.clz32(n),usage=p=>p.v?['',p.n]:[p.n.split(' ').length>1?nomDe(p):'',p.c];
const nomDe=q=>{const p={...q,n:q.n.replace(/ \(.*\)$/,'')};return p.n.startsWith(p.c)?p.n.slice(p.c.length).trim().split(' ').pop():p.n.split(' ').pop()};
const ton=n=>{const g=gen(n);if(g===0)return'#fff';if(g<3){const a=n<<(3-g),f=NF.slice(a-8,a-8+(1<<(3-g)));return`color-mix(in oklab,var(--${f[0]}) 42%,color-mix(in oklab,var(--${f[f.length-1]}) 38%,#fff))`.replace('42%',g===1?'30%':'34%')}
 const f=NF[(n>>(g-3))-8];return`color-mix(in srgb,var(--${f}) ${Math.max(20,52-(g-3)*7+(n&1?0:5))}%,#fff)`};

export function eventail({gens,petit,nu,entier,hardy,part:sien,couleur}){
 if(sien)hardy=1;const SOSA=sien||(hardy?HA:TOUS),serre=entier||hardy,teinte=hardy?n=>`color-mix(in srgb,var(--${couleur||'Hardy'}) ${52-gen(n)*6+(n&1?0:7)}%,#fff)`:ton;
 const h=entier?170:petit?0:0,R=entier?[95,...Array.from({length:gens},(_,i)=>95+(i+1)*165)]:petit?[78,190,330,500]:nu?[60,140,220,300,380,460]:gens>4?[72,166,262,356,456,576]:[74,168,268,378,520];
 const poids={},calc=n=>poids[n]=gen(n)>=gens||(!SOSA[2*n]&&!SOSA[2*n+1])?1:(SOSA[2*n]?calc(2*n):0)+(SOSA[2*n+1]?calc(2*n+1):0);if(serre)calc(1);
 const o=[],t=[],pt=(r,a)=>`${(r*Math.cos(a)).toFixed(1)} ${(r*Math.sin(a)).toFixed(1)}`;let id=0;
 const part=(n,a,b)=>{const g=gen(n),p=P[SOSA[n]];if(!p||g>gens)return;
  if(g){const r0=R[g-1],r1=R[g],L=b-a>Math.PI?1:0,m=(a+b)/2,sur=(r0+r1)/2;let tx='';
   if(!nu){const radial=hardy?g>1&&(b-a)*r0<(petit?170:140):g>=(serre?3:petit?3:4);let[nom,pre]=usage(p);if(radial&&!entier&&pre.length>11)pre=pre.split(' ')[0];let fs=entier?Math.min(34,(b-a)*r0*.42,radial?152/(Math.max(pre.length*.47,nom.length*.47)):34):petit?[0,34,31,29][g]:(gens>4?[0,28,26,23,20,18.5]:[0,25,22,19,17.5])[g];if(radial&&!entier)fs=Math.min(fs,(r1-r0-10)/Math.max(pre.length*.52,nom.length*.47));
    if(radial){let d=m*180/Math.PI,f=Math.cos(m)<-.001;tx=`<g transform="rotate(${(d+(f?180:0)).toFixed(2)}) translate(${(f?-sur:sur).toFixed(1)} 0)" text-anchor="middle" font-size="${fs.toFixed(1)}">${nom&&(b-a)*r0>fs*2?`<text y="${(-fs*.14).toFixed(1)}" class="gros">${esc(pre)}</text><text y="${(fs*.86).toFixed(1)}">${esc(nom)}</text>`:`<text y="${(fs*.32).toFixed(1)}">${esc((pre+' '+nom).trim())}</text>`}</g>`}
    else{const bas=entier&&Math.sin(m)>.3,arc=r=>{const q='e'+(++id);t.push(`<path id="${q}" fill="none" d="M${pt(r,bas?b:a)}A${r} ${r} 0 ${L} ${bas?0:1} ${pt(r,bas?a:b)}"/>`);return q},l=(r,s,c)=>`<text font-size="${fs}" text-anchor="middle"${c?` class="${c}"`:''}><textPath href="#${arc(r)}" startOffset="50%">${esc(s)}</textPath></text>`;
     tx=nom?(bas?l(sur-fs*.1,pre,'gros')+l(sur+fs*1,nom):l(sur+fs*.18,pre,'gros')+l(sur-fs*.85,nom)):l(sur-fs*.3,pre,'gros')}}
   const d=`M${pt(r0,a)}A${r0} ${r0} 0 ${L} 1 ${pt(r0,b)}L${pt(r1,b)}A${r1} ${r1} 0 ${L} 0 ${pt(r1,a)}Z`;
   o.push(nu?`<path d="${d}" fill="${teinte(n)}"/>`:`<a href="#${entier?'arbre':'personne'}-${p.id}" data-n="${esc(p.n)}" data-i="${esc([annees(p),p.r].filter(Boolean).join('. '))}" aria-label="${esc(p.n+', '+p.r)}"${entier?' tabindex="-1"':''}><path d="${d}" fill="${teinte(n)}"${p.st==='prouve'||p.v?'':' stroke-dasharray="9 7" style="stroke:#8a5200;stroke-width:2.5"'}/>${tx}</a>`)}
  const pa=SOSA[2*n],ma=SOSA[2*n+1];let c=(a+b)/2;if(serre&&(pa||ma)){const w=pa?poids[2*n]||0:0,x=ma?poids[2*n+1]||0:0;if(hardy)c=a+(b-a)*Math.sqrt(w)/(Math.sqrt(w)+Math.sqrt(x)||1);else if(w+x)c=a+(b-a)*w/(w+x)}
  if(pa)part(2*n,a,c);if(ma)part(2*n+1,c,b)};
 const Z=R[gens];
 if(entier)part(1,Math.PI/2,Math.PI*2.5);else part(1,Math.PI,2*Math.PI);
 const coeur=nu?`<circle r="${R[0]}" fill="var(--parent)"/>`:`<a href="#arbre-${SOSA[1]}" aria-label="${P[SOSA[1]].c}, le point de départ"><circle r="${R[0]-3}" fill="var(--parent)"/><text class="gros" y="${entier?12:-R[0]*.3}" text-anchor="middle" font-size="${Math.min(entier?40:petit?34:29,R[0]*3.7/P[SOSA[1]].c.length)}">${P[SOSA[1]].c}</text></a>`;
 return`<svg class="eventail" viewBox="${-Z-4} ${-Z-4} ${2*Z+8} ${entier?2*Z+8:Z+6}"${nu?' preserveAspectRatio="xMidYMax slice" aria-hidden="true"':' role="group" aria-label="Arbre en éventail"'}><defs>${t.join('')}</defs><clipPath id="demi${hardy?2:petit?1:0}"><rect x="${-Z-4}" y="${-Z-4}" width="${2*Z+8}" height="${Z+4}"/></clipPath>${o.join('')}${entier?coeur:`<g clip-path="url(#demi${hardy?2:petit?1:0})">${coeur}</g>`}</svg>`}

const tete=(quoi)=>`<div class="arbre-tete"><h1>L’arbre</h1><div class="choix"><a href="#arbre-cam"${quoi?'':' aria-current="page"'}>De proche en proche</a><a href="#arbre-tout"${quoi?' aria-current="page"':''}>Vue d’ensemble</a></div></div>`;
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

export function arbreEntier(){
 const g=Math.max(...Object.keys(TOUS).map(n=>gen(+n)));
 return{t:'Arbre entier',plein:1,h:`${tete(1)}<div class="tout">${eventail({gens:g,entier:1})}<div class="zoom"><button data-z="1.5" aria-label="Agrandir">+</button><button data-z=".67" aria-label="Réduire">−</button></div><div class="legende-f">${NF.map(f=>`<span style="--c:var(--${f})"><i></i>${f}</span>`).join('')}</div><div id="bulle" hidden></div></div>`,
 apres:r=>{const b=r.querySelector('.tout'),s=b.querySelector('svg'),bu=b.querySelector('#bulle'),large=innerWidth>860&&!matchMedia('(pointer:coarse)').matches,v0=s.viewBox.baseVal,T=v0.width;let k=1,cx=0,cy=0;{const q=s.getBBox();if(large)b.style.height=Math.round(Math.max(b.clientHeight,b.clientWidth*q.height/q.width))+'px';const m=Math.max(q.width/b.clientWidth,q.height/b.clientHeight)*Math.min(b.clientWidth,b.clientHeight)*1.03;k=T/m;cx=q.x+q.width/2;cy=q.y+q.height/2}
  const pose=()=>{const w=T/k;s.setAttribute('viewBox',`${cx-w/2} ${cy-w/2} ${w} ${w}`);bu.hidden=true},ech=()=>T/k/Math.min(b.clientWidth,b.clientHeight);
  const zoom=(f,px=b.clientWidth/2,py=b.clientHeight/2)=>{const n=Math.min(14,Math.max(.6,k*f)),e=ech(),dx=(px-b.clientWidth/2)*e,dy=(py-b.clientHeight/2)*e;cx+=dx*(1-k/n);cy+=dy*(1-k/n);k=n;pose()};
  b.querySelector('.zoom').onclick=e=>{const z=e.target.dataset.z;if(z)zoom(+z)};
  const pos=e=>{const q=b.getBoundingClientRect();return[e.clientX-q.left,e.clientY-q.top]},d=new Map();let bouge=0;
  b.addEventListener('wheel',e=>{if(large&&!e.ctrlKey&&!e.metaKey)return;e.preventDefault();zoom(Math.exp(-e.deltaY*.0016),...pos(e))},{passive:false});
  b.addEventListener('pointerdown',e=>{if(e.target.closest('.zoom'))return;if(!d.size)bouge=0;d.set(e.pointerId,pos(e))});
  const mv=e=>{const a=d.get(e.pointerId),n=pos(e);if(!a){const l=e.target.closest?.('a[data-n]');bu.hidden=!l||!b.contains(l);if(!bu.hidden){bu.innerHTML=`<b>${esc(l.dataset.n)}</b><br>${esc(l.dataset.i)}`;bu.style.left=Math.min(b.clientWidth-150,Math.max(150,n[0]))+'px';bu.style.top=Math.max(90,n[1])+'px'}return}
   bouge+=Math.hypot(n[0]-a[0],n[1]-a[1]);if(d.size===1){if(bouge>6){cx-=(n[0]-a[0])*ech();cy-=(n[1]-a[1])*ech();pose()}}else{const o=[...d].find(([i])=>i!==e.pointerId)[1],d0=Math.hypot(a[0]-o[0],a[1]-o[1]),d1=Math.hypot(n[0]-o[0],n[1]-o[1]);if(d0>5)zoom(d1/d0,(n[0]+o[0])/2,(n[1]+o[1])/2)}d.set(e.pointerId,n)};
  const fin=new AbortController(),opt={signal:fin.signal},up=e=>{d.delete(e.pointerId);if(!b.isConnected)fin.abort()};
  addEventListener('pointermove',mv,opt);addEventListener('pointerup',up,opt);addEventListener('pointercancel',up,opt);addEventListener('hashchange',()=>fin.abort(),{once:true});
  b.addEventListener('click',e=>{if(bouge>6){e.preventDefault();e.stopPropagation()}},true);b.addEventListener('dragstart',e=>e.preventDefault());pose()}}}
