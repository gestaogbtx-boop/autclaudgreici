// Resumão: The Mandalorian — Linkon sentado no banco, quadros passando em cima
const fy=H=>H-14;

const helm=(c,v='#15151b')=>`<path d="M-31 -70 a31 33 0 0 1 62 0 v22 q0 12 -12 12 h-38 q-12 0 -12 -12z" fill="${c}"/><path d="M-22 -80 h44 v11 h-15 v23 h-14 v-23 h-15z" fill="${v}"/>`;
CH.din=t=>mini({suit:'#8d97a1',limb:'#56616c',boot:'#56616c',glove:'#56616c',noface:true,back:`<path d="M-18 -46 q-14 28 -8 46 h52 q6 -18 -8 -46z" fill="#8a6a45"/>`,chest:`<path d="M-17 -40 h34 M0 -40 v-6" stroke="#56616c" stroke-width="4"/>`,face:helm('#bcc4cc')},t);
CH.grogu=t=>mini({suit:'#b8946a',limb:'#b8946a',boot:'#8a6a45',skin:'#9fcf8a',glove:'#9fcf8a',backHead:`<path d="M-24 -78 q-44 -6 -52 -34 q34 -2 54 14z M24 -78 q44 -6 52 -34 q-34 -2 -54 14z" fill="#9fcf8a"/>`,hair:`<path d="M-4 -98 q4 -8 8 0" stroke="#7aa86a" stroke-width="3"/>`,mouth:'M-5 -57 q5 5 10 0'},t);
CH.gideon=t=>mini({suit:'#2a2e38',limb:'#2a2e38',boot:INK,glove:'#15151b',back:`<path d="M-18 -46 q-18 30 -12 46 h60 q6 -16 -12 -46z" fill="#15151b"/>`,hair:hairTop('#c9c9cf'),face:`<path d="M12 -86 l-6 22" stroke="#b34a4a" stroke-width="3"/>`,mouth:'M-8 -55 q8 -6 16 0',chest:`<circle cx="-8" cy="-34" r="4" fill="${GOLD}" stroke-width="2"/><path d="M-17 -40 l17 12 l17 -12" stroke="#8d939b" stroke-width="3"/>`},t);
CH.boba=t=>mini({suit:'#3f7a4f',limb:'#2f5f3c',boot:'#2f5f3c',glove:'#2f5f3c',noface:true,chest:`<path d="M-17 -40 h34 M-17 -24 h34" stroke="#c9b27a" stroke-width="4"/><rect x="-5" y="-34" width="10" height="8" fill="${RED}" stroke-width="2"/>`,face:helm('#4f9a63')+`<path d="M-31 -62 h62" stroke="${RED}" stroke-width="4"/>`},t);
CH.bokatan=t=>mini({suit:'#e0803a',limb:'#3f7fd0',boot:'#3f7fd0',glove:'#3f7fd0',noface:true,chest:`<path d="M-17 -40 h34" stroke="#3f7fd0" stroke-width="5"/>`,face:helm('#e8934f')+`<path d="M-31 -56 h62" stroke="#3f7fd0" stroke-width="5"/>`},t);
CH.luke=t=>mini({suit:'#1b1b22',limb:'#1b1b22',boot:INK,glove:'#15151b',back:`<path d="M-18 -46 q-14 28 -8 46 h52 q6 -18 -8 -46z" fill="#2a2a33"/>`,hair:hairTop('#e8c872'),mouth:'M-6 -56 q6 3 12 0',chest:`<path d="M-17 -40 l17 14 l17 -14" stroke="#4a4a55" stroke-width="3"/>`},t);

const sabre=(x,y,s,t,rot=0)=>`<g transform="translate(${x} ${y}) rotate(${rot}) scale(${s})" stroke-width="${4/s}"><rect x="-8" y="0" width="16" height="44" rx="3" fill="#8d939b"/><path d="M0 0 V-120" stroke="#fff" stroke-width="${22/s}" opacity="${0.5+0.2*Math.sin(t*14)}"/><path d="M0 0 V-120" stroke="${INK}" stroke-width="${12/s}"/></g>`;
const naveM=(x,y,s,t,rot=0)=>`<g transform="translate(${x} ${y+Math.sin(t*3)*4}) rotate(${rot}) scale(${s})" stroke-width="${4/s}"><path d="M-70 0 q10 -34 70 -34 q60 0 70 34 q-20 16 -70 16 q-50 0 -70 -16z" fill="#cdd3da"/><path d="M-26 -30 q26 -26 52 0z" fill="#9fd3e8"/><path d="M-70 0 l-28 12 l28 4z M70 0 l28 12 l-28 4z" fill="#8d939b"/></g>`;
const fogo=(x,y,s,t)=>{const k=1+0.1*Math.sin(t*22),fl=`M-30 -4 q-18 -42 -2 -70 q4 20 12 22 q-6 -36 18 -60 q4 32 18 46 q8 -8 6 -22 q22 32 8 84 z`;return `<g transform="translate(${x} ${y}) scale(${s*(2-k)} ${s*k})" stroke-width="${3/s}"><path d="${fl}" fill="#f59a23"/><path d="${fl}" fill="#ffe27a" transform="translate(0 -2) scale(.6)"/></g>`};
const escudoF=(x,y,r,t)=>`<circle cx="${x}" cy="${y}" r="${r*(1+0.04*Math.sin(t*8))}" fill="#7ec8f0" opacity=".45" stroke-width="5"/><circle cx="${x}" cy="${y}" r="${r*0.8}" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="8 10"/>`;
const coroa=(x,y,s)=>`<g transform="translate(${x} ${y}) scale(${s})" stroke-width="${4/s}"><path d="M-40 0 l-6 -50 l24 24 l22 -40 l22 40 l24 -24 l-6 50z" fill="${GOLD}"/></g>`;
const capacete=(x,y,s,t,rot=0)=>`<g transform="translate(${x} ${y}) rotate(${rot}) scale(${s})" stroke-width="${4/s}">${helm('#bcc4cc')}</g>`;
const quebrado=(x,y,s)=>`<g transform="translate(${x} ${y}) scale(${s})" stroke-width="${4/s}"><path d="M0 50 C-60 10 -50 -40 -20 -40 C-8 -40 0 -30 0 -22 L-10 -8 L6 6 L-6 22z" fill="${RED}"/><path d="M0 50 C60 10 50 -40 20 -40 C8 -40 2 -30 4 -22 L12 -8 L-2 4 L8 22z" fill="${RED}" transform="translate(6 4)"/></g>`;
const calend=(x,y,s,t,t0,txt)=>G(P(t,t0),x,y,`<g transform="translate(${x} ${y}) scale(${s})" stroke-width="${4/s}"><rect x="-60" y="-60" width="120" height="120" rx="8" fill="#fff"/><rect x="-60" y="-60" width="120" height="34" rx="8" fill="${RED}"/><path d="M-30 -72 v22 M30 -72 v22"/><text y="28" font-size="36" fill="${INK}" stroke="none" text-anchor="middle" font-weight="bold">${txt}</text></g>`);
const interro=(x,y,s,t)=>`<text x="${x}" y="${y+Math.sin(t*4)*4}" font-size="${120*s}" fill="${RED}" stroke="${INK}" stroke-width="4" text-anchor="middle" font-weight="bold">?</text>`;
const clap=(x,y,s,t)=>`<g transform="translate(${x} ${y}) scale(${s})" stroke-width="${4/s}"><rect x="-60" y="-30" width="120" height="76" fill="#2b2b33"/><g transform="rotate(${-8-Math.abs(Math.sin(t*6))*14} -60 -30)"><rect x="-60" y="-56" width="120" height="26" fill="#fff"/>${[...Array(5)].map((_,i)=>`<path d="M${-60+i*24} -56 l14 0 l-12 26 l-14 0 z" fill="#2b2b33" stroke="none"/>`).join('')}</g></g>`;
const trofeu=(x,y,s,t)=>`<g transform="translate(${x} ${y+Math.sin(t*4)*2}) scale(${s})" stroke-width="${4/s}"><path d="M-30 -80 h60 q0 50 -30 56 q-30 -6 -30 -56 z" fill="${GOLD}"/><path d="M-30 -70 q-26 0 -22 24 q4 12 24 10 M30 -70 q26 0 22 24 q-4 12 -24 10"/><rect x="-6" y="-24" width="12" height="24" fill="${GOLD}"/><rect x="-26" y="0" width="52" height="14" rx="3" fill="#8a5a2a"/></g>`;
const pergaminho=(x,y,s)=>`<g transform="translate(${x} ${y}) rotate(-5) scale(${s})" stroke-width="${4/s}"><rect x="-50" y="-60" width="100" height="120" fill="#f5e6c8"/><ellipse cx="-50" cy="0" rx="9" ry="60" fill="#e0c88e"/><ellipse cx="50" cy="0" rx="9" ry="60" fill="#e0c88e"/><path d="M-30 -30 h60 M-30 -10 h60 M-30 10 h60 M-30 30 h40" stroke-width="${3/s}"/></g>`;
const grana=(x,y,s,t,t0)=>G(P(t,t0),x,y,`<g transform="translate(${x} ${y}) scale(${s})" stroke-width="${4/s}">${[0,1,2].map(i=>`<rect x="${-46+i*8}" y="${14-i*20}" width="92" height="38" rx="6" fill="#7ac27a"/><circle cx="${-46+i*8+46}" cy="${33-i*20}" r="12" fill="#bfe8c9" stroke-width="${3/s}"/><text x="${-46+i*8+46}" y="${40-i*20}" font-size="18" fill="${INK}" stroke="none" text-anchor="middle" font-weight="bold">$</text>`).join('')}</g>`);
const esp2=(x,y,s,t)=>`<g transform="translate(${x} ${y}) scale(${s})" stroke-width="${4/s}"><g transform="rotate(${-40+Math.sin(t*9)*10})"><path d="M0 -80 l7 80 h-14 z" fill="#e6eaee"/><path d="M-16 0 h32 M0 0 v22"/></g><g transform="rotate(${40-Math.sin(t*9)*10})"><path d="M0 -80 l7 80 h-14 z" fill="#e6eaee"/><path d="M-16 0 h32 M0 0 v22"/></g></g>`;
window.EPD={title:'THE MANDALORIAN',OUT:118.0,introEnd:2.5,segs:[
 {a:0,b:2.7,mode:'walk',layout:'L1',panels:[{bg:['dots','#ffe27a'],draw:()=>''}]},
 {a:2.7,b:9.6,mode:'walk',layout:'L2',panels:[
   {bg:['night','#14141c'],t0:2.8,draw:(t,t0,W,H)=>CAP(t,3.3,'VOCÊ É FÃ DE',14,12,320,'#fff6b8')+BOX(t,4.28,'STAR WARS?',W*0.5,H*0.45,50,YEL,INK,-3)+CAP(t,5.9,'COMENTA AQUI!',W*0.3,H*0.85,W*0.5,'#fff')},
   {bg:['speed','#d9c7f2'],t0:7.4,draw:(t,t0,W,H)=>CAP(t,7.52,'QUAL O SEU',14,12,300)+BOX(t,8.0,'PERSONAGEM',W*0.5,H*0.42,38,YEL,INK,-3)+BOX(t,8.44,'FAVORITO?',W*0.5,H*0.72,44,RED,'#fff',3)}]},
 {a:9.6,b:17.7,mode:'walk',layout:'L2',panels:[
   {bg:['sun','#cfe6f2'],t0:9.7,draw:(t,t0,W,H)=>CAP(t,9.76,'O MEU É O',14,12,300)+K('din',W*0.5,fy(H),1.9,t,10.0)+BOX(t,10.42,'MANDALORIANO',W*0.5,H*0.28,34,YEL,INK,-3)},
   {bg:['dots','#bfe8c9'],t0:11.5,draw:(t,t0,W,H)=>CAP(t,11.7,'HOJE: RESUMÃO DA SÉRIE',14,12,330,'#fff6b8')+clap(W*0.3,H*0.62,1.0,t)+BOX(t,14.2,'TÃO FAMOSA QUE',W*0.66,H*0.35,22,'#fff',INK,3)+BOX(t,16.66,'VIROU FILME',W*0.66,H*0.7,30,RED,'#fff',-3)}]},
 {a:17.7,b:22.4,mode:'walk',layout:'L2',panels:[
   {bg:['checks','#f6a39f'],t0:17.8,shake:1,draw:(t,t0,W,H)=>CAP(t,18.0,'JÁ AVISO...',14,12,300)+SFX(t,18.78,'TEM SPOILER!',W*0.5,H*0.6,70,-4,RED,W-30)},
   {bg:['speed','#ffe27a'],t0:19.7,draw:(t,t0,W,H)=>CAP(t,19.8,'PRIMEIRA TEMPORADA',14,12,320)+BOX(t,20.74,'DE',W*0.3,H*0.45,28,'#fff',INK,-3)+BOX(t,21.18,'2019',W*0.6,H*0.7,52,RED,'#fff',3)}]},
 {a:22.4,b:29.3,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['sun','#cfe6f2'],t0:22.5,draw:(t,t0,W,H)=>CAP(t,22.58,'CAÇADOR DE RECOMPENSAS',10,10,W-20)+K('din',W*0.5,fy(H),1.5,t,23.4)+BOX(t,23.98,'MANDALORIANO',W*0.5,H*0.28,24,YEL,INK,-3)},
   {l:1,bg:['dots','#ffe0a8'],t0:24.9,draw:(t,t0,W,H)=>BOX(t,25.16,'DIN DJARIN',W*0.5,H*0.2,28,YEL,INK,-3)+pergaminho(W*0.5,H*0.58,1.1)+CAP(t,26.14,'RECEBE UMA MISSÃO',10,H-40,W-20,'#fff')},
   {l:2,bg:['night','#31485a'],t0:27.4,draw:(t,t0,W,H)=>CAP(t,27.48,'ENTREGAR UMA CRIANÇA',10,10,W-16,'#fff6b8')+interro(W*0.5,H*0.72,1.1,t)+CAP(t,28.5,'MISTERIOSA',10,H-40,W-20)}]},
 {a:29.3,b:35.7,mode:'walk',layout:'L2',panels:[
   {bg:['dots','#bfe8c9'],t0:29.4,draw:(t,t0,W,H)=>CAP(t,29.34,'MAS AO VER AQUILO...',14,12,320)+K('grogu',W*0.5,fy(H),2.0,t,30.6)+BOX(t,31.38,'COISINHA VERDE',W*0.5,H*0.28,28,GRN,INK,-3)+CAP(t,32.08,'DE ORELHAS GRANDES',10,H-44,W-20,'#fff')},
   {bg:['sun','#ffc9c2'],t0:33.1,draw:(t,t0,W,H)=>K('din',W*0.3,fy(H),1.7,t,33.2)+K('grogu',W*0.72,fy(H),1.2,t,33.5)+BOX(t,33.74,'MUDA DE IDEIA',W*0.5,H*0.2,26,'#fff',INK,-3)+coracoes(W*0.5,H*0.55,t,5)+CAP(t,34.78,'DECIDE PROTEGÊ-LA',10,H-44,W-20)}]},
 {a:35.7,b:40.0,mode:'walk',layout:'L2',panels:[
   {bg:['speed','#bfe8c9'],t0:35.8,draw:(t,t0,W,H)=>CAP(t,35.96,'O MUNDO CONHECEU O',14,12,320)+K('grogu',W*0.5,fy(H),2.0,t,36.5)+BOX(t,37.02,'BABY YODA',W*0.5,H*0.28,40,YEL,INK,-3)},
   {bg:['dots','#ffe27a'],t0:38.2,draw:(t,t0,W,H)=>CAP(t,38.34,'E O MANDALORIANO VIROU',14,12,330)+K('din',W*0.4,fy(H),1.8,t,38.6)+K('grogu',W*0.78,fy(H),1.0,t,38.9)+BOX(t,39.36,'BABÁ',W*0.5,H*0.45,50,RED,'#fff',-4)}]},
 {a:40.0,b:46.6,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['night','#14141c'],t0:40.1,draw:(t,t0,W,H)=>CAP(t,40.24,'NO FINAL',10,10,W-20,'#fff6b8')+K('gideon',W*0.5,fy(H),1.5,t,40.94)+BOX(t,41.24,'MOFF GIDEON',W*0.5,H*0.28,24,RED,'#fff',-3)},
   {l:1,bg:['checks','#f6a39f'],t0:42.3,draw:(t,t0,W,H)=>CAP(t,42.44,'ATRÁS DA CRIANÇA',10,10,W-16)+K('grogu',W*0.5,fy(H),1.6,t,42.6)+suor(W*0.7,H*0.45,t)},
   {l:2,bg:['speed','#ffe0a8'],t0:43.7,shake:1,draw:(t,t0,W,H)=>naveM(W*0.4,H*0.5,0.9,t,18)+fogo(W*0.4,H*0.55,0.5,t)+BOX(t,44.52,'DERRUBA A NAVE',W*0.5,H*0.2,22,YEL,INK,-3)+CAP(t,45.46,'E FOGE COM ELA',10,H-40,W-16,'#fff')}]},
 {a:46.6,b:53.3,mode:'walk',layout:'L2',panels:[
   {bg:['night','#14141c'],t0:46.7,shake:1,draw:(t,t0,W,H)=>CAP(t,46.74,'MAS UMA LÂMINA PRETA',14,12,330,'#fff')+sabre(W*0.5,H*0.9,1.5,t,0)+SFX(t,47.84,'ZZZT!',W*0.5,H*0.45,60,-6,RED,W-30)},
   {bg:['sun','#cfd6dd'],t0:49.6,draw:(t,t0,W,H)=>K('gideon',W*0.35,fy(H),1.8,t,49.78)+BOX(t,50.22,'SOBREVIVEU!',W*0.5,H*0.2,32,RED,'#fff',-3)+sabre(W*0.75,H*0.82,1.0,t,15)+BOX(t,52.0,'SABRE NEGRO',W*0.68,H*0.5,22,YEL,INK,3)}]},
 {a:53.3,b:58.4,mode:'walk',layout:'L2',panels:[
   {bg:['dots','#ffe27a'],t0:53.4,draw:(t,t0,W,H)=>CAP(t,53.84,'SEGUNDA TEMPORADA',14,12,330)+BOX(t,54.76,'2020',W*0.5,H*0.55,60,RED,'#fff',-3)},
   {bg:['sun','#cfe6f2'],t0:55.4,draw:(t,t0,W,H)=>K('din',W*0.5,fy(H),1.8,t,56.08)+CAP(t,56.5,'ATRÁS DO POVO',14,12,300)+CAP(t,57.34,'DA CRIANÇA',W*0.5,H*0.28,W*0.5,'#fff')}]},
 {a:58.4,b:64.3,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['night','#31485a'],t0:58.5,draw:(t,t0,W,H)=>K('boba',W*0.5,fy(H),1.5,t,58.66)+BOX(t,59.14,'BOBA FETT',W*0.5,H*0.2,24,GRN,INK,-3)},
   {l:1,bg:['sun','#ffe0a8'],t0:59.6,draw:(t,t0,W,H)=>K('bokatan',W*0.5,fy(H),1.5,t,59.78)+BOX(t,60.06,'BO-KATAN',W*0.5,H*0.2,24,YEL,INK,-3)},
   {l:2,bg:['speed','#f6a39f'],t0:60.7,shake:1,draw:(t,t0,W,H)=>naveM(W*0.5,H*0.6,1.0,t)+CAP(t,60.88,'INVADEM A NAVE',10,10,W-16)+CAP(t,62.48,'RESGATAR O PEQUENO',10,H-40,W-16,'#fff')}]},
 {a:64.3,b:72.2,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['dots','#bfe8c9'],t0:64.4,draw:(t,t0,W,H)=>CAP(t,63.68,'JÁ TEM NOME',10,10,W-20)+K('grogu',W*0.5,fy(H),1.6,t,64.5)+BOX(t,64.88,'GROGU',W*0.5,H*0.28,36,YEL,INK,-3)},
   {l:1,bg:['night','#14141c'],t0:65.5,draw:(t,t0,W,H)=>CAP(t,65.72,'NO ÚLTIMO SEGUNDO',10,10,W-16,'#fff6b8')+K('luke',W*0.5,fy(H),1.5,t,67.36)+CAP(t,68.2,'JEDI DE LUVA PRETA',10,H-40,W-16,'#fff')},
   {l:2,bg:['sun','#cfe6f2'],t0:69.2,draw:(t,t0,W,H)=>K('luke',W*0.3,fy(H),1.4,t,69.28)+K('grogu',W*0.74,fy(H),1.0,t,70.2)+BOX(t,69.54,'LUKE SKYWALKER',W*0.5,H*0.2,20,YEL,INK,-3)+CAP(t,70.58,'OFERECE TREINAR',10,H-40,W-16)}]},
 {a:72.2,b:78.3,mode:'walk',layout:'L2',panels:[
   {bg:['dots','#d5d9e0'],t0:72.3,draw:(t,t0,W,H)=>CAP(t,72.42,'O DIN TIRA O CAPACETE',14,12,330)+K('din',W*0.35,fy(H),1.8,t,72.6)+capacete(W*0.72,H*0.5+Math.max(0,t-73.1)*40,0.8,t,(t-73.1)*40)+CAP(t,73.8,'PARA SE DESPEDIR',10,H-44,W-20,'#fff')},
   {bg:['night','#31485a'],t0:74.8,draw:(t,t0,W,H)=>K('luke',W*0.3,fy(H),1.6,t,74.94)+K('grogu',W*0.62,fy(H),1.0,t,75.1)+CAP(t,75.26,'LUKE LEVA O GROGU',14,12,330,'#fff')+quebrado(W*0.7,H*0.5,0.9)+BOX(t,76.88,'CORAÇÃO PARTIDO',W*0.5,H*0.85,22,RED,'#fff',-3)}]},
 {a:78.3,b:87.6,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['speed','#ffe27a'],t0:78.4,draw:(t,t0,W,H)=>CAP(t,78.42,'TERCEIRA TEMPORADA',10,10,W-20)+BOX(t,79.76,'2023',W*0.5,H*0.6,48,RED,'#fff',-3)},
   {l:1,bg:['night','#14141c'],t0:81.1,draw:(t,t0,W,H)=>K('din',W*0.5,fy(H),1.5,t,81.38)+BOX(t,82.08,'QUEBRA O CREDO',W*0.5,H*0.2,22,YEL,INK,-3)+CAP(t,83.4,'FICA EXILADO',10,H-40,W-16,'#fff')},
   {l:2,bg:['sun','#bfe8c9'],t0:84.2,draw:(t,t0,W,H)=>K('din',W*0.32,fy(H),1.4,t,84.3)+K('grogu',W*0.72,fy(H),1.1,t,85.52)+CAP(t,84.76,'REENCONTRA O GROGU',10,10,W-16)+CAP(t,86.88,'RECUPERAR MANDALORE',10,H-40,W-16,'#fff')}]},
 {a:87.6,b:99.2,mode:'walk',layout:'L4',panels:[
   {bg:['speed','#f6a39f'],t0:87.7,shake:1,draw:(t,t0,W,H)=>CAP(t,88.88,'BATALHA FINAL',10,10,W-16)+esp2(W*0.5,H*0.7,1.0,t)},
   {bg:['sun','#ffe0a8'],t0:89.8,draw:(t,t0,W,H)=>K('bokatan',W*0.3,fy(H),1.4,t,89.98)+K('gideon',W*0.74,fy(H),1.2,t,92.38)+CAP(t,90.56,'LIDERA OS MANDALORIANOS',10,10,W-16)},
   {bg:['dots','#cfe6f2'],t0:93.0,draw:(t,t0,W,H)=>K('grogu',W*0.5,fy(H),1.2,t,93.04)+escudoF(W*0.5,H*0.55,H*0.4,t)+CAP(t,93.86,'ESCUDO DE FORÇA',10,10,W-16)},
   {bg:['night','#14141c'],t0:96.4,draw:(t,t0,W,H)=>K('gideon',W*0.45,fy(H)+Math.max(0,t-96.8)*14,1.2,t,96.7)+fogo(W*0.45,H*0.95,0.7,t)+CAP(t,97.74,'PARECE MORRER NO FOGO',10,10,W-16,'#fff')}]},
 {a:99.2,b:104.7,mode:'walk',layout:'L2',panels:[
   {bg:['sun','#ffe27a'],t0:99.3,draw:(t,t0,W,H)=>K('bokatan',W*0.3,fy(H),1.8,t,99.64)+coroa(W*0.3,H*0.28,0.8)+BOX(t,100.26,'GOVERNANTE',W*0.66,H*0.35,26,YEL,INK,-3)+BOX(t,101.36,'DE MANDALORE',W*0.66,H*0.65,22,'#fff',INK,3)},
   {bg:['dots','#ffc9c2'],t0:102.1,draw:(t,t0,W,H)=>K('din',W*0.35,fy(H),1.8,t,102.28)+K('grogu',W*0.72,fy(H),1.3,t,102.9)+coracoes(W*0.5,H*0.4,t,5)+BOX(t,102.54,'ADOTA OFICIALMENTE',W*0.5,H*0.15,20,YEL,INK,-3)}]},
 {a:104.7,b:109.0,mode:'walk',layout:'L2',panels:[
   {bg:['speed','#fff6b8'],t0:104.8,draw:(t,t0,W,H)=>CAP(t,104.9,'FOI ESSE SUCESSO',14,12,320)+trofeu(W*0.5,H*0.85,1.4,t)},
   {bg:['dots','#cfe6f2'],t0:106.4,draw:(t,t0,W,H)=>K('din',W*0.3,fy(H),1.6,t,106.58)+K('grogu',W*0.62,fy(H),1.1,t,107.66)+clap(W*0.72,H*0.3,0.6,t)+BOX(t,108.22,'PRO CINEMA',W*0.5,H*0.12,24,RED,'#fff',-3)}]},
 {a:109.0,b:114.0,mode:'walk',layout:'L2',panels:[
   {bg:['sun','#ffe27a'],t0:109.1,draw:(t,t0,W,H)=>CAP(t,109.12,'O FILME CHEGOU EM',14,12,320)+calend(W*0.4,H*0.58,1.0,t,110.0,'MAIO')+BOX(t,110.46,'2026',W*0.72,H*0.55,40,RED,'#fff',-3)},
   {bg:['night','#31485a'],t0:111.5,draw:(t,t0,W,H)=>naveM(W*0.5,H*0.35,0.8,t)+K('din',W*0.3,fy(H),1.4,t,111.9)+K('grogu',W*0.62,fy(H),1.0,t,112.4)+BOX(t,113.16,'NOVA MISSÃO',W*0.5,H*0.12,26,YEL,INK,-3)}]},
 {a:114.0,b:118.0,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['dots','#ffe27a'],t0:114.1,draw:(t,t0,W,H)=>BOX(t,114.46,'E VOCÊ?',W*0.5,H*0.5,40,RED,'#fff',-3)},
   {l:1,bg:['speed','#d9c7f2'],t0:115.0,draw:(t,t0,W,H)=>CAP(t,115.16,'QUAL A SUA TEMPORADA',10,10,W-16)+BOX(t,115.52,'FAVORITA?',W*0.5,H*0.6,30,YEL,INK,-3)},
   {l:2,bg:['sun','#bfe8c9'],t0:116.7,draw:(t,t0,W,H)=>BOX(t,116.84,'COMENTA!',W*0.5,H*0.5,34,GRN,INK,3)}]},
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
