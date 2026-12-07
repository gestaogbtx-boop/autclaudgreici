// Os 5 que estão em tudo — ranking 5 a 1, Linkon no banco
const fy=H=>H-14;
CH.ritchson=t=>mini({suit:'#4f5a3a',limb:'#3f4a2e',boot:'#2a2a2a',hair:hairTop('#6b4a2e'),face:`<path d="M-14 -55 q14 8 28 0" stroke="#8a6a50" stroke-width="3"/>`,mouth:'M-6 -56 h12',chest:`<path d="M-17 -40 l17 14 l17 -14" stroke="#cfd3b8" stroke-width="4"/>`},t);
CH.statham=t=>mini({suit:'#1f1f26',limb:'#1f1f26',boot:INK,hair:'',face:`<path d="M-16 -56 q16 10 32 0 M-12 -52 q12 6 24 0" stroke="#7a6a5a" stroke-width="3"/>`,mouth:'M-7 -56 q7 -3 14 0',chest:`<path d="M-17 -40 l17 14 l17 -14" stroke="#fff" stroke-width="4"/>`},t);
CH.pugh=t=>mini({suit:'#a8333a',limb:'#a8333a',boot:'#5a1f24',backHead:`<path d="M-33 -82 q0 -28 33 -28 q33 0 33 28 v22 h-66 z" fill="#e8c872"/>`,hair:`<path d="M-27 -80 q0 -26 27 -26 q27 0 27 26 q-27 -14 -54 0 z" fill="#e8c872"/>`,mouth:'M-6 -57 q6 5 12 0',chest:`<path d="M-17 -26 h34" stroke="#fff" stroke-width="3"/>`},t);
CH.zendaya=t=>mini({suit:'#7b3fc4',limb:'#7b3fc4',boot:'#3a1f66',backHead:`<circle cx="-24" cy="-92" r="16" fill="#3a2a1e"/><circle cx="24" cy="-92" r="16" fill="#3a2a1e"/><circle cx="0" cy="-104" r="20" fill="#3a2a1e"/><circle cx="-32" cy="-72" r="13" fill="#3a2a1e"/><circle cx="32" cy="-72" r="13" fill="#3a2a1e"/>`,hair:`<path d="M-27 -80 q0 -22 27 -22 q27 0 27 22 q-27 -12 -54 0 z" fill="#3a2a1e"/>`,mouth:'M-6 -57 q6 6 12 0',chest:`<path d="M-17 -22 h34" stroke="#e9b23c" stroke-width="4"/>`},t);
CH.pascal=t=>mini({suit:'#7a5a3a',limb:'#6a4a2e',boot:'#2a1f14',hair:hairTop('#2a1f14'),face:`<path d="M-22 -62 q22 36 44 0 q-22 8 -44 0z" fill="#2a1f14"/>`,mouth:'M-5 -54 q5 3 10 0',chest:`<path d="M-17 -40 l17 14 l17 -14" stroke="#c9b27a" stroke-width="4"/>`},t);
const coroa=(x,y,s)=>`<g transform="translate(${x} ${y}) scale(${s})" stroke-width="${4/s}"><path d="M-40 0 l-6 -50 l24 24 l22 -40 l22 40 l24 -24 l-6 50z" fill="${GOLD}"/></g>`;
const calend=(x,y,s,t,t0,txt)=>G(P(t,t0),x,y,`<g transform="translate(${x} ${y}) scale(${s})" stroke-width="${4/s}"><rect x="-60" y="-60" width="120" height="120" rx="8" fill="#fff"/><rect x="-60" y="-60" width="120" height="34" rx="8" fill="${RED}"/><path d="M-30 -72 v22 M30 -72 v22"/><text y="28" font-size="36" fill="${INK}" stroke="none" text-anchor="middle" font-weight="bold">${txt}</text></g>`);
const interro=(x,y,s,t)=>`<text x="${x}" y="${y+Math.sin(t*4)*4}" font-size="${120*s}" fill="${RED}" stroke="${INK}" stroke-width="4" text-anchor="middle" font-weight="bold">?</text>`;
const clap=(x,y,s,t)=>`<g transform="translate(${x} ${y}) scale(${s})" stroke-width="${4/s}"><rect x="-60" y="-30" width="120" height="76" fill="#2b2b33"/><g transform="rotate(${-8-Math.abs(Math.sin(t*6))*14} -60 -30)"><rect x="-60" y="-56" width="120" height="26" fill="#fff"/>${[...Array(5)].map((_,i)=>`<path d="M${-60+i*24} -56 l14 0 l-12 26 l-14 0 z" fill="#2b2b33" stroke="none"/>`).join('')}</g></g>`;
const trofeu=(x,y,s,t)=>`<g transform="translate(${x} ${y+Math.sin(t*4)*2}) scale(${s})" stroke-width="${4/s}"><path d="M-30 -80 h60 q0 50 -30 56 q-30 -6 -30 -56 z" fill="${GOLD}"/><path d="M-30 -70 q-26 0 -22 24 q4 12 24 10 M30 -70 q26 0 22 24 q-4 12 -24 10"/><rect x="-6" y="-24" width="12" height="24" fill="${GOLD}"/><rect x="-26" y="0" width="52" height="14" rx="3" fill="#8a5a2a"/></g>`;
const numero=(t,t0,n,x,y,sz)=>G(P(t,t0),x,y,`<text x="${x}" y="${y}" font-size="${sz}" fill="#fff6dc" stroke="${INK}" stroke-width="8" paint-order="stroke" text-anchor="middle" font-weight="bold">${n}</text>`);
const lupa=(x,y,s,t)=>`<g transform="translate(${x+Math.sin(t*3)*8} ${y}) scale(${s})" stroke-width="${4/s}"><circle r="40" fill="#cfe9f5" opacity=".7"/><path d="M28 28 L62 62" stroke-width="${12/s}"/></g>`;
const soco=(x,y,s,t)=>`<g transform="translate(${x+Math.sin(t*14)*6} ${y}) scale(${s})" stroke-width="${4/s}"><circle r="30" fill="#e0a87a"/><path d="M-30 -10 h-30 M-30 10 h-30" /><path d="M-10 -14 v28 M6 -14 v28" stroke-width="${3/s}"/></g>`;
CH.grogu=t=>mini({suit:'#b8946a',limb:'#b8946a',boot:'#8a6a45',skin:'#9fcf8a',glove:'#9fcf8a',backHead:`<path d="M-24 -78 q-44 -6 -52 -34 q34 -2 54 14z M24 -78 q44 -6 52 -34 q-34 -2 -54 14z" fill="#9fcf8a"/>`,hair:`<path d="M-4 -98 q4 -8 8 0" stroke="#7aa86a" stroke-width="3"/>`,mouth:'M-5 -57 q5 5 10 0'},t);
window.EPD={title:'OS 5 QUE ESTÃO EM TUDO',OUT:107.8,introEnd:2.5,segs:[
 {a:0,b:2.7,mode:'walk',layout:'L1',panels:[{bg:['dots','#ffe27a'],draw:()=>''}]},
 {a:2.7,b:9.2,mode:'walk',layout:'L2',panels:[
   {bg:['dots','#cfe6f2'],t0:2.8,draw:(t,t0,W,H)=>CAP(t,3.8,'VOCÊ JÁ ABRIU UM FILME NOVO',14,12,340,'#fff6b8')+K('zendaya',W*0.3,fy(H),1.5,t,5.3)+K('pascal',W*0.7,fy(H),1.5,t,5.6)+CAP(t,6.5,'E PENSOU...',W*0.35,H*0.28,W*0.5)},
   {bg:['speed','#d9c7f2'],t0:7.3,draw:(t,t0,W,H)=>lupa(W*0.4,H*0.55,2.0,t)+BOX(t,7.76,'ESSE ROSTO',W*0.55,H*0.2,34,YEL,INK,-3)+BOX(t,8.46,'DE NOVO?',W*0.6,H*0.8,44,RED,'#fff',3)}]},
 {a:9.2,b:17.2,mode:'walk',layout:'L2',panels:[
   {bg:['checks','#ffe27a'],t0:9.3,draw:(t,t0,W,H)=>CAP(t,9.64,'POIS É. EU FUI CONTAR',14,12,330)+BOX(t,11.5,'A LISTA TEM',W*0.5,H*0.45,32,'#fff',INK,-3)+BOX(t,12.2,'NOME E SOBRENOME',W*0.5,H*0.75,26,YEL,INK,3)},
   {bg:['sun','#fff6b8'],t0:13.3,draw:(t,t0,W,H)=>CAP(t,13.42,'OS CINCO QUERIDINHOS',14,12,330)+trofeu(W*0.3,H*0.88,1.2,t)+BOX(t,15.04,'DE HOLLYWOOD',W*0.66,H*0.4,28,RED,'#fff',-3)+CAP(t,15.84,'NOS ÚLTIMOS 2 ANOS',W*0.4,H*0.75,W*0.55,'#fff')}]},
 {a:17.2,b:26.7,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['sun','#d9c7f2'],t0:17.3,draw:(t,t0,W,H)=>numero(t,17.38,'5º',W*0.25,H*0.3,90)+K('ritchson',W*0.6,fy(H),1.5,t,18.0)+BOX(t,18.3,'ALAN RITCHSON',W*0.5,H*0.12,18,YEL,INK,-3)},
   {l:1,bg:['dots','#bfe8c9'],t0:20.1,draw:(t,t0,W,H)=>BOX(t,20.22,'2 LANÇAMENTOS',W*0.5,H*0.2,22,'#fff',INK,-3)+BOX(t,21.54,'REACHER',W*0.5,H*0.5,32,RED,'#fff',3)+CAP(t,22.0,'4ª TEMPORADA',10,H-60,W-20)+CAP(t,23.4,'PRIME VIDEO · AGOSTO',10,H-30,W-20,'#fff')},
   {l:2,bg:['night','#14141c'],t0:24.7,draw:(t,t0,W,H)=>BOX(t,24.86,'E AINDA FEZ',W*0.5,H*0.2,22,'#fff',INK,-3)+BOX(t,25.48,'WAR MACHINE',W*0.5,H*0.5,30,YEL,INK,3)+CAP(t,26.16,'NETFLIX',10,H-40,W-20,'#fff')}]},
 {a:26.7,b:31.2,mode:'walk',layout:'L2',panels:[
   {bg:['dots','#ffe0a8'],t0:26.8,draw:(t,t0,W,H)=>CAP(t,26.78,'PARECE POUCO...',14,12,300)+K('ritchson',W*0.5,fy(H),1.9,t,27.5)},
   {bg:['speed','#f6a39f'],t0:28.4,draw:(t,t0,W,H)=>CAP(t,28.44,'MAS É O CARA QUE FAZ',14,12,330)+BOX(t,29.36,'O ATOR DE AÇÃO',W*0.5,H*0.45,26,YEL,INK,-3)+BOX(t,30.06,'PARECER PEQUENO',W*0.5,H*0.75,26,RED,'#fff',3)}]},
 {a:31.2,b:38.3,mode:'walk',layout:'L4',panels:[
   {bg:['sun','#cfe6f2'],t0:31.3,draw:(t,t0,W,H)=>numero(t,31.38,'4º',W*0.25,H*0.35,70)+K('statham',W*0.65,fy(H),1.2,t,32.0)+BOX(t,32.32,'JASON STATHAM',W*0.5,H*0.1,14,YEL,INK,-3)},
   {bg:['dots','#ffe27a'],t0:33.4,draw:(t,t0,W,H)=>BOX(t,33.5,'3 FILMES',W*0.5,H*0.5,32,RED,'#fff',-3)},
   {bg:['checks','#bfe8c9'],t0:34.5,draw:(t,t0,W,H)=>BOX(t,34.62,'THE WORKING MAN',W*0.5,H*0.35,18,YEL,INK,-3)+BOX(t,35.54,'2025',W*0.5,H*0.7,30,'#fff',INK,3)},
   {bg:['speed','#d9c7f2'],t0:36.5,draw:(t,t0,W,H)=>BOX(t,36.66,'SHELTER',W*0.5,H*0.35,26,YEL,INK,-3)+BOX(t,37.38,'JAN 2026',W*0.5,H*0.7,22,'#fff',INK,3)}]},
 {a:38.3,b:44.4,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['sun','#ffe0a8'],t0:38.4,draw:(t,t0,W,H)=>BOX(t,39.16,'MUTINY',W*0.5,H*0.35,34,RED,'#fff',-3)+CAP(t,39.84,'NO FIM DO VERÃO',10,H-40,W-20)},
   {l:1,bg:['night','#31485a'],t0:40.7,draw:(t,t0,W,H)=>CAP(t,40.78,'JÁ TEM',10,10,W-20,'#fff6b8')+BOX(t,41.12,'BEEKEEPER 2',W*0.5,H*0.4,24,YEL,INK,-3)+calend(W*0.3,H*0.78,0.6,t,42.2,'JAN')+BOX(t,42.76,'2027',W*0.7,H*0.78,26,RED,'#fff',3)},
   {l:2,bg:['dots','#d5d9e0'],t0:44.5,draw:(t,t0,W,H)=>CAP(t,44.62,'TODOS TÊM UMA COISA',10,10,W-16)+BOX(t,45.32,'EM COMUM',W*0.5,H*0.6,30,YEL,INK,-3)}]},
 {a:44.4,b:48.0,mode:'walk',layout:'L2',panels:[
   {bg:['speed','#f6a39f'],t0:46.3,shake:1,draw:(t,t0,W,H)=>CAP(t,46.38,'ALGUÉM LEVANDO',14,12,300)+soco(W*0.3,H*0.62,1.6,t)+SFX(t,47.22,'SOCO!',W*0.65,H*0.55,60,-6,RED,W-30)},
   {bg:['dots','#ffe27a'],t0:47.2,draw:(t,t0,W,H)=>K('statham',W*0.5,fy(H),1.9,t,47.4)}]},
 {a:48.0,b:54.1,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['sun','#ffc9c2'],t0:48.1,draw:(t,t0,W,H)=>numero(t,48.2,'3º',W*0.25,H*0.35,70)+K('pugh',W*0.65,fy(H),1.3,t,48.8)+BOX(t,48.98,'FLORENCE PUGH',W*0.5,H*0.1,14,YEL,INK,-3)},
   {l:1,bg:['dots','#cfe6f2'],t0:50.0,draw:(t,t0,W,H)=>BOX(t,50.16,'4 LANÇAMENTOS',W*0.5,H*0.25,22,'#fff',INK,-3)+BOX(t,51.64,'THUNDERBOLTS',W*0.5,H*0.6,22,RED,'#fff',3)},
   {l:2,bg:['night','#14141c'],t0:52.3,draw:(t,t0,W,H)=>CAP(t,52.36,'MINISSÉRIE',10,10,W-20,'#fff6b8')+BOX(t,52.88,'EAST OF EDEN',W*0.5,H*0.45,22,YEL,INK,-3)+CAP(t,53.66,'NETFLIX',10,H-40,W-20,'#fff')}]},
 {a:54.1,b:62.8,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['speed','#ffe0a8'],t0:54.2,draw:(t,t0,W,H)=>BOX(t,54.2,'DUNA: PARTE 3',W*0.5,H*0.2,22,YEL,INK,-3)+K('pugh',W*0.5,fy(H),1.3,t,55.0)+CAP(t,56.08,'PRINCESA IRULAN',10,H-40,W-16)},
   {l:1,bg:['dots','#d9c7f2'],t0:57.2,draw:(t,t0,W,H)=>BOX(t,57.28,'VINGADORES: DOOMSDAY',W*0.5,H*0.2,20,RED,'#fff',-3)+K('pugh',W*0.5,fy(H),1.3,t,58.64)+CAP(t,59.54,'DE NOVO COMO A YELENA',10,H-40,W-16)},
   {l:2,bg:['checks','#ffe27a'],t0:60.2,draw:(t,t0,W,H)=>CAP(t,60.26,'DUAS ESTREIAS',10,10,W-16)+calend(W*0.5,H*0.6,0.8,t,61.3,'MÊS')+CAP(t,61.62,'NO MESMO MÊS',10,H-40,W-16)}]},
 {a:62.8,b:67.9,mode:'walk',layout:'L2',panels:[
   {bg:['sun','#d9c7f2'],t0:62.9,draw:(t,t0,W,H)=>numero(t,62.98,'2º',W*0.25,H*0.4,90)+K('zendaya',W*0.68,fy(H),1.6,t,63.7)+BOX(t,63.74,'ZENDAYA',W*0.65,H*0.12,22,YEL,INK,-3)},
   {bg:['dots','#ffe27a'],t0:64.6,draw:(t,t0,W,H)=>BOX(t,64.96,'5 LANÇAMENTOS',W*0.5,H*0.35,28,RED,'#fff',-3)+BOX(t,65.84,'TODOS EM 2026',W*0.5,H*0.7,28,'#fff',INK,3)}]},
 {a:67.9,b:74.4,mode:'walk',layout:'L4',panels:[
   {bg:['night','#31485a'],t0:68.0,draw:(t,t0,W,H)=>CAP(t,68.0,'O DRAMA',10,10,W-16,'#fff6b8')+BOX(t,68.64,'EUFORIA',W*0.5,H*0.5,24,YEL,INK,-3)+CAP(t,69.04,'3ª TEMPORADA',10,H-36,W-16,'#fff')},
   {bg:['sun','#ffe0a8'],t0:70.4,draw:(t,t0,W,H)=>BOX(t,70.52,'A ODISSEIA',W*0.5,H*0.5,26,RED,'#fff',-3)},
   {bg:['speed','#f6a39f'],t0:71.3,draw:(t,t0,W,H)=>BOX(t,71.66,'HOMEM-ARANHA',W*0.5,H*0.35,20,RED,'#fff',-3)+BOX(t,72.22,'UM NOVO DIA',W*0.5,H*0.7,20,'#fff',INK,3)},
   {bg:['dots','#ffe27a'],t0:73.0,draw:(t,t0,W,H)=>BOX(t,73.1,'DUNA',W*0.5,H*0.35,26,YEL,INK,-3)+BOX(t,73.5,'PARTE 3',W*0.5,H*0.7,22,'#fff',INK,3)}]},
 {a:74.4,b:83.0,mode:'walk',layout:'L2',panels:[
   {bg:['sun','#fff6b8'],t0:74.5,draw:(t,t0,W,H)=>CAP(t,74.84,'DOIS DELES SÃO OS',14,12,320)+trofeu(W*0.3,H*0.88,1.3,t)+BOX(t,75.42,'MAIORES SUCESSOS',W*0.62,H*0.4,22,YEL,INK,-3)+BOX(t,76.56,'DE BILHETERIA',W*0.62,H*0.7,22,RED,'#fff',3)},
   {bg:['dots','#d9c7f2'],t0:77.7,draw:(t,t0,W,H)=>K('zendaya',W*0.3,fy(H),1.6,t,77.96)+CAP(t,79.1,'VAI DESAPARECER',W*0.45,H*0.2,W*0.52,YEL)+CAP(t,80.18,'POR UM TEMPO',W*0.45,H*0.45,W*0.52,'#fff')+BOX(t,82.0,'DEPOIS DE 5, EU ENTENDO',W*0.5,H*0.8,18,'#fff',INK,-3)}]},
 {a:83.0,b:86.6,mode:'walk',layout:'L2',panels:[
   {bg:['sun','#ffe27a'],t0:83.1,draw:(t,t0,W,H)=>numero(t,83.24,'1º',W*0.25,H*0.4,90)+K('pascal',W*0.68,fy(H),1.6,t,84.0)+BOX(t,84.44,'PEDRO PASCAL',W*0.62,H*0.12,18,YEL,INK,-3)},
   {bg:['speed','#f6a39f'],t0:85.2,draw:(t,t0,W,H)=>BOX(t,85.32,'6 LANÇAMENTOS',W*0.5,H*0.5,32,RED,'#fff',-3)}]},
 {a:86.6,b:95.3,mode:'walk',layout:'L4',panels:[
   {bg:['night','#14141c'],t0:86.7,draw:(t,t0,W,H)=>BOX(t,86.78,'THE LAST OF US',W*0.5,H*0.4,22,YEL,INK,-3)+CAP(t,87.7,'2ª TEMPORADA',10,H-36,W-16,'#fff')},
   {bg:['dots','#cfe6f2'],t0:88.9,draw:(t,t0,W,H)=>CAP(t,89.04,'O REED RICHARDS EM',10,10,W-16)+BOX(t,89.84,'QUARTETO FANTÁSTICO',W*0.5,H*0.6,18,RED,'#fff',-3)},
   {bg:['sun','#ffc9c2'],t0:91.1,draw:(t,t0,W,H)=>BOX(t,91.6,'AMORES MATERIALISTAS',W*0.5,H*0.3,16,YEL,INK,-3)+BOX(t,92.74,'EDDINGTON',W*0.5,H*0.7,24,'#fff',INK,3)},
   {bg:['speed','#bfe8c9'],t0:93.4,draw:(t,t0,W,H)=>K('grogu',W*0.3,fy(H),1.2,t,94.0)+BOX(t,93.5,'MANDALORIAN',W*0.6,H*0.3,18,YEL,INK,-3)+BOX(t,94.32,'E GROGU',W*0.6,H*0.6,22,'#fff',INK,3)}]},
 {a:95.3,b:101.4,mode:'walk',layout:'L2',panels:[
   {bg:['night','#31485a'],t0:95.0,draw:(t,t0,W,H)=>CAP(t,95.1,'EM DEZEMBRO',14,12,300,'#fff6b8')+BOX(t,96.18,'DE NOVO COMO REED',W*0.5,H*0.45,22,YEL,INK,-3)+BOX(t,97.38,'VINGADORES: DOOMSDAY',W*0.5,H*0.75,18,RED,'#fff',3)},
   {bg:['sun','#ffe27a'],t0:98.9,draw:(t,t0,W,H)=>CAP(t,99.24,'SÓ PARA QUANDO',14,12,300)+K('pascal',W*0.3,fy(H),1.5,t,99.0)+clap(W*0.72,H*0.6,0.9,t)+BOX(t,100.44,'A CÂMERA DESLIGA',W*0.55,H*0.3,20,'#fff',INK,-3)}]},
 {a:101.4,b:107.8,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['dots','#ffe27a'],t0:101.5,draw:(t,t0,W,H)=>BOX(t,101.74,'AGORA É',W*0.5,H*0.3,28,YEL,INK,-3)+BOX(t,102.2,'COM VOCÊ',W*0.5,H*0.65,34,RED,'#fff',3)},
   {l:1,bg:['speed','#d9c7f2'],t0:102.8,draw:(t,t0,W,H)=>CAP(t,103.06,'QUEM FICOU',10,10,W-16)+interro(W*0.5,H*0.8,1.2,t)+CAP(t,103.44,'DE FORA?',10,H-40,W-16)},
   {l:2,bg:['sun','#bfe8c9'],t0:104.7,draw:(t,t0,W,H)=>CAP(t,104.98,'DEIXA O NOME',10,10,W-16)+BOX(t,105.36,'NOS COMENTÁRIOS',W*0.5,H*0.5,22,GRN,INK,-3)+CAP(t,106.78,'SERÁ QUE CONCORDA?',10,H-40,W-16,'#fff')}]},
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
