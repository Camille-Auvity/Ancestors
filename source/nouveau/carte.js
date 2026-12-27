import {geo} from './theme.js';
// Carte des lieux. Tout vit dans un shadow DOM pour ne pas se mélanger au reste du site.
export function creerCarte(hote,D,aVoir=()=>({vues:[],recits:[]})){
const G=geo(),SERIF=G?'Old Standard TT,Georgia,serif':'Alegreya,Georgia,serif';
D.max=Math.max(...D.E.map(e=>e[0]||0));
D.min=Math.min(...D.E.map(e=>e[0]||9999));
const R=hote.attachShadow({mode:'open'});
R.innerHTML=`<style>
:host{color-scheme:only light;--mer:#d5e8ee;--terre:#fff;--voisin:#eef2f1;--trait:#c9d2d4;--eau:#8fbccb;--ink:#17232b;--doux:#55646d;--papa:#2f5fb3;--maman:#c23a55;--fond:#fff;--gris:#f1f4f5}
*{box-sizing:border-box;min-width:0}
:host{display:block;height:100%;background:var(--fond);color:var(--ink);font:17px/1.5 var(--texte,sans-serif)}
button,input{font:inherit;color:inherit}button{cursor:pointer}
:focus-visible{outline:3px solid #f0a500;outline-offset:2px}
#app{height:100%;display:grid;grid-template:minmax(0,1fr) auto/minmax(0,1fr) 410px}
#carte{position:relative;background:var(--mer);overflow:hidden}
#svg{position:absolute;inset:0;width:100%;height:100%;touch-action:none;cursor:grab;display:block}
#svg.tire{cursor:grabbing}
aside{grid-column:2;grid-row:1/3;overflow-y:auto;padding:26px 26px 40px;border-left:1px solid var(--trait)}
h1,h2{font-family:var(--titre,Georgia,serif);font-weight:600;line-height:1.08;margin:0;text-wrap:balance}
h1{font-size:36px}h2{font-size:29px}
h3{font-size:16px;font-weight:700;margin:26px 0 6px}
p{margin:12px 0}.doux{color:var(--doux);font-size:15px}
#q{width:100%;height:46px;margin-top:18px;padding:0 14px;border:1px solid #9aa9af;border-radius:23px;background:#fff}
.lig{display:grid;grid-template-columns:14px 1fr;gap:12px;width:100%;text-align:left;background:none;border:0;border-top:1px solid var(--trait);padding:11px 0;min-height:44px}
.lig:hover b,.lien:hover{text-decoration:underline}
.lig i{width:14px;height:4px;margin-top:11px;background:var(--c)}
.lig b{display:block;font-weight:600}.lig span span{color:var(--doux);font-size:15px}
.tete{display:flex;justify-content:space-between;align-items:baseline;gap:12px}
.tete h3{color:var(--c)}
.lien{background:none;border:0;padding:4px 0;text-align:left;font-weight:600;color:var(--c,var(--ink));min-height:32px}
.retour{display:inline-flex;align-items:center;min-height:44px;border:0;background:none;padding:0;margin:-10px 0 6px;font-weight:600;text-decoration:underline;text-underline-offset:3px}
label.coche{display:flex;gap:10px;align-items:center;min-height:44px;margin-top:18px;font-size:15px}
.coche input{width:20px;height:20px;accent-color:var(--ink);flex:none}
ol,ul{list-style:none;margin:0;padding:0}
.gen{border-top:1px solid var(--trait);padding:12px 0 10px}
.ev{display:grid;grid-template-columns:86px 1fr;gap:10px;padding:5px 0;font-size:15px;line-height:1.4}
.ev time{color:var(--doux);font-variant-numeric:tabular-nums}
.ev button{font-weight:600;border:0;background:none;padding:0;text-align:left;text-decoration:underline;text-decoration-color:var(--trait);text-underline-offset:3px}
.ev button:hover{text-decoration-color:currentColor}
.ev small{display:block;font-size:14px;color:var(--doux)}
.apres{opacity:.72}
details{background:#fff6dc;padding:10px 14px;margin:8px 0;font-size:15px;border-radius:4px}
summary{cursor:pointer;font-weight:600}details p{margin:8px 0}
#vues{position:absolute;left:14px;top:14px;right:70px;display:flex;flex-wrap:wrap;gap:8px;pointer-events:none}
#vues button,#zoom button{pointer-events:auto;background:#fff;border:1px solid #9aa9af;min-height:40px;padding:0 14px;border-radius:20px;font-size:15px;font-weight:500}
#vues button:hover,#zoom button:hover{background:var(--gris)}
#zoom{position:absolute;right:14px;top:14px;display:grid;gap:8px}#zoom button{width:44px;height:44px;padding:0;border-radius:22px;font-size:22px;line-height:1}
#temps{grid-column:1;display:grid;grid-template-columns:auto auto 1fr;gap:18px;align-items:center;padding:10px 22px 12px;border-top:1px solid var(--trait);background:#fff}
#play{height:44px;padding:0 20px;border-radius:22px;border:0;background:var(--ink);color:#fff;font-weight:600;min-width:104px}
#an{font:600 38px/1 var(--titre,Georgia,serif);font-variant-numeric:lining-nums tabular-nums;width:2.2em}
#barres{display:flex;align-items:flex-end;height:34px;gap:2px;margin:0 8px}
#barres div{flex:1;display:flex;flex-direction:column;justify-content:flex-end;height:100%}
#barres i{display:block}
#annee{width:100%;margin:0;height:28px;accent-color:var(--ink);display:block}
#bornes{display:flex;justify-content:space-between;font-size:13px;color:var(--doux);margin:0 8px}
svg text{paint-order:stroke;stroke-linejoin:round;pointer-events:none}
.ici a{display:block;padding:9px 0;border-top:1px solid var(--trait);text-decoration:none;color:inherit}.ici b{font:600 19px/1.2 var(--titre,Georgia,serif);display:block}.ici a:hover b{text-decoration:underline}.ici small{color:var(--doux);font-size:14px}
.vues{display:flex;gap:10px;overflow-x:auto;padding-bottom:8px}.vues a{flex:0 0 150px;color:inherit;text-decoration:none}.vues img{width:150px;height:108px;object-fit:cover;object-position:top;border-radius:3px;background:var(--gris);display:block}.vues small{display:block;font-size:14px;line-height:1.25;margin-top:5px}
#per{display:flex;gap:6px;flex-wrap:wrap;grid-column:1/-1}#per button{min-height:38px;padding:0 14px;border:1px solid #9aa9af;border-radius:19px;background:#fff;font-size:15px}#per button[aria-pressed=true]{background:var(--ink);color:#fff;border-color:var(--ink)}
.res button{display:block;width:100%;min-height:44px;text-align:left;border:0;border-top:1px solid var(--trait);background:none;padding:8px 0}.res button:hover{background:var(--gris)}.res small{color:var(--doux);font-size:14px}
@media(max-width:860px){
#app{grid-template:minmax(0,54fr) auto minmax(0,46fr)/minmax(0,1fr)}
aside{grid-column:1;grid-row:3;border-left:0;border-top:1px solid var(--trait);padding:20px 18px 32px}
h1{font-size:30px}h2{font-size:26px}
#temps{gap:12px;padding:8px 14px}#an{font-size:28px}#barres{height:20px}#play{padding:0 14px;min-width:88px}
#vues{flex-wrap:nowrap;overflow-x:auto;pointer-events:auto;scrollbar-width:none}#vues button{flex:none}}
@media(min-width:620px) and (max-width:860px){#accueil .deux{display:grid;grid-template-columns:1fr 1fr;gap:0 28px}}
.fiche{display:inline-flex;align-items:center;min-height:44px;padding:0 18px;border-radius:22px;background:var(--ink);color:#fff;text-decoration:none;font-weight:600}${G?':host{--mer:#dcebf5;--voisin:#faf6ee;--trait:#1f1b1c;--eau:#4d8dc2;--ink:#1f1b1c;--doux:#5b5354;--papa:#b8405a;--maman:#94700f;--gris:#fbe9ec}button,input,details,img{border-radius:0!important}h1,h2,h3{font-weight:400}aside{border-width:2px}':''}
</style><div id="app">
<main id="carte" aria-label="Carte"><svg id="svg" role="img" aria-label="Carte avec les lieux et les chemins des familles"><g id="fond"></g><g id="dessus"></g></svg>
<div id="vues"></div><div id="zoom"><button id="plus" aria-label="Agrandir">+</button><button id="moins" aria-label="Réduire">−</button></div></main>
<div id="temps"><button id="play">Lecture</button><output id="an" for="annee">${D.max}</output><div><div id="barres" aria-hidden="true"></div><input id="annee" type="range" min="${D.min}" max="${D.max}" value="${D.max}" aria-label="Année affichée"><div id="bornes"><span>${D.min}</span><span>${D.max}</span></div></div><div id="per" role="group" aria-label="Époque">${[['','Toutes les époques'],['0-1788','Avant 1789'],['1789-1869','1789 à 1869'],['1870-1913','1870 à 1913'],['1914-1945','1914 à 1945'],['1946-2100','Depuis 1946']].map(([v,t],i)=>`<button data-p="${v}" aria-pressed="${!i}">${t}</button>`).join('')}</div></div>
<aside id="pan"></aside>
</div>
`;

const $=i=>R.getElementById(i),esc=s=>String(s??'').replace(/[&<>"']/g,c=>'&#'+c.charCodeAt()+';');
const {L,P,E,lig,liens}=D,NOMS=['Auvity','Floquet','Beaujard','Rapinat','Velay','Volle','Lepreux','Desjardins','Hardy','Michiel'];
const TXT=['De Culan (Cher) à Montluçon','De Vijon (Indre) à Châtelus-Malvaleix','De Bussière-Saint-Georges à Genouillac','De Châtelus-Malvaleix à Montluçon','De Vienne (Isère) à Portes-lès-Valence','De Mézilhac à Saint-Fortunat (Ardèche)','De Dhuisy (Seine-et-Marne) à Château-Thierry','De Hordain (Nord) à Valence','De Pavant à Château-Thierry (Aisne), puis Valence','De Cavasso Nuovo (Frioul, Italie) à Saint-Cyr-sur-Morin, puis Valence'];
const C=G?{Papa:'#b8405a',Maman:'#94700f',Commun:'#1f1b1c',Hardy:'#4d6f9c'}:{Papa:'#2f5fb3',Maman:'#c23a55',Commun:'#17232b',Hardy:'#8a5a34'},MIN=D.min,MAX=Math.max(...D.E.map(e=>e[0]||0));
const cap=s=>s.replace(/[\p{Lu}'’-]{3,}/gu,w=>/^(PLM|SNCF|STO|FFI|[IVX]+)$/.test(w)?w:w.toLowerCase().replace(/(^|['’-])(\p{L})/gu,(m,a,b)=>a+b.toUpperCase()));
for(const k in P)P[k].nom=cap(P[k].n);
const col=p=>p.b==='Hardy'?C.Hardy:C[p.c]||'#6b7a82',coul=k=>k<4?C.Papa:k<8?C.Maman:C.Hardy,direct=p=>!!(p.s||p.h);
// trajets de la famille proche : sans date, donc montrés seulement quand toute la frise est affichée
const TR=D.trajets||[],trVus=()=>an>=MAX&&!per&&!pers?TR.filter(t=>!sel||t.f.some(k=>sel.includes(k))):[];
const evDe=Object.create(null);E.forEach((e,i)=>(evDe[e[2]]??=[]).push(i));
// sans date : rang donné par prep.py (7e champ, une année approchée), sinon juste avant le décès
for(const k in evDe){const a=evDe[k],d=a.find(x=>E[x][3]==='Décès'),r=new Map(a.map((x,i)=>[x,E[x][0]||E[x][6]||(d!==undefined?E[d][0]-.5:9999)]));a.sort((x,y)=>r.get(x)-r.get(y)||x-y)}
// Chemin d'une lignée : on suit une personne jusqu'au premier lieu connu de la suivante
const chem=lig.map(ch=>{const s=[];ch.forEach((p,i)=>{let lim=1e9,j=i+1;for(;j<ch.length;j++)if(evDe[ch[j]]){lim=evDe[ch[j]][0];break}
  for(const x of evDe[p]||[])if(E[x][0]&&x<lim)s.push({x,p,i,a:E[x][0],l:E[x][4]})});return s});
const segs=chem.map((s,k)=>s.slice(1).map((b,n)=>{const a=s[n],ch=lig[k];return{k,a:a.l,b:b.l,de:Math.max(a.a,b.a-4),an:b.a,dout:ch.slice(a.i,b.i).some(p=>!/^(Prouvé|À documenter)$/.test(P[p].st))||ch.slice(a.i+1,b.i+1).some(p=>P[p].st==='À documenter')||!!(E[a.x][7]||E[b.x][7])}}).filter(g=>g.a!==g.b));
let per=null,an=MAX,sel=null,lieu=null,pers=null,autres=false,V={k:1,x:0,y:0},W=800,H=600,jeu=0;
const svg=$('svg'),fond=$('fond'),des=$('dessus');
// --- fond fixe
const TOUS=L.map(l=>l[4]?`<path d="${l[4]}"/>`:'').join('');
fond.innerHTML=`<g fill="#eef2f1" stroke="#c3cdcf">${D.pays.map(p=>`<path d="${p[1]}"/>`).join('')}</g><g fill="#fff" stroke="#d3dadb" id="gd">${D.deps.map(d=>`<path d="${d[3]}"/>`).join('')}</g><g id="gc" fill="#e6ecd9" stroke="#b7c3a0">${TOUS}</g><g fill="none" stroke="#8fbccb" stroke-linecap="round" id="gr">${D.riv.map(r=>`<path d="${r[1]}" stroke-width="${/^(Loire|Rhône|Rhne|Seine|Garonne|Rhin|Rhein|Rhine)$/.test(r[0])?1.8:1}"/>`).join('')}</g>`;
fond.querySelectorAll('path').forEach(p=>p.setAttribute('vector-effect','non-scaling-stroke'));
const X=x=>x*V.k+V.x,Y=y=>y*V.k+V.y;
// --- qui est visible
const visP=id=>{const p=P[id];if(pers)return id===pers;if(!sel)return direct(p)||autres;if(sel.some(k=>lig[k].includes(id)))return true;return sel.some(k=>NOMS[k]===p.b&&(direct(p)||autres))};
const actifs=()=>pers?[]:sel||[0,1,2,3,4,5,6,7,8,9];
function courbe(g,t){const a=L[g.a],b=L[g.b],x1=X(a[2]),y1=Y(a[3]),x2=X(b[2]),y2=Y(b[3]),f=.13+.045*(g.k%4),cx=(x1+x2)/2-(y2-y1)*f,cy=(y1+y2)/2+(x2-x1)*f;
  const u=1-t,mx=x1*u+cx*t,my=y1*u+cy*t,nx=cx*u+x2*t,ny=cy*u+y2*t;return{d:`M${x1.toFixed(1)} ${y1.toFixed(1)}Q${mx.toFixed(1)} ${my.toFixed(1)} ${(mx*u+nx*t).toFixed(1)} ${(my*u+ny*t).toFixed(1)}`,x:mx*u+nx*t,y:my*u+ny*t,r:Math.atan2(ny-my,nx-mx)*57.3,lg:Math.hypot(x2-x1,y2-y1)}}
function dessine(){
  const o=[],boites=[[0,0,W,62]],dans=(x,y,m=40)=>x>-m&&y>-m&&x<W+m&&y<H+m;
  const pose=(x,y,w,h)=>{const b=[x,y,x+w,y+h];if(x<4||y<4||x+w>W-4||y+h>H-4||boites.some(c=>b[0]<c[2]&&b[2]>c[0]&&b[1]<c[3]&&b[3]>c[1]))return false;boites.push(b);return true};
  // points
  const pt=L.map(()=>({n:0,c:null,a:9999}));
  E.forEach(e=>{if((e[0]||(an>=MAX&&!per?1:9999))>an||per&&((e[0]||0)<per[0]||e[0]>per[1])||!visP(e[2]))return;const q=pt[e[4]];q.n++;q.a=Math.min(q.a,e[0]||9999);const c=col(P[e[2]]);if(!q.c||q.c===C.Commun||q.c===C.Hardy)q.c=c});
  for(const t of trVus()){const q=pt[t.a];q.n=Math.max(q.n,1);q.c=C.Maman}
  // chemins
  const A=actifs(),fort=sel&&sel.length===1,fl=[],tetes=[];
  for(const k of A){const c=coul(k);
    for(const g of segs[k]){if(per&&(g.an<per[0]||g.an>per[1]))continue;if(an<=g.de&&g.an>an||g.de>an)continue;const t=an>=g.an?1:(an-g.de)/(g.an-g.de),q=courbe(g,t);
      o.push(`<path d="${q.d}" fill="none" stroke="${c}" stroke-width="${fort?3:1.8}" stroke-opacity="${fort?.9:.62}" stroke-linecap="round"${g.dout?' stroke-dasharray="1 7"':''}/>`);
      if(t===1&&sel&&q.lg>46){const m=courbe(g,.56);fl.push(`<path d="M-6-5L6 0L-6 5Z" fill="${c}" transform="translate(${m.x.toFixed(1)} ${m.y.toFixed(1)}) rotate(${m.r.toFixed(0)})"/>`)}
      if(t<1)tetes.push([q.x,q.y,c])}
    if(an<MAX){const s=chem[k].filter(z=>z.a<=an).pop();if(s&&!segs[k].some(g=>g.de<an&&g.an>an))tetes.push([X(L[s.l][2]),Y(L[s.l][3]),c,P[s.p].nom])}}
  for(const t of trVus()){const g={a:t.de,b:t.a,k:1},m=courbe(g,.56);o.push(`<path d="${courbe(g,1).d}" fill="none" stroke="${C.Maman}" stroke-width="${sel?3:2.4}" stroke-opacity=".9" stroke-linecap="round" stroke-dasharray="1 7"/>`);if(m.lg>46)fl.push(`<path d="M-6-5L6 0L-6 5Z" fill="${C.Maman}" transform="translate(${m.x.toFixed(1)} ${m.y.toFixed(1)}) rotate(${m.r.toFixed(0)})"/>`)}
  o.push(...fl);
  const ord=L.map((l,i)=>i).sort((a,b)=>(b===lieu)-(a===lieu)||pt[b].n-pt[a].n);
  const lab=[],ech=Math.min(1.25,.75+V.k/14);
  for(const i of [...ord].reverse()){const l=L[i],x=X(l[2]),y=Y(l[3]),q=pt[i];if(!dans(x,y))continue;
    if(!q.n){if(an>=MAX)o.push(`<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="2.5" fill="#9aa9af"/>`);continue}
    const r=(3+Math.sqrt(q.n)*1.15)*ech;q.r=r;o.push(`<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${r.toFixed(1)}" fill="${q.c}" stroke="#fff" stroke-width="1.5"/>`);
    if(i===lieu)o.push(`<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${(r+5).toFixed(1)}" fill="none" stroke="#17232b" stroke-width="2.5"/>`)}
  for(const t of tetes)o.push(`<circle cx="${t[0].toFixed(1)}" cy="${t[1].toFixed(1)}" r="8" fill="#fff" stroke="${t[2]}" stroke-width="4"/>`);
  if(fort||A.length===1)for(const t of tetes)if(t[3]&&pose(t[0]-70,t[1]-36,140,20))lab.push(`<text x="${t[0]}" y="${t[1]-20}" text-anchor="middle" font-weight="700" font-size="15" fill="${t[2]}" stroke="#fff" stroke-width="5">${esc(t[3])}</text>`);
  // noms des lieux
  for(const i of ord){const q=pt[i];if(!q.n)continue;const l=L[i],x=X(l[2]),y=Y(l[3]);if(!dans(x,y,0))continue;const s=l[0],w=s.length*8+6,h=18,r=q.r+4;
    for(const [bx,by,an2,tx] of [[x+r,y-9,'start',x+r],[x-r-w,y-9,'end',x-r],[x-w/2,y-r-h,'middle',x],[x-w/2,y+r,'middle',x]])if(pose(bx,by,w,h)){lab.push(`<text x="${tx.toFixed(1)}" y="${(by+14).toFixed(1)}" text-anchor="${an2}" font-size="14.5" font-weight="600" fill="#17232b" stroke="#fff" stroke-width="4">${esc(s)}</text>`);break}}
  for(const [n,x0,y0,z] of D.ref){if(z&&V.k<2.2)continue;const x=X(x0),y=Y(y0);if(dans(x,y,0)&&!(n==='Paris'&&V.k>8)&&pose(x+5,y-8,n.length*7+4,16)){lab.push(`<rect x="${x-2}" y="${y-2}" width="4" height="4" fill="#6b7a82"/><text x="${x+6}" y="${y+4.5}" font-size="13" fill="#6b7a82" stroke="#fff" stroke-width="3">${n}</text>`)}}
  for(const [n,x0,y0,z] of D.eau){if(z&&V.k<2.2||z===0&&V.k>3)continue;const x=X(x0),y=Y(y0),w=n.length*7;if(pose(x-w/2,y-10,w,18))lab.push(`<text x="${x}" y="${y+4}" text-anchor="middle" font-family="${SERIF}" font-style="italic" font-size="15" fill="#3f7f95" stroke="${z||n[0]==='l'?'#fff':'#d5e8ee'}" stroke-width="3">${n}</text>`)}
  if(V.k>2.4)for(const [n,x0,y0] of D.deps){const x=X(x0),y=Y(y0),w=n.length*9;if(dans(x,y,0)&&pose(x-w/2,y-12,w,22))lab.push(`<text x="${x}" y="${y+5}" text-anchor="middle" font-family="${SERIF}" font-size="17" fill="#8b9aa1" stroke="#fff" stroke-width="4">${esc(n)}</text>`)}
  des.innerHTML=o.join('')+lab.join('');
  fond.setAttribute('transform',`translate(${V.x} ${V.y}) scale(${V.k})`);$('gc').style.opacity=V.k>3?1:0;
  svg._pt=pt}
let att=0;const redess=()=>{if(!att)att=requestAnimationFrame(()=>{att=0;dessine()})};
// --- vues
let vol=0;
function va(v){cancelAnimationFrame(vol);if(matchMedia('(prefers-reduced-motion:reduce)').matches||!V.pret){V={...v,pret:1};return redess()}
  const a={...V},t0=performance.now(),c=v=>[(W/2-v.x)/v.k,(H/2-v.y)/v.k],[ax,ay]=c(a),[bx,by]=c(v);const f=t=>{let u=Math.min(1,(t-t0)/650);u=u*u*(3-2*u);const k=a.k*(v.k/a.k)**u,w=Math.abs(v.k-a.k)<1e-6?u:(1/a.k-1/k)/(1/a.k-1/v.k),x=ax+(bx-ax)*w,y=ay+(by-ay)*w;V={k,x:W/2-x*k,y:H/2-y*k,pret:1};dessine();if(t-t0<650)vol=requestAnimationFrame(f)};vol=requestAnimationFrame(f)}
let der=null;function cadre(pts,m=1){der=[pts,m];const xs=pts.map(p=>p[0]),ys=pts.map(p=>p[1]),x1=Math.min(...xs),x2=Math.max(...xs),y1=Math.min(...ys),y2=Math.max(...ys),mg=Math.min(70,W*.12);const k=Math.min(40,(W-2*mg)/Math.max(x2-x1,14*m),(H-2*mg-30)/Math.max(y2-y1,14*m));va({k,x:W/2-(x1+x2)/2*k,y:H/2+16-(y1+y2)/2*k})}
const pl=n=>{const l=L.find(l=>l[0]===n);return[l[2],l[3]]};
const VUES={'Toute la carte':()=>cadre([[170,150],[W>700?1470:1190,1130]]),'Creuse, Cher, Allier':()=>cadre(['Culan','Ladapeyre','Genouillac','Montluçon'].map(pl)),'Vallée du Rhône':()=>cadre(['Vienne','Reillanne','Veynes','Avignon','Mézilhac'].map(pl)),'Aisne, Marne, Brie':()=>cadre(['Soissons','Provins','Aÿ-Champagne','Dhuisy','Celles-sur-Aisne'].map(pl)),'Vers l’Italie':()=>cadre([...['Saint-Cyr-sur-Morin','Cavasso Nuovo','Portes-lès-Valence'].map(pl),[1193.6,688.54]])};
$('vues').innerHTML=Object.keys(VUES).map(v=>`<button>${v}</button>`).join('');
$('vues').onclick=e=>{const f=VUES[e.target.textContent];if(e.target.tagName==='BUTTON')f()};
const zoom=(f,x=W/2,y=H/2)=>{der=null;const k=Math.min(60,Math.max(.35,V.k*f));f=k/V.k;V={k,x:x-(x-V.x)*f,y:y-(y-V.y)*f,pret:1};redess()};
$('plus').onclick=()=>zoom(1.6);$('moins').onclick=()=>zoom(1/1.6);
svg.addEventListener('wheel',e=>{e.preventDefault();cancelAnimationFrame(vol);const r=svg.getBoundingClientRect();zoom(Math.exp(-e.deltaY*(e.ctrlKey?.01:.0018)*(e.deltaMode?16:1)),e.clientX-r.left,e.clientY-r.top)},{passive:false});
const dgt=new Map();let boug=0;
svg.addEventListener('pointerdown',e=>{cancelAnimationFrame(vol);if(!dgt.size)boug=0;dgt.set(e.pointerId,[e.clientX,e.clientY]);try{svg.setPointerCapture(e.pointerId)}catch{}svg.classList.add('tire')});
svg.addEventListener('pointermove',e=>{const a=dgt.get(e.pointerId);if(!a){survol(e);return}const b=[e.clientX,e.clientY];boug+=Math.hypot(b[0]-a[0],b[1]-a[1]);
  if(dgt.size===1){if(boug>5){der=null;V.x+=b[0]-a[0];V.y+=b[1]-a[1]}}else{const o=[...dgt].find(([i])=>i!==e.pointerId)[1],r=svg.getBoundingClientRect(),d0=Math.hypot(a[0]-o[0],a[1]-o[1]),d1=Math.hypot(b[0]-o[0],b[1]-o[1]);V.x+=(b[0]-a[0])/2;V.y+=(b[1]-a[1])/2;if(d0>5)zoom(d1/d0,(b[0]+o[0])/2-r.left,(b[1]+o[1])/2-r.top)}
  dgt.set(e.pointerId,b);redess()});
const pres=e=>{const r=svg.getBoundingClientRect(),x=e.clientX-r.left,y=e.clientY-r.top;let m=e.pointerType==='touch'?26:15,q=null;L.forEach((l,i)=>{const d=Math.hypot(X(l[2])-x,Y(l[3])-y)-(svg._pt[i].r||0)*.5;if(d<m&&(svg._pt[i].n||an>=MAX)){m=d;q=i}});return q};
const survol=e=>{svg.style.cursor=pres(e)===null?'':'pointer'};
const lache=e=>{if(!dgt.delete(e.pointerId))return;if(!dgt.size)svg.classList.remove('tire');if(e.type==='pointerup'&&boug<=5&&!dgt.size){const i=pres(e);if(i!==null)ouvreLieu(i,V.k<4)}};
svg.addEventListener('pointerup',lache);svg.addEventListener('pointercancel',lache);
// --- panneau
const date=e=>e[1]==='Date inconnue'?'Date inconnue':e[1];
const verbe=e=>/^Blessé/.test(e[5])?'Au front':e[3];
const suite=e=>{let d=e[5];const m=d.match(/^Avec ([^.,]+)\.?$/);return m?'avec '+cap(m[1]):cap(d)};
const evL=(x,cl='')=>{const e=E[x];return`<li class="ev ${cl}"><time>${esc(date(e))}</time><div>${verbe(e)}, <button data-lieu="${e[4]}">${esc(L[e[4]][0])}</button>${e[5]?`<small>${esc(suite(e))}</small>`:''}</div></li>`};
const doute=id=>{const p=P[id];let h='';for(const q of liens[id]||[])h+=`<details><summary>${esc(cap(q[0]))} (${esc(q[1].toLowerCase())})</summary><p>${esc(q[2])}</p><p><b>Pour.</b> ${esc(q[3])}</p><p><b>Contre.</b> ${esc(q[4])}</p><p><b>Ce qui trancherait.</b> ${esc(q[5])}</p></details>`;if(!h&&p.st!=='Prouvé')h=`<details open><summary>Lien ${esc(p.st.toLowerCase())}</summary><p>${esc(p.pq)}</p></details>`;return h};
const vie=p=>[p.ne&&'Naissance : '+p.ne,p.de&&'décès : '+p.de].filter(Boolean).join(', ').replace(/^d/,'D');
const lignee=k=>`<button class="lig" data-lig="${k}" style="--c:${coul(k)}"><i></i><span><b>${NOMS[k]}</b><span>${TXT[k]}, depuis ${chem[k][0].a}</span></span></button>`;
let q0='';
function accueil(){sel=pers=null;lieu=null;$('pan').innerHTML=`<div id="accueil"><h1>Où vivaient-ils ?</h1>
<p>Touchez un village pour voir qui y a vécu, ou choisissez une famille pour suivre son chemin. Le bouton Lecture fait défiler les années.</p>
<input id="q" type="search" placeholder="Chercher un nom ou un lieu" aria-label="Chercher un nom ou un lieu" autocomplete="off" value="${esc(q0)}"><div id="res" class="res"></div>
<div id="cote"><div class="deux">${[['Papa',[0,1,2,3]],['Maman',[4,5,6,7]]].map(([c,a])=>`<section style="--c:${C[c]}"><div class="tete"><h3>Côté ${c==='Papa'?'du père':'de la mère'} de Camille</h3><button class="lien" data-cote="${a}">Voir les quatre</button></div>${a.map(lignee).join('')}</section>`).join('')}<section style="--c:${C.Hardy}"><div class="tete"><h3>La famille de cœur de Monique</h3></div>${lignee(8)}${lignee(9)}</section></div>
<label class="coche"><input type="checkbox" id="aut"${autres?' checked':''}>Ajouter les frères, sœurs et familles par alliance</label>
<p class="doux">Un point est une commune, plus gros s'il y a plus d'événements connus. Un trait relie deux lieux connus d'une lignée, sans dire la route suivie. En pointillé, un lien de famille ou un lieu n’est pas encore prouvé par un acte.</p></div></div>`;
  $('q').oninput=cherche;$('aut').onchange=e=>{autres=e.target.checked;redess()};cherche();redess()}
const nu=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
function cherche(){q0=$('q').value;const m=nu(q0.trim()).split(/\s+/).filter(Boolean);$('cote').hidden=!!m.length;if(!m.length){$('res').innerHTML='';return}
  const ok=s=>m.every(w=>nu(s).includes(w)),r=[];L.forEach((l,i)=>ok(l[0])&&r.push(`<button data-lieu="${i}"><b>${esc(l[0])}</b> <small>${esc(l[1])}, lieu</small></button>`));
  Object.entries(P).filter(([,p])=>ok(p.nom)).sort((a,b)=>direct(b[1])-direct(a[1])).forEach(([id,p])=>r.push(`<button data-pers="${id}"><b>${esc(p.nom)}</b> <small>${esc(vie(p))}</small></button>`));
  $('res').innerHTML=r.slice(0,40).join('')||'<p>Aucun nom ni lieu ne correspond. Essayez seulement le nom de famille ou la commune.</p>'}
const RET='<button class="retour" data-retour>Retour à toutes les familles</button>';
const affiche=h=>{$('pan').innerHTML=h;$('pan').scrollTop=0;redess()};
function ouvreLig(a){sel=a;pers=lieu=null;
  const suiv=TR.filter(t=>t.f.some(k=>a.includes(k))),pts=[...a.flatMap(k=>chem[k].map(s=>[L[s.l][2],L[s.l][3]])),...suiv.flatMap(t=>[t.de,t.a].map(i=>[L[i][2],L[i][3]]))];
  if(a.length>1){affiche(RET+`<h2>Côté ${a[0]<4?'du père':'de la mère'} de Camille</h2><p class="doux">Choisissez une famille pour lire ses étapes.</p>${a.map(lignee).join('')}`);return cadre(pts)}
  const k=a[0],ch=lig[k],pris=new Set(chem[k].map(s=>s.x));
  affiche(RET+`<h2>${NOMS[k]}</h2><p class="doux">De génération en génération. En plus clair, ce qui arrive après le passage à la génération suivante.</p><ol style="--c:${coul(k)}">${ch.map(id=>`<li class="gen"><button class="lien" data-pers="${id}">${esc(P[id].nom)}</button><ul>${(evDe[id]||[]).map(x=>evL(x,pris.has(x)||!E[x][0]?'':'apres')).join('')||`<li class="doux">${P[id].ne?'Naissance : '+esc(P[id].ne)+'. ':''}Aucun lieu connu.</li>`}</ul>${doute(id)}</li>`).join('')}${suiv.map(t=>`<li class="gen"><b>${esc(t.qui)}</b><p class="doux">${esc(t.t)} <button class="lien" data-lieu="${t.a}">Voir ce lieu</button></p></li>`).join('')}</ol>`);cadre(pts)}
const voir=n=>{const v=aVoir(n);return(v.recits.length?`<h3>Les histoires d’ici</h3><div class="ici">${v.recits.map(r=>`<a href="${r[0]}"><b>${esc(r[1])}</b><small>${esc(r[2])}</small></a>`).join('')}</div>`:'')+(v.vues.length?`<h3>${v.vues.length>1?v.vues.length+' images et documents':'Un document'}</h3><div class="vues">${v.vues.map(r=>`<a href="${r[0]}"><img src="${r[1]}" alt="" loading="lazy"><small>${esc(r[2])}</small></a>`).join('')}</div>`:'')};
function ouvreLieu(i,z){lieu=i;const l=L[i],vus=new Set(),h=[];
  const ev=E.map((e,x)=>x).filter(x=>E[x][4]===i);
  for(const x of ev){if(vus.has(x))continue;const e=E[x],p=P[e[2]];let noms=[e[2]];
    const m=e[3]==='Mariage'&&e[5].match(/^Avec ([^.,]+)\.?$/);if(m){const y=ev.find(y=>y!==x&&E[y][1]===e[1]&&E[y][3]==='Mariage'&&P[E[y][2]].n===m[1]);if(y!==undefined){vus.add(y);noms.push(E[y][2])}}
    h.push([x,0,noms])}
  const trI=TR.filter(t=>t.a===i||t.de===i),li=h,dir=li.filter(q=>q[2].some(n=>P[n].s)),har=li.filter(q=>!dir.includes(q)&&q[2].some(n=>P[n].b==='Hardy')),aut=li.filter(q=>!dir.includes(q)&&!har.includes(q));
  const lg=([x,,n])=>{const e=E[x],dbl=n.length>1;return`<li class="ev"><time>${esc(date(e))}</time><div>${verbe(e)} : ${n.map(id=>`<button data-pers="${id}" style="color:${col(P[id])}">${esc(P[id].nom)}</button>`).join(' et ')}${e[5]&&!dbl?`<small>${esc(suite(e))}</small>`:''}</div></li>`};
  affiche((sel&&sel.length===1?`<button class="retour" data-lig="${sel[0]}">Retour aux ${NOMS[sel[0]]}</button>`:RET)+`<h2>${esc(l[0])}</h2><p class="doux">${esc(D.nd[l[1]]||l[1])}. ${ev.every(x=>E[x][7])||trI.length&&!ev.length?'Un souvenir de famille, sans document':`${li.length} événement${li.length>1?'s':''} connu${li.length>1?'s':''}`}.</p>${trI.map(t=>`<p><b>${esc(t.qui)}.</b> ${esc(t.t)}</p>`).join('')}${voir(l[0])}${dir.length?`<h3>Ancêtres directs</h3><ul>${dir.map(lg).join('')}</ul>`:''}${har.length?`<h3>Les Hardy</h3><ul>${har.map(lg).join('')}</ul>`:''}${aut.length?`<h3>Frères, sœurs et familles par alliance</h3><ul>${aut.map(lg).join('')}</ul>`:''}`);
  if(z){der=null;va({k:Math.max(V.k,7),x:W/2-l[2]*Math.max(V.k,7),y:H/2-l[3]*Math.max(V.k,7)})}}
function ouvrePers(id){pers=id;lieu=null;const p=P[id],ev=evDe[id]||[];affiche((sel&&sel.length===1?`<button class="retour" data-lig="${sel[0]}">Retour aux ${NOMS[sel[0]]}</button>`:RET)+`<h2>${esc(p.nom)}</h2><p>${esc([vie(p),p.m].filter(Boolean).join('. '))}</p><p class="doux">${esc(p.ro)}, branche ${esc(p.b)}. ${p.st==='Prouvé'?'Filiation prouvée. '+esc(cap(p.pq||'')):''}</p>${doute(id)}<p><a class="fiche" href="#personne-${p.k}">Voir sa page</a></p><h3>Lieux connus</h3><ul>${ev.map(x=>evL(x)).join('')||'<li class="doux">Aucun lieu connu.</li>'}</ul>`);if(ev.length)cadre(ev.map(x=>[L[E[x][4]][2],L[E[x][4]][3]]),3)}
$('pan').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const d=b.dataset;if('retour'in d){q0='';accueil();VUES['Toute la carte']()}else if(d.lig)ouvreLig([+d.lig]);else if(d.cote)ouvreLig(d.cote.split(',').map(Number));else if(d.lieu){pers=null;ouvreLieu(+d.lieu,true)}else if(d.pers)ouvrePers(d.pers)});
// --- temps
const dec=[];E.forEach(e=>{if(e[0]&&P[e[2]].s){const d=Math.floor((e[0]-MIN)/10);(dec[d]??=[0,0])[P[e[2]].c==='Maman'?1:0]++}});
const mx=Math.max(...[...dec].map(d=>d?d[0]+d[1]:0));$('barres').innerHTML=Array.from({length:Math.ceil((MAX-MIN+1)/10)},(_,i)=>{const d=dec[i]||[0,0];return`<div><i style="height:${d[1]/mx*100}%;background:${C.Maman}"></i><i style="height:${d[0]/mx*100}%;background:${C.Papa}"></i></div>`}).join('');
const pose2=a=>{an=a;$('annee').value=Math.floor(a);$('an').textContent=Math.floor(a);redess()};
const stop=()=>{cancelAnimationFrame(jeu);jeu=0;$('play').textContent='Lecture'};
$('annee').oninput=e=>{stop();pose2(+e.target.value)};
$('play').onclick=()=>{if(jeu)return stop();const a0=an>=MAX?(sel&&!pers?Math.min(...sel.map(k=>chem[k][0].a)):MIN):an,t0=performance.now();$('play').textContent='Pause';const f=t=>{const a=Math.min(MAX,a0+Math.max(0,t-t0)/1000*10);pose2(a);if(a>=MAX)stop();else jeu=requestAnimationFrame(f)};jeu=requestAnimationFrame(f)};
$('per').onclick=e=>{const b=e.target.closest('button');if(!b)return;stop();per=b.dataset.p?b.dataset.p.split('-').map(Number):null;R.querySelectorAll('#per button').forEach(x=>x.setAttribute('aria-pressed',x===b));pose2(MAX)};
let prem=1;const ro=new ResizeObserver(()=>{const r=svg.getBoundingClientRect(),w=W,h=H;W=r.width;H=r.height;if(prem){prem=0;VUES['Toute la carte']()}else if(der){V.pret=0;cadre(...der)}else{V.x+=(W-w)/2;V.y+=(H-h)/2;redess()}});
accueil();ro.observe(svg);
return{personne:s=>{const id=Object.keys(P).find(i=>P[i].k===s);if(id)ouvrePers(id);return!!id},famille:n=>{const k=NOMS.indexOf(n);if(k>=0)ouvreLig([k])},lieu:n=>{const i=L.findIndex(l=>l[0]===n);if(i>=0)ouvreLieu(i,true)},tout:()=>{q0='';accueil();VUES['Toute la carte']()},arret:()=>stop()}
}
