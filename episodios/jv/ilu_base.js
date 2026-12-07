// Ilustrações de cena de cada filme (caixa de ±150, estilo caderno)
const _sin=Math.sin,_cos=Math.cos,_PI=Math.PI;
const stp=(n,r1,r2,rot=0)=>[...Array(n*2)].map((_,i)=>{const a=rot+i*_PI/n-_PI/2,r=i%2?r2:r1;return (r*_cos(a)).toFixed(1)+','+(r*_sin(a)).toFixed(1)}).join(' ');
const spark=(x,y,r,c='#fff6b8')=>`<path d="M${x} ${y-r} q${r*0.15} ${r*0.85} ${r} ${r} q${-r*0.85} ${r*0.15} ${-r} ${r} q${-r*0.15} ${-r*0.85} ${-r} ${-r} q${r*0.85} ${-r*0.15} ${r} ${-r}z" fill="${c}"/>`;
const wave=(y,u,c='#4f9fd1',amp=6,w=420)=>`<path d="M-210 ${y} ${[...Array(15)].map((_,i)=>`q15 ${(i%2?1:-1)*amp+_sin(u*3+i)*3} 30 0`).join(' ')} V${y+140} H-210z" fill="${c}"/>`;
const IL={};
const IW=(n,t,t0,W,H,k=1,dx=0,dy=0)=>G(pop(t,t0),W*0.5+dx,H*0.58+dy,`<g transform="translate(${W*0.5+dx} ${H*0.58+dy}) scale(${(Math.min(W,H)/340)*k})" stroke-width="3">${IL[n](Math.max(0,t-t0))}</g>`);
