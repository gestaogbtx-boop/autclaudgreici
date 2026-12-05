// Motor "gibi": quadrinhos passando em cima, Linkon andando embaixo (ou num quadro de mangá no alto). Requer comum.js, personagens.js, personagens2.js.
const POPS=new Set(); const P=(t,t0)=>{if(t>=t0)POPS.add(+t0.toFixed(2));return pop(t,t0)};
const SW=720,SH=1280, PG=[30,168,660,640], PGF=[30,168,660,880];   // página (modo andando) e página cheia (modo quadro)
const rnd=(i,k=0)=>{const x=Math.sin(i*12.9898+k*78.233)*43758.5453;return x-Math.floor(x)};
const _cv=document.createElement('canvas').getContext('2d');
const tw=(str,z)=>{_cv.font=`900 ${z}px "Inter Display","Inter",sans-serif`;return _cv.measureText(str).width};
const fit=(txt,maxW,sz,extra=0)=>{const w=tw(txt,sz)+extra*sz;return w>maxW?sz*maxW/w:sz};
let CURW=660,CURH=640; const clampv=(v,a,b)=>Math.max(a,Math.min(b,v));
const SL=(t,t0)=>t<t0?0:1+0.22*Math.max(0,1-(t-t0)/0.12);
// ---------- fundos de gibi/mangá ----------
function bgFx(kind,col,W,H,t){
  const cx=W/2,cy=H/2,R=Math.hypot(W,H);let s=`<rect x="-4" y="-4" width="${W+8}" height="${H+8}" fill="${col}" stroke="none"/>`;
  const sd=Math.floor(t*12);
  if(kind==='speed'){const n=54;for(let i=0;i<n;i++){const a=i/n*2*Math.PI+rnd(i,sd)*0.08,r0=Math.min(W,H)*(0.26+0.22*rnd(i,sd+1)),da=0.012+0.02*rnd(i,3);
    s+=`<path d="M${cx+r0*Math.cos(a)} ${cy+r0*Math.sin(a)} L${cx+R*Math.cos(a-da)} ${cy+R*Math.sin(a-da)} L${cx+R*Math.cos(a+da)} ${cy+R*Math.sin(a+da)} z" fill="#fff" stroke="none" opacity=".9"/>`;}}
  else if(kind==='sun'){const n=28;for(let i=0;i<n;i+=2){const a0=i/n*2*Math.PI+t*0.15,a1=(i+1)/n*2*Math.PI+t*0.15;s+=`<path d="M${cx} ${cy} L${cx+R*Math.cos(a0)} ${cy+R*Math.sin(a0)} L${cx+R*Math.cos(a1)} ${cy+R*Math.sin(a1)} z" fill="#fff" opacity=".35" stroke="none"/>`;}}
  else if(kind==='vlines'){for(let i=0;i<40;i++){const x=rnd(i)*W,len=H*(0.2+0.5*rnd(i,2)),y=((t*(500+300*rnd(i,4))+rnd(i,5)*H*2)%(H+len))-len;s+=`<path d="M${x} ${y} v${len}" stroke="#fff" stroke-width="${1+3*rnd(i,6)}" opacity=".75"/>`;}}
  else if(kind==='night'){for(let i=0;i<36;i++)s+=`<circle cx="${rnd(i)*W}" cy="${rnd(i,2)*H}" r="${1+2*rnd(i,3)}" fill="#fff" stroke="none" opacity="${0.4+0.5*Math.abs(Math.sin(t*2+i))}"/>`;}
  else if(kind==='checks'){const q=40;for(let y=0;y<H/q+1;y++)for(let x=0;x<W/q+1;x++)if((x+y)%2)s+=`<rect x="${x*q}" y="${y*q}" width="${q}" height="${q}" fill="#fff" opacity=".28" stroke="none"/>`;}
  s+=`<rect x="-4" y="-4" width="${W+8}" height="${H+8}" fill="url(#dots)" opacity="${kind==='night'?0:0.7}" stroke="none"/>`;
  return s;
}
// ---------- elementos ----------
const K=(n,x,y,sc,t,t0,flip=1)=>G(P(t,t0),x,y,`<g transform="translate(${x} ${y+Math.sin(t*4+x)*2}) scale(${sc*flip} ${sc})" stroke-width="3">${CH[n](t)}</g>`);
const CAP=(t,t0,txt,x,y,maxW=300,col='#ffe27a',sz=17)=>{const z=fit(txt,Math.min(maxW,CURW-20)-22,sz),w=tw(txt,z)+22,h=z+16;x=clampv(x,6,CURW-w-6);y=clampv(y,6,CURH-h-6);
  return G(P(t,t0),x,y,`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${col}" stroke-width="3.5"/>`+T(x+11,y+z+3,z,INK,txt,'start'))};
const SFX=(t,t0,txt,x,y,sz=60,rot=-8,col=RED,maxW=330)=>{const z=fit(txt,Math.min(maxW,CURW-40)*0.9,sz,0.3),w=tw(txt,z)+0.3*z,m=w/2+14;x=clampv(x,m,CURW-m);y=clampv(y,z+8,CURH-z*0.4-8);
  return G(SL(t,t0),x,y,`<g transform="rotate(${rot} ${x} ${y})"><text x="${x}" y="${y}" font-size="${z}" text-anchor="middle" stroke="${INK}" stroke-width="${z*0.3}" stroke-linejoin="round" fill="${INK}">${txt}</text><text x="${x}" y="${y}" font-size="${z}" text-anchor="middle" stroke="#fff" stroke-width="${z*0.12}" stroke-linejoin="round" fill="${col}">${txt}</text></g>`)};
const BURST=(x,y,r,col,t,t0)=>G(P(t,t0),x,y,`<path d="${[...Array(20)].map((_,i)=>{const a=i/20*2*Math.PI,rr=i%2?r*0.68:r;return(i?'L':'M')+(x+rr*Math.cos(a)).toFixed(1)+' '+(y+rr*Math.sin(a)).toFixed(1)}).join('')}z" fill="${col}" stroke-width="4"/>`);
const BOX=(t,t0,txt,x,y,sz,col='#fff',tc=INK,rot=0)=>{const z=fit(txt,Math.min(300,CURW-60)-30,sz),w=tw(txt,z)+30,m=w/2+10;x=clampv(x,m,CURW-m);y=clampv(y,z*0.9+8,CURH-z*0.5-8);
  return G(P(t,t0),x,y,`<g transform="rotate(${rot} ${x} ${y})"><rect x="${x-w/2}" y="${y-z*0.9}" width="${w}" height="${z*1.35}" rx="8" fill="${col}" stroke-width="4"/>${T(x,y+z*0.1,z,tc,txt)}</g>`)};
const stars=(x,y,s=1)=>`<path transform="translate(${x} ${y}) scale(${s})" d="M0 -14 L3 -3 L14 0 L3 3 L0 14 L-3 3 L-14 0 L-3 -3 Z" fill="#fff" stroke-width="2"/>`;
// ---------- páginas de quadrinhos ----------
const LAYOUTS={
 L1:[[[0,0],[1,0],[1,1],[0,1]]],
 L2:[[[0,0],[1,0],[1,.53],[0,.47]],[[0,.47],[1,.53],[1,1],[0,1]]],
 L2v:[[[0,0],[.53,0],[.47,1],[0,1]],[[.53,0],[1,0],[1,1],[.47,1]]],
 L3:[[[0,0],[1,0],[1,.46],[0,.5]],[[0,.5],[.52,.46],[.48,1],[0,1]],[[.52,.46],[1,.46],[1,1],[.48,1]]],
 L3b:[[[0,0],[.54,0],[.5,.52],[0,.52]],[[.54,0],[1,0],[1,.52],[.5,.52]],[[0,.52],[1,.52],[1,1],[0,1]]],
 L4:[[[0,0],[.52,0],[.48,.5],[0,.5]],[[.52,0],[1,0],[1,.5],[.48,.5]],[[0,.5],[.48,.5],[.52,1],[0,1]],[[.48,.5],[1,.5],[1,1],[.52,1]]],
};
// painel: {l:índice no layout, bg:[tipo,cor], t0, draw:(t,t0,W,H)=>svg}
function page(seg,t,R){
  const [rx,ry,rw,rh]=R,lay=LAYOUTS[seg.layout],g=9;let s='';
  seg.panels.forEach((pn,i)=>{
    const q=lay[pn.l??i].map(([x,y])=>[rx+x*rw,ry+y*rh]),cxm=q.reduce((a,p)=>a+p[0],0)/4,cym=q.reduce((a,p)=>a+p[1],0)/4;
    const xs=q.map(p=>p[0]),ys=q.map(p=>p[1]),bw=Math.max(...xs)-Math.min(...xs),bh=Math.max(...ys)-Math.min(...ys);
    const sh=q.map(([x,y])=>[x+(cxm-x)*(g*2/bw),y+(cym-y)*(g*2/bh)]);
    const bx=Math.min(...sh.map(p=>p[0])),by=Math.min(...sh.map(p=>p[1])),W=Math.max(...sh.map(p=>p[0]))-bx,H=Math.max(...sh.map(p=>p[1]))-by;
    const t0=i==0?Math.min(pn.t0??seg.a,seg.a+0.25):(pn.t0??seg.a+i*0.35),k=P(t,t0);if(k<=0)return;
    const pts=sh.map(p=>p.join(',')).join(' '),loc=sh.map(p=>(p[0]-bx).toFixed(1)+','+(p[1]-by).toFixed(1)).join(' '),id='cp'+i;
    const shake=pn.shake&&t>t0&&t<t0+0.5?Math.sin(t*70)*5*(1-(t-t0)/0.5):0;
    s+=G(k,bx+W/2,by+H/2,`<g transform="translate(${shake} 0)"><polygon points="${pts}" fill="#1b1b1b" stroke="none" transform="translate(5 6)"/><clipPath id="${id}"><polygon points="${loc}"/></clipPath>
     <g transform="translate(${bx} ${by})"><g clip-path="url(#${id})">${bgFx(pn.bg[0],pn.bg[1],W,H,t)}${(CURW=W,CURH=H,pn.draw(t,t0,W,H))}</g></g><polygon points="${pts}" fill="none" stroke="${INK}" stroke-width="6"/></g>`,pn.rot??0);
  });
  return s;
}
// quadro do Linkon (estilos: manga, gibi, pop, noir) — rosto grande
function linkonPanel(style,expr,t,W,H){
  const m=talk(t),bl=1;let bgk,col;
  const E={shock:{mouth:.9,brow:-14,lids:0},grin:{mouth:.55,brow:-4,lids:0},cool:{mouth:.15,brow:2,lids:.5},laugh:{mouth:1,brow:-8,lids:0},dead:{mouth:0,brow:0,lids:.45},think:{mouth:.1,brow:-6,lids:.2,tilt:-6}}[expr||'grin'];
  const st={manga:['speed','#fff6e0'],gibi:['dots','#ffe27a'],pop:['checks','#f59a8f'],noir:['vlines','#2a2a33']}[style];
  let s=bgFx(st[0],st[1],W,H,t);
  const sc=H/500,ox=W*0.5-360*sc,oy=H*0.04-300*sc;
  s+=`<g transform="translate(${ox} ${oy}) scale(${sc})" stroke-width="${5/sc*0.8}">${linkon({mouth:Math.max(E.mouth*0.4,m)*(expr==='dead'?0.6:1),brow:E.brow,lids:E.lids,tilt:(E.tilt||0)+Math.sin(t*2)*1.5,eyeL:bl,eyeR:bl,hr:[470,820],hl:[250,820]})}</g>`;
  if(style==='manga'){ if(expr==='shock'||expr==='laugh') s+=`<g stroke-width="2">${stars(W*0.18,H*0.25,1.6)}${stars(W*0.82,H*0.3,1.2)}${stars(W*0.78,H*0.7,0.9)}</g>`+T(W*0.84,H*0.2,50,RED,'!!','middle',`transform="rotate(10 ${W*0.84} ${H*0.2})"`);
    else s+=`<path d="M${W*0.8} ${H*0.2} q10 20 0 28 q-10 -8 0 -28" fill="#7ec8f0" stroke-width="2.5"/>`; }
  if(style==='pop'){ s+=T(W*0.82,H*0.25,40,'#fff','POW!','middle',`stroke="${INK}" stroke-width="8" paint-order="stroke" transform="rotate(8 ${W*0.82} ${H*0.25})"`); }
  if(style==='noir') s+=`<path d="M0 ${H*0.9} L${W} ${H*0.6} V${H} H0 z" fill="#000" opacity=".35" stroke="none"/>`;
  return s;
}
// ---------- Linkon andando (chão parado; quem se mexe é ele) ----------
const CAMS=['full','half','full','face','full','half'], XS=[130,330,540,330,200,470], SPEED=150;
function planWalk(E){
  if(E._plan) return E._plan; const moves=[],cams=[];let x=-70,k=0,wi=0,last=-70;
  E.segs.forEach((sg,i)=>{ if(sg.mode==='page'){cams.push(null);return;}
    const cam=sg.cam||(i===0?'full':CAMS[(wi++)%CAMS.length]); cams.push(cam);
    if(cam!=='full'){x=cam==='half'?230:215; return;}
    const times=[sg.a+0.15]; if(sg.b-sg.a>3.4) times.push((sg.a+sg.b)/2); if(sg.b-sg.a>6.2) times.push(sg.a+(sg.b-sg.a)*0.8);
    times.forEach(t0=>{let nx=XS[(k++)%XS.length]; if(Math.abs(nx-x)<90) nx=XS[(k++)%XS.length]; const d=Math.abs(nx-x)/SPEED; moves.push({t0,t1:t0+d,x0:x,x1:nx}); x=nx;});
  });
  return E._plan={moves,cams};
}
function stageState(E,t,seg){
  const {moves,cams}=planWalk(E),idx=E.segs.indexOf(seg),cam=cams[idx]||'full';
  let x=moves.length?moves[0].x0:200,dist=0,moving=false,dir=1;
  for(const m of moves){ if(t>=m.t1){x=m.x1;dist+=Math.abs(m.x1-m.x0);} else if(t>=m.t0){const p=(t-m.t0)/(m.t1-m.t0);x=lerp(m.x0,m.x1,p);dist+=Math.abs(m.x1-m.x0)*p;moving=true;dir=Math.sign(m.x1-m.x0);break;} else {break;} }
  if(cam==='half')x=230; if(cam==='face')x=215;
  return {x,dist,moving,dir,cam};
}
function walker(t,f,st,pointing){
  const m=talk(t),bl=(f%97<3||f%211<3)?0.1:1,ph=st.dist/36*Math.PI,sw=st.moving?Math.sin(ph):0,idle=Math.sin(t*2.2);
  const bob=st.moving?-Math.abs(Math.sin(ph))*6:0;
  const leg=(hx,pants,shoe,a)=>`<g transform="rotate(${a} ${hx} 846)"><path d="${pants}" fill="#232323"/>${shoe}</g>`;
  const L=leg(326,'M292 846 h66 l-12 102 h-60 z',`<path d="M276 948 h66 v18 q0 10 -10 10 h-70 q-14 0 -8 -14 q8 -10 22 -14 z" fill="#fff"/><path d="M258 972 h82" stroke="${PUR}" stroke-width="6"/>`,sw*24);
  const R=leg(394,'M362 846 h66 l6 102 h-60 z',`<path d="M444 948 h-66 v18 q0 10 10 10 h70 q14 0 8 -14 q-8 -10 -22 -14 z" fill="#fff"/><path d="M462 972 h-82" stroke="${PUR}" stroke-width="6"/>`,-sw*24);
  let hr,hl;
  if(pointing){hr=[560,690+Math.sin(t*8)*10];hl=[220,800];}
  else if(st.moving){hr=[500-sw*14,800+Math.cos(ph)*-22];hl=[220+sw*14,800+Math.cos(ph)*22];}
  else {const g=m>0?1:0;hr=[500+idle*6,790-g*Math.abs(Math.sin(t*5))*60];hl=[220,800+idle*4];}
  return `<g transform="translate(0 ${bob})">${L}${R}${linkon({mouth:m,eyeL:bl,eyeR:bl,legs:false,bob:Math.sin(t*3)*1.5,tilt:st.moving?Math.sin(ph)*2:idle*1.2,hr,hl,brow:pointing?-6:0})}</g>`;
}
function ground(t){ // chão e cenário parados
  let s='';
  [[40,96,'#d9c7f2'],[210,70,'#ffe0a8'],[460,110,'#cfe6f2'],[610,80,'#c7e8c0']].forEach(([x,hh,c],i)=>{const w=96;
    s+=`<g opacity=".92"><rect x="${x}" y="${1098-hh}" width="${w}" height="${hh}" fill="${c}" stroke-width="3"/><rect x="${x+14}" y="${1098-hh+14}" width="22" height="20" fill="#fff" stroke-width="2.5"/><rect x="${x+54}" y="${1098-hh+14}" width="22" height="20" fill="#fff" stroke-width="2.5"/></g>`;});
  [[110,860],[420,845],[640,868]].forEach(([x,y])=>s+=`<g stroke-width="3"><path d="M${x} ${y} q0 -22 26 -22 q4 -18 30 -10 q24 -4 26 18 q22 2 18 14 z" fill="#fff"/></g>`);
  s+=`<path d="M-20 1100 H740" stroke-width="6"/>`;
  for(let i=0;i<9;i++)s+=`<path d="M${i*86+10} 1116 h44" stroke-width="5" stroke="#a8733f"/>`;
  return s;
}
// ---------- encerramento fixo (igual em todos os vídeos) ----------
function outro(t,f,OUT){
  const m=talk(t),bl=(f%97<3)?0.1:1;
  let s=`<g fill="none">${PAUTA}</g><rect x="-20" y="1150" width="760" height="200" fill="url(#floor)" opacity=".85" stroke="none"/><path d="M-20 1150 H740" stroke-width="4"/>`;
  s+=G(pop(t,OUT+0.15),360,210,`<circle cx="360" cy="200" r="120" fill="${PUR}"/><rect x="334" y="118" width="52" height="100" rx="26" fill="#fff"/><path d="M344 150 h18 M344 170 h18 M344 190 h18" stroke-width="3"/><path d="M312 188 q0 62 48 62 q48 0 48 -62 M360 250 v34 M330 288 h60" stroke="#fff" stroke-width="10"/>`);
  s+=G(pop(t,OUT+0.35),360,400,`<path d="M130 372 q230 -30 460 -4 l6 58 q-236 -24 -468 6 z" fill="#c9a8f0" stroke="none" opacity=".85"/>`+T(360,418,78,INK,'RABISCAST'));
  s+=`<g transform="translate(-90,330) scale(.85)">${linkon({mouth:m,eyeL:bl,eyeR:bl,legs:true,bob:Math.sin(t*6)*2,tilt:Math.sin(t*2)*2,hr:[545+Math.sin(t*10)*20,650],hl:[240,860]})}</g>`;
  s+=G(pop(t,OUT+0.1),540,600,`<rect x="425" y="564" width="230" height="64" rx="12" fill="${RED}" stroke-width="4"/>`+T(540,610,36,'#fff','SEGUE AÍ'),-4);
  const ring=t>OUT+0.75?Math.sin(t*26)*14*Math.exp(-(t-OUT-0.75)*1.2):0;
  s+=G(pop(t,OUT+0.75),540,740,`<g transform="translate(10 50)"><g transform="rotate(${ring} 530 640)"><path d="M486 716 q8 -10 8 -40 q0 -38 36 -38 q36 0 36 38 q0 30 8 40 z" fill="${YEL}"/><circle cx="530" cy="730" r="10" fill="${YEL}"/><path d="M530 638 v-12"/></g><path d="M470 650 q-14 20 -8 44 M590 650 q14 20 8 44" stroke="${PUR}" stroke-width="5"/></g>`);
  const tg=(t0,y,txt,col,r)=>G(pop(t,t0),540,y,`<rect x="405" y="${y-34}" width="270" height="52" rx="8" fill="${col}" stroke-width="4"/>`+T(540,y+4,28,INK,txt),r);
  return s+tg(OUT+2.6,900,'ENTREVISTAS',GRN,-3)+tg(OUT+3.45,972,'FILMES','#ffe27a',2)+tg(OUT+4.35,1044,'POLÊMICA','#ffc9c2',-2);
}
// ---------- cena completa ----------
function cenaGibi(EPD,f){
  const t=f/30,OUT=EPD.OUT;
  document.getElementById('tb').setAttribute('seed',[7,23,41][Math.floor(f/4)%3]);
  const k=ease((t-OUT)/0.3);
  const world=()=>{
    let s=`<g fill="none">${PAUTA}</g>`;
    const seg=EPD.segs.find(x=>t>=x.a&&t<x.b)||EPD.segs[EPD.segs.length-1];
    const full=seg.mode==='page',R=full?PGF:PG;
    const idx=EPD.segs.indexOf(seg),tin=t-seg.a,tout=seg.b-t,ex=ease(1-tout/0.22),en=ease(tin/0.001);
    s+=`<g transform="translate(${-ex*40} ${-ex*60}) rotate(${-ex*3} 360 500)" opacity="${1-ex*0.6}">${page(seg,t,R)}</g>`;
    if(!full){ const st=stageState(EPD,t,seg),pop0=P(t,seg.a+0.02)>0;
      s+=ground(t);
      const cfg={full:[0.42,690.2],half:[0.62,644],face:[0.72,609]}[st.cam],[sc,ty]=cfg,mir=st.moving&&st.dir<0;
      const bw=tin<0.25&&st.cam!=='full'?ease(tin/0.25):1;
      s+=`<clipPath id="stage"><rect x="0" y="815" width="720" height="${st.cam==='full'?320:293}"/></clipPath><g clip-path="url(#stage)">`;
      if(st.cam==='face') s+=`<circle cx="${st.x}" cy="960" r="150" fill="#d9c7f2" stroke="none"/><circle cx="${st.x}" cy="960" r="150" fill="url(#dots)" stroke="none"/>`;
      s+=`<g transform="translate(${st.x} 0) scale(${bw||1}) translate(${-st.x} 0)"><g transform="translate(${st.x} ${ty}) scale(${mir?-sc:sc} ${sc}) translate(-360 0)">${walker(t,f,st,seg.point&&tin<2.2)}</g></g></g>`;
      if(st.cam!=='full') s+=`<rect x="-10" y="1086" width="740" height="34" fill="#c9965c" stroke-width="5"/><path d="M-10 1100 h740" stroke="#a8733f" stroke-width="3"/>`;
    }
    return s;
  };
  let s; if(k<=0) s=world(); else if(k>=1) s=outro(t,f,OUT);
  else s=`<g transform="translate(${-760*k} 0)">${world()}</g><g transform="translate(${760*(1-k)} 0)"><rect x="0" y="0" width="760" height="1280" fill="#f3f0e4" stroke="none"/>${outro(t,f,OUT)}</g>`;
  document.getElementById('root').innerHTML=s;
}
