// QA: confere todo texto dentro do polígono do próprio quadro + sobreposição entre textos
const {chromium}=require('playwright');
(async()=>{
const ep=process.argv[2],step=+(process.argv[3]||3); const b=await chromium.launch(); const p=await b.newPage({viewport:{width:720,height:1280}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto(`http://127.0.0.1:8765/gibi.html?ep=${ep}`); await p.evaluate(()=>window.ready);
const OUT=await p.evaluate(()=>EPD.OUT), segs=await p.evaluate(()=>EPD.segs.map(s=>[s.a,s.b]));
const bad=new Map();
for(let f=0;f<OUT*30;f+=step){
  const t=f/30; const sg=segs.find(s=>t>=s[0]&&t<s[1]); if(!sg||sg[1]-t<0.3) continue;
  const r=await p.evaluate(f=>{renderFrame(f);const out=[];
    const inPoly=(pt,poly)=>{let c=false;for(let i=0,j=poly.length-1;i<poly.length;j=i++){const [xi,yi]=poly[i],[xj,yj]=poly[j];if(((yi>pt[1])!==(yj>pt[1]))&&(pt[0]<(xj-xi)*(pt[1]-yi)/(yj-yi)+xi))c=!c;}return c};
    const groups={};
    document.querySelectorAll('#root text').forEach(tx=>{
      const g=tx.closest('[data-poly]'); const txt=tx.textContent; const bb=tx.getBoundingClientRect(); const fs=parseFloat(tx.getAttribute('font-size'));
      if(!g){ if(bb.top<815&&bb.bottom>150&&bb.width>0) out.push({k:'fora-de-quadro',txt,x:bb.x|0,y:bb.y|0}); return; }
      const t0=+g.dataset.t0; if(window.__t<t0+0.6) return;
      const poly=g.dataset.poly.split(' ').map(s=>s.split(',').map(Number));
      const c=[[bb.left,bb.top],[bb.right,bb.top],[bb.right,bb.bottom],[bb.left,bb.bottom]];
      if(c.some(q=>!inPoly(q,poly))) out.push({k:'estoura',txt,x:bb.x|0,y:bb.y|0,w:bb.width|0});
      if(fs<11) out.push({k:'pequeno',txt,fs});
      (groups[g.dataset.poly]=groups[g.dataset.poly]||[]).push({txt,bb});
    });
    for(const k in groups){const a=groups[k];for(let i=0;i<a.length;i++)for(let j=i+1;j<a.length;j++){if(a[i].txt===a[j].txt)continue;const A=a[i].bb,B=a[j].bb,ox=Math.min(A.right,B.right)-Math.max(A.left,B.left),oy=Math.min(A.bottom,B.bottom)-Math.max(A.top,B.top);if(ox>4&&oy>4)out.push({k:'sobrepoe',txt:a[i].txt+' x '+a[j].txt});}}
    return out;},f).catch(e=>[{k:'erro',txt:String(e).slice(0,120)}]);
  for(const o of r){const key=o.k+'|'+o.txt;if(!bad.has(key))bad.set(key,{...o,t:t.toFixed(1),n:0});bad.get(key).n++;}
}
console.log(`== ${ep}: ${[...bad.values()].filter(v=>v.n>=3).length} problemas`,errs.slice(0,3));
for(const v of [...bad.values()].filter(v=>v.n>=3))console.log(` t=${v.t}s [${v.k}] "${v.txt}" ${v.x??''},${v.y??''} (${v.n}x)`);
await b.close();})();
