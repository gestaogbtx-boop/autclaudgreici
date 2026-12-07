// Os 6 que estão em tudo — ranking 6 a 1, Linkon no banco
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
CH.anya=t=>mini({suit:'#2f6f5e',limb:'#2f6f5e',boot:'#16352d',backHead:`<path d="M-31 -82 q0 -28 31 -28 q31 0 31 28 v30 h-62 z" fill="#2a1c14"/>`,hair:`<path d="M-27 -80 q0 -24 27 -24 q27 0 27 24 q-27 -12 -54 0 z" fill="#2a1c14"/>`,mouth:'M-6 -57 q6 5 12 0',chest:`<path d="M-17 -26 h34" stroke="#fff6dc" stroke-width="3"/><rect x="-5" y="-34" width="10" height="10" fill="#fff6dc"/>`},t);
window.EPD={title:'OS 6 QUE ESTÃO EM TUDO',OUT:148.8,introEnd:2.5,segs:[
 {a:0,b:2.7,mode:'walk',layout:'L1',panels:[{bg:['dots','#ffe27a'],draw:()=>''}]},
 {a:2.7,b:9.6,mode:'walk',layout:'L2',panels:[
   {bg:['dots','#cfe6f2'],t0:2.8,draw:(t,t0,W,H)=>CAP(t,5.16,'VOCÊ JÁ ABRIU UM FILME NOVO',14,12,340,'#fff6b8')+K('zendaya',W*0.3,fy(H),1.5,t,5.5)+K('pascal',W*0.7,fy(H),1.5,t,5.8)+CAP(t,6.94,'E PENSOU...',W*0.35,H*0.28,W*0.5)},
   {bg:['speed','#d9c7f2'],t0:7.8,draw:(t,t0,W,H)=>lupa(W*0.4,H*0.55,2.0,t)+BOX(t,7.94,'ESSE ROSTO',W*0.55,H*0.2,34,YEL,INK,-3)+BOX(t,8.74,'DE NOVO?',W*0.6,H*0.8,44,RED,'#fff',3)}]},
 {a:9.6,b:19.4,mode:'walk',layout:'L2',panels:[
   {bg:['checks','#ffe27a'],t0:9.7,draw:(t,t0,W,H)=>CAP(t,9.76,'POIS É. EU FUI CONTAR',14,12,330)+BOX(t,12.14,'A LISTA TEM',W*0.5,H*0.45,32,'#fff',INK,-3)+BOX(t,12.68,'NOME E SOBRENOME',W*0.5,H*0.75,26,YEL,INK,3)},
   {bg:['sun','#fff6b8'],t0:14.3,draw:(t,t0,W,H)=>CAP(t,14.34,'OS SEIS QUERIDINHOS',14,12,330)+trofeu(W*0.3,H*0.88,1.2,t)+BOX(t,15.8,'DE HOLLYWOOD',W*0.66,H*0.4,28,RED,'#fff',-3)+CAP(t,16.36,'ENTRE 2025 E 2026',W*0.4,H*0.75,W*0.55,'#fff')}]},
 {a:19.4,b:28.4,mode:'walk',layout:'L4',panels:[
   {bg:['sun','#cfe6f2'],t0:19.5,draw:(t,t0,W,H)=>numero(t,19.5,'6º',W*0.25,H*0.35,70)+K('statham',W*0.65,fy(H),1.2,t,20.2)+BOX(t,20.6,'JASON STATHAM',W*0.5,H*0.1,14,YEL,INK,-3)},
   {bg:['dots','#ffe27a'],t0:21.9,draw:(t,t0,W,H)=>BOX(t,22.06,'4 FILMES',W*0.5,H*0.5,32,RED,'#fff',-3)},
   {bg:['checks','#bfe8c9'],t0:23.1,draw:(t,t0,W,H)=>BOX(t,23.26,'RESGATE IMPLACÁVEL',W*0.5,H*0.35,15,YEL,INK,-3)+BOX(t,24.3,'2025',W*0.5,H*0.7,30,'#fff',INK,3)},
   {bg:['speed','#d9c7f2'],t0:25.7,draw:(t,t0,W,H)=>BOX(t,25.82,'MISSÃO REFÚGIO',W*0.5,H*0.35,18,YEL,INK,-3)+BOX(t,26.7,'JAN 2026',W*0.5,H*0.7,22,'#fff',INK,3)}]},
 {a:28.4,b:36.4,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['sun','#ffe0a8'],t0:28.5,draw:(t,t0,W,H)=>BOX(t,28.82,'CÓDIGO: VINGANÇA',W*0.5,H*0.35,16,RED,'#fff',-3)+CAP(t,30.02,'NO FIM DO VERÃO',10,H-40,W-20)},
   {l:1,bg:['night','#31485a'],t0:31.0,draw:(t,t0,W,H)=>CAP(t,31.06,'JÁ TEM',10,10,W-20,'#fff6b8')+BOX(t,31.38,'BEEKEEPER',W*0.5,H*0.4,24,YEL,INK,-3)+calend(W*0.3,H*0.78,0.6,t,32.2,'JAN')+BOX(t,32.62,'2027',W*0.7,H*0.78,26,RED,'#fff',3)},
   {l:2,bg:['dots','#d5d9e0'],t0:34.2,draw:(t,t0,W,H)=>CAP(t,34.36,'TODOS TÊM UMA COISA',10,10,W-16)+BOX(t,35.48,'EM COMUM',W*0.5,H*0.6,30,YEL,INK,-3)}]},
 {a:36.4,b:38.3,mode:'walk',layout:'L2',panels:[
   {bg:['speed','#f6a39f'],t0:36.5,shake:1,draw:(t,t0,W,H)=>CAP(t,36.6,'ALGUÉM LEVANDO',14,12,300)+soco(W*0.3,H*0.62,1.6,t)+SFX(t,37.62,'SOCO!',W*0.65,H*0.55,60,-6,RED,W-30)},
   {bg:['dots','#ffe27a'],t0:37.6,draw:(t,t0,W,H)=>K('statham',W*0.5,fy(H),1.9,t,37.7)}]},
 {a:38.3,b:44.4,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['sun','#ffc9c2'],t0:38.4,draw:(t,t0,W,H)=>numero(t,38.5,'5º',W*0.25,H*0.35,70)+K('pugh',W*0.65,fy(H),1.3,t,39.2)+BOX(t,39.44,'FLORENCE PUGH',W*0.5,H*0.1,14,YEL,INK,-3)},
   {l:1,bg:['dots','#cfe6f2'],t0:40.5,draw:(t,t0,W,H)=>BOX(t,40.64,'4 LANÇAMENTOS',W*0.5,H*0.25,22,'#fff',INK,-3)+BOX(t,42.08,'THUNDERBOLTS*',W*0.5,H*0.6,18,RED,'#fff',3)},
   {l:2,bg:['night','#14141c'],t0:42.7,draw:(t,t0,W,H)=>CAP(t,42.94,'MINISSÉRIE',10,10,W-20,'#fff6b8')+BOX(t,43.4,'A LESTE DO ÉDEN',W*0.5,H*0.5,18,YEL,INK,-3)}]},
 {a:44.4,b:55.5,mode:'walk',layout:'L4',panels:[
   {bg:['speed','#ffe0a8'],t0:44.5,draw:(t,t0,W,H)=>BOX(t,44.66,'DUNA: PARTE 3',W*0.5,H*0.2,20,YEL,INK,-3)+K('pugh',W*0.5,fy(H),1.2,t,45.2)+CAP(t,46.08,'PRINCESA IRULAN',10,H-40,W-16)},
   {bg:['dots','#d9c7f2'],t0:46.7,draw:(t,t0,W,H)=>BOX(t,47.3,'VINGADORES: DOUTOR DESTINO',W*0.5,H*0.2,13,RED,'#fff',-3)+K('pugh',W*0.5,fy(H),1.2,t,48.4)+CAP(t,49.0,'DE NOVO COMO A YELENA',10,H-40,W-16)},
   {bg:['checks','#ffe27a'],t0:50.4,draw:(t,t0,W,H)=>CAP(t,50.58,'DUAS ESTREIAS',10,10,W-16)+calend(W*0.5,H*0.6,0.8,t,51.7,'DEZ')},
   {bg:['sun','#bfe8c9'],t0:52.8,draw:(t,t0,W,H)=>CAP(t,52.9,'NOS CINEMAS',10,10,W-16)+BOX(t,53.22,'DEZEMBRO',W*0.5,H*0.5,26,RED,'#fff',-3)+BOX(t,54.04,'DE 2026',W*0.5,H*0.8,24,'#fff',INK,3)}]},
 {a:55.5,b:63.6,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['sun','#bfe8c9'],t0:55.6,draw:(t,t0,W,H)=>numero(t,55.8,'4º',W*0.25,H*0.35,70)+K('anya',W*0.65,fy(H),1.3,t,56.4)+BOX(t,56.66,'ANYA TAYLOR-JOY',W*0.5,H*0.1,11,YEL,INK,-3)},
   {l:1,bg:['dots','#f2d6ff'],t0:57.8,draw:(t,t0,W,H)=>CAP(t,57.98,'A BETH HARMON DE',10,10,W-16)+BOX(t,58.84,'O GAMBITO DA RAINHA',W*0.5,H*0.6,16,RED,'#fff',-3)},
   {l:2,bg:['night','#31485a'],t0:59.9,draw:(t,t0,W,H)=>BOX(t,60.0,'5 LANÇAMENTOS',W*0.5,H*0.3,22,'#fff',INK,-3)+CAP(t,61.0,'ENTRE 2025 E 2026',10,H-40,W-16,'#fff')}]},
 {a:63.6,b:69.6,mode:'walk',layout:'L4',panels:[
   {bg:['night','#14141c'],t0:63.7,draw:(t,t0,W,H)=>CAP(t,63.86,'MINISSÉRIE',10,10,W-16,'#fff6b8')+BOX(t,64.26,'LUCKY',W*0.5,H*0.5,28,YEL,INK,-3)},
   {bg:['sun','#ffe0a8'],t0:65.0,draw:(t,t0,W,H)=>BOX(t,65.58,'ENTRE MONTANHAS',W*0.5,H*0.5,18,RED,'#fff',-3)},
   {bg:['speed','#f6a39f'],t0:66.5,draw:(t,t0,W,H)=>BOX(t,66.64,'SUPER MARIO GALAXY',W*0.5,H*0.35,14,YEL,INK,-3)+BOX(t,67.9,'O FILME',W*0.5,H*0.7,22,'#fff',INK,3)},
   {bg:['dots','#d9c7f2'],t0:68.4,draw:(t,t0,W,H)=>BOX(t,68.52,'SACRIFÍCIO',W*0.5,H*0.5,22,RED,'#fff',3)}]},
 {a:69.6,b:74.7,mode:'walk',layout:'L2',panels:[
   {bg:['checks','#ffe27a'],t0:69.7,draw:(t,t0,W,H)=>CAP(t,69.66,'E AINDA TEM A',14,12,300)+CAP(t,70.3,'ESTREIA NOS CINEMAS',W*0.4,H*0.35,W*0.55,'#fff6b8')+calend(W*0.5,H*0.7,0.7,t,71.3,'DEZ')},
   {bg:['dots','#cfe6f2'],t0:72.9,draw:(t,t0,W,H)=>BOX(t,73.12,'DUNA',W*0.5,H*0.35,26,YEL,INK,-3)+BOX(t,73.9,'PARTE 3',W*0.5,H*0.7,22,'#fff',INK,3)}]},
 {a:74.7,b:78.2,mode:'walk',layout:'L2',panels:[
   {bg:['sun','#d9c7f2'],t0:74.8,draw:(t,t0,W,H)=>numero(t,75.0,'3º',W*0.25,H*0.4,90)+K('zendaya',W*0.68,fy(H),1.6,t,75.7)+BOX(t,76.06,'ZENDAYA',W*0.65,H*0.12,22,YEL,INK,-3)},
   {bg:['dots','#ffe27a'],t0:77.0,draw:(t,t0,W,H)=>BOX(t,77.06,'5 LANÇAMENTOS',W*0.5,H*0.5,28,RED,'#fff',-3)}]},
 {a:78.2,b:84.0,mode:'walk',layout:'L4',panels:[
   {bg:['night','#31485a'],t0:78.3,draw:(t,t0,W,H)=>CAP(t,78.52,'A SÉRIE',10,10,W-16,'#fff6b8')+BOX(t,78.74,'EUFORIA',W*0.5,H*0.5,24,YEL,INK,-3)},
   {bg:['sun','#ffe0a8'],t0:80.3,draw:(t,t0,W,H)=>BOX(t,80.46,'O DRAMA',W*0.5,H*0.5,26,RED,'#fff',-3)},
   {bg:['dots','#ffc9c2'],t0:80.7,draw:(t,t0,W,H)=>BOX(t,80.8,'A ODISSEIA',W*0.5,H*0.5,24,YEL,INK,3)},
   {bg:['speed','#f6a39f'],t0:82.1,draw:(t,t0,W,H)=>BOX(t,82.2,'HOMEM-ARANHA',W*0.5,H*0.35,18,RED,'#fff',-3)+BOX(t,83.08,'UM NOVO DIA',W*0.5,H*0.7,20,'#fff',INK,3)}]},
 {a:84.0,b:88.3,mode:'walk',layout:'L2',panels:[
   {bg:['checks','#ffe27a'],t0:84.05,draw:(t,t0,W,H)=>CAP(t,84.12,'E AINDA TEM A',14,12,300)+BOX(t,84.68,'GRANDE ESTREIA',W*0.5,H*0.45,20,YEL,INK,-3)+BOX(t,85.6,'DE DEZEMBRO',W*0.5,H*0.75,22,RED,'#fff',3)},
   {bg:['dots','#cfe6f2'],t0:86.6,draw:(t,t0,W,H)=>BOX(t,86.84,'DUNA',W*0.5,H*0.35,26,YEL,INK,-3)+BOX(t,87.4,'PARTE 3',W*0.5,H*0.7,22,'#fff',INK,3)}]},
 {a:88.3,b:97.0,mode:'walk',layout:'L2',panels:[
   {bg:['sun','#fff6b8'],t0:88.4,draw:(t,t0,W,H)=>CAP(t,88.44,'DOIS DESSES FILMES SÃO OS',14,12,320)+trofeu(W*0.3,H*0.88,1.3,t)+BOX(t,89.58,'MAIORES SUCESSOS',W*0.62,H*0.4,22,YEL,INK,-3)+BOX(t,90.64,'DE BILHETERIA',W*0.62,H*0.7,22,RED,'#fff',3)},
   {bg:['dots','#d9c7f2'],t0:91.6,draw:(t,t0,W,H)=>K('zendaya',W*0.3,fy(H),1.6,t,91.9)+CAP(t,92.0,'VAI DESAPARECER',W*0.45,H*0.2,W*0.52,YEL)+CAP(t,93.9,'POR UM TEMPO',W*0.45,H*0.45,W*0.52,'#fff')+BOX(t,95.18,'DEPOIS DE 5, EU ENTENDO',W*0.5,H*0.8,18,'#fff',INK,-3)}]},
 {a:97.0,b:102.5,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['sun','#d9c7f2'],t0:97.1,draw:(t,t0,W,H)=>numero(t,97.3,'2º',W*0.25,H*0.3,90)+K('ritchson',W*0.6,fy(H),1.5,t,98.0)+BOX(t,98.3,'ALAN RITCHSON',W*0.5,H*0.12,18,YEL,INK,-3)},
   {l:1,bg:['dots','#bfe8c9'],t0:99.9,draw:(t,t0,W,H)=>BOX(t,100.24,'7 LANÇAMENTOS',W*0.5,H*0.4,22,RED,'#fff',-3)},
   {l:2,bg:['night','#14141c'],t0:101.5,draw:(t,t0,W,H)=>CAP(t,101.72,'A SÉRIE',10,10,W-20,'#fff6b8')+BOX(t,101.92,'REACHER',W*0.5,H*0.5,30,YEL,INK,3)}]},
 {a:102.5,b:107.8,mode:'walk',layout:'L4',panels:[
   {bg:['dots','#ffe0a8'],t0:102.6,draw:(t,t0,W,H)=>CAP(t,102.72,'A DERIVADA',10,10,W-16)+BOX(t,103.14,'NEAGLEY',W*0.5,H*0.5,28,RED,'#fff',-3)},
   {bg:['speed','#f6a39f'],t0:104.4,draw:(t,t0,W,H)=>BOX(t,104.54,'TRÊS HORAS PARA VIVER',W*0.5,H*0.5,13,YEL,INK,3)},
   {bg:['checks','#cfe6f2'],t0:105.9,draw:(t,t0,W,H)=>BOX(t,106.04,'MOTOR CITY',W*0.5,H*0.5,22,RED,'#fff',-3)},
   {bg:['night','#31485a'],t0:107.0,draw:(t,t0,W,H)=>BOX(t,107.1,'MÁQUINA DE GUERRA',W*0.5,H*0.5,16,YEL,INK,3)}]},
 {a:107.8,b:111.2,mode:'walk',layout:'L2',panels:[
   {bg:['sun','#ffe27a'],t0:107.9,draw:(t,t0,W,H)=>BOX(t,108.14,'MISSÃO RESGATE DE NATAL',W*0.5,H*0.5,13,RED,'#fff',-3)},
   {bg:['dots','#d9c7f2'],t0:109.7,draw:(t,t0,W,H)=>BOX(t,109.78,'UM DIA FORA DE CONTROLE',W*0.5,H*0.5,13,YEL,INK,3)}]},
 {a:111.2,b:116.1,mode:'walk',layout:'L2',panels:[
   {bg:['night','#31485a'],t0:111.3,draw:(t,t0,W,H)=>CAP(t,111.32,'PARECE QUE ESSE CARA',14,12,330,'#fff6b8')+K('ritchson',W*0.5,fy(H),1.6,t,111.8)+BOX(t,112.36,'NÃO DORME',W*0.55,H*0.3,26,RED,'#fff',-3)},
   {bg:['speed','#f6a39f'],t0:113.0,draw:(t,t0,W,H)=>CAP(t,113.24,'O ATOR DE AÇÃO',14,12,300)+BOX(t,114.06,'QUE FAZ OS OUTROS',W*0.5,H*0.45,20,YEL,INK,-3)+BOX(t,114.68,'PARECEREM PEQUENOS',W*0.5,H*0.75,16,RED,'#fff',3)}]},
 {a:116.1,b:120.9,mode:'walk',layout:'L2',panels:[
   {bg:['sun','#ffe27a'],t0:116.2,draw:(t,t0,W,H)=>numero(t,116.5,'1º',W*0.25,H*0.4,90)+K('pascal',W*0.68,fy(H),1.6,t,118.0)+BOX(t,118.64,'PEDRO PASCAL',W*0.62,H*0.12,18,YEL,INK,-3)},
   {bg:['speed','#f6a39f'],t0:119.8,draw:(t,t0,W,H)=>BOX(t,120.0,'7 LANÇAMENTOS',W*0.5,H*0.5,32,RED,'#fff',-3)}]},
 {a:120.9,b:129.4,mode:'walk',layout:'L4',panels:[
   {bg:['night','#14141c'],t0:121.0,draw:(t,t0,W,H)=>BOX(t,121.32,'THE LAST OF US',W*0.5,H*0.4,22,YEL,INK,-3)},
   {bg:['speed','#bfe8c9'],t0:122.5,draw:(t,t0,W,H)=>K('grogu',W*0.3,fy(H),1.2,t,123.3)+CAP(t,122.7,'STAR WARS',10,10,W-16,'#fff6b8')+BOX(t,123.28,'O MANDALORIANO',W*0.6,H*0.35,13,YEL,INK,-3)+BOX(t,124.18,'E GROGU',W*0.6,H*0.6,22,'#fff',INK,3)},
   {bg:['dots','#cfe6f2'],t0:124.7,draw:(t,t0,W,H)=>BOX(t,124.82,'QUARTETO FANTÁSTICO',W*0.5,H*0.35,14,RED,'#fff',-3)+BOX(t,126.0,'PRIMEIROS PASSOS',W*0.5,H*0.7,14,'#fff',INK,3)},
   {bg:['sun','#ffc9c2'],t0:127.1,draw:(t,t0,W,H)=>BOX(t,127.2,'AMORES MATERIALISTAS',W*0.5,H*0.3,13,YEL,INK,-3)+BOX(t,128.66,'EDDINGTON',W*0.5,H*0.7,22,'#fff',INK,3)}]},
 {a:129.4,b:139.4,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['night','#31485a'],t0:129.5,draw:(t,t0,W,H)=>CAP(t,129.52,'E AINDA TEM',14,12,300,'#fff6b8')+BOX(t,130.42,'DUAS GRANDES ESTREIAS',W*0.5,H*0.4,14,YEL,INK,-3)+calend(W*0.5,H*0.75,0.7,t,132.14,'DEZ')},
   {l:1,bg:['dots','#d9c7f2'],t0:134.0,draw:(t,t0,W,H)=>BOX(t,134.2,'BEHEMOTH',W*0.5,H*0.35,26,RED,'#fff',-3)+CAP(t,135.04,'UMA VIDA COMPOSTA EM PEÇAS',10,H-40,W-16)},
   {l:2,bg:['speed','#ffe0a8'],t0:136.7,draw:(t,t0,W,H)=>BOX(t,136.88,'VINGADORES: DOUTOR DESTINO',W*0.5,H*0.4,13,YEL,INK,-3)}]},
 {a:139.4,b:142.2,mode:'walk',layout:'L2',panels:[
   {bg:['sun','#ffe27a'],t0:139.5,draw:(t,t0,W,H)=>CAP(t,139.54,'ESSE CARA SÓ PARA',14,12,300)+K('pascal',W*0.5,fy(H),1.6,t,139.9)},
   {bg:['dots','#d9c7f2'],t0:141.0,draw:(t,t0,W,H)=>clap(W*0.5,H*0.35,0.9,t)+BOX(t,141.26,'A CÂMERA DESLIGA',W*0.55,H*0.75,20,'#fff',INK,-3)}]},
 {a:142.2,b:148.8,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['dots','#ffe27a'],t0:142.3,draw:(t,t0,W,H)=>BOX(t,142.38,'AGORA É',W*0.5,H*0.3,28,YEL,INK,-3)+BOX(t,142.9,'COM VOCÊ',W*0.5,H*0.65,34,RED,'#fff',3)},
   {l:1,bg:['speed','#d9c7f2'],t0:143.6,draw:(t,t0,W,H)=>CAP(t,143.68,'QUEM FICOU',10,10,W-16)+interro(W*0.5,H*0.8,1.2,t)+CAP(t,144.22,'DE FORA?',10,H-40,W-16)},
   {l:2,bg:['sun','#bfe8c9'],t0:145.4,draw:(t,t0,W,H)=>CAP(t,145.54,'DEIXA O NOME',10,10,W-16)+BOX(t,145.92,'NOS COMENTÁRIOS',W*0.5,H*0.5,22,GRN,INK,-3)+CAP(t,147.7,'SERÁ QUE CONCORDA?',10,H-40,W-16)}]},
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
