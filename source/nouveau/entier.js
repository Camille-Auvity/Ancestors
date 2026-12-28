// L'arbre entier, dessiné comme un arbre : Camille au pied, une génération par étage, les Hardy à côté d'Yvette.
import {P,SOSA,HA,esc,ico,annees,fiche,fratrie} from './app.js';
import {usage,vues} from './arbre.js';
const NF=['Auvity','Floquet','Beaujard','Rapinat','Velay','Volle','Lepreux','Desjardins'];
// Le tronc porte de grandes cases, les cimes de petites : l'arbre entier reste lisible d'un seul regard
const L=124,H=78,PAS=10,T=[12,10,8,6.6,4.2,2.4,1.5,1.1,1,1,1,1,1,1,1],Y=T.reduce((a,t,g)=>[...a,g?a[g-1]-H*(t+T[g-1])/2-245-34*t:0],[]),gen=n=>31-Math.clz32(n),fam=n=>gen(n)<3?null:NF[(n>>(gen(n)-3))-8];
const doux=()=>matchMedia('(prefers-reduced-motion:reduce)').matches;
// Chaque branche se serre contre sa voisine : g et d sont ses bords gauche et droit, étage par étage
const range=(S,n,e)=>{const F=[2*n,2*n+1].filter(i=>S[i]).map(i=>range(S,i,e+1));if(!F.length)return{x:{[n]:0},g:{[e]:-L*T[e]/2},d:{[e]:L*T[e]/2}};
 if(F.length===1){const f=F[0];return{x:{...f.x,[n]:0},g:{...f.g,[e]:-L*T[e]/2},d:{...f.d,[e]:L*T[e]/2}}}
 const[a,b]=F,w=colle(a,b,e>5?PAS:PAS*2.4),x={[n]:0},g={[e]:-L*T[e]/2},d={[e]:L*T[e]/2};
 for(const[f,k]of[[a,-w/2],[b,w/2]]){for(const i in f.x)x[i]=f.x[i]+k;for(const i in f.g){g[i]=Math.min(g[i]??1e9,f.g[i]+k);d[i]=Math.max(d[i]??-1e9,f.d[i]+k)}}return{x,g,d}};
const colle=(a,b,p)=>Math.max(...Object.keys(a.d).filter(i=>i in b.g).map(i=>a.d[i]-b.g[i]+p));
let plan;
const dresse=()=>{if(plan)return plan;const N=[],A=range(SOSA,1,0),h=range(HA,1,3),dx=colle(A,h,150);
 for(const n in A.x)N.push({id:SOSA[n],n:+n,g:gen(+n),x:A.x[n],f:fam(+n)});for(const n in h.x)N.push({id:HA[n],n:+n,g:gen(+n)+3,x:h.x[n]+dx,f:'Hardy',h:1});
 const O={};N.forEach(q=>{q.y=Y[q.g];O[(q.h?'h':'')+q.n]=q});return plan={N,O,par:Object.fromEntries(N.map(q=>[q.id,q]))}};
const ETAGES=['','Parents','Grands-parents','Arrière-grands-parents'];
export function arbreEntier(){
 const{N,O,par}=dresse(),teinte=q=>q.f?`var(--${q.f})`:q.n===1?'var(--parent)':q.n===2||q.n===4||q.n===5?'var(--cote-pere,#5b84a8)':'var(--cote-mere,#c06a80)',branches=[],cases=[];
 for(const q of N){const e=q.n>1&&O[(q.h?'h':'')+(q.n>>1)],p=P[q.id];
  if(e){const y0=e.y-H*T[e.g]/2,y1=q.y+H*T[q.g]/2,m=(y0-y1);branches.push(`<path data-b="${q.id}" d="M${e.x.toFixed(1)} ${y0}C${e.x.toFixed(1)} ${(y0-m*.55).toFixed(1)} ${q.x.toFixed(1)} ${(y1+m*.45).toFixed(1)} ${q.x.toFixed(1)} ${y1}" stroke="${teinte(q)}" stroke-width="${(3+T[q.g]*9).toFixed(1)}"${p.st==='prouve'||p.v?'':' stroke-dasharray="14 10"'}/>`)}
  const[nom,pre]=q.n===1&&!q.h?['',p.c]:usage(p),pr=pre.length>15?pre.split(' ')[0]:pre,f=(t,z,m)=>Math.min(z,(L-14)/Math.max(1,t.length*m)).toFixed(1),an=annees(p).replace(/ – /,'–');
  cases.push(`<a href="#arbre-entier-${q.id}" data-id="${q.id}" data-n="${esc(p.n)}" data-i="${esc([an,p.r].filter(Boolean).join('. '))}" aria-label="${esc(p.n+', '+p.r)}" transform="translate(${q.x.toFixed(1)} ${q.y.toFixed(1)}) scale(${T[q.g]})" style="--c:${teinte(q)}" class="g${q.g}${q.n===1&&!q.h?' racine':''}"><rect x="${-L/2}" y="${-H/2}" width="${L}" height="${H}" rx="7"${p.st==='prouve'||p.v?'':' stroke-dasharray="7 5" style="stroke:#8a5200"'}/>${nom?`<text class="gros" y="-12" font-size="${f(pr,22,.53)}">${esc(pr)}</text><text y="9" font-size="${f(nom,19,.5)}">${esc(nom)}</text>${an?`<text class="an" y="28" font-size="${f(an,14,.47)}">${esc(an)}</text>`:''}`:`<text class="gros" y="8" font-size="${f(pr,28,.53)}">${esc(pr)}</text>`}</a>`)}
 // Yvette et André : le second mariage qui relie les Hardy à la famille
 const y=O[15],a=O.h1,noce=`<path class="noce" d="M${y.x+L*T[3]/2} ${y.y}H${a.x-L*T[3]/2}"/><text class="noce-t" x="${(y.x+a.x)/2}" y="${y.y-60}">second mariage</text>`;
 const cimes=[...NF,'Hardy'].map(f=>{const l=N.filter(q=>q.f===f),x0=Math.min(...l.map(q=>q.x)),x1=Math.max(...l.map(q=>q.x)),y0=Math.min(...l.map(q=>q.y)),gm=Math.max(...l.map(q=>q.g)),h=l.filter(q=>q.g>gm-2);return{f,x0:x0-L*2,x1:x1+L*2,y0:y0-H/2,y1:Math.max(...l.map(q=>q.y))+H*T[3]/2,x:h.reduce((s,q)=>s+q.x,0)/h.length}});
 const X0=Math.min(...N.map(q=>q.x))-L,X1=Math.max(...N.map(q=>q.x))+L,Y0=Math.min(...N.map(q=>q.y))-H*2.6,Y1=H*T[0]*.6,G=Math.max(...N.map(q=>q.g));
 const moy=g=>{const l=N.filter(q=>q.g===g&&P[q.id].a).map(q=>P[q.id].a).sort((a,b)=>a-b);return l.length?Math.round(l[l.length>>1]/10)*10:0};
 // La sœur jumelle, au pied de l'arbre à côté de Camille
 const so=fratrie(SOSA[1])[0],c1=O[1];if(so){const x=c1.x+L*T[0]+90;branches.push(`<path class="jumeaux" d="M${c1.x+L*T[0]/2} ${c1.y}H${x-L*T[0]/2}"/>`);
  cases.push(`<a href="#personne-${so}" data-n="${esc(P[so].n)}" data-i="${esc(P[so].r)}" aria-label="${esc(P[so].n+', '+P[so].r)}" transform="translate(${x} ${c1.y}) scale(${T[0]})" class="g0 racine"><rect x="${-L/2}" y="${-H/2}" width="${L}" height="${H}" rx="7"/><text class="gros" y="8" font-size="28">${esc(P[so].c)}</text></a>`)}
 const h=`<div class="vivant entier"><header class="e-tete"><h1>L’arbre entier</h1>${vues('entier')}<div class="v-chips" role="group" aria-label="Aller à une famille">${cimes.map(c=>`<button class="chip" data-f="${c.f}" style="--c:var(--${c.f})">${c.f}</button>`).join('')}</div></header>
 <div class="tout"><svg class="grand" role="group" aria-label="Arbre entier, Camille en bas"><g class="branches">${branches.join('')}${noce}</g>${cases.join('')}<g class="cimes">${cimes.map(c=>`<text data-f="${c.f}" style="fill:color-mix(in srgb,var(--${c.f}) 82%,#000)">${c.f}</text>`).join('')}</g></svg>
 <ol class="etages" aria-hidden="true">${Array.from({length:G+1},(_,g)=>`<li>${g?`<b>${ETAGES[g]||g+'e génération'}</b>${g>1&&moy(g)?` nés vers ${moy(g)}`:''}`:''}</li>`).join('')}</ol>
 <div class="zoom"><button data-z="1.6" aria-label="Agrandir">+</button><button data-z=".625" aria-label="Réduire">−</button><button data-z="0" aria-label="Voir tout l’arbre">${ico('tout')}</button><button data-plein aria-label="Plein écran">${ico('plein')}</button></div><div id="bulle" hidden></div></div>
 <section class="volet" aria-live="polite"></section></div>`;
 const vue={t:'L’arbre entier',plein:1,h,prend:(r,x)=>r==='arbre'&&/^entier/.test(x)};
 vue.apres=(r)=>{const racine=r.querySelector('.vivant'),b=r.querySelector('.tout'),s=b.querySelector('svg'),bu=b.querySelector('#bulle'),vo=r.querySelector('.volet'),et=[...r.querySelectorAll('.etages li')],ci=[...s.querySelectorAll('.cimes text')],tel=innerWidth<=860;
  const loin=T.map(()=>false);let W=b.clientWidth,Hh=b.clientHeight,k=1,cx=0,cy=0,vol=0,repos=1;
  const marge=tel?0:310,base=()=>Math.min((W-marge)/(X1-X0),Hh/(Y1-Y0)),borne=z=>Math.min(3,Math.max(base()*.8,z));
  const pose=()=>{s.setAttribute('viewBox',`${(cx-W/2/k).toFixed(1)} ${(cy-Hh/2/k).toFixed(1)} ${(W/k).toFixed(1)} ${(Hh/k).toFixed(1)}`);bu.hidden=true;for(let g=0;g<=G;g++)if(loin[g]!==(k*22*T[g]<7.5)){loin[g]=!loin[g];s.classList.toggle('l'+g,loin[g])}b.classList.toggle('libre',!repos);
   const z=Math.min(tel?15:27,12+k*60);ci.forEach((t,i)=>{const c=cimes[i];t.setAttribute('x',c.x);t.setAttribute('y',c.y0-12/k);t.setAttribute('font-size',z/k)});
   let haut=1e9;et.forEach((e,g)=>{const y=Hh/2+(Y[g]-cy)*k;e.hidden=!g||k>base()*1.7||haut-y<24||y<12||y>Hh-12;if(!e.hidden)haut=y;e.style.top=y+'px'})};
  const va=(x,y,z,ms=850)=>{cancelAnimationFrame(vol);const a=[cx,cy,k];if(doux()||document.hidden){[cx,cy,k]=[x,y,z];return pose()}const t0=performance.now(),f=t=>{let u=Math.min(1,Math.max(0,(t-t0)/ms));u=u*u*(3-2*u);const q=a[2]*(z/a[2])**u,w=Math.abs(z-a[2])<1e-6?u:(1/a[2]-1/q)/(1/a[2]-1/z);cx=a[0]+(x-a[0])*w;cy=a[1]+(y-a[1])*w;k=q;pose();if(u<1&&b.isConnected)vol=requestAnimationFrame(f)};vol=requestAnimationFrame(f)};
  const tout=ms=>{repos=1;va((X0+X1)/2-(tel?0:100)/base(),(Y0+Y1)/2,base(),ms)},pied=ms=>{repos=0;const w=2*O[2].x;va(0,(Y1+Y[2]-H*T[2])/2,W/(Math.abs(w)+L*T[1]+200),ms)};
  const zoom=(f,px=W/2,py=Hh/2,lent)=>{repos=0;const n=borne(k*f),x=cx+(px-W/2)*(1/k-1/n),y=cy+(py-Hh/2)*(1/k-1/n);if(lent)return va(x,y,n,320);cancelAnimationFrame(vol);[cx,cy,k]=[x,y,n];pose()};
  const vers=f=>{const c=cimes.find(c=>c.f===f);repos=0;const z=Math.min(1.1,(W-(tel?20:160))/(c.x1-c.x0),(Hh-60)/(c.y1-c.y0));va((c.x0+c.x1)/2,(c.y0+c.y1)/2-18/z,z)};
  const maj=x=>{const id=x.startsWith('entier-')&&par[x.slice(7)]&&x.slice(7);racine.dataset.mode=id?'fiche':'';
   const S=new Set();if(id){let q=par[id];while(q){S.add(q.id);q=q.n>1?O[(q.h?'h':'')+(q.n>>1)]:null}if(par[id].h)for(let n=15;n;n>>=1)S.add(SOSA[n])}
   s.classList.toggle('filtre',!!id);s.querySelectorAll('[data-id]').forEach(e=>{e.classList.toggle('on',S.has(e.dataset.id));e.classList.toggle('ici',e.dataset.id===id)});s.querySelectorAll('[data-b]').forEach(e=>e.classList.toggle('on',S.has(e.dataset.b)));
   vo.innerHTML=id?fiche(id).replaceAll('#arbre-tout-','#arbre-entier-').replace('href="#accueil"','href="#arbre-entier"').replace(/href="#personne-([\w-]+)">(?!Toute)/g,(m,i)=>par[i]?`href="#arbre-entier-${i}">`:m):'';vo.scrollTop=0;if(tel&&id)scrollTo(0,0);
   W=b.clientWidth;Hh=b.clientHeight;
   if(id){const q=par[id],h=q.h?'h':'',pa=[2*q.n,2*q.n+1].map(n=>O[h+n]).filter(Boolean),t=T[q.g],yh=pa.length?pa[0].y-H*T[pa[0].g]/2:q.y-H*t*1.2,yb=q.y+H*t*.75,la=2*Math.max(L*t*.8,...pa.map(o=>Math.abs(o.x-q.x)+L*T[o.g]*.6));repos=0;va(q.x,(yh+yb)/2,Math.min(1.15,(Hh-24)/(yb-yh),(W-(tel?70:200))/la))}else if(vue.neuf||repos)tel?pied():tout();else pose();vue.neuf=0;
   return id?P[id].n:'L’arbre entier'};
  vue.maj=maj;vue.la=()=>b.isConnected;vue.neuf=1;
  r.querySelector('.v-chips').onclick=e=>{const f=e.target.closest('[data-f]');if(f){if(racine.dataset.mode){history.pushState(null,'','#arbre-entier');vue.neuf=0;repos=0;maj('entier')}vers(f.dataset.f)}};
  s.querySelector('.cimes').addEventListener('click',e=>e.target.dataset.f&&vers(e.target.dataset.f));
  b.querySelector('.zoom').onclick=e=>{const q=e.target.closest('button');if(!q)return;if('plein'in q.dataset)return document.fullscreenElement?document.exitFullscreen():racine.requestFullscreen?.();const z=+q.dataset.z;z?zoom(z,W/2,Hh/2,1):tout()};
  if(!racine.requestFullscreen)b.querySelector('[data-plein]').hidden=true;
  const pos=e=>{const q=b.getBoundingClientRect();return[e.clientX-q.left,e.clientY-q.top]},d=new Map();let bouge=0;
  b.addEventListener('wheel',e=>{e.preventDefault();zoom(Math.exp(-e.deltaY*(e.ctrlKey?.01:.0016)*(e.deltaMode?16:1)),...pos(e))},{passive:false});
  b.addEventListener('pointerdown',e=>{if(e.target.closest('.zoom'))return;cancelAnimationFrame(vol);if(!d.size)bouge=0;d.set(e.pointerId,pos(e))});
  const mv=e=>{const a=d.get(e.pointerId),n=pos(e);if(!a){const l=e.pointerType==='mouse'&&e.target.closest?.('a[data-n]');bu.hidden=!l||!b.contains(l);if(!bu.hidden){bu.innerHTML=`<b>${esc(l.dataset.n)}</b><br>${esc(l.dataset.i)}`;const m=bu.offsetWidth/2+8;bu.style.left=Math.min(W-m,Math.max(m,n[0]))+'px';bu.style.top=Math.max(90,n[1])+'px'}return}
   bouge+=Math.hypot(n[0]-a[0],n[1]-a[1]);if(d.size===1){if(bouge>6){repos=0;b.classList.add('tire');cx-=(n[0]-a[0])/k;cy-=(n[1]-a[1])/k;pose()}}else{const o=[...d].find(([i])=>i!==e.pointerId)[1],d0=Math.hypot(a[0]-o[0],a[1]-o[1]),d1=Math.hypot(n[0]-o[0],n[1]-o[1]);if(d0>5)zoom(d1/d0,(n[0]+o[0])/2,(n[1]+o[1])/2)}d.set(e.pointerId,n)};
  const fin=new AbortController(),opt={signal:fin.signal},up=e=>{d.delete(e.pointerId);b.classList.remove('tire');if(!b.isConnected)fin.abort()};
  addEventListener('pointermove',mv,opt);addEventListener('pointerup',up,opt);addEventListener('pointercancel',up,opt);
  b.addEventListener('click',e=>{if(bouge>6){e.preventDefault();e.stopPropagation()}},true);b.addEventListener('dragstart',e=>e.preventDefault());
  addEventListener('keydown',e=>{if(!b.isConnected)return fin.abort();if(e.target.matches('input,textarea,select')||document.querySelector('dialog[open]'))return;if(e.key==='Escape'&&racine.dataset.mode&&!document.fullscreenElement)location.hash='arbre-entier';if(e.key==='+'||e.key==='=')zoom(1.6,W/2,Hh/2,1);if(e.key==='-')zoom(.625,W/2,Hh/2,1);if(e.key==='0')tout()},opt);
  new ResizeObserver(()=>{if(!b.isConnected||W===b.clientWidth&&Hh===b.clientHeight)return;W=b.clientWidth;Hh=b.clientHeight;repos?tout(1):pose()}).observe(b);
  s.addEventListener('focusin',e=>{const a=e.target.closest('a[data-id]');if(a&&a.matches(':focus-visible')){const q=par[a.dataset.id];repos=0;va(q.x,q.y,Math.max(k,.8/T[q.g]),300)}});
  cx=0;cy=(Y0+Y1)/2;k=base();vue.volet(vo,racine);maj(vue.x0||'entier')};
 return vue}
