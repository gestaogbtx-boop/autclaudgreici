window.EPD={title:'TERROR 2026: TRÊS SUSTOS',OUT:150.4,introEnd:2.5,segs:[
 {a:0,b:2.3,mode:'walk',layout:'L1',panels:[{bg:['dots','#ffe27a'],draw:()=>''}]},
 {a:2.3,b:7.7,mode:'walk',layout:'L2',panels:[
   {bg:['night','#31485a'],t0:2.4,draw:(t,t0,W,H)=>CAP(t,2.52,'SERÁ QUE VOCÊ TEM CORAGEM',10,10,W-16,'#fff6b8')+K('clark',W*0.5,fy(H),1.4,t,3.0)+BOX(t,3.56,'DE ASSISTIR',W*0.5,H*0.3,20,YEL,INK,-3)},
   {bg:['night','#14141c'],t0:5.3,draw:(t,t0,W,H)=>IW('escuro',t,5.3,W,H,1.1)+BOX(t,5.46,'SOZINHO',W*0.5,H*0.12,28,YEL,INK,-3)+BOX(t,6.5,'NO ESCURO?',W*0.5,H*0.9,26,RED,'#fff',3)}]},
 {a:7.7,b:13.4,mode:'walk',layout:'L2',panels:[
   {bg:['dots','#ffe27a'],t0:7.8,draw:(t,t0,W,H)=>IW('lampada',t,7.8,W,H,1.0)+BOX(t,8.16,'APAGA A LUZ',W*0.5,H*0.12,24,RED,'#fff',-3)},
   {bg:['night','#31485a'],t0:9.3,draw:(t,t0,W,H)=>CAP(t,9.34,'HOJE O TERROR DOMINOU',10,10,W-16,'#fff6b8')+grana(W*0.5,H*0.55,1.1,t,10.92)+BOX(t,10.92,'AS BILHETERIAS',W*0.5,H*0.8,18,YEL,INK,3)+BOX(t,11.72,'DE 2026',W*0.5,H*0.93,20,RED,'#fff',-3)}]},
 {a:13.4,b:16.6,mode:'walk',layout:'L2',panels:[
   {bg:['speed','#d9c7f2'],t0:13.5,draw:(t,t0,W,H)=>IW('camera',t,13.5,W,H,0.85,0,10)+BOX(t,13.46,'TRÊS',W*0.5,H*0.12,32,RED,'#fff',-3)+BOX(t,13.8,'FILMES',W*0.5,H*0.9,28,YEL,INK,3)},
   {bg:['speed','#f6a39f'],t0:14.6,shake:1,draw:(t,t0,W,H)=>K('clark',W*0.3,fy(H),1.1,t,14.7)+CAP(t,14.76,'JÁ AVISO...',14,12,300)+SFX(t,15.46,'SPOILER!',W*0.6,H*0.6,60,-4,RED,W-30)}]},
 {a:16.6,b:22.5,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['sun','#e8d56a'],t0:16.7,draw:(t,t0,W,H)=>numero(t,16.8,'3º',W*0.22,H*0.3,70)+IW('backrooms',t,16.9,W,H,0.95)+BOX(t,17.64,'BACKROOMS',W*0.5,H*0.9,22,RED,'#fff',3)},
   {l:1,bg:['dots','#cfe6f2'],t0:18.5,draw:(t,t0,W,H)=>IW('camera',t,18.5,W,H,1.0)+CAP(t,18.64,'A ESTREIA DO YOUTUBER',10,10,W-16)+BOX(t,19.52,'KANE PARSONS',W*0.5,H*0.9,18,YEL,INK,3)},
   {l:2,bg:['night','#14141c'],t0:20.5,draw:(t,t0,W,H)=>clap(W*0.5,H*0.4,1.0,t)+CAP(t,20.72,'NO CINEMA PELA',10,10,W-16,'#fff6b8')+BOX(t,21.48,'A24',W*0.5,H*0.85,36,YEL,INK,3)}]},
 {a:22.5,b:30.9,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['checks','#bfe8c9'],t0:22.6,draw:(t,t0,W,H)=>grana(W*0.5,H*0.55,1.2,t,23.06)+BOX(t,23.42,'81 MILHÕES',W*0.5,H*0.12,20,RED,'#fff',-3)+CAP(t,24.82,'DE DÓLARES',10,H-40,W-16)},
   {l:1,bg:['dots','#cfe6f2'],t0:25.1,draw:(t,t0,W,H)=>IW('globo',t,25.2,W,H,0.85,0,0)+CAP(t,25.2,'SÓ NO PRIMEIRO',10,10,W-16)+BOX(t,26.16,'FIM DE SEMANA',W*0.5,H*0.9,16,YEL,INK,-3)},
   {l:2,bg:['sun','#fff6b8'],t0:27.6,draw:(t,t0,W,H)=>trofeu(W*0.5,H*0.6,1.4,t)+BOX(t,28.18,'MAIOR ESTREIA',W*0.5,H*0.12,18,RED,'#fff',-3)+CAP(t,29.1,'DA HISTÓRIA DA A24',10,H-40,W-16)}]},
 {a:30.9,b:35.2,mode:'walk',layout:'L2',panels:[
   {bg:['dots','#d5d9e0'],t0:31.0,draw:(t,t0,W,H)=>IW('tomate',t,31.0,W,H,1.0)+CAP(t,31.26,'A CRÍTICA FICOU COM',10,10,W-16)},
   {bg:['checks','#ffe27a'],t0:32.0,draw:(t,t0,W,H)=>IW('estrelas',t,32.0,W,H,0.9,0,-10)+BOX(t,32.06,'88%',W*0.5,H*0.2,40,RED,'#fff',-3)+BOX(t,33.66,'ROTTEN TOMATOES',W*0.5,H*0.92,14,YEL,INK,3)}]},
 {a:35.2,b:40.2,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['dots','#cfe6f2'],t0:35.3,draw:(t,t0,W,H)=>K('clark',W*0.3,fy(H),1.2,t,35.42)+K('mary',W*0.72,fy(H),1.2,t,36.4)+BOX(t,35.42,'CLARK CONTA',W*0.5,H*0.1,18,YEL,INK,-3)+CAP(t,36.14,'PRA TERAPEUTA MARY',10,H-40,W-16)},
   {l:1,bg:['sun','#e8d56a'],t0:37.6,draw:(t,t0,W,H)=>IW('backrooms',t,37.6,W,H,0.95)+CAP(t,37.86,'SOBRE OS BACKROOMS',10,10,W-16)},
   {l:2,bg:['night','#14141c'],t0:38.7,draw:(t,t0,W,H)=>CAP(t,38.9,'E DESAPARECE',10,10,W-16,'#fff6b8')+interro(W*0.5,H*0.7,1.4,t)}]},
 {a:40.2,b:46.0,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['dots','#d9c7f2'],t0:40.3,draw:(t,t0,W,H)=>K('clark',W*0.3,fy(H),1.2,t,40.48)+K('clarkp',W*0.72,fy(H),1.2,t,42.4)+CAP(t,41.28,'O CLARK CURADO TENTA CONVENCER',10,10,W-16)},
   {l:1,bg:['speed','#f6a39f'],t0:43.2,shake:1,draw:(t,t0,W,H)=>K('clarkp',W*0.5,fy(H),1.5,t,43.38)+BOX(t,43.38,'O PIRATA',W*0.5,H*0.1,20,RED,'#fff',-3)+SFX(t,43.68,'MATA ELE',W*0.5,H*0.6,60,-4,RED,W-30)},
   {l:2,bg:['night','#31485a'],t0:44.6,draw:(t,t0,W,H)=>K('mary',W*0.5,fy(H),1.5,t,45.4)+CAP(t,44.76,'E VAI ATRÁS DA',10,10,W-16,'#fff6b8')+BOX(t,45.4,'MARY',W*0.5,H*0.3,26,YEL,INK,3)}]},
 {a:46.0,b:53.3,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['dots','#ffc9c2'],t0:46.1,draw:(t,t0,W,H)=>CAP(t,46.26,'A PERSEGUIÇÃO TERMINA',10,10,W-16)+BOX(t,47.28,'NUM BACKROOMS',W*0.5,H*0.9,16,RED,'#fff',3)+K('mary',W*0.5,fy(H)-20,1.0,t,46.5)},
   {l:1,bg:['checks','#ffe27a'],t0:48.0,draw:(t,t0,W,H)=>IW('sofa',t,48.0,W,H,0.95)+CAP(t,48.32,'DENTRO DA LOJA',10,10,W-16)+BOX(t,48.92,'DE MÓVEIS',W*0.5,H*0.9,22,YEL,INK,3)},
   {l:2,bg:['night','#14141c'],t0:50.2,draw:(t,t0,W,H)=>IW('backrooms',t,50.2,W,H,0.9)+CAP(t,50.62,'OS BACKROOMS SE ADAPTAM',10,10,W-16,'#fff6b8')+BOX(t,52.12,'ÀS MEMÓRIAS DELA',W*0.5,H*0.92,14,RED,'#fff',3)}]},
 {a:53.3,b:59.0,mode:'walk',layout:'L2',panels:[
   {bg:['speed','#d9c7f2'],t0:53.4,draw:(t,t0,W,H)=>IW('camera',t,53.4,W,H,0.85,0,0)+BOX(t,53.58,'FINAL ABERTO',W*0.5,H*0.12,22,RED,'#fff',-3)+BOX(t,55.6,'SEM EXPLICAR',W*0.5,H*0.92,20,YEL,INK,3)},
   {bg:['night','#31485a'],t0:56.0,draw:(t,t0,W,H)=>interro(W*0.5,H*0.55,1.6,t)+CAP(t,56.02,'PARECE QUE ELE TAMBÉM',10,10,W-16,'#fff6b8')+BOX(t,57.62,'ESTÁ PERDIDO LÁ',W*0.5,H*0.92,16,YEL,INK,3)}]},
 {a:59.0,b:66.6,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['night','#14141c'],t0:59.1,draw:(t,t0,W,H)=>numero(t,59.24,'2º',W*0.22,H*0.3,70)+IW('capital',t,59.3,W,H,0.9)+BOX(t,59.98,'RESIDENT EVIL',W*0.5,H*0.9,16,RED,'#fff',3)},
   {l:1,bg:['dots','#cfe6f2'],t0:60.8,draw:(t,t0,W,H)=>IW('camera',t,60.9,W,H,0.85,0,5)+CAP(t,61.06,'DO DIRETOR',10,10,W-16)+BOX(t,61.36,'ZACH CREGGER',W*0.5,H*0.92,16,YEL,INK,-3)},
   {l:2,bg:['checks','#bfe8c9'],t0:62.2,draw:(t,t0,W,H)=>grana(W*0.5,H*0.5,1.1,t,62.66)+BOX(t,62.82,'60 MILHÕES',W*0.5,H*0.12,20,RED,'#fff',-3)+CAP(t,64.94,'MAIOR ESTREIA DA FRANQUIA',10,H-40,W-16)}]},
 {a:66.6,b:74.4,mode:'walk',layout:'L2',panels:[
   {bg:['dots','#d5d9e0'],t0:66.7,draw:(t,t0,W,H)=>IW('tomate',t,66.7,W,H,0.95)+CAP(t,66.82,'A CRÍTICA DEU ENTRE',10,10,W-16)+BOX(t,67.56,'95% E 97%',W*0.5,H*0.9,26,RED,'#fff',3)},
   {bg:['sun','#fff6b8'],t0:71.5,draw:(t,t0,W,H)=>trofeu(W*0.5,H*0.6,1.3,t)+CAP(t,71.64,'A MELHOR NOTA DE UMA',10,10,W-16)+BOX(t,72.86,'ADAPTAÇÃO DE VIDEOGAME',W*0.5,H*0.92,12,YEL,INK,3)}]},
 {a:74.4,b:79.3,mode:'walk',layout:'L2',panels:[
   {bg:['dots','#ffe0a8'],t0:74.5,draw:(t,t0,W,H)=>K('brian',W*0.5,fy(H),1.6,t,74.64)+BOX(t,74.64,'O BRIAN',W*0.5,H*0.1,22,YEL,INK,-3)+CAP(t,75.24,'SÓ UM ENTREGADOR',10,H*0.3,W-16)},
   {bg:['night','#31485a'],t0:76.3,draw:(t,t0,W,H)=>IW('capital',t,76.3,W,H,1.0)+CAP(t,76.32,'CAI NUMA CORRIDA PRA SOBREVIVER',10,10,W-16,'#fff6b8')+BOX(t,78.2,'RACCOON CITY',W*0.5,H*0.92,20,RED,'#fff',3)}]},
 {a:79.3,b:82.5,mode:'walk',layout:'L2',panels:[
   {bg:['speed','#f6a39f'],t0:79.4,draw:(t,t0,W,H)=>K('brian',W*0.5,fy(H),1.5,t,80.4)+BOX(t,80.4,'O HERÓI VIRA',W*0.5,H*0.12,22,YEL,INK,-3)},
   {bg:['night','#14141c'],t0:81.0,shake:1,draw:(t,t0,W,H)=>IW('explosao',t,81.0,W,H,0.8)+BOX(t,81.08,'ARQUITETO',W*0.5,H*0.12,22,RED,'#fff',-3)+CAP(t,81.88,'DA DESTRUIÇÃO',10,H-40,W-16,'#fff6b8')}]},
 {a:82.5,b:89.3,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['night','#31485a'],t0:82.6,draw:(t,t0,W,H)=>IW('monstro',t,82.6,W,H,0.95)+CAP(t,83.12,'DEVORA O CORPO',10,10,W-16,'#fff6b8')+BOX(t,84.24,'DO CIENTISTA',W*0.5,H*0.92,18,RED,'#fff',3)},
   {l:1,bg:['speed','#f6a39f'],t0:85.2,shake:1,draw:(t,t0,W,H)=>IW('monstro',t,85.3,W,H,1.0,0,5)+SFX(t,85.5,'RAAAH!',W*0.5,H*0.2,52,-5,RED,W-30)},
   {l:2,bg:['night','#14141c'],t0:86.4,draw:(t,t0,W,H)=>IW('capital',t,86.4,W,H,0.95)+IW('chamas',t,87.0,W,H,0.5,0,-60)+CAP(t,86.7,'RACCOON CITY',10,10,W-16,'#fff6b8')+BOX(t,88.22,'EM CHAMAS',W*0.5,H*0.92,22,RED,'#fff',3)}]},
 {a:89.3,b:93.6,mode:'walk',layout:'L2',panels:[
   {bg:['dots','#ffe0a8'],t0:89.4,draw:(t,t0,W,H)=>IW('caixa',t,89.4,W,H,1.0)+BOX(t,89.5,'O ENTREGADOR CHEGOU',W*0.55,H*0.12,14,YEL,INK,-3)},
   {bg:['night','#31485a'],t0:90.7,draw:(t,t0,W,H)=>IW('capital',t,90.8,W,H,0.85,0,0)+CAP(t,90.96,'A CIDADE NUNCA MAIS',10,10,W-16,'#fff6b8')+BOX(t,91.74,'RECEBEU NADA',W*0.5,H*0.92,22,RED,'#fff',-3)}]},
 {a:93.6,b:99.0,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['sun','#ffe27a'],t0:93.7,draw:(t,t0,W,H)=>numero(t,93.82,'1º',W*0.22,H*0.3,80)+IW('salgueiro',t,93.9,W,H,0.9)+BOX(t,94.58,'OBSESSÃO',W*0.5,H*0.92,24,RED,'#fff',3)},
   {l:1,bg:['dots','#cfe6f2'],t0:95.4,draw:(t,t0,W,H)=>IW('camera',t,95.4,W,H,0.85,0,5)+CAP(t,95.32,'DE',10,10,W-16)+BOX(t,95.56,'CURRY BARKER',W*0.5,H*0.92,16,YEL,INK,-3)},
   {l:2,bg:['checks','#bfe8c9'],t0:96.7,draw:(t,t0,W,H)=>grana(W*0.5,H*0.55,0.9,t,97.38)+CAP(t,96.82,'CUSTOU SÓ',10,10,W-16)+BOX(t,97.38,'750 MIL',W*0.5,H*0.9,26,RED,'#fff',3)}]},
 {a:99.0,b:106.3,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['dots','#cfe6f2'],t0:99.1,draw:(t,t0,W,H)=>IW('globo',t,99.1,W,H,0.9)+CAP(t,99.8,'PASSOU DE',10,10,W-16)+BOX(t,100.32,'420 MILHÕES',W*0.5,H*0.92,18,RED,'#fff',3)},
   {l:1,bg:['night','#14141c'],t0:102.9,draw:(t,t0,W,H)=>CAP(t,103.22,'O TERROR ORIGINAL',10,10,W-16,'#fff6b8')+interro(W*0.5,H*0.65,1.0,t)},
   {l:2,bg:['sun','#fff6b8'],t0:104.4,draw:(t,t0,W,H)=>trofeu(W*0.5,H*0.6,1.4,t)+BOX(t,104.54,'MAIS LUCRATIVO',W*0.5,H*0.12,16,YEL,INK,-3)+CAP(t,105.26,'DO SÉCULO',10,H-40,W-16)}]},
 {a:106.3,b:110.5,mode:'walk',layout:'L2',panels:[
   {bg:['dots','#d5d9e0'],t0:106.4,draw:(t,t0,W,H)=>IW('tomate',t,106.4,W,H,0.95)+CAP(t,106.48,'A CRÍTICA DEU CERCA DE',10,10,W-16)},
   {bg:['checks','#ffe27a'],t0:107.4,draw:(t,t0,W,H)=>IW('estrelas',t,107.4,W,H,1.0)+BOX(t,107.44,'95% A 97%',W*0.5,H*0.88,28,RED,'#fff',-3)}]},
 {a:110.5,b:119.9,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['sun','#bfe8c9'],t0:110.6,draw:(t,t0,W,H)=>IW('salgueiro',t,110.6,W,H,0.95)+K('bear',W*0.2,fy(H),0.9,t,110.94)+BOX(t,112.3,'REALIZA UM DESEJO',W*0.55,H*0.1,13,YEL,INK,-3)},
   {l:1,bg:['night','#31485a'],t0:113.4,draw:(t,t0,W,H)=>K('nick',W*0.5,fy(H),1.4,t,113.88)+K('bear',W*0.2,fy(H),0.8,t,113.9)+BOX(t,114.4,'NICK FICA OBCECADA',W*0.55,H*0.1,13,RED,'#fff',-3)},
   {l:2,bg:['speed','#f6a39f'],t0:116.0,shake:1,draw:(t,t0,W,H)=>IW('explosao',t,116.0,W,H,0.7)+CAP(t,116.1,'A MALDIÇÃO TRANSFORMA',10,10,W-16)+BOX(t,117.64,'O CONTROLE EM ALGO',W*0.5,H*0.8,12,YEL,INK,-3)+BOX(t,118.54,'DESTRUTIVO',W*0.5,H*0.93,20,RED,'#fff',3)}]},
 {a:119.9,b:125.9,mode:'walk',layout:'L2',panels:[
   {bg:['sun','#fff6b8'],t0:120.0,draw:(t,t0,W,H)=>IW('salgueiro',t,120.0,W,H,0.95)+BOX(t,120.84,'MALDIÇÃO QUEBRADA',W*0.55,H*0.1,14,GRN,INK,-3)},
   {bg:['night','#31485a'],t0:122.3,draw:(t,t0,W,H)=>K('nick',W*0.5,fy(H),1.6,t,122.66)+CAP(t,123.16,'MAS A NICK PRECISA LIDAR',10,10,W-16,'#fff6b8')+BOX(t,124.26,'COM O QUE FEZ',W*0.5,H*0.3,18,RED,'#fff',-3)}]},
 {a:125.9,b:129.0,mode:'walk',layout:'L2',panels:[
   {bg:['dots','#d9c7f2'],t0:126.0,draw:(t,t0,W,H)=>IW('camera',t,126.0,W,H,0.85,0,5)+CAP(t,126.1,'O DIRETOR DIZ',10,10,W-16)+BOX(t,126.98,'PROVAVELMENTE',W*0.5,H*0.92,16,YEL,INK,-3)},
   {bg:['night','#14141c'],t0:127.9,draw:(t,t0,W,H)=>IW('algemas',t,127.9,W,H,1.0)+BOX(t,128.18,'VAI PRESA',W*0.5,H*0.12,28,RED,'#fff',-3)}]},
 {a:129.0,b:134.2,mode:'walk',layout:'L2',panels:[
   {bg:['night','#31485a'],t0:129.1,draw:(t,t0,W,H)=>clap(W*0.5,H*0.35,0.9,t)+CAP(t,129.04,'GRAVARAM ATÉ UM FINAL',10,10,W-16,'#fff6b8')+BOX(t,130.52,'ONDE OS DOIS MORREM',W*0.55,H*0.75,13,RED,'#fff',-3)},
   {bg:['dots','#ffe27a'],t0:131.6,draw:(t,t0,W,H)=>IW('rosto2',t,131.7,W,H,0.9,0,5)+CAP(t,131.82,'MAS DEIXARAM DE FORA',10,10,W-16)+BOX(t,133.08,'AINDA BEM, NÉ?',W*0.5,H*0.92,18,GRN,INK,-3)}]},
 {a:134.2,b:139.0,mode:'walk',layout:'L2',panels:[
   {bg:['sun','#fff6b8'],t0:134.3,draw:(t,t0,W,H)=>trofeu(W*0.5,H*0.65,1.3,t)+BOX(t,134.24,'PRÊMIOS?',W*0.5,H*0.12,28,YEL,INK,-3)},
   {bg:['dots','#cfe6f2'],t0:135.0,draw:(t,t0,W,H)=>IW('estrelas',t,135.0,W,H,0.8,0,0)+BOX(t,135.04,'NENHUM DOS TRÊS',W*0.5,H*0.12,16,RED,'#fff',-3)+BOX(t,137.82,'MAL COMEÇOU',W*0.5,H*0.9,20,YEL,INK,3)}]},
 {a:139.0,b:143.5,mode:'walk',layout:'L2',panels:[
   {bg:['dots','#ffe27a'],t0:139.1,draw:(t,t0,W,H)=>CAP(t,139.22,'E VOCÊ?',14,12,300)+interro(W*0.5,H*0.75,1.3,t)},
   {bg:['night','#14141c'],t0:140.0,draw:(t,t0,W,H)=>IW('escuro',t,140.0,W,H,1.0)+CAP(t,140.02,'QUAL TERIA CORAGEM DE VER',10,10,W-16,'#fff6b8')+BOX(t,141.92,'SOZINHO NO ESCURO?',W*0.55,H*0.92,14,RED,'#fff',3)}]},
 {a:143.5,b:147.9,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['sun','#bfe8c9'],t0:143.6,draw:(t,t0,W,H)=>IW('celular',t,143.7,W,H,0.8,0,0)+BOX(t,143.82,'CONTA NOS',W*0.5,H*0.12,22,GRN,INK,-3)+BOX(t,143.92,'COMENTÁRIOS!',W*0.5,H*0.92,16,YEL,INK,3)},
   {l:1,bg:['dots','#ffe27a'],t0:144.9,draw:(t,t0,W,H)=>IW('coracao',t,145.0,W,H,0.85,0,0)+CAP(t,145.28,'CURTA ESSE VÍDEO',10,10,W-16)+BOX(t,146.06,'PARA NÃO PERDER',W*0.5,H*0.92,14,RED,'#fff',-3)},
   {l:2,bg:['speed','#d9c7f2'],t0:146.4,draw:(t,t0,W,H)=>K('clark',W*0.5,fy(H),1.1,t,146.5)+BOX(t,146.5,'O PRÓXIMO',W*0.5,H*0.12,20,YEL,INK,-3)+BOX(t,147.04,'RABISCO',W*0.5,H*0.3,26,RED,'#fff',3)}]},
 {a:147.9,b:150.4,mode:'walk',layout:'L2',panels:[
   {bg:['night','#14141c'],t0:148.0,draw:(t,t0,W,H)=>IW('escuro',t,148.0,W,H,1.0)+CAP(t,147.96,'QUE O PRÓXIMO SUSTO',10,10,W-16,'#fff6b8')},
   {bg:['speed','#f6a39f'],t0:148.9,shake:1,draw:(t,t0,W,H)=>BOX(t,149.04,'JÁ ESTÁ',W*0.5,H*0.35,28,YEL,INK,-3)+BOX(t,149.3,'VINDO!',W*0.5,H*0.7,38,RED,'#fff',3)}]},
]};
