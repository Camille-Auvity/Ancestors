// Ce qu'on peut allumer dans l'arbre. Chaque liste est calculée sur les fiches ; un métier compte s'il est écrit dans un acte.
import {P,SOSA,HISTO} from './app.js';
// Les données arrivent après le chargement des modules : tout est donc calculé au premier appel
let D0;const D=()=>D0??=Object.values(SOSA).map(i=>P[i]).filter(p=>!p.v),ids=f=>D().filter(f).map(p=>p.id),m=r=>ids(p=>r.test(p.m||''));
const mot=n=>['zéro','Un','Deux','Trois','Quatre','Cinq','Six','Sept','Huit','Neuf','Dix','Onze','Douze','Treize','Quatorze','Quinze','Seize','Dix-sept','Dix-huit','Dix-neuf','Vingt'][n]||String(n);
const exact=p=>p.a&&p.z&&!/^[ae]/.test(p.vie[2]);
export const vivants=y=>ids(p=>exact(p)&&p.a<=y&&p.z>=y);
const pere=i=>{let n=P[i].so;while(n>3)n>>=1;return n===2};
const F=()=>[
 {id:'cheminots',nom:'Cheminots',ids:m(/chemin de fer|PLM|SNCF|Compagnie de l’Est/),titre:n=>`${n} cheminots`,texte:()=>'Tous du côté de la mère de Camille. Chez les Velay, on travaille au chemin de fer de père en fils pendant quatre générations : Esprit, Antoine Roch, Jules et Auguste.',lien:['du-vin-au-rail','Lire : du vin au rail']},
 {id:'macons',nom:'Maçons',ids:m(/^maçon/i),titre:n=>`${n} maçons`,texte:l=>`${mot(l.filter(pere).length)} du côté du père de Camille : la Creuse envoyait ses maçons bâtir les villes. ${mot(l.filter(i=>!pere(i)).length)} du côté de sa mère.`,lien:['macons','Lire leur histoire']},
 {id:'fil',nom:'Fil et soie',ids:m(/tiss|soie|fileu|filat|feston/i),titre:n=>`${n} à filer, tisser ou broder`,texte:()=>'Des tisserands, des fileuses, une festonneuse, un marchand filatier. En Ardèche, trois générations de femmes travaillent la soie : Julie Monteil, sa fille Julie Aimé et sa petite-fille Elise Volle.'},
 {id:'journee',nom:'À la journée',ids:m(/ournali|anouvri|omesti|ervante|ille de service|erger|alet de/),titre:n=>`${n} qui louaient leurs bras`,texte:()=>'Journaliers, manouvriers, domestiques, servantes, bergers. Ils n’avaient pas de terre, ou pas assez pour en vivre.'},
 {id:'quatorze',nom:'Au front en 14-18',ids:ids(p=>['victor-auvity-1893'].includes(p.id)||(p.e||[]).some(e=>/^Armée/.test(e.q)&&/Thiaumont|Chemin des Dames/.test(e.d||''))),titre:()=>'Trois au front en 14-18',texte:()=>'Tous les trois ont été blessés, tous les trois sont revenus : Victor près de Saint-Dié, Georges à la mâchoire, Jacques devant Verdun. Deux cheminots, Jules Velay et Louis Lepreux, avaient été laissés au chemin de fer.',lien:['thiaumont','Lire l’histoire de Jacques']},
 {id:'cousins',nom:'Mariés entre cousins',ids:HISTO('cousins').qui,titre:()=>'Mariés entre cousins',texte:()=>'Sébastien et Léonarde Berthomier sont cousins germains : leurs pères, Clément et Jean, sont frères. Charles Dagois et Catherine Duplaix descendent tous deux de Martine Julien, d’après des relevés encore à vérifier.',lien:['cousins','Lire leur histoire']},
 {id:'remaries',nom:'Mariés plusieurs fois',ids:ids(p=>(p.u||[]).length>1),titre:n=>`${n} mariés plusieurs fois`,texte:()=>'Le plus souvent après un veuvage. Le record est à Jean Floquet, quatre fois.',lien:['quatre-mariages','Lire : les quatre mariages de Jean']},
 {id:'village',nom:'Fidèles à leur village',ids:ids(p=>exact(p)&&p.vie[1]&&p.vie[1]===p.vie[3]),titre:n=>`${n} nés et morts dans la même commune`,texte:()=>'Parmi ceux dont on connaît les deux lieux. Cela ne veut pas dire qu’ils n’en sont jamais sortis.'},
 {id:'longue-vie',nom:'Plus de 80 ans',ids:ids(p=>exact(p)&&p.z-p.a>81||exact(p)&&p.z-p.a>=80&&(p.e||[]).some(e=>e.q==='Décès'&&+(/(\d+) ans/.exec(e.g||'')||[])[1]>=80)),titre:n=>`${n} ont vécu 80 ans ou plus`,texte:()=>'Marie Philomène Telle a vécu 105 ans, de 1887 à 1992.',lien:['cent-cinq-ans','Lire : cent cinq ans']},
 {id:'revolution',nom:'Nés avant 1789',ids:ids(p=>p.a&&p.a<1789),titre:n=>`${n} nés avant la Révolution`,texte:()=>'Le plus ancien dont on ait une date est Jean Boiat, né vers 1625. Beaucoup d’autres ancêtres, au bord de l’arbre, sont nés avant 1789 aussi, mais leur date manque.'},
 {id:'a-prouver',nom:'Encore à prouver',ids:ids(p=>p.st!=='prouve'),titre:n=>`${n} encore à prouver`,texte:()=>'Leur place dans l’arbre est très probable, ou l’acte est attendu. Ils ont un bord en pointillé.'}];
let F0;
export const faits=()=>F0??=F().filter(f=>f.ids.length).map(f=>({...f,titre:f.titre(mot(f.ids.length)),texte:f.texte(f.ids)}));
