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
