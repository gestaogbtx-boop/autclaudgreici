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
// Ilustrações de cena de cada filme (caixa de ±150, estilo caderno)
const _sin=Math.sin,_cos=Math.cos,_PI=Math.PI;
const stp=(n,r1,r2,rot=0)=>[...Array(n*2)].map((_,i)=>{const a=rot+i*_PI/n-_PI/2,r=i%2?r2:r1;return (r*_cos(a)).toFixed(1)+','+(r*_sin(a)).toFixed(1)}).join(' ');
const spark=(x,y,r,c='#fff6b8')=>`<path d="M${x} ${y-r} q${r*0.15} ${r*0.85} ${r} ${r} q${-r*0.85} ${r*0.15} ${-r} ${r} q${-r*0.15} ${-r*0.85} ${-r} ${-r} q${r*0.85} ${-r*0.15} ${r} ${-r}z" fill="${c}"/>`;
const wave=(y,u,c='#4f9fd1',amp=6,w=420)=>`<path d="M-210 ${y} ${[...Array(15)].map((_,i)=>`q15 ${(i%2?1:-1)*amp+_sin(u*3+i)*3} 30 0`).join(' ')} V${y+140} H-210z" fill="${c}"/>`;
const IL={};
IL.robo=u=>{const fl=_sin(u*9)>0.85;return `<g transform="translate(0 ${_sin(u*3)*3})">
<rect x="-46" y="58" width="32" height="46" rx="6" fill="#6c757d"/><rect x="14" y="58" width="32" height="46" rx="6" fill="#6c757d"/><rect x="-54" y="98" width="46" height="14" rx="6" fill="${INK}"/><rect x="8" y="98" width="46" height="14" rx="6" fill="${INK}"/>
<path d="M-62 -26 l-60 -2 l-4 34 l62 6z" fill="#59626a"/><path d="M62 -26 l60 -2 l4 34 l-62 6z" fill="#59626a"/>
<rect x="-64" y="-52" width="128" height="116" rx="14" fill="#8a949e"/><rect x="-40" y="-6" width="80" height="44" rx="6" fill="#59626a"/><circle cx="-24" cy="16" r="6" fill="${RED}"/><circle cx="0" cy="16" r="6" fill="${YEL}"/><circle cx="24" cy="16" r="6" fill="${GRN}"/>
<rect x="-38" y="-108" width="76" height="52" rx="10" fill="#a7b0b8"/><circle cx="0" cy="-82" r="${12+_sin(u*6)*2}" fill="${RED}"/><path d="M0 -108 v-22" /><circle cx="0" cy="-134" r="7" fill="${YEL}"/>
${fl?`<polygon points="${stp(6,38,16)}" transform="translate(-142 4)" fill="${YEL}"/>`:''}</g>`};
IL.camin=u=>{const x=_sin(u*2)*18;return `<g transform="translate(${x} 0)">
<path d="M-150 80 h60 M-150 60 h40 M-150 100 h50" stroke="#fff" stroke-width="5"/>
<rect x="-86" y="10" width="176" height="52" rx="8" fill="${RED}"/><path d="M-22 10 l22 -46 h56 l32 46z" fill="${RED}"/><path d="M-6 6 l16 -34 h40 l22 34z" fill="#cfe9f5"/>
<g transform="translate(-52 66) rotate(${u*500})"><circle r="24" fill="${INK}"/><path d="M-24 0 h48 M0 -24 v48" stroke="#aaa" stroke-width="4"/></g><g transform="translate(54 66) rotate(${u*500})"><circle r="24" fill="${INK}"/><path d="M-24 0 h48 M0 -24 v48" stroke="#aaa" stroke-width="4"/></g></g>
<path d="M-200 98 H210" stroke-width="5"/>`};
IL.farol=u=>`<polygon points="0,-70 ${-170},${-110+_sin(u*2)*12} ${-170},${-30+_sin(u*2)*12}" fill="${YEL}" opacity=".45" stroke="none"/>
<path d="M-34 110 L-22 -56 h44 L34 110z" fill="#fff"/><path d="M-30 60 h60 l-3 28 h-54z M-26 -12 h52 l-3 28 h-46z" fill="${RED}"/><rect x="-26" y="-92" width="52" height="38" rx="4" fill="${YEL}"/><path d="M-34 -92 L0 -128 L34 -92z" fill="${RED}"/>
<path d="M-60 -120 q-30 -10 -10 -34 q20 -26 50 -10 q24 -22 52 0 q30 4 14 34z" fill="#6b7480" transform="translate(30 10)"/><polygon points="90,-110 70,-80 84,-80 72,-50 100,-90 86,-90" fill="${YEL}" opacity="${_sin(u*8)>0.4?1:0}"/>
${wave(104,u,'#3f86b8',9)}`;
IL.navio=u=>`<g transform="rotate(${_sin(u*2)*4} 0 90)"><path d="M-100 40 h200 l-36 62 h-128z" fill="#8a5a2a"/><path d="M0 40 V-130" stroke-width="5"/><path d="M0 -120 q86 30 78 110 H0z" fill="#fff6dc"/><path d="M0 -110 q-70 24 -64 100 H0z" fill="#f2e3b8"/><path d="M0 -128 h46 l-10 16 l10 14 h-46z" fill="${INK}"/><circle cx="14" cy="-116" r="4" fill="#fff" stroke="none"/></g>${wave(98,u,'#3f86b8',8)}`;
IL.colmeia=u=>{const b=(k)=>{const a=u*2.2+k*1.6,x=_cos(a)*(90+k*14),y=_sin(a*1.3)*50-20;return `<g transform="translate(${x.toFixed(1)} ${y.toFixed(1)})"><ellipse cx="-8" cy="-9" rx="9" ry="5" fill="#fff" transform="rotate(${-20+_sin(u*40)*16} -8 -9)"/><ellipse cx="8" cy="-9" rx="9" ry="5" fill="#fff" transform="rotate(${20-_sin(u*40)*16} 8 -9)"/><ellipse rx="14" ry="10" fill="${YEL}"/><path d="M-4 -9 v18 M5 -9 v18" stroke-width="4"/></g>`};
return `<path d="M-64 108 q-12 -110 64 -138 q76 28 64 138z" fill="#f0b43a"/><path d="M-60 70 h120 M-52 30 q52 18 104 0 M-44 -4 q44 14 88 0" fill="none"/><ellipse cx="0" cy="84" rx="20" ry="16" fill="${INK}"/><path d="M0 -30 q-6 -20 6 -26" fill="none"/>`+[0,1,2,3].map(b).join('')};
IL.raio=u=>`<polygon points="${stp(1,0,0)}" fill="none"/><polygon points="26,-132 -56,12 -6,12 -34,132 64,-36 10,-36" fill="${_sin(u*14)>-0.4?YEL:'#fff'}" stroke-width="5"/>${spark(-84,-60,16)}${spark(90,50,14)}${spark(74,-86,10,'#fff')}<text x="86" y="-70" font-size="86" fill="${RED}" stroke="${INK}" stroke-width="4" text-anchor="middle" font-weight="bold" transform="rotate(${_sin(u*3)*8} 86 -70)">*</text>`;
IL.eden=u=>`<circle cx="86" cy="-84" r="30" fill="${YEL}"/>${[...Array(8)].map((_,i)=>`<path d="M86 -84 l${_cos(i*_PI/4+u)*46} ${_sin(i*_PI/4+u)*46}" fill="none"/>`).join('')}
<path d="M-210 60 q80 -70 170 -10 q90 -50 250 10 V150 H-210z" fill="#7cc576"/><path d="M-210 100 q120 -30 420 0 V150 H-210z" fill="#e3b04b"/>
<rect x="-70" y="-10" width="16" height="80" fill="#8a5a2a"/><circle cx="-62" cy="-40" r="52" fill="#4fa860"/><circle cx="-84" cy="-34" r="7" fill="${RED}"/><circle cx="-42" cy="-48" r="7" fill="${RED}"/><circle cx="-60" cy="-14" r="7" fill="${RED}"/>
<g transform="translate(60 84) rotate(${_sin(u*2)*6})"><circle r="26" fill="${RED}"/><path d="M0 -26 q-2 -16 10 -22" fill="none" stroke-width="4"/><path d="M4 -34 q16 -16 28 0 q-18 8 -28 0z" fill="#4fa860"/></g>`;
IL.duna=u=>{const r=1+_sin(u*2)*0.06;return `<circle cx="70" cy="-100" r="26" fill="#ffdca0"/><circle cx="106" cy="-70" r="14" fill="#fff0cf"/>
<path d="M-210 70 q70 -60 150 -10 q80 -60 160 0 q60 -40 130 10 V150 H-210z" fill="#e8b86a"/>
<g transform="translate(0 40) scale(${r})"><path d="M-62 30 q-10 -110 62 -120 q72 10 62 120z" fill="#8a6a50"/><ellipse cy="-10" rx="58" ry="22" fill="#4a2a22"/>${[...Array(14)].map((_,i)=>{const a=i*_PI*2/14+u*0.6;return `<polygon points="${(_cos(a)*54).toFixed(1)},${(_sin(a)*20-10).toFixed(1)} ${(_cos(a+0.2)*30).toFixed(1)},${(_sin(a+0.2)*11-10).toFixed(1)} ${(_cos(a-0.2)*30).toFixed(1)},${(_sin(a-0.2)*11-10).toFixed(1)}" fill="#fff6dc" stroke-width="2"/>`}).join('')}</g>
<path d="M-210 110 q150 -30 420 0 V160 H-210z" fill="#d9a050"/>`};
IL.destino=u=>`<path d="M-120 120 q10 -150 120 -210 q110 60 120 210z" fill="#1d4a2a"/><path d="M-70 110 q-10 -140 70 -170 q80 30 70 170z" fill="#2f7a3d"/>
<path d="M-40 -34 q40 -24 80 0 v62 q-40 30 -80 0z" fill="#aab4bc"/><path d="M-30 -2 h22 M8 -2 h22" stroke="${YEL}" stroke-width="${6+_sin(u*6)*2}" /><path d="M-14 36 h28 M0 12 v14" fill="none"/><circle cx="-34" cy="-26" r="3" fill="#6c757d" stroke="none"/><circle cx="34" cy="-26" r="3" fill="#6c757d" stroke="none"/>
<circle cx="-18" cy="2" r="${18+_sin(u*6)*3}" fill="${GRN}" opacity=".25" stroke="none"/><circle cx="18" cy="2" r="${18+_sin(u*6)*3}" fill="${GRN}" opacity=".25" stroke="none"/>`;
IL.trevo=u=>`<g transform="rotate(${_sin(u*2)*8})">${[[-26,-26],[26,-26],[-26,26],[26,26]].map(([x,y])=>`<path d="M0 0 q${x*1.4} ${y*0.2} ${x*1.2} ${y*1.2} q${-x*0.2} ${y*0.4} ${-x*1.2} ${-y*0.2}z" fill="${GRN}" transform="rotate(0)"/>`).join('')}<circle r="14" fill="${GRN}"/><path d="M0 14 q10 50 40 80" fill="none" stroke-width="6"/></g>
<g transform="translate(86 70) rotate(${u*160%360})"><rect x="-22" y="-22" width="44" height="44" rx="8" fill="#fff"/><circle cx="-9" cy="-9" r="4" fill="${INK}"/><circle cx="9" cy="9" r="4" fill="${INK}"/><circle r="4" fill="${INK}"/></g>${spark(-90,-70,14)}${spark(88,-80,10,YEL)}`;
IL.montanha=u=>`<path d="M-210 90 L-90 -40 L-20 40 L70 -90 L210 90z" fill="#9ec0d8"/><path d="M70 -90 L40 -48 l22 8 l12 -16 l14 18 l24 -10z" fill="#fff"/><path d="M-90 -40 l-24 30 l22 -6 l14 10 l16 -18z" fill="#fff"/>
<path d="M-210 110 L-60 -10 L40 110z" fill="#6aa38a"/><path d="M-30 110 L90 10 L210 110z" fill="#4d8a73"/>${[-150,-110,120,160].map(x=>`<path d="M${x} 108 l14 -44 l14 44z" fill="#2f6b4a"/>`).join('')}<path d="M10 108 l22 -34 l22 34z" fill="${RED}"/><circle cx="-130" cy="-80" r="22" fill="${YEL}"/>`;
IL.mario=u=>`<circle r="140" fill="#3a2a6a"/><circle cx="-70" cy="-60" r="3" fill="#fff" stroke="none"/><circle cx="80" cy="-40" r="3" fill="#fff" stroke="none"/><circle cx="-40" cy="80" r="3" fill="#fff" stroke="none"/><ellipse rx="170" ry="30" fill="none" stroke="#c9a8f0" stroke-width="5" transform="rotate(-20)"/>
<g transform="rotate(${_sin(u*2)*10})"><polygon points="${stp(5,86,40)}" fill="${YEL}" stroke-width="5"/><ellipse cx="-14" cy="-4" rx="6" ry="12" fill="${INK}" stroke="none"/><ellipse cx="14" cy="-4" rx="6" ry="12" fill="${INK}" stroke="none"/><path d="M-12 22 q12 12 24 0" fill="none"/></g>
<g transform="translate(70 80) rotate(-14)"><path d="M-30 12 q0 -40 30 -40 q30 0 30 40z" fill="${RED}"/><path d="M-34 12 h80 q4 12 -18 14 h-60z" fill="#b8302c"/><circle cy="-8" r="11" fill="#fff"/><text y="-2" font-size="16" text-anchor="middle" fill="${RED}" stroke="none" font-weight="bold">M</text></g>`;
IL.altar=u=>`<circle cx="0" cy="-30" r="86" fill="#b3262e"/><path d="M-130 110 l22 -70 h216 l22 70z" fill="#7a7f87"/><rect x="-90" y="40" width="180" height="22" fill="#5f646b"/>
${[-60,0,60].map((x,i)=>`<rect x="${x-9}" y="${-8-(i%2)*10}" width="18" height="${50+(i%2)*10}" fill="#fff6dc"/><path d="M${x} ${-44-(i%2)*10+_sin(u*9+i)*3} q-12 20 0 34 q12 -14 0 -34z" fill="${YEL}" stroke="${RED}" stroke-width="2"/>`).join('')}`;
IL.xadrez=u=>`<g transform="translate(0 70)">${[...Array(8)].map((_,i)=>`<rect x="${-120+(i%4)*60+((i>>2)%2)*0}" y="${(i>>2)*28}" width="60" height="28" fill="${((i%4)+(i>>2))%2?INK:'#fff6dc'}"/>`).join('')}</g>
<g transform="translate(0 ${_sin(u*3)*3})"><ellipse cy="70" rx="46" ry="12" fill="#fff6dc"/><path d="M-34 70 q4 -70 -14 -120 h96 q-18 50 -14 120z" fill="#fff6dc" transform="translate(-14 0)"/><circle cx="0" cy="-70" r="14" fill="#fff6dc"/><path d="M-46 -52 l8 -30 l14 20 l14 -30 l14 30 l14 -20 l8 30z" fill="${GOLD}" transform="translate(0 4)"/></g>`;
IL.mascara=u=>`<path d="M-100 -20 q100 -50 200 0 q4 60 -50 76 q-30 4 -50 -26 q-20 30 -50 26 q-54 -16 -50 -76z" fill="#c25ad8"/><ellipse cx="-50" cy="6" rx="26" ry="16" fill="#fff6dc"/><ellipse cx="50" cy="6" rx="26" ry="16" fill="#fff6dc"/><circle cx="-80" cy="-20" r="7" fill="${YEL}"/><circle cx="0" cy="-34" r="9" fill="#5fd0e0"/><circle cx="80" cy="-20" r="7" fill="${YEL}"/>
${spark(-120+_sin(u*3)*6,-70,16)}${spark(120,-60+_sin(u*4)*6,14,'#f2d6ff')}${spark(-70,70,12,YEL)}${spark(90,70,16)}`;
IL.drama=u=>`<g transform="translate(-52 0) rotate(${-10+_sin(u*3)*4})"><path d="M-66 -70 q66 -30 132 0 q10 110 -66 130 q-76 -20 -66 -130z" fill="${YEL}"/><path d="M-40 -24 q14 -14 28 0 M12 -24 q14 -14 28 0" fill="none" stroke-width="4"/><path d="M-34 8 q34 40 68 0" fill="none" stroke-width="5"/></g>
<g transform="translate(60 30) rotate(${12-_sin(u*3)*4})"><path d="M-60 -70 q60 -30 120 0 q10 100 -60 120 q-70 -20 -60 -120z" fill="#7fb6e6"/><path d="M-36 -26 q14 10 28 0 M10 -26 q14 10 28 0" fill="none" stroke-width="4"/><path d="M-30 30 q30 -34 60 0" fill="none" stroke-width="5"/></g>`;
IL.teia=u=>`<g transform="translate(-130 -130)">${[0,15,30,45,60,75,90].map(a=>`<path d="M0 0 l${_cos(a*_PI/180)*340} ${_sin(a*_PI/180)*340}" fill="none" stroke="#fff" stroke-width="3"/>`).join('')}${[60,120,180,240].map(r=>`<path d="M${r} 0 ${[15,30,45,60,75,90].map(a=>`L${(_cos(a*_PI/180)*r).toFixed(0)} ${(_sin(a*_PI/180)*r).toFixed(0)}`).join(' ')}" fill="none" stroke="#fff" stroke-width="3"/>`).join('')}</g>
<g transform="translate(40 ${-20+_sin(u*2)*14})"><path d="M0 -200 V-30" stroke="#fff" fill="none" stroke-width="3"/>${[-1,1].map(s=>[0,1,2,3].map(i=>`<path d="M0 8 q${s*(30+i*6)} ${-30+i*18} ${s*(50+i*8)} ${-10+i*26}" fill="none" stroke-width="5"/>`).join('')).join('')}<ellipse cy="14" rx="26" ry="32" fill="${RED}"/><circle cy="-22" r="18" fill="#2a4fb0"/><ellipse cx="-8" cy="-24" rx="6" ry="8" fill="#fff" stroke="none"/><ellipse cx="8" cy="-24" rx="6" ry="8" fill="#fff" stroke="none"/></g>`;
IL.estrada=u=>`<path d="M-30 -60 L30 -60 L170 130 L-170 130z" fill="#5d646c"/><path d="M0 -50 V130" stroke="${YEL}" stroke-width="6" stroke-dasharray="18 22" stroke-dashoffset="${-u*80}" fill="none"/><rect x="-70" y="-120" width="140" height="52" rx="6" fill="#2e7d4f"/><text y="-84" font-size="32" text-anchor="middle" fill="#fff" stroke="none" font-weight="bold">REACHER</text><path d="M-34 -68 v60 M34 -68 v60" fill="none" stroke-width="6"/>
<g transform="translate(-100 70) rotate(${-10+_sin(u*4)*6})"><rect x="-26" y="0" width="52" height="56" rx="14" fill="#e9b98f"/><rect x="-10" y="-52" width="22" height="64" rx="11" fill="#e9b98f"/><path d="M-26 20 h52 M-26 38 h52" fill="none"/></g>`;
IL.placa=u=>`<path d="M-50 -76 q50 -84 100 0" fill="none" stroke-width="5"/><g transform="rotate(${_sin(u*2)*5} 0 -76)"><rect x="-56" y="-76" width="112" height="170" rx="40" fill="#c9ced6"/><circle cx="0" cy="-48" r="12" fill="#fff6dc"/><text y="-4" font-size="26" text-anchor="middle" fill="${INK}" stroke="none" font-weight="bold">NEAGLEY</text><path d="M-34 14 h68 M-34 34 h68 M-34 54 h46" fill="none" stroke-width="4"/></g>`;
IL.relogio3=u=>`<g transform="rotate(${_sin(u*30)*3})"><circle r="104" fill="#fff"/><circle r="104" fill="none" stroke-width="8"/>${[...Array(12)].map((_,i)=>`<path d="M${_cos(i*_PI/6)*86} ${_sin(i*_PI/6)*86} L${_cos(i*_PI/6)*98} ${_sin(i*_PI/6)*98}" fill="none" stroke-width="5"/>`).join('')}<path d="M0 0 L0 -64" stroke-width="7" fill="none" transform="rotate(${u*120})"/><path d="M0 0 L0 -84" stroke="${RED}" stroke-width="4" fill="none" transform="rotate(${u*720})"/><circle r="8" fill="${INK}"/></g><circle cx="-84" cy="-96" r="28" fill="${RED}"/><circle cx="84" cy="-96" r="28" fill="${RED}"/><text x="0" y="-140" font-size="0" fill="none">.</text>
<path d="M-130 110 h50 l12 -30 l16 56 l18 -42 h60" fill="none" stroke="${RED}" stroke-width="5"/>`;
IL.carro=u=>`<rect x="-210" y="40" width="30" height="80" fill="#9aa3ad"/><rect x="-170" y="0" width="40" height="120" fill="#7e8892"/><rect x="150" y="10" width="36" height="110" fill="#9aa3ad"/>
<g transform="translate(${_sin(u*2)*8} 0)"><path d="M-110 70 h210 q10 -14 -2 -26 l-40 -8 l-30 -34 h-70 l-26 34 l-30 6 q-14 14 -12 28z" fill="#2a4f9a"/><path d="M-60 36 l20 -26 h50 l22 26z" fill="#cfe9f5"/><circle cx="-62" cy="76" r="24" fill="${INK}"/><circle cx="62" cy="76" r="24" fill="${INK}"/><circle cx="-62" cy="76" r="9" fill="#bbb"/><circle cx="62" cy="76" r="9" fill="#bbb"/><polygon points="108,52 150,38 150,66" fill="${YEL}" opacity=".7" stroke="none"/></g>
<circle cx="-110" cy="${96-(u*40)%30}" r="12" fill="#ccc" stroke="none" opacity=".6"/>`;
IL.natal=u=>`<polygon points="0,-130 -50,-70 50,-70" fill="#2f8a4a"/><polygon points="0,-90 -70,-10 70,-10" fill="#2f8a4a"/><polygon points="0,-40 -90,50 90,50" fill="#2f8a4a"/><rect x="-14" y="50" width="28" height="30" fill="#8a5a2a"/>
<polygon points="${stp(5,22,9)}" transform="translate(0 -134)" fill="${YEL}"/>${[[-30,-60],[20,-30],[-50,10],[40,20],[0,34]].map(([x,y],i)=>`<circle cx="${x}" cy="${y}" r="7" fill="${i%2?RED:YEL}" opacity="${0.6+0.4*_sin(u*6+i)}"/>`).join('')}
<rect x="-120" y="76" width="50" height="44" fill="${RED}"/><path d="M-95 76 v44 M-120 98 h50" fill="none" stroke="${YEL}" stroke-width="6"/><rect x="70" y="86" width="44" height="34" fill="#4f9fd1"/><path d="M92 86 v34" fill="none" stroke="#fff" stroke-width="6"/>${[...Array(8)].map((_,i)=>`<circle cx="${-140+i*40}" cy="${((u*50+i*45)%260)-130}" r="4" fill="#fff" stroke="none"/>`).join('')}`;
IL.caos=u=>`<polygon points="${stp(12,130,70,u*0.5)}" fill="${YEL}" stroke-width="5"/><polygon points="${stp(10,90,50,-u*0.7)}" fill="${RED}" stroke-width="4"/>${[...Array(6)].map((_,i)=>`<rect x="-14" y="-18" width="28" height="36" fill="#fff" transform="translate(${_cos(u*2+i)*(120+i*8)} ${_sin(u*2+i*1.3)*(90)}) rotate(${u*90+i*50})"/>`).join('')}<text y="18" font-size="64" text-anchor="middle" fill="#fff" stroke="${INK}" stroke-width="5" paint-order="stroke" font-weight="bold">!?</text>`;
IL.clicker=u=>`<ellipse cy="26" rx="62" ry="82" fill="#3a3a44"/>${[...Array(9)].map((_,i)=>{const a=-_PI*0.95+i*_PI*1.9/8;return `<ellipse rx="22" ry="52" fill="${i%2?'#f08a5d':'#f6b27a'}" transform="translate(${_cos(a)*58} ${_sin(a)*66-20}) rotate(${a*180/_PI+90})" stroke-width="3"/>`}).join('')}<ellipse cy="-6" rx="50" ry="62" fill="#4a4a55"/><path d="M-30 6 q30 30 60 0" fill="none" stroke-width="5"/><path d="M-24 -10 q8 -8 16 0 M8 -10 q8 -8 16 0" fill="none" stroke-width="4"/>${[...Array(10)].map((_,i)=>`<circle cx="${_cos(i*1.9)*(100+(u*20+i*9)%40)}" cy="${-((u*30+i*37)%220)+100}" r="3" fill="#ffe27a" stroke="none"/>`).join('')}`;
IL.capacete=u=>`<path d="M-78 40 q-12 -128 78 -136 q90 8 78 136 q-30 40 -78 40 q-48 0 -78 -40z" fill="#aab4bc"/><path d="M-60 -24 h120 v34 q-30 8 -50 0 v34 h-20 v-34 q-20 8 -50 0z" fill="${INK}"/><path d="M-60 -70 q60 -34 120 0" fill="none" stroke="#fff" stroke-width="5" opacity=".7"/><path d="M-78 40 q30 40 78 40 q48 0 78 -40" fill="none"/>${spark(100,-80+_sin(u*3)*5,14)}`;
IL.quarteto=u=>`<circle r="84" fill="#2a63c4"/><circle r="84" fill="none" stroke="#fff" stroke-width="6" transform="scale(.88)"/><text y="38" font-size="120" text-anchor="middle" fill="#fff" stroke="${INK}" stroke-width="5" paint-order="stroke" font-weight="bold">4</text>
<path d="M80 40 q${40+_sin(u*3)*20} ${-50} 80 ${-10+_sin(u*3)*10}" fill="none" stroke="#e9b98f" stroke-width="20" stroke-linecap="round"/><path d="M80 40 q${40+_sin(u*3)*20} ${-50} 80 ${-10+_sin(u*3)*10}" fill="none" stroke="${INK}" stroke-width="4"/><path d="M-70 -70 q-30 -30 -4 -60 q-6 36 20 40" fill="${RED}"/>`;
IL.anel=u=>`<ellipse cx="0" cy="40" rx="62" ry="70" fill="none" stroke="${GOLD}" stroke-width="18"/><ellipse cx="0" cy="40" rx="62" ry="70" fill="none" stroke="${INK}" stroke-width="3" transform="scale(1.07)"/><polygon points="-40,-30 40,-30 56,-60 0,-120 -56,-60" fill="#bfe8f5" stroke-width="5"/><path d="M-56 -60 h112 M-20 -30 l-14 -30 l34 -60 M20 -30 l14 -30 l-34 -60" fill="none" stroke-width="3"/>${spark(-86,-90,16)}${spark(90,-70+_sin(u*4)*5,12,YEL)}
<g transform="translate(-100 90) rotate(-12)"><rect x="-44" y="-18" width="88" height="40" fill="#5fb878"/><circle r="12" fill="#3f8f58"/></g>`;
IL.xerife=u=>`<path d="M-210 110 H210 V150 H-210z" fill="#e3b04b"/><g transform="translate(0 ${_sin(u*2)*3})"><ellipse cy="-20" rx="130" ry="26" fill="#c9954a"/><path d="M-70 -24 q4 -80 70 -84 q66 4 70 84z" fill="#d9a85a"/><path d="M-68 -34 q68 14 136 0" fill="none" stroke="#6a4222" stroke-width="8"/></g>
<g transform="translate(-70 70)"><polygon points="${stp(6,40,20)}" fill="${YEL}" stroke-width="4"/><circle r="9" fill="#fff6dc"/></g><g transform="translate(76 76) rotate(-8)"><path d="M-44 -22 q44 -14 88 0 q4 40 -44 44 q-48 -4 -44 -44z" fill="#bfe8f5"/><path d="M-44 -12 l-40 -26 M44 -12 l40 -26" fill="none"/></g>`;
IL.monstro=u=>{const j=_sin(u*3)*5;return `<path d="M-130 150 V60 l30 -20 l10 -60 l30 10 l10 -90 q60 -80 130 0 l10 90 l30 -10 l10 60 l30 20 V150z" fill="#2b2f3a"/><path d="M-70 -90 l-30 -64 l50 34z M70 -90 l30 -64 l-50 34z" fill="#3a3f4c"/><circle cx="-34" cy="-60" r="${11+_sin(u*5)*2}" fill="${RED}"/><circle cx="34" cy="-60" r="${11+_sin(u*5)*2}" fill="${RED}"/><path d="M-50 -20 q50 ${30+j} 100 0 l-8 14 l-12 -10 l-14 14 l-16 -14 l-14 14 l-14 -10 z" fill="#fff6dc" stroke-width="2"/>
${[-110,-70,-30,20,70,110].map((x,i)=>`<rect x="${x-14}" y="${90-(i*17)%34}" width="28" height="${70+(i*17)%34}" fill="${i%2?'#6b7480':'#8a95a3'}"/>`).join('')}`};
const IW=(n,t,t0,W,H,k=1,dx=0,dy=0)=>G(pop(t,t0),W*0.5+dx,H*0.58+dy,`<g transform="translate(${W*0.5+dx} ${H*0.58+dy}) scale(${(Math.min(W,H)/340)*k})" stroke-width="3">${IL[n](Math.max(0,t-t0))}</g>`);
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
   {bg:['checks','#bfe8c9'],t0:23.1,draw:(t,t0,W,H)=>IW('camin',t,23.1,W,H,1.1)+BOX(t,23.26,'RESGATE IMPLACÁVEL',W*0.5,H*0.12,15,YEL,INK,-3)+BOX(t,24.3,'2025',W*0.5,H*0.9,30,'#fff',INK,3)},
   {bg:['speed','#d9c7f2'],t0:25.7,draw:(t,t0,W,H)=>IW('farol',t,25.7,W,H,1.1)+BOX(t,25.82,'MISSÃO REFÚGIO',W*0.5,H*0.12,18,YEL,INK,-3)+BOX(t,26.7,'JAN 2026',W*0.5,H*0.9,22,'#fff',INK,3)}]},
 {a:28.4,b:36.4,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['sun','#ffe0a8'],t0:28.5,draw:(t,t0,W,H)=>IW('navio',t,28.5,W,H,1.1)+BOX(t,28.82,'CÓDIGO: VINGANÇA',W*0.5,H*0.12,16,RED,'#fff',-3)+CAP(t,30.02,'NO FIM DO VERÃO',10,H-40,W-20)},
   {l:1,bg:['night','#31485a'],t0:31.0,draw:(t,t0,W,H)=>IW('colmeia',t,31.0,W,H,1.1)+CAP(t,31.06,'JÁ TEM',10,10,W-20,'#fff6b8')+BOX(t,31.38,'BEEKEEPER',W*0.5,H*0.12,24,YEL,INK,-3)+calend(W*0.3,H*0.78,0.6,t,32.2,'JAN')+BOX(t,32.62,'2027',W*0.7,H*0.9,26,RED,'#fff',3)},
   {l:2,bg:['dots','#d5d9e0'],t0:34.2,draw:(t,t0,W,H)=>CAP(t,34.36,'TODOS TÊM UMA COISA',10,10,W-16)+BOX(t,35.48,'EM COMUM',W*0.5,H*0.6,30,YEL,INK,-3)}]},
 {a:36.4,b:38.3,mode:'walk',layout:'L2',panels:[
   {bg:['speed','#f6a39f'],t0:36.5,shake:1,draw:(t,t0,W,H)=>CAP(t,36.6,'ALGUÉM LEVANDO',14,12,300)+soco(W*0.3,H*0.62,1.6,t)+SFX(t,37.62,'SOCO!',W*0.65,H*0.55,60,-6,RED,W-30)},
   {bg:['dots','#ffe27a'],t0:37.6,draw:(t,t0,W,H)=>K('statham',W*0.5,fy(H),1.9,t,37.7)}]},
 {a:38.3,b:44.4,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['sun','#ffc9c2'],t0:38.4,draw:(t,t0,W,H)=>numero(t,38.5,'5º',W*0.25,H*0.35,70)+K('pugh',W*0.65,fy(H),1.3,t,39.2)+BOX(t,39.44,'FLORENCE PUGH',W*0.5,H*0.1,14,YEL,INK,-3)},
   {l:1,bg:['dots','#cfe6f2'],t0:40.5,draw:(t,t0,W,H)=>IW('raio',t,40.5,W,H,1.1)+BOX(t,40.64,'4 LANÇAMENTOS',W*0.5,H*0.12,22,'#fff',INK,-3)+BOX(t,42.08,'THUNDERBOLTS*',W*0.5,H*0.9,18,RED,'#fff',3)},
   {l:2,bg:['night','#14141c'],t0:42.7,draw:(t,t0,W,H)=>IW('eden',t,42.7,W,H,1.1)+CAP(t,42.94,'MINISSÉRIE',10,10,W-20,'#fff6b8')+BOX(t,43.4,'A LESTE DO ÉDEN',W*0.5,H*0.12,18,YEL,INK,-3)}]},
 {a:44.4,b:55.5,mode:'walk',layout:'L4',panels:[
   {bg:['speed','#ffe0a8'],t0:44.5,draw:(t,t0,W,H)=>IW('duna',t,44.5,W,H,1.1)+BOX(t,44.66,'DUNA: PARTE 3',W*0.5,H*0.12,20,YEL,INK,-3)+K('pugh',W*0.16,fy(H),0.8,t,45.2)+CAP(t,46.08,'PRINCESA IRULAN',10,H-40,W-16)},
   {bg:['dots','#d9c7f2'],t0:46.7,draw:(t,t0,W,H)=>IW('destino',t,46.7,W,H,1.1)+BOX(t,47.3,'VINGADORES: DOUTOR DESTINO',W*0.5,H*0.12,13,RED,'#fff',-3)+K('pugh',W*0.16,fy(H),0.8,t,48.4)+CAP(t,49.0,'DE NOVO COMO A YELENA',10,H-40,W-16)},
   {bg:['checks','#ffe27a'],t0:50.4,draw:(t,t0,W,H)=>CAP(t,50.58,'DUAS ESTREIAS',10,10,W-16)+calend(W*0.5,H*0.6,0.8,t,51.7,'DEZ')},
   {bg:['sun','#bfe8c9'],t0:52.8,draw:(t,t0,W,H)=>CAP(t,52.9,'NOS CINEMAS',10,10,W-16)+BOX(t,53.22,'DEZEMBRO',W*0.5,H*0.5,26,RED,'#fff',-3)+BOX(t,54.04,'DE 2026',W*0.5,H*0.8,24,'#fff',INK,3)}]},
 {a:55.5,b:63.6,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['sun','#bfe8c9'],t0:55.6,draw:(t,t0,W,H)=>numero(t,55.8,'4º',W*0.25,H*0.35,70)+K('anya',W*0.65,fy(H),1.3,t,56.4)+BOX(t,56.66,'ANYA TAYLOR-JOY',W*0.5,H*0.1,11,YEL,INK,-3)},
   {l:1,bg:['dots','#f2d6ff'],t0:57.8,draw:(t,t0,W,H)=>IW('xadrez',t,57.8,W,H,1.1)+CAP(t,57.98,'A BETH HARMON DE',10,10,W-16)+BOX(t,58.84,'O GAMBITO DA RAINHA',W*0.5,H*0.12,16,RED,'#fff',-3)},
   {l:2,bg:['night','#31485a'],t0:59.9,draw:(t,t0,W,H)=>BOX(t,60.0,'5 LANÇAMENTOS',W*0.5,H*0.3,22,'#fff',INK,-3)+CAP(t,61.0,'ENTRE 2025 E 2026',10,H-40,W-16,'#fff')}]},
 {a:63.6,b:69.6,mode:'walk',layout:'L4',panels:[
   {bg:['night','#14141c'],t0:63.7,draw:(t,t0,W,H)=>IW('trevo',t,63.7,W,H,1.1)+CAP(t,63.86,'MINISSÉRIE',10,10,W-16,'#fff6b8')+BOX(t,64.26,'LUCKY',W*0.5,H*0.12,28,YEL,INK,-3)},
   {bg:['sun','#ffe0a8'],t0:65.0,draw:(t,t0,W,H)=>IW('montanha',t,65.0,W,H,1.1)+BOX(t,65.58,'ENTRE MONTANHAS',W*0.5,H*0.12,18,RED,'#fff',-3)},
   {bg:['speed','#f6a39f'],t0:66.5,draw:(t,t0,W,H)=>IW('mario',t,66.5,W,H,1.1)+BOX(t,66.64,'SUPER MARIO GALAXY',W*0.5,H*0.12,14,YEL,INK,-3)+BOX(t,67.9,'O FILME',W*0.5,H*0.9,22,'#fff',INK,3)},
   {bg:['dots','#d9c7f2'],t0:68.4,draw:(t,t0,W,H)=>IW('altar',t,68.4,W,H,1.1)+BOX(t,68.52,'SACRIFÍCIO',W*0.5,H*0.12,22,RED,'#fff',3)}]},
 {a:69.6,b:74.7,mode:'walk',layout:'L2',panels:[
   {bg:['checks','#ffe27a'],t0:69.7,draw:(t,t0,W,H)=>CAP(t,69.66,'E AINDA TEM A',14,12,300)+CAP(t,70.3,'ESTREIA NOS CINEMAS',W*0.4,H*0.35,W*0.55,'#fff6b8')+calend(W*0.5,H*0.7,0.7,t,71.3,'DEZ')},
   {bg:['dots','#cfe6f2'],t0:72.9,draw:(t,t0,W,H)=>IW('duna',t,72.9,W,H,1.1)+BOX(t,73.12,'DUNA',W*0.5,H*0.12,26,YEL,INK,-3)+BOX(t,73.9,'PARTE 3',W*0.5,H*0.9,22,'#fff',INK,3)}]},
 {a:74.7,b:78.2,mode:'walk',layout:'L2',panels:[
   {bg:['sun','#d9c7f2'],t0:74.8,draw:(t,t0,W,H)=>numero(t,75.0,'3º',W*0.25,H*0.4,90)+K('zendaya',W*0.68,fy(H),1.6,t,75.7)+BOX(t,76.06,'ZENDAYA',W*0.65,H*0.12,22,YEL,INK,-3)},
   {bg:['dots','#ffe27a'],t0:77.0,draw:(t,t0,W,H)=>BOX(t,77.06,'5 LANÇAMENTOS',W*0.5,H*0.5,28,RED,'#fff',-3)}]},
 {a:78.2,b:84.0,mode:'walk',layout:'L4',panels:[
   {bg:['night','#31485a'],t0:78.3,draw:(t,t0,W,H)=>IW('mascara',t,78.3,W,H,1.1)+CAP(t,78.52,'A SÉRIE',10,10,W-16,'#fff6b8')+BOX(t,78.74,'EUFORIA',W*0.5,H*0.12,24,YEL,INK,-3)},
   {bg:['sun','#ffe0a8'],t0:80.3,draw:(t,t0,W,H)=>IW('drama',t,80.3,W,H,1.1)+BOX(t,80.46,'O DRAMA',W*0.5,H*0.12,26,RED,'#fff',-3)},
   {bg:['dots','#ffc9c2'],t0:80.7,draw:(t,t0,W,H)=>IW('navio',t,80.7,W,H,1.1)+BOX(t,80.8,'A ODISSEIA',W*0.5,H*0.12,24,YEL,INK,3)},
   {bg:['speed','#f6a39f'],t0:82.1,draw:(t,t0,W,H)=>IW('teia',t,82.1,W,H,1.1)+BOX(t,82.2,'HOMEM-ARANHA',W*0.5,H*0.12,18,RED,'#fff',-3)+BOX(t,83.08,'UM NOVO DIA',W*0.5,H*0.9,20,'#fff',INK,3)}]},
 {a:84.0,b:88.3,mode:'walk',layout:'L2',panels:[
   {bg:['checks','#ffe27a'],t0:84.05,draw:(t,t0,W,H)=>CAP(t,84.12,'E AINDA TEM A',14,12,300)+BOX(t,84.68,'GRANDE ESTREIA',W*0.5,H*0.45,20,YEL,INK,-3)+BOX(t,85.6,'DE DEZEMBRO',W*0.5,H*0.75,22,RED,'#fff',3)},
   {bg:['dots','#cfe6f2'],t0:86.6,draw:(t,t0,W,H)=>IW('duna',t,86.6,W,H,1.1)+BOX(t,86.84,'DUNA',W*0.5,H*0.12,26,YEL,INK,-3)+BOX(t,87.4,'PARTE 3',W*0.5,H*0.9,22,'#fff',INK,3)}]},
 {a:88.3,b:97.0,mode:'walk',layout:'L2',panels:[
   {bg:['sun','#fff6b8'],t0:88.4,draw:(t,t0,W,H)=>CAP(t,88.44,'DOIS DESSES FILMES SÃO OS',14,12,320)+trofeu(W*0.3,H*0.88,1.3,t)+BOX(t,89.58,'MAIORES SUCESSOS',W*0.62,H*0.4,22,YEL,INK,-3)+BOX(t,90.64,'DE BILHETERIA',W*0.62,H*0.7,22,RED,'#fff',3)},
   {bg:['dots','#d9c7f2'],t0:91.6,draw:(t,t0,W,H)=>K('zendaya',W*0.3,fy(H),1.6,t,91.9)+CAP(t,92.0,'VAI DESAPARECER',W*0.45,H*0.2,W*0.52,YEL)+CAP(t,93.9,'POR UM TEMPO',W*0.45,H*0.45,W*0.52,'#fff')+BOX(t,95.18,'DEPOIS DE 5, EU ENTENDO',W*0.5,H*0.8,18,'#fff',INK,-3)}]},
 {a:97.0,b:102.5,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['sun','#d9c7f2'],t0:97.1,draw:(t,t0,W,H)=>numero(t,97.3,'2º',W*0.25,H*0.3,90)+K('ritchson',W*0.6,fy(H),1.5,t,98.0)+BOX(t,98.3,'ALAN RITCHSON',W*0.5,H*0.12,18,YEL,INK,-3)},
   {l:1,bg:['dots','#bfe8c9'],t0:99.9,draw:(t,t0,W,H)=>BOX(t,100.24,'7 LANÇAMENTOS',W*0.5,H*0.4,22,RED,'#fff',-3)},
   {l:2,bg:['night','#14141c'],t0:101.5,draw:(t,t0,W,H)=>IW('estrada',t,101.5,W,H,1.1)+CAP(t,101.72,'A SÉRIE',10,10,W-20,'#fff6b8')+BOX(t,101.92,'REACHER',W*0.5,H*0.12,30,YEL,INK,3)}]},
 {a:102.5,b:107.8,mode:'walk',layout:'L4',panels:[
   {bg:['dots','#ffe0a8'],t0:102.6,draw:(t,t0,W,H)=>IW('placa',t,102.6,W,H,1.1)+CAP(t,102.72,'A DERIVADA',10,10,W-16)+BOX(t,103.14,'NEAGLEY',W*0.5,H*0.12,28,RED,'#fff',-3)},
   {bg:['speed','#f6a39f'],t0:104.4,draw:(t,t0,W,H)=>IW('relogio3',t,104.4,W,H,1.1)+BOX(t,104.54,'TRÊS HORAS PARA VIVER',W*0.5,H*0.12,13,YEL,INK,3)},
   {bg:['checks','#cfe6f2'],t0:105.9,draw:(t,t0,W,H)=>IW('carro',t,105.9,W,H,1.1)+BOX(t,106.04,'MOTOR CITY',W*0.5,H*0.12,22,RED,'#fff',-3)},
   {bg:['night','#31485a'],t0:107.0,draw:(t,t0,W,H)=>IW('robo',t,107.0,W,H,1.1)+BOX(t,107.1,'MÁQUINA DE GUERRA',W*0.5,H*0.12,16,YEL,INK,3)}]},
 {a:107.8,b:111.2,mode:'walk',layout:'L2',panels:[
   {bg:['sun','#ffe27a'],t0:107.9,draw:(t,t0,W,H)=>IW('natal',t,107.9,W,H,1.1)+BOX(t,108.14,'MISSÃO RESGATE DE NATAL',W*0.5,H*0.12,13,RED,'#fff',-3)},
   {bg:['dots','#d9c7f2'],t0:109.7,draw:(t,t0,W,H)=>IW('caos',t,109.7,W,H,1.1)+BOX(t,109.78,'UM DIA FORA DE CONTROLE',W*0.5,H*0.12,13,YEL,INK,3)}]},
 {a:111.2,b:116.1,mode:'walk',layout:'L2',panels:[
   {bg:['night','#31485a'],t0:111.3,draw:(t,t0,W,H)=>CAP(t,111.32,'PARECE QUE ESSE CARA',14,12,330,'#fff6b8')+K('ritchson',W*0.5,fy(H),1.6,t,111.8)+BOX(t,112.36,'NÃO DORME',W*0.55,H*0.3,26,RED,'#fff',-3)},
   {bg:['speed','#f6a39f'],t0:113.0,draw:(t,t0,W,H)=>CAP(t,113.24,'O ATOR DE AÇÃO',14,12,300)+BOX(t,114.06,'QUE FAZ OS OUTROS',W*0.5,H*0.45,20,YEL,INK,-3)+BOX(t,114.68,'PARECEREM PEQUENOS',W*0.5,H*0.75,16,RED,'#fff',3)}]},
 {a:116.1,b:120.9,mode:'walk',layout:'L2',panels:[
   {bg:['sun','#ffe27a'],t0:116.2,draw:(t,t0,W,H)=>numero(t,116.5,'1º',W*0.25,H*0.4,90)+K('pascal',W*0.68,fy(H),1.6,t,118.0)+BOX(t,118.64,'PEDRO PASCAL',W*0.62,H*0.12,18,YEL,INK,-3)},
   {bg:['speed','#f6a39f'],t0:119.8,draw:(t,t0,W,H)=>BOX(t,120.0,'7 LANÇAMENTOS',W*0.5,H*0.5,32,RED,'#fff',-3)}]},
 {a:120.9,b:129.4,mode:'walk',layout:'L4',panels:[
   {bg:['night','#14141c'],t0:121.0,draw:(t,t0,W,H)=>IW('clicker',t,121.0,W,H,1.1)+BOX(t,121.32,'THE LAST OF US',W*0.5,H*0.12,22,YEL,INK,-3)},
   {bg:['speed','#bfe8c9'],t0:122.5,draw:(t,t0,W,H)=>IW('capacete',t,122.5,W,H,1.1)+K('grogu',W*0.3,fy(H),1.2,t,123.3)+CAP(t,122.7,'STAR WARS',10,10,W-16,'#fff6b8')+BOX(t,123.28,'O MANDALORIANO',W*0.6,H*0.12,13,YEL,INK,-3)+BOX(t,124.18,'E GROGU',W*0.6,H*0.9,22,'#fff',INK,3)},
   {bg:['dots','#cfe6f2'],t0:124.7,draw:(t,t0,W,H)=>IW('quarteto',t,124.7,W,H,1.1)+BOX(t,124.82,'QUARTETO FANTÁSTICO',W*0.5,H*0.12,14,RED,'#fff',-3)+BOX(t,126.0,'PRIMEIROS PASSOS',W*0.5,H*0.9,14,'#fff',INK,3)},
   {bg:['sun','#ffc9c2'],t0:127.1,draw:(t,t0,W,H)=>(t<128.5?IW('anel',t,127.1,W,H,1.1):IW('xerife',t,128.5,W,H,1.1))+BOX(t,127.2,'AMORES MATERIALISTAS',W*0.5,H*0.12,13,YEL,INK,-3)+BOX(t,128.66,'EDDINGTON',W*0.5,H*0.9,22,'#fff',INK,3)}]},
 {a:129.4,b:139.4,mode:'walk',layout:'L3',panels:[
   {l:0,bg:['night','#31485a'],t0:129.5,draw:(t,t0,W,H)=>CAP(t,129.52,'E AINDA TEM',14,12,300,'#fff6b8')+BOX(t,130.42,'DUAS GRANDES ESTREIAS',W*0.5,H*0.4,14,YEL,INK,-3)+calend(W*0.5,H*0.75,0.7,t,132.14,'DEZ')},
   {l:1,bg:['dots','#d9c7f2'],t0:134.0,draw:(t,t0,W,H)=>IW('monstro',t,134.0,W,H,1.1)+BOX(t,134.2,'BEHEMOTH',W*0.5,H*0.12,26,RED,'#fff',-3)+CAP(t,135.04,'UMA VIDA COMPOSTA EM PEÇAS',10,H-40,W-16)},
   {l:2,bg:['speed','#ffe0a8'],t0:136.7,draw:(t,t0,W,H)=>IW('destino',t,136.7,W,H,1.1)+BOX(t,136.88,'VINGADORES: DOUTOR DESTINO',W*0.5,H*0.12,13,YEL,INK,-3)}]},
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
