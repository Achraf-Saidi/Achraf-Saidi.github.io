function build(){
const C={ink:".125 .17 .155",green:".137 .243 .216",paper:".973 .969 .953",pale:".902 .922 .887",copper:".50 .376 .286",line:".75 .79 .74",white:"1 1 1"};
const map={"’":146,"–":150,"—":151,"€":128,"œ":156,"Œ":140,"…":133,"×":215,"−":45};
const e=s=>Array.from(s).map(c=>{const n=map[c]??c.charCodeAt(0);if(n>127)return "\\"+n.toString(8).padStart(3,"0");const a=String.fromCharCode(n);return /[()\\]/.test(a)?"\\"+a:a}).join("");
let p=[],s="";
const txt=(a,x,y,z=11,f="F1",c=C.ink)=>s+=`${c} rg BT /${f} ${z} Tf 1 0 0 1 ${x} ${y} Tm (${e(a)}) Tj ET\n`;
const box=(x,y,w,h,c=C.pale)=>s+=`${c} rg ${x} ${y} ${w} ${h} re f\n`;
const ln=(x,y,a,b)=>s+=`${C.line} RG .7 w ${x} ${y} m ${a} ${b} l S\n`;
const para=(a,x,y,z=11,l=17)=>a.forEach((v,i)=>txt(v,x,y-i*l,z));
const start=(n,h,sub)=>{s="";box(0,0,595,842,C.paper);box(0,773,595,69,C.green);txt("NOVALIS AI",44,805,16,"F3",C.white);txt("BLUEPRINT   /   ÉTUDE DE DÉMONSTRATION",44,786,9,"F1",C.white);txt(h,44,724,31,"F2");txt(sub,44,696,12,"F1",C.copper);ln(44,678,551,678);ln(44,52,551,52);txt("NOVALIS AI  /  EXEMPLE FICTIF – NON CONTRACTUEL",44,33,8,"F1",C.copper);txt("0"+n+" / 05",510,33,8)};
const end=()=>p.push(s);
const table=(heads,rows,xs,y,step=31)=>{box(44,y-9,507,26,C.green);heads.forEach((v,i)=>txt(v,xs[i]+8,y,10,"F3",C.white));rows.forEach((r,i)=>{const a=y-32-i*step;if(i%2===0)box(44,a-10,507,step-1,C.pale);r.forEach((v,j)=>txt(v,xs[j]+8,a,10));ln(44,a-11,551,a-11)})};
const call=(y,h,a)=>{box(44,y-88,507,88);txt(h,58,y-22,12,"F3",C.green);para(a,58,y-43,10,15)};
start(1,"Repenser le traitement des devis","Une étude ciblée pour une PME de services techniques");
para(["Entreprise fictive de 20 collaborateurs, 40 devis par mois.","Une mission illustrant la façon dont Novalis étudie un processus,","compare les options et construit un dossier de décision."],44,646,12,19);
[["536 h","Capacité libérée / an"],["6 500 €","Investissement illustratif"],["12 072 €","Valeur nette annuelle"]].forEach(([v,l],i)=>{let x=44+i*172;box(x,481,163,86);txt(v,x+12,528,24,"F2",C.green);txt(l,x+12,502,9)});
txt("LE PRINCIPE",44,438,9,"F3",C.copper);
[["Observer","95 min"],["Concevoir","28 min"],["Vérifier","Pilote"]].forEach(([v,l],i)=>{let x=44+i*172;box(x,348,155,63,C.green);txt(v,x+12,386,12,"F3",C.white);txt(l,x+12,366,11,"F1",C.white);if(i<2)ln(x+155,379,x+172,379)});
para(["La capacité libérée ne constitue pas automatiquement une économie","de trésorerie. La valeur nette indiquée correspond au scénario central,","après charges récurrentes, mais avant déduction de l’investissement."],44,312,10,16);
call(219,"Un cas entièrement fictif",["L’entreprise, les volumes, les coûts, les durées et les résultats sont","synthétiques. Aucun gain n’a été observé chez un client. Les montants","ne constituent pas une proposition commerciale Novalis."]);end();
start(2,"01 / Diagnostic","Comprendre le processus avant de le modifier");
para(["Le scénario suppose une demande reçue par e-mail, des données","ressaisies dans un tableur, puis un devis préparé et validé séparément."],44,649);
table(["Activité","Avant","Après","Amélioration"],[["Collecte et ressaisie","20 min","5 min","Champs normalisés"],["Calcul et document","50 min","10 min","Catalogue + modèle"],["Validation humaine","10 min","10 min","Contrôle conservé"],["Envoi et archivage","15 min","3 min","Flux après validation"],["TOTAL","95 min","28 min","67 min libérées"]],[44,236,300,364],582);
txt("TEMPS DE TRAVAIL PAR DOSSIER",44,365,9,"F3",C.copper);
txt("Avant",44,330,11,"F3");box(116,319,390,16,C.green);txt("95 min",514,323,10);
txt("Après",44,294,11,"F3");box(116,283,390,16);box(116,283,390*28/95,16,C.copper);txt("28 min",514,287,10);
call(236,"Ce que nous mesurerions en mission réelle",["Chronométrer des dossiers de complexité comparable. Séparer temps","actif, attentes, corrections et reprises. Documenter les exceptions","et établir une référence de qualité avant toute automatisation."]);end();
start(3,"02 / Architecture","Conserver les outils utiles et le contrôle humain");
para(["L’objectif est de supprimer les ressaisies inutiles sans perdre la maîtrise","du prix ni l’accord du responsable. Le devis reste un brouillon jusqu’à","la validation."],44,648);
[["Demande","E-mail / formulaire"],["Données","Champs vérifiés"],["Calcul","Catalogue validé"],["Validation","Contrôle humain"],["Envoi","Archive et suivi"]].forEach(([v,l],i)=>{let x=44+i*103,c=i===3?C.white:C.ink;box(x,508,95,60,i===3?C.green:C.pale);txt(v,x+7,545,11,"F3",c);txt(l,x+7,526,8,"F1",c);if(i<4)ln(x+95,537,x+103,537)});
txt("QUATRE OPTIONS À COMPARER",44,463,9,"F3",C.copper);
table(["Option","Avantage","Condition / limite"],[["Configurer l’existant","Adoption plus simple","Vérifier licences et données"],["Connecter les outils","Moins de ressaisies","Tester API et reprise"],["Développer une extension","Logique métier spécifique","Évaluer maintenance"],["Remplacer l’ensemble","Architecture unifiée","Migration et formation"]],[44,235,395],431,36);
call(229,"Décision proposée dans cet exemple",["Tester d’abord la configuration et l’intégration des outils en place.","Ne choisir un éditeur qu’après avoir vérifié les contraintes techniques,","la sécurité et les coûts complets."]);end();
start(4,"03 / Économie","Trois scénarios pour décider en connaissance de cause");
para(["40 devis × 67 min / 60 × 12 mois = 536 heures/an.","Coût horaire chargé supposé : 45 €. Valeur maximale : 24 120 €/an.","Investissement : 6 500 € ; coûts récurrents : 2 400 €/an. Hors TVA."],44,648);
table(["Scénario","Prudent","Central","Favorable"],[["Part du temps valorisée","30 %","60 %","85 %"],["Valeur annuelle","7 236 €","14 472 €","20 502 €"],["Valeur nette annuelle","4 836 €","12 072 €","18 102 €"],["Retour simple","16,1 mois","6,5 mois","4,3 mois"]],[44,246,350,448],574,28);
txt("VALEUR NETTE ANNUELLE",44,405,9,"F3",C.copper);
[["Prudent",4836],["Central",12072],["Favorable",18102]].forEach(([a,b],i)=>{let y=374-i*36;txt(a,44,y+2,10,"F3");box(126,y-3,350,14);box(126,y-3,350*b/18102,14,i===1?C.copper:C.green);txt(String(b).replace(/\B(?=(\d{3})+(?!\d))/g," ")+" €",485,y+1,10)});
para(["Retour simple : 12 × investissement / valeur nette annuelle.","Scénario central sur trois ans : 3 × 12 072 − 6 500 = 29 716 €.","Hypothèses stables, sans actualisation ni délai de montée en charge."],44,241,10,16);
call(166,"Limite importante",["La valeur de la capacité libérée dépend de son utilisation effective.","Elle n’est pas assimilable à une économie de trésorerie garantie."]);end();
start(5,"04 / Feuille de route","Tester avant de généraliser");
[["S1–S2","Mesure de référence","Échantillon représentatif, données et exceptions documentées."],["S3–S4","Prototype limité","Tarifs, droits, journalisation et reprise sur erreur vérifiés."],["S5–S6","Pilote","20 dossiers comparables, qualité maintenue, aucune erreur critique."],["S7–S8","Décision et déploiement","Gains observés suffisants, formation et procédure de secours."]].forEach(([w,a,b],i)=>{let y=648-i*75;box(44,y-42,75,55,C.green);txt(w,55,y-10,13,"F3",C.white);txt(a,137,y-4,14,"F3",C.green);txt(b,137,y-23,9);ln(137,y-37,551,y-37)});
txt("INDICATEURS ET GARDE-FOUS",44,319,9,"F3",C.copper);
para(["Temps médian et 90e percentile, corrections après validation, délai","de réponse, coût d’exploitation et taux d’utilisation. Nouvelle mesure","à 30 et 90 jours, sur des dossiers de complexité similaire."],44,292,10,16);
para(["Tarifs versionnés, accès minimaux, conservation des données convenue","et procédure manuelle en cas d’indisponibilité."],44,226,10,16);
call(166,"Décision illustrée",["Autoriser un pilote limité après validation des hypothèses et des outils.","Généraliser uniquement si les bénéfices sont vérifiés et la qualité maintenue."]);end();
let o=["<< /Type /Catalog /Pages 2 0 R >>",null,...["Helvetica","Times-Roman","Helvetica-Bold"].map(f=>`<< /Type /Font /Subtype /Type1 /BaseFont /${f} /Encoding /WinAnsiEncoding >>`)],kids=[];
for(const a of p){const n=o.length+1;kids.push(n+" 0 R");o.push(`<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] /Resources << /Font << /F1 3 0 R /F2 4 0 R /F3 5 0 R >> >> /Contents ${n+1} 0 R >>`,`<< /Length ${a.length} >>\nstream\n${a}endstream`)}
o[1]=`<< /Type /Pages /Count ${kids.length} /Kids [${kids.join(" ")}] >>`;
let pdf="%PDF-1.4\n",off=[0];for(let i=0;i<o.length;i++){off.push(pdf.length);pdf+=`${i+1} 0 obj\n${o[i]}\nendobj\n`}
let x=pdf.length;pdf+="xref\n0 "+off.length+"\n0000000000 65535 f \n"+off.slice(1).map(a=>String(a).padStart(10,"0")+" 00000 n \n").join("")+`trailer\n<< /Size ${off.length} /Root 1 0 R >>\nstartxref\n${x}\n%%EOF\n`;
if(/[^\x00-\x7F]/.test(pdf)||!off.slice(1).every((a,i)=>pdf.slice(a).startsWith(`${i+1} 0 obj`)))throw Error("PDF validation failed");return pdf
}
require('fs').writeFileSync(require('path').join(__dirname,'../assets/novalis-blueprint-exemple.pdf'),build(),'ascii');
