// Renderizador genérico. Uso: node render.js <url> <pasta_saida> "<a-b ou lista>" <largura> <altura> <arquivo_papel.png>
// (precisa de um servidor http local servindo a pasta episodios/, p.ex. python3 -m http.server 8765)
const {chromium}=require('playwright'); const fs=require('fs'); (async()=>{
const [url,out,spec,W,H,paper]=process.argv.slice(2); fs.mkdirSync(out,{recursive:true});
let frames=[]; if(spec.includes('-')){const [a,b]=spec.split('-').map(Number);for(let i=a;i<=b;i++)frames.push(i);} else frames=spec.split(',').map(Number);
const vp={viewport:{width:+W,height:+H},deviceScaleFactor:1.5}; const b=await chromium.launch(); const N=4;
if(paper&&!fs.existsSync(paper)){const p=await b.newPage(vp);await p.goto(url+(url.includes('?')?'&':'?')+'paper=1');await p.screenshot({path:paper});await p.close();}
await Promise.all([...Array(N).keys()].map(async w=>{
  const p=await b.newPage(vp); p.on('pageerror',e=>console.log('ERR',e.message)); p.on('console',m=>{if(m.type()==='error')console.log('console',m.text())});
  await p.goto(url); await p.evaluate(()=>window.ready);
  for(let i=w;i<frames.length;i+=N){const f=frames[i]; await p.evaluate(f=>renderFrame(f),f); await p.screenshot({path:`${out}/f${String(f).padStart(4,'0')}.jpg`,type:'jpeg',quality:93});}
}));
await b.close(); })();
