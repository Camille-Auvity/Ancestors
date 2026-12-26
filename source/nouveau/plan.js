// Accueil du visuel « plan du géomètre » : une parcelle par ancêtre, une rivière entre les deux côtés.
import {P,SOSA,esc,ico,annees} from './app.js';
import {usage,vues} from './arbre.js';
const FA=['Auvity','Floquet','Beaujard','Rapinat','Velay','Volle','Lepreux','Desjardins'];
const TEINTE={2:'#f6c3cc',3:'#f3e3b4',4:'#f9d6dc',5:'#f3b3bf',6:'#f7ecc8',7:'#eed79a'},PALE=[1,1,.95,.75,.5];
// Petits écarts fixes, pour des limites tracées à la main
const ecart=k=>{const s=Math.sin(k*127.1+311.7)*43758.5453;return(s-Math.floor(s))*2-1};
// Un demi-cercle de G générations ; R : rayons, F : tailles des noms
const dessin=(G,R,F,cl)=>{
 const N=2**G,JEU=.045,Z=R[G],o=[],bord=[[],[]],demi=Math.PI/2-JEU;
 const coin=(l,i,d)=>{const fixe=i===0||i===N||i===N/2,r=R[l]+(l?ecart(l*41+i+(d?.5:0))*(l===G?13:9)*Z/650:0),a=(d?demi-demi*(i-N/2)/(N/2):Math.PI-demi*i/(N/2))+(fixe?0:ecart(l*73+i+900)*.017);return[r*Math.cos(a),-r*Math.sin(a)]};
 const s=p=>p.map(([x,y])=>`${x.toFixed(1)},${y.toFixed(1)}`).join(' ');
 for(let g=1;g<=G;g++){const n=2**g,pas=N/n;for(let j=0;j<n;j++){const so=n+j,p=P[SOSA[so]],d=j>=n/2;if(!p)continue;
  const c=[];for(let i=j*pas;i<=(j+1)*pas;i++)c.push(coin(g-1,i,d));for(let i=(j+1)*pas;i>=j*pas;i--)c.push(coin(g,i,d));
  const m=(d?demi-demi*((j+.5)*pas-N/2)/(N/2):Math.PI-demi*(j+.5)*pas/(N/2)),r=(R[g-1]+R[g])/2+(g<G?4:0),x=r*Math.cos(m),y=-r*Math.sin(m),z=F[g],[nom,pre]=usage(p),L=[pre,nom].filter(Boolean),an=g>1&&g<4&&cl==='large'&&p.a&&p.z&&!p.v?`${p.a}-${p.z}`:'',h=y-(L.length+(an?.8:0)-1)*z*.52+z*.62;
  o.push(`<a href="#arbre-tout-${p.id}" aria-label="${esc([p.n,annees(p),p.r].filter(Boolean).join(', '))}"><polygon points="${s(c)}" fill="${TEINTE[g===1?so:so>>g-2]}" fill-opacity="${PALE[g]}"/><text class="no" x="${x.toFixed(1)}" y="${(h-z*1.05).toFixed(1)}" font-size="${Math.max(14.5,z*.76).toFixed(1)}">${so}</text>${L.map((t,k)=>`<text x="${x.toFixed(1)}" y="${(h+k*z*1.05).toFixed(1)}" font-size="${z}">${esc(t)}</text>`).join('')}${an?`<text x="${x.toFixed(1)}" y="${(h+L.length*z*1.05-1).toFixed(1)}" font-size="14.5">${an}</text>`:''}</a>`)}}
 for(let i=0;i<=N/2;i++){bord[0].push(coin(G,i,false));bord[1].push(coin(G,i+N/2,true))}
 const H=Z+40,q=H/6,meandre=x=>`M${x} ${-H}C${x-18} ${-H+q*.7} ${x+8} ${-H+q*1.3} ${x} ${-H+q*2}S${x-6} ${-H+q*3.4} ${x-2} ${-H+q*4}S${x} ${-H+q*5} ${x} ${-R[0]+10}`,dg=(id,c)=>`<linearGradient id="${id}-${cl}" gradientUnits="userSpaceOnUse" x1="0" y1="${-H}" x2="0" y2="${-H+90}"><stop offset="0" stop-color="${c}" stop-opacity="0"/><stop offset="1" stop-color="${c}"/></linearGradient>`,w=Z*.021;
 return`<svg class="plan ${cl}" viewBox="${-Z-26} ${-H} ${2*Z+52} ${H+8}" role="group" aria-label="L’arbre dessiné comme un plan de cadastre : le côté du père à gauche de la rivière, celui de la mère à droite"><defs>${dg('eau','#cfe3f2')}${dg('rive','#4d8dc2')}</defs><g fill="none"><path d="${meandre(0)}" stroke="url(#eau-${cl})" stroke-width="${w*2.4}"/><path d="${meandre(-w*1.05)}${meandre(w*1.05)}" stroke="url(#rive-${cl})" stroke-width="2.5"/>${bord.map(b=>`<polyline points="${s(b)}" stroke="#c9b6c4" stroke-width="13" stroke-linejoin="round"/>`).join('')}</g>${o.join('')}<a href="#arbre-${SOSA[1]}" aria-label="${esc(P[SOSA[1]].n)}, le point de départ"><path class="moi" d="M${-R[0]-2} 0A${R[0]+2} ${R[0]+2} 0 0 1 ${R[0]+2} 0z"/><text y="${-R[0]*.24}" font-size="${F[0]}" font-weight="700">${esc(P[SOSA[1]].c)}</text></a></svg>`};
export const accueilPlan=(FAM,h,A)=>{
 const n=Object.keys(SOSA).length-1,g=Math.max(...Object.keys(SOSA).map(q=>31-Math.clz32(q))),rang=(l,d)=>l.map((f,i)=>`<a href="#famille-${f}"><i>${d+i}</i><b>${f}</b><span>${esc(FAM[f][0])}</span></a>`).join('');
 return{t:'',plein:1,h:`<div class="g-accueil"><header><div class="cartouche" data-titre><h1>Les murmures<br>du passé</h1><p>L’histoire des familles<br>Auvity et Velay</p></div><div class="g-cote"><p>${n} ancêtres, ${g} générations avant Camille, depuis 1625 environ</p><button class="champ" data-cherche>${ico('loupe')}Un nom, un village</button></div></header>
 ${dessin(4,[74,196,334,486,650],[27,25,23,19,17],'large')}${dessin(3,[84,200,354,520],[36,36,33,30],'etroit')}
 <div class="g-bande"><span>À gauche de la rivière, le côté de ${esc(P[SOSA[2]].c)}</span><i>Touchez une parcelle pour ouvrir une vie</i><span>À droite, le côté de ${esc(P[SOSA[3]].c)}</span></div>
 <div class="g-suite"><p>Ce plan s’arrête aux <span class="large">arrière-arrière-grands-parents</span><span class="etroit">arrière-grands-parents</span>. Les ${g} générations sont sur le plan en cercle.</p>${vues('accueil')}</div>
 <section class="g-familles"><h2>Les familles</h2><div><div>${rang(FA.slice(0,4),8)}</div><div>${rang(FA.slice(4),12)}</div></div><p>Et <a href="#famille-Hardy">les Hardy</a>, la famille de cœur de sa grand-mère Monique.</p></section>
 <section class="g-une"><a href="#histoire-${h.id}"><img src="images/plan-batteix.jpg" alt="Le hameau du Batteix sur le plan de 1835"></a><div><h2>${esc(h.titre)}</h2><p>${esc(h.chapo)}</p><a href="#histoire-${h.id}">Lire l’histoire</a><small>Plan de 1835, Archives départementales de la Creuse, 3 P 1860</small></div></section>
 <section class="g-portes">${[['nouveautes','Les nouveautés','Ce qui vient d’être ajouté'],['histoires','Les histoires','Par thème ou par famille'],['carte','La carte','Les villages, année par année'],['documents','Les documents','Actes, fiches, plans et photos']].map(([r,t,s])=>`<a href="#${r}"><b>${t}</b><span>${s}</span></a>`).join('')}</section>
 <p class="g-vrai">${A.nb.prouve} liens sur ${A.p.length} sont prouvés par un acte. <a href="#preuves">Voir comment c’est vérifié</a></p></div>`}};
