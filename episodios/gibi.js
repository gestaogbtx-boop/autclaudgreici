// Motor "gibi": quadrinhos passando em cima, Linkon andando embaixo (ou num quadro de mangá no alto). Requer comum.js, personagens.js, personagens2.js.
const POPS=new Set(); const P=(t,t0)=>{if(t>=t0)POPS.add(+t0.toFixed(2));return pop(t,t0)};
const SW=720,SH=1280, PG=[30,168,660,640], PGF=[30,168,660,640];   // página (modo andando) e página cheia (modo quadro)
const rnd=(i,k=0)=>{const x=Math.sin(i*12.9898+k*78.233)*43758.5453;return x-Math.floor(x)};
const _cv=document.createElement('canvas').getContext('2d');
const tw=(str,z)=>{_cv.font=`900 ${z}px "Inter Display","Inter",sans-serif`;return _cv.measureText(str).width};
const fit=(txt,maxW,sz,extra=0)=>{const w=tw(txt,sz)+extra*sz;return w>maxW?sz*maxW/w:sz};
let CUR={x0:10,y0:10,x1:650,y1:630}; const clampv=(v,a,b)=>Math.max(a,Math.min(b,v));
const SL=(t,t0)=>t<t0?0:1+0.22*Math.max(0,1-(t-t0)/0.12);
const rbox=(w,h,r)=>{const a=r*Math.PI/180,c=Math.abs(Math.cos(a)),s=Math.abs(Math.sin(a));return [w*c+h*s,w*s+h*c]};
const fitBox=(wf,hf,sz,rot,maxW=1e9)=>{let z=sz;for(let i=0;i<60;i++){const [bw,bh]=rbox(wf(z),hf(z),rot);if(bw<=Math.min(CUR.x1-CUR.x0,maxW)&&bh<=CUR.y1-CUR.y0)break;z*=0.94;}return z};
const place=(cx,cy,bw,bh)=>[clampv(cx,CUR.x0+bw/2,Math.max(CUR.x0+bw/2,CUR.x1-bw/2)),clampv(cy,CUR.y0+bh/2,Math.max(CUR.y0+bh/2,CUR.y1-bh/2))];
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
const CAP=(t,t0,txt,x,y,maxW=300,col='#ffe27a',sz=17)=>{const z=fitBox(z=>tw(txt,z)+26,z=>z+20,sz,0,maxW),w=tw(txt,z)+22,h=z+16;
  const [cx,cy]=place(x+w/2,y+h/2,w+4,h+4);x=cx-w/2;y=cy-h/2;
  return G(P(t,t0),x,y,`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${col}" stroke-width="3.5"/>`+T(x+11,y+z+3,z,INK,txt,'start'))};
// palavra de efeito: etiqueta branca limpa, fonte normal reta, sem contorno nem rotação (o fundo do quadro já é cheio)
const SFX=(t,t0,txt,x,y,sz=60,rot=0,col=RED,maxW=330)=>BOX(t,t0,txt,x,y,Math.min(sz*0.62,30),'#fff',INK,0);
const BURST=(x,y,r,col,t,t0)=>G(P(t,t0),x,y,`<path d="${[...Array(20)].map((_,i)=>{const a=i/20*2*Math.PI,rr=i%2?r*0.68:r;return(i?'L':'M')+(x+rr*Math.cos(a)).toFixed(1)+' '+(y+rr*Math.sin(a)).toFixed(1)}).join('')}z" fill="${col}" stroke-width="4"/>`);
const BOX=(t,t0,txt,x,y,sz,col='#fff',tc=INK,rot=0)=>{const z=fitBox(z=>tw(txt,z)+34,z=>1.35*z+4,sz,rot,300),w=tw(txt,z)+30,h=1.35*z;
  const [bw,bh]=rbox(w+4,h+4,rot),[cx,cy]=place(x,y-0.225*z,bw,bh);
  return G(P(t,t0),cx,cy,`<g transform="rotate(${rot} ${cx} ${cy})"><rect x="${cx-w/2}" y="${cy-h/2}" width="${w}" height="${h}" rx="8" fill="${col}" stroke-width="4"/>${T(cx,cy+0.325*z,z,tc,txt)}</g>`)};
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
    const t0=i==0?Math.min(pn.t0??seg.a,seg.a):(pn.t0??seg.a+i*0.35),k=P(t,t0);if(k<=0)return;
    const lp=sh.map(p=>[p[0]-bx,p[1]-by]),M=12;CUR={x0:Math.max(lp[0][0],lp[3][0])+M,x1:Math.min(lp[1][0],lp[2][0])-M,y0:Math.max(lp[0][1],lp[1][1])+M,y1:Math.min(lp[2][1],lp[3][1])-M};
    const pts=sh.map(p=>p.join(',')).join(' '),loc=sh.map(p=>(p[0]-bx).toFixed(1)+','+(p[1]-by).toFixed(1)).join(' '),id='cp'+i;
    const shake=pn.shake&&t>t0&&t<t0+0.5?Math.sin(t*70)*5*(1-(t-t0)/0.5):0;
    s+=G(k,bx+W/2,by+H/2,`<g transform="translate(${shake} 0)"><polygon points="${pts}" fill="#1b1b1b" stroke="none" transform="translate(5 6)"/><clipPath id="${id}"><polygon points="${loc}"/></clipPath>
     <g transform="translate(${bx} ${by})"><g clip-path="url(#${id})" data-poly="${pts}" data-t0="${t0}">${bgFx(pn.bg[0],pn.bg[1],W,H,t)}${(seg===EPD.segs[0]&&i===0)?introFace(t,W,H):''}${pn.draw(t,t0,W,H)}</g></g><polygon points="${pts}" fill="none" stroke="${INK}" stroke-width="6"/></g>`,pn.rot??0);
  });
  return s;
}
function introFace(t,W,H){ const end=EPD.introEnd||3.8; if(t>=end+0.1) return ''; const k=t<end-0.25?1:Math.max(0,1-(t-(end-0.25))/0.35), r=Math.min(W,H)*0.3, rot=t*140,
  hole=(R,n,rr)=>[...Array(n)].map((_,i)=>{const a=i*2*Math.PI/n;return `<circle cx="${(Math.cos(a)*R).toFixed(1)}" cy="${(Math.sin(a)*R).toFixed(1)}" r="${rr}" fill="#f4efe0" stroke-width="4"/>`}).join(''),
  reel=(x,y,rr,dir)=>`<g transform="translate(${x} ${y}) rotate(${rot*dir})"><circle r="${rr}" fill="#2b2b33" stroke-width="5"/>${hole(rr*0.62,6,rr*0.2)}<circle r="${rr*0.16}" fill="#f4efe0" stroke-width="4"/></g>`;
  return `<g transform="translate(${W/2} ${H*0.5}) scale(${k}) translate(${-W/2} ${-H*0.5})">${reel(W*0.5-r*0.55,H*0.5-r*0.25,r*0.62,1)}${reel(W*0.5+r*0.62,H*0.5-r*0.05,r*0.5,-1)}<g transform="translate(${W*0.5} ${H*0.5+r*0.78}) rotate(-3)"><rect x="${-r*0.95}" y="${-r*0.17}" width="${r*1.9}" height="${r*0.34}" fill="#2b2b33" stroke-width="4"/>${[...Array(9)].map((_,i)=>`<rect x="${-r*0.88+i*r*0.2}" y="${-r*0.11}" width="${r*0.1}" height="${r*0.07}" fill="#f4efe0" stroke="none"/><rect x="${-r*0.88+i*r*0.2}" y="${r*0.04}" width="${r*0.1}" height="${r*0.07}" fill="#f4efe0" stroke="none"/>`).join('')}</g>${BOX(t,0.3,'RESUMÃO DO RABISCADO',W*0.5,H*0.14,30,'#fff',INK,-3)}</g>`; }
// quadro do Linkon (estilos: manga, gibi, pop, noir) — rosto grande
function linkonPanel(style,expr,t,W,H){
  const m=talk(t),bl=1;let bgk,col;
  const E={shock:{mouth:.9,brow:-14,lids:0},grin:{mouth:.55,brow:-4,lids:0},cool:{mouth:.15,brow:2,lids:.5},laugh:{mouth:1,brow:-8,lids:0},dead:{mouth:0,brow:0,lids:.45},think:{mouth:.1,brow:-6,lids:.2,tilt:-6}}[expr||'grin'];
  const st={manga:['speed','#fff6e0'],gibi:['dots','#ffe27a'],pop:['checks','#f59a8f'],noir:['vlines','#2a2a33']}[style];
  let s=bgFx(st[0],st[1],W,H,t);
  const cx=W*0.5,cy=H*0.46,R=Math.min(W,H)*0.3,wob=Math.sin(t*4)*3;
  const big=(txt,col,sz)=>`<text x="${cx}" y="${cy+R*0.42}" font-size="${sz}" fill="${col}" stroke="${INK}" stroke-width="9" paint-order="stroke" text-anchor="middle" font-weight="bold">${txt}</text>`;
  if(expr==='shock'){ const pts=[...Array(16)].map((_,i)=>{const r=i%2?R*0.62:R*1.05,a=i*Math.PI/8+t*0.3;return (cx+Math.cos(a)*r).toFixed(1)+','+(cy+Math.sin(a)*r).toFixed(1)}).join(' ');
    s+=`<g transform="translate(0 ${wob})"><polygon points="${pts}" fill="${YEL}" stroke-width="6"/>${big('!?',RED,R*1.1)}</g>`; }
  else if(expr==='cool'){ s+=lampada(cx,cy,R/55,t); }
  else if(expr==='think'){ s+=`<g transform="translate(0 ${wob})"><path d="M${cx-R} ${cy} q-20 -${R*0.7} ${R*0.5} -${R*0.7} q${R*0.2} -${R*0.5} ${R*0.7} -${R*0.2} q${R*0.6} -${R*0.2} ${R*0.7} ${R*0.5} q${R*0.4} ${R*0.6} -${R*0.3} ${R*0.9} q-${R*0.3} ${R*0.5} -${R*0.9} ${R*0.2} q-${R*0.7} ${R*0.3} -${R*0.7} -${R*0.7} z" fill="#fff" stroke-width="6"/>${big('?',PUR,R*1.3)}<circle cx="${cx-R*0.55}" cy="${cy+R*1.0}" r="${R*0.1}" fill="#fff" stroke-width="5"/><circle cx="${cx-R*0.8}" cy="${cy+R*1.25}" r="${R*0.06}" fill="#fff" stroke-width="4"/></g>`; }
  else { // dead / fim: claquete de cinema
    s+=`<g transform="translate(${cx} ${cy}) rotate(${-6+Math.sin(t*2)*2})"><rect x="${-R*0.9}" y="${-R*0.45}" width="${R*1.8}" height="${R*1.15}" fill="#2b2b33" stroke-width="6"/><path d="M${-R*0.9} ${-R*0.45} h${R*1.8} v${-R*0.28} h${-R*1.8} z" fill="#fff" stroke-width="6"/>${[...Array(5)].map((_,i)=>`<path d="M${-R*0.9+i*R*0.36} ${-R*0.73} l${R*0.2} 0 l${-R*0.16} ${R*0.28} h${-R*0.2} z" fill="#2b2b33" stroke="none"/>`).join('')}<text y="${R*0.3}" font-size="${R*0.5}" fill="#fff" stroke="none" text-anchor="middle" font-weight="bold">CORTA!</text></g>`; }
  if(style==='manga'){ if(expr==='shock'||expr==='laugh') s+=`<g stroke-width="2">${stars(W*0.18,H*0.25,1.6)}${stars(W*0.82,H*0.3,1.2)}${stars(W*0.78,H*0.7,0.9)}</g>`+T(W*0.84,H*0.2,50,RED,'!!','middle',`transform="rotate(10 ${W*0.84} ${H*0.2})"`);
    else s+=`<path d="M${W*0.8} ${H*0.2} q10 20 0 28 q-10 -8 0 -28" fill="#7ec8f0" stroke-width="2.5"/>`; }
  if(style==='pop'){ s+=T(W*0.82,H*0.25,40,'#fff','POW!','middle',`stroke="${INK}" stroke-width="8" paint-order="stroke" transform="rotate(8 ${W*0.82} ${H*0.25})"`); }
  if(style==='noir') s+=`<path d="M0 ${H*0.9} L${W} ${H*0.6} V${H} H0 z" fill="#000" opacity=".35" stroke="none"/>`;
  return s;
}
// ---------- Linkon de meio corpo atrás da escrivaninha fixa; desliza de um lado a outro e se vira ----------
const XS=[170,360,560,360,240,500], SPEED=120, DESK=1192;
function planWalk(E){return {moves:[]}}
function stageState(E,t){return {x:360,moving:false,dir:1,sx:1,ph:0,lean:0}}
function walker(t,f,st,pointing){
  const m=talk(t),bl=(f%97<3||f%211<3)?0.1:1,idle=Math.sin(t*2.2),sw=st.moving?Math.sin(st.ph):0;
  let hr,hl;
  if(pointing){hr=[560,690+Math.sin(t*8)*10];hl=[220,820];}
  else if(st.moving){hr=[522,826];hl=[198,826];}
  else {let act=0;for(let i=0;i<6;i++)if(talk(t-i*0.1)>0)act++;act/=6;const ea=act*act*(3-2*act);
    hr=[522+Math.sin(t*1.7)*16*ea,826-ea*(78+Math.sin(t*2.3)*40)];hl=[198-Math.sin(t*1.3+1)*10*ea,826-ea*(34+Math.max(0,Math.sin(t*1.9+2))*44)+idle*4];}
  return linkon({mouth:m,eyeL:bl,eyeR:bl,legs:false,bob:Math.sin(t*3)*1.5,tilt:st.moving?st.lean*0.3:idle*1.2,hr,hl,brow:pointing?-6:0});
}
const SEAT=1172, SIDE=1215;
function ground(t){ // cidade parada: prédios, nuvens e calçada
  let s='';
  [[-20,170,'#d9c7f2'],[95,250,'#ffe0a8'],[215,200,'#cfe6f2'],[330,280,'#c7e8c0'],[445,190,'#f5c6d0'],[560,240,'#d9c7f2'],[660,180,'#cfe6f2']].forEach(([x,hh,c])=>{
    s+=`<rect x="${x}" y="${SIDE-hh}" width="110" height="${hh}" fill="${c}" stroke-width="3"/>`;
    for(let r=0;r<Math.floor(hh/52);r++)for(let k=0;k<2;k++)s+=`<rect x="${x+20+k*46}" y="${SIDE-hh+16+r*52}" width="24" height="26" fill="#fff" stroke-width="2.5"/>`;});
  [0,1,2,3].forEach(i=>{const x=((i*240+t*26)%960)-130;s+=`<g stroke-width="3" transform="translate(${x.toFixed(1)} 850)"><path d="M0 0 q0 -22 26 -22 q4 -18 30 -10 q24 -4 26 18 q22 2 18 14 z" fill="#fff"/></g>`});
  s+=`<rect x="-10" y="${SIDE}" width="740" height="90" fill="#dcd5c2" stroke-width="4"/><path d="M-10 ${SIDE+34} H730" stroke="#b9b09a" stroke-width="3"/>`;
  for(let i=0;i<9;i++)s+=`<path d="M${i*90+30} ${SIDE+34} v56" stroke="#b9b09a" stroke-width="3"/>`;
  // banco: encosto e assento
  s+=`<rect x="146" y="1096" width="428" height="22" rx="5" fill="#a8733f"/><rect x="146" y="1128" width="428" height="22" rx="5" fill="#a8733f"/><rect x="156" y="1096" width="14" height="${SIDE-1096}" fill="#7a4f28"/><rect x="550" y="1096" width="14" height="${SIDE-1096}" fill="#7a4f28"/>`;
  s+=`<rect x="130" y="${SEAT}" width="460" height="24" rx="6" fill="#c9965c"/><rect x="160" y="${SEAT+24}" width="14" height="${SIDE-SEAT-24}" fill="#7a4f28"/><rect x="546" y="${SEAT+24}" width="14" height="${SIDE-SEAT-24}" fill="#7a4f28"/>`;
  return s;
}
function sitLegs(x){ // coxas (em perspectiva), canelas e tênis; sentado no banco
  const pants='#232323',sh=(cx)=>`<path d="M${cx-34} ${SIDE-6} h68 v8 q0 10 -10 10 h-50 q-10 0 -8 -12 z" fill="#fff"/><path d="M${cx-34} ${SIDE+8} h68" stroke="${PUR}" stroke-width="4"/>`;
  return `<path d="M${x-78} ${SEAT-12} h156 l12 44 h-180 z" fill="${pants}"/>`+
   `<rect x="${x-80}" y="${SEAT+30}" width="62" height="${SIDE-SEAT-34}" fill="${pants}"/><rect x="${x+18}" y="${SEAT+30}" width="62" height="${SIDE-SEAT-34}" fill="${pants}"/>`+sh(x-49)+sh(x+49);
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
    const full=false,R=PG;
    const idx=EPD.segs.indexOf(seg),tin=t-seg.a,tout=seg.b-t,ex=ease(1-tout/0.22),en=ease(tin/0.001);
    s+=`<g transform="translate(${-ex*40} ${-ex*60}) rotate(${-ex*3} 360 500)" opacity="${1-ex*0.6}">${page(seg,t,R)}</g>`;
    if(!full){ const st=stageState(EPD,t),sc=0.62,ty=645,bw=(idx===0&&tin<0.4)?ease(tin/0.4):1;
      s+=ground(t);
      s+=`<g transform="translate(${st.x} ${SIDE}) scale(${bw||0.01}) translate(${-st.x} ${-SIDE})"><g transform="translate(${st.x} ${ty}) scale(${sc} ${sc}) translate(-360 0)">${walker(t,f,st,seg.point&&tin<2.2)}</g>${sitLegs(st.x)}</g>`;
    }
    return s;
  };
  let s; if(k<=0) s=world(); else if(k>=1) s=outro(t,f,OUT);
  else s=`<g transform="translate(${-760*k} 0)">${world()}</g><g transform="translate(${760*(1-k)} 0)"><rect x="0" y="0" width="760" height="1280" fill="#f3f0e4" stroke="none"/>${outro(t,f,OUT)}</g>`;
  document.getElementById('root').innerHTML=s;
}
