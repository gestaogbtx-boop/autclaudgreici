// Resumão: A Odisseia (Nolan) — Linkon sentado no banco, quadros passando em cima
const fy=H=>H-14;
const COUR='#c9a05a';
CH.odisseu=t=>mini({suit:'#b4793a',limb:'#8a5a2a',boot:'#5a3a1e',hair:hairTop('#5a3a1e')+`<path d="M-21 -64 q21 34 42 0 q-21 10 -42 0z" fill="#5a3a1e"/>`,mouth:'M-6 -57 q6 4 12 0',chest:`<path d="M-17 -40 h34" stroke="${COUR}" stroke-width="5"/>`},t);
CH.mendigo=t=>mini({suit:'#7a6a55',limb:'#6a5a45',boot:'#3a2a1e',hair:`<path d="M-30 -80 q0 -26 30 -26 q30 0 30 26 q-30 -10 -60 0z" fill="#4a3a2e"/><path d="M-22 -64 q22 34 44 0 q-22 10 -44 0z" fill="#8a8a8a"/>`,mouth:'M-6 -57 q6 3 12 0',chest:`<rect x="-9" y="-30" width="12" height="12" fill="#a8956f" stroke-width="2"/>`},t);
CH.penelope=t=>mini({suit:'#c9a8f0',limb:'#c9a8f0',boot:'#7b3fc4',backHead:hairLong('#6b3a1e'),hair:hairTop('#6b3a1e'),mouth:'M-6 -57 q6 6 12 0',chest:`<path d="M-17 -18 h34" stroke="#7b3fc4" stroke-width="4"/>`},t);
CH.nolan=t=>mini({suit:'#2b2b33',limb:'#2b2b33',boot:INK,hair:hairTop('#8a6a4a'),face:`<circle cx="-10" cy="-73" r="10" fill="none" stroke-width="3"/><circle cx="10" cy="-73" r="10" fill="none" stroke-width="3"/><path d="M-1 -73 h2" stroke-width="3"/>`,mouth:'M-6 -57 q6 3 12 0',chest:`<path d="M-17 -40 l17 14 l17 -14" stroke="#fff" stroke-width="4"/>`},t);
CH.telemaco=t=>mini({suit:'#4f86c9',limb:'#3a6aa8',boot:'#3a2a1e',hair:hairTop('#3a2a1a'),mouth:'M-6 -57 q6 6 12 0'},t);
CH.pretendente=t=>mini({suit:'#8a1f4a',limb:'#6a1538',boot:INK,hair:hairTop('#222')+`<path d="M-12 -62 q12 -6 24 0" stroke="#222" stroke-width="4"/>`,mouth:'M-7 -57 q7 -3 14 0',chest:`<circle cx="0" cy="-30" r="6" fill="${GOLD}" stroke-width="2"/>`},t);
// ---------- adereços ----------
const navio=(x,y,s,t)=>`<g transform="translate(${x} ${y+Math.sin(t*3)*5}) rotate(${Math.sin(t*2)*3}) scale(${s})" stroke-width="${4/s}"><path d="M-70 0 q70 50 140 0 l-14 -24 h-112 z" fill="#a8733f"/><path d="M0 -24 V-120"/><path d="M0 -118 q50 30 0 80 z" fill="#fff"/><path d="M-4 -118 l-30 10 l30 8 z" fill="${RED}"/><path d="M-90 10 q22 -10 45 0 t45 0 t45 0 t45 0" stroke="#4fb0e8"/></g>`;
const casa=(x,y,s)=>`<g transform="translate(${x} ${y}) scale(${s})" stroke-width="${4/s}"><rect x="-50" y="-60" width="100" height="60" fill="#f5e6c8"/><path d="M-60 -60 L0 -110 L60 -60 z" fill="${RED}"/><rect x="-12" y="-36" width="24" height="36" fill="#8a5a2a"/><rect x="26" y="-48" width="16" height="16" fill="#9fd3e8"/></g>`;
const cavalo=(x,y,s)=>`<g transform="translate(${x} ${y}) scale(${s})" stroke-width="${4/s}"><path d="M-50 -50 h80 v40 h-16 v34 h-14 v-34 h-26 v34 h-14 v-34 h-10 z" fill="#c9965c"/><path d="M30 -50 l24 -34 l22 10 l-6 20 l-14 4 v20 h-26 z" fill="#c9965c"/><path d="M-50 -50 q-24 4 -22 24" /><circle cx="62" cy="-68" r="3" fill="${INK}"/><rect x="-24" y="-50" width="18" height="18" fill="#f5e6c8" stroke-width="${3/s}"/></g>`;
const trofeu=(x,y,s,t)=>`<g transform="translate(${x} ${y+Math.sin(t*4)*2}) scale(${s})" stroke-width="${4/s}"><path d="M-30 -80 h60 q0 50 -30 56 q-30 -6 -30 -56 z" fill="${GOLD}"/><path d="M-30 -70 q-26 0 -22 24 q4 12 24 10 M30 -70 q26 0 22 24 q-4 12 -24 10"/><rect x="-6" y="-24" width="12" height="24" fill="${GOLD}"/><rect x="-26" y="0" width="52" height="14" rx="3" fill="#8a5a2a"/></g>`;
const grana=(x,y,s,t,t0)=>G(P(t,t0),x,y,`<g transform="translate(${x} ${y}) scale(${s})" stroke-width="${4/s}">${[0,1,2].map(i=>`<rect x="${-46+i*8}" y="${14-i*20}" width="92" height="38" rx="6" fill="#7ac27a"/><circle cx="${-46+i*8+46}" cy="${33-i*20}" r="12" fill="#bfe8c9" stroke-width="${3/s}"/><text x="${-46+i*8+46}" y="${40-i*20}" font-size="18" fill="${INK}" stroke="none" text-anchor="middle" font-weight="bold">$</text>`).join('')}</g>`);
const pergaminho=(x,y,s)=>`<g transform="translate(${x} ${y}) rotate(-5) scale(${s})" stroke-width="${4/s}"><rect x="-50" y="-60" width="100" height="120" fill="#f5e6c8"/><ellipse cx="-50" cy="0" rx="9" ry="60" fill="#e0c88e"/><ellipse cx="50" cy="0" rx="9" ry="60" fill="#e0c88e"/><path d="M-30 -30 h60 M-30 -10 h60 M-30 10 h60 M-30 30 h40" stroke-width="${3/s}"/></g>`;
const solzin=(x,y,s,t)=>`<g transform="translate(${x} ${y}) scale(${s})" stroke-width="${4/s}"><circle r="30" fill="#ffd84a"/>${[...Array(10)].map((_,i)=>{const a=i/10*Math.PI*2+t;return `<path d="M${Math.cos(a)*40} ${Math.sin(a)*40} L${Math.cos(a)*56} ${Math.sin(a)*56}"/>`}).join('')}</g>`;
const nuvemz=(x,y,s,t)=>`<g transform="translate(${x+Math.sin(t*2)*6} ${y}) scale(${s})" stroke-width="${4/s}"><path d="M-60 20 q-10 -30 20 -34 q8 -30 40 -20 q30 -10 38 20 q26 4 22 34 z" fill="#aab4c0"/><path d="M-30 30 l-6 18 M0 30 l-6 18 M30 30 l-6 18" stroke="#4fb0e8"/></g>`;
const calend=(x,y,s,t,t0)=>G(P(t,t0),x,y,`<g transform="translate(${x} ${y}) scale(${s})" stroke-width="${4/s}"><rect x="-60" y="-60" width="120" height="120" rx="8" fill="#fff"/><rect x="-60" y="-60" width="120" height="34" rx="8" fill="${RED}"/><path d="M-30 -72 v22 M30 -72 v22"/><text y="26" font-size="46" fill="${INK}" stroke="none" text-anchor="middle" font-weight="bold">21</text></g>`);
const clap=(x,y,s,t)=>`<g transform="translate(${x} ${y}) scale(${s})" stroke-width="${4/s}"><rect x="-60" y="-30" width="120" height="76" fill="#2b2b33"/><g transform="rotate(${-8-Math.abs(Math.sin(t*6))*14} -60 -30)"><rect x="-60" y="-56" width="120" height="26" fill="#fff"/>${[...Array(5)].map((_,i)=>`<path d="M${-60+i*24} -56 l14 0 l-12 26 l-14 0 z" fill="#2b2b33" stroke="none"/>`).join('')}</g></g>`;
const esp2=(x,y,s,t)=>`<g transform="translate(${x} ${y}) scale(${s})" stroke-width="${4/s}"><g transform="rotate(${-40+Math.sin(t*9)*10})"><path d="M0 -80 l7 80 h-14 z" fill="#e6eaee"/><path d="M-16 0 h32 M0 0 v22"/></g><g transform="rotate(${40-Math.sin(t*9)*10})"><path d="M0 -80 l7 80 h-14 z" fill="#e6eaee"/><path d="M-16 0 h32 M0 0 v22"/></g></g>`;
const tomatinho=(x,y,s,t,t0)=>G(P(t,t0),x,y,`<circle cx="${x}" cy="${y}" r="${34*s}" fill="${RED}" stroke-width="4"/><path d="M${x-14*s} ${y-30*s} l${14*s} ${-14*s} l${14*s} ${14*s} l${-14*s} ${5*s} z" fill="${GRN}" stroke-width="3"/>`);
const barra=(t,t0,x,y,w,pct,col,lab,val)=>{const p=ease((t-t0)/0.8); if(t<t0) return ''; return CAP(t,t0,lab,x,y-30,w+40,'#fff',14)+`<rect x="${x}" y="${y}" width="${w}" height="26" rx="6" fill="#fff" stroke-width="3"/><rect x="${x+3}" y="${y+3}" width="${Math.max(0,(w-6)*pct/100*p)}" height="20" rx="4" fill="${col}" stroke="none"/>`+T(x+w+8,y+22,22,INK,val,'start')};
window.EPD={title:'A ODISSEIA',OUT:97.8,introEnd:2.5,segs:[
 {a:0,b:2.7,mode:'walk',layout:'L1',panels:[{bg:['dots','#ffe27a'],draw:()=>''}]},
 {a:2.7,b:8.8,mode:'walk',layout:'L2',panels:[
   {bg:['speed','#ffe27a'],t0:2.8,draw:(t,t0,W,H)=>CAP(t,3.3,'O FILME QUE MAIS FATUROU',14,12,320)+grana(W*0.5,H*0.6,1.5,t,4.0)+BOX(t,4.94,'EM 2026',W*0.5,H*0.9,44,YEL,INK,-3)},
   {bg:['dots','#d9c7f2'],t0:5.8,draw:(t,t0,W,H)=>CAP(t,6.06,'UMA HISTÓRIA DE',14,12,300)+pergaminho(W*0.28,H*0.55,1.5)+BOX(t,6.7,'3 MIL',W*0.72,H*0.4,50,RED,'#fff',4)+BOX(t,7.36,'ANOS',W*0.72,H*0.7,44,'#fff',INK,-3)}]},
 {a:8.8,b:13.3,mode:'walk',layout:'L2',panels:[
   {bg:['sun','#bfe8c9'],t0:8.9,draw:(t,t0,W,H)=>CAP(t,9.1,'RESUMÃO RABISCADO',14,12,320,'#fff6b8')+BURST(W/2,H*0.6,W*0.36,'#fff6b8',t,10.0)+G(P(t,10.46),W/2,H*0.6,T(W/2,H*0.6+14,fit('A ODISSEIA',W-60,58),'#1f5a3a','A ODISSEIA','middle','stroke="#fff" stroke-width="10" paint-order="stroke"'))},
   {bg:['checks','#f6a39f'],t0:11.3,shake:1,draw:(t,t0,W,H)=>CAP(t,11.56,'JÁ AVISO...',14,12,300)+SFX(t,12.2,'TEM SPOILER!',W*0.5,H*0.6,70,-4,RED,W-30)+navio(W*0.5,H*0.9,0.8,t)}]},
 {a:13.3,b:17.0,mode:'walk',layout:'L2',panels:[
   {bg:['dots','#cfe6f2'],t0:13.4,draw:(t,t0,W,H)=>CAP(t,13.32,'DIRIGIDO POR',14,12,300)+K('nolan',W*0.32,fy(H),1.9,t,13.78)+clap(W*0.74,H*0.5,1.0,t)+CAP(t,14.4,'CHRISTOPHER NOLAN',10,H-44,W-20,'#fff')},
   {bg:['sun','#ffe0a8'],t0:15.1,draw:(t,t0,W,H)=>CAP(t,15.3,'COM MATT DAMON COMO',14,12,330)+K('odisseu',W*0.5,fy(H),1.9,t,16.14)+BOX(t,16.2,'ODISSEU',W*0.5,H*0.28,42,YEL,INK,-3)}]},
 {a:17.0,b:23.3,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['speed','#bfe8c9'],t0:17.1,draw:(t,t0,W,H)=>CAP(t,17.28,'O FILME PASSOU DE',10,10,W-20)+grana(W*0.3,H*0.6,1.2,t,17.7)+BOX(t,18.28,'1 BILHÃO',W*0.7,H*0.55,40,YEL,INK,-3)},
   {l:1,bg:['dots','#ffe27a'],t0:19.6,draw:(t,t0,W,H)=>CAP(t,19.72,'E JÁ APARECE COM',10,10,W-16)+BOX(t,21.1,'1,6 BILHÃO',W*0.5,H*0.6,34,RED,'#fff',-3)},
   {l:2,bg:['sun','#cfe6f2'],t0:22.4,draw:(t,t0,W,H)=>globo(W*0.5,H*0.52,H*0.32,t)+CAP(t,22.58,'NO MUNDO',10,H-40,W-20,'#fff')}]},
 {a:23.3,b:29.8,mode:'walk',layout:'L2',panels:[
   {bg:['sun','#fff6b8'],t0:23.4,draw:(t,t0,W,H)=>trofeu(W*0.3,H*0.85,1.4,t)+BOX(t,23.62,'MAIOR BILHETERIA',W*0.6,H*0.25,28,YEL,INK,-3)+CAP(t,25.06,'DA CARREIRA DO NOLAN',W*0.45,H*0.55,W*0.5,'#fff')},
   {bg:['speed','#d9c7f2'],t0:25.7,draw:(t,t0,W,H)=>globo(W*0.3,H*0.5,H*0.26,t)+BOX(t,26.3,'E A MAIOR DA',W*0.68,H*0.3,28,'#fff',INK,3)+BOX(t,26.94,'UNIVERSAL',W*0.68,H*0.62,36,RED,'#fff',-3)}]},
 {a:29.8,b:39.3,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['dots','#bfe8c9'],t0:29.9,draw:(t,t0,W,H)=>CAP(t,29.95,'A CRÍTICA APROVOU',10,10,W-20)+tomatinho(W*0.28,H*0.55,1.2,t,30.0)+BOX(t,30.68,'94 A 98%',W*0.7,H*0.55,36,YEL,INK,-3)},
   {l:1,bg:['speed','#ffe27a'],t0:33.0,draw:(t,t0,W,H)=>CAP(t,33.0,'ROTTEN TOMATOES',10,10,W-16)+trofeu(W*0.28,H*0.88,1.1,t)+BOX(t,34.16,'MELHOR NOTA',W*0.68,H*0.4,26,GRN,INK,-3)+BOX(t,35.24,'DO NOLAN',W*0.68,H*0.72,28,'#fff',INK,3)},
   {l:2,bg:['dots','#d5d9e0'],t0:36.1,draw:(t,t0,W,H)=>CAP(t,36.18,'ACIMA DE',10,10,W-20)+barra(t,37.2,W*0.08,H*0.38,W*0.55,80,'#8a9a5b','BATMAN: CAVALEIRO DAS TREVAS','')+barra(t,38.46,W*0.08,H*0.78,W*0.55,70,'#8a9a5b','AMNÉSIA','')}]},
 {a:39.3,b:44.6,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['night','#31485a'],t0:39.4,draw:(t,t0,W,H)=>CAP(t,39.48,'A HISTÓRIA',10,10,W-20,'#fff6b8')+cavalo(W*0.5,H*0.9,1.0)+CAP(t,40.96,'GUERRA DE TROIA',10,H-44,W-16,'#fff')},
   {l:1,bg:['sun','#ffe0a8'],t0:41.6,draw:(t,t0,W,H)=>K('odisseu',W*0.5,fy(H),1.5,t,41.96)+BOX(t,41.96,'O REI ODISSEU',W*0.5,H*0.24,24,YEL,INK,-3)},
   {l:2,bg:['dots','#bfe8c9'],t0:42.7,draw:(t,t0,W,H)=>casa(W*0.5,H*0.72,1.3)+coracoes(W*0.5,H*0.4,t,5)+BOX(t,43.78,'ÍTACA',W*0.5,H*0.9,36,YEL,INK,-3)+CAP(t,42.52,'VOLTAR PRA CASA',10,10,W-20)}]},
 {a:44.6,b:49.0,mode:'walk',layout:'L2',panels:[
   {bg:['checks','#cfe6f2'],t0:44.7,draw:(t,t0,W,H)=>navio(W*0.4,H*0.68,1.4,t)+BOX(t,45.6,'10 ANOS',W*0.72,H*0.25,46,YEL,INK,-4)+CAP(t,44.98,'A VIAGEM DURA',14,12,300)},
   {bg:['night','#14141c'],t0:46.9,draw:(t,t0,W,H)=>K('odisseu',W*0.5,fy(H),1.9,t,47.0)+suor(W*0.64,H*0.25,t)+CAP(t,47.1,'PERDE OS COMPANHEIROS',10,12,W-20,'#fff')}]},
 {a:49.0,b:56.8,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['dots','#bfe8c9'],t0:49.1,draw:(t,t0,W,H)=>casa(W*0.5,H*0.7,1.3)+CAP(t,49.4,'FINALMENTE CHEGA!',10,10,W-20)+coracoes(W*0.5,H*0.35,t,4)},
   {l:1,bg:['speed','#ffe27a'],t0:50.8,draw:(t,t0,W,H)=>K('mendigo',W*0.5,fy(H),1.7,t,51.0)+BOX(t,51.62,'DISFARÇADO',W*0.5,H*0.2,26,'#fff',INK,-3)+CAP(t,52.0,'DE MENDIGO',10,H-44,W-16)},
   {l:2,bg:['night','#31485a'],t0:52.9,draw:(t,t0,W,H)=>CAP(t,53.12,'CASA TOMADA',10,10,W-16,'#fff')+K('pretendente',W*0.25,fy(H),1.1,t,53.94)+K('pretendente',W*0.5,fy(H),1.1,t,54.1)+K('penelope',W*0.78,fy(H),1.2,t,55.28)+CAP(t,56.22,'E O TRONO',10,H-44,W-16)}]},
 {a:56.8,b:63.1,mode:'walk',layout:'L2',panels:[
   {bg:['speed','#f6a39f'],t0:56.9,shake:1,draw:(t,t0,W,H)=>CAP(t,57.6,'BATALHA NO PALÁCIO',14,12,320)+esp2(W*0.5,H*0.68,1.4,t)+SFX(t,58.4,'CLANG!',W*0.5,H*0.9,60,-6,RED,W-30)},
   {bg:['dots','#ffc9c2'],t0:59.0,draw:(t,t0,W,H)=>K('odisseu',W*0.3,fy(H),1.6,t,59.44)+K('pretendente',W*0.72,fy(H),1.2,t,60.0)+BOX(t,60.24,'MATA OS PRETENDENTES',W*0.5,H*0.2,26,RED,'#fff',-3)+CAP(t,61.54,'COMO NO POEMA ORIGINAL',10,H-44,W-20)}]},
 {a:63.1,b:69.0,mode:'walk',layout:'L2',panels:[
   {bg:['dots','#cfe6f2'],t0:63.2,draw:(t,t0,W,H)=>K('nolan',W*0.3,fy(H),1.8,t,63.46)+CAP(t,63.74,'MUDA O TOM',W*0.45,H*0.2,W*0.5,YEL)+CAP(t,64.48,'DO FINAL',W*0.5,H*0.5,W*0.45,'#fff')},
   {bg:['night','#31485a'],t0:65.3,draw:(t,t0,W,H)=>trofeu(W*0.2,H*0.7,0.9,t)+draw(`M${W*0.05} ${H*0.3} L${W*0.4} ${H*0.8}`,(t-65.8)/0.3,`stroke="${RED}" stroke-width="8"`)+CAP(t,65.58,'EM VEZ DE VITÓRIA',W*0.4,10,W*0.58,'#fff')+BOX(t,67.44,'CULPA',W*0.75,H*0.5,26,RED,'#fff',-4)+BOX(t,68.24,'PERDÃO',W*0.75,H*0.8,26,GRN,INK,3)}]},
 {a:69.0,b:76.5,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['dots','#ffc9c2'],t0:69.1,draw:(t,t0,W,H)=>CAP(t,69.26,'UMA CONFISSÃO',10,10,W-20)+K('odisseu',W*0.3,fy(H),1.4,t,69.92)+K('penelope',W*0.72,fy(H),1.4,t,70.62)+coracoes(W*0.5,H*0.5,t,5)},
   {l:1,bg:['sun','#ffe0a8'],t0:71.5,draw:(t,t0,W,H)=>CAP(t,71.76,'ENTREGA O TRONO',10,10,W-16)+K('telemaco',W*0.7,fy(H),1.5,t,73.36)+BOX(t,72.76,'AO FILHO',W*0.3,H*0.6,22,'#fff',INK,-3)},
   {l:2,bg:['checks','#cfe6f2'],t0:74.2,draw:(t,t0,W,H)=>navio(W*0.5,H*0.7,1.2,t)+K('odisseu',W*0.4,H*0.4,0.7,t,74.7)+K('penelope',W*0.62,H*0.4,0.7,t,75.78)+CAP(t,75.02,'E PARTE PRO MAR',10,10,W-16)}]},
 {a:76.5,b:82.2,mode:'walk',layout:'L2',panels:[
   {bg:['sun','#ffe27a'],t0:76.6,draw:(t,t0,W,H)=>CAP(t,76.94,'OS SITES DIVERGEM',14,12,320)+solzin(W*0.3,H*0.62,1.3,t)+BOX(t,78.54,'ESPERANÇOSO',W*0.62,H*0.85,22,GRN,INK,-3)},
   {bg:['dots','#d5d9e0'],t0:79.4,draw:(t,t0,W,H)=>nuvemz(W*0.3,H*0.5,1.3,t)+BOX(t,79.68,'MELANCÓLICO',W*0.62,H*0.85,22,'#fff',INK,3)+BOX(t,81.0,'VOCÊ DECIDE!',W*0.5,H*0.18,26,YEL,INK,-3)}]},
 {a:82.2,b:92.9,mode:'walk',layout:'L4',panels:[
   {bg:['sun','#fff6b8'],t0:82.3,draw:(t,t0,W,H)=>trofeu(W*0.5,H*0.88,1.3,t)+BOX(t,82.32,'PRÊMIOS?',W*0.5,H*0.2,36,YEL,INK,-3)},
   {bg:['dots','#d5d9e0'],t0:84.0,draw:(t,t0,W,H)=>CAP(t,84.26,'AINDA SEM INDICAÇÕES',10,10,W-16)+SFX(t,84.8,'NADA',W*0.5,H*0.6,60,-4,RED,W-30)},
   {bg:['checks','#cfe6f2'],t0:85.3,draw:(t,t0,W,H)=>CAP(t,85.46,'ÓSCAR ANUNCIA',10,10,W-16)+calend(W*0.4,H*0.6,0.9,t,86.4)+BOX(t,87.18,'JAN 2027',W*0.7,H*0.85,22,RED,'#fff',-3)},
   {bg:['speed','#ffe0a8'],t0:89.4,draw:(t,t0,W,H)=>CAP(t,89.96,'CRÍTICOS APOSTAM',10,10,W-16)+trofeu(W*0.3,H*0.85,1.0,t)+BOX(t,91.7,'NA CORRIDA',W*0.65,H*0.55,22,GRN,INK,3)}]},
 {a:92.9,b:97.8,mode:'walk',layout:'L2',panels:[
   {bg:['dots','#ffe27a'],t0:93.0,draw:(t,t0,W,H)=>BOX(t,93.06,'E VOCÊ?',W*0.5,H*0.2,44,RED,'#fff',-3)+K('nolan',W*0.3,fy(H),1.5,t,94.04)+CAP(t,94.14,'FINAL DO NOLAN',W*0.45,H*0.5,W*0.5,'#fff')},
   {bg:['sun','#d9c7f2'],t0:95.1,draw:(t,t0,W,H)=>CAP(t,95.16,'OU O DO POEMA?',14,12,300)+pergaminho(W*0.3,H*0.6,1.3)+BOX(t,96.96,'COMENTA!',W*0.68,H*0.7,32,YEL,INK,-3)}]},
]};
// encerramento: CURTA! (sem "segue")
function outro(t,f,OUT){
  const m=talk(t),bl=(f%97<3)?0.1:1;
  let s=`<g fill="none">${PAUTA}</g><rect x="-20" y="1150" width="760" height="200" fill="url(#floor)" opacity=".85" stroke="none"/><path d="M-20 1150 H740" stroke-width="4"/>`;
  s+=G(pop(t,OUT+0.15),360,210,`<circle cx="360" cy="200" r="120" fill="${PUR}"/><rect x="334" y="118" width="52" height="100" rx="26" fill="#fff"/><path d="M344 150 h18 M344 170 h18 M344 190 h18" stroke-width="3"/><path d="M312 188 q0 62 48 62 q48 0 48 -62 M360 250 v34 M330 288 h60" stroke="#fff" stroke-width="10"/>`);
  s+=G(pop(t,OUT+0.35),360,400,`<path d="M130 372 q230 -30 460 -4 l6 58 q-236 -24 -468 6 z" fill="#c9a8f0" stroke="none" opacity=".85"/>`+T(360,418,78,INK,'RABISCAST'));
  s+=`<g transform="translate(-90,330) scale(.85)">${linkon({mouth:m,eyeL:bl,eyeR:bl,legs:true,bob:Math.sin(t*6)*2,tilt:Math.sin(t*2)*2,hr:[545+Math.sin(t*10)*20,650],hl:[240,860]})}</g>`;
  s+=G(pop(t,OUT+0.1),540,600,`<rect x="425" y="564" width="230" height="64" rx="12" fill="${RED}" stroke-width="4"/>`+T(540,610,38,'#fff','CURTA!'),-4);
  const bt=1+0.12*Math.sin(t*9);s+=G(pop(t,OUT+0.8)*bt,540,740,`<path d="M540 790 C440 720 470 650 515 662 C530 666 538 676 540 684 C542 676 550 666 565 662 C610 650 640 720 540 790 z" fill="${RED}" stroke-width="6"/>`);
  const tg=(t0,y,txt,col,r)=>G(pop(t,t0),540,y,`<rect x="405" y="${y-34}" width="270" height="52" rx="8" fill="${col}" stroke-width="4"/>`+T(540,y+4,28,INK,txt),r);
  return s+tg(OUT+2.6,900,'ENTREVISTAS',GRN,-3)+tg(OUT+3.45,972,'FILMES','#ffe27a',2)+tg(OUT+4.35,1044,'POLÊMICA','#ffc9c2',-2);
}
