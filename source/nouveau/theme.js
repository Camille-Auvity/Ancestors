// Deux visuels pour le même site. Trois clics de suite sur « Les murmures du passé » passent de l'un à l'autre.
const R=document.documentElement,CLE='visuel';
export const geo=()=>R.dataset.theme==='geometre';
const lis=()=>{try{return localStorage.getItem(CLE)}catch{return null}},ecris=v=>{try{localStorage.setItem(CLE,v)}catch{}};
const police=()=>{if(document.getElementById('police-geo'))return;const l=document.createElement('link');l.id='police-geo';l.rel='stylesheet';l.href='https://fonts.googleapis.com/css2?family=Old+Standard+TT:ital,wght@0,400;0,700;1,400&display=swap';document.head.append(l)};
const mets=g=>{if(g){police();R.dataset.theme='geometre'}else delete R.dataset.theme};
mets(lis()==='geometre');
// Compte les clics rapprochés sur le titre ; un seul clic garde son effet habituel
export const surTroisClics=change=>{let n=0,t=0;
 document.addEventListener('click',e=>{if(!e.target.closest('[data-titre]')){n=0;return}n=e.timeStamp-t<700?n+1:1;t=e.timeStamp;if(n<3)return;n=0;const g=!geo();mets(g);ecris(g?'geometre':'');change()});
};
