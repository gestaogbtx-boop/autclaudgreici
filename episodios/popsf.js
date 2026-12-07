// coleta os instantes dos "pops" (para os efeitos sonoros). Uso: node pops.js <ep> <frames> <saida.json>
const {chromium}=require('playwright');const fs=require('fs');(async()=>{
const [ep,n,out]=process.argv.slice(2);const b=await chromium.launch();const p=await b.newPage({viewport:{width:720,height:1280}});
p.on('pageerror',e=>console.log('PAGEERR',e.message));await p.goto(`file://${process.cwd()}/gibif.html?ep=${ep}`);await p.evaluate(()=>window.ready);
const r=await p.evaluate(n=>{for(let f=0;f<n;f++)renderFrame(f);return {pops:getPops(),segs:EPD.segs.map(s=>[s.a,s.b,s.mode]),OUT:EPD.OUT}},+n);
fs.writeFileSync(out,JSON.stringify(r));await b.close()})();
