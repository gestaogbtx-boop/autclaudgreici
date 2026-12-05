// Mini personagens (mesmo traço do Linkon; cores e roupas só lembram os originais). Requer comum.js.
const limb=(d,col,w=8)=>`<path d="${d}" stroke="${INK}" stroke-width="${w+5}"/><path d="${d}" stroke="${col}" stroke-width="${w}"/>`;
const hairTop=col=>`<path d="M-27 -76 q0 -27 27 -27 q27 0 27 27 q-27 -15 -54 0 z" fill="${col}"/>`;
const hairLong=col=>`<path d="M-31 -80 q0 -27 31 -27 q31 0 31 27 v40 h-62 z" fill="${col}"/>`;
function mini(o,t){
  const b=Math.sin(t*5+(o.ph||0))*1.5, suit=o.suit, lc=o.limb||suit;
  let s=(o.back||'')+limb('M-9 -12 v10',lc,9)+limb('M9 -12 v10',lc,9)+`<path d="M-15 0 h12 M3 0 h12" stroke="${o.boot||INK}" stroke-width="7"/>`;
  const al=o.armL||'M-17 -40 q-14 8 -12 24', ar=o.armR||'M17 -40 q14 8 12 24';
  s+=limb(al,o.armLc||lc)+limb(ar,lc);
  if(!o.armL) s+=`<circle cx="-29" cy="-15" r="6" fill="${o.glove||o.skin||SKIN}"/>`; if(!o.armR) s+=`<circle cx="29" cy="-15" r="6" fill="${o.glove||o.skin||SKIN}"/>`;
  s+=`<rect x="-17" y="-48" width="34" height="40" rx="9" fill="${suit}"/>`+(o.chest||'');
  s+=`<g transform="translate(0 ${b})">${o.backHead||''}<circle cx="0" cy="-72" r="27" fill="${o.skin||SKIN}"/>${o.hair||''}`;
  if(!o.noface) s+=`<circle cx="-10" cy="-73" r="8" fill="#fff" stroke-width="2.5"/><circle cx="10" cy="-73" r="8" fill="#fff" stroke-width="2.5"/><circle cx="-8" cy="-72" r="2.6" fill="${INK}" stroke="none"/><circle cx="12" cy="-72" r="2.6" fill="${INK}" stroke="none"/><path d="${o.mouth||'M-7 -57 q7 6 14 0'}" stroke-width="2.5"/>`;
  return s+(o.face||'')+'</g>'+(o.front||'');
}
const GOLD='#e9b23c', BLUE='#3f7fd0';
const cloud=(cx,cy,r,n,br)=>{let d='';for(let i=0;i<=n;i++){const a=i/n*2*Math.PI-Math.PI/2,x=cx+r*Math.cos(a),y=cy+r*Math.sin(a);d+=i?`A${br} ${br} 0 0 1 ${x.toFixed(1)} ${y.toFixed(1)} `:`M${x.toFixed(1)} ${y.toFixed(1)} `;}return d+'z'};
const CH={
 ferro:t=>mini({suit:RED,limb:GOLD,boot:RED,glove:RED,hair:hairTop('#3a2a22'),chest:`<circle cx="0" cy="-34" r="7" fill="#9fe8ff" stroke-width="2.5"/>`,face:`<path d="M-6 -52 q6 8 12 0" stroke="#3a2a22" stroke-width="4"/>`},t),
 loki:t=>mini({suit:'#2f7d4f',limb:'#1f2a24',boot:GOLD,back:`<path d="M-20 -46 q-22 30 -16 46 h72 q6 -16 -16 -46 z" fill="#1f5a3a"/>`,backHead:hairLong('#1b1b1b'),hair:hairTop('#1b1b1b')+`<path d="M-22 -92 q22 -12 44 0 l-4 10 q-18 -8 -36 0 z" fill="${GOLD}"/><path d="M-20 -94 q-16 -10 -10 -28 M20 -94 q16 -10 10 -28" stroke="${GOLD}" stroke-width="6"/>`,mouth:'M-8 -58 q10 8 16 -2',chest:`<path d="M-17 -40 l17 14 l17 -14" stroke="${GOLD}" stroke-width="4"/>`},t),
 reed:t=>{const a=12*Math.sin(t*6);return mini({suit:BLUE,boot:'#fff',glove:'#fff',hair:hairTop('#5a3d2b')+`<path d="M-26 -80 v10 M26 -80 v10" stroke="#c9c9c9" stroke-width="5"/>`,chest:`<circle cx="0" cy="-32" r="8" fill="#fff" stroke-width="2.5"/>`,
   armR:`M17 -40 C44 ${-34+a} 44 ${-96-a} 74 ${-92+a*0.5} S104 ${-120-a} 118 ${-104+a}`,front:`<circle cx="118" cy="${-104+a}" r="8" fill="#fff" stroke-width="3"/>`},t)},
 sue:t=>`<g opacity="${(0.6+0.4*Math.sin(t*3.2)).toFixed(2)}">`+mini({suit:BLUE,boot:'#fff',glove:'#fff',backHead:hairLong('#f2d16b'),hair:hairTop('#f2d16b'),chest:`<path d="M-17 -22 h34" stroke="#fff" stroke-width="5"/>`,ph:1},t)+`</g><circle cx="0" cy="-52" r="58" stroke="#fff" stroke-width="3" stroke-dasharray="6 9"/>`,
 johnny:t=>{const k=1+0.1*Math.sin(t*22),fl=`M-30 -4 q-18 -42 -2 -70 q4 20 12 22 q-6 -36 18 -60 q4 32 18 46 q8 -8 6 -22 q22 32 8 84 z`;
   return `<g transform="scale(${(2-k).toFixed(2)} ${k.toFixed(2)})"><path d="${fl}" fill="#f59a23"/><path d="${fl}" fill="#ffe27a" transform="translate(0 -2) scale(.6)"/></g>`+mini({suit:BLUE,boot:'#fff',glove:'#f59a23',hair:`<path d="M-27 -78 q-4 -22 8 -34 q2 12 8 14 q0 -18 12 -28 q2 18 10 24 q6 -6 6 -14 q14 16 10 38 q-27 -14 -54 0 z" fill="#f59a23"/>`,chest:`<circle cx="0" cy="-32" r="8" fill="#fff" stroke-width="2.5"/>`,mouth:'M-8 -58 q8 9 16 0',ph:2},t)},
 ben:t=>{const b=Math.sin(t*5+3)*1.5,O='#e8872e';
   return limb('M-12 -14 v12',O,14)+limb('M12 -14 v12',O,14)+limb('M-30 -50 q-22 10 -18 34',O,13)+limb('M30 -50 q22 10 18 34',O,13)+`<path d="${cloud(-48,-12,9,7,5)}" fill="${O}"/><path d="${cloud(48,-12,9,7,5)}" fill="${O}"/>`+
    `<path d="${cloud(0,-40,26,9,10)}" fill="${O}"/><rect x="-24" y="-30" width="48" height="18" rx="5" fill="${BLUE}"/><g transform="translate(0 ${b})"><path d="${cloud(0,-84,27,10,10)}" fill="${O}"/>
    <path d="M-20 -92 h40" stroke-width="7"/><circle cx="-9" cy="-83" r="6" fill="#fff" stroke-width="2.5"/><circle cx="9" cy="-83" r="6" fill="#fff" stroke-width="2.5"/><circle cx="-8" cy="-82" r="2.4" fill="#2b6cb0" stroke="none"/><circle cx="10" cy="-82" r="2.4" fill="#2b6cb0" stroke="none"/><path d="M-10 -68 q10 6 20 0" stroke-width="3"/>
    <path d="M-4 -106 l4 8 l-6 6 M14 -72 l6 6 M-22 -74 l6 -4" stroke="#9a5413" stroke-width="2.5"/></g><path d="M-10 -52 l6 8 l-4 8 M12 -48 l-4 10" stroke="#9a5413" stroke-width="2.5"/>`},
 yelena:t=>mini({suit:'#7d8a6a',limb:'#4a5240',backHead:`<path d="M10 -96 q30 0 26 40 q-4 20 -14 26" stroke="#f2d16b" stroke-width="9"/>`,hair:hairTop('#f2d16b'),chest:`<path d="M-17 -30 h34 M0 -48 v18" stroke="#4a5240" stroke-width="4"/>`,mouth:'M-6 -57 h12'},t),
 walker:t=>mini({suit:'#1f3566',limb:'#1f3566',boot:RED,glove:RED,hair:`<path d="M-28 -74 q0 -30 28 -30 q28 0 28 30 l-8 2 q-20 -12 -40 0 z" fill="#1f3566"/><path d="M-8 -98 l8 10 l8 -10" stroke="#fff" stroke-width="4"/>`,chest:`<path d="M-17 -32 h34" stroke="${RED}" stroke-width="6"/><path d="M-17 -24 h34" stroke="#fff" stroke-width="4"/>`,mouth:'M-7 -55 q7 -5 14 0',ph:1},t),
 fantasma:t=>`<g opacity="${(0.7+0.3*Math.sin(t*4)).toFixed(2)}">`+mini({suit:'#e8e8ea',limb:'#cfd2d6',boot:'#8d939b',glove:'#cfd2d6',skin:'#cfd2d6',noface:true,backHead:`<path d="M-32 -70 q0 -36 32 -36 q32 0 32 36 q0 20 -8 26 h-48 q-8 -6 -8 -26 z" fill="#f4f4f5"/>`,face:`<path d="M-14 -76 l10 4 M14 -76 l-10 4" stroke-width="5"/><path d="M-8 -58 h16" stroke-width="2.5"/>`,ph:2},t)+'</g>',
 guardiao:t=>`<g transform="scale(1.18)">`+mini({suit:RED,limb:RED,boot:'#7a1f1c',glove:'#fff',hair:`<path d="M-28 -74 q0 -30 28 -30 q28 0 28 30 l-8 2 q-20 -12 -40 0 z" fill="${RED}"/><path d="M0 -104 v20" stroke="#fff" stroke-width="5"/>`,chest:`<path d="M0 -42 l4 9 h9 l-7 6 l3 9 l-9 -6 l-9 6 l3 -9 l-7 -6 h9 z" fill="#fff" stroke-width="2"/>`,face:`<path d="M-20 -62 q20 30 40 0 q-20 8 -40 0 z" fill="#9aa0a6"/>`,ph:3},t)+'</g>',
 bucky:t=>mini({suit:'#27303f',limb:'#27303f',armLc:'#b9c0c8',backHead:hairLong('#4a3426'),hair:hairTop('#4a3426'),front:`<path d="M-22 -34 l-8 4 M-26 -24 l-8 2" stroke="${GOLD}" stroke-width="3"/><circle cx="-29" cy="-15" r="6" fill="#b9c0c8" stroke-width="3"/>`,mouth:'M-6 -56 h12',ph:4},t),
 wolv:t=>mini({suit:'#f2c230',limb:'#2b4fa3',boot:'#2b4fa3',glove:'#2b4fa3',hair:`<path d="M-27 -76 q-10 -30 -2 -40 q6 18 16 20 q13 -8 26 0 q10 -2 16 -20 q8 10 -2 40 q-27 -15 -54 0 z" fill="#1b1b1b"/>`,chest:`<path d="M-17 -36 h34" stroke="#2b4fa3" stroke-width="5"/>`,mouth:'M-8 -55 q8 -6 16 0',face:`<path d="M-18 -84 l12 5 M18 -84 l-12 5" stroke-width="4"/>`,
   front:`<path d="M-33 -12 l-8 18 M-29 -10 l-4 20 M-25 -10 l0 20 M33 -12 l8 18 M29 -10 l4 20 M25 -10 l0 20" stroke="#cfd6dd" stroke-width="3"/>`},t),
 ciclope:t=>mini({suit:'#2b4fa3',limb:'#2b4fa3',boot:'#f2c230',glove:'#f2c230',hair:hairTop('#6b4a2e'),chest:`<path d="M-17 -24 h34" stroke="#f2c230" stroke-width="5"/>`,face:`<rect x="-22" y="-81" width="44" height="14" rx="6" fill="${RED}" stroke-width="3"/><path d="M-14 -74 h28" stroke="#ffd7d2" stroke-width="3"/>`,ph:2},t),
 destino:t=>mini({suit:'#8d939b',limb:'#8d939b',boot:'#5d636b',glove:'#8d939b',skin:'#aab4bd',noface:true,back:`<path d="M-22 -48 q-26 30 -20 48 h84 q6 -18 -20 -48 z" fill="#2f6b45"/>`,backHead:`<path d="M-36 -62 q-4 -48 36 -48 q40 0 36 48 q-6 16 -14 20 h-44 q-8 -4 -14 -20 z" fill="#3d8a58"/>`,
   face:`<rect x="-16" y="-80" width="12" height="7" fill="${INK}" stroke="none"/><rect x="4" y="-80" width="12" height="7" fill="${INK}" stroke="none"/><path d="M-9 -58 h18 M-5 -62 v8 M0 -62 v8 M5 -62 v8" stroke-width="2"/><path d="M0 -70 v6" stroke-width="2"/>`,chest:`<path d="M-17 -30 h34" stroke="#5a4326" stroke-width="5"/><circle cx="0" cy="-30" r="4" fill="${GOLD}" stroke-width="2"/>`},t),
};
const HALO={ferro:'#ffd27a',loki:'#bfe8c9',reed:'#bcd6f5',sue:'#bcd6f5',johnny:'#ffe0a8',ben:'#bcd6f5',yelena:'#dfe5c8',walker:'#c7d2ee',fantasma:'#5a6b78',guardiao:'#ffc9c2',bucky:'#d5d9e0',wolv:'#c7d2ee',ciclope:'#ffe9a0',destino:'#c9a8f0'};
// M: personagem com "bolinha de pontinhos" atrás, entrando com pulinho
const M=(n,x,y,sc,t,t0,halo=true)=>G(pop(t,t0),x,y,`<g transform="translate(${x} ${y+Math.sin(t*4+x)*2}) scale(${sc})" stroke-width="3">`+(halo?`<circle cx="0" cy="-54" r="52" fill="${HALO[n]}" stroke="none"/><circle cx="0" cy="-54" r="52" fill="url(#dots)" stroke="none"/>`:'')+CH[n](t)+'</g>');

