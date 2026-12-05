const fy=H=>H-14;
const GR='#49c58f';
const grade=(W,H,t,t0)=>[...Array(7)].map((_,i)=>`<rect x="${W*(0.08+i*0.14)}" y="0" width="9" height="${H}" fill="#8d939b" stroke-width="3" transform="translate(0 ${-(1-ease((t-t0-i*0.05)/0.25))*H})"/>`).join('')+`<rect x="0" y="${H*0.15}" width="${W}" height="9" fill="#8d939b" stroke-width="3"/><rect x="0" y="${H*0.75}" width="${W}" height="9" fill="#8d939b" stroke-width="3"/>`;
const tesoura=(x,y,s,t)=>{const a=18*Math.abs(Math.sin(t*9));return `<g transform="translate(${x} ${y}) scale(${s})" stroke-width="${4/s}"><circle cx="-20" cy="34" r="12" fill="none"/><circle cx="20" cy="34" r="12" fill="none"/><path d="M-14 24 L${-44*0+30} -40" transform="rotate(${-a})"/><path d="M14 24 L-30 -40" transform="rotate(${a})"/></g>`};
const jetski=(x,y,s,t)=>`<g transform="translate(${x} ${y+Math.sin(t*5)*4}) scale(${s})" stroke-width="${4/s}"><path d="M-50 10 q10 -24 40 -22 l30 -2 q24 0 34 20 q-4 14 -30 14 h-60 q-14 0 -14 -10z" fill="#e8872e"/><path d="M-4 -22 l8 -22 h14" /><path d="M-60 24 q30 10 60 0 t60 0" stroke="#4fb0e8"/></g>`;
const arvore=(x,y,s,t,p=1,col=GR)=>{const L=[[0,0,-90,-80],[0,0,0,-100],[0,0,90,-80],[-50,-40,-120,-110],[50,-40,120,-110],[0,-70,-40,-150],[0,-70,45,-150]];return `<g transform="translate(${x} ${y}) scale(${s})" stroke="${col}" stroke-width="${6/s}" fill="none">`+L.map((l,i)=>draw(`M${l[0]} ${l[1]} L${l[2]} ${l[3]}`,p*1.4-i*0.08,`stroke="${col}" stroke-width="${6/s}"`)).join('')+L.map((l,i)=>p*1.4-i*0.08>0.9?`<circle cx="${l[2]}" cy="${l[3]}" r="${8/s*s}" fill="${col}" stroke="none"/>`:'').join('')+'</g>'};
const tear=(x,y,s,t,quebra=0)=>`<g transform="translate(${x+(quebra?Math.sin(t*50)*3:0)} ${y}) scale(${s})" stroke-width="${4/s}"><rect x="-60" y="-50" width="120" height="100" rx="8" fill="#8d939b"/>${[-30,0,30].map((a,i)=>`<path d="M${a} -50 L${a} 50" stroke="${GR}" stroke-width="${5/s}"/>`).join('')}<g transform="translate(-26 -10) rotate(${t*70*(quebra?0.3:1)})"><circle r="16" fill="#e0a030"/><path d="M-16 0 h32 M0 -16 v32"/></g><g transform="translate(24 14) rotate(${-t*90*(quebra?0.3:1)})"><circle r="12" fill="#e0a030"/><path d="M-12 0 h24 M0 -12 v24"/></g>${quebra?`<path d="M-50 -50 l20 40 l-14 14 l24 30" stroke="${RED}" stroke-width="${6/s}"/>`:''}</g>`;
const trono=(x,y,s)=>`<g transform="translate(${x} ${y}) scale(${s})" stroke-width="${4/s}"><path d="M-40 0 v-90 l10 -22 l10 22 l10 -26 l10 26 l10 -22 l10 22 v90 z" fill="${GOLD}"/><rect x="-50" y="-34" width="100" height="14" rx="4" fill="#d9a830"/><rect x="-44" y="0" width="88" height="10" fill="#8a5a2a"/></g>`;
const espada=(x,y,s,rot)=>`<g transform="translate(${x} ${y}) rotate(${rot}) scale(${s})" stroke-width="${4/s}"><path d="M0 -70 l6 70 h-12 z" fill="#e6eaee"/><path d="M-14 0 h28 M0 0 v22"/></g>`;
window.EPD={title:'LOKI · 2 TEMPORADAS',OUT:76.2,selo:'#bfe8c9',segs:[
 {a:0,b:7.8,mode:'walk',layout:'L1',panels:[{bg:['sun','#bfe8c9'],draw:(t,t0,W,H)=>{let s=CAP(t,2.9,'NO EPISÓDIO DE HOJE',16,14,300,'#fff6b8');
   s+=BURST(W/2,H*0.4,W*0.4,'#fff6b8',t,3.9)+G(P(t,3.9),W/2,H*0.4,T(W/2,H*0.4+20,fit('LOKI',W-80,110),'#1f5a3a','LOKI','middle','stroke="#fff" stroke-width="12" paint-order="stroke"'))+BOX(t,4.9,'AS DUAS TEMPORADAS',W/2,H*0.66,28,YEL,INK,-3)+BOX(t,6.0,'EM 1 MINUTO E POUCO',W/2,H*0.8,24,'#fff',INK,2);
   s+=K('loki',W*0.14,fy(H),1.4,t,4.3)+K('sylvie',W*0.86,fy(H),1.4,t,4.6);return s}}]},
 {a:7.8,b:10.8,mode:'walk',layout:'L2',panels:[
   {bg:['speed','#bfe8c9'],t0:7.9,draw:(t,t0,W,H)=>K('loki',W*0.4,fy(H),1.7,t,8.2)+cubo(W*0.72,H*0.5,1.8,t)+CAP(t,8.6,'O LOKI QUE FUGIU...',14,12,300)},
   {bg:['dots','#d9c7f2'],t0:10.1,draw:(t,t0,W,H)=>BOX(t,10.2,'ULTIMATO',W*0.5,H*0.55,56,YEL,INK,-4)}]},
 {a:10.8,b:15.6,mode:'walk',layout:'L2',panels:[
   {bg:['sun','#ffe27a'],t0:10.9,draw:(t,t0,W,H)=>K('loki',W*0.5,fy(H),1.7,t,11.5)+SFX(t,11.9,'MAL COMEMORA',W*0.5,H*0.2,36,-4,GRN,W-20)+[...Array(10)].map((_,i)=>`<rect x="${(rnd(i)*W)}" y="${((t*120+rnd(i,2)*H)%H)}" width="9" height="14" fill="${[RED,YEL,GRN,PUR][i%4]}" stroke="none"/>`).join('')},
   {bg:['dots','#d5d9e0'],t0:13.0,draw:(t,t0,W,H)=>K('loki',W*0.5,fy(H),1.7,t,13.1)+grade(W,H,t,13.2)+SFX(t,13.9,'PRESO!',W*0.5,H*0.52,56,-6,RED,W-30)+CAP(t,13.9,'REPARTIÇÃO PÚBLICA',14,H-44,300,'#fff')}]},
 {a:15.6,b:20.7,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['dots','#bfe8c9'],t0:15.7,draw:(t,t0,W,H)=>relogio(W*0.3,H*0.5,H*0.32,t)+BOX(t,15.9,'AVT',W*0.72,H*0.5,60,'#e0a030',INK,3)+CAP(t,16.6,'REPARTIÇÃO DO TEMPO',10,10,W-20,'#fff')},
   {l:1,bg:['speed','#f6a39f'],t0:17.9,draw:(t,t0,W,H)=>arvore(W*0.5,H*0.9,1.0,t,1)+tesoura(W*0.62,H*0.4,1.5,t)+SFX(t,18.2,'PODAR!',W*0.3,H*0.2,40,-8,RED,W*0.5)},
   {l:2,bg:['dots','#fff6b8'],t0:19.5,draw:(t,t0,W,H)=>G(P(t,19.6),W/2,H*0.5,`<rect x="${W*0.2}" y="${H*0.2}" width="${W*0.5}" height="${H*0.6}" fill="#fff" stroke-width="4"/><path d="M${W*0.28} ${H*0.38} h${W*0.34} M${W*0.28} ${H*0.5} h${W*0.34} M${W*0.28} ${H*0.62} h${W*0.2}"/>`)+draw(`M${W*0.45} ${H*0.5} Q${W*0.7} ${H*0.2} ${W*0.95} ${H*0.3}`,(t-19.9)/0.5,`stroke="${RED}" stroke-width="6"`)+CAP(t,20.0,'FORA DO ROTEIRO',10,H-40,W-20)}]},
 {a:20.7,b:24.2,mode:'page',layout:'L2',panels:[
   {bg:['x','#fff'],t0:20.8,draw:(t,t0,W,H)=>linkonPanel('noir','dead',t,W,H)+SFX(t,21.0,'EXATAMENTE ISSO',W*0.5,H*0.9,34,-3,'#fff',W-30)},
   {bg:['dots','#ffc9c2'],t0:22.0,draw:(t,t0,W,H)=>K('loki',W*0.4,fy(H),2.0,t,22.1)+BOX(t,23.7,'ERRO!',W*0.72,H*0.45,60,RED,'#fff',8)}]},
 {a:24.2,b:31.0,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['dots','#ffe0a8'],t0:25.0,draw:(t,t0,W,H)=>K('mobius',W*0.5,fy(H),1.9,t,25.8)+CAP(t,25.8,'MOBIUS',10,10,W-20)},
   {l:1,bg:['checks','#cfe6f2'],t0:26.5,draw:(t,t0,W,H)=>jetski(W*0.5,H*0.55,1.9,t)+SFX(t,27.4,'AMA JETSKI',W*0.5,H*0.2,30,-4,RED,W-16)},
   {l:2,bg:['sun','#bfe8c9'],t0:28.3,draw:(t,t0,W,H)=>K('loki',W*0.3,fy(H),1.6,t,28.4)+K('sylvie',W*0.7,fy(H),1.6,t,29.0)+CAP(t,29.4,'SILVI: UMA VERSÃO DELE',10,10,W-20)}]},
 {a:31.0,b:35.0,mode:'walk',layout:'L1',panels:[{bg:['dots','#ffc9c2'],draw:(t,t0,W,H)=>K('loki',W*0.3,fy(H),2.1,t,31.2)+K('sylvie',W*0.7,fy(H),2.1,t,31.4)+coracoes(W*0.5,H*0.55,t,6)+SFX(t,32.5,'POR ELE MESMO!',W*0.5,H*0.2,44,-4,RED,W-20)+CAP(t,33.6,'TEM A CARA DO LOKI',14,H-48,320)}]},
 {a:35.0,b:42.6,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['night','#31485a'],t0:35.1,draw:(t,t0,W,H)=>CAP(t,35.2,'QUEM MANDA EM TUDO?',14,12,320)+K('kang',W*0.7,fy(H),1.9,t,37.6)+CAP(t,37.6,'UM HOMEM NO FIM DO TEMPO',14,H-44,330,'#fff')},
   {l:1,bg:['sun','#d9c7f2'],t0:38.9,draw:(t,t0,W,H)=>arvore(W*0.5,H*0.95,1.2,t,cl((t-39.0)/1.2))+K('kang',W*0.5,fy(H),1.0,t,39.0)+CAP(t,39.8,'SEGURA O MULTIVERSO',8,8,W-16,'#fff')},
   {l:2,bg:['speed','#f6a39f'],t0:40.5,shake:1,draw:(t,t0,W,H)=>K('kang',W*0.22,fy(H),1.2,t,41.0)+K('kang',W*0.5,fy(H),1.2,t,41.2)+K('kang',W*0.78,fy(H),1.2,t,41.4)+SFX(t,41.6,'GUERRA!',W*0.5,H*0.2,40,-5,RED,W-16)}]},
 {a:42.6,b:46.0,mode:'walk',layout:'L2',panels:[
   {bg:['dots','#c9a8f0'],t0:42.7,draw:(t,t0,W,H)=>K('sylvie',W*0.3,fy(H),1.8,t,42.9)+K('kang',W*0.74,fy(H),1.8,t,43.0)+espada(lerp(W*0.5,W*0.62,ease((t-44.2)/0.2)),H*0.5,1.6,-50+60*ease((t-44.2)/0.2))+CAP(t,43.3,'SILVI NÃO QUER SABER',14,12,300)},
   {bg:['speed','#ffe27a'],t0:44.3,shake:1,draw:(t,t0,W,H)=>SFX(t,44.4,'SLASH!',W*0.5,H*0.45,80,-8,RED,W-30)}]},
 {a:46.0,b:49.0,mode:'walk',layout:'L1',panels:[{bg:['night','#14141c'],draw:(t,t0,W,H)=>arvore(W*0.5,H*0.78,2.3,t,cl((t-46.3)/1.2),'#49c58f')+arvore(W*0.3,H*0.82,1.5,t,cl((t-46.9)/1.2),'#ffe27a')+arvore(W*0.72,H*0.82,1.5,t,cl((t-47.2)/1.2),'#c9a8f0')+SFX(t,46.4,'BOOM!',W*0.5,H*0.2,70,-6,YEL,W-40)+CAP(t,47.6,'MILHARES DE RAMIFICAÇÕES',14,H-48,340,'#fff')}]},
 {a:49.0,b:55.0,mode:'walk',layout:'L2',panels:[
   {bg:['dots','#bfe8c9'],t0:49.1,draw:(t,t0,W,H)=>BOX(t,49.3,'TEMPORADA 2',W*0.5,H*0.2,34,YEL,INK,-3)+tear(W*0.5,H*0.62,1.7,t)+CAP(t,51.2,'A MÁQUINA QUE TECE O TEMPO',10,H-40,W-20,'#fff')},
   {bg:['speed','#f6a39f'],t0:53.4,shake:1,draw:(t,t0,W,H)=>tear(W*0.5,H*0.6,1.7,t,1)+SFX(t,54.2,'CRACK!',W*0.5,H*0.2,60,-6,RED,W-30)+CAP(t,53.5,'TANTAS LINHAS...',10,H-40,W-20)}]},
 {a:55.0,b:62.0,mode:'page',layout:'L3',panels:[
   {l:0,bg:['x','#fff'],t0:55.1,draw:(t,t0,W,H)=>linkonPanel('manga','think',t,W,H)+SFX(t,56.6,'SÉCULOS!',W*0.76,H*0.85,36,-6,PUR,W*0.4)},
   {l:1,bg:['night','#31485a'],t0:57.5,draw:(t,t0,W,H)=>relogio(W*0.3,H*0.5,H*0.28,t,-1)+K('loki',W*0.72,fy(H),1.5,t,57.6)+CAP(t,58.0,'VOLTANDO NO TEMPO SEM PARAR',8,H-40,W-16,'#fff')},
   {l:2,bg:['dots','#d5d9e0'],t0:60.5,draw:(t,t0,W,H)=>tear(W*0.5,H*0.5,1.5,t,1)+SFX(t,61.1,'NÃO TEM CONSERTO',W*0.5,H*0.9,26,-3,RED,W-16)}]},
 {a:62.0,b:69.5,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['speed','#ffe27a'],t0:62.1,shake:1,draw:(t,t0,W,H)=>tear(W*0.3,H*0.6,1.4,t,1)+K('loki',W*0.74,fy(H),1.6,t,62.3)+SFX(t,62.7,'DESTRÓI!',W*0.5,H*0.2,36,-6,RED,W-20)},
   {l:1,bg:['night','#14141c'],t0:63.7,draw:(t,t0,W,H)=>K('loki',W*0.5,fy(H),1.7,t,63.8)+arvore(W*0.5,H*0.55,0.6,t,cl((t-64.4)/1.2))+CAP(t,64.8,'SEGURA TODAS AS LINHAS',8,8,W-16,'#fff')},
   {l:2,bg:['sun','#d9c7f2'],t0:67.7,draw:(t,t0,W,H)=>trono(W*0.5,H*0.92,1.5)+K('loki',W*0.5,H*0.7,1.2,t,67.9)+SFX(t,68.2,'SOZINHO',W*0.5,H*0.2,40,-3,PUR,W-20)}]},
 {a:69.5,b:74.3,mode:'walk',layout:'L1',panels:[{bg:['night','#14141c'],draw:(t,t0,W,H)=>arvore(W*0.5,H*0.7,2.4,t,1)+trono(W*0.5,H*0.97,1.2)+K('loki',W*0.5,H*0.78,1.0,t,69.8)+CAP(t,70.6,'O MULTIVERSO SÓ EXISTE',14,12,340,'#fff')+SFX(t,73.6,'SEGURANDO',W*0.5,H*0.9,44,-3,YEL,W-30)+(Math.sin(t*5)>0?`<g stroke="none">${stars(W*0.2,H*0.3,1.4)}${stars(W*0.82,H*0.4,1.1)}</g>`:'')}]},
 {a:74.3,b:76.1,mode:'walk',layout:'L1',panels:[{bg:['sun','#c9a8f0'],draw:(t,t0,W,H)=>BOX(t,74.5,'GUARDA ISSO!',W*0.5,H*0.42,56,YEL,INK,-4)+SFX(t,75.5,'DOOMSDAY',W*0.5,H*0.7,64,-3,RED,W-30)}]},
]};
