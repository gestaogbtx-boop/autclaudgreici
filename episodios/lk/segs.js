window.EPD={title:'LOKI: 2 TEMPORADAS',OUT:91.4,introEnd:2.5,segs:[
 {a:0,b:3.7,mode:'walk',layout:'L1',panels:[{bg:['dots','#bfe8c9'],draw:(t,t0,W,H)=>BURST(W/2,H*0.42,W*0.4,'#fff6b8',t,2.4)+BOX(t,2.5,'LOKI',W*0.5,H*0.45,70,YEL,INK,-3)+K('loki',W*0.14,fy(H),1.3,t,2.7)+K('sylvie',W*0.86,fy(H),1.3,t,2.9)}]},
 {a:3.7,b:10.64,mode:'walk',layout:'L2',panels:[
   {bg:['sun','#d9c7f2'],t0:3.8,draw:(t,t0,W,H)=>arvore(W*0.5,H*0.9,1.1,t,cl((t-4.5)/1.2))+BOX(t,4.56,'MULTIVERSO',W*0.5,H*0.1,20,YEL,INK,-3)},
   {bg:['night','#14141c'],t0:7.0,draw:(t,t0,W,H)=>trono(W*0.5,H*0.95,1.5)+K('loki',W*0.5,H*0.72,1.1,t,7.6)+BOX(t,8.16,'SEGURANDO TUDO',W*0.5,H*0.1,16,RED,'#fff',3)}]},
 {a:10.64,b:14.86,mode:'walk',layout:'L2',panels:[
   {bg:['dots','#bfe8c9'],t0:10.7,draw:(t,t0,W,H)=>K('loki',W*0.3,fy(H),1.6,t,10.9)+K('sylvie',W*0.72,fy(H),1.6,t,11.1)+BOX(t,10.98,'LOKI',W*0.5,H*0.12,32,YEL,INK,-3)},
   {bg:['speed','#ffe27a'],t0:11.7,draw:(t,t0,W,H)=>BOX(t,11.74,'2',W*0.3,H*0.3,60,RED,'#fff',-3)+BOX(t,12.0,'TEMPORADAS',W*0.62,H*0.3,15,YEL,INK,3)+G(P(t,13.3),W*0.5,H*0.7,relogio(W*0.5,H*0.7,H*0.2,t))+BOX(t,13.6,'1 MINUTO',W*0.5,H*0.93,16,RED,'#fff',-3)}]},
 {a:14.86,b:17.88,mode:'walk',layout:'L2',panels:[
   {bg:['speed','#bfe8c9'],t0:14.9,draw:(t,t0,W,H)=>K('loki',W*0.35,fy(H),1.7,t,15.3)+cubo(W*0.72,H*0.5,1.6,t)},
   {bg:['dots','#d9c7f2'],t0:16.9,draw:(t,t0,W,H)=>BOX(t,17.08,'ULTIMATO',W*0.5,H*0.5,40,YEL,INK,-4)}]},
 {a:17.88,b:23.58,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['sun','#ffe27a'],t0:18.0,draw:(t,t0,W,H)=>K('loki',W*0.5,fy(H),1.5,t,18.2)+SFX(t,18.88,'MAL COMEMORA',W*0.5,H*0.2,26,-4,GRN,W-20)},
   {l:1,bg:['dots','#d5d9e0'],t0:19.7,draw:(t,t0,W,H)=>K('loki',W*0.5,fy(H),1.5,t,19.8)+grade(W,H,t,19.9)+SFX(t,20.1,'PRESO!',W*0.5,H*0.5,44,-6,RED,W-30)},
   {l:2,bg:['dots','#bfe8c9'],t0:21.2,draw:(t,t0,W,H)=>relogio(W*0.3,H*0.5,H*0.28,t)+BOX(t,22.34,'AVT',W*0.72,H*0.5,52,'#e0a030',INK,3)}]},
 {a:23.58,b:27.14,mode:'walk',layout:'L2',panels:[
   {bg:['speed','#f6a39f'],t0:23.7,draw:(t,t0,W,H)=>arvore(W*0.5,H*0.9,1.0,t,1)+tesoura(W*0.62,H*0.4,1.4,t)+SFX(t,24.52,'PODAR!',W*0.3,H*0.15,34,-8,RED,W*0.5)},
   {bg:['dots','#fff6b8'],t0:25.5,draw:(t,t0,W,H)=>IW('livro',t,25.5,W,H,0.9)+BOX(t,26.14,'ROTEIRO',W*0.5,H*0.92,22,RED,'#fff',-3)}]},
 {a:27.14,b:30.9,mode:'walk',layout:'L2',panels:[
   {bg:['dots','#ffc9c2'],t0:27.2,draw:(t,t0,W,H)=>K('loki',W*0.5,fy(H),1.8,t,27.4)+BOX(t,27.84,'FUGITIVO',W*0.5,H*0.12,22,YEL,INK,-3)},
   {bg:['speed','#f6a39f'],t0:29.4,shake:1,draw:(t,t0,W,H)=>tear(W*0.5,H*0.65,1.4,t,1)+SFX(t,30.12,'ERRO!',W*0.5,H*0.2,52,-6,RED,W-30)}]},
 {a:30.9,b:37.34,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['dots','#ffe0a8'],t0:31.0,draw:(t,t0,W,H)=>K('mobius',W*0.5,fy(H),1.8,t,32.0)+BOX(t,32.38,'MOBIUS',W*0.5,H*0.1,20,YEL,INK,-3)},
   {l:1,bg:['checks','#cfe6f2'],t0:33.0,draw:(t,t0,W,H)=>jetski(W*0.5,H*0.6,1.9,t)+BOX(t,33.9,'JET SKI',W*0.5,H*0.12,22,RED,'#fff',-3)},
   {l:2,bg:['sun','#bfe8c9'],t0:34.9,draw:(t,t0,W,H)=>K('loki',W*0.3,fy(H),1.6,t,35.0)+K('sylvie',W*0.72,fy(H),1.6,t,35.4)+BOX(t,35.34,'SYLVIE',W*0.5,H*0.1,20,YEL,INK,3)}]},
 {a:37.34,b:41.1,mode:'walk',layout:'L2',panels:[
   {bg:['dots','#ffc9c2'],t0:37.4,draw:(t,t0,W,H)=>K('loki',W*0.3,fy(H),1.8,t,37.5)+K('sylvie',W*0.72,fy(H),1.8,t,37.7)+coracoes(W*0.5,H*0.3,t)},
   {bg:['speed','#fff6b8'],t0:38.9,draw:(t,t0,W,H)=>K('loki',W*0.5,fy(H),1.8,t,39.0)+BOX(t,39.02,'ELE MESMO',W*0.5,H*0.12,22,RED,'#fff',-3)}]},
 {a:41.1,b:48.82,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['night','#31485a'],t0:41.2,draw:(t,t0,W,H)=>K('loki',W*0.28,fy(H),1.4,t,41.4)+K('sylvie',W*0.72,fy(H),1.4,t,41.6)+interro(W*0.5,H*0.3,1.0,t)+BOX(t,42.26,'QUEM MANDA?',W*0.5,H*0.9,14,YEL,INK,-3)},
   {l:1,bg:['sun','#d9c7f2'],t0:43.5,draw:(t,t0,W,H)=>K('kang',W*0.5,fy(H),1.9,t,43.8)+BOX(t,44.12,'FIM DO TEMPO',W*0.5,H*0.1,16,YEL,INK,-3)},
   {l:2,bg:['speed','#f6a39f'],t0:46.2,shake:1,draw:(t,t0,W,H)=>K('kang',W*0.22,fy(H),1.2,t,46.4)+K('kang',W*0.5,fy(H),1.2,t,46.6)+K('kang',W*0.78,fy(H),1.2,t,46.8)+SFX(t,47.52,'GUERRA!',W*0.5,H*0.25,40,-6,RED,W-20)}]},
 {a:48.82,b:51.54,mode:'walk',layout:'L2',panels:[
   {bg:['dots','#c9a8f0'],t0:48.9,draw:(t,t0,W,H)=>K('sylvie',W*0.3,fy(H),1.8,t,49.0)+K('kang',W*0.74,fy(H),1.8,t,49.2)+espada(lerp(W*0.5,W*0.62,ease((t-50.4)/0.2)),H*0.5,1.6,-60)},
   {bg:['speed','#ffe27a'],t0:50.3,shake:1,draw:(t,t0,W,H)=>SFX(t,50.38,'SLASH!',W*0.5,H*0.45,70,-8,RED,W-30)}]},
 {a:51.54,b:55.64,mode:'walk',layout:'L1',panels:[{bg:['night','#14141c'],shake:1,draw:(t,t0,W,H)=>arvore(W*0.5,H*0.78,2.3,t,cl((t-52.4)/1.2),'#49c58f')+arvore(W*0.28,H*0.82,1.5,t,cl((t-52.8)/1.2),'#c9a8f0')+arvore(W*0.74,H*0.82,1.5,t,cl((t-53.0)/1.2),'#ffe27a')+SFX(t,52.8,'BOOM!',W*0.5,H*0.12,50,-4,YEL,W-30)}]},
 {a:55.64,b:60.82,mode:'walk',layout:'L2',panels:[
   {bg:['dots','#bfe8c9'],t0:55.7,draw:(t,t0,W,H)=>BOX(t,55.9,'TEMPORADA 2',W*0.5,H*0.12,24,YEL,INK,-3)+tear(W*0.5,H*0.62,1.7,t)},
   {bg:['speed','#f6a39f'],t0:58.3,shake:1,draw:(t,t0,W,H)=>tear(W*0.5,H*0.62,1.7,t,1)+SFX(t,59.92,'CRACK!',W*0.5,H*0.15,50,-6,RED,W-30)}]},
 {a:60.82,b:65.76,mode:'walk',layout:'L2',panels:[
   {bg:['night','#31485a'],t0:60.9,draw:(t,t0,W,H)=>K('loki',W*0.72,fy(H),1.6,t,61.1)+tear(W*0.3,H*0.6,1.2,t,1)},
   {bg:['dots','#d5d9e0'],t0:62.4,draw:(t,t0,W,H)=>relogio(W*0.5,H*0.5,H*0.3,t,-1)+BOX(t,62.06,'SÉCULOS',W*0.5,H*0.9,24,RED,'#fff',-3)}]},
 {a:65.76,b:67.94,mode:'walk',layout:'L1',panels:[{bg:['dots','#ffc9c2'],shake:1,draw:(t,t0,W,H)=>tear(W*0.5,H*0.6,2.2,t,1)+SFX(t,66.5,'SEM CONSERTO',W*0.5,H*0.14,36,-4,RED,W-30)}]},
 {a:67.94,b:75.72,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['speed','#ffe27a'],t0:68.0,shake:1,draw:(t,t0,W,H)=>tear(W*0.3,H*0.6,1.4,t,1)+K('loki',W*0.74,fy(H),1.6,t,68.2)+SFX(t,68.94,'DESTRÓI!',W*0.5,H*0.15,32,-6,RED,W-20)},
   {l:1,bg:['night','#14141c'],t0:69.7,draw:(t,t0,W,H)=>K('loki',W*0.5,fy(H),1.7,t,69.8)+arvore(W*0.5,H*0.55,0.6,t,cl((t-70.3)/1.2))+BOX(t,70.62,'TODAS AS LINHAS',W*0.5,H*0.1,14,YEL,INK,-3)},
   {l:2,bg:['sun','#d9c7f2'],t0:72.7,draw:(t,t0,W,H)=>trono(W*0.5,H*0.92,1.5)+K('loki',W*0.5,H*0.7,1.2,t,72.9)+BOX(t,72.74,'SOZINHO',W*0.5,H*0.12,22,PUR,'#fff',-3)}]},
 {a:75.72,b:80.84,mode:'walk',layout:'L1',panels:[{bg:['night','#14141c'],draw:(t,t0,W,H)=>arvore(W*0.5,H*0.7,2.4,t,1)+trono(W*0.5,H*0.97,1.2)+K('loki',W*0.5,H*0.78,1.0,t,76.0)+BOX(t,79.78,'SEGURANDO',W*0.5,H*0.12,36,RED,'#fff',-3)}]},
 {a:80.84,b:82.58,mode:'walk',layout:'L1',panels:[{bg:['sun','#c9a8f0'],draw:(t,t0,W,H)=>BOX(t,81.0,'DOOMSDAY',W*0.5,H*0.45,50,YEL,INK,-4)}]},
 {a:82.58,b:86.34,mode:'walk',layout:'L2',panels:[
   {bg:['dots','#d9c7f2'],t0:82.6,draw:(t,t0,W,H)=>interro(W*0.5,H*0.5,1.5,t)+BOX(t,83.7,'TEMPORADA FAVORITA?',W*0.5,H*0.9,14,YEL,INK,-3)},
   {bg:['night','#31485a'],t0:85.0,draw:(t,t0,W,H)=>IW('celular',t,85.0,W,H,0.85)+BOX(t,85.4,'COMENTA!',W*0.5,H*0.9,22,GRN,INK,3)}]},
 {a:86.34,b:91.4,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['dots','#ffc9c2'],t0:86.4,draw:(t,t0,W,H)=>IW('coracao',t,86.4,W,H,0.9)+BOX(t,86.7,'CURTA!',W*0.5,H*0.9,28,RED,'#fff',-3)},
   {l:1,bg:['speed','#bfe8c9'],t0:88.0,draw:(t,t0,W,H)=>K('loki',W*0.5,fy(H),1.8,t,88.2)+BOX(t,88.5,'PRÓXIMO RABISCO',W*0.5,H*0.1,14,YEL,INK,-3)},
   {l:2,bg:['sun','#d9c7f2'],t0:89.5,draw:(t,t0,W,H)=>arvore(W*0.5,H*0.9,1.3,t,cl((t-89.6)/1.2))+BOX(t,90.16,'CONTINUA...',W*0.5,H*0.1,18,RED,'#fff',3)}]},
]};
