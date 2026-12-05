const DK='#31485a';
const fy=H=>H-14;
window.EPD={title:'THUNDERBOLTS*',OUT:74.2,selo:'#fff6b8',segs:[
 {a:0,b:5.4,mode:'walk',layout:'L1',panels:[{bg:['sun','#ffd27a'],draw:(t,t0,W,H)=>{let s='';
   s+=CAP(t,3.0,'NO EPISÓDIO DE HOJE',16,14,300,'#fff6b8');
   s+=BURST(W/2,H*0.46,W*0.42,'#fff6b8',t,3.9)+G(P(t,3.9),W/2,H*0.46,T(W/2,H*0.46+14,fit('THUNDERBOLTS*',W-70,66),INK,'THUNDERBOLTS*','middle','stroke="#fff" stroke-width="10" paint-order="stroke"'));
   ['yelena','walker','fantasma','bob','guardiao'].forEach((n,i)=>s+=K(n,W*(0.12+i*0.19),fy(H),1.25,t,4.2+i*0.18));return s}}]},
 {a:5.4,b:7.9,mode:'walk',layout:'L2',panels:[
   {bg:['night','#31485a'],t0:5.5,draw:(t,t0,W,H)=>K('bob',W*0.3,fy(H),1.5,t,5.6)+K('walker',W*0.7,fy(H),1.5,t,5.7)+T(W*0.5,H*0.42,90,YEL,'?','middle',`transform="rotate(${Math.sin(t*4)*8} ${W/2} ${H*0.4})"`)+CAP(t,6.1,'CHEGAR PERDIDO',16,12,300)},
   {bg:['sun','#d9c7f2'],t0:7.0,draw:(t,t0,W,H)=>SFX(t,7.1,'DOOMSDAY',W/2,H*0.62,70,-4,RED,W-50)+CAP(t,7.1,'VINGADORES',W*0.5-70,H*0.12,200,'#fff')}]},
 {a:7.9,b:16.6,mode:'walk',layout:'L3',point:true,panels:[
   {l:0,bg:['dots','#d5d9e0'],t0:8.0,draw:(t,t0,W,H)=>K('valentina',W*0.5,fy(H),2.1,t,8.1)+CAP(t,8.9,'VALENTINA',16,12,300)+BOX(t,9.6,'CIA',W*0.82,H*0.34,50,'#2b2b33','#fff',6)},
   {l:1,bg:['dots','#f6a39f'],t0:12.1,draw:(t,t0,W,H)=>pasta(W*0.5,H*0.55,W*0.7,H*0.5,'SERVIÇO SUJO',RED,t,12.4)+G(slam(t,13.1),W*0.78,H*0.2,T(W*0.78,H*0.2,24,INK,'CONFIDENCIAL','middle','transform="rotate(-12)"'))},
   {l:2,bg:['speed','#ffe27a'],t0:14.2,draw:(t,t0,W,H)=>K('fantasma',W*0.28,fy(H),1.35,t,14.4)+K('walker',W*0.6,fy(H),1.35,t,14.7)+K('yelena',W*0.88,fy(H),1.35,t,15.0)+SFX(t,15.6,'SABEM DEMAIS',W*0.5,H*0.2,36,-6,RED,W-20)}]},
 {a:16.6,b:21.3,mode:'page',layout:'L3b',panels:[
   {l:0,bg:['x','#fff'],t0:16.7,draw:(t,t0,W,H)=>linkonPanel('manga','cool',t,W,H)+SFX(t,17.2,'A SOLUÇÃO?',W*0.5,H*0.9,38,-3,PUR,W-20)},
   {l:1,bg:['dots','#c9a8f0'],t0:18.2,draw:(t,t0,W,H)=>cofre(W*0.5,H*0.52,Math.min(W,H)*0.34,t,18.3)+CAP(t,19.4,'MESMO COFRE',12,H-40,W-20)},
   {l:2,bg:['speed','#f6a39f'],t0:20.2,shake:1,draw:(t,t0,W,H)=>K('walker',W*0.22,fy(H)-90,1.5,t,20.3)+K('yelena',W*0.5,fy(H)-60,1.5,t,20.4)+K('fantasma',W*0.78,fy(H)-20,1.5,t,20.5)+SFX(t,20.6,'BANG!',W*0.5,H*0.28,66,-8,RED,W-30)}]},
 {a:21.3,b:23.4,mode:'walk',layout:'L1',panels:[{bg:['speed','#ffe27a'],shake:1,draw:(t,t0,W,H)=>K('yelena',W*0.3,fy(H),2.0,t,21.4)+K('walker',W*0.72,fy(H),2.0,t,21.5)+T(W*0.5,H*0.26,110,RED,'!','middle','stroke="#fff" stroke-width="10" paint-order="stroke"')+CAP(t,22.0,'É UMA ARMADILHA',16,H-50,300)}]},
 {a:23.4,b:35.5,mode:'walk',layout:'L4',panels:[
   {bg:['dots','#ffc9c2'],t0:23.5,draw:(t,t0,W,H)=>K('yelena',W*0.5,fy(H),2.0,t,23.6)+CAP(t,24.4,'HELENA',14,12,200)+CAP(t,24.8,'IRMÃ DA VIÚVA',14,H-44,270,'#fff',14)},
   {bg:['speed','#c7d2ee'],t0:25.6,draw:(t,t0,W,H)=>K('walker',W*0.5,fy(H),2.0,t,25.7)+CAP(t,26.1,'JOHN WALKER',14,12,220)+SFX(t,27.9,'DEU ERRADO',W*0.5,H*0.9,26,-4,RED,W-20)},
   {bg:['night','#31485a'],t0:28.3,draw:(t,t0,W,H)=>`<rect x="${W*0.55}" y="0" width="30" height="${H}" fill="#8d939b" stroke-width="4"/>`+K('fantasma',W*0.5+Math.sin(t*2)*40,fy(H),2.0,t,28.9)+CAP(t,28.9,'FANTASMA',14,12,200)+CAP(t,29.7,'ATRAVESSA PAREDE',14,H-44,280,'#fff',13)},
   {bg:['dots','#cfe6f2'],t0:31.1,draw:(t,t0,W,H)=>K('bob',W*0.5,fy(H),2.0,t,31.6)+CAP(t,31.6,'BOB',14,12,160)+CAP(t,32.8,'ROUPA DE HOSPITAL',14,H-44,280,'#fff',13)+G(P(t,34.8),W*0.8,H*0.3,T(W*0.8,H*0.3,60,PUR,'?'))}]},
 {a:35.5,b:43.0,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['sun','#ffc9c2'],t0:36.6,draw:(t,t0,W,H)=>K('guardiao',W*0.3,fy(H),1.7,t,36.7)+CAP(t,37.0,'GUARDIÃO VERMELHO',W*0.5,14,260,'#fff',15)+K('yelena',W*0.74,fy(H),1.5,t,37.8)+BURST(W*0.56,H*0.62,28,'#f6a39f',t,38.2)+G(P(t,38.2),W*0.56,H*0.62,T(W*0.56,H*0.62+10,28,RED,'♥'))+CAP(t,38.1,'PAI CORUJA',W*0.5,H*0.2,200,'#ffe27a',15)},
   {l:1,bg:['dots','#d5d9e0'],t0:39.5,draw:(t,t0,W,H)=>K('bucky',W*0.5,fy(H),2.0,t,39.6)+CAP(t,40.0,'BUCKY',14,12,200)},
   {l:2,bg:['speed','#ffe27a'],t0:40.4,draw:(t,t0,W,H)=>K('bucky',W*0.3,fy(H),1.5,t,40.5)+`<rect x="${W*0.5}" y="${H*0.5}" width="${W*0.44}" height="${H*0.5}" fill="#8a5a2a" stroke-width="4"/>`+BOX(t,41.4,'DEPUTADO!',W*0.72,H*0.3,32,'#fff',RED,5)+SFX(t,42.1,'SIM!',W*0.74,H*0.88,36,-6,PUR,160)}]},
 {a:43.0,b:50.1,mode:'page',layout:'L3',panels:[
   {l:0,bg:['x','#fff'],t0:43.1,draw:(t,t0,W,H)=>linkonPanel('manga','shock',t,W,H)+SFX(t,43.6,'A VIRADA!',W*0.74,H*0.88,44,-5,RED,W*0.5)},
   {l:1,bg:['dots','#cfe6f2'],t0:44.5,draw:(t,t0,W,H)=>K('bob',W*0.5,fy(H),2.0,t,44.6)+CAP(t,45.1,'COBAIA',14,12,200)+`<path d="M${W*0.8} ${H*0.2} l12 -14 l12 14 v28 q-12 8 -24 0 z" fill="#9ae68a" stroke-width="3"/>`},
   {l:2,bg:['sun','#ffe27a'],t0:47.0,draw:(t,t0,W,H)=>K('sentinela',W*0.5,fy(H),2.1,t,47.1)+CAP(t,47.1,'SENTINELA',12,12,260,'#fff',16)+SFX(t,48.8,'MAIS FORTE!',W*0.5,H*0.2,34,-5,RED,W-20)}]},
 {a:50.1,b:55.7,mode:'walk',layout:'L2',panels:[
   {bg:['night','#2a2a33'],t0:50.2,draw:(t,t0,W,H)=>K('bob',W*0.3,fy(H),1.7,t,50.3)+`<g opacity=".85">${nuvemEscura(W*0.72,H*0.55,60,t)}</g>`+CAP(t,51.2,'O LADO SOMBRIO',14,12,300)+SFX(t,52.6,'O VÁCUO',W*0.7,H*0.18,34,6,'#c9a8f0',200)},
   {bg:['dots','#cfe6f2'],t0:53.3,draw:(t,t0,W,H)=>skyline(W,H*0.9,'#6b7f92',t)+`<g opacity="${cl((t-53.8)/1.2)}">${nuvemEscura(W*0.5,H*0.35,cl((t-53.8)/1.5)*W*0.5,t)}</g>`+CAP(t,53.8,'NOVA YORK',14,H-40,220,'#fff',15)}]},
 {a:55.7,b:57.6,mode:'walk',layout:'L1',panels:[{bg:['speed','#f6a39f'],shake:1,draw:(t,t0,W,H)=>K('sentinela',W*0.5,fy(H),2.3,t,55.9)+K('walker',W*0.14,fy(H)-10,1.2,t,56.1)+K('yelena',W*0.86,fy(H)-10,1.2,t,56.3)+SFX(t,56.9,'PAF! PAF!',W*0.5,H*0.2,52,-6,RED,W-30)+CAP(t,57.2,'NINGUÉM VENCE O BOB',14,H-48,320)}]},
 {a:57.6,b:63.1,mode:'walk',layout:'L3b',panels:[
   {l:0,bg:['night','#14141c'],t0:58.1,draw:(t,t0,W,H)=>`<g opacity=".7">${nuvemEscura(W*0.7,H*0.5,80,t)}</g>`+K('yelena',W*(0.2+0.35*cl((t-58.3)/1.2)),fy(H),1.7,t,58.2)+CAP(t,58.9,'HELENA ENTRA',12,12,230,'#fff',14)},
   {l:1,bg:['dots','#ffe27a'],t0:59.7,draw:(t,t0,W,H)=>K('walker',W*0.2,fy(H),1.3,t,59.8)+K('fantasma',W*0.45,fy(H),1.3,t,59.9)+K('sentinela',W*0.7,fy(H),1.5,t,60.0)+K('bucky',W*0.9,fy(H),1.2,t,60.1)+CAP(t,60.4,'ABRAÇO!',12,12,200)},
   {l:2,bg:['sun','#ffe27a'],t0:62.0,draw:(t,t0,W,H)=>BURST(W*0.5,H*0.5,H*0.7,'#fff6b8',t,62.1)+SFX(t,62.2,'SALVOU O DIA!',W*0.5,H*0.62,56,-3,GRN,W-30)}]},
 {a:63.1,b:69.3,mode:'walk',layout:'L2',panels:[
   {bg:['dots','#d5d9e0'],t0:63.8,draw:(t,t0,W,H)=>K('valentina',W*0.32,fy(H),1.9,t,63.9)+SFX(t,64.6,'GOLPE DE MESTRE',W*0.66,H*0.35,34,-5,PUR,W*0.62)},
   {bg:['night','#31485a'],t0:65.9,draw:(t,t0,W,H)=>[0,1,2,3].map(i=>camera(W*(0.12+i*0.25),H*0.2,1.2,t,i)).join('')+K('yelena',W*0.22,fy(H),1.4,t,66.4)+K('walker',W*0.4,fy(H),1.4,t,66.6)+K('fantasma',W*0.58,fy(H),1.4,t,66.8)+K('sentinela',W*0.78,fy(H),1.4,t,67.0)+BOX(t,67.8,'NOVOS VINGADORES',W*0.5,H*0.52,26,YEL,INK,-3)}]},
 {a:69.3,b:74.0,mode:'page',layout:'L2',panels:[
   {l:0,bg:['x','#fff'],t0:69.4,draw:(t,t0,W,H)=>linkonPanel('gibi','think',t,W,H)+CAP(t,69.6,'CENA PÓS-CRÉDITOS',14,12,300,'#fff6b8')},
   {l:1,bg:['night','#14141c'],t0:70.8,draw:(t,t0,W,H)=>nave(lerp(W*1.1,W*0.5,ease((t-71.0)/1.8)),H*0.4,1.6,t)+BURST(W*0.5,H*0.78,0,'#fff',t,0)+G(P(t,71.8),W*0.5,H*0.78,T(W*0.5,H*0.84,70,YEL,'4','middle',`stroke="${INK}" stroke-width="8" paint-order="stroke"`))}]},
]};
