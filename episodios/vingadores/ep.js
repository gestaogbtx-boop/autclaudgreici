const fy=H=>H-14;
const PL={ferro:'ARMADURA',cap:'ESCUDO',thor:'MARTELO',hulk:'VERDÃO',viuva:'ESPIÃ',arqueiro:'ARQUEIRO'};
window.EPD={title:'OS 4 VINGADORES',OUT:80.0,selo:'#d9c7f2',segs:[
 {a:0,b:7.2,mode:'walk',layout:'L1',panels:[{bg:['sun','#ffd27a'],draw:(t,t0,W,H)=>{let s=CAP(t,3.0,'NO EPISÓDIO DE HOJE',16,14,300,'#fff6b8');
   s+=BURST(W/2,H*0.4,W*0.4,'#fff6b8',t,4.0)+G(P(t,4.0),W/2,H*0.4,T(W/2,H*0.4-6,fit('OS 4 FILMES',W-90,58),INK,'OS 4 FILMES','middle','stroke="#fff" stroke-width="10" paint-order="stroke"')+T(W/2,H*0.4+52,fit('DOS VINGADORES',W-90,40),PUR,'DOS VINGADORES','middle','stroke="#fff" stroke-width="8" paint-order="stroke"'));
   [4.4,5.0,5.8,6.5].forEach((t0,i)=>s+=G(P(t,t0),W*(0.2+i*0.2),H*0.8,`<circle cx="${W*(0.2+i*0.2)}" cy="${H*0.8}" r="30" fill="${[RED,GRN,'#4f86c9',YEL][i]}" stroke-width="4"/>`+T(W*(0.2+i*0.2),H*0.8+13,38,INK,String(i+1))));return s}}]},
 {a:7.2,b:9.4,mode:'walk',layout:'L1',panels:[{bg:['speed','#c7d2ee'],draw:(t,t0,W,H)=>SFX(t,7.4,'FILME 1',W/2,H*0.42,100,-5,RED,W-60)+BOX(t,8.2,'2012',W/2,H*0.7,60,YEL,INK,3)}]},
 {a:9.4,b:13.5,mode:'walk',layout:'L2',panels:[
   {bg:['night','#31485a'],t0:9.5,draw:(t,t0,W,H)=>K('loki',W*0.3,fy(H),1.6,t,9.6)+`<g opacity="${pop(t,10.4)?1:0}">${cubo(W*0.7,H*0.5,2.0,t)}</g>`+CAP(t,10.5,'O LOKI ROUBA O CUBO',14,12,300)},
   {bg:['dots','#cfe6f2'],t0:11.2,draw:(t,t0,W,H)=>skyline(W,H*0.95,'#6b7f92',t)+portal(W*0.5,H*0.35,cl((t-11.3)/0.6)*H*0.3,t)+CAP(t,12.6,'PORTAL SOBRE NOVA YORK',14,H-40,320,'#fff')}]},
 {a:13.5,b:16.5,mode:'walk',layout:'L2',panels:[
   {bg:['speed','#f6a39f'],t0:13.6,draw:(t,t0,W,H)=>K('ferro',W*0.25,fy(H),1.6,t,13.7)+K('cap',W*0.75,fy(H),1.6,t,13.9)+SFX(t,14.6,'NÃO SE SUPORTAM',W*0.5,H*0.22,36,-4,RED,W-30)},
   {bg:['sun','#ffe27a'],t0:15.3,draw:(t,t0,W,H)=>['ferro','cap','thor','hulk'].map((n,i)=>K(n,W*(0.14+i*0.24),fy(H),1.35,t,15.4+i*0.1)).join('')+SFX(t,15.9,'VIRAM UM TIME!',W*0.5,H*0.2,34,-3,GRN,W-30)}]},
 {a:16.5,b:22.0,mode:'walk',layout:'L1',panels:[{bg:['dots','#d9c7f2'],draw:(t,t0,W,H)=>['ferro','cap','thor','hulk','viuva','arqueiro'].map((n,i)=>{const x=W*(0.2+(i%3)*0.3),y=i<3?H*0.46:H*0.94,t0=16.8+[0,1.0,1.9,2.8,3.6,4.5][i]-0.2;return K(n,x,y,1.75,t,t0)+CAP(t,t0+0.15,PL[n],x-52,y-185,120,'#fff',13)}).join('')}]},
 {a:22.0,b:24.5,mode:'walk',layout:'L2',panels:[
   {bg:['sun','#ffe27a'],t0:22.1,draw:(t,t0,W,H)=>['ferro','cap','thor','hulk','viuva'].map((n,i)=>K(n,W*(0.12+i*0.19),fy(H),1.15,t,22.2+i*0.08)).join('')+SFX(t,22.5,'VENCERAM!',W*0.5,H*0.22,44,-4,GRN,W-30)},
   {bg:['dots','#f6c98f'],t0:23.3,draw:(t,t0,W,H)=>shawarma(W*0.35,H*0.62,1.6,t)+SFX(t,23.7,'XAUARMA!',W*0.7,H*0.45,40,6,RED,W*0.5)}]},
 {a:24.5,b:26.6,mode:'walk',layout:'L1',panels:[{bg:['speed','#d5d9e0'],draw:(t,t0,W,H)=>SFX(t,24.7,'FILME 2',W/2,H*0.42,100,-5,RED,W-60)+BOX(t,25.8,'ERA DE ULTRON',W/2,H*0.7,44,YEL,INK,3)}]},
 {a:26.6,b:30.0,mode:'walk',layout:'L2',panels:[
   {bg:['dots','#ffc9c2'],t0:26.7,draw:(t,t0,W,H)=>K('ferro',W*0.3,fy(H),1.8,t,26.8)+lampada(W*0.62,H*0.3,1.6,t)+CAP(t,27.3,'TONY STARK CRIA UM ROBÔ',14,12,320)},
   {bg:['night','#31485a'],t0:28.3,draw:(t,t0,W,H)=>K('ultron',W*0.3,fy(H),1.7,t,28.4)+globo(W*0.72,H*0.5,Math.min(W,H)*0.28,t)+CAP(t,29.0,'PRA PROTEGER O MUNDO',14,12,320)}]},
 {a:30.0,b:33.4,mode:'page',layout:'L2',panels:[
   {bg:['x','#fff'],t0:30.1,draw:(t,t0,W,H)=>linkonPanel('manga','shock',t,W,H)+SFX(t,32.0,'É A GENTE?!',W*0.5,H*0.9,36,-3,RED,W-30)},
   {bg:['night','#2a1a1a'],t0:30.5,draw:(t,t0,W,H)=>K('ultron',W*0.3,fy(H),2.1,t,30.6)+globo(W*0.74,H*0.45,H*0.24,t)+`<g opacity="${pop(t,31.9)?1:0}">${T(W*0.74,H*0.45+16,70,RED,'X','middle',`stroke="#fff" stroke-width="8" paint-order="stroke"`)}</g>`+CAP(t,31.3,'O PROBLEMA DO MUNDO',14,12,320,'#fff')}]},
 {a:33.4,b:36.8,mode:'walk',layout:'L1',panels:[{bg:['vlines','#31485a'],shake:1,draw:(t,t0,W,H)=>cidadeVoa(W*0.5,lerp(H*0.7,H*0.28,ease((t-33.7)/2.2)),2.2,t)+K('ultron',W*0.5,fy(H),1.7,t,33.6)+SFX(t,35.3,'ZUUUM!',W*0.78,H*0.2,50,8,YEL,W*0.45)+CAP(t,34.4,'UMA CIDADE INTEIRA',14,12,300)}]},
 {a:36.8,b:40.0,mode:'walk',layout:'L2v',panels:[
   {bg:['sun','#ffc9c2'],t0:36.9,draw:(t,t0,W,H)=>K('visao',W*0.5,fy(H),2.0,t,37.4)+CAP(t,37.4,'NASCE O VISÃO',10,12,W-20)},
   {bg:['dots','#d5e5f7'],t0:38.9,draw:(t,t0,W,H)=>`<g opacity="${fade(t,39.6,1.2)}">${K('mercurio',W*0.5,fy(H),2.0,t,39.2)}</g>`+CAP(t,39.2,'PERDEM O MERCÚRIO',10,12,W-20,'#fff')+(t>39.7?`<path d="M${W*0.2} ${H*0.5} h-60 M${W*0.2} ${H*0.6} h-80" stroke="#fff" stroke-width="5"/>`:'')}]},
 {a:40.0,b:42.4,mode:'walk',layout:'L1',panels:[{bg:['speed','#d9c7f2'],draw:(t,t0,W,H)=>SFX(t,40.2,'FILME 3',W/2,H*0.42,100,-5,RED,W-60)+BOX(t,41.4,'GUERRA INFINITA',W/2,H*0.7,40,YEL,INK,3)}]},
 {a:42.4,b:46.4,mode:'walk',layout:'L2',panels:[
   {bg:['sun','#c9a8f0'],t0:42.5,draw:(t,t0,W,H)=>K('thanos',W*0.5,fy(H),1.5,t,42.7)+CAP(t,43.3,'O ROXO GRANDÃO',14,12,300,'#fff')},
   {bg:['night','#31485a'],t0:44.6,draw:(t,t0,W,H)=>luva(W*0.5,H*0.52,1.6,t,44.8)+CAP(t,44.8,'6 JOIAS NUMA LUVA',14,12,300)}]},
 {a:46.4,b:49.5,mode:'walk',layout:'L2',panels:[
   {bg:['speed','#f6a39f'],t0:46.5,draw:(t,t0,W,H)=>['ferro','cap','thor','hulk'].map((n,i)=>K(n,W*(0.14+i*0.24),fy(H),1.3,t,46.6+i*0.1)).join('')+CAP(t,47.1,'TENTAM DE TUDO',14,12,300)},
   {bg:['dots','#c9a8f0'],t0:48.3,shake:1,draw:(t,t0,W,H)=>K('thanos',W*0.5,fy(H),1.5,t,48.4)+SFX(t,48.8,'PERDEM!',W*0.5,H*0.25,70,-6,RED,W-30)}]},
 {a:49.5,b:53.4,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['speed','#ffe27a'],t0:49.6,shake:1,draw:(t,t0,W,H)=>K('thanos',W*0.5,fy(H),2.0,t,49.7)+SFX(t,50.3,'SNAP!',W*0.2,H*0.3,60,-10,PUR,W*0.4)},
   {l:1,bg:['dots','#d5d9e0'],t0:51.3,draw:(t,t0,W,H)=>['bucky','sam','viuva'].map((n,i)=>`<g opacity="${fade(t,52.1+i*0.2,1.2)}">${K(n,W*(0.2+i*0.3),fy(H),1.2,t,51.4)}</g>`+poeira(W*(0.2+i*0.3),fy(H),t,52.1+i*0.2)).join('')},
   {l:2,bg:['night','#2a2a33'],t0:52.0,draw:(t,t0,W,H)=>G(P(t,52.1),W/2,H*0.5,`<circle cx="${W/2}" cy="${H*0.5}" r="${H*0.3}" fill="#fff" stroke-width="5"/><path d="M${W/2} ${H*0.5} L${W/2} ${H*0.2} A${H*0.3} ${H*0.3} 0 0 1 ${W/2} ${H*0.8} z" fill="${RED}" stroke-width="4"/>`)+SFX(t,52.6,'50%',W*0.5,H*0.58,44,-4,'#fff',200)}]},
 {a:53.4,b:55.0,mode:'walk',layout:'L1',panels:[{bg:['sun','#ffe27a'],draw:(t,t0,W,H)=>SFX(t,53.5,'FILME 4',W/2,H*0.42,100,-5,RED,W-60)+BOX(t,54.5,'ULTIMATO',W/2,H*0.7,52,YEL,INK,3)}]},
 {a:55.0,b:62.0,mode:'page',layout:'L3',panels:[
   {l:0,bg:['x','#fff'],t0:55.1,draw:(t,t0,W,H)=>linkonPanel('gibi','cool',t,W,H)+CAP(t,55.4,'CINCO ANOS DEPOIS...',14,12,300,'#fff')},
   {l:1,bg:['night','#31485a'],t0:56.8,draw:(t,t0,W,H)=>relogio(W*0.5,H*0.48,Math.min(W,H)*0.32,t,-1)+CAP(t,57.0,'VOLTAM NO TEMPO',12,H-40,W-24,'#fff')},
   {l:2,bg:['sun','#ffe27a'],t0:59.8,draw:(t,t0,W,H)=>luva(W*0.5,H*0.5,1.5,t,59.9)+CAP(t,60.3,'TODO MUNDO DE VOLTA',10,H-40,W-20,'#fff')}]},
 {a:62.0,b:67.5,mode:'walk',layout:'L3b',panels:[
   {l:0,bg:['speed','#f6a39f'],t0:62.1,draw:(t,t0,W,H)=>K('ferro',W*0.3,fy(H),1.6,t,63.3)+K('thanos',W*0.72,fy(H),1.2,t,62.3)+CAP(t,62.3,'BATALHA FINAL',10,10,W-20)},
   {l:1,bg:['sun','#ffe27a'],t0:64.2,draw:(t,t0,W,H)=>K('ferro',W*0.5,fy(H),1.7,t,64.4)+luva(W*0.5,H*0.4,0.8,t,64.5)+SFX(t,65.7,'SNAP!',W*0.5,H*0.25,46,-8,RED,W-20)},
   {l:2,bg:['dots','#c9a8f0'],t0:66.0,draw:(t,t0,W,H)=>K('thanos',W*0.4,fy(H),1.6,t,66.1)+poeira(W*0.4,fy(H),t,66.9,22)+SFX(t,66.9,'ACABOU',W*0.72,H*0.5,50,-5,PUR,W*0.4)}]},
 {a:67.5,b:69.0,mode:'walk',layout:'L1',panels:[{bg:['night','#31485a'],draw:(t,t0,W,H)=>lapide(W*0.5,H*0.8,W*0.5,H*0.6,'T. STARK','HOMEM DE FERRO')+K('ferro',W*0.5,H*0.38,1.0,t,67.6)+CAP(t,68.0,'MAS NÃO SOBREVIVE',14,12,320,'#fff')}]},
 {a:69.0,b:72.0,mode:'walk',layout:'L1',panels:[{bg:['dots','#ffc9c2'],draw:(t,t0,W,H)=>`<path d="M0 ${H*0.8} h${W*0.55} l12 40 h${W} v${H}H0z" fill="#8d939b" stroke-width="5"/>`+K('viuva',W*0.42,H*0.8,2.0,t,69.3)+CAP(t,70.0,'SE SACRIFICA',14,12,300)+G(P(t,70.5),W*0.74,H*0.3,T(W*0.74,H*0.3+20,70,RED,'♥'))}]},
 {a:72.0,b:77.0,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['night','#31485a'],t0:72.1,draw:(t,t0,W,H)=>relogio(W*0.3,H*0.5,H*0.3,t,-1)+K('cap',W*0.72,fy(H),1.8,t,72.3)+CAP(t,72.6,'O CAPITÃO VOLTA NO TEMPO',10,10,W-20,'#fff')},
   {l:1,bg:['dots','#ffe0a8'],t0:73.8,draw:(t,t0,W,H)=>K('cap',W*0.5,fy(H),1.7,t,73.9)+`<path d="M${W*0.36} ${H*0.27} q${W*0.14} -26 ${W*0.28} 0" stroke="#fff" stroke-width="10"/>`+CAP(t,74.2,'VIVE A VIDA DELE',10,H-44,W-20)},
   {l:2,bg:['sun','#ffc9c2'],t0:75.1,draw:(t,t0,W,H)=>K('cap',W*0.25,fy(H),1.5,t,75.2)+K('sam',W*0.78,fy(H),1.5,t,76.0)+`<g transform="translate(${lerp(W*0.32,W*0.64,ease((t-75.7)/0.5))} ${H*0.55})"><circle r="22" fill="${RED}" stroke-width="3.5"/><circle r="15" fill="#fff" stroke-width="2"/><circle r="9" fill="#2b4fa3" stroke-width="2"/></g>`+CAP(t,76.3,'PRO SAM',10,10,W-20)}]},
 {a:77.0,b:79.9,mode:'page',layout:'L2',panels:[
   {bg:['x','#fff'],t0:77.1,draw:(t,t0,W,H)=>linkonPanel('noir','dead',t,W,H)+SFX(t,77.6,'FIM DE UMA ERA',W*0.5,H*0.9,36,-3,'#fff',W-30)},
   {bg:['sun','#c9a8f0'],t0:78.4,draw:(t,t0,W,H)=>BURST(W*0.5,H*0.5,H*0.48,'#fff6b8',t,78.5)+G(P(t,78.5),W/2,H*0.5,T(W/2,H*0.5+14,fit('DOOMSDAY',W-80,70),RED,'DOOMSDAY','middle','stroke="#fff" stroke-width="9" paint-order="stroke"'))}]},
]};
