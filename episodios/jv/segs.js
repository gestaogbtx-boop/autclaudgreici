window.EPD={title:'JOGOS VORAZES: A ORDEM CERTA',OUT:123.4,introEnd:2.5,segs:[
 {a:0,b:2.7,mode:'walk',layout:'L1',panels:[{bg:['dots','#ffe27a'],draw:()=>''}]},
 {a:2.7,b:6.4,mode:'walk',layout:'L2',panels:[
   {bg:['dots','#cfe6f2'],t0:2.8,draw:(t,t0,W,H)=>CAP(t,2.98,'VOCÊ SABE QUAL É A',14,12,330,'#fff6b8')+interro(W*0.5,H*0.7,1.4,t)+BOX(t,3.66,'ORDEM CERTA',W*0.55,H*0.4,28,YEL,INK,-3)},
   {bg:['sun','#d9c7f2'],t0:4.7,draw:(t,t0,W,H)=>IW('livro',t,4.7,W,H,1.0)+CAP(t,4.7,'PARA ASSISTIR',10,10,W-20)+BOX(t,4.98,'JOGOS VORAZES?',W*0.5,H*0.9,22,RED,'#fff',3)}]},
 {a:6.4,b:13.2,mode:'walk',layout:'L2',panels:[
   {bg:['speed','#ffe0a8'],t0:6.5,draw:(t,t0,W,H)=>IW('tordo',t,6.5,W,H,1.0)+CAP(t,6.8,'O FILME QUE ACABOU DE SAIR',10,10,W-20,'#fff6b8')+BOX(t,8.22,'AMANHECER DA COLHEITA',W*0.5,H*0.9,15,YEL,INK,-3)},
   {bg:['checks','#bfe8c9'],t0:9.6,draw:(t,t0,W,H)=>CAP(t,9.7,'SE PASSA ANTES',14,12,330)+BOX(t,10.8,'DE TODOS',W*0.5,H*0.45,32,RED,'#fff',-3)+BOX(t,12.12,'E LIGA TUDO',W*0.5,H*0.78,26,YEL,INK,3)}]},
 {a:13.2,b:15.4,mode:'walk',layout:'L1',panels:[
   {bg:['speed','#f6a39f'],t0:13.3,shake:1,draw:(t,t0,W,H)=>CAP(t,13.48,'JÁ AVISO...',14,12,300)+SFX(t,14.2,'SPOILER!',W*0.5,H*0.55,70,-4,RED,W-30)}]},
 {a:15.4,b:17.7,mode:'walk',layout:'L2',panels:[
   {bg:['sun','#ffe27a'],t0:15.5,draw:(t,t0,W,H)=>IW('arena',t,15.5,W,H,1.0)+BOX(t,15.8,'JOGOS VORAZES',W*0.5,H*0.12,20,RED,'#fff',-3)},
   {bg:['dots','#fff6b8'],t0:16.7,draw:(t,t0,W,H)=>numero(t,16.7,'1º',W*0.5,H*0.55,110)+CAP(t,16.9,'O PRIMEIRO',10,H-40,W-20)}]},
 {a:17.7,b:25.7,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['dots','#d5d9e0'],t0:17.8,draw:(t,t0,W,H)=>IW('distrito',t,17.8,W,H,1.1)+BOX(t,17.9,'DISTRITO 12',W*0.5,H*0.12,22,YEL,INK,-3)},
   {l:1,bg:['sun','#cfe6f2'],t0:19.0,draw:(t,t0,W,H)=>K('prim',W*0.75,fy(H),0.9,t,20.66)+K('katniss',W*0.3,fy(H),1.3,t,19.4)+BOX(t,19.6,'KATNISS SE VOLUNTARIA',W*0.5,H*0.1,13,YEL,INK,-3)+CAP(t,20.5,'NO LUGAR DA IRMÃ, A PRIM',10,H-40,W-16)},
   {l:2,bg:['checks','#ffe0a8'],t0:22.3,draw:(t,t0,W,H)=>numero(t,22.5,'74º',W*0.3,H*0.3,60)+K('peeta',W*0.68,fy(H),1.2,t,25.1)+BOX(t,23.4,'JOGOS VORAZES',W*0.5,H*0.7,18,RED,'#fff',3)+CAP(t,24.9,'COM O PEETA',10,H-40,W-16)}]},
 {a:25.7,b:31.8,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['speed','#f6a39f'],t0:25.8,draw:(t,t0,W,H)=>K('katniss',W*0.3,fy(H),1.2,t,25.9)+K('peeta',W*0.7,fy(H),1.2,t,26.0)+BOX(t,26.2,'DESAFIAM',W*0.5,H*0.1,24,RED,'#fff',-3)+CAP(t,27.14,'A CAPITAL',10,H-40,W-16)},
   {l:1,bg:['night','#31485a'],t0:28.2,draw:(t,t0,W,H)=>IW('frutas',t,28.2,W,H,1.1)+CAP(t,28.36,'COMER FRUTINHAS',10,10,W-16,'#fff6b8')+BOX(t,29.2,'VENENOSAS',W*0.5,H*0.9,24,RED,'#fff',3)},
   {l:2,bg:['sun','#bfe8c9'],t0:30.4,draw:(t,t0,W,H)=>trofeu(W*0.5,H*0.6,1.5,t)+BOX(t,30.6,'OS DOIS',W*0.5,H*0.12,28,YEL,INK,-3)+BOX(t,31.28,'SAEM VIVOS',W*0.5,H*0.9,24,GRN,INK,3)}]},
 {a:31.8,b:35.2,mode:'walk',layout:'L2',panels:[
   {bg:['night','#14141c'],t0:31.9,draw:(t,t0,W,H)=>IW('rosa',t,31.9,W,H,1.0)+CAP(t,32.58,'SÓ QUE O PRESIDENTE',10,10,W-20,'#fff6b8')+BOX(t,33.04,'SNOW',W*0.5,H*0.9,36,YEL,INK,-3)},
   {bg:['speed','#f6a39f'],t0:33.6,shake:1,draw:(t,t0,W,H)=>K('snow',W*0.5,fy(H),1.8,t,33.7)+BOX(t,34.18,'NÃO PERDOA',W*0.55,H*0.2,24,RED,'#fff',-3)}]},
 {a:35.2,b:41.8,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['speed','#ffc9c2'],t0:35.3,draw:(t,t0,W,H)=>IW('chamas',t,35.3,W,H,1.0)+BOX(t,35.26,'EM CHAMAS',W*0.5,H*0.12,28,YEL,INK,-3)},
   {l:1,bg:['dots','#d5d9e0'],t0:36.2,draw:(t,t0,W,H)=>K('snow',W*0.3,fy(H),1.3,t,36.3)+K('katniss',W*0.62,fy(H),1.0,t,37.2)+K('peeta',W*0.88,fy(H),1.0,t,37.3)+BOX(t,37.0,'OBRIGA OS DOIS',W*0.5,H*0.1,14,RED,'#fff',-3)+CAP(t,38.02,'A VOLTAR PRA ARENA',10,H-40,W-16)},
   {l:2,bg:['sun','#ffe27a'],t0:38.8,draw:(t,t0,W,H)=>trofeu(W*0.25,H*0.6,0.9,t)+trofeu(W*0.5,H*0.62,0.9,t)+trofeu(W*0.75,H*0.6,0.9,t)+CAP(t,39.58,'COM VENCEDORES',10,10,W-16)+BOX(t,40.32,'DE EDIÇÕES PASSADAS',W*0.5,H*0.88,14,YEL,INK,3)}]},
 {a:41.8,b:47.9,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['speed','#d9c7f2'],t0:41.9,shake:1,draw:(t,t0,W,H)=>IW('arena',t,41.9,W,H,1.0)+CAP(t,42.0,'A KATNISS',10,10,W-16)+SFX(t,42.88,'CRACK!',W*0.5,H*0.9,50,-6,RED,W-30)},
   {l:1,bg:['dots','#cfe6f2'],t0:43.7,draw:(t,t0,W,H)=>K('katniss',W*0.4,fy(H),1.4,t,43.8)+CAP(t,43.72,'É RESGATADA',10,10,W-16)+BOX(t,44.66,'PELOS REBELDES',W*0.5,H*0.9,16,YEL,INK,3)},
   {l:2,bg:['night','#31485a'],t0:45.5,shake:1,draw:(t,t0,W,H)=>IW('explosao',t,45.5,W,H,0.9)+BOX(t,45.66,'DISTRITO 12',W*0.5,H*0.12,22,YEL,INK,-3)+BOX(t,46.76,'DESTRUÍDO',W*0.5,H*0.9,26,RED,'#fff',3)}]},
 {a:47.9,b:54.4,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['sun','#ffc9c2'],t0:48.0,draw:(t,t0,W,H)=>IW('bandeira',t,48.0,W,H,1.0)+BOX(t,48.0,'A REVOLUÇÃO',W*0.5,H*0.1,20,RED,'#fff',-3)+BOX(t,48.62,'COMEÇA',W*0.5,H*0.9,26,YEL,INK,3)},
   {l:1,bg:['checks','#ffe27a'],t0:49.6,draw:(t,t0,W,H)=>CAP(t,49.78,'ESPERANÇA',10,10,W-16)+BOX(t,50.68,'PARTE 1',W*0.5,H*0.5,40,RED,'#fff',-3)},
   {l:2,bg:['night','#14141c'],t0:51.6,draw:(t,t0,W,H)=>IW('tordo',t,51.6,W,H,1.0)+CAP(t,51.76,'A KATNISS VIRA O TORDO',10,10,W-16,'#fff6b8')+BOX(t,53.38,'SÍMBOLO DA REBELIÃO',W*0.5,H*0.9,13,YEL,INK,3)}]},
 {a:54.4,b:58.0,mode:'walk',layout:'L2',panels:[
   {bg:['dots','#ffe0a8'],t0:54.5,draw:(t,t0,W,H)=>IW('jaula',t,54.5,W,H,1.0)+BOX(t,55.06,'O PEETA',W*0.5,H*0.12,24,YEL,INK,-3)+BOX(t,55.48,'CAPTURADO',W*0.5,H*0.9,22,RED,'#fff',3)},
   {bg:['night','#31485a'],t0:56.2,draw:(t,t0,W,H)=>IW('cerebro',t,56.2,W,H,1.0)+CAP(t,56.34,'SOFRE LAVAGEM',10,10,W-16,'#fff6b8')+BOX(t,57.26,'CEREBRAL',W*0.5,H*0.9,28,RED,'#fff',3)}]},
 {a:58.0,b:61.2,mode:'walk',layout:'L2',panels:[
   {bg:['checks','#ffe27a'],t0:58.1,draw:(t,t0,W,H)=>CAP(t,58.3,'NA PARTE',14,12,300)+BOX(t,58.54,'DOIS',W*0.5,H*0.5,44,RED,'#fff',-3)},
   {bg:['speed','#f6a39f'],t0:59.3,draw:(t,t0,W,H)=>IW('capital',t,59.3,W,H,1.0)+CAP(t,59.48,'A GUERRA CHEGA',10,10,W-16)+BOX(t,60.32,'À CAPITAL',W*0.5,H*0.9,26,RED,'#fff',3)}]},
 {a:61.2,b:63.2,mode:'walk',layout:'L2',panels:[
   {bg:['dots','#cfe6f2'],t0:61.3,draw:(t,t0,W,H)=>K('prim',W*0.5,fy(H),1.7,t,61.4)+BOX(t,61.54,'A PRIM MORRE',W*0.55,H*0.15,20,YEL,INK,-3)},
   {bg:['night','#14141c'],t0:62.0,shake:1,draw:(t,t0,W,H)=>IW('explosao',t,62.0,W,H,0.9)+BOX(t,62.04,'EXPLOSÃO',W*0.5,H*0.12,28,RED,'#fff',-3)}]},
 {a:63.2,b:69.3,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['speed','#d9c7f2'],t0:63.3,draw:(t,t0,W,H)=>K('katniss',W*0.5,fy(H),1.5,t,63.4)+CAP(t,63.34,'A KATNISS, NO ÚLTIMO MOMENTO',10,10,W-16)},
   {l:1,bg:['sun','#ffe0a8'],t0:65.0,draw:(t,t0,W,H)=>IW('arco',t,65.0,W,H,1.0)+CAP(t,65.38,'MIRA A FLECHA',10,10,W-16)+BOX(t,66.0,'NA PRESIDENTE REBELDE',W*0.5,H*0.9,13,YEL,INK,3)},
   {l:2,bg:['dots','#d5d9e0'],t0:67.2,draw:(t,t0,W,H)=>K('coin',W*0.5,fy(H),1.5,t,67.36)+BOX(t,67.4,'A COIN',W*0.5,H*0.12,28,RED,'#fff',-3)+BOX(t,68.44,'NÃO NO SNOW',W*0.55,H*0.55,18,YEL,INK,3)}]},
 {a:69.3,b:72.8,mode:'walk',layout:'L2',panels:[
   {bg:['dots','#cfe6f2'],t0:69.4,draw:(t,t0,W,H)=>CAP(t,69.52,'QUEM DIRIA?',14,12,300)+interro(W*0.5,H*0.78,1.5,t)},
   {bg:['speed','#ffe0a8'],t0:70.0,draw:(t,t0,W,H)=>K('snow',W*0.3,fy(H),1.4,t,70.2)+K('coin',W*0.72,fy(H),1.4,t,70.98)+BOX(t,70.98,'DOIS PRESIDENTES',W*0.55,H*0.12,14,RED,'#fff',-3)}]},
 {a:72.8,b:76.9,mode:'walk',layout:'L2',panels:[
   {bg:['sun','#fff6b8'],t0:72.9,draw:(t,t0,W,H)=>CAP(t,72.94,'A SAGA TERMINA',14,12,300)+trofeu(W*0.5,H*0.8,1.4,t)},
   {bg:['dots','#bfe8c9'],t0:74.0,draw:(t,t0,W,H)=>K('katniss',W*0.3,fy(H),1.5,t,74.1)+K('peeta',W*0.7,fy(H),1.5,t,74.64)+BOX(t,75.04,'JUNTOS',W*0.5,H*0.12,28,YEL,INK,-3)+BOX(t,76.12,'EM PAZ',W*0.5,H*0.5,30,GRN,INK,3)}]},
 {a:76.9,b:84.5,mode:'walk',layout:'L2',panels:[
   {bg:['checks','#ffe27a'],t0:77.0,draw:(t,t0,W,H)=>CAP(t,77.02,'E AGORA',14,12,300)+BOX(t,77.82,'COMO TUDO CONVERSA',W*0.5,H*0.5,20,RED,'#fff',-3)},
   {bg:['night','#31485a'],t0:79.2,draw:(t,t0,W,H)=>IW('tordo',t,79.2,W,H,0.9)+CAP(t,79.66,'AMANHECER DA COLHEITA',10,10,W-16,'#fff6b8')+calend(W*0.3,H*0.78,0.6,t,80.66,'-24')+BOX(t,81.9,'ANOS ANTES',W*0.65,H*0.8,18,YEL,INK,3)+CAP(t,82.46,'NOS 50º JOGOS',10,H-40,W-16)}]},
 {a:84.5,b:88.6,mode:'walk',layout:'L2',panels:[
   {bg:['dots','#d9c7f2'],t0:84.6,draw:(t,t0,W,H)=>K('haymitch',W*0.5,fy(H),1.6,t,84.9)+CAP(t,84.66,'O PROTAGONISTA',14,12,300)+BOX(t,85.5,'JOVEM HAYMITCH',W*0.55,H*0.3,16,YEL,INK,-3)},
   {bg:['sun','#ffe0a8'],t0:86.4,draw:(t,t0,W,H)=>IW('garrafa',t,86.4,W,H,1.0)+CAP(t,86.5,'AQUELE MENTOR BÊBADO',10,10,W-16)+BOX(t,87.58,'DOS FILMES',W*0.5,H*0.9,22,RED,'#fff',3)}]},
 {a:88.6,b:92.4,mode:'walk',layout:'L2',panels:[
   {bg:['night','#14141c'],t0:88.7,draw:(t,t0,W,H)=>IW('sorteio',t,88.7,W,H,1.0)+BOX(t,88.88,'É SORTEADO',W*0.5,H*0.12,24,YEL,INK,-3)},
   {bg:['speed','#f6a39f'],t0:90.3,draw:(t,t0,W,H)=>CAP(t,90.48,'TENTA SABOTAR',14,12,300)+IW('explosao',t,90.7,W,H,0.6,0,40)+BOX(t,91.14,'TUDO',W*0.5,H*0.85,30,RED,'#fff',3)}]},
 {a:92.4,b:96.9,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['night','#31485a'],t0:92.5,draw:(t,t0,W,H)=>K('snow',W*0.5,fy(H),1.5,t,92.8)+BOX(t,92.8,'O SNOW CASTIGA',W*0.55,H*0.1,14,RED,'#fff',-3)},
   {l:1,bg:['dots','#d5d9e0'],t0:93.4,draw:(t,t0,W,H)=>IW('coracao',t,93.4,W,H,0.9)+CAP(t,93.48,'MATA A FAMÍLIA',10,10,W-16,'#fff6b8')+CAP(t,94.72,'E A NAMORADA',10,H-40,W-16)},
   {l:2,bg:['sun','#ffc9c2'],t0:95.4,draw:(t,t0,W,H)=>K('lenore',W*0.5,fy(H),1.5,t,95.5)+BOX(t,95.82,'LENORE DOVE',W*0.55,H*0.12,18,YEL,INK,-3)}]},
 {a:96.9,b:101.3,mode:'walk',layout:'L2',panels:[
   {bg:['night','#31485a'],t0:97.0,draw:(t,t0,W,H)=>IW('coracao',t,97.0,W,H,0.8)+CAP(t,97.06,'QUANDO ELA MORRE',10,10,W-16,'#fff6b8')+BOX(t,98.28,'ELE PROMETE',W*0.5,H*0.9,26,RED,'#fff',3)},
   {bg:['checks','#ffe27a'],t0:99.4,draw:(t,t0,W,H)=>IW('corrente',t,99.4,W,H,1.0)+BOX(t,99.56,'É AÍ QUE',W*0.5,H*0.12,24,YEL,INK,-3)+BOX(t,100.38,'SE LIGA',W*0.5,H*0.9,30,RED,'#fff',3)}]},
 {a:101.3,b:108.3,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['dots','#d9c7f2'],t0:101.4,draw:(t,t0,W,H)=>K('haymitch',W*0.5,fy(H),1.5,t,101.5)+BOX(t,102.04,'CUMPRE A PROMESSA',W*0.55,H*0.1,13,YEL,INK,-3)},
   {l:1,bg:['sun','#cfe6f2'],t0:104.0,draw:(t,t0,W,H)=>K('haymitch',W*0.3,fy(H),1.2,t,104.16)+K('katniss',W*0.7,fy(H),1.2,t,104.62)+BOX(t,104.16,'TREINA A KATNISS',W*0.55,H*0.1,14,RED,'#fff',-3)},
   {l:2,bg:['speed','#bfe8c9'],t0:105.9,draw:(t,t0,W,H)=>trofeu(W*0.5,H*0.55,1.4,t)+CAP(t,106.0,'A GAROTA QUE ACABA',10,10,W-16)+BOX(t,107.46,'COM OS JOGOS',W*0.5,H*0.9,22,GRN,INK,3)}]},
 {a:108.3,b:113.9,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['night','#14141c'],t0:108.4,draw:(t,t0,W,H)=>IW('cobra',t,108.4,W,H,1.0)+CAP(t,108.46,'A BALADA DOS',10,10,W-16,'#fff6b8')+BOX(t,108.88,'PÁSSAROS E SERPENTES',W*0.5,H*0.9,13,YEL,INK,3)},
   {l:1,bg:['dots','#ffc9c2'],t0:110.6,draw:(t,t0,W,H)=>IW('rosa',t,110.6,W,H,1.0)+CAP(t,110.7,'MOSTRA A ORIGEM',10,10,W-16)+BOX(t,111.52,'DO SNOW',W*0.5,H*0.9,28,RED,'#fff',3)},
   {l:2,bg:['sun','#ffe0a8'],t0:111.9,draw:(t,t0,W,H)=>K('snowj',W*0.5,fy(H),1.6,t,112.0)+BOX(t,112.32,'CORIOLANUS',W*0.55,H*0.12,18,YEL,INK,-3)}]},
 {a:113.9,b:116.1,mode:'walk',layout:'L2',panels:[
   {bg:['checks','#ffe27a'],t0:114.0,draw:(t,t0,W,H)=>CAP(t,114.08,'QUAL DESSAS',14,12,300)+interro(W*0.5,H*0.75,1.3,t)},
   {bg:['sun','#fff6b8'],t0:114.8,draw:(t,t0,W,H)=>trofeu(W*0.5,H*0.7,1.3,t)+BOX(t,114.94,'SUA FAVORITA?',W*0.55,H*0.2,22,RED,'#fff',-3)}]},
 {a:116.1,b:120.5,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['dots','#ffe27a'],t0:116.2,draw:(t,t0,W,H)=>BOX(t,116.32,'CONTA NOS',W*0.5,H*0.3,26,YEL,INK,-3)+BOX(t,116.8,'COMENTÁRIOS',W*0.5,H*0.65,22,GRN,INK,3)},
   {l:1,bg:['speed','#d9c7f2'],t0:117.5,draw:(t,t0,W,H)=>CAP(t,117.64,'CURTA ESSE VÍDEO',10,10,W-16)+BOX(t,118.3,'PARA NÃO PERDER',W*0.5,H*0.55,16,YEL,INK,-3)},
   {l:2,bg:['sun','#bfe8c9'],t0:119.1,draw:(t,t0,W,H)=>BOX(t,119.12,'O PRÓXIMO',W*0.5,H*0.35,24,RED,'#fff',-3)+BOX(t,119.48,'RABISCO',W*0.5,H*0.7,26,YEL,INK,3)}]},
 {a:120.5,b:123.4,mode:'walk',layout:'L2',panels:[
   {bg:['night','#14141c'],t0:120.6,draw:(t,t0,W,H)=>IW('tordo',t,120.6,W,H,1.1)},
   {bg:['sun','#ffe27a'],t0:120.7,draw:(t,t0,W,H)=>CAP(t,120.72,'QUE A SORTE ESTEJA',14,12,330)+BOX(t,121.56,'SEMPRE',W*0.5,H*0.45,28,YEL,INK,-3)+BOX(t,122.24,'AO SEU FAVOR',W*0.5,H*0.75,24,RED,'#fff',3)}]},
]};
