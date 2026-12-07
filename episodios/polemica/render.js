// uso: node render.mjs <pasta_saida> "<lista ou a-b>"  (servidor http local em :8765 servindo esta pasta)
const {chromium}=require('playwright'); const fs=require('fs'); (async()=>{
const out=process.argv[2], spec=process.argv[3]; fs.mkdirSync(out,{recursive:true});
let frames=[]; if(spec.includes('-')){const [a,b]=spec.split('-').map(Number);for(let i=a;i<=b;i++)frames.push(i);} else frames=spec.split(',').map(Number);
if(process.env.RESUME) frames=frames.filter(f=>!fs.existsSync(`${out}/f${String(f).padStart(4,'0')}.jpg`));
const b=await chromium.launch(); const N=4;
if(!fs.existsSync('paper.png')){const p=await b.newPage({viewport:{width:720,height:1280},deviceScaleFactor:1.5});await p.goto('file://'+process.cwd()+'/cena.html?paper=1');await p.screenshot({path:'paper.png'});await p.close();}
await Promise.all([...Array(N).keys()].map(async w=>{
  const p=await b.newPage({viewport:{width:720,height:1280},deviceScaleFactor:1.5}); p.on('pageerror',e=>console.log('ERR',e.message));
  await p.goto('file://'+process.cwd()+'/cena.html'); await p.evaluate(()=>window.ready);
  for(let i=w;i<frames.length;i+=N){const f=frames[i]; await p.evaluate(f=>renderFrame(f),f); await p.screenshot({path:`${out}/f${String(f).padStart(4,'0')}.jpg`,type:'jpeg',quality:93}); if(i%200<N)console.log('frame',f);}
}));
await b.close();
})();
