// Jogos Vorazes — ordem certa
const fy=H=>H-14;
CH.katniss=t=>mini({suit:'#2b2f36',limb:'#2b2f36',boot:'#1a1a1a',backHead:`<path d="M-31 -82 q0 -28 31 -28 q31 0 31 28 v10 h-62 z" fill="#3a2418"/><path d="M26 -74 q22 20 16 62" stroke="#3a2418" stroke-width="10"/>`,hair:`<path d="M-27 -80 q0 -24 27 -24 q27 0 27 24 q-27 -12 -54 0 z" fill="#3a2418"/>`,mouth:'M-6 -57 h12',chest:`<path d="M-17 -34 h34" stroke="#c9a85a" stroke-width="4"/><circle cx="-8" cy="-30" r="5" fill="${GOLD}" stroke-width="2"/>`},t);
CH.peeta=t=>mini({suit:'#c98a3a',limb:'#c98a3a',boot:'#5a3d1f',hair:hairTop('#e8c872'),mouth:'M-6 -57 q6 5 12 0',chest:`<path d="M-17 -30 h34" stroke="#fff6dc" stroke-width="3"/>`},t);
CH.snow=t=>mini({suit:'#f2efe6',limb:'#f2efe6',boot:'#8a8a8a',glove:'#f2efe6',hair:hairTop('#f4f4f4'),face:`<path d="M-20 -60 q20 30 40 0 q-20 6 -40 0z" fill="#f4f4f4"/>`,mouth:'M-6 -55 q6 -2 12 0',chest:`<circle cx="-10" cy="-34" r="7" fill="${RED}" stroke-width="2.5"/><path d="M-10 -28 v10" stroke="${GRN}" stroke-width="3"/>`},t);
CH.snowj=t=>mini({suit:'#3a4a6a',limb:'#3a4a6a',boot:'#222',glove:'#3a4a6a',hair:hairTop('#e8c872'),mouth:'M-6 -57 q6 3 12 0',chest:`<circle cx="-10" cy="-34" r="6" fill="${RED}" stroke-width="2.5"/>`},t);
CH.haymitch=t=>mini({suit:'#6a6f4a',limb:'#6a6f4a',boot:'#2a2a2a',backHead:`<path d="M-33 -82 q0 -28 33 -28 q33 0 33 28 v26 h-66 z" fill="#d9b86a"/>`,hair:`<path d="M-27 -80 q0 -26 27 -26 q27 0 27 26 q-27 -14 -54 0 z" fill="#d9b86a"/>`,mouth:'M-6 -56 q6 3 12 0',chest:`<path d="M-17 -40 l17 14 l17 -14" stroke="#cfd3b8" stroke-width="4"/>`},t);
CH.coin=t=>mini({suit:'#7d838c',limb:'#7d838c',boot:'#3a3d42',backHead:`<path d="M-30 -80 q0 -28 30 -28 q30 0 30 28 v14 h-60 z" fill="#b8bcc2"/>`,hair:`<path d="M-27 -78 q0 -26 27 -26 q27 0 27 26 q-27 -12 -54 0 z" fill="#b8bcc2"/>`,mouth:'M-6 -56 h12',chest:`<path d="M-17 -30 h34" stroke="#fff" stroke-width="4"/>`},t);
CH.prim=t=>mini({suit:'#4f86c9',limb:'#4f86c9',boot:'#2a3f66',backHead:`<path d="M-26 -82 q0 -26 26 -26 q26 0 26 26 v6 h-52 z" fill="#e8c872"/><path d="M-26 -76 q-8 20 0 40 M26 -76 q8 20 0 40" stroke="#e8c872" stroke-width="8"/>`,hair:`<path d="M-24 -80 q0 -22 24 -22 q24 0 24 22 q-24 -10 -48 0 z" fill="#e8c872"/>`,mouth:'M-5 -57 q5 5 10 0',chest:`<path d="M-14 -26 h28" stroke="#fff" stroke-width="3"/>`},t);
CH.lenore=t=>mini({suit:'#d9566a',limb:'#d9566a',boot:'#5a1f2a',backHead:hairLong('#2a1a14'),hair:hairTop('#2a1a14')+`<circle cx="22" cy="-84" r="6" fill="#fff6dc" stroke-width="2"/>`,mouth:'M-6 -57 q6 5 12 0',chest:`<path d="M-17 -22 h34" stroke="#fff6dc" stroke-width="3"/>`},t);
const coroa=(x,y,s)=>`<g transform="translate(${x} ${y}) scale(${s})" stroke-width="${4/s}"><path d="M-40 0 l-6 -50 l24 24 l22 -40 l22 40 l24 -24 l-6 50z" fill="${GOLD}"/></g>`;
const calend=(x,y,s,t,t0,txt)=>G(P(t,t0),x,y,`<g transform="translate(${x} ${y}) scale(${s})" stroke-width="${4/s}"><rect x="-60" y="-60" width="120" height="120" rx="8" fill="#fff"/><rect x="-60" y="-60" width="120" height="34" rx="8" fill="${RED}"/><path d="M-30 -72 v22 M30 -72 v22"/><text y="28" font-size="36" fill="${INK}" stroke="none" text-anchor="middle" font-weight="bold">${txt}</text></g>`);
const interro=(x,y,s,t)=>`<text x="${x}" y="${y+Math.sin(t*4)*4}" font-size="${120*s}" fill="${RED}" stroke="${INK}" stroke-width="4" text-anchor="middle" font-weight="bold">?</text>`;
const clap=(x,y,s,t)=>`<g transform="translate(${x} ${y}) scale(${s})" stroke-width="${4/s}"><rect x="-60" y="-30" width="120" height="76" fill="#2b2b33"/><g transform="rotate(${-8-Math.abs(Math.sin(t*6))*14} -60 -30)"><rect x="-60" y="-56" width="120" height="26" fill="#fff"/>${[...Array(5)].map((_,i)=>`<path d="M${-60+i*24} -56 l14 0 l-12 26 l-14 0 z" fill="#2b2b33" stroke="none"/>`).join('')}</g></g>`;
const trofeu=(x,y,s,t)=>`<g transform="translate(${x} ${y+Math.sin(t*4)*2}) scale(${s})" stroke-width="${4/s}"><path d="M-30 -80 h60 q0 50 -30 56 q-30 -6 -30 -56 z" fill="${GOLD}"/><path d="M-30 -70 q-26 0 -22 24 q4 12 24 10 M30 -70 q26 0 22 24 q-4 12 -24 10"/><rect x="-6" y="-24" width="12" height="24" fill="${GOLD}"/><rect x="-26" y="0" width="52" height="14" rx="3" fill="#8a5a2a"/></g>`;
const numero=(t,t0,n,x,y,sz)=>G(P(t,t0),x,y,`<text x="${x}" y="${y}" font-size="${sz}" fill="#fff6dc" stroke="${INK}" stroke-width="8" paint-order="stroke" text-anchor="middle" font-weight="bold">${n}</text>`);
const lupa=(x,y,s,t)=>`<g transform="translate(${x+Math.sin(t*3)*8} ${y}) scale(${s})" stroke-width="${4/s}"><circle r="40" fill="#cfe9f5" opacity=".7"/><path d="M28 28 L62 62" stroke-width="${12/s}"/></g>`;
const soco=(x,y,s,t)=>`<g transform="translate(${x+Math.sin(t*14)*6} ${y}) scale(${s})" stroke-width="${4/s}"><circle r="30" fill="#e0a87a"/><path d="M-30 -10 h-30 M-30 10 h-30" /><path d="M-10 -14 v28 M6 -14 v28" stroke-width="${3/s}"/></g>`;
// Ilustrações de cena de cada filme (caixa de ±150, estilo caderno)
const _sin=Math.sin,_cos=Math.cos,_PI=Math.PI;
const stp=(n,r1,r2,rot=0)=>[...Array(n*2)].map((_,i)=>{const a=rot+i*_PI/n-_PI/2,r=i%2?r2:r1;return (r*_cos(a)).toFixed(1)+','+(r*_sin(a)).toFixed(1)}).join(' ');
const spark=(x,y,r,c='#fff6b8')=>`<path d="M${x} ${y-r} q${r*0.15} ${r*0.85} ${r} ${r} q${-r*0.85} ${r*0.15} ${-r} ${r} q${-r*0.15} ${-r*0.85} ${-r} ${-r} q${r*0.85} ${-r*0.15} ${r} ${-r}z" fill="${c}"/>`;
const wave=(y,u,c='#4f9fd1',amp=6,w=420)=>`<path d="M-210 ${y} ${[...Array(15)].map((_,i)=>`q15 ${(i%2?1:-1)*amp+_sin(u*3+i)*3} 30 0`).join(' ')} V${y+140} H-210z" fill="${c}"/>`;
const IL={};
const IW=(n,t,t0,W,H,k=1,dx=0,dy=0)=>G(pop(t,t0),W*0.5+dx,H*0.58+dy,`<g transform="translate(${W*0.5+dx} ${H*0.58+dy}) scale(${(Math.min(W,H)/340)*k})" stroke-width="3">${IL[n](Math.max(0,t-t0))}</g>`);
IL.distrito=u=>`<path d="M-200 100 H210" stroke-width="5"/><path d="M-130 100 V-20 l40 -30 l40 30 V100z M-30 100 V10 l36 -26 l36 26 V100z" fill="#8a7a66"/><path d="M-110 40 h30 M-12 50 h30" stroke-width="3"/>
<g transform="translate(96 100)"><path d="M0 0 V-120 l24 -14 v134z" fill="#6b5a46"/><rect x="-6" y="-170" width="48" height="40" rx="6" fill="#59626a"/><path d="M34 -150 q40 -10 50 20" stroke-width="4"/></g>
<g opacity=".55"><path d="M-80 -90 q-30 -12 -10 -32 q22 -22 44 -6 q20 -20 44 2 q26 4 10 34z" fill="#9aa3ad" transform="translate(${_sin(u)*10} 0)"/></g>
<text x="-90" y="-62" font-size="34" fill="${INK}" stroke="none" font-weight="bold">12</text>`;
IL.frutas=u=>`<g transform="translate(0 ${_sin(u*3)*3})"><path d="M-110 70 q110 40 220 0 v20 q-110 40 -220 0z" fill="#8a5a2a"/><path d="M-90 30 q-20 -60 20 -100 M0 20 V-90 M90 30 q20 -60 -20 -100" stroke="#3f8a4a" stroke-width="6" fill="none"/>
${[[-60,24],[-24,36],[16,30],[52,40],[0,8],[-40,4],[34,6]].map(([x,y],i)=>`<circle cx="${x}" cy="${y}" r="20" fill="${i%2?'#3a2a6a':'#5a2a9c'}"/><circle cx="${x-6}" cy="${y-6}" r="5" fill="#fff" stroke="none" opacity=".7"/>`).join('')}
<path d="M-20 -80 q20 -20 40 0 q-20 10 -40 0z" fill="#49c58f"/></g><g transform="translate(110 -80)"><circle r="34" fill="#fff6dc"/><path d="M-14 -12 l28 24 M14 -12 l-28 24" stroke="${RED}" stroke-width="8"/></g>`;
IL.chamas=u=>{const f=(x,s,k)=>`<path d="M${x} 100 q${-50*s} -60 ${-20*s} -140 q${14*s} ${30*s} ${24*s} 0 q${10*s} ${-50*s} ${24*s} ${-80*s} q${36*s} ${70*s} ${30*s} ${130*s} q${-6*s} ${50*s} ${-58*s} ${90*s}z" fill="${k}" transform="translate(0 ${_sin(u*8+x)*5})"/>`;return f(-30,1.2,RED)+f(20,0.9,'#f59a23')+f(-6,0.55,YEL)};
IL.arena=u=>`<path d="M-210 100 H210" stroke-width="5"/><circle cx="0" cy="60" r="110" fill="#bfe8c9" opacity=".6"/><g transform="translate(0 20)"><path d="M-60 60 q-60 -10 -20 -80 q40 -70 90 -50 q40 20 20 70 q-10 40 -90 60z" fill="#d9a830" transform="rotate(-20)"/><path d="M-70 40 l-30 30 M-40 60 l-30 24" stroke-width="4"/>
<circle cx="-92" cy="-8" r="14" fill="#e8a838"/><circle cx="-60" cy="30" r="12" fill="${RED}"/><circle cx="-30" cy="46" r="10" fill="#7b3fc4"/></g>
<g transform="translate(100 -60)"><circle r="24" fill="#fff6dc"/><text y="9" font-size="26" fill="${INK}" stroke="none" text-anchor="middle" font-weight="bold">74</text></g>`;
IL.explosao=u=>{const s=1+_sin(u*6)*0.06;return `<g transform="scale(${s})"><polygon points="${stp(10,130,70,u)}" fill="${RED}"/><polygon points="${stp(10,90,48,-u*1.3)}" fill="#f59a23"/><polygon points="${stp(9,52,28,u*2)}" fill="${YEL}"/></g>${[0,1,2,3,4].map(i=>`<circle cx="${_cos(i*1.3+u)*(100+u*10)}" cy="${_sin(i*1.3+u)*(80+u*8)}" r="8" fill="#6b7480"/>`).join('')}`};
IL.bandeira=u=>`<path d="M-90 120 V-130" stroke-width="7"/><path d="M-90 -130 q${40} ${-20+_sin(u*5)*10} 90 0 q${40} ${20+_sin(u*5)*10} 100 -10 V0 q-50 20 -100 0 q-50 -20 -90 0z" fill="${RED}"/><circle cx="20" cy="-70" r="24" fill="#fff6dc"/><path d="M4 -70 q16 -28 32 0 q-16 18 -32 0z" fill="${INK}" stroke="none"/>`;
IL.tordo=u=>`<circle r="116" fill="${GOLD}"/><circle r="96" fill="#2b2f36"/><g transform="translate(0 ${_sin(u*4)*3})"><path d="M-70 10 q30 -70 100 -20 q-20 10 -30 30 q-20 40 -70 -10z" fill="${GOLD}"/><path d="M-70 10 q-20 -40 10 -60 q20 20 20 50z" fill="${GOLD}"/><path d="M60 -20 l36 -10 l-24 22z" fill="${GOLD}"/><path d="M-10 30 q-10 40 -50 50 M20 24 q0 40 -30 56" stroke="${GOLD}" stroke-width="7" fill="none"/><circle cx="10" cy="-12" r="5" fill="${INK}" stroke="none"/></g><path d="M-100 -90 q100 -60 200 0" stroke="${YEL}" stroke-width="3" opacity="${0.4+_sin(u*6)*0.3}" fill="none"/>`;
IL.jaula=u=>`<path d="M-100 100 H100 M-100 -90 H100 M-100 -90 V100 M100 -90 V100" stroke-width="7"/>${[-66,-33,0,33,66].map(x=>`<path d="M${x} -90 V100" stroke-width="6"/>`).join('')}<path d="M-100 -90 q100 -50 200 0" fill="#8a949e"/><g transform="translate(0 20)"><circle cy="-40" r="26" fill="#e8c872"/><circle cx="-9" cy="-44" r="4" fill="${INK}" stroke="none"/><circle cx="9" cy="-44" r="4" fill="${INK}" stroke="none"/><path d="M-10 -26 h20" stroke-width="4"/><rect x="-26" y="-12" width="52" height="60" rx="10" fill="#c98a3a"/></g>`;
IL.cerebro=u=>`<path d="M-100 20 q-30 -80 50 -90 q30 -40 70 -10 q60 -6 60 50 q30 40 -20 60 q-30 40 -70 10 q-50 20 -90 -20z" fill="#f2a3c0"/><path d="M-30 -50 q20 20 0 50 q-20 20 0 40 M30 -40 q-20 30 0 50 q20 10 0 40" stroke-width="3" fill="none"/>${[0,1,2].map(i=>`<path d="M${-60+i*60} ${-120-_sin(u*6+i)*6} l8 -24 l8 24 l-12 6 l16 12" stroke="${YEL}" stroke-width="6" fill="none"/>`).join('')}<path d="M-130 80 q130 40 260 0" stroke="#7b3fc4" stroke-width="8" fill="none" stroke-dasharray="14 10"/>`;
IL.capital=u=>`<path d="M-210 110 H210" stroke-width="5"/>${[[-150,70,60],[-100,110,40],[-40,150,56],[30,90,50],[84,130,44],[130,70,52]].map(([x,h,w],i)=>`<rect x="${x}" y="${110-h}" width="${w}" height="${h}" fill="${['#d9c7f2','#f2d6ff','#cfe6f2','#ffe0a8','#bfe8c9','#f6a39f'][i]}"/><path d="M${x+10} ${110-h+18} h${w-20} M${x+10} ${110-h+40} h${w-20}" stroke-width="3"/>`).join('')}<g transform="translate(20 -30) scale(${0.9+_sin(u*8)*0.08})"><polygon points="${stp(9,70,36,u)}" fill="${RED}"/><polygon points="${stp(9,44,22,-u)}" fill="${YEL}"/></g>`;
IL.arco=u=>{const p=Math.min(1,u*1.4);return `<g transform="translate(-20 0)"><path d="M-30 -120 q-60 120 0 240" stroke="#8a5a2a" stroke-width="10" fill="none"/><path d="M-30 -120 L${-30+ -40*p} 0 L-30 120" stroke="${INK}" stroke-width="3" fill="none"/></g><g transform="translate(${-70+p*0} ${_sin(u*20)*0})"><path d="M-80 0 H${70+u*120}" stroke-width="5"/><polygon points="${70+u*120},0 ${54+u*120},-12 ${54+u*120},12" fill="${INK}"/><path d="M-80 0 l-14 -10 M-80 0 l-14 10 M-68 0 l-14 -10 M-68 0 l-14 10" stroke="${RED}" stroke-width="4"/></g><g transform="translate(130 10)"><circle r="46" fill="#fff"/><circle r="32" fill="${RED}"/><circle r="16" fill="#fff"/><circle r="6" fill="${RED}"/></g>`};
IL.garrafa=u=>`<g transform="rotate(${_sin(u*2)*8} 0 100)"><path d="M-26 110 V10 q0 -30 14 -50 V-100 h24 V-40 q14 20 14 50 V110z" fill="#7fb58a"/><rect x="-14" y="-124" width="28" height="24" rx="4" fill="#8a5a2a"/><rect x="-26" y="20" width="52" height="50" fill="#fff6dc"/><text y="54" font-size="26" fill="${RED}" stroke="none" text-anchor="middle" font-weight="bold">XXX</text></g><path d="M60 -90 q20 -20 10 -40 M90 -70 q20 -20 10 -40" stroke-width="4" fill="none" opacity="${0.5+_sin(u*5)*0.4}"/><circle cx="-70" cy="-60" r="${6+_sin(u*6)*2}" fill="#cfe6f2"/><circle cx="-90" cy="-90" r="${5+_sin(u*5)*2}" fill="#cfe6f2"/>`;
IL.sorteio=u=>`<path d="M-90 -60 q90 -40 180 0 l-24 150 h-132z" fill="#cfe9f5" opacity=".8"/><path d="M-90 -60 q90 20 180 0" fill="none"/>${[[-40,10],[10,-6],[44,30],[-10,46],[30,70]].map(([x,y],i)=>`<rect x="${x-18}" y="${y-12+_sin(u*4+i)*3}" width="36" height="24" rx="2" fill="#fff" transform="rotate(${i*17-30} ${x} ${y})"/>`).join('')}<g transform="translate(70 -110) rotate(${_sin(u*3)*10})"><path d="M0 0 l-20 -50 h40z" fill="#fff"/><rect x="-14" y="-100" width="28" height="52" rx="6" fill="#fff" stroke-width="4"/></g><circle cx="-120" cy="-70" r="10" fill="${YEL}"/>`;
IL.coracao=u=>{const j=_sin(u*8)*3;return `<g transform="translate(${-j} 0)"><path d="M0 100 q-120 -80 -80 -150 q40 -50 80 0 l-18 40 l30 20 l-20 40z" fill="${RED}"/></g><g transform="translate(${j} 0)"><path d="M0 100 q120 -80 80 -150 q-40 -50 -80 0 l18 40 l-30 20 l20 40z" fill="${RED}"/></g><path d="M-6 -40 l14 30 l-14 24 l14 40" stroke="${INK}" stroke-width="4" fill="none"/>`};
IL.corrente=u=>`${[0,1,2,3].map(i=>`<ellipse cx="${-100+i*66}" cy="${_sin(u*3+i)*8}" rx="${i%2?18:36}" ry="${i%2?36:18}" fill="none" stroke="#6b7480" stroke-width="12"/>`).join('')}<g transform="translate(0 70)"><rect x="-26" y="-6" width="52" height="46" rx="6" fill="${YEL}"/><path d="M-14 -6 v-18 q14 -20 28 0 v18" stroke-width="6" fill="none"/><circle cy="18" r="6" fill="${INK}" stroke="none"/></g>`;
IL.cobra=u=>`<path d="M-120 90 q40 -80 90 -20 q50 60 90 -20 q40 -60 70 -10" stroke="#3f8a4a" stroke-width="30" fill="none"/><path d="M-120 90 q40 -80 90 -20 q50 60 90 -20 q40 -60 70 -10" stroke="#8fd19a" stroke-width="12" stroke-dasharray="16 20" fill="none"/><g transform="translate(110 40) rotate(-10)"><ellipse rx="34" ry="24" fill="#3f8a4a"/><circle cx="8" cy="-8" r="5" fill="${YEL}" stroke="none"/><path d="M32 4 l30 ${_sin(u*14)*6} l-8 8 M62 4 l14 -6" stroke="${RED}" stroke-width="4" fill="none"/></g><g transform="translate(-70 -70 ) translate(0 ${_sin(u*3)*6})"><ellipse rx="34" ry="22" fill="#4f86c9"/><path d="M-30 0 q-50 -20 -64 -52 q40 0 64 32z M30 0 q50 -20 64 -52 q-40 0 -64 32z" fill="#7aa3d8"/><circle cx="14" cy="-6" r="4" fill="${INK}" stroke="none"/><polygon points="34,-4 52,0 34,6" fill="${YEL}"/></g>`;
IL.rosa=u=>`<path d="M0 110 V-10" stroke="#3f8a4a" stroke-width="8"/><path d="M0 80 q-50 -30 -64 -60 q46 4 64 40z M0 60 q50 -30 60 -64 q-44 10 -60 44z" fill="#49c58f"/><g transform="rotate(${_sin(u*2)*4} 0 100)"><circle cy="-50" r="44" fill="#f2f2f2"/><path d="M-30 -60 q30 -34 60 0 M-24 -44 q24 -26 48 0 M-14 -32 q14 -12 28 0" stroke-width="4" fill="none"/><circle cy="-50" r="10" fill="${RED}" stroke-width="3"/></g>`;
IL.livro=u=>`<g transform="rotate(${_sin(u*2)*3})"><path d="M-110 -70 q55 -22 110 0 q55 -22 110 0 V90 q-55 -22 -110 0 q-55 -22 -110 0z" fill="#fff6dc"/><path d="M0 -70 V90" stroke-width="5"/>${[0,1,2,3].map(i=>`<path d="M-90 ${-30+i*28} h70 M30 ${-30+i*28} h70" stroke-width="3" opacity=".6"/>`).join('')}</g>`;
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
