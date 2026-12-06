// Utilitários de animação e o boneco do Linkon (compartilhado entre os vídeos)
const SKIN='#e9b98f',PUR='#7b3fc4',DPUR='#5a2a9c',INK='#1b1b1b',RED='#d8433f',GRN='#49c58f',YEL='#ffe27a';
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),ease=t=>{t=cl(t);return t*t*(3-2*t)},lerp=(a,b,t)=>a+(b-a)*t;
const pop=(t,t0)=>t<t0?0:Math.min(1,(t-t0)/0.08)*(1+0.35*Math.exp(-(t-t0)*9)*Math.cos((t-t0)*22));
const slam=(t,t0)=>t<t0?0:1+1.6*Math.max(0,1-(t-t0)/0.12);
const G=(s,cx,cy,c,rot=0)=>s<=0?'':`<g transform="translate(${cx} ${cy}) rotate(${rot}) scale(${s}) translate(${-cx} ${-cy})">${c}</g>`;
const T=(x,y,sz,fill,str,a='middle',ex='')=>`<text x="${x}" y="${y}" font-size="${sz}" fill="${fill}" stroke="none" text-anchor="${a}" ${ex}>${str}</text>`;
const draw=(d,p,ex='')=>p<=0?'':`<path d="${d}" pathLength="1" stroke-dasharray="1" stroke-dashoffset="${1-cl(p)}" ${ex}/>`;
let WORDS=[];
const PAUTA=(()=>{let s='';for(let y=-400;y<1800;y+=46)s+=`<path d="M-500 ${y} H1300" stroke="#a9c4dc" stroke-width="2"/>`;return s+'<path d="M64 -500 V1900" stroke="#e08a8a" stroke-width="3"/>'})();

function linkon(o){
  const {mouth=0,eyeL=1,eyeR=1,lids=0,brow=0,browTilt=0,tilt=0,bob=0,hr=[522,826],hl=[198,826],legs=false,look=0}=o;
  let s='';
  if(legs) s+=`<path d="M286 846 h148 l6 104 h-60 l-10 -74 h-20 l-10 74 h-60 z" fill="#232323"/>
<path d="M276 948 h66 v18 q0 10 -10 10 h-70 q-14 0 -8 -14 q8 -10 22 -14 z" fill="#fff"/><path d="M258 972 h82" stroke="${PUR}" stroke-width="6"/><path d="M298 950 l-10 20 M316 950 l-10 20" stroke-width="6"/>
<path d="M444 948 h-66 v18 q0 10 10 10 h70 q14 0 8 -14 q-8 -10 -22 -14 z" fill="#fff"/><path d="M462 972 h-82" stroke="${PUR}" stroke-width="6"/><path d="M422 950 l10 20 M404 950 l10 20" stroke-width="6"/>`;
  // ombro + manga giram em direção à mão; o braço sai da ponta da manga
  const PV={l:[290,712],r:[430,712]},RS={l:[220,775],r:[500,775]},EN={l:[264,778],r:[456,778]};
  const rotp=(p,c,a)=>{const r=a*Math.PI/180,dx=p[0]-c[0],dy=p[1]-c[1];return [c[0]+dx*Math.cos(r)-dy*Math.sin(r),c[1]+dx*Math.sin(r)+dy*Math.cos(r)]};
  const angD=(sd,h)=>{const P=PV[sd],a=Math.atan2(h[1]-P[1],h[0]-P[0])*180/Math.PI,ar=Math.atan2(RS[sd][1]-P[1],RS[sd][0]-P[0])*180/Math.PI;let d=a-ar;while(d>180)d-=360;while(d<-180)d+=360;return Math.max(-125,Math.min(125,d));};
  const SD=(sd,h)=>{const P=PV[sd],dx=h[0]-P[0],dy=h[1]-P[1],dist=Math.hypot(dx,dy)||1,L=Math.min(66,dist*0.55);return {P,e:[P[0]+dx/dist*L,P[1]+dy/dist*L]}};
  const RH={l:[198,826],r:[522,826]};
  const ang=(sd,h)=>{const P=PV[sd],a=Math.atan2(h[1]-P[1],h[0]-P[0]),r=Math.atan2(RH[sd][1]-P[1],RH[sd][0]-P[0]);let d=(a-r)*180/Math.PI;while(d>180)d-=360;while(d<-180)d+=360;return Math.max(-22,Math.min(22,d))};
  const armN=(sd,h)=>{const A=ang(sd,h),st=rotp(sd==='l'?[246,772]:[474,772],PV[sd],A),side=sd==='l'?-1:1,
    d=`M${st[0].toFixed(1)} ${st[1].toFixed(1)} Q${((st[0]+h[0])/2+side*26).toFixed(1)} ${((st[1]+h[1])/2+22).toFixed(1)} ${h[0]} ${h[1]}`;
    return `<path d="${d}" fill="none" stroke="#1b1b1b" stroke-width="27" stroke-linecap="round"/><path d="${d}" fill="none" stroke="${SKIN}" stroke-width="18" stroke-linecap="round"/>`};
  const slv=(sd,h)=>{const A=ang(sd,h);return `<g transform="rotate(${A.toFixed(1)} ${PV[sd][0]} ${PV[sd][1]})"><path d="${sd==='l'?'M286 702 q-46 12 -58 64 l36 14 q8 -26 22 -34 z':'M434 702 q46 12 58 64 l-36 14 q-8 -26 -22 -34 z'}" fill="#fbfbf8"/></g>`};
  s+=armN('l',hl)+armN('r',hr)+slv('l',hl)+slv('r',hr);
  s+=`<path d="M282 700 q-8 80 4 150 h148 q12 -70 4 -150 z" fill="#fbfbf8"/><path d="M330 702 q30 26 60 0" stroke-width="4"/>
<path d="M338 668 v44 q22 18 44 0 v-44 z" fill="${SKIN}"/>`;
  const eye=(cx,cy,r,op)=>`<ellipse cx="${cx}" cy="${cy}" rx="${r}" ry="${Math.max(3,r*op)}" fill="#fff"/>`+(op>0.35?`<circle cx="${cx+(cx<360?6:-6)+look*8}" cy="${cy+4}" r="7" fill="${INK}"/>`:'')+
    (lids>0&&op>0.35?`<path d="M${cx-r} ${cy-r+2*r*lids*0.55} a${r} ${r} 0 0 1 ${2*r} 0 z" fill="${SKIN}" transform="translate(0 0)"/>`:'');
  const H=10+36*mouth;
  const mth=mouth<=0.02?`<path d="M318 612 q42 24 84 0"/>`:
   `<path d="M312 606 q48 14 96 0 q-6 ${H} -48 ${H} q-42 0 -48 ${-H} z" fill="#3a1420"/><path d="M322 610 q38 10 76 0 l-2 ${Math.min(10,H*0.3)} q-36 8 -72 0 z" fill="#fff" stroke-width="2.5"/>`;
  s+=`<g transform="translate(0,${-14+bob}) rotate(${tilt} 360 690)">
<circle cx="214" cy="520" r="24" fill="${SKIN}"/><circle cx="506" cy="520" r="24" fill="${SKIN}"/>
<path d="M214 500 q-6 -150 146 -152 q150 2 148 150 q-4 196 -148 198 q-140 -2 -146 -196 z" fill="${SKIN}"/>
<path d="M216 470 q-6 30 4 50 q10 -30 24 -44 z M504 470 q6 30 -4 50 q-10 -30 -24 -44 z" fill="#3a2a22"/>
<path d="M210 462 q-10 -164 150 -166 q160 2 150 166 q-150 -34 -300 0 z" fill="${PUR}"/>
<path d="M226 452 q134 -40 268 0 q22 34 -8 50 q-126 -34 -252 0 q-30 -16 -8 -50 z" fill="${DPUR}"/>
<path d="M360 300 v24" stroke-width="3"/><rect x="346" y="338" width="28" height="48" rx="14" fill="#fff" stroke-width="3"/>
<path d="M334 366 q0 34 26 34 q26 0 26 -34 M360 400 v18 M344 420 h32" stroke="#fff" stroke-width="6"/>
${eye(300,548,34,eyeL)}${eye(420,546,36,eyeR)}
<path d="M266 ${510+brow+browTilt} q32 -14 62 ${-browTilt*2} M390 ${506+brow-browTilt} q34 -14 66 ${2+browTilt*2}" stroke-width="6"/>
<path d="M354 566 q-12 24 8 28" stroke-width="4"/>${mth}
<path d="M300 630 q-6 14 6 22 M420 630 q6 14 -6 22" stroke-width="2.5" stroke="#b98a66"/>${o.headExtra||''}</g>`;
  s+=`<circle cx="${hl[0]}" cy="${hl[1]}" r="15" fill="${SKIN}"/><circle cx="${hr[0]}" cy="${hr[1]}" r="15" fill="${SKIN}"/>`;
  return s;
}
function talk(t){for(const w of WORDS){if(t>=w[0]-0.03&&t<=w[1]+0.02)return 0.3+0.7*Math.abs(Math.sin(t*19));if(w[0]>t)break;}return 0;}

