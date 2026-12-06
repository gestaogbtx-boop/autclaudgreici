const fy=H=>H-14;
window.EPD={title:'QUARTETO FANTÁSTICO',OUT:80.5,selo:'#cfe6f2',segs:[
 {a:0,b:7.4,mode:'walk',layout:'L1',panels:[{bg:['sun','#bcd6f5'],draw:(t,t0,W,H)=>{let s=CAP(t,2.9,'NO EPISÓDIO DE HOJE',16,14,300,'#fff6b8');
   s+=BURST(W/2,H*0.4,W*0.42,'#fff6b8',t,3.9)+G(P(t,3.9),W/2,H*0.4,T(W/2,H*0.4-8,fit('QUARTETO',W-80,64),INK,'QUARTETO','middle','stroke="#fff" stroke-width="10" paint-order="stroke"')+T(W/2,H*0.4+42,fit('FANTÁSTICO',W-80,52),'#3f7fd0','FANTÁSTICO','middle','stroke="#fff" stroke-width="9" paint-order="stroke"'))+BOX(t,5.2,'PRIMEIROS PASSOS',W/2,H*0.62,30,YEL,INK,-3);
   ['reed','sue','johnny','ben'].forEach((n,i)=>s+=K(n,W*(0.14+i*0.24),fy(H),1.35,t,4.4+i*0.2));return s}}]},
 {a:7.4,b:11.3,mode:'walk',layout:'L2',panels:[
   {bg:['dots','#d5d9e0'],t0:7.5,draw:(t,t0,W,H)=>CAP(t,7.6,'PRIMEIRA COISA',14,12,260)+globo(W*0.5,H*0.55,Math.min(W,H)*0.3,t)+G(P(t,9.2),W/2,H*0.55,T(W/2,H*0.55+50,190,RED,'X','middle','stroke="#fff" stroke-width="12" paint-order="stroke"'))},
   {bg:['night','#31485a'],t0:10.3,draw:(t,t0,W,H)=>SFX(t,10.4,'NÃO É O NOSSO UNIVERSO',W/2,H*0.55,44,-3,'#fff',W-30)}]},
 {a:11.3,b:15.0,mode:'walk',layout:'L2v',panels:[
   {bg:['sun','#ffe0a8'],t0:11.5,draw:(t,t0,W,H)=>globo(W*0.5,H*0.55,Math.min(W,H)*0.3,t)+BOX(t,13.2,'ANOS 60',W*0.5,H*0.2,36,YEL,INK,-4)+CAP(t,11.8,'OUTRA TERRA',10,H-44,W-20,'#fff')},
   {bg:['checks','#cfe6f2'],t0:14.1,draw:(t,t0,W,H)=>carroVoa(lerp(W*1.2,W*0.5,ease((t-14.1)/0.6)),H*0.5,1.5,t)+SFX(t,14.5,'CARRO VOADOR',W*0.5,H*0.2,28,-4,RED,W-16)}]},
 {a:15.0,b:19.0,mode:'walk',layout:'L2',panels:[
   {bg:['night','#31485a'],t0:15.1,draw:(t,t0,W,H)=>foguete(W*0.3,H*0.55,2.0,t)+['reed','sue','johnny','ben'].map((n,i)=>K(n,W*(0.55+i*0.12),fy(H)-i*8,0.8,t,16.0+i*0.15)).join('')+CAP(t,16.0,'4 ASTRONAUTAS',14,12,260)},
   {bg:['sun','#ffe27a'],t0:17.5,draw:(t,t0,W,H)=>['reed','sue','johnny','ben'].map((n,i)=>K(n,W*(0.13+i*0.25),fy(H),1.3,t,17.7+i*0.12)).join('')+SFX(t,18.0,'COM PODERES!',W*0.5,H*0.2,40,-4,RED,W-20)}]},
 {a:19.0,b:26.0,mode:'walk',layout:'L4',panels:[
   {bg:['speed','#bcd6f5'],t0:19.2,draw:(t,t0,W,H)=>K('reed',W*0.4,fy(H),1.6,t,19.4)+CAP(t,19.6,'REED ESTICA',10,10,W-20)+SFX(t,19.9,'BOING!',W*0.74,H*0.3,34,8,'#3f7fd0',150)},
   {bg:['dots','#e6eaee'],t0:20.4,draw:(t,t0,W,H)=>K('sue',W*0.5,fy(H),2.0,t,20.7)+CAP(t,20.7,'SUE FICA INVISÍVEL',10,10,W-20)},
   {bg:['night','#2a2a33'],t0:22.2,draw:(t,t0,W,H)=>K('johnny',W*0.5,fy(H),2.0,t,22.5)+CAP(t,22.5,'JOHNNY PEGA FOGO',10,10,W-20)+SFX(t,22.9,'FWOOSH!',W*0.76,H*0.5,30,10,'#f59a23',150)},
   {bg:['dots','#f6c98f'],t0:23.9,draw:(t,t0,W,H)=>K('ben',W*0.5,fy(H),2.0,t,24.4)+CAP(t,24.4,'BEN VIRA PEDRA',10,10,W-20)+SFX(t,25.3,'POW!',W*0.78,H*0.55,36,-8,RED,120)}]},
 {a:26.0,b:28.2,mode:'walk',layout:'L1',panels:[{bg:['sun','#ffc9c2'],draw:(t,t0,W,H)=>['reed','sue','johnny','ben'].map((n,i)=>K(n,W*(0.14+i*0.24),fy(H),1.5,t,26.1+i*0.08)).join('')+coracoes(W*0.5,H*0.5,t,6)+SFX(t,26.9,'QUERIDINHOS!',W*0.5,H*0.2,50,-4,RED,W-20)}]},
 {a:28.2,b:30.0,mode:'walk',layout:'L1',panels:[{bg:['dots','#ffe27a'],draw:(t,t0,W,H)=>K('sue',W*0.4,fy(H),2.3,t,28.4)+G(P(t,29.0),W*0.65,H*0.5,`<circle cx="${W*0.65}" cy="${H*0.5}" r="40" fill="#fff" stroke-width="4"/><circle cx="${W*0.65}" cy="${H*0.5-52}" r="18" fill="${SKIN}" stroke-width="4"/>`)+SFX(t,29.3,'GRÁVIDA!',W*0.5,H*0.2,50,-4,PUR,W-20)}]},
 {a:30.0,b:34.5,mode:'walk',layout:'L2',panels:[
   {bg:['night','#31485a'],t0:30.1,draw:(t,t0,W,H)=>K('surfista',lerp(W*1.1,W*0.55,ease((t-31.0)/1.2)),fy(H)-40,1.8,t,31.0)+CAP(t,31.3,'MENSAGEIRA PRATEADA',14,12,320,'#e6eaee')},
   {bg:['speed','#e6eaee'],t0:33.0,draw:(t,t0,W,H)=>G(P(t,33.2),W/2,H*0.5,`<path d="M${W*0.1} ${H*0.2} h${W*0.8} v${H*0.45} h${-W*0.55} l${-W*0.12} ${H*0.2} v${-H*0.2} h${-W*0.13} z" fill="#fff" stroke-width="5"/>`+T(W/2,H*0.5,fit('UM RECADO SIMPLES',W*0.7,34),INK,'UM RECADO SIMPLES'))}]},
 {a:34.5,b:37.5,mode:'walk',layout:'L1',panels:[{bg:['speed','#f6a39f'],shake:1,draw:(t,t0,W,H)=>planetaMordido(W*0.5,H*0.45,Math.min(W,H)*0.28,t,35.9)+K('surfista',W*0.8,fy(H),1.4,t,34.7)+SFX(t,36.2,'DEVORADO!',W*0.5,H*0.9,52,-5,RED,W-20)+CAP(t,34.9,'O PLANETA DE VOCÊS...',14,12,330)}]},
 {a:37.5,b:40.3,mode:'page',layout:'L2',panels:[
   {bg:['x','#fff'],t0:37.6,draw:(t,t0,W,H)=>linkonPanel('manga','shock',t,W,H)+SFX(t,38.2,'O FAMINTO!',W*0.5,H*0.9,36,-3,RED,W-30)},
   {bg:['night','#31485a'],t0:38.7,draw:(t,t0,W,H)=>K('galactus',W*0.5,fy(H),1.5,t,39.1)+SFX(t,39.1,'GALACTUS',W*0.5,H*0.18,52,-4,YEL,W-20)}]},
 {a:40.3,b:44.5,mode:'walk',layout:'L2',panels:[
   {bg:['night','#31485a'],t0:40.4,draw:(t,t0,W,H)=>['reed','sue','johnny','ben'].map((n,i)=>K(n,W*(0.1+i*0.12)+t*8%40,fy(H),0.95,t,40.5+i*0.1)).join('')+K('galactus',W*0.8,fy(H),1.1,t,40.8)+CAP(t,41.2,'VÃO NEGOCIAR',14,12,260)},
   {bg:['dots','#c9a8f0'],t0:42.5,draw:(t,t0,W,H)=>K('galactus',W*0.7,fy(H),1.5,t,42.6)+contrato(W*0.3,H*0.5,1.8,t,43.4)+CAP(t,43.3,'UMA PROPOSTA',14,12,260,'#fff')}]},
 {a:44.5,b:47.6,mode:'walk',layout:'L2',panels:[
   {bg:['sun','#ffe27a'],t0:44.6,draw:(t,t0,W,H)=>globo(W*0.28,H*0.5,Math.min(W,H)*0.22,t)+T(W*0.5,H*0.58,60,INK,'=')+K('bebe',W*0.74,fy(H),2.4,t,46.1)+CAP(t,44.9,'POUPA A TERRA',14,12,260)},
   {bg:['dots','#ffc9c2'],t0:46.5,draw:(t,t0,W,H)=>K('bebe',W*0.5,fy(H),3.0,t,46.8)+SFX(t,47.0,'O FRANKLIN!',W*0.5,H*0.18,44,-4,RED,W-20)+coracoes(W*0.5,H*0.78,t,4)}]},
 {a:47.6,b:51.8,mode:'walk',layout:'L2',panels:[
   {bg:['speed','#ffe27a'],t0:47.7,shake:1,draw:(t,t0,W,H)=>['reed','sue','johnny','ben'].map((n,i)=>K(n,W*(0.14+i*0.24),fy(H),1.3,t,47.8+i*0.08)).join('')+SFX(t,48.2,'NÃO!',W*0.5,H*0.22,70,-4,RED,W-30)},
   {bg:['dots','#f6a39f'],t0:49.0,draw:(t,t0,W,H)=>['mobius','valentina','kang','ravonna','bucky'].map((n,i)=>K(n,W*(0.12+i*0.19),fy(H),1.15,t,49.2+i*0.12)+raiva(W*(0.12+i*0.19)+14,H*0.35,1.3)).join('')+CAP(t,49.5,'O MUNDO INTEIRO BRAVO',14,12,330)}]},
 {a:51.8,b:57.7,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['dots','#cfe6f2'],t0:51.9,draw:(t,t0,W,H)=>BOX(t,52.2,'PLANO B',W*0.2,H*0.35,40,YEL,INK,-5)+K('bebe',W*0.6,fy(H),2.4,t,53.0)+`<path d="M${W*0.6} ${H*0.2} v-${H*0.2}" stroke-width="4"/>`+CAP(t,53.2,'BEBÊ DE ISCA',W*0.6,H*0.1,200)},
   {l:1,bg:['speed','#c9a8f0'],t0:54.3,draw:(t,t0,W,H)=>K('galactus',W*0.4+Math.sin(t*10)*4,fy(H),1.1,t,54.4)+K('ben',W*0.85,fy(H),1.2,t,54.6)+SFX(t,54.9,'EMPURRA!',W*0.5,H*0.2,32,-6,RED,W-20)},
   {l:2,bg:['night','#2a1a4a'],t0:55.5,draw:(t,t0,W,H)=>portal(W*0.5,H*0.45,H*0.32,t)+CAP(t,56.0,'OUTRO LADO DO UNIVERSO',8,H-40,W-16,'#fff')}]},
 {a:57.7,b:62.6,mode:'walk',layout:'L3b',panels:[
   {l:0,bg:['night','#31485a'],t0:57.8,draw:(t,t0,W,H)=>forca(W*0.5,H*0.55,H*0.4,t)+K('sue',W*0.5,fy(H),1.5,t,58.0)+suor(W*0.7,H*0.3,t)+CAP(t,58.2,'SUE SEGURA',8,8,W-16)},
   {l:1,bg:['speed','#c9a8f0'],t0:58.9,draw:(t,t0,W,H)=>K('galactus',W*0.5,fy(H),1.1,t,59.0)+SFX(t,59.3,'SOZINHA!',W*0.5,H*0.2,32,-4,RED,W-16)},
   {l:2,bg:['sun','#ffe27a'],t0:60.3,draw:(t,t0,W,H)=>`<g opacity="${fade(t,61.3,1.6)}">${K('sue',W*0.5,fy(H)-lerp(0,60,cl((t-61.3)/1.6)),1.9,t,60.4)}</g>`+`<ellipse cx="${W*0.5}" cy="${H*0.2}" rx="40" ry="10" fill="none" stroke="${YEL}" stroke-width="7" opacity="${cl((t-61.2)/0.6)}"/>`+SFX(t,61.4,'CUSTA A VIDA',W*0.75,H*0.35,34,-6,RED,W*0.45)}]},
 {a:62.6,b:66.0,mode:'walk',layout:'L2',panels:[
   {bg:['dots','#e6eaee'],t0:62.7,draw:(t,t0,W,H)=>K('sue',W*0.7,fy(H),1.5,t,62.9)+K('bebe',W*0.3,fy(H),2.2,t,63.1)+`<circle cx="${W*0.5}" cy="${H*0.6}" r="${cl((t-63.8)/0.8)*60}" fill="#fff6b8" opacity=".8" stroke="none"/>`+CAP(t,63.4,'FRANKLIN ENCOSTA NA MÃE',14,12,330)},
   {bg:['sun','#ffc9c2'],t0:65.1,draw:(t,t0,W,H)=>K('sue',W*0.5,fy(H),1.8,t,65.3)+coracoes(W*0.5,H*0.5,t,6)+SFX(t,65.5,'DE VOLTA!',W*0.5,H*0.2,50,-4,GRN,W-20)}]},
 {a:66.0,b:68.4,mode:'page',layout:'L2',panels:[
   {bg:['x','#fff'],t0:66.1,draw:(t,t0,W,H)=>linkonPanel('pop','think',t,W,H)},
   {bg:['night','#31485a'],t0:66.6,draw:(t,t0,W,H)=>K('bebe',W*0.5,fy(H),2.6,t,66.7)+`<circle cx="${W*0.45}" cy="${H*0.4}" r="6" fill="${YEL}" stroke="none"/><circle cx="${W*0.55}" cy="${H*0.4}" r="6" fill="${YEL}" stroke="none"/>`+SFX(t,67.3,'NÃO É NORMAL',W*0.5,H*0.16,40,-3,YEL,W-20)}]},
 {a:68.4,b:72.6,mode:'walk',layout:'L2',panels:[
   {bg:['speed','#c9a8f0'],t0:68.5,draw:(t,t0,W,H)=>K('galactus',W*0.7,fy(H),1.2,t,68.6)+K('surfista',W*0.3,fy(H)-10,1.6,t,69.3)+SFX(t,69.6,'EMPURRA!',W*0.5,H*0.2,40,-4,RED,W-20)},
   {bg:['night','#2a1a4a'],t0:70.4,draw:(t,t0,W,H)=>portal(W*0.5,H*0.5,H*0.34,t)+K('surfista',W*0.5,fy(H)-20,1.5,t,70.6)+CAP(t,70.7,'A PRÓPRIA MENSAGEIRA',14,12,330,'#e6eaee')}]},
 {a:72.6,b:80.3,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['night','#14141c'],t0:72.7,draw:(t,t0,W,H)=>CAP(t,72.8,'CENA PÓS-CRÉDITOS',14,12,300,'#fff6b8')+CAP(t,74.0,'ANOS DEPOIS...',14,H-44,240,'#fff')+K('bebe',W*0.8,fy(H),2.4,t,78.0)+K('destino',W*0.25,fy(H),1.9,t,75.0)},
   {l:1,bg:['speed','#c9a8f0'],t0:75.0,draw:(t,t0,W,H)=>K('destino',W*0.5,fy(H),2.0,t,75.2)+CAP(t,76.4,'MÁSCARA NA MÃO',10,10,W-20,'#fff')},
   {l:2,bg:['dots','#ffe27a'],t0:78.0,draw:(t,t0,W,H)=>K('bebe',W*0.5,fy(H),2.6,t,78.2)+CAP(t,78.3,'VISITANDO O FRANKLIN',8,8,W-16)+SFX(t,79.1,'DOUTOR DESTINO!',W*0.5,H*0.28,30,-6,RED,W-16)}]},
]};
